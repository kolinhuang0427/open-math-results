# Exact zero-import, zero-float verifier for the 4-element counterexample to
# Lehmann (UAI 1996, arXiv:cs/0202030v1, CoRR.tex:L895-896):
# intersection of all total g.q.p.s extending a (standard) g.q.p.
# Zero imports, zero floats, zero /, //, **, %.


# Bit encoding of S = {a, b, c, d}: a=1, b=2, c=4, d=8
CL = (
    65535, 65518, 65228, 64648,
    65532, 65256, 61120, 51328,
    65280, 60928, 52224, 34816,
    64512, 59392, 49152, 32768,
)


def close_generators(n, gens):
    full = 1 << n
    rel = [0] * full
    for u, v in gens:
        rel[u] = rel[u] | (1 << v)
    for a in range(full):
        for b in range(full):
            if (a & b) == a:
                rel[a] = rel[a] | (1 << b)
    changed = True
    while changed:
        changed = False
        for a in range(full):
            for b in range(full):
                if (rel[a] >> b) & 1:
                    nr = rel[a] | rel[b]
                    if nr != rel[a]:
                        rel[a] = nr
                        changed = True
                    if (a & b) == 0 and ((rel[a | b] >> a) & 1):
                        if not (rel[b] & 1):
                            rel[b] = rel[b] | 1
                            changed = True
                    for d in range(full):
                        if (a & d) == 0 and (b & d) == 0:
                            ad = a | d
                            bd = b | d
                            if not ((rel[ad] >> bd) & 1):
                                rel[ad] = rel[ad] | (1 << bd)
                                changed = True
        for a in range(full):
            for b in range(full):
                if not ((rel[a] >> b) & 1):
                    for d in range(full):
                        if (a & d) == 0 and (b & d) == 0:
                            if ((rel[a | d] >> (b | d)) & 1) and not ((rel[d | b] >> d) & 1):
                                rel[a] = rel[a] | (1 << b)
                                changed = True
                                break
    return tuple(rel)


def swap_ac(m):
    b0 = m & 1
    b1 = (m >> 1) & 1
    b2 = (m >> 2) & 1
    b3 = (m >> 3) & 1
    return b2 | (b1 << 1) | (b0 << 2) | (b3 << 3)


def popcount(x):
    c = 0
    while x != 0:
        x = x & (x - 1)
        c = c + 1
    return c


def check_gqp_full(n, rel):
    full = 1 << n

    def le(x, y):
        return ((rel[x] >> y) & 1) == 1

    def lt(x, y):
        return le(x, y) and not le(y, x)

    def ll(x, y):
        return (not le(y, 0)) and le(x | y, y & (full - 1 - x))

    # Reflexive, transitive, antisymmetric
    for a in range(full):
        if not le(a, a):
            return False, "refl failed"
        for b in range(full):
            if le(a, b):
                if a != b and le(b, a):
                    return False, "antisym failed"
                for c in range(full):
                    if le(b, c) and not le(a, c):
                        return False, "trans failed"

    # def:qualprop (p-inc, p-big, p-small, p-sum)
    for a in range(full):
        if not le(0, a):
            return False, "p-inc failed"
        for b in range(full):
            if (a & b) == 0 and le(a, b) and le(a | b, a):
                if not le(b, 0):
                    return False, "p-sum failed"
            for d in range(full):
                if (a & d) == 0 and (b & d) == 0:
                    if le(a, b) and not le(a | d, b | d):
                        return False, "p-big failed"
                    if le(a | d, b | d) and not le(d | b, d) and not le(a, b):
                        return False, "p-small failed"

    # Standard g.q.p. and unique null event 0
    for a in range(1, full):
        if le(a, 0):
            return False, "nonempty null event"
        for b in range(full):
            if (a & b) == 0 and not lt(b, a | b):
                return False, "not standard"

    # Lemma le:all1 (items 2-6)
    for a in range(full):
        for b in range(full):
            if (a & b) == a and not le(a, b):
                return False, "all1.2 failed"
            if (a & b) == 0 and lt(0, a | b):
                if not (lt(a, a | b) or lt(b, a | b)):
                    return False, "all1.6 failed"
            for d in range(full):
                if (a & d) == 0 and (b & d) == 0:
                    if lt(a | d, b | d) and not lt(a, b):
                        return False, "all1.3 failed"
                    if lt(a, b) and lt(d, b | d) and not lt(a | d, b | d):
                        return False, "all1.4 failed"
            for ap in range(full):
                for bp in range(full):
                    if (a & b) == 0 and le(ap, a) and le(bp, b):
                        if not le(ap | bp, a | b):
                            return False, "all1.5 failed"

    # Lemma le:all2 (all 13 items)
    for a in range(full):
        for b in range(full):
            if ll(a, b) and not lt(a, b):
                return False, "all2.3 failed"
            for c in range(full):
                if (a & b) == a and ll(b, c) and not ll(a, c):
                    return False, "all2.1 failed"
                if ll(a, b) and (b & c) == b and not ll(a, c):
                    return False, "all2.2 failed"
                if ll(a, c) and (b & c) == b and not (ll(a, b) or ll(b, c)):
                    return False, "all2.4 failed"
                if ll(a, c) and (b & c) == 0 and not (ll(a, b) or ll(b, c)):
                    return False, "all2.5 failed"
                if ll(a, c) and not (ll(a, b) or ll(b, c)):
                    return False, "all2.6 failed"
                if ll(a, b) and ll(c, b) and not ll(a | c, b):
                    return False, "all2.8 failed"
                if ll(a, b | c) and not (ll(a, b) or ll(a, c)):
                    return False, "all2.9 failed"
            for d in range(full):
                if (a & d) == 0 and (b & d) == 0 and le(a | d, b | d):
                    if not (le(a, b) or ll(a, b | d)):
                        return False, "all2.10 failed"
                    if not (le(a, b) or ll(a | b, d)):
                        return False, "all2.11 failed"
                if (a & d) == 0 and le(a | d, b | d):
                    if not (le(a, b) or ll(a | b, d)):
                        return False, "all2.12 failed"
                for c in range(full):
                    if le(a, b) and ll(b, c) and le(c, d) and not ll(a, d):
                        return False, "all2.7 failed"
                    if (a & b) == 0 and le(a | b, c | d) and le(d, b):
                        if not (le(a, c) or ll(a | c, d)):
                            return False, "all2.13 failed"

    # (Q1)-(Q6) for Theorem the:comp 2-consequence preference structure
    def pref(d, x, y):
        return ll(d & x, d) or le(x & d, y & d)

    for d in range(full):
        for x in range(full):
            if not pref(d, x, x):
                return False, "Q1 refl failed"
            for y in range(full):
                if (x & d) == (y & d) and not (pref(d, x, y) and pref(d, y, x)):
                    return False, "Q2 failed"
                for z in range(full):
                    if pref(d, x, y) and pref(d, y, z) and not pref(d, x, z):
                        return False, "Q1 trans failed"
    for a in range(full):
        for b in range(full):
            if (a & b) != 0:
                continue
            for f in range(full):
                for g in range(full):
                    if pref(a, f, g) and pref(b, f, g) and pref(b, g, f):
                        if not pref(a | b, f, g):
                            return False, "Q3 failed"
                    if pref(a | b, f, g) and pref(b, f, g) and pref(b, g, f):
                        if not pref(a, f, g):
                            for h1 in range(full):
                                for h2 in range(full):
                                    if pref(a | b, h1, h2) != pref(b, h1, h2):
                                        return False, "Q4 failed"
    for a in range(full):
        if not pref(a, 0, full - 1):
            return False, "Q5a failed"
        if pref(a, full - 1, 0) != le(a, 0):
            return False, "Q5b failed"
    if pref(full - 1, full - 1, 0):
        return False, "Q6 failed"

    return True, "ok"


