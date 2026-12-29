#!/usr/bin/env python3
"""Exact zero-float, zero-division verifier for schwerdtfeger-1510.06700-nc-cpss-conp."""

from itertools import product


def components(S, n):
    Sset = set(S)
    seen = set()
    out = []
    for v in sorted(Sset):
        if v in seen:
            continue
        stack = [v]
        seen.add(v)
        comp = []
        while stack:
            u = stack.pop()
            comp.append(u)
            for i in range(n):
                w = list(u)
                w[i] = 1 - w[i]
                w = tuple(w)
                if w in Sset and w not in seen:
                    seen.add(w)
                    stack.append(w)
        out.append(sorted(comp))
    return out


def closed_maj(C, n):
    S = set(C)
    return all(
        tuple(1 if (a[i] + b[i] + c[i]) >= 2 else 0 for i in range(n)) in S
        for a in C for b in C for c in C
    )


def closed_and(C, n):
    S = set(C)
    return all(tuple(a[i] & b[i] for i in range(n)) in S for a in C for b in C)


def closed_or(C, n):
    S = set(C)
    return all(tuple(a[i] | b[i] for i in range(n)) in S for a in C for b in C)


def closed_aff(C, n):
    S = set(C)
    return all(tuple(a[i] ^ b[i] ^ c[i] for i in range(n)) in S for a in C for b in C for c in C)


def partitions_1idx(n):
    if n == 0:
        yield []
        return
    for p in partitions_1idx(n - 1):
        for i in range(len(p)):
            yield p[:i] + [p[i] + [n]] + p[i + 1 :]
        yield p + [[n]]


def id_minor(R, p):
    m = len(p)
    res = set()
    for t in R:
        if all(len({t[c - 1] for c in blk}) == 1 for blk in p):
            res.add(tuple(t[blk[0] - 1] for blk in p))
    return sorted(res), m


def reduce_psi_to_phi(psi_clauses, n_x):
    """Variables of phi: 0=T, 1=F, 2=z0, 3..3+n_x-1 = x_i."""
    phi = [(1, 0, 1), (0, 1, 2)]
    for i in range(n_x):
        phi.append((1, 3 + i, 0))

    def map_arg(arg):
        if arg == "T":
            return 0
        if arg == "F":
            return 1
        return 3 + arg

    for cl in psi_clauses:
        phi.append(tuple(map_arg(a) for a in cl))
    return phi, 3 + n_x


def check_instance(rel, name, psi_clauses, n_x, dual=False):
    sols_psi = set()
    for xv in product((0, 1), repeat=n_x):
        env = {"T": 1, "F": 0}
        for i in range(n_x):
            env[i] = xv[i]
        if all((env[a], env[b], env[c]) in rel for a, b, c in psi_clauses):
            sols_psi.add(xv)

    phi, N = reduce_psi_to_phi(psi_clauses, n_x)
    if dual:
        # In the dual formula, flip roles of 0 and 1 via complementation
        # (equivalently map every tuple of rel via bit-flip)
        target_rel = {(1 - a, 1 - b, 1 - c) for a, b, c in rel}
        sols_phi = {
            v for v in product((0, 1), repeat=N)
            if all((v[a], v[b], v[c]) in target_rel for a, b, c in phi)
        }
        expected = {(0,) * N} | {(0, 1, 1) + xv for xv in ({tuple(1 - b for b in x) for x in sols_psi})}
        anchor = (0,) * N
        # Verify anchor is isolated (Hamming distance >= 2 from every other solution)
        for v in sols_phi:
            if v != anchor:
                dist = sum(1 for i in range(N) if v[i] != anchor[i])
                assert dist >= 2
        assert sols_phi == expected, (name, sols_phi, expected)
    else:
        sols_phi = {
            v for v in product((0, 1), repeat=N)
            if all((v[a], v[b], v[c]) in rel for a, b, c in phi)
        }
        expected = {(1,) * N} | {(1, 0, 0) + xv for xv in sols_psi}
        anchor = (1,) * N
        for v in sols_phi:
            if v != anchor:
                dist = sum(1 for i in range(N) if v[i] != anchor[i])
                assert dist >= 2
        assert sols_phi == expected, (name, sols_phi, expected)

    comps_phi = components(sols_phi, N)
    is_conn = len(comps_phi) <= 1
    assert is_conn == (len(sols_psi) == 0), (name, len(sols_psi), len(comps_phi))
    return len(sols_psi), len(sols_phi), len(comps_phi)


