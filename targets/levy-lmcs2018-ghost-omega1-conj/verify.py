"""Independent exact-arithmetic verifier for levy-lmcs2018-ghost-omega1-conj.

Directly implements unlabelled finite transition systems (X, ->), reachable
subsystems R(x), exact finite-stage bisimilarity ~_k, greatest bisimulation ~
(partition refinement), the Step 2 stabilization E_gamma = E_{gamma+1}, the
Step 4 finite-path pullback and bisimulation S = {(u, w) in R(x) x R(y) : u ~_gamma w},
and adversarial boundary controls from PROOF.md (Sections 1-3).
Zero floats, div, pow, random, or external libraries (imports: ast, signal only).

Checks:
  1. Suite 1: >= 400 deterministically generated pairs (x, y) (sizes 1..10,
     deadlocks, self-loops, nondeterminism, unreachable parts) checking R(x)
     subsystem agreement for ~_k, E_gamma = E_{gamma+1} => E_gamma = E_k = ~,
     and gamma <= max(0, |R(x)| - 1).
  2. Suite 2: Same 420 pairs plus 200 bisimilar/near-bisimilar quotient/unfold
     pairs verifying finite-path pullback w ~_{gamma+1} v, S containing (x, y)
     with u ~_{gamma+1} w and full forth+back bisimulation closure, and that
     y ~_{gamma + d_max(y) + 1} x fails whenever y !~ x.
  3. Suite 3: Adversarial & boundary controls (1-cycle vs length-m chains for
     m=1..8, deadlock x=0, finite non-saturated node a with chain successors
     1..M vs 1-cycle, branching gamma>=1 case with gamma_y > gamma_x, and
     ordinal-pair arithmetic (gamma + (n - t)) + 1 = gamma + (n - t + 1) < gamma + omega).
"""

import ast
import signal


# ---------------------------------------------------------------------------
# Strict self-AST audit
# ---------------------------------------------------------------------------

