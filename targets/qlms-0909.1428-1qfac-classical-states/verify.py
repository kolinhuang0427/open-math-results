"""Exact-arithmetic, zero-float, zero-division verification for
targets/qlms-0909.1428-1qfac-classical-states/PROOF.md.
"""


def reachable_states(trans, start=0):
    seen = {start}
    stack = [start]
    while stack:
        u = stack.pop()
        for v in trans[u]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return seen


def is_minimal_dfa(trans, accepts, start=0):
    n = len(trans)
    if len(reachable_states(trans, start)) != n:
        return False
    dist = set()
    for i in range(n):
        for j in range(i + 1, n):
            if (i in accepts) != (j in accepts):
                dist.add((i, j))
    alpha = len(trans[0])
    changed = True
    while changed:
        changed = False
        for i in range(n):
            for j in range(i + 1, n):
                if (i, j) in dist:
                    continue
                for c in range(alpha):
                    a, b = trans[i][c], trans[j][c]
                    if a == b:
                        continue
                    if a > b:
                        a, b = b, a
                    if (a, b) in dist:
                        dist.add((i, j))
                        changed = True
                        break
    return len(dist) * 2 == n * (n - 1)


def reach_matrix(trans):
    k = len(trans)
    reach = []
    for u in range(k):
        reach.append(reachable_states(trans, u))
    return reach


def compute_qs(trans_l, trans_d, q0=0, s0=0):
    k = len(trans_d)
    qs = [set() for _ in range(k)]
    qs[s0].add(q0)
    stack = [(s0, q0)]
    alpha = len(trans_l[0])
    while stack:
        s, q = stack.pop()
        for c in range(alpha):
            ns = trans_d[s][c]
            nq = trans_l[q][c]
            if nq not in qs[ns]:
                qs[ns].add(nq)
                stack.append((ns, nq))
    return qs


def check_condition_d(trans_l, trans_d, q0=0, s0=0):
    k = len(trans_d)
    alpha = len(trans_l[0])
    reach = reach_matrix(trans_d)
    qs = compute_qs(trans_l, trans_d, q0, s0)
    for s in range(k):
        if s not in reach[s0]:
            continue
        for c in range(alpha):
            ns = trans_d[s][c]
            if s in reach[ns]:
                imgs = {trans_l[q][c] for q in qs[s]}
                if len(imgs) != len(qs[s]):
                    return False
    return True


def exists_semi_automaton_d(trans_l, k, q0=0):
    alpha = len(trans_l[0])
    t = [[0 for _ in range(alpha)] for _ in range(k)]
    total = k * alpha

    def bt(idx, max_used):
        if idx == total:
            return [row[:] for row in t] if check_condition_d(trans_l, t, q0, 0) else None
        s = 0
        rem = idx
        while rem >= alpha:
            rem -= alpha
            s += 1
        c = rem
        if s > max_used:
            t[s][c] = 0
            return bt(idx + 1, max_used)
        limit = max_used + 2
        if limit > k:
            limit = k
        for ns in range(limit):
            t[s][c] = ns
            res = bt(idx + 1, ns if ns > max_used else max_used)
            if res is not None:
                return res
        return None

    return bt(0, 0)


def step_word(trans, state, word):
    cur = state
    for c in word:
        cur = trans[cur][c]
    return cur


def self_reachable_states(trans_l):
    """For a minimal complete DFA, state q is L-self-reachable iff there is a
    nonempty word w with delta_L^*(q, w) = q."""
    n = len(trans_l)
    alpha = len(trans_l[0])
    sr = set()
    for q in range(n):
        seen = set()
        stack = [trans_l[q][c] for c in range(alpha)]
        while stack:
            u = stack.pop()
            if u == q:
                sr.add(q)
                break
            if u not in seen:
                seen.add(u)
                for c in range(alpha):
                    stack.append(trans_l[u][c])
    return sr


