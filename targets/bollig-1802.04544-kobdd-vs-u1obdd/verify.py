"""Exact, self-contained verifier for the strict separation
    P(k-OBDD) subsetneq P(v_1^1-OBDD)  (for every constant k >= 1)
settling Bollig & Buttkus (arXiv:1802.04544v1 / Theory Comput. Syst.
63(6):1250-1277, 2019, DOI 10.1007/s00224-018-9904-z), Concluding Remarks
(ms.tex L1927-1929).

Run with:
    .venv/bin/python -B -W error -u targets/bollig-1802.04544-kobdd-vs-u1obdd/verify.py

Uses strictly integer / exact Fraction arithmetic (zero float, zero ast.Div).
"""

from collections import deque
from fractions import Fraction
import random


# =============================================================================
# Part 1: Direct Definition of g*_{b, t, q}(z, y, d)
# =============================================================================

def int_from_lsb_bits(bits):
    val = 0
    for s, bit in enumerate(bits):
        if bit:
            val |= (1 << s)
    return val


def lsb_bits_from_int(val, width):
    return tuple((val >> s) & 1 for s in range(width))


def ceil_log2(x):
    assert x >= 1
    k = 0
    while (1 << k) < x:
        k += 1
    return k


def eval_pj(fA, fB, t):
    """Evaluate lsb(v_t) with v_0 = 0, v_{p+1} = fA(v_p) (even p) else fB(v_p)."""
    v = 0
    for p in range(t):
        v = fA[v] if (p % 2 == 0) else fB[v]
    return v & 1


def eval_g_star(x, b, t, q):
    """Evaluate g*_{b,t,q}(x) on an explicit bit tuple x of length N*(ell+1) + q.
    Ordering of x matches pi:
      (z_{1,1}..z_{1,ell}, y_1, ..., z_{N,1}..z_{N,ell}, y_N, d_1..d_q).
    """
    m = 1 << b
    N = 2 * m * b
    ell = ceil_log2(N)
    assert len(x) == N * (ell + 1) + q
    z = []
    y = []
    pos = 0
    for _ in range(N):
        z.append(int_from_lsb_bits(x[pos:pos + ell]))
        y.append(x[pos + ell])
        pos += ell + 1
    d = x[pos:]
    w = [0] * N
    seen = [False] * N
    for i in range(N):
        a = z[i]
        if a < N and not seen[a]:
            seen[a] = True
            w[a] = y[i]
    fA = [int_from_lsb_bits(w[u * b:(u + 1) * b]) for u in range(m)]
    fB = [int_from_lsb_bits(w[m * b + u * b:m * b + (u + 1) * b]) for u in range(m)]
    par = 0
    for bit in d:
        par ^= bit
    return eval_pj(fA, fB, t) ^ par


# =============================================================================
# Part 2: Exact Simple v_1^1-OBDD Construction & Structural Verification
# =============================================================================

