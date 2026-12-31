"""Standalone exact zero-float verifier for the refutation of Berbeglia-Sloan-Vetta's
Section 5 conjecture and Section 6 open question (arXiv:1409.7979v3, lines 1611 & 1620;
published in J. Math. Econ. 82:171-183, May 2019, doi:10.1016/j.jmateco.2018.11.002).

Verifies:
  1. AST self-check: zero float literals, zero `float` identifiers, zero `/` (`ast.Div`) nodes.
  2. Complete extensive-form pure SPNE verification across ALL reachable subgames,
     ALL continuous prices p in R_{>=0} (exact piecewise-linear endpoint and open-interval
     limit analysis), and ALL 2^|S| possible off-path remaining subsets (including arbitrary
     unilateral and simultaneous buyer deviations) for 12 concrete strictly-distinct-valuation
     instances:
       - CE1A (T=3, N=4): V = (14, 8, 6, 4), rev 22 > 20 = max_skimming = sum p_i.
       - CE1B (T=3, N=4): V = (14, 12, 10, 6), strictly decreasing prices (10, 9, 6), rev 34 > 32.
       - CE2  (T=3, N=5): V = (400, 260, 102, 101, 100), rev 820 > 780 = Pi^M + p_1 > 660.
       - Literal F3(k=3, 4): (36, 23, 11, 10, 9) and (80, 49, 19, 18, 17, 16).
       - CE3A (T=4, N=6): V = (580, 280, 190, 72, 71, 70), rev 1170 > 1160 = 2 * Pi^M > 1050.
       - Literal F4a(k=3, 4): (73, 36, 24, 11, 10, 9) and (161, 80, 53, 19, 18, 17, 16).
       - CE3B (T=4, N=7): V = (105, 40, 27, 26, 12, 11, 10), rev 213 > 210 = 2 * Pi^M > 197.
       - Literal F4b(k=3, 4): (93, 36, 24, 23, 11, 10, 9) and (197, 80, 50, 49, 19, 18, 17, 16).
       - CE4  (T=4, N=6, 100% SMP-tie-free on all 63 nonempty subsets!):
              V = (87, 55, 37, 36, 25, 12), rev 159 > 148 = max skimming T=4 SPNE;
              also verifies DP-tie perturbation sensitivity on R = (87, 55, 37, 25, 12).
  3. Exact verification of all closed-form inequalities and exact Fraction ratios for the
     three infinite strictly-distinct-valuation families (k in {3, 4, 5, 10, 25, 50, 100, 500}):
       - Family F3  (T=3): Pi^D / (Pi^M + p_1) -> 4/3, Pi^D / Pi^M -> 2.
       - Family F4a (T=4): Pi^D / Pi^M -> 13/6 > 2.
       - Family F4b (T=4): Pi^D / Pi^M -> 9/4 = 2.25 > 2.
"""

import ast
from fractions import Fraction
import itertools
from pathlib import Path


def ast_self_check(path: Path) -> None:
    """Enforce zero float literals, zero `float` identifiers, and zero `/` (`ast.Div`) nodes."""
    src = path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(path))
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Forbidden float literal at line {node.lineno}: {node.value}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"Forbidden float identifier at line {node.lineno}")


# ---------------------------------------------------------------------------
# Core static monopoly & Section 3 strong-Markov skimming SPNE infrastructure
# ---------------------------------------------------------------------------


def smp_all(S: tuple[int, ...]) -> tuple[int, list[int]]:
    """Return (Pi^M(S), all static monopoly prices of S) for sorted-desc tuple S."""
    if not S:
        return 0, [0]
    best = -1
    prices: list[int] = []
    for i, v in enumerate(S):
        rev = (i + 1) * v
        if rev > best:
            best = rev
            prices = [v]
        elif rev == best and v not in prices:
            prices.append(v)
    return best, prices


def smp_high(S: tuple[int, ...]) -> tuple[int, int]:
    """Static monopoly (rev, price) breaking ties to the HIGHEST price."""
    rev, ps = smp_all(S)
    return rev, max(ps)


def smp_low(S: tuple[int, ...]) -> tuple[int, int]:
    """Static monopoly (rev, price) breaking ties to the LOWEST price."""
    rev, ps = smp_all(S)
    return rev, min(ps)


def sum_pi(V: tuple[int, ...], tie_high: bool = True) -> int:
    """Compute sum_{i=1}^N p_i for sorted-desc V."""
    fn = smp_high if tie_high else smp_low
    return sum(fn(V[i:])[1] for i in range(len(V)))


def is_smp_tie_free(V: tuple[int, ...]) -> bool:
    """True iff V has strictly distinct values and every nonempty subset has a unique SMP."""
    n = len(V)
    if len(set(V)) != n:
        return False
    for r in range(1, n + 1):
        for comb in itertools.combinations(V, r):
            _, ps = smp_all(comb)
            if len(ps) != 1:
                return False
    return True


