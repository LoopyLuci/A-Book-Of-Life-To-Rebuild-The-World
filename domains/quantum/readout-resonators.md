# Readout Resonators

> **Domain:** quantum | **Difficulty:** journeyman | **Safety:** green

*Reference material only. Verify this information against primary sources
and qualified professionals before acting on it. This entry is not a sole
source of information.*

## Overview

A readout resonator is a microwave resonator coupled to a superconducting
qubit. The qubit's state shifts the resonator's resonance frequency, so
measuring that frequency reveals the state. The reader will be able to explain
this dispersive shift, and name the resonator types that superconducting chips
use.

## Prerequisites

- The entry on quantum control electronics, which covers the microwave signal
  path to the qubit.
- A basic idea of resonance frequency and of a microwave resonator.

## Materials & Tools

None. This entry describes principles and gives no build, wiring or operating
steps. The parts it names are these:

- A resonator: an on-chip coplanar waveguide resonator, a superconducting LC
  resonator, or a high-purity cavity.
- Superconducting metal for the resonator: mostly aluminium, niobium, and more
  lately tantalum.
- A substrate: surface-oxidised silicon or sapphire.
- Filters and amplifiers between the chip and the outside equipment.

## Procedure

1. Couple the qubit to a resonator. Superconducting qubits generally need a
   resonator to protect them from environmental noise and to couple them to
   each other.
2. Choose the resonator type. A coplanar waveguide resonator on the chip is
   common. A half-wavelength resonator breaks the centre conductor at two
   points. A quarter-wavelength resonator is shorted to ground at one end and
   capacitively coupled to a feed line at the other.
3. Match the line impedance to the 50 ohm of the microwave equipment, so that
   the signal is not partly reflected at the interface.
4. Let the qubit shift the resonator. The resonance frequency of the resonator
   is dispersively shifted by the qubit state.
5. Put filters and amplifiers in the chain, inside the dilution refrigerator,
   so that the qubit can be read out from outside it.
6. Read out the qubit state by measuring the resonator. The readout is a
   quantum mechanical measurement of the qubit.

The sources read for this entry do not give the size of the shift, the
condition for telling the two states apart, or how readout fails. This entry
therefore gives no failure procedure. The reader should take those figures from
a primary source or a qualified professional.

## Safety Notes

- Cryogenic stages: the NIST flux quantum electronics program describes a qubit
  mounted on a 10 mK stage. Only trained staff operate cryostats, under the
  manufacturer's procedures.
- Microwave readout hardware: this entry gives no wiring, powering or operating
  steps. Do not build or power readout electronics from it.
- Competence: work on cryogenic or microwave hardware needs training and
  supervision that this entry does not supply.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Superconducting quantum computing (CC-BY-SA-4.0, en)
- Circuit quantum electrodynamics (CC-BY-SA-4.0, en)
- Quantencomputer (CC-BY-SA-4.0, de)
- Flux Quantum Electronics (public-domain, en)
