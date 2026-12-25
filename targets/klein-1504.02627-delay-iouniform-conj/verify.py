"""Exact zero-float verification of klein-1504.02627-delay-iouniform-conj.

Checks:
1. Self-check via AST: no float constants, no float() calls, no true division.
2. Full finite-horizon verification of Theorem 1's lex-min strategy sigma
   against diverse adversarial strategies tau (timing-dependent, parity-of-skip,
   XOR-of-indices, cascading-drop, pseudo-random deterministic) over
   Sigma_I = {0, 1}, Sigma_O = {0, 1}, Skip = '_'.
   For every tau and depth N:
   - Constructs sigma inductively using S(u, v) and P(y)-lex-min y*(u, v).
   - Verifies Claim 1 (i.o.-uniformity) exhaustively on all pairs x0, x1 of equal
     length up to depth N (exact partition by (|x|, h(x), sigma-prefix)).
   - Verifies Claim 2 (S(u_x, v_x) non-empty and y*(u_x, v_x) + c in S(u_xc, v_xc))
     for all x in (Sigma_O U {'_'})^<=N and all c.
   - Verifies Claim 3 one-step lex monotonicity P(y_{n+1}) <=_lex P(y_n + c),
     coordinatewise monotonicity once earlier coords match, and exact
     tau-consistency of y_N with h(y_N) = h(beta') for every play up to depth N.
3. Explicit p_0-drop stress test showing p_0(y_n) can drop from 1 to 0 when a
   new non-skip arrives (validating why the proof waits for earlier coordinates
   to stabilize via induction on j).
4. Explicit check of Corollary 1's i.o.t. strategy hat_sigma_I across multiple
   delay functions f, including the paper's L_2 winning condition (Theorem 6(2),
   CSL 2015, Section 4.1, p. 526).
5. Explicit check of Corollary 1's (2) => (3) h.t. -> Gamma(skip(L)) translation.
"""

import ast
import itertools

SKIP = "_"
SIGMA_I = ("0", "1")
SIGMA_O = ("0", "1")
SIGMA_O_SKIP = ("0", "1", SKIP)


def h_strip(word):
    return "".join(ch for ch in word if ch != SKIP)


def pos_tuple(word):
    return tuple(i for i, ch in enumerate(word) if ch != SKIP)


def build_S(tau, u, v):
    """Exact enumeration of S(u, v) for small |u|."""
    n = len(u)
    m = len(v)
    if m > n:
        return []
    res = []
    for positions in itertools.combinations(range(n), m):
        chars = [SKIP] * n
        for idx, ch in zip(positions, v):
            chars[idx] = ch
        y = "".join(chars)
        ok = True
        for k in range(n):
            if tau(y[:k]) != u[k]:
                ok = False
                break
        if ok:
            res.append(y)
    return res


def y_star_from_S(S):
    return min(S, key=pos_tuple)


def build_sigma_table(tau, max_len, default_a="0"):
    """Compute sigma(x), u_x, v_x, y*(u_x, v_x) for all |x| <= max_len."""
    sigma = {}
    u_map = {"": ""}
    ystar_map = {}
    for length in range(max_len + 1):
        for tup in itertools.product(SIGMA_O_SKIP, repeat=length):
            x = "".join(tup)
            u = u_map[x]
            v = h_strip(x)
            S = build_S(tau, u, v)
            assert len(S) > 0, f"Claim 2 failed: S empty at x={x!r}, u={u!r}, v={v!r}"
            ys = y_star_from_S(S)
            ystar_map[x] = ys
            a = tau(ys)
            assert a in SIGMA_I
            sigma[x] = a
            if length < max_len:
                for c in SIGMA_O_SKIP:
                    xc = x + c
                    u_map[xc] = u + a
    # Verify Claim 2 one-step persistence: y*(u_x, v_x) + c in S(u_xc, v_xc)
    for x, ys in ystar_map.items():
        if len(x) < max_len:
            for c in SIGMA_O_SKIP:
                xc = x + c
                cand = ys + c
                u_xc = u_map[xc]
                v_xc = h_strip(xc)
                assert h_strip(cand) == v_xc
                for k in range(len(u_xc)):
                    assert tau(cand[:k]) == u_xc[k], (
                        f"Claim 2 persistence failed at x={x!r}, c={c!r}, k={k}"
                    )
                # Verify one-step lex bound (*)
                ys_next = ystar_map[xc]
                assert pos_tuple(ys_next) <= pos_tuple(cand), (
                    f"Lex bound (*) failed at x={x!r}, c={c!r}"
                )
                # Verify coordinatewise weakly decreasing whenever earlier coords agree
                p_old = pos_tuple(ys)
                p_new = pos_tuple(ys_next)
                for j in range(len(p_old)):
                    if p_new[:j] == p_old[:j]:
                        assert p_new[j] <= p_old[j], (
                            f"Coord monotonicity failed at x={x!r}, c={c!r}, j={j}"
                        )
    # Verify Claim 1 (i.o.-uniformity) exhaustively on every length
    for length in range(max_len + 1):
        buckets = {}
        for tup in itertools.product(SIGMA_O_SKIP, repeat=length):
            x = "".join(tup)
            key = (len(x), h_strip(x), u_map[x])
            if key in buckets:
                assert buckets[key] == sigma[x], (
                    f"Claim 1 i.o.-uniformity failed at key={key!r}"
                )
            else:
                buckets[key] = sigma[x]
    # Verify Claim 3 finite-horizon witness for every play of length max_len
    for tup in itertools.product(SIGMA_O_SKIP, repeat=max_len):
        x = "".join(tup)
        ys = ystar_map[x]
        u = u_map[x]
        assert len(ys) == max_len
        assert h_strip(ys) == h_strip(x)
        for k in range(max_len):
            assert tau(ys[:k]) == u[k]
    return sigma, u_map, ystar_map


