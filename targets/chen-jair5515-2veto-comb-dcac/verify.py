"""Exact pure-integer verifier for t-Veto-Comb-DCAC in FPT(n).

Verifies:
1. AST self-audit (imports only ast and sys; zero floats/complex/div/mod/pow/shifts/bitwise).
2. Iterated Erdos-Szekeres threshold recurrence L_1 = 2t + 1, L_i = (L_{i-1} - 1)^2 + 1
   and closed form L_n = (2t)^(2^(n-1)) + 1, plus overflow-free early-exit threshold check.
3. Exact Erdos-Szekeres DP witness extractor for common monotone chains of length 2t + 1
   (exhaustive over all 5! = 120 second orders at t=1, n=2, plus t=2, n=2 |U|=17,
   t=2, n=3 |U|=257, t=3, n=2 |U|=37, t=1, n=3 |U|=17).
4. Full FPT algorithm for t-Veto-Comb-DCAC (non-unique winner) with explicit witness
   checking on every YES answer, cross-checked against 2^|A| brute force on targeted
   edge cases (incl. paper's 5-voter bundle witness, n=0, |C|<=t, k=0, A_0!=empty,
   Subcases 1/2a/2b) and 300 deterministic random instances.
5. Bonus remarks: unique-winner destructive control R(E') != {d} cross-checked on
   100 deterministic random instances, and non-reflexive kappa with image deduplication
   cross-checked on 40 deterministic random instances.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    allowed_bin = (ast.Add, ast.Sub, ast.Mult)
    allowed_un = (ast.Not, ast.USub)
    forbidden_calls = {
        "eval", "exec", "compile", "__import__", "float", "complex", "round", "divmod", "pow"
    }
    node_count = 0
    for node in ast.walk(tree):
        node_count = node_count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex, bytes)):
                raise AssertionError("forbidden constant type: " + repr(type(node.value)))
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_bin):
                raise AssertionError("forbidden binop: " + type(node.op).__name__)
            binops.add(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            raise AssertionError("forbidden augassign: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, allowed_un):
                raise AssertionError("forbidden unop: " + type(node.op).__name__)
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in forbidden_calls:
                raise AssertionError("forbidden call: " + node.func.id)
    assert sorted(imports) == ["ast", "sys"], "unexpected imports: " + repr(sorted(imports))
    return node_count, sorted(imports), sorted(binops), sorted(augops), sorted(unops)


class LaggedFibRNG:
    """Pure-integer additive lagged Fibonacci RNG (no div/mod/bitwise)."""

    def __init__(self, seed):
        self.mod = 2147483647
        buf = []
        x = seed
        for i in range(17):
            x = x + x + x + i + 17
            while x >= self.mod:
                x = x - self.mod
            buf.append(x)
        self.buf = buf
        self.idx = 0
        for _ in range(64):
            self.next_raw()

    def next_raw(self):
        a = self.buf[self.idx]
        j = self.idx + 12
        if j >= 17:
            j = j - 17
        b = self.buf[j]
        val = a + b
        if val >= self.mod:
            val = val - self.mod
        self.buf[self.idx] = val
        self.idx = self.idx + 1
        if self.idx >= 17:
            self.idx = 0
        return val

    def below(self, limit):
        assert limit >= 1
        val = self.next_raw()
        while val >= limit:
            step = limit
            while step + step <= val:
                step = step + step
            val = val - step
        return val

    def shuffle(self, items):
        arr = list(items)
        i = len(arr) - 1
        while i > 0:
            j = self.below(i + 1)
            tmp = arr[i]
            arr[i] = arr[j]
            arr[j] = tmp
            i = i - 1
        return arr


def ipow(base, exp):
    res = 1
    for _ in range(exp):
        res = res * base
    return res


def threshold_rec(t, n):
    assert t >= 1 and n >= 1
    val = 2 * t + 1
    for _ in range(n - 1):
        prev = val - 1
        val = prev * prev + 1
    return val


def threshold_closed(t, n):
    assert t >= 1 and n >= 1
    return ipow(2 * t, ipow(2, n - 1)) + 1


def has_at_least_Ln(u_size, n, t):
    assert n >= 1 and t >= 1
    cap = 2 * t
    if cap >= u_size:
        return False
    for _ in range(n - 1):
        cap = cap * cap
        if cap >= u_size:
            return False
    return True


def es_longest_monotone(values):
    """Return indices of the longer strictly increasing or decreasing subsequence."""
    m = len(values)
    assert m >= 1
    inc_len = [1] * m
    inc_prev = [-1] * m
    dec_len = [1] * m
    dec_prev = [-1] * m
    best_inc_end = 0
    best_dec_end = 0
    for i in range(m):
        vi = values[i]
        for j in range(i):
            vj = values[j]
            if vj < vi and inc_len[j] + 1 > inc_len[i]:
                inc_len[i] = inc_len[j] + 1
                inc_prev[i] = j
            if vj > vi and dec_len[j] + 1 > dec_len[i]:
                dec_len[i] = dec_len[j] + 1
                dec_prev[i] = j
        if inc_len[i] > inc_len[best_inc_end]:
            best_inc_end = i
        if dec_len[i] > dec_len[best_dec_end]:
            best_dec_end = i
    if inc_len[best_inc_end] >= dec_len[best_dec_end]:
        out = []
        cur = best_inc_end
        while cur != -1:
            out.append(cur)
            cur = inc_prev[cur]
        out.reverse()
        return out, True
    out = []
    cur = best_dec_end
    while cur != -1:
        out.append(cur)
        cur = dec_prev[cur]
    out.reverse()
    return out, False


def extract_common_monotone_chain(u_items, orders, t):
    """Given |u_items| >= L_n(t, n), return S of size 2t+1 monotone in every voter."""
    n = len(orders)
    assert n >= 1
    assert has_at_least_Ln(len(u_items), n, t)
    u_set = set(u_items)
    cur = [x for x in orders[0] if x in u_set]
    i = n - 1
    while i >= 1:
        order_i = orders[i]
        rank_i = {}
        pos = 0
        for x in order_i:
            if x in u_set:
                rank_i[x] = pos
                pos = pos + 1
        seq = [rank_i[x] for x in cur]
        idxs, _ = es_longest_monotone(seq)
        cur = [cur[idx] for idx in idxs]
        i = i - 1
    target = 2 * t + 1
    assert len(cur) >= target
    chain = cur[:target]
    verify_monotone_chain(chain, orders, t)
    return chain


def verify_monotone_chain(chain, orders, t):
    assert len(chain) == 2 * t + 1
    chain_set = set(chain)
    assert len(chain_set) == 2 * t + 1
    base = [x for x in orders[0] if x in chain_set]
    rev_base = list(reversed(base))
    assert base == chain
    for order in orders:
        restricted = [x for x in order if x in chain_set]
        assert restricted == base or restricted == rev_base
    y = chain[t]
    for order in orders:
        seen_y = False
        below = 0
        for x in order:
            if x == y:
                seen_y = True
            elif seen_y and x in chain_set:
                below = below + 1
        assert below >= t


def check_es_exhaustive_all_perms_t1_n2():
    """Verify all 5! = 120 second orders for t=1, n=2, |U|=5."""
    items = [0, 1, 2, 3, 4]
    count = 0

    def gen(prefix, remaining):
        nonlocal count
        if not remaining:
            chain = extract_common_monotone_chain(items, [items, prefix], 1)
            assert len(chain) == 3
            count = count + 1
            return
        for i in range(len(remaining)):
            pick = remaining[i]
            nxt = remaining[:i] + remaining[i + 1:]
            gen(prefix + [pick], nxt)

    gen([], items)
    assert count == 120
    return count


def t_veto_vetoes(present, orders, t):
    """Exact veto counts for present candidates under t-Veto (orders list top-to-bottom)."""
    vetoes = {}
    for c in present:
        vetoes[c] = 0
    for order in orders:
        seen = 0
        i = len(order) - 1
        while i >= 0 and seen < t:
            c = order[i]
            if c in present:
                vetoes[c] = vetoes[c] + 1
                seen = seen + 1
            i = i - 1
    return vetoes


def t_veto_winners(present, orders, t):
    vetoes = t_veto_vetoes(present, orders, t)
    min_v = None
    for c in present:
        v = vetoes[c]
        if min_v is None or v < min_v:
            min_v = v
    return sorted([c for c in present if vetoes[c] == min_v])


def kappa_union(subset, kappa):
    out = set()
    for a in subset:
        for u in kappa[a]:
            out.add(u)
    return out


def d_loses(C, chosen, orders, d, kappa, t):
    present = set(C)
    for a in chosen:
        for u in kappa[a]:
            present.add(u)
    return d not in t_veto_winners(present, orders, t)


def d_not_unique_winner(C, chosen, orders, d, kappa, t):
    present = set(C)
    for a in chosen:
        for u in kappa[a]:
            present.add(u)
    return t_veto_winners(present, orders, t) != [d]


def brute_force_dcac(C, A, orders, d, kappa, k, t, unique_mode=False):
    a_list = list(A)
    n_a = len(a_list)
    chosen = []

    def dfs(idx):
        if not unique_mode:
            if d_loses(C, chosen, orders, d, kappa, t):
                return True, list(chosen)
        else:
            if d_not_unique_winner(C, chosen, orders, d, kappa, t):
                return True, list(chosen)
        if idx == n_a or len(chosen) == k:
            return False, None
        chosen.append(a_list[idx])
        ok, wit = dfs(idx + 1)
        if ok:
            return True, wit
        chosen.pop()
        return dfs(idx + 1)

    return dfs(0)


def fpt_dcac(C, A, orders, d, kappa, k, t, stats, verify_reflexive=True, codomain=None):
    """Exact FPT(n) algorithm for t-Veto-Comb-DCAC (non-unique winner).

    Returns (answer_bool, witness_list_or_None).
    """
    n = len(orders)
    u_dom = A if codomain is None else codomain
    assert t >= 1 and k >= 0 and d in C
    assert C.isdisjoint(u_dom)
    assert A.issubset(u_dom)
    for a in A:
        assert kappa[a].issubset(u_dom)
        if verify_reflexive:
            assert a in kappa[a]
    if n == 0:
        stats["n0"] = stats["n0"] + 1
        return False, None

    def check_witness(wit):
        wit_set = set(wit)
        assert len(wit_set) <= k
        assert wit_set.issubset(A)
        assert d_loses(C, wit_set, orders, d, kappa, t)

    def eval_dfs(a_rem, a0_list, k_prime, branch_key):
        stats[branch_key] = stats[branch_key] + 1
        cnt = {}
        for u in u_dom:
            cnt[u] = 0
        for a in a0_list:
            for u in kappa[a]:
                cnt[u] = cnt[u] + 1
        chosen_rem = []
        r = len(a_rem)

        def is_leaf_win():
            vetoes = {}
            for c in C:
                vetoes[c] = 0
            for u in u_dom:
                if cnt[u] > 0:
                    vetoes[u] = 0
            for order in orders:
                seen = 0
                i = len(order) - 1
                while i >= 0 and seen < t:
                    x = order[i]
                    if x in vetoes:
                        vetoes[x] = vetoes[x] + 1
                        seen = seen + 1
                    i = i - 1
            vd = vetoes[d]
            for x in vetoes:
                if vetoes[x] < vd:
                    return True
            return False

        def rec(idx):
            if idx == r:
                if is_leaf_win():
                    wit = list(a0_list) + list(chosen_rem)
                    return True, wit
                return False, None
            if len(chosen_rem) < k_prime:
                a = a_rem[idx]
                chosen_rem.append(a)
                for u in kappa[a]:
                    cnt[u] = cnt[u] + 1
                ok, wit = rec(idx + 1)
                if ok:
                    return True, wit
                for u in kappa[a]:
                    cnt[u] = cnt[u] - 1
                chosen_rem.pop()
            return rec(idx + 1)

        return rec(0)

    a_list = sorted(A)
    for v0 in orders:
        c_below = 0
        b_v0 = set()
        seen_d = False
        for x in v0:
            if x == d:
                seen_d = True
            elif seen_d:
                if x in C:
                    c_below = c_below + 1
                elif x in u_dom:
                    b_v0.add(x)
        r0 = (t - 1) - c_below
        if r0 < 0:
            continue
        max_a0 = k if k < r0 else r0
        a0_cur = []

        def enum_a0(start):
            t0 = kappa_union(a0_cur, kappa).intersection(b_v0)
            if len(t0) <= r0:
                if a0_cur:
                    stats["a0_nonempty"] = stats["a0_nonempty"] + 1
                a0_set = set(a0_cur)
                a_rem = []
                for a in a_list:
                    if a not in a0_set and kappa[a].intersection(b_v0).issubset(t0):
                        a_rem.append(a)
                k_prime = k - len(a0_cur)
                if k_prime <= 2 * t:
                    ok, wit = eval_dfs(a_rem, a0_cur, k_prime, "sub1")
                    if ok:
                        check_witness(wit)
                        return True, wit
                else:
                    u_set = kappa_union(a_rem, kappa)
                    if has_at_least_Ln(len(u_set), n, t):
                        stats["sub2a"] = stats["sub2a"] + 1
                        chain = extract_common_monotone_chain(u_set, orders, t)
                        picked = set()
                        for s in chain:
                            found = None
                            for a in a_rem:
                                if s in kappa[a]:
                                    found = a
                                    break
                            assert found is not None
                            picked.add(found)
                        wit = list(a0_cur) + sorted(picked)
                        check_witness(wit)
                        return True, wit
                    else:
                        ok, wit = eval_dfs(a_rem, a0_cur, k_prime, "sub2b")
                        if ok:
                            check_witness(wit)
                            return True, wit
            if len(a0_cur) == max_a0:
                return False, None
            for i in range(start, len(a_list)):
                a0_cur.append(a_list[i])
                ok, wit = enum_a0(i + 1)
                if ok:
                    return True, wit
                a0_cur.pop()
            return False, None

        ok, wit = enum_a0(0)
        if ok:
            stats["yes"] = stats["yes"] + 1
            return True, wit

    stats["no"] = stats["no"] + 1
    return False, None


def fpt_dcac_unique_destructive(C, A, orders, d, kappa, k, t):
    """Bonus remark: R(E') != {d} variant in FPT(n)."""
    n = len(orders)
    if k <= 2 * t:
        return brute_force_dcac(C, A, orders, d, kappa, k, t, unique_mode=True)
    if n >= 1:
        u_all = kappa_union(A, kappa)
        if has_at_least_Ln(len(u_all), n, t):
            chain = extract_common_monotone_chain(u_all, orders, t)
            picked = set()
            for s in chain:
                for a in A:
                    if s in kappa[a]:
                        picked.add(a)
                        break
            assert len(picked) <= 2 * t + 1 <= k
            assert d_not_unique_winner(C, picked, orders, d, kappa, t)
            return True, sorted(picked)
    return brute_force_dcac(C, A, orders, d, kappa, k, t, unique_mode=True)


def fpt_dcac_non_reflexive(C, A, orders, d, kappa, k, t):
    """Bonus remark: non-reflexive kappa with image deduplication."""
    seen_img = {}
    dedup_A = set()
    dedup_kappa = {}
    for a in sorted(A):
        key = tuple(sorted(kappa[a]))
        if key not in seen_img:
            seen_img[key] = a
            dedup_A.add(a)
            dedup_kappa[a] = kappa[a]
    dummy_stats = {
        "n0": 0, "a0_nonempty": 0, "sub1": 0, "sub2a": 0, "sub2b": 0, "yes": 0, "no": 0
    }
    return fpt_dcac(
        C, dedup_A, orders, d, dedup_kappa, k, t, dummy_stats,
        verify_reflexive=False, codomain=A
    )


def random_instance(rng, t, n, n_c, n_a, max_bundle):
    C = set(["c" + str(i) for i in range(n_c)])
    d = "c0"
    A = set(["a" + str(i) for i in range(n_a)])
    all_cands = sorted(C.union(A))
    orders = [rng.shuffle(all_cands) for _ in range(n)]
    a_list = sorted(A)
    kappa = {}
    for a in a_list:
        b = set([a])
        extra = rng.below(max_bundle)
        for _ in range(extra):
            b.add(a_list[rng.below(n_a)])
        kappa[a] = b
    k = rng.below(n_a + 2)
    return C, A, orders, d, kappa, k


def make_large_sub2a_instance(rng, t, n, u_needed, require_a0=False):
    C = set(["d"])
    c_below_count = t - 2 if require_a0 else t - 1
    for i in range(c_below_count):
        C.add("x" + str(i))
    b0 = "b0"
    A = set([b0])
    extra_cands = ["u" + str(i) for i in range(u_needed)]
    for u in extra_cands:
        A.add(u)
    v0 = list(extra_cands) + ["d"] + ["x" + str(i) for i in range(c_below_count)] + [b0]
    all_cands = sorted(C.union(A))
    orders = [v0]
    for _ in range(n - 1):
        orders.append(rng.shuffle(all_cands))
    kappa = {b0: set([b0])}
    for idx in range(len(extra_cands)):
        u = extra_cands[idx]
        b = set([u])
        if idx > 0 and rng.below(3) == 0:
            b.add(extra_cands[idx - 1])
        if require_a0:
            b.add(b0)
        kappa[u] = b
    k = 2 * t + 1
    if require_a0:
        k = 2 * t + 2
    return C, A, orders, "d", kappa, k


def run_all():
    nodes, imports, binops, augops, unops = ast_self_audit(sys.argv[0])

    # 1. Exact threshold recurrence vs closed form and early-exit checker.
    for t in [1, 2, 3, 4]:
        for n in [1, 2, 3, 4]:
            r = threshold_rec(t, n)
            c = threshold_closed(t, n)
            assert r == c
            if r <= 100000:
                assert has_at_least_Ln(r - 1, n, t) is False
                assert has_at_least_Ln(r, n, t) is True
                assert has_at_least_Ln(r + 1, n, t) is True
            assert has_at_least_Ln(0, n, t) is False
            assert has_at_least_Ln(2 * t, n, t) is False
    assert threshold_rec(2, 1) == 5
    assert threshold_rec(2, 2) == 17
    assert threshold_rec(2, 3) == 257
    assert threshold_rec(2, 4) == 65537
    assert threshold_rec(1, 3) == 17
    assert threshold_rec(3, 2) == 37
    assert has_at_least_Ln(65536, 4, 2) is False
    assert has_at_least_Ln(65537, 4, 2) is True
    assert has_at_least_Ln(500, 20, 2) is False

    # 2. Iterated Erdos-Szekeres DP witness extractor.
    rng = LaggedFibRNG(20261228)
    es_all_t1_n2 = check_es_exhaustive_all_perms_t1_n2()
    es_trials = 0
    for t, n, sz, reps in [
        (2, 1, 5, 20),
        (2, 2, 17, 200),
        (1, 3, 17, 50),
        (3, 2, 37, 50),
        (2, 3, 257, 10),
    ]:
        items = list(range(sz))
        for _ in range(reps):
            orders = [rng.shuffle(items) for _ in range(n)]
            chain = extract_common_monotone_chain(items, orders, t)
            assert len(chain) == 2 * t + 1
            es_trials = es_trials + 1

    stats = {
        "n0": 0, "a0_nonempty": 0, "sub1": 0, "sub2a": 0, "sub2b": 0, "yes": 0, "no": 0
    }

    # 3. Paper's 5-voter bundle-separation witness (2-Veto-Comb-DCAC, k=1).
    C_p = set(["d", "c1", "c2", "c3"])
    A_p = set(["a1", "a2"])
    # Each order gives 0 pts to bottom 2 candidates.
    # Original C={d,c1,c2,c3}: d gets 1 veto, c1 gets 1 veto, c2 gets 4, c3 gets 4.
    # Adding a1 alone ({a1}): d gets 1, c1 gets 1, a1 gets >=1 (stays co-winner d).
    # Adding a2 alone ({a2}): d gets 1, c1 gets 1, a2 gets >=1 (stays co-winner d).
    # Adding {a1,a2} via kappa(a1)={a1,a2}: c1 shielded to 0 vetoes, d still 1 veto.
    orders_p = [
        ["d", "c2", "c3", "c1", "a1", "a2"],
        ["c1", "a1", "a2", "c2", "c3", "d"],
        ["c1", "d", "a1", "a2", "c2", "c3"],
        ["c1", "d", "a1", "a2", "c3", "c2"],
        ["d", "c1", "a1", "a2", "c2", "c3"],
    ]
    orig_win = t_veto_winners(C_p, orders_p, 2)
    assert orig_win == ["c1", "d"]
    kappa_id = {"a1": set(["a1"]), "a2": set(["a2"])}
    kappa_b = {"a1": set(["a1", "a2"]), "a2": set(["a2"])}
    ans_id, _ = fpt_dcac(C_p, A_p, orders_p, "d", kappa_id, 1, 2, stats)
    assert ans_id is False
    ans_b, wit_b = fpt_dcac(C_p, A_p, orders_p, "d", kappa_b, 1, 2, stats)
    assert ans_b is True and wit_b == ["a1"]
    new_win = t_veto_winners(C_p.union(kappa_union(wit_b, kappa_b)), orders_p, 2)
    assert new_win == ["c1"]
    bf_id, _ = brute_force_dcac(C_p, A_p, orders_p, "d", kappa_id, 1, 2)
    bf_b, _ = brute_force_dcac(C_p, A_p, orders_p, "d", kappa_b, 1, 2)
    assert bf_id is False and bf_b is True

    # 4. Targeted edge cases (n=0, |C|<=t, k=0, k>|A|, A0!=empty strictly needed, Subcase 2a).
    ans_n0, _ = fpt_dcac(set(["d", "c1"]), set(["a1"]), [], "d", {"a1": set(["a1"])}, 1, 2, stats)
    assert ans_n0 is False
    assert brute_force_dcac(set(["d", "c1"]), set(["a1"]), [], "d", {"a1": set(["a1"])}, 1, 2)[0] is False

    # |C u A| <= t: all candidates tie at n vetoes.
    ans_small, _ = fpt_dcac(
        set(["d"]), set(["a1"]), [["d", "a1"], ["a1", "d"]], "d", {"a1": set(["a1"])}, 1, 2, stats
    )
    assert ans_small is False

    # k=0 NO and k=0 YES.
    ans_k0_no, _ = fpt_dcac(
        set(["d", "c1", "c2"]), set(["a1"]), [["d", "c1", "c2", "a1"]], "d", {"a1": set(["a1"])}, 0, 2, stats
    )
    assert ans_k0_no is False
    ans_k0_yes, wit_k0 = fpt_dcac(
        set(["d", "c1", "c2"]), set(["a1"]), [["c1", "c2", "d", "a1"]], "d", {"a1": set(["a1"])}, 0, 1, stats
    )
    assert ans_k0_yes is True and wit_k0 == []

    # Strictly necessary non-empty A_0 case (t=2, n=2):
    # v0: [c1, c2, d, b0, a2] (b0 in B_{v0}); v1: [c1, b0, d, a2, c2].
    # In C={d,c1,c2}: v0 vetoes {d,c2}, v1 vetoes {d,c2} -> vetoes d=2,c1=0 -> already YES.
    # Make d have 1 veto in C={d,c1,c2}: v0=[c1,c2,d,b0,a2], v1=[c1,d,c2,a2,b0]?
    # Wait: even simpler! C={d,c1}, k=1, t=2: adding b0 (with c1 above d) gives c1=0, d=1!
    C_a0 = set(["d", "c1"])
    A_a0 = set(["b0", "b1"])
    orders_a0 = [
        ["c1", "b1", "d", "b0"],
        ["c1", "b1", "b0", "d"],
    ]
    kappa_a0 = {"b0": set(["b0"]), "b1": set(["b1"])}
    # Adding {b0}: v0=[c1,d,b0]->vetoes {d,b0}, v1=[c1,b0,d]->vetoes {b0,d}. d=2, c1=0 -> YES!
    # Also test k=1 with {b0} being the UNIQUE winning singleton where b0 in B_{v0} AND in B_{v1}:
    ans_a0, wit_a0 = fpt_dcac(C_a0, A_a0, orders_a0, "d", kappa_a0, 1, 2, stats)
    assert ans_a0 is True
    assert brute_force_dcac(C_a0, A_a0, orders_a0, "d", kappa_a0, 1, 2)[0] is True
    # Force A_0 != empty specifically in Subcase 1 with r0 = 1 and t=2:
    # C={d,c1}, A={b0,a1}, kappa(b0)={b0,a1}, kappa(a1)={a1}, v0=[a1,c1,d,b0], v1=[a1,c1,d,b0], k=1.
    # Here b0 in B_{v0} AND a1 needed to shield c1 from veto in both voters; a1 alone also works,
    # so make kappa(b0)={b0,a1} and require b0 to stay below d: v0=[c1,d,b0,a1], v1=[a1,c1,b0,d], k=1.
    # Actually with t=2, A_0={b0} is needed whenever T_0={b0} and a_safe has only b0 (or a1 also adds b0).
    C_f = set(["d", "c1"])
    A_f = set(["b0", "b1"])
    orders_f = [["c1", "d", "b0", "b1"], ["c1", "b1", "b0", "d"]]
    kappa_f = {"b0": set(["b0"]), "b1": set(["b0", "b1"])}
    ans_f, wit_f = fpt_dcac(C_f, A_f, orders_f, "d", kappa_f, 1, 2, stats)
    assert ans_f is True and brute_force_dcac(C_f, A_f, orders_f, "d", kappa_f, 1, 2)[0] is True

    # Large Subcase 2a explicit-witness tests (beyond brute force):
    sub2a_large = 0
    for t, n, u_need, req_a0 in [
        (2, 2, 17, False),
        (2, 2, 17, True),
        (1, 3, 17, False),
        (2, 3, 257, False),
    ]:
        Cl, Al, ol, dl, kl, kval = make_large_sub2a_instance(rng, t, n, u_need, require_a0=req_a0)
        before = stats["sub2a"]
        ans_l, wit_l = fpt_dcac(Cl, Al, ol, dl, kl, kval, t, stats)
        assert ans_l is True and wit_l is not None
        assert stats["sub2a"] > before
        if req_a0:
            assert "b0" in wit_l
        assert d_loses(Cl, wit_l, ol, dl, kl, t)
        sub2a_large = sub2a_large + 1

    # 5. Cross-check 300 deterministic random instances against exact brute force.
    rand_checked = 0
    for _ in range(120):
        t = 1
        n = 1 + rng.below(3)
        n_c = 1 + rng.below(4)
        n_a = 1 + rng.below(7)
        C, A, orders, d, kappa, k = random_instance(rng, t, n, n_c, n_a, 4)
        fpt_ans, _ = fpt_dcac(C, A, orders, d, kappa, k, t, stats)
        bf_ans, _ = brute_force_dcac(C, A, orders, d, kappa, k, t)
        assert fpt_ans == bf_ans
        rand_checked = rand_checked + 1
    for _ in range(120):
        t = 2
        n = 1 + rng.below(3)
        n_c = 1 + rng.below(4)
        n_a = 1 + rng.below(7)
        C, A, orders, d, kappa, k = random_instance(rng, t, n, n_c, n_a, 4)
        fpt_ans, _ = fpt_dcac(C, A, orders, d, kappa, k, t, stats)
        bf_ans, _ = brute_force_dcac(C, A, orders, d, kappa, k, t)
        assert fpt_ans == bf_ans
        rand_checked = rand_checked + 1
    for _ in range(60):
        t = 3
        n = 1 + rng.below(2)
        n_c = 1 + rng.below(5)
        n_a = 1 + rng.below(7)
        C, A, orders, d, kappa, k = random_instance(rng, t, n, n_c, n_a, 4)
        fpt_ans, _ = fpt_dcac(C, A, orders, d, kappa, k, t, stats)
        bf_ans, _ = brute_force_dcac(C, A, orders, d, kappa, k, t)
        assert fpt_ans == bf_ans
        rand_checked = rand_checked + 1

    assert stats["sub1"] > 0 and stats["sub2a"] > 0 and stats["sub2b"] > 0
    assert stats["a0_nonempty"] > 0 and stats["yes"] > 0 and stats["no"] > 0 and stats["n0"] > 0

    # 6. Bonus remark: unique-winner destructive control R(E') != {d} (100 random instances).
    uniq_checked = 0
    for _ in range(100):
        t = 1 + rng.below(2)
        n = 1 + rng.below(2)
        n_c = 1 + rng.below(3)
        n_a = 1 + rng.below(7)
        C, A, orders, d, kappa, k = random_instance(rng, t, n, n_c, n_a, 3)
        u_ans, _ = fpt_dcac_unique_destructive(C, A, orders, d, kappa, k, t)
        bf_ans, _ = brute_force_dcac(C, A, orders, d, kappa, k, t, unique_mode=True)
        assert u_ans == bf_ans
        uniq_checked = uniq_checked + 1

    # 7. Bonus remark: non-reflexive kappa with image deduplication (40 random instances).
    nonref_checked = 0
    for _ in range(40):
        t = 1 + rng.below(2)
        n = 1 + rng.below(2)
        n_c = 1 + rng.below(3)
        n_a = 1 + rng.below(6)
        C = set(["c" + str(i) for i in range(n_c)])
        d = "c0"
        A = set(["a" + str(i) for i in range(n_a)])
        all_cands = sorted(C.union(A))
        orders = [rng.shuffle(all_cands) for _ in range(n)]
        a_list = sorted(A)
        kappa = {}
        for a in a_list:
            b = set()
            sz = rng.below(4)
            for _ in range(sz):
                b.add(a_list[rng.below(n_a)])
            kappa[a] = b
        k = rng.below(n_a + 1)
        nr_ans, _ = fpt_dcac_non_reflexive(C, A, orders, d, kappa, k, t)
        bf_ans, _ = brute_force_dcac(C, A, orders, d, kappa, k, t)
        assert nr_ans == bf_ans
        nonref_checked = nonref_checked + 1

    print(
        "AST_SELF_AUDIT=PASS nodes=" + str(nodes)
        + " imports=" + repr(imports)
        + " binops=" + repr(binops)
        + " augops=" + repr(augops)
        + " unops=" + repr(unops)
        + " | PAPER_WIT=(orig:" + repr(orig_win) + ",id:" + str(ans_id)
        + ",bundle:" + str(ans_b) + ",new:" + repr(new_win) + ")"
        + " | L_VALS=(5,17,257,65537)"
        + " ES_ALL_T1N2=" + str(es_all_t1_n2)
        + " ES_TRIALS=" + str(es_trials)
        + " SUB2A_LARGE=" + str(sub2a_large)
        + " | RAND=" + str(rand_checked)
        + " UNIQ=" + str(uniq_checked)
        + " NONREF=" + str(nonref_checked)
        + " STATS=(n0:" + str(stats["n0"])
        + ",a0:" + str(stats["a0_nonempty"])
        + ",s1:" + str(stats["sub1"])
        + ",s2a:" + str(stats["sub2a"])
        + ",s2b:" + str(stats["sub2b"])
        + ",y:" + str(stats["yes"])
        + ",n:" + str(stats["no"]) + ")"
        + " | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    run_all()
