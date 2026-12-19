#!/usr/bin/env python3
"""Exact (zero-float, zero-random) verification for PROOF.md.

Checks:
1. Lemma 1 (ORtree): gate count, distinctness/simple DAG, truth table, and
   1-hot activated-gate count for all L in 1..20 on all weight <= 1 inputs.
2. Theorem 1 explicit circuit C_{f,b} (zero constant gates, simple DAG,
   exact fan-in {AND:2, OR:2, NOT:1}, Remark 1 compliance):
   - Exhaustive check on ALL 2^(2^d - 1) inputs for h_d in H_d, d = 1..4 and
     all b in 1..d (up to 32,768 inputs per circuit).
   - Exhaustive check on alternative leaf-labelings in H_3 (XOR-of-bits and
     single-1-leaf AND_3) for all b in 1..3.
   - Exhaustive check on padded non-complete decision trees (with Lemma 2
     padding + repeated-variable removal) over m = 4, d = 1..4, all b in 1..d.
   - Deterministic structural-gate-count & per-stage activated-gate bound check
     plus extremal-input check (0^N, 1^N, and all 2^d tree-path inputs with
     all-0, all-1, and alternating off-path fills) for h_d, d = 5, 6, 7.
3. Degenerate cases d = 0 and d = 1 (Theorem 2 Part 3).
4. Exact integer-arithmetic verification of Theorem 2 Parts 1 & 2 helper
   inequalities and Theorem 1 closed-form bound B(d, b) vs (3) and Theorem 2
   for all d in 2..2000 plus large powers of 2 up to d = 2^20, and concrete
   crossover B(32, 3) = 404 < 512.
"""


def ceil_log2(n: int) -> int:
    assert n >= 1
    return (n - 1).bit_length()


def floor_log2(n: int) -> int:
    assert n >= 1
    return n.bit_length() - 1


def pad_decision_tree(m: int, d: int, tree, used_vars=None):
    """Apply Lemma 2 to a tree represented as ('LEAF', 0/1) or ('NODE', v, L, R).

    Returns (var_map, leaf_val) for a complete depth-d tree with pairwise
    distinct variable indices along every root-to-leaf path.
    """
    if used_vars is None:
        used_vars = {}
    var_map = {}
    leaf_val = {}

    def rec(node, prefix, depth, assigned):
        kind = node[0]
        if kind == 'NODE':
            _, v, left, right = node
            if v in assigned:
                rec(left if assigned[v] == 0 else right, prefix, depth, assigned)
                return
            assert depth < d
            var_map[prefix] = v
            a0 = dict(assigned)
            a0[v] = 0
            a1 = dict(assigned)
            a1[v] = 1
            rec(left, prefix + (0,), depth + 1, a0)
            rec(right, prefix + (1,), depth + 1, a1)
        else:
            assert kind == 'LEAF'
            c = node[1]
            if depth == d:
                leaf_val[prefix] = c
                return
            # Pick least variable not yet queried on this path
            free_v = None
            for cand in range(m):
                if cand not in assigned:
                    free_v = cand
                    break
            assert free_v is not None
            var_map[prefix] = free_v
            a0 = dict(assigned)
            a0[free_v] = 0
            a1 = dict(assigned)
            a1[free_v] = 1
            rec(node, prefix + (0,), depth + 1, a0)
            rec(node, prefix + (1,), depth + 1, a1)

    rec(tree, (), 0, dict(used_vars))
    return var_map, leaf_val


def eval_raw_tree(x_bits, node):
    while node[0] == 'NODE':
        _, v, left, right = node
        node = left if x_bits[v] == 0 else right
    return node[1]


def eval_complete_dt(x_bits, d, var_map, leaf_val):
    u = ()
    for _ in range(d):
        u = u + (x_bits[var_map[u]],)
    return leaf_val[u]


