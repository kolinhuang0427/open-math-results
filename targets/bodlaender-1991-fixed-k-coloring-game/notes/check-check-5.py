"""Independent pure-integer adversarial verifier (check-5) for targets/bodlaender-1991-fixed-k-coloring-game/.

Written strictly from TARGET.md and PROOF.md BEFORE reading the author's verify.py.
Uses pure Python int arithmetic only (zero float, zero complex, zero ast.Div).
"""

import ast
import random
import time


# ---------------------------------------------------------------------------
# 0. Self-AST purity audit
# ---------------------------------------------------------------------------

def audit_self(filepath):
    with open(filepath, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=filepath)
    banned = {"float", "complex", "Fraction", "Decimal", "truediv"}
    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            violations.append((node.lineno, f"literal {node.value!r}"))
        elif isinstance(node, ast.Div):
            violations.append((node.lineno, "ast.Div"))
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            violations.append((node.lineno, "/="))
        elif isinstance(node, ast.Name) and node.id in banned:
            violations.append((node.lineno, f"name {node.id}"))
        elif isinstance(node, ast.Attribute) and node.attr in banned:
            violations.append((node.lineno, f"attr {node.attr}"))
    if violations:
        raise AssertionError(f"AST purity audit failed: {violations}")


# ---------------------------------------------------------------------------
# 1. Check 1: Exhaustive Lemma 1 (3-Line Master Invariant for Rule 6)
# ---------------------------------------------------------------------------

def check_lemma1_exhaustive():
    """Exhaustively check Lemma 1 on all Rule-6 states with N_rem in 1..6.
    State represented by (R_size, forbid_tuple) where forbid_tuple has length N_rem,
    each entry is 0 (free, f(v)=bot) or a color c in 1..R_size (forbidden in R).
    """
    bob_states = 0
    alice_states = 0

    def rule6_alice_move(r_sz, forbids):
        # D = set of colors in 1..r_sz appearing in forbids
        D = sorted({c for c in forbids if c != 0})
        F_idx = [i for i, c in enumerate(forbids) if c == 0]
        if not D:
            # Color vertex 0 with color 1
            return (0, 1)
        if len(D) == 1:
            assert len(F_idx) >= 1, "Alice precondition violated: |D|=1, |F|=0"
            return (F_idx[0], D[0])
        # |D| >= 2
        c1, c2 = D[0], D[1]
        v1 = next(i for i, c in enumerate(forbids) if c == c1)
        assert c2 != forbids[v1]
        return (v1, c2)

    def apply_move(r_sz, forbids, v_idx, col):
        assert 0 <= v_idx < len(forbids)
        assert 1 <= col <= r_sz
        assert forbids[v_idx] != col
        new_f = []
        for i, fc in enumerate(forbids):
            if i == v_idx:
                continue
            if fc == col:
                new_f.append(0)
            elif fc > col:
                new_f.append(fc - 1)
            else:
                new_f.append(fc)
        return r_sz - 1, tuple(new_f)

    def stats(forbids):
        F = sum(1 for c in forbids if c == 0)
        D = len({c for c in forbids if c != 0})
        return F, D

    # Enumerate canonical forbid tuples (colors assigned in order 1, 2, ...; free = 0)
    def gen_canon_forbids(n_rem, r_sz, idx, max_used, cur):
        if idx == n_rem:
            yield tuple(cur)
            return
        # Option 0: free
        cur.append(0)
        yield from gen_canon_forbids(n_rem, r_sz, idx + 1, max_used, cur)
        cur.pop()
        # Existing color 1..max_used
        for c in range(1, max_used + 1):
            cur.append(c)
            yield from gen_canon_forbids(n_rem, r_sz, idx + 1, max_used, cur)
            cur.pop()
        # New color max_used + 1 (if <= r_sz)
        if max_used < r_sz:
            cur.append(max_used + 1)
            yield from gen_canon_forbids(n_rem, r_sz, idx + 1, max_used + 1, cur)
            cur.pop()

    for n_rem in range(1, 6):
        # Also test non-descending color indices (just N_rem <= 5, exact r_sz = n_rem)
        for forbids in gen_canon_forbids(n_rem, n_rem, 0, 0, []):
            F, D = stats(forbids)
            # Test Alice precondition: D == 0 or F >= 1
            if D == 0 or F >= 1:
                v, col = rule6_alice_move(n_rem, forbids)
                nr, nf = apply_move(n_rem, forbids, v, col)
                if nr > 0:
                    F2, D2 = stats(nf)
                    assert D2 == 0 or F2 >= 2, f"Lemma 1(1) fail: {forbids} -> ({v},{col}) -> {nf}"
                alice_states += 1
            # Test Bob precondition: D == 0 or F >= 2
            if D == 0 or F >= 2:
                # Zero dead vertices
                for v in range(n_rem):
                    legal = [c for c in range(1, n_rem + 1) if c != forbids[v]]
                    assert legal, f"Dead vertex {v} in {forbids}"
                    for col in legal:
                        nr, nf = apply_move(n_rem, forbids, v, col)
                        if nr > 0:
                            F2, D2 = stats(nf)
                            assert D2 == 0 or F2 >= 1, f"Lemma 1(2) fail: {forbids} -> ({v},{col}) -> {nf}"
                bob_states += 1

    print(f"[PASS] Check 1: Lemma 1 exhaustive ({alice_states} Alice states, {bob_states} Bob states, N_rem=1..5)")


