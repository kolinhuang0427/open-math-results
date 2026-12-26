#!/usr/bin/env python3
"""Exact-integer finite-model and automata verification for CTL[DCFL] < CTL[CFL].

Arithmetic disclosure: uses only exact Python int addition (+), subtraction (-),
multiplication (*), and comparisons. Zero float, complex, Decimal, Fraction,
division (/, //), modulo (%), divmod, exponentiation (**, pow), bitwise, or
shift operations.
"""

# ---------------------------------------------------------------------------
# Helper: exact modular arithmetic using only +, -, < (no %, no divmod)
# ---------------------------------------------------------------------------

def mod_reduce(val, m):
    """Exact val mod m in {0, ..., m - 1} for m >= 1 using only + and -."""
    assert m >= 1
    r = val
    while r < 0:
        r = r + m
    while r >= m:
        r = r - m
    return r


# ---------------------------------------------------------------------------
# Part 1: Finite LTS builder and exact CTL[L] model checker
# ---------------------------------------------------------------------------

class FiniteTreeLTS:
    """Finite rooted tree LTS with empty propositional labeling."""

    def __init__(self):
        self.adj = {}  # state -> list of (label, child_state)
        self.next_id = 0

    def new_state(self):
        s = self.next_id
        self.next_id = self.next_id + 1
        self.adj[s] = []
        return s

    def add_edge(self, u, label, v):
        self.adj[u].append((label, v))

    def maximal_paths(self, start):
        """Return all maximal paths from start as lists of (states, word_tuple)."""
        result = []
        stack = [(start, [start], ())]
        while stack:
            u, states, word = stack.pop()
            children = self.adj[u]
            if not children:
                result.append((states, word))
            else:
                for lbl, v in children:
                    stack.append((v, states + [v], word + (lbl,)))
        return result


def add_linear_branch(lts, root, word):
    """Attach a disjoint linear path labeled by word from root."""
    curr = root
    for ch in word:
        nxt = lts.new_state()
        lts.add_edge(curr, ch, nxt)
        curr = nxt
    return curr


def build_H(n, M, K, omit_nn=False):
    """Build finite tree H(n, M, K) or H^-(n, M, K)."""
    lts = FiniteTreeLTS()
    s_nodes = [lts.new_state() for _ in range(n + 1)]
    for i in range(n):
        lts.add_edge(s_nodes[i], "a", s_nodes[i + 1])
    u_nodes = [None] + [lts.new_state() for _ in range(M)]
    lts.add_edge(s_nodes[n], "b", u_nodes[1])
    for j in range(1, M):
        lts.add_edge(u_nodes[j], "b", u_nodes[j + 1])
    for j in range(1, M + 1):
        for k in range(1, K + 1):
            if omit_nn and j == n and k == n:
                continue
            add_linear_branch(lts, u_nodes[j], ("c",) * k + ("#",))
    return lts, s_nodes, u_nodes


def build_G(n, M, omit_nn=False):
    """Build single-level branching tree G_{n, M} or B_{n, M} (branches at s_n)."""
    lts = FiniteTreeLTS()
    s_nodes = [lts.new_state() for _ in range(n + 1)]
    for i in range(n):
        lts.add_edge(s_nodes[i], "a", s_nodes[i + 1])
    for j in range(1, M + 1):
        for k in range(1, M + 1):
            if omit_nn and j == n and k == n:
                continue
            add_linear_branch(lts, s_nodes[n], ("b",) * j + ("c",) * k + ("#",))
    return lts, s_nodes


def build_Trie(n, M, omit_nn=False):
    """Build prefix-tree (trie) T_M(n) or T_M^-(n)."""
    lts = FiniteTreeLTS()
    s_nodes = [lts.new_state() for _ in range(n + 1)]
    for i in range(n):
        lts.add_edge(s_nodes[i], "a", s_nodes[i + 1])
    b_nodes = [None] + [lts.new_state() for _ in range(M)]
    lts.add_edge(s_nodes[n], "b", b_nodes[1])
    for j in range(1, M):
        lts.add_edge(b_nodes[j], "b", b_nodes[j + 1])
    for j in range(1, M + 1):
        c_nodes = [None] + [lts.new_state() for _ in range(M)]
        lts.add_edge(b_nodes[j], "c", c_nodes[1])
        for k in range(1, M):
            lts.add_edge(c_nodes[k], "c", c_nodes[k + 1])
        for k in range(1, M + 1):
            if omit_nn and j == n and k == n:
                continue
            leaf = lts.new_state()
            lts.add_edge(c_nodes[k], "#", leaf)
    return lts, s_nodes


# Formula AST constructors:
# ('tt',), ('ff',), ('not', f), ('or', f1, f2), ('and', f1, f2),
# ('EU', lang_fn, f1, f2), ('ER', lang_fn, f1, f2)

