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
