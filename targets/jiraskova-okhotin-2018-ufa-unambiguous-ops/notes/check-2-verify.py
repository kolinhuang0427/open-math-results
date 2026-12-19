"""Independent zero-float verifier for jiraskova-okhotin-2018-ufa-unambiguous-ops.

Written strictly from:
  - Jiraskova & Okhotin, hal-01905641v1 (26 Oct 2018):
    hal2018.txt L140-143 (NFA/UFA model), Table 1 (L640-709), Sec 6 (L717-721)
  - targets/jiraskova-okhotin-2018-ufa-unambiguous-ops/PROOF.md

Does NOT read, import, or consult verify.py.
Uses exact integer / Fraction arithmetic only (zero floating point).
"""

from fractions import Fraction
from itertools import product


# ---------------------------------------------------------------------------
# Exact NFA / UFA engine & trim check
# ---------------------------------------------------------------------------

class NFA:
    def __init__(self, sigma, Q, Q0, delta, F):
        self.sigma = tuple(sigma)
        self.Q = frozenset(Q)
        self.Q0 = frozenset(Q0)
        self.F = frozenset(F)
        # delta: dict (q, a) -> frozenset of next states
        self.delta = {
            (q, a): frozenset(delta.get((q, a), ()))
            for q in self.Q
            for a in self.sigma
        }
        assert self.Q0 <= self.Q
        assert self.F <= self.Q

    def count_accepting_runs(self, word):
        """Exact integer count of accepting computations on word."""
        dp = {q: (1 if q in self.Q0 else 0) for q in self.Q}
        for a in word:
            nxt = {q: 0 for q in self.Q}
            for q, cnt in dp.items():
                if cnt:
                    for r in self.delta[(q, a)]:
                        nxt[r] += cnt
            dp = nxt
        return sum(dp[q] for q in self.F)

    def is_trim(self):
        # Accessible from Q0
        acc = set(self.Q0)
        stack = list(self.Q0)
        while stack:
            q = stack.pop()
            for a in self.sigma:
                for r in self.delta[(q, a)]:
                    if r not in acc:
                        acc.add(r)
                        stack.append(r)
        if acc != self.Q:
            return False
        # Coaccessible to F
        rev = {q: set() for q in self.Q}
        for (q, a), rs in self.delta.items():
            for r in rs:
                rev[r].add(q)
        coacc = set(self.F)
        stack = list(self.F)
        while stack:
            r = stack.pop()
            for q in rev[r]:
                if q not in coacc:
                    coacc.add(q)
                    stack.append(q)
        return coacc == self.Q

    def is_incomplete_dfa(self):
        return len(self.Q0) <= 1 and all(len(rs) <= 1 for rs in self.delta.values())

    def accepts_eps(self):
        return bool(self.Q0 & self.F)


# ---------------------------------------------------------------------------
# Exact Fraction Gaussian elimination rank
# ---------------------------------------------------------------------------

