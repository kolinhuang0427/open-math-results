"""Independent zero-float verifier for Rampersad-Ravikumar-Santean-Shallit
(TR-20071222-1 / TCS 410 (2009):2431-2441, Theorem 2 & Section 7) sharpness proof
in targets/rampersad-2009-unique-catenation-sc/PROOF.md.

Written strictly from Definition 1 / Theorem 2 and PROOF.md without reading the
author's verify.py or scratch notes. Zero floating-point arithmetic.
"""

from __future__ import annotations

import ast
from collections import deque
from itertools import product
import sys
from typing import Callable, Dict, List, Sequence, Set, Tuple


def reachable_and_minimize(
    alpha: Sequence[str],
    start: object,
    delta: Callable[[object, str], object],
    is_final: Callable[[object], bool],
) -> Tuple[int, int, Dict[object, Tuple[str, ...]]]:
    """BFS reachable states + exact Moore partition-refinement minimization.

    Returns (num_reachable, num_minimal_states, shortest_word_map).
    """
    parent_word: Dict[object, Tuple[str, ...]] = {start: ()}
    q = deque([start])
    states: List[object] = [start]
    while q:
        s = q.popleft()
        w = parent_word[s]
        for ch in alpha:
            ns = delta(s, ch)
            if ns not in parent_word:
                parent_word[ns] = w + (ch,)
                q.append(ns)
                states.append(ns)

    # Moore partition refinement
    cls: Dict[object, int] = {s: (1 if is_final(s) else 0) for s in states}
    num_cls = len(set(cls.values()))
    while True:
        sig_to_id: Dict[Tuple[int, ...], int] = {}
        new_cls: Dict[object, int] = {}
        for s in states:
            sig = (cls[s],) + tuple(cls[delta(s, ch)] for ch in alpha)
            cid = sig_to_id.get(sig)
            if cid is None:
                cid = len(sig_to_id)
                sig_to_id[sig] = cid
            new_cls[s] = cid
        new_num = len(sig_to_id)
        if new_num == num_cls:
            break
        cls = new_cls
        num_cls = new_num
    return len(states), num_cls, parent_word


def run_dfa(start: object, delta: Callable[[object, str], object], word: Sequence[str]) -> object:
    s = start
    for ch in word:
        s = delta(s, ch)
    return s


def run_dfa_accepts(
    start: object,
    delta: Callable[[object, str], object],
    is_final: Callable[[object], bool],
    word: Sequence[str],
) -> bool:
    return is_final(run_dfa(start, delta, word))


def check_unique_cat_bruteforce(
    alpha: Sequence[str],
    d1: Callable[[int, str], int],
    F1: Set[int],
    d2: Callable[[int, str], int],
    F2: Set[int],
    c_start: object,
    c_delta: Callable[[object, str], object],
    c_final: Callable[[object], bool],
    max_len: int,
) -> int:
    """Verify L(C) == L(A1) o L(A2) directly from Definition 1 on all words <= max_len."""
    checked = 0
    for L in range(max_len + 1):
        for w in product(alpha, repeat=L):
            # Count factorizations w = u v with u in L1, v in L2
            cnt = 0
            for i in range(L + 1):
                if run_dfa_accepts(0, d1, lambda s: s in F1, w[:i]) and run_dfa_accepts(
                    0, d2, lambda s: s in F2, w[i:]
                ):
                    cnt += 1
                    if cnt >= 2:
                        break
            assert run_dfa_accepts(c_start, c_delta, c_final, w) == (cnt == 1), (
                f"Language mismatch on word {w}: cnt={cnt}"
            )
            checked += 1
    return checked