def check_prob_extension(weights):
    def wt(m):
        s = 0
        for i in range(4):
            if (m >> i) & 1:
                s = s + weights[i]
        return s

    for a in range(16):
        wa = wt(a)
        for b in range(16):
            if ((CL[a] >> b) & 1) and wa > wt(b):
                return False
    return True


def main():
    gens = ((1, 2), (4, 2), (3, 12), (6, 9))
    built = close_generators(4, gens)
    if built != CL:
        print("FAIL: CL does not match generator closure")
        return 1

    pair_count = 0
    for row in CL:
        pair_count = pair_count + popcount(row)
    if pair_count != 119:
        print("FAIL: unexpected pair count " + str(pair_count))
        return 1

    # Check a <-> c symmetry
    for a in range(16):
        for b in range(16):
            if ((CL[a] >> b) & 1) != ((CL[swap_ac(a)] >> swap_ac(b)) & 1):
                print("FAIL: a <-> c symmetry broken")
                return 1

    # Check {b} not <= {d}
    if (CL[2] >> 8) & 1:
        print("FAIL: expected {b} not <= {d}")
        return 1

    # Check all required memberships used in the 4-line proof of {b} <=_T {d}
    if not (((CL[6] >> 9) & 1) and ((CL[1] >> 8) & 1) and ((CL[4] >> 8) & 1)):
        print("FAIL: missing proof memberships {b,c}<={a,d}, {a}<={d}, {c}<={d}")
        return 1
    # Check disjointness conditions used in the proof
    if (1 & 8) != 0 or (4 & 8) != 0 or (2 & 4) != 0 or (8 & 4) != 0:
        print("FAIL: disjointness check failed")
        return 1

    # Full axiom / lemma / (Q1)-(Q6) check
    ok, msg = check_gqp_full(4, CL)
    if not ok:
        print("FAIL: " + msg)
        return 1

    # Check two distinct strictly positive additive probability extensions
    if not check_prob_extension((1, 1, 1, 1)):
        print("FAIL: (1,1,1,1) extension failed")
        return 1
    if not check_prob_extension((1, 2, 2, 3)):
        print("FAIL: (1,2,2,3) extension failed")
        return 1

    print("PASS (4-element standard partial-order g.q.p. CL: 119 pairs, a<->c sym, {b} not <= {d}, def:qualprop+le:all1+le:all2(13/13)+(Q1)-(Q6) all pass, 2 additive extensions, proof premises checked)")
    return 0


raise SystemExit(main())
