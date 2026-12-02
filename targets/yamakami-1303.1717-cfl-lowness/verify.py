#!/usr/bin/env python3
"""
Exact verification suite for targets/yamakami-1303.1717-cfl-lowness:
  - Suite 0: AST zero-float / zero-ast.Div / zero-random hygiene + primary source check.
  - Suite 1: Explicit m-reduction NPDA simulation (Lemma 2) on multiple non-regular A
             and exhaustive BFS verification of well-behavedness, linear time,
             non-empty ACC_M(x), and f(x) cap A != empty <=> x in L_A.
  - Suite 2: Exact constructive compiler (Lemma 3, Steps 1-4): CNF -> V_0/V_1 partition,
             singleton V_0 collapse, zero-drift cycle check, bounded-lag NFA -> DFA,
             verified exhaustively against L_G = {u # u^R : u in A} on tricky CFGs.
  - Suite 3: Same-alphabet m-reduction NPDA (Corollary 4) exhaustive verification.
"""

import ast
import collections
import itertools
import os
import sys

# ---------------------------------------------------------------------------
# Suite 0: AST & Primary Source Grounding Check
# ---------------------------------------------------------------------------

def suite0_ast_and_source():
    src_path = os.path.abspath(__file__)
    with open(src_path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=src_path)

    bad_floats = []
    bad_divs = []
    bad_imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            bad_floats.append((node.lineno, node.value))
        elif isinstance(node, ast.Div):
            bad_divs.append(node.lineno)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "random":
                    bad_imports.append((node.lineno, alias.name))
        elif isinstance(node, ast.ImportFrom) and node.module == "random":
            bad_imports.append((node.lineno, node.module))

    assert not bad_floats, f"Forbidden float constants: {bad_floats}"
    assert not bad_divs, f"Forbidden ast.Div operators: {bad_divs}"
    assert not bad_imports, f"Forbidden random imports: {bad_imports}"

    tex_path = os.path.join(
        os.path.dirname(os.path.dirname(os.path.dirname(src_path))),
        "tools/.arxiv_cache/eprint/1303.1717/WEB-posting-CFL-hierarchy-II-2015.tex",
    )
    if os.path.exists(tex_path):
        with open(tex_path, "r", encoding="utf-8") as fh:
            tex = fh.read()
        assert "\\begin{lemma}\\label{lowness-result}" in tex
        assert "expected to be proper" in tex
        assert "Prove or disprove that the inclusions in Lemma \\ref{lowness-result} are proper" in tex
        source_note = "primary TeX checked"
    else:
        source_note = "primary TeX cache absent (skipped file read)"

    print(f"Suite 0 PASS: AST clean (0 floats, 0 divs, 0 random); {source_note}")


# ---------------------------------------------------------------------------
# Suite 1: Exact m-Reduction NPDA Simulator (Lemma 2)
# ---------------------------------------------------------------------------

CENT = "<"
DOLLAR = ">"
LAM = ""


