"""Independent from-scratch exact-arithmetic verifier for FPSV (arXiv:1511.08396v2 §6):
Undecidability of regularity, CFL-ness, co-finiteness, JFA-recognizability, and universality
of strictly epsilon-free GJFAs + 6-step counterexample to Vorel (arXiv:1511.08642v1) Thm 5.

Written directly from 1511.08396/paper.txt, 1511.08642/paper.txt, and PROOF.md
without reading verify.py. Strictly zero floating point and zero true division.
"""

from __future__ import annotations

import itertools
from functools import lru_cache
from typing import Dict, List, Sequence, Set, Tuple


Trans = Tuple[str, str, str]  # (src, factor, dst)


def make_gjfa_accepts(states: Set[str], rules: Sequence[Trans], start: str, accepts: Set[str]):
    assert all(len(v) >= 1 for _, v, _ in rules), "Must be strictly eps-free!"
    by_src: Dict[str, List[Tuple[str, str]]] = {}
    for q, v, r in rules:
        by_src.setdefault(q, []).append((v, r))

    @lru_cache(maxsize=None)
    def can(q: str, w: str) -> bool:
        if not w:
            return q in accepts
        for v, r in by_src.get(q, ()):
            lv = len(v)
            if lv > len(w):
                continue
            pos = w.find(v)
            while pos != -1:
                nw = w[:pos] + w[pos + lv :]
                if can(r, nw):
                    return True
                pos = w.find(v, pos + 1)
        return False

    return can, start


def gjfa_union(m1, m2):
    # m = (rules, start, accepts) with disjoint state names
    r1, s1, f1 = m1
    r2, s2, f2 = m2
    s_new = f"U_{s1}_{s2}"
    rules = list(r1) + list(r2)
    for q, v, r in r1:
        if q == s1:
            rules.append((s_new, v, r))
    for q, v, r in r2:
        if q == s2:
            rules.append((s_new, v, r))
    acc = set(f1) | set(f2)
    if s1 in f1 or s2 in f2:
        acc.add(s_new)
    return rules, s_new, acc


def build_Mu(u_list: Sequence[str], tag: str):
    k = len(u_list)
    I_p = [f"{i}'" for i in range(1, k + 1)]
    B = ["0", "1"]
    Sigma = I_p + B + ["#"]
    # Encode symbols as single chars for clean substring matching!
    enc = {f"{i}'": chr(ord("A") + i - 1) for i in range(1, k + 1)}
    enc["0"] = "0"
    enc["1"] = "1"
    enc["#"] = "#"
    Ip_c = [enc[x] for x in I_p]
    Sig_c = Ip_c + B + ["#"]

    def make_m(name: str, rules_raw: List[Trans], st: str, acc: Set[str]):
        pre = lambda q: f"{tag}_{name}_{q}"
        return [(pre(q), v, pre(r)) for q, v, r in rules_raw], pre(st), {pre(q) for q in acc}

    # 1. no #
    m1 = make_m("noH", [("s0", x, "s0") for x in Ip_c + B], "s0", {"s0"})
    # 2. >= 2 #
    m2 = make_m("twoH", [("t0", "#", "t1"), ("t1", "#", "t2")] + [("t2", x, "t2") for x in Sig_c], "t0", {"t2"})
    # 3. no I'
    m3 = make_m("noI", [("r0", x, "r0") for x in B + ["#"]], "r0", {"r0"})
    # 4. bad 2-letter factor
    P_bad = [b + y for b in B for y in Ip_c + ["#"]] + ["#" + ip for ip in Ip_c]
    m4 = make_m("bad2", [("p0", ab, "p1") for ab in P_bad] + [("p1", x, "p1") for x in Sig_c], "p0", {"p1"})
    # 5. M_mis(u)
    r5: List[Trans] = [("q0", "#", "q1")]
    for i in range(1, k + 1):
        ic = Ip_c[i - 1]
        ur = u_list[i - 1][::-1]
        r5.append(("q1", ic + ur, "q1"))
        r5.append(("q1", ic, "q3"))
        r5.append(("q3", ic, "q3"))
        r5.append(("q4", ic, "q4"))
        r5.append(("q5", ic, "q5"))
        # P_mis(i)
        for m_pos in range(len(ur)):
            pref = ur[:m_pos]
            opp = "1" if ur[m_pos] == "0" else "0"
            r5.append(("q1", ic + pref + opp, "q4"))
        # P_pref(i)
        for plen in range(len(ur)):
            r5.append(("q1", ic + ur[:plen], "q5"))
    for b in B:
        r5.append(("q1", b, "q2"))
        r5.append(("q2", b, "q2"))
        r5.append(("q4", b, "q4"))
    m5 = make_m("mis", r5, "q0", {"q2", "q3", "q4", "q5"})

    cur = gjfa_union(m1, m2)
    cur = gjfa_union(cur, m3)
    cur = gjfa_union(cur, m4)
    cur = gjfa_union(cur, m5)
    return cur, enc, Sig_c, Ip_c