def build_strong_markov(
    V: tuple[int, ...], T: int, tie_high: bool = True
) -> dict[tuple[tuple[int, ...], int], tuple[int, int, int, tuple[int, ...]]]:
    """Build Section 3 strong-Markov skimming DP for every subset S of V and tau in 0..T.

    dp[(S, tau)] = (rev, mu_star, k_buy, taus_tuple)
      - for tau == 1: taus_tuple = S (buy iff p <= v_i)
      - for tau >= 2: taus_tuple[i] = mu_star(S[i:], tau - 1) (buy iff p <= taus_tuple[i]).
    """
    assert len(set(V)) == len(V), "Expected strictly distinct valuations"
    assert list(V) == sorted(V, reverse=True), "Expected valuations sorted strictly descending"
    smp_fn = smp_high if tie_high else smp_low
    n = len(V)
    subsets = [
        tuple(V[i] for i in range(n) if (mask >> i) & 1) for mask in range(1 << n)
    ]
    dp: dict[tuple[tuple[int, ...], int], tuple[int, int, int, tuple[int, ...]]] = {}
    for S in subsets:
        dp[(S, 0)] = (0, 0, 0, ())
        if not S:
            for tau in range(1, T + 1):
                dp[(S, tau)] = (0, 0, 0, ())
        else:
            rev, p = smp_fn(S)
            k = sum(1 for v in S if v >= p)
            dp[(S, 1)] = (rev, p, k, S)
    for tau in range(2, T + 1):
        for S in subsets:
            if not S:
                continue
            m = len(S)
            taus = tuple(dp[(S[i:], tau - 1)][1] for i in range(m))
            for i in range(m - 1):
                assert taus[i] >= taus[i + 1], f"Non-monotone threats on {S}, tau={tau}: {taus}"
            best_rev = -1
            best_mu = -1
            best_k = -1
            for k in range(1, m + 1):
                # Under cutoff strategy "buy iff p <= taus[i]", charging p = taus[k - 1]
                # induces all consumers with taus[i] >= p to buy, so k must be the rightmost
                # index of its equal-threat-price block (k == m or taus[k] < taus[k - 1]).
                if k < m and taus[k] == taus[k - 1]:
                    continue
                p = taus[k - 1]
                r = k * p + dp[(S[k:], tau - 1)][0]
                better = r > best_rev or (
                    r == best_rev and (p > best_mu if tie_high else p < best_mu)
                )
                if better:
                    best_rev = r
                    best_mu = p
                    best_k = k
            wait_rev = dp[(S, tau - 1)][0]
            assert best_rev >= wait_rev, f"NeverWait failed on {S}, tau={tau}"
            dp[(S, tau)] = (best_rev, best_mu, best_k, taus)
    return dp


def sm_buyer_payoff(
    S: tuple[int, ...],
    tau: int,
    v: int,
    dp: dict[tuple[tuple[int, ...], int], tuple[int, int, int, tuple[int, ...]]],
) -> int:
    """Exact equilibrium utility of buyer v starting from (S, tau) under strong-Markov dp."""
    cur_S = S
    cur_tau = tau
    while cur_tau >= 1 and cur_S:
        _, mu, k, _ = dp[(cur_S, cur_tau)]
        pos = cur_S.index(v)
        if pos < k:
            return v - mu
        cur_S = cur_S[k:]
        cur_tau -= 1
    return 0


def verify_strong_markov_everywhere(
    V: tuple[int, ...],
    T: int,
    dp: dict[tuple[tuple[int, ...], int], tuple[int, int, int, tuple[int, ...]]],
) -> int:
    """Exhaustively verify that `dp` is an exact SPNE at every subset S of V, every tau=1..T,
    every continuous price p in R_{>=0}, and every unilateral buyer/seller deviation.

    Returns the number of (S, tau) subgame nodes verified.
    """
    n = len(V)
    nodes = 0
    for mask in range(1, 1 << n):
        S = tuple(V[i] for i in range(n) if (mask >> i) & 1)
        m = len(S)
        for tau in range(1, T + 1):
            nodes += 1
            rev_star, mu_star, k_star, taus = dp[(S, tau)]
            if tau == 1:
                for i, v in enumerate(S):
                    assert rev_star >= (i + 1) * v
                assert sum(1 for v in S if v >= mu_star) == k_star
                assert k_star * mu_star == rev_star
                continue
            crit = sorted(set(taus))
            # Seller optimality over ALL p in R_{>=0}:
            assert dp[(S, tau - 1)][0] <= rev_star
            for c in crit:
                k = sum(1 for tv in taus if tv >= c)
                assert k * c + dp[(S[k:], tau - 1)][0] <= rev_star
            k_on = sum(1 for tv in taus if tv >= mu_star)
            assert k_on == k_star
            assert k_on * mu_star + dp[(S[k_on:], tau - 1)][0] == rev_star

            # Buyer Nash equilibrium at ALL p in R_{>=0}:
            pts = [0] + crit
            for idx in range(len(pts) - 1):
                a = pts[idx]
                b = pts[idx + 1]
                k = sum(1 for tv in taus if tv >= b)
                rem = S[k:]
                for i in range(k):
                    S_dev = tuple(sorted(rem + (S[i],), reverse=True))
                    u_dev = sm_buyer_payoff(S_dev, tau - 1, S[i], dp)
                    assert S[i] - b >= u_dev, (
                        f"SM buyer dev on {S}, tau={tau}, p={b}, v={S[i]}"
                    )
                for j in range(k, m):
                    u_wait = sm_buyer_payoff(rem, tau - 1, S[j], dp)
                    assert u_wait >= S[j] - a, (
                        f"SM wait dev on {S}, tau={tau}, p->{a}+, v={S[j]}"
                    )
            top_c = crit[-1]
            for j in range(m):
                u_wait = sm_buyer_payoff(S, tau - 1, S[j], dp)
                assert u_wait >= S[j] - top_c, (
                    f"SM wait dev on {S}, tau={tau}, p->{top_c}+, v={S[j]}"
                )
    return nodes


# ---------------------------------------------------------------------------
# General extensive-form continuous-price SPNE verifier (mode automaton)
# ---------------------------------------------------------------------------