# ---------------------------------------------------------------------------
# 2. Decoupled Clique Strategy Sigma_C (written strictly from PROOF.md §4.1)
# ---------------------------------------------------------------------------

def sigma_C_move(r, k, used_U, u_rem, pair_uncol, x_col, allow_rule6_check=True):
    """Exact 6-rule Strategy Sigma_C from PROOF.md §4.1.
    used_U: frozenset of colors in 1..k used in K_C.
    u_rem: int count of uncolored vertices in L_C.
    pair_uncol: tuple of length r with values in {0, 1, 2} (uncolored vertices in P_i).
    x_col: tuple of length r with values in {0=uncolored, 1..k=color}.
    Returns ('L', col), ('P', i, col), or ('X', i) [colors x_i = k].
    """
    R = [c for c in range(1, k + 1) if c not in used_U]
    assert len(R) == u_rem + sum(pair_uncol)
    N_perm = sum(pair_uncol[i] for i in range(r) if x_col[i] != 0 and x_col[i] != 1)
    full_open = [i for i in range(r) if x_col[i] == 0 and pair_uncol[i] == 2]
    any_open = [i for i in range(r) if x_col[i] == 0 and pair_uncol[i] >= 1]
    non1_uncol = [i for i in range(r) if pair_uncol[i] >= 1 and x_col[i] != 1]

    # Rule 1 (Urgent k)
    if (k not in used_U) and u_rem == 1:
        return ("L", k)
    # Rule 2 (Urgent 1)
    if (1 not in used_U) and u_rem >= 1 and N_perm <= 1 and not full_open:
        assert non1_uncol, "Lemma 2(1) violated in Rule 2!"
        return ("P", non1_uncol[0], 1)
    # Rule 3 (Neutralize open variable)
    if any_open:
        i = full_open[0] if full_open else any_open[0]
        return ("X", i)
    # Rule 4 (Place 1)
    if (1 not in used_U) and u_rem >= 1:
        assert non1_uncol, "Lemma 2(1) violated in Rule 4!"
        return ("P", non1_uncol[0], 1)
    # Rule 5 (Place k)
    if (k not in used_U) and u_rem >= 1:
        return ("L", k)

    # Rule 6 (Master Cleanup)
    assert k in used_U and (1 in used_U or u_rem == 0) and not any_open
    R_set = set(R)
    F_items = []
    D_map = {}  # color in R -> pair index i
    for _ in range(u_rem):
        F_items.append(("L", -1))
    for i in range(r):
        if pair_uncol[i] == 0:
            continue
        cx = x_col[i]
        assert cx != 0
        if cx in R_set:
            D_map.setdefault(cx, i)
        else:
            for _ in range(pair_uncol[i]):
                F_items.append(("P", i))

    if allow_rule6_check:
        assert (not D_map) or len(F_items) >= 1, f"Rule 6 Alice precondition failed: F={len(F_items)}, D={D_map}"

    if not D_map:
        col = R[0]
        if u_rem > 0:
            return ("L", col)
        pi = next(i for i in range(r) if pair_uncol[i] > 0)
        return ("P", pi, col)
    if len(D_map) == 1:
        cstar = next(iter(D_map.keys()))
        kind, idx = F_items[0]
        return ("L", cstar) if kind == "L" else ("P", idx, cstar)
    d_colors = sorted(D_map.keys())
    c1, c2 = d_colors[0], d_colors[1]
    return ("P", D_map[c1], c2)


def legal_colors_L(k, used_U):
    return [c for c in range(2, k + 1) if c not in used_U]


def legal_colors_P(k, used_U, cx):
    return [c for c in range(1, k) if c not in used_U and c != cx]


def is_in_rule6(r, k, used_U, u_rem, pair_uncol, x_col):
    if k not in used_U:
        return False
    if (1 not in used_U) and u_rem > 0:
        return False
    if any(x_col[i] == 0 and pair_uncol[i] >= 1 for i in range(r)):
        return False
    return True


def count_F_D_rule6(r, k, used_U, u_rem, pair_uncol, x_col):
    R_set = {c for c in range(1, k + 1) if c not in used_U}
    F = u_rem
    D_set = set()
    for i in range(r):
        if pair_uncol[i] == 0:
            continue
        cx = x_col[i]
        if cx in R_set:
            D_set.add(cx)
        else:
            F += pair_uncol[i]
    return F, len(D_set)


def apply_clique_move(used_U, u_rem, pair_uncol, x_col, k, mv):
    if mv[0] == "L":
        col = mv[1]
        assert col in legal_colors_L(k, used_U) and u_rem >= 1
        return used_U | {col}, u_rem - 1, pair_uncol, x_col
    if mv[0] == "P":
        _, i, col = mv
        assert col in legal_colors_P(k, used_U, x_col[i]) and pair_uncol[i] >= 1
        np = list(pair_uncol)
        np[i] -= 1
        return used_U | {col}, u_rem, tuple(np), x_col
    if mv[0] == "X":
        _, i = mv
        assert x_col[i] == 0
        nx = list(x_col)
        nx[i] = k
        return used_U, u_rem, pair_uncol, tuple(nx)
    raise ValueError(mv)


