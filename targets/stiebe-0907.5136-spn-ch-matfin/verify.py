"""Exact zero-float verifier for Stiebe-Turaev (arXiv:0907.5136) sPN^{[lambda]}_{ch} = MAT_fin.

Verifies both:
- Section 2 construction compile_mat_to_spn_ch (no special gamma_lambda chain;
  uniform across non-erasing sPN_ch and erasing sPN^lambda_ch), and
- Section 3 Corollary compile_uniform_cap_1 (constant strong capacity kappa == 1
  on all places in P union Q).

Uses general multiset markings on Q (without enforcing kappa|_Q during transition
selection) to independently confirm structural 1-safety sum_{q in Q} mu(q) <= 1.
"""

from collections import Counter, deque
from itertools import permutations, product


def compile_mat_to_spn_ch(V, Sigma, S, matrices, K, erasing=False):
    """Compile finite-index matrix grammar (V, Sigma, S, matrices) to an h-PN controlled grammar."""
    V = set(V)
    Sigma = set(Sigma)
    assert V.isdisjoint(Sigma)
    assert len(matrices) >= 1
    if not erasing:
        for m in matrices:
            for lhs, rhs in m:
                assert lhs in V and len(rhs) >= 1

    V_hat = {A: f"hat_{A}" for A in sorted(V)}
    all_V_prime = set(V) | set(V_hat.values())
    chains = []  # list of list of (lhs, rhs_tuple)
    h_map = {A: A for A in V}
    for A, hA in V_hat.items():
        h_map[hA] = A

    mode_id = 0

    def enum_modes(rules):
        nonlocal mode_id
        ell = len(rules)
        assert ell >= 1

        def dfs(j, H_prev, choices):
            nonlocal mode_id
            if j == ell:
                wid = mode_id
                mode_id += 1
                X = choices[0][0]
                L0 = f"L_{wid}_0"
                all_V_prime.add(L0)
                h_map[L0] = X
                seq = [(V_hat[X], (L0,))]
                curr = L0
                H_curr = X
                for step_idx, tag in enumerate(choices[1:], start=1):
                    A_j, alpha_j = rules[step_idx - 1]
                    kind = tag[0]
                    if kind == "plain":
                        Tj = f"T_{wid}_{step_idx}"
                        all_V_prime.add(Tj)
                        h_map[Tj] = A_j
                        seq.append((A_j, (Tj,)))
                        seq.append((Tj, alpha_j))
                    elif kind == "marked":
                        pos = tag[1]
                        Y = alpha_j[pos]
                        Tj = f"T_{wid}_{step_idx}"
                        Lj = f"L_{wid}_{step_idx}"
                        all_V_prime.add(Tj)
                        all_V_prime.add(Lj)
                        h_map[Tj] = A_j
                        h_map[Lj] = Y
                        new_rhs = alpha_j[:pos] + (Lj,) + alpha_j[pos + 1 :]
                        seq.append((curr, (Tj,)))
                        seq.append((Tj, new_rhs))
                        curr = Lj
                        H_curr = Y
                    elif kind == "handoff":
                        Z = tag[1]
                        Lj = f"L_{wid}_{step_idx}"
                        all_V_prime.add(Lj)
                        h_map[Lj] = Z
                        seq.append((Z, (Lj,)))
                        seq.append((curr, alpha_j))
                        curr = Lj
                        H_curr = Z
                    elif kind == "term":
                        seq.append((curr, alpha_j))
                        curr = None
                        H_curr = None
                    else:
                        raise AssertionError(kind)
                if curr is not None:
                    seq.append((curr, (V_hat[H_curr],)))
                chains.append(seq)
                return

            A_j, alpha_j = rules[j]
            # 1. plain
            dfs(j + 1, H_prev, choices + [("plain",)])
            # 2. marked / handoff / term (if lock sits on A_j)
            if H_prev == A_j:
                nt_positions = [idx for idx, sym in enumerate(alpha_j) if sym in V]
                if nt_positions:
                    for pos in nt_positions:
                        dfs(j + 1, alpha_j[pos], choices + [("marked", pos)])
                else:
                    for Z in sorted(V):
                        dfs(j + 1, Z, choices + [("handoff", Z)])
                    if j == ell - 1:
                        dfs(j + 1, None, choices + [("term",)])

        for X in sorted(V):
            dfs(0, X, [(X,)])

    for m in matrices:
        enum_modes(m)

    return _validate_and_pack(V, Sigma, V_hat[S], all_V_prime, chains, K, erasing, uniform_cap1=False, h_map=h_map)


