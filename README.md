# Forced quantum capacity

A qubit sender uses a channel with two outputs. Each output alone can be
produced by measuring the input and preparing a fresh state. Could the
two marginal descriptions nonetheless certify reliable quantum
transmission to a receiver with **both** outputs?

**Yes, up to nearly one qubit per use.** In an explicit family the
minimum possible quantum capacity at exact calibration equals the binary
entropy $`h_2((1+s)/2)`$, where $`s>0`$ is the overlap of two calibrated
output states. The minimum approaches one as the overlap vanishes.

The precision matters. Allow half diamond error $`c s^2`$ separately
on each marginal. In the small-overlap limit the guaranteed rate is

```math
1-h_2\!\left(\min\!\left\{\frac12,\frac{4c}{1+4c}\right\}\right).
```

| Coefficient $`c`$ | Limiting qubits per use |
| --- | --- |
| 0 | 1 |
| 1/16 | About 0.278 |
| 1/4 or larger | 0 |

The quantity minimized is ordinary unassisted quantum capacity of a
memoryless channel. The code may depend on the actual joint channel.
The minimizing constructions use a classical flag for one output.

## Reading routes

- [Marginal tests and theorem](science/README.md) give the calibrated channels.
- [Exact calibration](science/exact.md) recovers a compulsory flagged instrument.
- [Stability bound](science/stability.md) shows why the error scale is quadratic.
- [Matching constructions](science/realizations.md) exhibit channels across the transition.
- [Learning map](learning/README.md) builds the argument from qubit states.
- [Sources and comparisons](references/README.md) separate transmission from Bell correlations.

## Reproduction

Run `python3 -m pip install -r verification/requirements.txt` followed by
`python3 verification/check.py` from the repository root. The
[verification guide](verification/README.md) gives expected finite values
and explains what the matrix checks establish.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