def build_mirror_npda(theta, z0):
    """Build exact 9-tuple NPDA M_A from Lemma 2 with dummy output z0."""
    sigma = tuple(theta) + ("#",)
    r = len(z0)
    q_acc = "q_acc"
    q_rej = "q_rej"
    q_halt = {q_acc, q_rej}
    dummy_states = tuple(f"d_{i}" for i in range(r + 1))
    states = ("q_0", "q_L", "q_R") + dummy_states + (q_acc, q_rej)
    gamma = tuple(theta) + ("Z0",)

    delta = collections.defaultdict(list)
    # Initial fork on cent
    delta[("q_0", CENT, "Z0")].append(("d_0", "Z0", LAM))
    delta[("q_0", CENT, "Z0")].append(("q_L", "Z0", LAM))

    # Branch 1: dummy output z0 via r lambda moves, then scan input
    for i in range(r):
        delta[(f"d_{i}", LAM, "Z0")].append((f"d_{i+1}", "Z0", z0[i]))
    for ch in sigma:
        delta[(f"d_{r}", ch, "Z0")].append((f"d_{r}", "Z0", LAM))
    delta[(f"d_{r}", DOLLAR, "Z0")].append((q_acc, "Z0", LAM))

    # Branch 2: push u while copying to query tape, read '#', pop matching u^R
    for ch in theta:
        for top in gamma:
            delta[("q_L", ch, top)].append(("q_L", ch + top if top != "Z0" else ch + "Z0", ch))
    for top in gamma:
        delta[("q_L", "#", top)].append(("q_R", top, LAM))
        delta[("q_L", DOLLAR, top)].append((q_rej, top, LAM))

    for ch in theta:
        delta[("q_R", ch, ch)].append(("q_R", LAM, LAM))
        for top in gamma:
            if top != ch:
                delta[("q_R", ch, top)].append((q_rej, top, LAM))
    for top in gamma:
        delta[("q_R", "#", top)].append((q_rej, top, LAM))
    delta[("q_R", DOLLAR, "Z0")].append((q_acc, "Z0", LAM))
    for ch in theta:
        delta[("q_R", DOLLAR, ch)].append((q_rej, ch, LAM))

    return {
        "Q": states,
        "Sigma": sigma,
        "Theta": tuple(theta),
        "Gamma": gamma,
        "delta": delta,
        "q0": "q_0",
        "Z0": "Z0",
        "Q_acc": {q_acc},
        "Q_rej": {q_rej},
        "Q_halt": q_halt,
        "r": r,
    }


def check_npda_well_behaved(m):
    """Verify well-behavedness at cent/dollar and endmarker convention (L525, L548)."""
    q_set = set(m["Q"])
    for (q, sym, top), outs in m["delta"].items():
        assert q in q_set, f"Unknown state {q}"
        assert q not in m["Q_halt"]
        for (nq, _rep, _out_sym) in outs:
            assert nq in q_set, f"Unknown target state {nq}"
        if sym == CENT:
            for (nq, _push, out_sym) in outs:
                assert out_sym == LAM, f"Writes on cent: {(q, sym, top)} -> {(nq, out_sym)}"
        if sym == DOLLAR:
            for (nq, rep, out_sym) in outs:
                assert nq in m["Q_halt"], f"Does not halt on dollar: {(q, sym, top)} -> {nq}"
                assert rep == top, f"Modifies stack on dollar: {(q, sym, top)} -> {rep}"
                assert out_sym == LAM, f"Writes on dollar: {(q, sym, top)} -> {out_sym}"


def run_npda_bfs(m, x, max_steps):
    """
    Explore ALL computation paths of one-way oracle NPDA M on input x.
    Here stack top for multi-char symbols like 'Z0' is stored as a tuple of symbols.
    """
    tape = CENT + x + DOLLAR
    # config = (state, head_idx, stack_tuple, query_str, steps)
    start = (m["q0"], 0, (m["Z0"],), "", 0)
    queue = collections.deque([start])
    visited = {start}
    acc_outputs = set()
    rej_count = 0
    max_seen_steps = 0

    while queue:
        q, idx, stack, qry, steps = queue.popleft()
        assert steps <= max_steps, f"Exceeded linear bound {max_steps} on x={x!r}"
        if steps > max_seen_steps:
            max_seen_steps = steps

        if q in m["Q_acc"]:
            acc_outputs.add(qry)
            continue
        if q in m["Q_rej"]:
            rej_count += 1
            continue

        assert stack, f"Empty stack before halt on x={x!r}"
        top = stack[0]
        rest_stack = stack[1:]

        # Try reading tape[idx] if idx < len(tape)
        moves = []
        if idx < len(tape):
            ch = tape[idx]
            for nq, rep, out_sym in m["delta"].get((q, ch, top), ()):
                if rep == LAM:
                    new_stack = rest_stack
                elif rep == "Z0":
                    new_stack = ("Z0",) + rest_stack
                elif rep.endswith("Z0") and len(rep) > 2:
                    new_stack = (rep[:-2], "Z0") + rest_stack
                else:
                    # rep is 1 or 2 single-char symbols (in same-alphabet or mirror)
                    new_stack = tuple(rep) + rest_stack
                moves.append((nq, idx + 1, new_stack, qry + out_sym, steps + 1))

        # Try lambda moves
        for nq, rep, out_sym in m["delta"].get((q, LAM, top), ()):
            if rep == LAM:
                new_stack = rest_stack
            elif rep == "Z0":
                new_stack = ("Z0",) + rest_stack
            elif rep.endswith("Z0") and len(rep) > 2:
                new_stack = (rep[:-2], "Z0") + rest_stack
            else:
                new_stack = tuple(rep) + rest_stack
            moves.append((nq, idx, new_stack, qry + out_sym, steps + 1))

        assert moves, f"Non-halting dead end at {(q, idx, stack)} on x={x!r}"
        for nxt in moves:
            if nxt not in visited:
                visited.add(nxt)
                queue.append(nxt)

    return acc_outputs, rej_count, max_seen_steps


