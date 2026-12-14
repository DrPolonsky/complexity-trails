"""Audit K-07 (run 335): check the parameter choice printed in the packed case of the
proof of Theorem 1.3 of Cook, Mertz (author copy of the journal version, cm25, p. 19).

Printed on p. 19 (read on a page image at 150 dpi):
  case d >= (1/2) sqrt(k); r = c * ceil(log k); constraint of Lemma 5.1:
      ceil(d/c) * (2^{c ceil(log k)} - 1) < 2^{s c ceil(log k)} - 1;
  "Setting c = (log d + 1)/(log k + 1) and s = 2 satisfies this".

This script evaluates the constraint for that c (as printed, a real number) and for its
floor and ceiling (an integer c is needed, since c counts values packed into one field
element; the source does not say how it rounds). It is an auditor's check of a proof
step of the source, not a statement of the source. Logs to stdout.
"""
import math


def holds(d, k, c, s):
    if c <= 0:
        return None
    L = math.ceil(math.log2(k))
    r = c * L
    lhs = math.ceil(d / c) * (2 ** r - 1)
    rhs = 2 ** (s * r) - 1
    return lhs < rhs


def main():
    print("k, d, c_printed, holds(c printed), holds(floor c), holds(ceil c), "
          "holds(c printed, s=3)")
    first_fail = {}
    for k in [2, 4, 16, 256, 2 ** 16]:
        for e in range(0, 41):
            d = 2 ** e
            if d < 0.5 * math.sqrt(k):
                continue
            c = (math.log2(d) + 1) / (math.log2(k) + 1)
            res = (holds(d, k, c, 2), holds(d, k, math.floor(c), 2),
                   holds(d, k, math.ceil(c), 2), holds(d, k, c, 3))
            if e % 4 == 0 or (res[0] is False and k not in first_fail):
                print(k, d, round(c, 3), *res)
            if res[0] is False and k not in first_fail:
                first_fail[k] = d
    print()
    for k in [2, 4, 16, 256, 2 ** 16]:
        print("k =", k, ": smallest d = 2^e (e <= 40) with the printed choice failing:",
              first_fail.get(k, "none up to 2^40"), "; 2k^2 =", 2 * k * k)


if __name__ == "__main__":
    main()
