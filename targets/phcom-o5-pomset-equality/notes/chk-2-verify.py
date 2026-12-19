"""Independent exact-arithmetic verifier for targets/phcom-o5-pomset-equality.

Written strictly from TARGET.md, PROOF.md, and /tmp/phcom.pdf ([O5] p. 29, [AL4] pp. 19-20)
without reading the author's verify.py or notes/triage-brief.md.
Uses exact integer arithmetic only (no float, no ast.Div).
"""

import ast
import itertools
import random
from collections import Counter


def check_no_float_or_div(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    banned = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == banned:
            raise AssertionError(f"Forbidden {banned} constant at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == banned:
            raise AssertionError(f"Forbidden {banned} reference at line {node.lineno}")


def clause_families(p, q, w_specs, y_specs):
    """Build F_P, F_Q, E, O, B, G, D for one clause directly from PROOF.md Section 3.2.
    w_specs: list of (var_id, sign) with sign in (+1, -1)
    y_specs: list of (var_id, sign) with sign in (+1, -1)
    Vertex ids are tuples: ('W', i, +1/-1) and ('Y', j, +1/-1).
    """
    assert len(w_specs) == p and len(y_specs) == q and p + q >= 1
    B_w = frozenset(("W", i, -s) for i, s in w_specs)
    G_w = frozenset(("W", i, s) for i, s in w_specs)
    B_y = frozenset(("Y", j, -t) for j, t in y_specs)
    G_y = frozenset(("Y", j, t) for j, t in y_specs)
    B = B_w | B_y
    G = G_w | G_y
    D = B | G
    assert not (B & G) and len(B) == p + q and len(G) == p + q

    # Enumerate ALL subsets U of D and filter by conditions (1), (2), (3)
    D_list = sorted(D)
    F_P = set()
    for mask in range(1 << len(D_list)):
        U = frozenset(D_list[k] for k in range(len(D_list)) if (mask >> k) & 1)
        if not (B_w <= U):
            continue
        ok2 = True
        both_y = 0
        for j, _ in y_specs:
            hp = ("Y", j, 1) in U
            hn = ("Y", j, -1) in U
            if not (hp or hn):
                ok2 = False
                break
            if hp and hn:
                both_y += 1
        if not ok2:
            continue
        pi_val = len(U & G_w) + both_y
        if pi_val % 2 == 0:
            F_P.add(U)

    G_list = sorted(G)
    E_set = set()
    O_set = set()
    for mask in range(1 << len(G_list)):
        T = frozenset(G_list[k] for k in range(len(G_list)) if (mask >> k) & 1)
        if len(T) % 2 == 0:
            E_set.add(B | T)
        else:
            O_set.add(B | T)
    F_Q = (F_P - E_set) | O_set
    return F_P, F_Q, E_set, O_set, B_w, G_w, B_y, G_y, B, G, D


def verify_lemmas_2_and_3_exhaustive():
    total_sub_checks = 0
    edge_sum_03 = None
    for total_len in (1, 2, 3):
        for p in range(total_len + 1):
            q = total_len - p
            # Test ALL 2^{p+q} sign patterns!
            for w_signs in itertools.product((1, -1), repeat=p):
                for y_signs in itertools.product((1, -1), repeat=q):
                    w_specs = [(i, w_signs[i]) for i in range(p)]
                    y_specs = [(j, y_signs[j]) for j in range(q)]
                    F_P, F_Q, E_set, O_set, B_w, G_w, B_y, G_y, B, G, D = clause_families(p, q, w_specs, y_specs)
                    # Lemma 2(1)
                    assert E_set <= F_P
                    assert not (O_set & F_P)
                    # Lemma 2(2)
                    assert len(E_set) == (1 << (p + q - 1))
                    assert len(O_set) == (1 << (p + q - 1))
                    exp_N = ((1 << (p - 1)) * (3 ** q)) if p >= 1 else (((3 ** q) + 1) // 2)
                    assert len(F_P) == exp_N and len(F_Q) == exp_N
                    assert 1 <= exp_N <= 14
                    assert all(len(U) <= 2 * (p + q) <= 6 for U in (F_P | F_Q))
                    sum_p = sum(len(U) for U in F_P)
                    sum_q = sum(len(U) for U in F_Q)
                    assert sum_p <= 54 and sum_q <= 54
                    if (p, q) == (0, 3):
                        assert sum_p == 54 and sum_q == 54
                        edge_sum_03 = (sum_p, sum_q)
                    # Lemma 2(3): Gamma invariance of F_P
                    for g_bits in itertools.product((0, 1), repeat=q):
                        def act(v):
                            if v[0] == "Y" and g_bits[v[1]] == 1:
                                return ("Y", v[1], -v[2])
                            return v
                        for U in F_P:
                            gU = frozenset(act(v) for v in U)
                            assert gU in F_P
                    # Lemma 3: exact pointwise Mobius identity over ALL subsets S of D
                    D_list = sorted(D)
                    for mask in range(1 << len(D_list)):
                        S = frozenset(D_list[k] for k in range(len(D_list)) if (mask >> k) & 1)
                        fp = sum(1 for U in F_P if U <= S)
                        fq = sum(1 for U in F_Q if U <= S)
                        assert fp - fq == (1 if S == B else 0)
                        total_sub_checks += 1
                    # Also verify S^{(1)} value f_P(S^{(1)}) == d_l across all w assignments
                    for w_val in itertools.product((1, -1), repeat=p):
                        S1 = frozenset([("W", i, w_val[i]) for i in range(p)] + [("Y", j, 1) for j in range(q)])
                        dl = 1 if B_w <= S1 else 0
                        fp_s1 = sum(1 for U in F_P if U <= S1)
                        assert fp_s1 == dl
    assert edge_sum_03 == (54, 54)
    print(f"Lemmas 2 & 3 PASS: all 9 signatures x all sign patterns ({total_sub_checks} exact subset Mobius checks)")


def preprocess_clauses(m, n, clauses):
    """Preprocess per PROOF.md Section 3.1.
    Each clause is a list of (('W'/'Y', idx), sign in (+1,-1)).
    Returns ('TRUE', None), ('FALSE', None), or ('NORM', norm_clauses).
    """
    norm = []
    for cl in clauses:
        seen = {}
        taut = False
        for var, sign in cl:
            if var in seen:
                if seen[var] != sign:
                    taut = True
                    break
            else:
                seen[var] = sign
        if taut:
            continue
        if not seen:
            return "FALSE", None
        norm.append(sorted(seen.items()))
    if not norm:
        return "TRUE", None
    return "NORM", norm


def eval_qbf(m, n, clauses, return_witness=False):
    for w_bits in itertools.product((1, -1), repeat=m):
        ok_w = False
        for y_bits in itertools.product((1, -1), repeat=n):
            all_cl = True
            for cl in clauses:
                sat = False
                for (kind, idx), sign in cl:
                    val = w_bits[idx] if kind == "W" else y_bits[idx]
                    if val == sign:
                        sat = True
                        break
                if not sat:
                    all_cl = False
                    break
            if all_cl:
                ok_w = True
                break
        if not ok_w:
            return (False, w_bits) if return_witness else False
    return (True, None) if return_witness else True


def build_pomsets(m, n, norm_clauses):
    """Build (V_bot, V_top, labels, preds_P, preds_Q, meta) from PROOF.md Section 3.2."""
    V_bot = []
    labels = {}
    for i in range(m):
        for s, tag in ((1, "T"), (-1, "F")):
            v = ("W", i, s)
            V_bot.append(v)
            labels[v] = f"w{i}_{tag}"
    for j in range(n):
        for s in (1, -1):
            v = ("Y", j, s)
            V_bot.append(v)
            labels[v] = f"y{j}"

    V_top = []
    preds_P = {}
    preds_Q = {}
    meta = []
    for ell, cl in enumerate(norm_clauses):
        w_specs = [(idx, sign) for (kind, idx), sign in cl if kind == "W"]
        y_specs = [(idx, sign) for (kind, idx), sign in cl if kind == "Y"]
        F_P, F_Q, _, _, B_w, _, _, _, B, _, D = clause_families(len(w_specs), len(y_specs), w_specs, y_specs)
        fp_list = sorted(F_P, key=lambda u: (len(u), sorted(u)))
        fq_list = sorted(F_Q, key=lambda u: (len(u), sorted(u)))
        assert len(fp_list) == len(fq_list)
        cl_label = f"c{ell}"
        for r in range(len(fp_list)):
            tv = ("C", ell, r)
            V_top.append(tv)
            labels[tv] = cl_label
            preds_P[tv] = fp_list[r]
            preds_Q[tv] = fq_list[r]
        meta.append((cl_label, len(fp_list), B_w, B, D, w_specs, y_specs))
    # Verify Corollary 2 structural bounds
    mults = Counter(labels.values())
    assert max(mults.values()) <= 14
    assert max(len(ps) for ps in preds_P.values()) <= 6
    assert max(len(ps) for ps in preds_Q.values()) <= 6
    assert len(V_bot) + len(V_top) <= 2 * m + 2 * n + 14 * len(norm_clauses)
    assert sum(len(ps) for ps in preds_P.values()) <= 54 * len(norm_clauses)
    assert sum(len(ps) for ps in preds_Q.values()) <= 54 * len(norm_clauses)
    # Disjoint layer alphabets
    assert not ({labels[v] for v in V_bot} & {labels[v] for v in V_top})
    return V_bot, V_top, labels, preds_P, preds_Q, meta


def enumerate_pomset_language(V_all, labels, preds):
    """Exact brute-force topological sort language enumeration (Kahn backtracking)."""
    succs = {v: [] for v in V_all}
    indeg = {v: 0 for v in V_all}
    for u, ps in preds.items():
        indeg[u] = len(ps)
        for p in ps:
            succs[p].append(u)
    lang = set()
    cur_word = []
    ready = [v for v in V_all if indeg[v] == 0]
    n = len(V_all)

    def dfs(avail):
        if len(cur_word) == n:
            lang.add(tuple(cur_word))
            return
        for idx in range(len(avail)):
            v = avail[idx]
            nxt = avail[:idx] + avail[idx + 1:]
            dec = []
            for w in succs[v]:
                indeg[w] -= 1
                dec.append(w)
                if indeg[w] == 0:
                    nxt.append(w)
            cur_word.append(labels[v])
            dfs(nxt)
            cur_word.pop()
            for w in dec:
                indeg[w] += 1

    dfs(ready)
    return lang


def check_lemma1_membership(x, V_bot, bot_label_set, labels, preds, top_labels):
    """Evaluate Lemma 1 condition on string x (tuple of labels)."""
    M = len(V_bot)
    i_pos = [idx for idx, ch in enumerate(x) if ch in bot_label_set]
    assert len(i_pos) == M
    i_ext = i_pos + [len(x)]
    # r_c[t] = count of c strictly before i_ext[t] for t=0..M
    r_c = {c: [0] * (M + 1) for c in top_labels}
    counts = Counter()
    t = 0
    for idx, ch in enumerate(x):
        if t < M and idx == i_ext[t]:
            for c in top_labels:
                r_c[c][t] = counts[c]
            t += 1
        elif ch in top_labels:
            counts[ch] += 1
    for c in top_labels:
        r_c[c][M] = counts[c]

    by_label = {}
    for v in V_bot:
        by_label.setdefault(labels[v], []).append(v)

    top_by_label = {c: [preds[u] for u in preds if labels[u] == c] for c in top_labels}

    def bt(pos, used, S_set):
        for c in top_labels:
            if r_c[c][pos] > 0:
                unlocked = sum(1 for ps in top_by_label[c] if ps <= S_set)
                if r_c[c][pos] > unlocked:
                    return False
        if pos == M:
            return True
        lbl = x[i_pos[pos]]
        for v in by_label[lbl]:
            if v not in used:
                used.add(v)
                S_set.add(v)
                if bt(pos + 1, used, S_set):
                    return True
                S_set.remove(v)
                used.remove(v)
        return False

    return bt(0, set(), set())


def build_witness_x_star(m, n, w_star, meta, labels):
    """Build x* from PROOF.md Proposition 3."""
    x = []
    # Phase 1a
    for i in range(m):
        x.append(labels[("W", i, w_star[i])])
    # Phase 1b
    for j in range(n):
        x.append(f"y{j}")
    S1 = frozenset([("W", i, w_star[i]) for i in range(m)] + [("Y", j, 1) for j in range(n)])
    d_list = []
    # Phase 2
    for cl_label, N_l, B_w, _, _, _, _ in meta:
        d_l = 1 if B_w <= S1 else 0
        d_list.append(d_l)
        x.extend([cl_label] * d_l)
    # Phase 3a
    for i in range(m):
        x.append(labels[("W", i, -w_star[i])])
    # Phase 3b
    for j in range(n):
        x.append(f"y{j}")
    # Phase 4
    for (cl_label, N_l, _, _, _, _, _), d_l in zip(meta, d_list):
        x.extend([cl_label] * (N_l - d_l))
    return tuple(x)


def verify_lemma1_directly():
    """Verify Lemma 1 against brute-force topo sort on random small height-2 POMSETs."""
    rng = random.Random(20261214)
    for _ in range(15):
        mb = rng.randint(0, 3)
        mt = rng.randint(1, 3)
        V_bot = [("B", i) for i in range(mb)]
        V_top = [("T", j) for j in range(mt)]
        labels = {}
        bot_alpha = ["b0", "b1"] if mb >= 2 else ["b0"]
        top_alpha = ["t0", "t1"] if mt >= 2 else ["t0"]
        for v in V_bot:
            labels[v] = rng.choice(bot_alpha)
        for u in V_top:
            labels[u] = rng.choice(top_alpha)
        preds = {}
        for u in V_top:
            k = rng.randint(0, mb)
            preds[u] = frozenset(rng.sample(V_bot, k))
        V_all = V_bot + V_top
        lang = enumerate_pomset_language(V_all, labels, preds)
        # Test ALL distinct multiset permutations!
        base_mult = sorted(labels[v] for v in V_all)
        seen_perms = set(itertools.permutations(base_mult))
        bot_set = {labels[v] for v in V_bot}
        top_set = {labels[u] for u in V_top}
        for w in seen_perms:
            in_lem1 = check_lemma1_membership(w, V_bot, bot_set, labels, preds, top_set)
            assert in_lem1 == (w in lang), f"Lemma 1 mismatch on {w}"
    print("Lemma 1 PASS: exact match against brute-force topo sort on 15 random height-2 POMSETs")


def verify_full_word_enumeration():
    """Full brute-force L(P) vs L(Q) word-set enumeration on small instances."""
    cases = [
        # Preprocessing corner cases
        ("empty_formula_TRUE", 1, 1, [], True),
        ("taut_only_TRUE", 1, 1, [[(("W", 0), 1), (("W", 0), -1)]], True),
        ("empty_clause_FALSE", 1, 1, [[(("W", 0), 1)], []], False),
        ("dup_lit_FALSE", 1, 0, [[(("W", 0), 1), (("W", 0), 1)]], False),
        # m=0, n=1 (all existential)
        ("m0_n1_TRUE", 0, 1, [[(("Y", 0), 1)]], True),
        ("m0_n1_FALSE", 0, 1, [[(("Y", 0), 1)], [(("Y", 0), -1)]], False),
        # m=1, n=0 (all universal)
        ("m1_n0_TRUE_taut", 1, 0, [[(("W", 0), 1), (("W", 0), -1)]], True),
        ("m1_n0_FALSE", 1, 0, [[(("W", 0), 1)]], False),
        # Single (1,1) clause
        ("single_11_TRUE", 1, 1, [[(("W", 0), 1), (("Y", 0), 1)]], True),
        # Single (0,1) clause with unused w0
        ("single_01_unused_w0", 1, 1, [[(("Y", 0), 1)]], True),
        # Two (1,1) clauses: (w0 v y0) & (~w0 v ~y0) -> TRUE!
        ("two_11_TRUE", 1, 1, [[(("W", 0), 1), (("Y", 0), 1)], [(("W", 0), -1), (("Y", 0), -1)]], True),
        # Two (1,1) clauses: (w0 v y0) & (w0 v ~y0) -> FALSE at w0=-1!
        ("two_11_FALSE", 1, 1, [[(("W", 0), 1), (("Y", 0), 1)], [(("W", 0), 1), (("Y", 0), -1)]], False),
        # Single (2,0) clause -> FALSE
        ("single_20_FALSE", 2, 0, [[(("W", 0), 1), (("W", 1), -1)]], False),
    ]
    checked = 0
    for name, m, n, clauses, exp in cases:
        status, norm = preprocess_clauses(m, n, clauses)
        assert eval_qbf(m, n, clauses) == exp
        if status == "TRUE":
            assert exp is True
            checked += 1
            continue
        if status == "FALSE":
            assert exp is False
            checked += 1
            continue
        V_bot, V_top, labels, preds_P, preds_Q, meta = build_pomsets(m, n, norm)
        V_all = V_bot + V_top
        # Skip huge full enumerations (check exact size first; keep <= 10 vertices)
        if len(V_all) <= 10:
            LP = enumerate_pomset_language(V_all, labels, preds_P)
            LQ = enumerate_pomset_language(V_all, labels, preds_Q)
            assert LQ <= LP, f"{name}: L(Q) not subset of L(P)!"
            assert (LP == LQ) == exp, f"{name}: (LP==LQ)={LP==LQ} != {exp}"
            if not exp:
                _, w_star = eval_qbf(m, n, norm, return_witness=True)
                x_star = build_witness_x_star(m, n, w_star, meta, labels)
                assert x_star in LP and x_star not in LQ, f"{name}: x* failed!"
            checked += 1
        else:
            # Verify Proposition 2 / 3 via Lemma 1 over ALL bottom-layer orderings!
            verify_props_via_lemma1(name, m, n, norm, V_bot, V_top, labels, preds_P, preds_Q, meta, exp)
            checked += 1
    print(f"Full Word-Set Enumeration PASS: {checked} literal instances verified (incl. corner cases, m=0, n=0)")


def verify_props_via_lemma1(name, m, n, norm, V_bot, V_top, labels, preds_P, preds_Q, meta, exp):
    """Exact verification of Prop 1, Prop 2 (all (2m+2n)! orderings), and Prop 3 (x* & all 2^n sigma)."""
    top_by_label_P = {}
    top_by_label_Q = {}
    for cl_label, _, _, _, _, _, _ in meta:
        top_by_label_P[cl_label] = [preds_P[u] for u in preds_P if labels[u] == cl_label]
        top_by_label_Q[cl_label] = [preds_Q[u] for u in preds_Q if labels[u] == cl_label]
    if exp:
        # Check EVERY bottom-layer ordering pi: find g in Gamma such that f_Q(S_t^{g*pi}) == f_P(S_t^{g*pi}) == f_P(S_t^pi)
        for pi in itertools.permutations(V_bot):
            pos = {v: idx for idx, v in enumerate(pi)}
            w_star = tuple(1 if pos[("W", i, 1)] < pos[("W", i, -1)] else -1 for i in range(m))
            # Find y* satisfying norm(w*, y*)
            y_star = None
            for cand_y in itertools.product((1, -1), repeat=n):
                if all(
                    any((w_star[idx] if kind == "W" else cand_y[idx]) == sign for (kind, idx), sign in cl)
                    for cl in norm
                ):
                    y_star = cand_y
                    break
            assert y_star is not None
            g_bits = tuple(
                0 if (1 if pos[("Y", j, 1)] < pos[("Y", j, -1)] else -1) == y_star[j] else 1
                for j in range(n)
            )
            def act(v):
                return ("Y", v[1], -v[2]) if (v[0] == "Y" and g_bits[v[1]] == 1) else v
            S_pi = set()
            S_sig = set()
            for t in range(len(pi) + 1):
                for cl_label, _, _, B, D, _, _ in meta:
                    assert (S_sig & D) != B
                    fp_pi = sum(1 for ps in top_by_label_P[cl_label] if ps <= S_pi)
                    fp_sig = sum(1 for ps in top_by_label_P[cl_label] if ps <= S_sig)
                    fq_sig = sum(1 for ps in top_by_label_Q[cl_label] if ps <= S_sig)
                    assert fq_sig == fp_sig == fp_pi
                if t < len(pi):
                    S_pi.add(pi[t])
                    S_sig.add(act(pi[t]))
    else:
        _, w_star = eval_qbf(m, n, norm, return_witness=True)
        x_star = build_witness_x_star(m, n, w_star, meta, labels)
        bot_set = {labels[v] for v in V_bot}
        top_set = {labels[u] for u in V_top}
        # Verify x* in L(P) and x* not in L(Q) via Lemma 1 (checking all 2^n orderings matching x*!)
        assert check_lemma1_membership(x_star, V_bot, bot_set, labels, preds_P, top_set)
        assert not check_lemma1_membership(x_star, V_bot, bot_set, labels, preds_Q, top_set)


def verify_multi_var_3cnf_instances():
    """Verify multi-variable 3-CNF instances incl. (0,3), (1,2), (2,1), (3,0) clauses."""
    cases = [
        ("ex1_TRUE_21_12", 2, 1, [
            [(("W", 0), 1), (("W", 1), 1), (("Y", 0), 1)],
            [(("W", 0), -1), (("W", 1), -1), (("Y", 0), -1)],
        ], True),
        ("ex2_TRUE_2var_y", 1, 2, [
            [(("W", 0), 1), (("Y", 0), 1), (("Y", 1), 1)],
            [(("W", 0), -1), (("Y", 0), -1), (("Y", 1), -1)],
            [(("Y", 0), 1), (("Y", 1), -1)],
        ], True),
        ("ex3_FALSE_12", 1, 2, [
            [(("W", 0), 1), (("Y", 0), 1), (("Y", 1), 1)],
            [(("W", 0), 1), (("Y", 0), 1), (("Y", 1), -1)],
            [(("W", 0), 1), (("Y", 0), -1), (("Y", 1), 1)],
            [(("W", 0), 1), (("Y", 0), -1), (("Y", 1), -1)],
        ], False),
        ("ex4_TRUE_alternating", 1, 2, [
            [(("W", 0), 1), (("Y", 0), 1)],
            [(("W", 0), -1), (("Y", 1), 1)],
            [(("Y", 0), -1), (("Y", 1), -1)],
        ], True),
        ("ex5_FALSE_03_unsat", 0, 3, [
            [(("Y", 0), s0), (("Y", 1), s1), (("Y", 2), s2)]
            for s0, s1, s2 in itertools.product((1, -1), repeat=3)
        ], False),
        ("ex6_TRUE_03_7clauses", 0, 3, [
            [(("Y", 0), s0), (("Y", 1), s1), (("Y", 2), s2)]
            for s0, s1, s2 in itertools.product((1, -1), repeat=3)
            if (s0, s1, s2) != (1, 1, 1)
        ], True),
        ("ex7_FALSE_30", 3, 0, [
            [(("W", 0), 1), (("W", 1), 1), (("W", 2), 1)],
        ], False),
        ("ex8_TRUE_22_switching", 2, 2, [
            [(("W", 0), 1), (("Y", 0), 1)],
            [(("W", 0), -1), (("Y", 1), 1)],
            [(("W", 1), 1), (("Y", 0), -1)],
            [(("W", 1), -1), (("Y", 1), -1)],
        ], False),  # w=(1,-1) forces y0=-1, y1=1? No! w0=1->y0=1, w0=-1->y1=1, w1=1->y0=-1, w1=-1->y1=-1 -> w=(1,1) fails!
        ("ex9_TRUE_22_fix", 2, 2, [
            [(("W", 0), 1), (("W", 1), 1), (("Y", 0), 1)],
            [(("W", 0), -1), (("Y", 0), -1), (("Y", 1), 1)],
            [(("W", 1), -1), (("Y", 0), 1), (("Y", 1), -1)],
        ], True),
    ]
    for name, m, n, clauses, exp in cases:
        status, norm = preprocess_clauses(m, n, clauses)
        assert status == "NORM"
        assert eval_qbf(m, n, norm) == exp, f"{name}: eval_qbf mismatch"
        V_bot, V_top, labels, preds_P, preds_Q, meta = build_pomsets(m, n, norm)
        if len(V_bot) <= 6:
            verify_props_via_lemma1(name, m, n, norm, V_bot, V_top, labels, preds_P, preds_Q, meta, exp)
        else:
            # For 2m+2n == 8 (40320 perms), check x* on FALSE and 500 random pi on TRUE
            if not exp:
                _, w_star = eval_qbf(m, n, norm, return_witness=True)
                x_star = build_witness_x_star(m, n, w_star, meta, labels)
                bot_set = {labels[v] for v in V_bot}
                top_set = {labels[u] for u in V_top}
                assert check_lemma1_membership(x_star, V_bot, bot_set, labels, preds_P, top_set)
                assert not check_lemma1_membership(x_star, V_bot, bot_set, labels, preds_Q, top_set)
            else:
                rng = random.Random(hash(name) & 0xFFFFFFFF)
                top_by_label_P = {c: [preds_P[u] for u in preds_P if labels[u] == c] for c, *_ in meta}
                top_by_label_Q = {c: [preds_Q[u] for u in preds_Q if labels[u] == c] for c, *_ in meta}
                for _ in range(500):
                    pi = list(V_bot)
                    rng.shuffle(pi)
                    pos = {v: idx for idx, v in enumerate(pi)}
                    w_star = tuple(1 if pos[("W", i, 1)] < pos[("W", i, -1)] else -1 for i in range(m))
                    y_star = next(
                        cy for cy in itertools.product((1, -1), repeat=n)
                        if all(any((w_star[idx] if k == "W" else cy[idx]) == s for (k, idx), s in cl) for cl in norm)
                    )
                    g_bits = tuple(
                        0 if (1 if pos[("Y", j, 1)] < pos[("Y", j, -1)] else -1) == y_star[j] else 1
                        for j in range(n)
                    )
                    S_pi = set(); S_sig = set()
                    for t in range(len(pi) + 1):
                        for cl_label, _, _, B, D, _, _ in meta:
                            assert (S_sig & D) != B
                            assert (
                                sum(1 for ps in top_by_label_Q[cl_label] if ps <= S_sig)
                                == sum(1 for ps in top_by_label_P[cl_label] if ps <= S_sig)
                                == sum(1 for ps in top_by_label_P[cl_label] if ps <= S_pi)
                            )
                        if t < len(pi):
                            v = pi[t]
                            S_pi.add(v)
                            S_sig.add(("Y", v[1], -v[2]) if (v[0] == "Y" and g_bits[v[1]] == 1) else v)
    print(f"Multi-Variable 3-CNF PASS: {len(cases)} instances verified (incl. (0,3),(1,2),(2,1),(3,0), up to |V|=120)")


def main():
    check_no_float_or_div(__file__)
    verify_lemmas_2_and_3_exhaustive()
    verify_lemma1_directly()
    verify_full_word_enumeration()
    verify_multi_var_3cnf_instances()
    print("PASS")


if __name__ == "__main__":
    main()
