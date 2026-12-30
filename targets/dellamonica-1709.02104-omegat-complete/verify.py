"""Exact (zero-float) sanity checks for PROOF.md.

Verifies:
1. CCA A for L_0: validity, determinism, trace behavior on L_0 / non-L_0 / x_j=0 /
   terminating-b words under both formal (v_i=n, v_{i+1}=0) and check-only rules.
2. Lemma 3 chunk-lifting formula (including empty chunks L_m = 0) and exact
   fiber-size identity |tilde_rho^{-1}(q)| = |rho^{-1}(m)|.
3. Greedy disjoint protection and bottom-up inflation on three representative
   T-regular expressions, checking preservation of protected T-exponents,
   {b, c}-skeleton, and x'_j + y'_j >= j.
"""

from collections import Counter


# --- 1. CCA A verification ---

SIGMA = ("a", "b", "c")
STATES = ("q0", "q1")
S0 = "q0"
N_COUNTERS = 1
DELTA = [
    ("q0", "a", "q0", (1, "inc")),
    ("q0", "c", "q1", (1, "no_op")),
    ("q1", "a", "q1", (1, "inc")),
    ("q1", "b", "q0", (1, "check")),
]


def simulate_cca(word: str):
    """Run deterministic epsilon-free CCA A on finite prefix `word`.

    Returns (blocked, final_state, counter, formal_resets, check_resets), where:
    - formal_resets records v_i whenever v_i = n and v_{i+1} = 0 (automata.tex:60)
    - check_resets records v_i whenever op == 'check'.
    """
    trans = {}
    for s, sym, s2, (k, op) in DELTA:
        assert s in STATES and s2 in STATES
        assert sym in SIGMA
        assert 1 <= k <= N_COUNTERS
        assert op in ("no_op", "inc", "check")
        if op == "no_op":
            assert k == 1
        assert (s, sym) not in trans, f"nondeterministic at {(s, sym)}"
        trans[(s, sym)] = (s2, op)

    s = S0
    v = 0
    formal = []
    checks = []
    for ch in word:
        if (s, ch) not in trans:
            return True, s, v, formal, checks
        s2, op = trans[(s, ch)]
        if op == "no_op":
            v2 = v
        elif op == "inc":
            v2 = v + 1
        else:
            v2 = 0
        if v2 == 0:
            formal.append(v)
        if op == "check":
            checks.append(v)
        s, v = s2, v2
    return False, s, v, formal, checks


def check_cca():
    # Blocked prefixes outside (a* c a* b)^* (a^* (c a^*)?)
    for bad in ("b", "ab", "cc", "acc", "acbb", "acabab", "acabacc"):
        blocked, *_ = simulate_cca(bad)
        assert blocked, f"expected block on {bad}"

    # Words with x_j = 0 infinitely often, y_j = j (so formal gets many 0s, checks get 1,2,...)
    w_zero_x = "".join(f"c{'a' * j}b" for j in range(1, 30))
    blocked, s, v, formal, checks = simulate_cca(w_zero_x)
    assert not blocked and s == "q0" and v == 0
    assert checks == list(range(1, 30))
    assert [n for n in formal if n >= 1] == checks
    assert formal.count(0) == 29  # from c-steps with x_j = 0

    # Words in (a* c a* b)* a^* c a^*: no resets after final b
    prefix = "aacab" + "c" + "a" * 50
    blocked, s, v, formal, checks = simulate_cca(prefix)
    assert not blocked and s == "q1" and v == 50
    assert checks == [3] and formal == [3, 0]

    # Diagonal word blocks (x_j, y_j)
    pairs = []
    for m in range(1, 12):
        for k in range(1, m + 1):
            pairs.append((k, k))
    w_diag = "".join(f"{'a' * x}c{'a' * y}b" for x, y in pairs)
    blocked, s, v, formal, checks = simulate_cca(w_diag)
    assert not blocked and s == "q0" and v == 0
    assert checks == [x + y for x, y in pairs]
    assert [n for n in formal if n >= 1] == [x + y for x, y in pairs]


# --- 2. Lemma 3 chunk-lifting verification ---

