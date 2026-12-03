"""Check the constructed digits using exact square-root continued fraction arithmetic."""
from fractions import Fraction
from math import gcd, isqrt, lcm


def check(z, length):
    c = z.numerator + 1
    if length == 1:
        a, b = 2*c, z.numerator
    else:
        t = length - 1
        ks = [Fraction(0), Fraction(1)]
        for j in range(t):
            ks.append(c*ks[-1]+z*ks[-2])
        slope, intercept = 2*z*ks[-2]/ks[-1], z*z*ks[-3]/ks[-1]
        mod = lcm(slope.denominator, intercept.denominator)
        coefficient, constant = int(slope*mod), int(intercept*mod)
        g = gcd(coefficient,mod)
        assert constant % g == 0
        m = mod//g
        a = (-constant//g * pow(coefficient//g,-1,m)) % m if m > 1 else 0
        a += (2*c+1)*m
        value = slope*a+intercept
        assert value.denominator == 1
        b = int(value)
    n = a*a+b
    assert isqrt(n) == a and b > 0
    A, B, D = 0, 1, 1
    for expected in [a] + ([c]*(length-1)+[2*a])*2:
        assert D > 0 and B > 0
        digit = (A+isqrt(B*B*n))//D
        assert digit == expected, (z,length,digit,expected)
        w = A-digit*D
        A, B, D = -z.numerator*D*w, z.numerator*D*B, z.denominator*(B*B*n-w*w)
        g = gcd(gcd(A,B),D)
        A,B,D = A//g,B//g,D//g


if __name__ == "__main__":
    count = 0
    for z in sorted({Fraction(p,q) for p in range(1,19) for q in range(1,p+1)}):
        for length in range(1,17):
            if not length % 2 or z.denominator == 1:
                check(z,length)
                count += 1
    print("Verified two complete periods for", count, "parameter pairs.")
