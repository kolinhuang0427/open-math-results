"""Exact zero-float verifier for schwerdtfeger-1312.4524-non-schaefer-cps.

Checks every finite claim, base case, explicit non-CPS witness, and structural
expressibility gadget used in PROOF.md. Prints PASS iff every check succeeds.
No floating-point operations or external dependencies are used.
"""

from collections import deque
from itertools import permutations, product


# --- Hypercube & relation primitives (bit i = coordinate i) ---

def is_connected(sols, n):
    """Return True iff the subgraph of Q_n induced by sols is connected."""
    if len(sols) <= 1:
        return True
    sols_set = set(sols)
    start = next(iter(sols_set))
    seen = {start}
    q = deque([start])
    while q:
        u = q.popleft()
        for i in range(n):
            v = u ^ (1 << i)
            if v in sols_set and v not in seen:
                seen.add(v)
                q.append(v)
    return len(seen) == len(sols_set)


def components(R, n):
    """Return list of connected components of G(R) in Q_n."""
    R_set = set(R)
    seen = set()
    comps = []
    for v in sorted(R_set):
        if v in seen:
            continue
        q = deque([v])
        seen.add(v)
        comp = {v}
        while q:
            u = q.popleft()
            for i in range(n):
                w = u ^ (1 << i)
                if w in R_set and w not in seen:
                    seen.add(w)
                    comp.add(w)
                    q.append(w)
        comps.append(comp)
    return comps


def is_ihsb_minus(R):
    """Closed under f(a, b, c) = a & (b | c)."""
    R_set = set(R)
    for a in R_set:
        for b in R_set:
            for c in R_set:
                if (a & (b | c)) not in R_set:
                    return False
    return True


def is_comp_ihsb_minus(R, n):
    return all(is_ihsb_minus(c) for c in components(R, n))


def is_or_free(R, n):
    """True iff {01, 10, 11} cannot be obtained by substituting constants."""
    R_set = set(R)
    for i in range(n):
        for j in range(i + 1, n):
            other = [k for k in range(n) if k != i and k != j]
            for c in range(1 << len(other)):
                base = 0
                for idx, k in enumerate(other):
                    if (c >> idx) & 1:
                        base |= 1 << k
                has00 = base in R_set
                has01 = (base | (1 << j)) in R_set
                has10 = (base | (1 << i)) in R_set
                has11 = (base | (1 << i) | (1 << j)) in R_set
                if (not has00) and has01 and has10 and has11:
                    return False
    return True


def set_partitions(items):
    if not items:
        yield []
        return
    first = items[0]
    for p in set_partitions(items[1:]):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p


def var_identifications(R, n):
    """Yield (R', m) for every relation obtained from R by identifying variables."""
    R_set = set(R)
    for part in set_partitions(list(range(n))):
        m = len(part)
        R2 = set()
        for t in R_set:
            ok = True
            val = 0
            for gi, grp in enumerate(part):
                b = (t >> grp[0]) & 1
                for k in grp[1:]:
                    if ((t >> k) & 1) != b:
                        ok = False
                        break
                if not ok:
                    break
                val |= b << gi
            if ok:
                R2.add(val)
        yield R2, m


def is_safely_or_free(R, n):
    return all((not R2) or is_or_free(R2, m) for R2, m in var_identifications(R, n))


def is_safely_comp_ihsb_minus(R, n):
    return all((not R2) or is_comp_ihsb_minus(R2, m) for R2, m in var_identifications(R, n))


def canon_perm(R, n):
    """Canonical tuple representation under coordinate permutations only."""
    return min(
        tuple(sorted(sum(((v >> p[i]) & 1) << i for i in range(n)) for v in R))
        for p in permutations(range(n))
    )


def bits_to_set(strs):
    """Convert iterable of bitstrings 'b_0 b_1 ... b_{n-1}' to integer set."""
    out = set()
    for s in strs:
        v = 0
        for i, ch in enumerate(s):
            if ch == "1":
                v |= 1 << i
        out.add(v)
    return out


# --- The 5 canonical 3-ary forbidden relations B1..B5 ---

B_STRS = {
    "B1": ["000", "001", "010", "101", "110"],
    "B2": ["000", "001", "010", "101", "111"],
    "B3": ["000", "001", "010", "011", "100", "111"],
    "B4": ["000", "001", "010", "011", "101", "110"],
    "B5": ["000", "001", "010", "011", "100", "101", "111"],
}
B = {k: bits_to_set(v) for k, v in B_STRS.items()}
B_CANONS = {canon_perm(v, 3): k for k, v in B.items()}