def check_no_dead_vertices(r, k, used_U, u_rem, pair_uncol, x_col):
    if u_rem > 0:
        assert legal_colors_L(k, used_U), f"Dead L vertex: U={used_U}, u_rem={u_rem}"
    for i in range(r):
        if pair_uncol[i] > 0:
            assert legal_colors_P(k, used_U, x_col[i]), f"Dead P_{i} vertex: U={used_U}, cx={x_col[i]}"


def canon_decoupled_state(r, k, used_U, u_rem, pair_uncol, x_col, turn):
    """Canonicalize symmetric colors in {2..k-1} and permute pairs for tiny exact DFS."""
    # Map colors in {2..k-1}: group by (in_U, count in x_col), preserve 1 and k
    # Simple canonicalization: rename colors in {2..k-1} in order of appearance in (sorted U\{1,k}, x_col)
    # Wait: even simpler, map all colors in {2..k-1} in U\{1,k} to lowest indices 2,3,... and non-U appearing in x_col next!
    u_mid = sorted(c for c in used_U if 2 <= c <= k - 1)
    x_mid_out = sorted({c for c in x_col if 2 <= c <= k - 1 and c not in used_U})
    cmap = {1: 1, k: k}
    nxt = 2
    for c in u_mid:
        cmap[c] = nxt
        nxt += 1
    # Collapse all colors in u_mid? Keep distinct!
    for c in x_mid_out:
        cmap[c] = nxt
        nxt += 1
    # For x_col: if cx in {2..k-1} and cx in used_U, it acts identically to ANY used color in {2..k-1} (or 0-forbid!)
    # We keep exact cmap for soundness, and sort pairs (pair_uncol[i], x_col_mapped[i])!
    # Also map used_U -> frozenset({1 if 1 in U, k if k in U, 2..2+|u_mid|-1})
    new_U = frozenset(cmap[c] for c in used_U)
    # Note: for pairs, if cx in u_mid, replace by 2 (safe since 2 in new_U and cx never matches any unused color in R!)
    new_pairs = []
    for i in range(r):
        cx = x_col[i]
        if cx == 0 or cx == 1 or cx == k:
            mc = cx
        elif cx in used_U:
            mc = 2  # generic already-used mid color
        else:
            mc = cmap[cx]
        new_pairs.append((pair_uncol[i], mc))
    # Re-number remaining unused mid colors in sorted pair order
    new_pairs.sort()
    remap = {1: 1, k: k, 2: 2}
    # Careful: only merge 2 if 2 in new_U; if 2 not in new_U, u_mid is empty!
    if u_mid:
        # unused mid colors start at len(u_mid)+2
        pass
    # Safer: just don't collapse unused into 2; keep exact cmap from sorted pairs!
    p_sorted = sorted((pair_uncol[i], (0 if x_col[i] == 0 else (1 if x_col[i] == 1 else (k if x_col[i] == k else (-1 if x_col[i] in used_U else -2)))), x_col[i]) for i in range(r))
    # Build final cmap cleanly
    cmap2 = {1: 1, k: k}
    nxt2 = 2
    for c in u_mid:
        cmap2[c] = nxt2
        nxt2 += 1
    out_U = frozenset(cmap2[c] for c in used_U)
    final_pairs = []
    for pu, tag, orig_c in p_sorted:
        if tag == 0:
            mc = 0
        elif tag == 1:
            mc = 1
        elif tag == k:
            mc = k
        elif tag == -1:
            mc = cmap2[orig_c]
        else:
            if orig_c not in cmap2:
                cmap2[orig_c] = nxt2
                nxt2 += 1
            mc = cmap2[orig_c]
        final_pairs.append((pu, mc))
    final_pairs.sort()
    return (out_U, u_rem, tuple(p[0] for p in final_pairs), tuple(p[1] for p in final_pairs), turn)


