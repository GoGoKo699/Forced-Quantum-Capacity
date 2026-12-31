# What can two marginal tests certify?

A memoryless channel sends a qubit to the joint output $`BC`$. Each
register has dimension two. A single receiver can process both registers
coherently. Only the two marginal channels have been calibrated.

## Target channels

Let $`0\lt s<1`$, $`t=\sqrt{1-s^2}`$. In the computational basis choose
real unit vectors

```math
v_0=\begin{pmatrix}\sqrt{(1+t)/2}\\ \sqrt{(1-t)/2}\end{pmatrix},
\qquad v_1=Xv_0 .
```

Here $`X,Z`$ are the Pauli matrices. The Bloch vectors of these states
are $`(s,0,t)`$ and $`(s,0,-t)`$ and their inner product is $`s`$.

The two target channels are as follows.

- On $`B`$ report a classical sign $`b=\pm1`$ in an orthonormal flag
  basis according to the effects $`(I+b s X)/2`$.
- On $`C`$ measure the computational basis and prepare $`v_j`$ on result
  $`j=0,1`$.

Both break entanglement with any reference. In particular each separately
has zero unassisted quantum capacity.

## Admissible joint channels

A joint channel passes calibration if **each** marginal is within half
diamond distance $`c s^2`$ of its target. The distance between channels
is half the maximum trace norm of their output difference, allowing an
entangled reference. The actual register $`B`$ may retain coherence.
No assumption of a particular instrument or environment is imposed.

Write $`Q_{\min}(s,c)`$ for the infimum of ordinary quantum capacity over
all passing channels. Capacity is measured in qubits per use without
shared entanglement or additional communication. The sender and receiver
may design a code for the actual joint channel. This is a pointwise
capacity guarantee over a set of channels.

## Capacity laws

Use base-two logarithms and binary entropy $`h_2`$. At exact calibration,

```math
Q_{\min}(s,0)=h_2((1+s)/2).
```

For every fixed $`c\ge0`$,

```math
\lim_{s\downarrow0} Q_{\min}(s,c)
=1-h_2\!\left(\min\!\left\{\frac12,\frac{4c}{1+4c}\right\}\right).
```

When $`c\ge1/4`$ an entanglement-breaking joint channel passes for every
positive $`s<1`$. The formulas give an exact result at zero tolerance
and a limiting result at nonzero tolerance. They do not give the full
finite-overlap minimum at intermediate tolerance.

At $`s=0`$ itself the two exact tests allow a joint computational-basis
measurement and a fresh fair flag. Its capacity is zero. The singular
limit arises because an arbitrarily small positive overlap fixes a ratio
of two small coherences at perfect resolution.

## Proof route

[Exact calibration](exact.md) identifies the measured flag channel for
every compatible joint realization. [Stability](stability.md) derives a
lower bound from positivity alone. The [matching realizations](realizations.md)
show why even a decoder keeping both outputs cannot force a larger rate.
In all upper-bound examples the outputs are separable across the flag
and qubit split. The useful coherence concerns the input reference and
the **combined** output.
