"""Exact pure-integer verifier refuting Parviainen (EJC 13, 2006, #R111) Thm 8 & Conj 7."""
import sys


def gen_perms(n):
    if n == 0:
        yield ()
        return
    used = [False] * (n + 1)
    cur = []

    def rec():
        if len(cur) == n:
            yield tuple(cur)
            return
        for x in range(1, n + 1):
            if not used[x]:
                used[x] = True
                cur.append(x)
                for p in rec():
                    yield p
                cur.pop()
                used[x] = False

    for p in rec():
        yield p


def cycle_form(pi, inc_order=False, max_first=False):
    n = len(pi)
    seen = [False] * n
    cycs = []
    for i in range(n):
        if not seen[i]:
            c = []
            cur = i
            while not seen[cur]:
                seen[cur] = True
                c.append(cur + 1)
                cur = pi[cur] - 1
            anchor = max(c) if max_first else min(c)
            idx = c.index(anchor)
            cycs.append(tuple(c[idx:] + c[:idx]))
    if inc_order:
        cycs.sort(key=lambda c: c[0])
    else:
        cycs.sort(key=lambda c: -c[0])
    return cycs


def reduce3(a, b, c):
    if a < b < c:
        return (1, 2, 3)
    if a < c < b:
        return (1, 3, 2)
    if b < a < c:
        return (2, 1, 3)
    if b < c < a:
        return (3, 1, 2)
    if c < a < b:
        return (2, 3, 1)
    return (3, 2, 1)


def count_between_within(cycs, kind, pat):
    k = len(cycs)
    cb = 0
    cw = 0
    if kind == 1:
        for a in range(k):
            ca = cycs[a]
            for b in range(a + 1, k):
                cc = cycs[b]
                for x in ca:
                    for j in range(len(cc) - 1):
                        if reduce3(x, cc[j], cc[j + 1]) == pat:
                            cb = cb + 1
            ln = len(ca)
            for i in range(ln):
                x = ca[i]
                for j in range(i + 1, ln - 1):
                    if reduce3(x, ca[j], ca[j + 1]) == pat:
                        cw = cw + 1
    else:
        for a in range(k):
            ca = cycs[a]
            for b in range(a + 1, k):
                cc = cycs[b]
                for i in range(len(ca) - 1):
                    x = ca[i]
                    y = ca[i + 1]
                    for z in cc:
                        if reduce3(x, y, z) == pat:
                            cb = cb + 1
            ln = len(ca)
            for i in range(ln - 1):
                x = ca[i]
                y = ca[i + 1]
                for j in range(i + 2, ln):
                    if reduce3(x, y, ca[j]) == pat:
                        cw = cw + 1
    return cb, cw


def biv_dist(n, kind, pat, inc_order=False, max_first=False):
    dist = {}
    for pi in gen_perms(n):
        cycs = cycle_form(pi, inc_order=inc_order, max_first=max_first)
        cb, cw = count_between_within(cycs, kind, pat)
        key = (cb + cw, len(cycs))
        dist[key] = dist.get(key, 0) + 1
    return dist


def univ_from_biv(d):
    u = {}
    for (cnt, _), val in d.items():
        u[cnt] = u.get(cnt, 0) + val
    return u


def verify_example2():
    # Parviainen p. 3 Example 2: C(pi) = (275368)(14) has 2 between, 2 within for 2-13
    cycs = [(2, 7, 5, 3, 6, 8), (1, 4)]
    cb, cw = count_between_within(cycs, 1, (2, 1, 3))
    if (cb, cw) != (2, 2):
        sys.exit("EX2_FAIL")
    # Also check permutation 47613852 gives this exact standard cycle form (Example 1, p. 2)
    if cycle_form((4, 7, 6, 1, 3, 8, 5, 2)) != cycs:
        sys.exit("EX1_FAIL")
    print(f"EXAMPLES_OK ex2_between={cb} ex2_within={cw}")


def verify_counterexample_n6():
    # Check n=1..5 agree on (3-12,3-12) vs (23-1,23-1)
    for n in range(1, 6):
        d312 = biv_dist(n, 1, (3, 1, 2))
        d231 = biv_dist(n, 2, (2, 3, 1))
        if d312 != d231:
            sys.exit(f"UNEXPECTED_DIFF_N{n}")
    # n=6: exact refutation over all 720 permutations
    d312 = biv_dist(6, 1, (3, 1, 2))
    d231 = biv_dist(6, 2, (2, 3, 1))
    tot312 = sum(d312.values())
    tot231 = sum(d231.values())
    if tot312 != 720 or tot231 != 720:
        sys.exit("COUNT_720_FAIL")
    keys = sorted(set(d312.keys()).union(d231.keys()))
    diffs = []
    for k in keys:
        v1 = d312.get(k, 0)
        v2 = d231.get(k, 0)
        if v1 != v2:
            diffs.append((k[0], k[1], v1, v2))
    expected_diffs = [
        (1, 2, 68, 67),
        (1, 3, 49, 50),
        (2, 2, 60, 63),
        (2, 3, 48, 45),
        (3, 2, 38, 35),
        (3, 3, 35, 38),
        (4, 2, 23, 24),
        (4, 3, 25, 24),
    ]
    if diffs != expected_diffs:
        sys.exit("DIFFS_MISMATCH")
    # Confirm univariate distributions still agree at n=6
    if univ_from_biv(d312) != univ_from_biv(d231):
        sys.exit("UNIV_MISMATCH")
    print(f"COUNTEREXAMPLE_N6_OK perms=720 diffs={len(diffs)} d12={d312[(1,2)]}v{d231[(1,2)]} d22={d312[(2,2)]}v{d231[(2,2)]} d32={d312[(3,2)]}v{d231[(3,2)]} d42={d312[(4,2)]}v{d231[(4,2)]}")


