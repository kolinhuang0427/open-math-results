"""Exact pure-integer verification of PROOF.md for Chatterjee et al. (2017) Conjecture 3.9.

Verifies with zero floating-point, division, or exponentiation operators:
1. Self-audit of this file's AST (pure integer, allowed imports only).
2. Lemma 1: independent exact DFA edit-distance DP matching min(A, B) on all 676 pairs (A, B) in [0..25]^2.
3. Lemma 3: exact epsilon-free binary-counter gadget simulation for all c in [0..127].
4. Theorem 1 (PDA -> fixed 3-state complete DFA for a*b*) and Theorem 2 (complete total
   DPDA -> fixed 4-state complete DFA for {0,1}*a*b*) across 10 YES/NO Partition instances
   (including m=1, odd sum, duplicates, and asymmetric splits), directly simulating Section 2.1
   pushdown semantics and computing exact edit distance independently via Claim 3.3 min-plus DP.
"""

import ast


def ast_self_audit(filepath: str) -> None:
    """Reject floating-point, division, exponentiation, dynamic execution, and non-integer modules."""
    with open(filepath, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=filepath)

    allowed_imports = {"ast"}
    forbidden_names = {
        "float",
        "complex",
        "Decimal",
        "Fraction",
        "math",
        "cmath",
        "numpy",
        "scipy",
        "mpmath",
        "fractions",
        "decimal",
        "eval",
        "exec",
        "compile",
        "__import__",
        "pow",
    }
    forbidden_calls = {
        "float",
        "complex",
        "round",
        "eval",
        "exec",
        "compile",
        "__import__",
        "getattr",
        "pow",
        "divmod",
    }
    forbidden_attrs = {
        "truediv",
        "floordiv",
        "pow",
        "eval",
        "exec",
        "compile",
        "__import__",
    }
    forbidden_ops = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow)

    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in allowed_imports:
                    violations.append(f"forbidden import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod not in allowed_imports:
                violations.append(f"forbidden from-import: {node.module}")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in {"float", "complex"}:
                violations.append(f"forbidden constant: {node.value!r}")
        elif isinstance(node, (ast.BinOp, ast.AugAssign)):
            if isinstance(node.op, forbidden_ops):
                violations.append(f"forbidden operator: {type(node.op).__name__}")
        elif isinstance(node, ast.Name):
            if node.id in forbidden_names:
                violations.append(f"forbidden name: {node.id}")
        elif isinstance(node, ast.Attribute):
            if node.attr in forbidden_attrs:
                violations.append(f"forbidden attr: {node.attr}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in forbidden_calls:
                violations.append(f"forbidden call: {node.func.id}")

    assert not violations, f"AST self-audit failed: {violations}"


# ---------------------------------------------------------------------------
# Pure-integer binary encoding helpers (zero Div/FloorDiv/Mod/Pow)
# ---------------------------------------------------------------------------
def binary_bits_and_max_bit(c: int) -> tuple[list[int], int]:
    """Return descending list of set bit indices of c >= 0 and max bit index (0 if c == 0)."""
    assert c >= 0
    if c == 0:
        return [], 0
    pows = [1]
    while pows[-1] + pows[-1] <= c:
        pows.append(pows[-1] + pows[-1])
    rem = c
    bits = []
    for r in range(len(pows) - 1, -1, -1):
        if rem >= pows[r]:
            rem -= pows[r]
            bits.append(r)
    assert rem == 0
    return bits, len(pows) - 1


def enc_counter(prefix: str, c: int) -> tuple[str, ...]:
    """Encode c >= 0 as tuple of stack symbols (prefix + str(r)) for r in bits(c)."""
    bits, _ = binary_bits_and_max_bit(c)
    return tuple(f"{prefix}{r}" for r in bits)


def exact_half(total: int) -> tuple[bool, int]:
    """Return (is_even, total/2) without Div/FloorDiv/Mod."""
    assert total >= 0
    half = 0
    while half + half < total:
        half += 1
    if half + half == total:
        return True, half
    return False, 0


# ---------------------------------------------------------------------------
# Independent exact edit distance ed(w, L(DFA)) via Claim 3.3 min-plus DP
# ---------------------------------------------------------------------------
def dfa_edit_distance_table(
    alphabet: tuple[str, ...],
    states: tuple[str, ...],
    transitions: dict[tuple[str, str], str],
) -> tuple[dict[tuple[str, str], int], dict[tuple[str, str, str], int]]:
    """Compute exact m(s, s', epsilon) and m(s, s', a) directly from DFA transitions.

    - m_eps[(s', s)]: min insertions to walk from s' to s in the DFA (shortest path length).
    - m_char[(s', s, a)]: min edits on single letter a to go from s' to s:
        * delete a (cost 1) + insert path s' -> s
        * read/substitute a to b along edge s' --b--> s1 (cost 0 if b==a else 1) + insert path s1 -> s
        * insert path s' -> s1 + edge s1 --b--> s2 (cost 0 if b==a else 1) + insert path s2 -> s.
    """
    INF = 1000000000
    dist: dict[tuple[str, str], int] = {}
    for u in states:
        for v in states:
            dist[(u, v)] = 0 if u == v else INF
    for (u, _), v in transitions.items():
        if dist[(u, v)] > 1:
            dist[(u, v)] = 1
    # Floyd-Warshall for exact shortest path (minimum insertions) between states
    for mid in states:
        for u in states:
            du = dist[(u, mid)]
            if du == INF:
                continue
            for v in states:
                cand = du + dist[(mid, v)]
                if cand < dist[(u, v)]:
                    dist[(u, v)] = cand

    m_char: dict[tuple[str, str, str], int] = {}
    for u in states:
        for v in states:
            for a in alphabet:
                # Option 1: delete a (cost 1) and insert shortest path u -> v
                best = 1 + dist[(u, v)]
                # Option 2: insert path u -> s1, then consume a (0 if label==a else 1) on s1 -> s2,
                # then insert path s2 -> v
                for (s1, b), s2 in transitions.items():
                    d1 = dist[(u, s1)]
                    d2 = dist[(s2, v)]
                    if d1 == INF or d2 == INF:
                        continue
                    sub_cost = 0 if b == a else 1
                    cand = d1 + sub_cost + d2
                    if cand < best:
                        best = cand
                m_char[(u, v, a)] = best
    return dist, m_char


def exact_ed_word_to_dfa(
    word: str,
    states: tuple[str, ...],
    init_state: str,
    accept_states: set[str],
    dist_eps: dict[tuple[str, str], int],
    m_char: dict[tuple[str, str, str], int],
) -> int:
    """Exact edit distance ed(word, L(DFA)) via Claim 3.3 recurrence d^s_{wa} = min_{s'} (d^{s'}_w + m(s, s', a))."""
    INF = 1000000000
    dp = {s: dist_eps[(init_state, s)] for s in states}
    for ch in word:
        nxt = {}
        for s in states:
            best = INF
            for s_prev in states:
                d_prev = dp[s_prev]
                if d_prev == INF:
                    continue
                cand = d_prev + m_char[(s_prev, s, ch)]
                if cand < best:
                    best = cand
            nxt[s] = best
        dp = nxt
    ans = INF
    for f in accept_states:
        if dp[f] < ans:
            ans = dp[f]
    return ans


def build_dfa_astar_bstar():
    """Fixed 3-state complete DFA for a*b* over {a, b}."""
    alphabet = ("a", "b")
    states = ("q0", "q1", "qdead")
    trans = {
        ("q0", "a"): "q0",
        ("q0", "b"): "q1",
        ("q1", "b"): "q1",
        ("q1", "a"): "qdead",
        ("qdead", "a"): "qdead",
        ("qdead", "b"): "qdead",
    }
    assert len(trans) == len(states) * len(alphabet)
    dist_eps, m_char = dfa_edit_distance_table(alphabet, states, trans)
    return alphabet, states, "q0", {"q0", "q1"}, dist_eps, m_char


def build_dfa_01star_astar_bstar():
    """Fixed 4-state complete DFA for {0,1}*a*b* over {0, 1, a, b}."""
    alphabet = ("0", "1", "a", "b")
    states = ("q0", "q1", "q2", "qdead")
    trans = {
        ("q0", "0"): "q0",
        ("q0", "1"): "q0",
        ("q0", "a"): "q1",
        ("q0", "b"): "q2",
        ("q1", "a"): "q1",
        ("q1", "b"): "q2",
        ("q1", "0"): "qdead",
        ("q1", "1"): "qdead",
        ("q2", "b"): "q2",
        ("q2", "0"): "qdead",
        ("q2", "1"): "qdead",
        ("q2", "a"): "qdead",
        ("qdead", "0"): "qdead",
        ("qdead", "1"): "qdead",
        ("qdead", "a"): "qdead",
        ("qdead", "b"): "qdead",
    }
    assert len(trans) == len(states) * len(alphabet)
    dist_eps, m_char = dfa_edit_distance_table(alphabet, states, trans)
    return alphabet, states, "q0", {"q0", "q1", "q2"}, dist_eps, m_char


# ---------------------------------------------------------------------------
# Test 1: Independent verification of Lemma 1 on [0..25]^2
# ---------------------------------------------------------------------------
def verify_lemma1() -> None:
    _, states, init, acc, dist_eps, m_char = build_dfa_astar_bstar()
    count = 0
    for A in range(26):
        for B in range(26):
            w = ("b" * B) + ("a" * A)
            got = exact_ed_word_to_dfa(w, states, init, acc, dist_eps, m_char)
            want = A if A < B else B
            assert got == want, f"Lemma 1 mismatch at A={A}, B={B}: {got} vs {want}"
            count += 1
    print(f"TEST 1 (Lemma 1 exact DP on [0..25]^2): checked={count} pairs OK")


# ---------------------------------------------------------------------------
# Test 2: Exact simulation of Lemma 3 binary-counter gadget for c in [0..127]
# ---------------------------------------------------------------------------
def verify_lemma3() -> None:
    L = 6
    # Transition rules on stack top Z_r (rightmost symbol is top of stack)
    for c in range(128):
        stack = ["BOT"] + list(enc_counter("Z", c))
        steps = 0
        while stack[-1] != "BOT":
            top = stack.pop()
            assert top[0] == "Z"
            r = int(top[1:])
            assert 0 <= r <= L
            for s in range(r - 1, -1, -1):
                stack.append(f"Z{s}")
            steps += 1
        assert steps == c and stack == ["BOT"]
    print("TEST 2 (Lemma 3 binary-counter gadget): checked=128 values (c=0..127) OK")


# ---------------------------------------------------------------------------
# Exact PDA / DPDA enumeration under Section 2.1 semantics (top = rightmost)
# ---------------------------------------------------------------------------
def enumerate_pda_language(
    alphabet: tuple[str, ...],
    gamma: tuple[str, ...],
    states: tuple[str, ...],
    init_states: tuple[str, ...],
    delta: dict[tuple[str, str, str], list[tuple[str, tuple[str, ...]]]],
    accept_states: set[str],
    trap_states: set[str],
) -> set[str]:
    """Exhaustively enumerate all accepted words of an acyclic-language epsilon-free PDA."""
    # Verify every transition obeys Section 2.1 domain strictly
    state_set = set(states)
    alpha_set = set(alphabet)
    gamma_bot = set(gamma) | {"BOT"}
    for (q, sym, top), outs in delta.items():
        assert q in state_set
        assert sym in alpha_set
        assert top in gamma_bot
        for q_next, push in outs:
            assert q_next in state_set
            for g in push:
                assert g in gamma

    accepted: set[str] = set()
    # DFS over configurations (q, stack_tuple, word_str) avoiding explicit non-accepting trap states
    stack_work: list[tuple[str, tuple[str, ...], str]] = [
        (q0, (), "") for q0 in init_states
    ]
    while stack_work:
        q, st, w = stack_work.pop()
        if q in accept_states and len(st) == 0:
            accepted.add(w)
        top = "BOT" if len(st) == 0 else st[-1]
        base = () if len(st) == 0 else st[:-1]
        for sym in alphabet:
            for q_next, push in delta.get((q, sym, top), []):
                if q_next in trap_states:
                    continue
                stack_work.append((q_next, base + push, w + sym))
    return accepted


# ---------------------------------------------------------------------------
# Theorem 1 construction: epsilon-free PDA -> fixed 3-state DFA a*b*
# ---------------------------------------------------------------------------
def build_theorem1_pda(weights: tuple[int, ...]):
    m = len(weights)
    total = sum(weights)
    is_even, T = exact_half(total)
    alphabet = ("a", "b")
    if not is_even:
        # Constant-size PDA accepting {epsilon}, threshold 0
        states = ("q0", "qdead")
        gamma = ()
        delta: dict[tuple[str, str, str], list[tuple[str, tuple[str, ...]]]] = {}
        for q in states:
            for sym in alphabet:
                delta[(q, sym, "BOT")] = [("qdead", ())]
        return alphabet, gamma, states, ("q0",), delta, {"q0"}, {"qdead"}, 0, True

    L = 0
    for c in weights:
        _, bmax = binary_bits_and_max_bit(c)
        if bmax > L:
            L = bmax
    A_syms = tuple(f"A{r}" for r in range(L + 1))
    B_syms = tuple(f"B{r}" for r in range(L + 1))
    M_syms = tuple(f"M{j}" for j in range(1, m + 1))
    gamma = A_syms + B_syms + M_syms
    states = tuple(f"q{j}" for j in range(1, m + 2)) + ("qB", "qA")
    delta = {}

    def add_tr(q: str, sym: str, top: str, qn: str, push: tuple[str, ...]) -> None:
        key = (q, sym, top)
        if key not in delta:
            delta[key] = []
        delta[key].append((qn, push))

    # 1. Choice steps
    tops = ("BOT",) + A_syms
    for j in range(1, m + 1):
        cj = weights[j - 1]
        enc_b = enc_counter("B", cj)
        enc_a = enc_counter("A", cj)
        for top in tops:
            keep = () if top == "BOT" else (top,)
            # Branch j in I (b-count)
            add_tr(f"q{j}", "b", top, "qB", keep + ("A0", "A0", f"M{j}") + enc_b)
            # Branch j not in I (a-count)
            add_tr(f"q{j}", "b", top, "qB", keep + ("A0", "A0") + enc_a + (f"M{j}",))

    # 2. b-emission at qB
    add_tr("qB", "b", "B0", "qB", ())
    for r in range(1, L + 1):
        add_tr("qB", "b", f"B{r}", "qB", tuple(f"B{s}" for s in range(r - 1, -1, -1)))
    for j in range(1, m + 1):
        add_tr("qB", "b", f"M{j}", f"q{j + 1}", ())

    # 3. Switch at q_{m+1} and a-emission at qA
    for src in (f"q{m + 1}", "qA"):
        add_tr(src, "a", "A0", "qA", ())
        for r in range(1, L + 1):
            add_tr(src, "a", f"A{r}", "qA", tuple(f"A{s}" for s in range(r - 1, -1, -1)))

    # Verify exact size formulas, distinctness, and push-length bound <= L + 5 from PROOF.md Section 4
    num_trans = sum(len(v) for v in delta.values())
    assert len(states) == m + 3
    assert len(gamma) == 2 * L + m + 2
    assert num_trans == (2 * m + 3) * L + 5 * m + 3
    for outs in delta.values():
        assert len(outs) == len(set(outs)), "duplicate transition in Theorem 1 PDA"
        for _, push in outs:
            assert len(push) <= L + 5, f"push length {len(push)} > L+5={L+5}"

    threshold = 2 * m + T - 1
    return alphabet, gamma, states, ("q1",), delta, {"qA"}, set(), threshold, False


# ---------------------------------------------------------------------------
# Theorem 2 construction: complete total epsilon-free DPDA -> fixed 4-state DFA
# ---------------------------------------------------------------------------
def build_theorem2_dpda(weights: tuple[int, ...]):
    m = len(weights)
    total = sum(weights)
    is_even, T = exact_half(total)
    alphabet = ("0", "1", "a", "b")
    if not is_even:
        states = ("q0", "qdead")
        gamma = ()
        delta: dict[tuple[str, str, str], list[tuple[str, tuple[str, ...]]]] = {}
        for q in states:
            for sym in alphabet:
                delta[(q, sym, "BOT")] = [("qdead", ())]
        return alphabet, gamma, states, ("q0",), delta, {"q0"}, {"qdead"}, 0, True

    K = 2 * (m + 1)
    scaled = tuple(K * c for c in weights)
    T_prime = K * T
    L_prime = 0
    for c in scaled:
        _, bmax = binary_bits_and_max_bit(c)
        if bmax > L_prime:
            L_prime = bmax

    A_syms = tuple(f"A{r}" for r in range(L_prime + 1))
    B_syms = tuple(f"B{r}" for r in range(L_prime + 1))
    M_syms = tuple(f"M{j}" for j in range(1, m + 1))
    gamma = A_syms + B_syms + M_syms
    states = tuple(f"q{j}" for j in range(1, m + 2)) + ("qB", "qA", "qdead")
    delta_fn: dict[tuple[str, str, str], tuple[str, tuple[str, ...]]] = {}

    # 1. Choice steps
    tops = ("BOT",) + A_syms
    for j in range(1, m + 1):
        cj = scaled[j - 1]
        enc_b = enc_counter("B", cj)
        enc_a = enc_counter("A", cj)
        for top in tops:
            keep = () if top == "BOT" else (top,)
            delta_fn[(f"q{j}", "1", top)] = ("qB", keep + ("A0", f"M{j}") + enc_b)
            delta_fn[(f"q{j}", "0", top)] = ("qB", keep + ("A0",) + enc_a + (f"M{j}",))

    # 2. b-emission at qB
    delta_fn[("qB", "b", "B0")] = ("qB", ())
    for r in range(1, L_prime + 1):
        delta_fn[("qB", "b", f"B{r}")] = ("qB", tuple(f"B{s}" for s in range(r - 1, -1, -1)))
    for j in range(1, m + 1):
        delta_fn[("qB", "b", f"M{j}")] = (f"q{j + 1}", ())

    # 3. a-phase at q_{m+1} and qA
    for src in (f"q{m + 1}", "qA"):
        delta_fn[(src, "a", "A0")] = ("qA", ())
        for r in range(1, L_prime + 1):
            delta_fn[(src, "a", f"A{r}")] = ("qA", tuple(f"A{s}" for s in range(r - 1, -1, -1)))

    # 4. Trap completion for total transition function
    gamma_bot = ("BOT",) + gamma
    delta: dict[tuple[str, str, str], list[tuple[str, tuple[str, ...]]]] = {}
    for q in states:
        for sym in alphabet:
            for top in gamma_bot:
                out = delta_fn.get((q, sym, top), ("qdead", ()))
                delta[(q, sym, top)] = [out]

    # Verify strict determinism (total function), exact size formulas, and push bound <= L' + 3
    assert len(states) == m + 4
    assert len(gamma_bot) == 2 * L_prime + m + 3
    assert len(delta) == 4 * (m + 4) * (2 * L_prime + m + 3)
    for outs in delta.values():
        assert len(outs) == 1
        assert len(outs[0][1]) <= L_prime + 3, f"push length {len(outs[0][1])} > L'+3={L_prime+3}"

    threshold = m + T_prime - 1
    return alphabet, gamma, states, ("q1",), delta, {"qA"}, {"qdead"}, threshold, False


# ---------------------------------------------------------------------------
# Brute-force Partition ground truth (for small test instances)
# ---------------------------------------------------------------------------
def partition_has_solution(weights: tuple[int, ...]) -> bool:
    total = sum(weights)
    is_even, target = exact_half(total)
    if not is_even:
        return False
    reachable = {0}
    for c in weights:
        nxt = set(reachable)
        for s in reachable:
            nxt.add(s + c)
        reachable = nxt
    return target in reachable


def subset_masks(m: int) -> list[tuple[int, ...]]:
    res: list[tuple[int, ...]] = [()]
    for _ in range(m):
        nxt: list[tuple[int, ...]] = []
        for t in res:
            nxt.append(t + (0,))
            nxt.append(t + (1,))
        res = nxt
    return res


def verify_theorems1_and_2() -> None:
    dfa1 = build_dfa_astar_bstar()
    dfa2 = build_dfa_01star_astar_bstar()

    instances: list[tuple[int, ...]] = [
        (2,),             # m=1, even sum, NO Partition
        (1, 2),           # odd sum, NO Partition
        (1, 1),           # YES Partition
        (1, 3),           # NO Partition
        (1, 2, 3),        # YES Partition
        (1, 2, 5),        # NO Partition
        (2, 2, 2),        # NO Partition (duplicates)
        (2, 3, 5),        # YES Partition
        (1, 3, 4, 6),     # YES Partition (1+6=3+4=7)
        (1, 2, 4, 9),     # NO Partition (sum=16, max subset < 8 is 7)
    ]

    for weights in instances:
        m = len(weights)
        part_yes = partition_has_solution(weights)
        co_part_yes = not part_yes

        # --- Theorem 1 (PDA -> a*b*) ---
        a1, g1, q1, s1, d1, f1, tr1, t1, odd1 = build_theorem1_pda(weights)
        lang1 = enumerate_pda_language(a1, g1, q1, s1, d1, f1, tr1)
        if odd1:
            assert lang1 == {""}
        else:
            expected1 = set()
            for bits in subset_masks(m):
                b_cnt = 2 * m + sum(weights[j] for j in range(m) if bits[j] == 1)
                a_cnt = 2 * m + sum(weights[j] for j in range(m) if bits[j] == 0)
                expected1.add(("b" * b_cnt) + ("a" * a_cnt))
            assert lang1 == expected1, f"Thm1 language mismatch on {weights}"

        max_ed1 = 0
        for w in lang1:
            ed_w = exact_ed_word_to_dfa(w, dfa1[1], dfa1[2], dfa1[3], dfa1[4], dfa1[5])
            if ed_w > max_ed1:
                max_ed1 = ed_w
        ted1_yes = max_ed1 <= t1
        assert ted1_yes == co_part_yes, (
            f"Thm1 reduction failed on {weights}: max_ed1={max_ed1}, t1={t1}, co_part={co_part_yes}"
        )

        # --- Theorem 2 (complete total DPDA -> {0,1}*a*b*) ---
        a2, g2, q2, s2, d2, f2, tr2, t2, odd2 = build_theorem2_dpda(weights)
        lang2 = enumerate_pda_language(a2, g2, q2, s2, d2, f2, tr2)
        if odd2:
            assert lang2 == {""}
        else:
            K = 2 * (m + 1)
            expected2 = set()
            for bits in subset_masks(m):
                parts = []
                for j in range(m):
                    if bits[j] == 1:
                        parts.append("1" + ("b" * (1 + K * weights[j])))
                    else:
                        parts.append("0b")
                a_cnt = m + sum(K * weights[j] for j in range(m) if bits[j] == 0)
                parts.append("a" * a_cnt)
                expected2.add("".join(parts))
            assert lang2 == expected2, f"Thm2 language mismatch on {weights}"

        max_ed2 = 0
        for w in lang2:
            ed_w = exact_ed_word_to_dfa(w, dfa2[1], dfa2[2], dfa2[3], dfa2[4], dfa2[5])
            if not odd2:
                # Verify Lemma 2 bounds directly on every generated word
                b_cnt = sum(1 for ch in w if ch == "b")
                a_cnt = sum(1 for ch in w if ch == "a")
                lo = a_cnt if a_cnt < b_cnt else b_cnt
                hi = b_cnt if b_cnt < a_cnt + m else a_cnt + m
                assert lo <= ed_w <= hi, f"Lemma 2 bound violated: {lo} <= {ed_w} <= {hi}"
            if ed_w > max_ed2:
                max_ed2 = ed_w
        ted2_yes = max_ed2 <= t2
        assert ted2_yes == co_part_yes, (
            f"Thm2 reduction failed on {weights}: max_ed2={max_ed2}, t2={t2}, co_part={co_part_yes}"
        )

        print(
            f"  instance={weights}: coPartition={co_part_yes} | "
            f"Thm1(PDA): |L|={len(lang1)} ed={max_ed1} <= t={t1} ({ted1_yes}) | "
            f"Thm2(DPDA): |L|={len(lang2)} ed={max_ed2} <= t={t2} ({ted2_yes})"
        )

    print(f"TEST 3 (Theorems 1 & 2 full PDA/DPDA + exact DP): checked={len(instances)} instances OK")


def main() -> None:
    ast_self_audit(__file__)
    print("AST_SELF_AUDIT: OK")
    verify_lemma1()
    verify_lemma3()
    verify_theorems1_and_2()
    print("PASS")


if __name__ == "__main__":
    main()
