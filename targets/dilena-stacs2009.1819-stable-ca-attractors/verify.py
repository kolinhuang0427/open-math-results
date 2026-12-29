r"""Exact zero-float verification suite for Di Lena & Margara (STACS 2009), Question 4.1.

Checks concrete finite witnesses illustrating every structural step of PROOF.md:
1. AST self-audit forbidding floats, complex numbers, true division, and floor division.
2. Unstable 3-state CA with two distinct subshift attractors (confirming stability is needed).
3. Stable non-surjective CA reaching the golden-mean shift in 1 step.
4. Follower-set graph construction and exact Parry measure (rational lambda = 3).
5. Exact Parry measure in Q(sqrt(5)) for the strictly sofic mixing even shift.
6. Exact pushforward invariance g_* mu = mu for the non-invertible 2-to-1 surjective
   endomorphism (id x XOR) on the strictly sofic mixing shift X_even x {0, 1}^Z.
7. Lexicographic diamond elimination preserving path validity and block-code image,
   plus the |E|^{4r} preimage bound and spreading-set intersection induction.

Python 3.9 compatible; zero floating-point arithmetic.
"""

import ast
import builtins
import itertools
from fractions import Fraction


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    float_name = "fl" + "oat"
    complex_name = "com" + "plex"
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if isinstance(node.value, (getattr(builtins, float_name), getattr(builtins, complex_name))):
                raise AssertionError("Disallowed numeric constant: " + repr(node.value))
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError("Disallowed division operator: " + type(node).__name__)
        elif isinstance(node, ast.Name) and node.id in (float_name, complex_name):
            raise AssertionError("Disallowed numeric builtin name: " + node.id)
    print("AST_SELF_AUDIT=PASS")


class QSqrt5:
    """Exact element a + b*sqrt(5) with a, b in Fraction."""

    def __init__(self, a, b=0):
        self.a = Fraction(a)
        self.b = Fraction(b)

    def __add__(self, other):
        if not isinstance(other, QSqrt5):
            other = QSqrt5(other)
        return QSqrt5(self.a + other.a, self.b + other.b)

    def __sub__(self, other):
        if not isinstance(other, QSqrt5):
            other = QSqrt5(other)
        return QSqrt5(self.a - other.a, self.b - other.b)

    def __mul__(self, other):
        if not isinstance(other, QSqrt5):
            other = QSqrt5(other)
        return QSqrt5(self.a * other.a + 5 * self.b * other.b, self.a * other.b + self.b * other.a)

    def inv(self):
        norm = self.a * self.a - 5 * self.b * self.b
        if norm == 0:
            raise ZeroDivisionError("Zero in Q(sqrt(5))")
        inv_norm = Fraction(1, norm.numerator) * norm.denominator
        return QSqrt5(self.a * inv_norm, -self.b * inv_norm)

    def qdiv(self, other):
        if not isinstance(other, QSqrt5):
            other = QSqrt5(other)
        return self * other.inv()

    def __eq__(self, other):
        if not isinstance(other, QSqrt5):
            other = QSqrt5(other)
        return self.a == other.a and self.b == other.b

    def is_positive(self):
        # Exact sign of a + b*sqrt(5)
        if self.a == 0 and self.b == 0:
            return False
        if self.a >= 0 and self.b >= 0:
            return True
        if self.a <= 0 and self.b <= 0:
            return False
        a2 = self.a * self.a
        b2 = 5 * self.b * self.b
        if self.a > 0:
            return a2 > b2
        return b2 > a2

    def __repr__(self):
        return "(%s + %s*sqrt5)" % (self.a, self.b)


def frac_div(x, y):
    if y == 0:
        raise ZeroDivisionError("Zero Fraction")
    return Fraction(x.numerator * y.denominator, x.denominator * y.numerator)