def suite1_mirror_reduction():
    test_oracles = [
        ("A1 = {0^n 1^n : n >= 1}", ("0", "1"), "", lambda w: len(w) >= 2 and len(w) % 2 == 0 and w == "0" * (len(w) // 2) + "1" * (len(w) // 2)),
        ("A2 = {0,1}^* \\ {0^n 1^n : n >= 1}", ("0", "1"), "01", lambda w: not (len(w) >= 2 and len(w) % 2 == 0 and w == "0" * (len(w) // 2) + "1" * (len(w) // 2))),
        ("A3 = {w in {0,1}^* : w != w^R}", ("0", "1"), "", lambda w: w != w[::-1]),
        ("A4 = {w in {a,b}^* : |w|_a = |w|_b > 0}", ("a", "b"), "a", lambda w: len(w) > 0 and w.count("a") == w.count("b")),
    ]

    total_strings = 0
    for name, theta, z0, in_A in test_oracles:
        assert not in_A(z0), f"z0={z0!r} unexpectedly in {name}"
        m = build_mirror_npda(theta, z0)
        check_npda_well_behaved(m)
        sigma = m["Sigma"]
        # Exhaustively test all strings in Sigma^* up to length 7 (3280 strings per oracle)
        for length in range(8):
            for tup in itertools.product(sigma, repeat=length):
                x = "".join(tup)
                acc_outs, _rej, max_st = run_npda_bfs(m, x, len(x) + len(z0) + 3)
                assert len(acc_outs) >= 1, f"ACC_M empty on {x!r}"
                assert max_st <= len(x) + len(z0) + 2

                # Check exact reduction equivalence
                lhs = any(in_A(y) for y in acc_outs)
                rhs = False
                if x.count("#") == 1:
                    u, v = x.split("#")
                    if v == u[::-1] and in_A(u):
                        rhs = True
                assert lhs == rhs, f"Mismatch for {name} on {x!r}: lhs={lhs}, rhs={rhs}, f(x)={acc_outs}"
                total_strings += 1

    print(f"Suite 1 PASS: {len(test_oracles)} mirror NPDA constructions verified exhaustively on {total_strings} strings (<= len 7)")


# ---------------------------------------------------------------------------
# Suite 2: Exact CNF -> V0/V1 -> Zero-Drift -> Bounded-Lag NFA Compiler (Lemma 3)
# ---------------------------------------------------------------------------

def prune_cnf_grammar(cnf_rules, start, terminals):
    """Keep only generating & reachable nonterminals in a CNF grammar."""
    # Step A: generating nonterminals
    gen = set()
    changed = True
    while changed:
        changed = False
        for lhs, rhs in cnf_rules:
            if lhs in gen:
                continue
            if len(rhs) == 1 and rhs[0] in terminals:
                gen.add(lhs)
                changed = True
            elif len(rhs) == 2 and rhs[0] in gen and rhs[1] in gen:
                gen.add(lhs)
                changed = True
    assert start in gen, "Start symbol is not generating"
    rules_g = [(l, r) for (l, r) in cnf_rules if l in gen and all((s in terminals or s in gen) for s in r)]

    # Step B: reachable nonterminals from start
    reach = {start}
    changed = True
    while changed:
        changed = False
        for lhs, rhs in rules_g:
            if lhs in reach:
                for s in rhs:
                    if s in gen and s not in reach:
                        reach.add(s)
                        changed = True
    rules_u = [(l, r) for (l, r) in rules_g if l in reach and all((s in terminals or s in reach) for s in r)]
    nonterms = sorted(reach)
    return nonterms, rules_u


def compile_mirror_cfg_to_nfa(cnf_rules, start, theta):
    """
    Exact constructive implementation of Lemma 3 (Steps 1-4):
      1. Prune to useful CNF nonterminals.
      2. Partition V = V_0 sqcup V_1 by exact '#'-count.
      3. Extract unique singleton string s_X for each X in V_0 and verify uniqueness.
      4. Build G_lin on V_1, verify all simple cycles have zero drift, compute D.
      5. Construct the bounded-lag NFA N over theta recognizing A.
    """
    terminals = set(theta) | {"#"}
    nonterms, rules = prune_cnf_grammar(cnf_rules, start, terminals)

    # Step 1: exact '#'-count sets per nonterminal
    hash_counts = {X: set() for X in nonterms}
    changed = True
    while changed:
        changed = False
        for lhs, rhs in rules:
            if len(rhs) == 1:
                c = 1 if rhs[0] == "#" else 0
                if c not in hash_counts[lhs]:
                    hash_counts[lhs].add(c)
                    changed = True
            else:
                y, z = rhs
                for cy in hash_counts[y]:
                    for cz in hash_counts[z]:
                        c = cy + cz
                        assert c <= 1, f"Nonterminal {lhs} derives >=2 '#' symbols!"
                        if c not in hash_counts[lhs]:
                            hash_counts[lhs].add(c)
                            changed = True

    v0 = set()
    v1 = set()
    for X in nonterms:
        assert len(hash_counts[X]) == 1, f"Nonterminal {X} has variable '#' count {hash_counts[X]}"
        c = next(iter(hash_counts[X]))
        if c == 0:
            v0.add(X)
        else:
            v1.add(X)
    assert start in v1

    # Step 2: compute L_G(X) for every X in V_0 and assert each is a singleton {s_X}
    # Since V_0 rules only point into V_0 and every X in V_0 derives a single string,
    # any cycle inside V_0 would either produce infinite strings or none; assert DAG + singleton!
    v0_langs = {X: set() for X in v0}
    changed = True
    while changed:
        changed = False
        for lhs, rhs in rules:
            if lhs not in v0:
                continue
            if len(rhs) == 1:
                s = rhs[0]
                if s not in v0_langs[lhs]:
                    v0_langs[lhs].add(s)
                    assert len(v0_langs[lhs]) == 1, f"V_0 nonterminal {lhs} derives >1 strings: {v0_langs[lhs]}"
                    changed = True
            else:
                y, z = rhs
                for sy in v0_langs[y]:
                    for sz in v0_langs[z]:
                        s = sy + sz
                        if s not in v0_langs[lhs]:
                            v0_langs[lhs].add(s)
                            assert len(v0_langs[lhs]) == 1, f"V_0 nonterminal {lhs} derives >1 strings: {v0_langs[lhs]}"
                            changed = True

    s_map = {}
    for X in v0:
        assert len(v0_langs[X]) == 1
        s_map[X] = next(iter(v0_langs[X]))
    M = max((len(s) for s in s_map.values()), default=0)

    # Step 3: construct G_lin rules: (X, ell, Y_or_None, r)
    lin_rules = []
    for lhs, rhs in rules:
        if lhs not in v1:
            continue
        if len(rhs) == 1:
            assert rhs[0] == "#"
            lin_rules.append((lhs, "", None, ""))
        else:
            y, z = rhs
            if y in v0 and z in v1:
                lin_rules.append((lhs, s_map[y], z, ""))
            elif y in v1 and z in v0:
                lin_rules.append((lhs, "", y, s_map[z]))
            else:
                raise AssertionError(f"Invalid V_1 rule {lhs} -> {rhs}")

    # Step 3b: check every directed cycle in G_lin has zero drift using Bellman-Ford / potential check!
    # A finite digraph has all cycles weight 0 iff there exists a vertex potential phi: V_1 -> Z
    # with phi(Y) - phi(X) == |ell| - |r| for every edge X -> ell Y r!
    phi = {X: None for X in v1}
    phi[start] = 0
    q_bfs = collections.deque([start])
    while q_bfs:
        X = q_bfs.popleft()
        for lhs, ell, Y, r in lin_rules:
            if lhs != X or Y is None:
                continue
            w = len(ell) - len(r)
            if phi[Y] is None:
                phi[Y] = phi[X] + w
                q_bfs.append(Y)
            else:
                assert phi[Y] == phi[X] + w, f"Non-zero drift cycle detected at {X}->{Y}!"

    D = (len(v1) - 1) * M
    # Step 4: build bounded-lag NFA N (edges carry label str t of length 0..M)
    q_acc = ("ACC",)
    q_start = (start, "L", "")
    nfa_adj = collections.defaultdict(list)

    # Build reachable NFA states by BFS
    seen = {q_start}
    work = collections.deque([q_start])
    while work:
        state = work.popleft()
        if state == q_acc:
            continue
        X, side, w = state
        for lhs, ell, Y, r in lin_rules:
            if lhs != X:
                continue
            if Y is None:
                # Rule X -> #
                if side == "L" and w == "":
                    nfa_adj[state].append(("", q_acc))
                    if q_acc not in seen:
                        seen.add(q_acc)
                        work.append(q_acc)
                continue

            if side == "L":
                if r == "":
                    w2 = w + ell
                    if len(w2) <= D:
                        nxt = (Y, "L", w2)
                        nfa_adj[state].append((ell, nxt))
                        if nxt not in seen:
                            seen.add(nxt)
                            work.append(nxt)
                else:
                    t = r[::-1]
                    if len(t) <= len(w):
                        if w.startswith(t):
                            w2 = w[len(t):]
                            nxt = (Y, "L", w2)
                            nfa_adj[state].append(("", nxt))
                            if nxt not in seen:
                                seen.add(nxt)
                                work.append(nxt)
                    else:
                        if t.startswith(w):
                            rest = t[len(w):]
                            if len(rest) <= D:
                                nxt = (Y, "R", rest)
                                nfa_adj[state].append((rest, nxt))
                                if nxt not in seen:
                                    seen.add(nxt)
                                    work.append(nxt)
            else:  # side == "R", len(w) >= 1
                if ell == "":
                    t = r[::-1]
                    w2 = w + t
                    if len(w2) <= D:
                        nxt = (Y, "R", w2)
                        nfa_adj[state].append((t, nxt))
                        if nxt not in seen:
                            seen.add(nxt)
                            work.append(nxt)
                else:
                    if len(ell) <= len(w):
                        if w.startswith(ell):
                            w2 = w[len(ell):]
                            side2 = "L" if w2 == "" else "R"
                            nxt = (Y, side2, w2)
                            nfa_adj[state].append(("", nxt))
                            if nxt not in seen:
                                seen.add(nxt)
                                work.append(nxt)
                    else:
                        if ell.startswith(w):
                            rest = ell[len(w):]
                            if len(rest) <= D:
                                nxt = (Y, "L", rest)
                                nfa_adj[state].append((rest, nxt))
                                if nxt not in seen:
                                    seen.add(nxt)
                                    work.append(nxt)

    # Subdivide multi-char edges into single-char / epsilon edges for standard NFA
    std_adj = collections.defaultdict(list)
    sub_id = 0
    for u_st, edges in nfa_adj.items():
        for lbl, v_st in edges:
            if len(lbl) <= 1:
                std_adj[u_st].append((lbl, v_st))
            else:
                cur = u_st
                for ch in lbl[:-1]:
                    nxt = ("SUB", sub_id)
                    sub_id += 1
                    std_adj[cur].append((ch, nxt))
                    cur = nxt
                std_adj[cur].append((lbl[-1], v_st))

    return {
        "V0": v0,
        "V1": v1,
        "M": M,
        "D": D,
        "start": q_start,
        "accept": q_acc,
        "adj": std_adj,
        "theta": tuple(theta),
    }


def nfa_accepts(nfa, word):
    """Simulate NFA with epsilon-closure on word."""
    def eps_close(state_set):
        stack = list(state_set)
        closed = set(state_set)
        while stack:
            s = stack.pop()
            for lbl, nxt in nfa["adj"].get(s, ()):
                if lbl == "" and nxt not in closed:
                    closed.add(nxt)
                    stack.append(nxt)
        return closed

    cur = eps_close({nfa["start"]})
    for ch in word:
        nxt_set = set()
        for s in cur:
            for lbl, nxt in nfa["adj"].get(s, ()):
                if lbl == ch:
                    nxt_set.add(nxt)
        cur = eps_close(nxt_set)
        if not cur:
            return False
    return nfa["accept"] in cur


def cyk_mirror_strings(cnf_rules, start, theta, max_u_len):
    """Enumerate all strings u # u^R generated by CNF grammar G for |u| <= max_u_len."""
    # Since every string has |u # u^R| = 2|u| + 1, bound length = 2 * max_u_len + 1
    max_tot = 2 * max_u_len + 1
    term_map = collections.defaultdict(list)
    bin_map = collections.defaultdict(list)
    for lhs, rhs in cnf_rules:
        if len(rhs) == 1:
            term_map[rhs[0]].append(lhs)
        else:
            bin_map[rhs].append(lhs)

    accepted_u = set()
    # Check every candidate u # u^R directly by CYK (much faster than generating all Sigma^*)
    for ulen in range(max_u_len + 1):
        for tup in itertools.product(theta, repeat=ulen):
            u = "".join(tup)
            s = u + "#" + u[::-1]
            n = len(s)
            dp = [[set() for _ in range(n + 1)] for _ in range(n)]
            for i, ch in enumerate(s):
                dp[i][1].update(term_map.get(ch, ()))
            for ln in range(2, n + 1):
                for i in range(n - ln + 1):
                    cell = dp[i][ln]
                    for split in range(1, ln):
                        left = dp[i][split]
                        if not left:
                            continue
                        right = dp[i + split][ln - split]
                        if not right:
                            continue
                        for y in left:
                            for z in right:
                                cell.update(bin_map.get((y, z), ()))
            if start in dp[0][n]:
                accepted_u.add(u)
    return accepted_u


def suite2_cnf_compiler():
    # Grammar 1: Asymmetric lag + L->R->L swap, recognizing A = (ab + ba)^+
    # Left generates 2 symbols ahead, then right catches up by 2, then right jumps ahead by 2!
    g1_rules = [
        ("S", ("AB", "S_r_ba")),   # left gets ab, must match ba on right later
        ("S", ("BA", "S_r_ab")),   # left gets ba, must match ab on right later
        ("S_r_ba", ("S_mid", "BA")),
        ("S_r_ab", ("S_mid", "AB")),
        # From S_mid (offset 0), either end (#), repeat via S, OR go right-first with 2-step lag!
        ("S_mid", ("#",)),
        ("S_mid", ("AB", "S_r_ba")),
        ("S_mid", ("BA", "S_r_ab")),
        ("S_mid", ("R_ab_first", "BA")),  # right gets ba (so u-side gets ab), lag switches to R by 2!
        ("R_ab_first", ("AB", "S_mid")),  # left catches up with ab -> back to L with offset 0!
        # Terminal pairs in V_0
        ("AB", ("Ta", "Tb")),
        ("BA", ("Tb", "Ta")),
        ("Ta", ("a",)),
        ("Tb", ("b",)),
        # Also include dead/useless nonterminal to test pruning
        ("DEAD1", ("DEAD2", "Ta")),
        ("DEAD2", ("Ta", "Ta")),
    ]

    # Grammar 2: A = {w in {0,1}^* : #_0(w) mod 3 == 0}, with asymmetric 3-symbol V_0 lag on left/right!
    # Build via CNF directly from a 3-state DFA, then add multi-symbol V_0 lag on state q0!
    g2_rules = [
        ("Q0", ("#",)),
        ("Q0", ("Z0", "Q1_0")),
        ("Q0", ("Z1", "Q0_1")),
        # Wait 1 step on left for matching right:
        ("Q1_0", ("Q1", "Z0")),
        ("Q0_1", ("Q0", "Z1")),
        # From Q1:
        ("Q1", ("Z0", "Q2_0")),
        ("Q1", ("Z1", "Q1_1")),
        ("Q2_0", ("Q2", "Z0")),
        ("Q1_1", ("Q1", "Z1")),
        # From Q2:
        ("Q2", ("Z0", "Q0_0")),
        ("Q2", ("Z1", "Q2_1")),
        ("Q0_0", ("Q0", "Z0")),
        ("Q2_1", ("Q2", "Z1")),
        # Also allow 3-zero block via depth-2 V_0 strings "000" (length 3, M=3!) with L<->R swap!
        ("Q0", ("Z000", "Q0_r000")),
        ("Q0_r000", ("Q0", "Z000")),
        ("Z000", ("Z00", "Z0")),
        ("Z00", ("Z0", "Z0")),
        ("Z0", ("0",)),
        ("Z1", ("1",)),
    ]

    # Grammar 3: Singleton empty string A = {""} => L_A = {#}
    g3_rules = [("S", ("#",))]

    cases = [
        ("Asym (ab+ba)^+ with L<->R swap", g1_rules, "S", ("a", "b"), 6, lambda u: len(u) >= 2 and len(u) % 2 == 0 and all(u[i:i+2] in ("ab", "ba") for i in range(0, len(u), 2))),
        ("Mod-3 zero count with M=3 V_0 strings", g2_rules, "Q0", ("0", "1"), 7, lambda u: u.count("0") % 3 == 0),
        ("Singleton empty-string language {''}", g3_rules, "S", ("0", "1"), 4, lambda u: u == ""),
    ]

    for name, rules, start, theta, max_len, oracle_fn in cases:
        nfa = compile_mirror_cfg_to_nfa(rules, start, theta)
        cyk_set = cyk_mirror_strings(rules, start, theta, max_len)
        checked = 0
        for ulen in range(max_len + 1):
            for tup in itertools.product(theta, repeat=ulen):
                u = "".join(tup)
                nfa_ans = nfa_accepts(nfa, u)
                cyk_ans = u in cyk_set
                exp_ans = oracle_fn(u)
                assert nfa_ans == cyk_ans == exp_ans, (
                    f"Case {name} mismatch on u={u!r}: NFA={nfa_ans}, CYK={cyk_ans}, spec={exp_ans}"
                )
                checked += 1
        print(f"  Compiled '{name}': |V0|={len(nfa['V0'])}, |V1|={len(nfa['V1'])}, M={nfa['M']}, D={nfa['D']}, verified {checked} strings")

    print("Suite 2 PASS: Constructive CNF -> bounded-lag NFA compiler exact on all test grammars")


# ---------------------------------------------------------------------------
# Suite 3: Same-Alphabet m-Reduction NPDA (Corollary 4)
# ---------------------------------------------------------------------------

def build_same_alphabet_npda(theta, z0):
    """
    Input alphabet == query alphabet == theta (|theta| >= 2, distinct 0, 1 in theta).
    Morphism phi(c) = theta[0] + c for c in theta, phi(#) = theta[1] + theta[1].
    """
    c0, c1 = theta[0], theta[1]
    r = len(z0)
    q_acc = "q_acc"
    q_rej = "q_rej"
    dummy_states = [f"d_{i}" for i in range(r + 1)]
    states = ["q_0", "q_L0", "q_L_pair", "q_L1", "q_R0", "q_R_pair", "q_acc", "q_rej"] + dummy_states
    gamma = tuple(theta) + ("Z0",)
    delta = collections.defaultdict(list)

    # Initial fork
    delta[("q_0", CENT, "Z0")].append(("d_0", "Z0", LAM))
    delta[("q_0", CENT, "Z0")].append(("q_L0", "Z0", LAM))

    # Branch 1
    for i in range(r):
        delta[(f"d_{i}", LAM, "Z0")].append((f"d_{i+1}", "Z0", z0[i]))
    for ch in theta:
        delta[(f"d_{r}", ch, "Z0")].append((f"d_{r}", "Z0", LAM))
    delta[(f"d_{r}", DOLLAR, "Z0")].append((q_acc, "Z0", LAM))

    # Branch 2: pair reading in L-phase
    for top in gamma:
        # Start of pair: c0 -> expect any c in theta (push & output c)
        delta[("q_L0", c0, top)].append(("q_L_pair", top, LAM))
        # Start of pair: c1 -> only valid if followed by c1 (separator phi(#) = c1 c1)
        delta[("q_L0", c1, top)].append(("q_L1", top, LAM))
        for ch in theta:
            if ch not in (c0, c1):
                delta[("q_L0", ch, top)].append((q_rej, top, LAM))
        delta[("q_L0", DOLLAR, top)].append((q_rej, top, LAM))

        # Second char after c0 in L-phase
        for ch in theta:
            new_stack = ch + top if top != "Z0" else ch + "Z0"
            delta[("q_L_pair", ch, top)].append(("q_L0", new_stack, ch))
        delta[("q_L_pair", DOLLAR, top)].append((q_rej, top, LAM))

        # Second char after c1 in L-phase
        delta[("q_L1", c1, top)].append(("q_R0", top, LAM))
        for ch in theta:
            if ch != c1:
                delta[("q_L1", ch, top)].append((q_rej, top, LAM))
        delta[("q_L1", DOLLAR, top)].append((q_rej, top, LAM))

        # Start of pair in R-phase: must start with c0
        delta[("q_R0", c0, top)].append(("q_R_pair", top, LAM))
        for ch in theta:
            if ch != c0:
                delta[("q_R0", ch, top)].append((q_rej, top, LAM))

    delta[("q_R0", DOLLAR, "Z0")].append((q_acc, "Z0", LAM))
    for ch in theta:
        delta[("q_R0", DOLLAR, ch)].append((q_rej, ch, LAM))

    # Second char in R-phase: must pop matching ch
    for ch in theta:
        delta[("q_R_pair", ch, ch)].append(("q_R0", LAM, LAM))
        for top in gamma:
            if top != ch:
                delta[("q_R_pair", ch, top)].append((q_rej, top, LAM))
    for top in gamma:
        delta[("q_R_pair", DOLLAR, top)].append((q_rej, top, LAM))

    return {
        "Q": tuple(states),
        "Sigma": tuple(theta),
        "Theta": tuple(theta),
        "Gamma": gamma,
        "delta": delta,
        "q0": "q_0",
        "Z0": "Z0",
        "Q_acc": {q_acc},
        "Q_rej": {q_rej},
        "Q_halt": {q_acc, q_rej},
    }


def suite3_same_alphabet():
    theta = ("0", "1")
    z0 = ""
    in_A = lambda w: len(w) >= 2 and len(w) % 2 == 0 and w == "0" * (len(w) // 2) + "1" * (len(w) // 2)
    assert not in_A(z0)
    m = build_same_alphabet_npda(theta, z0)
    check_npda_well_behaved(m)

    def encode(s):
        out = []
        for ch in s:
            if ch == "#":
                out.append("11")
            else:
                out.append("0" + ch)
        return "".join(out)

    # Precompute encoded mirror set up to binary length 10 (pairs <= 5 -> |u| <= 2)
    valid_phi = set()
    for ulen in range(3):
        for tup in itertools.product(theta, repeat=ulen):
            u = "".join(tup)
            if in_A(u):
                valid_phi.add(encode(u + "#" + u[::-1]))

    tested = 0
    for length in range(11):
        for tup in itertools.product(theta, repeat=length):
            x = "".join(tup)
            acc_outs, _rej, max_st = run_npda_bfs(m, x, len(x) + len(z0) + 3)
            assert len(acc_outs) >= 1
            lhs = any(in_A(y) for y in acc_outs)
            rhs = x in valid_phi
            assert lhs == rhs, f"Same-alphabet mismatch on {x!r}: lhs={lhs}, rhs={rhs}, outs={acc_outs}"
            tested += 1

    print(f"Suite 3 PASS: Same-alphabet NPDA (Corollary 4) verified exhaustively on {tested} binary strings (<= len 10)")


def main():
    suite0_ast_and_source()
    suite1_mirror_reduction()
    suite2_cnf_compiler()
    suite3_same_alphabet()
    print("ALL VERIFICATION SUITES PASS")


if __name__ == "__main__":
    main()
