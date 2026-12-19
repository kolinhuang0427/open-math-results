"""Independent zero-float verifier for Rampersad-Ravikumar-Santean-Shallit
(TR-20071222-1 / TCS 410 (2009):2431-2441, p. 10 & Sec. 7 poly-operations
Conjecture) refutation in targets/rampersad-2009-poly-star-conjecture/PROOF.md.

Written strictly from TR-20071222-1 and PROOF.md without reading the author's
verify.py or scratch notes. Zero floating-point arithmetic.
"""

from __future__ import annotations

import ast
from collections import deque
from itertools import product
import sys
from typing import Callable, Dict, List, Sequence, Tuple


def U_bound(m: int, k: int) -> int:
    return (3 ** (m - 1)) + (k + 2) * (3 ** (m - k - 1)) - ((2 ** (m - 1)) + (2 ** (m - k - 1)) - 2)


def count_star_factorizations_capped2(
    m: int, delta: Callable[[int, str], int], F: set, word: Sequence[str]
) -> int:
    """Exact count (capped at 2) of factorizations of word into nonempty words of L(A)."""
    n = len(word)
    if n == 0:
        return 0
    dp = [0] * (n + 1)
    dp[0] = 1
    for i in range(n):
        if dp[i] == 0:
            continue
        st = 0
        for j in range(i, n):
            st = delta(st, word[j])
            if st in F:
                dp[j + 1] = min(2, dp[j + 1] + dp[i])
    return dp[n]


def build_poly_star_dfa(
    m: int, alpha: Sequence[str], delta_A: Callable[[int, str], int]
) -> Tuple[object, Callable, Callable, List[Tuple[int, ...]]]:
    """Build B^diamond on W U {init} with F = {m - 1} (0 not in F)."""
    assert m >= 2
    W = [
        v for v in product((0, 1, 2), repeat=m) if any(x != 0 for x in v) and v[0] >= v[m - 1]
    ]
    assert len(W) == 2 * (3 ** (m - 1)) - 1
    init = "INIT"

    def delta_B(state: object, ch: str) -> object:
        if state == init:
            p = delta_A(0, ch)
            nv = [0] * m
            nv[p] = 1
            if p == m - 1:
                nv[0] = min(2, nv[0] + 1)
            return tuple(nv)
        v = state
        nv = [0] * m
        for j in range(m):
            r = delta_A(j, ch)
            nv[r] = min(2, nv[r] + v[j])
        if nv[m - 1] > 0:
            nv[0] = min(2, nv[0] + nv[m - 1])
        return tuple(nv)

    def is_final(state: object) -> bool:
        return state != init and state[m - 1] == 2

    return init, delta_B, is_final, W


def run_dfa(start: object, delta: Callable, word: Sequence[str]) -> object:
    s = start
    for ch in word:
        s = delta(s, ch)
    return s


def reachable_and_minimize(
    alpha: Sequence[str], start: object, delta: Callable, is_final: Callable
) -> Tuple[int, int, List[object]]:
    seen = {start}
    q = deque([start])
    states: List[object] = [start]
    while q:
        s = q.popleft()
        for ch in alpha:
            ns = delta(s, ch)
            if ns not in seen:
                seen.add(ns)
                q.append(ns)
                states.append(ns)

    cls: Dict[object, int] = {s: (1 if is_final(s) else 0) for s in states}
    num_cls = len(set(cls.values()))
    while True:
        sig_id: Dict[Tuple[int, ...], int] = {}
        new_cls: Dict[object, int] = {}
        for s in states:
            sig = (cls[s],) + tuple(cls[delta(s, ch)] for ch in alpha)
            cid = sig_id.get(sig)
            if cid is None:
                cid = len(sig_id)
                sig_id[sig] = cid
            new_cls[s] = cid
        if len(sig_id) == num_cls:
            break
        cls = new_cls
        num_cls = len(sig_id)
    return len(states), num_cls, states


def make_Em(m: int) -> Tuple[List[str], Callable[[int, str], int]]:
    assert m >= 3
    alpha = (
        ["id", "c"]
        + [f"e0_{r}" for r in range(1, m)]
        + [f"em_{r}" for r in range(0, m - 1)]
    )
    assert len(alpha) == 2 * m

    def delta_A(st: int, ch: str) -> int:
        if ch == "id":
            return st
        if ch == "c":
            return (st + 1) % m
        if ch.startswith("e0_"):
            r = int(ch[3:])
            return r if st == 0 else st
        if ch.startswith("em_"):
            r = int(ch[3:])
            return r if st == m - 1 else st
        raise ValueError(ch)

    return alpha, delta_A


