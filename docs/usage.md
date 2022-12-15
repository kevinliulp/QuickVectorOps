## QuickVectorOps CLI usage notes

1. Save common vectors into `examples/preset_vectors.json` so you can copy/paste interfaces quickly.
2. When you want to inspect alignment, start with `python -m quickvectorops --operation dot --vec-a 0.2,0.8 --vec-b 0.4,0.6`.
3. The `--pipeline` flag reuses the baseline vector and replays the normalization + blend steps described in the source code.
4. Keep the ratio between `0.1` and `0.9` to avoid hugging either input completely.

This document mirrors what I scribble in a notebook while iterating in the evenings.