def compile_uniform_cap_1(V, Sigma, S, matrices, K, erasing=False):
    """Compile Section 3 Corollary: uniform strong capacity kappa == 1 on all of P union Q."""
    base = compile_mat_to_spn_ch(V, Sigma, S, matrices, K, erasing=erasing)
    V_set = set(V)
    Sigma_set = set(Sigma)
    V_hat = {A: f"hat_{A}" for A in sorted(V_set)}
    V_copies = {A: tuple(f"{A}#{c}" for c in range(1, K + 1)) for A in sorted(V_set)}
    all_V_prime = set(V_hat.values())
    for copies in V_copies.values():
        all_V_prime.update(copies)

    exp_chains = []
    exp_id = 0

    def expand_rule_choices(lhs, rhs):
        """Yield all valid copy-indexed (lhs', rhs') where duplicate plain A in rhs get distinct copies."""
        lhs_opts = V_copies[lhs] if lhs in V_set else (lhs,)
        # Group RHS positions by plain nonterminal A in V_set
        pos_by_A = {}
        for idx, sym in enumerate(rhs):
            if sym in V_set:
                pos_by_A.setdefault(sym, []).append(idx)
        for A, poses in pos_by_A.items():
            if len(poses) > K:
                return  # Unusable in index <= K derivations -> 0 expansions
        ordered_As = sorted(pos_by_A.keys())
        perm_lists = [list(permutations(V_copies[A], len(pos_by_A[A]))) for A in ordered_As]
        for l_sym in lhs_opts:
            for combo in product(*perm_lists):
                rhs_list = list(rhs)
                for A, chosen in zip(ordered_As, combo):
                    for pos, c_sym in zip(pos_by_A[A], chosen):
                        rhs_list[pos] = c_sym
                yield l_sym, tuple(rhs_list)

    for seq in base["chains"]:
        # Collect auxiliary symbols (L_*, T_*) local to this chain
        aux_syms = sorted(
            {
                sym
                for lhs, rhs in seq
                for sym in ((lhs,) + rhs)
                if sym not in V_set and sym not in Sigma_set and sym not in V_hat.values()
            }
        )
        per_step_opts = [list(expand_rule_choices(lhs, rhs)) for lhs, rhs in seq]
        if any(len(opts) == 0 for opts in per_step_opts):
            continue
        for step_combo in product(*per_step_opts):
            eid = exp_id
            exp_id += 1
            rename = {sym: f"{sym}_e{eid}" for sym in aux_syms}
            all_V_prime.update(rename.values())
            new_seq = []
            for lhs, rhs in step_combo:
                nl = rename.get(lhs, lhs)
                nr = tuple(rename.get(s, s) for s in rhs)
                new_seq.append((nl, nr))
            exp_chains.append(new_seq)

    return _validate_and_pack(
        V_set, Sigma_set, V_hat[S], all_V_prime, exp_chains, K, erasing, uniform_cap1=True, h_map=None
    )