def check_m2_universal() -> int:
    """Verify (2,0) equiv (2,1) under ALL 4^2 = 16 transformations on {0,1}, plus witness sc=4."""
    alpha_all = [f"t{p}{q}" for p in (0, 1) for q in (0, 1)]
    assert len(alpha_all) == 4  # 2^2 = 4 functions on {0,1}!

    def d_all(st: int, ch: str) -> int:
        return int(ch[1]) if st == 0 else int(ch[2])

    init, dB, is_fin, W = build_poly_star_dfa(2, alpha_all, d_all)
    assert len(W) == 5
    # Verify init equiv e_0 and (2,0) equiv (2,1) on every transformation
    e0 = (1, 0)
    assert not is_fin(init) and not is_fin(e0)
    assert not is_fin((2, 0)) and not is_fin((2, 1))
    for ch in alpha_all:
        assert dB(init, ch) == dB(e0, ch)
        t0 = dB((2, 0), ch)
        t1 = dB((2, 1), ch)
        assert t0 == t1 or {t0, t1} == {(2, 0), (2, 1)}

    # Check the 2-letter witness achieving sc = 4 < 5 = U(2, 1)
    wit_alpha = ["a", "b"]

    def d_wit(st: int, ch: str) -> int:
        return (1 - st) if ch == "a" else st

    init_w, dB_w, fin_w, _ = build_poly_star_dfa(2, wit_alpha, d_wit)
    _, min_w, _ = reachable_and_minimize(wit_alpha, init_w, dB_w, fin_w)
    assert min_w == 4 < U_bound(2, 1)

    # Brute-force L(B^diamond) == L^diamond on all words <= 7
    bf = 0
    for L in range(8):
        for w in product(wit_alpha, repeat=L):
            acc = fin_w(run_dfa(init_w, dB_w, w))
            cnt = count_star_factorizations_capped2(2, d_wit, {1}, w)
            assert acc == (cnt == 2), f"m=2 mismatch on {w}"
            bf += 1
    return bf