def check_reindexing():
    # Finite truncation: u_1..u_Q partitioned by f(0)=1 <= f(1) <= ... <= f(M)=Q+1
    # Map rho: {1..I} -> {1..M}
    cases = [
        ([0, 2, 0, 1, 3, 0, 2], [2, 2, 5, 1, 4, 7, 3, 5, 7, 7]),  # misses chunk 6, empty chunks 1,3,6
        ([1, 1, 1, 1, 1], [3, 2, 3, 4, 5]),  # point substitution rho(1)=3
        ([0, 0, 3, 0, 2], [1, 2, 3, 3, 3, 4, 5]),  # monotone stuttering
        ([2, 3, 1, 4], [1, 1, 2, 3, 4]),  # duplicate index 1
    ]
    for lengths, rho in cases:
        M = len(lengths)
        f = [1]
        for L in lengths:
            f.append(f[-1] + L)
        Q = f[-1] - 1
        u = [f"u{q}" for q in range(1, Q + 1)]
        chunks = [list(range(f[m - 1], f[m])) for m in range(1, M + 1)]
        s = ["".join(u[q - 1] for q in C) for C in chunks]

        f_tilde = [1]
        rho_tilde = []
        for r in rho:
            L_r = lengths[r - 1]
            f_tilde.append(f_tilde[-1] + L_r)
            for d in range(L_r):
                rho_tilde.append(f[r - 1] + d)

        # Verify fiber identity |rho_tilde^{-1}(q)| == |rho^{-1}(m)|
        rho_cnt = Counter(rho)
        rt_cnt = Counter(rho_tilde)
        for m in range(1, M + 1):
            for q in chunks[m - 1]:
                assert rt_cnt[q] == rho_cnt[m]

        # Verify reconstructed chunks equal s[rho[i]]
        u_tilde = [u[q - 1] for q in rho_tilde]
        for i, r in enumerate(rho, start=1):
            got = "".join(u_tilde[q - 1] for q in range(f_tilde[i - 1], f_tilde[i]))
            assert got == s[r - 1]


# --- 3. Greedy protection & bottom-up inflation on concrete expressions ---

def greedy_protect(exps_by_tau, supp_by_tau, target_count=3):
    """Finite prefix simulation of §3.5 greedy protection."""
    P = {tau: set() for tau in exps_by_tau}
    F = set()
    # Collect exponents occurring at least target_count times in each tau
    occ = {}
    for tau, exps in exps_by_tau.items():
        by_n = {}
        for t, n in enumerate(exps, start=1):
            by_n.setdefault(n, []).append(t)
        occ[tau] = by_n
    distinct_ns = sorted({n for by_n in occ.values() for n in by_n})
    # Round-robin across (tau, n)
    for m in range(target_count):
        for n in distinct_ns:
            for tau in sorted(exps_by_tau):
                cands = occ[tau].get(n, [])
                for t in cands:
                    if t in P[tau]:
                        continue
                    sup = supp_by_tau[tau].get(t, set())
                    if sup.isdisjoint(F):
                        P[tau].add(t)
                        F |= sup
                        break
    return P


def proj_bc(w: str) -> str:
    return "".join(ch for ch in w if ch in ("b", "c"))


def parse_blocks(w: str):
    """Parse word in (a* c a* b)* into list of (x_j, y_j)."""
    res = []
    i = 0
    n = len(w)
    while i < n:
        x = 0
        while i < n and w[i] == "a":
            x += 1
            i += 1
        assert i < n and w[i] == "c"
        i += 1
        y = 0
        while i < n and w[i] == "a":
            y += 1
            i += 1
        assert i < n and w[i] == "b"
        i += 1
        res.append((x, y))
    return res


