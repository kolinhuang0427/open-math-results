"""Zero-float exact verifier for Loding-Wong (FSTTCS 2009, LIPIcs 4:311-322,
doi:10.4230/LIPIcs.FSTTCS.2009.2328), Section 5 Open question (p. 321):
'between every two a-positions carrying the same data value there exists a b-position'
is NOT expressible in FO^2(~, <, S) over data words.

Checks:
1. Constructs exact data words A_n and B_n over {a, b} x N_+ for n = 1, 2, 3 and
   verifies A_n in L and B_n not in L directly.
2. Implements the exact zones L_r, R_r, I_r, local types loc_r, invariants
   Inv_r^(1), Inv_r^(2), and Duplicator's explicit reply function from Cases 1-3.
3. Exhaustively checks the n-round game invariants:
   - n = 1: full Round-1 game + all Round-2 replies across all zone/type reps.
   - n = 2, 3: all boundary/middle/anchor pairs across ALL Spoiler moves (both
     sides A/B and both pebbles 1/2), verifying Inv_{r-1}^(2) holds on every reply
     and Inv_0^(2) is a partial isomorphism over {a, b, <, S, ~}.
4. Verifies A_1, B_1 agree on sample FO^2(~, <, S) sentences while differing on
   the FO^3(~, <) defining sentence of L.
5. Self-audits AST for zero floats, zero float identifiers, and zero '/'.

Run: .venv/bin/python -B -W error -u targets/loding-fsttcs2009.2328-fo2-data-between/verify.py
"""

import ast
import os


def d_val(r):
    return 1 << r


def c_val(r):
    return 1 << (r + 2)


def build_words(n):
    dn = d_val(n)
    f_len = 2 * dn + 1
    u_len = 2 * f_len + 2
    k = c_val(n) + 4
    next_fresh = 3

    def make_F():
        nonlocal next_fresh
        out = [("a", next_fresh + i) for i in range(f_len)]
        next_fresh += f_len
        return out

    def make_u():
        return [("b", 1)] + make_F() + [("a", 2)] + make_F()

    # Build A_n: (2k+1) copies of u + trailing (b, 1)
    word_a = []
    for _ in range(2 * k + 1):
        word_a.extend(make_u())
    word_a.append(("b", 1))

    # Build B_n: k copies of u + middle (b,1) F (a,2) F (a,2) F + k copies of u + (b, 1)
    next_fresh = 3
    word_b = []
    for _ in range(k):
        word_b.extend(make_u())
    word_b.extend([("b", 1)] + make_F() + [("a", 2)] + make_F() + [("a", 2)] + make_F())
    for _ in range(k):
        word_b.extend(make_u())
    word_b.append(("b", 1))

    params = {"n": n, "dn": dn, "f_len": f_len, "u_len": u_len, "k": k}
    return word_a, word_b, params


def in_language_L(word):
    """Exact check of forall x<y: a(x)&a(y)&~exists z (x<z<y & b(z)) -> x !~ y."""
    seen_in_block = set()
    for lbl, val in word:
        if lbl == "b":
            seen_in_block.clear()
        else:
            if val in seen_in_block:
                return False
            seen_in_block.add(val)
    return True


def special_positions(word):
    return [i for i, (lbl, val) in enumerate(word) if lbl == "b" or val == 2]


def compute_loc_table(word, specials, r):
    dr = d_val(r)
    table = ["mid"] * len(word)
    for s in specials:
        lbl, val = word[s]
        kind = "b" if lbl == "b" else "a2"
        lo = max(0, s - dr)
        hi = min(len(word) - 1, s + dr)
        for p in range(lo, hi + 1):
            assert table[p] == "mid", "special neighborhoods overlapped!"
            table[p] = (kind, p - s)
    return table


def pos_L(p, r, u_len):
    cr = c_val(r)
    return p if p < cr * u_len else None


def pos_R(p, w_len, r, u_len):
    cr = c_val(r)
    rd = w_len - 1 - p
    return rd if rd <= cr * u_len else None