def is_non_cps(constraints, nvars):
    """Return True iff the CNF_C formula given by constraints refutes CPS.

    Each element of constraints is (args_tuple, rel_set), where each entry in
    args_tuple is either an int variable index in 0..nvars-1 or a string '0'/'1'.
    """
    sols = set()
    for m in range(1 << nvars):
        ok = True
        for args, rel in constraints:
            val = 0
            for i, a in enumerate(args):
                b = int(a) if isinstance(a, str) else ((m >> a) & 1)
                val |= b << i
            if val not in rel:
                ok = False
                break
        if ok:
            sols.add(m)
    if len(sols) < 2 or is_connected(sols, nvars):
        return False, len(sols), []
    proj_info = []
    for args, _ in constraints:
        uvm = []
        for a in args:
            if not isinstance(a, str) and a not in uvm:
                uvm.append(a)
        proj = set()
        for m in sols:
            val = 0
            for idx, v in enumerate(uvm):
                val |= ((m >> v) & 1) << idx
            proj.add(val)
        conn = is_connected(proj, len(uvm))
        proj_info.append((tuple(uvm), len(proj), conn))
        if not conn:
            return False, len(sols), proj_info
    return True, len(sols), proj_info


def check_structural_expr(target_rel, k, full_sols, total_vars):
    """Verify full_sols on 0..total_vars-1 structurally expresses target_rel on 0..k-1."""
    mask_x = (1 << k) - 1
    fibers = {}
    for m in full_sols:
        a = m & mask_x
        w = m >> k
        fibers.setdefault(a, set()).add(w)
    # Condition 1: exact projection
    if set(fibers.keys()) != set(target_rel):
        return False, "projection mismatch"
    # Condition 2: connected fibers
    ny = total_vars - k
    for a, fib in fibers.items():
        if not is_connected(fib, ny):
            return False, f"disconnected fiber over {a}"
    # Condition 3: common witness for every edge of G(target_rel)
    for a in target_rel:
        for i in range(k):
            b = a ^ (1 << i)
            if b in target_rel and a < b:
                if not (fibers[a] & fibers[b]):
                    return False, f"no witness for edge {a}-{b}"
    return True, "ok"


def check_base_cases():
    # n = 1, 2: every OR-free relation is safely componentwise IHSB-
    for n in (1, 2):
        for mask in range(1 << (1 << n)):
            R = {v for v in range(1 << n) if (mask >> v) & 1}
            if is_safely_or_free(R, n):
                assert is_safely_comp_ihsb_minus(R, n), f"n={n} failed: {R}"
    # n = 3: exact classification of safely OR-free & not safely comp-IHSB-
    bad3_found = set()
    for mask in range(1 << 8):
        R = {v for v in range(8) if (mask >> v) & 1}
        if is_safely_or_free(R, 3) and not is_safely_comp_ihsb_minus(R, 3):
            c = canon_perm(R, 3)
            assert c in B_CANONS, f"Unexpected 3-ary bad relation: {sorted(format(v,'03b')[::-1] for v in R)}"
            bad3_found.add(B_CANONS[c])
    assert bad3_found == {"B1", "B2", "B3", "B4", "B5"}, f"Missing: {bad3_found}"
    # Confirm none of B1..B5 is safely comp-IHSB-, and all are safely OR-free
    for name, R in B.items():
        assert is_safely_or_free(R, 3), f"{name} not safely OR-free"
        assert not is_safely_comp_ihsb_minus(R, 3), f"{name} is safely comp-IHSB-"
    # Confirm algebraic formulas for B2, B3, B4, B5
    assert B["B2"] == {m for m in range(8) for x, y, z in [[m & 1, (m >> 1) & 1, (m >> 2) & 1]]
                       if (x or (not y) or (not z)) and ((not x) or z)}
    assert B["B3"] == {m for m in range(8) for x, y, z in [[m & 1, (m >> 1) & 1, (m >> 2) & 1]]
                       if (not x) or (y == z)}
    assert B["B4"] == {m for m in range(8) for x, y, z in [[m & 1, (m >> 1) & 1, (m >> 2) & 1]]
                       if (not x) or (y != z)}
    assert B["B5"] == {m for m in range(8) for x, y, z in [[m & 1, (m >> 1) & 1, (m >> 2) & 1]]
                       if z or (not x) or (not y)}
    print("[OK] Lemma 6 base cases (n=1,2,3) and B1..B5 exact classification")


