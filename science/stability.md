# A lower bound with imperfect marginal calibration

Use any channel passing the [two marginal tests](README.md#admissible-joint-channels)
at a fixed $`c`$. Measure the flag as before. Define

```math
\rho_j=\sum_b E_b(|j\rangle\langle j|),\qquad
D=\sum_b b E_b(|0\rangle\langle1|).
```

Conjugate the negative-flag Choi matrix by $`Z`$ on its **input**
index and add the positive-flag matrix. This gives

```math
\begin{pmatrix}
\rho_0&D\\ D^\dagger&\rho_1
\end{pmatrix}\ge0 .
```

The flag test implies $`|\operatorname{Tr}D-s|\le 2cs^2`$.
Indeed apply the full diamond-norm bound to the unit trace-norm matrix
$`|0\rangle\langle1|`$ and test the output against the sign observable of
operator norm one. The completely bounded trace norm permits non-Hermitian
test matrices.

## The two leakage amplitudes

The smaller eigenvalue $`\lambda_j`$ of $`\rho_j`$ is at most
$`cs^2`$. Testing the complement of $`v_j`$ gives this by the qubit
marginal bound. A principal eigenvector $`u_j`$ can be chosen within
$`O(s^2)`$ of $`v_j`$. For example, project the eigenvector equation
onto the orthogonal complement of the target vector. The perturbation
has operator norm $`O(s^2)`$ and the principal eigenvalue tends to one.

Write $`U_j`$ for an eigenbasis matrix with first column $`u_j`$, and
$`L_j=\operatorname{diag}(\sqrt{1-\lambda_j},\sqrt{\lambda_j})`$.
Positivity implies

```math
D=U_0 L_0 K L_1 U_1^\dagger,\qquad \|K\|\le1 .
```

Indeed the off-diagonal block annihilates the relevant kernels as in
[the exact proof](exact.md#the-choi-blocks). On the remaining supports
divide by the square roots of both diagonal blocks. The Schur complement
gives the contraction bound, with zero extension in any unused direction.

Set $`k=K_{00}`$. Both $`|K_{01}|`$ and $`|K_{10}|`$ are at most
$`\sqrt{1-|k|^2}`$ by the row and column norm bounds. In the trace of
$`D`$ the leading overlap is $`\langle u_1|u_0\rangle=s+O(s^2)`$.
Each cross term contains one small singular amplitude at most
$`\sqrt c\,s`$, and the last term has two. Taking real parts and
dividing by $`s`$ gives

```math
1\le \operatorname{Re} k+2\sqrt c\,\sqrt{1-|k|^2}+O(s).
```

For a limiting magnitude $`x`$ we thus have
$`1-x\le 2\sqrt c\sqrt{1-x^2}`$. For $`x<1`$, square and divide by
$`1-x`$. Including $`x=1`$ yields

```math
x\ge k_*=\max\left\{0,\frac{1-4c}{1+4c}\right\}.
```

The factor four is a consequence of allowing two distinct cross terms
in a positive Choi matrix.

## Recovering a dephasing channel

The receiver now applies $`Z`$ to the **output qubit** on the negative
flag and discards the flag. Along any subsequence on which $`k`$
converges to $`k_0`$, this corrected channel converges to the dephasing
map that preserves the two basis states and multiplies the upper-right
entry by $`k_0`$.

For the basis inputs the correction preserves the populations and the
total wrong population tends to zero. The output on each basis state
therefore tends to its corresponding pure basis state. For input matrix
unit $`|0\rangle\langle1|`$, the output entry in row zero, column one
is precisely $`D_{01}=k+o(1)`$. All other entries of this block vanish
in the limit by positivity and the pure limiting diagonals. These Choi
entries determine the entire channel in fixed dimension.

At the maximally mixed input the limiting output entropy is one.
The joint state of the output and a purifying reference has eigenvalues
$`(1\pm |k_0|)/2`$ on its support. The limiting coherent information is

```math
1-h_2((1-|k_0|)/2).
```

Coherent information at a fixed input is continuous here by ordinary
finite-dimensional entropy continuity. It is achievable even when
the finite-$`s`$ channel lacks degradability. The original receiver can
always perform the correction. Thus the same lower bound with $`k_*`$
in place of $`|k_0|`$ applies to every limiting infimum, by taking a
sequence approaching that infimum and extracting a convergent subsequence
of the bounded coefficients.

For a matching upper bound we must control the channel **with** its flag
still available. The [explicit realizations](realizations.md) do so.
