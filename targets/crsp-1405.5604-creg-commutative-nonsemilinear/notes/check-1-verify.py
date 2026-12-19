"""Independent from-scratch exact-arithmetic verifier for Crespi Reghizzi & San Pietro
(arXiv:1405.5604v1 / EPTCS 151:216-230, 2014):
Binary non-semilinear commutative language in CREG with max{|w|_b : |w|_a = k} = 12(2^k - 1).

Written directly from paper.txt and PROOF.md without reading verify.py.
Strictly zero floating point and zero true division (pure int/tuple/re).
"""

from __future__ import annotations

import itertools
import random
import re
from typing import Dict, List, Sequence, Set, Tuple


# 4-letter block tokens (undotted 'b', dotted 'B')
E0 = "BBBB"
P1 = "bbBB"
P2 = "bBbb"
YW = "BBbB"
ZW = "BBBb"
WY = "BbBB"

TOKENS = {"e": E0, "1": P1, "2": P2, "y": YW, "z": ZW, "w": WY}

RE_RC = re.compile(r"^e*1+2+e*$")
RE_RW = re.compile(r"^(e|we*y)*(we*)?$")
RE_SEED = re.compile(r"^y(e|we*y)*(we*)?$")
RE_Z = re.compile(r"^e*z(e|we*y)*(we*)?$")


def match_words(words: Sequence[str]) -> str:
    """Literal @-match operator of 1405.5604 Def. 1 ('a'/'A', 'b'/'B')."""
    assert len(words) >= 1
    L = len(words[0])
    assert all(len(w) == L for w in words)
    out = []
    for p in range(L):
        col = [w[p] for w in words]
        undotted = [ch for ch in col if ch in ("a", "b")]
        assert len(undotted) == 1, (p, col)
        u = undotted[0]
        dot = "A" if u == "a" else "B"
        assert all(ch in (u, dot) for ch in col), (p, col)
        out.append(u)
    return "".join(out)


def check_in_B(u: str) -> str:
    """Check membership in B = B_C | B_seed | B_Z and strict B subseteq tilde(Sigma)^+ minus ring(Sigma)^+."""
    assert len(u) >= 1 and any(ch in ("a", "b") for ch in u)
    na = u.count("a")
    pb = "".join(ch for ch in u if ch in ("b", "B"))
    assert len(pb) % 4 == 0
    toks = []
    rev = {v: k for k, v in TOKENS.items()}
    for i in range(0, len(pb), 4):
        toks.append(rev[pb[i : i + 4]])
    ts = "".join(toks)
    if na == 1 and RE_RC.match(ts):
        return "C"
    if na == 0 and RE_SEED.match(ts):
        return "seed"
    if na == 0 and RE_Z.match(ts):
        return "Z"
    raise AssertionError(("Not in B", u, na, ts))


def build_witness(k: int, target_w: str) -> List[str]:
    """Construct exact Part 2b witness threads matching target_w (|a|=k, |b|=12(2^k-1))."""
    M = 12 * ((1 << k) - 1)
    N = 3 * ((1 << k) - 1)
    assert target_w.count("a") == k and target_w.count("b") == M
    # Build coordinator block strings
    c_toks = [["e"] * N for _ in range(k)]
    seed_toks = ["e"] * N
    z_toks = [["e"] * N for _ in range((1 << k) - 1)]
    Y_pool = [-1]  # -1 represents seed thread
    W_pool: List[int] = []
    next_z = 0
    t = 0
    for i in range(1, k + 1):
        ri = 1 << (i - 1)
        si = 1 << i
        assert len(Y_pool) == ri and len(W_pool) == 0
        # Phase P_{i,1}
        for _ in range(ri):
            c_toks[i - 1][t] = "1"
            wid = Y_pool.pop()
            if wid == -1:
                seed_toks[t] = "y"
            else:
                z_toks[wid][t] = "y"
            W_pool.append(wid)
            zid = next_z; next_z += 1
            z_toks[zid][t] = "z"
            W_pool.append(zid)
            t += 1
        assert len(Y_pool) == 0 and len(W_pool) == si
        # Phase P_{i,2}
        for _ in range(si):
            c_toks[i - 1][t] = "2"
            wid = W_pool.pop()
            if wid == -1:
                seed_toks[t] = "w"
            else:
                z_toks[wid][t] = "w"
            Y_pool.append(wid)
            t += 1
    assert t == N and next_z == (1 << k) - 1
    # Lift block strings into full words matching exact a/b interleaving of target_w!
    all_pb = ["".join(TOKENS[c] for c in row) for row in c_toks]
    all_pb.append("".join(TOKENS[c] for c in seed_toks))
    for row in z_toks:
        all_pb.append("".join(TOKENS[c] for c in row))
    m_thr = len(all_pb)
    assert m_thr == k + (1 << k)
    threads = [[] for _ in range(m_thr)]
    a_idx = 0
    b_idx = 0
    for ch in target_w:
        if ch == "a":
            for j in range(m_thr):
                threads[j].append("a" if j == a_idx else "A")
            a_idx += 1
        else:
            for j in range(m_thr):
                threads[j].append(all_pb[j][b_idx])
            b_idx += 1
    words = ["".join(row) for row in threads]
    for w in words:
        check_in_B(w)
    assert match_words(words) == target_w
    return words