class Circuit:
    def __init__(self, n_inputs: int):
        assert n_inputs >= 1
        self.n_inputs = n_inputs
        self.gates = [('IN', i) for i in range(n_inputs)]

    def add_and(self, a: int, b: int) -> int:
        assert 0 <= a < len(self.gates) and 0 <= b < len(self.gates)
        assert a != b, "Parallel edge into AND gate"
        self.gates.append(('AND', a, b))
        return len(self.gates) - 1

    def add_or(self, a: int, b: int) -> int:
        assert 0 <= a < len(self.gates) and 0 <= b < len(self.gates)
        assert a != b, "Parallel edge into OR gate"
        self.gates.append(('OR', a, b))
        return len(self.gates) - 1

    def add_not(self, a: int) -> int:
        assert 0 <= a < len(self.gates)
        self.gates.append(('NOT', a))
        return len(self.gates) - 1

    def or_tree(self, wires):
        assert len(wires) >= 1
        assert len(set(wires)) == len(wires), "Duplicate wire in ORtree"
        if len(wires) == 1:
            return wires[0]
        mid = len(wires) // 2
        return self.add_or(self.or_tree(wires[:mid]), self.or_tree(wires[mid:]))

    def check_strict_invariants(self, out_wire: int, require_inner_out: bool):
        assert 0 <= out_wire < len(self.gates)
        if require_inner_out:
            assert out_wire >= self.n_inputs
        not_sources = set()
        for idx, g in enumerate(self.gates):
            op = g[0]
            if idx < self.n_inputs:
                assert op == 'IN' and g[1] == idx
            else:
                if op == 'AND' or op == 'OR':
                    assert len(g) == 3
                    a, b = g[1], g[2]
                    assert 0 <= a < idx and 0 <= b < idx and a != b
                elif op == 'NOT':
                    assert len(g) == 2
                    a = g[1]
                    assert 0 <= a < idx
                    # Remark 1 of 1810.03811v2: no NOT-of-NOT, no shared NOT input
                    assert self.gates[a][0] != 'NOT'
                    assert a not in not_sources
                    not_sources.add(a)
                else:
                    raise AssertionError(f"Forbidden gate op: {op}")

    def eval_and_energy(self, x_bits, out_wire: int):
        vals = [0] * len(self.gates)
        energy = 0
        for idx, g in enumerate(self.gates):
            op = g[0]
            if op == 'IN':
                vals[idx] = x_bits[g[1]]
            elif op == 'AND':
                v = vals[g[1]] & vals[g[2]]
                vals[idx] = v
                energy += v
            elif op == 'OR':
                v = vals[g[1]] | vals[g[2]]
                vals[idx] = v
                energy += v
            else:
                v = 1 - vals[g[1]]
                vals[idx] = v
                energy += v
        return vals[out_wire], energy