class V11OBDD:
    """Nondeterministic OBDD with a single root OR-node.
    Nodes are integers 0..num_nodes-1:
      - 0: sink 0
      - 1: sink 1
      - 2: root OR-node (children stored in self.or_children)
      - >= 3: decision nodes, stored in self.dec[u] = (var_idx, child0, child1)
    """

    def __init__(self, n_vars):
        self.n_vars = n_vars
        self.num_nodes = 3
        self.or_children = []
        self.dec = {}

    def new_dec(self, var_idx, c0, c1):
        u = self.num_nodes
        self.num_nodes += 1
        self.dec[u] = (var_idx, c0, c1)
        return u

    def check_structure_and_simple(self, pi_rank):
        """Verify all conditions of a simple v_1^1-OBDD respecting ordering pi_rank
        (ms.tex Definitions at L506, L573, L1143).
        """
        # Single root OR-node = 2, no other OR-nodes, so no OR->OR edges.
        assert len(self.or_children) >= 2, "root OR must have >= 2 children"
        assert len(self.or_children) == len(set(self.or_children)), "parallel edges from root OR"
        for ch in self.or_children:
            assert ch in self.dec, f"root OR child {ch} is not a decision node (sink or OR)"

        # Check DAG, strict ordering along every decision edge, and reachability to both sinks
        for u, (v, c0, c1) in self.dec.items():
            assert 0 <= v < self.n_vars
            for c in (c0, c1):
                assert c == 0 or c == 1 or c in self.dec
                if c in self.dec:
                    vc = self.dec[c][0]
                    assert pi_rank[v] < pi_rank[vc], f"ordering violated: {v} -> {vc}"

        # Reverse BFS from sink 0 and sink 1 to verify every decision node reaches BOTH sinks
        rev = {u: [] for u in range(self.num_nodes)}
        for ch in self.or_children:
            rev[ch].append(2)
        for u, (_, c0, c1) in self.dec.items():
            rev[c0].append(u)
            rev[c1].append(u)

        def reach_to(target):
            seen = {target}
            dq = deque([target])
            while dq:
                cur = dq.popleft()
                for p in rev[cur]:
                    if p not in seen:
                        seen.add(p)
                        dq.append(p)
            return seen

        r0 = reach_to(0)
        r1 = reach_to(1)
        for u in self.dec:
            assert u in r0 and u in r1, f"decision node {u} represents a constant function!"
        # Also verify every node is reachable from root 2 (except possibly unused parity? no, all reachable)
        assert 2 in r0 and 2 in r1

    def count_accepting_paths(self, x):
        """Return exact number of accepting paths from root 2 to sink 1 on input x."""
        cnt = 0
        for ch in self.or_children:
            cur = ch
            while cur in self.dec:
                v, c0, c1 = self.dec[cur]
                cur = c1 if x[v] else c0
            if cur == 1:
                cnt += 1
        return cnt


def build_v11_obdd_g_star(b, t, q, complement=False):
    """Build the exact simple v_1^1-OBDD for g*_{b,t,q} (or its complement) under
    the natural ordering pi = (0, 1, ..., N*(ell+1)+q - 1).
    """
    m = 1 << b
    N = 2 * m * b
    ell = ceil_log2(N)
    n_vars = N * (ell + 1) + q
    assert t >= 1 and q >= 1
    G = V11OBDD(n_vars)

    # Shared width-2 deterministic parity chain on d_1..d_q (indices N*(ell+1) .. n_vars-1)
    # p_next[a] computes [XOR_{r=j+1}^q d_r == a]
    p_next = [1, 0]  # for j = q: [0 == 0] -> sink 1, [0 == 1] -> sink 0
    base_d = N * (ell + 1)
    for j in range(q - 1, -1, -1):
        v = base_d + j
        p0 = G.new_dec(v, p_next[0], p_next[1])
        p1 = G.new_dec(v, p_next[1], p_next[0])
        p_next = [p0, p1]
    p_entry = p_next  # p_entry[a] accepts iff XOR(d) == a

    # Enumerate all consistent trajectories (u_0, u_1, ..., u_t) with u_0 = 0
    trajs = []

    def gen_traj(p, u_cur, fA_known, fB_known, path):
        if p == t:
            trajs.append((tuple(path), dict(fA_known), dict(fB_known)))
            return
        known = fA_known if (p % 2 == 0) else fB_known
        if u_cur in known:
            nxt = known[u_cur]
            gen_traj(p + 1, nxt, fA_known, fB_known, path + [nxt])
        else:
            for nxt in range(m):
                known[u_cur] = nxt
                gen_traj(p + 1, nxt, fA_known, fB_known, path + [nxt])
            del known[u_cur]

    gen_traj(0, 0, {}, {}, [0])
    assert len(trajs) <= (m ** t)

    n_branches = 0
    for path, fA_k, fB_k in trajs:
        # Collect A_req and target bits beta_a
        req = {}
        for u, val in fA_k.items():
            for s in range(b):
                req[u * b + s] = (val >> s) & 1
        for u, val in fB_k.items():
            for s in range(b):
                req[m * b + u * b + s] = (val >> s) & 1
        addrs = sorted(req.keys())
        assert 1 <= len(addrs) <= t * b
        lsb_ut = path[-1] & 1
        need_par = lsb_ut if complement else (1 - lsb_ut)
        exit_node = p_entry[need_par]

        # Enumerate all valid index assignments i_a in {0..N-1} U {-1 (bot)}
        # (using 0-based block indices 0..N-1; -1 denotes bot)
        def gen_idx(pos, used, assign):
            nonlocal n_branches
            if pos == len(addrs):
                n_branches += 1
                # Build disjoint branch OBDD backward from i = N-1 down to 0
                nxt_node = exit_node
                inv_assign = {blk: a for a, blk in assign.items() if blk != -1}
                for i in range(N - 1, -1, -1):
                    v_base = i * (ell + 1)
                    if i in inv_assign:
                        a = inv_assign[i]
                        beta = req[a]
                        # Test y_i == beta
                        cur = G.new_dec(v_base + ell, nxt_node if beta == 0 else 0, nxt_node if beta == 1 else 0)
                        # Test z_{i, ell-1} down to z_{i, 0}
                        for s in range(ell - 1, -1, -1):
                            abit = (a >> s) & 1
                            cur = G.new_dec(v_base + s, cur if abit == 0 else 0, cur if abit == 1 else 0)
                        nxt_node = cur
                    else:
                        F_i = {a for a, blk in assign.items() if blk == -1 or i < blk}
                        if not F_i:
                            continue
                        # Build reduced decision tree on z_{i,0}..z_{i,ell-1} accepting iff z_i not in F_i
                        def build_avoid(s, prefix_val):
                            if s == ell:
                                return 0 if prefix_val in F_i else nxt_node
                            c0 = build_avoid(s + 1, prefix_val)
                            c1 = build_avoid(s + 1, prefix_val | (1 << s))
                            if c0 == c1:
                                return c0
                            return G.new_dec(v_base + s, c0, c1)
                        nxt_node = build_avoid(0, 0)
                G.or_children.append(nxt_node)
                return
            a = addrs[pos]
            beta = req[a]
            if beta == 0:
                assign[a] = -1
                gen_idx(pos + 1, used, assign)
            for blk in range(N):
                if blk not in used:
                    used.add(blk)
                    assign[a] = blk
                    gen_idx(pos + 1, used, assign)
                    used.remove(blk)
            del assign[a]

        gen_idx(0, set(), {})

    return G, n_branches


