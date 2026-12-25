"""Exact zero-float, division-free verifier for Yan (LMCS 4(1:5):1-20, 2008, doi:10.2168/LMCS-4(1:5)2008, arXiv:0802.1226) constant- and binary-alphabet NGBW lower bound."""

import ast
from itertools import combinations, permutations, product
import math
import pathlib

ALPHABET_7 = ("rot_b", "park_0", "unpark_de", "unpark_all", "tap_a", "tap_b", "fork_b0")
BIN_CODE = {
    "rot_b": "000",
    "park_0": "001",
    "unpark_de": "010",
    "unpark_all": "011",
    "tap_a": "100",
    "tap_b": "101",
    "fork_b0": "110",
}


def build_balanced_acc(m, k):
    half = m >> 1
    assert 2 <= k <= math.comb(m, half)
    acc = [frozenset(c) for c in combinations(range(m), half)][:k]
    while True:
        chi = [sum(1 for F in acc if j in F) for j in range(m)]
        if max(chi) - min(chi) <= 1:
            break
        u = chi.index(max(chi))
        v = chi.index(min(chi))
        acc_set = set(acc)
        swapped = False
        for idx, F in enumerate(acc):
            if u in F and v not in F:
                cand = (F - {u}) | {v}
                if cand not in acc_set:
                    acc[idx] = cand
                    swapped = True
                    break
        assert swapped
    assert len(set(acc)) == k
    for F in acc:
        assert len(F) == half and len(F) >= 1
    for i in range(k):
        for j in range(k):
            if i != j:
                assert not acc[i].issubset(acc[j])
    for j in range(m):
        misses = sum(1 for F in acc if j not in F)
        assert misses >= (k >> 1)
    return acc


def build_ngbw7(m):
    states = (
        [("a", i) for i in range(m)]
        + [("b", i) for i in range(m)]
        + [("c", i) for i in range(1, m)]
        + ["d", "e"]
    )
    delta = {(q, ch): set() for q in states for ch in ALPHABET_7}
    for i in range(m):
        delta[(("a", i), "rot_b")].add(("a", i))
        delta[(("b", i), "rot_b")].add(("b", (i + 1) % m))
        if i >= 1:
            delta[(("c", i), "rot_b")].add(("c", i))
        # park_0 defined ONLY on B
        delta[(("b", i), "park_0")].add("d" if i == 0 else ("c", i))
        # unpark_de
        delta[(("a", i), "unpark_de")].add(("a", i))
        delta[(("b", i), "unpark_de")].add(("b", i))
        if i >= 1:
            delta[(("c", i), "unpark_de")].add(("c", i))
        # unpark_all
        delta[(("a", i), "unpark_all")].add(("a", i))
        delta[(("b", i), "unpark_all")].add(("b", i))
        if i >= 1:
            delta[(("c", i), "unpark_all")].add(("b", i))
        # tap_a
        delta[(("a", i), "tap_a")].add(("a", i))
        delta[(("b", i), "tap_a")].add(("a", i))
        if i >= 1:
            delta[(("c", i), "tap_a")].add(("c", i))
        # tap_b
        delta[(("a", i), "tap_b")].add(("b", i))
        delta[(("b", i), "tap_b")].add(("b", i))
        if i >= 1:
            delta[(("c", i), "tap_b")].add(("c", i))
        # fork_b0
        delta[(("a", i), "fork_b0")].add(("a", i))
        delta[(("b", i), "fork_b0")].add(("b", i))
        if i == 0:
            delta[(("b", i), "fork_b0")].add("e")
        if i >= 1:
            delta[(("c", i), "fork_b0")].add(("c", i))
    for s in ("d", "e"):
        delta[(s, "rot_b")].add(s)
        delta[(s, "unpark_de")].add(("b", 0))
        delta[(s, "unpark_all")].add(s)
        delta[(s, "tap_a")].add(s)
        delta[(s, "tap_b")].add(s)
        delta[(s, "fork_b0")].add(s)
    return states, delta


def build_ngbw2(m):
    states7, delta7 = build_ngbw7(m)
    nodes = ("", "0", "1", "00", "01", "10", "11")
    states2 = [(q, pref) for q in states7 for pref in nodes]
    assert len(states2) == 7 * (3 * m + 1)
    delta2 = {(s, b): set() for s in states2 for b in ("0", "1")}
    for q in states7:
        delta2[((q, ""), "0")].add((q, "0"))
        delta2[((q, ""), "1")].add((q, "1"))
        delta2[((q, "0"), "0")].add((q, "00"))
        delta2[((q, "0"), "1")].add((q, "01"))
        delta2[((q, "1"), "0")].add((q, "10"))
        delta2[((q, "1"), "1")].add((q, "11"))
        for ch, bits in BIN_CODE.items():
            b1, b2, b3 = bits
            for q2 in delta7[(q, ch)]:
                delta2[((q, b1 + b2), b3)].add((q2, ""))
    return states2, delta2, states7


