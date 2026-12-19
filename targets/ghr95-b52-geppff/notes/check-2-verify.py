"""Independent zero-float/zero-Div verifier for ghr95-b52-geppff.

Written strictly from:
  - GHR95 B.5.2 (p. 229) & A.8.4 (pp. 187-188)
    (verified via yancouto/p-completeness-compendium geppff.md & gepp.md)
  - targets/ghr95-b52-geppff/PROOF.md
  - Triage Corollary 2 unimodular block matrix M = [[A, I_n], [I_n, 0]]

Does NOT read, import, or consult verify.py or any author script in notes/.
Pure Python stdlib, exact finite-field arithmetic (prime F_p and extension F_{p^d}),
zero floating point, zero ast.Div.
"""

import random


# ---------------------------------------------------------------------------
# Exact finite fields (prime F_p and polynomial quotient F_p[t] / (irr))
# ---------------------------------------------------------------------------

class PrimeField:
    def __init__(self, p):
        self.p = p
        self.name = f"F_{p}"

    def zero(self): return 0
    def one(self): return 1
    def from_int(self, x): return x % self.p
    def is_zero(self, x): return x == 0
    def add(self, a, b): return (a + b) % self.p
    def sub(self, a, b): return (a - b) % self.p
    def mul(self, a, b): return (a * b) % self.p
    def inv(self, a):
        assert a != 0
        return pow(a, self.p - 2, self.p)
    def neg(self, a): return (-a) % self.p
    def mag_residue(self, a): return a
    def mag_abs(self, a):
        # Symmetric representative in (-p/2, p/2]
        return a if 2 * a <= self.p else self.p - a


