# Quantum Control Electronics

> **Domain:** quantum | **Difficulty:** journeyman | **Safety:** green

*Reference material only. Verify this information against primary sources
and qualified professionals before acting on it. This entry is not a sole
source of information.*

## Overview

Superconducting qubits are driven by shaped microwave pulses, and control
electronics make those pulses. This entry lets the reader follow the signal
path from a digital instruction to a pulse at the qubit frequency, and name
the stage each piece of hardware belongs to. NIST reported in 2023 single-
qubit gate fidelities above 99.5 percent, limited by the qubit's coherence,
with control pulses from superconducting digital circuits.

## Prerequisites

- A basic idea of a sine wave, its amplitude and its phase.
- The idea of a qubit as a two-level quantum system.

## Materials & Tools

None. This entry describes principles and gives no build, wiring or operating
steps. The instruments named in the Procedure are an arbitrary waveform
generator (AWG) and a microwave source that supplies the carrier frequency.

## Procedure

1. Start from a digital instruction. The host processor sends a digital
   signal or a bit sequence to the control and measurement layer.
2. Convert the digital signal to a control waveform. The control and
   measurement layer turns digital signals into analog or wave control
   signals.
3. Build the waveform envelope. An AWG defines the waveform as waypoints:
   voltage targets at set times. It either jumps between them or interpolates.
4. Add the carrier. An AWG's maximum frequency is usually a few gigahertz,
   while superconducting qubits work at microwave frequencies. Two sine waves
   90 degrees apart, each amplitude-modulated by the I and Q data and then
   added, give any amplitude and phase at the carrier frequency.
5. Send the pulse to the qubit through a resonator. Pulses pass through a
   microwave resonator that is capacitively coupled to the qubit. The
   resonator is detuned from the qubit.
6. Apply the drive for a set length of time. The qubit's normal evolution
   under the drive implements a single-qubit gate once that time has passed.
7. Keep several channels in step. A multi-channel AWG can run its channels
   with precisely controlled phase offsets.
8. Read the qubit out by quantum measurement. This entry does not describe how
   the readout hardware is built.
9. Check the output. An AWG can feed a device under test and analyse the
   result to confirm proper operation or to find a fault. Use the same check
   on the control chain: if the measured output does not match the intended
   waveform, stop and find the fault before running the qubit.

## Safety Notes

- Cryogenic stages: superconducting qubits are cooled far below room
  temperature. The NIST program describes a qubit mounted on a 10 mK stage.
  Only trained staff operate cryostats, under the manufacturer's procedures.
- Microwave control hardware: this entry gives no wiring, powering or
  operating steps. Do not build or power control electronics from it.
- Competence: work on cryogenic or microwave hardware needs training and
  supervision that this entry does not supply.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Superconducting quantum computing (CC-BY-SA-4.0, en)
- Arbitrary waveform generator (CC-BY-SA-4.0, en)
- In-phase and quadrature components (CC-BY-SA-4.0, en)
- Quantencomputer (CC-BY-SA-4.0, de)
- Flux Quantum Electronics (public-domain, en)
