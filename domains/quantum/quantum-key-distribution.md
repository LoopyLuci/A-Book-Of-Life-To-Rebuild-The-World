# Quantum Key Distribution Basics

> **Domain:** quantum | **Difficulty:** journeyman | **Safety:** green

*Reference material only. Verify this information against primary sources
and qualified professionals before acting on it. This entry is not a sole
source of information.*

## Overview

Quantum key distribution (QKD) lets two parties produce a shared random secret
key. It also lets them detect a third party who has measured the key, and it
discards the key when that happens. QKD produces only the key. It does not
carry message data. The reader will be able to walk through the BB84 steps,
explain the error check that reveals an eavesdropper, and state the conditions
the key must meet before it is used.

## Prerequisites

- A basic idea of symmetric encryption and of the one-time pad.
- A basic idea of photon polarisation as a two-state quantum system.
- An authenticated classical channel between the two parties. QKD usually
  depends on one, and the entry on its setup is not covered here.

## Materials & Tools

None. This entry describes the protocol and gives no build, wiring or operating
steps. The parts a QKD system uses are these:

- Single photons, each carrying one bit as an orthogonal polarisation state.
- Fibre-optic cable as the quantum channel.
- Faraday rotators, which set the measurement basis by rotating the polarisation
  by 0 or 45 degrees.
- A polarising beam splitter and single-photon detectors at the receiver.
- A public classical channel, which must be authenticated.
- A symmetric encryption algorithm, such as the Advanced Encryption Standard,
  that uses the key to encrypt messages.

## Procedure

1. Send single photons. The sender encodes each bit as a polarisation state
   in one of two bases, and sends the photons over the quantum channel.
2. Measure in a random basis. The receiver chooses a basis at random for each
   photon. A polarising beam splitter and single-photon detectors read the
   output.
3. Compare the bases. The two parties announce the bases over the public
   channel. They keep only the bits where both used the same basis.
4. Check for an eavesdropper. The sender chooses a random half of the matching
   bits and discloses them, so the error rate can be estimated. An eavesdropper
   who measures the key must introduce detectable errors.
5. Compare the error rate with the threshold. If the level of eavesdropping is
   below a threshold, the parties can produce a key that is guaranteed secure.
   If it is above the threshold, no secure key is possible.
6. Discard the key above the threshold. The key is discarded and the key
   generation and transmission begin again. Communication is aborted when no
   secure key is possible.
7. Reconcile and amplify. Below the threshold, the parties apply information
   reconciliation and privacy amplification to create the shared secret key.
8. Use the key only with a secure cipher. QKD produces the key. A message is
   then encrypted with a symmetric algorithm, or with a one-time pad whose key is
   random, at least as long as the message, and never reused.

The sources read for this entry do not give an error threshold, a key length or
a distance. This entry therefore gives no numbers for them. The reader should
take those figures from a primary source or a qualified professional.

## Safety Notes

- Key reuse: a one-time pad key must never be reused, in whole or in part. Reuse
  destroys the security of the scheme.
- Randomness: a one-time pad key must be truly random. A key that is not random
  is not safe for this use.
- Authentication: QKD usually depends on an authenticated classical channel. That
  channel needs a symmetric key or public keys already in place.
- Threshold: if the error rate is above the threshold, discard the key. Do not
  use a key that the check has rejected.
- This entry gives no hardware steps. Do not build a QKD system from it.
- Competence: a QKD deployment needs training in cryptography and in the physics
  of the channel, which this entry does not supply.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Quantum key distribution (CC-BY-SA-4.0, en)
- BB84 (CC-BY-SA-4.0, en)
- One-time pad (CC-BY-SA-4.0, en)
- Quantenschlüsselaustausch (CC-BY-SA-4.0, de)