def build_circuit(m: int, d: int, var_map, leaf_val, b: int):
    assert 1 <= d <= m and 1 <= b <= d
    # Check distinct variables along every root-to-leaf path
    for v in range(1 << d):
        seen = set()
        u = ()
        for j in range(d):
            vi = var_map[u]
            assert 0 <= vi < m and vi not in seen
            seen.add(vi)
            u = u + ((v >> (d - 1 - j)) & 1,)

    C = Circuit(m)
    q = (d + b - 1) // b
    b0 = b if q > 1 else d
    stage_ranges = []

    # Stage 0
    s0_start = len(C.gates)
    neg_gates = {}
    for ln in range(b0):
        for v in range(1 << ln):
            vt = tuple((v >> (ln - 1 - j)) & 1 for j in range(ln))
            vi = var_map[vt]
            if vi not in neg_gates:
                neg_gates[vi] = C.add_not(vi)
    p_all = {(0,): neg_gates[var_map[()]], (1,): var_map[()]}
    for ln in range(1, b0):
        for v in range(1 << ln):
            vt = tuple((v >> (ln - 1 - j)) & 1 for j in range(ln))
            vi = var_map[vt]
            p_all[vt + (0,)] = C.add_and(p_all[vt], neg_gates[vi])
            p_all[vt + (1,)] = C.add_and(p_all[vt], vi)
    p = {s: w for s, w in p_all.items() if len(s) == b0}
    stage_ranges.append((s0_start, len(C.gates), (1 << b0) + b0 - 2))

    # Stages r = 1 .. q - 1
    k = b0
    for r in range(1, q):
        assert k == r * b and k >= 1
        sr_start = len(C.gates)
        beta = b if r < q - 1 else d - k
        M = 1 << beta
        s_list = [
            tuple(((M - t) >> (beta - 1 - j)) & 1 for j in range(beta))
            for t in range(1, M + 1)
        ]
        u_list = [
            tuple((u >> (k - 1 - j)) & 1 for j in range(k))
            for u in range(1 << k)
        ]

        # Step 3a
        q_wire = {}
        for u in u_list:
            q_wire[(u, ())] = p[u]
            for ln in range(beta):
                for sv in range(1 << ln):
                    st = tuple((sv >> (ln - 1 - j)) & 1 for j in range(ln))
                    q_wire[(u, st + (0,))] = q_wire[(u, st)]
                    q_wire[(u, st + (1,))] = C.add_and(q_wire[(u, st)], var_map[u + st])

        # Step 3b
        w = {}
        wbar = {}
        a = {}
        for t in range(1, M):
            st = s_list[t - 1]
            if t == 1:
                leaves = [q_wire[(u, st)] for u in u_list]
            else:
                a[t] = wbar[1] if t == 2 else C.add_and(a[t - 1], wbar[t - 1])
                leaves = [C.add_and(a[t], q_wire[(u, st)]) for u in u_list]
            w[t] = C.or_tree(leaves)
            wbar[t] = C.add_not(w[t])
        a[M] = wbar[1] if M == 2 else C.add_and(a[M - 1], wbar[M - 1])
        w[M] = a[M]

        # Step 3c
        p = {
            u + s_list[t - 1]: C.add_and(p[u], w[t])
            for u in u_list
            for t in range(1, M + 1)
        }
        stage_ranges.append((sr_start, len(C.gates), k + 3 * M - 3))
        k += beta

    assert k == d
    # Stage 4
    s4_start = len(C.gates)
    L1 = [ell for ell in sorted(p.keys()) if leaf_val[ell] == 1]
    assert 1 <= len(L1) <= (1 << d) - 1
    out = C.or_tree([p[ell] for ell in L1])
    stage_ranges.append((s4_start, len(C.gates), d))

    C.check_strict_invariants(out, require_inner_out=(d >= 2))
    # Verify size bound < 9 * 2^d (Section 3.4)
    inner_size = len(C.gates) - m
    assert inner_size < 9 * (1 << d), f"size {inner_size} >= {9 * (1 << d)}"
    return C, out, stage_ranges


def exact_bound_B(d: int, b: int) -> int:
    q = (d + b - 1) // b
    b0 = b if q > 1 else d
    total = (1 << b0) + b0 - 2
    k = b0
    for r in range(1, q):
        beta = b if r < q - 1 else d - k
        total += k + 3 * (1 << beta) - 3
        k += beta
    return total + d


def make_hn(d: int, leaf_rule: str = "last"):
    var_map = {}
    idx = 0
    for ln in range(d):
        for v in range(1 << ln):
            vt = tuple((v >> (ln - 1 - j)) & 1 for j in range(ln))
            var_map[vt] = idx
            idx += 1
    leaf_val = {}
    for v in range(1 << d):
        vt = tuple((v >> (d - 1 - j)) & 1 for j in range(d))
        if leaf_rule == "last":
            leaf_val[vt] = vt[-1]
        elif leaf_rule == "parity":
            leaf_val[vt] = sum(vt) & 1
        elif leaf_rule == "all_ones":
            leaf_val[vt] = 1 if v == (1 << d) - 1 else 0
        elif leaf_rule == "all_zeros":
            leaf_val[vt] = 1 if v == 0 else 0
        else:
            raise ValueError(leaf_rule)
    return idx, var_map, leaf_val