class ProfileVerifier:
    """Exact recursive continuous-price SPNE verifier for extensive-form strategy profiles."""

    def __init__(
        self,
        V: tuple[int, ...],
        T: int,
        custom_nodes: dict[tuple[str, tuple[int, ...], int], dict],
    ) -> None:
        self.V = V
        self.T = T
        self.custom_nodes = custom_nodes
        self.dp_high = build_strong_markov(V, T, tie_high=True)
        self.dp_low = build_strong_markov(V, T, tie_high=False)
        self.sm_high_nodes = verify_strong_markov_everywhere(V, T, self.dp_high)
        self.sm_low_nodes = verify_strong_markov_everywhere(V, T, self.dp_low)
        self.cache: dict[tuple[str, tuple[int, ...], int], tuple[int, dict[int, int]]] = {}

    def evaluate_node(
        self, mode: str, S: tuple[int, ...], tau: int
    ) -> tuple[int, dict[int, int]]:
        """Verify subgame perfection at (mode, S, tau) and return (seller_rev, {v: utility})."""
        if tau == 0 or not S:
            return 0, {v: 0 for v in S}
        if mode == "SM_high":
            rev = self.dp_high[(S, tau)][0]
            payoffs = {v: sm_buyer_payoff(S, tau, v, self.dp_high) for v in S}
            return rev, payoffs
        if mode == "SM_low":
            rev = self.dp_low[(S, tau)][0]
            payoffs = {v: sm_buyer_payoff(S, tau, v, self.dp_low) for v in S}
            return rev, payoffs

        key = (mode, S, tau)
        if key in self.cache:
            return self.cache[key]

        assert key in self.custom_nodes, f"Missing custom node spec for {key}"
        spec = self.custom_nodes[key]
        mu_star: int = spec["mu"]
        assert mu_star >= 0

        if tau == 1:
            opt_rev, smps = smp_all(S)
            assert mu_star in smps, f"Period-T price {mu_star} not in SMP({S})={smps}"
            payoffs = {v: (v - mu_star if v >= mu_star else 0) for v in S}
            self.cache[key] = (opt_rev, payoffs)
            return opt_rev, payoffs

        pieces = spec["pieces"]
        # 1. Verify exact partition of [0, +inf):
        assert len(pieces) >= 2
        assert pieces[0][0] == "point" and pieces[0][1] == 0 and pieces[0][2] == 0
        for idx in range(len(pieces) - 1):
            k1, a1, b1, _, _ = pieces[idx]
            k2, a2, b2, _, _ = pieces[idx + 1]
            if k1 == "point":
                assert a1 == b1
                assert k2 == "open" and a2 == a1
                assert b2 is None or b2 > a2
            else:
                assert k1 == "open" and b1 is not None and b1 > a1
                assert k2 == "point" and a2 == b1 and b2 == b1
        assert pieces[-1][0] == "open" and pieces[-1][2] is None

        # 2. Verify buyer NE on EVERY piece, continuation SPNE on ALL 2^|S| subsets,
        #    and seller optimality over ALL p in [0, +inf):
        on_path_found = False
        on_path_rev = -1
        on_path_payoffs: dict[int, int] = {}
        piece_revs: list[tuple[str, int, int | None, int]] = []
        S_set = set(S)

        for kind, a, b, B_tuple, next_mode_fn in pieces:
            B_set = set(B_tuple)
            assert B_set.issubset(S_set), f"Invalid buyers {B_tuple} not in {S} at {key}"
            assert len(B_set) == len(B_tuple), f"Duplicate buyers in {B_tuple} at {key}"
            rem_S = tuple(v for v in S if v not in B_set)

            cont_mode = next_mode_fn(rem_S)
            cont_rev, cont_payoffs = self.evaluate_node(cont_mode, rem_S, tau - 1)

            if kind == "point":
                p_buy_worst = a
                p_wait_worst = a
                sup_seller_rev = len(B_tuple) * a + cont_rev
            else:
                if B_tuple:
                    assert b is not None, (
                        f"Nonempty B={B_tuple} on unbounded interval ({a}, +inf) at {key}"
                    )
                    p_buy_worst = b
                    sup_seller_rev = len(B_tuple) * b + cont_rev
                else:
                    p_buy_worst = a
                    sup_seller_rev = cont_rev
                p_wait_worst = a

            # (a) Every buyer u in B_tuple weakly prefers buying at p_buy_worst:
            for u in B_tuple:
                S_dev = tuple(sorted(rem_S + (u,), reverse=True))
                dev_mode = next_mode_fn(S_dev)
                _, dev_payoffs = self.evaluate_node(dev_mode, S_dev, tau - 1)
                u_buy = u - p_buy_worst
                u_wait = dev_payoffs[u]
                assert u_buy >= u_wait, (
                    f"Buyer {u} deviates at {key} piece=({kind},{a},{b}): "
                    f"buy={u_buy} < wait={u_wait} (S_dev={S_dev}, dev_mode={dev_mode})"
                )

            # (b) Every non-buyer w in rem_S weakly prefers waiting at p_wait_worst:
            for w in rem_S:
                u_wait = cont_payoffs[w]
                u_buy_sup = w - p_wait_worst
                assert u_wait >= u_buy_sup, (
                    f"Non-buyer {w} deviates at {key} piece=({kind},{a},{b}): "
                    f"wait={u_wait} < buy_sup={u_buy_sup} (rem={rem_S}, cont_mode={cont_mode})"
                )

            # (c) Verify ALL 2^|S| possible remaining subsets map to verified SPNE modes:
            m_S = len(S)
            for r_mask in range(1, 1 << m_S):
                R_sub = tuple(S[i] for i in range(m_S) if (r_mask >> i) & 1)
                self.evaluate_node(next_mode_fn(R_sub), R_sub, tau - 1)

            piece_revs.append((kind, a, b, sup_seller_rev))

            if (kind == "point" and mu_star == a) or (
                kind == "open" and a < mu_star and (b is None or mu_star < b)
            ):
                assert not on_path_found
                on_path_found = True
                on_path_rev = len(B_tuple) * mu_star + cont_rev
                on_path_payoffs = {
                    v: (v - mu_star if v in B_set else cont_payoffs[v]) for v in S
                }

        assert on_path_found, f"mu_star={mu_star} not matched in pieces at {key}"

        for kind, a, b, sup_r in piece_revs:
            assert sup_r <= on_path_rev, (
                f"Seller deviation beats mu*={mu_star} at {key}: "
                f"piece=({kind},{a},{b}) sup_rev={sup_r} > on_path_rev={on_path_rev}"
            )

        self.cache[key] = (on_path_rev, on_path_payoffs)
        return on_path_rev, on_path_payoffs


