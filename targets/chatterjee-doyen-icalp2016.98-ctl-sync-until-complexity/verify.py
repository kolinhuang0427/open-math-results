"""Independent standalone pure-integer verifier for:
targets/chatterjee-doyen-icalp2016.98-ctl-sync-until-complexity/PROOF.md

Strictly stdlib ast, signal, sys only (zero floats, zero '/', deterministic LCG).
Verifies:
  1. Exact CTL+Sync p U_E q evaluation via explicit adjacency-list reachable-state
     sets R_0, R_1, ... and backward B_j sets (plus exact subset-BFS for general
     Kripke structures and exact lcm-period checking for CRT structures), with
     left-totality and polynomial vertex/edge counts verified.
  2. Theorem 1 (CRT reduction from 3-DNF 2-QBF): exhaustive edge-case suite
     (k=0, j=0, non-binary x, small k < prod q_b, pure-x, pure-y, empty clause,
     contradictory clause, duplicate literals/clauses, n_x=0, n_y=0,
     single-clause, tautology, contradiction) + balanced deterministic LCG suite,
     plus explicit check that no non-binary-residue k succeeds on NO instances.
  3. Theorem 2 (Wagner monotone-threshold / parity corollary for full CTL+Sync):
     2-state k=0-isolating gadgets, monotone-threshold reduction and parity
     formula across all 2^s vectors for s=1..6, explicit merged Kripke structure
     evaluation for s=1..3, and exact linear formula size growth.
  4. Forward-backward shortening (0 <= k < 2^{|T|}, incl. k_min > |T| and b=k
     splice) and dead-end pruning sanity checks.
"""

import ast
import signal
import sys

signal.alarm(30)


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    forbidden_names = {
        "float",
        "complex",
        "round",
        "pow",
        "input",
        "random",
        "bytes",
        "bytearray",
        "chr",
        "ord",
        "argv",
        "eval",
        "exec",
        "compile",
        "__import__",
    }
    found_imports = set()
    node_count = 0
    open_calls = 0
    has_alarm_30 = False
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                found_imports.add(alias.name.split(".")[0])
                assert alias.name in allowed_imports, alias.name
                assert alias.asname is None, "import alias forbidden: " + str(alias.asname)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("forbidden ImportFrom")
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in ("float", "complex"), node.value
        elif isinstance(node, ast.Div):
            raise AssertionError("forbidden floating-point division '/'")
        elif isinstance(node, ast.Pow):
            raise AssertionError("forbidden exponentiation operator '**'")
        elif isinstance(node, ast.Name):
            assert node.id not in forbidden_names, node.id
        elif isinstance(node, ast.Attribute):
            assert node.attr != "argv", "forbidden CLI access via argv"
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                open_calls += 1
                assert (
                    len(node.args) >= 1
                    and isinstance(node.args[0], ast.Name)
                    and node.args[0].id == "__file__"
                ), "open() must read __file__"
            if (
                isinstance(node.func, ast.Attribute)
                and isinstance(node.func.value, ast.Name)
                and node.func.value.id == "signal"
                and node.func.attr == "alarm"
                and len(node.args) == 1
                and isinstance(node.args[0], ast.Constant)
                and type(node.args[0].value) is int
                and node.args[0].value == 30
            ):
                has_alarm_30 = True
    assert open_calls == 1, "expected open_calls==1, got " + str(open_calls)
    assert has_alarm_30, "missing signal.alarm(30)"
    assert found_imports == allowed_imports, sorted(found_imports)
    print(
        "AST_SELF_AUDIT=PASS imports="
        + str(sorted(found_imports))
        + " nodes="
        + str(node_count)
    )


class LCG:
    def __init__(self, seed):
        self.state = seed & ((1 << 63) - 1)

    def next_int(self):
        self.state = (
            self.state * 6364136223846793005 + 1442695040888963407
        ) & ((1 << 63) - 1)
        return self.state >> 16

    def randrange(self, lo, hi):
        assert lo <= hi
        return lo + (self.next_int() % (hi - lo + 1))


def igcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def ilcm(a, b):
    return (a // igcd(a, b)) * b


def first_odd_primes(count):
    primes = []
    cand = 3
    while len(primes) < count:
        is_p = True
        d = 3
        while d * d <= cand:
            if cand % d == 0:
                is_p = False
                break
            d += 2
        if is_p:
            primes.append(cand)
        cand += 2
    return primes


# Kripke structure: (n_states, adj_lists, labels_list, init_state)
# labels_list[u] is a frozenset of proposition strings.
def prune_dead_ends(n, adj, labels, init):
    alive = set(range(n))
    changed = True
    while changed:
        changed = False
        dead = [u for u in alive if not any(v in alive for v in adj[u])]
        if dead:
            for u in dead:
                alive.remove(u)
            changed = True
    if init not in alive:
        return None
    order = sorted(alive)
    remap = {u: i for i, u in enumerate(order)}
    n2 = len(order)
    adj2 = [[remap[v] for v in adj[u] if v in alive] for u in order]
    labels2 = [labels[u] for u in order]
    for u in range(n2):
        assert len(adj2[u]) >= 1
    return n2, adj2, labels2, remap[init]


def eval_ue_explicit_k(adj, labels, init, p_name, q_name, k):
    # Exact semantics for fixed k >= 0 via explicit R_0..R_k and backward B_j sets.
    if k == 0:
        return q_name in labels[init]
    r_sets = [{init}]
    for _ in range(k):
        nxt = set()
        for u in r_sets[-1]:
            for v in adj[u]:
                nxt.add(v)
        r_sets.append(nxt)
    bk = {u for u in r_sets[k] if q_name in labels[u]}
    if not bk:
        return False
    b_cur = bk
    for j in range(k - 1, -1, -1):
        b_prev = {u for u in r_sets[j] if any(v in b_cur for v in adj[u])}
        if not any(p_name in labels[u] for u in b_prev):
            return False
        b_cur = b_prev
    assert init in b_cur
    return True


def eval_ue_bitmask_upto(adj, labels, init, p_name, q_name, max_k):
    # Bitmask-exact equivalent of eval_ue_explicit_k for all 0 <= k <= max_k.
    n = len(adj)
    if q_name in labels[init]:
        return True, 0
    if max_k == 0:
        return False, None
    adj_mask = [0] * n
    rev_mask = [0] * n
    p_mask = 0
    q_mask = 0
    for u in range(n):
        if p_name in labels[u]:
            p_mask |= 1 << u
        if q_name in labels[u]:
            q_mask |= 1 << u
        for v in adj[u]:
            adj_mask[u] |= 1 << v
            rev_mask[v] |= 1 << u
    r_masks = [1 << init]
    for k in range(1, max_k + 1):
        prev = r_masks[-1]
        nxt = 0
        tmp = prev
        while tmp:
            lsb = tmp & -tmp
            u = lsb.bit_length() - 1
            nxt |= adj_mask[u]
            tmp ^= lsb
        r_masks.append(nxt)
        bk = nxt & q_mask
        if bk == 0:
            continue
        b_cur = bk
        ok = True
        for j in range(k - 1, -1, -1):
            bp = 0
            tmp = b_cur
            while tmp:
                lsb = tmp & -tmp
                v = lsb.bit_length() - 1
                bp |= rev_mask[v]
                tmp ^= lsb
            bp &= r_masks[j]
            if (bp & p_mask) == 0:
                ok = False
                break
            b_cur = bp
        if ok:
            return True, k
    return False, None


def eval_ue_subset_bfs(adj, labels, init, p_name, q_name):
    # Exact solver for arbitrary finite left-total Kripke structures via
    # forward-backward subset graph BFS; returns (truth, min_k, witness_seq).
    if q_name in labels[init]:
        return True, 0, (1 << init,)
    n = len(adj)
    adj_mask = [0] * n
    rev_mask = [0] * n
    p_mask = 0
    q_mask = 0
    for u in range(n):
        if p_name in labels[u]:
            p_mask |= 1 << u
        if q_name in labels[u]:
            q_mask |= 1 << u
        for v in adj[u]:
            adj_mask[u] |= 1 << v
            rev_mask[v] |= 1 << u

    def fb_neighbors(s_mask):
        # All nonempty S' such that every u in S has edge to S' and every v in S'
        # has edge from S. Equivalent: S' <= post(S) and pre(S') >= S.
        # Enumerate subsets of post(S) that cover every u in S.
        post = 0
        req_lists = []
        tmp = s_mask
        while tmp:
            lsb = tmp & -tmp
            u = lsb.bit_length() - 1
            post |= adj_mask[u]
            req_lists.append(adj_mask[u])
            tmp ^= lsb
        # Notice the largest subset post(S) itself is always a candidate,
        # and smaller subsets exist only when narrowing helps hit q.
        # To keep exactness for small |T|, enumerate hitting sets of req_lists inside post.
        post_bits = []
        tmp = post
        while tmp:
            lsb = tmp & -tmp
            post_bits.append(lsb)
            tmp ^= lsb
        out = set()
        m_bits = len(post_bits)
        for mask in range(1, 1 << m_bits):
            sub = 0
            for idx in range(m_bits):
                if (mask >> idx) & 1:
                    sub |= post_bits[idx]
            valid = True
            for req in req_lists:
                if (req & sub) == 0:
                    valid = False
                    break
            if valid:
                out.add(sub)
        return out

    start = 1 << init
    if (start & p_mask) == 0:
        return False, None, None
    # BFS over subsets S that intersect p_mask (for intermediate steps);
    # check if any fb_neighbor lies inside q_mask (target step k).
    seen = {start: (None, 0)}
    queue = [start]
    head = 0
    while head < len(queue):
        s = queue[head]
        head += 1
        d = seen[s][1]
        for s_nxt in fb_neighbors(s):
            if (s_nxt & q_mask) == s_nxt:
                seq = [s_nxt]
                cur = s
                while cur is not None:
                    seq.append(cur)
                    cur = seen[cur][0]
                seq.reverse()
                assert len(seq) - 1 == d + 1
                assert len(seq) - 1 < (1 << n)
                return True, d + 1, tuple(seq)
            if (s_nxt & p_mask) != 0 and s_nxt not in seen:
                seen[s_nxt] = (s, d + 1)
                queue.append(s_nxt)
    return False, None, None


def verify_fb_sequence(adj, labels, init, p_name, q_name, seq):
    k = len(seq) - 1
    assert k >= 1
    assert seq[0] == (1 << init)
    n = len(adj)
    p_mask = 0
    q_mask = 0
    for u in range(n):
        if p_name in labels[u]:
            p_mask |= 1 << u
        if q_name in labels[u]:
            q_mask |= 1 << u
    assert seq[k] != 0 and (seq[k] & q_mask) == seq[k]
    for j in range(k):
        assert (seq[j] & p_mask) != 0
        s_a = seq[j]
        s_b = seq[j + 1]
        # Forward condition
        tmp = s_a
        while tmp:
            lsb = tmp & -tmp
            u = lsb.bit_length() - 1
            assert any((s_b >> v) & 1 for v in adj[u])
            tmp ^= lsb
        # Backward condition
        tmp = s_b
        while tmp:
            lsb = tmp & -tmp
            v = lsb.bit_length() - 1
            assert any(((s_a >> u) & 1) and (v in adj[u]) for u in range(n))
            tmp ^= lsb


# 2-QBF evaluation: terms is list of clauses (each a list of (is_y, idx, is_pos))
def eval_2qbf_brute(nx, ny, terms):
    for xbits in range(1 << nx):
        x = [(xbits >> i) & 1 for i in range(nx)]
        all_y = True
        for ybits in range(1 << ny):
            y = [(ybits >> j) & 1 for j in range(ny)]
            sat = False
            for term in terms:
                ok = True
                for is_y, idx, is_pos in term:
                    val = y[idx] if is_y else x[idx]
                    lit = val if is_pos else (1 - val)
                    if lit == 0:
                        ok = False
                        break
                if ok:
                    sat = True
                    break
            if not sat:
                all_y = False
                break
        if all_y:
            return True, x
    return False, None


# Exact Theorem 1 reduction from 3-DNF 2-QBF
def reduce_2qbf_to_ue(nx, ny, terms, p_name="p", q_name="q", isolate_k0=False):
    # Step 1: preprocessing
    cleaned = []
    has_empty = False
    for term in terms:
        seen = {}
        contra = False
        for is_y, idx, is_pos in term:
            key = (is_y, idx)
            if key in seen:
                if seen[key] != is_pos:
                    contra = True
                    break
            else:
                seen[key] = is_pos
        if contra:
            continue
        t_clean = sorted((is_y, idx, is_pos) for (is_y, idx), is_pos in seen.items())
        assert len(t_clean) <= 3
        if len(t_clean) == 0:
            has_empty = True
            break
        cleaned.append(t_clean)

    if has_empty:
        if isolate_k0:
            return (
                2,
                [[1], [1]],
                [frozenset((p_name,)), frozenset((p_name, q_name))],
                0,
                1,
                [],
                [],
                "yes2",
            )
        return 1, [[0]], [frozenset((p_name, q_name))], 0, 1, [], [], "yes1"

    if not cleaned:
        if isolate_k0:
            return (
                2,
                [[1], [1]],
                [frozenset((p_name,)), frozenset()],
                0,
                1,
                [],
                [],
                "no2",
            )
        return 1, [[0]], [frozenset()], 0, 1, [], [], "no1"

    if nx == 0:
        nx = 1
    if ny == 0:
        ny = 1

    primes = first_odd_primes(nx + ny)
    xp = primes[:nx]
    yp = primes[nx:]

    adj = [[]]  # state 0 = t_I
    labels = [frozenset((p_name,))]
    cycle_lens = []
    m = len(cleaned)
    expected_states = 1

    # Clause cycles C_c
    for term in cleaned:
        x_lits = [(idx, is_pos) for is_y, idx, is_pos in term if not is_y]
        y_lits = [(idx, is_pos) for is_y, idx, is_pos in term if is_y]
        P_c = 1
        for idx, _ in x_lits:
            P_c *= xp[idx]
        R_c = 1
        for idx, _ in y_lits:
            R_c *= yp[idx]
        L_c = P_c * R_c
        assert igcd(P_c, R_c) == 1
        cycle_lens.append(L_c)
        base = len(adj)
        adj[0].append(base)
        for i in range(L_c):
            nxt = base + (0 if i == L_c - 1 else i + 1)
            adj.append([nxt])
            lab = set()
            # p condition on Y_c
            p_ok = True
            for idx, is_pos in y_lits:
                rem = i % yp[idx]
                if rem not in (0, 1):
                    p_ok = False
                    break
                if (rem == 1) != is_pos:
                    p_ok = False
                    break
            if p_ok:
                lab.add(p_name)
            # q condition: R_c | (i + 1) and X_c
            q_ok = ((i + 1) % R_c) == 0
            if q_ok:
                for idx, is_pos in x_lits:
                    rem = i % xp[idx]
                    if rem not in (0, 1):
                        q_ok = False
                        break
                    if (rem == 1) != is_pos:
                        q_ok = False
                        break
            if q_ok:
                lab.add(q_name)
            labels.append(frozenset(lab))
        expected_states += L_c

    # Dummy cycles N_b
    for b in range(ny):
        qb = yp[b]
        cycle_lens.append(qb)
        base = len(adj)
        adj[0].append(base)
        for i in range(qb):
            nxt = base + (0 if i == qb - 1 else i + 1)
            adj.append([nxt])
            lab = set()
            if i >= 2:
                lab.add(p_name)
            if i == qb - 1:
                lab.add(q_name)
            labels.append(frozenset(lab))
        expected_states += qb

    n = len(adj)
    assert n == expected_states
    assert len(adj[0]) == m + ny
    total_edges = sum(len(nb) for nb in adj)
    assert total_edges == (m + ny) + (n - 1)
    # Left-total and out-degree 1 on all non-initial states
    for u in range(1, n):
        assert len(adj[u]) == 1

    lcm_period = 1
    for cl in cycle_lens:
        lcm_period = ilcm(lcm_period, cl)
    return n, adj, labels, 0, lcm_period, xp, yp, "crt"


def eval_crt_structure_fast(adj, labels, init, p_name, q_name, lcm_period, xp, kind):
    # Exact solver over all k >= 0 for Theorem 1 CRT structure (no kind shortcut):
    # By cycle periodicity, exists k >= 1 iff exists k in [1, lcm_period].
    if q_name in labels[init]:
        return True, 0
    if p_name not in labels[init]:
        return False, None
    # Extract cycle start, length, p_mask, q_mask for each cycle from init
    cycles = []
    for start in adj[init]:
        p_set = set()
        q_set = set()
        cur = start
        idx = 0
        while True:
            if p_name in labels[cur]:
                p_set.add(idx)
            if q_name in labels[cur]:
                q_set.add(idx)
            nxt = adj[cur][0]
            idx += 1
            if nxt == start:
                break
            cur = nxt
        cycles.append((idx, p_set, q_set))

    for k in range(1, lcm_period + 1):
        km1 = k - 1
        active = [(L, ps) for L, ps, qs in cycles if (km1 % L) in qs]
        if not active:
            continue
        ok = True
        for j in range(1, k):
            r = j - 1
            hit = False
            for L, ps in active:
                if (r % L) in ps:
                    hit = True
                    break
            if not hit:
                ok = False
                break
        if ok:
            return True, k
    return False, None


def verify_crt_instance(nx, ny, terms, check_explicit_le=120):
    expected, _ = eval_2qbf_brute(nx, ny, terms)
    n, adj, labels, init, period, xp, _, kind = reduce_2qbf_to_ue(nx, ny, terms)
    got, wk = eval_crt_structure_fast(adj, labels, init, "p", "q", period, xp, kind)
    assert got == expected, (nx, ny, terms, expected, got, wk, kind)
    # Cross-check with explicit adjacency-list R_0..R_k + backward B_j
    if kind == "crt" and period <= check_explicit_le:
        got_b, wk_b = eval_ue_bitmask_upto(adj, labels, init, "p", "q", period)
        assert got_b == expected, (nx, ny, terms, expected, got_b, wk_b)
        if got:
            assert eval_ue_explicit_k(adj, labels, init, "p", "q", wk_b)
    elif got and wk is not None and wk <= 200:
        assert eval_ue_explicit_k(adj, labels, init, "p", "q", wk)
    # On NO instances, also confirm no non-binary-residue k in [1, period] works
    if not expected and kind == "crt":
        # Verify by eval_crt_structure_fast having checked ALL k in 1..period
        assert not got
    return expected, n, period, wk


def suite1_theorem1_edge_cases():
    cases = [
        # (name, nx, ny, terms)
        ("empty_clause_k0", 1, 1, [[]]),
        ("empty_formula_no", 1, 1, []),
        ("single_contradictory", 1, 1, [[(False, 0, True), (False, 0, False)]]),
        ("contra_plus_empty", 1, 1, [[(False, 0, True), (False, 0, False)], []]),
        ("nx0_ny0_empty", 0, 0, [[]]),
        ("nx0_ny0_none", 0, 0, []),
        ("nx0_pure_y_taut", 0, 1, [[(True, 0, True)], [(True, 0, False)]]),
        ("nx0_pure_y_no", 0, 1, [[(True, 0, True)]]),
        ("ny0_pure_x_yes", 1, 0, [[(False, 0, True)]]),
        ("ny0_pure_x_no", 1, 0, []),
        ("pure_x_taut", 2, 1, [[(False, 0, True)], [(False, 0, False)]]),
        ("pure_x_single_j0", 1, 1, [[(False, 0, True)]]),
        ("pure_x_small_k_lt_q", 1, 2, [[(False, 0, True)]]),
        ("pure_y_taut", 1, 1, [[(True, 0, True)], [(True, 0, False)]]),
        ("pure_y_no", 1, 1, [[(True, 0, True)]]),
        ("dup_literals", 1, 1, [[(False, 0, True), (False, 0, True)], [(True, 0, False)]]),
        ("dup_clauses", 1, 1, [[(False, 0, True)], [(False, 0, True)]]),
        # small k < prod q_b with Y_all strict subset of {0, 1}
        (
            "small_k_subset_y",
            1,
            2,
            [[(False, 0, True), (True, 0, True)], [(False, 0, True), (True, 0, False)]],
        ),
        # 2-QBF yes requiring x_0 = 0
        (
            "x0_false_yes",
            1,
            1,
            [[(False, 0, False), (True, 0, True)], [(False, 0, False), (True, 0, False)]],
        ),
        # 2-QBF no where forall y exists x works (swapped quantifiers!), testing non-vacuity
        (
            "swapped_quant_no",
            1,
            1,
            [[(False, 0, True), (True, 0, True)], [(False, 0, False), (True, 0, False)]],
        ),
        # 3-literal term yes & no
        (
            "3dnf_yes_2_1",
            2,
            1,
            [
                [(False, 0, True), (False, 1, False), (True, 0, True)],
                [(False, 0, True), (False, 1, False), (True, 0, False)],
            ],
        ),
        (
            "3dnf_no_2_1",
            2,
            1,
            [
                [(False, 0, True), (False, 1, False), (True, 0, True)],
                [(False, 0, False), (False, 1, True), (True, 0, False)],
            ],
        ),
        # Explicit k_min = 0 and small k check on 2-state pure-x vs pure-y
        (
            "2_2_yes_mixed",
            2,
            2,
            [
                [(False, 0, True), (True, 0, True)],
                [(False, 0, True), (True, 0, False), (True, 1, True)],
                [(False, 1, True), (True, 0, False), (True, 1, False)],
            ],
        ),
        (
            "2_2_no_missing_yy",
            2,
            2,
            [
                [(False, 0, True), (True, 0, True)],
                [(False, 0, True), (True, 0, False), (True, 1, True)],
                [(False, 1, False), (True, 0, False), (True, 1, False)],
            ],
        ),
    ]
    total = yes = no = 0
    saw_k0 = False
    saw_small_k_lt_prod_q = False
    for name, nx, ny, terms in cases:
        ans, _, _, wk = verify_crt_instance(nx, ny, terms)
        if wk == 0:
            saw_k0 = True
        if name == "small_k_subset_y" and ans and wk is not None:
            # q_1=5, q_2=7 => prod=35; check k < 35!
            assert wk < 35, (name, wk)
            saw_small_k_lt_prod_q = True
        total += 1
        if ans:
            yes += 1
        else:
            no += 1
    assert saw_k0 and saw_small_k_lt_prod_q
    # Also explicitly check pure-x + non-binary-residue k check on swapped_quant_no:
    _, adj_sw, lab_sw, init_sw, per_sw, xp_sw, yp_sw, _ = reduce_2qbf_to_ue(
        1, 1, [[(False, 0, True), (True, 0, True)], [(False, 0, False), (True, 0, False)]]
    )
    assert xp_sw == [3] and yp_sw == [5] and per_sw == 15
    nonbin_fails = 0
    for k in range(1, per_sw + 1):
        if ((k - 1) % 3) >= 2:
            assert not eval_ue_explicit_k(adj_sw, lab_sw, init_sw, "p", "q", k)
            nonbin_fails += 1
    assert nonbin_fails == 5
    print(
        "SUITE1_THEOREM1_EDGES=PASS total="
        + str(total)
        + " yes="
        + str(yes)
        + " no="
        + str(no)
        + " nonbin_checked="
        + str(nonbin_fails)
    )


def random_3dnf(rng, nx, ny, n_terms):
    terms = []
    tot = nx + ny
    for _ in range(n_terms):
        k_lits = rng.randrange(1, min(3, tot))
        chosen = []
        used = set()
        while len(chosen) < k_lits:
            v = rng.randrange(0, tot - 1)
            if v in used:
                continue
            used.add(v)
            is_pos = rng.randrange(0, 1) == 1
            if v < nx:
                chosen.append((False, v, is_pos))
            else:
                chosen.append((True, v - nx, is_pos))
        terms.append(chosen)
    return terms


def suite2_theorem1_lcg_balanced():
    rng = LCG(160406384)
    specs = [
        (1, 1, 6, 6),
        (2, 1, 6, 6),
        (1, 2, 6, 6),
        (2, 2, 3, 3),
    ]
    total = yes = no = 0
    for nx, ny, want_y, want_n in specs:
        got_y = 0
        got_n = 0
        attempts = 0
        while got_y < want_y or got_n < want_n:
            attempts += 1
            assert attempts < 10000, (nx, ny, got_y, got_n)
            m = rng.randrange(1, 5)
            terms = random_3dnf(rng, nx, ny, m)
            ans, _ = eval_2qbf_brute(nx, ny, terms)
            if ans and got_y >= want_y:
                continue
            if (not ans) and got_n >= want_n:
                continue
            v_ans, _, _, _ = verify_crt_instance(nx, ny, terms, check_explicit_le=110)
            assert v_ans == ans
            if v_ans:
                got_y += 1
                yes += 1
            else:
                got_n += 1
                no += 1
            total += 1
    assert total == 42 and yes == 21 and no == 21
    print(
        "SUITE2_THEOREM1_LCG_BALANCED=PASS total="
        + str(total)
        + " yes="
        + str(yes)
        + " no="
        + str(no)
    )


def eval_parity_formula(z_inner):
    # Exact formula from Theorem 2:
    # z_0 = False, z_{s+1} = True, phi = OR_{0 <= a <= s, (s - a) odd} (not z_a and z_{a+1})
    s = len(z_inner)
    z = [False] + list(z_inner) + [True]
    hits = []
    val = False
    for a in range(s + 1):
        term = (not z[a]) and z[a + 1]
        if term:
            hits.append(a)
        if ((s - a) % 2 == 1) and term:
            val = True
    return val, hits


def parity_formula_size(s):
    # AST node count of phi = bigvee_{0<=a<=s, (s-a) odd} (not z_a and z_{a+1})
    # where z_0=False (1), z_{s+1}=True (1), z_i (1 atomic UE formula each).
    n_disj = 0
    for a in range(s + 1):
        if (s - a) % 2 == 1:
            n_disj += 1
    assert n_disj >= 1
    # Each disjunct: AND(NOT(z_a), z_{a+1}) = 4 nodes; joining n_disj with OR adds (n_disj - 1) nodes.
    return 4 * n_disj + (n_disj - 1)


def suite3_theorem2_wagner():
    # 1. Verify 2-state k=0-isolating gadgets
    for is_yes in (True, False):
        if is_yes:
            n, adj, lab, init, per, xp, _, kind = reduce_2qbf_to_ue(
                1, 1, [[]], isolate_k0=True
            )
            assert n == 2 and kind == "yes2"
        else:
            n, adj, lab, init, per, xp, _, kind = reduce_2qbf_to_ue(
                1, 1, [], isolate_k0=True
            )
            assert n == 2 and kind == "no2"
        assert "p" in lab[init] and "q" not in lab[init]
        assert not eval_ue_explicit_k(adj, lab, init, "p", "q", 0)
        got, _ = eval_crt_structure_fast(adj, lab, init, "p", "q", per, xp, kind)
        assert got == is_yes

    # 2. Monotone-threshold reduction + parity formula across ALL 2^s patterns, s=1..6
    patterns_checked = 0
    sizes = []
    for s in range(1, 7):
        for mask in range(1 << s):
            chi = [(mask >> r) & 1 for r in range(s)]
            cnt = sum(chi)
            # psi_i: >= s + 1 - i of chi_r hold (1-indexed i=1..s)
            psi = [cnt >= (s + 1 - i) for i in range(1, s + 1)]
            # Monotonicity: psi_i => psi_{i+1}
            for i in range(s - 1):
                assert (not psi[i]) or psi[i + 1]
            # Count equality: |{i : psi_i}| == |{r : chi_r}|
            assert sum(1 for v in psi if v) == cnt
            # Parity formula check + unique witness a* = s - cnt
            val, hits = eval_parity_formula(psi)
            assert hits == [s - cnt], (s, chi, hits)
            assert val == ((cnt % 2) == 1), (s, chi, val)
            patterns_checked += 1
        sz = parity_formula_size(s)
        sizes.append(sz)
        # Verify exact closed form: n_disj = (s + 1) // 2, size = 5*n_disj - 1
        assert sz == 5 * ((s + 1) // 2) - 1

    # 3. Explicit merged Kripke structure K evaluation for s = 1..3
    # Pool of Theorem 1 instances (mix of 2-state gadgets and real CRT structures)
    yes_insts = [
        (1, 1, [[]]),  # 2-state YES gadget
        (1, 1, [[(False, 0, True)]]),  # CRT YES (pure-x)
        (1, 1, [[(False, 0, False), (True, 0, True)], [(False, 0, False), (True, 0, False)]]),
    ]
    no_insts = [
        (1, 1, []),  # 2-state NO gadget
        (1, 1, [[(True, 0, True)]]),  # CRT NO (pure-y)
        (1, 1, [[(False, 0, True), (True, 0, True)], [(False, 0, False), (True, 0, False)]]),
    ]
    merged_checked = 0
    for s in (1, 2, 3):
        # All monotone sequences 0^{s-c} 1^c for c = 0..s
        for c in range(s + 1):
            seq_truth = [False] * (s - c) + [True] * c
            # Build individual K_i with distinct props (p_i, q_i)
            m_adj = [[]]  # state 0 = merged t_I
            init_lab = set()
            m_labels = [init_lab]
            sum_tm1 = 0
            periods = []
            xps = []
            kinds = []
            ind_results = []
            for i in range(s):
                pi = "p_" + str(i + 1)
                qi = "q_" + str(i + 1)
                nx, ny, terms = (
                    yes_insts[i % len(yes_insts)]
                    if seq_truth[i]
                    else no_insts[i % len(no_insts)]
                )
                ni, ai, li, ii, peri, xpi, _, ki = reduce_2qbf_to_ue(
                    nx, ny, terms, pi, qi, isolate_k0=True
                )
                assert ii == 0 and pi in li[0] and qi not in li[0]
                init_lab.add(pi)
                offset = len(m_adj) - 1
                sum_tm1 += ni - 1
                for succ in ai[0]:
                    assert succ != 0
                    m_adj[0].append(succ + offset)
                for u in range(1, ni):
                    m_adj.append([v + offset for v in ai[u]])
                    m_labels.append(li[u])
                periods.append(peri)
                xps.append(xpi)
                kinds.append(ki)
                gi, _ = eval_crt_structure_fast(ai, li, 0, pi, qi, peri, xpi, ki)
                assert gi == seq_truth[i]
                ind_results.append(gi)
            m_labels[0] = frozenset(init_lab)
            assert len(m_adj) == 1 + sum_tm1
            # Evaluate each p_i U_E q_i in the MERGED structure K!
            merged_z = []
            for i in range(s):
                pi = "p_" + str(i + 1)
                qi = "q_" + str(i + 1)
                gi_m, _ = eval_crt_structure_fast(
                    m_adj, m_labels, 0, pi, qi, periods[i], xps[i], kinds[i]
                )
                # Also cross-check bitmask evaluator on merged K!
                gi_b, _ = eval_ue_bitmask_upto(m_adj, m_labels, 0, pi, qi, periods[i])
                assert gi_m == gi_b == ind_results[i], (s, c, i, gi_m, gi_b, ind_results[i])
                merged_z.append(gi_m)
            pval, hits = eval_parity_formula(merged_z)
            assert hits == [s - c]
            assert pval == ((c % 2) == 1)
            merged_checked += 1

    print(
        "SUITE3_THEOREM2_WAGNER=PASS patterns="
        + str(patterns_checked)
        + " merged="
        + str(merged_checked)
        + " phi_sizes_s1_6="
        + str(sizes)
    )


def suite4_shortening_and_dead_ends():
    # 1. Dead-end pruning sanity checks
    # Graph: 0 -> 1 -> 2 (dead end), 0 -> 3 -> 3 (self-loop), 3 -> 4 (dead end)
    adj_d = [[1, 3], [2], [], [3, 4], []]
    lab_d = [
        frozenset(("p",)),
        frozenset(("q",)),  # q only on dead-end branch!
        frozenset(),
        frozenset(),
        frozenset(("q",)),
    ]
    pruned = prune_dead_ends(5, adj_d, lab_d, 0)
    assert pruned is not None
    n2, a2, l2, i2 = pruned
    assert n2 == 2
    res_d, _, _ = eval_ue_subset_bfs(a2, l2, i2, "p", "q")
    assert not res_d

    # Graph where t_I itself is on a dead-end chain
    pruned_none = prune_dead_ends(3, [[1], [2], []], [frozenset(("q",))] * 3, 0)
    assert pruned_none is None

    # 2. Tight non-unary graph (n = 4) where minimum witness k_min = 5 > |T| = 4!
    #    k=5 paths: (0,0,0,1,2,3) covers j={0,1,2,4}; (0,1,2,3,2,3) covers j={0,2,3,4}.
    adj_s = [[0, 1], [2], [1, 3], [2]]
    lab_s = [
        frozenset(("p",)),
        frozenset(),
        frozenset(("p",)),
        frozenset(("p", "q")),
    ]
    ok_b, k_b = eval_ue_bitmask_upto(adj_s, lab_s, 0, "p", "q", 16)
    assert ok_b and k_b == 5, (ok_b, k_b)
    assert k_b > len(adj_s) and k_b < (1 << len(adj_s))
    ok_sb, k_sb, seq_sb = eval_ue_subset_bfs(adj_s, lab_s, 0, "p", "q")
    assert ok_sb and k_sb == 5
    verify_fb_sequence(adj_s, lab_s, 0, "p", "q", seq_sb)
    assert eval_ue_explicit_k(adj_s, lab_s, 0, "p", "q", 5)
    for kk in range(5):
        assert not eval_ue_explicit_k(adj_s, lab_s, 0, "p", "q", kk)

    # 3. Non-unary graph with subset-BFS and explicit shortening splice (incl. b = k!)
    #    4-state non-unary Kripke structure: 0 -> {1, 2}, 1 -> {2, 3}, 2 -> {1, 3}, 3 -> {0}
    adj_nu = [[1, 2], [2, 3], [1, 3], [0]]
    lab_nu = [
        frozenset(("p",)),
        frozenset(),
        frozenset(("p",)),
        frozenset(("q",)),
    ]
    ok_nu, k_nu, seq_nu = eval_ue_subset_bfs(adj_nu, lab_nu, 0, "p", "q")
    assert ok_nu and k_nu < (1 << 4)
    verify_fb_sequence(adj_nu, lab_nu, 0, "p", "q", seq_nu)
    ok_nb, k_nb = eval_ue_bitmask_upto(adj_nu, lab_nu, 0, "p", "q", 16)
    assert ok_nb and k_nb == k_nu

    # Test shortening splice directly when S_a == S_b including b == k!
    # Construct a length-3 sequence S0={0}, S1={1,2}, S2={1,2}, S3={3} (a=1, b=2 < k)
    seq_mid = (1 << 0, (1 << 1) | (1 << 2), (1 << 1) | (1 << 2), 1 << 3)
    verify_fb_sequence(adj_nu, lab_nu, 0, "p", "q", seq_mid)
    short_mid = seq_mid[:2] + seq_mid[3:]
    verify_fb_sequence(adj_nu, lab_nu, 0, "p", "q", short_mid)
    assert len(short_mid) < len(seq_mid)

    # Test b == k splice: lab with q at 3, self-loop 3 -> 3, p at 3!
    adj_bk = [[1], [2], [2]]
    lab_bk = [frozenset(("p",)), frozenset(("p", "q")), frozenset(("p", "q"))]
    seq_bk = (1 << 0, 1 << 1, 1 << 2, 1 << 2)  # S_2 == S_3 == {2} (b == k!)
    verify_fb_sequence(adj_bk, lab_bk, 0, "p", "q", seq_bk)
    short_bk = seq_bk[:3]  # drop S_3 since S_2 == S_3
    verify_fb_sequence(adj_bk, lab_bk, 0, "p", "q", short_bk)
    assert len(short_bk) == 3

    print(
        "SUITE4_SHORTENING_DEADENDS=PASS k_gt_n="
        + str(k_b)
        + "_gt_"
        + str(len(adj_s))
        + " nu_kmin="
        + str(k_nu)
        + " splice_mid_bk=OK"
    )


def main():
    ast_self_audit()
    suite1_theorem1_edge_cases()
    suite2_theorem1_lcg_balanced()
    suite3_theorem2_wagner()
    suite4_shortening_and_dead_ends()
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
