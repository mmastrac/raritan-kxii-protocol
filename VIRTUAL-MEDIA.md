# Dominion KX II virtual media

This describes how a Raritan Dominion KX II reads an image the remote client serves as virtual media: the target computer sees a USB drive, and every sector it reads is fetched from the client over the network. It covers the read path for a CD-ROM image, which is what the captures exercised. Writable drives, other media types and the authentication step are out of scope.

Everything here was checked against one capture from a KX2-432 with a D2CIM-DVUSB adapter (see [Validation](#validation)). The [conventions](SPEC.md#conventions) are the same as the video spec's: integers are big-endian.

## Connection

Virtual media uses its own TCP connection to port 443, separate from the console connection, opened when the user connects a drive in the client. The bytes here are the application stream, after TLS.

The client opens with a 19-byte banner, `e-RIC MSP P` followed by eight zero bytes, and the KVM answers `e-RIC MSP 01.06\n`. The client echoes that version line and then sends an authentication message (type `0x07`, then a length byte, then a quoted key and session token taken from the console session), which is not described further here.

Unlike the video stream, the KVM is the side that asks: it sends requests on behalf of the target, and the client answers them from the image.

## Setup

Right after authentication, the KVM sends 8 bytes, `80 01 00 49 32 02 00 00`, and the client replies with 24 bytes of drive information:

```
01 00 00 01 00 00 08 00 00 00 00 12 00 00 00 00 00 00 00 00 00 00 10 18
```

| offset | size | value here | meaning |
|---|---|---|---|
| 6 | u16 | `0x0800` | block size: 2048 |
| 20 | u32 | `0x1018` | last block: 4120, so the 4,121-sector image |

The other bytes are not understood. 0.4 s later the KVM sent `80 01 00 00 32 02 00 00`, and nothing else came from the client in reply.

## Read request (KVM to client)

| offset | size | field | notes |
|---|---|---|---|
| 0 | u8 | type | `0x81` |
| 1 | u16 | block size | `0x0800` in every request, matching the drive info |
| 3 | u8 | count | blocks to read, 1 to 8 |
| 4 | 4 bytes | tag | the same value in every request of the session; its meaning is unknown |
| 8 | u64 | lba | first block to read |

The KVM asks for at most 8 blocks (16 KiB) at a time. A larger read by the target arrives as back-to-back requests for consecutive spans: a 128-block read was 16 requests of 8 blocks each, the next one sent about as soon as the previous reply arrived. Reads of 8 blocks or fewer arrived as one request. So two requests for consecutive spans are only one target read when they also come together in time; in the captures, separate target reads of neighboring sectors were 1.5 s apart.

Example: a target read of block 25 (`0x19`).

```
81 08 00 01 78 9f fc 98 00 00 00 00 00 00 00 19
```

## Data reply (client to KVM)

| offset | size | field | notes |
|---|---|---|---|
| 0 | u8 | type | `0x02` |
| 1 | u16 | reserved | zero |
| 3 | u8 | count | the request's count |
| 4 | u16 | block size | `0x0800` |
| 6 | 10 bytes | reserved | zero |
| 16 | count × block size | data | the blocks, uncompressed |

The client answers each request with one reply, in order. The data is sent as is: a block of zeros took as many bytes as a block of random data. In the captures a single-block read took 8 to 10 ms from the target's point of view, and a 128-block read 317 ms.

## Keepalive

Every 30 seconds the KVM sends the single byte `0x04`, and the client answers with the single byte `0x05`. These can arrive between read requests, so a parser has to take them into account when it splits the stream into 16-byte requests.

## Validation

A Raspberry Pi behind the KVM was the target. The client served a test ISO as a read-only CD-ROM; the Pi saw it as `/dev/sr0`, 8 MB. The image holds one file, DATA.BIN, of 4,096 tagged 2048-byte blocks of four kinds (random, zeros, repeated text), starting at ISO sector 25; [tests/vmedia_image.py](tests/vmedia_image.py) rebuilds it. The Pi then made 24 direct reads, bypassing its page cache, 1.5 s apart: single blocks of each kind, runs of 2 to 128 blocks, a backward seek, a repeat and the last block.

Every read's data matched the image on the Pi and on the wire. [tests/vmedia_vectors.json](tests/vmedia_vectors.json) holds each read's requests and reply headers and a hash of its data, and [tests/test_vmedia.py](tests/test_vmedia.py) checks that [kxii_vmedia.py](kxii_vmedia.py) turns the requests back into exactly the target's reads, builds the same reply headers and that the data hashes match the image.

The reads the Linux kernel made when the drive appeared (about 390 KB) used the same messages but have no independent ground truth, so they are not in the vectors.

## Unknowns

- The meaning of the request tag and of the setup messages beyond the block size and last block.
- Whether the block size field changes for other media, such as a 512-byte disk image.
- How writes, a writable drive, and ejecting or disconnecting the drive are sent.
- The authentication message's full layout.