def make_sm_pieces_with_override(
    S: tuple[int, ...],
    tau: int,
    dp: dict[tuple[tuple[int, ...], int], tuple[int, int, int, tuple[int, ...]]],
    default_mode: str,
    override_price: int,
    override_B: tuple[int, ...],
    override_next_mode_fn,
) -> list[tuple]:
    """Exact partition of [0, +inf) applying `override_B`/`override_next_mode_fn` at
    `p == override_price` and falling back to strong-Markov `dp` (`default_mode`) everywhere else.
    """
    _, _, _, taus = dp[(S, tau)]
    pts = sorted(set([0, override_price] + list(taus)))
    pieces: list[tuple] = []

    def sm_B_at_upper(p_upper: int) -> tuple[int, ...]:
        k = sum(1 for tv in taus if tv >= p_upper)
        return S[:k]

    def sm_next(_rem: tuple[int, ...]) -> str:
        return default_mode

    for idx, pt in enumerate(pts):
        if pt == override_price:
            pieces.append(("point", pt, pt, override_B, override_next_mode_fn))
        else:
            pieces.append(("point", pt, pt, sm_B_at_upper(pt), sm_next))
        if idx + 1 < len(pts):
            nxt = pts[idx + 1]
            pieces.append(("open", pt, nxt, sm_B_at_upper(nxt), sm_next))
        else:
            pieces.append(("open", pt, None, (), sm_next))
    return pieces


# ---------------------------------------------------------------------------
# Concrete Counterexamples 1A & 1B (T=3, N=4)
# ---------------------------------------------------------------------------


def verify_ce1a() -> None:
    V = (14, 8, 6, 4)
    E1 = (14, 8, 4)
    E2 = (8, 4)
    E3 = (8, 6, 4)
    T = 3

    piM, smps = smp_all(V)
    assert piM == 18 and smps == [6]
    assert sum_pi(V, tie_high=True) == 20

    dp_hi = build_strong_markov(V, T, tie_high=True)
    assert dp_hi[(V, 3)][0] == 20

    custom: dict[tuple[str, tuple[int, ...], int], dict] = {
        ("T1_high", E2, 1): {"mu": 8},
        ("T1_low", E2, 1): {"mu": 4},
        ("T1_low", E3, 1): {"mu": 4},
        ("NS2_E1", E1, 2): {
            "mu": 6,
            "pieces": [
                ("point", 0, 0, E1, lambda _r: "SM_high"),
                ("open", 0, 4, E1, lambda _r: "SM_high"),
                ("point", 4, 4, E1, lambda _r: "SM_high"),
                ("open", 4, 6, (14,), lambda r: "T1_low" if r == E2 else "SM_high"),
                ("point", 6, 6, (14, 8), lambda r: "T1_high" if r == E2 else "SM_high"),
                ("open", 6, 8, (14,), lambda r: "T1_low" if r == E2 else "SM_high"),
                ("point", 8, 8, (14,), lambda r: "T1_low" if r == E2 else "SM_high"),
                ("open", 8, None, (), lambda _r: "SM_high"),
            ],
        },
        ("PUN2_V", V, 2): {
            "mu": 7,
            "pieces": [
                ("point", 0, 0, V, lambda _r: "SM_high"),
                ("open", 0, 4, V, lambda _r: "SM_high"),
                ("point", 4, 4, V, lambda _r: "SM_high"),
                ("open", 4, 6, (14,), lambda r: "T1_low" if r == E3 else "SM_high"),
                ("point", 6, 6, (14,), lambda r: "T1_low" if r == E3 else "SM_high"),
                ("open", 6, None, (), lambda _r: "SM_high"),
            ],
        },
        ("ROOT", V, 3): {
            "mu": 6,
            "pieces": make_sm_pieces_with_override(
                V,
                3,
                dp_hi,
                "SM_high",
                override_price=6,
                override_B=(6,),
                override_next_mode_fn=lambda r: (
                    "NS2_E1" if r == E1 else ("PUN2_V" if r == V else "SM_high")
                ),
            ),
        },
    }

    pv = ProfileVerifier(V, T, custom)
    rev, payoffs = pv.evaluate_node("ROOT", V, 3)
    assert rev == 22
    assert payoffs == {14: 8, 8: 2, 6: 0, 4: 0}
    print(
        f"[PASS] CE1A T=3 N=4 V={V}: rev={rev} > max_skim=20 = sum_pi=20 "
        f"(Pi^M={piM}; {pv.sm_high_nodes} SM + {len(pv.cache)} custom nodes)"
    )


