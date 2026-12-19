"""Pure-stdlib zero-float verifier for targets/teh-1506.06476-parikh-irreducible/PROOF.md.

Verifies:
  1. Lemma 1(1): Phi(s(w)) == |w|_{abc} on 2000 random words with |w|_b = 3.
  2. Lemma 1(2): Complete transition table R_3, R_{1a..1f}, R_{2a..2f} (preconditions,
     Delta s, Delta |abc|, and invariance of |w|_a, |w|_b, |w|_c, |w|_{ab}, |w|_{bc})
     on 3000 random words with |w|_b = 3 (5000+ actual string rewrites).
  3. Theorem 1(1): Exact Parikh matrices and explicit length-(n+1) R-derivation from
     w_n to w_n' for n = 1..15 (checking every intermediate word is valid and
     total counter change is 0, with alpha_1 rising 0 -> 2n+1).
  4. Lemma 2 (vector-level exact BFS): For n = 1..6 (M = 5n^2), exhaustive BFS of all
     R-paths of length <= n from s_0 confirms zero net-Delta-0 escapes to any s != s_0,
     and confirms Step 1-3 inequalities at every visited state.
  5. Exact string-level BFS for n = 1 (order 2, M = 5, |S_1| = C(6,1) = 6) and
     n = 2 (order 3, M = 20): confirms every word reachable from w_n in <= n R-steps
     with Delta = 0 lies in S_n.
"""
from collections import deque
import random


def parikh_sig(w: str):
    a = b = c = ab = bc = abc = 0
    for ch in w:
        if ch == "a":
            a += 1
        elif ch == "b":
            b += 1
            ab += a
        elif ch == "c":
            c += 1
            bc += b
            abc += ab
    return (a, b, c, ab, bc, abc)


def vec_of(w: str):
    parts = w.split("b")
    assert len(parts) == 4
    return tuple(p.count("a") for p in parts) + tuple(p.count("c") for p in parts)


def phi(s):
    a0, a1, a2, a3, g0, g1, g2, g3 = s
    return a0 * (g1 + 2 * g2 + 3 * g3) + a1 * (g2 + 2 * g3) + a2 * g3


RULES = [
    ("R1a", (1, 0, 1, "->"), (-1, 2, -1, 0, 0, 0, 0, 0), lambda s: -s[5]),
    ("R1b", (1, 0, 1, "<-"), (1, -2, 1, 0, 0, 0, 0, 0), lambda s: s[5]),
    ("R1c", (1, 1, 2, "->"), (0, -1, 2, -1, 0, 0, 0, 0), lambda s: -s[6]),
    ("R1d", (1, 1, 2, "<-"), (0, 1, -2, 1, 0, 0, 0, 0), lambda s: s[6]),
    ("R1e", (1, 0, 2, "->"), (-1, 1, 1, -1, 0, 0, 0, 0), lambda s: -(s[5] + s[6])),
    ("R1f", (1, 0, 2, "<-"), (1, -1, -1, 1, 0, 0, 0, 0), lambda s: s[5] + s[6]),
    ("R2a", (2, 0, 1, "->"), (0, 0, 0, 0, 1, -2, 1, 0), lambda s: s[1]),
    ("R2b", (2, 0, 1, "<-"), (0, 0, 0, 0, -1, 2, -1, 0), lambda s: -s[1]),
    ("R2c", (2, 1, 2, "->"), (0, 0, 0, 0, 0, 1, -2, 1), lambda s: s[2]),
    ("R2d", (2, 1, 2, "<-"), (0, 0, 0, 0, 0, -1, 2, -1), lambda s: -s[2]),
    ("R2e", (2, 0, 2, "->"), (0, 0, 0, 0, 1, -1, -1, 1), lambda s: s[1] + s[2]),
    ("R2f", (2, 0, 2, "<-"), (0, 0, 0, 0, -1, 1, 1, -1), lambda s: -(s[1] + s[2])),
]
RULE_MAP = {k: (ds, df) for _, k, ds, df in RULES}


def step_R_strings(w: str):
    out = set()
    L = len(w)
    for i in range(L - 1):
        p = w[i : i + 2]
        if p == "ac":
            out.add(w[:i] + "ca" + w[i + 2 :])
        elif p == "ca":
            out.add(w[:i] + "ac" + w[i + 2 :])
    bpos = [i for i, ch in enumerate(w) if ch == "b"]
    for i_idx in range(3):
        for j_idx in range(i_idx + 1, 3):
            bi, bj = bpos[i_idx], bpos[j_idx]
            if bi >= 1 and bj + 1 < L and w[bi - 1] == "a" and w[bj + 1] == "a":
                out.add(w[: bi - 1] + "ba" + w[bi + 1 : bj] + "ab" + w[bj + 2 :])
            if bi + 2 < bj and w[bi + 1] == "a" and w[bj - 1] == "a":
                out.add(w[:bi] + "ab" + w[bi + 2 : bj - 1] + "ba" + w[bj + 1 :])
            if bi + 2 < bj and w[bi + 1] == "c" and w[bj - 1] == "c":
                out.add(w[:bi] + "cb" + w[bi + 2 : bj - 1] + "bc" + w[bj + 1 :])
            if bi >= 1 and bj + 1 < L and w[bi - 1] == "c" and w[bj + 1] == "c":
                out.add(w[: bi - 1] + "bc" + w[bi + 1 : bj] + "cb" + w[bj + 2 :])
    return out