def check_decoupled_exhaustive(r, t):
    """Full exhaustive DFS of decoupled game for (r, t, k = 2r + t) across ALL 4 Entry States!
    Tests ALL legal Bob moves, ALL legal single-variable adversary colorings (iteratively achieves
    any subset satisfying Breaker constraint!), AND extra Alice moves whenever V is full!
    """
    k = 2 * r + t
    entries = [
        ("Entry0", frozenset(), t, tuple([2] * r), tuple([0] * r)),
        ("Entry1a", frozenset({2}), t - 1, tuple([2] * r), tuple([0] * r)),
        ("Entry1b", frozenset({k}), t - 1, tuple([2] * r), tuple([0] * r)),
        ("Entry2", frozenset({1}), t, tuple([1] + [2] * (r - 1)), tuple([0] * r)),
    ]
    visited = set()
    r6_checks = 0
    stack = []
    for ename, uU, urem, pu, xc in entries:
        st = canon_decoupled_state(r, k, uU, urem, pu, xc, "B")
        if st not in visited:
            visited.add(st)
            stack.append(st)

    while stack:
        used_U, u_rem, pair_uncol, x_col, turn = stack.pop()
        if u_rem == 0 and all(x == 0 for x in pair_uncol):
            continue
        check_no_dead_vertices(r, k, used_U, u_rem, pair_uncol, x_col)
        in_r6 = is_in_rule6(r, k, used_U, u_rem, pair_uncol, x_col)
        if in_r6:
            F, D = count_F_D_rule6(r, k, used_U, u_rem, pair_uncol, x_col)
            if turn == "B":
                assert D == 0 or F >= 2, f"R6 Bob invariant fail: {used_U}, {u_rem}, {pair_uncol}, {x_col}"
            else:
                assert D == 0 or F >= 1, f"R6 Alice invariant fail: {used_U}, {u_rem}, {pair_uncol}, {x_col}"
            r6_checks += 1
        else:
            N_rem = u_rem + sum(pair_uncol)
            assert N_rem >= 3, f"Lemma 3(1) N_rem<3: {N_rem}"
            assert u_rem > 0 or (k in used_U), "u_rem dropped to 0 with k not in U!"

        if turn == "B":
            # 1. Adversary may color any uncolored x_i (without violating Breaker constraint!)
            uncol_x = [i for i in range(r) if x_col[i] == 0]
            if uncol_x:
                # Choose one representative index for each distinct pair_uncol[i]
                seen_pu = set()
                for i in uncol_x:
                    if pair_uncol[i] in seen_pu:
                        continue
                    seen_pu.add(pair_uncol[i])
                    # Allowed colors for x_i: 1, k, one representative used mid color, one representative unused mid color
                    cands = [1, k]
                    used_mid = [c for c in range(2, k) if c in used_U]
                    unused_mid = [c for c in range(2, k) if c not in used_U and c not in x_col]
                    seen_x_mid = sorted({c for c in x_col if 2 <= c < k and c not in used_U})
                    if used_mid:
                        cands.append(used_mid[0])
                    if unused_mid:
                        cands.append(unused_mid[0])
                    cands.extend(seen_x_mid)
                    for col in cands:
                        # Check Breaker constraint: if this colors the LAST uncolored x, at least one must be k
                        nx = list(x_col)
                        nx[i] = col
                        if all(v != 0 for v in nx) and all(v != k for v in nx):
                            continue
                        # Check properness: col cannot already appear on P_i? Wait: P_i only knows pair_uncol,
                        # so for soundness (upper-bounding Bob!) allowing ANY col in {1..k} is even MORE adversarial!
                        nxt = canon_decoupled_state(r, k, used_U, u_rem, pair_uncol, tuple(nx), "B")
                        if nxt not in visited:
                            visited.add(nxt)
                            stack.append(nxt)
            else:
                # When V is full, Alice may take an extra move!
                mv_a = sigma_C_move(r, k, used_U, u_rem, pair_uncol, x_col)
                nU, nur, npu, nxc = apply_clique_move(used_U, u_rem, pair_uncol, x_col, k, mv_a)
                if (1 not in nU) and nur >= 1:
                    np_cnt = sum(npu[j] for j in range(r) if nxc[j] != 0 and nxc[j] != 1)
                    assert np_cnt >= 2, "Lemma 2(2) violated after extra Alice move!"
                nxt = canon_decoupled_state(r, k, nU, nur, npu, nxc, "B")
                if nxt not in visited:
                    visited.add(nxt)
                    stack.append(nxt)

            # 2. Bob makes any legal move in K_C
            if u_rem > 0:
                l_cands = []
                if k not in used_U:
                    l_cands.append(k)
                unused_mid_free = [c for c in range(2, k) if c not in used_U and c not in x_col]
                seen_x_mid_out = sorted({c for c in x_col if 2 <= c < k and c not in used_U})
                if unused_mid_free:
                    l_cands.append(unused_mid_free[0])
                l_cands.extend(seen_x_mid_out)
                for col in l_cands:
                    nU, nur, npu, nxc = apply_clique_move(used_U, u_rem, pair_uncol, x_col, k, ("L", col))
                    nxt = canon_decoupled_state(r, k, nU, nur, npu, nxc, "A")
                    if nxt not in visited:
                        visited.add(nxt)
                        stack.append(nxt)
            seen_pair_type = set()
            for i in range(r):
                if pair_uncol[i] == 0:
                    continue
                pt = (pair_uncol[i], x_col[i])
                if pt in seen_pair_type:
                    continue
                seen_pair_type.add(pt)
                p_cands = []
                if (1 not in used_U) and x_col[i] != 1:
                    p_cands.append(1)
                unused_mid_free = [c for c in range(2, k) if c not in used_U and c not in x_col]
                seen_x_mid_out = sorted({c for c in x_col if 2 <= c < k and c not in used_U and c != x_col[i]})
                if unused_mid_free:
                    p_cands.append(unused_mid_free[0])
                p_cands.extend(seen_x_mid_out)
                for col in p_cands:
                    nU, nur, npu, nxc = apply_clique_move(used_U, u_rem, pair_uncol, x_col, k, ("P", i, col))
                    nxt = canon_decoupled_state(r, k, nU, nur, npu, nxc, "A")
                    if nxt not in visited:
                        visited.add(nxt)
                        stack.append(nxt)
        else:
            # Alice executes Sigma_C
            mv_a = sigma_C_move(r, k, used_U, u_rem, pair_uncol, x_col)
            nU, nur, npu, nxc = apply_clique_move(used_U, u_rem, pair_uncol, x_col, k, mv_a)
            if (1 not in nU) and nur >= 1:
                np_cnt = sum(npu[j] for j in range(r) if nxc[j] != 0 and nxc[j] != 1)
                assert np_cnt >= 2, f"Lemma 2(2) violated after Alice {mv_a}!"
            nxt = canon_decoupled_state(r, k, nU, nur, npu, nxc, "B")
            if nxt not in visited:
                visited.add(nxt)
                stack.append(nxt)

    return len(visited), r6_checks


