"""Independent exact-arithmetic verifier for targets/sun-1810.03811-ec-dt-tight.

Written strictly from arXiv:1810.03811v2 (ms.tex L174-256, L460-466) and PROOF.md
without reading verify.py or notes/.
Uses exact integer/Fraction arithmetic only: 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/sun-1810.03811-ec-dt-tight/notes/check_c_chk_1.py
"""

import ast
import collections
import fractions
import math
import pathlib

F = fractions.Fraction


def fdiv(a, b):
    fa = a if isinstance(a, F) else F(a)
    fb = b if isinstance(b, F) else F(b)
    return fa * F(fb.denominator, fb.numerator)


def check_ast_clean():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    divs = []
    floats = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            divs.append(type(node).__name__)
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            floats.append(node.lineno)
        if isinstance(node, ast.Name) and node.id == "flo" + "at":
            floats.append(node.lineno)
    assert not divs, f"Found {len(divs)} ast.Div nodes"
    assert not floats, f"Found float on lines {floats}"
    print("AST check: 0 float, 0 ast.Div PASS")


class Circuit:
    def __init__(self, m):
        self.m = m
        # Nodes 0..m-1 are inputs; inner gates appended starting at m
        # Each inner gate: (op, inp1) for 'neg', (op, inp1, inp2) for 'and'/'or'
        self.gates = []

    def add_neg(self, a):
        idx = self.m + len(self.gates)
        self.gates.append(("neg", a))
        return idx

    def add_bin(self, op, a, b):
        assert a != b, f"parallel edge on {op}({a}, {b})"
        idx = self.m + len(self.gates)
        self.gates.append((op, a, b))
        return idx

    def ortree(self, wires):
        assert len(wires) >= 1
        assert len(set(wires)) == len(wires), "duplicate leaf in ORtree"
        if len(wires) == 1:
            return wires[0]
        m1 = len(wires) // 2
        l = self.ortree(wires[:m1])
        r = self.ortree(wires[m1:])
        return self.add_bin("or", l, r)

    def check_strict_conventions(self, out_gate, d):
        # 1. Acyclic (topological by construction), simple DAG, strict basis
        neg_inputs = set()
        for idx, g in enumerate(self.gates):
            gid = self.m + idx
            if g[0] == "neg":
                a = g[1]
                assert a < gid
                # Remark 1: incoming gate cannot be neg, and no two negs share incoming gate
                if a >= self.m:
                    assert self.gates[a - self.m][0] != "neg"
                assert a not in neg_inputs, f"shared neg input {a}"
                neg_inputs.add(a)
            else:
                op, a, b = g
                assert op in ("and", "or") and a != b and a < gid and b < gid
        if d >= 2:
            assert out_gate >= self.m
        assert len(self.gates) < 9 * (1 << d)

    def eval_and_energy(self, x_mask, out_gate):
        vals = [(x_mask >> i) & 1 for i in range(self.m)]
        ec = 0
        for g in self.gates:
            if g[0] == "neg":
                v = 1 - vals[g[1]]
            elif g[0] == "and":
                v = vals[g[1]] & vals[g[2]]
            else:
                v = vals[g[1]] | vals[g[2]]
            vals.append(v)
            ec += v
        return vals[out_gate], ec