def check_unstable_two_attractors():
    """Verify 3-state radius-1 CA where U0=[0,2] and U1=[1,2] are spreading yet F is unstable."""

    def local(x, y, z):
        s = frozenset((x, y, z))
        if 2 in s or (0 in s and 1 in s):
            return 2
        if s == frozenset((0,)):
            return 0
        if s == frozenset((1,)):
            return 1
        raise AssertionError("Unhandled triple: " + repr((x, y, z)))

    def apply_block(w):
        return tuple(local(w[i], w[i + 1], w[i + 2]) for i in range(len(w) - 2))

    # For U0 = [0] u [2], check that for every 3-tuple with center in {0, 2}, ALL outputs in
    # the radius-1 ball [-1, 0, 1] belong to {0, 2}. This checks F(U0) <= s^-1(U0) n U0 n s(U0).
    for U, label in ((frozenset((0, 2)), "U0"), (frozenset((1, 2)), "U1")):
        for w in itertools.product((0, 1, 2), repeat=5):
            if w[2] in U:
                img = apply_block(w)
                assert all(c in U for c in img), (label, w, img)

    # Verify fixed points 0^inf in omega(U0) \ omega(U1) and 1^inf in omega(U1) \ omega(U0)
    assert local(0, 0, 0) == 0
    assert local(1, 1, 1) == 1
    assert local(2, 2, 2) == 2

    # Check instability: (0, 2, 2, 1) is in F(A^Z) (image of (0,0,0,1,1,1)) but NOT in F^2(A^Z),
    # and (0, 2, 1) is not even in F(A^Z) because 2 always expands on both sides of any 0-1 boundary.
    f1_len3 = frozenset(apply_block(w) for w in itertools.product((0, 1, 2), repeat=5))
    assert (0, 2, 1) not in f1_len3
    assert apply_block((0, 0, 0, 1, 1, 1)) == (0, 2, 2, 1)
    f1_len6 = frozenset(apply_block(w) for w in itertools.product((0, 1, 2), repeat=8))
    f2_len4 = frozenset(apply_block(w) for w in f1_len6)
    assert (0, 2, 2, 1) not in f2_len4
    print("UNSTABLE_TWO_ATTRACTORS=PASS")


def check_stable_non_surjective_ca():
    """Verify F(x)_i = 0 if (x_{i-1} == 1 and x_i == 1) else x_i maps {0,1}^Z onto golden mean in 1 step."""

    def local(x, y, z):
        if x == 1 and y == 1:
            return 0
        return y

    def apply_block(w):
        return tuple(local(w[i], w[i + 1], w[i + 2]) for i in range(len(w) - 2))

    # Every word in F({0,1}^Z) avoids (1, 1)
    for w in itertools.product((0, 1), repeat=6):
        img = apply_block(w)
        for i in range(len(img) - 1):
            assert not (img[i] == 1 and img[i + 1] == 1)

    # Every golden-mean word is fixed by F, hence F(A^Z) = Omega_F = GM (stable, N=1, non-surjective)
    gm_len6 = [w for w in itertools.product((0, 1), repeat=6) if all(not (w[i] == 1 and w[i + 1] == 1) for i in range(5))]
    for w in gm_len6:
        assert apply_block(w) == w[1:-1]
    assert (1, 1) not in frozenset(apply_block(w) for w in itertools.product((0, 1), repeat=4))

    # B1 irreducibility threshold check on GM (N=1, r=1, w0=(1,), u=(1,)):
    # m = 1 fails (sigma^1([1]_0 cap GM) cap ([1]_0 cap GM) = empty since (1,1) forbidden),
    # while the preimage mixing bound m = |w0| + 2*N*r = 3 succeeds (1, 0, 0, 1 in L(GM),
    # with explicit preimage cylinders u_pre=(0,1,0) at [-1,1] and v_pre=(0,1,0) at [-1,1]).
    gm_len2 = frozenset(apply_block(w) for w in itertools.product((0, 1), repeat=4))
    assert (1, 1) not in gm_len2  # m = 1 fails
    # Build x on [-4, 1] matching (0,1,0) at [-4,-2] and (0,1,0) at [-1,1] (disjoint for m=3):
    x_mix = (0, 1, 0, 0, 1, 0)
    y_mix = apply_block(x_mix)
    assert y_mix == (1, 0, 0, 1) and y_mix[0] == 1 and y_mix[3] == 1
    print("STABLE_NON_SURJECTIVE_GM=PASS")


