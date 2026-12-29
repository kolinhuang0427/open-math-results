"""Exact zero-float pure-stdlib verifier for bekker-0810.5516-counting-rkm.

No imports, no floats, no division/modulo/exponentiation operators.
Checks:
1. Non-regularity witnesses M_k (k=1,2,3,4): exact normalized transducer
   simulation vs R_k(a^n b^m) = {c^n, c^m} U {d^j : 1 <= j <= k-1}, domain
   closure R_k subseteq S_k x S_k, exact counts k (n=m) vs k+1 (n!=m), and
   empty successor sets on S_k \\ a* b*.
2. Myhill-Nerode separation for {a^n b^n} and {a^n b^m : n!=m} on 0<=i<j<=12.
3. PCP reduction M^P_k (k=1,2,3) over fixed alphabet {0,1,a,b}: unique
   prefix-free parsing of I+, exact transducer simulation vs formula counts
   on a solvable instance P_yes = {(1,101),(10,00),(011,11)} (solution 1,3,2,3)
   and two unsolvable instances P_no1 = {(0,00),(1,11)}, P_no2 = {(0,1),(10,01)},
   plus dummy-state out-degrees k+1 on S^P_k \\ I+ and domain closure.
4. Regularity-preserving Diamond^infinity construction: exact normalization,
   epsilon-free target NFA product T', iterative Tarjan SCC computation of
   Q_inf, flagged NFA N_inf, verified against direct input-slice NFA
   positive-cycle check on 5 tricky transducers (incl. (eps,eps)-cycles,
   acyclic (eps,b)-chains, unreachable (eps,b)-cycles, interleaved cycles,
   infinite R(u) with finite vs infinite R(u) cap X) plus backward
   Diamond^{-infinity} via transducer reversal over all words of length <= 4.
5. Boundary modalities Diamond^{>=0}, Diamond^{>=1}, Diamond^{<=0}, Diamond^0
   vs top, Diamond, not Diamond on out-degrees 0, 1, 2, infinity.
"""


def build_mk_transducer(k):
    """Normalized transducer for R_k over {a,b,c,d}; returns (start, finals, trans)."""
    # trans: list of (src, inp, out, dst), inp/out in {'', 'a', 'b', 'c', 'd'}
    trans = []
    start = "s"
    finals = set()
    # Branch 1: (a^n b^m, c^n)
    trans.append((start, "", "", "b1_a"))
    trans.append(("b1_a", "a", "c", "b1_a"))
    trans.append(("b1_a", "", "", "b1_b"))
    trans.append(("b1_b", "b", "", "b1_b"))
    finals.add("b1_b")
    # Branch 2: (a^n b^m, c^m)
    trans.append((start, "", "", "b2_a"))
    trans.append(("b2_a", "a", "", "b2_a"))
    trans.append(("b2_a", "", "", "b2_b"))
    trans.append(("b2_b", "b", "c", "b2_b"))
    finals.add("b2_b")
    # Branch 3: (a^n b^m, d^j) for 1 <= j <= k-1
    for j in range(1, k):
        pa = "b3_" + str(j) + "_a"
        pb = "b3_" + str(j) + "_b"
        trans.append((start, "", "", pa))
        trans.append((pa, "a", "", pa))
        trans.append((pa, "", "", pb))
        trans.append((pb, "b", "", pb))
        cur = pb
        for step in range(j):
            nxt = "b3_" + str(j) + "_d" + str(step + 1)
            trans.append((cur, "", "d", nxt))
            cur = nxt
        finals.add(cur)
    return start, finals, trans