def compute_cl(trans_l, word, q0=0):
    sr = self_reachable_states(trans_l)
    cur = q0
    flags = [cur in sr]
    for c in word:
        cur = trans_l[cur][c]
        flags.append(cur in sr)
    # Count runs: each False contributes 1; each maximal run of True contributes 1.
    score = 0
    in_true_run = False
    for f in flags:
        if not f:
            score += 1
            in_true_run = False
        elif not in_true_run:
            score += 1
            in_true_run = True
    return score


def verify_involution_construction(trans_l, accepts, trans_d, q0=0, s0=0):
    """Explicitly builds and verifies Theorem 2's (d) => (b) involution-based
    exact 0-error 1QFAC for the 2-SCC case (such as D_1 for L(h, p))."""
    n = len(trans_l)
    k = len(trans_d)
    alpha = len(trans_l[0])
    reach = reach_matrix(trans_d)
    qs = compute_qs(trans_l, trans_d, q0, s0)
    assert check_condition_d(trans_l, trans_d, q0, s0)

    # Compute SCCs of reachable subgraph and verify topological order.
    r_nodes = sorted(reach[s0])
    sccs = []
    assigned = {}
    for u in r_nodes:
        if u in assigned:
            continue
        comp = sorted([v for v in r_nodes if v in reach[u] and u in reach[v]])
        cid = len(sccs)
        sccs.append(comp)
        for v in comp:
            assigned[v] = cid
    # Topological sort of SCC DAG (small k, Kahn's algorithm).
    num_scc = len(sccs)
    edges = [set() for _ in range(num_scc)]
    indeg = [0 for _ in range(num_scc)]
    for u in r_nodes:
        cu = assigned[u]
        for c in range(alpha):
            cv = assigned[trans_d[u][c]]
            if cu != cv and cv not in edges[cu]:
                edges[cu].add(cv)
                indeg[cv] += 1
    order = []
    queue = [i for i in range(num_scc) if indeg[i] == 0]
    while queue:
        ci = queue.pop(0)
        order.append(ci)
        for cj in sorted(edges[ci]):
            indeg[cj] -= 1
            if indeg[cj] == 0:
                queue.append(cj)
    assert len(order) == num_scc
    scc_rank = {old: new for new, old in enumerate(order)}
    assert scc_rank[assigned[s0]] == 0

    # Build explicit permutation unitaries on Q x (Q u {bot})^{r-1}.
    # Represent bot as integer n.
    bot = n
    anc_len = num_scc - 1
    assert anc_len <= 1, "exhaustive basis simulator expects r <= 2"

    def build_pair_involution(c):
        # Returns dict mapping (q, h) -> (q', h') on Q x (Q u {bot})
        perm = {}
        mapped_d = set()
        for q in range(n):
            nq = trans_l[q][c]
            perm[(q, bot)] = (nq, q)
            perm[(nq, q)] = (q, bot)
            mapped_d.add((nq, q))
        for q1 in range(n):
            for q2 in range(n):
                if (q1, q2) not in mapped_d:
                    perm[(q1, q2)] = (q1, q2)
        # Verify involution and bijection
        expected_size = n * (n + 1)
        assert len(perm) == expected_size
        assert len(set(perm.values())) == expected_size
        for key, val in perm.items():
            assert perm[val] == key
        return perm

    unitary = {}
    for s in r_nodes:
        rs = scc_rank[assigned[s]]
        for c in range(alpha):
            ns = trans_d[s][c]
            rns = scc_rank[assigned[ns]]
            assert rs <= rns
            if rs == rns:
                src = sorted(qs[s])
                dst = sorted(qs[ns])
                assert len(src) == len(dst)
                pi = {}
                used_dst = set()
                for q in src:
                    nq = trans_l[q][c]
                    assert nq not in used_dst
                    pi[q] = nq
                    used_dst.add(nq)
                rem_src = [q for q in range(n) if q not in pi]
                rem_dst = [q for q in range(n) if q not in used_dst]
                assert len(rem_src) == len(rem_dst)
                for q, nq in zip(rem_src, rem_dst):
                    pi[q] = nq
                assert len(set(pi.values())) == n
                unitary[(s, c)] = ("intra", pi)
            else:
                assert rs == 0 and rns == 1
                unitary[(s, c)] = ("cross", build_pair_involution(c))

    # Exhaustively simulate all words of length <= 9 (for binary alphabet)
    init_anc = (bot,) * anc_len

    def dfs(depth, s, q_dfa, q_qm, anc):
        # Accept iff q_qm in accepts; must match q_dfa in accepts exactly.
        assert q_qm == q_dfa
        assert (q_qm in accepts) == (q_dfa in accepts)
        if depth == 9:
            return
        for c in range(alpha):
            ns = trans_d[s][c]
            nq_dfa = trans_l[q_dfa][c]
            kind, data = unitary[(s, c)]
            if kind == "intra":
                nq_qm = data[q_qm]
                nanc = anc
            else:
                nq_qm, nh = data[(q_qm, anc[0])]
                nanc = (nh,)
            dfs(depth + 1, ns, nq_dfa, nq_qm, nanc)

    dfs(0, s0, q0, q0, init_anc)
    return n * ((n + 1) ** anc_len)


