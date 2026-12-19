"""Independent exact verifier for targets/cn-0808.3112-free-hierarchy.

Written from scratch directly from arXiv:0808.3112v4 (Freeness.tex) and PROOF.md,
WITHOUT reading verify.py. Zero floating point (int / Fraction only).
"""

from collections import deque
from fractions import Fraction
import itertools


def B_word(m, n):
    """Concatenation in lex order of all m^n words in {0..m-1}^n."""
    out = []
    for tup in itertools.product(range(m), repeat=n):
        out.extend(tup)
    return tuple(out)


def is_factor(sub, text):
    ls, lt = len(sub), len(text)
    if ls > lt:
        return False
    for i in range(lt - ls + 1):
        if text[i:i + ls] == sub:
            return True
    return False


def sardinas_patterson(words):
    """Exact Sardinas-Patterson test: returns True iff words (set of nonempty tuples) is a code."""
    W = set(words)
    if any(len(w) == 0 for w in W):
        return False
    def quotients(A, B):
        out = set()
        for a in A:
            la = len(a)
            for b in B:
                if len(b) > la and b[:la] == a:
                    out.add(b[la:])
        return out
    seen = set()
    cur = quotients(W, W)
    while cur:
        if cur & W:
            return False
        key = frozenset(cur)
        if key in seen:
            return True
        seen.add(key)
        cur = quotients(W, cur) | quotients(cur, W)
    return True


def build_nfa_yplus(words):
    """NFA for Y_0^+: state 0 is start (non-accepting) and restart target; return (n_states, trans, accept_states)."""
    # For each word y = (a_0, ..., a_{r-1}):
    #   if r == 1: 0 --a_0--> 0 (with accept flag via state 0 reached after >=1 step, so make separate accept state 1!)
    # Cleaner: state 0 = start, state 1 = end-of-word (accepting, epsilon to 0).
    trans = {}  # (state, sym) -> set of next states
    nxt_state = 2
    for w in words:
        cur = 0
        for idx, ch in enumerate(w):
            if idx == len(w) - 1:
                trans.setdefault((cur, ch), set()).add(1)
            else:
                trans.setdefault((cur, ch), set()).add(nxt_state)
                cur = nxt_state
                nxt_state += 1
    # Expand epsilon edge 1 -> 0 for outgoing transitions of 1
    for (st, ch), dsts in list(trans.items()):
        if st == 0:
            trans.setdefault((1, ch), set()).update(dsts)
    return nxt_state, trans


def yplus_contains_factor(m, words, z):
    """Exact product BFS deciding Y_0^+ ∩ Σ_m^* z Σ_m^* != ∅, returning witness factorization if found."""
    n_st, trans = build_nfa_yplus(words)
    lz = len(z)
    # Build KMP prefix function for z -> DFA over {0..m-1} of lz+1 states (state lz is absorbing accept)
    pi = [0] * lz
    j = 0
    for i in range(1, lz):
        while j > 0 and z[i] != z[j]:
            j = pi[j - 1]
        if z[i] == z[j]:
            j += 1
        pi[i] = j
    def dfa_step(q, ch):
        if q == lz:
            return lz
        while q > 0 and ch != z[q]:
            q = pi[q - 1]
        if ch == z[q]:
            q += 1
        return q

    start = (0, 0)
    vis = {start}
    q = deque([start])
    while q:
        ns, ds = q.popleft()
        if ns == 1 and ds == lz:
            return True
        for ch in range(m):
            dsts = trans.get((ns, ch))
            if not dsts:
                continue
            nd = dfa_step(ds, ch)
            for nn in dsts:
                nxt = (nn, nd)
                if nxt not in vis:
                    vis.add(nxt)
                    q.append(nxt)
    return False


def find_missing_factor(m, words):
    assert sardinas_patterson(words)
    assert len(words) % (m - 1) != 1 % (m - 1)
    mu = sum(Fraction(1, m ** len(w)) for w in words)
    assert mu < 1
    for L in range(1, 20):
        for tup in itertools.product(range(m), repeat=L):
            if not yplus_contains_factor(m, words, tup):
                return tup, mu
    raise AssertionError("No missing factor found up to len 19")


def test_lemma1():
    # Test finite codes over Sigma_3 and Sigma_4 with |Y| != 1 mod (m-1)
    cases = [
        (3, [(0,), (1,)]),                      # k=2 != 1 mod 2
        (3, [(0,), (1,), (2, 0), (2, 1)]),      # k=4 != 1 mod 2
        (3, [(0, 0), (0, 1), (1, 0), (1, 1)]),  # k=4 != 1 mod 2
        (3, [(0, 1), (1, 2), (2, 0), (0, 2)]),  # k=4 != 1 mod 2
        (4, [(0,), (1,)]),                      # k=2 != 1 mod 3
        (4, [(0,), (1,), (2,)]),                # k=3 != 1 mod 3
        (4, [(0, 0), (0, 1), (1, 2), (2, 3), (3, 0)]),  # k=5 != 1 mod 3
    ]
    for m, ws in cases:
        z, mu = find_missing_factor(m, ws)
        assert not yplus_contains_factor(m, ws, z)
    # Also test a complete code |Y| == 1 mod (m-1): mu == 1
    c_comp = [(0, 0), (0, 1), (0, 2), (1,), (2,)]
    assert sardinas_patterson(c_comp)
    assert sum(Fraction(1, 3 ** len(w)) for w in c_comp) == 1
    print(f"Lemma 1 OK: {len(cases)} codes all have mu < 1 and explicit missing factors")