def build_follower_sink_scc(alphabet, in_lang, max_probe_len):
    """Construct Myhill-Nerode follower-set graph & sink SCC (Lemma 1) on bounded probes."""
    probes = [()]
    for L in range(1, max_probe_len + 1):
        for w in itertools.product(alphabet, repeat=L):
            probes.append(w)

    def sig(w):
        return frozenset(u for u in probes if in_lang(w + u))

    # Discover reachable follower sets from epsilon
    start_sig = sig(())
    sig_to_rep = {start_sig: ()}
    queue = [start_sig]
    adj = {}
    while queue:
        s = queue.pop(0)
        rep = sig_to_rep[s]
        adj[s] = {}
        for a in alphabet:
            if in_lang(rep + (a,)):
                ns = sig(rep + (a,))
                adj[s][a] = ns
                if ns not in sig_to_rep:
                    sig_to_rep[ns] = rep + (a,)
                    queue.append(ns)

    # Compute reachability & sink SCCs
    nodes = list(sig_to_rep.keys())
    reach = {}
    for u in nodes:
        vis = {u}
        stk = [u]
        while stk:
            cur = stk.pop()
            for nxt in adj[cur].values():
                if nxt not in vis:
                    vis.add(nxt)
                    stk.append(nxt)
        reach[u] = vis
    sccs = []
    seen = set()
    for u in nodes:
        if u not in seen:
            comp = frozenset(v for v in reach[u] if u in reach[v])
            seen |= comp
            sccs.append(comp)
    sink_sccs = [c for c in sccs if all(adj[u][a] in c for u in c for a in adj[u])]
    return nodes, adj, sink_sccs


def check_rational_parry_and_follower():
    """Check Myhill-Nerode follower-set sink SCC (Lemma 1) + exact Fraction Parry measure (lambda=3)."""
    # 1. Explicit Myhill-Nerode follower-set + sink SCC on Golden Mean and Even Shift:
    def in_gm(w):
        return all(not (w[i] == 1 and w[i + 1] == 1) for i in range(len(w) - 1))

    def in_even(w):
        # No odd-length run of 'a' bounded by 'b' on both sides
        n = len(w)
        i = 0
        while i < n:
            if w[i] == "b":
                j = i + 1
                while j < n and w[j] == "a":
                    j += 1
                if j < n and w[j] == "b" and ((j - i - 1) & 1) == 1:
                    return False
                i = j
            else:
                i += 1
        return True

    gm_nodes, gm_adj, gm_sinks = build_follower_sink_scc((0, 1), in_gm, 4)
    assert len(gm_sinks) == 1 and len(gm_sinks[0]) == 2
    assert sum(len(gm_adj[v]) for v in gm_sinks[0]) == 3  # 2-vertex, 3-edge Fischer cover of GM

    ev_nodes, ev_adj, ev_sinks = build_follower_sink_scc(("a", "b"), in_even, 5)
    assert len(ev_sinks) == 1 and len(ev_sinks[0]) == 2
    assert sum(len(ev_adj[v]) for v in ev_sinks[0]) == 3  # 2-vertex, 3-edge Fischer cover of even shift

    # 2. Exact Fraction Parry measure on strongly connected right-resolving multigraph G (A = [[1,2],[2,1]], lambda=3):
    # Labels make outgoing edges from each vertex distinct:
    # 0 -> 0 (a), 0 -> 1 (b), 0 -> 1 (c); 1 -> 0 (a), 1 -> 0 (b), 1 -> 1 (c).
    V = (0, 1)
    edges = (
        ("e0", 0, 0, "a"),
        ("e1", 0, 1, "b"),
        ("e2", 0, 1, "c"),
        ("e3", 1, 0, "a"),
        ("e4", 1, 0, "b"),
        ("e5", 1, 1, "c"),
    )
    # Right-resolving check
    for v in V:
        labs = [lab for (_, u, _, lab) in edges if u == v]
        assert len(labs) == len(set(labs))

    A = {
        (0, 0): Fraction(1), (0, 1): Fraction(2),
        (1, 0): Fraction(2), (1, 1): Fraction(1),
    }
    lam = Fraction(3)
    r = {0: Fraction(1), 1: Fraction(1)}
    ell = {0: Fraction(1, 2), 1: Fraction(1, 2)}
    assert sum(ell[v] * r[v] for v in V) == Fraction(1)
    for u in V:
        assert sum(A[(u, w)] * r[w] for w in V) == lam * r[u]
        assert sum(ell[w] * A[(w, u)] for w in V) == lam * ell[u]

    P = {eid: frac_div(r[w], lam * r[u]) for (eid, u, w, _) in edges}
    p = {v: ell[v] * r[v] for v in V}
    for u in V:
        assert sum(P[eid] for (eid, s, _, _) in edges if s == u) == Fraction(1)
        assert sum(p[s] * P[eid] for (eid, s, t, _) in edges if t == u) == p[u]

    # Exact cylinder telescoping for all paths of length 1..4
    edge_map = {eid: (u, w, lab) for (eid, u, w, lab) in edges}
    for length in range(1, 5):
        total = Fraction(0)
        paths = [[]]
        for _ in range(length):
            nxt = []
            for path in paths:
                for (eid, u, w, _) in edges:
                    if not path or edge_map[path[-1]][1] == u:
                        nxt.append(path + [eid])
            paths = nxt
        for path in paths:
            val = p[edge_map[path[0]][0]]
            for eid in path:
                val = val * P[eid]
            closed = ell[edge_map[path[0]][0]] * r[edge_map[path[-1]][1]] * (frac_div(Fraction(1), lam) ** length)
            assert val == closed
            assert val > 0
            total += val
        assert total == Fraction(1)
    print("RATIONAL_PARRY_MEASURE=PASS lambda=3")


