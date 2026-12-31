# Channels attaining the limiting guarantee

The [lower bound](stability.md) used a receiver that measured and then
discarded a flag. To upper-bound the capacity, construct a channel whose
whole output, including that flag, approaches a simple channel.

## A contraction meeting the trace test

Let $`0\le c<1/4`$ and $`\lambda=cs^2`$. Choose the real orthogonal
matrix $`U_0`$ with columns $`v_0`$ and
$`(-v_{0,1},v_{0,0})^{\mathsf T}`$, indexing components from zero.
Set $`U_1=XU_0`$ and
$`L=\operatorname{diag}(\sqrt{1-\lambda},\sqrt{\lambda})`$. Define

```math
r=2t\sqrt{\lambda(1-\lambda)},\qquad
k=\frac{s^2-r^2}{s^2+r^2},\qquad
K=\begin{pmatrix}
k&\sqrt{1-k^2}\\
\sqrt{1-k^2}&-k
\end{pmatrix}.
```

Take $`\rho_j=U_jL^2 U_j^{\mathsf T}`$ and
$`D=U_0 L K L U_1^{\mathsf T}`$. For each classical flag use the Choi
matrix

```math
J_b=\frac12\begin{pmatrix}
\rho_0 & bD\\ bD^{\mathsf T} & \rho_1
\end{pmatrix}.
```

These matrices are positive by the contraction property because $`K`$
is orthogonal. Their sum is trace preserving. The qubit marginal
measures the computational basis and prepares $`\rho_j`$. Its half
diamond distance from the target is exactly $`\lambda`$. For any
reference, the two output differences are weighted by positive
conditional reference blocks whose traces sum to one. The trace-norm
triangle bound is attained by a basis input.

Since the diagonal entries of $`U_1^{\mathsf T}U_0`$ are $`s,-s`$ and
both off-diagonal entries equal $`t`$, we obtain

```math
\operatorname{Tr}D=sk+r\sqrt{1-k^2}=s .
```

The last equality follows by substituting
$`\sqrt{1-k^2}=2sr/(s^2+r^2)`$. The flag marginal is therefore exact.

## Keeping the entire output

As $`s`$ tends to zero, $`r/s`$ tends to $`2\sqrt c`$, so $`k`$
tends to $`k_*=(1-4c)/(1+4c)`$. Apply the controlled output $`Z`$
correction but **retain** the flag. This is a reversible output unitary.
Each branch Choi matrix now tends to half the Choi matrix of a dephasing
channel of coherence $`k_*`$. Equivalently, in the limit the flag is
an independent fair coin. This convergence is in diamond norm because
the matrix dimensions are fixed.

An independent output coin does not affect capacity since it can be added
or discarded locally. For dephasing with coherence $`k_*`$, write
$`p=(1-k_*)/2`$. A dilation applies identity and $`Z`$ with amplitudes
$`\sqrt{1-p}`$ and $`\sqrt p`$ on orthogonal environment labels.
Its environment depends only on the input populations, which the receiver
can measure at the output. The channel is degradable. Pauli symmetry
and concavity as in [the exact proof](exact.md#coherent-information)
give capacity $`1-h_2(p)`$ at the maximally mixed input.

By [Leung and Smith, Corollary 14](https://arxiv.org/pdf/0810.4931)
ordinary quantum capacity is continuous for these fixed output
dimensions. The capacities of the constructed full channels thus
converge to the lower bound.

## A measure-and-prepare realization

For $`c\ge1/4`$ instead use a joint four-outcome measurement with effects

```math
G_{b,a}=(I+b s X+a t Z)/4,\qquad b,a\in\{-1,1\}.
```

Each is positive since $`s^2+t^2=1`$, and their sum is identity.
Report $`b`$ and prepare $`v_0`$ for positive $`a`$, $`v_1`$ otherwise.
The resulting joint channel breaks entanglement and has zero capacity.
The flag marginal is exact. Summing over the flag gives a computational
measurement followed by a sign flip of probability $`(1-t)/2`$ before
preparation. The two target pure states have trace distance $`t`$.
As with the first construction the largest basis-input distance gives
the half diamond distance, namely

```math
\frac{t(1-t)}2=\frac{s^2 t}{2(1+t)}\le \frac{s^2}4.
```

Together the two constructions prove the
[small-overlap capacity law](README.md#capacity-laws). They do not
assume that a bound on the capacity of a discarded-flag channel is also
an upper bound on the capacity when the flag remains available.