def _validate_and_pack(V, Sigma, S_prime, all_V_prime, chains, K, erasing, uniform_cap1, h_map):
    rules_seen = set()
    Q = []
    T = []
    assert len(chains) >= 1
    for cid, seq in enumerate(chains):
        assert len(seq) >= 2
        for s_idx, (lhs, rhs) in enumerate(seq):
            assert lhs in all_V_prime
            if not erasing:
                assert len(rhs) >= 1
            for sym in rhs:
                assert sym in all_V_prime or sym in Sigma
            # Zero self-loop arcs (lhs not in rhs)
            assert lhs not in rhs, (cid, s_idx, lhs, rhs)
            rule = (lhs, rhs)
            assert rule not in rules_seen, f"Duplicate rule {rule}"
            rules_seen.add(rule)
            T.append((cid, s_idx, rule))
            if s_idx + 1 < len(seq):
                Q.append((cid, s_idx))

    if uniform_cap1:
        kappa = {p: 1 for p in all_V_prime}
    else:
        kappa = {p: (K if p in V else 1) for p in all_V_prime}
    for q in Q:
        kappa[q] = 1

    return {
        "V": V,
        "Sigma": Sigma,
        "S_prime": S_prime,
        "V_prime": all_V_prime,
        "chains": chains,
        "Q": set(Q),
        "T": T,
        "kappa": kappa,
        "h_map": h_map,
        "K": K,
        "uniform_cap1": uniform_cap1,
    }


def bfs_spn_ch_language(net, max_len):
    """Exact BFS over ALL reachable sentential forms & general multiset Q-markings.

    Does NOT enforce kappa|_Q during transition firing so we independently prove
    structural 1-safety (sum_{q in Q} mu(q) <= 1) across every reachable state.
    """
    V_prime = net["V_prime"]
    chains = net["chains"]
    kappa = net["kappa"]
    S_prime = net["S_prime"]

    # State: (sentential_form_tuple, q_multiset_sorted_tuple_of_(q, count))
    start = ((S_prime,), ())
    visited = {start}
    dq = deque([start])
    lang = set()
    max_q_sum = 0
    max_p_tok = 0

    trans = []
    for cid, seq in enumerate(chains):
        for s_idx, (lhs, rhs) in enumerate(seq):
            in_q = (cid, s_idx - 1) if s_idx > 0 else None
            out_q = (cid, s_idx) if s_idx + 1 < len(seq) else None
            trans.append((lhs, rhs, in_q, out_q))

    while dq:
        sf, q_items = dq.popleft()
        q_counts = dict(q_items)
        nt_counts = Counter(sym for sym in sf if sym in V_prime)

        # Verify strong capacities on P and structural 1-safety on Q
        for sym, cnt in nt_counts.items():
            assert cnt <= kappa[sym], (sym, cnt, kappa[sym], sf)
            if cnt > max_p_tok:
                max_p_tok = cnt
        q_sum = sum(q_counts.values())
        if q_sum > max_q_sum:
            max_q_sum = q_sum
        assert q_sum <= 1, (sf, q_counts)

        if not nt_counts and q_sum == 0:
            lang.add("".join(sf))
            continue

        for lhs, rhs, in_q, out_q in trans:
            if in_q is not None and q_counts.get(in_q, 0) < 1:
                continue
            if nt_counts[lhs] == 0:
                continue
            new_len = len(sf) - 1 + len(rhs)
            if new_len > max_len:
                continue
            # Check strong capacity on P (post-marking)
            ok = True
            delta = Counter(sym for sym in rhs if sym in V_prime)
            delta[lhs] -= 1
            for sym, d in delta.items():
                if nt_counts[sym] + d > kappa[sym]:
                    ok = False
                    break
            if not ok:
                continue
            # Update Q multiset WITHOUT clamping (to detect any violation of sum(Q) <= 1)
            nq = dict(q_counts)
            if in_q is not None:
                if nq[in_q] == 1:
                    del nq[in_q]
                else:
                    nq[in_q] -= 1
            if out_q is not None:
                nq[out_q] = nq.get(out_q, 0) + 1
            nq_items = tuple(sorted(nq.items()))

            for pos, sym in enumerate(sf):
                if sym == lhs:
                    sf2 = sf[:pos] + rhs + sf[pos + 1 :]
                    nxt = (sf2, nq_items)
                    if nxt not in visited:
                        visited.add(nxt)
                        dq.append(nxt)

    return lang, len(visited), max_q_sum, max_p_tok


