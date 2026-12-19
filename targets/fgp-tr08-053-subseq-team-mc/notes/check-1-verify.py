"""Independent from-scratch exact-arithmetic verifier for Fenner-Gasarch-Postow
(ECCC TR08-053 §3.7 p. 23 & §5 p. 29 / JSL 2009 / ALT 2006):
Complete 8-parameter characterization of [a,b]SUBSEQ-EX_c^d <= [e,f]SUBSEQ-EX_g^h.

Written directly from TR08-053.txt and PROOF.md without reading verify.py.
Strictly zero floating point and zero true division (pure int/tuple/bool).
"""

from __future__ import annotations

from functools import lru_cache
from typing import Dict, List, Set, Tuple


def canon(Q: Tuple[Tuple[int, int], ...], N: Tuple[Tuple[int, int], ...]) -> Tuple[Tuple[Tuple[int, int], ...], Tuple[Tuple[int, int], ...]]:
    occ = sorted({p for p, _ in Q if p >= 0} | {q for q, _ in N if q >= 0})
    mp = {x: i for i, x in enumerate(occ)}
    Qc = tuple(sorted((mp[p] if p >= 0 else -1, r) for p, r in Q))
    Nc = tuple(sorted((mp[q] if q >= 0 else -1, s) for q, s in N))
    return Qc, Nc


def make_game_solver(a: int, b: int, c: int, e: int, f: int, g: int, star: bool = False):
    @lru_cache(maxsize=None)
    def def_wins(Q: Tuple[Tuple[int, int], ...], N: Tuple[Tuple[int, int], ...]) -> bool:
        L = max([p for p, _ in Q] + [q for q, _ in N] + [-1]) + 1
        # Adversary moves: DROP, MOVE, INSERT, CHALLENGE
        seen_q: Set[Tuple[int, int]] = set()
        for idx, (p, r) in enumerate(Q):
            if (p, r) in seen_q or r == 0:
                continue
            seen_q.add((p, r))
            rest = Q[:idx] + Q[idx + 1 :]
            # DROP
            if p >= 0:
                nQ, nN = canon(rest + ((-1, r - 1),), N)
                if not def_wins(nQ, nN):
                    return False
            # MOVE
            for q_pos in range(L):
                if q_pos != p:
                    nQ, nN = canon(rest + ((q_pos, r - 1),), N)
                    if not def_wins(nQ, nN):
                        return False
            # INSERT
            gaps = (L,) if star else range(L + 1)
            for gap in gaps:
                sh_Q = tuple((pp + 1 if pp >= gap else pp, rr) for pp, rr in rest) + ((gap, r - 1),)
                sh_N = tuple((qq + 1 if qq >= gap else qq, ss) for qq, ss in N)
                nQ, nN = canon(sh_Q, sh_N)
                if not def_wins(nQ, nN):
                    return False

        # CHALLENGE(t)
        for t in range(L):
            cntQ = sum(1 for p, _ in Q if p == t)
            cntN = sum(1 for q, _ in N if q == t)
            if cntQ >= a and cntN < e:
                need = e - cntN
                # Refute < t unless star
                if star:
                    Q_post = Q
                    N_post = N
                else:
                    Q_post = tuple((-1 if 0 <= p < t else p, r) for p, r in Q)
                    N_post = tuple((-1 if 0 <= q < t else q, s) for q, s in N)
                elig = [j for j, (q, s) in enumerate(N_post) if q != t and s >= 1]
                if len(elig) < need:
                    return False
                # Defender picks `need` distinct (position, budget) types from elig!
                # Exact enumeration of subsets of size `need` (deduplicated by state tuple)
                seen_resp: Set[Tuple[Tuple[Tuple[int, int], ...], Tuple[Tuple[int, int], ...]]] = set()
                def try_choose(start_i: int, left: int, chosen: Tuple[int, ...]) -> bool:
                    if left == 0:
                        cset = set(chosen)
                        new_N = tuple((t, s - 1) if j in cset else (q, s) for j, (q, s) in enumerate(N_post))
                        nQ, nN = canon(Q_post, new_N)
                        if (nQ, nN) in seen_resp:
                            return False
                        seen_resp.add((nQ, nN))
                        return def_wins(nQ, nN)
                    for ii in range(start_i, len(elig) - left + 1):
                        if try_choose(ii + 1, left - 1, chosen + (elig[ii],)):
                            return True
                    return False
                if not try_choose(0, need, ()):
                    return False
        return True

    Q0 = tuple((-1, c + 1) for _ in range(b))
    N0 = tuple((-1, g + 1) for _ in range(f))
    return def_wins(Q0, N0)


