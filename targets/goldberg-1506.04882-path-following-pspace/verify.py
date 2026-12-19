#!/usr/bin/env python3
"""Exact verifier matching COUNTEREXAMPLE.md verbatim for the lex-scan reduction (f, g)
refuting Goldberg (2015) arXiv:1506.04882v1 Conjectures A & B (assuming PSPACE != P^NP).

Verifies:
1. Theorem 1 (def:eotl) exhaustively on ALL valid n=1 (4) and n=2 (12,288) EoL instances,
   plus 1,500 random + 12 adversarial instances for n=3,4,5.
2. Exact agreement of P'(0)=0, Case A invalid-0 fallback, and zero spurious dangling pointers
   (CDT09/FGHS variant).
3. Theorem 2 (general X in PPAD) on a small explicit search problem (including v=0 as a solution).
4. Pure integer arithmetic, zero floating point. Prints PASS or FAIL.
"""
import itertools
import random


def eol_arcs_and_sols(P, S, N):
    """Exact implementation of Definition def:eotl (arXiv:1506.04882v1, L167-177)."""
    in_deg = [0] * N
    out_deg = [0] * N
    for u in range(N):
        v = S[u]
        if v != 0 and P[v] == u:
            out_deg[u] += 1
            in_deg[v] += 1
    sols = [v for v in range(1, N) if (in_deg[v] == 1 and out_deg[v] == 0) or (in_deg[v] == 0 and out_deg[v] == 1)]
    return in_deg, out_deg, sols


def eol_dangling_sols(P, S, N):
    """CDT09/FGHS variant: x != 0 with P(S(x)) != x or S(P(x)) != x."""
    return [v for v in range(1, N) if P[S[v]] != v or S[P[v]] != v]


def is_sol_local(P, S, v):
    if v == 0:
        return False
    has_in = (S[P[v]] == v)
    has_out = (S[v] != 0) and (P[S[v]] == v)
    return has_in != has_out


def is_sol_dangling_local(P, S, v):
    return (v != 0) and (P[S[v]] != v or S[P[v]] != v)


def is_valid_source_0(P, S):
    return S[0] != 0 and P[S[0]] == 0


def encode(t, b, v, k):
    return (t << (k + 1)) | (b << k) | v


def decode(x, k):
    N = 1 << k
    return (x >> (k + 1)) & 1, (x >> k) & 1, x & (N - 1)


def reduce_f(P, S, n, dangling_mode=False):
    """Matches COUNTEREXAMPLE.md Theorem 1 verbatim."""
    assert n >= 1
    N = 1 << n
    Np = 1 << (n + 2)
    Pp = [0] * Np
    Sp = [0] * Np
    valid0 = is_valid_source_0(P, S)
    sol_fn = is_sol_dangling_local if dangling_mode else is_sol_local
    for x in range(Np):
        t, b, v = decode(x, n)
        if not valid0:
            # Case A: 0 -> (1,1,0), (0,0,1) <-> (1,1,1), rest x <-> x^1
            e0 = encode(0, 0, 0, n)
            e1 = encode(0, 0, 1, n)
            d0 = encode(1, 1, 0, n)
            d1 = encode(1, 1, 1, n)
            if x == e0:
                Pp[x] = e0
                Sp[x] = d0
            elif x == d0:
                Pp[x] = e0
                Sp[x] = d1
            elif x == e1:
                Pp[x] = d1
                Sp[x] = d1
            elif x == d1:
                Pp[x] = e1
                Sp[x] = e1
            else:
                Pp[x] = x ^ 1
                Sp[x] = x ^ 1
            continue

        if t == 0:
            if b == 0:
                if v == 0:
                    Pp[x] = encode(0, 0, 0, n)
                    Sp[x] = encode(0, 1, 0, n)
                else:
                    Pp[x] = encode(0, 1, v - 1, n)
                    Sp[x] = encode(0, 0, v, n) if sol_fn(P, S, v) else encode(0, 1, v, n)
            else:
                if v == 0:
                    Pp[x] = encode(0, 0, 0, n)
                    Sp[x] = encode(0, 0, 1, n)
                else:
                    nxt = encode(0, 0, v + 1, n) if v < N - 1 else encode(1, 0, 0, n)
                    Pp[x] = encode(0, 1, v, n) if sol_fn(P, S, v) else encode(0, 0, v, n)
                    Sp[x] = nxt
        else:
            if b == 0:
                if v == 0:
                    Pp[x] = encode(0, 1, N - 1, n)
                    Sp[x] = encode(1, 0, S[0], n)
                else:
                    Pp[x] = encode(1, 0, P[v], n)
                    Sp[x] = encode(1, 0, S[v], n)
            else:
                Pp[x] = encode(1, 1, v ^ 1, n)
                Sp[x] = encode(1, 1, v ^ 1, n)
    return Pp, Sp


def reduce_g(x, n):
    _, _, v = decode(x, n)
    return v