def verify_ce1b() -> None:
    V = (14, 12, 10, 6)
    E1 = (14, 12, 6)
    E2 = (12, 6)
    T = 3

    piM, smps = smp_all(V)
    assert piM == 30 and smps == [10]
    assert sum_pi(V, tie_high=True) == 32

    dp_hi = build_strong_markov(V, T, tie_high=True)
    assert dp_hi[(V, 3)][0] == 32
    assert dp_hi[(V, 2)][0] == 32

    custom: dict[tuple[str, tuple[int, ...], int], dict] = {
        ("T1_high", E2, 1): {"mu": 12},
        ("T1_low", E2, 1): {"mu": 6},
        ("NS2_E1", E1, 2): {
            "mu": 9,
            "pieces": [
                ("point", 0, 0, E1, lambda _r: "SM_high"),
                ("open", 0, 6, E1, lambda _r: "SM_high"),
                ("point", 6, 6, E1, lambda _r: "SM_high"),
                ("open", 6, 9, (14,), lambda r: "T1_low" if r == E2 else "SM_high"),
                ("point", 9, 9, (14, 12), lambda r: "T1_high" if r == E2 else "SM_high"),
                ("open", 9, 12, (14,), lambda r: "T1_low" if r == E2 else "SM_high"),
                ("point", 12, 12, (14,), lambda r: "T1_low" if r == E2 else "SM_high"),
                ("open", 12, None, (), lambda _r: "SM_high"),
            ],
        },
        ("NS2_V", V, 2): {
            "mu": 10,
            "pieces": make_sm_pieces_with_override(
                V,
                2,
                dp_hi,
                "SM_high",
                override_price=10,
                override_B=(14, 10),
                override_next_mode_fn=lambda r: "T1_low" if r == E2 else "SM_high",
            ),
        },
        ("ROOT", V, 3): {
            "mu": 10,
            "pieces": make_sm_pieces_with_override(
                V,
                3,
                dp_hi,
                "SM_high",
                override_price=10,
                override_B=(10,),
                override_next_mode_fn=lambda r: (
                    "NS2_E1" if r == E1 else ("NS2_V" if r == V else "SM_high")
                ),
            ),
        },
    }

    pv = ProfileVerifier(V, T, custom)
    rev, payoffs = pv.evaluate_node("ROOT", V, 3)
    assert rev == 34
    assert payoffs == {14: 5, 12: 3, 10: 0, 6: 0}
    print(
        f"[PASS] CE1B T=3 N=4 V={V} (strictly dec 10>9>6): rev={rev} > max_skim=32 = sum_pi=32 "
        f"(Pi^M={piM}; {pv.sm_high_nodes} SM + {len(pv.cache)} custom nodes)"
    )


# ---------------------------------------------------------------------------
# Reusable T=3 non-skimming engine on E1 = (H, *u_buyers, *lows)
# ---------------------------------------------------------------------------


def build_t3_engine_nodes(
    E1: tuple[int, ...],
    H: int,
    u_buyers: tuple[int, ...],
    u_price: int,
    lows: tuple[int, ...],
    dp_hi: dict,
    prefix: str = "",
) -> dict[tuple[str, tuple[int, ...], int], dict]:
    """Complete custom mode specs for the T=3 non-skimming engine on E1 = (H, *u_buyers, *lows)."""
    d = lows[-1]
    E2 = (H,) + lows
    custom: dict[tuple[str, tuple[int, ...], int], dict] = {
        (f"{prefix}T1_high", E2, 1): {"mu": H},
        (f"{prefix}T1_low", E2, 1): {"mu": d},
        (f"{prefix}NS2_E2", E2, 2): {
            "mu": u_price,
            "pieces": [
                ("point", 0, 0, E2, lambda _r: "SM_high"),
                ("open", 0, d, E2, lambda _r: "SM_high"),
                ("point", d, d, E2, lambda _r: "SM_high"),
                ("open", d, u_price, (), lambda r: f"{prefix}T1_low" if r == E2 else "SM_high"),
                (
                    "point",
                    u_price,
                    u_price,
                    (H,),
                    lambda r: f"{prefix}T1_high" if r == E2 else "SM_high",
                ),
                ("open", u_price, None, (), lambda r: f"{prefix}T1_low" if r == E2 else "SM_high"),
            ],
        },
    }

    dev_map: dict[tuple[int, ...], str] = {}
    for idx, u in enumerate(u_buyers):
        E_dev = tuple(sorted(E2 + (u,), reverse=True))
        mode_name = f"{prefix}NS2_dev_{idx}"
        dev_map[E_dev] = mode_name
        custom[(mode_name, E_dev, 2)] = {
            "mu": u,
            "pieces": make_sm_pieces_with_override(
                E_dev,
                2,
                dp_hi,
                "SM_high",
                override_price=u,
                override_B=(u,),
                override_next_mode_fn=lambda r: f"{prefix}T1_low" if r == E2 else "SM_high",
            ),
        }

    def e1_next(r: tuple[int, ...]) -> str:
        if r == E2:
            return f"{prefix}NS2_E2"
        if r in dev_map:
            return dev_map[r]
        return "SM_high"

    custom[(f"{prefix}NS3_E1", E1, 3)] = {
        "mu": u_price,
        "pieces": make_sm_pieces_with_override(
            E1,
            3,
            dp_hi,
            "SM_high",
            override_price=u_price,
            override_B=u_buyers,
            override_next_mode_fn=e1_next,
        ),
    }
    return custom


def verify_t3_instance(label: str, H: int, u: int, lows: tuple[int, ...]) -> None:
    V = (H, u) + lows
    T = 3
    piM, smps = smp_all(V)
    assert piM == 2 * u and smps == [u]
    p1 = smps[0]
    sp = sum_pi(V, tie_high=True)
    dp_hi = build_strong_markov(V, T, tie_high=True)
    assert dp_hi[(V, 3)][0] == sp
    custom = build_t3_engine_nodes(
        E1=V, H=H, u_buyers=(u,), u_price=u, lows=lows, dp_hi=dp_hi
    )
    pv = ProfileVerifier(V, T, custom)
    rev, payoffs = pv.evaluate_node("NS3_E1", V, 3)
    expected_rev = 2 * u + len(lows) * lows[-1]
    assert rev == expected_rev and rev > piM + p1 and rev > sp
    assert payoffs[u] == 0 and payoffs[H] == H - u
    print(
        f"[PASS] {label} T=3 N={len(V)} V={V}: rev={rev} > Pi^M+p_1={piM+p1} > sum_pi={sp} "
        f"({pv.sm_high_nodes} SM + {len(pv.cache)} custom nodes)"
    )


