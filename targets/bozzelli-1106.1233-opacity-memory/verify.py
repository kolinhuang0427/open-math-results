"""Exact zero-float verifier for targets/bozzelli-1106.1233-opacity-memory/.

Pure stdlib, integer arithmetic only (no float, no pow/**, no /, no //).
Checks for n = 1, 2, 3, 4:
  SUITE 1: Exact game well-formedness (|V_n| = 2n+9, |Sigma| = 3, |Gamma| = 6,
           |S_n| = 3, non-empty Delta, observation-consistent act).
  SUITE 2: Exact Claim 1 (shift-register invariant I(rho^k) = I_b for ALL
           words of length <= n+2) and Claim 2 (test transitions & safe sink).
  SUITE 3: Exact winning verification of Defender's 2^n-state strategy beta_n
           by exhaustive BFS over ALL reachable (v, I, m) triples under ALL
           Intruder actions (even perfect-information!).
  SUITE 4: Exact lower-bound verification:
           - Step 1: every v_1 != v_0 loses against action sequence [0, test, 0];
           - Step 2: every distinct pair (b, b') in {0,1}^n is separated by
             0^(r-1) * test (both w_in and w_out lose on one of the two runs),
             proving |M| >= 2^n;
           - Exhaustive brute-force check at n=1 (no memoryless |M|=1 strategy wins).
"""

from collections import deque


def pow2(k):
    return 1 << k


def build_game(n):
    assert n >= 1
    xs = [f"x{j}" for j in range(1, n + 1)]
    zs = [f"z{j}" for j in range(1, n + 1)]
    V = (["v_start", "v0", "v0p", "w_in", "w_out", "y_in", "y_out", "safe", "lose_trap"]
         + xs + zs)
    assert len(V) == 2 * n + 9
    Sigma = ("0", "1", "test")
    Gamma = ("g_start", "g0", "g_in", "g_out", "g_safe", "g_lose")
    act = {
        "g_start": ("0",),
        "g0": ("0", "1", "test"),
        "g_in": ("0",),
        "g_out": ("0",),
        "g_safe": ("0",),
        "g_lose": ("0",),
    }
    obs = {
        "v_start": "g_start",
        "v0": "g0",
        "v0p": "g0",
        "w_in": "g_in",
        "y_in": "g_in",
        "w_out": "g_out",
        "y_out": "g_out",
        "safe": "g_safe",
        "lose_trap": "g_lose",
    }
    for j in range(1, n + 1):
        obs[f"x{j}"] = "g0"
        obs[f"z{j}"] = "g0"
    S = frozenset({"w_in", "w_out", "lose_trap"})
    assert len(S) == 3

    delta = {}
    delta[("v_start", "0")] = ("v0", "v0p") + tuple(zs)
    delta[("v0", "0")] = ("v0",)
    delta[("v0", "1")] = ("v0",)
    delta[("v0", "test")] = ("w_in", "w_out")
    delta[("v0p", "0")] = ("v0p", "z1")
    delta[("v0p", "1")] = ("v0p", "x1")
    delta[("v0p", "test")] = ("lose_trap",)
    for j in range(1, n):
        delta[(f"x{j}", "0")] = (f"x{j+1}",)
        delta[(f"x{j}", "1")] = (f"x{j+1}",)
        delta[(f"x{j}", "test")] = ("lose_trap",)
        delta[(f"z{j}", "0")] = (f"z{j+1}",)
        delta[(f"z{j}", "1")] = (f"z{j+1}",)
        delta[(f"z{j}", "test")] = ("lose_trap",)
    delta[(f"x{n}", "0")] = ("safe",)
    delta[(f"x{n}", "1")] = ("safe",)
    delta[(f"x{n}", "test")] = ("y_in",)
    delta[(f"z{n}", "0")] = ("safe",)
    delta[(f"z{n}", "1")] = ("safe",)
    delta[(f"z{n}", "test")] = ("y_out",)
    delta[("w_in", "0")] = ("safe",)
    delta[("w_out", "0")] = ("safe",)
    delta[("y_in", "0")] = ("lose_trap",)
    delta[("y_out", "0")] = ("lose_trap",)
    delta[("safe", "0")] = ("safe",)
    delta[("lose_trap", "0")] = ("lose_trap",)

    # Verify well-formedness
    for v in V:
        assert v in obs and obs[v] in Gamma
        for a in act[obs[v]]:
            assert (v, a) in delta and len(delta[(v, a)]) >= 1
            for v2 in delta[(v, a)]:
                assert v2 in obs
    # Ensure no extra keys
    assert len(delta) == sum(len(act[obs[v]]) for v in V)
    return V, Sigma, Gamma, act, obs, S, delta


def info_update(I, a, v_next, obs, delta):
    g = obs[v_next]
    nxt = set()
    for u in I:
        for w in delta[(u, a)]:
            if obs[w] == g:
                nxt.add(w)
    return frozenset(nxt)


def I_of_bits(b, n):
    res = {"v0", "v0p"}
    for j in range(1, n + 1):
        bit = b[n - j]
        res.add(f"x{j}" if bit == 1 else f"z{j}")
    return frozenset(res)


def shift_bits(b, a):
    return b[1:] + (a,)


def all_bitstrings(n):
    out = [()]
    for _ in range(n):
        out = [b + (0,) for b in out] + [b + (1,) for b in out]
    return out


