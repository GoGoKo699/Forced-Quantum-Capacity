# Checking the joint channels

Use Python 3.11 or 3.12 and NumPy 2.3.5. From the repository root run
with assertions enabled.

```sh
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

The script constructs both branch Choi matrices at overlaps 0.4, 0.1,
0.01 and 0.0001. It checks positivity, trace preservation, the sign
effects, the measured qubit outputs and the full Choi blocks after a
controlled output correction. At zero tolerance it also compares coherent
information at the maximally mixed input directly to the entropy formula.

Each row reports the tolerance coefficient, the leading contraction
entry, the larger branch Frobenius distance to its limiting block, and
the measured coherent information at overlap 0.0001. Expected values
are approximately

| Coefficient | Entry | Distance | Coherent information |
| --- | --- | --- | --- |
| 0 | 1 | 0.00007071 | 1 |
| 0.0625 | 0.6 | 0.00007071 | 0.2780719 |
| 0.125 | 0.33333334 | 0.00007071 | 0.0817042 |
| 0.25 | 0.00000001 | 0.00007071 | 0 |

The matrix tolerances of 1e−12 allow for floating-point arithmetic.
At the smallest overlap a 1e−6 diagnostic tolerance permits finite
corrections to the limiting coherent information. Negative zero in
the last row is a rounding effect. The script extends the contraction
formula to the threshold as a check and separately constructs the
[measure-and-prepare channel](../science/realizations.md#a-measure-and-prepare-realization)
at three larger overlaps.

The finite calculations test the explicit channels. The lower bound over
all channels and the capacity limit rely on the analytical proof.