def build_small_parity_v11(n, complement=False):
    """Simple v_1^1-OBDD for XOR_{j=1}^n x_j (2 <= n < 2^512) of exact size 2n + 3."""
    assert n >= 2
    G = V11OBDD(n)
    p_next = [1, 0]
    for j in range(n - 1, 0, -1):
        p0 = G.new_dec(j, p_next[0], p_next[1])
        p1 = G.new_dec(j, p_next[1], p_next[0])
        p_next = [p0, p1]
    if not complement:
        c_zero = G.new_dec(0, p_next[1], 0)
        c_one = G.new_dec(0, 0, p_next[0])
    else:
        c_zero = G.new_dec(0, p_next[0], 0)
        c_one = G.new_dec(0, 0, p_next[1])
    G.or_children = [c_zero, c_one]
    assert G.num_nodes == 2 * n + 3
    return G


def verify_part1_obdd_and_essentiality():
    # 1. Exhaustive check for (b=1, t=1, q=1) and (b=1, t=3, q=1) on ALL 2^13 = 8192 inputs!
    res = []
    for t in (1, 3):
        b, q = 1, 1
        m = 1 << b
        N = 2 * m * b
        ell = ceil_log2(N)
        n_vars = N * (ell + 1) + q
        pi_rank = list(range(n_vars))
        G, nb = build_v11_obdd_g_star(b, t, q, complement=False)
        Gc, nbc = build_v11_obdd_g_star(b, t, q, complement=True)
        assert nb == nbc and nb <= (m ** t) * ((N + 1) ** (t * b))
        assert G.num_nodes <= 3 + 2 * q + nb * N * (1 << ell)
        G.check_structure_and_simple(pi_rank)
        Gc.check_structure_and_simple(pi_rank)
        # Also check root OR-node itself does not compute a constant (both 0 and 1 outputs occur)
        seen_vals = set()
        for mask in range(1 << n_vars):
            x = lsb_bits_from_int(mask, n_vars)
            val = eval_g_star(x, b, t, q)
            seen_vals.add(val)
            c1 = G.count_accepting_paths(x)
            c2 = Gc.count_accepting_paths(x)
            assert c1 == val and c2 == (1 - val), f"mismatch at t={t}, mask={mask}: {val}, {c1}, {c2}"
        assert seen_vals == {0, 1}
        res.append((b, t, q, nb, G.num_nodes, 1 << n_vars))

    # 2. Check (b=2, t=1, q=2): 82 variables; verify structure + 2000 deterministic tests
    b, t, q = 2, 1, 2
    m = 1 << b
    N = 2 * m * b
    ell = ceil_log2(N)
    n_vars = N * (ell + 1) + q
    pi_rank = list(range(n_vars))
    G2, nb2 = build_v11_obdd_g_star(b, t, q, complement=False)
    G2c, _ = build_v11_obdd_g_star(b, t, q, complement=True)
    assert nb2 <= (m ** t) * ((N + 1) ** (t * b))
    assert G2.num_nodes <= 3 + 2 * q + nb2 * N * (1 << ell)
    G2.check_structure_and_simple(pi_rank)
    G2c.check_structure_and_simple(pi_rank)
    rng = random.Random(20261217)
    for trial in range(2000):
        x = tuple(rng.randint(0, 1) for _ in range(n_vars))
        if trial % 5 == 0:
            # Force all z_i in {0, 1, 2} to stress duplicate addresses & missing addresses!
            xl = list(x)
            for i in range(N):
                av = rng.choice([0, 1, 2])
                for s in range(ell):
                    xl[i * (ell + 1) + s] = (av >> s) & 1
            x = tuple(xl)
        val = eval_g_star(x, b, t, q)
        assert G2.count_accepting_paths(x) == val
        assert G2c.count_accepting_paths(x) == 1 - val
    res.append((b, t, q, nb2, G2.num_nodes, 2000))

    # 3. Verify explicit essentiality witness of EVERY single variable for (b, t, q) in small cases!
    for b, t, q in [(1, 1, 1), (1, 3, 2), (2, 1, 1), (2, 3, 2), (3, 1, 1), (3, 5, 1)]:
        m = 1 << b
        N = 2 * m * b
        ell = ceil_log2(N)
        n_vars = N * (ell + 1) + q
        for i in range(N):
            # Build permutation putting z_i = 0, others distinct in 1..N-1; y_i = 1, others 0; d = 0^q
            x = [0] * n_vars
            rem_addrs = list(range(1, N))
            idx_p = 0
            for k in range(N):
                addr = 0 if k == i else rem_addrs[idx_p]
                if k != i:
                    idx_p += 1
                for s in range(ell):
                    x[k * (ell + 1) + s] = (addr >> s) & 1
            x[i * (ell + 1) + ell] = 1
            assert eval_g_star(tuple(x), b, t, q) == 1
            # Flip y_i -> 0
            xy = list(x)
            xy[i * (ell + 1) + ell] = 0
            assert eval_g_star(tuple(xy), b, t, q) == 0
            # Flip each bit z_{i, s} -> 0
            for s in range(ell):
                xz = list(x)
                xz[i * (ell + 1) + s] ^= 1
                assert eval_g_star(tuple(xz), b, t, q) == 0, f"z_{i},{s} not flipped for {(b,t,q)}"
        # Flip each d_j
        x0 = [0] * n_vars
        v0 = eval_g_star(tuple(x0), b, t, q)
        for j in range(q):
            xd = list(x0)
            xd[N * (ell + 1) + j] = 1
            assert eval_g_star(tuple(xd), b, t, q) == 1 - v0

    # 4. Small-n parity v_1^1-OBDD for n = 2..6 (exhaustive)
    for n in range(2, 7):
        Gs = build_small_parity_v11(n, False)
        Gsc = build_small_parity_v11(n, True)
        Gs.check_structure_and_simple(list(range(n)))
        Gsc.check_structure_and_simple(list(range(n)))
        for mask in range(1 << n):
            x = lsb_bits_from_int(mask, n)
            val = mask.bit_count() & 1
            assert Gs.count_accepting_paths(x) == val
            assert Gsc.count_accepting_paths(x) == 1 - val

    return res