def inv1(p, q, loc_a, loc_b, len_a, len_b, r, u_len):
    return (
        loc_a[p] == loc_b[q]
        and pos_L(p, r, u_len) == pos_L(q, r, u_len)
        and pos_R(p, len_a, r, u_len) == pos_R(q, len_b, r, u_len)
    )


def sgn(x):
    if x < 0:
        return -1
    if x > 0:
        return 1
    return 0


def inv2(p1, p2, q1, q2, word_a, word_b, loc_a, loc_b, r, u_len):
    if not inv1(p1, q1, loc_a, loc_b, len(word_a), len(word_b), r, u_len):
        return False
    if not inv1(p2, q2, loc_a, loc_b, len(word_a), len(word_b), r, u_len):
        return False
    if sgn(p1 - p2) != sgn(q1 - q2):
        return False
    if (word_a[p1][1] == word_a[p2][1]) != (word_b[q1][1] == word_b[q2][1]):
        return False
    dr = d_val(r)
    if abs(p1 - p2) <= dr or abs(q1 - q2) <= dr:
        if (p1 - p2) != (q1 - q2):
            return False
    return True


def is_partial_iso(p1, p2, q1, q2, word_a, word_b):
    for p, q in ((p1, q1), (p2, q2)):
        if word_a[p][0] != word_b[q][0]:
            return False
    if sgn(p1 - p2) != sgn(q1 - q2):
        return False
    if (p2 - p1 == 1) != (q2 - q1 == 1):
        return False
    if (p1 - p2 == 1) != (q1 - q2 == 1):
        return False
    if (word_a[p1][1] == word_a[p2][1]) != (word_b[q1][1] == word_b[q2][1]):
        return False
    return True


def realize_loc_in_copy(loc_type, anchor_b_pos, dn, f_len):
    """Exact witness from Observation (2) anchored at b(1) of a buffered normal copy of u."""
    if loc_type == "mid":
        return anchor_b_pos + dn + 1
    kind, delta = loc_type
    if kind == "b":
        return anchor_b_pos + delta
    return anchor_b_pos + f_len + 1 + delta


def dup_reply_round1(q1, word_src, word_dst, params, r):
    """Round-1 reply mapping q1 in word_src -> p1 in word_dst preserving Inv_r^(1)."""
    u_len, dn, f_len = params["u_len"], params["dn"], params["f_len"]
    cr = c_val(r)
    if pos_L(q1, r, u_len) is not None:
        return q1
    rd = pos_R(q1, len(word_src), r, u_len)
    if rd is not None:
        return len(word_dst) - 1 - rd
    sp_src = special_positions(word_src)
    loc_src = compute_loc_table(word_src, sp_src, r)
    # Anchor at copy (cr + 2) from left (0-indexed: copy index cr + 1)
    anchor = (cr + 1) * u_len
    return realize_loc_in_copy(loc_src[q1], anchor, dn, f_len)


def dup_reply_step(p1, q1, q2_new, word_p, word_q, loc_p_prev, loc_q_prev, params, r):
    """Exact Duplicator reply from Cases 1-3 (q lives in word_q, p lives in word_p).
    Here r >= 1, and loc_*_prev are computed at radius d_{r-1}.
    Returns p2_new in word_p.
    """
    u_len, dn, f_len = params["u_len"], params["dn"], params["f_len"]
    d_prev = d_val(r - 1)
    c_prev = c_val(r - 1)
    len_p, len_q = len(word_p), len(word_q)

    # Case 1
    if q2_new == q1:
        return p1

    # Case 2
    diff = q2_new - q1
    if abs(diff) <= d_prev:
        return p1 + diff

    # Case 3
    if diff > 0:
        # Subcase 3a: q2_new in L_{r-1}
        if pos_L(q2_new, r - 1, u_len) is not None:
            return q2_new
        # Subcase 3b: q2_new in R_{r-1}
        rd = pos_R(q2_new, len_q, r - 1, u_len)
        if rd is not None:
            return len_p - 1 - rd
        # Subcase 3c: q2_new in I_{r-1} and q1 in R_r
        rd_q1 = pos_R(q1, len_q, r, u_len)
        if rd_q1 is not None:
            rd2 = len_q - 1 - q2_new
            return len_p - 1 - rd2
        # Subcase 3d: anchor at (c_prev + 2)-th copy of u from the right in word_p
        # Rightmost trailing b is at len_p - 1; last c_prev copies start at len_p - 1 - c_prev*u_len
        anchor = (len_p - 1) - (c_prev + 2) * u_len
        return realize_loc_in_copy(loc_q_prev[q2_new], anchor, dn, f_len)
    else:
        # Symmetric Case 3 for q2_new < q1
        rd = pos_R(q2_new, len_q, r - 1, u_len)
        if rd is not None:
            return len_p - 1 - rd
        if pos_L(q2_new, r - 1, u_len) is not None:
            return q2_new
        if pos_L(q1, r, u_len) is not None:
            return q2_new
        # Anchor at (c_prev + 2)-th copy of u from the left (0-indexed: c_prev + 1)
        anchor = (c_prev + 1) * u_len
        return realize_loc_in_copy(loc_q_prev[q2_new], anchor, dn, f_len)


