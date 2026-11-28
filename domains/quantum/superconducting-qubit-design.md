# Superconducting Qubit Design

> **Domain:** quantum | **Difficulty:** master | **Safety:** green

*Reference material only. Verify this information against primary sources
and qualified professionals before acting on it. This entry is not a sole
source of information.*

## Overview

A superconducting qubit is a nonlinear LC circuit built around a Josephson
junction. Its design sets the ratio of Josephson energy to charging energy,
the shunt capacitance and the resonator coupling. Those choices decide how
sensitive the qubit is to charge noise and how well it can be addressed. The
reader will be able to explain the transmon trade-off, and name the design
checks that the trade-off depends on.

## Prerequisites

- The entries on quantum control electronics and on readout resonators, or the
  equivalent idea of a microwave resonator coupled to a qubit.
- A working knowledge of two-level quantum systems and of LC circuits.
- Training in superconducting device design, which this entry does not supply.

## Materials & Tools

None. This entry describes design principles and gives no fabrication, wiring or
test steps. The parts the design uses are these:

- A Josephson junction: two superconductors joined by a weak link, such as a
  thin insulating barrier.
- A large shunting capacitor, which shunts the junction.
- A resonator: an on-chip coplanar waveguide, a superconducting LC resonator,
  or a high-purity cavity.
- Superconducting metal: mostly aluminium, niobium, and more lately tantalum.
- A substrate: surface-oxidised silicon or sapphire.

## Procedure

1. Choose the junction. A Josephson junction is two superconductors coupled by
   a weak link. The link can be a thin insulating barrier, a short non-
   superconducting metal, or a physical constriction.
2. Make the Josephson energy large compared with the charging energy. Transmons
   have a ratio EJ/EC well above 1. The ratio is raised by shunting the junction
   with a large additional capacitor.
3. Accept the cost of the large ratio. The energy levels become insensitive to
   the offset charge, so the dephasing time is prolonged. The anharmonicity,
   alpha = (E21 - E10) / E10, is reduced. The energy level spacing must still be
   non-uniform enough to address the first two levels selectively.
4. Build the qubit as a nonlinear LC circuit. A capacitor and a Josephson
   junction give unequally spaced energy levels, so that the first two levels
   can be addressed individually.
5. Couple the qubit to a resonator. Superconducting qubits generally need a
   resonator to protect them from environmental noise and to couple them to each
   other.
6. Choose the metals and the substrate. The superconductors are mostly aluminium,
   niobium and lately tantalum. The substrates are silicon or sapphire.
7. Require identical elements. The ideal behaviour requires that the parameter
   dispersion among nominally identical circuit elements vanishes. Real devices
   do not always meet that ideal.

The sources read for this entry do not give the coherence targets, the
parameter spreads or the fabrication yields that a design must meet. This entry
therefore gives no numbers for them. The reader should take those figures from
a primary source or a qualified professional.

## Safety Notes

- Cryogenic operation: superconducting qubits must be cooled to ultra-cold
  temperatures. Only trained staff operate cryostats, under the manufacturer's
  procedures.
- Fabrication and test: this entry gives no fabrication, wiring or test steps.
  Do not build or power qubit hardware from it.
- Design risk: a design with a small Josephson-to-charging energy ratio is
  sensitive to charge noise. A design with too little anharmonicity cannot be
  addressed selectively. Check the design against a primary source.
- Competence: superconducting device design needs training that this entry does
  not supply.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Transmon (CC-BY-SA-4.0, en)
- Josephson effect (CC-BY-SA-4.0, en)
- Josephson-Effekt (CC-BY-SA-4.0, de)
- Circuit quantum electrodynamics (CC-BY-SA-4.0, en)
- Superconducting quantum computing (CC-BY-SA-4.0, en)