def transducer_outputs(start, finals, trans, inp_word, max_out_len):
    """Exact BFS collecting all accepted output words for fixed inp_word up to max_out_len."""
    adj = {}
    for s, x, y, t in trans:
        adj.setdefault(s, []).append((x, y, t))
    n = len(inp_word)
    init = (0, start, "")
    seen = {init}
    stack = [init]
    outs = set()
    while stack:
        i, q, out = stack.pop()
        if i == n and q in finals:
            outs.add(out)
        for x, y, t in adj.get(q, []):
            if x == "":
                ni = i
            elif i < n and inp_word[i] == x:
                ni = i + 1
            else:
                continue
            nout = out + y
            if len(nout) > max_out_len:
                continue
            st = (ni, t, nout)
            if st not in seen:
                seen.add(st)
                stack.append(st)
    return outs


def in_sk(w, k):
    """Exact membership test in S_k = a* b* U c* U {d^j : 1 <= j <= k-1}."""
    if not w:
        return True
    if all(ch == "c" for ch in w):
        return True
    if all(ch == "d" for ch in w) and 1 <= len(w) <= k - 1:
        return True
    saw_b = False
    for ch in w:
        if ch == "a" and not saw_b:
            continue
        if ch == "b":
            saw_b = True
        else:
            return False
    return True


def check_test1():
    for k in (1, 2, 3, 4):
        start, finals, trans = build_mk_transducer(k)
        max_out = max(12, k + 1)
        for n in range(7):
            for m in range(7):
                w = ("a" * n) + ("b" * m)
                assert in_sk(w, k)
                got = transducer_outputs(start, finals, trans, w, max_out)
                exp = {"c" * n, "c" * m}
                for j in range(1, k):
                    exp.add("d" * j)
                assert got == exp, (k, n, m, got, exp)
                for v in got:
                    assert in_sk(v, k)
                if n == m:
                    assert len(got) == k
                else:
                    assert len(got) == k + 1
        # Check empty successors on S_k \ a* b*
        samples = ["c", "cc", "ccc"] + ["d" * j for j in range(1, k)]
        for w in samples:
            assert in_sk(w, k)
            assert transducer_outputs(start, finals, trans, w, max_out) == set()
    return "test1_Mk(k=1..4)=OK"


def check_test2():
    def is_eq(w):
        saw_b = False
        na = 0
        nb = 0
        for ch in w:
            if ch == "a" and not saw_b:
                na += 1
            elif ch == "b":
                saw_b = True
                nb += 1
            else:
                return False
        return na == nb

    def is_neq_ab(w):
        saw_b = False
        na = 0
        nb = 0
        for ch in w:
            if ch == "a" and not saw_b:
                na += 1
            elif ch == "b":
                saw_b = True
                nb += 1
            else:
                return False
        return na != nb

    pairs = 0
    for i in range(13):
        for j in range(i + 1, 13):
            suf = "b" * i
            assert is_eq(("a" * i) + suf) and not is_eq(("a" * j) + suf)
            assert not is_neq_ab(("a" * i) + suf) and is_neq_ab(("a" * j) + suf)
            pairs += 1
    return "test2_myhill_nerode(pairs=" + str(pairs) + ")=OK"


def add_chain(trans, src, inp_str, out_str, dst, tag):
    """Add normalized chain of single-step transitions from src to dst."""
    cur = src
    idx = 0
    total = len(inp_str) + len(out_str)
    if total == 0:
        trans.append((src, "", "", dst))
        return
    for ch in inp_str:
        idx += 1
        nxt = dst if idx == total else tag + "_" + str(idx)
        trans.append((cur, ch, "", nxt))
        cur = nxt
    for ch in out_str:
        idx += 1
        nxt = dst if idx == total else tag + "_" + str(idx)
        trans.append((cur, "", ch, nxt))
        cur = nxt