def check_example_nested_plus_T():
    """e = (a + c a^T b)^T: tau_L = outer T, tau_R = inner a^T."""
    # Construct J blocks: k_j in {1, 2, 3} repeating cyclically
    J = 120
    ks = [1 + ((j - 1) % 3) for j in range(1, J + 1)]
    # Items of child (a + c a^T b): for each j, k_j copies of 'a', then one ('c', j, 'b')
    # Outer T groups 1..3 consecutive blocks per chunk so exponents vary cyclically.
    items = []  # list of ('a', j) or ('R', j)
    for j, k in enumerate(ks, start=1):
        for _ in range(k):
            items.append(("a", j))
        items.append(("R", j))

    # Partition items into outer chunks of sizes cycling [4, 6, 8]
    outer_chunks = []
    idx = 0
    pat = [4, 6, 8]
    pi = 0
    while idx < len(items):
        sz = min(pat[pi % len(pat)], len(items) - idx)
        outer_chunks.append(list(range(idx + 1, idx + sz + 1)))
        idx += sz
        pi += 1
    outer_exps = [len(C) for C in outer_chunks]
    inner_exps = list(ks)

    # Pick witness r_L(j) = first 'a' of block j; r_R(j) = first 'a' of inner chunk j
    item_to_chunk = {}
    for t, C in enumerate(outer_chunks, start=1):
        for r in C:
            item_to_chunk[r] = t
    wit_L = {}
    for r, (kind, j) in enumerate(items, start=1):
        if kind == "a" and j not in wit_L:
            wit_L[j] = (item_to_chunk[r], r)
    wit_R = {j: (j, 1) for j in range(1, J + 1)}

    supp = {"L": {}, "R": {}}
    for j in range(1, J + 1):
        tL, _ = wit_L[j]
        supp["L"].setdefault(tL, set()).add(j)
        tR, _ = wit_R[j]
        supp["R"].setdefault(tR, set()).add(j)

    P = greedy_protect({"L": outer_exps, "R": inner_exps}, supp, target_count=3)
    SL = set().union(*(supp["L"].get(t, set()) for t in P["L"]))
    SR = set().union(*(supp["R"].get(t, set()) for t in P["R"]))
    assert SL.isdisjoint(SR)
    # Check protected exponents cover at least 3 distinct values >= 2 times each
    assert sum(1 for c in Counter(outer_exps[t - 1] for t in P["L"]).values() if c >= 2) >= 3
    assert sum(1 for c in Counter(inner_exps[t - 1] for t in P["R"]).values() if c >= 2) >= 3

    mult_L = {r: 1 for r in range(1, len(items) + 1)}
    mult_R_chunk = {j: ks[j - 1] for j in range(1, J + 1)}
    for j in range(1, J + 1):
        if j not in SL:
            tL, rL = wit_L[j]
            assert tL not in P["L"]
            mult_L[rL] = j
        else:
            assert j not in SR
            tR, _ = wit_R[j]
            assert tR not in P["R"]
            mult_R_chunk[j] = (ks[j - 1] - 1) + j

    # Check protected exponents unchanged
    for t in P["L"]:
        assert sum(mult_L[r] for r in outer_chunks[t - 1]) == outer_exps[t - 1]
    for t in P["R"]:
        assert mult_R_chunk[t] == inner_exps[t - 1]

    # Bottom-up emitted word
    parts = []
    for C in outer_chunks:
        for r in C:
            kind, j = items[r - 1]
            if kind == "a":
                parts.append("a" * mult_L[r])
            else:
                assert mult_L[r] == 1
                parts.append("c" + ("a" * mult_R_chunk[j]) + "b")
    w_prime = "".join(parts)
    w_orig = "".join(f"{'a' * k}c{'a' * k}b" for k in ks)
    assert proj_bc(w_prime) == proj_bc(w_orig)
    blocks = parse_blocks(w_prime)
    assert len(blocks) == J
    for j, (xp, yp) in enumerate(blocks, start=1):
        assert xp >= ks[j - 1] and yp >= ks[j - 1]
        assert xp + yp >= j


def check_example_parallel_T():
    """e = a^T c a^T b: two independent T-nodes at parities 0 (L) and 1 (R)."""
    J = 80
    ks = [1 + ((j - 1) % 4) for j in range(1, J + 1)]
    exps = {"L": list(ks), "R": list(ks)}
    supp = {
        "L": {j: {j} for j in range(1, J + 1)},
        "R": {j: {j} for j in range(1, J + 1)},
    }
    P = greedy_protect(exps, supp, target_count=3)
    SL = set().union(*(supp["L"][t] for t in P["L"]))
    SR = set().union(*(supp["R"][t] for t in P["R"]))
    assert SL.isdisjoint(SR)
    assert len(P["L"]) == 12 and len(P["R"]) == 12

    x_p, y_p = list(ks), list(ks)
    for j in range(1, J + 1):
        if j not in SL:
            assert j not in P["L"]
            x_p[j - 1] = (ks[j - 1] - 1) + j
        else:
            assert j not in P["R"]
            y_p[j - 1] = (ks[j - 1] - 1) + j
    for t in P["L"]:
        assert x_p[t - 1] == ks[t - 1]
    for t in P["R"]:
        assert y_p[t - 1] == ks[t - 1]
    w_prime = "".join(f"{'a' * x}c{'a' * y}b" for x, y in zip(x_p, y_p))
    w_orig = "".join(f"{'a' * k}c{'a' * k}b" for k in ks)
    assert proj_bc(w_prime) == proj_bc(w_orig)
    assert all(xp + yp >= j for j, (xp, yp) in enumerate(parse_blocks(w_prime), start=1))


