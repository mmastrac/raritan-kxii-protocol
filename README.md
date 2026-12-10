# Raritan Dominion KX II video and virtual media protocols

A description of the video stream a Raritan Dominion KX II KVM-over-IP switch sends to its remote console client, and of how it reads virtual media from the client, with small reference decoders for both.

- [SPEC.md](SPEC.md): message framing, rectangle encodings and the LRLE codec, with worked examples.
- [kxii_video.py](kxii_video.py): a reference decoder in plain Python, written to follow the spec rather than to be fast.
- [VIRTUAL-MEDIA.md](VIRTUAL-MEDIA.md): the virtual media connection, its read requests and data replies.
- [kxii_vmedia.py](kxii_vmedia.py): a reference parser for the virtual media messages.
- [tests/](tests/): 13 captured video messages with the pixels they decode to, 24 captured virtual media reads with the target's ground truth, and scripts that check both decoders.
- [results/](results/): a one-shot test of LLMs on the virtual media capture.

```bash
python3 tests/test_vectors.py
python3 tests/test_vmedia.py
python3 kxii_video.py STREAM START END out.ppm
```

`kxii_video.py` takes the server-to-client byte stream after the handshake, decodes the messages between two offsets onto a black 1024×768 framebuffer, and writes a PPM.

## Status

The video path is fully decoded for the mode the KX II used in testing: framebuffer updates made of 16×16-tile LRLE rectangles with 15-bit color and 6-bit grey, plus the ping replies interleaved with them. A 13.7 MB session decodes with no format errors, and the remaining differences from the source images come from the KVM's analog video digitizer, not the format. The handshake, authentication, client-to-server messages, and the other encodings and color modes the protocol supports are not covered; see [Unknowns](SPEC.md#unknowns).

The virtual media read path is decoded for a CD-ROM image: the KVM asks for up to 8 blocks at a time and the client answers with the raw blocks. All 24 reads in the capture match the target's ground truth byte for byte. Writes and other media types are not covered; see [Unknowns](VIRTUAL-MEDIA.md#unknowns).

## How this was worked out

The format was reverse-engineered in a test lab. A Raspberry Pi behind a KX2-432 displayed known images: solid colors, single pixels and patterns within one tile, gradients, and photographs. The KVM session was captured from the client side, with the Pi's framebuffer recorded as ground truth after each image.

Teams of LLM agents, each in its own sandboxed VM, then worked on the captures with hex and bit-level tools, wrote decoders in C, and were scored against the ground truth. Working black-box, they recovered the message framing and the solid-color tile codes but not the general tile codec. The codec was identified once the agents were also given a bytecode listing of the vendor client's video decoders, and everything in the spec was then checked against the captures. The reference decoder here was written from the spec and reproduces the agents' best decoder pixel-for-pixel.

Virtual media was captured the same way: the client served a test ISO of tagged, known blocks, and the Pi made timed direct reads from it, so every read on the wire has a ground truth. This protocol turned out simple enough that six of nine models given only the capture, with no examples and no product name, recovered all 24 reads exactly in one reply; see [results/vmedia-zeroshot](results/vmedia-zeroshot/).

This repository contains no vendor code. The test vectors are video messages carrying the lab's own synthetic test patterns and virtual media messages carrying the lab's own test image, with authentication left out.

## Disclaimer

This is independent interoperability work, not affiliated with or endorsed by Raritan. Raritan and Dominion are trademarks of their respective owner. The description may be wrong or incomplete for other models, firmware versions or settings.

## License

MIT; see [LICENSE](LICENSE). This covers the specs, the reference decoders, the test vectors and the results.
