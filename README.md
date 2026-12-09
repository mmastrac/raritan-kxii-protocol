# Raritan Dominion KX II video protocol

A description of the video stream a Raritan Dominion KX II KVM-over-IP switch sends to its remote console client, and a small reference decoder for it.

- [SPEC.md](SPEC.md): message framing, rectangle encodings and the LRLE codec, with worked examples.
- [kxii_video.py](kxii_video.py): a reference decoder in plain Python, written to follow the spec rather than to be fast.
- [tests/](tests/): 13 captured messages with the pixels they decode to, and a script that checks the decoder against them.

```bash
python3 tests/test_vectors.py
python3 kxii_video.py STREAM START END out.ppm
```

`kxii_video.py` takes the server-to-client byte stream after the handshake, decodes the messages between two offsets onto a black 1024×768 framebuffer, and writes a PPM.

## Status

The video path is fully decoded for the mode the KX II used in testing: framebuffer updates made of 16×16-tile LRLE rectangles with 15-bit color and 6-bit grey, plus the ping replies interleaved with them. A 13.7 MB session decodes with no format errors, and the remaining differences from the source images come from the KVM's analog video digitizer, not the format. The handshake, authentication, client-to-server messages, and the other encodings and color modes the protocol supports are not covered; see [Unknowns](SPEC.md#unknowns).

## How this was worked out

The format was reverse-engineered in a test lab. A Raspberry Pi behind a KX2-432 displayed known images: solid colors, single pixels and patterns within one tile, gradients, and photographs. The KVM session was captured from the client side, with the Pi's framebuffer recorded as ground truth after each image.

Teams of LLM agents, each in its own sandboxed VM, then worked on the captures with hex and bit-level tools, wrote decoders in C, and were scored against the ground truth. Working black-box, they recovered the message framing and the solid-color tile codes but not the general tile codec. The codec was identified once the agents were also given a bytecode listing of the vendor client's video decoders, and everything in the spec was then checked against the captures. The reference decoder here was written from the spec and reproduces the agents' best decoder pixel-for-pixel.

This repository contains no vendor code. The test vectors are video messages carrying the lab's own synthetic test patterns.

## Disclaimer

This is independent interoperability work, not affiliated with or endorsed by Raritan. Raritan and Dominion are trademarks of their respective owner. The description may be wrong or incomplete for other models, firmware versions or settings.

## License

MIT; see [LICENSE](LICENSE). This covers the spec, the reference decoder and the test vectors.