def test_theorem1_Mu_and_MI() -> None:
    u_list = ["01", "1"]
    mu, enc, Sig_c, Ip_c = build_Mu(u_list, "U")
    rules, st, acc = mu
    can, s0 = make_gjfa_accepts(set(), rules, st, acc)

    def in_Lpcp(w: str) -> bool:
        if w.count("#") != 1:
            return False
        lhs, rhs = w.split("#")
        if not lhs or any(ch not in Ip_c for ch in lhs) or any(ch not in "01" for ch in rhs):
            return False
        want = "".join(u_list[Ip_c.index(ch)][::-1] for ch in reversed(lhs))
        return rhs == want

    # Exhaustive check on ALL words over Sig_c (size 5) of length <= 5 (1 + 5 + 25 + 125 + 625 + 3125 = 3906!)
    checked = 0
    for L in range(6):
        for tup in itertools.product(Sig_c, repeat=L):
            w = "".join(tup)
            assert can(s0, w) == (not in_Lpcp(w)), (w, can(s0, w), in_Lpcp(w))
            checked += 1
    # Plus longer PCP words and near-misses (length up to 11)
    for idxs in [(0, 0), (0, 1), (1, 0), (0, 1, 0), (1, 1, 0)]:
        lhs = "".join(Ip_c[i] for i in idxs)
        rhs = "".join(u_list[i][::-1] for i in reversed(idxs))
        assert can(s0, lhs + "#" + rhs) is False
        assert can(s0, lhs + "#" + rhs[:-1]) is True
        assert can(s0, lhs + "#" + rhs + "0") is True
        flipped = rhs[:-1] + ("1" if rhs[-1] == "0" else "0")
        assert can(s0, lhs + "#" + flipped) is True
        checked += 4
    # Full M_I check: solvable PCP {(0, 01), (10, 0)} (solution: 0, 1 -> "010" != "001"; try {(1, 101), (10, 0), (011, 11)}: 0,2,1 -> "101110" vs "101110" wait: (1, 101) -> u=1, v=101; (10, 0): 0,1 -> 110 vs 1010; standard: u=["01","1","0"], v=["010","11","1"] -> sol [0,2]: "010" == "010"!)
    u_sol = ["01", "1", "0"]
    v_sol = ["0", "11", "10"]
    mu1, _, Sig3, Ip3 = build_Mu(u_sol, "U")
    mv1, _, _, _ = build_Mu(v_sol, "V")
    mi = gjfa_union(mu1, mv1)
    can_i, si = make_gjfa_accepts(set(), mi[0], mi[1], mi[2])
    sol_w = Ip3[0] + Ip3[2] + "#" + ("010")[::-1]  # u_2^R u_0^R == v_2^R v_0^R == "010"
    assert can_i(si, sol_w) is False
    assert can_i(si, Ip3[0] + "#" + "01"[::-1]) is True  # in L(M_v)
    assert can_i(si, Ip3[0] + "#" + "0"[::-1]) is True   # in L(M_u)
    assert can_i(si, "") is True
    print(f"  [OK] Theorem 1 M_u exact on ALL {checked} words (len<=5 + len<=11 near-misses) & M_I rejects PCP sol {sol_w}!")


