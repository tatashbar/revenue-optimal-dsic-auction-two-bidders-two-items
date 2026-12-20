"""First-item exclusions at a high rival value.
Call python3 pivot/half_check.py upper from the paper root.
Uses only integer arithmetic and the original fixed score data.
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(sys.argv[1] if len(sys.argv) > 1 else 'upper').resolve()))
from check_upper import D, N, S, cost, raw, unpack


def verify():
    if (N, D, S) != (36, 10**8, 10**10):
        raise ArithmeticError("Unexpected normalization")
    F = raw(unpack())
    for limit, height, expected, exact in [
        (24, 45, 200902608791220, 1026440897158031225684241),
        (23, 48, 221649004780544, 1134143363922384143229600),
    ]:
        trapezoid = direct = 0
        for i in range(limit):
            q = 15 if i == 23 else 16
            for j in range(min(36, height-i-1)):
                for k in range(18, 36):
                    for l in range(min(36, k+6)):
                        a, b = F(i, j, k, l)
                        c, d = F(k, l, i, j)
                        trapezoid += q*max(0, 32*a+q*(b-a)-16*(max(0,c)+max(0,d)))
                        direct += q*max(0, cost(16*a, 16*a+q*(b-a), 16*c, 16*d)
                                          -cost(0, 0, 16*c, 16*d)-1)
        denominators = 1024*D*N**4, 512*D*S*N**4
        if trapezoid != expected or direct != exact:
            raise ArithmeticError("Unexpected score sum")
        for saving, denominator in zip((trapezoid, direct), denominators):
            if 10000*saving <= 11*denominator:
                raise ArithmeticError("Insufficient saving")
            print(limit, height, saving, "/", denominator, "> 11/10000")


if __name__ == "__main__":
    verify()