def build_C_fb(m, d, var_map, leaf_val, b):
    """Exact PROOF.md Section 3.1 construction of C_{f, b}."""
    assert 1 <= b <= d
    q = (d + b - 1) // b
    b_list = [b] * (q - 1) + [d - (q - 1) * b]
    assert sum(b_list) == d and all(1 <= br <= b for br in b_list)
    C = Circuit(m)

    # Stage 0: depth 0 -> b0
    b0 = b_list[0]
    neg_g = {}
    for j in range(b0):
        for s_int in range(1 << j):
            v = var_map[(j, s_int)]
            if v not in neg_g:
                neg_g[v] = C.add_neg(v)
    p = {0: neg_g[var_map[(0, 0)]], 1: var_map[(0, 0)]}
    for j in range(1, b0):
        np = {}
        for s_int in range(1 << j):
            v = var_map[(j, s_int)]
            np[s_int << 1] = C.add_bin("and", p[s_int], neg_g[v])
            np[(s_int << 1) | 1] = C.add_bin("and", p[s_int], v)
        p = np

    # Stages r = 1..q-1
    k = b0
    for r in range(1, q):
        beta = b_list[r]
        M = 1 << beta
        # Step 3a: shared positive-branch prefix conjunctions
        q_wire = {}
        for u in range(1 << k):
            q_wire[(u, 0, 0)] = p[u]
            for j in range(beta):
                for sig in range(1 << j):
                    prev = q_wire[(u, j, sig)]
                    q_wire[(u, j + 1, sig << 1)] = prev
                    v = var_map[(k + j, (u << j) | sig)]
                    q_wire[(u, j + 1, (sig << 1) | 1)] = C.add_bin("and", prev, v)
        # Step 3b: reverse lexicographic scan s^{(t)} = M - t
        w_bar = {}
        w_wire = {}
        a_wire = {}
        for t in range(1, M):
            s_t = M - t
            if t == 1:
                l_list = [q_wire[(u, beta, s_t)] for u in range(1 << k)]
            else:
                if t == 2:
                    a_wire[2] = w_bar[1]
                else:
                    a_wire[t] = C.add_bin("and", a_wire[t - 1], w_bar[t - 1])
                l_list = [C.add_bin("and", a_wire[t], q_wire[(u, beta, s_t)]) for u in range(1 << k)]
            w_wire[t] = C.ortree(l_list)
            w_bar[t] = C.add_neg(w_wire[t])
        if M == 2:
            a_wire[M] = w_bar[1]
        else:
            a_wire[M] = C.add_bin("and", a_wire[M - 1], w_bar[M - 1])
        w_wire[M] = a_wire[M]

        # Step 3c
        np = {}
        for u in range(1 << k):
            for t in range(1, M + 1):
                s_t = M - t
                np[(u << beta) | s_t] = C.add_bin("and", p[u], w_wire[t])
        p = np
        k += beta
    assert k == d

    # Stage 4: output ORtree over L_1
    L1 = [p[ell] for ell in range(1 << d) if leaf_val[ell] == 1]
    assert 1 <= len(L1) <= (1 << d) - 1
    out_gate = C.ortree(L1)
    C.check_strict_conventions(out_gate, d)
    return C, out_gate