def make_ln(n):
    trans = [[i + 1] if i < n - 1 else [n - 1] for i in range(n)]
    return trans, {n - 2}


def make_lhp_d1(h):
    # States 0..h+1 are q_i, h+2 is q_r
    r = h + 2
    d1 = []
    for i in range(h + 3):
        if i == 0:
            d1.append([1, 0])
        elif i == 1:
            d1.append([1, 2])
        elif 2 <= i <= h:
            d1.append([i + 1, r])
        elif i == h + 1:
            d1.append([0, r])
        else:
            d1.append([r, r])
    return d1


def make_lhp_d2(h, p):
    d1 = make_lhp_d1(h)
    r1 = h + 2
    r2 = (h + 2) * p
    trans = []
    for i in range(h + 2):
        for j in range(p):
            row = []
            for c in (0, 1):
                ni = d1[i][c]
                row.append(r2 if ni == r1 else ni * p + (j + 1) % p)
            trans.append(row)
    trans.append([r2, r2])
    return trans, {0}


def verify_thm1():
    for n in range(2, 7):
        trans, accepts = make_ln(n)
        assert is_minimal_dfa(trans, accepts), f"L_{n} not minimal"
        for k in range(1, n):
            assert exists_semi_automaton_d(trans, k) is None, f"L_{n} found k={k}"
        assert check_condition_d(trans, trans), f"L_{n} failed k={n}"
        # Check Corollary 3: C_L(a^{n-1}) == n
        assert compute_cl(trans, [0] * (n - 1)) == n
    print("THM1_AND_COR3_LN PASS (n=2..6)")