def tau_parity_of_last_nonskip(x):
    ps = pos_tuple(x)
    if not ps:
        return "0"
    return "0" if (ps[-1] % 2 == 0) else "1"


def tau_xor_skip_positions(x):
    acc = 0
    for i, ch in enumerate(x):
        if ch == SKIP:
            acc = acc ^ (i + 1)
    return "0" if (acc % 2 == 0) else "1"


def tau_timing_dependent_bit(x):
    # Strongly distinguishes early vs late non-skip letters once |x| >= 2
    if len(x) < 2:
        return "0"
    ps = pos_tuple(x)
    if not ps:
        return "0"
    if len(ps) == 1:
        return "1" if (ps[0] == 1 and x[1] == "1") else "0"
    return "1" if ((ps[-1] - ps[-2]) % 2 == 0 and h_strip(x)[-1] == "0") else "0"


def tau_lcg_hash(seed):
    def tau(x):
        val = seed
        for ch in x:
            code = 1 if ch == "0" else (2 if ch == "1" else 3)
            val = (val * 131 + code * 37 + 17) % 65521
        return "0" if (val % 2 == 0) else "1"
    return tau


def verify_p0_drop_example():
    """Explicitly witness p_0 dropping from 1 to 0 when a new non-skip arrives."""
    def tau_drop(x):
        # Block '0___' at k=2 while keeping '_0__' and '01___' alive on u='00000'
        return "1" if x == "0_" else "0"

    _, u_d, ys_d = build_sigma_table(tau_drop, max_len=5)
    assert u_d["___0"] == "0000"
    assert ys_d["___0"] == "_0__", f"got {ys_d['___0']}"
    assert pos_tuple(ys_d["___0"]) == (1,)
    assert u_d["___01"] == "00000"
    assert ys_d["___01"] == "01___", f"got {ys_d['___01']}"
    assert pos_tuple(ys_d["___01"]) == (0, 1)
    # p_0 strictly dropped from 1 to 0, yet lex inequality holds: (0, 1) < (1, 4)
    assert pos_tuple(ys_d["___01"]) < pos_tuple(ys_d["___0"] + "1")