def verify_lemma1():
    for L in range(1, 21):
        C = Circuit(L)
        out = C.or_tree(list(range(L)))
        assert len(C.gates) - L == L - 1
        C.check_strict_invariants(out, require_inner_out=(L >= 2))
        # All-zero input
        val, e = C.eval_and_energy([0] * L, out)
        assert val == 0 and e == 0
        # All weight-1 inputs
        cl = ceil_log2(L)
        for i in range(L):
            xb = [1 if j == i else 0 for j in range(L)]
            val, e = C.eval_and_energy(xb, out)
            assert val == 1 and e <= cl
    print("CHECK 1 PASS: Lemma 1 (ORtree) verified for all L=1..20 on all weight <= 1 inputs.")


def verify_exhaustive_hn():
    recorded = {}
    for d in (1, 2, 3, 4):
        n_in, vm, lv = make_hn(d, "last")
        for b in range(1, d + 1):
            C, out, _ = build_circuit(n_in, d, vm, lv, b)
            max_e = -1
            for mask in range(1 << n_in):
                xb = [(mask >> i) & 1 for i in range(n_in)]
                got, e = C.eval_and_energy(xb, out)
                exp = eval_complete_dt(xb, d, vm, lv)
                assert got == exp
                if e > max_e:
                    max_e = e
            ub = exact_bound_B(d, b)
            assert max_e <= ub
            recorded[(d, b)] = (max_e, ub, len(C.gates) - n_in)
    # Check concrete claim in Section 5: EC(C_{h_4, 2}) = 15 < 16 = EC(C_{h_4, 1})
    assert recorded[(4, 2)][0] == 15 and recorded[(4, 1)][0] == 16
    # Alternative leaf rules at d = 3 (including |L_1| = 1)
    for rule in ("parity", "all_ones", "all_zeros"):
        n_in, vm, lv = make_hn(3, rule)
        for b in (1, 2, 3):
            C, out, _ = build_circuit(n_in, 3, vm, lv, b)
            ub = exact_bound_B(3, b)
            for mask in range(1 << n_in):
                xb = [(mask >> i) & 1 for i in range(n_in)]
                got, e = C.eval_and_energy(xb, out)
                assert got == eval_complete_dt(xb, 3, vm, lv) and e <= ub
    print(f"CHECK 2 PASS: Exhaustive h_d (d=1..4, all b) & H_3 leaf variants. d=4 b=1..4: {[recorded[(4,b)] for b in (1,2,3,4)]}")


def verify_padded_and_repeated_dts():
    # Non-complete trees with repeated variables and shared variables across branches (m = 4, d = 1..4)
    L0 = ('LEAF', 0)
    L1 = ('LEAF', 1)
    trees = [
        (4, 1, ('NODE', 2, L0, L1)),
        (4, 1, ('NODE', 0, L1, ('NODE', 0, L1, L0))),
        (4, 2, ('NODE', 0, ('NODE', 1, L0, L1), L0)),
        (4, 2, ('NODE', 0, ('NODE', 0, L1, L0), ('NODE', 2, L0, L1))),
        (4, 3, ('NODE', 0, ('NODE', 1, L1, ('NODE', 2, L0, L1)), ('NODE', 1, L0, L1))),
        (4, 3, ('NODE', 3, ('NODE', 1, ('NODE', 3, L1, L0), L0), ('NODE', 0, L1, ('NODE', 2, L0, L1)))),
        (4, 4, ('NODE', 0, ('NODE', 1, ('NODE', 2, ('NODE', 3, L0, L1), L1), L0), ('NODE', 2, L1, ('NODE', 3, L0, L1)))),
        (4, 4, ('NODE', 1, ('NODE', 0, L1, L0), ('NODE', 1, L1, ('NODE', 2, ('NODE', 3, ('NODE', 0, L0, L1), L0), L1)))),
    ]
    for m, d, tr in trees:
        vm, lv = pad_decision_tree(m, d, tr)
        for b in range(1, d + 1):
            C, out, _ = build_circuit(m, d, vm, lv, b)
            ub = exact_bound_B(d, b)
            for mask in range(1 << m):
                xb = [(mask >> i) & 1 for i in range(m)]
                got, e = C.eval_and_energy(xb, out)
                exp_raw = eval_raw_tree(xb, tr)
                exp_pad = eval_complete_dt(xb, d, vm, lv)
                assert got == exp_raw == exp_pad and e <= ub
    print(f"CHECK 3 PASS: {len(trees)} padded/repeated-var DTs verified exhaustively for all b=1..d.")