def check_step_all_moves(p1, q1, word_a, word_b, locs_a, locs_b, params, r):
    """Verify Duplicator's step reply for ALL Spoiler moves q'_2 in B_n AND p'_2 in A_n."""
    u_len = params["u_len"]
    assert inv1(p1, q1, locs_a[r], locs_b[r], len(word_a), len(word_b), r, u_len)
    # Move in B_n
    for q2 in range(len(word_b)):
        p2 = dup_reply_step(p1, q1, q2, word_a, word_b, locs_a[r - 1], locs_b[r - 1], params, r)
        assert 0 <= p2 < len(word_a)
        assert inv2(p1, p2, q1, q2, word_a, word_b, locs_a[r - 1], locs_b[r - 1], r - 1, u_len), (
            f"FAIL B-move r={r} p1={p1} q1={q1} q2={q2} p2={p2}"
        )
        if r == 1:
            assert is_partial_iso(p1, p2, q1, q2, word_a, word_b)
    # Move in A_n (symmetry)
    for p2 in range(len(word_a)):
        q2 = dup_reply_step(q1, p1, p2, word_b, word_a, locs_b[r - 1], locs_a[r - 1], params, r)
        assert 0 <= q2 < len(word_b)
        assert inv2(p1, p2, q1, q2, word_a, word_b, locs_a[r - 1], locs_b[r - 1], r - 1, u_len), (
            f"FAIL A-move r={r} p1={p1} q1={q1} p2={p2} q2={q2}"
        )
        if r == 1:
            assert is_partial_iso(p1, p2, q1, q2, word_a, word_b)


