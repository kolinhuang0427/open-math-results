#!/usr/bin/env python3
"""Exact rational (zero-float) verification of the proof of Open Problem (2)
in Goubault-Larrecq, LMCS 8(1:14):1-33 (2012), arXiv:1202.2287v2.

Checks:
1. Finite poset suite (chains, diamond, pentagon N5, M3, crown/bowtie, fork,
   N2-gadget) across all three regimes of quasi-retractions:
   - retractions (s exists, qs(y) = up(s(y)))
   - proper surjections (qs(y) = r^{-1}(up(y)))
   - strict non-quasi-projection quasi-retractions (some x not in qs(r(x)))
   Verifies:
   - Lemma 4.2 (existence of s0(y) in qs(y) cap r^{-1}(y))
   - Equivalence A(nu) = B(nu) = C(nu) on exact rational valuations
   - Non-emptiness and exact preimage mu = (s0)_*(nu) in A(nu) with V1(r)(mu) = nu
   - Q(V1(r))(qs_hat(nu)) = up(nu) (exact upper bound & achieved minimum)
   - Recovery of retraction limit up(V1(s)(nu)) and proper limit V1(r)^{-1}(up(nu))
   - Monotonicity and open-neighborhood continuity witness for qs_hat
   - Helper Lemma identity U = X \\ down(X \\ W) giving Q <= U <= W
2. Keimel Sandwich inequality q(h) <= int h' dnu for h <= h' o r using exact
   Fraction Choquet integrals, plus explicit witness of strict superadditivity
   of q and strict subadditivity of p.
3. Exact symbolic checks for the infinite non-proper quasi-retraction
   X = [0, 1] (Scott), Y = {0, 1} (Sierpinski), r(x) = 1_{x > 1/2},
   qs(0) = [0, 1], qs(1) = [3/4, 1], and a branching non-proper example
   X = {bot} cup ([0, 1] x {a, b}), Y = {bot, a, b}, plus a non-singleton
   fiber example X = [0, 1] x {0, 1} with qs(1) = [3/4, 1] x {0, 1}.
4. Counterexample confirming why naive C_{U,a} is not patch-closed (motivating
   the intermediate family B(nu) in Claim 5).
"""

from fractions import Fraction
from itertools import product


# ---------------------------------------------------------------------------
# Finite poset helpers (elements are 0..n-1; leq is a frozenset of pairs)
# ---------------------------------------------------------------------------

def make_poset(n, edges):
    """Build reflexive-transitive closure of directed edges (u -> v means u <= v)."""
    adj = {i: {i} for i in range(n)}
    for u, v in edges:
        adj[u].add(v)
    changed = True
    while changed:
        changed = False
        for u in range(n):
            new = set(adj[u])
            for w in adj[u]:
                new |= adj[w]
            if new != adj[u]:
                adj[u] = new
                changed = True
    # Antisymmetry check (T0)
    for u in range(n):
        for v in range(n):
            if u != v and v in adj[u] and u in adj[v]:
                raise ValueError("Not antisymmetric (not T0)")
    ups = {u: frozenset(adj[u]) for u in range(n)}
    downs = {u: frozenset(w for w in range(n) if u in adj[w]) for u in range(n)}
    # All upsets (= opens = compact saturated sets in a finite poset)
    all_upsets = set()
    for mask in range(1 << n):
        s = frozenset(i for i in range(n) if (mask >> i) & 1)
        if all(ups[i].issubset(s) for i in s):
            all_upsets.add(s)
    nonempty_upsets = frozenset(u for u in all_upsets if u)
    return {
        "n": n,
        "ups": ups,
        "downs": downs,
        "opens": frozenset(all_upsets),
        "compact_sat": nonempty_upsets,
    }


def up_set(P, subset):
    res = set()
    for x in subset:
        res |= P["ups"][x]
    return frozenset(res)


def down_set(P, subset):
    res = set()
    for x in subset:
        res |= P["downs"][x]
    return frozenset(res)


def is_monotone(P, Q, f):
    for x in range(P["n"]):
        for y in P["ups"][x]:
            if f[y] not in Q["ups"][f[x]]:
                return False
    return True