def eval_formula(lts, formula):
    """Exact bottom-up evaluation returning sat_set (set of states satisfying formula)."""
    kind = formula[0]
    all_states = set(lts.adj.keys())
    if kind == "tt":
        return all_states
    if kind == "ff":
        return set()
    if kind == "not":
        return all_states - eval_formula(lts, formula[1])
    if kind == "or":
        return eval_formula(lts, formula[1]).union(eval_formula(lts, formula[2]))
    if kind == "and":
        return eval_formula(lts, formula[1]).intersection(eval_formula(lts, formula[2]))
    if kind == "EU":
        lang_fn, f1, f2 = formula[1], formula[2], formula[3]
        sat1 = eval_formula(lts, f1)
        sat2 = eval_formula(lts, f2)
        res = set()
        for s in all_states:
            ok = False
            for states, word in lts.maximal_paths(s):
                # Check all q in {0, ..., len(word)}
                prefix_ok = True
                for q in range(len(word) + 1):
                    if q > 0 and states[q - 1] not in sat1:
                        prefix_ok = False
                        break
                    if prefix_ok and (states[q] in sat2) and lang_fn(word[:q]):
                        ok = True
                        break
                if ok:
                    break
            if ok:
                res.add(s)
        return res
    if kind == "ER":
        lang_fn, f1, f2 = formula[1], formula[2], formula[3]
        sat1 = eval_formula(lts, f1)
        sat2 = eval_formula(lts, f2)
        res = set()
        for s in all_states:
            ok = False
            for states, word in lts.maximal_paths(s):
                released = False
                path_ok = True
                for q in range(len(word) + 1):
                    if not released:
                        if lang_fn(word[:q]) and (states[q] not in sat2):
                            path_ok = False
                            break
                        if states[q] in sat1:
                            released = True
                if path_ok:
                    ok = True
                    break
            if ok:
                res.add(s)
        return res
    raise ValueError("Unknown formula kind: " + str(kind))


def EF(lang_fn, f):
    return ("EU", lang_fn, ("tt",), f)


def AG(lang_fn, f):
    return ("not", EF(lang_fn, ("not", f)))


def EG(lang_fn, f):
    return ("ER", lang_fn, ("ff",), f)


# ---------------------------------------------------------------------------
# Concrete languages over {a, b, c, #}
# ---------------------------------------------------------------------------

def parse_abc_end(word):
    """If word is a^i b^j c^k #, return (i, j, k); else return None."""
    if not word or word[-1] != "#":
        return None
    idx = 0
    n = len(word) - 1
    i = 0
    while idx < n and word[idx] == "a":
        i = i + 1
        idx = idx + 1
    j = 0
    while idx < n and word[idx] == "b":
        j = j + 1
        idx = idx + 1
    k = 0
    while idx < n and word[idx] == "c":
        k = k + 1
        idx = idx + 1
    if idx != n:
        return None
    return (i, j, k)


def lang_K0(word):
    """CFL K_0 = {a^i b^j c^k # : i,j,k >= 1 and (i != j or j != k)}."""
    p = parse_abc_end(word)
    if p is None:
        return False
    i, j, k = p
    return i >= 1 and j >= 1 and k >= 1 and (i != j or j != k)


def lang_i_neq_j_or_a_plus_b(word):
    """DCFL {a^i b^j c^k # : i,j,k >= 1, i != j} U {a^+ b}."""
    if len(word) >= 2 and word[-1] == "b" and all(ch == "a" for ch in word[:-1]):
        return True
    p = parse_abc_end(word)
    if p is None:
        return False
    i, j, k = p
    return i >= 1 and j >= 1 and k >= 1 and i != j


def lang_br_cr1_end(word):
    """DCFL {b^r c^{r+1} # : r >= 0}."""
    p = parse_abc_end(word)
    if p is None:
        return False
    i, j, k = p
    return i == 0 and k == j + 1


def lang_a_eq_b_c_plus(word):
    """DCFL {a^i b^i c^k : i >= 1, k >= 1}."""
    if not word:
        return False
    idx = 0
    n = len(word)
    i = 0
    while idx < n and word[idx] == "a":
        i = i + 1
        idx = idx + 1
    j = 0
    while idx < n and word[idx] == "b":
        j = j + 1
        idx = idx + 1
    k = 0
    while idx < n and word[idx] == "c":
        k = k + 1
        idx = idx + 1
    return idx == n and i >= 1 and i == j and k >= 1


def lang_end(word):
    return word == ("#",)


def lang_i_eq_j_end(word):
    p = parse_abc_end(word)
    return p is not None and p[0] >= 1 and p[0] == p[1] and p[2] >= 1


def lang_j_eq_k_end(word):
    p = parse_abc_end(word)
    return p is not None and p[1] >= 1 and p[1] == p[2]


def lang_i_eq_k_end(word):
    p = parse_abc_end(word)
    return p is not None and p[0] >= 1 and p[1] >= 1 and p[0] == p[2]