def verify_cor4_case_analysis():
    # Verify analytical collision witnesses for ALL 0 <= i < j <= h+2
    # across h = 1..4 and p = 1..5.
    for h in range(1, 5):
        for p in range(1, 6):
            d2, acc = make_lhp_d2(h, p)
            r = (h + 2) * p
            w = [0, 1] + [0] * (h - 1) + [1]
            assert len(w) == h + 2
            # Verify prefix states q^(t)
            for t in range(h + 2):
                assert step_word(d2, 0, w[:t]) == t * p + (t % p)
            assert step_word(d2, 0, w) == r

            for i in range(h + 2):
                qi = i * p + (i % p)
                for j in range(i + 1, h + 3):
                    u = w[i:j]
                    qj = r if j == h + 2 else j * p + (j % p)
                    assert step_word(d2, qi, u) == qj
                    if j == h + 2:
                        # Case 1
                        assert qi != r
                        assert step_word(d2, qi, u) == r == step_word(d2, r, u)
                    elif i == 0 and j == 1:
                        # Case 2
                        q_alt = step_word(d2, 0, u * p)
                        assert q_alt == p
                        assert 0 != q_alt
                        assert step_word(d2, 0, u) == step_word(d2, q_alt, u)
                    elif i == 0 and 2 <= j <= h:
                        # Case 3
                        assert step_word(d2, qj, u) == r
                        assert qj != r
                        assert step_word(d2, qj, u) == r == step_word(d2, r, u)
                    elif i == 0 and j == h + 1 and h >= 2:
                        # Case 4a
                        q_alt = step_word(d2, qj, u * (2 * p - 1))
                        assert q_alt == p
                        assert 0 != q_alt
                        assert step_word(d2, 0, u) == step_word(d2, q_alt, u)
                    elif i == 1 and 2 <= j <= h + 1:
                        # Case 5
                        assert step_word(d2, qj, u) == r
                        assert qj != r
                        assert step_word(d2, qj, u) == r == step_word(d2, r, u)
                    elif 2 <= i < j <= h + 1:
                        # Case 6
                        d = j - i
                        t = 0
                        while i + (t + 1) * d <= h + 2:
                            t += 1
                        k = i + t * d
                        assert 2 <= k <= h + 2 and k + d >= h + 3
                        qp = step_word(d2, qi, u * t)
                        expected_i = k if k <= h + 1 else 0
                        assert qp == expected_i * p + (k % p)
                        assert expected_i != 1
                        qpp = step_word(d2, qp, u * p)
                        assert qpp == p + (k % p)
                        assert qp != qpp
                        assert step_word(d2, qp, u) == step_word(d2, qpp, u)
                    else:
                        # Case 4b: h == 1, i == 0, j == 2
                        assert h == 1 and i == 0 and j == 2
                        q00 = 0
                        q11 = p + (1 % p)
                        q01 = 1 % p
                        for d30 in (0, 1, 2):
                            if d30 == 2:
                                # s3 -0-> s3
                                q_alt = step_word(d2, q01, [0] * p)
                                assert q_alt == q11 and q01 != q_alt
                                assert step_word(d2, q01, [0]) == step_word(d2, q_alt, [0])
                            elif d30 == 1:
                                # s3 -0-> s1 -1-> s0 -1-> s3
                                assert q01 != r
                                assert step_word(d2, q01, [0, 1, 1]) == r == step_word(d2, r, [0, 1, 1])
                            else:
                                # s3 -0-> s0
                                for d31 in (0, 1, 2):
                                    if d31 == 0:
                                        qa = step_word(d2, q00, [1, 1])
                                        qb = step_word(d2, q00, [1, 0])
                                        assert qa == 2 % p and qb == p + (2 % p) and qa != qb
                                        assert step_word(d2, qa, [0]) == step_word(d2, qb, [0])
                                    elif d31 == 1:
                                        assert q11 != r
                                        assert step_word(d2, q11, [1, 1, 1]) == r == step_word(d2, r, [1, 1, 1])
                                    else:
                                        # s3 -1-> s3, 2p-2 >= 0
                                        q_alt = step_word(d2, q01, [1] * (2 * p - 2) + [0])
                                        assert q_alt == p and q00 != q_alt
                                        assert step_word(d2, q00, [0]) == step_word(d2, q_alt, [0])
    print("COR4_CASE_ANALYSIS PASS (h=1..4, p=1..5)")


def verify_cor4():
    for h, p in [(1, 1), (1, 2), (1, 3), (1, 5), (2, 2), (2, 3), (3, 2), (3, 3), (4, 2)]:
        d2, acc = make_lhp_d2(h, p)
        assert len(d2) == (h + 2) * p + 1
        assert is_minimal_dfa(d2, acc), f"L({h},{p}) not minimal"
        d1 = make_lhp_d1(h)
        assert check_condition_d(d2, d1), f"D1 failed for L({h},{p})"
        # Every state is L-self-reachable, so C_L(x) == 1 for every x!
        assert len(self_reachable_states(d2)) == len(d2)

    # Exhaustive non-existence of k <= h + 2 for small (h, p)
    for h, p in [(1, 1), (1, 2), (1, 3), (2, 1), (2, 2)]:
        d2, _ = make_lhp_d2(h, p)
        assert exists_semi_automaton_d(d2, h + 2) is None, f"Unexpected k={h+2} for L({h},{p})"

    # Explicit Theorem 2 (d) => (b) exact 0-error simulation for L(1, 2) (k=4, d=56)
    d2_12, acc_12 = make_lhp_d2(1, 2)
    d1_1 = make_lhp_d1(1)
    dim = verify_involution_construction(d2_12, acc_12, d1_1)
    assert dim == 7 * 8
    verify_cor4_case_analysis()
    print(f"COR4_LHP PASS (exhaustive + exact 0-error simulation k=4, d={dim} on L(1,2) len<=9)")