def verify_t4_instance(
    label: str, W: int, H: int, u_buyers: tuple[int, ...], lows: tuple[int, ...]
) -> None:
    u_price = u_buyers[-1]
    E1 = (H,) + u_buyers + lows
    V = (W,) + E1
    T = 4
    piM, smps = smp_all(V)
    assert piM == W and smps == [W]
    sp = sum_pi(V, tie_high=True)
    dp_hi = build_strong_markov(V, T, tie_high=True)
    assert dp_hi[(V, 4)][0] == sp
    assert sm_buyer_payoff(V, 3, W, dp_hi) == 0

    custom = build_t3_engine_nodes(
        E1=E1, H=H, u_buyers=u_buyers, u_price=u_price, lows=lows, dp_hi=dp_hi
    )
    custom[("ROOT", V, 4)] = {
        "mu": W,
        "pieces": make_sm_pieces_with_override(
            V,
            4,
            dp_hi,
            "SM_high",
            override_price=W,
            override_B=(W,),
            override_next_mode_fn=lambda r: "NS3_E1" if r == E1 else "SM_high",
        ),
    }

    pv = ProfileVerifier(V, T, custom)
    rev, payoffs = pv.evaluate_node("ROOT", V, 4)
    expected_rev = W + (len(u_buyers) + 1) * u_price + len(lows) * lows[-1]
    assert rev == expected_rev and rev > 2 * piM and rev > sp
    assert payoffs[W] == 0 and payoffs[H] == H - u_price and payoffs[u_price] == 0
    print(
        f"[PASS] {label} T=4 N={len(V)} V={V}: rev={rev} > 2*Pi^M={2*piM} > sum_pi={sp} "
        f"(ratio={Fraction(rev, piM)}; {pv.sm_high_nodes} SM + {len(pv.cache)} custom nodes)"
    )


# ---------------------------------------------------------------------------
# Concrete Counterexample 4: T=4, N=6, 100% SMP-TIE-FREE!
# ---------------------------------------------------------------------------


def verify_ce4_smp_tie_free() -> None:
    V = (87, 55, 37, 36, 25, 12)
    R = (87, 55, 37, 25, 12)
    R_sub = (55, 37, 25, 12)
    T = 4

    # 1. Verify ALL 63 nonempty subsets have a strictly unique SMP:
    assert is_smp_tie_free(V)

    # 2. Verify strong-Markov skimming SPNE under BOTH DP tie-breaks earns 148:
    dp_hi = build_strong_markov(V, T, tie_high=True)
    dp_lo = build_strong_markov(V, T, tie_high=False)
    assert dp_hi[(V, 4)][0] == 148 and dp_lo[(V, 4)][0] == 148
    assert dp_hi[(V, 3)][0] == 148 and dp_lo[(V, 3)][0] == 148
    assert dp_hi[(V, 2)][0] == 147 and dp_lo[(V, 2)][0] == 147

    # 3. Verify every ingredient of the proof that ALL skimming T=4 SPNEs on V earn <= 148:
    #    Check ALL 32 subsets B subseteq V1 = (55, 37, 36, 25, 12) (skimming OR non-skimming!)
    #    using `>= 112` (so no subset can achieve 112 at a strictly lower price in [lo, hi)!).
    V1 = V[1:]
    assert dp_hi[(V1, 2)] == (112, 25, 4, (36, 25, 25, 25, 12))
    assert dp_lo[(V1, 2)] == (112, 25, 4, (36, 25, 25, 25, 12))
    assert smp_high(V1)[0] == 108 < 112
    v1_t2_spnes: list[tuple[tuple[int, ...], int, int]] = []
    for mask in range(1, 1 << len(V1)):
        B_sub = tuple(V1[i] for i in range(len(V1)) if (mask >> i) & 1)
        E_sub = tuple(V1[i] for i in range(len(V1)) if not ((mask >> i) & 1))
        if E_sub:
            rE, p2 = smp_high(E_sub)
            lo = p2
        else:
            rE, p2, lo = 0, 0, 0
        hi = min(B_sub)
        for u in B_sub:
            Eu = tuple(sorted(E_sub + (u,), reverse=True))
            pu = smp_high(Eu)[1]
            if pu < hi:
                hi = pu
        if lo <= hi and len(B_sub) * hi + rE >= 112:
            v1_t2_spnes.append((B_sub, hi, p2))
    assert v1_t2_spnes == [((55, 37, 36, 25), 25, 12)], f"Unexpected V1 T=2 SPNEs: {v1_t2_spnes}"
    assert smp_high(V[2:])[0] == 75
    assert sum_pi(V[2:], tie_high=True) == 87
    assert 2 * 36 + 75 == 147 < 148

    # 4. Verify the two distinct optimal T=2 SPNEs on R = (87, 55, 37, 25, 12):
    assert dp_hi[(R, 2)][:3] == (112, 37, 1)
    assert dp_lo[(R, 2)][:3] == (112, 25, 4)
    assert dp_hi[(R_sub, 2)][:3] == (87, 25, 3)

    # 5. Verify DP-tie perturbation sensitivity on scaled R' = (870, 550, 370 +- 1, 250, 120):
    R_plus = (870, 550, 371, 250, 120)
    R_minus = (870, 550, 369, 250, 120)
    assert build_strong_markov(R_plus, 2, tie_high=True)[(R_plus, 2)][:3] == (1121, 371, 1)
    assert build_strong_markov(R_plus, 2, tie_high=False)[(R_plus, 2)][:3] == (1121, 371, 1)
    assert build_strong_markov(R_minus, 2, tie_high=True)[(R_minus, 2)][:3] == (1120, 250, 4)
    assert build_strong_markov(R_minus, 2, tie_high=False)[(R_minus, 2)][:3] == (1120, 250, 4)

    # 6. Complete custom strategy profile on V = (87, 55, 37, 36, 25, 12) at T=4:
    custom: dict[tuple[str, tuple[int, ...], int], dict] = {
        ("NS3_R", R, 3): {
            "mu": 36,
            "pieces": [
                ("point", 0, 0, R, lambda _r: "SM_high"),
                ("open", 0, 12, R, lambda _r: "SM_high"),
                ("point", 12, 12, R, lambda _r: "SM_high"),
                ("open", 12, 25, (87, 55, 37, 25), lambda _r: "SM_high"),
                ("point", 25, 25, (87, 55, 37, 25), lambda _r: "SM_high"),
                ("open", 25, 36, (), lambda _r: "SM_low"),
                ("point", 36, 36, (87,), lambda _r: "SM_high"),
                ("open", 36, None, (), lambda _r: "SM_low"),
            ],
        },
        ("NS2_V", V, 2): {
            "mu": 36,
            "pieces": make_sm_pieces_with_override(
                V,
                2,
                dp_hi,
                "SM_high",
                override_price=36,
                override_B=(87, 36),
                override_next_mode_fn=lambda _r: "SM_high",
            ),
        },
        ("NS3_V", V, 3): {
            "mu": 36,
            "pieces": make_sm_pieces_with_override(
                V,
                3,
                dp_hi,
                "SM_high",
                override_price=36,
                override_B=(36,),
                override_next_mode_fn=lambda r: (
                    "SM_low" if r == R else ("NS2_V" if r == V else "SM_high")
                ),
            ),
        },
        ("ROOT", V, 4): {
            "mu": 36,
            "pieces": make_sm_pieces_with_override(
                V,
                4,
                dp_hi,
                "SM_high",
                override_price=36,
                override_B=(36,),
                override_next_mode_fn=lambda r: (
                    "NS3_R" if r == R else ("NS3_V" if r == V else "SM_high")
                ),
            ),
        },
    }

    pv = ProfileVerifier(V, T, custom)
    rev, payoffs = pv.evaluate_node("ROOT", V, 4)
    assert rev == 159 and rev > 148
    assert payoffs == {87: 51, 55: 30, 37: 12, 36: 0, 25: 0, 12: 0}
    print(
        f"[PASS] CE4  T=4 N=6 V={V} (100% SMP-tie-free, all 63 subsets unique SMP): "
        f"rev={rev} > max_skimming_SPNE=148 ({pv.sm_high_nodes} SM + {len(pv.cache)} custom nodes)"
    )