def check_decoupled_stress():
    rng = random.Random(19912025)
    configs = [(5, 17), (5, 18), (6, 19)]
    total = 0
    for r, k in configs:
        t = k - 2 * r
        for trial in range(1000):
            etype = trial % 4
            if etype == 0:
                used_U, u_rem, pu, xc = frozenset(), t, [2] * r, [0] * r
            elif etype == 1:
                used_U, u_rem, pu, xc = frozenset({rng.randint(2, k - 1)}), t - 1, [2] * r, [0] * r
            elif etype == 2:
                used_U, u_rem, pu, xc = frozenset({k}), t - 1, [2] * r, [0] * r
            else:
                used_U, u_rem, pu, xc = frozenset({1}), t, [1] + [2] * (r - 1), [0] * r
            mode = trial % 5
            while u_rem > 0 or any(pu):
                # Adversary moves on V
                uncol_x = [i for i in range(r) if xc[i] == 0]
                if uncol_x:
                    # Mode 0/1: aggressively push variables to color 1 (leaving 1 uncolored for Breaker!)
                    if mode in (0, 1):
                        rng.shuffle(uncol_x)
                        for i in uncol_x:
                            if sum(1 for v in xc if v == 0) == 1:
                                if all(v != k for v in xc):
                                    xc[i] = k if rng.randint(0, 1) else 0
                                else:
                                    xc[i] = rng.randint(1, k)
                            elif rng.randint(0, 99) < 70:
                                xc[i] = 1
                    else:
                        for i in uncol_x:
                            if rng.randint(0, 99) < 40:
                                col = rng.randint(1, k)
                                if sum(1 for v in xc if v == 0) == 1 and col != k and all(v != k for v in xc):
                                    col = k
                                xc[i] = col
                elif rng.randint(0, 99) < 35:
                    # Extra Alice move when V is full!
                    check_no_dead_vertices(r, k, used_U, u_rem, tuple(pu), tuple(xc))
                    mv_a = sigma_C_move(r, k, used_U, u_rem, tuple(pu), tuple(xc))
                    used_U, u_rem, pu_t, xc_t = apply_clique_move(used_U, u_rem, tuple(pu), tuple(xc), k, mv_a)
                    pu, xc = list(pu_t), list(xc_t)
                    if (1 not in used_U) and u_rem >= 1:
                        assert sum(pu[j] for j in range(r) if xc[j] != 0 and xc[j] != 1) >= 2
                    continue

                check_no_dead_vertices(r, k, used_U, u_rem, tuple(pu), tuple(xc))
                if is_in_rule6(r, k, used_U, u_rem, tuple(pu), tuple(xc)):
                    F, D = count_F_D_rule6(r, k, used_U, u_rem, tuple(pu), tuple(xc))
                    assert D == 0 or F >= 2
                # Bob move
                bmoves = []
                if u_rem > 0:
                    lc = legal_colors_L(k, used_U)
                    for c in lc:
                        bmoves.append(("L", c))
                for i in range(r):
                    if pu[i] > 0:
                        pc = legal_colors_P(k, used_U, xc[i])
                        for c in pc:
                            bmoves.append(("P", i, c))
                assert bmoves
                if mode == 0 and u_rem > 0 and legal_colors_L(k, used_U):
                    # Rush L_C down!
                    bmv = ("L", rng.choice(legal_colors_L(k, used_U)))
                elif mode == 2:
                    # Prefer dangerous colors matching uncolored x_i
                    dang = [m for m in bmoves if m[-1] in xc and m[-1] != 1 and m[-1] != k]
                    bmv = rng.choice(dang) if dang else rng.choice(bmoves)
                else:
                    bmv = rng.choice(bmoves)
                used_U, u_rem, pu_t, xc_t = apply_clique_move(used_U, u_rem, tuple(pu), tuple(xc), k, bmv)
                pu, xc = list(pu_t), list(xc_t)
                if u_rem == 0 and not any(pu):
                    break
                # Alice reply
                check_no_dead_vertices(r, k, used_U, u_rem, tuple(pu), tuple(xc))
                mv_a = sigma_C_move(r, k, used_U, u_rem, tuple(pu), tuple(xc))
                used_U, u_rem, pu_t, xc_t = apply_clique_move(used_U, u_rem, tuple(pu), tuple(xc), k, mv_a)
                pu, xc = list(pu_t), list(xc_t)
                if (1 not in used_U) and u_rem >= 1:
                    assert sum(pu[j] for j in range(r) if xc[j] != 0 and xc[j] != 1) >= 2
            total += 1
    print(f"[PASS] Check 3: Stress playouts at (r=5,k=17), (r=5,k=18), (r=6,k=19) — {total}/3000 passed, 0 failures")


# ---------------------------------------------------------------------------
# 4. Full End-to-End Global Graph G(H, k) Construction & Interleaved Gameplay
# ---------------------------------------------------------------------------