def all_partitions(items):
    if not items:
        yield []
        return
    first = items[0]
    for rest in all_partitions(items[1:]):
        for idx in range(len(rest)):
            yield rest[:idx] + [[first] + rest[idx]] + rest[idx + 1:]
        yield [[first]] + rest


def verify_prop5():
    trans_l = [
        [3, 1],
        [2, 0],
        [1, 1],
        [0, 2],
    ]
    accepts = {0}
    assert is_minimal_dfa(trans_l, accepts)

    # Check all 14 proper partitions of {0, 1, 2, 3}: none is a loop-injective congruence quotient.
    proper_count = 0
    for part in all_partitions([0, 1, 2, 3]):
        if len(part) == 4:
            continue
        proper_count += 1
        block_of = {}
        for bid, block in enumerate(part):
            for q in block:
                block_of[q] = bid
        # Congruence check
        is_cong = True
        t_q = []
        for block in part:
            rep = block[0]
            row = []
            for c in (0, 1):
                img = block_of[trans_l[rep][c]]
                for q in block[1:]:
                    if block_of[trans_l[q][c]] != img:
                        is_cong = False
                row.append(img)
            t_q.append(row)
        if is_cong:
            assert not check_condition_d(trans_l, t_q, q0=0, s0=block_of[0]), (
                f"Proper congruence quotient passed: {part}"
            )
    assert proper_count == 14

    # Check no 2-state semi-automaton satisfies (d)
    assert exists_semi_automaton_d(trans_l, 1) is None
    assert exists_semi_automaton_d(trans_l, 2) is None

    # Check explicit 3-state overlapping semi-automaton
    trans_d = [
        [1, 0],
        [0, 2],
        [2, 0],
    ]
    qs = compute_qs(trans_l, trans_d)
    assert [sorted(x) for x in qs] == [[0, 1], [2, 3], [1, 2]]
    assert check_condition_d(trans_l, trans_d)

    # Explicit (k=3, d=2) exact 0-error 1QFAC with only I and X gates
    # Basis mapping: s0: 0->|0>, 1->|1>; s1: 2->|0>, 3->|1>; s2: 1->|0>, 2->|1>
    u_is_x = [
        [1, 1],  # s0: (0: X, 1: X)
        [1, 0],  # s1: (0: X, 1: I)
        [1, 0],  # s2: (0: X, 1: I)
    ]
    # Accepting projector: P_{s0, a} = |0><0|, P_{s1, a} = O, P_{s2, a} = O
    def acc_prob_basis(s, q_bit):
        return 1 if (s == 0 and q_bit == 0) else 0

    words_checked = 0

    def dfs(depth, s, q_bit, q_dfa):
        nonlocal words_checked
        expected = 1 if q_dfa in accepts else 0
        assert acc_prob_basis(s, q_bit) == expected
        words_checked += 1
        if depth == 9:
            return
        for c in (0, 1):
            ns = trans_d[s][c]
            nq_bit = q_bit ^ u_is_x[s][c]
            nq_dfa = trans_l[q_dfa][c]
            dfs(depth + 1, ns, nq_bit, nq_dfa)

    dfs(0, 0, 0, 0)
    assert words_checked == 1023
    print(f"PROP5 PASS (14/14 proper partitions rejected, k_min=3 < k_quot=4, 1QFAC k=3 d=2 checked on {words_checked} words)")


def main():
    verify_thm1()
    verify_cor4()
    verify_prop5()
    print("PASS")


if __name__ == "__main__":
    main()