def test_regex_vs_automaton_exhaustive() -> None:
    # Check RE_SEED and RE_Z match exact 3-state {Z, Y, W} automaton on ALL 6^L block strings (L=1..4)
    # (restricted to worker alphabet {e, y, z, w}: 4 + 16 + 64 + 256 = 340!)
    def aut_ok(s: str, init: str) -> bool:
        st = init
        if init == "Y" and s[0] != "y":
            return False
        for ch in s:
            if st == "Z":
                if ch == "e": st = "Z"
                elif ch == "z": st = "W"
                else: return False
            elif st == "Y":
                if ch == "e": st = "Y"
                elif ch == "y": st = "W"
                else: return False
            else:  # W
                if ch == "e": st = "W"
                elif ch == "w": st = "Y"
                else: return False
        return st in ("Y", "W")
    cnt = 0
    for L in range(1, 5):
        for tup in itertools.product("eyzw", repeat=L):
            s = "".join(tup)
            assert bool(RE_SEED.match(s)) == aut_ok(s, "Y"), s
            assert bool(RE_Z.match(s)) == aut_ok(s, "Z"), s
            cnt += 1
    print(f"  [OK] Regexes RE_SEED & RE_Z match 3-state {{Z,Y,W}} automaton on ALL {cnt} worker strings (len 1..4)!")


def test_witnesses_and_exact_dp() -> None:
    rng = random.Random(14055604)
    # 1. Exact witness construction + random commutativity interleavings for k = 1..5 (M up to 372!)
    for k in range(1, 6):
        M = 12 * ((1 << k) - 1)
        # Canonical word + 2 random permutations!
        base = "a" * k + "b" * M
        build_witness(k, base)
        chars = list(base)
        for _ in range(2):
            rng.shuffle(chars)
            build_witness(k, "".join(chars))
    # 2. Exact reachability DP on (round_done, y, w) confirming exact bounds [2k, 3(2^k-1)] for k=1..4!
    for k in range(1, 5):
        states: Set[Tuple[int, int]] = {(1, 0)}  # (y, w)
        ns_set: Set[Tuple[int, int, int]] = {(0, 1, 0)}  # (N_used, y, w)
        for _round in range(k):
            nxt: Set[Tuple[int, int, int]] = set()
            for n_used, y0, w0 in ns_set:
                for r in range(1, y0 + 1):
                    y1 = y0 - r
                    w1 = w0 + 2 * r
                    for s in range(1, w1 + 1):
                        y2 = y1 + s
                        w2 = w1 - s
                        nxt.add((n_used + r + s, y2, w2))
            ns_set = nxt
        Ns = {x[0] for x in ns_set}
        assert min(Ns) == 2 * k and max(Ns) == 3 * ((1 << k) - 1)
        assert Ns == set(range(2 * k, 3 * ((1 << k) - 1) + 1))
    print("  [OK] Literal @-match witnesses (k=1..5, M up to 372, random perms) & exact DP (k=1..4) verified!")


def main() -> None:
    print("Running check-1 independent verifier for CRSP (arXiv:1405.5604v1 / EPTCS 151)...")
    test_regex_vs_automaton_exhaustive()
    test_witnesses_and_exact_dp()
    print("PASS")


if __name__ == "__main__":
    main()