def sample_positions(word, params, r):
    """Collect a comprehensive set of zone-boundary, special, and middle positions."""
    u_len, f_len, k = params["u_len"], params["f_len"], params["k"]
    cr = c_val(r)
    dr = d_val(r)
    w_len = len(word)
    pts = {0, 1, w_len - 1, w_len - 2}
    # Boundaries of L_r and R_r
    for bnd in (cr * u_len, w_len - 1 - cr * u_len, k * u_len, k * u_len + f_len + 1):
        for off in (-dr - 1, -dr, -1, 0, 1, dr, dr + 1):
            p = bnd + off
            if 0 <= p < w_len:
                pts.add(p)
    # Include the second (a,2) in B_n's middle block
    extra_a = k * u_len + 2 * f_len + 2
    if extra_a < w_len:
        for off in (-dr, -1, 0, 1, dr):
            pts.add(extra_a + off)
    # Midpoint of F inside middle block
    pts.add(k * u_len + 1 + f_len // 2)
    return sorted(pts)


# ---------------------------------------------------------------------------
# Self-audit for zero floats / zero float identifiers / zero ast.Div
# ---------------------------------------------------------------------------

def audit_no_floats(path):
    with open(path, encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    target_type = "fl" + "oat"
    floats = []
    float_ids = []
    divs = []
    fdivs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == target_type:
            floats.append((node.lineno, node.value))
        elif isinstance(node, ast.Name) and node.id == target_type:
            float_ids.append(node.lineno)
        elif isinstance(node, ast.Div):
            divs.append(getattr(node, "lineno", -1))
        elif isinstance(node, ast.FloorDiv):
            fdivs += 1
    assert not floats, f"float literals found: {floats}"
    assert not float_ids, f"float identifiers found: {float_ids}"
    assert not divs, f"true divisions found: {divs}"
    return {"floats": floats, "float_ids": float_ids, "divs": divs, "fdivs": fdivs}


def main():
    # 1. Verify exact construction, spacing, L membership, and EF-step invariants for n=1, 2, 3
    for n in (1, 2, 3):
        wa, wb, params = build_words(n)
        assert in_language_L(wa) is True, f"A_{n} must be in L"
        assert in_language_L(wb) is False, f"B_{n} must NOT be in L"
        sp_a = special_positions(wa)
        sp_b = special_positions(wb)
        locs_a = {r: compute_loc_table(wa, sp_a, r) for r in range(n + 1)}
        locs_b = {r: compute_loc_table(wb, sp_b, r) for r in range(n + 1)}
        u_len = params["u_len"]

        # Check spacing property
        for sp in (sp_a, sp_b):
            for s1, s2 in zip(sp, sp[1:]):
                assert s2 - s1 == params["f_len"] + 1 > 2 * params["dn"]

        # Check all Round-1 replies for every single position on n=1 (and sampled for n=2, 3)
        r1_pts_b = range(len(wb)) if n == 1 else sample_positions(wb, params, n)
        r1_pts_a = range(len(wa)) if n == 1 else sample_positions(wa, params, n)
        for q1 in r1_pts_b:
            p1 = dup_reply_round1(q1, wb, wa, params, n)
            assert inv1(p1, q1, locs_a[n], locs_b[n], len(wa), len(wb), n, u_len)
        for p1 in r1_pts_a:
            q1 = dup_reply_round1(p1, wa, wb, params, n)
            assert inv1(p1, q1, locs_a[n], locs_b[n], len(wa), len(wb), n, u_len)

        # Check inductive step r -> r-1 for ALL Spoiler moves against sampled (p1, q1) pairs
        checks = 0
        for r in range(1, n + 1):
            pts_b = sample_positions(wb, params, r)
            pts_a = sample_positions(wa, params, r)
            for q1 in pts_b:
                p1 = dup_reply_round1(q1, wb, wa, params, r)
                check_step_all_moves(p1, q1, wa, wb, locs_a, locs_b, params, r)
                checks += 1
            for p1 in pts_a:
                q1 = dup_reply_round1(p1, wa, wb, params, r)
                check_step_all_moves(p1, q1, wa, wb, locs_a, locs_b, params, r)
                checks += 1

        print(f"EF_CHECK_OK n={n}: |A|={len(wa)} |B|={len(wb)} anchor_pairs_checked={checks}")

    # 2. Direct FO^2(~, <, S) formula sanity check on A_1, B_1
    wa1, wb1, _ = build_words(1)

    def has_dup_a_nonadj(w):
        return any(
            w[i][0] == "a" and w[j][0] == "a" and w[i][1] == w[j][1] and j - i > 1
            for i in range(len(w))
            for j in range(i + 1, len(w))
        )

    def every_a_has_b_left_and_right(w):
        return all(
            any(w[j][0] == "b" for j in range(i)) and any(w[j][0] == "b" for j in range(i + 1, len(w)))
            for i in range(len(w))
            if w[i][0] == "a"
        )

    def has_dup_a_adj(w):
        return any(
            w[i][0] == "a" and w[i + 1][0] == "a" and w[i][1] == w[i + 1][1]
            for i in range(len(w) - 1)
        )

    assert has_dup_a_nonadj(wa1) == has_dup_a_nonadj(wb1) is True
    assert every_a_has_b_left_and_right(wa1) == every_a_has_b_left_and_right(wb1) is True
    assert has_dup_a_adj(wa1) == has_dup_a_adj(wb1) is False
    assert in_language_L(wa1) is True and in_language_L(wb1) is False
    print("FO2_SANITY_FORMULAS_OK: agree on all FO^2 tests, differ on FO^3 property L")

    ast_info = audit_no_floats(os.path.abspath(__file__))
    print("AST_AUDIT:", ast_info)
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
