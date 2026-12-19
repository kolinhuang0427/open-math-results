"""Independent zero-float verifier for the Omega(n log n) lower bound for binary
maximal prefix-code decoders (arXiv:2508.15655v4 Item B4, shattering
Biskup-Plandowski 2009b's 2n-5 bound) in
targets/volkov-2508.15655-b4-prefix-code/PROOF.md.

Written strictly from Item B4 and PROOF.md without reading the author's
verify.py or scratch notes. Uses only exact int and Fraction arithmetic.
"""

from __future__ import annotations

import ast
from collections import deque
from fractions import Fraction
from itertools import product
import sys
from typing import Dict, List, Set, Tuple


def build_code_and_decoder(p: int, m: int) -> Tuple[List[str], List[str], Dict[str, int], List[int], List[int]]:
    """Build X_{p,m} directly from Section 1 definition and construct decoder DFA."""
    assert p >= 2 and m >= 1 and m % p == 1
    L = m + p - 1
    assert L % p == 0

    X: List[str] = ["a" * p]
    for tup in product("ab", repeat=p + 1):
        w = "".join(tup)
        if not w.startswith("a" * p) and not w.startswith("b" + "a" * (p - 1)):
            X.append(w)
    for j in range(m):
        X.append("b" + "a" * (p - 1 + j) + "b")
    X.append("b" + "a" * L)

    # Check exact Kraft sum == 1 and prefix-freeness (trie has no internal leaves)
    X_set = set(X)
    assert len(X_set) == len(X)
    kraft = sum(Fraction(1, 1 << len(w)) for w in X)
    assert kraft == 1, f"Kraft sum {kraft} != 1"

    Q_set: Set[str] = set()
    for w in X:
        for t in range(len(w)):
            pref = w[:t]
            assert pref not in X_set, f"Not prefix-free: {pref} prefix of {w}"
            Q_set.add(pref)

    Q = sorted(Q_set, key=lambda s: (len(s), s))
    n = len(Q)
    assert n == (1 << (p + 1)) + m - 3
    idx = {s: i for i, s in enumerate(Q)}

    da = [0] * n
    db = [0] * n
    for i, q in enumerate(Q):
        for ch, arr in (("a", da), ("b", db)):
            nxt = q + ch
            if nxt in X_set:
                arr[i] = idx[""]
            else:
                assert nxt in idx
                arr[i] = idx[nxt]
    return X, Q, idx, da, db


def build_decoder_fast(p: int, m: int) -> Tuple[List[str], Dict[str, int], List[int], List[int]]:
    """Build decoder from Section 2 transition table (for large p up to 8)."""
    assert p >= 2 and m >= 1 and m % p == 1
    L = m + p - 1
    Q: List[str] = [""] + ["a" * i for i in range(1, p)]
    Q += ["b" + "a" * j for j in range(L)]
    for leng in range(2, p + 1):
        for tup in product("ab", repeat=leng):
            w = "".join(tup)
            if "b" in w and not (w[0] == "b" and all(c == "a" for c in w[1:])):
                Q.append(w)
    Q.sort(key=lambda s: (len(s), s))
    n = len(Q)
    assert n == (1 << (p + 1)) + m - 3
    idx = {s: i for i, s in enumerate(Q)}
    eps = idx[""]
    da = [0] * n
    db = [0] * n
    for i, q in enumerate(Q):
        if q == "" or all(c == "a" for c in q):
            k = len(q)
            da[i] = idx["a" * (k + 1)] if k <= p - 2 else eps
            db[i] = idx["b"] if k == 0 else idx[q + "b"]
        elif q[0] == "b" and all(c == "a" for c in q[1:]):
            j = len(q) - 1
            da[i] = idx["b" + "a" * (j + 1)] if j <= L - 2 else eps
            db[i] = idx[q + "b"] if j <= p - 2 else eps
        else:
            da[i] = idx[q + "a"] if len(q) <= p - 1 else eps
            db[i] = idx[q + "b"] if len(q) <= p - 1 else eps
    return Q, idx, da, db