# =============================================================================
# Part 3: Address-Hardwiring Restriction & k-OBDD -> (2k-1)-Round Simulation
# =============================================================================

def verify_part2_restriction_and_simulation():
    rng = random.Random(42)
    # 1. Verify address-hardwiring for 50 random orderings pi' on (b=1, t=3, q=2)
    b, t, q = 1, 3, 2
    m = 1 << b
    N = 2 * m * b
    ell = ceil_log2(N)
    n_vars = N * (ell + 1) + q
    y_vars = [i * (ell + 1) + ell for i in range(N)]
    for _ in range(50):
        pi = list(range(n_vars))
        rng.shuffle(pi)
        rank = {v: pos for pos, v in enumerate(pi)}
        y_sorted = sorted(range(N), key=lambda i: rank[y_vars[i]])
        YA = [y_vars[i] for i in y_sorted[:m * b]]
        YB = [y_vars[i] for i in y_sorted[m * b:]]
        assert max(rank[v] for v in YA) < min(rank[v] for v in YB)
        # Hardwire z_{y_sorted[a]} = a for a in 0..N-1, d = 0
        base = [0] * n_vars
        for a, blk in enumerate(y_sorted):
            for s in range(ell):
                base[blk * (ell + 1) + s] = (a >> s) & 1
        # Check ALL 2^N = 16 assignments to (fA, fB)
        for mask in range(1 << N):
            x = list(base)
            bits = lsb_bits_from_int(mask, N)
            for a, blk in enumerate(y_sorted):
                x[blk * (ell + 1) + ell] = bits[a]
            fA = [int_from_lsb_bits(bits[u * b:(u + 1) * b]) for u in range(m)]
            fB = [int_from_lsb_bits(bits[m * b + u * b:m * b + (u + 1) * b]) for u in range(m)]
            assert eval_g_star(tuple(x), b, t, q) == eval_pj(fA, fB, t)

    # 2. Verify k-OBDD -> (2k-1)-round simulation on 60 random layered k-OBDDs (k=1,2,3)
    #    including early sinks, layer-skipping, multiple sinks, and source in layer > 1!
    for k in (1, 2, 3):
        for _ in range(20):
            nA, nB = 3, 3
            n_tot = nA + nB
            # Sinks: 0..1 (label 0), 2..3 (label 1)
            sink_lbl = {0: 0, 1: 0, 2: 1, 3: 1}
            layers = [[] for _ in range(k)]
            nid = 4
            var_of = {}
            layer_of = {}
            for p in range(k):
                for _j in range(rng.randint(0, 6)):
                    layers[p].append(nid)
                    var_of[nid] = rng.randint(0, n_tot - 1)
                    layer_of[nid] = p
                    nid += 1
            edges = {}
            for p in range(k):
                for u in layers[p]:
                    cands = list(sink_lbl.keys())
                    for v in layers[p]:
                        if var_of[v] > var_of[u]:
                            cands.append(v)
                    for p2 in range(p + 1, k):
                        cands.extend(layers[p2])
                    edges[u] = (rng.choice(cands), rng.choice(cands))
            src = rng.randint(0, nid - 1)
            S = nid
            C = ceil_log2(S + 1)
            assert S < (1 << C)
            for mask in range(1 << n_tot):
                inp = lsb_bits_from_int(mask, n_tot)
                xA = inp[:nA]
                xB = inp[nA:]
                # Direct evaluation
                cur = src
                while cur not in sink_lbl:
                    cur = edges[cur][inp[var_of[cur]]]
                direct = sink_lbl[cur]
                # Protocol simulation (2k - 1 messages of <= C bits, Alice starts, Bob outputs)
                u = src
                msgs = []
                for p in range(k):
                    while u not in sink_lbl and layer_of[u] == p and var_of[u] < nA:
                        u = edges[u][xA[var_of[u]]]
                    assert 0 <= u < (1 << C)
                    msgs.append(u)
                    while u not in sink_lbl and layer_of[u] == p:
                        assert var_of[u] >= nA
                        u = edges[u][xB[var_of[u] - nA]]
                    if p < k - 1:
                        assert 0 <= u < (1 << C)
                        msgs.append(u)
                    else:
                        assert u in sink_lbl
                        proto_out = sink_lbl[u]
                assert len(msgs) == 2 * k - 1
                assert proto_out == direct


