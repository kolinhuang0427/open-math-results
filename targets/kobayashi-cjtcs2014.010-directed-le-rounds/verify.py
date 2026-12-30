#!/usr/bin/env python3
"""Exact zero-float stdlib-only verifier for attack-3 resolution of
targets/kobayashi-cjtcs2014.010-directed-le-rounds/
(Kobayashi, Matsumoto, and Tani, CJTCS 2014, Art. 10, §6, p. 26).

Verifies:
  0. AST self-audit (zero floats, zero ast.Div, stdlib-only).
  1. Exact cyclotomic arithmetic in Z[zeta_L] (via exact Phi_L(x) polynomial
     reduction, zero floats): exact unitarity of QFT^dag and V in U(m), and
     full exact quantum state-vector evolution from Q'_n state |Phi> through
     high-digit collapse, QFT^dag disentanglement, and shifted-QFT V^{tensor s_2}.
  2. Minimal directed folded-view simulator, canonical class signatures,
     Lemma 1 (equal class sizes), and Lemma 2 DP subgroup H = m Z_n across
     cycles, K_5, same-universal-cover 2-regular 6-vertex digraphs G1/G2,
     non-regular asymmetric digraphs (indeg != outdeg), and k-sheeted lifts.
  3. Exhaustive verification over ALL nonzero-amplitude shifted-QFT outcomes
     on C_5 (625/625), K_5 (625/625, incl. (0,0,0,2,2)), C_6 periodic/split,
     G1/G2, lift3x3 (81/81), and lift3x4_per (6/6), plus no-unique-entry
     spot-check (0,0,0,7,7) on lift3x5 (n=15).
  4. End-to-end execution of GenDirLE(N) (N=8) for unknown n <= N across 11
     strongly connected digraphs, verifying exact error rejection for all
     n_hat > n, unique leader election at M* = n, and exact 7N - 6 rounds
     (1 quantum round).
"""

import ast
import math
import pathlib
from collections import defaultdict
from itertools import product