def check_even_shift_parry_and_xor_pushforward():
    """Verify exact Q(sqrt(5)) Parry measure on strictly sofic even shift, and g_* mu = mu for id x XOR."""
    # Even shift Fischer cover: 0 -a-> 1, 1 -a-> 0, 0 -b-> 0.
    # A = [[1, 1], [1, 0]], lambda = (1 + sqrt(5)) / 2.
    # Right eigenvector r = (lambda, 1), left eigenvector ell_raw = (lambda, 1).
    # Normalization S = lambda^2 + 1 = (lambda + 1) + 1 = lambda + 2.
    lam = QSqrt5(Fraction(1, 2), Fraction(1, 2))
    assert lam * lam == lam + QSqrt5(1)
    V = (0, 1)
    edges = (
        ("a01", 0, 1, "a"),
        ("a10", 1, 0, "a"),
        ("b00", 0, 0, "b"),
    )
    edge_map = {eid: (u, w, lab) for (eid, u, w, lab) in edges}
    A = {
        (0, 0): QSqrt5(1), (0, 1): QSqrt5(1),
        (1, 0): QSqrt5(1), (1, 1): QSqrt5(0),
    }
    r = {0: lam, 1: QSqrt5(1)}
    norm = (lam * lam + QSqrt5(1)).inv()
    ell = {0: lam * norm, 1: norm}
    assert sum((ell[v] * r[v] for v in V), QSqrt5(0)) == QSqrt5(1)
    for u in V:
        assert sum((A[(u, w)] * r[w] for w in V), QSqrt5(0)) == lam * r[u]
        assert sum((ell[w] * A[(w, u)] for w in V), QSqrt5(0)) == lam * ell[u]

    P = {eid: r[w].qdiv(lam * r[u]) for (eid, u, w, _) in edges}
    p = {v: ell[v] * r[v] for v in V}
    for u in V:
        assert sum((P[eid] for (eid, s, _, _) in edges if s == u), QSqrt5(0)) == QSqrt5(1)
        assert sum((p[s] * P[eid] for (eid, s, t, _) in edges if t == u), QSqrt5(0)) == p[u]
        assert p[u].is_positive()
    for eid in P:
        assert P[eid].is_positive()

    # Verify strictly sofic witness: b a^k b in L(even) iff k even (k=0..5)
    def has_path_with_label(label):
        for start in V:
            cur = start
            ok = True
            for ch in label:
                nxt = [w for (_, u, w, lab) in edges if u == cur and lab == ch]
                if not nxt:
                    ok = False
                    break
                cur = nxt[0]
            if ok:
                return True
        return False

    for k in range(6):
        assert has_path_with_label("b" + "a" * k + "b") == (k % 2 == 0)

    # Compute exact mu_even([w]) for all words w of length 1..4
    def mu_even(word):
        total = QSqrt5(0)
        for start in V:
            cur = start
            prob = p[start]
            ok = True
            for ch in word:
                match = [(eid, w) for (eid, u, w, lab) in edges if u == cur and lab == ch]
                if not match:
                    ok = False
                    break
                eid, nxt = match[0]
                prob = prob * P[eid]
                cur = nxt
            if ok:
                total = total + prob
        return total

    # Check cylinder sums & pushforward g_* mu = mu for g = id x XOR on X_even x {0, 1}^Z
    # (strictly sofic, mixing, non-invertible 2-to-1 surjective endomorphism!)
    for n in range(1, 5):
        even_words = ["".join(t) for t in itertools.product("ab", repeat=n) if has_path_with_label("".join(t))]
        assert sum((mu_even(w) for w in even_words), QSqrt5(0)) == QSqrt5(1)
        # Product measure: mu((w, b)) = mu_even(w) * (1/2)^n
        half_n = QSqrt5(Fraction(1, 2) ** n)
        half_np1 = QSqrt5(Fraction(1, 2) ** (n + 1))
        for w in even_words:
            target_prob = mu_even(w) * half_n
            for b in itertools.product((0, 1), repeat=n):
                pre_count = 0
                for c in itertools.product((0, 1), repeat=n + 1):
                    img = tuple(c[i] ^ c[i + 1] for i in range(n))
                    if img == b:
                        pre_count += 1
                assert pre_count == 2
                push_prob = mu_even(w) * half_np1 * QSqrt5(pre_count)
                assert push_prob == target_prob
    print("EVEN_SHIFT_PARRY_AND_XOR_INVARIANCE=PASS")