def lang_c_even_end(word):
    p = parse_abc_end(word)
    if p is None or p[0] != 0 or p[1] != 0:
        return False
    return mod_reduce(p[2], 2) == 0


def lang_b_plus_c_eq_b(word):
    p = parse_abc_end(word)
    return p is not None and p[0] == 0 and p[1] >= 1 and p[1] == p[2]


def lang_b_geq_1_c_neq_b(word):
    p = parse_abc_end(word)
    return p is not None and p[0] == 0 and p[1] >= 1 and p[2] >= 1 and p[1] != p[2]


def lang_a_plus_b_eq_a_c_plus(word):
    p = parse_abc_end(word)
    return p is not None and p[0] >= 1 and p[0] == p[1] and p[2] >= 1


# ---------------------------------------------------------------------------
# Check 1 & 2: Witness separation + adversary counterexample tests
# ---------------------------------------------------------------------------

def verify_finite_tree_models():
    phi_witness = EG(lang_K0, ("ff",))

    # 1. Verify Proposition 4.1 on H(n, M, K) vs H^-(n, M, K)
    cases_checked = 0
    for n in range(1, 5):
        for M in range(n + 1, 6):
            for K in range(n + 1, 6):
                H, sH, _ = build_H(n, M, K, omit_nn=False)
                Hm, sHm, _ = build_H(n, M, K, omit_nn=True)
                satH = eval_formula(H, phi_witness)
                satHm = eval_formula(Hm, phi_witness)
                assert sH[0] in satH, f"H({n},{M},{K}) failed Phi_0"
                assert sHm[0] not in satHm, f"H^-({n},{M},{K}) falsely satisfied Phi_0"
                # Verify exact path sets
                paths_H = {w for _, w in H.maximal_paths(sH[0])}
                paths_Hm = {w for _, w in Hm.maximal_paths(sHm[0])}
                expected_H = {
                    ("a",) * n + ("b",) * j + ("c",) * k + ("#",)
                    for j in range(1, M + 1)
                    for k in range(1, K + 1)
                }
                nn_word = ("a",) * n + ("b",) * n + ("c",) * n + ("#",)
                assert paths_H == expected_H
                assert paths_Hm == expected_H - {nn_word}
                cases_checked = cases_checked + 1

    # 2. Verify why naive trees G_{n,M} and T_M(n) FAIL against CTL[DCFL]
    phi_monster = ("ER", lang_i_neq_j_or_a_plus_b, ("ff",), EF(lang_br_cr1_end, ("tt",)))
    phi_try = AG(lang_a_eq_b_c_plus, EF(lang_end, ("tt",)))

    for n in range(1, 4):
        M = n + 2
        K = n + 2
        G, sG = build_G(n, M, omit_nn=False)
        Gm, sGm = build_G(n, M, omit_nn=True)
        # phi_monster separates G from G^- (single-level branching is defeated!)
        assert sG[0] in eval_formula(G, phi_monster)
        assert sGm[0] not in eval_formula(Gm, phi_monster)

        T, sT = build_Trie(n, M, omit_nn=False)
        Tm, sTm = build_Trie(n, M, omit_nn=True)
        # phi_try separates Trie from Trie^- (trie is defeated even by EF[DCFL]!)
        assert sT[0] in eval_formula(T, phi_try)
        assert sTm[0] not in eval_formula(Tm, phi_try)

        # BOTH phi_monster and phi_try FAIL to separate H(n, M, K) from H^-(n, M, K)!
        H, sH, uH = build_H(n, M, K, omit_nn=False)
        Hm, sHm, uHm = build_H(n, M, K, omit_nn=True)
        assert (sH[0] in eval_formula(H, phi_monster)) == (sHm[0] in eval_formula(Hm, phi_monster))
        assert (sH[0] in eval_formula(H, phi_try)) == (sHm[0] in eval_formula(Hm, phi_try))

    # 3. Verify suite of CTL[DCFL] formulas agree at ALL spine nodes of H(3, 5, 5) vs H^-(3, 5, 5)
    H, sH, uH = build_H(3, 5, 5, omit_nn=False)
    Hm, sHm, uHm = build_H(3, 5, 5, omit_nn=True)
    dcfl_suite = [
        phi_monster,
        phi_try,
        EF(lang_i_eq_j_end, ("tt",)),
        EF(lang_j_eq_k_end, ("tt",)),
        EF(lang_i_eq_k_end, ("tt",)),
        EG(lang_i_eq_j_end, ("ff",)),
        EG(lang_j_eq_k_end, ("ff",)),
        ("EU", lang_a_plus_b_eq_a_c_plus, AG(lang_b_geq_1_c_neq_b, ("ff",)), ("tt",)),
        ("EU", lang_i_eq_k_end, EF(lang_c_even_end, ("tt",)), ("tt",)),
        ("ER", lang_i_eq_j_end, EF(lang_b_plus_c_eq_b, ("tt",)), EF(lang_c_even_end, ("tt",))),
        ("ER", lang_j_eq_k_end, ("not", EF(lang_c_even_end, ("tt",))), EF(lang_end, ("tt",))),
    ]
    for f in dcfl_suite:
        satH = eval_formula(H, f)
        satHm = eval_formula(Hm, f)
        for i in range(len(sH)):
            assert (sH[i] in satH) == (sHm[i] in satHm), "Mismatch at s_" + str(i)
        for j in range(1, len(uH)):
            assert (uH[j] in satH) == (uHm[j] in satHm), "Mismatch at u_" + str(j)

    return cases_checked, len(dcfl_suite)