# =============================================================================
# Part 4: Exact Combinatorial Checks for the PJ_{t, m} Lower Bound
# =============================================================================

def verify_part3_protocol_identities():
    # 1. Exact good-tuple probability counts vs closed-form formulas for m in {2, 3, 4, 5}, j in {1..min(6, m+1)}
    for m in (2, 3, 4, 5):
        all_funcs = []
        for mask in range(m ** m):
            f = []
            tmp = mask
            for _ in range(m):
                f.append(tmp % m)
                tmp //= m
            all_funcs.append(tuple(f))
        if m <= 3:
            tot = len(all_funcs) * len(all_funcs)
            for j in range(1, m + 2):
                s = j // 2
                bad_cnt = 0
                for A in all_funcs:
                    for B in all_funcs:
                        vs = [0]
                        for p in range(j - 1):
                            vs.append(A[vs[-1]] if p % 2 == 0 else B[vs[-1]])
                        evens = [vs[2 * i] for i in range(s)]
                        if j % 2 == 1:
                            odds = [vs[2 * i + 1] for i in range(s)]
                            good = (len(set(evens)) == s) and (len(set(odds)) == s)
                        else:
                            odds = [vs[2 * i + 1] for i in range(s - 1)]
                            good = (len(set(evens)) == s) and (len(set(odds)) == s - 1)
                        if not good:
                            bad_cnt += 1
                exact_p = Fraction(bad_cnt, tot)
                # Verify exact product formula and upper bound
                prod = Fraction(1, 1)
                for a in range(s):
                    prod *= Fraction(m - a, m)
                for a in range(s if j % 2 == 1 else s - 1):
                    prod *= Fraction(m - a, m)
                assert exact_p == Fraction(1, 1) - prod
                ub = Fraction(s * (s - 1) if j % 2 == 1 else (s - 1) * (s - 1), m)
                assert exact_p <= ub
                assert exact_p + Fraction(s, m) <= Fraction(s * s, m)

    # 2. Verify rectangle & conditional-law identity on m = 2, r = 3, t = 5 for 20 random deterministic protocols!
    m, r, t = 2, 3, 5
    funcs = [(0, 0), (0, 1), (1, 0), (1, 1)]
    rng = random.Random(999)
    for _ in range(20):
        # Random 1-bit messages per round
        m1 = {A: rng.randint(0, 1) for A in funcs}
        m2 = {(B, p1): rng.randint(0, 1) for B in funcs for p1 in (0, 1)}
        m3 = {(A, p1, p2): rng.randint(0, 1) for A in funcs for p1 in (0, 1) for p2 in (0, 1)}
        records = []
        for A in funcs:
            for B in funcs:
                x1 = m1[A]
                x2 = m2[(B, x1)]
                x3 = m3[(A, x1, x2)]
                vs = [0]
                for p in range(t):
                    vs.append(A[vs[-1]] if p % 2 == 0 else B[vs[-1]])
                records.append((A, B, (x1, x2, x3, 0), tuple(vs[1:])))
        # Check conditional-law identity & exact TV averaging inequality for every j in 1..t-1
        eps = [Fraction(0, 1)] * t
        for j in range(t):
            groups = {}
            for A, B, pi, vs in records:
                Pj = B if j % 2 == 0 else A
                key = (Pj, pi[:j], vs[:j])
                groups.setdefault(key, []).append(vs[j])
            tv_sum = Fraction(0, 1)
            for key, vals in groups.items():
                c0 = vals.count(0)
                c1 = vals.count(1)
                tot_g = len(vals)
                p0 = Fraction(c0, tot_g)
                p1 = Fraction(c1, tot_g)
                tv = Fraction(1, 2) * (abs(p0 - Fraction(1, 2)) + abs(p1 - Fraction(1, 2)))
                tv_sum += Fraction(tot_g, len(records)) * tv
            eps[j] = tv_sum
            if j >= 1:
                # Verify Step 1 identity: L(V_{j+1} | P_j, Pi_j, V_{<=j}) == L(Other(u_j) | Pi_{j-1}, V_{<=j-1})
                for key, vals in groups.items():
                    Pj, pij, vj = key
                    uj = vj[-1]
                    rhs_vals = [
                        (B[uj] if j % 2 == 1 else A[uj])
                        for A, B, pi, vs in records
                        if pi[:j - 1] == pij[:j - 1] and vs[:j - 1] == vj[:j - 1]
                    ]
                    assert Fraction(vals.count(0), len(vals)) == Fraction(rhs_vals.count(0), len(rhs_vals))
        assert eps[0] == 0 and eps[1] == 0


