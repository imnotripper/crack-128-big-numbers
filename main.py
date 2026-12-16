import os
from math import gcd, isqrt

# primes up to 1000 (sieve at import is tiny) and their primorial chunks
def _primes(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((limit - i * i) // i + 1)
    return [i for i in range(limit + 1) if sieve[i]]

SMALL = _primes(1000)
# primorial in chunks so each gcd operand stays modest
CHUNKS = []
_acc = 1
_grp = []
for _p in SMALL:
    if _acc.bit_length() > 512:
        CHUNKS.append((_acc, _grp))
        _acc = 1
        _grp = []
    _acc *= _p
    _grp.append(_p)
CHUNKS.append((_acc, _grp))

# deterministic Miller-Rabin bases for n < 2^64
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)

def is_prime(n):
    # caller guarantees no prime factor <= 1000 (primorial strip ran first),
    # so no small-prime trial division here.
    if n < 2:
        return False
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True

def pollard_brent(n, c=1):
    # Brent cycle search, batched GCD (batch 256); q reduced every 4 steps
    # (measured fastest locally vs mod-every-step and larger batches).
    y = 2 + c - 1
    m = 256
    g = 1
    r = 1
    q = 1
    while g == 1:
        x = y
        for _ in range(r):
            y = (y * y + c) % n
        k = 0
        while k < r and g == 1:
            ys = y
            lim = m if m < r - k else r - k
            while lim >= 4:
                y = (y * y + c) % n
                q *= x - y
                y = (y * y + c) % n
                q *= x - y
                y = (y * y + c) % n
                q *= x - y
                y = (y * y + c) % n
                q = q * (x - y) % n
                lim -= 4
            while lim:
                y = (y * y + c) % n
                q = q * (x - y) % n
                lim -= 1
            g = gcd(q, n)
            k += m
        r <<= 1
        if r > 1 << 22:  # restart with next polynomial (should not happen <2^62)
            return pollard_brent(n, c + 1)
    if g == n:
        g = 1
        while g == 1:
            ys = (ys * ys + c) % n
            g = gcd(x - ys, n)
        if g == n:
            return pollard_brent(n, c + 1)
    return g

def factor(n, out):
    # strip small primes via primorial gcd chunks
    for primorial, grp in CHUNKS:
        if n == 1:
            return
        g = gcd(primorial % n, n)
        if g > 1:
            for p in grp:
                if p * p > n:
                    break
                while n % p == 0:
                    out.append(p)
                    n //= p
                if n == 1:
                    return
    if n == 1:
        return
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime(m):
            out.append(m)
            continue
        r = isqrt(m)
        if r * r == m:
            stack.append(r)
            stack.append(r)
            continue
        d = pollard_brent(m)
        stack.append(d)
        stack.append(m // d)

def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read().split()
    nums = list(map(int, data[1:1 + int(data[0])]))
    cache = {}
    lines = []
    for x in nums:
        line = cache.get(x)
        if line is None:
            out = []
            factor(x, out)
            out.sort()
            line = " ".join(map(str, out))
            cache[x] = line
        lines.append(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name[:-3] + ".out", "w") as f:
        f.write("\n".join(lines) + "\n")

main()
