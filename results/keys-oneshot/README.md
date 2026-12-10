# One-shot keyboard test

Can a model read typed text out of the client's keyboard messages, given examples for only some of the keys?

[prompt.md](prompt.md) is the whole prompt. Its 77 training windows are every experiment in [../../tests/keyboard_vectors.json](../../tests/keyboard_vectors.json) except one single key in three (35 keys held out) and the typed lines, each with the client-to-KVM bytes around it (including the update requests and pings) and the target's key codes. The test is the three typed lines as bytes only; [answers.json](answers.json) has the text. Each model was asked once through OpenRouter, and each line was scored as 1 − edit distance / length, so letter case counts.

[scores.md](scores.md) has the results and every model's answers. Five of nine models recovered all three lines exactly, including characters whose keys were held out, by noticing that the key numbers follow the keyboard's rows. GPT-5.6 Terra capitalized one "the". Haiku 5.5 and Qwen 3.5 Plus found the right keys but typed letters in capitals, ignoring Shift, and Qwen dropped some symbols. Opus 5.5 was stopped by its provider's content filter before answering, which scores as 0 but says nothing about its ability.
