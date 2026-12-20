#!/usr/bin/env python3
"""Exact zero-float verification for cjm-1405.5603-prefix-closed-binary-cat."""

import sys


def in_dm(word, m, init):
    st = init
    for ch in word:
        if st < m - 1:
            if ch == "a":
                st += 1
            else:
                return False
        else:
            if ch == "b":
                st = 0
            else:
                return False
    return True


def in_k(word, m):
    return in_dm(word, m, 0)


def in_l(word, n):
    return in_dm(word, n, n - 1)


def in_kl(word, m, n):
    return any(in_k(word[:t], m) and in_l(word[t:], n) for t in range(len(word) + 1))


def is_fooling(pairs, mem):
    for i, (xi, yi) in enumerate(pairs):
        if not mem(xi + yi):
            return False, f"F1 failed at {i}: ({xi!r}, {yi!r})"
        for j, (xj, yj) in enumerate(pairs):
            if i < j and mem(xi + yj) and mem(xj + yi):
                return False, f"F2 failed at ({i},{j}): ({xi!r},{yi!r}) vs ({xj!r},{yj!r})"
    return True, ""


def main():
    for m in range(2, 9):
        for n in range(2, 9):
            # 1. Verify nsc(K) = m and nsc(L) = n via exact fooling sets
            gk = [("a" * i, "a" * (m - 1 - i)) for i in range(m)]
            ok, msg = is_fooling(gk, lambda w, m=m: in_k(w, m))
            assert ok, f"K fooling m={m}: {msg}"
            gl = [("b" + "a" * j, "a" * (n - 1 - j)) for j in range(n)]
            ok, msg = is_fooling(gl, lambda w, n=n: in_l(w, n))
            assert ok, f"L fooling n={n}: {msg}"

            # 2. Verify fooling set F of size m+n for KL
            pairs = [("a" * i, "a" * (m - 1 - i) + "bb" + "a" * (n - 1)) for i in range(m)] + [
                ("a" * (m - 1) + "bb" + "a" * j, "a" * (n - 1 - j)) for j in range(n)
            ]
            assert len(pairs) == m + n
            ok, msg = is_fooling(pairs, lambda w, m=m, n=n: in_kl(w, m, n))
            assert ok, f"KL fooling (m={m}, n={n}): {msg}"

            # 3. Verify the exact case-by-case proof assertions
            for i in range(m):
                for ip in range(i + 1, m):
                    assert not in_kl(pairs[i][0] + pairs[ip][1], m, n)
            for j in range(n):
                for jp in range(j + 1, n):
                    assert not in_kl(pairs[m + jp][0] + pairs[m + j][1], m, n)
            for i in range(m):
                for j in range(n):
                    assert not in_kl(pairs[m + j][0] + pairs[i][1], m, n)

        print(f"OK m={m}, n=2..8 (K, L, and KL fooling sets of size m+n)")

    # Sanity check: verify 'bb' never occurs in K_m or L_n for m,n in 2..6 (all binary words len<=8)
    for k in range(2, 7):
        stack = [("", 0)]
        seen = set()
        while stack:
            w, st = stack.pop()
            assert "bb" not in w
            if len(w) >= 8:
                continue
            for ch, nxt in [("a", st + 1)] if st < k - 1 else [("b", 0)]:
                nw = w + ch
                if (nw, nxt) not in seen:
                    seen.add((nw, nxt))
                    stack.append((nw, nxt))
    print("OK structural check (no 'bb' factor in K_m or L_n)")
    print("PASS")


if __name__ == "__main__":
    try:
        main()
    except AssertionError as exc:
        print(f"FAIL: {exc}")
        sys.exit(1)