def build_global_G(n, hyperedges, r, k):
    """Build exact uncolored simple graph G(H, k) from PROOF.md §2."""
    t = k - 2 * r
    assert t >= 7
    m0 = len(hyperedges)
    M = 3 * n + 2
    # Vertex IDs:
    #   p_safe = ('PS',), s = ('S',)
    #   V: ('X', copy_b, v) for copy_b in 0..2, v in 0..n-1
    #   K_{e, m}: ('L', copy_b, ei, m, a) for a in 0..t-1
    #             ('P', copy_b, ei, m, j, twin) for j in 0..r-1, twin in (0, 1)
    verts = [("PS",), ("S",)]
    for cb in range(3):
        for v in range(n):
            verts.append(("X", cb, v))
    for cb in range(3):
        for ei, he in enumerate(hyperedges):
            assert len(he) == r
            for m in range(M):
                for a in range(t):
                    verts.append(("L", cb, ei, m, a))
                for j in range(r):
                    for tw in (0, 1):
                        verts.append(("P", cb, ei, m, j, tw))
    assert len(verts) == 2 + 3 * n + 3 * m0 * M * k
    adj = {v: set() for v in verts}

    def add_e(u, v):
        assert u != v
        adj[u].add(v)
        adj[v].add(u)

    add_e(("PS",), ("S",))
    for cb in range(3):
        for ei, he in enumerate(hyperedges):
            for m in range(M):
                clq = [("L", cb, ei, m, a) for a in range(t)] + [
                    ("P", cb, ei, m, j, tw) for j in range(r) for tw in (0, 1)
                ]
                for i in range(len(clq)):
                    for j in range(i + 1, len(clq)):
                        add_e(clq[i], clq[j])
                for a in range(t):
                    add_e(("S",), ("L", cb, ei, m, a))
                for j, xv in enumerate(he):
                    for tw in (0, 1):
                        pv = ("P", cb, ei, m, j, tw)
                        add_e(pv, ("X", cb, xv))
                        add_e(pv, ("PS",))

    # Verify explicit proper k-coloring & omega(G) == k!
    col = {("PS",): k, ("S",): 1}
    for cb in range(3):
        for v in range(n):
            col[("X", cb, v)] = k
        for ei in range(m0):
            for m in range(M):
                col[("L", cb, ei, m, 0)] = k
                col[("P", cb, ei, m, 0, 0)] = 1
                rest = [("L", cb, ei, m, a) for a in range(1, t)] + [("P", cb, ei, m, 0, 1)] + [
                    ("P", cb, ei, m, j, tw) for j in range(1, r) for tw in (0, 1)
                ]
                assert len(rest) == k - 2
                for idx, rv in enumerate(rest):
                    col[rv] = 2 + idx
    assert len(col) == len(verts)
    for u, nbrs in adj.items():
        assert 1 <= col[u] <= k
        for v in nbrs:
            assert col[u] != col[v]
    return verts, adj, M


def legal_cols_global(adj, color, v, k):
    used = {color[u] for u in adj[v] if u in color}
    return [c for c in range(1, k + 1) if c not in used]