def bfs_matrix_language(V, Sigma, S, matrices, K, max_len, slack=0):
    """Independent ground-truth BFS for index-<=K matrix grammar derivations."""
    V = set(V)
    start = (S,)
    visited = {start}
    dq = deque([start])
    lang = set()

    while dq:
        sf = dq.popleft()
        nt_cnt = sum(1 for sym in sf if sym in V)
        assert nt_cnt <= K
        if nt_cnt == 0:
            if len(sf) <= max_len:
                lang.add("".join(sf))
            continue
        for mat in matrices:
            cur_set = {sf}
            for lhs, rhs in mat:
                nxt_set = set()
                for form in cur_set:
                    for pos, sym in enumerate(form):
                        if sym == lhs:
                            f2 = form[:pos] + rhs + form[pos + 1 :]
                            if len(f2) <= max_len + slack and sum(1 for s in f2 if s in V) <= K:
                                nxt_set.add(f2)
                cur_set = nxt_set
                if not cur_set:
                    break
            for form in cur_set:
                if form not in visited:
                    visited.add(form)
                    dq.append(form)
    return lang


def verify_case(name, V, Sigma, S, matrices, K, expected_lang, max_len, erasing=False, slack=0, check_cap1=False):
    # Cross-check expected_lang against independent matrix BFS when expected_lang is None
    if expected_lang is None:
        expected_lang = bfs_matrix_language(V, Sigma, S, matrices, K, max_len, slack=slack)
    net = compile_mat_to_spn_ch(V, Sigma, S, matrices, K, erasing=erasing)
    got_lang, nstates, max_q, max_p = bfs_spn_ch_language(net, max_len + slack)
    got_trunc = {w for w in got_lang if len(w) <= max_len}
    exp_trunc = {w for w in expected_lang if len(w) <= max_len}
    assert got_trunc == exp_trunc, f"{name} mismatch:\n  extra={sorted(got_trunc - exp_trunc)}\n  miss={sorted(exp_trunc - got_trunc)}"
    assert max_q <= 1
    msg = (
        f"PASS: {name} | |chains|={len(net['chains'])}, |R'|={len(net['T'])}, |Q|={len(net['Q'])}, "
        f"reachable={nstates}, max_q={max_q}, max_p={max_p}, |L<={max_len}|={len(got_trunc)}"
    )
    if check_cap1:
        net1 = compile_uniform_cap_1(V, Sigma, S, matrices, K, erasing=erasing)
        got1, nstates1, max_q1, max_p1 = bfs_spn_ch_language(net1, max_len + slack)
        got1_trunc = {w for w in got1 if len(w) <= max_len}
        assert got1_trunc == exp_trunc, f"{name} [cap=1] mismatch"
        assert max_q1 <= 1 and max_p1 <= 1
        msg += f" | CAP1(|chains|={len(net1['chains'])}, states={nstates1}, max_p={max_p1}, max_q={max_q1})=OK"
    print(msg)