def main():
    print("=== Suite 1: Classify R = (x v y v z) & (~x v ~y v z) & (~x v y v ~z) ===")
    R = {
        (x, y, z)
        for x, y, z in product((0, 1), repeat=3)
        if (x or y or z) and ((not x) or (not y) or z) and ((not x) or y or (not z))
    }
    assert R == {(0, 0, 1), (0, 1, 0), (0, 1, 1), (1, 0, 0), (1, 1, 1)}
    assert (1, 1, 1) in R and (0, 0, 0) not in R
    # Check all 5 partitions of {1, 2, 3}: all componentwise bijunctive
    parts = list(partitions_1idx(3))
    assert len(parts) == 5
    for p in parts:
        Rm, m = id_minor(R, p)
        cm = components(Rm, m)
        assert all(closed_maj(c, m) for c in cm), (p, Rm)
        print(f"  minor {p}: {Rm}, comps={cm} (all bijunctive)")
    # Check explicit component formula for R's connected component C_0
    c0_formula = {
        (x, y, z)
        for x, y, z in product((0, 1), repeat=3)
        if (y or z) and ((not x) or z) and ((not x) or y)
    }
    assert components(R, 3) == [sorted(c0_formula), [(1, 0, 0)]]
    # Check explicit Schaefer failures
    assert not closed_and(R, 3) and (0, 0, 0) not in R
    assert (0 & 1, 1 & 0, 1 & 0) == (0, 0, 0)
    assert not closed_or(R, 3) and (1, 1, 0) not in R
    assert (0 | 1, 1 | 0, 0 | 0) == (1, 1, 0)
    assert not closed_maj(R, 3) and (0, 0, 0) not in R
    assert tuple(1 if ((0, 0, 1)[i] + (0, 1, 0)[i] + (1, 0, 0)[i]) >= 2 else 0 for i in range(3)) == (0, 0, 0)
    assert not closed_aff(R, 3) and (0, 0, 0) not in R
    assert ((0 ^ 0 ^ 0), (0 ^ 1 ^ 1), (1 ^ 0 ^ 1)) == (0, 0, 0)
    # Check exact forced equalities used in reduction
    assert sorted(t for t in R if t[0] == t[2]) == [(0, 1, 0), (1, 1, 1)]
    assert sorted(t for t in R if t[0] == 1) == [(1, 0, 0), (1, 1, 1)]
    assert sorted(t for t in R if t[0] == 0 and t[2] == 1) == [(0, 0, 1), (0, 1, 1)]
    assert sorted(t for t in R if t[0] == 1 and t[2] == 1) == [(1, 1, 1)]
    print("  -> R is 1-valid, non-0-valid, safely comp. bijunctive (nc-CPSS), NOT Schaefer.")

    print("\n=== Suite 2: Verify exact reduction Sat_C({R}) <=_m^p ~Conn({R}) ===")
    instances = [
        ("n=0 UNSAT", [("F", "F", "F")], 0),
        ("n=0 SAT", [("F", "T", "F"), ("T", "F", "F")], 0),
        ("m=0 SAT", [], 2),
        ("UNSAT 1-var", [("F", 0, 0), ("T", 0, "F")], 1),
        ("UNSAT 2-var", [(0, "F", 1), ("T", 0, 1), ("F", 0, 0)], 2),
        ("SAT 1-sol", [("F", 0, 1), ("T", 0, 1)], 2),
        ("SAT multi-sol", [(0, 1, "F"), ("F", 0, 1)], 2),
        ("SAT 3-var repeated", [(0, 0, 1), (1, "F", 2), (2, 1, 0)], 3),
        ("UNSAT 3-var chain", [(0, "F", 1), (1, "F", 2), (2, "F", 0)], 3),
    ]
    # Add 40 deterministic pseudorandom CNF_C({R}) formulas (n_x in {2, 3, 4})
    seed = 28722851
    def nxt():
        nonlocal seed
        seed = (1103515245 * seed + 12345) & 0x7FFFFFFF
        return seed

    for idx in range(40):
        n_x = 2 + (nxt() % 3)
        syms = ["F", "T"] + list(range(n_x))
        m_c = 1 + (nxt() % 6)
        cls = [tuple(syms[nxt() % len(syms)] for _ in range(3)) for _ in range(m_c)]
        instances.append((f"rand_{idx}", cls, n_x))

    sat_cnt = 0
    unsat_cnt = 0
    for name, cls, n_x in instances:
        ns, np_, nc = check_instance(R, name, cls, n_x, dual=False)
        if ns == 0:
            unsat_cnt += 1
        else:
            sat_cnt += 1
        if not name.startswith("rand_"):
            print(f"  {name}: |Sol(psi)|={ns}, |Sol(phi)|={np_}, #comps(phi)={nc}")
    print(f"  -> All {len(instances)} instances PASS ({sat_cnt} SAT, {unsat_cnt} UNSAT).")

    print("\n=== Suite 3: Verify 0-valid dual R_bar = {000, 011, 100, 101, 110} ===")
    R_bar = {(1 - a, 1 - b, 1 - c) for a, b, c in R}
    assert R_bar == {(0, 0, 0), (0, 1, 1), (1, 0, 0), (1, 0, 1), (1, 1, 0)}
    assert (0, 0, 0) in R_bar and (1, 1, 1) not in R_bar
    for p in parts:
        Rm, m = id_minor(R_bar, p)
        assert all(closed_maj(c, m) for c in components(Rm, m))
    assert not (closed_and(R_bar, 3) or closed_or(R_bar, 3) or closed_maj(R_bar, 3) or closed_aff(R_bar, 3))
    for name, cls, n_x in instances[:12]:
        check_instance(R, f"dual_{name}", cls, n_x, dual=True)
    print("  -> R_bar dual classification & 12 reduction checks PASS.")

    print("\nALL SUITES PASSED.")


if __name__ == "__main__":
    main()