def verify_n(n):
    V, Sigma, Gamma, act, obs, S, delta = build_game(n)

    # SUITE 2: Claim 1 & Claim 2
    I1 = info_update(frozenset({"v_start"}), "0", "v0", obs, delta)
    assert I1 == I_of_bits((0,) * n, n)
    assert not I1.issubset(S)
    for b in all_bitstrings(n):
        Ib = I_of_bits(b, n)
        for a in (0, 1):
            I_next = info_update(Ib, str(a), "v0", obs, delta)
            assert I_next == I_of_bits(shift_bits(b, a), n)
            assert not I_next.issubset(S)
        I_in = info_update(Ib, "test", "w_in", obs, delta)
        I_out = info_update(Ib, "test", "w_out", obs, delta)
        if b[0] == 1:
            assert I_in == frozenset({"w_in", "y_in"}) and not I_in.issubset(S)
            assert I_out == frozenset({"w_out"}) and I_out.issubset(S)
            I_s = info_update(I_in, "0", "safe", obs, delta)
            assert I_s == frozenset({"safe"}) and not I_s.issubset(S)
        else:
            assert I_out == frozenset({"w_out", "y_out"}) and not I_out.issubset(S)
            assert I_in == frozenset({"w_in"}) and I_in.issubset(S)
            I_s = info_update(I_out, "0", "safe", obs, delta)
            assert I_s == frozenset({"safe"}) and not I_s.issubset(S)
    assert info_update(frozenset({"safe"}), "0", "safe", obs, delta) == frozenset({"safe"})

    # SUITE 3: Defender's 2^n-state winning strategy beta_n (exhaustive BFS)
    m0 = (0,) * n

    def nxt_move(m, v, a):
        if v == "v_start" and a == "0":
            return "v0"
        if v == "v0" and a in ("0", "1"):
            return "v0"
        if v == "v0" and a == "test":
            return "w_in" if m[0] == 1 else "w_out"
        if v in ("w_in", "w_out", "safe") and a == "0":
            return "safe"
        return delta[(v, a)][0]

    def upd_mem(m, v, a, v2):
        if v == "v_start" and a == "0":
            return (0,) * n
        if v == "v0" and a in ("0", "1"):
            return shift_bits(m, 1 if a == "1" else 0)
        return m

    start = ("v_start", frozenset({"v_start"}), m0)
    seen = {start}
    q = deque([start])
    while q:
        v, I, m = q.popleft()
        assert not I.issubset(S), f"Defender LOST at {(v, I, m)}"
        for a in act[obs[v]]:
            v2 = nxt_move(m, v, a)
            assert v2 in delta[(v, a)]
            I2 = info_update(I, a, v2, obs, delta)
            m2 = upd_mem(m, v, a, v2)
            st2 = (v2, I2, m2)
            if st2 not in seen:
                seen.add(st2)
                q.append(st2)

    # SUITE 4: Lower bound |M| >= 2^n
    # Step 1: every v1 != v0 loses against [0, test, 0]
    for v1 in delta[("v_start", "0")]:
        if v1 == "v0":
            continue
        I1_bad = info_update(frozenset({"v_start"}), "0", v1, obs, delta)
        lost = False
        for v2 in delta[(v1, "test")]:
            I2_bad = info_update(I1_bad, "test", v2, obs, delta)
            if I2_bad.issubset(S):
                lost = True
                continue
            # All remaining moves on action "0" must lose
            all_v3_lose = True
            for v3 in delta[(v2, "0")]:
                I3_bad = info_update(I2_bad, "0", v3, obs, delta)
                assert I3_bad.issubset(S), f"v1={v1} escaped via {(v2, v3)}: {I3_bad}"
            lost = all_v3_lose
        assert lost, f"v1={v1} did not lose!"

    # Step 2: every pair b != b' in {0,1}^n is separated by 0^(r-1) * test
    bits_list = all_bitstrings(n)
    sep_pairs = 0
    for i in range(len(bits_list)):
        b1 = bits_list[i]
        I_b1 = I_of_bits(b1, n)
        for j in range(i + 1, len(bits_list)):
            b2 = bits_list[j]
            I_b2 = I_of_bits(b2, n)
            r = next(k for k in range(n) if b1[k] != b2[k])
            cur1, cur2 = I_b1, I_b2
            for _ in range(r):
                cur1 = info_update(cur1, "0", "v0", obs, delta)
                cur2 = info_update(cur2, "0", "v0", obs, delta)
            # Both choices v* in {w_in, w_out} must lose on exactly one of cur1, cur2
            for vstar in ("w_in", "w_out"):
                r1 = info_update(cur1, "test", vstar, obs, delta).issubset(S)
                r2 = info_update(cur2, "test", vstar, obs, delta).issubset(S)
                assert r1 != r2, f"n={n} b1={b1} b2={b2} r={r} v*={vstar}: {r1},{r2}"
            sep_pairs += 1
    assert 2 * sep_pairs == pow2(n) * (pow2(n) - 1)
    return len(V), len(seen), sep_pairs


def main():
    for n in (1, 2, 3, 4):
        nv, nst, npairs = verify_n(n)
        print(f"n={n}: |V|={nv}, |M|=2^{n}={pow2(n)} WIN (BFS {nst} triples), "
              f"LB {npairs} pairs separated")
    # Exhaustive check at n=1: no memoryless (|M|=1) strategy can win
    V, _, _, _, obs, S, delta = build_game(1)
    for v1 in delta[("v_start", "0")]:
        for v_test in delta[("v0", "test")]:
            # Play [0, 0, test] vs [0, 1, test]
            won_all = True
            for bit in ("0", "1"):
                I = frozenset({"v_start"})
                if v1 != "v0":
                    won_all = False
                    break
                I = info_update(I, "0", "v0", obs, delta)
                I = info_update(I, bit, "v0", obs, delta)
                I = info_update(I, "test", v_test, obs, delta)
                if I.issubset(S):
                    won_all = False
                    break
            assert not won_all
    print("n=1 exhaustive |M|=1 check PASS (0 winning memoryless strategies)")
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