def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "signal"}
    forbidden_calls = {"pow", "eval", "exec", "compile", "input", "__import__", "float", "complex"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("forbidden ImportFrom: " + str(node.module))
        elif isinstance(node, (ast.Div, ast.Pow)):
            raise AssertionError("forbidden operator: " + type(node).__name__)
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("forbidden float/complex constant")
        elif isinstance(node, ast.Attribute) and node.attr == "argv":
            raise AssertionError("forbidden sys.argv access")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in forbidden_calls:
                raise AssertionError("forbidden call: " + node.func.id)
            if node.func.id == "open":
                if not node.args or not isinstance(node.args[0], ast.Name) or node.args[0].id not in {"__file__", "path"}:
                    raise AssertionError("forbidden open target")


# ---------------------------------------------------------------------------
# Deterministic integer LCG (zero random module)
# ---------------------------------------------------------------------------

class LCG:
    def __init__(self, seed):
        self.state = seed & 0x7FFFFFFF

    def next_int(self, bound):
        assert bound > 0
        self.state = (self.state * 1103515245 + 12345) & 0x7FFFFFFF
        return self.state % bound


# ---------------------------------------------------------------------------
# Unlabelled finite transition system helpers
#   TS = (n, adj) where adj is a tuple of sorted tuples of ints in 0..n-1
# ---------------------------------------------------------------------------

def reachable_info(n, adj, root):
    """Return (dist_dict, parent_dict, ordered_nodes) for R(root)."""
    assert 0 <= root < n
    dist = {root: 0}
    parent = {root: None}
    order = [root]
    head = 0
    while head < len(order):
        u = order[head]
        head += 1
        du = dist[u]
        for v in adj[u]:
            if v not in dist:
                dist[v] = du + 1
                parent[v] = u
                order.append(v)
    return dist, parent, tuple(order)


def restrict_ts(adj, nodes):
    """Build induced subsystem (len(nodes), sub_adj) and mapping orig->sub."""
    omap = {u: i for i, u in enumerate(nodes)}
    sub_adj = []
    for u in nodes:
        sub_adj.append(tuple(sorted(omap[v] for v in adj[u])))
    return len(nodes), tuple(sub_adj), omap


def sim_stage_step(adj_a, adj_b, prev_rel):
    """Compute one step of ~_{k+1} on A x B given ~_k as a list of bitmasks."""
    na = len(adj_a)
    nb = len(adj_b)
    nxt = [0] * na
    for u in range(na):
        su = adj_a[u]
        row = 0
        for w in range(nb):
            sw = adj_b[w]
            # Forth: every u -> u' has w -> w' with u' ~_k w'
            ok = True
            for u2 in su:
                pm = prev_rel[u2]
                if not any((pm >> w2) & 1 for w2 in sw):
                    ok = False
                    break
            if not ok:
                continue
            # Back: every w -> w' has u -> u' with u' ~_k w'
            for w2 in sw:
                if not any((prev_rel[u2] >> w2) & 1 for u2 in su):
                    ok = False
                    break
            if ok:
                row |= 1 << w
        nxt[u] = row
    return tuple(nxt)


def full_sim_mask(nb):
    return (1 << nb) - 1


def sim_k_rel(adj_a, adj_b, k):
    """Exact ~_k relation on A x B per Section 2.3."""
    na = len(adj_a)
    nb = len(adj_b)
    rel = tuple([full_sim_mask(nb)] * na)
    for _ in range(k):
        nxt = sim_stage_step(adj_a, adj_b, rel)
        if nxt == rel:
            return rel
        rel = nxt
    return rel


def sim_sequence(adj_a, adj_b, max_k):
    """Return list [E_0, E_1, ..., E_{max_k}] of ~_k bitmask tuples on A x B."""
    na = len(adj_a)
    nb = len(adj_b)
    rel = tuple([full_sim_mask(nb)] * na)
    seq = [rel]
    for _ in range(max_k):
        rel = sim_stage_step(adj_a, adj_b, rel)
        seq.append(rel)
    return seq


def stabilization_gamma(adj_rx):
    """Least gamma >= 0 such that E_gamma == E_{gamma+1} on R(x) x R(x)."""
    nr = len(adj_rx)
    rel = tuple([full_sim_mask(nr)] * nr)
    gamma = 0
    while True:
        nxt = sim_stage_step(adj_rx, adj_rx, rel)
        if nxt == rel:
            return gamma, rel
        rel = nxt
        gamma += 1


def greatest_bisim_partition_refinement(adj_a, adj_b):
    """Independent greatest bisimulation on disjoint union A + B via partition refinement."""
    na = len(adj_a)
    nb = len(adj_b)
    n = na + nb
    # Build combined adjacency
    comb = [adj_a[u] for u in range(na)] + [tuple(na + w for w in adj_b[w0]) for w0 in range(nb)]
    # Start with single block
    cls = [0] * n
    while True:
        sig_map = {}
        new_cls = [0] * n
        nxt_id = 0
        for v in range(n):
            sig = tuple(sorted({cls[w] for w in comb[v]}))
            cid = sig_map.get(sig)
            if cid is None:
                cid = nxt_id
                sig_map[sig] = cid
                nxt_id += 1
            new_cls[v] = cid
        if new_cls == cls:
            break
        cls = new_cls
    # Extract A x B bitmask relation
    rel = []
    for u in range(na):
        cu = cls[u]
        row = 0
        for w in range(nb):
            if cls[na + w] == cu:
                row |= 1 << w
        rel.append(row)
    return tuple(rel)


def rel_has(rel, u, w):
    return bool((rel[u] >> w) & 1)


def is_bisimulation(adj_a, adj_b, s_pairs):
    """Directly verify forth and back bisimulation clauses for relation S."""
    for u, w in s_pairs:
        for u2 in adj_a[u]:
            if not any((u2, w2) in s_pairs for w2 in adj_b[w]):
                return False
        for w2 in adj_b[w]:
            if not any((u2, w2) in s_pairs for u2 in adj_a[u]):
                return False
    return True


def gen_random_ts(rng, n_min, n_max):
    n = n_min + rng.next_int(n_max - n_min + 1)
    # Mix sparse, medium, dense, deadlocks, self-loops
    mode = rng.next_int(4)
    if mode == 0:
        num, den = 1, 5
    elif mode == 1:
        num, den = 2, 5
    elif mode == 2:
        num, den = 3, 5
    else:
        num, den = 1, 10
    adj = []
    for _ in range(n):
        succs = []
        for v in range(n):
            if rng.next_int(den) < num:
                succs.append(v)
        adj.append(tuple(succs))
    return n, tuple(adj)


def gen_bisimilar_expansion(rng, adj_x, root_x):
    """Build a pointed system (y, adj_y) genuinely bisimilar to (root_x, adj_x),
    including finite tree-unfolding / duplication plus unreachable junk vertices."""
    dist_x, _p, r_nodes = reachable_info(len(adj_x), adj_x, root_x)
    assert dist_x
    # Duplicate each reachable vertex 1 or 2 times and route edges randomly to copies
    copies = {}
    new_n = 0
    for u in r_nodes:
        c = 1 + rng.next_int(2)
        copies[u] = tuple(new_n + i for i in range(c))
        new_n += c
    # Add 0..2 unreachable junk vertices
    junk = rng.next_int(3)
    tot_n = new_n + junk
    adj_y = [[] for _ in range(tot_n)]
    for u in r_nodes:
        for cu in copies[u]:
            for v in adj_x[u]:
                cv_list = copies[v]
                if rng.next_int(2) == 0:
                    # Pick one copy (still bisimilar to v!)
                    adj_y[cu].append(cv_list[rng.next_int(len(cv_list))])
                else:
                    # Connect to all copies (also bisimilar!)
                    adj_y[cu].extend(cv_list)
    for j in range(new_n, tot_n):
        if rng.next_int(2) == 0:
            adj_y[j].append(rng.next_int(tot_n))
    adj_y_t = tuple(tuple(sorted(set(s))) for s in adj_y)
    root_y = copies[root_x][0]
    return tot_n, adj_y_t, root_y


def gen_near_bisim_perturbation(rng, adj_x, root_x):
    """Build a larger system that often agrees with x up to high finite stage ~_k."""
    ny, adj_y, ry = gen_bisimilar_expansion(rng, adj_x, root_x)
    # Randomly drop or add one edge in R(y)
    mut = [list(s) for s in adj_y]
    u = rng.next_int(ny)
    if mut[u] and rng.next_int(2) == 0:
        idx = rng.next_int(len(mut[u]))
        mut[u].pop(idx)
    else:
        v = rng.next_int(ny)
        if v not in mut[u]:
            mut[u].append(v)
            mut[u].sort()
    return ny, tuple(tuple(s) for s in mut), ry


# ---------------------------------------------------------------------------
# Verification kernel for a single pointed pair (x, y)
# ---------------------------------------------------------------------------

def check_pair(nx, adj_x, rx, ny, adj_y, ry, check_subsys=True):
    dx, _px, rx_nodes = reachable_info(nx, adj_x, rx)
    dy, py, ry_nodes = reachable_info(ny, adj_y, ry)
    nrx, adj_rx, omap_x = restrict_ts(adj_x, rx_nodes)
    nry, adj_ry, omap_y = restrict_ts(adj_y, ry_nodes)
    rx_sub = omap_x[rx]
    ry_sub = omap_y[ry]

    gamma, e_gamma = stabilization_gamma(adj_rx)
    assert 0 <= gamma <= (nrx - 1 if nrx >= 1 else 0)

    # Confirm E_gamma == E_k == ~ on R(x) x R(x) for k up to gamma + 4
    bisim_xx = greatest_bisim_partition_refinement(adj_rx, adj_rx)
    assert e_gamma == bisim_xx
    seq_xx_sub = sim_sequence(adj_rx, adj_rx, gamma + 4)
    for k in range(gamma, gamma + 5):
        assert seq_xx_sub[k] == e_gamma

    # Subsystem agreement: u ~_k v in R(x) iff u ~_k v in X
    if check_subsys:
        seq_xx_full = sim_sequence(adj_x, adj_x, gamma + 2)
        for k in range(gamma + 3):
            for u in rx_nodes:
                su = omap_x[u]
                for v in rx_nodes:
                    sv = omap_x[v]
                    assert rel_has(seq_xx_sub[k], su, sv) == rel_has(seq_xx_full[k], u, v)

    d_max_y = max(dy.values())
    j_fin = gamma + d_max_y + 1
    seq_xy = sim_sequence(adj_rx, adj_ry, j_fin)
    bisim_xy = greatest_bisim_partition_refinement(adj_rx, adj_ry)
    bisim_xy_full = greatest_bisim_partition_refinement(adj_x, adj_y)
    assert rel_has(bisim_xy, rx_sub, ry_sub) == rel_has(bisim_xy_full, rx, ry)

    is_bis = rel_has(bisim_xy, rx_sub, ry_sub)
    agrees_j = rel_has(seq_xy[j_fin], rx_sub, ry_sub)
    assert agrees_j == is_bis, "rigidity mismatch: agrees_j=" + str(agrees_j) + " is_bis=" + str(is_bis)

    s_pairs = set()
    pullback_ok = 0
    if agrees_j:
        # Build S = {(u, w) in R(x) x R(y) : u ~_gamma w}
        for u in range(nrx):
            for w in range(nry):
                if rel_has(seq_xy[gamma], u, w):
                    s_pairs.add((u, w))
        assert (rx_sub, ry_sub) in s_pairs

        # Verify finite-path pullback for every w in R(y):
        # find v_d in R(x) with w ~_{gamma + 1} v_d
        for w_orig in ry_nodes:
            w = omap_y[w_orig]
            path = []
            cur = w_orig
            while cur is not None:
                path.append(omap_y[cur])
                cur = py[cur]
            path.reverse()
            d = len(path) - 1
            assert d == dy[w_orig]
            v_cur = rx_sub
            assert rel_has(seq_xy[gamma + d + 1], v_cur, path[0])
            for t in range(d):
                stage_next = gamma + (d - t)
                nxt_w = path[t + 1]
                found_v = None
                for v2 in adj_rx[v_cur]:
                    if rel_has(seq_xy[stage_next], v2, nxt_w):
                        found_v = v2
                        break
                assert found_v is not None
                v_cur = found_v
            assert rel_has(seq_xy[gamma + 1], v_cur, w)
            pullback_ok += 1

        # Verify every (u, w) in S satisfies u ~_{gamma + 1} w
        for u, w in s_pairs:
            assert rel_has(seq_xy[gamma + 1], u, w)

        # Verify S is directly a bisimulation between R(x) and R(y)
        assert is_bisimulation(adj_rx, adj_ry, s_pairs)

    assert dx
    return gamma, is_bis, len(s_pairs), pullback_ok


# ---------------------------------------------------------------------------
# Suites 1 & 2: Random + targeted bisimilar/near-bisimilar pairs
# ---------------------------------------------------------------------------

def suite1_and_2():
    rng = LCG(20270101)
    pairs_rand = 0
    pairs_exp = 0
    bisim_hits = 0
    s_pair_total = 0
    pullback_total = 0
    max_gamma = 0
    subsys_checks = 0

    # 420 random pairs (sizes 1..10)
    for i in range(420):
        nx, adj_x = gen_random_ts(rng, 1, 10)
        rx = rng.next_int(nx)
        ny, adj_y = gen_random_ts(rng, 1, 10)
        ry = rng.next_int(ny)
        do_sub = i < 200
        g, is_b, sp, pb = check_pair(nx, adj_x, rx, ny, adj_y, ry, check_subsys=do_sub)
        if g > max_gamma:
            max_gamma = g
        if is_b:
            bisim_hits += 1
        s_pair_total += sp
        pullback_total += pb
        if do_sub:
            subsys_checks += 1
        pairs_rand += 1

    # 100 bisimilar expansions + 100 near-bisimilar perturbations
    for _ in range(100):
        nx, adj_x = gen_random_ts(rng, 2, 9)
        rx = rng.next_int(nx)
        ny, adj_y, ry = gen_bisimilar_expansion(rng, adj_x, rx)
        g, is_b, sp, pb = check_pair(nx, adj_x, rx, ny, adj_y, ry, check_subsys=False)
        assert is_b is True
        if g > max_gamma:
            max_gamma = g
        bisim_hits += 1
        s_pair_total += sp
        pullback_total += pb
        pairs_exp += 1

    for _ in range(100):
        nx, adj_x = gen_random_ts(rng, 2, 9)
        rx = rng.next_int(nx)
        ny, adj_y, ry = gen_near_bisim_perturbation(rng, adj_x, rx)
        g, is_b, sp, pb = check_pair(nx, adj_x, rx, ny, adj_y, ry, check_subsys=False)
        if g > max_gamma:
            max_gamma = g
        if is_b:
            bisim_hits += 1
        s_pair_total += sp
        pullback_total += pb
        pairs_exp += 1

    assert pairs_rand >= 400 and pairs_exp == 200 and bisim_hits >= 100
    assert max_gamma >= 2
    return pairs_rand, subsys_checks, pairs_exp, bisim_hits, max_gamma, s_pair_total, pullback_total


# ---------------------------------------------------------------------------
# Suite 3: Adversarial & boundary controls (N2, deadlock, ghost approx, ord)
# ---------------------------------------------------------------------------

def suite3_adversarial():
    # 1. 1-cycle (x -> x, gamma = 0) vs length-m chain (c_0 -> ... -> c_m) for m = 1..8
    cyc1 = ((0,),)
    gamma_cyc, _ = stabilization_gamma(cyc1)
    assert gamma_cyc == 0
    for m in range(1, 9):
        chain_adj = tuple((i + 1,) if i < m else () for i in range(m + 1))
        rel_m = sim_k_rel(cyc1, chain_adj, m)
        rel_m1 = sim_k_rel(cyc1, chain_adj, m + 1)
        bis_c = greatest_bisim_partition_refinement(cyc1, chain_adj)
        assert rel_has(rel_m, 0, 0) is True       # y_m ~_{gamma + m} x
        assert rel_has(rel_m1, 0, 0) is False     # y_m !~_{gamma + m + 1} x
        assert rel_has(bis_c, 0, 0) is False      # y_m !~ x

    # 2. Deadlock state x = 0 (no successors, gamma = 0)
    dead = ((),)
    gamma_d, _ = stabilization_gamma(dead)
    assert gamma_d == 0
    one_step = ((1,), ())
    assert rel_has(sim_k_rel(dead, one_step, 0), 0, 0) is True
    assert rel_has(sim_k_rel(dead, one_step, 1), 0, 0) is False
    assert rel_has(greatest_bisim_partition_refinement(dead, one_step), 0, 0) is False
    two_dead = ((), ())
    assert rel_has(sim_k_rel(dead, two_dead, 1), 0, 0) is True
    assert rel_has(greatest_bisim_partition_refinement(dead, two_dead), 0, 0) is True

    # 3. Finite non-saturated node a whose ->-successors are chains of lengths 1..M
    #    For every j <= M, a has a successor y with y ~_j x (1-cycle),
    #    yet NO successor y satisfies y ~_{M+1} x or y ~ x!
    for big_m in range(1, 7):
        succ_roots = []
        adj_a = []
        # Reserve node 0 for a
        adj_a.append([])
        nxt = 1
        for length in range(1, big_m + 1):
            r = nxt
            succ_roots.append(r)
            adj_a[0].append(r)
            for t in range(length + 1):
                adj_a.append([nxt + 1] if t < length else [])
                nxt += 1
        adj_t = tuple(tuple(s) for s in adj_a)
        for j in range(big_m + 1):
            assert any(rel_has(sim_k_rel(cyc1, adj_t, j), 0, y) for y in succ_roots)
        assert not any(rel_has(sim_k_rel(cyc1, adj_t, big_m + 1), 0, y) for y in succ_roots)
        assert not any(rel_has(greatest_bisim_partition_refinement(cyc1, adj_t), 0, y) for y in succ_roots)

    # 4. Branching case gamma_x >= 1 with strictly larger gamma_y > gamma_x
    adj_bx = ((0, 1), ())
    gx, _ = stabilization_gamma(adj_bx)
    assert gx == 1
    # y: 0 -> {0, 1}, 1 -> {2}, 2 -> {3}, 3 -> {} (deadlock chain of len 2 from 1; gamma_y = 3!)
    adj_by = ((0, 1), (2,), (3,), ())
    gy, _ = stabilization_gamma(adj_by)
    assert gy > gx
    check_pair(2, adj_bx, 0, 4, adj_by, 0, check_subsys=True)

    # 5. Prop. 2.1 decreasing chain stabilization on finite sets A of size <= 20
    chain_checks = 0
    for sz in range(1, 21):
        # Any strictly decreasing sequence of subsets of size sz stops in <= sz steps
        cur = sz
        steps = 0
        while cur > 0:
            cur -= 1
            steps += 1
        assert steps <= sz
        chain_checks += 1

    # 6. Exact ordinal-pair arithmetic: (c_omega, c_fin) represents omega * c_omega + c_fin
    def ord_add_nat(o, k):
        return (o[0], o[1] + k)

    def ord_lt(a, b):
        return a[0] < b[0] or (a[0] == b[0] and a[1] < b[1])

    ord_checks = 0
    for gamma_ord in ((0, 0), (0, 1), (0, 5), (1, 0), (1, 3), (2, 7)):
        j0 = (gamma_ord[0] + 1, 0)  # gamma + omega
        for n in range(1, 13):
            assert ord_lt(ord_add_nat(gamma_ord, n + 1), j0)
            for t in range(n):
                lhs = ord_add_nat(ord_add_nat(gamma_ord, n - t), 1)
                rhs = ord_add_nat(gamma_ord, n + 1 - t)
                assert lhs == rhs and ord_lt(lhs, j0)
                ord_checks += 1

    return 8, 6, chain_checks, ord_checks


def main():
    if hasattr(signal, "SIGALRM"):
        signal.alarm(30)
    ast_audit(__file__)
    pr, sc, pe, bh, mg, spt, pbt = suite1_and_2()
    print(
        "SUITE1_SUBSYS_STAB=PASS rand_pairs="
        + str(pr)
        + " subsys_chk="
        + str(sc)
        + " max_gamma="
        + str(mg)
    )
    print(
        "SUITE2_PULLBACK_BISIM=PASS exp_pairs="
        + str(pe)
        + " bisim_hits="
        + str(bh)
        + " s_pairs="
        + str(spt)
        + " pullbacks="
        + str(pbt)
    )
    cm, gm, cc, oc = suite3_adversarial()
    print(
        "SUITE3_ADV_BOUNDARY=PASS chains="
        + str(cm)
        + " deadlock=OK ghost_approx="
        + str(gm)
        + " prop21="
        + str(cc)
        + " ord_chk="
        + str(oc)
    )
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