def verify_larger_d_per_stage():
    # For d = 5, 6 (b = 1..4) and d = 7 (b = 2, 3), verify all 2^d paths x 4 off-path fills + per-stage bounds
    for d, bs in ((5, (1, 2, 3, 4)), (6, (1, 2, 3)), (7, (2, 3))):
        n_in, vm, lv = make_hn(d, "parity")
        for b in bs:
            C, out, ranges = build_circuit(n_in, d, vm, lv, b)
            max_e = -1
            for path_id in range(1 << d):
                path_bits = [(path_id >> (d - 1 - j)) & 1 for j in range(d)]
                for fill_mode in (0, 1, 2, 3):
                    if fill_mode == 0:
                        xb = [0] * n_in
                    elif fill_mode == 1:
                        xb = [1] * n_in
                    elif fill_mode == 2:
                        xb = [i & 1 for i in range(n_in)]
                    else:
                        xb = [(i + 1) & 1 for i in range(n_in)]
                    u = ()
                    for j in range(d):
                        xb[vm[u]] = path_bits[j]
                        u = u + (path_bits[j],)
                    # Evaluate and check per-stage activated gate counts
                    vals = [0] * len(C.gates)
                    for idx, g in enumerate(C.gates):
                        op = g[0]
                        if op == 'IN':
                            vals[idx] = xb[g[1]]
                        elif op == 'AND':
                            vals[idx] = vals[g[1]] & vals[g[2]]
                        elif op == 'OR':
                            vals[idx] = vals[g[1]] | vals[g[2]]
                        else:
                            vals[idx] = 1 - vals[g[1]]
                    assert vals[out] == lv[u]
                    tot = 0
                    for lo, hi, cap in ranges:
                        cnt = sum(vals[lo:hi])
                        assert cnt <= cap
                        tot += cnt
                    if tot > max_e:
                        max_e = tot
            assert max_e <= exact_bound_B(d, b)
    print("CHECK 4 PASS: Per-stage energy & correctness verified for d=5,6,7 on all 2^d paths x 4 off-path fills.")


def verify_degenerate_cases():
    # d = 0: x_1 AND NOT x_1 (const 0), x_1 OR NOT x_1 (const 1)
    C0 = Circuit(1)
    nx = C0.add_not(0)
    o0 = C0.add_and(0, nx)
    C0.check_strict_invariants(o0, True)
    assert max(C0.eval_and_energy([x], o0)[1] for x in (0, 1)) == 1
    assert all(C0.eval_and_energy([x], o0)[0] == 0 for x in (0, 1))

    C1 = Circuit(1)
    nx = C1.add_not(0)
    o1 = C1.add_or(0, nx)
    C1.check_strict_invariants(o1, True)
    assert max(C1.eval_and_energy([x], o1)[1] for x in (0, 1)) == 2
    assert all(C1.eval_and_energy([x], o1)[0] == 1 for x in (0, 1))

    # d = 1: NOT x_1 (energy 1), x_1 AND (x_1 OR NOT x_1) (energy 2, simple DAG inner output)
    Cn = Circuit(1)
    on = Cn.add_not(0)
    Cn.check_strict_invariants(on, True)
    assert max(Cn.eval_and_energy([x], on)[1] for x in (0, 1)) == 1

    Ci = Circuit(1)
    nx = Ci.add_not(0)
    t1 = Ci.add_or(0, nx)
    oi = Ci.add_and(0, t1)
    Ci.check_strict_invariants(oi, True)
    assert all(Ci.eval_and_energy([x], oi) == (x, 2) for x in (0, 1))
    print("CHECK 5 PASS: Degenerate d=0, 1 circuits verified.")