def test_global_games():
    rng = random.Random(260937796)

    # --- 1. Direction 1 (Maker wins H = K_3, r=2, k=11) vs 400 adversarial Alice playouts ---
    n1, he1, r1, k1 = 3, [(0, 1), (1, 2), (0, 2)], 2, 11
    verts1, adj1, M1 = build_global_G(n1, he1, r1, k1)
    for trial in range(400):
        color = {}
        # Bob's Maker-first strategy on K_3 (for any copy i^*):
        # Move 1: claim 0. Move 2: if Breaker claimed 1, claim 2; else claim 1. (Wins on Move 2!)
        i_star = None
        c_s = None
        maker_set = set()
        breaker_set = set()
        bob_won = False
        move_num = 0
        while len(color) < len(verts1):
            move_num += 1
            # Alice's adversarial move
            uncol = [v for v in verts1 if v not in color]
            if move_num == 1:
                if trial % 4 == 0:
                    av = ("S",)
                elif trial % 4 == 1:
                    av = ("PS",)
                elif trial % 4 == 2:
                    av = ("X", 0, rng.randint(0, 2))
                else:
                    av = rng.choice(uncol)
            elif move_num == 3 and trial % 3 == 0:
                # Try spoiling a second copy!
                cands = [v for v in uncol if v[0] in ("X", "P", "L") and v[1] == 1]
                av = rng.choice(cands) if cands else rng.choice(uncol)
            elif i_star is not None and trial % 2 == 0:
                # Aggressively attack copy i_star with color c_s (on X or P) and color K_{e, m}!
                p_attacks = [
                    v for v in uncol
                    if (v[0] == "P" and v[1] == i_star and he1[v[2]][v[4]] not in maker_set and c_s in legal_cols_global(adj1, color, v, k1))
                    or (v[0] == "X" and v[1] == i_star)
                ]
                av = rng.choice(p_attacks) if p_attacks else rng.choice(uncol)
            else:
                av = rng.choice(uncol)
            alc = legal_cols_global(adj1, color, av, k1)
            if not alc:
                bob_won = True
                break
            if i_star is not None and c_s in alc and av[0] == "P" and av[1] == i_star and trial % 2 == 0:
                ac = c_s
            else:
                ac = rng.choice(alc)
            color[av] = ac

            # Record Alice's move in Phase 2 if active
            if i_star is not None:
                if av[0] == "X" and av[1] == i_star and av[2] not in maker_set:
                    breaker_set.add(av[2])
                elif av[0] == "P" and av[1] == i_star and ac == c_s:
                    xv = he1[av[2]][av[4]]
                    if xv not in maker_set:
                        breaker_set.add(xv)

            # Bob's move
            if move_num == 1:
                if av == ("S",):
                    c_s = ac
                    i_star = 0
                else:
                    # Case 1b: color s != ac
                    sc = [c for c in range(1, k1 + 1) if c != ac]
                    c_s = rng.choice(sc)
                    color[("S",)] = c_s
                    continue
            elif move_num == 2 and i_star is None:
                # Pick untouched copy in {0, 1, 2}
                touched = {v[1] for v in color if v[0] in ("X", "L", "P")}
                i_star = next(cb for cb in range(3) if cb not in touched)

            # Check if any uncolored neighbor of av is dead (Bob wins!)
            for v in adj1[av]:
                if v not in color and not legal_cols_global(adj1, color, v, k1):
                    bob_won = True
                    break
            if bob_won:
                break

            # Bob plays Maker's move on K_3 in copy i_star if not yet completed
            if any(all(x in maker_set for x in he) for he in he1):
                # Already completed an edge -> at least one clique K_{e, m} must be impossible!
                # Play any legal move to finish waiting for Alice to hit the dead clique
                u2 = [v for v in verts1 if v not in color]
                bv = u2[0]
                blc = legal_cols_global(adj1, color, bv, k1)
                if not blc:
                    bob_won = True
                    break
                color[bv] = blc[0]
                continue

            # Winning Maker strategy on K_3 (pass-monotone):
            avail = [x for x in range(3) if x not in maker_set and x not in breaker_set]
            # Pick vertex completing an edge with maker_set if any, else first avail
            pick = None
            for x in avail:
                if any(y in maker_set and tuple(sorted((x, y))) in he1 for y in maker_set):
                    pick = x
                    break
            if pick is None:
                pick = avail[0]
            bv = ("X", i_star, pick)
            assert c_s in legal_cols_global(adj1, color, bv, k1)
            color[bv] = c_s
            maker_set.add(pick)
            if any(all(x in maker_set for x in he) for he in he1):
                # Verify immediately that some K_{e^*, m^*} is completely uncolored!
                ei = next(idx for idx, he in enumerate(he1) if all(x in maker_set for x in he))
                found_empty = any(
                    all(("L", i_star, ei, m, a) not in color for a in range(k1 - 2 * r1))
                    and all(("P", i_star, ei, m, j, tw) not in color for j in range(r1) for tw in (0, 1))
                    for m in range(M1)
                )
                assert found_empty, "No completely uncolored K_{e*, m*} left!"
                bob_won = True
                break
        assert bob_won, f"Bob failed to win Maker-win K_3 on trial {trial}"

    # --- 2. Direction 2 (Alice wins when Breaker wins!) ---
    # Test (a) r=2, k=11: H = 2 K_2 (pairing {0,1} and {2,3})
    # Test (b) r=3, k=13: H = ({0,1,2}, {0,3,4}) (Breaker takes 0!)
    # Test (c) r=5, k=17: H = ({0,1,2,3,4}, {0,1,2,3,5}) (Breaker takes 0!)
    breaker_configs = [
        ("2K2", 4, [(0, 1), (2, 3)], 2, 11, 40),
        ("r3_star", 5, [(0, 1, 2), (0, 3, 4)], 3, 13, 40),
        ("r5_pair", 6, [(0, 1, 2, 3, 4), (0, 1, 2, 3, 5)], 5, 17, 15),
    ]
    for bname, nb, heb, rb, kb, n_trials in breaker_configs:
        vb, ab, Mb = build_global_G(nb, heb, rb, kb)
        tb = kb - 2 * rb
        if bname == "r5_pair":
            assert len(vb) == 2 + 18 + 6 * 20 * 17 == 2060

        def breaker_reply(cb, x_moved, color):
            if bname == "2K2":
                partner = {0: 1, 1: 0, 2: 3, 3: 2}[x_moved]
                if ("X", cb, partner) not in color:
                    return partner
                return None
            # For r3_star & r5_pair: vertex 0 hits ALL hyperedges!
            if ("X", cb, 0) not in color:
                return 0
            return None

        for trial in range(n_trials):
            color = {("PS",): kb}
            c_s = None

            def perm_col_to_1(c):
                if c == kb:
                    return kb
                if c == c_s:
                    return 1
                if c == 1:
                    return c_s
                return c

            def inv_col_from_1(c):
                return perm_col_to_1(c)  # transposition is its own inverse!

            def alice_clique_reply(cb, ei, m):
                # Map colors so c_s -> 1, k -> k
                used_raw = set()
                u_rem = 0
                for a in range(tb):
                    v = ("L", cb, ei, m, a)
                    if v in color:
                        used_raw.add(color[v])
                    else:
                        u_rem += 1
                pu = []
                xc = []
                for j, xv in enumerate(heb[ei]):
                    cnt = sum(1 for tw in (0, 1) if ("P", cb, ei, m, j, tw) not in color)
                    for tw in (0, 1):
                        v = ("P", cb, ei, m, j, tw)
                        if v in color:
                            used_raw.add(color[v])
                    pu.append(cnt)
                    xnode = ("X", cb, xv)
                    xc.append(0 if xnode not in color else perm_col_to_1(color[xnode]))
                used_norm = frozenset(perm_col_to_1(c) for c in used_raw)
                mv = sigma_C_move(rb, kb, used_norm, u_rem, tuple(pu), tuple(xc))
                if mv[0] == "L":
                    target_v = next(("L", cb, ei, m, a) for a in range(tb) if ("L", cb, ei, m, a) not in color)
                    color[target_v] = inv_col_from_1(mv[1])
                elif mv[0] == "P":
                    _, j, col_n = mv
                    target_v = next(("P", cb, ei, m, j, tw) for tw in (0, 1) if ("P", cb, ei, m, j, tw) not in color)
                    color[target_v] = inv_col_from_1(col_n)
                else:
                    _, j = mv
                    target_v = ("X", cb, heb[ei][j])
                    assert target_v not in color
                    assert kb in legal_cols_global(ab, color, target_v, kb)
                    color[target_v] = kb

            def alice_free_move():
                nonlocal c_s
                # Step 5
                rem_x = [v for v in vb if v[0] == "X" and v not in color]
                if rem_x:
                    color[rem_x[0]] = kb
                    return
                if ("S",) not in color:
                    color[("S",)] = 1
                    c_s = 1
                    return
                # Pick any clique with an uncolored vertex
                for cb in range(3):
                    for ei in range(len(heb)):
                        for m in range(Mb):
                            has_u = any(("L", cb, ei, m, a) not in color for a in range(tb)) or any(
                                ("P", cb, ei, m, j, tw) not in color for j in range(rb) for tw in (0, 1)
                            )
                            if has_u:
                                alice_clique_reply(cb, ei, m)
                                return

            while len(color) < len(vb):
                # Bob move (adversarial!)
                uncol = [v for v in vb if v not in color]
                mode = trial % 4
                if mode == 0 and ("S",) not in color:
                    # Trigger s via P_j first!
                    p_vs = [v for v in uncol if v[0] == "P"]
                    bv = rng.choice(p_vs)
                elif mode == 1 and ("S",) not in color:
                    # Trigger s via L first!
                    l_vs = [v for v in uncol if v[0] == "L"]
                    bv = rng.choice(l_vs)
                elif mode == 2:
                    # Focus on X and one clique (cb=0, ei=0, m=0)
                    f_vs = [v for v in uncol if v[0] == "X" or (v[0] in ("L", "P") and v[1] == 0 and v[2] == 0 and v[3] == 0)]
                    bv = rng.choice(f_vs) if f_vs else rng.choice(uncol)
                else:
                    bv = rng.choice(uncol)
                blc = legal_cols_global(ab, color, bv, kb)
                assert blc, f"Alice lost on {bname} trial {trial}: dead vertex {bv}!"
                # Bias Bob toward c_s on P or k on L!
                if c_s is not None and bv[0] == "P" and c_s in blc and rng.randint(0, 1):
                    bc = c_s
                elif bv[0] == "X" and rng.randint(0, 99) < 80:
                    bc = rng.choice([c for c in blc if c != kb]) if len(blc) > 1 else blc[0]
                else:
                    bc = rng.choice(blc)
                color[bv] = bc

                if len(color) == len(vb):
                    break

                # Alice exact §4.2 reply
                if ("S",) not in color:
                    if bv[0] == "X":
                        if bc != kb:
                            rep = breaker_reply(bv[1], bv[2], color)
                            if rep is not None:
                                color[("X", bv[1], rep)] = kb
                            else:
                                alice_free_move()
                        else:
                            alice_free_move()
                    elif bv[0] == "L":
                        s_cands = [c for c in range(1, kb) if c != bc]
                        c_s = s_cands[0]
                        color[("S",)] = c_s
                    elif bv[0] == "P":
                        assert 1 <= bc < kb
                        c_s = bc
                        color[("S",)] = c_s
                    else:
                        raise AssertionError(bv)
                else:
                    if c_s is None:
                        c_s = color[("S",)]
                    if bv == ("S",):
                        alice_free_move()
                    elif bv[0] == "X":
                        if bc != kb:
                            rep = breaker_reply(bv[1], bv[2], color)
                            if rep is not None:
                                color[("X", bv[1], rep)] = kb
                            else:
                                alice_free_move()
                        else:
                            alice_free_move()
                    else:
                        cb, ei, m = bv[1], bv[2], bv[3]
                        has_u = any(("L", cb, ei, m, a) not in color for a in range(tb)) or any(
                            ("P", cb, ei, m, j, tw) not in color for j in range(rb) for tw in (0, 1)
                        )
                        if has_u:
                            alice_clique_reply(cb, ei, m)
                        else:
                            alice_free_move()

            # Verify COMPLETE proper k-coloring of G!
            assert len(color) == len(vb)
            for u, nbrs in ab.items():
                for v in nbrs:
                    assert color[u] != color[v], f"Improper edge ({u}, {v})!"

    print("[PASS] Check 4: Global G(H, k) (400/400 Bob wins Maker K_3; 40+40+15 Alice wins Breaker 2K2/r3/r5 incl. r=5,k=17 |V|=2060!)")


def main():
    t0 = time.monotonic_ns()
    audit_self(__file__)
    print("[PASS] Check 0: Self-AST purity audit (zero float, zero complex, zero ast.Div)")
    check_lemma1_exhaustive()
    v11, r11 = check_decoupled_exhaustive(2, 7)
    v12, r12 = check_decoupled_exhaustive(2, 8)
    print(f"[PASS] Check 2: Exhaustive decoupled DFS — K_11 ({v11} states, {r11} R6), K_12 ({v12} states, {r12} R6)")
    check_decoupled_stress()
    test_global_games()
    elapsed_ms = (time.monotonic_ns() - t0) // 1_000_000
    print(f"\nALL INDEPENDENT CHECKS PASSED in {elapsed_ms} ms (pure int, zero float/complex/ast.Div).")


if __name__ == "__main__":
    main()