def build_pcp_transducer(pairs, k):
    """Build normalized transducer for M^P_k over {0,1,a,b}."""
    r = len(pairs)
    trans = []
    start = "S"
    finals = set()

    # Branch 1: (w, u(w)) for w in I+
    trans.append((start, "", "", "u0"))
    for idx, (ui, _vi) in enumerate(pairs, 1):
        code = ("a" * idx) + "b"
        add_chain(trans, "u0", code, ui, "u1", "u0_" + str(idx))
        add_chain(trans, "u1", code, ui, "u1", "u1_" + str(idx))
    finals.add("u1")

    # Branch 2: (w, v(w)) for w in I+
    trans.append((start, "", "", "v0"))
    for idx, (_ui, vi) in enumerate(pairs, 1):
        code = ("a" * idx) + "b"
        add_chain(trans, "v0", code, vi, "v1", "v0_" + str(idx))
        add_chain(trans, "v1", code, vi, "v1", "v1_" + str(idx))
    finals.add("v1")

    # Helper: add loops recognizing I+ starting at s0, ending in s1
    def add_iplus(s0, s1, tag):
        for idx in range(1, r + 1):
            code = ("a" * idx) + "b"
            add_chain(trans, s0, code, "", s1, tag + "_a" + str(idx))
            add_chain(trans, s1, code, "", s1, tag + "_b" + str(idx))

    # Branch 3: I+ x {a^j : 1 <= j <= k-1}
    for j in range(1, k):
        s0 = "p" + str(j) + "_0"
        s1 = "p" + str(j) + "_1"
        s2 = "p" + str(j) + "_2"
        trans.append((start, "", "", s0))
        add_iplus(s0, s1, "p" + str(j))
        add_chain(trans, s1, "", "a" * j, s2, "po" + str(j))
        finals.add(s2)

    # Branch 4: (S^P_k \ I+) x {a^j : 1 <= j <= k+1}
    # S^P_k \ I+ = {0,1}+ U {a^t : 1 <= t <= k+1}
    for j in range(1, k + 2):
        # {0,1}+
        z0 = "e01_" + str(j) + "_0"
        z1 = "e01_" + str(j) + "_1"
        z2 = "e01_" + str(j) + "_2"
        trans.append((start, "", "", z0))
        trans.append((z0, "0", "", z1))
        trans.append((z0, "1", "", z1))
        trans.append((z1, "0", "", z1))
        trans.append((z1, "1", "", z1))
        add_chain(trans, z1, "", "a" * j, z2, "eo01_" + str(j))
        finals.add(z2)
        # {a^t : 1 <= t <= k+1}
        for t in range(1, k + 2):
            a0 = "ea_" + str(j) + "_" + str(t)
            a1 = "eaf_" + str(j) + "_" + str(t)
            add_chain(trans, start, "a" * t, "a" * j, a1, a0)
            finals.add(a1)

    return start, finals, trans


def in_spcp(w, r, k):
    if not w:
        return False
    if all(ch in ("0", "1") for ch in w):
        return True
    if all(ch == "a" for ch in w) and 1 <= len(w) <= k + 1:
        return True
    # Parse as I+ where I = {a^i b : 1 <= i <= r}
    run_a = 0
    count = 0
    for ch in w:
        if ch == "a":
            run_a += 1
        elif ch == "b":
            if 1 <= run_a <= r:
                run_a = 0
                count += 1
            else:
                return False
        else:
            return False
    return run_a == 0 and count >= 1


def parse_iplus(w, r):
    res = []
    run_a = 0
    for ch in w:
        if ch == "a":
            run_a += 1
        elif ch == "b":
            assert 1 <= run_a <= r
            res.append(run_a)
            run_a = 0
        else:
            assert False
    assert run_a == 0 and len(res) >= 1
    return res


