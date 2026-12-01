# Quantum Random Number Generation

> **Domain:** quantum | **Difficulty:** apprentice | **Safety:** green

*Reference material only. Verify this information against primary sources
and qualified professionals before acting on it. This entry is not a sole
source of information.*

## Overview

Software alone is deterministic, so random numbers that cannot be predicted need
a physical source of entropy. A quantum process can be such a source. This
entry explains how a true random number generator is built from a physical
source, how its output is conditioned and tested, and why the unpredictability
of the source must be shown rather than assumed. The reader will be able to
name each stage and the test that belongs to it.

## Prerequisites

- A basic idea of probability and of a random bit.
- The difference between a pseudorandom generator, which is deterministic, and
  a true random number generator, which uses a physical process.

## Materials & Tools

None. This entry describes principles and gives no build, wiring or operating
steps. The parts a generator uses are these:

- A physical entropy source. The hardware random number generator article
  lists four kinds: electrical noise, free-running oscillators, chaos and
  quantum effects.
- A digitiser, which turns the analog output into a binary representation.
- A conditioner, which is a randomness extractor.
- Health tests, which run on the stream of bits.
- A cryptographically secure pseudorandom generator, seeded from the source.
- The NIST test documents: SP 800-90B for the entropy source, and SP 800-22
  for statistical tests.

## Procedure

1. Choose the physical entropy source. The source must be a physical process
   that cannot be fully controlled, calculated or predicted. A quantum effect is
   one kind of source. A classical noise process is another.
2. Establish a lower bound on the entropy rate of the source. The randomness
   extractor article notes that such a bound can be established for a weakly
   random source, and that the bound is what the extractor relies on.
3. Digitise the output. The source is usually analog, so a digitiser converts
   it into a binary representation.
4. Condition the bits with a randomness extractor. The extractor takes the
   weakly random source and a short, uniformly random seed, and gives an output
   that appears independent of the source and uniformly distributed. The
   source is always longer than the output.
5. Run the health tests on the bit stream, as the hardware random number
   generator article describes.
6. Validate the entropy source under the NIST SP 800-90B tests, which set the
   design principles and the validation tests for entropy sources.
7. Test the output for statistical randomness with the NIST SP 800-22 suite.
   The suite is a separate step from validation.
8. Use the true random bits to seed a cryptographically secure pseudorandom
   generator. A typical way to meet the secrecy requirements of cryptographic
   use is to seed a pseudorandom generator from a true random number generator.
   A hardware generator generally produces only a limited number of random bits
   per second.

The sources read for this entry do not give a bit rate, a sample size, a
threshold for the health tests or a pass mark for the statistical suite. This
entry therefore gives no numbers for them. The reader should take those figures
from the NIST documents themselves, or from a qualified professional.

## Safety Notes

- Low-entropy output is the main hazard. Cryptographic algorithms that depend on
  random numbers with low entropy can be completely broken. The output of an
  unvalidated generator must not be used for keys or nonces.
- Statistical tests alone do not validate an entropy source. Validation is a
  separate step, under the NIST SP 800-90B tests. Check the source against that
  standard before relying on it.
- This entry gives no hardware steps. Do not build a generator from it.
- Competence: a generator for cryptographic use needs training in cryptography
  and in statistics, which this entry does not supply.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Hardware random number generator (CC-BY-SA-4.0, en)
- Randomness extractor (CC-BY-SA-4.0, en)
- Random Bit Generation (public-domain, en)
- Zufallszahlengenerator (CC-BY-SA-4.0, de)