def test_theorems_2a_to_2e() -> None:
    # 1. Theorem 2a (single-learner source)
    for c in (0, 1, 2):
        for e, f in ((1, 1), (1, 2), (2, 3), (1, 3)):
            for g in (0, 1, 2):
                want = (c + 1 <= (f * (g + 1)) // e)
                assert make_game_solver(1, 1, c, e, f, g, False) == want
                assert make_game_solver(1, 1, c, e, f, g, True) == want
    print("  [OK] Theorem 2a verified across 36 (c,e,f,g) tuples (both G and G*)")

    # 2. Theorem 2b (zero-mc target & c=0 collapse)
    for a, b, c in ((1, 2, 0), (2, 3, 0), (2, 4, 0), (2, 3, 1), (1, 2, 1)):
        for e, f in ((1, 1), (1, 2), (1, 3), (2, 4), (2, 5)):
            want = ((b * (c + 1)) // a <= f // e)
            assert make_game_solver(a, b, c, e, f, 0, False) == want
    print("  [OK] Theorem 2b verified across 25 (a,b,c,e,f) tuples")

    # 3. Theorem 2c (a <= b/2, single-learner target)
    for a, b, c in ((1, 2, 0), (1, 2, 1), (1, 3, 0), (2, 4, 0)):
        m = (b * (c + 1)) // a
        thr = (2 * (b // a) - 2) if c == 0 else (2 * m - 3)
        if thr >= 1:
            assert make_game_solver(a, b, c, 1, 1, thr - 1, False) is False
        assert make_game_solver(a, b, c, 1, 1, thr, False) is True
    # Also check identity m_1 + c == m - 1 for wide range
    for b in range(2, 20):
        for a in range(1, b // 2 + 1):
            for c in range(1, 8):
                u = b - a
                m = (b * (c + 1)) // a
                m1 = (u * (c + 1)) // a
                assert m1 + c == m - 1
    print("  [OK] Theorem 2c exact threshold (game + identity m_1+c=m-1 for b<20) verified")

    # 4. Theorem 2d ([a,b]SUBSEQ-EX_0 <= [1,q]SUBSEQ-EX_g <=> 2*floor(b/a) <= q*(g+2))
    for p in (1, 2, 3, 4):
        for q in (1, 2, 3):
            for g in (0, 1, 2):
                if p == 4 and q == 3 and g >= 1:
                    continue  # keep fast
                want = (2 * p <= q * (g + 2))
                assert make_game_solver(1, p, 0, 1, q, g, False) == want, (p, q, g)
    print("  [OK] Theorem 2d exact threshold 2*floor(b/a) <= q*(g+2) verified")

    # 5. Theorem 2e ([2,3] exactness, G vs G* separation, failure of (M, K*)!)
    for c in (0, 1, 2):
        thr = 2 * c
        if thr >= 1:
            assert make_game_solver(2, 3, c, 1, 1, thr - 1, False) is False
        assert make_game_solver(2, 3, c, 1, 1, thr, False) is True
    # G vs G* separation
    assert make_game_solver(2, 3, 1, 1, 1, 2, True) is False
    assert make_game_solver(2, 3, 1, 1, 1, 3, True) is True
    # (M, K*) failure: [1,2]SUBSEQ-EX_2 < [1,3]SUBSEQ-EX_1
    assert make_game_solver(1, 2, 2, 1, 3, 1, False) is True
    assert make_game_solver(1, 3, 1, 1, 2, 2, False) is False
    # [1,4]SUBSEQ-EX_0 </= [2,3]SUBSEQ-EX_3
    assert make_game_solver(1, 4, 0, 2, 3, 3, False) is False
    print("  [OK] Theorem 2e exact [2,3] (c=0,1,2), G vs G*, and both (M,K*) separations verified!")


def main() -> None:
    print("Running check-1 independent verifier for Fenner-Gasarch-Postow (TR08-053)...")
    test_theorems_2a_to_2e()
    print("PASS")


if __name__ == "__main__":
    main()