def vec_neighbors(s):
    a0, a1, a2, a3, g0, g1, g2, g3 = s
    out = []
    if a0 >= 1 and a2 >= 1:
        out.append(("R1a", (a0 - 1, a1 + 2, a2 - 1, a3, g0, g1, g2, g3), -g1))
    if a1 >= 2:
        out.append(("R1b", (a0 + 1, a1 - 2, a2 + 1, a3, g0, g1, g2, g3), g1))
    if a1 >= 1 and a3 >= 1:
        out.append(("R1c", (a0, a1 - 1, a2 + 2, a3 - 1, g0, g1, g2, g3), -g2))
    if a2 >= 2:
        out.append(("R1d", (a0, a1 + 1, a2 - 2, a3 + 1, g0, g1, g2, g3), g2))
    if a0 >= 1 and a3 >= 1:
        out.append(("R1e", (a0 - 1, a1 + 1, a2 + 1, a3 - 1, g0, g1, g2, g3), -(g1 + g2)))
    if a1 >= 1 and a2 >= 1:
        out.append(("R1f", (a0 + 1, a1 - 1, a2 - 1, a3 + 1, g0, g1, g2, g3), g1 + g2))
    if g1 >= 2:
        out.append(("R2a", (a0, a1, a2, a3, g0 + 1, g1 - 2, g2 + 1, g3), a1))
    if g0 >= 1 and g2 >= 1:
        out.append(("R2b", (a0, a1, a2, a3, g0 - 1, g1 + 2, g2 - 1, g3), -a1))
    if g2 >= 2:
        out.append(("R2c", (a0, a1, a2, a3, g0, g1 + 1, g2 - 2, g3 + 1), a2))
    if g1 >= 1 and g3 >= 1:
        out.append(("R2d", (a0, a1, a2, a3, g0, g1 - 1, g2 + 2, g3 - 1), -a2))
    if g1 >= 1 and g2 >= 1:
        out.append(("R2e", (a0, a1, a2, a3, g0 + 1, g1 - 1, g2 - 1, g3 + 1), a1 + a2))
    if g0 >= 1 and g3 >= 1:
        out.append(("R2f", (a0, a1, a2, a3, g0 - 1, g1 + 1, g2 + 1, g3 - 1), -(a1 + a2)))
    return out


def suite_lemma1(rng: random.Random) -> None:
    rewrites = 0
    for _ in range(3000):
        w = "b".join("".join(rng.choices("ac", k=rng.randint(0, 4))) for _ in range(4))
        s = vec_of(w)
        sig = parikh_sig(w)
        assert sig[5] == phi(s)
        bpos = [i for i, ch in enumerate(w) if ch == "b"]
        L = len(w)
        # Check ac <-> ca
        for i in range(L - 1):
            if w[i : i + 2] in ("ac", "ca"):
                w2 = w[:i] + w[i + 1] + w[i] + w[i + 2 :]
                assert vec_of(w2) == s and parikh_sig(w2) == sig
                rewrites += 1
        # Check all 12 b-pair rules (exact iff for preconditions)
        for i_idx in range(3):
            for j_idx in range(i_idx + 1, 3):
                bi, bj = bpos[i_idx], bpos[j_idx]
                cands = []
                if bi >= 1 and bj + 1 < L and w[bi - 1] == "a" and w[bj + 1] == "a":
                    cands.append(((1, i_idx, j_idx, "->"), w[: bi - 1] + "ba" + w[bi + 1 : bj] + "ab" + w[bj + 2 :]))
                if bi + 2 < bj and w[bi + 1] == "a" and w[bj - 1] == "a":
                    cands.append(((1, i_idx, j_idx, "<-"), w[:bi] + "ab" + w[bi + 2 : bj - 1] + "ba" + w[bj + 1 :]))
                if bi + 2 < bj and w[bi + 1] == "c" and w[bj - 1] == "c":
                    cands.append(((2, i_idx, j_idx, "->"), w[:bi] + "cb" + w[bi + 2 : bj - 1] + "bc" + w[bj + 1 :]))
                if bi >= 1 and bj + 1 < L and w[bi - 1] == "c" and w[bj + 1] == "c":
                    cands.append(((2, i_idx, j_idx, "<-"), w[: bi - 1] + "bc" + w[bi + 1 : bj] + "cb" + w[bj + 2 :]))
                for key, w2 in cands:
                    ds, df = RULE_MAP[key]
                    s2 = vec_of(w2)
                    sig2 = parikh_sig(w2)
                    assert s2 == tuple(s[k] + ds[k] for k in range(8))
                    assert sig2[:5] == sig[:5] and sig2[5] - sig[5] == df(s)
                    assert sig2[5] == phi(s2)
                    rewrites += 1
    print(f"Suite 1 (Lemma 1 exact table & Phi formula, {rewrites} rewrites): PASS")