def verify_integer_inequalities():
    from fractions import Fraction

    # Concrete crossover from Section 5
    assert exact_bound_B(32, 3) == 404
    assert 404 < (32 * 32) // 2

    # Check (3) and Theorem 2 Part 1 & Part 2 helper inequalities for all d in 2..2000
    for d in range(2, 2001):
        # Equation (3) for every valid b in {1, floor_log2(d), max(1, floor_log2(d) - ceil_log2(max(1, floor_log2(d))))}
        L = floor_log2(d)
        assert (1 << L) <= d < (1 << (L + 1))
        assert (1 << (2 * L)) > d  # 2b > log_2 d
        assert d < (1 << d)  # log_2 d < d
        # Part 1: exact check of B(d, L) * ceil_log2(d) < 13 * d^2 (stronger than * log_2 d)
        assert exact_bound_B(d, L) * ceil_log2(d) < 13 * d * d
        rhs3_L = Fraction(d * d, 2 * L) + Fraction(3 * d * (1 << L), L) + 3 * (1 << L) + Fraction(3 * d, 2) + L
        assert exact_bound_B(d, L) <= rhs3_L
        assert rhs3_L <= Fraction(25 * d * d, 2 * (L + 1))

        if d >= 16:
            assert L >= 4
            assert L * L <= (1 << L)
            R = ceil_log2(L)
            assert (1 << (L - 2)) >= L and R <= L - 2
            assert 2 * R <= L + 1
            b = L - R
            assert 2 <= b < d
            assert (1 << b) * L <= d
            assert 2 * b >= L - 1 and 8 * b >= 3 * L
            # Also verify exact algebraic inequality 16/3 + 32 + 13/4 < 41
            rhs3_b = Fraction(d * d, 2 * b) + Fraction(3 * d * (1 << b), b) + 3 * (1 << b) + Fraction(3 * d, 2) + b
            assert exact_bound_B(d, b) <= rhs3_b
            # Strictly stronger than Theorem 2 Part 2: replace log_2 d by t_hi = L + 1 > log_2 d
            # in denominators and log_2 log_2 d by r_lo = floor_log2(L) <= log_2 log_2 d in numerator.
            t_hi = L + 1
            r_lo = floor_log2(L)
            assert rhs3_b <= Fraction(d * d, 2 * t_hi) + Fraction(d * d * (3 * r_lo + 41), t_hi * t_hi)

    assert Fraction(16, 3) + 32 + Fraction(13, 4) == Fraction(487, 12) < 41

    # Check exact powers of 2: d = 2^t for t = 4..20 (log_2 d = t exactly; floor_log2(t) <= log_2 log_2 d)
    for t in range(4, 21):
        d = 1 << t
        L = t
        R = ceil_log2(t)
        b = L - R
        B_val = exact_bound_B(d, b)
        assert B_val * 2 * t * t <= d * d * t + 2 * d * d * (3 * floor_log2(t) + 41)
        if t >= 5:
            assert B_val * 2 < d * d

    # Check Corollary H_n non-degeneracy counting bound: 2^(n-1) - 1 < 2^n - 1 for n = 2..30
    for n in range(2, 31):
        assert (1 << (n - 1)) - 1 < (1 << n) - 1

    print("CHECK 6 PASS: All Theorem 1 & 2 exact integer/Fraction inequalities verified (d=2..2000, d=2^4..2^20).")


def main():
    verify_lemma1()
    verify_exhaustive_hn()
    verify_padded_and_repeated_dts()
    verify_larger_d_per_stage()
    verify_degenerate_cases()
    verify_integer_inequalities()
    print("ALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