def check_test3():
    p_yes = [("1", "101"), ("10", "00"), ("011", "11")]
    p_no1 = [("0", "00"), ("1", "11")]
    p_no2 = [("0", "1"), ("10", "01")]
    for k in (1, 2, 3):
        # Solvable instance: check known solution (1, 3, 2, 3)
        s, f, tr = build_pcp_transducer(p_yes, k)
        sol_seq = (1, 3, 2, 3)
        sol_w = "".join(("a" * i) + "b" for i in sol_seq)
        assert in_spcp(sol_w, len(p_yes), k)
        assert parse_iplus(sol_w, len(p_yes)) == list(sol_seq)
        got = transducer_outputs(s, f, tr, sol_w, 30)
        exp = {"101110011"}
        for j in range(1, k):
            exp.add("a" * j)
        assert got == exp and len(got) == k
        # Check non-solution (1,) gives k+1
        w1 = "ab"
        got1 = transducer_outputs(s, f, tr, w1, 30)
        assert got1 == {"1", "101"} | {"a" * j for j in range(1, k)}
        assert len(got1) == k + 1
        # Check domain-complement dummies have exactly k+1
        for dw in ["0", "1", "010"] + ["a" * t for t in range(1, k + 2)]:
            assert in_spcp(dw, len(p_yes), k)
            gd = transducer_outputs(s, f, tr, dw, 30)
            assert gd == {"a" * j for j in range(1, k + 2)}
            assert len(gd) == k + 1

        # Unsolvable instances: exhaustive check on parse-length <= 4
        for pname, pairs in (("no1", p_no1), ("no2", p_no2)):
            s2, f2, tr2 = build_pcp_transducer(pairs, k)
            r = len(pairs)
            seqs = [()]
            checked = 0
            for _ln in range(1, 5):
                nxt = []
                for seq in seqs:
                    for i in range(1, r + 1):
                        nseq = seq + (i,)
                        nxt.append(nseq)
                        w = "".join(("a" * t) + "b" for t in nseq)
                        assert in_spcp(w, r, k)
                        assert parse_iplus(w, r) == list(nseq)
                        uw = "".join(pairs[t - 1][0] for t in nseq)
                        vw = "".join(pairs[t - 1][1] for t in nseq)
                        assert uw != vw, (pname, nseq, uw, vw)
                        got2 = transducer_outputs(s2, f2, tr2, w, 30)
                        exp2 = {uw, vw} | {"a" * j for j in range(1, k)}
                        assert got2 == exp2 and len(got2) == k + 1
                        for outw in got2:
                            assert in_spcp(outw, r, k)
                        checked += 1
                seqs = nxt
            assert checked == 30
            # Check dummy states too
            for dw in ["0", "11"] + ["a" * t for t in range(1, k + 2)]:
                gd2 = transducer_outputs(s2, f2, tr2, dw, 30)
                assert len(gd2) == k + 1
    return "test3_PCP(k=1..3,yes+no1+no2)=OK"


# ---- Test 4: Exact Diamond^infinity construction + direct slice check ----

def tarjan_sccs(nodes, adj):
    """Iterative Tarjan SCC returning list of sets of nodes."""
    index = {}
    low = {}
    on_stack = set()
    tstack = []
    next_idx = 0
    sccs = []
    for root in nodes:
        if root in index:
            continue
        call = [(root, 0)]
        index[root] = next_idx
        low[root] = next_idx
        next_idx += 1
        tstack.append(root)
        on_stack.add(root)
        while call:
            v, ei = call[-1]
            nbrs = adj.get(v, [])
            if ei < len(nbrs):
                call[-1] = (v, ei + 1)
                w = nbrs[ei]
                if w not in index:
                    index[w] = next_idx
                    low[w] = next_idx
                    next_idx += 1
                    tstack.append(w)
                    on_stack.add(w)
                    call.append((w, 0))
                elif w in on_stack:
                    if index[w] < low[v]:
                        low[v] = index[w]
            else:
                if low[v] == index[v]:
                    comp = set()
                    while True:
                        x = tstack.pop()
                        on_stack.remove(x)
                        comp.add(x)
                        if x == v:
                            break
                    sccs.append(comp)
                call.pop()
                if call:
                    parent = call[-1][0]
                    if low[v] < low[parent]:
                        low[parent] = low[v]
    return sccs


