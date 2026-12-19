"""Self-contained zero-float verifier for GHR95 B.5.2 (GEPPFF) P-completeness.

Verifies over prime fields F_p (p in {2,3,5,7,11,13,257,65537}) and prime-power
extension fields F_4, F_8, F_9 (exact polynomial arithmetic, zero floats, zero
true division):
  1. Exact block behavior of INPUT, AND, FANOUT-NOT, and the output probe.
  2. Exact Wire Transport Lemma (Lemma 1) across gaps and crossing wires.
  3. Exact pivot-transcript equality across all three standard pivoting rules:
       - first_nonzero
       - max_residue  (0 < 1 < ... < p-1, smallest-row tie-break)
       - max_abs      (symmetric reps in (-p/2, p/2], smallest-row tie-break)
     and confirms every intermediate matrix entry lies strictly in {-1, 0, +1}.
  4. Exact output query agreement for BOTH:
       - post-elimination upper-triangular matrix U[:, l] (d1 iff 0, d2 iff 1)
       - pre-pivot matrix A^(l)[:, l] (d1 iff 0, d2 iff 1)
       - pre-pivot matrix A^(d1)[d1:, d1] (d1 iff 1, s_out+5 iff 0)
  5. Exhaustive truth tables on multi-gate circuits (incl. MAJ3, XOR3, full adder)
     and 100 random circuits (up to 25 gates, unbounded fanout).
"""

import ast
import random
from pathlib import Path


# ---------------------------------------------------------------------------
# Exact field arithmetic (F_p and F_{p^d} = F_p[t] / (mod_poly))
# ---------------------------------------------------------------------------

class PrimeField:
    def __init__(self, p):
        self.p = p
        self.name = f"F_{p}"
        self.zero = 0
        self.one = 1
        self.neg_one = (-1) % p

    def norm(self, x):
        return x % self.p

    def add(self, a, b):
        return (a + b) % self.p

    def sub(self, a, b):
        return (a - b) % self.p

    def mul(self, a, b):
        return (a * b) % self.p

    def inv(self, a):
        assert a != 0
        return pow(a, -1, self.p)

    def is_zero(self, a):
        return a == 0

    def mag_res(self, a):
        return a

    def mag_abs(self, a):
        return a if a <= self.p - a else self.p - a

    def is_in_0_1_neg1(self, a):
        return a == 0 or a == 1 or a == self.neg_one


class ExtField:
    """F_{p^d} represented as tuples of length d over F_p mod monic irred poly."""

    def __init__(self, p, mod_poly, name):
        self.p = p
        self.mod = mod_poly  # length d+1, mod[-1] == 1
        self.d = len(mod_poly) - 1
        self.name = name
        self.zero = (0,) * self.d
        self.one = (1,) + (0,) * (self.d - 1)
        self.neg_one = ((-1) % p,) + (0,) * (self.d - 1)

    def norm(self, x):
        if isinstance(x, int):
            return (x % self.p,) + (0,) * (self.d - 1)
        return tuple(c % self.p for c in x)

    def add(self, a, b):
        return tuple((a[i] + b[i]) % self.p for i in range(self.d))

    def sub(self, a, b):
        return tuple((a[i] - b[i]) % self.p for i in range(self.d))

    def mul(self, a, b):
        p, d = self.p, self.d
        res = [0] * (2 * d - 1)
        for i in range(d):
            for j in range(d):
                res[i + j] = (res[i + j] + a[i] * b[j]) % p
        for k in range(2 * d - 2, d - 1, -1):
            c = res[k]
            if c:
                for j in range(d):
                    res[k - d + j] = (res[k - d + j] - c * self.mod[j]) % p
        return tuple(res[:d])

    def inv(self, a):
        assert not self.is_zero(a)
        # Fermat's little theorem in F_{p^d}: a^(p^d - 2)
        e = self.p ** self.d - 2
        res = self.one
        base = a
        while e > 0:
            if e & 1:
                res = self.mul(res, base)
            base = self.mul(base, base)
            e >>= 1
        assert self.mul(a, res) == self.one
        return res

    def is_zero(self, a):
        return all(c == 0 for c in a)

    def is_in_0_1_neg1(self, a):
        return a == self.zero or a == self.one or a == self.neg_one