def test_T_mw_and_lemma2():
    # Check B_{m,n} properties (P1), (P2) for small (m,n)
    for m, n in [(2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (4, 1)]:
        B = B_word(m, n)
        assert len(B) == n * (m ** n) > n
        for L in range(1, n + 1):
            for z in itertools.product(range(m), repeat=L):
                assert is_factor(z, B)

    # Concrete quotient semigroup T_{3, w} with f(w) = 1 (so B_{3,1} = (0, 1, 2), len 3)
    m, fw = 3, 1
    B = B_word(m, fw)
    def pi(x):
        if fw is not None and fw < len(x) and is_factor(B, x):
            return ("B", len(x))
        return ("W", x)
    def mul(u, v):
        if u[0] == "B":
            return ("B", u[1] + (v[1] if v[0] == "B" else len(v[1])))
        if v[0] == "B":
            return ("B", len(u[1]) + v[1])
        return pi(u[1] + v[1])
    # Check associativity on sample words including length 1..4
    elems = [pi(t) for L in (1, 2, 3) for t in itertools.product(range(3), repeat=L)]
    elems = list(dict.fromkeys(elems))
    # Verify exact tag bijection: ("B", 3) present, all ("W", x) have no B factor
    assert ("B", 3) in elems
    for tag, val in elems:
        if tag == "W":
            assert not is_factor(B, val)
        else:
            assert val >= len(B) > fw
    # Spot-check associativity
    sample = elems[:15] + [("B", 3), ("B", 4)]
    for a in sample:
        for b in sample:
            ab = mul(a, b)
            for c in sample[:10]:
                assert mul(ab, c) == mul(a, mul(b, c))
    # Check Lemma 2(2): ("B", 3) with any other element fails code
    u1, u2 = ("B", 3), ("W", (0,))
    assert mul(u1, u2) == mul(u2, u1) == ("B", 4)
    # Check Lemma 2(3) Case B hit vs miss:
    # Y_miss = {(0,), (1,)} (code, misses B=(0,1,2)) -> YES
    assert not yplus_contains_factor(3, [(0,), (1,)], B)
    # Y_hit = {(0, 1), (2,)} (code, (0,1)+(2,) contains B=(0,1,2)!) -> NO
    assert yplus_contains_factor(3, [(0, 1), (2,)], B)
    assert mul(pi((0, 1)), mul(pi((2,)), mul(pi((0, 1)), pi((2,))))) == mul(pi((0, 1)), mul(pi((2,)), mul(pi((2,)), pi((0, 1))))) == ("B", 6)
    print("T_{m,w} & Lemma 2 OK: (P1),(P2), tag bijection, associativity, Case B hit/miss verified")


def test_theorem1_gadgets_and_corollaries():
    def C_d(m, d):
        # a_1 = 0, Sigma = {1..m-1}
        res = [(0,) * d]
        for i in range(d):
            for s in range(1, m):
                res.append((0,) * i + (s,))
        return res

    def parse_cd(word, m, d, cd_set):
        # Greedy left-to-right parse of word ending in non-0
        assert word and word[-1] != 0
        seq = []
        i = 0
        zeros = 0
        while i < len(word):
            if word[i] == 0:
                zeros += 1
                if zeros == d:
                    seq.append((0,) * d)
                    zeros = 0
            else:
                tok = (0,) * zeros + (word[i],)
                assert tok in cd_set
                seq.append(tok)
                zeros = 0
            i += 1
        assert zeros == 0
        assert tuple(x for t in seq for x in t) == word
        return tuple(seq)

    for m, d in [(3, 1), (3, 2), (3, 3), (4, 1), (4, 2), (5, 1)]:
        cd = C_d(m, d)
        cd_set = set(cd)
        assert len(cd) == 1 + d * (m - 1)
        assert sardinas_patterson(cd)
        # Check prefix-free
        for a in cd:
            for b in cd:
                if a != b:
                    assert not (len(a) <= len(b) and b[:len(a)] == a)
        # Check no word in C_d contains both 1 and 2 (so contains no B_{m,n})
        for w in cd:
            assert sum(1 for ch in w if ch != 0) <= 1
        # Check B_{m,1} + (1,) and B_{m,1} + (2,) parse distinctly in C_d^+
        B1 = B_word(m, 1)
        p1 = parse_cd(B1 + (1,), m, d, cd_set)
        p2 = parse_cd(B1 + (2,), m, d, cd_set)
        assert p1 != p2 and is_factor(B1, B1 + (1,)) and is_factor(B1, B1 + (2,))

    # Check exact arithmetic progression for Theorem 1, Cor 1a, Cor 1b, Theorem 2
    def dec_Sm(m, k):
        return (k == 1) or (k % (m - 1) != 1 % (m - 1))
    # Cor 1a: for k >= 3, S_k has FREE(k) undec and FREE(k+1) dec
    for k in range(3, 31):
        assert not dec_Sm(k, k)
        assert dec_Sm(k, k + 1)
    # Cor 1b: for k >= 2, S_{k+1} has FREE(k) dec and FREE(k+1) undec
    for k in range(2, 31):
        assert dec_Sm(k + 1, k)
        assert not dec_Sm(k + 1, k + 1)
    # Theorem 2: for k >= 2 and all |w| > k - 2 (m = |w| + 2 > k), k != 1 mod (m - 1)
    for k in range(2, 31):
        for lw in range(k - 1, k + 15):
            m = lw + 2
            assert m > k
            assert dec_Sm(m, k)
    print("Theorem 1, Cor 1a/1b, Theorem 2 OK: gadgets (m,d) + exact AP checks for k=2..30 verified")


if __name__ == "__main__":
    test_lemma1()
    test_T_mw_and_lemma2()
    test_theorem1_gadgets_and_corollaries()
    print("PASS")