def verify_alt_conventions():
    counts = []
    for inc, mf in [(False, False), (True, False), (False, True), (True, True)]:
        d1 = biv_dist(6, 1, (3, 1, 2), inc_order=inc, max_first=mf)
        d2 = biv_dist(6, 2, (2, 3, 1), inc_order=inc, max_first=mf)
        nd = 0
        for k in set(d1.keys()).union(d2.keys()):
            if d1.get(k, 0) != d2.get(k, 0):
                nd = nd + 1
        if nd == 0:
            sys.exit("ALT_CONV_EQUAL")
        counts.append(nd)
    print(f"ALT_CONVENTIONS_OK std={counts[0]} min_inc={counts[1]} max_dec={counts[2]} max_inc={counts[3]}")


def verify_proof_bug_d_map():
    # Parviainen p. 9 proof of Theorem 8: C(pi) -> Chat(pi) -> standard cycle form D(pi)
    n4_fails = 0
    first = None
    for pi in gen_perms(4):
        c = cycle_form(pi)
        b1, w1 = count_between_within(c, 1, (3, 1, 2))
        c_hat = []
        for cyc in reversed(c):
            c_hat.append(tuple(5 - x for x in reversed(cyc)))
        d_cycs = []
        for cyc in c_hat:
            idx = cyc.index(min(cyc))
            d_cycs.append(cyc[idx:] + cyc[:idx])
        d_cycs.sort(key=lambda cyc: -cyc[0])
        b2, w2 = count_between_within(d_cycs, 2, (2, 3, 1))
        if b1 + w1 != b2 + w2:
            n4_fails = n4_fails + 1
            if first is None:
                first = (c, d_cycs, b1 + w1, b2 + w2)
    if n4_fails != 4 or first != ([(1, 2, 4, 3)], [(1, 3, 4, 2)], 0, 1):
        sys.exit("D_MAP_FAIL")
    print(f"DMAP_BUG_OK n4_fails={n4_fails} first_312=0 first_231=1")


def verify_theorem9_and_univariate():
    # Verify all 7 patterns of Theorem 9 at n=6: Pi(p, p) == Pi(p)
    thm9 = [
        (1, (2, 1, 3)),
        (2, (1, 3, 2)),
        (1, (1, 2, 3)),
        (2, (1, 2, 3)),
        (1, (1, 3, 2)),
        (2, (2, 3, 1)),
        (1, (3, 1, 2)),
    ]
    for kind, pat in thm9:
        uc = univ_from_biv(biv_dist(6, kind, pat))
        ul = {}
        for pi in gen_perms(6):
            cb, cw = count_between_within([pi], kind, pat)
            ul[cb + cw] = ul.get(cb + cw, 0) + 1
        if uc != ul:
            sys.exit("THM9_FAIL")
    # Verify Table 1 diagonal univariate equality: (1-32,1-32) ~ (3-12,3-12) ~ (23-1,23-1) at n=6
    u132 = univ_from_biv(biv_dist(6, 1, (1, 3, 2)))
    u312 = univ_from_biv(biv_dist(6, 1, (3, 1, 2)))
    u231 = univ_from_biv(biv_dist(6, 2, (2, 3, 1)))
    if not (u132 == u312 == u231):
        sys.exit("DIAG_UNIV_FAIL")
    print("THM9_N6_OK patterns=7 diag_univ_equal=True")


def verify_negative_check_flattening():
    # Check that reversing+complementing the raw flattened word DOES map 3-12 to 23-1
    # (confirming the bug is specifically re-standardizing cycles, not our pattern counter)
    for pi in gen_perms(5):
        cycs = cycle_form(pi)
        flat = []
        for c in cycs:
            flat.extend(c)
        rc = tuple(6 - x for x in reversed(flat))
        b1, w1 = count_between_within([tuple(flat)], 1, (3, 1, 2))
        b2, w2 = count_between_within([rc], 2, (2, 3, 1))
        if b1 + w1 != b2 + w2:
            sys.exit("RC_FLAT_FAIL")
    print("RC_FLAT_SANITY_OK n5_perms=120")


def main():
    verify_example2()
    verify_counterexample_n6()
    verify_alt_conventions()
    verify_proof_bug_d_map()
    verify_theorem9_and_univariate()
    verify_negative_check_flattening()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