def check_b_witnesses():
    # B1, B3, B4: B_i(x0, x1, x2) & B_i(x1, x0, x3)
    for name in ("B1", "B3", "B4"):
        R = B[name]
        ok, nsols, pinfo = is_non_cps([((0, 1, 2), R), ((1, 0, 3), R)], 4)
        assert ok, f"{name} witness failed: sols={nsols}, proj={pinfo}"
        print(f"  {name}: sols={nsols}, projections={pinfo}")
    # B2 = M: T(u,v,w,x,y,z) = M(u,v,w) & M(x,y,z) & M(w,w,y) & M(z,z,v)
    T = [((0, 1, 2), B["B2"]), ((3, 4, 5), B["B2"]), ((2, 2, 4), B["B2"]), ((5, 5, 1), B["B2"])]
    ok, nsols, pinfo = is_non_cps(T, 6)
    assert ok and nsols == 11, f"B2 witness failed: sols={nsols}, proj={pinfo}"
    print(f"  B2: sols={nsols}, projections={pinfo}")
    # B5 = K: check B2(x, y, z) == B5(y, z, x) & B5(x, x, z)
    b2_from_b5 = set()
    for m in range(8):
        x, y, z = m & 1, (m >> 1) & 1, (m >> 2) & 1
        t1 = y | (z << 1) | (x << 2)
        t2 = x | (x << 1) | (z << 2)
        if t1 in B["B5"] and t2 in B["B5"]:
            b2_from_b5.add(m)
    assert b2_from_b5 == B["B2"], "B5 -> B2 expression mismatch"
    T_K = [
        ((1, 2, 0), B["B5"]), ((0, 0, 2), B["B5"]),
        ((4, 5, 3), B["B5"]), ((3, 3, 5), B["B5"]),
        ((2, 4, 2), B["B5"]), ((2, 2, 4), B["B5"]),
        ((5, 1, 5), B["B5"]), ((5, 5, 1), B["B5"]),
    ]
    ok, nsols, pinfo = is_non_cps(T_K, 6)
    assert ok and nsols == 11, f"B5 witness failed: sols={nsols}, proj={pinfo}"
    print(f"  B5: sols={nsols}, projections={pinfo}")
    print("[OK] Lemma 5 explicit non-CPS witnesses for B1..B5")


def check_subcases_4_and_5():
    # Subcase 2.1, k = l: R3 contains {000, 010, 001, 110, 101}, omits 100, OR-free
    base_4a = bits_to_set(["000", "010", "001", "110", "101"])
    opt_bits = [bits_to_set(["011"]).pop(), bits_to_set(["111"]).pop()]
    cnt_4a = 0
    for mask in range(4):
        R3 = set(base_4a)
        for idx, b in enumerate(opt_bits):
            if (mask >> idx) & 1:
                R3.add(b)
        if is_or_free(R3, 3):
            cnt_4a += 1
            assert B_CANONS[canon_perm(R3, 3)] in ("B1", "B4")
    assert cnt_4a == 2

    # Subcase 2.1, k != l: all 2^8 completions of R4 avoiding 1100 (and 1111 by OR-free)
    req4 = bits_to_set(["0000", "0100", "1000", "0110", "1001", "1110", "1101"])
    forb4 = bits_to_set(["1100"]).pop()
    free4 = sorted(set(range(16)) - req4 - {forb4})
    cnt_4b = 0
    for mask in range(1 << len(free4)):
        R4 = set(req4)
        for idx, v in enumerate(free4):
            if (mask >> idx) & 1:
                R4.add(v)
        if not is_safely_or_free(R4, 4):
            continue
        cnt_4b += 1
        # Check the exact 3-case argument from PROOF.md
        if bits_to_set(["1010"]).pop() in R4:
            sl = {v >> 1 for v in R4 if (v & 1) == 1}
            assert B_CANONS[canon_perm(sl, 3)] in ("B1", "B4")
        elif bits_to_set(["0101"]).pop() in R4:
            # R4|_{x2=1} with order (x1, z, y)
            sl = {(v & 1) | (((v >> 3) & 1) << 1) | (((v >> 2) & 1) << 2)
                  for v in R4 if ((v >> 1) & 1) == 1}
            assert B_CANONS[canon_perm(sl, 3)] in ("B1", "B4")
        else:
            sl = {v & 7 for v in R4 if ((v >> 3) & 1) == 0}
            assert B_CANONS[canon_perm(sl, 3)] in ("B2", "B3")
    assert cnt_4b > 0

    # Subcase 2.2: all completions of R3 containing {000, 010, 001, 101, 111}, omitting 011, OR-free
    base_5 = bits_to_set(["000", "010", "001", "101", "111"])
    opt5 = [bits_to_set(["100"]).pop(), bits_to_set(["110"]).pop()]
    cnt_5 = 0
    for mask in range(4):
        R3 = set(base_5)
        for idx, b in enumerate(opt5):
            if (mask >> idx) & 1:
                R3.add(b)
        if is_or_free(R3, 3):
            cnt_5 += 1
            assert B_CANONS[canon_perm(R3, 3)] in ("B2", "B3", "B5")
    assert cnt_5 == 3
    print(f"[OK] Lemma 6 Subcases 2.1 ({cnt_4a}, {cnt_4b} safely OR-free completions) & 2.2 ({cnt_5} completions)")


