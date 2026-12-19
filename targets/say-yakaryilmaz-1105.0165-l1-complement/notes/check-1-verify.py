"""Independent from-scratch exact-arithmetic verifier for Say & Yakaryilmaz
(arXiv:1105.0165v2 §3 Open Problem 1): Complement of L_1 is context-free,
and L_1 admits an 18-state simple rtP1CA with negative one-sided error 3/4.

Written directly from QFA_Counter_-_Say_Yakaryilmaz_-_2011_-_Arxiv.tex and
PROOF.md without reading verify.py. Strictly zero float / zero true division.
"""

from __future__ import annotations

import itertools
from fractions import Fraction
from typing import Dict, List, Sequence, Tuple


ALPHABET = ("a", "b", "0", "1", "2", "3", "4", "5")
SIG_A = {"a", "0", "1", "2"}
SIG_B = {"b", "3", "4", "5"}


def in_La(w: str) -> int:
    """Return 1 if L_{a,1}, 2 if L_{a,2}, 3 if L_{a,3}."""
    ha = "".join(ch for ch in w if ch in SIG_A)
    if ha.count("a") != 1:
        return 3
    x, y = ha.split("a")
    if not all(ch in "01" for ch in x) or not all(ch == "2" for ch in y):
        return 3
    d = x.count("0") - x.count("1")
    if d == 0:
        return 1
    if len(y) >= 1 and d == len(y):
        return 2
    return 3


def in_Lb(w: str) -> int:
    wb = w.translate(str.maketrans("012a345b", "345b012a"))
    return in_La(wb)


def in_L1(w: str) -> bool:
    a = in_La(w)
    b = in_Lb(w)
    return (a == 1 and b == 2) or (a == 2 and b == 1)


def in_C1(w: str) -> bool:
    return (w.count("0") - w.count("1")) + (w.count("3") - w.count("4")) == 0


def in_C2(w: str) -> bool:
    c2 = w.count("2")
    c5 = w.count("5")
    return c2 >= 1 and c5 >= 1 and (w.count("0") - w.count("1") - c2) + (w.count("3") - w.count("4") - c5) == 0


def run_Ma3(w: str) -> bool:
    """Literal 7-state simple rtD1CA M_{a,3} (only uses theta in {0, !=0})."""
    # Working states: Ba, A0, A2, Ma, Fa; end states: acc, rej
    q = "Ba"
    k = 0
    # Simplicity table D_c(q', sigma)
    def dc(qp: str, sym: str) -> int:
        if qp == "Ba" and sym == "0": return 1
        if qp == "Ba" and sym == "1": return -1
        if qp == "A2" and sym == "2": return -1
        return 0
    # On ¢: stay in Ba, c = 0
    for ch in w:
        th0 = (k == 0)
        if q == "Ba":
            if ch in ("0", "1"): qp = "Ba"
            elif ch == "2": qp = "Fa"
            elif ch == "a": qp = "Ma" if th0 else "A0"
            else: qp = "Ba"
        elif q in ("A0", "A2"):
            if ch == "2": qp = "A2"
            elif ch in ("0", "1", "a"): qp = "Fa"
            else: qp = q
        elif q == "Ma":
            if ch == "2": qp = "Ma"
            elif ch in ("0", "1", "a"): qp = "Fa"
            else: qp = "Ma"
        else:
            qp = "Fa"
        k += dc(qp, ch)
        q = qp
    # On $
    th0 = (k == 0)
    if q in ("Ba", "Fa", "A0") or (q == "A2" and not th0):
        return True
    return False


def run_Mb3(w: str) -> bool:
    return run_Ma3(w.translate(str.maketrans("012a345b", "345b012a")))


def run_MC1(w: str) -> bool:
    k = 0
    for ch in w:
        if ch in ("0", "3"): k += 1
        elif ch in ("1", "4"): k -= 1
    return k == 0


def run_MC2(w: str) -> bool:
    u, v, k = 0, 0, 0
    for ch in w:
        if ch == "2": u = 1
        if ch == "5": v = 1
        if ch in ("0", "3"): k += 1
        elif ch in ("1", "2", "4", "5"): k -= 1
    return (u == 1 and v == 1 and k == 0)