# ---------------------------------------------------------------------------
# Exact GEPP (column-indexed k = 0..n-1, searching rows i >= k, skip zero col)
# ---------------------------------------------------------------------------

def gepp_run(A_int, field, mode="first", track_cols=(), check_ternary=True):
    n = len(A_int)
    A = [[field.norm(x) for x in row] for row in A_int]
    transcript = []
    snapshots = {}
    for k in range(n):
        if k in track_cols:
            snapshots[k] = [row[k] for row in A]
        if mode == "first":
            piv = next((i for i in range(k, n) if not field.is_zero(A[i][k])), None)
        elif mode == "max_res":
            best = 0
            piv = None
            for i in range(k, n):
                if not field.is_zero(A[i][k]):
                    m = field.mag_res(A[i][k])
                    if m > best:
                        best = m
                        piv = i
        elif mode == "max_abs":
            best = 0
            piv = None
            for i in range(k, n):
                if not field.is_zero(A[i][k]):
                    m = field.mag_abs(A[i][k])
                    if m > best:
                        best = m
                        piv = i
        else:
            raise ValueError(mode)
        transcript.append((k, piv))
        if piv is None:
            continue
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
        inv_p = field.inv(A[k][k])
        for i in range(k + 1, n):
            if not field.is_zero(A[i][k]):
                f = field.mul(A[i][k], inv_p)
                for j in range(k, n):
                    A[i][j] = field.sub(A[i][j], field.mul(f, A[k][j]))
                    if check_ternary:
                        assert field.is_in_0_1_neg1(A[i][j]), (
                            f"Non-ternary entry {A[i][j]} in {field.name} at k={k} ({i},{j})"
                        )
    return A, transcript, snapshots


def first_nonzero_row(col, field, start=0):
    for i in range(start, len(col)):
        if not field.is_zero(col[i]):
            return i
    return None


# ---------------------------------------------------------------------------
# Compiler from Boolean circuits (INPUT, NOT, AND, OR, NAND) to GEPPFF {0,1}
# ---------------------------------------------------------------------------

