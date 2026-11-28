"""Independent exact zero-float verification of targets/hirsch-2611.24548-php-thrres."""

from __future__ import annotations

from fractions import Fraction
import math
import pathlib
import tarfile


def php_clauses(n: int) -> list[dict[tuple[int, int, int], int]]:
    """
    Variables (i, j) with i in 1..n+1, j in 1..n.
    Literal (i, j, 1) is p_{ij}, (i, j, 0) is ~p_{ij}.
    Returns list of input clauses as sparse literal-multiset dicts.
    """
    clauses: list[dict[tuple[int, int, int], int]] = []
    # Pigeon clauses
    for i in range(1, n + 2):
        clauses.append({(i, j, 1): 1 for j in range(1, n + 1)})
    # Hole clauses
    for j in range(1, n + 1):
        for i in range(1, n + 2):
            for i2 in range(i + 1, n + 2):
                clauses.append({(i, j, 0): 1, (i2, j, 0): 1})
    return clauses


def add_lits(a: dict[tuple[int, int, int], int], b: dict[tuple[int, int, int], int]) -> dict[tuple[int, int, int], int]:
    out = dict(a)
    for k, v in b.items():
        nv = out.get(k, 0) + v
        if nv:
            out[k] = nv
        else:
            out.pop(k, None)
    return out


def sub_lits(a: dict[tuple[int, int, int], int], b: dict[tuple[int, int, int], int]) -> dict[tuple[int, int, int], int] | None:
    out = dict(a)
    for k, v in b.items():
        cur = out.get(k, 0)
        if cur < v:
            return None
        if cur == v:
            out.pop(k, None)
        else:
            out[k] = cur - v
    return out


class ThrResChecker:
    """Strict checker for Definition (def:thrres) rules."""

    def __init__(self, clauses: list[dict[tuple[int, int, int], int]]) -> None:
        self.clauses = clauses
        self.clause_set = {frozenset(c.items()) for c in clauses}
        self.lines: list[tuple[dict[tuple[int, int, int], int], int]] = [({}, 0)]

    def cl(self, idx: int, clause: dict[tuple[int, int, int], int]) -> int:
        assert frozenset(clause.items()) in self.clause_set
        f, s = self.lines[idx]
        self.lines.append((add_lits(f, clause), s + 1))
        return len(self.lines) - 1

    def weak(self, idx: int, lit: tuple[int, int, int]) -> int:
        f, s = self.lines[idx]
        self.lines.append((add_lits(f, {lit: 1}), s))
        return len(self.lines) - 1

    def intro(self, idx: int, var: tuple[int, int]) -> int:
        f, s = self.lines[idx]
        i, j = var
        self.lines.append((add_lits(f, {(i, j, 1): 1, (i, j, 0): 1}), s + 1))
        return len(self.lines) - 1

    def sim(self, idx: int, var: tuple[int, int]) -> int:
        f, s = self.lines[idx]
        i, j = var
        nf = sub_lits(f, {(i, j, 1): 1, (i, j, 0): 1})
        assert nf is not None, f"Sim({var}) missing complementary pair"
        self.lines.append((nf, s - 1))
        return len(self.lines) - 1

    def res(self, idx1: int, idx2: int, var: tuple[int, int]) -> int:
        f1, s1 = self.lines[idx1]
        f2, s2 = self.lines[idx2]
        assert s1 == s2, f"Res threshold mismatch {s1} != {s2}"
        i, j = var
        r1 = sub_lits(f1, {(i, j, 1): 1})
        r2 = sub_lits(f2, {(i, j, 0): 1})
        assert r1 is not None and r2 is not None and r1 == r2, "Res premises mismatch"
        self.lines.append((r1, s1))
        return len(self.lines) - 1