# ---------------------------------------------------------------------------
# Check 3: Complete reading-normal DPDA (Lemma 3.1) + Reverse-DFA (Lemma 3.2)
#          + Product PDA A_{r_M} exact equivalence on H(n, M, K)
# ---------------------------------------------------------------------------

class DPDA:
    """Deterministic Pushdown Automaton (acceptance by final state)."""

    def __init__(self, states, alphabet, stack_alpha, delta, q0, z0, final_states):
        self.states = states
        self.alphabet = alphabet
        self.stack_alpha = stack_alpha
        self.delta = delta  # (q, sym_or_None, X) -> (q', push_tuple) top is right
        self.q0 = q0
        self.z0 = z0
        self.final_states = set(final_states)

    def accepts_standard(self, word, max_eps=50):
        """Standard DPDA acceptance (accepts if ANY configuration after consuming word is final)."""
        q = self.q0
        stack = [self.z0]
        idx = 0
        eps_steps = 0
        while True:
            if idx == len(word) and q in self.final_states:
                return True
            if not stack:
                return False
            top = stack[-1]
            if (q, None, top) in self.delta:
                if eps_steps >= max_eps:
                    return False
                q, push = self.delta[(q, None, top)]
                stack.pop()
                for sym in push:
                    stack.append(sym)
                eps_steps = eps_steps + 1
            elif idx < len(word) and (q, word[idx], top) in self.delta:
                q, push = self.delta[(q, word[idx], top)]
                stack.pop()
                for sym in push:
                    stack.append(sym)
                idx = idx + 1
                eps_steps = 0
            else:
                return False


def classify_eps_loop(dpda, q_start, X_start):
    """Classify (q_start, X_start) for bottom-preserving epsilon-run of dpda.
    Returns ('non_loop',) or ('loop', visits_final_bool).
    For testing finite-stack-bounded or bounded-growth test DPDAs, detect loop
    either by revisiting (q, top) at same/higher stack height with monotonic cycle
    or repeating configuration.
    """
    q = q_start
    stack = [X_start]
    seen_confs = {}
    seen_final = q in dpda.final_states
    step = 0
    while True:
        if not stack:
            return ("non_loop", False)
        top = stack[-1]
        if (q, None, top) not in dpda.delta:
            return ("non_loop", False)
        key = (q, tuple(stack))
        if key in seen_confs:
            return ("loop", seen_final)
        # Also detect pure unbounded push loop of length <= |Q|*|Gamma|
        if step > 200:
            return ("loop", seen_final)
        seen_confs[key] = step
        q, push = dpda.delta[(q, None, top)]
        stack.pop()
        for sym in push:
            stack.append(sym)
        if q in dpda.final_states:
            seen_final = True
        step = step + 1


def make_reading_normal_dpda(dpda):
    """Lemma 3.1 explicit construction of total, eps-terminating reading-normal DPDA."""
    bot = "__BOT__"
    assert bot not in dpda.stack_alpha
    # First build bottom-preserving wrapper D_bot
    loop_info = {}
    for q in dpda.states:
        for X in dpda.stack_alpha:
            loop_info[(q, X)] = classify_eps_loop(dpda, q, X)

    sink_acc = ("SINK_ACC",)
    sink_rej = ("SINK_REJ",)
    new_states = set()
    for q in dpda.states:
        new_states.add((q, 0))
        new_states.add((q, 1))
    new_states.add(sink_acc)
    new_states.add(sink_rej)

    new_delta = {}
    ext_stack = set(dpda.stack_alpha).union({bot})
    for x in dpda.alphabet:
        for X in ext_stack:
            new_delta[(sink_acc, x, X)] = (sink_rej, (X,))
            new_delta[(sink_rej, x, X)] = (sink_rej, (X,))

    for q in dpda.states:
        for b in (0, 1):
            # Bottom symbol never has transitions in dpda; complete with sink_rej
            for x in dpda.alphabet:
                new_delta[((q, b), x, bot)] = (sink_rej, (bot,))
            for X in dpda.stack_alpha:
                kind, vis = loop_info[(q, X)]
                if kind == "loop":
                    if b == 1 or vis:
                        new_delta[((q, b), None, X)] = (sink_acc, (X,))
                    else:
                        new_delta[((q, b), None, X)] = (sink_rej, (X,))
                elif (q, None, X) in dpda.delta:
                    q2, push = dpda.delta[(q, None, X)]
                    b2 = 1 if (b == 1 or q2 in dpda.final_states) else 0
                    new_delta[((q, b), None, X)] = ((q2, b2), push)
                else:
                    for x in dpda.alphabet:
                        if (q, x, X) in dpda.delta:
                            q2, push = dpda.delta[(q, x, X)]
                            b2 = 1 if (q2 in dpda.final_states) else 0
                            new_delta[((q, b), x, X)] = ((q2, b2), push)
                        else:
                            new_delta[((q, b), x, X)] = (sink_rej, (X,))

    new_final = {(q, 1) for q in dpda.states}.union({sink_acc})
    b0 = 1 if dpda.q0 in dpda.final_states else 0
    return new_states, dpda.alphabet, ext_stack, new_delta, (dpda.q0, b0), (bot, dpda.z0), new_final