def check_Em_constructive(m: int, dB: Callable, fin: Callable, W: List[Tuple[int, ...]]) -> None:
    e0 = (1,) + (0,) * (m - 1)
    # 1. Reachability (Section 2.1)
    for v in W:
        v0, vN, vm = v[0], v[1 : m - 1], v[m - 1]
        if (v0, vm) == (1, 0):
            word: List[str] = []
            for idx, val in enumerate(vN, start=1):
                for _ in range(val):
                    word.extend([f"e0_{m - 1}", f"em_{idx}"])
        elif (v0, vm) == (2, 0):
            word = []
            for idx, val in enumerate(vN, start=1):
                for _ in range(val):
                    word.extend([f"e0_{m - 1}", f"em_{idx}"])
            word.extend([f"e0_{m - 1}", "em_0"])
        elif (v0, vm) == (0, 0):
            r = next(idx for idx, val in enumerate(vN, start=1) if val >= 1)
            word = []
            for idx, val in enumerate(vN, start=1):
                cnt = val - 1 if idx == r else val
                for _ in range(cnt):
                    word.extend([f"e0_{m - 1}", f"em_{idx}"])
            word.append(f"e0_{r}")
        elif (v0, vm) == (1, 1):
            word = []
            for idx, val in enumerate(vN, start=1):
                for _ in range(val):
                    word.extend([f"e0_{m - 1}", f"em_{idx}"])
            word.append(f"e0_{m - 1}")
        elif (v0, vm) == (2, 1):
            word = []
            for idx, val in enumerate(vN, start=1):
                for _ in range(val):
                    word.extend([f"e0_{m - 1}", f"em_{idx}"])
            word.extend([f"e0_{m - 1}", "id"])
        elif (v0, vm) == (2, 2):
            word = []
            for idx, val in enumerate(vN, start=1):
                for _ in range(val):
                    word.extend([f"e0_{m - 1}", f"em_{idx}"])
            word.extend([f"e0_{m - 1}", "em_0", f"e0_{m - 1}"])
        else:
            raise AssertionError(f"unexpected (v0, vm) = {(v0, vm)}")
        assert run_dfa(e0, dB, tuple(word)) == v, f"reach failed m={m} v={v}"

    # 2. Pairwise distinguishability (Section 2.2) for m <= 4
    if len(W) <= 60:
        def subcase_2a(a: Tuple[int, ...], b: Tuple[int, ...]) -> Tuple[str, ...]:
            # assumes a[m-1] == 0, b[m-1] == 1
            if a[0] != b[0] and 2 in (a[0], b[0]):
                return ("em_1", f"e0_{m - 1}")
            if (a[0], b[0]) in ((0, 1), (1, 1)):
                return (f"e0_{m - 1}",)
            assert (a[0], b[0]) == (2, 2)
            return ("e0_1", f"e0_{m - 1}")

        for i in range(len(W)):
            v = W[i]
            for j_idx in range(i + 1, len(W)):
                w = W[j_idx]
                j = next(t for t in range(m) if v[t] != w[t])
                if 2 in (v[j], w[j]):
                    if j == m - 1:
                        dw: Tuple[str, ...] = ()
                    elif 1 <= j <= m - 2:
                        dw = ("c",) * (m - 1 - j)
                    else:
                        dw = ("em_1", f"e0_{m - 1}")
                else:
                    a, b = (v, w) if v[j] == 0 else (w, v)
                    if j == m - 1:
                        dw = subcase_2a(a, b)
                    elif 1 <= j <= m - 2:
                        pref = ("c",) * (m - 1 - j)
                        dw = pref + subcase_2a(run_dfa(a, dB, pref), run_dfa(b, dB, pref))
                    else:
                        if b[m - 1] == 1:
                            dw = subcase_2a(a, b)
                        else:
                            pref = (f"e0_{m - 1}",)
                            dw = pref + subcase_2a(run_dfa(a, dB, pref), run_dfa(b, dB, pref))
                assert fin(run_dfa(v, dB, dw)) != fin(run_dfa(w, dB, dw)), (
                    f"dist failed m={m} v={v} w={w} dw={dw}"
                )


def check_no_floats(path: str) -> None:
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"float literal at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"true division '/' at line {node.lineno}")


def main() -> int:
    check_no_floats(__file__)

    # 1. Exact algebraic check for m = 3..20
    for m in range(3, 21):
        ub_poly = 2 * (3 ** (m - 1)) - 1
        u_star = U_bound(m, 1)
        assert ub_poly - u_star == 3 * (2 ** (m - 2)) - 3 > 0

    # 2. m = 2 boundary
    bf_words = check_m2_universal()

    # 3. E_m for m = 3, 4, 5, 6 (sizes 17, 53, 161, 485)
    sizes = {}
    for m in (3, 4, 5, 6):
        alpha, dA = make_Em(m)
        rA, minA, _ = reachable_and_minimize(alpha, 0, dA, lambda s, mm=m: s == mm - 1)
        assert rA == m and minA == m

        init, dB, fin, W = build_poly_star_dfa(m, alpha, dA)
        e0 = (1,) + (0,) * (m - 1)
        rc, minc, _ = reachable_and_minimize(alpha, e0, dB, fin)
        expected = 2 * (3 ** (m - 1)) - 1
        assert rc == expected and minc == expected and minc > U_bound(m, 1)
        sizes[m] = (minc, U_bound(m, 1))

        # Check init equiv e0
        for ch in alpha:
            assert dB(init, ch) == dB(e0, ch)

        if m <= 5:
            check_Em_constructive(m, dB, fin, W)

        # Brute-force L(B^diamond) == L^diamond for m = 3 (all words <= 4 over 6 letters = 1,555 words)
        if m == 3:
            for L in range(5):
                for w in product(alpha, repeat=L):
                    acc = fin(run_dfa(init, dB, w))
                    cnt = count_star_factorizations_capped2(3, dA, {2}, w)
                    assert acc == (cnt == 2), f"m=3 mismatch on {w}: acc={acc}, cnt={cnt}"
                    bf_words += 1

    print(
        f"PASS: zero-float check OK; "
        f"m2_max=4<5(OK), "
        f"Em_sizes_vs_U={sizes}, "
        f"bf_words_checked={bf_words}, "
        f"constructive_words=m3..4(full)+m5(reach), "
        f"algebraic_gap_m3..20=OK"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