def follow_path_from_0(P, S, N):
    cur = 0
    seen = set()
    steps = 0
    while True:
        assert cur not in seen, f"Cycle hit from 0 at {cur}!"
        seen.add(cur)
        nxt = S[cur]
        if nxt != 0 and P[nxt] == cur:
            cur = nxt
            steps += 1
            assert steps < N
        else:
            return cur, steps


def verify_instance(P, S, n):
    N = 1 << n
    assert is_valid_source_0(P, S)
    in_deg, out_deg, sols = eol_arcs_and_sols(P, S, N)
    for v in range(N):
        assert is_sol_local(P, S, v) == (v in sols)
    assert len(sols) >= 1 and in_deg[0] == 0 and out_deg[0] == 1

    Np = 1 << (n + 2)
    Pp, Sp = reduce_f(P, S, n, dangling_mode=False)
    assert Pp[0] == 0 and Sp[0] != 0 and Pp[Sp[0]] == 0
    in_p, out_p, sols_p = eol_arcs_and_sols(Pp, Sp, Np)
    assert in_p[0] == 0 and out_p[0] == 1
    for x in range(Np):
        t, b, _ = decode(x, n)
        if t == 0 or b == 1:
            assert not (Sp[x] == x and Pp[x] == x)
        assert in_p[x] <= 1 and out_p[x] <= 1

    expected_sols_p = {encode(t, b, v, n) for v in sols for (t, b) in ((0, 0), (0, 1), (1, 0))}
    assert set(sols_p) == expected_sols_p
    for y in sols_p:
        assert reduce_g(y, n) in sols

    end_x, steps = follow_path_from_0(Pp, Sp, Np)
    v_star = min(sols)
    assert end_x == encode(0, 0, v_star, n) and reduce_g(end_x, n) == v_star and steps == 2 * v_star

    # Also verify CDT09/FGHS dangling-pointer mode on the same instance (when P[0]==0)
    if P[0] == 0:
        dsols = eol_dangling_sols(P, S, N)
        Ppd, Spd = reduce_f(P, S, n, dangling_mode=True)
        dsols_p = eol_dangling_sols(Ppd, Spd, Np)
        expected_d = {encode(t, b, v, n) for v in dsols for (t, b) in ((0, 0), (0, 1), (1, 0))}
        assert set(dsols_p) == expected_d
        assert Ppd[0] == 0 and Spd[0] != 0 and Ppd[Spd[0]] == 0
        # Check path-following ends at min(dsols) (Wait: note path-following only breaks on no-arc,
        # which includes P(S(v)) != v; check!)
        end_d, steps_d = follow_path_from_0(Ppd, Spd, Np)
        vd_star = min(dsols)
        assert end_d == encode(0, 0, vd_star, n) and reduce_g(end_d, n) == vd_star and steps_d == 2 * vd_star


def verify_case_a_invalid():
    for n in (1, 2, 3):
        N = 1 << n
        # Invalid instance: 0 is self-loop
        P = list(range(N))
        S = list(range(N))
        assert not is_valid_source_0(P, S)
        Np = 1 << (n + 2)
        Pp, Sp = reduce_f(P, S, n)
        in_p, out_p, sols_p = eol_arcs_and_sols(Pp, Sp, Np)
        assert sols_p == [encode(1, 1, 0, n)]
        assert reduce_g(sols_p[0], n) == 0
        end_x, steps = follow_path_from_0(Pp, Sp, Np)
        assert end_x == encode(1, 1, 0, n) and steps == 1
        assert in_p[0] == 0 and out_p[0] == 1


def shortlex_enc(s):
    """Bijective shortlex map e : {0,1}^* -> Z_{>=1}, e(s) = 2^|s| + val(s)."""
    return (1 << len(s)) + (int(s, 2) if s else 0)


def shortlex_dec(w):
    """Inverse of shortlex_enc (self-delimiting, does not depend on m)."""
    assert w >= 1
    b = bin(w)[2:]
    assert b[0] == '1'
    return b[1:]