def run_reading_normal_step(delta, q, stack, sym_or_none):
    """Advance reading-normal DPDA by one input symbol (or None for init) to unique stable config."""
    if sym_or_none is not None:
        top = stack.pop()
        q, push = delta[(q, sym_or_none, top)]
        for s in push:
            stack.append(s)
    steps = 0
    while (q, None, stack[-1]) in delta:
        top = stack.pop()
        q, push = delta[(q, None, top)]
        for s in push:
            stack.append(s)
        steps = steps + 1
        assert steps < 500, "Reading-normal DPDA did not terminate epsilon-burst!"
    return q, stack


def verify_reading_normal_dpda():
    """Test Lemma 3.1 on a DPDA with accepting eps-loops, non-accepting eps-loops, and stack pops."""
    # Over {'0', '1'}:
    #   q0 --0--> q_a (final) --eps--> q_la --eps--> q_la   (accepts '0', rejects '00'/'01')
    #   q0 --1--> q1 (pushes A); q1 --1--> q1 (pushes A); q1/q2 --0--> q2 (pops A)
    #   q2 --eps on Z0--> q_done (final) --eps--> q_done_read (non-final!)
    #   q_done_read --1--> q_bad --eps--> q_bad             (non-accepting loop)
    states = {"q0", "q_a", "q_la", "q1", "q2", "q_done", "q_done_read", "q_bad"}
    alpha = ("0", "1")
    stack_alpha = {"Z0", "A"}
    delta = {
        ("q0", "0", "Z0"): ("q_a", ("Z0",)),
        ("q_a", None, "Z0"): ("q_la", ("Z0",)),
        ("q_la", None, "Z0"): ("q_la", ("Z0",)),
        ("q0", "1", "Z0"): ("q1", ("Z0", "A")),
        ("q1", "1", "A"): ("q1", ("A", "A")),
        ("q1", "0", "A"): ("q2", ()),
        ("q2", "0", "A"): ("q2", ()),
        ("q2", None, "Z0"): ("q_done", ("Z0",)),
        ("q_done", None, "Z0"): ("q_done_read", ("Z0",)),
        ("q_done_read", "1", "Z0"): ("q_bad", ("Z0",)),
        ("q_bad", None, "Z0"): ("q_bad", ("Z0",)),
    }
    dpda = DPDA(states, alpha, stack_alpha, delta, "q0", "Z0", {"q_a", "q_done"})
    _, _, _, rn_delta, rn_q0, rn_init_stack, rn_final = make_reading_normal_dpda(dpda)

    # Check ALL words of length 0..6
    tested = 0
    words = [()]
    for _ in range(6):
        new_words = []
        for w in words:
            for ch in alpha:
                new_words.append(w + (ch,))
        words = words + new_words
    for w in words:
        std_acc = dpda.accepts_standard(w)
        q, st = run_reading_normal_step(rn_delta, rn_q0, list(rn_init_stack), None)
        for ch in w:
            q, st = run_reading_normal_step(rn_delta, q, st, ch)
        rn_acc = q in rn_final
        assert std_acc == rn_acc, f"Reading-normal mismatch on {w}: std={std_acc}, rn={rn_acc}"
        tested = tested + 1
    return tested