# ---------------------------------------------------------------------------
# Infinite strictly-distinct-valuation families (F3, F4a, F4b)
# ---------------------------------------------------------------------------


def verify_infinite_families() -> None:
    ks = [3, 4, 5, 10, 25, 50, 100, 500]

    print("\n--- Family F3 (T=3, N=k+2, strictly distinct integers): Pi^D / (Pi^M + p_1) -> 4/3 ---")
    for k in ks:
        d = k * k
        H = (k + 1) * d
        u = ((k + 2) * d) // 2 + 1
        lows = tuple(d + k - 1 - j for j in range(k))
        V = (H, u) + lows
        E2 = (H,) + lows
        assert len(set(V)) == k + 2 and list(V) == sorted(V, reverse=True)

        piM_V, smps_V = smp_all(V)
        assert piM_V == 2 * u and smps_V == [u]
        piM_E2, smps_E2 = smp_all(E2)
        assert piM_E2 == H and sorted(smps_E2) == [d, H]
        piM_lows, smps_lows = smp_all(lows)
        assert piM_lows == k * d and smps_lows == [d]
        piM_ul, smps_ul = smp_all((u,) + lows)
        assert piM_ul == H and smps_ul == [d]

        sp_V = sum_pi(V, tie_high=True)
        assert sp_V == u + H
        assert d < u < H and u + k * d > H
        assert 2 * u < u + H and (k + 2) * d < u + H
        rev_NS = 2 * u + k * d
        assert rev_NS > sp_V and rev_NS > piM_V + u
        ratio_add = Fraction(rev_NS, piM_V + u)
        ratio_m = Fraction(rev_NS, piM_V)
        if k in (3, 10, 100, 500):
            print(
                f"  k={k:3d} (N={k+2:3d}): rev_NS={rev_NS} > Pi^M+p_1={piM_V+u} > sum_pi={sp_V} | "
                f"rev/(Pi^M+p_1)={ratio_add} (~{int(ratio_add * 10000)}/10000), "
                f"rev/Pi^M={int(ratio_m * 10000)}/10000"
            )
        if k == 500:
            assert ratio_add > Fraction(133, 100)

    print("\n--- Family F4a (T=4, N=k+3, strictly distinct integers): Pi^D / Pi^M -> 13/6 > 2 ---")
    for k in ks:
        d = k * k
        H = (k + 1) * d
        u = (2 * H) // 3
        W = 2 * H + 1
        lows = tuple(d + k - 1 - j for j in range(k))
        E1 = (H, u) + lows
        E2 = (H,) + lows
        V = (W,) + E1
        assert len(set(V)) == k + 3 and list(V) == sorted(V, reverse=True)

        piM_V, smps_V = smp_all(V)
        assert piM_V == W and smps_V == [W]
        piM_E1, smps_E1 = smp_all(E1)
        assert piM_E1 == 2 * u and smps_E1 == [u]
        piM_E2, smps_E2 = smp_all(E2)
        assert piM_E2 == H and sorted(smps_E2) == [d, H]
        piM_lows, smps_lows = smp_all(lows)
        assert piM_lows == k * d and smps_lows == [d]
        piM_ul, smps_ul = smp_all((u,) + lows)
        assert piM_ul == H and smps_ul == [d]

        sp_E1 = sum_pi(E1, tie_high=True)
        assert sp_E1 == u + H
        sp_V = sum_pi(V, tie_high=True)
        assert sp_V == W + u + H
        assert W + 2 * u > 2 * u + H and W + 2 * u > (k + 3) * d
        assert W + u + H > 2 * u + H and W + u + H > (k + 3) * d

        rev_E1 = 2 * u + k * d
        assert rev_E1 > sp_E1 and u + k * d > H
        rev_NS = W + rev_E1
        assert rev_NS > 2 * piM_V and rev_NS > sp_V
        ratio_m = Fraction(rev_NS, piM_V)
        if k in (3, 10, 100, 500):
            print(
                f"  k={k:3d} (N={k+3:3d}): rev_NS={rev_NS} > 2*Pi^M={2*piM_V} > sum_pi={sp_V} | "
                f"rev/Pi^M={int(ratio_m * 10000)}/10000 (limit 13/6=21666/10000)"
            )
        if k == 500:
            assert ratio_m > Fraction(216, 100)

    print("\n--- Family F4b (T=4, N=k+4, strictly distinct integers): Pi^D / Pi^M -> 9/4 = 2.25 > 2 ---")
    for k in ks:
        d = k * k
        H = (k + 1) * d
        u2 = ((k + 2) * d) // 2 + 1
        u1 = u2 + 1
        W = max(2 * H, 4 * u2) + 1
        lows = tuple(d + k - 1 - j for j in range(k))
        E1 = (H, u1, u2) + lows
        E2 = (H,) + lows
        V = (W,) + E1
        assert len(set(V)) == k + 4 and list(V) == sorted(V, reverse=True)

        piM_V, smps_V = smp_all(V)
        assert piM_V == W and smps_V == [W]
        piM_E1, smps_E1 = smp_all(E1)
        assert piM_E1 == 3 * u2 and smps_E1 == [u2]
        assert 3 * u2 > max(H, 2 * u1, (k + 3) * d)
        piM_E2, smps_E2 = smp_all(E2)
        assert piM_E2 == H and sorted(smps_E2) == [d, H]
        piM_lows, smps_lows = smp_all(lows)
        assert piM_lows == k * d and smps_lows == [d]
        for u in (u1, u2):
            E_dev = (H, u) + lows
            piM_dev, smps_dev = smp_all(E_dev)
            assert piM_dev == 2 * u and smps_dev == [u]
            piM_ul, smps_ul = smp_all((u,) + lows)
            assert piM_ul == H and smps_ul == [d]
            assert 2 * u < u + H and (k + 2) * d < u + H

        sp_E1 = sum_pi(E1, tie_high=True)
        assert sp_E1 == 2 * u2 + H
        sp_V = sum_pi(V, tie_high=True)
        assert sp_V == W + 2 * u2 + H
        assert W + 3 * u2 > 4 * u2 and W + 3 * u2 > 3 * u2 + H and W + 3 * u2 > (k + 4) * d
        assert W + 2 * u2 + H > 3 * u2 + H and W + 2 * u2 + H > (k + 4) * d

        rev_E1 = 3 * u2 + k * d
        assert rev_E1 > sp_E1 and u2 + k * d > H
        rev_NS = W + rev_E1
        assert rev_NS > 2 * piM_V and rev_NS > sp_V
        ratio_m = Fraction(rev_NS, piM_V)
        if k in (3, 10, 100, 500):
            print(
                f"  k={k:3d} (N={k+4:3d}): rev_NS={rev_NS} > 2*Pi^M={2*piM_V} > sum_pi={sp_V} | "
                f"rev/Pi^M={int(ratio_m * 10000)}/10000 (limit 9/4=22500/10000)"
            )
        if k == 500:
            assert ratio_m > Fraction(224, 100)