def check_sc(n: int, da: List[int], db: List[int]) -> None:
    seen = {0}
    dq = deque([0])
    while dq:
        u = dq.popleft()
        for v in (da[u], db[u]):
            if v not in seen:
                seen.add(v)
                dq.append(v)
    assert len(seen) == n
    rev: List[List[int]] = [[] for _ in range(n)]
    for u in range(n):
        rev[da[u]].append(u)
        rev[db[u]].append(u)
    seen_r = {0}
    dq = deque([0])
    while dq:
        u = dq.popleft()
        for v in rev[u]:
            if v not in seen_r:
                seen_r.add(v)
                dq.append(v)
    assert len(seen_r) == n


def check_prop1_fast(p: int, m: int) -> Tuple[int, int]:
    L = m + p - 1
    Q, idx, da, db = build_decoder_fast(p, m)
    n = len(Q)
    eps = idx[""]
    # Check W = a^L (b a^{p-1} b a^L)^{p-1}
    # Simulate in O(p * n * L) or compose permutations for speed!
    def apply_pow(perm: List[int], e: int) -> List[int]:
        res = list(range(len(perm)))
        base = perm[:]
        while e > 0:
            if e & 1:
                res = [base[x] for x in res]
            base = [base[x] for x in base]
            e >>= 1
        return res

    aL = apply_pow(da, L)
    ap1 = apply_pow(da, p - 1)
    # v = b a^{p-1} b a^L
    v = [aL[db[ap1[db[x]]]] for x in range(n)]
    vp = apply_pow(v, p - 1)
    W_map = [vp[aL[x]] for x in range(n)]
    assert all(x == eps for x in W_map)
    W_len = L + (p - 1) * (L + p + 1)
    assert W_len == p * L + (p - 1) * (p + 1)
    return n, W_len


def check_lemma2_all_reachable(p: int, m: int) -> int:
    L = m + p - 1
    _, Q, idx, da, db = build_code_and_decoder(p, m)
    n = len(Q)
    check_sc(n, da, db)

    # Also verify fast table matches exact code-built table
    _, _, da_f, db_f = build_decoder_fast(p, m)
    assert da == da_f and db == db_f

    # Residue map tau and spine set
    is_spine = [False] * n
    spine_j = [-1] * n
    tau = [0] * n
    for i, q in enumerate(Q):
        if q == "" or all(c == "a" for c in q):
            tau[i] = len(q) % p
        elif q[0] == "b" and all(c == "a" for c in q[1:]):
            is_spine[i] = True
            spine_j[i] = len(q) - 1
            tau[i] = (len(q) - 1) % p
        else:
            tau[i] = (len(q) - 1) % p

    # Verify (R1) and (R2)
    for i, q in enumerate(Q):
        assert tau[da[i]] == (tau[i] + 1) % p
        assert is_spine[da[i]] == (is_spine[i] and spine_j[i] <= L - 2)
        if q == "" or all(c == "a" for c in q):
            assert tau[db[i]] == tau[i]
            assert is_spine[db[i]] == (q == "")
        elif is_spine[i] and spine_j[i] >= p - 1:
            assert db[i] == idx[""] and tau[db[i]] == 0
        else:
            assert not is_spine[db[i]]
            assert tau[db[i]] == (tau[i] + 1) % p

    def F_val(mask: int) -> int:
        res_mask = 0
        best_beta = 0
        tmp = mask
        while tmp:
            lsb = tmp & -tmp
            i = lsb.bit_length() - 1
            tmp ^= lsb
            if is_spine[i]:
                val = L - spine_j[i]
                if val > best_beta:
                    best_beta = val
            else:
                res_mask |= 1 << tau[i]
        alpha = max(1, res_mask.bit_count())
        return (alpha - 1) * L + best_beta

    def step_mask(mask: int, trans: List[int]) -> int:
        nxt = 0
        tmp = mask
        while tmp:
            lsb = tmp & -tmp
            i = lsb.bit_length() - 1
            tmp ^= lsb
            nxt |= 1 << trans[i]
        return nxt

    full = (1 << n) - 1
    assert F_val(full) == p * L
    for i in range(n):
        assert F_val(1 << i) >= 0

    seen = {full}
    dq = deque([full])
    while dq:
        st = dq.popleft()
        if st.bit_count() == 1:
            continue
        fs = F_val(st)
        sa = step_mask(st, da)
        sb = step_mask(st, db)
        assert F_val(sa) >= fs - 1, f"p={p},m={m}: F(S.a)={F_val(sa)} < {fs}-1"
        assert F_val(sb) >= fs, f"p={p},m={m}: F(S.b)={F_val(sb)} < {fs}"
        if sa not in seen:
            seen.add(sa)
            dq.append(sa)
        if sb not in seen:
            seen.add(sb)
            dq.append(sb)
    return len(seen)