def verify_reverse_dfa_and_product_pda():
    """Verify Lemma 3.2 (unique accepting run) and Product PDA A_{r_M} exactness (Case B)."""
    # 1. Verify Lemma 3.2 Reverse-DFA uniqueness and predicate exactness
    T, P = 3, 3
    # S1: {0, 2} U {d >= 3 : d mod 3 == 1}, S2: {1} U {d >= 3 : d mod 3 in {0, 2}}
    def in_S1(d):
        return (d in (0, 2)) if d < T else (mod_reduce(d, P) == 1)

    def in_S2(d):
        return (d == 1) if d < T else (mod_reduce(d, P) in (0, 2))

    rev_states = [("exact", d) for d in range(T)] + [("mod", u) for u in range(P)]

    def rev_next(st):
        kind, v = st
        if kind == "exact":
            return [("exact", v - 1)] if v >= 1 else []
        res = [("mod", mod_reduce(v - 1, P))]
        if v == mod_reduce(T, P):
            res.append(("exact", T - 1))
        return res

    def pred_S1(st):
        kind, v = st
        if kind == "exact":
            return in_S1(v)
        return in_S1(T + mod_reduce(v - T, P))

    def pred_S2(st):
        kind, v = st
        if kind == "exact":
            return in_S2(v)
        return in_S2(T + mod_reduce(v - T, P))

    for k in range(1, 13):
        # Find all accepting runs on c^k $
        runs = [[st] for st in rev_states]
        for _ in range(k):
            nxt_runs = []
            for run in runs:
                for nxt in rev_next(run[-1]):
                    nxt_runs.append(run + [nxt])
            runs = nxt_runs
        acc_runs = [r for r in runs if r[-1] == ("exact", 0)]
        assert len(acc_runs) == 1, f"Non-unique accepting run for k={k}: {len(acc_runs)}"
        run = acc_runs[0]
        for t in range(k + 1):
            assert pred_S1(run[t]) == in_S1(k - t)
            assert pred_S2(run[t]) == in_S2(k - t)

    # 2. Verify Product PDA A_{r_M} agrees 100% with exact ER semantics on H(n, M, K)
    # Concrete DCFL L = {a^i b^i : i >= 1} U {a^i b^j c : i, j >= 1} U {a^i b^j c^k # : i, j, k >= 1, i != j}.
    # Concrete periodic subformulas:
    #   psi1: R(psi1) = {0} (T_b=1, P_b=2), C(psi1) = {2} (T_c=3, P_c=2)
    #   psi2: R(psi2) = {even d} (T_b=1, P_b=2, R_per={0}), C(psi2) = {even k} (T_c=3, P_c=2)
    def lang_L_test(w):
        # DCFL: {a^i b^j : i >= 1, j == i} U {a^i b^j c^k : i >= 1, j >= 1, k == 1} U {a^i b^j c^k # : i >= 1, j >= 1, k >= 1, i != j}
        if not w:
            return False
        if w[-1] == "#":
            p = parse_abc_end(w)
            return p is not None and p[0] >= 1 and p[1] >= 1 and p[2] >= 1 and p[0] != p[1]
        # No #
        idx = 0
        ln = len(w)
        i = 0
        while idx < ln and w[idx] == "a":
            i = i + 1
            idx = idx + 1
        j = 0
        while idx < ln and w[idx] == "b":
            j = j + 1
            idx = idx + 1
        k = 0
        while idx < ln and w[idx] == "c":
            k = k + 1
            idx = idx + 1
        if idx != ln:
            return False
        if i >= 1 and j == i and k == 0:
            return True
        if i >= 1 and j >= 1 and k == 1:
            return True
        return False

    psi1 = (
        "and",
        AG(lambda w: w == ("b",), ("ff",)),
        EF(lambda w: w == ("c", "c", "#"), ("tt",)),
    )
    psi2 = (
        "or",
        EF(
            lambda w: len(w) >= 1 and all(x == "b" for x in w) and mod_reduce(len(w), 2) == 0,
            AG(lambda w: w == ("b",), ("ff",)),
        ),
        (
            "and",
            AG(lambda w: w == ("b",), ("ff",)),
            EF(
                lambda w: len(w) >= 1
                and w[-1] == "#"
                and all(x == "c" for x in w[:-1])
                and mod_reduce(len(w) - 1, 2) == 0,
                ("tt",),
            ),
        ),
    )

    # Verify exact periodic characterizations on H(n, M, K)
    n, M, K = 3, 6, 5
    H, sH, uH = build_H(n, M, K, omit_nn=False)
    sat1 = eval_formula(H, psi1)
    sat2 = eval_formula(H, psi2)
    T_b, P_b = 1, 2
    r_M = mod_reduce(M, P_b)  # 6 mod 2 = 0
    R_per2 = {0}  # even d

    for j in range(1, M + 1):
        d = M - j
        assert (uH[j] in sat1) == (d == 0)
        assert (uH[j] in sat2) == (mod_reduce(d, 2) == 0)

    def product_pda_accepts(m, j, k):
        """Exact semantics of Product PDA A_{r_M} on word a^m b^j c^k #."""
        w_a = ("a",) * m
        # b-phase: t = 1..j
        for t in range(1, j + 1):
            pref = w_a + ("b",) * t
            if lang_L_test(pref) and (mod_reduce(r_M - t, P_b) not in R_per2):
                return False
        # c-phase via Reverse-DFA (unique run for k)
        released = False
        for t in range(1, k + 1):
            pref = w_a + ("b",) * j + ("c",) * t
            rem = k - t
            in_C1 = (rem == 2)
            in_C2 = (mod_reduce(rem, 2) == 0)
            if (not released) and lang_L_test(pref) and (not in_C2):
                return False
            if in_C1:
                released = True
        # # step (bullet does not satisfy psi2)
        pref_full = w_a + ("b",) * j + ("c",) * k + ("#",)
        if (not released) and lang_L_test(pref_full):
            return False
        return True

    # Compare Product PDA A_{r_M} against direct path-level ER semantics for ALL m in 0..n,
    # j in 1..(M - T_b), k in 1..K!
    checked_paths = 0
    for i in range(n + 1):
        m = n - i
        # Pre-check that s_i..s_n satisfy not psi1 and (a^q not in L or s_{i+q} |= psi2)
        a_ok = True
        for q in range(m + 1):
            assert sH[i + q] not in sat1
            if lang_L_test(("a",) * q) and (sH[i + q] not in sat2):
                a_ok = False
        assert a_ok
        for states, word in H.maximal_paths(sH[i]):
            p = parse_abc_end(word)
            assert p is not None and p[0] == m
            _, j, k = p
            if j > M - T_b:
                continue
            # Direct ER path check
            rel = False
            direct_ok = True
            for q in range(len(word) + 1):
                if not rel:
                    if lang_L_test(word[:q]) and (states[q] not in sat2):
                        direct_ok = False
                        break
                    if states[q] in sat1:
                        rel = True
            pda_ok = product_pda_accepts(m, j, k)
            assert direct_ok == pda_ok, f"Product PDA mismatch at (m={m}, j={j}, k={k})"
            checked_paths = checked_paths + 1

    return checked_paths