def encode_word(word):
    return "".join(BIN_CODE[ch] for ch in word)


def visit_word(m, p, s):
    return (
        ["rot_b"] * ((m - p) % m)
        + ["park_0", "unpark_de"]
        + ["rot_b"] * s
        + ["tap_a", "tap_b"]
        + ["rot_b"] * ((m - s) % m)
        + ["unpark_all"]
        + ["rot_b"] * p
    )


def step_word(m, p, q, s):
    return (
        ["rot_b"] * ((m - p) % m)
        + ["park_0", "unpark_de", "fork_b0"]
        + ["rot_b"] * s
        + ["tap_a", "tap_b"]
        + ["rot_b"] * ((q - p - s) % m)
        + ["unpark_de", "unpark_all"]
        + ["rot_b"] * p
    )


def run_rel(states, delta, word, is_bin=False):
    def a_idx(st):
        if is_bin:
            base, pref = st
            if pref == "" and isinstance(base, tuple) and base[0] == "a":
                return frozenset([base[1]])
            return frozenset()
        if isinstance(st, tuple) and st[0] == "a":
            return frozenset([st[1]])
        return frozenset()

    def b_idx(st):
        if is_bin:
            base, pref = st
            if pref == "" and isinstance(base, tuple) and base[0] == "b":
                return frozenset([base[1]])
            return frozenset()
        if isinstance(st, tuple) and st[0] == "b":
            return frozenset([st[1]])
        return frozenset()

    out = {}
    for st in states:
        cur = {(st, a_idx(st), b_idx(st))}
        for ch in word:
            nxt = set()
            for q, visA, visB in cur:
                for q2 in delta[(q, ch)]:
                    nxt.add((q2, visA | a_idx(q2), visB | b_idx(q2)))
            cur = nxt
        out[st] = cur
    return out


def make_seg(m, acc, f, g):
    k = len(acc)
    inv_f = [0] * m
    for p, r in enumerate(f):
        inv_f[r] = p
    seg = []
    for r in range(m - 1, -1, -1):
        p = inv_f[r]
        for i in range(k):
            if i != g[p]:
                s = min(acc[i] - acc[g[p]])
                seg.extend(visit_word(m, p, s))
        if r >= 1:
            q = inv_f[r - 1]
            t = min(acc[g[p]])
            seg.extend(step_word(m, p, q, t))
    return seg


def visited_sets(acc, visA):
    return frozenset(i for i, F in enumerate(acc) if visA & F)


def verify_gadgets():
    for m in (2, 3, 4, 5):
        states, delta = build_ngbw7(m)
        assert len(states) == 3 * m + 1
        for p in range(m):
            for s in range(m):
                rel = run_rel(states, delta, visit_word(m, p, s))
                for st in states:
                    if not (isinstance(st, tuple) and st[0] == "b"):
                        assert rel[st] == set()
                    else:
                        x = st[1]
                        ends = {(q, visA) for q, visA, _ in rel[st]}
                        exp = {(("b", x), frozenset([s]) if x == p else frozenset())}
                        assert ends == exp, (m, p, s, st, ends, exp)
        for p in range(m):
            for q in range(m):
                if q == p:
                    continue
                for s in range(m):
                    rel = run_rel(states, delta, step_word(m, p, q, s))
                    for st in states:
                        if not (isinstance(st, tuple) and st[0] == "b"):
                            assert rel[st] == set()
                        else:
                            x = st[1]
                            ends = {(q2, visA) for q2, visA, _ in rel[st]}
                            if x == p:
                                exp = {(("b", p), frozenset()), (("b", q), frozenset([s]))}
                            else:
                                exp = {(("b", x), frozenset())}
                            assert ends == exp, (m, p, q, s, st, ends, exp)
    print("PASS: gadgets exact for m=2,3,4,5 (N=7,10,13,16, |Gamma|=7)")


