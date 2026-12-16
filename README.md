[![make.fun · u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/imnotripper/crack-128-big-numbers/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/imnotripper/crack-128-big-numbers/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

# Crack 128 Big Numbers

Fastest-Python factorizer for up to 128 integers below 2^62. Reads
`/input/<id>.in`, writes prime factors (non-decreasing, with multiplicity)
to `/output/<id>.out`.

Method (the field winners' recipe, tuned locally):

- Primorial-GCD strip: primes up to 1000 in ~512-bit primorial chunks, one
  `gcd(primorial % n, n)` per chunk instead of 168 trial divisions.
- Deterministic Miller-Rabin for n < 2^64 (7 known bases), exact on the
  strong-pseudoprime / Carmichael traps.
- Pollard-Brent with batched GCD (batch 256, accumulator reduced every
  4 steps — measured fastest against mod-every-step and other batches),
  perfect-square shortcut, duplicate-input cache.

Verified: all 4 public examples exact, brute-force checked 2..1999.
Local CPU for the 4 public examples together: ~166–169 ms.

<sub>Entered on [make.fun](https://make.fun/?ref=9d2jgpgk&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)</sub>