# ---------------------------------------------------------------------------
# Check 4: Lemma 3.3 (No-Singleton-Slice Lemma) arithmetic perturbation check
# ---------------------------------------------------------------------------

def verify_no_singleton_slice():
    """Verify exact Case A / Case B perturbations on concrete stratified linear sets."""
    # Example 1 (Case B swap): L1 = {a^{2i + 3j} b^i c^j $ : i >= 1, j >= 1}
    #   Base v0 = (5, 1, 1), periods p1 = (2, 1, 0), p2 = (3, 0, 1). B = 5, R = 2, N0 = 5 + 2*25 + 1 = 56.
    # Example 2 (Case B swap with nontrivial coefficients):
    #   v0 = (3, 1, 2), p1 = (4, 3, 0), p2 = (5, 0, 2). B = 5, R = 2, N0 = 56.
    # Example 3 (Case A):
    #   v0 = (1, 1, 1), p1 = (0, 2, 1), p2 = (1, 0, 1). B = 2, R = 2, N0 = 11.
    # Example 4 (m = 0):
    #   v0 = (0, 1, 1), p1 = (0, 1, 2), p2 = (0, 2, 1). B = 2, R = 2, N0 = 11.
    examples = [
        ((5, 1, 1), [(2, 1, 0), (3, 0, 1)], 5, 2),
        ((3, 1, 2), [(4, 3, 0), (5, 0, 2)], 5, 2),
        ((1, 1, 1), [(0, 2, 1), (1, 0, 1)], 2, 2),
        ((0, 1, 1), [(0, 1, 2), (0, 2, 1)], 2, 2),
    ]
    total_verified = 0
    for v0, periods, B, R in examples:
        N0 = B + R * B * B + 1
        # Verify every period has at most 2 nonzero coordinates and bounded by B
        for p in periods:
            nz = (1 if p[0] > 0 else 0) + (1 if p[1] > 0 else 0) + (1 if p[2] > 0 else 0)
            assert nz <= 2
            assert max(p) <= B
        assert max(v0) <= B

        # Generate valid combinations (c0, c1) yielding (m, n, n - d) with n >= N0, n - d >= N0
        for c0 in range(0, 75):
            for c1 in range(0, 75):
                m = v0[0] + c0 * periods[0][0] + c1 * periods[1][0]
                n = v0[1] + c0 * periods[0][1] + c1 * periods[1][1]
                k = v0[2] + c0 * periods[0][2] + c1 * periods[1][2]
                if n < N0 or k < N0 or k > n:
                    continue
                d = n - k
                coeffs = [c0, c1]
                # Apply exact Case A / Case B algorithm from Lemma 3.3
                found_A = False
                for idx in range(len(periods)):
                    p = periods[idx]
                    if coeffs[idx] >= 1 and p[0] == 0 and (p[1] > 0 or p[2] > 0):
                        new_coeffs = list(coeffs)
                        new_coeffs[idx] = new_coeffs[idx] + 1
                        found_A = True
                        break
                if not found_A:
                    idx1 = None
                    idx2 = None
                    for idx in range(len(periods)):
                        p = periods[idx]
                        if p[1] > 0 and coeffs[idx] >= B + 1:
                            idx1 = idx
                        if p[2] > 0 and coeffs[idx] >= 1:
                            idx2 = idx
                    assert idx1 is not None and idx2 is not None
                    p1 = periods[idx1]
                    p2 = periods[idx2]
                    assert p1[0] >= 1 and p1[2] == 0
                    assert p2[0] >= 1 and p2[1] == 0
                    new_coeffs = list(coeffs)
                    new_coeffs[idx1] = new_coeffs[idx1] - p2[0]
                    new_coeffs[idx2] = new_coeffs[idx2] + p1[0]
                    assert new_coeffs[idx1] >= 1
                m2 = v0[0] + new_coeffs[0] * periods[0][0] + new_coeffs[1] * periods[1][0]
                j2 = v0[1] + new_coeffs[0] * periods[0][1] + new_coeffs[1] * periods[1][1]
                k2 = v0[2] + new_coeffs[0] * periods[0][2] + new_coeffs[1] * periods[1][2]
                assert m2 == m
                assert 1 <= j2 <= n + B
                assert k2 >= 1
                assert (j2, k2) != (n, n - d)
                total_verified = total_verified + 1
    assert total_verified > 100
    return total_verified