class ExtField:
    """F_p[t] / (irr), irr monic tuple low-to-high."""
    def __init__(self, p, irr, name):
        self.p = p
        self.irr = irr
        self.deg = len(irr) - 1
        self.name = name

    def _trim(self, poly):
        out = [c % self.p for c in poly]
        # Reduce mod irr
        while len(out) >= len(self.irr):
            coef = out[-1]
            if coef:
                shift = len(out) - len(self.irr)
                for i, c in enumerate(self.irr):
                    out[shift + i] = (out[shift + i] - coef * c) % self.p
            out.pop()
        out.extend([0] * (self.deg - len(out)))
        return tuple(out)

    def zero(self): return (0,) * self.deg
    def one(self): return (1,) + (0,) * (self.deg - 1)
    def from_int(self, x): return (x % self.p,) + (0,) * (self.deg - 1)
    def is_zero(self, x): return all(c == 0 for c in x)
    def add(self, a, b): return tuple((x + y) % self.p for x, y in zip(a, b))
    def sub(self, a, b): return tuple((x - y) % self.p for x, y in zip(a, b))
    def neg(self, a): return tuple((-x) % self.p for x in a)
    def mul(self, a, b):
        res = [0] * (2 * self.deg - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                res[i + j] = (res[i + j] + x * y) % self.p
        return self._trim(res)
    def inv(self, a):
        assert not self.is_zero(a)
        # Extended Euclidean algorithm over F_p[t]
        def strip(v):
            w = list(v)
            while w and w[-1] == 0:
                w.pop()
            return w
        def poly_divmod(u, v):
            u = strip(u)
            v = strip(v)
            q = [0] * max(0, len(u) - len(v) + 1)
            inv_lc = pow(v[-1], self.p - 2, self.p)
            while len(u) >= len(v):
                shift = len(u) - len(v)
                c = (u[-1] * inv_lc) % self.p
                q[shift] = c
                for i, cv in enumerate(v):
                    u[shift + i] = (u[shift + i] - c * cv) % self.p
                u = strip(u)
            return q, u
        def poly_sub_mul(a_, q_, b_):
            res = list(a_)
            need = len(q_) + len(b_) - 1 if (q_ and b_) else 0
            if len(res) < need:
                res.extend([0] * (need - len(res)))
            for i, ci in enumerate(q_):
                for j, cj in enumerate(b_):
                    res[i + j] = (res[i + j] - ci * cj) % self.p
            return strip(res)
        r0, r1 = strip(self.irr), strip(a)
        s0, s1 = [], [1]
        while r1:
            q, r2 = poly_divmod(r0, r1)
            s2 = poly_sub_mul(s0, q, s1)
            r0, r1 = r1, r2
            s0, s1 = s1, s2
        assert len(r0) == 1
        inv_c = pow(r0[0], self.p - 2, self.p)
        return self._trim([(c * inv_c) % self.p for c in s0])
    def mag_residue(self, a):
        # Not uniquely ordered for extension fields; only use first_nonzero
        return 1 if not self.is_zero(a) else 0
    def mag_abs(self, a):
        return 1 if not self.is_zero(a) else 0


# ---------------------------------------------------------------------------
# GEPP engine (exact transcripts, PA = LU verification, rank-cursor mode)
# ---------------------------------------------------------------------------

def run_gepp(A_int, field, rule, use_rank_cursor=False, watch_cols=()):
    """Execute exact GEPP on integer {0,1} matrix A_int over field.

    Returns (U, transcript, snapshots, L_mat, perm) where:
      - transcript: tuple of (k, piv_row, elim_rows)
      - snapshots[c]: copy of column c of A^{(c)} right before iteration c
      - Also asserts EVERY intermediate entry stays in {0, 1, -1} (for A)!
    """
    n = len(A_int)
    M = [[field.from_int(x) for x in row] for row in A_int]
    L_mat = [[field.one() if i == j else field.zero() for j in range(n)] for i in range(n)]
    perm = list(range(n))
    z = field.zero()
    o = field.one()
    neg_o = field.neg(o)
    allowed_01m1 = {z, o, neg_o}
    transcript = []
    snapshots = {}
    all_in_01m1 = True
    r = 0  # separate rank cursor (used iff use_rank_cursor=True)

    for k in range(n):
        row_start = r if use_rank_cursor else k
        if k in watch_cols:
            snapshots[k] = [M[i][k] for i in range(n)]
        # Pick pivot in M[row_start..n-1][k]
        piv = None
        best_mag = -1
        for i in range(row_start, n):
            val = M[i][k]
            if field.is_zero(val):
                continue
            if rule == "first_nonzero":
                piv = i
                break
            elif rule == "max_residue":
                mag = field.mag_residue(val)
                if mag > best_mag:
                    best_mag = mag
                    piv = i
            elif rule == "max_abs":
                mag = field.mag_abs(val)
                if mag > best_mag:
                    best_mag = mag
                    piv = i
            else:
                raise ValueError(rule)
        if piv is None:
            transcript.append((k, None, ()))
            continue
        if piv != row_start:
            M[row_start], M[piv] = M[piv], M[row_start]
            perm[row_start], perm[piv] = perm[piv], perm[row_start]
            for j in range(row_start):
                L_mat[row_start][j], L_mat[piv][j] = L_mat[piv][j], L_mat[row_start][j]
        pv_inv = field.inv(M[row_start][k])
        elims = []
        for j in range(row_start + 1, n):
            if not field.is_zero(M[j][k]):
                fac = field.mul(M[j][k], pv_inv)
                L_mat[j][row_start] = fac
                M[j][k] = z
                for c in range(k + 1, n):
                    prod = field.mul(fac, M[row_start][c])
                    nv = field.sub(M[j][c], prod)
                    M[j][c] = nv
                    if nv not in allowed_01m1:
                        all_in_01m1 = False
                elims.append(j)
        transcript.append((k, piv, tuple(elims)))
        r += 1
    return M, tuple(transcript), snapshots, all_in_01m1, L_mat, perm


def check_pa_eq_lu(A_int, L_mat, U_mat, perm, field):
    """Verify exact matrix equality P * A == L * U over field."""
    n = len(A_int)
    for i in range(n):
        orig_row = A_int[perm[i]]
        for j in range(n):
            lhs = field.from_int(orig_row[j])
            rhs = field.zero()
            for t in range(n):
                if not field.is_zero(L_mat[i][t]) and not field.is_zero(U_mat[t][j]):
                    rhs = field.add(rhs, field.mul(L_mat[i][t], U_mat[t][j]))
            assert lhs == rhs, f"PA != LU at ({i},{j}) over {field.name}"


# ---------------------------------------------------------------------------
# Reduction from arbitrary Boolean circuit C -> A in {0,1}^{n x n} (PROOF.md)
# ---------------------------------------------------------------------------

def eval_circuit(inputs, gates):
    """gates: list of (op, args) with op in ('AND', 'OR', 'NAND', 'NOT')."""
    vals = list(inputs)
    for op, args in gates:
        if op == "NOT":
            vals.append(1 - vals[args[0]])
        elif op == "AND":
            vals.append(vals[args[0]] & vals[args[1]])
        elif op == "OR":
            vals.append(vals[args[0]] | vals[args[1]])
        elif op == "NAND":
            vals.append(1 - (vals[args[0]] & vals[args[1]]))
        else:
            raise ValueError(op)
    return vals


def reduce_circuit_to_geppff(inputs, gates):
    """Build exact {0,1} matrix A following PROOF.md Sec 2-3."""
    # First rewrite OR/NAND into {INPUT, NOT, AND}
    m = len(inputs)
    norm_nodes = [("IN", b) for b in inputs]
    remap = list(range(m))
    for op, args in gates:
        if op == "NOT":
            a = remap[args[0]]
            idx = len(norm_nodes)
            norm_nodes.append(("NOT", a))
        elif op == "AND":
            a, b = remap[args[0]], remap[args[1]]
            idx = len(norm_nodes)
            norm_nodes.append(("AND", a, b))
        elif op == "NAND":
            a, b = remap[args[0]], remap[args[1]]
            t = len(norm_nodes)
            norm_nodes.append(("AND", a, b))
            idx = len(norm_nodes)
            norm_nodes.append(("NOT", t))
        elif op == "OR":
            a, b = remap[args[0]], remap[args[1]]
            na = len(norm_nodes); norm_nodes.append(("NOT", a))
            nb = len(norm_nodes); norm_nodes.append(("NOT", b))
            t = len(norm_nodes); norm_nodes.append(("AND", na, nb))
            idx = len(norm_nodes); norm_nodes.append(("NOT", t))
        remap.append(idx)
    out_node = remap[-1]

    # Count consumers of each node and build single-fanout wire allocation
    consumers = [[] for _ in range(len(norm_nodes))]
    for i, node in enumerate(norm_nodes):
        if node[0] == "NOT":
            consumers[node[1]].append((i, 0))
        elif node[0] == "AND":
            consumers[node[1]].append((i, 0))
            consumers[node[2]].append((i, 1))
    # Track blocks and wires
    # Each block: (size, local_entries, input_slots [(wire_id, local_row, local_col)], out_local_cols)
    blocks = []
    cur_start = 0
    # Store available diagonal wire IDs for each norm_node (expanded via binary FANOUT-NOT + NOT tree!)
    slot_wire = {}  # (node_i, slot) -> diag_idx

    def add_block(size, local_1s):
        nonlocal cur_start
        s = cur_start
        cur_start += size
        blocks.append((s, size, local_1s))
        return s

    wire_links = []  # (d_prod, r_dst, c_dst)

    def emit_fn(src_diag):
        s = add_block(5, [
            (1, 0), (1, 2), (1, 3),
            (3, 0), (3, 3),
            (4, 0), (4, 2), (4, 3), (4, 4),
        ])
        wire_links.append((src_diag, s, s))
        return s + 3, s + 4  # (x, 1 - x)

    def emit_not(src_diag):
        _, w_neg = emit_fn(src_diag)
        return w_neg

    def expand_fanout(src_diag, need):
        if need == 0:
            return []
        if need == 1:
            return [src_diag]
        copies = [src_diag]
        while len(copies) < need:
            w = copies.pop(0)
            wx, wneg = emit_fn(w)
            wx2 = emit_not(wneg)
            copies.extend([wx, wx2])
        return copies

    for i, node in enumerate(norm_nodes):
        if node[0] == "IN":
            s = add_block(1, [(0, 0)] if node[1] == 1 else [])
            d_out = s
        elif node[0] == "NOT":
            d_out = emit_not(slot_wire[(i, 0)])
        else:
            assert node[0] == "AND"
            s = add_block(3, [(2, 0), (2, 1), (2, 2)])
            wire_links.append((slot_wire[(i, 0)], s, s))
            wire_links.append((slot_wire[(i, 1)], s + 1, s + 1))
            d_out = s + 2
        if i == out_node:
            cons = list(consumers[i]) + [("PROBE", 0)]
        else:
            cons = list(consumers[i])
        wires = expand_fanout(d_out, len(cons))
        for (dst_node, dst_slot), wd in zip(cons, wires):
            slot_wire[(dst_node, dst_slot)] = wd

    # Final output probe: FANOUT-NOT + 3 extra rows/cols
    s_out = add_block(5, [
        (1, 0), (1, 2), (1, 3),
        (3, 0), (3, 3),
        (4, 0), (4, 2), (4, 3), (4, 4),
    ])
    wire_links.append((slot_wire[("PROBE", 0)], s_out, s_out))
    d1, d2 = s_out + 3, s_out + 4
    l_col = s_out + 5
    n = s_out + 8
    A = [[0] * n for _ in range(n)]
    for s, sz, local_1s in blocks:
        for lr, lc in local_1s:
            A[s + lr][s + lc] = 1
    for dp, rd, cd in wire_links:
        assert rd > dp and cd > dp
        A[rd][dp] = 1
        A[rd][cd] = 1
    A[s_out + 5][d1] = 1
    A[s_out + 5][l_col] = 1
    A[s_out + 6][d2] = 1
    A[s_out + 6][l_col] = 1
    return A, d1, d2, l_col, s_out


def build_unimodular(A):
    """Build 2n x 2n unimodular block matrix M = [[A, I_n], [I_n, 0]] (det = +-1)."""
    n = len(A)
    M = [[0] * (2 * n) for _ in range(2 * n)]
    for i in range(n):
        for j in range(n):
            M[i][j] = A[i][j]
        M[i][n + i] = 1
        M[n + i][i] = 1
    return M


def first_nz(col, field, start=0):
    for i in range(start, len(col)):
        if not field.is_zero(col[i]):
            return i
    return None


def main():
    fields_prime = [PrimeField(p) for p in (2, 3, 5, 7, 11, 13, 257)]
    fields_ext = [
        ExtField(2, (1, 1, 1), "F_4"),          # t^2 + t + 1
        ExtField(2, (1, 1, 0, 1), "F_8"),       # t^3 + t + 1
        ExtField(3, (1, 0, 1), "F_9"),          # t^2 + 1
    ]
    all_fields = fields_prime + fields_ext

    # 1. Structured circuits across all 10 fields and all 3 pivot rules (+ unimodular M!)
    structured = [
        ("IN0", [0], []),
        ("IN1", [1], []),
        *[("AND", [x, y], [("AND", (0, 1))]) for x in (0, 1) for y in (0, 1)],
        *[("OR", [x, y], [("OR", (0, 1))]) for x in (0, 1) for y in (0, 1)],
        *[("NAND", [x, y], [("NAND", (0, 1))]) for x in (0, 1) for y in (0, 1)],
        *[("NOT", [x], [("NOT", (0,))]) for x in (0, 1)],
        *[("XOR", [x, y], [("NAND", (0, 1)), ("NAND", (0, 2)), ("NAND", (2, 1)), ("NAND", (3, 4))])
          for x in (0, 1) for y in (0, 1)],
        *[("MAJ3", [x, y, z], [("AND", (0, 1)), ("AND", (1, 2)), ("AND", (0, 2)), ("OR", (3, 4)), ("OR", (5, 6))])
          for x in (0, 1) for y in (0, 1) for z in (0, 1)],
        *[("FANOUT_SELF", [x, y], [("AND", (0, 0)), ("OR", (1, 1)), ("NOT", (2,)), ("AND", (3, 4))])
          for x in (0, 1) for y in (0, 1)],
    ]
    for name, inputs, gates in structured:
        expected = eval_circuit(inputs, gates)[-1]
        A, d1, d2, l_col, s_out = reduce_circuit_to_geppff(inputs, gates)
        M_uni = build_unimodular(A)
        exp_U_l = d2 if expected == 1 else d1
        exp_d1_piv = d1 if expected == 1 else s_out + 5
        exp_l_piv = s_out + 5 if expected == 1 else s_out + 6
        for F in all_fields:
            rules = ("first_nonzero", "max_residue", "max_abs") if isinstance(F, PrimeField) else ("first_nonzero",)
            ref_tr = None
            for rule in rules:
                U, tr, snaps, all01m1, _, _ = run_gepp(A, F, rule, use_rank_cursor=False, watch_cols=(d1, l_col))
                assert all01m1, f"Entry outside {{-1,0,1}} on {name} over {F.name}!"
                if ref_tr is None:
                    ref_tr = tr
                else:
                    assert tr == ref_tr, f"Transcript mismatch on {name} over {F.name}!"
                # Reading 1: U[:, l]
                assert first_nz([U[i][l_col] for i in range(len(A))], F) == exp_U_l
                # Reading 2: A^{(l)}[:, l]
                assert first_nz(snaps[l_col], F) == exp_U_l
                # Reading 3: A^{(d1)}[d1:, d1]
                assert first_nz(snaps[d1], F, d1) == exp_d1_piv
                # Reading 4: A^{(l)}[l:, l]
                assert first_nz(snaps[l_col], F, l_col) == exp_l_piv

            # Check Corollary 2 unimodular M = [[A, I], [I, 0]] (det = +-1, ZERO skipped cols, PA=LU!)
            if F.name in ("F_2", "F_3", "F_5", "F_4", "F_8", "F_9") and (name in ("IN0", "IN1", "AND", "OR", "NOT", "XOR") or (name == "MAJ3" and inputs in ([0, 0, 0], [1, 1, 0], [1, 1, 1]))):
                uni_rules = ("first_nonzero", "max_abs") if isinstance(F, PrimeField) else ("first_nonzero",)
                ref_tr_m = None
                for rule in uni_rules:
                    Um, trm, snapsm, _, Lm, permm = run_gepp(M_uni, F, rule, use_rank_cursor=True, watch_cols=(d1, l_col))
                    assert all(piv is not None for _, piv, _ in trm), f"Skipped col in unimodular M over {F.name}!"
                    if ref_tr_m is None:
                        ref_tr_m = trm[:len(A)]
                    else:
                        assert trm[:len(A)] == ref_tr_m, f"Unimodular transcript mismatch in [0, n) over {F.name}!"
                    assert first_nz([Um[i][l_col] for i in range(len(M_uni))], F) == exp_U_l
                    assert first_nz(snapsm[l_col], F) == exp_U_l
                    assert first_nz(snapsm[d1], F, d1) == exp_d1_piv
                    assert first_nz(snapsm[l_col], F, l_col) == exp_l_piv
                    if name in ("IN0", "IN1", "AND") and F.name in ("F_2", "F_3", "F_4"):
                        check_pa_eq_lu(M_uni, Lm, Um, permm, F)
    print(f"  [1] Structured ({len(structured)} cases x 10 fields, A + unimodular M, 4 query readings, PA=LU): PASS", flush=True)

    # 2. Check max_residue caveat on M (F_3, IN0)
    A0, d1_0, d2_0, l_0, s_0 = reduce_circuit_to_geppff([0], [])
    M0 = build_unimodular(A0)
    F3 = PrimeField(3)
    Um_mr, _, snaps_mr, _, _, _ = run_gepp(M0, F3, "max_residue", use_rank_cursor=True, watch_cols=(d1_0, l_0))
    print(f"  [2] max_residue on M (F_3, IN0): U[:,l]={first_nz([Um_mr[i][l_0] for i in range(len(M0))], F3)} (exp {d1_0}), A^(l)[l:,l]={first_nz(snaps_mr[l_0], F3, l_0)} (exp {s_0+6})", flush=True)

    # 3. 80 random circuits up to 18 gates across F_2, F_3, F_5, F_7, F_4, F_9 (both A and unimodular M!)
    rng = random.Random(20261212)
    test_fields = [PrimeField(2), PrimeField(3), PrimeField(5), PrimeField(7), fields_ext[0], fields_ext[2]]
    m_checked = 0
    for _ in range(80):
        m = rng.randint(1, 5)
        ng = rng.randint(1, 14)
        inputs = [rng.randint(0, 1) for _ in range(m)]
        gates = []
        for idx in range(ng):
            lim = m + idx
            op = rng.choice(("AND", "OR", "NAND", "NOT"))
            if op == "NOT":
                gates.append((op, (rng.randrange(lim),)))
            else:
                gates.append((op, (rng.randrange(lim), rng.randrange(lim))))
        expected = eval_circuit(inputs, gates)[-1]
        A, d1, d2, l_col, s_out = reduce_circuit_to_geppff(inputs, gates)
        exp_U_l = d2 if expected == 1 else d1
        exp_d1_piv = d1 if expected == 1 else s_out + 5
        exp_l_piv = s_out + 5 if expected == 1 else s_out + 6
        F = rng.choice(test_fields)
        rules = ("first_nonzero", "max_residue", "max_abs") if isinstance(F, PrimeField) else ("first_nonzero",)
        ref_tr = None
        for rule in rules:
            U, tr, snaps, all01m1, _, _ = run_gepp(A, F, rule, use_rank_cursor=False, watch_cols=(d1, l_col))
            assert all01m1
            if ref_tr is None:
                ref_tr = tr
            else:
                assert tr == ref_tr
            assert first_nz([U[i][l_col] for i in range(len(A))], F) == exp_U_l
            assert first_nz(snaps[l_col], F) == exp_U_l
            assert first_nz(snaps[d1], F, d1) == exp_d1_piv
            assert first_nz(snaps[l_col], F, l_col) == exp_l_piv
        if m_checked < 15 and len(A) <= 85 and isinstance(F, PrimeField):
            M_uni = build_unimodular(A)
            Um, trm, snapsm, _, _, _ = run_gepp(M_uni, F, "first_nonzero", use_rank_cursor=True, watch_cols=(d1, l_col))
            assert all(piv is not None for _, piv, _ in trm)
            assert first_nz([Um[i][l_col] for i in range(len(M_uni))], F) == exp_U_l
            assert first_nz(snapsm[l_col], F) == exp_U_l
            assert first_nz(snapsm[d1], F, d1) == exp_d1_piv
            assert first_nz(snapsm[l_col], F, l_col) == exp_l_piv
            m_checked += 1
    print(f"  [3] 80 random circuits (6 fields, A + {m_checked} unimodular M, 4 readings): PASS", flush=True)
    print("PASS")


if __name__ == "__main__":
    main()