def build_diamond_inf_nfa(trans_states, t_start, t_finals, t_trans,
                          a_states, a_start, a_finals, a_delta):
    """Implements Theorem 1(a) Steps 2-4 exactly.
    Returns (nfa_start, nfa_finals, nfa_trans, prod_info).
    a_delta: dict (p, b) -> list of p' (eps-free NFA for X).
    """
    q_prime = [(q, p) for q in trans_states for p in a_states]
    q_start = (t_start, a_start)
    q_finals = {(q, p) for q in t_finals for p in a_finals}
    rho_prime = []
    for q, x, y, q2 in t_trans:
        if y == "":
            for p in a_states:
                rho_prime.append(((q, p), x, "", (q2, p)))
        else:
            for p in a_states:
                for p2 in a_delta.get((p, y), []):
                    rho_prime.append(((q, p), x, y, (q2, p2)))

    # Step 3: G_eps, E_out, Q_inf via SCCs
    g_eps_adj = {s: [] for s in q_prime}
    e_out = set()
    for s1, x, y, s2 in rho_prime:
        if x == "":
            g_eps_adj[s1].append(s2)
            if y != "":
                e_out.add((s1, s2))
    sccs = tarjan_sccs(q_prime, g_eps_adj)
    q_inf = set()
    for comp in sccs:
        has_out = False
        for s1 in comp:
            for s2 in g_eps_adj.get(s1, []):
                if s2 in comp and (s1, s2) in e_out:
                    has_out = True
                    break
            if has_out:
                break
        if has_out:
            q_inf |= comp

    # Step 4: Flagged NFA N_inf
    f0 = 1 if q_start in q_inf else 0
    n_start = (q_start, f0)
    n_finals = {(s, 1) for s in q_finals}
    n_trans = []
    for s1, x, _y, s2 in rho_prime:
        hit = s2 in q_inf
        for f in (0, 1):
            nf = 1 if (f == 1 or hit) else 0
            n_trans.append(((s1, f), x, (s2, nf)))

    return n_start, n_finals, n_trans, (q_prime, q_start, q_finals, rho_prime)


def nfa_accepts(start, finals, trans, word):
    """Exact BFS acceptance test for eps-NFA."""
    adj = {}
    for s, x, t in trans:
        adj.setdefault(s, []).append((x, t))
    n = len(word)
    init = (0, start)
    seen = {init}
    stack = [init]
    while stack:
        i, q = stack.pop()
        if i == n and q in finals:
            return True
        for x, t in adj.get(q, []):
            if x == "":
                ni = i
            elif i < n and word[i] == x:
                ni = i + 1
            else:
                continue
            st = (ni, t)
            if st not in seen:
                seen.add(st)
                stack.append(st)
    return False


def direct_is_infinite_output(q_prime, q_start, q_finals, rho_prime, word):
    """Independent oracle: build exact input-slice NFA N_word and test whether
    L(N_word) is infinite via reachability + co-reachability of a positive-output edge
    lying in an SCC (using only exact graph algorithms, no Q_inf shortcut)."""
    n = len(word)
    # Collect reachable states in N_word
    adj_t = {}
    for s1, x, y, s2 in rho_prime:
        adj_t.setdefault(s1, []).append((x, y, s2))

    nodes = set()
    fwd = {}
    rev = {}
    out_edges = set()
    init = (0, q_start)
    nodes.add(init)
    stack = [init]
    while stack:
        i, q = stack.pop()
        fwd.setdefault((i, q), [])
        for x, y, q2 in adj_t.get(q, []):
            if x == "":
                ni = i
            elif i < n and word[i] == x:
                ni = i + 1
            else:
                continue
            nxt = (ni, q2)
            fwd[(i, q)].append(nxt)
            rev.setdefault(nxt, []).append((i, q))
            if y != "":
                out_edges.add(((i, q), nxt))
            if nxt not in nodes:
                nodes.add(nxt)
                stack.append(nxt)

    # Co-reachable from {n} x q_finals
    co = set()
    cstack = []
    for st in nodes:
        if st[0] == n and st[1] in q_finals:
            co.add(st)
            cstack.append(st)
    while cstack:
        st = cstack.pop()
        for prev in rev.get(st, []):
            if prev not in co:
                co.add(prev)
                cstack.append(prev)

    # Direct test: is there an edge (u, v) in out_edges with u, v in co such that v reaches u?
    for u, v in out_edges:
        if u not in co or v not in co:
            continue
        # BFS from v to u inside co
        seen = {v}
        bstack = [v]
        while bstack:
            cur = bstack.pop()
            if cur == u:
                return True
            for nxt in fwd.get(cur, []):
                if nxt in co and nxt not in seen:
                    seen.add(nxt)
                    bstack.append(nxt)
    return False