def make_product_dfa(
    m: int,
    F1: Set[int],
    n: int,
    F2: Set[int],
    d1: Callable[[int, str], int],
    d2: Callable[[int, str], int],
) -> Tuple[List[Tuple[int, Tuple[int, ...]]], Tuple[int, Tuple[int, ...]], Callable, Callable]:
    """Construct exact product-multiplicity DFA C per Section 1 of PROOF.md."""
    Q_C = [
        (p, v)
        for p in range(m)
        for v in product((0, 1, 2), repeat=n)
        if (p not in F1 or v[0] >= 1)
    ]
    assert len(Q_C) == m * (3 ** n) - len(F1) * (3 ** (n - 1))

    v0 = (1,) + (0,) * (n - 1) if 0 in F1 else (0,) * n
    q_C = (0, v0)

    def c_delta(state: Tuple[int, Tuple[int, ...]], ch: str) -> Tuple[int, Tuple[int, ...]]:
        p, v = state
        np = d1(p, ch)
        u = [0] * n
        for j in range(n):
            r = d2(j, ch)
            u[r] = min(2, u[r] + v[j])
        if np in F1:
            u[0] = min(2, u[0] + 1)
        return (np, tuple(u))

    def c_final(state: Tuple[int, Tuple[int, ...]]) -> bool:
        _, v = state
        return sum(v[r] for r in F2) == 1

    return Q_C, q_C, c_delta, c_final


def check_case1(m: int, k: int, n: int, bf_len: int = 0) -> int:
    assert m >= 2 and n >= 2 and 1 <= k <= m - 1
    F1 = set(range(m - k, m))
    F2 = {n - 1}
    alpha = ["a", "b", "c"] + [f"e{r}" for r in range(m - k + 1, m)]
    assert len(alpha) == k + 2

    def d1(p: int, ch: str) -> int:
        if ch == "a":
            return (p + 1) % m
        if ch.startswith("e"):
            r = int(ch[1:])
            return r if p == 0 else p
        return p

    def d2(j: int, ch: str) -> int:
        if ch == "b":
            return (j + 1) % n
        if ch == "c":
            return 1 if j == 0 else j
        return j

    # Minimality of A1 and A2
    r1, min1, _ = reachable_and_minimize(alpha, 0, d1, lambda s: s in F1)
    r2, min2, _ = reachable_and_minimize(alpha, 0, d2, lambda s: s in F2)
    assert r1 == m and min1 == m
    assert r2 == n and min2 == n

    Q_C, q_C, c_delta, c_final = make_product_dfa(m, F1, n, F2, d1, d2)
    expected_size = m * (3 ** n) - k * (3 ** (n - 1))
    assert len(Q_C) == expected_size

    # Verify constructive reachability words from Section 2.2
    w_plus = ("a",) * m if k == 1 else (f"e{m - 1}", "a")
    for p, v in Q_C:
        # Build (0, target)
        def reach_zero_vec(vec: Tuple[int, ...]) -> Tuple[str, ...]:
            parts: List[str] = []
            for idx in range(n - 1, -1, -1):
                for _ in range(vec[idx]):
                    parts.extend(w_plus)
                if idx > 0:
                    parts.append("b")
            return tuple(parts)

        if p not in F1:
            word = reach_zero_vec(v) + ("a",) * p
        else:
            vp = (v[0] - 1,) + v[1:]
            tail = ("a",) * (m - k) if p == m - k else (f"e{p}",)
            word = reach_zero_vec(vp) + tail
        assert run_dfa(q_C, c_delta, word) == (p, v), f"reach word failed for {(p, v)}"

    # Full Moore minimization check
    rc, minc, _ = reachable_and_minimize(alpha, q_C, c_delta, c_final)
    assert rc == expected_size and minc == expected_size

    # Verify constructive distinguishing words from Section 2.3 (all pairs for |Q_C| <= 120)
    if len(Q_C) <= 120:
        for i in range(len(Q_C)):
            p, v = Q_C[i]
            for j in range(i + 1, len(Q_C)):
                q, w = Q_C[j]
                if p != q:
                    # Find r with (p+r)%m in F1 and (q+r)%m not in F1 (or swapped)
                    r_found = None
                    for r in range(m):
                        if ((p + r) % m in F1) != ((q + r) % m in F1):
                            r_found = r
                            break
                    assert r_found is not None
                    s = (r_found - 1) % m
                    p_pr, q_pr = (p + s) % m, (q + s) % m
                    if (p_pr in F1) != (q_pr in F1):
                        dw = ("a",) * s + ("c",) + ("b",) * (n - 1)
                    else:
                        dw = ("a",) * s + ("c", "a") + ("b",) * (n - 1)
                else:
                    idx = next(t for t in range(n) if v[t] != w[t])
                    if 1 in (v[idx], w[idx]):
                        dw = ("b",) * ((n - 1 - idx) % n)
                    elif p in F1:
                        dw = ("b",) * (2 * n - 1 - idx)
                    else:
                        dw = ("b",) * ((-idx) % n) + ("a",) * (m - k - p) + ("b",) * (n - 1)
                assert run_dfa_accepts((p, v), c_delta, c_final, dw) != run_dfa_accepts(
                    (q, w), c_delta, c_final, dw
                ), f"dist word {dw} failed on {(p, v)} vs {(q, w)}"

    # Check alphabet lower bound necessity (Section 4.2)
    assert len(alpha) >= (k + (m - k) - 1) // (m - k)  # ceil(k/(m-k)) since 0 not in F1

    if bf_len > 0:
        return check_unique_cat_bruteforce(alpha, d1, F1, d2, F2, q_C, c_delta, c_final, bf_len)
    return 0


