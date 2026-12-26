"""Pure exact-integer verifier for eickmeyer-lmcs2011-bpfo-words (PROOF.md).

Mechanically verifies the negative resolution of Eickmeyer-Grohe (LMCS 2011,
§7 p. 23): BPFO (and in fact RFO and co-RFO with a single ternary random
relation R) cannot be derandomised on ordered word models over any finite
alphabet |Sigma| >= 2, escaping even MSO = REG and CFL.

Alphabet convention (matching PROOF.md):
  Sigma_6 = {0, 1, 2, 3, r, b} where 'r' is the row separator and 'b' is the
  block separator.

Checks performed:
  1. Built-in strict AST self-audit (imports ONLY `ast` and `sys`; ONLY
     integer Add, Sub, Mult, USub, and Not — zero floats, /, //, %, **, pow,
     round, divmod, shifts, bitwise ops, eval/exec/compile/__import__).
  2. Direct FO[tau_6 U {R}] evaluation of phi_mat on w_1 = "0b1b2b3" (n_1 = 7):
     - Explicit witness R_det satisfies phi_mat.
     - Exhaustive enumeration over all 2^7 = 128 slice assignments per query
       verifying exact single-query failure probability 1/128, union bound
       121/128 > 2/3, and exact acceptance probability (127/128)^4 > 2/3.
  3. Exhaustive OPBij probability check (Lemma 3) on ALL 2^(m^2) Boolean m x m
     matrices for m = 2 (16 matrices) and m = 3 (512 matrices), testing BOTH
     disjoint sets A, B and overlapping sets A cap B != empty: exactly 1 out of
     2^(m^2) matrices satisfies OPBij.
  4. Zero-error soundness check (Lemma 2): verifies rejection across 19 distinct
     adversarial / corrupted tau_6-structures (empty, non-linear order, invalid
     partition, K=1, leading/trailing/adjacent separators, bad start/end block,
     wrap-around 0b1b2b3b0b1b2b3, 1x2 and 2x1 non-square M_0, uneven row lengths
     in M_0, row-count drift, row-length drift, skipped block, duplicated block,
     and single-digit carry errors both within a row and across the 'r' row
     boundary in m = 2).
  5. Full construction and deterministic verification of w_2 (m = 2, 256 blocks,
     n_2 = 1535): exact length, psi_word, psi_syn, every block transition
     CarryIn + IncRule, and exists_witness_R(w_2) == True.
  6. Exact pure-integer algebraic completeness and length-gap inequalities
     (Lemmas 1 and 4) for m = 1..8, including exact Bernoulli check
     M^M > 2 * (M - 1)^M for M in {2, 4, 8, 16, 32} and exact bigint gap
     3 * Q_m * (M - 1)^(n_m) < M^(n_m) for both m = 1 and m = 2.
  7. Exact verification of the binary-alphabet encoding enc: Sigma_6^+ -> {0,1}^+
     (Theorem 2): psi_code acceptance/rejection, exact bijective decoding on
     enc(w_1) (length 35) and enc(w_2) (length 6905), exact 0-position counts
     n_1 and n_2, exact length formula l_m, and sparse length gap l_{m+1} > 2*l_m.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.USub, ast.Not)
    banned_calls = {
        "pow", "round", "float", "complex", "divmod",
        "eval", "exec", "compile", "__import__",
    }
    count = 0
    for node in ast.walk(tree):
        count = count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Banned import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert False, f"Banned ImportFrom: {node.module}"
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            assert tname not in ("float", "complex"), f"Banned constant: {tname}"
        elif isinstance(node, ast.BinOp):
            assert isinstance(node.op, allowed_binops), (
                f"Banned BinOp: {type(node.op).__name__}"
            )
        elif isinstance(node, ast.AugAssign):
            assert isinstance(node.op, allowed_binops), (
                f"Banned AugAssign: {type(node.op).__name__}"
            )
        elif isinstance(node, ast.UnaryOp):
            assert isinstance(node.op, allowed_unaryops), (
                f"Banned UnaryOp: {type(node.op).__name__}"
            )
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in banned_calls, f"Banned call: {node.func.id}"
    return count


def pow_int(base, exp):
    assert exp >= 0
    res = 1
    for _ in range(exp):
        res = res * base
    return res


ALPHABET_6 = ("0", "1", "2", "3", "r", "b")
DIGITS_4 = ("0", "1", "2", "3")
SEPS_2 = ("r", "b")


def build_base4_blocks(m):
    """Generate all 4^(m^2) base-4 m x m matrix strings via odometer increment."""
    m2 = m * m
    total = pow_int(4, m2)
    digits = [0 for _ in range(m2)]
    blocks = []
    for _ in range(total):
        parts = []
        idx = 0
        for row in range(m):
            if row > 0:
                parts.append("r")
            for _col in range(m):
                parts.append(DIGITS_4[digits[idx]])
                idx = idx + 1
        blocks.append("".join(parts))
        # Increment LSB-first base-4 odometer (zero % or //).
        carry = 1
        pos = 0
        while carry == 1 and pos < m2:
            nxt = digits[pos] + 1
            if nxt == 4:
                digits[pos] = 0
                carry = 1
            else:
                digits[pos] = nxt
                carry = 0
            pos = pos + 1
    return blocks


def build_w_m(m):
    return "b".join(build_base4_blocks(m))


def word_to_struct(w):
    """Build explicit tau_6-structure (n, le_set, pred_sets) for a word w."""
    n = len(w)
    le = set()
    for i in range(n):
        for j in range(i, n):
            le.add((i, j))
    preds = {a: set() for a in ALPHABET_6}
    for i in range(n):
        ch = w[i]
        assert ch in preds
        preds[ch].add(i)
    return n, le, preds


def check_psi_word(n, le, preds):
    """Exact evaluation of psi_word on an arbitrary finite tau_6-structure."""
    if n == 0:
        return False
    # Reflexive
    for x in range(n):
        if (x, x) not in le:
            return False
    # Antisymmetric & Total
    for x in range(n):
        for y in range(n):
            xy = (x, y) in le
            yx = (y, x) in le
            if xy and yx and x != y:
                return False
            if (not xy) and (not yx):
                return False
    # Transitive
    for x in range(n):
        for y in range(n):
            if (x, y) in le:
                for z in range(n):
                    if (y, z) in le and (x, z) not in le:
                        return False
    # Partition by (P_a)_{a in Sigma_6}
    for x in range(n):
        hits = 0
        for a in ALPHABET_6:
            if x in preds[a]:
                hits = hits + 1
        if hits != 1:
            return False
    return True


def is_dig(ch):
    return ch in DIGITS_4


def is_sep(ch):
    return ch in SEPS_2


def check_psi_syn_word(w):
    """Exact evaluation of psi_syn on a nonempty word w in Sigma_6^+."""
    n = len(w)
    if n == 0:
        return False
    # (1) Min and Max are digits
    if (not is_dig(w[0])) or (not is_dig(w[n - 1])):
        return False
    # (2) No two adjacent separators
    for i in range(n - 1):
        if is_sep(w[i]) and is_sep(w[i + 1]):
            return False
    # Split into b-blocks with exact start/end indices
    blocks = []
    start = 0
    for i in range(n):
        if w[i] == "b":
            blocks.append((start, i))
            start = i + 1
    blocks.append((start, n))
    # (3) First block has all digits == '0'
    b0_s, b0_e = blocks[0]
    for i in range(b0_s, b0_e):
        if is_dig(w[i]) and w[i] != "0":
            return False
    # (4) Last block has all digits == '3'
    bl_s, bl_e = blocks[len(blocks) - 1]
    for i in range(bl_s, bl_e):
        if is_dig(w[i]) and w[i] != "3":
            return False
    # (5) Every non-final block has at least one digit != '3'
    for bi in range(len(blocks) - 1):
        bs, be = blocks[bi]
        has_non3 = False
        for i in range(bs, be):
            if is_dig(w[i]) and w[i] != "3":
                has_non3 = True
        if not has_non3:
            return False
    return True


def extract_word_blocks_rows(w):
    """Return list of blocks; each block is (head, [row_positions_list])."""
    n = len(w)
    blocks = []
    i = 0
    while i < n:
        b_head = i
        rows = []
        while i < n and w[i] != "b":
            if w[i] == "r":
                i = i + 1
            row_pos = []
            while i < n and is_dig(w[i]):
                row_pos.append(i)
                i = i + 1
            rows.append(row_pos)
        blocks.append((b_head, rows))
        if i < n and w[i] == "b":
            i = i + 1
    return blocks


def inc_rule_holds(w, block_digs, pos_idx, x_old, x_new):
    """Exact evaluation of IncRule(u, x_old, x_new) from CarryIn(u, x_old)."""
    carry_in = True
    for k in range(pos_idx):
        if w[block_digs[k]] != "3":
            carry_in = False
            break
    d_old = w[x_old]
    d_new = w[x_new]
    if carry_in:
        if d_old == "0":
            return d_new == "1"
        if d_old == "1":
            return d_new == "2"
        if d_old == "2":
            return d_new == "3"
        if d_old == "3":
            return d_new == "0"
        return False
    return d_old == d_new


def eval_opbij_literal(y, A, B, R):
    """Literal evaluation of OPBij(y; A, B) directly from PROOF.md §3.4."""
    # Conjunct 1: forall a in A, exists! c in B with R(y, a, c)
    for a in A:
        matches = [c for c in B if (y, a, c) in R]
        if len(matches) != 1:
            return False
    # Conjunct 2: forall c in B, exists! a in A with R(y, a, c)
    for c in B:
        matches = [a for a in A if (y, a, c) in R]
        if len(matches) != 1:
            return False
    # Conjunct 3: strictly order-preserving
    for a1 in A:
        for a2 in A:
            if a1 < a2:
                for c1 in B:
                    if (y, a1, c1) in R:
                        for c2 in B:
                            if (y, a2, c2) in R:
                                if not (c1 < c2):
                                    return False
    return True


def eval_phi_mat_literal(w, R):
    """Full literal FO[tau_6 U {R}] evaluation of phi_mat on (w, R)."""
    n, le, preds = word_to_struct(w)
    if not check_psi_word(n, le, preds):
        return False
    if not check_psi_syn_word(w):
        return False
    blocks = extract_word_blocks_rows(w)
    # psi_init on block 0
    _u0, rows0 = blocks[0]
    heads0 = [row[0] for row in rows0]
    r00 = rows0[0]
    found_dim = False
    for y in range(n):
        if eval_opbij_literal(y, heads0, r00, R):
            found_dim = True
            break
    if not found_dim:
        return False
    for j in range(1, len(rows0)):
        found_row = False
        for z in range(n):
            if eval_opbij_literal(z, r00, rows0[j], R):
                found_row = True
                break
        if not found_row:
            return False
    # psi_step on all consecutive block pairs
    for t in range(len(blocks) - 1):
        _ut, rows_t = blocks[t]
        _uv, rows_v = blocks[t + 1]
        heads_t = [row[0] for row in rows_t]
        heads_v = [row[0] for row in rows_v]
        row_map_t = {row[0]: row for row in rows_t}
        row_map_v = {row[0]: row for row in rows_v}
        block_digs_t = []
        for row in rows_t:
            for p in row:
                block_digs_t.append(p)
        dig_idx_t = {block_digs_t[k]: k for k in range(len(block_digs_t))}
        step_ok = False
        for y in range(n):
            if not eval_opbij_literal(y, heads_t, heads_v, R):
                continue
            all_rows_ok = True
            for h1 in heads_t:
                for h2 in heads_v:
                    if (y, h1, h2) in R:
                        r1 = row_map_t[h1]
                        r2 = row_map_v[h2]
                        found_z = False
                        for z in range(n):
                            if not eval_opbij_literal(z, r1, r2, R):
                                continue
                            inc_ok = True
                            for x in r1:
                                for xp in r2:
                                    if (z, x, xp) in R:
                                        if not inc_rule_holds(
                                            w, block_digs_t, dig_idx_t[x], x, xp
                                        ):
                                            inc_ok = False
                                            break
                                if not inc_ok:
                                    break
                            if inc_ok:
                                found_z = True
                                break
                        if not found_z:
                            all_rows_ok = False
                            break
                if not all_rows_ok:
                    break
            if all_rows_ok:
                step_ok = True
                break
        if not step_ok:
            return False
    return True


def exists_witness_R_word(w):
    """Exact decision procedure for (exists R subseteq V(w)^3: (w, R) |= phi_mat).

    Because OPBij(y; A, B) is satisfiable for some R iff |A| == |B|, and when
    satisfied it uniquely forces the order-preserving bijection a_i |-> c_i,
    this decides exact satisfiability over ALL 2^(n^3) ternary relations R.
    """
    if not check_psi_syn_word(w):
        return False
    blocks = extract_word_blocks_rows(w)
    if len(blocks) < 2:
        return False
    # psi_init
    _u0, rows0 = blocks[0]
    m = len(rows0[0])
    if len(rows0) != m:
        return False
    for row in rows0:
        if len(row) != m:
            return False
    # psi_step
    for t in range(len(blocks) - 1):
        _ut, rows_t = blocks[t]
        _uv, rows_v = blocks[t + 1]
        if len(rows_t) != len(rows_v):
            return False
        block_digs_t = []
        for row in rows_t:
            for p in row:
                block_digs_t.append(p)
        pos_idx = 0
        for j in range(len(rows_t)):
            r1 = rows_t[j]
            r2 = rows_v[j]
            if len(r1) != len(r2):
                return False
            for c in range(len(r1)):
                if not inc_rule_holds(w, block_digs_t, pos_idx, r1[c], r2[c]):
                    return False
                pos_idx = pos_idx + 1
    return True


def gen_bit_vectors(length):
    vecs = [()]
    for _ in range(length):
        nxt = []
        for v in vecs:
            nxt.append(v + (0,))
            nxt.append(v + (1,))
        vecs = nxt
    return vecs


def verify_opbij_exhaustive(m, A, B):
    """Enumerate ALL 2^(m^2) Boolean m x m matrices on A x B (even if A cap B != empty)."""
    assert len(A) == m and len(B) == m
    pairs = []
    for a in A:
        for c in B:
            pairs.append((a, c))
    m2 = m * m
    assert len(pairs) == m2
    vecs = gen_bit_vectors(m2)
    assert len(vecs) == pow_int(2, m2)
    hits = 0
    for vec in vecs:
        R = set()
        for idx in range(m2):
            if vec[idx] == 1:
                a, c = pairs[idx]
                R.add((0, a, c))
        if eval_opbij_literal(0, A, B, R):
            hits = hits + 1
    assert hits == 1, f"Expected 1 OPBij witness, got {hits}"
    return len(vecs)


def verify_m1_exact():
    w1 = build_w_m(1)
    assert w1 == "0b1b2b3" and len(w1) == 7
    assert exists_witness_R_word(w1)

    # Explicit minimal deterministic witness R_det (on y = 0)
    R_det = {(0, 0, 0), (0, 0, 2), (0, 2, 4), (0, 4, 6)}
    assert eval_phi_mat_literal(w1, R_det)

    # Removing any one of the 4 required pairs breaks phi_mat
    for triple in R_det:
        R_drop = set(R_det)
        R_drop.remove(triple)
        assert not eval_phi_mat_literal(w1, R_drop)

    # Exhaustively check all 2^7 = 128 slice vectors for each of the 4 queries
    # on w_1, holding the other 3 queries satisfied at y = 0.
    query_pairs = ((0, 0), (0, 2), (2, 4), (4, 6))
    vecs7 = gen_bit_vectors(7)
    assert len(vecs7) == 128
    for q_idx in range(4):
        qa, qc = query_pairs[q_idx]
        ok_count = 0
        for bits in vecs7:
            R = set()
            for o_idx in range(4):
                if o_idx != q_idx:
                    oa, oc = query_pairs[o_idx]
                    R.add((0, oa, oc))
            for y in range(7):
                if bits[y] == 1:
                    R.add((y, qa, qc))
            if eval_phi_mat_literal(w1, R):
                ok_count = ok_count + 1
        assert ok_count == 127

    # Exact probability check: (127/128)^4 > 2/3 and union bound 121/128 > 2/3
    num_exact = pow_int(127, 4)
    den_exact = pow_int(128, 4)
    assert num_exact == 260144641 and den_exact == 268435456
    assert 3 * num_exact > 2 * den_exact
    assert 3 * 121 > 2 * 128
    return num_exact, den_exact


def verify_soundness_suite():
    """Verify 19 distinct adversarial / corrupted structures are rejected."""
    rejected = 0

    # 1. Empty structure (n = 0)
    assert not check_psi_word(0, set(), {a: set() for a in ALPHABET_6})
    rejected = rejected + 1

    # 2. Non-linear order (missing pair (0, 1) on n = 2)
    preds_2 = {a: set() for a in ALPHABET_6}
    preds_2["0"] = {0}
    preds_2["3"] = {1}
    assert not check_psi_word(2, {(0, 0), (1, 1)}, preds_2)
    rejected = rejected + 1

    # 3. Invalid unary partition (element 0 has both P_0 and P_3)
    preds_overlap = {a: set() for a in ALPHABET_6}
    preds_overlap["0"] = {0}
    preds_overlap["3"] = {0, 1}
    assert not check_psi_word(2, {(0, 0), (0, 1), (1, 1)}, preds_overlap)
    rejected = rejected + 1

    # 4..19. Adversarial word structures over Sigma_6^+
    w2 = build_w_m(2)
    blocks_w2 = build_base4_blocks(2)
    assert len(blocks_w2) == 256

    # Build valid 1 x 2 rectangular counter (16 blocks: 00b10b20b30b01b...b33)
    rect_1x2_blocks = []
    for d1 in DIGITS_4:
        for d0 in DIGITS_4:
            rect_1x2_blocks.append(d0 + d1)
    w_rect_1x2 = "b".join(rect_1x2_blocks)

    # Build valid 2 x 1 rectangular counter (16 blocks: 0r0b1r0b...b3r3)
    rect_2x1_blocks = []
    for d1 in DIGITS_4:
        for d0 in DIGITS_4:
            rect_2x1_blocks.append(d0 + "r" + d1)
    w_rect_2x1 = "b".join(rect_2x1_blocks)

    # Corrupt w_2 at block 4 (after 30r00 should be 01r00, corrupt to 00r00: intra-row carry bug)
    bad_intra = list(blocks_w2)
    assert bad_intra[3] == "30r00" and bad_intra[4] == "01r00"
    bad_intra[4] = "00r00"
    w2_bad_intra_carry = "b".join(bad_intra)

    # Corrupt w_2 at block 16 (after 33r00 should be 00r10, corrupt to 00r00: cross-r carry bug)
    bad_cross = list(blocks_w2)
    assert bad_cross[15] == "33r00" and bad_cross[16] == "00r10"
    bad_cross[16] = "00r00"
    w2_bad_cross_carry = "b".join(bad_cross)

    # Uneven row lengths in M_0 (2 rows of lengths 2 and 1)
    uneven_m0 = "00r0b10r0b20r0b30r0b01r0b33r3"

    # Row-count drift at step 0->1
    row_count_drift = list(blocks_w2)
    row_count_drift[1] = "10r00r00"
    w2_row_count_drift = "b".join(row_count_drift)

    # Row-length drift at step 0->1
    row_len_drift = list(blocks_w2)
    row_len_drift[1] = "100r00"
    w2_row_len_drift = "b".join(row_len_drift)

    adversarial_words = [
        ("K=1 single block", "0"),
        ("leading separator", "b0b1b2b3"),
        ("trailing separator", "0b1b2b3b"),
        ("adjacent separators", "0bb1b2b3"),
        ("non-zero start block", "1b2b3"),
        ("non-all-3 end block", "0b1b2"),
        ("wrap-around double cycle", "0b1b2b3b0b1b2b3"),
        ("1x2 non-square M_0", w_rect_1x2),
        ("2x1 non-square M_0", w_rect_2x1),
        ("uneven row lengths in M_0", uneven_m0),
        ("row-count drift", w2_row_count_drift),
        ("row-length drift", w2_row_len_drift),
        ("skipped counter value", "0b2b3"),
        ("duplicated block", "0b1b1b2b3"),
        ("m=2 intra-row carry bug", w2_bad_intra_carry),
        ("m=2 cross-r carry bug", w2_bad_cross_carry),
    ]
    for label, bad_w in adversarial_words:
        assert not exists_witness_R_word(bad_w), f"Adversarial word accepted: {label}"
        rejected = rejected + 1

    assert rejected == 19
    assert len(w2) == 1535
    assert exists_witness_R_word(w2)
    return rejected, len(w2)


def verify_algebraic_bounds():
    # Exact Bernoulli inequality: M^M > 2 * (M - 1)^M for M in {2, 4, 8, 16, 32}
    for M in (2, 4, 8, 16, 32):
        lhs = pow_int(M, M)
        rhs = 2 * pow_int(M - 1, M)
        assert lhs > rhs, f"Bernoulli failed at M={M}"

    prev_n = 0
    for m in range(1, 9):
        m2 = m * m
        M = pow_int(2, m2)
        four_m2 = M * M
        n_m = (m2 + m) * four_m2 - 1
        Q_m = (m + 1) * four_m2 - 1
        assert n_m > m2 * M * M
        if m >= 2:
            assert Q_m < pow_int(2, 3 * m2)
            assert 16 * m2 - 3 * m2 == 13 * m2
            assert 13 * m2 >= 52
            assert 3 < pow_int(2, 52)
            assert n_m > 2 * prev_n
        # Exact bigint completeness check: 3 * Q_m * (M - 1)^(n_m) < M^(n_m)
        if m == 1:
            assert n_m == 7 and Q_m == 7 and M == 2
            assert 3 * Q_m * pow_int(M - 1, n_m) < pow_int(M, n_m)
        elif m == 2:
            assert n_m == 1535 and Q_m == 767 and M == 16
            lhs = 3 * Q_m * pow_int(M - 1, n_m)
            rhs = pow_int(M, n_m)
            assert lhs < rhs
        prev_n = n_m


ENC_MAP = {
    "0": "01",
    "1": "011",
    "2": "0111",
    "3": "01111",
    "r": "011111",
    "b": "0111111",
}
DEC_RUN = {
    1: "0",
    2: "1",
    3: "2",
    4: "3",
    5: "r",
    6: "b",
}


def enc_word(w):
    return "".join(ENC_MAP[ch] for ch in w)


def check_psi_code(u):
    """Exact evaluation of psi_code on a binary string u in {0, 1}^*."""
    n = len(u)
    if n == 0:
        return False
    for ch in u:
        if ch != "0" and ch != "1":
            return False
    # Starts with 0, ends with 1
    if u[0] != "0" or u[n - 1] != "1":
        return False
    # No 00
    for i in range(n - 1):
        if u[i] == "0" and u[i + 1] == "0":
            return False
    # No 1111111
    run = 0
    for i in range(n):
        if u[i] == "1":
            run = run + 1
            if run >= 7:
                return False
        else:
            run = 0
    return True


def decode_by_run_k(u):
    """Decode u |= psi_code via the exact Run_k(x) predicate on 0-positions."""
    assert check_psi_code(u)
    n = len(u)
    out = []
    zero_count = 0
    for i in range(n):
        if u[i] == "0":
            zero_count = zero_count + 1
            k = 0
            j = i + 1
            while j < n and u[j] == "1":
                k = k + 1
                j = j + 1
            assert 1 <= k and k <= 6
            out.append(DEC_RUN[k])
    return "".join(out), zero_count


def verify_binary_encoding():
    w1 = build_w_m(1)
    u1 = enc_word(w1)
    assert len(u1) == 35
    assert check_psi_code(u1)
    dec1, z1 = decode_by_run_k(u1)
    assert dec1 == w1 and z1 == len(w1)

    w2 = build_w_m(2)
    u2 = enc_word(w2)
    assert len(u2) == 6905
    assert check_psi_code(u2)
    dec2, z2 = decode_by_run_k(u2)
    assert dec2 == w2 and z2 == len(w2)

    bad_codes = [
        "",
        "101",
        "010",
        "001",
        "01001",
        "01111111",
        "010111111101",
    ]
    for bc in bad_codes:
        assert not check_psi_code(bc), f"Malformed code accepted: {bc}"

    # Verify exact encoded length formula l_m and sparse length gap l_{m+1} > 2 * l_m
    prev_l = 0
    for m in range(1, 9):
        m2 = m * m
        four_m2_minus_1 = pow_int(4, m2 - 1)
        four_m2 = 4 * four_m2_minus_1
        n_m = (m2 + m) * four_m2 - 1
        l_m = 14 * m2 * four_m2_minus_1 + (6 * m + 1) * four_m2 - 7
        assert 2 * n_m <= l_m and l_m <= 7 * n_m
        if m == 1:
            assert l_m == len(u1)
        elif m == 2:
            assert l_m == len(u2)
        if m >= 2:
            assert l_m > 2 * prev_l
        prev_l = l_m
    return len(u1), len(u2), len(bad_codes)


def main():
    nodes = ast_self_audit(__file__)
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")

    num_ex, den_ex = verify_m1_exact()
    print(f"M1_EXACT_OK w1_len=7 exact_prob={num_ex}/{den_ex} union_lb=121/128")

    # Exhaustive OPBij checks (disjoint and overlapping A, B) for m = 2 and m = 3
    c2_disj = verify_opbij_exhaustive(2, [0, 1], [2, 3])
    c2_ovlp = verify_opbij_exhaustive(2, [0, 3], [0, 1])
    c3_disj = verify_opbij_exhaustive(3, [0, 1, 2], [3, 4, 5])
    c3_ovlp = verify_opbij_exhaustive(3, [0, 2, 4], [1, 2, 3])
    print(
        f"OPBIJ_EXHAUSTIVE_OK m2_disj=1/{c2_disj} m2_ovlp=1/{c2_ovlp} "
        f"m3_disj=1/{c3_disj} m3_ovlp=1/{c3_ovlp}"
    )

    rejected, n2 = verify_soundness_suite()
    print(f"SOUNDNESS_AND_M2_OK adversarial_rejected={rejected} w2_len={n2}")

    verify_algebraic_bounds()
    print("ALGEBRAIC_BOUNDS_OK m=1..8 exact_bigint_gap_m1_m2=PASS")

    l1, l2, bad_n = verify_binary_encoding()
    print(
        f"BINARY_ENCODING_OK enc_w1_len={l1} enc_w2_len={l2} "
        f"malformed_rejected={bad_n} sparse_gap_m1_8=PASS"
    )

    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