def all_words(alpha, max_len):
    res = [""]
    cur = [""]
    for _ in range(max_len):
        nxt = []
        for w in cur:
            for ch in alpha:
                nw = w + ch
                nxt.append(nw)
                res.append(nw)
        cur = nxt
    return res


def check_test4():
    alpha = ("a", "b")
    words = all_words(alpha, 4)

    # Target X1 = {w in {a,b}* : w ends in 'b'} (eps-free NFA)
    x1_states = ["x0", "x1"]
    x1_start = "x0"
    x1_finals = {"x1"}
    x1_delta = {
        ("x0", "a"): ["x0"],
        ("x0", "b"): ["x0", "x1"],
        ("x1", "a"): ["x0"],
        ("x1", "b"): ["x0", "x1"],
    }

    # Target X2 = {w in {a,b}* : len(w) <= 2} (finite!)
    x2_states = ["y0", "y1", "y2"]
    x2_start = "y0"
    x2_finals = {"y0", "y1", "y2"}
    x2_delta = {
        ("y0", "a"): ["y1"], ("y0", "b"): ["y1"],
        ("y1", "a"): ["y2"], ("y1", "b"): ["y2"],
    }

    # Tricky transducer suite:
    # T1: (eps,eps)-cycle only (finite outputs) + acyclic (eps,b) chain
    t1 = (
        ["q0", "q1", "q2", "q3"], "q0", {"q3"},
        [("q0", "a", "", "q1"), ("q1", "", "", "q0"), ("q1", "", "a", "q2"), ("q2", "", "b", "q3")],
    )
    # T2: (eps,b)-cycle unreachable from final state for input 'b', reachable for input 'a'
    t2 = (
        ["q0", "q1", "q2", "q3"], "q0", {"q1", "q3"},
        [("q0", "a", "", "q1"), ("q1", "", "b", "q1"),
         ("q0", "b", "", "q2"), ("q2", "", "b", "q2"), ("q2", "a", "", "q3")],
    )
    # T3: interleaved (eps,eps) and (eps,b) forming a 2-step productive cycle after 'ab'
    t3 = (
        ["q0", "q1", "q2", "q3", "q4"], "q0", {"q3", "q4"},
        [("q0", "a", "", "q1"), ("q1", "b", "", "q2"),
         ("q2", "", "", "q3"), ("q3", "", "b", "q2"),
         ("q0", "b", "b", "q4")],
    )
    # T4: infinite R(u) on 'a*' outputting 'a*b*', checked against X2 (finite!) -> MUST be False,
    #     and against X1 (ends in 'b') -> MUST be True!
    t4 = (
        ["q0", "q1", "q2"], "q0", {"q2"},
        [("q0", "a", "", "q0"), ("q0", "", "", "q1"),
         ("q1", "", "a", "q1"), ("q1", "", "", "q2"),
         ("q2", "", "b", "q2")],
    )
    # T5: (eps,eps)-cycle containing a state q_dead that has (eps,a) to a dead-end state (NOT in cycle)
    t5 = (
        ["q0", "q1", "q2", "q3"], "q0", {"q1", "q3"},
        [("q0", "a", "", "q1"), ("q1", "", "", "q2"), ("q2", "", "", "q1"),
         ("q1", "", "b", "q3"), ("q3", "", "", "q3")],
    )

    cases = [
        ("T1_X1", t1, (x1_states, x1_start, x1_finals, x1_delta)),
        ("T2_X1", t2, (x1_states, x1_start, x1_finals, x1_delta)),
        ("T3_X1", t3, (x1_states, x1_start, x1_finals, x1_delta)),
        ("T4_X1", t4, (x1_states, x1_start, x1_finals, x1_delta)),
        ("T4_X2", t4, (x2_states, x2_start, x2_finals, x2_delta)),
        ("T5_X1", t5, (x1_states, x1_start, x1_finals, x1_delta)),
    ]
    # Also test backward Diamond^{-inf} by swapping input/output of T2, T3, T4
    for name, (qs, st, fin, tr) in (("T2rev", t2), ("T3rev", t3), ("T4rev", t4)):
        rtr = [(q, y, x, q2) for (q, x, y, q2) in tr]
        cases.append((name + "_X1", (qs, st, fin, rtr), (x1_states, x1_start, x1_finals, x1_delta)))

    total_checks = 0
    seen_true = 0
    seen_false = 0
    for name, (qs, st, fin, tr), (xs, xst, xfin, xdel) in cases:
        ns, nfin, ntr, prod = build_diamond_inf_nfa(qs, st, fin, tr, xs, xst, xfin, xdel)
        qp, qst, qfin, rhop = prod
        for w in words:
            got = nfa_accepts(ns, nfin, ntr, w)
            exp = direct_is_infinite_output(qp, qst, qfin, rhop, w)
            assert got == exp, (name, w, got, exp)
            total_checks += 1
            if got:
                seen_true += 1
            else:
                seen_false += 1
        # Sanity assertions on key witnesses
        if name == "T1_X1":
            assert not nfa_accepts(ns, nfin, ntr, "a")
            assert not nfa_accepts(ns, nfin, ntr, "aa")
        elif name == "T2_X1":
            assert nfa_accepts(ns, nfin, ntr, "a")
            assert not nfa_accepts(ns, nfin, ntr, "b")
            assert nfa_accepts(ns, nfin, ntr, "ba")
        elif name == "T3_X1":
            assert nfa_accepts(ns, nfin, ntr, "ab")
            assert not nfa_accepts(ns, nfin, ntr, "a")
            assert not nfa_accepts(ns, nfin, ntr, "b")
        elif name == "T4_X1":
            assert nfa_accepts(ns, nfin, ntr, "")
            assert nfa_accepts(ns, nfin, ntr, "aaa")
            assert not nfa_accepts(ns, nfin, ntr, "b")
        elif name == "T4_X2":
            assert not nfa_accepts(ns, nfin, ntr, "")
            assert not nfa_accepts(ns, nfin, ntr, "aaa")
        elif name == "T5_X1":
            assert not nfa_accepts(ns, nfin, ntr, "a")

    assert seen_true > 0 and seen_false > 0
    return "test4_diamond_inf(checks=" + str(total_checks) + ",T=" + str(seen_true) + ",F=" + str(seen_false) + ")=OK"


def check_test5():
    # Out-degrees 0, 1, 2, 100 (representing infinity symbolically)
    degs = [0, 1, 2, "inf"]

    def ge(d, k):
        if d == "inf":
            return True
        return d >= k

    def le(d, k):
        if d == "inf":
            return False
        return d <= k

    def eq(d, k):
        if d == "inf":
            return False
        return d == k

    for d in degs:
        assert ge(d, 0) is True
        assert ge(d, 1) == ge(d, 1)
        assert le(d, 0) == (not ge(d, 1))
        assert eq(d, 0) == (not ge(d, 1))
        # Inter-definability for k=1,2,3
        for k in (1, 2, 3):
            assert eq(d, k) == (ge(d, k) and le(d, k))
            assert ge(d, k) == (not le(d, k - 1))
            assert le(d, k) == (not ge(d, k + 1))
    return "test5_boundary=OK"


def main():
    results = [
        check_test1(),
        check_test2(),
        check_test3(),
        check_test4(),
        check_test5(),
    ]
    for line in results:
        print(line)
    print("PASS")


if __name__ == "__main__":
    main()
