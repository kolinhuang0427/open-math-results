"""Exact zero-float verifier for scout-3's EXPSPACE-completeness proof of
L_ENT (Logic of Temporal Attribute Implications, arXiv:1412.3633v2 /
AMAI 79(4):307-335, doi:10.1007/s10472-016-9526-6), even for fixed |Y| = 1.

Suites:
0. Zero-float AST audit (no floats, /, //, **).
1. Synchronizing Antichain Lemma: constant-weight code (r0=6, h=3, C(6,3)=20)
   inside W_cell = 2*r0 + 2*n + 8 with unique {0, 1} anchor; exhaustive check
   over ALL shifts k in [-3*W_cell, 6*W_cell] and ALL symbols s in S.
2. Binary-doubling blank initialization D_0..D_{n-1} verified for n in {2, 3, 4}
   and every m in [1, 2^n - 2], checking exact blank coverage [m, 2^n - 1] and
   zero leakage outside.
3. Full end-to-end single-attribute (|Y|=1) shift-invariant Horn closure
   lfp_Sigma(A) simulating a deterministic Turing machine on 2^2 = 4 tape cells
   (W=5, W_cell=24, W_row=120) for accepting and rejecting inputs (incl. hitting
   left/right Border -> q_rej; suite 3 exercises right Border), verifying exact agreement with the reference TM
   and slot-structured invariant lfp_Sigma(A) <= N_intended.
4. Non-negative timestamp shift invariance check on Sigma.
"""

import ast
import itertools

def make_codes(symbols):
    # Pick smallest even r0 such that C(r0, r0/2) >= len(symbols)
    r0 = 2
    while True:
        h = r0 >> 1
        combos = list(itertools.combinations(range(r0), h))
        if len(combos) >= len(symbols):
            return r0, {s: frozenset(combos[i]) for i, s in enumerate(symbols)}
        r0 += 2

def slot_pattern(C_map, s):
    return frozenset({0, 1} | {3 + 2 * j for j in C_map[s]})

def horn_closure_bounded(rules, A, max_rounds, z_lo, z_hi):
    """Exact bounded-window evaluation of lfp_Sigma(A) (exact on [z_lo, z_hi]
       when no rule fires across boundary into [z_lo, z_hi])."""
    M = set(A)
    for _ in range(max_rounds):
        add = set()
        # Collect all candidate shifts from anchor elements: for any rule with non-empty A_r,
        # pick a minimum element a0 of A_r and try k = m - a0 for m in M
        for Ar, Br in rules:
            a0 = min(Ar)
            for m in M:
                k = m - a0
                if all((a + k) in M for a in Ar):
                    for b in Br:
                        bz = b + k
                        if z_lo <= bz <= z_hi and bz not in M:
                            add.add(bz)
        if not add:
            break
        M.update(add)
    return M

def run_tm_ref(delta, q0, qacc, qrej, blank, x, tape_len, max_steps):
    tape = [x[i] if i < len(x) else blank for i in range(tape_len)]
    q = q0
    head = 0
    rows = []
    for _ in range(max_steps):
        row = [tape[i] if i != head else (q, tape[i]) for i in range(tape_len)]
        rows.append(row)
        q2, b, d = delta[(q, tape[head])]
        tape[head] = b
        if d == "S":
            q = q2
        elif d == "L":
            if head == 0:
                q = qrej
            else:
                head -= 1
                q = q2
        elif d == "R":
            if head == tape_len - 1:
                q = qrej
            else:
                head += 1
                q = q2
    accepted = any(isinstance(s, tuple) and s[0] == qacc for row in rows for s in row)
    return accepted, rows

