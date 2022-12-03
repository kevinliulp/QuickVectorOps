# VectorCraft Studio

VectorCraft Studio is a handheld workspace for quick vector analysis and transformation scripts. It is designed as a personal solo project that mirrors the kind of lightweight tooling work I would do in the evenings—no heavy dependencies, just focused logic that can be wrapped into a CLI or notebook at any time.

## What I am building
1. A core vector helper layer with safe defaults for normalization, blending, and pipeline transformations.
2. A CLI that lets me inspect and combine vector traces, think through coordinate conversions, or mock up simple physics helpers without a full IDE.
3. Documentation, tests, and small automation bits that make the workflow feel like a real open-source side project.

## Immediate steps
- Capture the architecture, stack, and launch commands in a README so the plan feels real.
- Sketch the first draft of the Python package layout to lock in the entry points.
- Start coding the core utilities and a simple CLI wrapper, then expand with tests and examples.

## Usage sketch

```bash
$ python -m quickvectorops --help
```

Then follow the prompts to run `dot`, `blend`, or `series` commands with small fixture files.

## CLI workflow

The CLI wraps the `VectorOps` helper so that I can quickly explore hypotheses:

1. Run `--operation dot` or `--operation blend` with two comma-separated vectors to compare alignment.
2. Use `--operation normalize` when I just want the unit direction without the noise.
3. Flip `--pipeline` on to replay a short chain of processors and see how the baseline shifts.

## Architecture notes

- `quickvectorops/core.py` holds the mathematical primitives and will grow as I add more helpers.
- `quickvectorops/cli.py` keeps the command-line plumbing minimal and the CLI script stateless.
- Later, tests and docs will live under `tests/` and `docs/`, respectively, to keep track of details.