# ---------------------------------------------------------------------------
# Check 5: Question 1 obstruction witness theta' on linear vs branching models
# ---------------------------------------------------------------------------

def verify_eu_obstruction():
    """Verify theta' = E(AG^M ff U^L tt) implies EF^{Pal$} tt and captures non-CFL on linear paths."""
    def parse_4blocks(word):
        if not word or word[-1] != "$":
            return None
        s = word[:-1]
        blocks = []
        cur = 0
        for ch in s:
            if ch == "0":
                cur = cur + 1
            elif ch == "1":
                if cur == 0:
                    return None
                blocks.append(cur)
                cur = 0
            else:
                return None
        if cur == 0:
            return None
        blocks.append(cur)
        return tuple(blocks)

    def lang_L4(word):
        # {0^a 1 0^b 1 0^c 1 0^a $ : a, b, c >= 1} (DCFL)
        bl = parse_4blocks(word)
        return bl is not None and len(bl) == 4 and bl[0] == bl[3]

    def lang_M4(word):
        # {1 0^b 1 0^c 1 0^d $ : b, c, d >= 1, b != c} (DCFL)
        if not word or word[0] != "1":
            return False
        bl = parse_4blocks(("0",) + word)
        return bl is not None and len(bl) == 4 and bl[1] != bl[2]

    def lang_pal_dollar(word):
        if not word or word[-1] != "$":
            return False
        s = word[:-1]
        return s == s[::-1]

    theta_prime = ("EU", lang_L4, AG(lang_M4, ("ff",)), ("tt",))
    phi_pal = EF(lang_pal_dollar, ("tt",))

    # 1. On linear paths pi_{w$}: theta' accepts EXACTLY {0^a 1 0^b 1 0^b 1 0^a}
    for a in range(1, 4):
        for b in range(1, 4):
            for c in range(1, 4):
                for d in range(1, 4):
                    w = ("0",) * a + ("1",) + ("0",) * b + ("1",) + ("0",) * c + ("1",) + ("0",) * d + ("$",)
                    lts = FiniteTreeLTS()
                    r = lts.new_state()
                    add_linear_branch(lts, r, w)
                    holds = r in eval_formula(lts, theta_prime)
                    expected = (a == d and b == c)
                    assert holds == expected
                    if holds:
                        assert r in eval_formula(lts, phi_pal)

    # 2. On branching tree with side-branch 1 0 1 00 1 0^{a+1} $ at s_a:
    #    phi_pal HOLDS (via main spine 0^2 1 0^2 1 0^2 1 0^2 $), yet theta' FAILS!
    lts = FiniteTreeLTS()
    r = lts.new_state()
    s1 = lts.new_state()
    s2 = lts.new_state()
    lts.add_edge(r, "0", s1)
    lts.add_edge(s1, "0", s2)
    add_linear_branch(lts, s2, ("1", "0", "0", "1", "0", "0", "1", "0", "0", "$"))
    add_linear_branch(lts, s2, ("1", "0", "1", "0", "0", "1", "0", "0", "0", "$"))
    assert r in eval_formula(lts, phi_pal)
    assert r not in eval_formula(lts, theta_prime)
    return True


def main():
    cases_checked, suite_len = verify_finite_tree_models()
    rn_tested = verify_reading_normal_dpda()
    pda_paths = verify_reverse_dfa_and_product_pda()
    nss_verified = verify_no_singleton_slice()
    verify_eu_obstruction()
    print(
        f"PASS: finite_tree_cases={cases_checked} dcfl_suite={suite_len} "
        f"rn_dpda_words={rn_tested} product_pda_paths={pda_paths} "
        f"no_singleton_slice_vectors={nss_verified}"
    )


if __name__ == "__main__":
    main()