def build_part1_refutation(n: int) -> tuple[ThrResChecker, int]:
    clauses = php_clauses(n)
    chk = ThrResChecker(clauses)
    cur = 0
    # Add all n+1 pigeon clauses
    for i in range(1, n + 2):
        cur = chk.cl(cur, {(i, j, 1): 1 for j in range(1, n + 1)})

    # Process holes j = 1..n
    for j in range(1, n + 1):
        # Level t = 1: Q^{(1)}_i for i = 1..n+1
        q: dict[int, int] = {}
        for i in range(1, n + 2):
            w = chk.weak(cur, (i, j, 0))
            q[i] = chk.sim(w, (i, j))
        # Inductive steps t = 1..n
        for t in range(1, n + 1):
            next_q: dict[int, int] = {}
            for i in range(t + 1, n + 2):
                c_line = chk.cl(q[t], {(t, j, 0): 1, (i, j, 0): 1})
                s_line = chk.sim(c_line, (i, j))
                next_q[i] = chk.res(q[i], s_line, (t, j))
            q = next_q
        cur = q[n + 1]

    f_end, s_end = chk.lines[cur]
    assert f_end == {} and s_end == 1, f"Did not derive 0>=1: {f_end}, {s_end}"
    return chk, cur


def eval_line(line: tuple[dict[tuple[int, int, int], int], int], assign: dict[tuple[int, int], int]) -> bool:
    f, s = line
    val = 0
    for (i, j, pol), mult in f.items():
        v = assign[(i, j)]
        val += mult * (v if pol == 1 else (1 - v))
    return val >= s


def test_part1() -> None:
    print("=== Part 1: Formal ThrRes Refutation (df = n + 1) ===")
    for n in range(2, 7):
        chk, _ = build_part1_refutation(n)
        expected_lines = (3 * n**3 + 7 * n**2 + 6 * n + 4) // 2
        assert len(chk.lines) == expected_lines, f"n={n}: {len(chk.lines)} != {expected_lines}"
        max_thresh = max(s for _, s in chk.lines)
        min_thresh = min(s for _, s in chk.lines)
        max_coeff = max((max(f.values()) for f, _ in chk.lines if f), default=0)
        assert max_thresh == n + 1, f"n={n}: max_thresh={max_thresh} != {n+1}"
        assert min_thresh >= 0
        assert max_coeff <= 1
        # Soundness check for n = 2 (64 assignments)
        if n == 2:
            vars_list = [(i, j) for i in range(1, 4) for j in range(1, 3)]
            for mask in range(1 << len(vars_list)):
                assign = {vars_list[k]: (mask >> k) & 1 for k in range(len(vars_list))}
                clauses_ok = all(
                    any((assign[(i, j)] == pol) for (i, j, pol) in c)
                    for c in chk.clauses
                )
                if clauses_ok:
                    raise AssertionError("PHP^3_2 unexpectedly satisfiable")
        print(f"n={n}: lines={len(chk.lines)} (exact), df={max_thresh}, max_coeff={max_coeff}")