def exact_rank_Q(mat):
    rows = [[Fraction(x) for x in row] for row in mat]
    nrows = len(rows)
    ncols = len(rows[0]) if nrows else 0
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, nrows):
            if rows[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        pv = rows[r][c]
        rows[r] = [v / pv for v in rows[r]]
        for i in range(nrows):
            if i != r and rows[i][c] != 0:
                fac = rows[i][c]
                rows[i] = [rows[i][j] - fac * rows[r][j] for j in range(ncols)]
        r += 1
    return r


def exact_det_Q(mat):
    n = len(mat)
    rows = [[Fraction(x) for x in row] for row in mat]
    det = Fraction(1)
    for i in range(n):
        piv = None
        for r in range(i, n):
            if rows[r][i] != 0:
                piv = r
                break
        if piv is None:
            return Fraction(0)
        if piv != i:
            rows[i], rows[piv] = rows[piv], rows[i]
            det = -det
        pv = rows[i][i]
        det *= pv
        for r in range(i + 1, n):
            if rows[r][i] != 0:
                fac = rows[r][i] / pv
                for c in range(i, n):
                    rows[r][c] -= fac * rows[i][c]
    return det


# ---------------------------------------------------------------------------
# Witness NFAs from PROOF.md
# ---------------------------------------------------------------------------

def make_Km(m, letter="a"):
    Q = list(range(m))
    delta = {(i, letter): {(i + 1) % m} for i in Q}
    return NFA(("a", "b"), Q, {0}, delta, {0})


def make_Ln_union(n):
    assert n >= 2
    Q = list(range(n))
    delta = {(i, "b"): {(i + 1) % n} for i in Q}
    return NFA(("a", "b"), Q, {0}, delta, {1})


def make_Ln_star(n):
    assert n >= 2
    Q = list(range(n))
    delta = {(0, "a"): {1}}
    for i in range(1, n):
        delta[(i, "b")] = {(i + 1) % n}
    return NFA(("a", "b"), Q, {0}, delta, {1})


# Exact language membership predicates (independent of automata!)
def in_Km(w, m, letter="a"):
    return all(ch == letter for ch in w) and (len(w) % m == 0)


def in_Ln_union(w, n):
    return len(w) >= 1 and all(ch == "b" for ch in w) and (len(w) % n == 1)


def in_Km_Ln_concat(w, m, n):
    # w in a^* b^* with #a % m == 0 and #b % n == 0
    seen_b = False
    na = 0
    nb = 0
    for ch in w:
        if ch == "a":
            if seen_b:
                return False
            na += 1
        elif ch == "b":
            seen_b = True
            nb += 1
        else:
            return False
    return (na % m == 0) and (nb % n == 0)


def in_Ln_star_lang(w, n):
    if w == "":
        return True
    if w[0] != "a" or w[-1] != "a":
        return False
    run_b = 0
    for ch in w:
        if ch == "b":
            run_b += 1
        else:
            if run_b != 0 and run_b != n - 1:
                return False
            run_b = 0
    return run_b == 0


def in_Ln_star_base(w, n):
    # a (b^{n-1} a)^*
    if not w or w[0] != "a" or w[-1] != "a":
        return False
    rem = w[1:]
    block = "b" * (n - 1) + "a"
    if len(rem) % n != 0:
        return False
    for i in range(0, len(rem), n):
        if rem[i:i + n] != block:
            return False
    return True


def count_concat_factorizations(w, predK, predL):
    return sum(1 for i in range(len(w) + 1) if predK(w[:i]) and predL(w[i:]))


def count_star_factorizations(w, predL):
    if w == "":
        return 1
    n = len(w)
    dp = [0] * (n + 1)
    dp[0] = 1
    for i in range(1, n + 1):
        for j in range(i):
            if dp[j] and predL(w[j:i]):
                dp[i] += dp[j]
    return dp[n]


# ---------------------------------------------------------------------------
# Standard UFA constructions
# ---------------------------------------------------------------------------

def ufa_disjoint_union(A, B):
    Q = [("A", q) for q in A.Q] + [("B", q) for q in B.Q]
    Q0 = [("A", q) for q in A.Q0] + [("B", q) for q in B.Q0]
    F = [("A", q) for q in A.F] + [("B", q) for q in B.F]
    delta = {}
    for (q, a), rs in A.delta.items():
        delta[(("A", q), a)] = {("A", r) for r in rs}
    for (q, a), rs in B.delta.items():
        delta[(("B", q), a)] = {("B", r) for r in rs}
    return NFA(A.sigma, Q, Q0, delta, F)


def ufa_concat_proof_md_literal(A, B):
    """Exact transcription of PROOF.md L63 (to test the eps-in-K & eps-in-L bug!)."""
    Q = [("A", q) for q in A.Q] + [("B", q) for q in B.Q]
    Q0 = [("A", q) for q in A.Q0] + ([("B", q) for q in B.Q0] if A.accepts_eps() else [])
    F = ([("A", q) for q in A.F] if B.accepts_eps() else []) + [("B", q) for q in B.F]
    delta = {}
    for (q, a), rs in A.delta.items():
        delta[(("A", q), a)] = {("A", r) for r in rs}
    for (q, a), rs in B.delta.items():
        delta[(("B", q), a)] = {("B", r) for r in rs}
    for a in A.sigma:
        b_next = set()
        for q0 in B.Q0:
            b_next |= B.delta[(q0, a)]
        if b_next:
            for qf in A.F:
                cur = set(delta.get((("A", qf), a), set()))
                cur |= {("B", r) for r in b_next}
                delta[(("A", qf), a)] = cur
    return NFA(A.sigma, Q, Q0, delta, F)


def ufa_concat_fixed(A, B):
    """Fixed unambiguous concatenation: Q0 = Q_{0,A} always!"""
    Q = [("A", q) for q in A.Q] + [("B", q) for q in B.Q]
    Q0 = [("A", q) for q in A.Q0]
    F = ([("A", q) for q in A.F] if B.accepts_eps() else []) + [("B", q) for q in B.F]
    delta = {}
    for (q, a), rs in A.delta.items():
        delta[(("A", q), a)] = {("A", r) for r in rs}
    for (q, a), rs in B.delta.items():
        delta[(("B", q), a)] = {("B", r) for r in rs}
    for a in A.sigma:
        b_next = set()
        for q0 in B.Q0:
            b_next |= B.delta[(q0, a)]
        if b_next:
            for qf in A.F:
                cur = set(delta.get((("A", qf), a), set()))
                cur |= {("B", r) for r in b_next}
                delta[(("A", qf), a)] = cur
    return NFA(A.sigma, Q, Q0, delta, F)


def ufa_star(A):
    S = ("S",)
    Q = [S] + [("A", q) for q in A.Q]
    Q0 = [S]
    F = [S]
    delta = {}
    for (q, a), rs in A.delta.items():
        nxt = {("A", r) for r in rs}
        if rs & A.F:
            nxt.add(S)
        delta[(("A", q), a)] = nxt
    for a in A.sigma:
        q0_next = set()
        for q0 in A.Q0:
            q0_next |= A.delta[(q0, a)]
        nxt = {("A", r) for r in q0_next}
        if q0_next & A.F:
            nxt.add(S)
        delta[(S, a)] = nxt
    return NFA(A.sigma, Q, Q0, delta, F)


def words_up_to(max_len):
    for length in range(max_len + 1):
        for tup in product(("a", "b"), repeat=length):
            yield "".join(tup)


def main():
    # 1. Check PROOF.md L63 literal ambiguity bug!
    print("=== [1] Check PROOF.md L63 upper-bound recap (concat) ===")
    K1, L1 = make_Km(1, "a"), make_Km(1, "b")
    bad_concat = ufa_concat_proof_md_literal(K1, L1)
    bad_eps_runs = bad_concat.count_accepting_runs("")
    bad_b_runs = bad_concat.count_accepting_runs("b")
    print(f"  PROOF.md L63 literal on (K_1, L_1): runs(eps)={bad_eps_runs}, runs('b')={bad_b_runs} (AMBIGUOUS! > 1)")
    assert bad_eps_runs == 2 and bad_b_runs == 2

    # Fixed concat (Q0 = Q_{0,A}) verified unambiguous across all 4 (eps in K, eps in L) cases!
    four_cases = [
        (make_Km(2, "a"), make_Km(2, "b"), lambda w: in_Km(w, 2, "a"), lambda w: in_Km(w, 2, "b")),  # (1, 1)
        (make_Km(2, "a"), make_Ln_union(2), lambda w: in_Km(w, 2, "a"), lambda w: in_Ln_union(w, 2)),  # (1, 0)
        (make_Ln_star(2), make_Km(2, "b"), lambda w: in_Ln_star_base(w, 2), lambda w: in_Km(w, 2, "b")),  # (0, 1)
        (make_Ln_star(2), make_Ln_union(2), lambda w: in_Ln_star_base(w, 2), lambda w: in_Ln_union(w, 2)),  # (0, 0)
    ]
    for idx, (A, B, pK, pL) in enumerate(four_cases):
        C = ufa_concat_fixed(A, B)
        for w in words_up_to(8):
            fc = count_concat_factorizations(w, pK, pL)
            assert fc <= 1, f"Case {idx} not unambig concat on {w}"
            rc = C.count_accepting_runs(w)
            assert rc == fc, f"Case {idx} w={w}: runs={rc} != fact={fc}"
    print("  Fixed ufa_concat (Q0 = Q_{0,A} always) on all 4 (eps_K, eps_L) cases (len<=8): PASS")

    # 2. Disjoint union (m, n = 1..9, max(m,n) >= 2)
    print("=== [2] Disjoint union (K_m cup L_n) ===")
    checked_u = 0
    for m in range(1, 10):
        for n in range(1, 10):
            if max(m, n) < 2:
                continue
            if n < 2:
                # By commutativity, swap
                mm, nn = n, m
            else:
                mm, nn = m, n
            A = make_Km(mm, "a")
            B = make_Ln_union(nn)
            assert A.is_trim() and A.is_incomplete_dfa()
            assert B.is_trim() and B.is_incomplete_dfa()
            U = ufa_disjoint_union(A, B)
            assert U.is_trim() and len(U.Q) == mm + nn
            if mm <= 4 and nn <= 4:
                for w in words_up_to(8):
                    ra = A.count_accepting_runs(w)
                    rb = B.count_accepting_runs(w)
                    assert ra == (1 if in_Km(w, mm, "a") else 0)
                    assert rb == (1 if in_Ln_union(w, nn) else 0)
                    assert not (ra and rb)
                    assert U.count_accepting_runs(w) == ra + rb
            # Hankel matrix from PROOF.md L49-50
            us = ["a" * i for i in range(mm)] + ["b" * (r + 1) for r in range(nn)]
            vs = ["a" * (mm - j) for j in range(mm)] + ["b" * (nn - s) for s in range(nn)]
            H = [[1 if (in_Km(u + v, mm, "a") or in_Ln_union(u + v, nn)) else 0 for v in vs] for u in us]
            # Check exact blocks: I_m, 0, I_n
            for i in range(mm):
                for j in range(mm):
                    assert H[i][j] == (1 if i == j else 0)
            for r in range(nn):
                for j in range(mm):
                    assert H[mm + r][j] == 0
                for s in range(nn):
                    assert H[mm + r][mm + s] == (1 if r == s else 0)
            assert exact_det_Q(H) == 1
            assert exact_rank_Q(H) == mm + nn
            checked_u += 1
    # Check m=n=1 exception exhaustively over all 1-state binary NFAs
    one_state_langs = set()
    for q0 in (frozenset(), frozenset({0})):
        for f in (frozenset(), frozenset({0})):
            for da in (frozenset(), frozenset({0})):
                for db in (frozenset(), frozenset({0})):
                    M = NFA(("a", "b"), {0}, q0, {(0, "a"): da, (0, "b"): db}, f)
                    sig = tuple(M.count_accepting_runs(w) for w in words_up_to(3))
                    assert all(x <= 1 for x in sig)
                    one_state_langs.add(sig)
                    if any(sig):
                        assert sig[0] == 1  # eps is in every nonempty 1-state UFA language
    print(f"  Disjoint union ({checked_u} pairs, m,n=1..9, det=1, trim, len<=8, m=n=1 exception): PASS")

    # 3. Unambiguous concatenation (m, n = 1..9)
    print("=== [3] Unambiguous concatenation (K_m . L_n) ===")
    checked_c = 0
    for m in range(1, 10):
        for n in range(1, 10):
            A = make_Km(m, "a")
            B = make_Km(n, "b")
            assert A.is_trim() and A.is_incomplete_dfa()
            assert B.is_trim() and B.is_incomplete_dfa()
            C = ufa_concat_fixed(A, B)
            assert C.is_trim() and len(C.Q) == m + n
            if m <= 4 and n <= 4:
                for w in words_up_to(8):
                    fc = count_concat_factorizations(w, lambda s, mm=m: in_Km(s, mm, "a"), lambda s, nn=n: in_Km(s, nn, "b"))
                    assert fc == (1 if in_Km_Ln_concat(w, m, n) else 0)
                    assert C.count_accepting_runs(w) == fc
            # Hankel matrix from PROOF.md L72-73
            us = ["a" * i for i in range(m)] + ["a" * m + "b" * (r + 1) for r in range(n)]
            vs = ["a" * (m - j) for j in range(m)] + ["b" * (n - 1 - s) for s in range(n)]
            H = [[1 if in_Km_Ln_concat(u + v, m, n) else 0 for v in vs] for u in us]
            for i in range(m):
                for j in range(m):
                    assert H[i][j] == (1 if i == j else 0)
            for r in range(n):
                for j in range(m):
                    assert H[m + r][j] == 0
                for s in range(n):
                    assert H[m + r][m + s] == (1 if r == s else 0)
            assert exact_det_Q(H) == 1
            assert exact_rank_Q(H) == m + n
            checked_c += 1
    print(f"  Unambiguous concat ({checked_c} pairs, m,n=1..9, det=1, trim, len<=8): PASS")

    # 4. Unambiguous Kleene star (n = 2..12) + n=1 exception
    print("=== [4] Unambiguous Kleene star (L_n^*) ===")
    for n in range(2, 13):
        A = make_Ln_star(n)
        assert A.is_trim() and A.is_incomplete_dfa()
        S = ufa_star(A)
        assert S.is_trim() and len(S.Q) == n + 1
        # Check exact base language & star language & unambiguous runs
        if n <= 6:
            for w in words_up_to(8):
                ra = A.count_accepting_runs(w)
                assert ra == (1 if in_Ln_star_base(w, n) else 0)
                fs = count_star_factorizations(w, lambda s, nn=n: in_Ln_star_base(s, nn))
                assert fs == (1 if in_Ln_star_lang(w, n) else 0)
                assert S.count_accepting_runs(w) == fs
        # Check L_n Hankel submatrix = I_n (PROOF.md L94)
        us_base = ["a" + "b" * i for i in range(n)]
        vs_base = [""] + ["b" * (n - 1 - j) + "a" for j in range(1, n)]
        H_base = [[1 if in_Ln_star_base(u + v, n) else 0 for v in vs_base] for u in us_base]
        for i in range(n):
            for j in range(n):
                assert H_base[i][j] == (1 if i == j else 0)
        assert exact_rank_Q(H_base) == n
        # Check L_n^* Hankel submatrix (PROOF.md L99-114)
        us_star = ["", "a"] + ["a" + "b" * i for i in range(1, n)]
        vs_star = ["", "a"] + ["b" * (n - j) + "a" for j in range(1, n)]
        H_star = [[1 if in_Ln_star_lang(u + v, n) else 0 for v in vs_star] for u in us_star]
        # Verify exact rows r_0, r_1, r_{1+i}, r_n
        assert H_star[0] == [1, 1] + [0] * (n - 1)
        assert H_star[1] == [1, 1, 1] + [0] * (n - 2)
        for i in range(1, n - 1):
            exp = [0] * (n + 1)
            exp[2 + i] = 1
            assert H_star[1 + i] == exp
        exp_n = [0] * (n + 1)
        exp_n[1] = 1
        assert H_star[n] == exp_n
        assert abs(exact_det_Q(H_star)) == 1
        assert exact_rank_Q(H_star) == n + 1
    # Check n=1 exception: check which 1-state UFA languages even have unambiguous star!
    unamb_star_n1 = []
    for q0 in (frozenset(), frozenset({0})):
        for f in (frozenset(), frozenset({0})):
            for da in (frozenset(), frozenset({0})):
                for db in (frozenset(), frozenset({0})):
                    M = NFA(("a", "b"), {0}, q0, {(0, "a"): da, (0, "b"): db}, f)
                    pred_ne = lambda w, MM=M: len(w) >= 1 and MM.count_accepting_runs(w) == 1
                    is_unamb = all(count_star_factorizations(w, pred_ne) <= 1 for w in words_up_to(3))
                    if is_unamb:
                        # Must be empty or {eps}, so L^* = {eps}
                        assert all((M.count_accepting_runs(w) == 1) == (w == "") or M.count_accepting_runs(w) == 0 for w in words_up_to(3))
                        unamb_star_n1.append((bool(q0), bool(f), bool(da), bool(db)))
    print(f"  Unambiguous star (n=2..12, |det|=1, trim, len<=8, n=1 has {len(unamb_star_n1)} valid configs, all L^*={{eps}}): PASS")
    print("PASS")


if __name__ == "__main__":
    main()
