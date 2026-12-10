# Zero-shot virtual media test

Can a model work out the virtual media read protocol from one capture, with no examples and no product name?

[prompt.md](prompt.md) is the whole prompt: about 100 messages of the virtual media connection covering the 24 reads in [../../tests/vmedia_vectors.json](../../tests/vmedia_vectors.json), each cut to its first 24 bytes, with no handshake. Each model was asked once (through OpenRouter, up to 32,000 output tokens) to say what the connection is for, work out the format, and list every read the target made, merging requests the appliance split, with the block size. A read counts only if its first block and length are both exact.

[scores.md](scores.md) has the results. Six of nine models listed all 24 reads exactly, merging the split reads and keeping apart two one-block reads of neighboring sectors 1.5 s apart. DeepSeek v4.1 Flash and Kimi K3 used their whole token budget reasoning and gave no answer. Qwen 3.5 Plus took the start block from the wrong bytes and didn't merge the split reads.