class GEPPFFCompiler:
    def __init__(self):
        self.entries = {}
        self.n = 0
        self.wires = []

    def _set(self, r, c, v):
        assert v in (0, 1)
        if v == 1:
            assert (r, c) not in self.entries, f"Collision at ({r}, {c})"
            self.entries[(r, c)] = 1

    def _alloc(self, k):
        s = self.n
        self.n += k
        return s

    def _wire_into(self, wid, r_dst, c_dst):
        d = self.wires[wid]
        assert d < r_dst and d < c_dst
        self._set(r_dst, d, 1)
        self._set(r_dst, c_dst, 1)

    def add_input(self, bit):
        s = self._alloc(1)
        if bit:
            self._set(s, s, 1)
        wid = len(self.wires)
        self.wires.append(s)
        return wid

    def add_fanout_not(self, w_in):
        s = self._alloc(5)
        self._wire_into(w_in, s, s)
        for dr, dc in [(1, 0), (1, 2), (1, 3), (3, 0), (3, 3), (4, 0), (4, 2), (4, 3), (4, 4)]:
            self._set(s + dr, s + dc, 1)
        wx = len(self.wires)
        self.wires.append(s + 3)
        wnx = len(self.wires)
        self.wires.append(s + 4)
        return wx, wnx

    def add_not(self, w_in):
        _, wnx = self.add_fanout_not(w_in)
        return wnx

    def add_and(self, w1, w2):
        s = self._alloc(3)
        self._wire_into(w1, s, s)
        self._wire_into(w2, s + 1, s + 1)
        self._set(s + 2, s, 1)
        self._set(s + 2, s + 1, 1)
        self._set(s + 2, s + 2, 1)
        wid = len(self.wires)
        self.wires.append(s + 2)
        return wid

    def add_output_probe(self, w_out):
        s_out = self.n
        w1, w2 = self.add_fanout_not(w_out)
        d1, d2 = self.wires[w1], self.wires[w2]
        assert d1 == s_out + 3 and d2 == s_out + 4
        l = self._alloc(3)  # allocates l = s_out+5, s_out+6, s_out+7
        assert l == s_out + 5
        self._set(s_out + 5, d1, 1)
        self._set(s_out + 5, l, 1)
        self._set(s_out + 6, d2, 1)
        self._set(s_out + 6, l, 1)
        return s_out, d1, d2, l

    def make_copies(self, wid, k):
        if k <= 1:
            return [wid]
        w1, nw = self.add_fanout_not(wid)
        w2 = self.add_not(nw)
        return self.make_copies(w1, k // 2) + self.make_copies(w2, k - k // 2)

    def build(self):
        A = [[0] * self.n for _ in range(self.n)]
        for (r, c), v in self.entries.items():
            A[r][c] = v
        return A


def compile_and_check_circuit(n_in, gates, in_vals, fields, check_modes=True):
    # True Boolean evaluation
    vals = list(in_vals)
    for op, ins in gates:
        if op == "NOT":
            vals.append(1 - vals[ins[0]])
        elif op == "AND":
            vals.append(vals[ins[0]] & vals[ins[1]])
        elif op == "OR":
            vals.append(vals[ins[0]] | vals[ins[1]])
        elif op == "NAND":
            vals.append(1 - (vals[ins[0]] & vals[ins[1]]))
        else:
            raise ValueError(op)
    expected = vals[-1]

    uses = [0] * (n_in + len(gates))
    for _, ins in gates:
        for idx in ins:
            uses[idx] += 1

    comp = GEPPFFCompiler()
    queues = []
    for i in range(n_in):
        w0 = comp.add_input(in_vals[i])
        queues.append(comp.make_copies(w0, max(1, uses[i])))
    for gi, (op, ins) in enumerate(gates):
        if op == "NOT":
            w = comp.add_not(queues[ins[0]].pop())
        elif op == "AND":
            w = comp.add_and(queues[ins[0]].pop(), queues[ins[1]].pop())
        elif op == "OR":
            na = comp.add_not(queues[ins[0]].pop())
            nb = comp.add_not(queues[ins[1]].pop())
            w = comp.add_not(comp.add_and(na, nb))
        elif op == "NAND":
            w = comp.add_not(comp.add_and(queues[ins[0]].pop(), queues[ins[1]].pop()))
        queues.append(comp.make_copies(w, max(1, uses[n_in + gi])))
    out_w = queues[-1].pop()
    s_out, d1, d2, l = comp.add_output_probe(out_w)
    A = comp.build()

    # Check entries strictly in {0, 1}
    assert all(x in (0, 1) for row in A for x in row)

    for F in fields:
        U, tr_first, snap = gepp_run(A, F, mode="first", track_cols=(d1, l), check_ternary=True)
        # Verify post-elimination U[:, l]
        idx_U = first_nonzero_row([U[i][l] for i in range(len(U))], F, start=0)
        exp_l = d2 if expected == 1 else d1
        assert idx_U == exp_l, f"{F.name} U[:,l]: got {idx_U}, exp {exp_l} (expected bit={expected})"
        # Verify pre-pivot A^(l)[:, l]
        idx_Al = first_nonzero_row(snap[l], F, start=0)
        assert idx_Al == exp_l, f"{F.name} A^(l)[:,l]: got {idx_Al}, exp {exp_l}"
        # Verify pre-pivot A^(d1)[d1:, d1]
        idx_Ad1 = first_nonzero_row(snap[d1], F, start=d1)
        exp_d1 = d1 if expected == 1 else s_out + 5
        assert idx_Ad1 == exp_d1, f"{F.name} A^(d1)[d1:,d1]: got {idx_Ad1}, exp {exp_d1}"

        if check_modes and isinstance(F, PrimeField):
            U_r, tr_r, _ = gepp_run(A, F, mode="max_res", check_ternary=True)
            U_a, tr_a, _ = gepp_run(A, F, mode="max_abs", check_ternary=True)
            assert tr_r == tr_first and U_r == U, f"{F.name} max_res transcript mismatch"
            assert tr_a == tr_first and U_a == U, f"{F.name} max_abs transcript mismatch"
    return len(A)


def check_no_floats_or_div():
    src = Path(__file__).read_text()
    tree = ast.parse(src)
    for node in ast.walk(tree):
        assert not isinstance(node, ast.Div), "Found forbidden true division (ast.Div)"
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Found forbidden float/complex constant {node.value!r}")


def main():
    check_no_floats_or_div()

    prime_fields = [PrimeField(p) for p in (2, 3, 5, 7, 11, 13, 257, 65537)]
    ext_fields = [
        ExtField(2, (1, 1, 1), "F_4"),      # t^2 + t + 1 over F_2
        ExtField(2, (1, 1, 0, 1), "F_8"),   # t^3 + t + 1 over F_2
        ExtField(3, (1, 0, 1), "F_9"),      # t^2 + 1 over F_3
    ]
    all_fields = prime_fields + ext_fields

    # 1. Exhaustive primitive gadget checks across ALL 11 fields
    for F in all_fields:
        # AND (3x3)
        for x in (0, 1):
            for y in (0, 1):
                M = [[x, 0, 0], [0, y, 0], [1, 1, 1]]
                U, tr0, _ = gepp_run(M, F, mode="first")
                assert U[2][2] == (F.one if (x & y) else F.zero)
                if isinstance(F, PrimeField):
                    assert gepp_run(M, F, mode="max_res")[1] == tr0
                    assert gepp_run(M, F, mode="max_abs")[1] == tr0
        # FANOUT-NOT (5x5)
        for x in (0, 1):
            M = [
                [x, 0, 0, 0, 0],
                [1, 0, 1, 1, 0],
                [0, 0, 0, 0, 0],
                [1, 0, 0, 1, 0],
                [1, 0, 1, 1, 1],
            ]
            U, tr0, _ = gepp_run(M, F, mode="first")
            assert U[3][3] == (F.one if x == 1 else F.zero)
            assert U[4][4] == (F.one if x == 0 else F.zero)
            assert U[3][4] == F.zero and U[4][3] == F.zero
            if isinstance(F, PrimeField):
                assert gepp_run(M, F, mode="max_res")[1] == tr0
                assert gepp_run(M, F, mode="max_abs")[1] == tr0
    print(f"[1/4] Primitive AND & FANOUT-NOT exact across {len(all_fields)} fields (incl. F_4, F_8, F_9): OK")

    # 2. Exhaustive structured circuits over ALL 11 fields
    structured = [
        # (x AND y) AND NOT(NOT(x) AND z)
        ("and_not_and", 3, [("NOT", (0,)), ("AND", (0, 1)), ("AND", (3, 2)), ("NOT", (5,)), ("AND", (4, 6))]),
        # MAJ3(x, y, z) = (x AND y) OR (x AND z) OR (y AND z)
        ("maj3", 3, [("AND", (0, 1)), ("AND", (0, 2)), ("AND", (1, 2)), ("OR", (3, 4)), ("OR", (6, 5))]),
        # XOR3(x, y, z)
        ("xor3", 3, [
            ("OR", (0, 1)), ("NAND", (0, 1)), ("AND", (3, 4)),
            ("OR", (5, 2)), ("NAND", (5, 2)), ("AND", (6, 7)),
        ]),
        # Full-adder carry_out(x, y, cin) == MAJ3(x, y, cin) + XOR(x, y) NAND cin
        ("carry_and_sum", 3, [
            ("OR", (0, 1)), ("NAND", (0, 1)), ("AND", (3, 4)),
            ("AND", (0, 1)), ("AND", (5, 2)), ("OR", (6, 7)), ("AND", (8, 5)),
        ]),
    ]
    checked_struct = 0
    for name, nin, gates in structured:
        for mask in range(1 << nin):
            in_vals = [(mask >> i) & 1 for i in range(nin)]
            compile_and_check_circuit(nin, gates, in_vals, all_fields, check_modes=True)
            checked_struct += 1
    print(f"[2/4] Structured circuits (32 truth-table rows x {len(all_fields)} fields x 3 pivot rules): OK ({checked_struct} rows)")

    # 3. 100 random circuits (up to 25 gates, unbounded fanout) over 6 fields
    rng = random.Random(20261212)
    test_fields = [PrimeField(2), PrimeField(3), PrimeField(5), PrimeField(7), ext_fields[0], ext_fields[2]]
    max_n = 0
    for trial in range(100):
        nin = rng.randint(2, 5)
        ng = rng.randint(5, 25)
        gates = []
        for g in range(ng):
            pool = list(range(nin + g))
            if rng.randrange(4) == 0:
                gates.append(("NOT", (rng.choice(pool),)))
            else:
                gates.append((rng.choice(["AND", "OR", "NAND"]), (rng.choice(pool), rng.choice(pool))))
        in_vals = [rng.randrange(2) for _ in range(nin)]
        sz = compile_and_check_circuit(nin, gates, in_vals, test_fields, check_modes=(trial < 25))
        if sz > max_n:
            max_n = sz
    print(f"[3/4] 100 random circuits (up to 25 gates, unbounded fanout, max matrix {max_n}x{max_n}) x 6 fields: OK")

    # 4. Corollary 2: Unimodular M = [[A, I_n], [I_n, 0]] (det=(-1)^n, zero skipped cols, Conv A == Conv B!)
    def build_M(A_mat):
        n0 = len(A_mat)
        M = [[0] * (2 * n0) for _ in range(2 * n0)]
        for i in range(n0):
            for j in range(n0):
                M[i][j] = A_mat[i][j]
            M[i][n0 + i] = 1
            M[n0 + i][i] = 1
        return M

    cor2_cases = [
        (3, structured[0][2], [(m >> i) & 1 for i in range(3)]) for m in range(8)
    ]
    for _ in range(12):
        nin = rng.randint(2, 4)
        ng = rng.randint(4, 12)
        gs = [
            (("NOT", (rng.randrange(nin + g),)) if rng.randrange(4) == 0
             else (rng.choice(["AND", "OR", "NAND"]), (rng.randrange(nin + g), rng.randrange(nin + g))))
            for g in range(ng)
        ]
        cor2_cases.append((nin, gs, [rng.randrange(2) for _ in range(nin)]))

    cor2_fields = [PrimeField(2), PrimeField(3), PrimeField(5), PrimeField(13), PrimeField(257), ext_fields[0], ext_fields[2]]
    max_2n = 0
    for nin, gs, ivs in cor2_cases:
        vals = list(ivs)
        for op, ins in gs:
            if op == "NOT":
                vals.append(1 - vals[ins[0]])
            elif op == "AND":
                vals.append(vals[ins[0]] & vals[ins[1]])
            elif op == "OR":
                vals.append(vals[ins[0]] | vals[ins[1]])
            else:
                vals.append(1 - (vals[ins[0]] & vals[ins[1]]))
        exp_bit = vals[-1]
        uses = [0] * (nin + len(gs))
        for _, ins in gs:
            for u in ins:
                uses[u] += 1
        comp = GEPPFFCompiler()
        qs = [comp.make_copies(comp.add_input(ivs[i]), max(1, uses[i])) for i in range(nin)]
        for gi, (op, ins) in enumerate(gs):
            if op == "NOT":
                w = comp.add_not(qs[ins[0]].pop())
            elif op == "AND":
                w = comp.add_and(qs[ins[0]].pop(), qs[ins[1]].pop())
            elif op == "OR":
                w = comp.add_not(comp.add_and(comp.add_not(qs[ins[0]].pop()), comp.add_not(qs[ins[1]].pop())))
            else:
                w = comp.add_not(comp.add_and(qs[ins[0]].pop(), qs[ins[1]].pop()))
            qs.append(comp.make_copies(w, max(1, uses[nin + gi])))
        s_out, d1, d2, l = comp.add_output_probe(qs[-1].pop())
        M = build_M(comp.build())
        if len(M) > max_2n:
            max_2n = len(M)
        exp_l = d2 if exp_bit == 1 else d1
        exp_d1 = d1 if exp_bit == 1 else s_out + 5
        for F in cor2_fields:
            U_M, tr_M, snap_M = gepp_run(M, F, mode="first", track_cols=(d1, l), check_ternary=False)
            assert all(piv is not None for _, piv in tr_M), f"Skipped col in unimodular M over {F.name}"
            assert first_nonzero_row([U_M[i][l] for i in range(len(M))], F) == exp_l
            assert first_nonzero_row(snap_M[l], F) == exp_l
            assert first_nonzero_row(snap_M[d1], F, start=d1) == exp_d1
    print(f"[4/5] Corollary 2 unimodular M=[[A,I_n],[I_n,0]] ({len(cor2_cases)} cases x {len(cor2_fields)} fields, max {max_2n}x{max_2n}, 0 skipped cols): OK")

    # 5. Zero-float / zero-ast.Div confirmation
    print("[5/5] AST zero-float / zero-ast.Div check & ternary {-1,0,1} invariant: OK")
    print("PASS")


if __name__ == "__main__":
    main()
