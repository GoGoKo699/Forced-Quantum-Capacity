# A route through the argument

Eleven background milestones connect the geometry of a qubit to a
capacity guarantee. Nineteen more follow the exact instrument, the
perturbation argument and the matching examples. The
[reading bridge](bridge.md) locates the relevant coding results.

## Background and preliminaries

### M01 · How does a qubit carry phase?

Distinguish diagonal populations and off-diagonal coherence.
A measurement in a single basis can lose the latter.

Prerequisites — None · [Meaning of a marginal](bridge.md#one-input-two-outputs)

### M02 · How close are the two output vectors?

Relate the common transverse Bloch component to the vector overlap.
Their opposite longitudinal components separate the two basis inputs.

Prerequisites — M01 · [Calibration targets](../science/README.md#target-channels)

### M03 · What is a marginal channel?

Trace out one output and ask what statistics can still be observed.
Either reduced device can hide correlations with the discarded output.

Prerequisites — M01 · [Meaning of a marginal](bridge.md#one-input-two-outputs)

### M04 · Why does measurement followed by preparation break entanglement?

Follow a reference through a classical outcome.
The joint output with that reference becomes a mixture of product states.

Prerequisites — M01, M03 · [Calibration targets](../science/README.md#target-channels)

### M05 · What does a weak sign measurement report?

Compute its probabilities on a basis state and on a coherent superposition.
A small sensitivity to the transverse component will be decisive.

Prerequisites — M02, M04 · [Calibration targets](../science/README.md#target-channels)

### M06 · How can a calibrated device be tested with a reference?

Use half diamond distance to bound distinguishability even on entangled
probes. Each marginal gets a separate error allowance.

Prerequisites — M03, M04 · [Joint channels](../science/README.md#admissible-joint-channels)

### M07 · How does a Choi matrix record a channel?

Organize the images of the four input matrix units into blocks.
Matrix positivity constrains coherence across different inputs.

Prerequisites — M01, M03 · [Instrument](../science/exact.md#the-choi-blocks)

### M08 · What does an environment receive?

Construct an isometry by retaining a Kraus label.
A second copy of a classical flag lets the receiver simulate that environment.

Prerequisites — M03, M07 · [Coherent information](bridge.md#what-a-capacity-proof-needs)

### M09 · How does coherent information measure transmission?

Subtract environment entropy from output entropy.
At a fixed input a positive value already gives an achievable rate.

Prerequisites — M04, M08 · [Coherent information](bridge.md#what-a-capacity-proof-needs)

### M10 · When is one use enough to compute capacity?

Identify degradability and the accompanying concavity and additivity
properties. These permit an exact maximization at a symmetric input.

Prerequisites — M08, M09 · [Coherent information](bridge.md#what-a-capacity-proof-needs)

### M11 · Whose coding problem is being solved?

Give both registers to one receiver and minimize the ordinary capacity
over compatible devices. Each device can have its own code.

Prerequisites — M05, M06, M10 · [Joint channels](../science/README.md#admissible-joint-channels)

## Narrative and implications

### M12 · Why measure the flag first?

Observe that every receiver can choose this processing.
Its channel supplies a capacity lower bound even when the flag was coherent.

Prerequisites — M07, M11 · [Instrument](../science/exact.md#the-choi-blocks)

### M13 · How can a pure output constrain a branch?

Decompose a rank-one projector into positive parts.
Every nonzero diagonal block must have the same one-dimensional support.

Prerequisites — M02, M12 · [Instrument](../science/exact.md#the-choi-blocks)

### M14 · Where can the unknown coherence live?

Use the kernels of the diagonal blocks to reduce the off-diagonal
block to a single multiple of an outer product.

Prerequisites — M07, M13 · [Instrument](../science/exact.md#the-choi-blocks)

### M15 · What fixes that multiple?

Equate its trace to the sign effect on a matrix unit and divide by
the nonzero overlap. This makes the instrument compulsory.

Prerequisites — M05, M14 · [Instrument](../science/exact.md#the-choi-blocks)

### M16 · Why is the forced instrument degradable?

Store a copy of the branch label in the environment.
Recover it by reading the output flag and cancel its entropy.

Prerequisites — M08, M15 · [Exact rate](../science/exact.md#coherent-information)

### M17 · Which input maximizes the exact rate?

Average input Pauli conjugations and apply concavity.
The two eigenvalues in either flag branch give the binary entropy.

Prerequisites — M10, M16 · [Exact rate](../science/exact.md#coherent-information)

### M18 · How does the flag test survive small errors?

Take a signed sum of off-diagonal blocks.
Conjugating on the input index preserves positivity of the new matrix.

Prerequisites — M06, M12 · [Positive block](../science/stability.md)

### M19 · How large can a leakage direction be?

Bound the small eigenvalue by the complement test and control the
principal direction by the eigenvector equation.

Prerequisites — M02, M06, M18 · [Leakage](../science/stability.md#the-two-leakage-amplitudes)

### M20 · What prevents an arbitrary off-diagonal block?

Divide on the occupied supports and use the Schur complement.
The remaining matrix is a contraction with bounded rows and columns.

Prerequisites — M07, M19 · [Leakage](../science/stability.md#the-two-leakage-amplitudes)

### M21 · Why are there two small amplitudes?

Separate the trace contributions with one small singular factor.
Both cross terms can contribute at the overlap scale.

Prerequisites — M18, M20 · [Leakage](../science/stability.md#the-two-leakage-amplitudes)

### M22 · What coherence remains compulsory?

Solve the limiting inequality for the leading contraction entry.
The positive floor vanishes at coefficient one quarter.

Prerequisites — M21 · [Leakage](../science/stability.md#the-two-leakage-amplitudes)

### M23 · How can the receiver correct the sign?

Apply a conditional output phase and trace out the flag.
The pure limiting populations force the remaining channel to dephase.

Prerequisites — M15, M22 · [Correction](../science/stability.md#recovering-a-dephasing-channel)

### M24 · Why is this already a transmission guarantee?

Evaluate coherent information at the mixed input and use continuity
along a subsequence. Finite-error channels need no degradability assumption.

Prerequisites — M09, M23 · [Correction](../science/stability.md#recovering-a-dephasing-channel)

### M25 · Can both cross terms attain the bound?

Choose an orthogonal contraction with balanced off-diagonal entries.
The resulting trace equation determines a feasible family.

Prerequisites — M20, M22 · [Construction](../science/realizations.md#a-contraction-meeting-the-trace-test)

### M26 · Why does a basis-state test suffice in this construction?

The qubit marginal measures first. Positive reference blocks bound
its full distance and a basis input attains that bound.

Prerequisites — M06, M25 · [Construction](../science/realizations.md#a-contraction-meeting-the-trace-test)

### M27 · Could retaining the flag improve the limiting rate?

Keep both corrected branches and take their full channel limit.
The independent output coin can be restored for free.

Prerequisites — M10, M25, M26 · [Full output](../science/realizations.md#keeping-the-entire-output)

### M28 · What can a finite matrix check establish?

Check Choi positivity, sign probabilities and coherent information
numerically while reserving capacity optimality for the proof.

Prerequisites — M24, M27 · [Numerical checks](../verification/README.md)

### M29 · When is a classical explanation possible?

Construct a joint measurement of two weak observables.
Its output error falls within the quadratic allowance at the threshold.

Prerequisites — M04, M22 · [Zero capacity](../science/realizations.md#a-measure-and-prepare-realization)

### M30 · Why does perfect resolution matter near zero overlap?

Reconcile the near-unit exact rate, the tolerance crossover and the
classical extension at exactly zero. Keep the combined receiver explicit.

Prerequisites — M17, M24, M27, M29 · [Capacity laws](../science/README.md#capacity-laws)