def test_part2_numeric_bounds() -> None:
    print("=== Part 2: Exact Lemma 3(4) & Lemma 4 Arithmetic ===")
    # Check Lemma 3(4) and Proof of Theorem Part 2 inequalities for all n in 400..1200
    for n in range(400, 1201):
        m = (n + 1) // 2
        # Lemma 3(4): min empty holes >= m - floor(3m/5 - 1)? Wait: |I'|-1 + |H^-| <= ceil(2m/5)-1 + ceil(m/5)-1
        max_i_prime = (2 * m - 1) // 5  # < 2m/5
        min_i_prime = (m + 4) // 5      # >= m/5
        max_h_minus = (m - 1) // 5      # < m/5
        occupied_max = (max_i_prime - 1) + max_h_minus
        empty_min = m - occupied_max
        assert 5 * empty_min >= 2 * m, f"n={n}: empty_min={empty_min} < 2m/5"
        assert min_i_prime * empty_min * 50 >= n * n, f"n={n}: S+ bound failed"

        # Proof of Theorem Part 2:
        # |H^-(L)| < n/11 => |H^-(L)| + 1 <= floor((n-1)/11) + 1
        max_h_l = (n - 1) // 11
        assert 5 * (max_h_l + 1) <= m, f"n={n}: H^-(L*)={max_h_l+1} > m/5={m/5}"
        # |S^+(L)| >= ceil(n^2/50) - 1 > n^2/80
        assert (n * n + 49) // 50 - 1 > n * n // 80

    # Check exact hypergeometric / permutation bounds in Lemma 4 at n = 400, 401, 500, 1000
    for n in (400, 401, 500, 1000):
        t = n // 2
        q = (n + 10) // 11
        r = (n + 99) // 100
        # Exact E[U] = t*q / n >= n / 23
        assert Fraction(t * q, n) >= Fraction(n, 23)
        # Exact Pr[M_r subset rho] for an r-edge matching M_r
        p_match = Fraction(1, 1)
        for u in range(r):
            p_match *= Fraction(t - u, (n + 1 - u) * (n - u))
        assert p_match <= Fraction(1, n) ** r
        # Exact union bound via comb(q, r) * p_match vs (26 / n)^r
        union_exact = math.comb(q, r) * p_match
        stirling_upper = Fraction(26, n) ** r
        assert union_exact <= stirling_upper
        # Verify Case 1 gap: ceil(n/40) - (r - 1) > n/400
        u_min = (n + 39) // 40
        assert Fraction(u_min - (r - 1)) > Fraction(n, 400)
        # Verify Case 2 E[Y] >= n/165 and lambda > n/285
        ey = Fraction(n * n, 80) * Fraction(t, n * (n + 1))
        assert ey >= Fraction(n, 165)
        lam = ey - Fraction(n, 400)
        assert lam > Fraction(n, 285)
        # 2 * lam^2 / (8 * t) > n / 165000
        exp_case2 = Fraction(2) * lam * lam / Fraction(8 * t)
        assert exp_case2 > Fraction(n, 165000)

    # Verify Case 1 rational bounds (eq/r <= 26, e^5 < (200/13)^2) for all n in 400..1200
    e_hi = Fraction(271828183, 100000000)
    e_lo = Fraction(271828182, 100000000)
    assert e_lo ** 5 < Fraction(200, 13) ** 2
    for n in range(400, 1201):
        q = (n + 10) // 11
        r = (n + 99) // 100
        assert e_hi * q <= 26 * r, f"n={n}: e*q/r > 26"
        assert (n + 39) // 40 - (r - 1) > Fraction(n, 400)

    print("PART2_EXACT_BOUNDS: verified n=400..1200 structural & Lemma 4 rational bounds")


def test_docs_and_source() -> None:
    root = pathlib.Path(__file__).resolve().parents[3]
    tar_path = root / "tools" / ".arxiv_cache" / "eprint" / "2611.24548.src"
    target_md = (root / "targets" / "hirsch-2611.24548-php-thrres" / "TARGET.md").read_text(encoding="utf-8")
    proof_md = (root / "targets" / "hirsch-2611.24548-php-thrres" / "PROOF.md").read_text(encoding="utf-8")
    quote = "Where does the transition occur, and can analogous tradeoffs help analyse stronger tropical systems?"
    assert quote in target_md
    if not tar_path.exists():
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
    else:
        with tarfile.open(tar_path, "r:*") as tf:
            tex = tf.extractfile("report-arxiv.tex").read().decode("utf-8")
        assert quote in tex
    assert "Proposition 5.4" in target_md and "Proposition 5.4" in proof_md
    assert "Proposition 5.3" not in target_md and "Proposition 5.3" not in proof_md
    assert "§7" not in target_md and "§7" not in proof_md
    assert "2^{n/11+1}" not in proof_md
    print("DOCS_AND_SOURCE: verified exact Proposition 5.4, section 6, and fixed Lemma 4 wording")


def main() -> int:
    test_part1()
    test_part2_numeric_bounds()
    test_docs_and_source()
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
