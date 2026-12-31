# Exact calibration forces a specific instrument

Use the [target channels](README.md#target-channels) with $`s>0`$.
Measuring the flag register in its specified basis is available to any
receiver. Denote the corresponding trace-nonincreasing maps to $`C`$ by
$`E_b`$. They include their outcome probabilities.

## The Choi blocks

Index the Choi matrix by input labels, with blocks
$`E_b(|i\rangle\langle j|)`$. We use the unnormalized maximally
entangled vector. Complete positivity is equivalent to positivity of the
Choi matrix.

On input $`j`$ each diagonal block has trace one half and the sum over
flags is $`|v_j\rangle\langle v_j|`$. Positivity forces each such block
to be half that same rank-one projector. Any vector in the kernel of a
diagonal block must be annihilated by the corresponding row or column
of the matrix, since a positive matrix kills every vector with zero
quadratic form. Hence the off-diagonal block has the form

```math
E_b(|0\rangle\langle1|)=a_b |v_0\rangle\langle v_1|.
```

Taking the trace gives $`a_b s=b s/2`$ by the flag effect. Division by
the nonzero overlap gives $`a_b=b/2`$. Thus the instrument has one
Kraus operator per outcome,

```math
A_b=(|v_0\rangle\langle0|+b|v_1\rangle\langle1|)/\sqrt2 .
```

The channel returning a classical flag and $`A_b\rho A_b^\dagger`$ in
branch $`b`$ realizes both target marginals. Every admissible channel
can be postprocessed to this one, so its capacity is the minimum.

## Coherent information

A dilation applies the two Kraus operators coherently, storing the
branch label in the flag and a copy in the environment. The environment
is recovered by measuring just the output flag. This property is
degradability.

For a channel with output and complementary states $`\rho_{\rm out}`$
and $`\rho_{\rm env}`$ the coherent information is their entropy
difference $`S(\rho_{\rm out})-S(\rho_{\rm env})`$. For a degradable
channel its maximum equals unassisted quantum capacity and it is concave
in the input. See the [coding references](../references/README.md#capacity-tools).

Here the flag entropy cancels, leaving the probability-weighted sum of
conditional output entropies. Input conjugation by $`Z`$ interchanges
the flags. Input conjugation by $`X`$ induces conjugation by $`X`$ on
the output qubit because $`A_b X=b X A_b`$. Neither changes coherent
information. Averaging over these Pauli conjugations sends every input
to $`I/2`$, so concavity yields the maximum there.

Both flags then have probability one half. The normalized conditional
state is the equal mixture of the two prepared vectors. Its eigenvalues
are $`(1+s)/2`$ and $`(1-s)/2`$. This proves the
[exact capacity formula](README.md#capacity-laws).

The ratio determining $`a_b`$ divides by $`s`$. The
[stability calculation](stability.md) identifies the actual tolerance
scale by also tracking how near-pure diagonals permit new off-diagonal
terms.