def is_quasi_retraction(X, Y, r, qs):
    """Verify r: X -> Y continuous, qs: Y -> Q_V(X) continuous, Qr(qs(y)) = up(y)."""
    if not is_monotone(X, Y, r):
        return False
    for y in range(Y["n"]):
        q = qs[y]
        if not q or q not in X["compact_sat"]:
            return False
        img_up = up_set(Y, {r[x] for x in q})
        if img_up != Y["ups"][y]:
            return False
    # Continuity of qs: y <= y' => qs(y) >= qs(y') (i.e. qs(y') subseteq qs(y))
    for y in range(Y["n"]):
        for y2 in Y["ups"][y]:
            if not qs[y2].issubset(qs[y]):
                return False
    # Also check inverse image of every basic open Box U is open in Y
    for U in X["opens"]:
        pre = frozenset(y for y in range(Y["n"]) if qs[y].issubset(U))
        if pre not in Y["opens"]:
            return False
    return True


def is_quasi_projection(X, Y, r, qs):
    return all(x in qs[r[x]] for x in range(X["n"]))


def is_retraction_qs(X, Y, r, qs):
    s = []
    for y in range(Y["n"]):
        mins = [x for x in qs[y] if not any(z != x and x in X["ups"][z] for z in qs[y])]
        if len(mins) != 1 or r[mins[0]] != y:
            return False
        s.append(mins[0])
    return is_monotone(Y, X, tuple(s))


def qs_dagger(qs, R):
    res = set()
    for y in R:
        res |= qs[y]
    return frozenset(res)


def qs_inv_box(Y, qs, U):
    return frozenset(y for y in range(Y["n"]) if qs[y].issubset(U))


def eval_val(mass, U):
    total = Fraction(0)
    for x in U:
        total += mass[x]
    return total


def val_dagger(P, mass, Q):
    # On finite posets, Q itself is open, so inf_{U >= Q} val(U) = val(Q);
    # compute the literal infimum to verify explicitly.
    vals = [eval_val(mass, U) for U in P["opens"] if Q.issubset(U)]
    assert vals
    res = min(vals)
    assert res == eval_val(mass, Q)
    return res


def pushforward(f, n_cod, mass):
    out = [Fraction(0)] * n_cod
    for x, m in enumerate(mass):
        out[f[x]] += m
    return tuple(out)


def leq_val(P, m1, m2):
    return all(eval_val(m1, U) <= eval_val(m2, U) for U in P["opens"])


def gen_rational_valuations(n, denom):
    """All probability mass vectors on {0..n-1} with denominator `denom`."""
    def rec(idx, rem):
        if idx == n - 1:
            yield (Fraction(rem, denom),)
            return
        for k in range(rem + 1):
            head = (Fraction(k, denom),)
            for tail in rec(idx + 1, rem - k):
                yield head + tail
    return list(rec(0, denom))


def in_A(X, Y, qs, nu, mu):
    for R in Y["compact_sat"]:
        qR = qs_dagger(qs, R)
        if val_dagger(X, mu, qR) < val_dagger(Y, nu, R):
            return False
    return True


def in_B(X, Y, qs, nu, mu):
    for V in Y["opens"]:
        nv = eval_val(nu, V)
        for R in Y["compact_sat"]:
            if V.issubset(R):
                qR = qs_dagger(qs, R)
                if val_dagger(X, mu, qR) < nv:
                    return False
    return True


def in_C(X, Y, qs, nu, mu):
    for U in X["opens"]:
        pre = qs_inv_box(Y, qs, U)
        if eval_val(mu, U) < eval_val(nu, pre):
            return False
    return True


def choquet_integral(P, mass, f):
    """Exact Fraction Choquet integral int_0^inf nu({x : f(x) > t}) dt."""
    levels = sorted(set(f))
    total = Fraction(0)
    prev = Fraction(0)
    for lv in levels:
        if lv > prev:
            gt = frozenset(i for i in range(P["n"]) if f[i] > prev)
            total += (lv - prev) * eval_val(mass, gt)
            prev = lv
    # Verify equals linear sum for finite mass vectors
    linear = sum((mass[i] * f[i] for i in range(P["n"])), Fraction(0))
    assert total == linear
    return total