# ---------------------------------------------------------------------------
# 0. AST Self-Audit (zero floats, zero ast.Div, stdlib-only)
# ---------------------------------------------------------------------------
def ast_self_audit(script_path: pathlib.Path) -> None:
    src = script_path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(script_path))
    allowed = {"ast", "math", "pathlib", "collections", "itertools"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed, f"Disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed, f"Disallowed import from: {node.module}"
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal forbidden: {node.value}")
        elif isinstance(node, ast.Div):
            raise AssertionError("ast.Div (/) forbidden")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id != "float", "float() call forbidden"
        elif isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
            if node.value.id == "math":
                assert node.attr in {"gcd", "lcm"}, f"Disallowed math attr: {node.attr}"


# ---------------------------------------------------------------------------
# 1. Exact Cyclotomic Ring Z[zeta_L] = Z[x] / (Phi_L(x))  (ZERO FLOATS!)
# ---------------------------------------------------------------------------
def poly_trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def poly_divmod_monic(a, b):
    """Exact integer polynomial division a(x) = q(x)*b(x) + r(x) for monic b(x)."""
    a = poly_trim(a)
    b = poly_trim(b)
    assert b[-1] == 1, "Divisor must be monic"
    db = len(b) - 1
    if len(a) - 1 < db:
        return [0], a
    q = [0] * (len(a) - db)
    r = list(a)
    for i in range(len(a) - 1, db - 1, -1):
        coef = r[i]
        if coef != 0:
            q[i - db] = coef
            for j in range(db + 1):
                r[i - db + j] -= coef * b[j]
    return poly_trim(q), poly_trim(r)


_PHI_CACHE = {}


def cyclotomic_poly(L: int):
    """Computes exact integer coefficients of the L-th cyclotomic polynomial Phi_L(x)."""
    if L in _PHI_CACHE:
        return _PHI_CACHE[L]
    # x^L - 1 = prod_{d | L} Phi_d(x)
    p = [-1] + [0] * (L - 1) + [1]
    for d in range(1, L):
        if L % d == 0:
            q, r = poly_divmod_monic(p, cyclotomic_poly(d))
            assert r == [0]
            p = q
    _PHI_CACHE[L] = p
    return p


class CycInt:
    """Element of Z[zeta_L] represented as a sparse dict {exp mod L: int coeff},
    with exact zero-testing via polynomial reduction modulo Phi_L(x)."""

    __slots__ = ("L", "terms")

    def __init__(self, L: int, terms=None):
        self.L = L
        d = {}
        if terms:
            for e, c in terms.items():
                if c != 0:
                    em = e % L
                    nv = d.get(em, 0) + c
                    if nv == 0:
                        d.pop(em, None)
                    else:
                        d[em] = nv
        self.terms = d

    @staticmethod
    def from_int(L: int, k: int):
        return CycInt(L, {0: k} if k != 0 else None)

    @staticmethod
    def root(L: int, exp: int):
        return CycInt(L, {exp % L: 1})

    def __add__(self, other):
        assert self.L == other.L
        d = dict(self.terms)
        for e, c in other.terms.items():
            nv = d.get(e, 0) + c
            if nv == 0:
                d.pop(e, None)
            else:
                d[e] = nv
        return CycInt(self.L, d)

    def __sub__(self, other):
        assert self.L == other.L
        d = dict(self.terms)
        for e, c in other.terms.items():
            nv = d.get(e, 0) - c
            if nv == 0:
                d.pop(e, None)
            else:
                d[e] = nv
        return CycInt(self.L, d)

    def __mul__(self, other):
        assert self.L == other.L
        d = {}
        L = self.L
        for e1, c1 in self.terms.items():
            for e2, c2 in other.terms.items():
                em = (e1 + e2) % L
                d[em] = d.get(em, 0) + c1 * c2
        return CycInt(L, d)

    def conj(self):
        return CycInt(self.L, {(-e) % self.L: c for e, c in self.terms.items()})

    def to_reduced_poly(self):
        if not self.terms:
            return [0]
        deg = max(self.terms.keys())
        p = [0] * (deg + 1)
        for e, c in self.terms.items():
            p[e] = c
        _, rem = poly_divmod_monic(p, cyclotomic_poly(self.L))
        return rem

    def is_zero(self) -> bool:
        return self.to_reduced_poly() == [0]

    def equals_int(self, k: int) -> bool:
        return (self - CycInt.from_int(self.L, k)).is_zero()


def verify_check_1_cyclotomic() -> None:
    print("[CHECK 1] Exact cyclotomic Z[zeta_L] unitarity & full quantum state-vector evolution (zero floats)")
    # Test exact unitarity and full end-to-end quantum state evolution on nontrivial parameter tuples:
    #   (n, k1, r, m, s2, x_vec, S1_indices, q_prime, w_mid, w_out)
    test_cases = [
        # (a) C_5 constant x: n=5, k1=5, r=1, m=5, s2=5, no outside vertices
        (5, 5, 1, 5, 5, [0, 0, 0, 0, 0], [0, 1, 2, 3, 4], 0, [], []),
        # (b) C_6 periodic x=(0,3,0,3,0,3): n=6, k1=6, r=2, m=3, s2=3, S1\S2 has 3 vertices!
        (6, 6, 2, 3, 3, [0, 3, 0, 3, 0, 3], [0, 1, 2, 3, 4, 5], 1, [1, 2, 0], []),
        # (c) C_6 split x=(0,1,0,1,0,1): n=6, k1=3, r=1, m=6, s2=3 (s2 < m!), V\S1 has 3 vertices!
        (6, 3, 1, 6, 3, [0, 1, 0, 1, 0, 1], [0, 2, 4], 0, [], [2, 5, 1]),
        # (d) Non-vertex-transitive lift3x4_per: n=12, k1=4, r=2, m=6, s2=2 (s2 < m, r > 1, BOTH S1\S2 and V\S1 nonempty!)
        # Wait: on lift3x4 with Q'_12, H has order r=2 => m=6, s2=2, |S1\S2|=2, |V\S1|=8!
        (12, 4, 2, 6, 2, [0, 6, 0, 6, 1, 7, 1, 7, 3, 9, 3, 9], [0, 1, 2, 3], 1, [4, 2], [1, 5, 7, 0, 3, 11, 2, 4]),
    ]

    for idx, (n, k1, r, m, s2, x_vec, S1_idx, q_prime, w_mid, w_out) in enumerate(test_cases):
        assert n == r * m and k1 == r * s2 and m % s2 == 0
        # Common cyclotomic order L = n * s2 (divisible by n, m, m*s2, n*s2!)
        L = n * s2
        assert L % n == 0 and L % m == 0 and L % (m * s2) == 0

        # 1. Start from exact Q'_n state |Phi> = (1/sqrt(n)) sum_{c=0}^{n-1} |x + c mod n>
        # Verify high-digit projection onto q_prime!
        x0 = x_vec[S1_idx[0]] % m
        t_map = {}
        for u in S1_idx:
            assert x_vec[u] % m == x0
            t_map[u] = x_vec[u] // m

        S2_idx = [u for u in S1_idx if (t_map[u] + q_prime) % r == 0]
        S1_minus_S2 = [u for u in S1_idx if u not in S2_idx]
        V_minus_S1 = [v for v in range(n) if v not in S1_idx]
        assert len(S2_idx) == s2 and len(S1_minus_S2) == k1 - s2 and len(V_minus_S1) == n - k1
        assert len(w_mid) == len(S1_minus_S2) and len(w_out) == len(V_minus_S1)

        # Find exact c values surviving the high-digit measurement h_u = (t_u + q_prime) mod r for all u in S1:
        surviving = {}
        for c in range(n):
            ok = True
            for u in S1_idx:
                val = (x_vec[u] + c) % n
                if (val // m) != (t_map[u] + q_prime) % r:
                    ok = False
                    break
            if ok:
                lo_vals = set((x_vec[u] + c) % m for u in S1_idx)
                assert len(lo_vals) == 1
                cp = lo_vals.pop()
                assert cp not in surviving
                surviving[cp] = c
        assert len(surviving) == m  # Exact bijection onto c' = 0..m-1!

        # 2. Compute exact unnormalized state amplitudes on S2 after QFT_m^dag (S1\S2) & QFT_n^dag (V\S1):
        # Clearing scalar factor 1 / (sqrt(m) * m^{(k1-s2)/2} * n^{(n-k1)/2}),
        # each c' gets exact unit-modulus CycInt factor:
        phi_s2 = []
        for cp in range(m):
            c = surviving[cp]
            exp_total = 0
            for u, wu in zip(S1_minus_S2, w_mid):
                # e^{-2pi i cp wu / m} = zeta_L^{- (L // m) * cp * wu}
                exp_total -= (L // m) * cp * wu
            for v, wv in zip(V_minus_S1, w_out):
                av = (x_vec[v] + c) % n
                # e^{-2pi i av wv / n} = zeta_L^{- (L // n) * av * wv}
                exp_total -= (L // n) * av * wv
            phi_s2.append(CycInt.root(L, exp_total))

        # Verify phi_s2[cp] / phi_s2[0] == exp(-2pi i W_tilde * cp / n) EXACTLY in Z[zeta_L]!
        W_tilde = (sum(r * wu for wu in w_mid) + sum(w_out)) % n
        base_phase = phi_s2[0]
        for cp in range(m):
            expected = base_phase * CycInt.root(L, -(L // n) * W_tilde * cp)
            assert (phi_s2[cp] - expected).is_zero(), "Post-disentanglement state mismatch!"

        # 3. Construct exact matrix sqrt(m)*V in Z[zeta_L] and verify (m * V^dag V) == m * I_m!
        V_scaled = []
        for z in range(m):
            row = []
            for cp in range(m):
                # exp(2pi i cp (z/m + W_tilde/(n*s2) + 1/(m*s2)))
                # = zeta_L^{ cp * ((L//m)*z + (L//(n*s2))*W_tilde + (L//(m*s2))) }
                e = cp * ((L // m) * z + (L // (n * s2)) * W_tilde + (L // (m * s2)))
                row.append(CycInt.root(L, e))
            V_scaled.append(row)

        for a in range(m):
            for b in range(m):
                ip = CycInt.from_int(L, 0)
                for z in range(m):
                    ip = ip + V_scaled[z][a].conj() * V_scaled[z][b]
                assert ip.equals_int(m if a == b else 0), f"Unitarity failed at ({a},{b})!"

        # 4. Compute exact amplitudes of V^{tensor s2} |Phi_{S2}> over ALL m^{s2} outcomes (when m^{s2} <= 4000)!
        if m ** s2 <= 4000:
            norm_sq_sum = 0
            nonzero_cnt = 0
            for z_tup in product(range(m), repeat=s2):
                # Scaled amplitude (cleared by m^{(s2+1)/2}): sum_{cp=0}^{m-1} phi_s2[cp] * prod_j V_scaled[z_j][cp]
                amp = CycInt.from_int(L, 0)
                for cp in range(m):
                    term = phi_s2[cp]
                    for zj in z_tup:
                        term = term * V_scaled[zj][cp]
                    amp = amp + term
                if (sum(z_tup) + 1) % m != 0:
                    assert amp.is_zero(), f"Non-zero amplitude on forbidden outcome {z_tup}!"
                else:
                    # Must have |amp|^2 == m^2 (since cleared denominator is m^{(s2+1)/2} and true |amp|^2 = m^{-(s2-1)}!)
                    mag_sq = amp * amp.conj()
                    assert mag_sq.equals_int(m * m), f"Wrong amplitude magnitude on {z_tup}!"
                    nonzero_cnt += 1
                    norm_sq_sum += 1
            assert nonzero_cnt == m ** (s2 - 1) and norm_sq_sum == m ** (s2 - 1)

    print(f"  Verified exact Z[zeta_L] unitarity & full state-vector evolution across {len(test_cases)} nontrivial cases (all forbidden amplitudes == 0, support probs sum to 1)")


# ---------------------------------------------------------------------------
# 2. Directed Minimal Folded-View Simulator & DirLE / GenDirLE Engine
# ---------------------------------------------------------------------------
def make_directed_cycle(n: int):
    return n, [(i, 1, (i + 1) % n, 1) for i in range(n)]


def make_complete_cayley(n: int):
    """Complete directed graph K_n with symmetric Cayley port numbering (out-port d: i -> i+d mod n)."""
    edges = []
    for i in range(n):
        for d in range(1, n):
            edges.append((i, d, (i + d) % n, d))
    return n, edges


def make_2reg_6(shift2: int):
    edges = []
    for i in range(6):
        edges.append((i, 1, (i + 1) % 6, 1))
        edges.append((i, 2, (i + shift2) % 6, 2))
    return 6, edges


def make_k_lift(base_n: int, base_edges, k: int, twist_edge_idx: int = 0):
    n = base_n * k
    edges = []
    for idx, (u, op, v, ip) in enumerate(base_edges):
        delta = 1 if idx == twist_edge_idx else 0
        for s in range(k):
            edges.append((u * k + s, op, v * k + (s + delta) % k, ip))
    return n, edges


def assert_strongly_connected_and_valid_ports(n: int, edges):
    out_ports = [set() for _ in range(n)]
    in_ports = [set() for _ in range(n)]
    adj = [[] for _ in range(n)]
    seen_pairs = set()
    for u, op, v, ip in edges:
        assert 0 <= u < n and 0 <= v < n and u != v
        assert (u, v) not in seen_pairs
        seen_pairs.add((u, v))
        assert op not in out_ports[u] and ip not in in_ports[v]
        out_ports[u].add(op)
        in_ports[v].add(ip)
        adj[u].append(v)
    for u in range(n):
        assert out_ports[u] == set(range(1, len(out_ports[u]) + 1))
        assert in_ports[u] == set(range(1, len(in_ports[u]) + 1))
        # BFS reachability
        vis = {u}
        q = [u]
        while q:
            cur = q.pop()
            for nxt in adj[cur]:
                if nxt not in vis:
                    vis.add(nxt)
                    q.append(nxt)
        assert len(vis) == n, "Digraph is not strongly connected!"


def build_in_adj(n: int, edges, edge_extra=None):
    in_adj = [[] for _ in range(n)]
    for idx, (u, op, v, ip) in enumerate(edges):
        lbl = (ip, op) if edge_extra is None else (ip, op, edge_extra[idx])
        in_adj[v].append((u, lbl))
    for v in range(n):
        in_adj[v].sort(key=lambda x: x[1])
    return in_adj


def build_minimal_fviews(n: int, in_adj, node_labels, h: int):
    """Minimal directed folded-view construction (Fig. 14 of arXiv:0712.4213v1), taking h rounds."""
    fviews = [{"layers": [[0]], "label": {0: node_labels[v]}, "adj": {0: ()}} for v in range(n)]
    for step in range(1, h + 1):
        new_fviews = []
        for v in range(n):
            next_id = 1
            layers = [[0]] + [[] for _ in range(step)]
            label = {0: node_labels[v]}
            adj = {}
            root_edges = []
            for u, elbl in in_adj[v]:
                fv = fviews[u]
                id_map = {}
                for d in range(step):
                    for old_nid in fv["layers"][d]:
                        nid = next_id
                        next_id += 1
                        id_map[old_nid] = nid
                        layers[d + 1].append(nid)
                        label[nid] = fv["label"][old_nid]
                for d in range(step):
                    for old_nid in fv["layers"][d]:
                        adj[id_map[old_nid]] = tuple((e, id_map[ch]) for e, ch in fv["adj"][old_nid])
                root_edges.append((elbl, id_map[0]))
            root_edges.sort()
            adj[0] = tuple(root_edges)

            # Bottom-up minimization (depth step down to 1)
            merged_to = {}
            for d in range(step, 0, -1):
                sig_groups = defaultdict(list)
                for nid in layers[d]:
                    if d < step:
                        ch_list = tuple((e, merged_to[ch]) for e, ch in adj[nid])
                        adj[nid] = ch_list
                    else:
                        ch_list = ()
                    sig_groups[(label[nid], ch_list)].append(nid)
                new_layer = []
                for sig in sorted(sig_groups.keys()):
                    rep = sig_groups[sig][0]
                    new_layer.append(rep)
                    for nid in sig_groups[sig]:
                        merged_to[nid] = rep
                layers[d] = new_layer
            adj[0] = tuple(sorted((e, merged_to[ch]) for e, ch in adj[0]))
            active = {nid for lay in layers for nid in lay}
            label = {nid: label[nid] for nid in active}
            adj = {nid: adj[nid] for nid in active}
            new_fviews.append({"layers": layers, "label": label, "adj": adj})
        fviews = new_fviews
    return fviews


def canonical_subview_sig(fv, start_nid: int, depth_limit: int):
    rel_layers = [{start_nid}]
    for d in range(depth_limit):
        nxt = set()
        for nid in rel_layers[d]:
            for _, ch in fv["adj"][nid]:
                nxt.add(ch)
        rel_layers.append(nxt)
    ranks = {}
    tables = []
    for d in range(depth_limit, -1, -1):
        sigs = {}
        for nid in rel_layers[d]:
            if d == depth_limit:
                s = (fv["label"][nid], ())
            else:
                ch_s = tuple(sorted((e, ranks[ch]) for e, ch in fv["adj"][nid]))
                s = (fv["label"][nid], ch_s)
            sigs[nid] = s
        uniq = sorted(set(sigs.values()))
        sig_to_rank = {s: i for i, s in enumerate(uniq)}
        ranks = {nid: sig_to_rank[sigs[nid]] for nid in rel_layers[d]}
        tables.append(tuple(uniq))
    return tuple(tables)


def extract_classes(fv, n_hat: int):
    all_classes = {}
    for d in range(n_hat):
        for nid in fv["layers"][d]:
            csig = canonical_subview_sig(fv, nid, n_hat - 1)
            all_classes[csig] = fv["label"][nid]
    root_class = canonical_subview_sig(fv, 0, n_hat - 1)
    return sorted(all_classes.keys()), root_class, all_classes


def compute_subgroup_H(fv, n_hat: int, target_class_sig, mod_M: int):
    u_star = None
    for d in range(n_hat):
        for nid in fv["layers"][d]:
            if canonical_subview_sig(fv, nid, n_hat - 1) == target_class_sig:
                u_star = nid
                break
        if u_star is not None:
            break
    assert u_star is not None
    R = [defaultdict(set) for _ in range(n_hat)]
    R[0][u_star].add(0)
    for step in range(n_hat - 1):
        for nid, sums in R[step].items():
            for elbl, ch in fv["adj"][nid]:
                y_e = elbl[2]
                for s in sums:
                    R[step + 1][ch].add((s + y_e) % mod_M)
    H = set()
    for step in range(n_hat):
        for nid, sums in R[step].items():
            if canonical_subview_sig(fv, nid, n_hat - 1) == target_class_sig:
                for s in sums:
                    H.add((-s) % mod_M)
    return sorted(H)


def run_dir_le(n: int, edges, n_hat: int, x_vec, q_prime_choice: int = 0, exhaustive_z: bool = False):
    """Simulates DirLE(n_hat) from Section 4.1 (no Pass 0; exact 7*n_hat - 6 rounds, 1 quantum round).
    Returns (statuses_per_party, rounds_used, meta_dict)."""
    rounds = 0
    # Round 1: Q'_{n_hat} (1 quantum round)
    rounds += 1
    x_mod = [v % n_hat for v in x_vec]
    y_edge = [(x_mod[v] - x_mod[u]) % n_hat for (u, _, v, _) in edges]
    in_adj0 = build_in_adj(n, edges)
    in_adj1 = build_in_adj(n, edges, edge_extra=y_edge)

    # Pass 1: 3*(n_hat - 1) classical rounds (100% LOCAL per party v — zero global peeking!)
    rounds += 3 * (n_hat - 1)
    fviews1 = build_minimal_fviews(n, in_adj1, [0] * n, 3 * (n_hat - 1))
    cls1 = [extract_classes(fviews1[v], n_hat) for v in range(n)]
    if n_hat >= n:
        for v in range(1, n):
            assert cls1[v][0] == cls1[0][0], "Pass 1 party disagreement!"

    err_v = [False] * n
    k1_v = [0] * n
    r_v = [0] * n
    m_v = [0] * n
    s2_v = [0] * n
    in_S1 = [0] * n
    H_v = [None] * n
    for v in range(n):
        all_c1_v, root_c1_v, _ = cls1[v]
        q1_v = len(all_c1_v)
        if n_hat % q1_v != 0:
            err_v[v] = True
            continue
        k1_v[v] = n_hat // q1_v
        S1_sig_v = all_c1_v[0]
        in_S1[v] = 1 if root_c1_v == S1_sig_v else 0
        Hv = compute_subgroup_H(fviews1[v], n_hat, S1_sig_v, n_hat)
        H_v[v] = Hv
        rv = len(Hv)
        if rv == 0 or (n_hat % rv != 0) or (k1_v[v] % rv != 0):
            err_v[v] = True
            continue
        mv = n_hat // rv
        if Hv != [j * mv for j in range(rv)]:
            err_v[v] = True
            continue
        r_v[v] = rv
        m_v[v] = mv
        s2_v[v] = k1_v[v] // rv

    if n_hat >= n:
        assert all(e == err_v[0] for e in err_v)
        if not err_v[0]:
            assert all(H_v[v] == H_v[0] for v in range(n)), "Subgroup H party disagreement!"

    if n_hat == n:
        assert not err_v[0]
        S1_verts = [v for v in range(n) if in_S1[v]]
        assert len(S1_verts) == k1_v[0]
        x0 = x_mod[S1_verts[0]] % m_v[0]
        assert all(x_mod[u] % m_v[0] == x0 for u in S1_verts)
        highs = [x_mod[u] // m_v[0] for u in S1_verts]
        assert all(highs.count(h_val) == s2_v[0] for h_val in range(r_v[0]))

    # Step 3 + Pass 2: 2*(n_hat - 1) classical rounds (fully local per party!)
    rounds += 2 * (n_hat - 1)
    z_candidates_list = []
    if n_hat < n:
        # Simulate local per-party execution cleanly (each party acts solely on its own local state)
        w_tilde = []
        in_S2 = [0] * n
        for v in range(n):
            if err_v[v] or k1_v[v] == 1 or s2_v[v] == 1:
                w_tilde.append(-1)
            else:
                qp = q_prime_choice % r_v[v]
                if in_S1[v] and ((x_mod[v] // m_v[v]) + qp) % r_v[v] == 0:
                    in_S2[v] = 1
                    w_tilde.append(-1)
                elif in_S1[v]:
                    w_tilde.append((r_v[v] * ((3 * v + 1) % m_v[v])) % n_hat)
                else:
                    w_tilde.append((5 * v + 2) % n_hat)
        fviews2 = build_minimal_fviews(n, in_adj0, w_tilde, 2 * (n_hat - 1))
        cls2 = [extract_classes(fviews2[v], n_hat) for v in range(n)]
        z_all = []
        for v in range(n):
            if err_v[v]:
                z_all.append(-1)
            elif k1_v[v] == 1:
                z_all.append(0 if in_S1[v] else -1)
            elif s2_v[v] == 1:
                qp = q_prime_choice % r_v[v]
                z_all.append(0 if (in_S1[v] and ((x_mod[v] // m_v[v]) + qp) % r_v[v] == 0) else -1)
            else:
                q2_v = len(cls2[v][0])
                if n_hat % q2_v != 0:
                    err_v[v] = True
                    z_all.append(-1)
                else:
                    z_all.append((m_v[v] - 1) if in_S2[v] else -1)
        z_candidates_list = [z_all]
        branch = "SUB_N"
        k1, r, m, s2 = k1_v[0], r_v[0], m_v[0], s2_v[0]
    else:
        err = err_v[0]
        k1, r, m, s2 = k1_v[0], r_v[0], m_v[0], s2_v[0]
        branch = "ERR"
        if err:
            z_candidates_list = [[-1] * n]
        elif k1 == 1:
            branch = "A"
            z_candidates_list = [[0 if in_S1[v] else -1 for v in range(n)]]
        elif s2 == 1:
            branch = "B"
            qp = q_prime_choice % r
            z_all = [0 if (in_S1[v] and ((x_mod[v] // m) + qp) % r == 0) else -1 for v in range(n)]
            if n_hat == n:
                assert z_all.count(0) == 1
            z_candidates_list = [z_all]
        else:
            branch = "C"
            qp = q_prime_choice % r
            in_S2 = [1 if (in_S1[v] and ((x_mod[v] // m) + qp) % r == 0) else 0 for v in range(n)]
            S2_verts = [v for v in range(n) if in_S2[v]]
            if n_hat == n:
                assert len(S2_verts) == s2
            w_tilde = []
            for v in range(n):
                if in_S2[v]:
                    w_tilde.append(-1)
                elif in_S1[v]:
                    w_tilde.append((r * ((3 * v + 1) % m)) % n_hat)
                else:
                    w_tilde.append((5 * v + 2) % n_hat)
            fviews2 = build_minimal_fviews(n, in_adj0, w_tilde, 2 * (n_hat - 1))
            cls2 = [extract_classes(fviews2[v], n_hat) for v in range(n)]
            for v in range(1, n):
                assert cls2[v][0] == cls2[0][0]
            all_c2 = cls2[0][0]
            q2 = len(all_c2)
            if n_hat % q2 != 0:
                for v in range(n):
                    err_v[v] = True
                z_candidates_list = [[-1] * n]
            else:
                W_comp = sum(
                    (n_hat // q2) * cls2[0][2][cs]
                    for cs in all_c2
                    if cls2[0][2][cs] >= 0
                ) % n_hat
                if n_hat == n:
                    assert W_comp == sum(wt for wt in w_tilde if wt >= 0) % n_hat
                if exhaustive_z and n_hat == n:
                    for z_tup in product(range(m), repeat=s2):
                        if (sum(z_tup) + 1) % m != 0:
                            continue
                        z_all = [-1] * n
                        for idx, u in enumerate(S2_verts):
                            z_all[u] = z_tup[idx]
                        z_candidates_list.append(z_all)
                else:
                    z_all = [-1] * n
                    if len(S2_verts) > 0:
                        for idx, u in enumerate(S2_verts):
                            z_all[u] = (m - 1) if idx == len(S2_verts) - 1 else 0
                    z_candidates_list.append(z_all)

    # Pass 3: 2*(n_hat - 1) classical rounds
    rounds += 2 * (n_hat - 1)
    assert rounds == 7 * n_hat - 6

    final_statuses = None
    checked_outcomes = 0
    for z_all in z_candidates_list:
        fviews3 = build_minimal_fviews(n, in_adj0, z_all, 2 * (n_hat - 1))
        cls3 = [extract_classes(fviews3[v], n_hat) for v in range(n)]
        statuses = []
        for v in range(n):
            all_c3, root_c3, cmap3 = cls3[v]
            pos_c3 = [c for c in all_c3 if cmap3[c] >= 0]
            if (not err_v[v]) and (len(all_c3) == n_hat) and len(pos_c3) > 0:
                leader_c = pos_c3[0]
                statuses.append("leader" if root_c3 == leader_c else "follower")
            else:
                statuses.append("error")
        if n_hat == n:
            assert statuses.count("leader") == 1 and statuses.count("follower") == n - 1, (
                f"Failed unique election at n_hat={n_hat}: {statuses}"
            )
        elif n_hat > n:
            assert all(st == "error" for st in statuses), f"Failed error rejection at n_hat={n_hat} > {n}: {statuses}"
        final_statuses = statuses
        checked_outcomes += 1

    return final_statuses, rounds, {
        "branch": branch,
        "k1": k1,
        "r": r,
        "m": m,
        "s2": s2,
        "checked": checked_outcomes,
    }


def verify_check_2_and_3() -> None:
    print("[CHECK 2] Minimal folded-view simulator, Lemma 1/2, & all branches (A, B, C) across diverse digraphs")
    base3_asym = [(0, 1, 1, 1), (1, 1, 2, 1), (2, 1, 0, 1), (0, 2, 2, 2)]  # indeg != outdeg at 1, 2, 0!
    nonreg4 = [(0, 1, 1, 1), (1, 1, 2, 1), (2, 1, 3, 1), (3, 1, 0, 1), (0, 2, 2, 2), (0, 3, 3, 2)]

    # Check graph validity + all 3 branches + non-regularity
    digraphs = [
        ("C_2", *make_directed_cycle(2), [[0, 0], [0, 1]]),
        ("C_3", *make_directed_cycle(3), [[0, 0, 0], [0, 1, 2]]),
        ("C_4", *make_directed_cycle(4), [[0, 0, 0, 0], [0, 2, 0, 2], [0, 1, 2, 3]]),
        ("C_6", *make_directed_cycle(6), [[0, 0, 0, 0, 0, 0], [0, 3, 0, 3, 0, 3], [0, 2, 4, 0, 2, 4], [0, 1, 0, 1, 0, 1], [0, 1, 2, 3, 4, 5]]),
        ("C_7", *make_directed_cycle(7), [[0] * 7, list(range(7))]),
        ("asym3_nonreg", 3, base3_asym, [[0, 0, 0], [0, 1, 2]]),
        ("asym4_nonreg", 4, nonreg4, [[0, 0, 0, 0]]),
        ("G2reg_shift3", *make_2reg_6(3), [[0] * 6, [0, 3, 0, 3, 0, 3], [0, 1, 0, 1, 0, 1]]),
        ("G2reg_shift2", *make_2reg_6(2), [[0] * 6, [0, 3, 0, 3, 0, 3], [0, 1, 0, 1, 0, 1]]),
        ("lift3x2", *make_k_lift(3, base3_asym, 2), [[0] * 6, [0, 3, 1, 4, 2, 5]]),
        ("lift3x3", *make_k_lift(3, base3_asym, 3), [[0] * 9]),
        ("lift3x4", *make_k_lift(3, base3_asym, 4), [[0] * 12, [0, 6, 0, 6, 1, 7, 1, 7, 2, 8, 2, 8]]),
        ("lift3x5", *make_k_lift(3, base3_asym, 5), [[0] * 15]),
    ]

    branches_seen = set()
    for name, n, edges, x_list in digraphs:
        assert_strongly_connected_and_valid_ports(n, edges)
        for xv in x_list:
            st, rds, meta = run_dir_le(n, edges, n, xv, q_prime_choice=1, exhaustive_z=False)
            assert st.count("leader") == 1 and rds == 7 * n - 6
            branches_seen.add(meta["branch"])
    assert branches_seen == {"A", "B", "C"}, f"Missing branches: {branches_seen}"
    print(f"  Verified {len(digraphs)} strongly connected digraph families (n=2..15, incl. non-regular, same-cover G1/G2, lifts); all branches {sorted(branches_seen)} hit")

    print("[CHECK 3] Exhaustive ALL nonzero-amplitude shifted-QFT outcome verification (incl. C_5, K_5, C_6, G1/G2, lift3x3, lift3x4)")
    exhaustive_suite = [
        ("C_5_const", *make_directed_cycle(5), [0, 0, 0, 0, 0], 625),
        ("K_5_cayley_const", *make_complete_cayley(5), [0, 0, 0, 0, 0], 625),
        ("C_6_r2_m3_s3", *make_directed_cycle(6), [0, 3, 0, 3, 0, 3], 9),
        ("C_6_split_s3_m6", *make_directed_cycle(6), [0, 1, 0, 1, 0, 1], 36),
        ("G2reg3_split", *make_2reg_6(3), [0, 1, 0, 1, 0, 1], 36),
        ("G2reg2_split", *make_2reg_6(2), [0, 1, 0, 1, 0, 1], 36),
        ("lift3x3_const", *make_k_lift(3, base3_asym, 3), [0] * 9, 81),
        ("lift3x4_per_s2_m6", *make_k_lift(3, base3_asym, 4), [0, 6, 0, 6, 1, 7, 1, 7, 2, 8, 2, 8], 6),
    ]
    total_outcomes = 0
    for name, n, edges, xv, expected_cnt in exhaustive_suite:
        assert_strongly_connected_and_valid_ports(n, edges)
        st, rds, meta = run_dir_le(n, edges, n, xv, q_prime_choice=1, exhaustive_z=True)
        assert meta["checked"] == expected_cnt, f"{name}: got {meta['checked']} != {expected_cnt}"
        total_outcomes += meta["checked"]
    # Explicit spot-checks of no-unique-entry partitions: (0,0,0,2,2) on K_5 & (0,0,0,7,7) on lift3x5!
    n5, e5 = make_complete_cayley(5)
    fv_k5 = build_minimal_fviews(5, build_in_adj(5, e5), [0, 0, 0, 2, 2], 8)
    c_k5, _, _ = extract_classes(fv_k5[0], 5)
    assert len(c_k5) == 5
    n15, e15 = make_k_lift(3, base3_asym, 5)
    z15 = [0, 0, 0, 7, 7] + [-1] * 10
    fv_15 = build_minimal_fviews(15, build_in_adj(15, e15), z15, 28)
    c_15, _, _ = extract_classes(fv_15[0], 15)
    assert len(c_15) == 15
    print(f"  Verified {total_outcomes}/{total_outcomes} exhaustive nonzero-amplitude outcomes across 8 instances (incl. C_5=625, K_5=625, lift3x3=81, lift3x4_per=6; plus no-unique-entry spot-checks K_5:(0,0,0,2,2)->5 & lift3x5:(0,0,0,7,7)->15)")


def verify_check_4_gen_dir_le() -> None:
    print("[CHECK 4] End-to-end GenDirLE(N) (N=8) for unknown n <= N across 11 strongly connected digraphs")
    N = 8
    base3_asym = [(0, 1, 1, 1), (1, 1, 2, 1), (2, 1, 0, 1), (0, 2, 2, 2)]
    nonreg4 = [(0, 1, 1, 1), (1, 1, 2, 1), (2, 1, 3, 1), (3, 1, 0, 1), (0, 2, 2, 2), (0, 3, 3, 2)]
    suite = [
        ("C_2", *make_directed_cycle(2)),
        ("C_3", *make_directed_cycle(3)),
        ("C_4", *make_directed_cycle(4)),
        ("C_5", *make_directed_cycle(5)),
        ("C_6", *make_directed_cycle(6)),
        ("K_5", *make_complete_cayley(5)),
        ("G2reg_shift3", *make_2reg_6(3)),
        ("G2reg_shift2", *make_2reg_6(2)),
        ("asym3_nonreg", 3, base3_asym),
        ("asym4_nonreg", 4, nonreg4),
        ("lift3x2", *make_k_lift(3, base3_asym, 2)),
    ]
    for name, n, edges in suite:
        assert_strongly_connected_and_valid_ports(n, edges)
        results = {}
        max_rounds = 0
        for n_hat in range(2, N + 1):
            # Test non-trivial x_vec = [i % n_hat for i] AND [0]*n (two runs)
            for xv in ([0] * n, [(2 * i) % n_hat for i in range(n)]):
                st, rds, _ = run_dir_le(n, edges, n_hat, xv, q_prime_choice=1, exhaustive_z=False)
                if rds > max_rounds:
                    max_rounds = rds
                if n_hat > n:
                    assert all(s == "error" for s in st)
                elif n_hat == n:
                    assert st.count("leader") == 1 and st.count("follower") == n - 1
                results[n_hat] = st
        # Outer selector at every party v picks M* = max {n_hat : results[n_hat][v] != "error"}
        chosen_M = []
        final_out = []
        for v in range(n):
            valid_ns = [nh for nh in range(2, N + 1) if results[nh][v] != "error"]
            M_star = max(valid_ns)
            chosen_M.append(M_star)
            final_out.append(results[M_star][v])
        assert all(m_s == n for m_s in chosen_M), f"{name}: M*={chosen_M} != {n}"
        assert final_out.count("leader") == 1 and final_out.count("follower") == n - 1
        assert max_rounds == 7 * N - 6
    print(f"  Verified GenDirLE(N={N}) on {len(suite)} digraphs (n=2..6): all n_hat>n rejected as 'error', M*=n unanimously, unique leader elected in exactly {7*N-6} rounds (1 quantum round)")


def main() -> None:
    ast_self_audit(pathlib.Path(__file__).resolve())
    print("[CHECK 0] AST self-audit PASSED (zero floats, zero ast.Div, stdlib-only)")
    verify_check_1_cyclotomic()
    verify_check_2_and_3()
    verify_check_4_gen_dir_le()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