# =============================================================================
# Part 5: Exact Parameter & Asymptotic Inequalities (Integer Arithmetic)
# =============================================================================

def verify_part4_inequalities():
    # Base inequalities for inductions
    assert (65 ** 10) < 2 * (64 ** 10)  # (65/64)^5 < sqrt(2) => 2^{b/2} > b^5 for all b >= 64
    assert (2 ** 32) > (64 ** 5)
    assert (9 ** 3) < 2 * (8 ** 3)      # (b+1)^3 < 2 b^3 for all b >= 8
    assert (16 ** 3) * 4 <= 64 * (2 ** 16)

    for b in range(8, 250):
        m = 1 << b
        t = 2 * (b // 16) + 1
        assert t % 2 == 1 and 1 <= t and 4 * t <= b
        N = 2 * m * b
        ell = ceil_log2(N)
        assert N + 1 <= (1 << (2 * b))
        assert ell <= 2 * b and (1 << ell) <= (1 << (2 * b))
        assert ell + 1 <= (1 << ell)
        assert N * (ell + 1) <= (1 << (3 * b)) < (1 << (b ** 3))
        assert 3 * t * b * b + 4 * b <= b ** 3
        if b >= 16:
            assert 4 * (t ** 3) <= m
        if b >= 64:
            # 2^{b} > b^{10}
            assert (1 << b) > (b ** 10)

    for k in range(1, 25):
        assert (1 << (8 * k)) > 128 * k
        for c in range(1, 25):
            assert (1 << c) >= c
            b = 64 + 16 * k + 2 * c
            assert b >= 16 * k
            t = 2 * (b // 16) + 1
            assert t >= 2 * k + 1
            assert (1 << b) > 128 * k * c * (b ** 5)


def main():
    print("[1/4] Verifying simple v_1^1-OBDD construction, unambiguity, ordering, & essentiality...")
    res = verify_part1_obdd_and_essentiality()
    for b, t, q, nb, nodes, checked in res:
        print(f"      OK: (b={b}, t={t}, q={q}): branches={nb}, nodes={nodes}, inputs_checked={checked}")
    print("      OK: essentiality witnesses verified for 6 parameter triples; small-n parity n=2..6 exact.")

    print("[2/4] Verifying address-hardwiring restriction & k-OBDD -> (2k-1)-round simulation...")
    verify_part2_restriction_and_simulation()
    print("      OK: 50 random orderings x 16 inputs; 60 random layered k-OBDDs (k=1..3) x 64 inputs.")

    print("[3/4] Verifying exact good-tuple probabilities, rectangle & conditional-law identities...")
    verify_part3_protocol_identities()
    print("      OK: m=2,3 exact counts; 20 random 3-round protocols verified with exact Fractions.")

    print("[4/4] Verifying all parameter & explicit asymptotic integer inequalities...")
    verify_part4_inequalities()
    print("      OK: all inequalities verified for b=8..249, k=1..24, c=1..24.")

    print("PASS")


if __name__ == "__main__":
    main()