def build_ltai_instance(gamma, states, q0, qacc, qrej, blank, delta, x, n):
    symbols = list(gamma) + [(q, a) for q in states for a in gamma] + ["BORDER"]
    r0, C_map = make_codes(symbols)
    P = {s: slot_pattern(C_map, s) for s in symbols}
    W_cell = 2 * r0 + 2 * n + 8
    W = (1 << n) + 1
    W_row = W * W_cell
    acc = 2 * r0 + 3
    d_off = [2 * r0 + 5 + 2 * r for r in range(n)]

    rules = []
    # 1. Binary-doubling blank rules
    for r in range(1, n):
        shift = (1 << (r - 1)) * W_cell
        rules.append((frozenset({0, 1, d_off[r]}),
                      frozenset({d_off[r - 1], shift, shift + 1, shift + d_off[r - 1]})))
    rules.append((frozenset({0, 1, d_off[0]}), P[blank]))

    # 2. Border propagation
    rules.append((frozenset(z - W_row for z in P["BORDER"]), P["BORDER"]))

    # 3. Local TM transition rules
    non_border = list(gamma) + [(q, a) for q in states for a in gamma]
    for alpha in symbols:
        for beta in non_border:
            for gam in symbols:
                # Require at most one head in (alpha, beta, gamma)
                heads = sum(isinstance(u, tuple) for u in (alpha, beta, gam))
                if heads > 1:
                    continue
                if isinstance(beta, tuple):
                    q, a = beta
                    q2, b, d = delta[(q, a)]
                    if d == "S":
                        bp = (q2, b)
                    elif (d == "L" and alpha == "BORDER") or (d == "R" and gam == "BORDER"):
                        bp = (qrej, b)
                    else:
                        bp = b
                elif isinstance(alpha, tuple):
                    q, a = alpha
                    q2, b, d = delta[(q, a)]
                    bp = (q2, beta) if d == "R" else beta
                elif isinstance(gam, tuple):
                    q, a = gam
                    q2, b, d = delta[(q, a)]
                    bp = (q2, beta) if d == "L" else beta
                else:
                    bp = beta
                ant = (frozenset(z - W_row - W_cell for z in P[alpha])
                       | frozenset(z - W_row for z in P[beta])
                       | frozenset(z - W_row + W_cell for z in P[gam]))
                rules.append((ant, P[bp]))

    # 4. Accept trigger
    for a in gamma:
        rules.append((P[(qacc, a)], frozenset({acc})))
    # 5. Accept propagation
    rules.append((frozenset({0, 1, acc}), frozenset({acc - W_cell})))

    # Initial seed A
    tape_len = 1 << n
    m = len(x) if len(x) >= 1 else 1
    assert tape_len >= m + 2
    A = set()
    A.update(z - W_cell for z in P["BORDER"])
    A.update(z + tape_len * W_cell for z in P["BORDER"])
    first_sym = (q0, x[0] if x else blank)
    A.update(P[first_sym])
    for i in range(1, m):
        A.update(z + i * W_cell for z in P[x[i]])
    # Binary decomposition of tape_len - m into disjoint intervals [c_r, c_r + 2^r - 1]
    rem = tape_len - m
    cur = m
    for r in range(n - 1, -1, -1):
        block = 1 << r
        if rem >= block:
            A.update({cur * W_cell, cur * W_cell + 1, cur * W_cell + d_off[r]})
            cur += block
            rem -= block
    assert rem == 0 and cur == tape_len
    B = frozenset({acc})
    return rules, frozenset(A), B, W_cell, W, W_row, acc, d_off, P, r0

