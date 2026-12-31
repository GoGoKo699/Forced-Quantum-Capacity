# Reading Wilde with two calibrated outputs

The educational source is Mark M. Wilde,
[From Classical to Quantum Shannon Theory](https://www.markwilde.com/qit-notes.pdf),
the preprint dated 5 December 2021. Section numbers below refer to
that copy.

## One input, two outputs

Read Sections 4.3–4.5 for composite systems and channel representations.
In the notation of the notes a channel often has input $`A'`$ and
output $`B`$. Here the single output available to a decoder is $`BC`$.
A separate system $`A`$ can purify the input and is kept as a reference.
Discarding either output by partial trace gives one calibrated marginal.

For example, send basis state zero. Its sign is fair and its qubit
output is a specified pure vector. Each conditional sign branch must give
that vector. Change the input to a balanced coherent superposition and
the sign can now carry information about its phase. The
[Choi calculation](../science/exact.md#the-choi-blocks) uses that extra
test to determine the entire output after reading the sign.

## What a capacity proof needs

Use Section 13.5, especially Theorems 13.5.1 and 13.5.2 on additivity
and input concavity for degradable channels. Section 24.1 specifies
quantum communication and Theorem 24.3.1 gives the capacity formula in
terms of regularized coherent information. Its application here has two
levels.

- At exact calibration, the instrument has an environment the receiver
  can simulate. Concavity lets us average the input over Pauli operations.
- With imperfect calibration, the corrected channel has an achievable
  coherent information at one chosen input. That suffices for the lower
  bound. An upper bound requires a construction controlling the **whole**
  channel even when the receiver keeps the sign.

The [stability estimate](../science/stability.md) and
[matching channels](../science/realizations.md) supply the additional
steps needed for the calibration law. Continue with the
[learning map](README.md).