def check_case2(n: int, bf_len: int = 0) -> int:
    """Case 2: m = 1, k = 1, n >= 2, |Sigma| = n + 1."""
    assert n >= 2
    F1 = {0}
    F2 = {n - 1}
    alpha = ["a", "b"] + [f"f{r}" for r in range(1, n)]
    assert len(alpha) == n + 1

    def d1(p: int, ch: str) -> int:
        return 0

    def d2(j: int, ch: str) -> int:
        if ch == "b":
            return (j + 1) % n
        if ch.startswith("f"):
            r = int(ch[1:])
            return r if j == 0 else j
        return j

    r1, min1, _ = reachable_and_minimize(alpha, 0, d1, lambda s: s in F1)
    r2, min2, _ = reachable_and_minimize(alpha, 0, d2, lambda s: s in F2)
    assert r1 == 1 and min1 == 1 and r2 == n and min2 == n

    Q_C, q_C, c_delta, c_final = make_product_dfa(1, F1, n, F2, d1, d2)
    expected = 2 * (3 ** (n - 1))
    assert len(Q_C) == expected

    # Verify constructive reachability word f_1^{v_1} ... f_{n-1}^{v_{n-1}} a^{v_0 - 1}
    for _, v in Q_C:
        parts: List[str] = []
        for r in range(1, n):
            parts.extend([f"f{r}"] * v[r])
        parts.extend(["a"] * (v[0] - 1))
        assert run_dfa(q_C, c_delta, tuple(parts)) == (0, v)

    rc, minc, _ = reachable_and_minimize(alpha, q_C, c_delta, c_final)
    assert rc == expected and minc == expected

    # Verify constructive distinguishing words (Section 3)
    if len(Q_C) <= 170:
        for i in range(len(Q_C)):
            _, v = Q_C[i]
            for j in range(i + 1, len(Q_C)):
                _, w = Q_C[j]
                idx = next(t for t in range(n) if v[t] != w[t])
                if 1 in (v[idx], w[idx]):
                    dw = ("b",) * ((n - 1 - idx) % n)
                else:
                    dw = ("b",) * (2 * n - 1 - idx)
                assert run_dfa_accepts((0, v), c_delta, c_final, dw) != run_dfa_accepts(
                    (0, w), c_delta, c_final, dw
                )

    if bf_len > 0:
        return check_unique_cat_bruteforce(alpha, d1, F1, d2, F2, q_C, c_delta, c_final, bf_len)
    return 0