def main():
    # Suite 0: Zero-float AST audit
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            bad.append(("float", node.lineno))
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow)):
            bad.append((type(node).__name__, getattr(node, "lineno", -1)))
    assert not bad, f"AST_BAD: {bad}"
    print("AST_BAD: []")

    # Suite 1: Synchronizing Antichain Lemma over all shifts
    gamma = ("0", "1")
    states = ("q0", "q1", "qa", "qr")
    symbols = list(gamma) + [(q, a) for q in states for a in gamma] + ["BORDER"]
    r0, C_map = make_codes(symbols)
    P = {s: slot_pattern(C_map, s) for s in symbols}
    assert r0 == 6
    n_test = 2
    W_cell = 2 * r0 + 2 * n_test + 8
    acc = 2 * r0 + 3
    d_off = [2 * r0 + 5 + 2 * r for r in range(n_test)]
    # Place distinct symbols in slots c = 0..5, plus acc & all d_r bits everywhere
    placed = [symbols[0], symbols[2], symbols[5], symbols[8], symbols[10], symbols[1]]
    N = set()
    for c, sym in enumerate(placed):
        N.update(z + c * W_cell for z in P[sym])
        N.add(c * W_cell + acc)
        for d in d_off:
            N.add(c * W_cell + d)
    for k in range(-3 * W_cell, 6 * W_cell + 1):
        if {k, k + 1}.issubset(N):
            assert k % W_cell == 0
        for sym in symbols:
            if all((z + k) in N for z in P[sym]):
                assert k % W_cell == 0
                idx = -1
                for cc in range(len(placed)):
                    if cc * W_cell == k:
                        idx = cc
                assert idx >= 0 and placed[idx] == sym
    print(f"SUITE 1 PASS: Synchronizing Antichain Lemma exact (r0={r0}, W_cell={W_cell}, |S|={len(symbols)})")

    # Suite 2: Binary-doubling blank initialization exact for n = 2, 3, 4
    checked_dbl = 0
    for n in (2, 3, 4):
        W_c = 2 * r0 + 2 * n + 8
        d_o = [2 * r0 + 5 + 2 * r for r in range(n)]
        dbl_rules = []
        for r in range(1, n):
            sh = (1 << (r - 1)) * W_c
            dbl_rules.append((frozenset({0, 1, d_o[r]}),
                              frozenset({d_o[r - 1], sh, sh + 1, sh + d_o[r - 1]})))
        blank_pat = P["0"]
        dbl_rules.append((frozenset({0, 1, d_o[0]}), blank_pat))
        tape_len = 1 << n
        for m in range(1, tape_len - 1):
            A0 = set()
            rem = tape_len - m
            cur = m
            for r in range(n - 1, -1, -1):
                blk = 1 << r
                if rem >= blk:
                    A0.update({cur * W_c, cur * W_c + 1, cur * W_c + d_o[r]})
                    cur += blk
                    rem -= blk
            M0 = horn_closure_bounded(dbl_rules, A0, n + 2, -W_c, (tape_len + 2) * W_c)
            for c in range(-1, tape_len + 2):
                has_blank = all((z + c * W_c) in M0 for z in blank_pat)
                assert has_blank == (m <= c < tape_len), f"Blank mismatch n={n}, m={m}, c={c}"
            checked_dbl += 1
    print(f"SUITE 2 PASS: Binary-doubling blank init exact ({checked_dbl} (n,m) cases, n=2..4)")

    # Suite 3: Full single-attribute (|Y|=1) DTM simulation on 2^2 = 4 cells
    # TM accepts iff input starts with "1" and contains a "0" somewhere before cell 4!
    #   q0 on '1' -> q1, '1', R; q0 on '0' -> qr, '0', S
    #   q1 on '0' -> qa, '0', S; q1 on '1' -> q1, '1', R
    #   qa stays in qa; qr stays in qr.
    # Tests: "10" (accept at t=2, i=1), "01"/"00" (reject at t=0),
    #        "11" (tape "1111" runs into right BORDER -> q_rej).
    delta = {
        ("q0", "1"): ("q1", "1", "R"),
        ("q0", "0"): ("qr", "0", "S"),
        ("q1", "0"): ("qa", "0", "S"),
        ("q1", "1"): ("q1", "1", "R"),
        ("qa", "0"): ("qa", "0", "S"), ("qa", "1"): ("qa", "1", "S"),
        ("qr", "0"): ("qr", "0", "S"), ("qr", "1"): ("qr", "1", "S"),
    }
    blank = "1"
    test_cases = [("10", True), ("01", False), ("11", False), ("00", False)]
    for x, expected in test_cases:
        acc_ref, rows = run_tm_ref(delta, "q0", "qa", "qr", blank, x, 4, 6)
        assert acc_ref == expected, f"Ref mismatch on {x}"
        rules, A, B, W_cell, W, W_row, acc, d_off, P_map, _ = build_ltai_instance(
            gamma, states, "q0", "qa", "qr", blank, delta, x, 2
        )
        # Simulate rows 0..4 (window covers cells -2 .. 5*W - 1)
        z_lo = -2 * W_cell
        z_hi = 5 * W_row - 1
        M = horn_closure_bounded(rules, A, 24, z_lo, z_hi)
        assert (acc in M) == expected, f"LTAI mismatch on {x}: got {acc in M}, exp {expected}"
        # Build N_intended on rows 0..4 and check M <= N_intended (slot-structured invariant)
        N_int = set(z - W_cell for z in P_map["BORDER"])
        for t in range(5):
            for i in range(4):
                N_int.update(z + (t * W + i) * W_cell for z in P_map[rows[t][i]])
            N_int.update(z + (t * W + 4) * W_cell for z in P_map["BORDER"])
        # Doubling marks inside [len(x), 3]
        rem = 4 - len(x)
        cur = len(x)
        for r in range(1, -1, -1):
            blk = 1 << r
            if rem >= blk:
                for q in range(r + 1):
                    for ell in range(1 << (r - q)):
                        N_int.add((cur + ell * (1 << q)) * W_cell + d_off[q])
                cur += blk
                rem -= blk
        if expected:
            c_star = max(t * W + i for t in range(5) for i in range(4)
                         if isinstance(rows[t][i], tuple) and rows[t][i][0] == "qa")
            for c in range(-2, c_star + 1):
                N_int.add(c * W_cell + acc)
        assert M.issubset(N_int), f"Leakage outside N_intended on {x}: {sorted(M - N_int)[:10]}"
        # Verify exact cell symbols on rows 0..4 match reference TM uniquely!
        for t in range(5):
            for i in range(4):
                c = t * W + i
                matched = [s for s in symbols if all((z + c * W_cell) in M for z in P_map[s])]
                assert matched == [rows[t][i]], f"Cell ({t},{i}) on {x}: {matched} vs {rows[t][i]}"
            # Border cell i=4
            cb = t * W + 4
            assert [s for s in symbols if all((z + cb * W_cell) in M for z in P_map[s])] == ["BORDER"]
    print("SUITE 3 PASS: Full |Y|=1 DTM simulation exact (4/4 inputs, unique symbols rows 0..4, M<=N_intended, border->qr)")

    # Suite 4: Non-negative timestamp shift invariance check (both accepting and rejecting)
    for x, expected in (("10", True), ("11", False)):
        rules, A, B, W_cell, W, W_row, acc, _, _, _ = build_ltai_instance(
            gamma, states, "q0", "qa", "qr", blank, delta, x, 2
        )
        shift_pos = W_row + W_cell
        rules_nn = [(frozenset(z + shift_pos for z in Ar), frozenset(z + shift_pos for z in Br)) for Ar, Br in rules]
        assert all(z >= 0 for Ar, Br in rules_nn for z in (Ar | Br))
        A_nn = frozenset(z + W_cell for z in A)
        assert all(z >= 0 for z in A_nn)
        acc_nn = acc + W_cell
        assert acc_nn >= 0
        M_nn = horn_closure_bounded(rules_nn, A_nn, 24, -W_cell, 5 * W_row + W_cell - 1)
        assert (acc_nn in M_nn) == expected
    print("SUITE 4 PASS: Non-negative timestamp shift invariance exact (all rule timestamps >= 0, acc & rej)")
    print("PASS")

if __name__ == "__main__":
    main()
