# Quantum Error Mitigation

> **Domain:** quantum | **Difficulty:** master | **Safety:** green

*Reference material only. Verify this information against primary sources
and qualified professionals before acting on it. This entry is not a sole
source of information.*

## Overview

Error mitigation reduces the effect of noise on the results of a noisy quantum
circuit. It runs a set of circuits and applies post-processing to the measured
data. It does not correct errors during the run, as quantum error correction
does, so it can only use the outcome of the noisy circuits. The reader will be
able to name the main mitigation methods, say what each one assumes, and say
what each one costs in extra measurements.

## Prerequisites

- The entry on quantum error correction, or a working knowledge of it.
- A working idea of an expectation value and of a variational algorithm, such as
  the variational quantum eigensolver.
- Training in quantum computing and in statistics for sampled data. This entry
  does not supply that training.

## Materials & Tools

None. This entry describes methods and gives no software, hardware or operating
steps. The parts the methods use are these:

- A noisy quantum processor, of the kind the NISQ article calls a NISQ device.
- A classical processor, for the post-processing and for the optimiser.
- A set of circuits, run in place of a single circuit.

## Procedure

1. Choose a circuit whose output is an expectation value. In a variational
   algorithm, the quantum processor computes the expectation value of the
   system with respect to an observable, often the Hamiltonian, and a classical
   optimiser improves the guess.
2. Run a set of circuits, not one. The methods reduce the effect of noise by
   running that set and post-processing the measured data.
3. Choose a method. The NISQ article names three: zero-noise extrapolation,
   symmetry verification, and probabilistic error cancellation.
4. For zero-noise extrapolation, amplify the circuit noise on purpose and
   extrapolate the results back to the zero-noise limit. The method assumes that
   errors scale predictably with the noise level. Fit a polynomial or an
   exponential function to the noisy data to infer the noise-free result.
5. For symmetry verification, check each measured result against a conservation
   law of the system, such as particle number or spin in a chemistry problem.
   Discard a result that violates the symmetry, or correct it by post-selection.
6. For probabilistic error cancellation, write the ideal operations as linear
   combinations of noisy operations that can be run on the hardware. The
   sampling overhead typically grows exponentially with the error rate.
7. Plan for the cost. Mitigation needs more measurements than the unmitigated
   circuit. A purity-assisted variant of zero-noise extrapolation reaches
   higher error levels, where conventional extrapolation fails, at the cost of
   additional measurements.

The sources read for this entry do not give a number for the overhead of any
method, so none is given here. The reader should take that figure from a
primary source.

## Safety Notes

- No physical hazard is described in this entry. The hazard is a wrong result.
  A mitigated value can look more precise than it is, and each method holds
  only within its assumptions.
- Probabilistic error cancellation suits only relatively low-noise circuits,
  because its sampling overhead grows exponentially with the error rate.
- The choice of method should be tailored to the problem and to the hardware.
  Check the result against a primary source before relying on it.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Noisy intermediate-scale quantum computing (CC-BY-SA-4.0, en)
- Quantum error correction (CC-BY-SA-4.0, en)
- Quantenfehlerkorrektur (CC-BY-SA-4.0, de)
- Variational quantum eigensolver (CC-BY-SA-4.0, en)