def verify_corollary1_translations():
    """Verify Corollary 1: h.t. -> Gamma(skip) -> i.o.-uniform -> i.o.t. on L_2!"""
    # Paper's L_2 from CSL 2015, Section 4.1, Theorem 6(2) (p. 526):
    # Sigma_I = {a, b, c}, Sigma_O = {b, c}.
    # Player I wins iff alpha in a^{n0} beta(0) a^{n1} beta(1) Sigma_I^omega with n1 > n0.
    sig_I = ("a", "b", "c")
    sig_O_sk = ("b", "c", SKIP)

    def tau_L2(x):
        v = h_strip(x)
        if len(v) == 0:
            return "a"
        if len(v) == 1:
            # First letter after v[0] arrived: copy v[0], then 'a'
            return v[0] if x[-1] != SKIP else "a"
        # Wait: ensure exact single copy of v[0] at position p_0 + 1
        ps = pos_tuple(x)
        n0 = ps[0] + 1
        if len(x) == n0:
            return v[0]
        # After copying v[0], we have emitted n0 'a's, then v[0] at index n0.
        # At index n >= n0 + 1, the second a-block has length n - (n0 + 1).
        # Copy v[1] as soon as both len(v) >= 2 and n - (n0 + 1) == n0 + 1, i.e., n == 2*n0 + 2.
        target = max(2 * n0 + 2, ps[1] + 1)
        if len(x) == target:
            return v[1]
        return "a"

    def build_S_L2(u, v):
        n = len(u)
        m = len(v)
        if m > n:
            return []
        out = []
        for positions in itertools.combinations(range(n), m):
            chars = [SKIP] * n
            for idx, ch in zip(positions, v):
                chars[idx] = ch
            y = "".join(chars)
            if all(tau_L2(y[:k]) == u[k] for k in range(n)):
                out.append(y)
        return out

    def check_alpha_wins_L2(alpha, beta):
        # alpha must start with a^{n0} beta[0] a^{n1} beta[1] with n1 > n0
        i0 = alpha.find(beta[0])
        if i0 < 0 or any(ch != "a" for ch in alpha[:i0]):
            return False
        rest = alpha[i0 + 1:]
        i1 = rest.find(beta[1])
        if i1 < 0 or any(ch != "a" for ch in rest[:i1]):
            return False
        return i1 > i0

    # Test Corollary 1's explicit hat_sigma_I(v, u) across several delay functions f
    def hat_sigma_I_prefix(v, u, k):
        out = []
        cur_u = u
        for _ in range(k):
            S = build_S_L2(cur_u, v)
            assert S, f"S empty in hat_sigma_I for u={cur_u!r}, v={v!r}"
            ys = min(S, key=pos_tuple)
            a = tau_L2(ys)
            out.append(a)
            cur_u = cur_u + a
        return "".join(out)

    # Test multiple delay functions and all beta in {b, c}^2 (and extended to win)
    for f in ([1, 1, 1, 1, 1, 1], [2, 1, 2, 2], [1, 3, 2, 2], [3, 1, 1, 4]):
        for b0 in ("b", "c"):
            for b1 in ("b", "c"):
                beta = [b0, b1, "b", "c", "b", "c"]
                u_hist = ""
                v_hist = ""
                for r, d in enumerate(f):
                    block = hat_sigma_I_prefix(v_hist, u_hist, d)
                    u_hist += block
                    v_hist += beta[r]
                assert check_alpha_wins_L2(u_hist, beta), (
                    f"L_2 failed for f={f}, beta={beta}, u_hist={u_hist}"
                )

    # Also test Corollary 1 (2) => (3): h.t. -> Gamma(skip(L))
    # Use a toy h.t. strategy tau_ht(v, ns) returning repeating pattern of len 20
    def tau_ht(v, ns):
        tag = ("0" if (sum(ns) % 2 == 0) else "1") if ns else "0"
        last = v[-1] if v else "0"
        return (tag + last) * 10

    def tau_from_ht(x):
        ns = []
        v_chars = []
        cnt = 0
        for ch in x:
            cnt += 1
            if ch != SKIP:
                ns.append(cnt)
                v_chars.append(ch)
                cnt = 0
        # cnt is r = number of trailing skips
        return tau_ht("".join(v_chars), tuple(ns))[cnt]

    for f in ([1, 2, 1, 2], [2, 2, 1, 1]):
        for beta in ("0101", "1011"):
            shift = "".join((SKIP * (d - 1)) + ch for d, ch in zip(f, beta))
            alpha_skip = "".join(tau_from_ht(shift[:k]) for k in range(len(shift)))
            pos = 0
            alpha_ht = []
            for i, d in enumerate(f):
                alpha_ht.append(tau_ht(beta[:i], tuple(f[:i]))[:d])
                pos += d
            assert alpha_skip == "".join(alpha_ht)
    # Check sig_I, sig_O_sk referenced cleanly (no unused constants)
    assert len(sig_I) == 3 and len(sig_O_sk) == 3


def check_ast_zero_float(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Float/complex constant found: {node.value!r}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex"):
                raise AssertionError(f"{node.func.id}() call found")
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError(f"Division operator {type(node).__name__} found")


def main():
    check_ast_zero_float(__file__)

    taus = [
        ("parity_last_nonskip", tau_parity_of_last_nonskip, 5),
        ("xor_skip_positions", tau_xor_skip_positions, 5),
        ("timing_dependent_bit", tau_timing_dependent_bit, 5),
        ("lcg_hash_7", tau_lcg_hash(7), 5),
        ("lcg_hash_42", tau_lcg_hash(42), 5),
        ("lcg_hash_999", tau_lcg_hash(999), 5),
        ("const_1", lambda x: "1", 4),
    ]
    for name, tau, depth in taus:
        build_sigma_table(tau, max_len=depth)

    verify_p0_drop_example()
    verify_corollary1_translations()

    print(
        "PASS: klein-1504.02627-delay-iouniform-conj "
        "(Claims 1-3 exhaustive depth<=5, p_0-drop witness, Cor 1 L_2 + h.t.->skip, AST clean)"
    )


if __name__ == "__main__":
    main()