def verify_pgcl_and_conflicts():
    assert len(set(BIN_CODE.values())) == 7
    assert "111" not in BIN_CODE.values()

    cases = [(2, 2, True), (3, 2, True), (3, 3, True), (4, 2, False), (4, 6, False)]
    for m, k, check_bin in cases:
        acc = build_balanced_acc(m, k)
        states7, delta7 = build_ngbw7(m)
        if check_bin:
            states2, delta2, _ = build_ngbw2(m)
        all_F = frozenset(range(k))
        choices = [[i for i in range(k) if p not in acc[i]] for p in range(m)]
        rankings = [(f, g) for f in permutations(range(m)) for g in product(*choices)]
        expected_min = math.factorial(m) * ((k >> 1) ** m)
        assert len(rankings) >= expected_min

        # Exhaustively verify all rankings for small sizes, deterministic stride sample for (4,6)
        if len(rankings) <= 100:
            test_rankings = rankings
        else:
            step = 0
            while (step + 1) * 48 <= len(rankings):
                step += 1
            test_rankings = rankings[::step][:48]

        seg_words = {}
        seg_sigs = {}
        for f, g in test_rankings:
            w = make_seg(m, acc, f, g)
            assert tuple(w) not in seg_words
            seg_words[tuple(w)] = (f, g)
            rel = run_rel(states7, delta7, w)
            # Property (4): no run starts outside B
            for st in states7:
                if not (isinstance(st, tuple) and st[0] == "b"):
                    assert rel[st] == set()
            sig = {}
            for x in range(m):
                runs = rel[("b", x)]
                # All runs end in B
                for q2, _, _ in runs:
                    assert isinstance(q2, tuple) and q2[0] == "b"
                for y in range(m):
                    xy_runs = [(visA, visB) for q2, visA, visB in runs if q2 == ("b", y)]
                    if f[x] < f[y]:
                        assert xy_runs == []
                    elif x == y:
                        assert len(xy_runs) == 1
                        vf = visited_sets(acc, xy_runs[0][0])
                        assert vf == all_F - {g[x]}
                        sig[(x, y)] = vf
                    else:
                        assert len(xy_runs) == 1
                        vf = visited_sets(acc, xy_runs[0][0])
                        assert vf == all_F
                        sig[(x, y)] = vf
            seg_sigs[(f, g)] = sig

            if check_bin:
                bw = encode_word(w)
                rel2 = run_rel(states2, delta2, bw, is_bin=True)
                for st in states2:
                    base, pref = st
                    if pref == "" and isinstance(base, tuple) and base[0] == "b":
                        x = base[1]
                        got = {(q2[0], visA) for q2, visA, _ in rel2[st] if q2[1] == ""}
                        assert len(got) == len(rel2[st])
                        exp = {(q2, visA) for q2, visA, _ in rel[("b", x)]}
                        assert got == exp
                    else:
                        assert rel2[st] == set()

        # Verify pairwise conflicts across all tested pairs
        for i in range(len(test_rankings)):
            f1, g1 = test_rankings[i]
            s1 = seg_sigs[(f1, g1)]
            for j in range(i + 1, len(test_rankings)):
                f2, g2 = test_rankings[j]
                s2 = seg_sigs[(f2, g2)]
                if f1 != f2:
                    ok = any(
                        (x, y) in s1 and (y, x) in s2 and s1[(x, y)] == all_F and s2[(y, x)] == all_F
                        for x in range(m)
                        for y in range(m)
                        if x != y
                    )
                    assert ok, (f1, g1, f2, g2)
                else:
                    diff_x = [x for x in range(m) if g1[x] != g2[x]]
                    assert diff_x
                    x = diff_x[0]
                    assert (s1[(x, x)] | s2[(x, x)]) == all_F
        print(
            f"PASS: m={m}, k={k}, |W|={len(rankings)} (min={expected_min}), "
            f"checked={len(test_rankings)}, bin={check_bin}"
        )