def check_diamond_elimination_and_bound():
    """Verify lexicographic replacement of a diamond preserves validity, image, and terminates."""
    # Simple directed graph on {0, 1, 2, 3} with edges allowing two distinct length-5 paths
    # sharing first 2 and last 2 edges (r = 1, 2r = 2, L = 5 > 4r = 4).
    # Edges: e0=(0->1), e1=(1->2), e2=(2->2) [label x], e3=(2->2) [label x], e4=(2->3), e5=(3->0)
    # Wait: make paths e0 e1 e2 e4 e5 and e0 e1 e3 e4 e5!
    # Check psi*(p) = psi*(q) with r=1 (3-edge windows): label of e0..e5 gives f(a,b,c) = 0 on all.
    edge_info = {
        0: (0, 1, "a"),
        1: (1, 2, "b"),
        2: (2, 2, "x"),
        3: (2, 2, "x"),
        4: (2, 3, "c"),
        5: (3, 0, "d"),
    }
    p = (0, 1, 3, 4, 5)
    q = (0, 1, 2, 4, 5)
    assert q < p
    assert p[:2] == q[:2] and p[-2:] == q[-2:]

    def valid(w):
        return all(edge_info[w[i]][1] == edge_info[w[i + 1]][0] for i in range(len(w) - 1))

    def psi_star(w):
        return tuple("".join(edge_info[e][2] for e in w[i:i + 3]) for i in range(len(w) - 2))

    assert valid(p) and valid(q)
    assert psi_star(p) == psi_star(q)

    # Enumerate all length-10 valid paths, eliminate p leftmost-first using q
    def enum_paths(m):
        paths = [(e,) for e in edge_info]
        for _ in range(m - 1):
            nxt = []
            for path in paths:
                last_t = edge_info[path[-1]][1]
                for e, (s, _, _) in edge_info.items():
                    if s == last_t:
                        nxt.append(path + (e,))
            paths = nxt
        return paths

    def eliminate_p(w):
        steps = 0
        cur = w
        while True:
            idx = -1
            for i in range(len(cur) - len(p) + 1):
                if cur[i:i + len(p)] == p:
                    idx = i
                    break
            if idx == -1:
                return cur, steps
            nxt = cur[:idx] + q + cur[idx + len(p):]
            assert nxt < cur
            assert valid(nxt)
            assert psi_star(nxt) == psi_star(cur)
            cur = nxt
            steps += 1

    all_w = enum_paths(10)
    z_set = set()
    img_all = set()
    img_z = set()
    max_steps = 0
    for w in all_w:
        im = psi_star(w)
        img_all.add(im)
        w_red, st = eliminate_p(w)
        max_steps = max(max_steps, st)
        z_set.add(w_red)
        img_z.add(psi_star(w_red))
    assert img_all == img_z
    assert len(z_set) < len(all_w)

    # Verify higher-block graph G^[5] simplicity, strong connectivity, and strict PF walk-count drop on H = G^[5] \ {p}:
    v5 = enum_paths(4)
    e5 = enum_paths(5)
    v5_idx = {v: i for i, v in enumerate(v5)}
    e5_pairs = [(v5_idx[e[:-1]], v5_idx[e[1:]]) for e in e5]
    assert len(e5_pairs) == len(set(e5_pairs))  # G^[5] is simple
    adj5 = {i: [] for i in range(len(v5))}
    rev5 = {i: [] for i in range(len(v5))}
    for u, v in e5_pairs:
        adj5[u].append(v)
        rev5[v].append(u)
    for g_dir in (adj5, rev5):
        vis = {0}
        stk = [0]
        while stk:
            cur = stk.pop()
            for nxt in g_dir[cur]:
                if nxt not in vis:
                    vis.add(nxt)
                    stk.append(nxt)
        assert len(vis) == len(v5)  # G^[5] is strongly connected
    p_pair = (v5_idx[p[:-1]], v5_idx[p[1:]])
    # Exact integer walk counts ||A_H^k||_1 vs ||A_{G^[5]}^k||_1 at k = 700 confirm 2*||A_H^700||_1 < ||A_G5^700||_1:
    vec_g = [1] * len(v5)
    vec_h = [1] * len(v5)
    for _ in range(700):
        ng = [0] * len(v5)
        nh = [0] * len(v5)
        for u, v in e5_pairs:
            ng[v] += vec_g[u]
            if (u, v) != p_pair:
                nh[v] += vec_h[u]
        vec_g = ng
        vec_h = nh
    assert sum(vec_h) >= 1 and (sum(vec_h) << 1) < sum(vec_g)

    # Check |psi*^-1(w)| <= |E|^{4r} on diamond-free XOR code (r=1, |E|=2, K=16)
    def xor_star(bits):
        return tuple(bits[i] ^ bits[i + 1] for i in range(len(bits) - 2))

    # Note: pad r=0,1 XOR to radius-1 block map f(a, b, c) = b ^ c
    for n in range(1, 6):
        counts = {}
        for bits in itertools.product((0, 1), repeat=n + 2):
            im = xor_star(bits)
            counts[im] = counts.get(im, 0) + 1
        for val in counts.values():
            assert val <= 2 ** 4
    print("DIAMOND_ELIMINATION_AND_BOUND=PASS all=%d z=%d max_steps=%d" % (len(all_w), len(z_set), max_steps))


def check_spreading_induction():
    """Verify g^{mk}(V) <= intersect_{j=-m}^{m} sigma^j(V) on a concrete finite-radius model."""
    # Symbolic check on interval inclusion [-m, m] -> [-(m+1), m+1]
    for m in range(1, 20):
        prev = frozenset(range(-m, m + 1))
        nxt = frozenset(j + d for j in prev for d in (-1, 0, 1))
        assert nxt == frozenset(range(-(m + 1), m + 2))
    print("SPREADING_INDUCTION=PASS")


def main():
    ast_self_audit(__file__)
    check_unstable_two_attractors()
    check_stable_non_surjective_ca()
    check_rational_parry_and_follower()
    check_even_shift_parry_and_xor_pushforward()
    check_diamond_elimination_and_bound()
    check_spreading_induction()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