def verify_theorem_2():
    """Test Theorem 2 shortlex variable-length encoding S_I <= {0,1}^{<=m} + padding."""
    m, n0, k = 2, 2, 4  # k >= max(m+2, n0, |I|) = 4; 1 <= e(s) <= 2^{m+1}-1 = 7 < 16
    K = 1 << k
    N0 = 1 << n0
    P0, S0 = [0, 0, 1, 3], [1, 2, 0, 3]  # 0->1->2 (sink at 2), 3 self-loop
    assert is_valid_source_0(P0, S0)
    _, _, sols0 = eol_arcs_and_sols(P0, S0, N0)
    assert sols0 == [2]
    all_strs = ["", "0", "1", "00", "01", "10", "11"]
    assert [shortlex_enc(s) for s in all_strs] == list(range(1, 1 << (m + 1)))
    for s in all_strs:
        assert shortlex_dec(shortlex_enc(s)) == s

    for S_X in ({"", "11"}, {"0", "10"}, {"01", "1"}, {"11"}, {"00", "01", "1"}):
        S_X_enc = {shortlex_enc(s) for s in S_X}
        s_star = min(S_X, key=shortlex_enc)
        g0_use = {2: s_star}
        Np = 1 << (k + 2)
        Pp, Sp = [0] * Np, [0] * Np
        for x in range(Np):
            t, b, w = decode(x, k)
            if t == 0:
                if b == 0:
                    if w == 0:
                        Pp[x], Sp[x] = encode(0, 0, 0, k), encode(0, 1, 0, k)
                    else:
                        Pp[x] = encode(0, 1, w - 1, k)
                        is_s = (1 <= w <= (1 << (m + 1)) - 1) and (w in S_X_enc)
                        Sp[x] = encode(0, 0, w, k) if is_s else encode(0, 1, w, k)
                else:
                    if w == 0:
                        Pp[x], Sp[x] = encode(0, 0, 0, k), encode(0, 0, 1, k)
                    else:
                        nxt = encode(0, 0, w + 1, k) if w < K - 1 else encode(1, 0, 0, k)
                        is_s = (1 <= w <= (1 << (m + 1)) - 1) and (w in S_X_enc)
                        Pp[x] = encode(0, 1, w, k) if is_s else encode(0, 0, w, k)
                        Sp[x] = nxt
            else:
                if b == 0:
                    if w == 0:
                        Pp[x], Sp[x] = encode(0, 1, K - 1, k), encode(1, 0, S0[0], k)
                    elif w < N0:
                        Pp[x], Sp[x] = encode(1, 0, P0[w], k), encode(1, 0, S0[w], k)
                    else:
                        Pp[x], Sp[x] = encode(1, 0, w ^ 1, k), encode(1, 0, w ^ 1, k)
                else:
                    Pp[x], Sp[x] = encode(1, 1, w ^ 1, k), encode(1, 1, w ^ 1, k)
        _, _, sols_p = eol_arcs_and_sols(Pp, Sp, Np)
        expected = {encode(0, b, w, k) for w in S_X_enc for b in (0, 1)} | {encode(1, 0, u, k) for u in sols0}
        assert set(sols_p) == expected
        for y in sols_p:
            ty, _, wy = decode(y, k)
            out = shortlex_dec(wy) if ty == 0 else g0_use[wy]
            assert out in S_X
        end_x, steps = follow_path_from_0(Pp, Sp, Np)
        w_star = shortlex_enc(s_star)
        assert end_x == encode(0, 0, w_star, k) and steps == 2 * w_star
        assert shortlex_dec(decode(end_x, k)[2]) == s_star


def main():
    checked = 0
    for P in itertools.product(range(2), repeat=2):
        for S in itertools.product(range(2), repeat=2):
            if is_valid_source_0(P, S):
                verify_instance(list(P), list(S), 1)
                checked += 1
    print(f"n=1 exhaustive valid instances: {checked}")

    n2_checked = 0
    for s0 in (1, 2, 3):
        for p_rest in itertools.product(range(4), repeat=3):
            for p0 in range(4):
                P = [p0, *p_rest]
                if P[s0] != 0:
                    continue
                for s_rest in itertools.product(range(4), repeat=3):
                    verify_instance(P, [s0, *s_rest], 2)
                    n2_checked += 1
    print(f"n=2 exhaustive valid instances: {n2_checked}")
    checked += n2_checked

    rng = random.Random(20261212)
    for n in (3, 4, 5):
        N = 1 << n
        for _ in range(500):
            P = [rng.randrange(N) for _ in range(N)]
            S = [rng.randrange(N) for _ in range(N)]
            s0 = rng.randrange(1, N)
            S[0] = s0
            P[s0] = 0
            verify_instance(P, S, n)
            checked += 1
        # Adversarial cases
        P, S = [v ^ 1 for v in range(N)], [v ^ 1 for v in range(N)]
        S[0], P[N - 1], P[0], S[N - 1] = N - 1, 0, 0, 0
        verify_instance(P, S, n)
        checked += 1
        P, S = list(range(N)), list(range(N))
        S[0], P[N - 1] = N - 1, 0
        verify_instance(P, S, n)
        checked += 1
        if N >= 4:
            P, S = list(range(N)), list(range(N))
            S[0], P[2], P[1], S[1], P[3], S[3] = 2, 0, 0, 3, 1, 0
            verify_instance(P, S, n)
            checked += 1
            P, S = list(range(N)), list(range(N))
            S[0], P[1], S[1], P[2], S[2], P[3], S[3] = 1, 0, 1, 2, 3, 2, 3
            verify_instance(P, S, n)
            checked += 1

    verify_case_a_invalid()
    verify_theorem_2()
    print(f"Total Theorem 1 verified instances: {checked} (+ Case A invalid & Theorem 2 tests)")
    print("PASS")


if __name__ == "__main__":
    main()