def exact_rt_forward_bfs(p: int, m: int) -> Tuple[int, int]:
    L = m + p - 1
    Q, _, da, db = build_decoder_fast(p, m)
    n = len(Q)
    full = (1 << n) - 1
    seen = {full}
    dq = deque([(full, 0)])
    while dq:
        st, dist = dq.popleft()
        if st.bit_count() == 1:
            return n, dist
        for tr in (da, db):
            nxt = 0
            tmp = st
            while tmp:
                lsb = tmp & -tmp
                i = lsb.bit_length() - 1
                tmp ^= lsb
                nxt |= 1 << tr[i]
            if nxt not in seen:
                seen.add(nxt)
                dq.append((nxt, dist + 1))
    raise AssertionError("not synchronizing")


def check_no_floats_or_div(path: str) -> None:
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"float literal at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"true division '/' at line {node.lineno}")


def main() -> int:
    check_no_floats_or_div(__file__)

    # 1. Lemma 1 & Lemma 2 on all reachable subsets (incl. m=1 boundary!)
    lem2_pairs = [
        (2, 1), (2, 3), (2, 5), (2, 7),
        (3, 1), (3, 4), (3, 7), (3, 10), (3, 13),
        (4, 1), (4, 5), (4, 9), (4, 13),
        (5, 6), (5, 11), (5, 16),
    ]
    max_subs = 0
    for p, m in lem2_pairs:
        cnt = check_lemma2_all_reachable(p, m)
        if cnt > max_subs:
            max_subs = cnt

    # 2. Proposition 1 explicit reset word up to p = 8 (n = 2,558)
    p8_res = None
    for p in range(2, 9):
        m = p * (1 << p) + 1
        n, wl = check_prop1_fast(p, m)
        L = m + p - 1
        assert p * L <= wl <= p * L + (p - 1) * (p + 1)
        if p == 8:
            p8_res = (n, p * L, wl)

    # 3. Exact forward BFS beating Biskup-Plandowski's 2n - 5
    beat_bp = {}
    for p, m in ((3, 10), (3, 13), (3, 16), (4, 17), (4, 21), (4, 25), (5, 26)):
        n, rt = exact_rt_forward_bfs(p, m)
        L = m + p - 1
        assert p * L <= rt <= p * L + (p - 1) * (p + 1)
        assert rt > 2 * n - 5, f"Did not beat 2n-5 at ({p},{m}): rt={rt}, 2n-5={2*n-5}"
        beat_bp[(p, m)] = (n, rt, 2 * n - 5)

    # 4. Exact integer asymptotic check for m = p*2^p + 1, p = 2..40
    for p in range(2, 41):
        m = p * (1 << p) + 1
        L = m + p - 1
        n = (1 << (p + 1)) + m - 3
        assert n == (p + 2) * (1 << p) - 2
        assert p * L == p * p * ((1 << p) + 1)
        # Check p*2^p / n > p / (p+2)
        assert p * (1 << p) * (p + 2) > p * n
        # Check n < (p+2) * 2^p
        assert n < (p + 2) * (1 << p)

    print(
        f"PASS: zero-float/zero-Div check OK; "
        f"lem1_lem2_pairs={len(lem2_pairs)} (incl. m=1, max_subs={max_subs}), "
        f"prop1_p8={p8_res}, "
        f"beat_2n-5={beat_bp}, "
        f"asymptotic_p2..40=OK"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