def check_n1(m: int, k: int, bf_len: int = 0) -> int:
    """Section 4.1: n = 1 boundary cases."""
    F2 = {0}
    if m == 1 and k == 1:
        alpha = ["a"]
        F1 = {0}
        _, q_C, c_delta, c_final = make_product_dfa(1, F1, 1, F2, lambda p, c: 0, lambda j, c: 0)
        rc, minc, _ = reachable_and_minimize(alpha, q_C, c_delta, c_final)
        assert minc == 2 == 1 * 3 - 1 * 1
        return check_unique_cat_bruteforce(alpha, lambda p, c: 0, F1, lambda j, c: 0, F2, q_C, c_delta, c_final, bf_len)

    assert m >= 2 and 1 <= k <= m - 1
    F1 = set(range(m - k, m))
    if k == 1:
        alpha = ["a"]

        def d1(p: int, ch: str) -> int:
            return (p + 1) % m
    else:
        alpha = (
            ["a"]
            + [f"e{r}" for r in range(m - k + 1, m)]
            + [f"d{r}" for r in range(1, m)]
        )
        assert len(alpha) == m + k - 1

        def d1(p: int, ch: str) -> int:
            if ch == "a":
                return (p + 1) % m
            if ch.startswith("e"):
                r = int(ch[1:])
                return r if p == 0 else p
            if ch.startswith("d"):
                r = int(ch[1:])
                return (m - k) if p == r else 0
            raise ValueError(ch)

    r1, min1, _ = reachable_and_minimize(alpha, 0, d1, lambda s: s in F1)
    assert r1 == m and min1 == m
    _, q_C, c_delta, c_final = make_product_dfa(m, F1, 1, F2, d1, lambda j, c: 0)
    _, minc, _ = reachable_and_minimize(alpha, q_C, c_delta, c_final)
    assert minc == 2 * m - k + 1 < 3 * m - k
    if bf_len > 0:
        return check_unique_cat_bruteforce(alpha, d1, F1, lambda j, c: 0, F2, q_C, c_delta, c_final, bf_len)
    return 0


def check_alpha_lb_tight_example() -> None:
    """Confirm no unary (|Sigma|=1) DFA pair with m=3, k=2, n=2, q0 not in F1 hits 3*9-2*3=21."""
    m, k, n = 3, 2, 2
    target = m * (3 ** n) - k * (3 ** (n - 1))  # 21
    alpha = ["a"]
    F1 = {1, 2}  # q0=0 not in F1 => LB is ceil(2/1) = 2 > 1
    best = 0
    for d1_tab in product(range(m), repeat=m):
        for d2_tab in product(range(n), repeat=n):
            for f2_mask in range(1, 1 << n):
                F2 = {j for j in range(n) if (f2_mask >> j) & 1}
                _, q_C, c_delta, c_final = make_product_dfa(
                    m, F1, n, F2, lambda p, c, t=d1_tab: t[p], lambda j, c, t=d2_tab: t[j]
                )
                _, minc, _ = reachable_and_minimize(alpha, q_C, c_delta, c_final)
                if minc > best:
                    best = minc
    assert best < target, f"unexpected unary hit {best} >= {target}"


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

    bf_total = 0
    c1_count = 0
    for m in range(2, 5):
        for k in range(1, m):
            for n in (2, 3):
                bf_len = 5 if (k == 1 and n == 2) else (4 if k == 1 else (3 if k == 2 and n == 2 else 0))
                bf_total += check_case1(m, k, n, bf_len=bf_len)
                c1_count += 1
    # Extra larger cases (k=1, m=3, n=4 -> 216; k=2, m=5, n=3 -> 117)
    check_case1(3, 1, 4, bf_len=0)
    check_case1(5, 2, 3, bf_len=0)
    check_case1(5, 4, 2, bf_len=0)
    c1_count += 3

    c2_count = 0
    for n in (2, 3, 4):
        bf_len = 4 if n == 2 else (3 if n == 3 else 0)
        bf_total += check_case2(n, bf_len=bf_len)
        c2_count += 1

    n1_count = 0
    bf_total += check_n1(1, 1, bf_len=6)
    n1_count += 1
    for m in range(2, 6):
        for k in range(1, m):
            bf_len = 8 if k == 1 else (2 if m <= 3 else 0)
            bf_total += check_n1(m, k, bf_len=bf_len)
            n1_count += 1

    check_alpha_lb_tight_example()

    print(
        f"PASS: zero-float check OK; "
        f"case1={c1_count} (incl. (3,1,4)=216, (5,2,3)=117, (5,4,2)=33), "
        f"case2={c2_count} (n=2..4), "
        f"n1_boundary={n1_count}, "
        f"bf_words_checked={bf_total}, "
        f"alpha_lb_unary_check=OK"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