def run_dpda_sim(machine_fn_name: str, w: str) -> bool:
    """Explicit nonnegative-stack DPDA simulation storing sgn in {-1, 0, +1} and |k| as stack height."""
    # Test on M_{a,3}, M_{C1}, M_{C2} using explicit stack list ['Z0', 'X', ...]
    stack = ["Z0"]
    sgn = 0

    def step_counter(delta: int) -> None:
        nonlocal sgn
        if delta == 0:
            return
        if sgn == 0:
            stack.append("X")
            sgn = delta
        elif sgn == delta:
            stack.append("X")
        else:
            assert stack[-1] == "X"
            stack.pop()
            if stack[-1] == "Z0":
                sgn = 0

    if machine_fn_name == "Ma3":
        q = "Ba"
        for ch in w:
            if q == "Ba":
                if ch == "0": qp = "Ba"; d = 1
                elif ch == "1": qp = "Ba"; d = -1
                elif ch == "2": qp = "Fa"; d = 0
                elif ch == "a": qp = "Ma" if sgn == 0 else "A0"; d = 0
                else: qp = "Ba"; d = 0
            elif q in ("A0", "A2"):
                if ch == "2": qp = "A2"; d = -1
                elif ch in ("0", "1", "a"): qp = "Fa"; d = 0
                else: qp = q; d = 0
            elif q == "Ma":
                if ch == "2": qp = "Ma"; d = 0
                elif ch in ("0", "1", "a"): qp = "Fa"; d = 0
                else: qp = "Ma"; d = 0
            else:
                qp = "Fa"; d = 0
            step_counter(d)
            q = qp
        assert len(stack) >= 1 and stack[0] == "Z0"
        return q in ("Ba", "Fa", "A0") or (q == "A2" and sgn != 0)
    if machine_fn_name == "C1":
        for ch in w:
            if ch in ("0", "3"): step_counter(1)
            elif ch in ("1", "4"): step_counter(-1)
        return sgn == 0
    if machine_fn_name == "C2":
        u, v = 0, 0
        for ch in w:
            if ch == "2": u = 1
            if ch == "5": v = 1
            if ch in ("0", "3"): step_counter(1)
            elif ch in ("1", "2", "4", "5"): step_counter(-1)
        return u == 1 and v == 1 and sgn == 0
    raise AssertionError(machine_fn_name)


def prob_accept_L1(w: str) -> Fraction:
    rej_branches = int(run_Ma3(w)) + int(run_Mb3(w)) + int(run_MC1(w)) + int(run_MC2(w))
    return Fraction(4 - rej_branches, 4)


def main() -> None:
    print("Running check-1 independent verifier for Say-Yakaryilmaz (arXiv:1105.0165v2)...")
    # 1. Exhaustive check over ALL strings of length 0..6 (299,593 strings!) — wait: 8^6 = 262,144, fast!
    total = 0
    l1_cnt = 0
    for L in range(7):
        for tup in itertools.product(ALPHABET, repeat=L):
            w = "".join(tup)
            in1 = in_L1(w)
            ma = run_Ma3(w)
            mb = run_Mb3(w)
            c1 = run_MC1(w)
            c2 = run_MC2(w)
            assert ma == (in_La(w) == 3), w
            assert mb == (in_Lb(w) == 3), w
            assert c1 == in_C1(w), w
            assert c2 == in_C2(w), w
            assert (not in1) == (ma or mb or c1 or c2), w
            p_acc = prob_accept_L1(w)
            if in1:
                assert p_acc == 1
                l1_cnt += 1
            else:
                assert p_acc <= Fraction(3, 4)
            if L <= 4:
                assert run_dpda_sim("Ma3", w) == ma
                assert run_dpda_sim("C1", w) == c1
                assert run_dpda_sim("C2", w) == c2
            total += 1
    assert total == 299593 and l1_cnt == 196, (total, l1_cnt)

    # 2. Targeted longer edge cases & exact 3/4 error witnesses
    for w in ("0a34b", "01a3b", "01a34b", "0a23b5"):
        assert not in_L1(w) and prob_accept_L1(w) == Fraction(3, 4), w
    for w in ("a3b5", "0a2b", "001a2334b5", "0301a24b5", "00a223344b", "000a22234b", "10a3b5"):
        ma, mb, c1, c2 = run_Ma3(w), run_Mb3(w), run_MC1(w), run_MC2(w)
        assert (not in_L1(w)) == (ma or mb or c1 or c2), w
        assert run_dpda_sim("Ma3", w) == ma
        assert run_dpda_sim("C1", w) == c1
        assert run_dpda_sim("C2", w) == c2
    print(f"  [OK] Exact decomposition, simple rtD1CA, DPDA (len<=4), and rtP1CA verified ({total} strings, {l1_cnt} in L1, 4 tight 3/4 witnesses)")
    print("PASS")


if __name__ == "__main__":
    main()