def main() -> None:
    ast_self_check(Path(__file__).resolve())
    print("[PASS] AST self-check: zero floats, zero ast.Div nodes.\n")

    # 12 full-tree continuous-price SPNE verifications:
    verify_ce1a()
    verify_ce1b()
    verify_t3_instance("CE2  ", H=400, u=260, lows=(102, 101, 100))
    verify_t3_instance("F3(3)", H=36, u=23, lows=(11, 10, 9))
    verify_t3_instance("F3(4)", H=80, u=49, lows=(19, 18, 17, 16))
    verify_t4_instance("CE3A  ", W=580, H=280, u_buyers=(190,), lows=(72, 71, 70))
    verify_t4_instance("F4a(3)", W=73, H=36, u_buyers=(24,), lows=(11, 10, 9))
    verify_t4_instance("F4a(4)", W=161, H=80, u_buyers=(53,), lows=(19, 18, 17, 16))
    verify_t4_instance("CE3B  ", W=105, H=40, u_buyers=(27, 26), lows=(12, 11, 10))
    verify_t4_instance("F4b(3)", W=93, H=36, u_buyers=(24, 23), lows=(11, 10, 9))
    verify_t4_instance("F4b(4)", W=197, H=80, u_buyers=(50, 49), lows=(19, 18, 17, 16))
    verify_ce4_smp_tie_free()

    # Exact infinite-family checks:
    verify_infinite_families()
    print("\nALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