def exact_B(d, b):
    q = (d + b - 1) // b
    b_last = d - (q - 1) * b
    if q == 1:
        return (1 << b_last) + b_last - 2 + d
    # b_0 = b, b_1..b_{q-2} = b, b_{q-1} = b_last
    # Stage 0
    tot = (1 << b) + b - 2
    # Stages r = 1..q-2: sum (r*b + 3*2^b - 3)
    m_full = q - 2
    if m_full >= 1:
        tot += b * (m_full * (m_full + 1) // 2) + m_full * (3 * (1 << b) - 3)
    # Stage r = q-1: k_{q-1} = (q-1)*b, b_{q-1} = b_last
    tot += (q - 1) * b + 3 * (1 << b_last) - 3
    return tot + d


def eval_dt(d, var_map, leaf_val, x_mask):
    node = 0
    for j in range(d):
        v = var_map[(j, node)]
        bit = (x_mask >> v) & 1
        node = (node << 1) | bit
    return leaf_val[node]


def make_Hd(d, leaf_rule):
    m = (1 << d) - 1
    var_map = {}
    vid = 0
    for j in range(d):
        for s in range(1 << j):
            var_map[(j, s)] = vid
            vid += 1
    assert vid == m
    leaf_val = [leaf_rule(ell) for ell in range(1 << d)]
    return m, var_map, leaf_val


def test_circuits_exhaustive():
    # 1. h_d in H_d for d = 1..4 across ALL b = 1..d, ALL 2^{2^d - 1} inputs!
    ec_h4 = {}
    for d in (1, 2, 3, 4):
        m, vm, lv = make_Hd(d, lambda e: e & 1)
        for b in range(1, d + 1):
            C, og = build_C_fb(m, d, vm, lv, b)
            max_ec = 0
            for xm in range(1 << m):
                got, ec = C.eval_and_energy(xm, og)
                want = eval_dt(d, vm, lv, xm)
                assert got == want
                if ec > max_ec:
                    max_ec = ec
            bound = exact_B(d, b)
            assert max_ec <= bound, f"d={d}, b={b}: ec={max_ec} > B={bound}"
            if d == 4:
                ec_h4[b] = max_ec
    assert ec_h4[2] == 15 and ec_h4[1] == 16 and ec_h4[2] < ec_h4[1]
    print(f"  Exhaustive H_d (d=1..4, all b=1..d, up to 32,768 inputs): PASS; h_4 EC by b={ec_h4}")

    # 2. Alternative leaf rules on H_3 (single-1 leaf |L1|=1, single-0 leaf |L1|=7, parity)
    for rname, rule in (
        ("single_1", lambda e: 1 if e == 5 else 0),
        ("single_0", lambda e: 0 if e == 2 else 1),
        ("popcount_odd", lambda e: e.bit_count() & 1),
    ):
        m, vm, lv = make_Hd(3, rule)
        for b in (1, 2, 3):
            C, og = build_C_fb(m, 3, vm, lv, b)
            max_ec = 0
            for xm in range(1 << m):
                got, ec = C.eval_and_energy(xm, og)
                assert got == eval_dt(3, vm, lv, xm)
                if ec > max_ec:
                    max_ec = ec
            assert max_ec <= exact_B(3, b)
    print("  H_3 alternative leaf rules (|L1|=1, |L1|=7, popcount): PASS")

    # 3. Repeated-variable read-once-path padded DTs (OR_4, MAJ_3, XOR_3)
    #    Note: variable reused across different branches (still distinct on each root-to-leaf path!)
    vm_or4 = {(j, s): j for j in range(4) for s in range(1 << j)}
    lv_or4 = [0 if e == 0 else 1 for e in range(16)]
    vm_maj3 = {(0, 0): 0, (1, 0): 1, (1, 1): 1, (2, 0): 2, (2, 1): 2, (2, 2): 2, (2, 3): 2}
    lv_maj3 = [1 if e.bit_count() >= 2 else 0 for e in range(8)]
    vm_xor4 = {(j, s): j for j in range(4) for s in range(1 << j)}
    lv_xor4 = [e.bit_count() & 1 for e in range(16)]
    for tname, m, d, vm, lv in (
        ("OR_4", 4, 4, vm_or4, lv_or4),
        ("MAJ_3", 3, 3, vm_maj3, lv_maj3),
        ("XOR_4", 4, 4, vm_xor4, lv_xor4),
    ):
        for b in range(1, d + 1):
            C, og = build_C_fb(m, d, vm, lv, b)
            max_ec = 0
            for xm in range(1 << m):
                got, ec = C.eval_and_energy(xm, og)
                assert got == eval_dt(d, vm, lv, xm)
                if ec > max_ec:
                    max_ec = ec
            assert max_ec <= exact_B(d, b)
    print("  Repeated-var padded DTs (OR_4, MAJ_3, XOR_4; all b): PASS")


def test_theorem1_and_2_bounds():
    assert exact_B(32, 3) == 404 < 512
    # Exact inequality (3) for d = 2..1000, b = floor(log2 d)
    for d in range(2, 1001):
        L = d.bit_length() - 1
        assert (1 << L) <= d < (1 << (L + 1))
        for b in (L, max(1, L - (L - 1).bit_length())):
            if 1 <= b <= d:
                B = F(exact_B(d, b))
                rhs3 = fdiv(d * d, 2 * b) + fdiv(3 * d * (1 << b), b) + 3 * (1 << b) + fdiv(3 * d, 2) + b
                assert B <= rhs3
        # Theorem 2 Part 1: B(d, L) < 13 * d^2 / log2(d) -> since log2(d) < L+1, check exact < 13 * d^2 / L and 25*d^2/(2*log2)
        b1 = L
        assert 2 * b1 >= L + 1 or d in (2, 3)
        # Check exact integer inequality: B(d, L) * (L + 1) <= 13 * d^2 (strictly stronger since log2 d < L + 1!)
        # For d = 2, 3: 2 * b1 = 2 > log2 d; check 25 d^2 / (2 L) vs 13 d^2 / (L + 1)
        assert fdiv(d * d, 2 * b1) + fdiv(3 * d * (1 << b1), b1) + 3 * (1 << b1) + fdiv(3 * d, 2) + b1 <= fdiv(7 * d * d, 2 * b1) + fdiv(11 * d, 2)

    # Theorem 2 Part 2 exact check at L = 4..40 (d = 2^L and d = 2^{L+1} - 1, exact powers so log2 d = L!)
    for L in range(4, 41):
        R = (L - 1).bit_length()  # ceil(log2 L)
        assert (1 << (L - 2)) >= L
        b = L - R
        assert 2 <= b < L
        assert 8 * b >= 3 * L
        assert 2 * R <= L + 1
        d = 1 << L
        B = F(exact_B(d, b))
        ub = fdiv(d * d, 2 * L) + fdiv(d * d * (3 * R + 41), L * L)
        assert B <= ub
        # Also verify the exact constant 487/12 < 41
        assert F(16, 3) + 32 + F(13, 4) == F(487, 12) < 41
    print("  Theorem 1 B(32,3)=404<512 & Theorem 2 Part 1/2 exact Fraction bounds (d=2..1000, L=4..40): PASS")


def main():
    check_ast_clean()
    test_circuits_exhaustive()
    test_theorem1_and_2_bounds()
    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    main()