def main():
    # 1. L1 = {a^n b^n c^n : n >= 1}, index 3, non-erasing
    verify_case(
        "L1: a^n b^n c^n (non-erasing)",
        V={"S", "A", "B", "C"},
        Sigma={"a", "b", "c"},
        S="S",
        matrices=[
            [("S", ("A", "B", "C"))],
            [("A", ("a", "A")), ("B", ("b", "B")), ("C", ("c", "C"))],
            [("A", ("a",)), ("B", ("b",)), ("C", ("c",))],
        ],
        K=3,
        expected_lang={"a" * n + "b" * n + "c" * n for n in range(1, 5)},
        max_len=12,
    )

    # 2. L2 = {a^n b^n c^n d^n : n >= 1}, index 4, non-erasing
    verify_case(
        "L2: a^n b^n c^n d^n (non-erasing)",
        V={"S", "A", "B", "C", "D"},
        Sigma={"a", "b", "c", "d"},
        S="S",
        matrices=[
            [("S", ("A", "B", "C", "D"))],
            [("A", ("a", "A")), ("B", ("b", "B")), ("C", ("c", "C")), ("D", ("d", "D"))],
            [("A", ("a",)), ("B", ("b",)), ("C", ("c",)), ("D", ("d",))],
        ],
        K=4,
        expected_lang={"a" * n + "b" * n + "c" * n + "d" * n for n in range(1, 4)},
        max_len=12,
    )

    # 3. L3 = {ww : w in {a, b}^+}, index 2, non-erasing, repeated rules & handoff + Section 3 cap=1
    verify_case(
        "L3: ww over {a,b}+ (non-erasing)",
        V={"S", "A", "B"},
        Sigma={"a", "b"},
        S="S",
        matrices=[
            [("S", ("A", "B"))],
            [("A", ("a", "A")), ("B", ("a", "B"))],
            [("A", ("b", "A")), ("B", ("b", "B"))],
            [("A", ("a",)), ("B", ("a",))],
            [("A", ("b",)), ("B", ("b",))],
        ],
        K=2,
        expected_lang={"".join(w) + "".join(w) for r in range(1, 4) for w in product("ab", repeat=r)},
        max_len=6,
        check_cap1=True,
    )

    # 4. L4 = {a^n b^n c^n : n >= 0}, erasing sPN^lambda_ch, index 3 (derives "" WITHOUT gamma_lambda!)
    verify_case(
        "L4: a^n b^n c^n (erasing, n>=0, no gamma_lambda)",
        V={"S", "A", "B", "C"},
        Sigma={"a", "b", "c"},
        S="S",
        matrices=[
            [("S", ("A", "B", "C"))],
            [("A", ("a", "A")), ("B", ("b", "B")), ("C", ("c", "C"))],
            [("A", ()), ("B", ()), ("C", ())],
        ],
        K=3,
        expected_lang={"a" * n + "b" * n + "c" * n for n in range(0, 4)},
        max_len=9,
        erasing=True,
        slack=3,
    )

    # 5. L5 = a^* via {(S -> aS), (S -> lambda)}, erasing index 1 (regression test for B1!)
    verify_case(
        "L5: a^* erasing B1-regression (K=1)",
        V={"S"},
        Sigma={"a"},
        S="S",
        matrices=[
            [("S", ("a", "S"))],
            [("S", ())],
        ],
        K=1,
        expected_lang={"a" * n for n in range(0, 6)},
        max_len=5,
        erasing=True,
        slack=1,
        check_cap1=True,
    )

    # 6. L6: adversarial duplicate A in RHS (S -> AA) + identity (A -> A) + handoff(Z=A), K=2 + Section 3 cap=1
    verify_case(
        "L6: dup-RHS + identity + handoff(Z=A) (K=2)",
        V={"S", "A"},
        Sigma={"a", "b"},
        S="S",
        matrices=[
            [("S", ("A", "A"))],
            [("A", ("A",)), ("A", ("a", "A"))],
            [("A", ("a",)), ("A", ("b",))],
        ],
        K=2,
        expected_lang=None,
        max_len=5,
        check_cap1=True,
    )

    # 7. L7: non-nonterminal-bounded dead-end rule (S -> XXXX, 3 plain X > K=2) + Section 3 cap=1
    verify_case(
        "L7: dead-end S->XXXX (> K=2)",
        V={"S", "X", "Y"},
        Sigma={"a", "b"},
        S="S",
        matrices=[
            [("S", ("X", "X", "X", "X"))],
            [("X", ("a", "X"))],
            [("S", ("a", "Y"))],
            [("Y", ("b", "Y"))],
            [("Y", ("b",))],
        ],
        K=2,
        expected_lang={"a" + "b" * n for n in range(1, 6)},
        max_len=6,
        check_cap1=True,
    )

    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