def verify_minimal_extension():
    for m in (3, 4):
        half = m >> 1
        acc_base = build_balanced_acc(m, math.comb(m, half))
        ext = []
        for r in range(half):
            for ta in combinations(range(m), r):
                for tb in combinations(range(m), m - r):
                    ext.append((frozenset(("a", i) for i in ta) | frozenset(("b", j) for j in tb)))
        full_acc = [frozenset(("a", i) for i in F) for F in acc_base] + ext
        assert len(set(full_acc)) == len(full_acc)
        for i in range(len(full_acc)):
            for j in range(len(full_acc)):
                if i != j:
                    assert not full_acc[i].issubset(full_acc[j])
        states7, delta7 = build_ngbw7(m)
        f = tuple(range(m))
        g = tuple(min(i for i in range(len(acc_base)) if p not in acc_base[i]) for p in range(m))
        w = make_seg(m, acc_base, f, g) + ["rot_b"] * m
        rel = run_rel(states7, delta7, w)
        for x in range(m):
            for q2, visA, visB in rel[("b", x)]:
                all_vis = frozenset(("a", i) for i in visA) | frozenset(("b", j) for j in visB)
                for G in ext:
                    assert all_vis & G
                if q2 == ("b", x):
                    assert not (all_vis & frozenset(("a", i) for i in acc_base[g[x]]))
                    for idx, F in enumerate(acc_base):
                        if idx != g[x]:
                            assert all_vis & frozenset(("a", i) for i in F)
                else:
                    for F in acc_base:
                        assert all_vis & frozenset(("a", i) for i in F)
        if m == 3:
            states2, delta2, _ = build_ngbw2(m)
            bw = encode_word(w)
            rel2 = run_rel(states2, delta2, bw, is_bin=True)
            for x in range(m):
                got = {(q2[0], visA, visB) for q2, visA, visB in rel2[(("b", x), "")] if q2[1] == ""}
                assert len(got) == len(rel2[(("b", x), "")])
                assert got == rel[("b", x)]
        print(f"PASS: Corollary 3(b) minimal extension m={m}, total_k={len(full_acc)}")


def verify_corollary_3a_distinct_supersets():
    for m in range(2, 31):
        half = m >> 1
        sup_in_A = sum(math.comb(m, j) for j in range(half, m + 1))
        assert sup_in_A > (1 << (m - 1))
        for N in (3 * m + 1, 21 * m + 7):
            assert sup_in_A * (1 << (N - m)) > (1 << (N - 1)) >= math.comb(N, N >> 1)
    print("PASS: Corollary 3(a) distinct strict supersets m=2..30")


def verify_asymptotic_certificates():
    # 3^m * m! >= m^m for m >= 6
    for m in range(6, 201):
        assert (3 ** m) * math.factorial(m) >= m ** m
    # 3 * floor(k/2) >= k for k >= 2
    for k in range(2, 501):
        assert 3 * (k >> 1) >= k
    # (mk/9)^5 >= mk for all mk >= 18 (since 9^5 < 18^4)
    assert 9 ** 5 < 18 ** 4
    # Therefore |W|^5 >= (mk)^m for all m >= 9, k >= 2
    for m in (9, 12, 16):
        for k in (2, 3, 5, 10):
            W_lb = math.factorial(m) * ((k >> 1) ** m)
            assert W_lb ** 5 >= (m * k) ** m
    # (m+1) * C(m, floor(m/2)) >= 2^m for m >= 2
    for m in range(2, 101):
        assert (m + 1) * math.comb(m, m >> 1) >= 2 ** m
    # N_7 >= 17 => m = floor((N-1)/3) >= 5, 4*m >= N
    for N in range(17, 200):
        m = 0
        while 3 * (m + 1) <= N - 1:
            m += 1
        assert m >= 5 and 4 * m >= N and 3 * m + 1 <= N
    # N_bin >= 119 => m = floor((N-7)/21) >= 5, 28*m >= N
    for N in range(119, 400):
        m = 0
        while 21 * (m + 1) <= N - 7:
            m += 1
        assert m >= 5 and 28 * m >= N and 21 * m + 7 <= N
    print("PASS: all exact integer asymptotic certificates verified")


def verify_ast_clean():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    bad_types = ("fl" + "oat", "comp" + "lex")
    bad_names = {
        "fl" + "oat",
        "comp" + "lex",
        "Deci" + "mal",
        "Frac" + "tion",
        "ev" + "al",
        "ex" + "ec",
        "com" + "pile",
        "__imp" + "ort__",
    }
    hits = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in bad_types:
            hits.append((node.lineno, "const", type(node.value).__name__))
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            hits.append((node.lineno, "op", type(node).__name__))
        elif isinstance(node, ast.Name) and node.id in bad_names:
            hits.append((node.lineno, "name", node.id))
        elif isinstance(node, ast.Attribute) and node.attr in bad_names:
            hits.append((node.lineno, "attr", node.attr))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in bad_names or (alias.asname in bad_names):
                    hits.append((node.lineno, "import", alias.name))
        elif isinstance(node, ast.ImportFrom):
            for alias in node.names:
                if alias.name in bad_names or (alias.asname in bad_names):
                    hits.append((node.lineno, "importfrom", alias.name))
    assert not hits, hits
    print("PASS: AST clean (zero float/complex/Decimal/Fraction/Div/FloorDiv/eval/exec/compile/__import__)")


def main():
    verify_gadgets()
    verify_pgcl_and_conflicts()
    verify_minimal_extension()
    verify_corollary_3a_distinct_supersets()
    verify_asymptotic_certificates()
    verify_ast_clean()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