def check_case1_gadgets():
    # 1. Implication gadget: (x1 | ~x2) = exists y: (x1 | y) & (~y | ~x2)
    imp = {m for m in range(4) if (m & 1) or not ((m >> 1) & 1)}
    imp_full = {m for m in range(8) if ((m & 1) or ((m >> 2) & 1)) and ((not ((m >> 2) & 1)) or (not ((m >> 1) & 1)))}
    ok, msg = check_structural_expr(imp, 2, imp_full, 3)
    assert ok, f"imp gadget failed: {msg}"

    # 2. Step 1 2-clause C_ij forbids (a_i, ~a_j)
    for ai in (0, 1):
        for aj in (0, 1):
            allowed = {(ai, aj), (1 - ai, aj), (1 - ai, 1 - aj)}
            clause_ok = {
                (xi, xj) for xi in (0, 1) for xj in (0, 1)
                if ((xi if ai == 0 else 1 - xi) or (1 - xj if aj == 0 else xj))
            }
            assert clause_ok == allowed

    # 3. Step 3 projection P(x1, x_{r+1}, x2) = exists x3..xr T(x1..x_{r+1}) for r = 2..5
    def M_signed(l1, l2, l3):
        # M(l1, l2, l3) = (l1 | l2 | l3) & (~l1 | ~l3)
        return (l1 or l2 or l3) and ((not l1) or (not l3))

    for r in (2, 3, 4, 5):
        for a in product((0, 1), repeat=r + 1):
            # Build exact path T = {a, u^0, ..., u^r, b} on vars x1..x_{r+1} (0-indexed 0..r)
            u0 = list(a)
            u0[r] = 1 - a[r]
            path = [tuple(a), tuple(u0)]
            cur = list(u0)
            for j in range(r):
                cur = list(cur)
                cur[j] = 1 - a[j]
                path.append(tuple(cur))
            b = list(cur)
            b[r] = a[r]
            path.append(tuple(b))
            # Check order of vars passed to check_structural_expr: (x1, x_{r+1}, x2, x3..xr)
            # Re-encode path in bit order: 0=x1, 1=x_{r+1}, 2=x2, 3..r=x3..xr
            full_sols = set()
            for tup in path:
                reord = (tup[0], tup[r], tup[1]) + tup[2:r]
                val = sum(reord[i] << i for i in range(r + 1))
                full_sols.add(val)
            target = set()
            for m in range(8):
                x1, xr1, x2 = m & 1, (m >> 1) & 1, (m >> 2) & 1
                l1 = x1 if a[0] == 1 else (1 - x1)
                l2 = xr1 if a[r] == 0 else (1 - xr1)
                l3 = x2 if a[1] == 0 else (1 - x2)
                if M_signed(l1, l2, l3):
                    target.add(m)
            ok, msg = check_structural_expr(target, 3, full_sols, r + 1)
            assert ok, f"Step 3 r={r}, a={a}: {msg}"

    # 4. Both M negation gadgets across all 8 sign patterns (s1, s2, s3) in {0,1}^3 (1 means negated)
    def lit(v, neg):
        return (1 - v) if neg else v

    for s1, s2, s3 in product((0, 1), repeat=3):
        # Negate l1: M(~l1, l2, l3) = exists y: (~l1 | ~lam) & (l1 | ~l3) & M(lam, l2, l3)
        targ1 = {m for m in range(8) if M_signed(1 - lit(m & 1, s1), lit((m >> 1) & 1, s2), lit((m >> 2) & 1, s3))}
        full1 = set()
        for m in range(16):
            x1, x2, x3, y = m & 1, (m >> 1) & 1, (m >> 2) & 1, (m >> 3) & 1
            l1, l2, l3 = lit(x1, s1), lit(x2, s2), lit(x3, s3)
            lam = lit(y, s1)
            if ((1 - l1) or (1 - lam)) and (l1 or (1 - l3)) and M_signed(lam, l2, l3):
                full1.add(m)
        ok, msg = check_structural_expr(targ1, 3, full1, 4)
        assert ok, f"M neg l1 failed for {(s1,s2,s3)}: {msg}"

        # Negate l2: M(l1, ~l2, l3) = exists y: (~lam | ~l2) & M(l1, lam, l3)
        targ2 = {m for m in range(8) if M_signed(lit(m & 1, s1), 1 - lit((m >> 1) & 1, s2), lit((m >> 2) & 1, s3))}
        full2 = set()
        for m in range(16):
            x1, x2, x3, y = m & 1, (m >> 1) & 1, (m >> 2) & 1, (m >> 3) & 1
            l1, l2, l3 = lit(x1, s1), lit(x2, s2), lit(x3, s3)
            lam = lit(y, s2)
            if ((1 - lam) or (1 - l2)) and M_signed(l1, lam, l3):
                full2.add(m)
        ok, msg = check_structural_expr(targ2, 3, full2, 4)
        assert ok, f"M neg l2 failed for {(s1,s2,s3)}: {msg}"

    # 5. Non-CPS formula T_ni over {M, 2-clauses} with NO repeated variables or constants
    M_pos = {m for m in range(8) if M_signed(m & 1, (m >> 1) & 1, (m >> 2) & 1)}
    M_unn = {m for m in range(8) if M_signed(m & 1, 1 - ((m >> 1) & 1), 1 - ((m >> 2) & 1))}
    T_ni = [((0, 1, 2), M_unn), ((3, 4, 5), M_unn), ((4, 2), imp), ((1, 5), imp)]
    ok, nsols, pinfo = is_non_cps(T_ni, 6)
    assert ok and nsols == 11, f"T_ni failed: sols={nsols}, proj={pinfo}"
    print(f"  T_ni: sols={nsols}, projections={pinfo}")

    # 6. End-to-end check on {R_NAE, OR, NAND}: verify the exact structural expansion
    # of T_ni into CNF_C({R_NAE, OR, NAND}) is disconnected with every constraint projection connected!
    R_nae = {1, 2, 3, 4, 5, 6}
    R_or = {1, 2, 3}
    R_nand = {0, 1, 2}
    # Step 1: Q(x0, x1, x2) = R_NAE(x0, x1, x2) & NAND(x0, x2) = M_pos(x0, x1, x2)!
    Q = {m for m in range(8) if m in R_nae and ((m & 1) | (((m >> 2) & 1) << 1)) in R_nand}
    assert Q == M_pos
    # Check M(u, ~v, ~w) using two applications of the l2-negation gadget (symmetric in l1, l3):
    # M(u, v, ~w) = exists y: (~y | ~w) & M(u, v, y) -> wait, use l1-negation on l3:
    # Step A: M(u, v, ~w) = exists y1: (w | ~y1) & (~w | ~u) & M(u, v, y1)  [flip l3=w using s3=0]
    # Wait: simplify! Use directly the exact composition over {R_NAE, OR, NAND}:
    # From (x | ~y) = exists t: OR(x, t) & NAND(t, y)
    # Build constraints for T_ni with fresh vars!
    nxt = 6
    cs_expanded = []

    def add_imp(x, y):
        nonlocal nxt
        t = nxt
        nxt += 1
        cs_expanded.append(((x, t), R_or))
        cs_expanded.append(((t, y), R_nand))

    def add_M_unn_clean(u, v, w):
        nonlocal nxt
        a = nxt
        b = nxt + 1
        nxt += 2
        # (~a | ~v) & (~w | ~b) & (w | ~u) & M(b, a, u)
        cs_expanded.append(((a, v), R_nand))
        cs_expanded.append(((w, b), R_nand))
        add_imp(w, u)
        cs_expanded.append(((b, a, u), R_nae))
        cs_expanded.append(((b, u), R_nand))

    add_M_unn_clean(0, 1, 2)
    add_M_unn_clean(3, 4, 5)
    add_imp(4, 2)
    add_imp(1, 5)
    ok, nsols, pinfo = is_non_cps(cs_expanded, nxt)
    assert ok, f"Expanded R_NAE witness failed: nvars={nxt}, sols={nsols}, proj={pinfo}"
    print(f"  {{R_NAE, OR, NAND}} expanded: nvars={nxt}, nclauses={len(cs_expanded)}, sols={nsols}, all_proj_conn=True")
    print("[OK] Case 1 structural-expressibility gadgets & end-to-end R_NAE witness")


def main():
    check_base_cases()
    check_b_witnesses()
    check_subcases_4_and_5()
    check_case1_gadgets()
    print("PASS")


if __name__ == "__main__":
    main()