def suite_derivation() -> None:
    for n in range(1, 16):
        M = 5 * n * n
        w = "a" * n + "bcb" + "a" * (M - 1) + "c" * n + "ab"
        wp = "b" + "a" * n + "c" + "a" * (n + 1) + "b" + "a" * (M - n - 2) + "c" * n + "ba"
        assert vec_of(w) == (n, 0, M, 0, 0, 1, n, 0)
        assert vec_of(wp) == (0, 2 * n + 1, M - n - 2, 1, 0, 1, n, 0)
        assert parikh_sig(w) == parikh_sig(wp)
        assert parikh_sig(w) == (M + n, 3, n + 1, 3 * n + M, 2 * n + 1, n * (2 * n + 1))
        # Walk the exact length-(n+1) R-derivation
        cur = w
        total_d = 0
        for step in range(n):
            bpos = [i for i, ch in enumerate(cur) if ch == "b"]
            b1, b2 = bpos[0], bpos[1]
            assert cur[b1 - 1] == "a" and cur[b2 + 1] == "a"
            nxt = cur[: b1 - 1] + "ba" + cur[b1 + 1 : b2] + "ab" + cur[b2 + 2 :]
            assert parikh_sig(nxt)[5] - parikh_sig(cur)[5] == -1
            total_d -= 1
            cur = nxt
        bpos = [i for i, ch in enumerate(cur) if ch == "b"]
        b2, b3 = bpos[1], bpos[2]
        assert cur[b2 + 1] == "a" and cur[b3 - 1] == "a" and b2 + 2 < b3
        nxt = cur[:b2] + "ab" + cur[b2 + 2 : b3 - 1] + "ba" + cur[b3 + 1 :]
        assert parikh_sig(nxt)[5] - parikh_sig(cur)[5] == n
        total_d += n
        assert total_d == 0 and nxt == wp
    print("Suite 2 (explicit length-(n+1) R-derivation w_n -> w_n', n=1..15): PASS")


def suite_lemma2_vec_bfs() -> None:
    for n in range(1, 7):
        M = 5 * n * n
        s0 = (n, 0, M, 0, 0, 1, n, 0)
        phi0 = phi(s0)
        seen = {(s0, 0): 0}
        dq = deque([(s0, 0)])
        visited = 0
        while dq:
            cur, net = dq.popleft()
            d = seen[(cur, net)]
            assert net == phi(cur) - phi0
            assert 0 <= cur[1] <= 2 * n and abs(cur[2] - M) <= 2 * n
            assert cur[4] + cur[5] + cur[6] + cur[7] == n + 1
            if net == 0:
                assert cur == s0, f"ESCAPE at n={n}, d={d}: {cur}"
            visited += 1
            if d == n:
                continue
            for _, nxt, delt in vec_neighbors(cur):
                dg3 = nxt[7] - cur[7]
                assert abs(delt - M * dg3) <= 4 * n
                key = (nxt, net + delt)
                if key not in seen:
                    seen[key] = d + 1
                    dq.append(key)
        assert visited > 0
    print("Suite 3 (exhaustive Lemma 2 vector BFS, n=1..6, M=5n^2, 0 escapes): PASS")


def suite_string_bfs_n1() -> None:
    # For n=1 (M=5), |S_1| = C(6,1) = 6; check every word in S_1 under all length-1 R-steps.
    # For n=1, order = 2, so max_order = 1!
    n, M = 1, 5
    w1 = "a" * n + "bcb" + "a" * (M - 1) + "c" * n + "ab"
    sig1 = parikh_sig(w1)
    S1 = {
        "abcb" + "a" * i + "c" + "a" * (M - i) + "b"
        for i in range(M + 1)
    }
    assert len(S1) == 6
    for u in S1:
        assert parikh_sig(u) == sig1
        for v in step_R_strings(u):
            if parikh_sig(v) == sig1:
                assert v in S1, f"n=1 string escape: {u} -> {v}"
    # Also n=2, M=20: check exact string-level depth-2 BFS from w_2!
    n, M = 2, 20
    w2 = "a" * n + "bcb" + "a" * (M - 1) + "c" * n + "ab"
    sig2 = parikh_sig(w2)
    vis = {w2: 0}
    dq = deque([w2])
    while dq:
        cur = dq.popleft()
        d = vis[cur]
        if d >= 1 and parikh_sig(cur) == sig2:
            assert vec_of(cur) == (2, 0, 20, 0, 0, 1, 2, 0), f"n=2 escape: {cur}"
        if d == 2:
            continue
        for nxt in step_R_strings(cur):
            if nxt not in vis:
                vis[nxt] = d + 1
                dq.append(nxt)
    print(f"Suite 4 (exact string BFS: n=1 full S_1 & n=2 depth<=2 from w_2, {len(vis)} words): PASS")


def main() -> None:
    rng = random.Random(150606476)
    suite_lemma1(rng)
    suite_derivation()
    suite_lemma2_vec_bfs()
    suite_string_bfs_n1()
    print("PASS")


if __name__ == "__main__":
    main()
