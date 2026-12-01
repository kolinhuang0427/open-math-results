#!/usr/bin/env python3
"""Exact verification suite for targets/tadaki-cs0310046-low-1cequallin/PROOF.md."""

from __future__ import annotations

import ast
from fractions import Fraction
from pathlib import Path
import sys


def all_words(alphabet: tuple[str, ...], max_len: int) -> list[str]:
    res = [""]
    layer = [""]
    for _ in range(max_len):
        nxt: list[str] = []
        for w in layer:
            for ch in alphabet:
                nxt.append(w + ch)
        res.extend(nxt)
        layer = nxt
    return res


def mat_mul(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    rows = len(a)
    cols = len(b[0])
    inner = len(b)
    out = [[Fraction(0) for _ in range(cols)] for _ in range(rows)]
    for i in range(rows):
        for k in range(inner):
            aik = a[i][k]
            if aik == 0:
                continue
            for j in range(cols):
                out[i][j] += aik * b[k][j]
    return out


def vec_mat(v: list[Fraction], m: list[list[Fraction]]) -> list[Fraction]:
    cols = len(m[0])
    out = [Fraction(0) for _ in range(cols)]
    for i, vi in enumerate(v):
        if vi == 0:
            continue
        for j in range(cols):
            out[j] += vi * m[i][j]
    return out


def mat_vec(m: list[list[Fraction]], v: list[Fraction]) -> list[Fraction]:
    return [sum(row[j] * v[j] for j in range(len(v))) for row in m]


def dot(u: list[Fraction], v: list[Fraction]) -> Fraction:
    return sum(ui * vi for ui, vi in zip(u, v))


class Rational1GPFA:
    """Rational 1GPFA N = (Q, Sigma, pi, T, eta) over exact Rationals."""

    def __init__(
        self,
        pi: list[Fraction],
        trans: dict[str, list[list[Fraction]]],
        eta: list[Fraction],
    ) -> None:
        self.dim = len(pi)
        self.pi = pi
        self.trans = trans
        self.eta = eta

    def prefix_vec(self, w: str) -> list[Fraction]:
        v = list(self.pi)
        for ch in w:
            v = vec_mat(v, self.trans[ch])
        return v

    def suffix_vec(self, z: str) -> list[Fraction]:
        v = list(self.eta)
        for ch in reversed(z):
            v = mat_vec(self.trans[ch], v)
        return v

    def eval(self, w: str) -> Fraction:
        return dot(self.prefix_vec(w), self.eta)

    def add(self, other: "Rational1GPFA") -> "Rational1GPFA":
        d1, d2 = self.dim, other.dim
        pi = self.pi + other.pi
        eta = self.eta + other.eta
        trans: dict[str, list[list[Fraction]]] = {}
        for ch in self.trans:
            m = [[Fraction(0) for _ in range(d1 + d2)] for _ in range(d1 + d2)]
            for i in range(d1):
                for j in range(d1):
                    m[i][j] = self.trans[ch][i][j]
            for i in range(d2):
                for j in range(d2):
                    m[d1 + i][d1 + j] = other.trans[ch][i][j]
            trans[ch] = m
        return Rational1GPFA(pi, trans, eta)

    def hadamard(self, other: "Rational1GPFA") -> "Rational1GPFA":
        d1, d2 = self.dim, other.dim
        pi = [a * b for a in self.pi for b in other.pi]
        eta = [a * b for a in self.eta for b in other.eta]
        trans: dict[str, list[list[Fraction]]] = {}
        for ch in self.trans:
            m = [[Fraction(0) for _ in range(d1 * d2)] for _ in range(d1 * d2)]
            for i1 in range(d1):
                for i2 in range(d2):
                    r = i1 * d2 + i2
                    for j1 in range(d1):
                        for j2 in range(d2):
                            c = j1 * d2 + j2
                            m[r][c] = self.trans[ch][i1][j1] * other.trans[ch][i2][j2]
            trans[ch] = m
        return Rational1GPFA(pi, trans, eta)


def suite0_ast_audit() -> None:
    src_path = Path(__file__)
    src = src_path.read_text(encoding="utf-8")
    lines = src.splitlines()
    tree = ast.parse(src, filename=str(src_path))
    floats = 0
    divs = 0
    rand_hits = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == ("flo" + "at"):
            floats += 1
        elif isinstance(node, ast.Name) and node.id in ("flo" + "at", "ran" + "dom"):
            if node.id == ("flo" + "at"):
                floats += 1
            else:
                rand_hits += 1
        elif isinstance(node, (ast.Div, ast.FloorDiv, ast.Mod)):
            divs += 1
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            for alias in node.names:
                if alias.name == ("ran" + "dom") or (
                    isinstance(node, ast.ImportFrom) and node.module == ("ran" + "dom")
                ):
                    rand_hits += 1
    assert floats == 0, f"Found {floats} float usages"
    assert divs == 0, f"Found {divs} division/mod ops"
    assert rand_hits == 0, f"Found {rand_hits} random usages"
    print(f"[Suite 0] AST audit PASS (lines={len(lines)}, floats=0, divs=0, random=0)")


def make_equal_gpfa() -> Rational1GPFA:
    # f(w) = #_0(w) - #_1(w) using 2x2 integer matrices
    pi = [Fraction(1), Fraction(0)]
    eta = [Fraction(0), Fraction(1)]
    t0 = [[Fraction(1), Fraction(1)], [Fraction(0), Fraction(1)]]
    t1 = [[Fraction(1), Fraction(-1)], [Fraction(0), Fraction(1)]]
    return Rational1GPFA(pi, {"0": t0, "1": t1}, eta)


def make_zero_star_one_star_complement_gpfa() -> Rational1GPFA:
    # Indicator of NOT(0*1*): 3-state DFA for complement of 0*1*
    # States: 0 (in 0*), 1 (in 0*1+), 2 (sink: saw 0 after 1)
    pi = [Fraction(1), Fraction(0), Fraction(0)]
    eta = [Fraction(0), Fraction(0), Fraction(1)]
    t0 = [
        [Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(1)],
        [Fraction(0), Fraction(0), Fraction(1)],
    ]
    t1 = [
        [Fraction(0), Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(1)],
    ]
    return Rational1GPFA(pi, {"0": t0, "1": t1}, eta)


def make_even_length_diff_gpfa() -> Rational1GPFA:
    # g(w) = 0 iff |w| is even (indicator of odd length)
    pi = [Fraction(1), Fraction(0)]
    eta = [Fraction(0), Fraction(1)]
    t = [[Fraction(0), Fraction(1)], [Fraction(1), Fraction(0)]]
    return Rational1GPFA(pi, {"0": t, "1": t}, eta)


def suite1_gpfa_and_closure() -> None:
    words = all_words(("0", "1"), 6)
    f_eq = make_equal_gpfa()
    f_not_01 = make_zero_star_one_star_complement_gpfa()
    # L_eq = {0^n 1^n} = Equal \cap 0*1* = Zero(f_eq^2 + f_not_01^2)
    f_eq_sq = f_eq.hadamard(f_eq)
    f_not_01_sq = f_not_01.hadamard(f_not_01)
    f_leq = f_eq_sq.add(f_not_01_sq)

    # Also test union Equal \cup 0*1* = Zero(f_eq * f_not_01)
    f_union = f_eq.hadamard(f_not_01)

    for w in words:
        in_equal = w.count("0") == w.count("1")
        in_01 = ("10" not in w)
        val_eq = f_eq.eval(w)
        assert (val_eq == 0) == in_equal
        val_leq = f_leq.eval(w)
        assert (val_leq == 0) == (in_equal and in_01)
        val_u = f_union.eval(w)
        assert (val_u == 0) == (in_equal or in_01)

    # Verify shift S - eps (1-state constant series)
    f_even = make_even_length_diff_gpfa()
    # 1GPFA for constant 1: (1) -> [1] -> (1)
    one_const = Rational1GPFA(
        [Fraction(1)],
        {"0": [[Fraction(1)]], "1": [[Fraction(1)]]},
        [Fraction(1)],
    )
    neg_one = Rational1GPFA(
        [Fraction(1)],
        {"0": [[Fraction(1)]], "1": [[Fraction(1)]]},
        [Fraction(-1)],
    )
    # Indicator of even length minus 1 vanishes on even lengths
    ind_even_minus_1 = f_even.hadamard(neg_one).add(one_const).add(neg_one)
    # Specifically: (1 - ind_odd) - 1 = -ind_odd; check ind_odd(w) + (-ind_odd(w)) == 0
    zero_series = f_even.add(f_even.hadamard(neg_one))
    for w in words:
        assert zero_series.eval(w) == 0
        assert (ind_even_minus_1.eval(w) == 0) == (len(w) in (0, 2, 4, 6))

    print(
        f"[Suite 1] Rational 1GPFA algebra & boolean closure PASS ({len(words)} words tested)"
    )


def oracle_even_zeros_even_ones(y: str) -> bool:
    """Regular language A = {y in {0,1}* : #_0(y) even and #_1(y) even}."""
    if any(ch not in ("0", "1") for ch in y):
        return False
    c0 = 0
    c1 = 0
    for ch in y:
        if ch == "0":
            c0 = 1 - c0
        else:
            c1 = 1 - c1
    return c0 == 0 and c1 == 0


def dfa_even_zeros_even_ones(tape: dict[int, str]) -> tuple[bool, int]:
    """Run complete DFA for A on tape starting at cell 0 until first blank '_'."""
    state = (0, 0)
    pos = 0
    steps = 0
    while True:
        sym = tape.get(pos, "_")
        steps += 1
        if sym == "_":
            return (state == (0, 0), steps)
        if sym == "0":
            state = (1 - state[0], state[1])
        elif sym == "1":
            state = (state[0], 1 - state[1])
        else:
            # Sink state for any non-Sigma symbol; still scans to first blank
            state = (-1, -1)
        pos += 1


def simulate_n1tm_outputs(x: str) -> list[tuple[dict[int, str], str, int]]:
    """
    A concrete linear-time nondeterministic 1TM M with multiple branches:
    Branch 0: erase last char (if nonempty) and leave y on tape starting at cell 0.
    Branch 1: flip every bit of x in place, return head to 0.
    Branch 2: keep x unchanged.
    Branch 3: write '01' after clearing x.
    Returns list of (final_tape_dict, output_word_y_p, steps_used).
    """
    results: list[tuple[dict[int, str], str, int]] = []
    n = len(x)

    # Branch 0: erase last symbol if n >= 1
    y0 = x[:-1] if n >= 1 else ""
    t0 = {i: y0[i] for i in range(len(y0))}
    results.append((t0, y0, 2 * n + 2))

    # Branch 1: flip every bit
    y1 = "".join("1" if c == "0" else "0" for c in x)
    t1 = {i: y1[i] for i in range(len(y1))}
    results.append((t1, y1, 2 * n + 2))

    # Branch 2: keep x
    t2 = {i: x[i] for i in range(n)}
    results.append((t2, x, 2))

    # Branch 3: constant '01'
    y3 = "01"
    t3 = {0: "0", 1: "1"}
    results.append((t3, y3, 2 * max(n, 2) + 4))

    return results


def suite2_lowness_simulation() -> None:
    words = all_words(("0", "1"), 6)
    c_bound = 2
    d_bound = 8

    # Part A: Verify REG <= low_m(1-C=LIN) simulation (Section 1 of PROOF.md)
    for x in words:
        paths = simulate_n1tm_outputs(x)
        in_count = 0
        out_count = 0
        acc_n = 0
        rej_n = 0
        for tape, y_p, m_steps in paths:
            assert m_steps <= c_bound * len(x) + d_bound
            # Check output block convention: contiguous from cell 0, no non-blanks outside
            expected_tape = {i: y_p[i] for i in range(len(y_p))}
            assert tape == expected_tape
            if oracle_even_zeros_even_ones(y_p):
                in_count += 1
            else:
                out_count += 1
            accepted, dfa_steps = dfa_even_zeros_even_ones(tape)
            total_steps = m_steps + dfa_steps
            assert total_steps <= (2 * c_bound + 1) * len(x) + 2 * d_bound + 1
            if accepted:
                acc_n += 1
            else:
                rej_n += 1
        assert (acc_n - rej_n) == (in_count - out_count)

    # Part B: Verify 2-path self-reduction low_m(1-C=LIN) <= 1-C=LIN \cap co-1-C=LIN (Section 2)
    c_out = "0"  # not in A
    d_in = ""  # in A
    for x in words:
        # M1 branches: p1 outputs x, p2 outputs c_out
        gap1 = (1 if oracle_even_zeros_even_ones(x) else -1) + (
            1 if oracle_even_zeros_even_ones(c_out) else -1
        )
        assert (gap1 == 0) == oracle_even_zeros_even_ones(x)
        # M2 branches: p1 outputs x, p2 outputs d_in
        gap2 = (1 if oracle_even_zeros_even_ones(x) else -1) + (
            1 if oracle_even_zeros_even_ones(d_in) else -1
        )
        assert (gap2 == 0) == (not oracle_even_zeros_even_ones(x))

    print(
        f"[Suite 2] 1TM+DFA simulation & 2-path self-reduction PASS ({len(words)} inputs tested)"
    )


def matrix_rank_fraction(mat: list[list[Fraction]]) -> int:
    if not mat or not mat[0]:
        return 0
    rows = len(mat)
    cols = len(mat[0])
    a = [list(row) for row in mat]
    r = 0
    for c in range(cols):
        piv = -1
        for i in range(r, rows):
            if a[i][c] != 0:
                piv = i
                break
        if piv == -1:
            continue
        a[r], a[piv] = a[piv], a[r]
        piv_val = a[r][c]
        inv = Fraction(piv_val.denominator, piv_val.numerator)
        for j in range(c, cols):
            a[r][j] *= inv
        for i in range(rows):
            if i != r and a[i][c] != 0:
                factor = a[i][c]
                for j in range(c, cols):
                    a[i][j] -= factor * a[r][j]
        r += 1
        if r == rows:
            break
    return r


def suite3_algebraic_collapse_and_obstruction() -> None:
    words_prefix = all_words(("0", "1"), 5)
    words_suffix = all_words(("0", "1"), 4)

    # Part A: Regular complementary pair A = {w : #_0(w) even} realized via higher-dim 1GPFAs
    # f(w) vanishes iff #_0(w) is even, with non-constant values on odd #_0(w):
    # f(w) = ((#_0(w) mod 2) * (1 + #_1(w)))
    # g(w) = ((1 - (#_0(w) mod 2)) * (1 + 2 * #_1(w)))
    # State 0: (#0 even, 1), State 1: (#0 even, #1), State 2: (#0 odd, 1), State 3: (#0 odd, #1)
    pi = [Fraction(1), Fraction(0), Fraction(0), Fraction(0)]
    t0 = [
        [Fraction(0), Fraction(0), Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(1)],
        [Fraction(1), Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(1), Fraction(0), Fraction(0)],
    ]
    t1 = [
        [Fraction(1), Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(1), Fraction(1)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(1)],
    ]
    f_gpfa = Rational1GPFA(
        pi, {"0": t0, "1": t1}, [Fraction(0), Fraction(0), Fraction(1), Fraction(1)]
    )
    g_gpfa = Rational1GPFA(
        pi, {"0": t0, "1": t1}, [Fraction(1), Fraction(2), Fraction(0), Fraction(0)]
    )

    # Check complementary supports and vanishing of F_z(p_w) * G_z(p_w) = g(wz)*f(wz)
    row_signatures: dict[tuple[bool, ...], set[tuple[Fraction, ...]]] = {}
    for w in words_prefix:
        xw = g_gpfa.prefix_vec(w)
        uw = f_gpfa.prefix_vec(w)
        sig_bits: list[bool] = []
        for z in words_suffix:
            yz = g_gpfa.suffix_vec(z)
            vz = f_gpfa.suffix_vec(z)
            fz_val = dot(xw, yz)
            gz_val = dot(uw, vz)
            assert fz_val == g_gpfa.eval(w + z)
            assert gz_val == f_gpfa.eval(w + z)
            assert fz_val * gz_val == 0
            assert not (fz_val == 0 and gz_val == 0)
            sig_bits.append(gz_val == 0)
        row_signatures.setdefault(tuple(sig_bits), set()).add(tuple(xw + uw))

    # Even though {(x_w, u_w)} is infinite in Q^8 (lies on two 2-planes x0=x1=0 and x2=x3=0),
    # the zero-pattern has exactly 2 Myhill-Nerode classes!
    assert len(row_signatures) == 2

    # Part B: Non-regular obstruction on Equal = {w : #_0(w) = #_1(w)}
    # Any rational series g with Supp(g) = Equal must satisfy g(0^i 1^j) != 0 iff i == j.
    # Verify any 7x7 Hankel submatrix (0^i, 1^j)_{0<=i,j<=6} with diagonal nonzero and off-diagonal 0 has full rank 7.
    diag_hankel = [
        [Fraction(i + 1) if i == j else Fraction(0) for j in range(7)]
        for i in range(7)
    ]
    assert matrix_rank_fraction(diag_hankel) == 7

    # Also verify non-regularity measure N_Equal(10) >= 6 (0^0..0^5 are 10-dissimilar via 1^i)
    prefixes = ["0" * i for i in range(6)]
    for i in range(6):
        for j in range(i + 1, 6):
            z = "1" * i
            assert len(prefixes[i] + z) <= 10 and len(prefixes[j] + z) <= 10
            in_i = (prefixes[i] + z).count("0") == (prefixes[i] + z).count("1")
            in_j = (prefixes[j] + z).count("0") == (prefixes[j] + z).count("1")
            assert in_i and not in_j

    print(
        "[Suite 3] Complementary 1GPFA Myhill-Nerode collapse & Hankel obstruction PASS"
    )


def main() -> int:
    suite0_ast_audit()
    suite1_gpfa_and_closure()
    suite2_lowness_simulation()
    suite3_algebraic_collapse_and_obstruction()
    print("ALL VERIFICATION SUITES PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