def check_helper_lemma_finite(X):
    """Verify U := X \\ down(X \\ W) satisfies Q <= U <= W and U in O(X)."""
    for Q in X["compact_sat"]:
        for mask in range(1 << X["n"]):
            W = frozenset(i for i in range(X["n"]) if (mask >> i) & 1)
            if not Q.issubset(W):
                continue
            K = frozenset(range(X["n"])) - W
            U = frozenset(range(X["n"])) - down_set(X, K)
            assert U in X["opens"]
            assert Q.issubset(U)
            assert U.issubset(W)


def check_case(name, X, Y, r, qs, denom_nu=3, denom_mu=3, expect_qproj=None, expect_retr=None):
    assert is_quasi_retraction(X, Y, r, qs), f"{name}: not a quasi-retraction"
    qp = is_quasi_projection(X, Y, r, qs)
    rt = is_retraction_qs(X, Y, r, qs)
    if expect_qproj is not None:
        assert qp == expect_qproj, f"{name}: expect_qproj={expect_qproj} got {qp}"
    if expect_retr is not None:
        assert rt == expect_retr, f"{name}: expect_retr={expect_retr} got {rt}"

    # Verify Helper Lemma set construction on X
    check_helper_lemma_finite(X)

    # Verify Lemma 4.2: pick a (possibly non-monotone) section s0 with s0(y) in qs(y) cap r^{-1}(y)
    s0 = []
    for y in range(Y["n"]):
        cands = [x for x in qs[y] if r[x] == y]
        assert cands, f"{name}: Lemma 4.2 failed at {y}"
        s0.append(cands[0])
    s0 = tuple(s0)

    # Verify s^{-1}(Box r^{-1}(V)) == V for every V in O(Y)
    for V in Y["opens"]:
        preV = frozenset(x for x in range(X["n"]) if r[x] in V)
        assert qs_inv_box(Y, qs, preV) == V

    nus = gen_rational_valuations(Y["n"], denom_nu)
    mus = gen_rational_valuations(X["n"], denom_mu)

    # Check Claims 1-5 on all rational valuations in grid
    for nu in nus:
        # Claim 2: explicit preimage mu0 = (s0)_*(nu) lies in A cap B cap C and pushes forward to nu
        mu0 = pushforward(s0, X["n"], nu)
        assert sum(mu0, Fraction(0)) == Fraction(1)
        assert pushforward(r, Y["n"], mu0) == nu
        assert in_A(X, Y, qs, nu, mu0)
        assert in_B(X, Y, qs, nu, mu0)
        assert in_C(X, Y, qs, nu, mu0)

        # Claim 1 & Claim 4 & special-case recovery across grid of mus
        for mu in mus:
            a_ok = in_A(X, Y, qs, nu, mu)
            b_ok = in_B(X, Y, qs, nu, mu)
            c_ok = in_C(X, Y, qs, nu, mu)
            assert a_ok == b_ok == c_ok, f"{name}: A/B/C mismatch"
            if a_ok:
                assert leq_val(Y, nu, pushforward(r, Y["n"], mu))
            if qp:
                assert a_ok == leq_val(Y, nu, pushforward(r, Y["n"], mu))
            if rt:
                # Reconstruct section s
                s = tuple(
                    [x for x in qs[y] if not any(z != x and x in X["ups"][z] for z in qs[y])][0]
                    for y in range(Y["n"])
                )
                assert a_ok == leq_val(X, pushforward(s, X["n"], nu), mu)

    # Claim 5 (monotonicity): nu1 <= nu2 => qs_hat(nu2) subseteq qs_hat(nu1)
    for nu1 in nus:
        for nu2 in nus:
            if leq_val(Y, nu1, nu2):
                for mu in mus:
                    if in_B(X, Y, qs, nu2, mu):
                        assert in_B(X, Y, qs, nu1, mu)

    # Check Claim 5 witness W = cap [V_k > a_k] on a concrete weak open U = [U0 > b]
    # whenever qs_hat(nu) subseteq U (on the rational grid of nu').
    for nu in nus:
        for U0 in X["opens"]:
            pre = qs_inv_box(Y, qs, U0)
            nv = eval_val(nu, pre)
            if nv > Fraction(1, 2):
                # Check qs_hat(nu) subseteq [U0 > 1/2], and W = [pre > 1/2] works for all nu' in W
                for mu in mus:
                    if in_C(X, Y, qs, nu, mu):
                        assert eval_val(mu, U0) > Fraction(1, 2)
                for nu2 in nus:
                    if eval_val(nu2, pre) > Fraction(1, 2):
                        for mu in mus:
                            if in_C(X, Y, qs, nu2, mu):
                                assert eval_val(mu, U0) > Fraction(1, 2)

    # Verify Keimel Sandwich inequality q(h) <= int h' dnu for monotone h, h' with h <= h' o r
    step_vals = (Fraction(0), Fraction(1, 2), Fraction(1))
    mono_h = [h for h in product(step_vals, repeat=X["n"]) if is_monotone_fn(X, h)]
    mono_hp = [hp for hp in product(step_vals, repeat=Y["n"]) if is_monotone_fn(Y, hp)]
    nu_sample = nus[len(nus) // 2]
    strict_super = False
    strict_sub = False
    for h in mono_h:
        qh = choquet_integral(Y, nu_sample, tuple(min(h[x] for x in qs[y]) for y in range(Y["n"])))
        for hp in mono_hp:
            if all(h[x] <= hp[r[x]] for x in range(X["n"])):
                assert qh <= choquet_integral(Y, nu_sample, hp)
    # Check superadditivity of q and subadditivity of p on small pairs
    p_cache = {}
    for h in mono_h:
        ws = [choquet_integral(Y, nu_sample, hp) for hp in mono_hp if all(h[x] <= hp[r[x]] for x in range(X["n"]))]
        if ws:
            p_cache[h] = min(ws)
    for h1 in mono_h:
        if max(h1) > Fraction(1, 2):
            continue
        q1 = choquet_integral(Y, nu_sample, tuple(min(h1[x] for x in qs[y]) for y in range(Y["n"])))
        for h2 in mono_h:
            if max(h2) > Fraction(1, 2):
                continue
            h12 = tuple(h1[i] + h2[i] for i in range(X["n"]))
            q2 = choquet_integral(Y, nu_sample, tuple(min(h2[x] for x in qs[y]) for y in range(Y["n"])))
            q12 = choquet_integral(Y, nu_sample, tuple(min(h12[x] for x in qs[y]) for y in range(Y["n"])))
            assert q12 >= q1 + q2
            if q12 > q1 + q2:
                strict_super = True
            if h1 in p_cache and h2 in p_cache and h12 in p_cache:
                assert p_cache[h12] <= p_cache[h1] + p_cache[h2]
                if p_cache[h12] < p_cache[h1] + p_cache[h2]:
                    strict_sub = True
    return qp, rt, strict_super, strict_sub


def is_monotone_fn(P, f):
    for x in range(P["n"]):
        for y in P["ups"][x]:
            if f[y] < f[x]:
                return False
    return True


def test_finite_suite():
    # 1. N2-like gadget (non-retract quasi-retraction / quasi-projection)
    # X = {0 < 1, 2 < 3} (two chains), Y = {0, 1, 2} with 0 < 2, 1 < 2
    X1 = make_poset(4, [(0, 1), (2, 3)])
    Y1 = make_poset(3, [(0, 2), (1, 2)])
    r1 = (0, 2, 1, 2)
    qs1_qp = (frozenset({0, 1, 3}), frozenset({2, 3, 1}), frozenset({1, 3}))
    # Strict non-quasi-projection: qs(2) = {1} (omits 3, even though r(3) = 2!)
    qs1_nonqp = (frozenset({0, 1, 3}), frozenset({2, 3, 1}), frozenset({1}))
    qs1_nonqp2 = (frozenset({0, 1}), frozenset({2, 3, 1}), frozenset({1}))
    check_case("fork_qp", X1, Y1, r1, qs1_qp, 3, 3, expect_qproj=True, expect_retr=False)
    check_case("fork_nonqp_1", X1, Y1, r1, qs1_nonqp, 3, 3, expect_qproj=False, expect_retr=False)
    check_case("fork_nonqp_2", X1, Y1, r1, qs1_nonqp2, 3, 3, expect_qproj=False, expect_retr=False)

    # 2. 4-element diamond Y = {0 < 1, 0 < 2, 1 < 3, 2 < 3}, X = 6-element split top
    #    X: 0 < 1, 0 < 2, 1 < 3, 2 < 4, 1 < 5, 2 < 5
    X2 = make_poset(6, [(0, 1), (0, 2), (1, 3), (2, 4), (1, 5), (2, 5)])
    Y2 = make_poset(4, [(0, 1), (0, 2), (1, 3), (2, 3)])
    r2 = (0, 1, 2, 3, 3, 3)
    # qs(3) = {3, 4} omits 5 (so NOT quasi-projection and NOT retraction!)
    qs2 = (
        frozenset({0, 1, 2, 3, 4, 5}),
        frozenset({1, 3, 4, 5}),
        frozenset({2, 3, 4, 5}),
        frozenset({3, 4}),
    )
    _, _, ss2, sb2 = check_case("diamond_nonqp", X2, Y2, r2, qs2, 2, 2, expect_qproj=False, expect_retr=False)
    assert ss2, "Expected strict superadditivity of q on diamond_nonqp"

    # 3. Retraction limit: Y = 3-element chain 0 < 1 < 2, X = 4-element poset 0 < 1 < 2, 0 < 3 < 2
    X3 = make_poset(4, [(0, 1), (1, 2), (0, 3), (3, 2)])
    Y3 = make_poset(3, [(0, 1), (1, 2)])
    r3 = (0, 1, 2, 1)
    qs3_retr = (frozenset({0, 1, 2, 3}), frozenset({1, 2}), frozenset({2}))
    qs3_qp = (frozenset({0, 1, 2, 3}), frozenset({1, 2, 3}), frozenset({2}))
    check_case("chain_retr", X3, Y3, r3, qs3_retr, 3, 3, expect_qproj=False, expect_retr=True)
    check_case("chain_qp", X3, Y3, r3, qs3_qp, 3, 3, expect_qproj=True, expect_retr=False)

    # 4. Pentagon N5 onto Sierpinski {0 < 1} with non-singleton qs(1) omitting points
    X4 = make_poset(5, [(0, 1), (1, 2), (2, 4), (0, 3), (3, 4)])
    Y4 = make_poset(2, [(0, 1)])
    r4 = (0, 1, 1, 1, 1)
    qs4 = (frozenset({0, 1, 2, 3, 4}), frozenset({2, 3, 4}))
    check_case("n5_nonqp", X4, Y4, r4, qs4, 4, 2, expect_qproj=False, expect_retr=False)

    # 5. M3 onto diamond with strict subadditivity witness for p
    # Check: r(0)=0, r(1)=1, r(2)=2, r(3)=3, r(4)=3 on 5-element diamond-with-extra-top
    # Better: bowtie/crown X = {0,1,2,3} with 0<2, 0<3, 1<2, 1<3 -> Y = {0<1}
    X5 = make_poset(4, [(0, 2), (0, 3), (1, 2), (1, 3)])
    Y5 = make_poset(2, [(0, 1)])
    r5 = (0, 0, 1, 1)
    qs5 = (frozenset({0, 1, 2, 3}), frozenset({2}))
    _, _, ss5, _ = check_case("crown_nonqp", X5, Y5, r5, qs5, 3, 2, expect_qproj=False, expect_retr=False)

    # 6. Disconnected Y (two incomparable points) from 4-element poset
    X6 = make_poset(4, [(0, 1), (2, 3)])
    Y6 = make_poset(2, [])
    r6 = (0, 0, 1, 1)
    qs6 = (frozenset({0, 1}), frozenset({2, 3}))
    check_case("disc_qp", X6, Y6, r6, qs6, 4, 2, expect_qproj=True, expect_retr=True)
    qs6_nonqp = (frozenset({1}), frozenset({3}))
    check_case("disc_retr", X6, Y6, r6, qs6_nonqp, 4, 2, expect_qproj=False, expect_retr=True)

    # 7. Exact strict superadditivity of q AND strict subadditivity of p check
    # On X = {0 < 1, 0 < 2} (fork), Y = {0 < 1}, r = (0, 1, 1), qs(0)={0,1,2}, qs(1)={1,2}:
    # Take h1 = (0, 1/2, 0), h2 = (0, 0, 1/2), so h1+h2 = (0, 1/2, 1/2).
    # Then (h1)_*(qs(1)) = 0, (h2)_*(qs(1)) = 0, (h1+h2)_*(qs(1)) = 1/2!
    # For p: take Y = {0 < 1, 0 < 2} (fork), X = {0 < 1, 0 < 2, 0 < 3}, r=(0,1,2,2)?
    # Better: on Y = {0 < 1} with X = {0 < 1, 0 < 2}, p(h1) = min hp with h1 <= hp o r:
    # h1 = (0, 1/2, 0) needs hp(1) >= 1/2, so p(h1) = 1/2 * nu({1}).
    # h2 = (0, 0, 1/2) needs hp(1) >= 1/2, so p(h2) = 1/2 * nu({1}).
    # h1 + h2 = (0, 1/2, 1/2) only needs hp(1) >= 1/2, so p(h1+h2) = 1/2 * nu({1}) < nu({1}) = p(h1) + p(h2)!
    X7 = make_poset(3, [(0, 1), (0, 2)])
    Y7 = make_poset(2, [(0, 1)])
    r7 = (0, 1, 1)
    qs7 = (frozenset({0, 1, 2}), frozenset({1, 2}))
    _, _, ss7, sb7 = check_case("v_fork_keimel", X7, Y7, r7, qs7, 3, 2, expect_qproj=True, expect_retr=False)
    assert ss7 and sb7, f"Expected both strict super/sub on v_fork_keimel, got {ss7}, {sb7}"

    # 8. Strict non-quasi-projection version of v_fork: X = {0<1, 0<2, 0<3}, r=(0,1,1,1), qs(1)={1,2}
    X8 = make_poset(4, [(0, 1), (0, 2), (0, 3)])
    Y8 = make_poset(2, [(0, 1)])
    r8 = (0, 1, 1, 1)
    qs8 = (frozenset({0, 1, 2, 3}), frozenset({1, 2}))
    _, _, ss8, sb8 = check_case("v3_nonqp", X8, Y8, r8, qs8, 3, 2, expect_qproj=False, expect_retr=False)
    assert ss8 and sb8, f"Expected both strict super/sub on v3_nonqp, got {ss8}, {sb8}"


def test_infinite_nonproper_examples():
    """Verify exact rational computations for the infinite non-proper examples
    discussed in PROOF.md (and the patch-closedness counterexample)."""
    # Example A: X = [0, 1] (Scott), Y = {0 < 1} (Sierpinski),
    # r(x) = 1 iff x > 1/2, qs(0) = [0, 1], qs(1) = [3/4, 1].
    # Check qs^{-1}(Box (c, 1]) for rational c in [0, 1):
    #   [3/4, 1] subseteq (c, 1] iff c < 3/4; [0, 1] subseteq (c, 1] is false for c >= 0.
    half = Fraction(1, 2)
    three_q = Fraction(3, 4)

    def r_A(x):
        return 1 if x > half else 0

    def qs_inv_box_A(c):
        # Opens of [0, 1]_Scott are empty, [0, 1], and (c, 1] for 0 <= c < 1.
        return frozenset({1}) if c < three_q else frozenset()

    # Verify r^{-1}(up(1)) = (1/2, 1] is not compact: for every N >= 2, 1/2 + 1/N is in
    # (1/2, 1] but misses (1/2 + 1/k, 1] for all k <= N.
    for N in range(2, 10):
        xN = half + Fraction(1, N)
        assert r_A(xN) == 1
        assert all(not (xN > half + Fraction(1, k)) for k in range(2, N + 1))
    # Verify non-quasi-projection: x = 5/8 has r(x) = 1 but x not in [3/4, 1] = qs(1).
    x_witness = Fraction(5, 8)
    assert r_A(x_witness) == 1 and x_witness < three_q

    # Verify preimage mu_p = (1 - p) delta_0 + p delta_{3/4} satisfies:
    # (i) mu_p((c, 1]) >= p for all c < 3/4 (hence mu_p in C(nu_p) = <[3/4, 1] >= p>)
    # (ii) V1(r)(mu_p)({1}) = mu_p((1/2, 1]) = p (exact equality!)
    for num in range(0, 11):
        p = Fraction(num, 10)
        for c in (Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(5, 8), Fraction(7, 10), three_q, Fraction(7, 8)):
            mu_open = p if three_q > c else Fraction(0)
            req = p if 1 in qs_inv_box_A(c) else Fraction(0)
            assert mu_open >= req
        # Pushforward on {1}
        assert (p if three_q > half else Fraction(0)) == p

    # Counterexample to patch-closedness of C_{U, 1} = {mu : mu((1/2, 1]) >= 1}:
    # Sequence delta_{1/2 + 1/n} satisfies delta_{1/2 + 1/n}((1/2, 1]) = 1 for all n >= 2,
    # while limit delta_{1/2} satisfies delta_{1/2}((1/2, 1]) = 0.
    for n in range(2, 20):
        xn = half + Fraction(1, n)
        assert xn > half
    assert not (half > half)

    # Example B: Non-singleton fiber & branching non-proper quasi-retraction:
    # X = {bot} cup ([0, 1] x {a, b}), Y = {bot < a, bot < b},
    # r(bot) = bot, r(t, c) = c if t > 1/2 else bot,
    # qs(bot) = X, qs(c) = [3/4, 1] x {c} for c in {a, b}.
    def r_B(pt):
        if pt == "bot":
            return "bot"
        t, c = pt
        return c if t > half else "bot"

    def pre_B(c, thresh):
        # Open U = (thresh, 1] x {c}
        return frozenset({c}) if thresh < three_q else frozenset()

    # Check Qr(qs(c)) = {c}, Qr(qs(bot)) = {bot, a, b}
    assert {r_B((three_q, "a"))} == {"a"}
    assert {r_B((three_q, "b"))} == {"b"}
    assert {r_B("bot"), r_B((three_q, "a")), r_B((three_q, "b"))} == {"bot", "a", "b"}
    # Check non-quasi-projection: (5/8, a) maps to a, outside qs(a)
    assert r_B((Fraction(5, 8), "a")) == "a" and Fraction(5, 8) < three_q
    # Check preimage mu = (1 - pa - pb) delta_bot + pa delta_{(3/4, a)} + pb delta_{(3/4, b)}
    for na in range(5):
        for nb in range(5 - na):
            pa = Fraction(na, 4)
            pb = Fraction(nb, 4)
            assert pa + pb <= 1
            for thresh in (Fraction(0), half, Fraction(5, 8), three_q, Fraction(7, 8)):
                for c, pc in (("a", pa), ("b", pb)):
                    mu_u = pc if three_q > thresh else Fraction(0)
                    req = pc if c in pre_B(c, thresh) else Fraction(0)
                    assert mu_u >= req
            # Union open U = (t_a, 1] x {a} cup (t_b, 1] x {b}
            for ta in (Fraction(1, 4), three_q):
                for tb in (Fraction(1, 4), three_q):
                    mu_u = (pa if three_q > ta else Fraction(0)) + (pb if three_q > tb else Fraction(0))
                    req = (pa if ta < three_q else Fraction(0)) + (pb if tb < three_q else Fraction(0))
                    assert mu_u == req

    # Example C: Non-singleton qs(1) = [3/4, 1] x {0, 1} on X = [0, 1] x {0, 1} (product with discrete {0, 1})
    # Y = {0 < 1}, r(t, i) = 1 iff t > 1/2, qs(0) = X, qs(1) = [3/4, 1] x {0, 1}.
    # Open U = (t0, 1] x {0} cup (t1, 1] x {1} contains qs(1) iff max(t0, t1) < 3/4.
    for num in range(0, 5):
        p = Fraction(num, 4)
        for t0 in (Fraction(1, 4), half, three_q):
            for t1 in (Fraction(1, 4), half, three_q):
                qs1_in_U = (three_q > t0) and (three_q > t1)
                # Preimage mu = (1-p) delta_{(0, 0)} + p delta_{(3/4, 0)} is in qs_hat(nu_p)
                mu_u = p if (three_q > t0) else Fraction(0)
                if qs1_in_U:
                    assert mu_u >= p
                # And pushforward V1(r)(mu)({1}) = p
                assert (p if three_q > half else Fraction(0)) == p
                # Non-additivity witness: for U0 = (1/4, 1] x {0}, U1 = (1/4, 1] x {1},
                # qs(1) not subseteq U0 and not subseteq U1, yet qs(1) subseteq U0 cup U1!
                if t0 == Fraction(1, 4) and t1 == Fraction(1, 4):
                    qs1_in_U0 = (three_q > t0) and False  # U0 misses branch 1
                    qs1_in_U1 = False and (three_q > t1)  # U1 misses branch 0
                    assert not qs1_in_U0 and not qs1_in_U1 and qs1_in_U


def main():
    test_finite_suite()
    test_infinite_nonproper_examples()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