def test_theorem2_and_3() -> None:
    # Check N_2 (|w|_a == |w|_b == |w|_c) over {x, a, b, c} for ALL words len <= 5 (1365)
    rules_n2 = [("qa", "x", "qa"), ("qa", "a", "qb"), ("qb", "b", "qc"), ("qc", "c", "qa")]
    can2, s2 = make_gjfa_accepts(set(), rules_n2, "qa", {"qa"})
    cnt2 = 0
    for L in range(6):
        for tup in itertools.product("xabc", repeat=L):
            w = "".join(tup)
            want = (w.count("a") == w.count("b") == w.count("c"))
            assert can2(s2, w) == want, w
            cnt2 += 1
    # Check N_D (pi_{a,b}(w) in D_1 = eps <-* ab) over {x, a, b} for ALL words len <= 6 (1093)
    rules_nd = [("qd", "x", "qd"), ("qd", "ab", "qd")]
    cand, sd = make_gjfa_accepts(set(), rules_nd, "qd", {"qd"})
    def in_dyck(w: str) -> bool:
        bal = 0
        for ch in w:
            if ch == "a": bal += 1
            elif ch == "b":
                bal -= 1
                if bal < 0: return False
        return bal == 0
    cntd = 0
    for L in range(7):
        for tup in itertools.product("xab", repeat=L):
            w = "".join(tup)
            assert cand(sd, w) == in_dyck(w), w
            cntd += 1
    assert cand(sd, "xab") is True and cand(sd, "xba") is False
    print(f"  [OK] Theorem 2 N_2 ({cnt2} words) & Theorem 3 N_D ({cntd} words, xab vs xba) 100% exact!")


def test_remark1_vorel_counterexample() -> None:
    # G = {A1 -> x A2, A2 -> y A1, A1 -> z}, start A1. L(G) = (xy)^* z, so yxz NOT in L(G)!
    # Encode A1='1', A2='2', b1='p', b2='q', x='x', y='y', z='z'
    t = "1p2q"
    P_BU = {"px2", "qy1", "pz"}
    P_NB = {"1p", "2q"}
    P_C = {"x1", "y1", "z1", "1p", "2q", "p2", "qx", "qy", "qz"}
    w0 = t + "y" + t + "x" + t + "z"
    # Verify ALL 2-letter factors of w0 belong to P_C!
    for i in range(len(w0) - 1):
        assert w0[i : i + 2] in P_C, w0[i : i + 2]
    # Verify w0 starts in Sigma_N and ends in Sigma_T
    assert w0[0] in "12" and w0[-1] in "xyz"
    # Verify exact 6-step deletion sequence in q_1 reducing w0 -> "1" (A_S)!
    steps = [
        ("qy1", "first", "1p2p2qx1p2qz"),
        ("1p",  "last",  "1p2p2qx2qz"),
        ("2q",  "first", "1p2px2qz"),
        ("px2", "first", "1p2qz"),
        ("2q",  "first", "1pz"),
        ("pz",  "first", "1"),
    ]
    cur = w0
    for fac, side, nxt in steps:
        assert fac in (P_BU | P_NB)
        pos = cur.find(fac) if side == "first" else cur.rfind(fac)
        assert pos != -1
        cur = cur[:pos] + cur[pos + len(fac) :]
        assert cur == nxt, (fac, cur, nxt)
    assert cur == "1"
    # Verify A_2 b_2 x (i.e. "2qx") has all 2-letter factors in P_C, starts in Sigma_N, ends in Sigma_T,
    # and cannot reach "1" in q_1!
    w_bad = "2qx"
    assert all(w_bad[i : i + 2] in P_C for i in range(len(w_bad) - 1))
    assert w_bad[0] in "12" and w_bad[-1] in "xyz"
    q1_rules = [("q1", v, "q1") for v in (P_BU | P_NB)] + [("q1", "1", "q4")]
    can_v, sv = make_gjfa_accepts(set(), q1_rules, "q1", {"q4"})
    assert can_v(sv, w0) is True
    assert can_v(sv, w_bad) is False
    print("  [OK] Remark 1 Vorel (1511.08642v1) Thm 5 counterexample verified (all 6 steps + P_C + rejected A2b2x)!")


def main() -> None:
    print("Running check-1 independent verifier for FPSV (arXiv:1511.08396v2 §6)...")
    test_theorem1_Mu_and_MI()
    test_theorem2_and_3()
    test_remark1_vorel_counterexample()
    print("PASS")


if __name__ == "__main__":
    main()