def check_example_shifted_T():
    """e = a^T c (a + b a^T c)^T a^T b: tests 4 T-nodes (L1, L2, R_in, R_end), nested L inside R-shift."""
    # 30 outer iterations, each emitting 3 blocks: (L1) c (a* b L2 c)^2 (R_end) b.
    # Use gcd(3, 4) = 1 so L1, L2, R_in, R_end each exhibit multiple distinct exponents.
    J = 90
    ks = [2 + ((j - 1) % 4) for j in range(1, J + 1)]
    # Inner T chunk for outer iteration i (1..30) has items:
    #   (k_{3i-2} copies of 'a'), ('b', 3i-1, 'c'), (k_{3i-1} copies of 'a'), ('b', 3i, 'c')
    inner_chunks = []
    inner_items = []
    for i in range(1, 31):
        j1, j2, j3 = 3 * i - 2, 3 * i - 1, 3 * i
        start = len(inner_items) + 1
        for _ in range(ks[j1 - 1]):
            inner_items.append(("aR", j1))
        inner_items.append(("bLc", j2))
        for _ in range(ks[j2 - 1]):
            inner_items.append(("aR", j2))
        inner_items.append(("bLc", j3))
        end = len(inner_items)
        inner_chunks.append(list(range(start, end + 1)))

    item_to_ichunk = {
        r: t for t, C in enumerate(inner_chunks, start=1) for r in C
    }
    wit_R_in = {}
    for r, (kind, j) in enumerate(inner_items, start=1):
        if kind == "aR" and j not in wit_R_in:
            wit_R_in[j] = (item_to_ichunk[r], r)

    exps = {
        "L1": [ks[3 * i - 3] for i in range(1, 31)],
        "L2": [ks[j - 1] for i in range(1, 31) for j in (3 * i - 1, 3 * i)],
        "R_in": [len(C) for C in inner_chunks],
        "R_end": [ks[3 * i - 1] for i in range(1, 31)],
    }
    supp = {tau: {} for tau in exps}
    for i in range(1, 31):
        j1, j2, j3 = 3 * i - 2, 3 * i - 1, 3 * i
        supp["L1"][i] = {j1}
        supp["L2"][2 * i - 1] = {j2}
        supp["L2"][2 * i] = {j3}
        supp["R_in"].setdefault(i, set()).update({j1, j2})
        supp["R_end"][i] = {j3}

    P = greedy_protect(exps, supp, target_count=3)
    SL = set().union(
        *(supp["L1"][t] for t in P["L1"]),
        *(supp["L2"][t] for t in P["L2"]),
    )
    SR = set().union(
        *(supp["R_in"][t] for t in P["R_in"]),
        *(supp["R_end"][t] for t in P["R_end"]),
    )
    assert SL.isdisjoint(SR)

    L1_val = list(exps["L1"])
    L2_val = {}
    for i in range(1, 31):
        L2_val[3 * i - 1] = ks[3 * i - 2]
        L2_val[3 * i] = ks[3 * i - 1]
    R_end_val = list(exps["R_end"])
    mult_Rin = {r: 1 for r in range(1, len(inner_items) + 1)}

    for j in range(1, J + 1):
        i = (j - 1) // 3 + 1
        rem = (j - 1) % 3
        if j not in SL:
            if rem == 0:
                assert i not in P["L1"]
                L1_val[i - 1] = (ks[j - 1] - 1) + j
            else:
                t_l2 = 2 * i - 1 if rem == 1 else 2 * i
                assert t_l2 not in P["L2"]
                L2_val[j] = (ks[j - 1] - 1) + j
        else:
            assert j not in SR
            if rem in (0, 1):
                t_r, r_r = wit_R_in[j]
                assert t_r not in P["R_in"]
                mult_Rin[r_r] = j
            else:
                assert i not in P["R_end"]
                R_end_val[i - 1] = (ks[j - 1] - 1) + j

    # Protected exponents preserved
    for t in P["L1"]:
        assert L1_val[t - 1] == exps["L1"][t - 1]
    l2_jobs = [j for i in range(1, 31) for j in (3 * i - 1, 3 * i)]
    for t in P["L2"]:
        assert L2_val[l2_jobs[t - 1]] == exps["L2"][t - 1]
    for t in P["R_end"]:
        assert R_end_val[t - 1] == exps["R_end"][t - 1]
    for t in P["R_in"]:
        assert sum(mult_Rin[r] for r in inner_chunks[t - 1]) == exps["R_in"][t - 1]

    # Bottom-up emitted word
    parts = []
    for i in range(1, 31):
        parts.append("a" * L1_val[i - 1] + "c")
        for r in inner_chunks[i - 1]:
            kind, j = inner_items[r - 1]
            if kind == "aR":
                parts.append("a" * mult_Rin[r])
            else:
                assert mult_Rin[r] == 1
                parts.append("b" + "a" * L2_val[j] + "c")
        parts.append("a" * R_end_val[i - 1] + "b")
    w_prime = "".join(parts)
    w_orig = "".join(f"{'a' * k}c{'a' * k}b" for k in ks)
    assert proj_bc(w_prime) == proj_bc(w_orig)
    blocks = parse_blocks(w_prime)
    assert len(blocks) == J
    assert all(xp + yp >= j for j, (xp, yp) in enumerate(blocks, start=1))


def main():
    check_cca()
    check_reindexing()
    check_example_parallel_T()
    check_example_nested_plus_T()
    check_example_shifted_T()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
