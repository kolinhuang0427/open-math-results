"""Exact zero-float verification for kucuk-1509.03712-inkdot-half-n.

Pure stdlib (ast/itertools/pathlib/random), zero floating-point arithmetic,
zero division operators.
Suites:
  1. Exact simulation of the 3-state DFA M_0 on all binary words w in {0,1}^n.
  2. Exact integer binomial inequalities via Pascal's triangle (at-most,
     exact-count, general f>g, VoR §3 p. 5 Remark).
  3. Concrete diagonalization constructing S_n in A_k \\ F_k against real DFAs
     (direct, flipped, parity-toggle, run-check, random 2..5-state DFAs) for n=2,4,6.
  4. Concrete VoR §3 p. 5 Remark sanity check (n=4, f=4, g=3, plus
     2*sum_{<=floor(n/2)} identity).
"""

import ast
import itertools
import pathlib
import random


def ast_self_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed = {"ast", "itertools", "pathlib", "random"}
    banned_mods = {"deci" + "mal", "frac" + "tions", "cm" + "ath", "ma" + "th"}
    banned_syms = banned_mods | {
        "fl" + "oat",
        "comp" + "lex",
        "Deci" + "mal",
        "Frac" + "tion",
        "true" + "div",
        "floor" + "div",
        "ev" + "al",
        "ex" + "ec",
        "comp" + "ile",
        "__im" + "port__",
    }
    banned_const_types = {"fl" + "oat", "comp" + "lex"}
    imports = set()
    viols = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                mod = a.name.split(".")[0]
                imports.add(mod)
                if mod in banned_mods or a.name in banned_syms:
                    viols.append(("Import", a.name))
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                mod = node.module.split(".")[0]
                imports.add(mod)
                if mod in banned_mods or node.module in banned_syms:
                    viols.append(("ImportFrom", node.module))
            for a in node.names:
                if a.name in banned_syms:
                    viols.append(("ImportFromName", a.name))
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in banned_const_types:
                viols.append(("Constant", node.value))
        elif isinstance(node, ast.Name):
            if node.id in banned_syms:
                viols.append(("Name", node.id))
        elif isinstance(node, ast.Attribute):
            if node.attr in banned_syms:
                viols.append(("Attribute", node.attr))
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            viols.append(("DivOp", type(node).__name__))
    assert imports <= allowed, f"Unexpected imports: {imports - allowed}"
    assert not viols, f"AST violations: {viols}"
    print("AST_SELF_AUDIT=PASS")


def build_pascal(max_n):
    rows = [[1]]
    for n in range(1, max_n + 1):
        prev = rows[-1]
        row = [1] + [prev[j - 1] + prev[j] for j in range(1, n)] + [1]
        rows.append(row)
    return rows


# Symbols in Sigma_odot = {'0', '1', '0.', '1.'}
SIGMA_ODOT = ("0", "1", "0.", "1.")


def mark_word(word, advice_set):
    """word is tuple of '0'/'1'; advice_set is set/frozenset of 1-based positions."""
    return tuple(ch + "." if (idx + 1) in advice_set else ch for idx, ch in enumerate(word))


def run_dfa(dfa, marked_word):
    """dfa = (start_state, accept_set, trans_dict[(state, sym)] -> next_state)."""
    st, acc, trans = dfa
    for sym in marked_word:
        st = trans[(st, sym)]
    return st in acc


def make_m0():
    """3-state DFA accepting iff exactly one '1' and it is dotted."""
    trans = {}
    for sym in ("0", "0."):
        trans[(0, sym)] = 0
        trans[(1, sym)] = 1
        trans[(2, sym)] = 2
    trans[(0, "1.")] = 1
    trans[(0, "1")] = 2
    trans[(1, "1")] = 2
    trans[(1, "1.")] = 2
    trans[(2, "1")] = 2
    trans[(2, "1.")] = 2
    return (0, frozenset([1]), trans)


def make_m0_flipped():
    """3-state DFA accepting iff exactly one '1' and it is UNDOTTED."""
    trans = {}
    for sym in ("0", "0."):
        trans[(0, sym)] = 0
        trans[(1, sym)] = 1
        trans[(2, sym)] = 2
    trans[(0, "1")] = 1
    trans[(0, "1.")] = 2
    trans[(1, "1")] = 2
    trans[(1, "1.")] = 2
    trans[(2, "1")] = 2
    trans[(2, "1.")] = 2
    return (0, frozenset([1]), trans)


def make_parity_toggle_dfa():
    """4-state DFA accepting iff exactly one '1' and running dot parity up to that '1' is odd."""
    # States: (seen_1, parity) in {(0,0),(0,1),(1,0),(1,1)}, plus sink 4.
    trans = {}
    for p in (0, 1):
        trans[((0, p), "0")] = (0, p)
        trans[((0, p), "0.")] = (0, 1 - p)
        trans[((0, p), "1")] = (1, p) if p == 1 else 4
        trans[((0, p), "1.")] = (1, 1 - p) if (1 - p) == 1 else 4
        trans[((1, p), "0")] = (1, p)
        trans[((1, p), "0.")] = (1, 1 - p)
        trans[((1, p), "1")] = 4
        trans[((1, p), "1.")] = 4
    for sym in SIGMA_ODOT:
        trans[(4, sym)] = 4
    return ((0, 0), frozenset([(1, 0), (1, 1)]), trans)


def make_prev_or_curr_dot_dfa():
    """Accepts iff exactly one '1' and either current or previous cell is dotted."""
    # States: (seen_1, prev_dot) in {0,1}x{0,1}, sink 4.
    trans = {}
    for pd in (0, 1):
        trans[((0, pd), "0")] = (0, 0)
        trans[((0, pd), "0.")] = (0, 1)
        trans[((0, pd), "1")] = (1, 0) if pd == 1 else 4
        trans[((0, pd), "1.")] = (1, 1)
        trans[((1, pd), "0")] = (1, 0)
        trans[((1, pd), "0.")] = (1, 1)
        trans[((1, pd), "1")] = 4
        trans[((1, pd), "1.")] = 4
    for sym in SIGMA_ODOT:
        trans[(4, sym)] = 4
    return ((0, 0), frozenset([(1, 0), (1, 1)]), trans)


def make_random_dfa(rng, num_states):
    trans = {}
    for q in range(num_states):
        for sym in SIGMA_ODOT:
            trans[(q, sym)] = rng.randrange(num_states)
    acc = frozenset(q for q in range(num_states) if rng.randrange(2) == 1)
    return (0, acc, trans)


def realized_subset(dfa, n, advice_set):
    out = []
    for i in range(1, n + 1):
        w = tuple("1" if j == i else "0" for j in range(1, n + 1))
        if run_dfa(dfa, mark_word(w, advice_set)):
            out.append(i)
    return frozenset(out)


def subsets_of_size(n, r):
    return [frozenset(c) for c in itertools.combinations(range(1, n + 1), r)]


def subsets_up_to(n, max_r):
    out = []
    for r in range(0, max_r + 1):
        out.extend(subsets_of_size(n, r))
    return out


def suite_1_m0_correctness():
    m0 = make_m0()
    rng = random.Random(20261222)
    checked = 0
    for n in range(0, 7):
        if n <= 4:
            sub_list = subsets_up_to(n, n)
        else:
            sub_list = [frozenset(), frozenset(range(1, n + 1))]
            for _ in range(12):
                k = rng.randint(0, n)
                sub_list.append(frozenset(rng.sample(range(1, n + 1), k)))
        words = list(itertools.product(("0", "1"), repeat=n))
        for s in sub_list:
            for w in words:
                got = run_dfa(m0, mark_word(w, s))
                ones = [idx + 1 for idx, ch in enumerate(w) if ch == "1"]
                exp = (len(ones) == 1 and ones[0] in s)
                assert got == exp, f"M0 mismatch n={n}, s={s}, w={w}: got={got}, exp={exp}"
                checked += 1
    print(f"SUITE 1 PASS: M0 exact on {checked} (n, S, w) triples (n=0..6)")


def suite_2_combinatorial():
    pascal = build_pascal(80)

    def comb(n, r):
        return pascal[n][r]

    for k in range(1, 41):
        a_le = sum(comb(2 * k, j) for j in range(k + 1))
        b_le = sum(comb(2 * k, j) for j in range(k))
        assert a_le - b_le == comb(2 * k, k) >= 2
        a_eq = comb(2 * k, k)
        b_eq = comb(2 * k, k - 1)
        assert a_eq * k == b_eq * (k + 1) and a_eq > b_eq

    # General f > g inequality
    gen_checks = 0
    for n in range(1, 21):
        for f in range(1, n + 1):
            for g in range(0, f):
                af = sum(comb(n, j) for j in range(f + 1))
                bg = sum(comb(n, j) for j in range(g + 1))
                assert af > bg
                gen_checks += 1

    # Remark 2 identities
    for n in range(2, 41):
        half = n >> 1
        assert (1 << n) > (1 << n) - 1 >= sum(comb(n, j) for j in range(half + 1))
    for n in range(1, 41):
        half = n >> 1
        if (n & 1) == 0:
            assert 2 * sum(comb(n, j) for j in range(half + 1)) == (1 << n) + comb(n, half)
        else:
            assert 2 * sum(comb(n, j) for j in range(half + 1)) == (1 << n)

    print(f"SUITE 2 PASS: exact binomial gaps (k=1..40, {gen_checks} general (n,f,g), Remark 2)")


def suite_3_concrete_diagonalization():
    m0 = make_m0()
    rng = random.Random(150903712)
    dfas = [
        ("M0", m0),
        ("M0_flip", make_m0_flipped()),
        ("parity_toggle", make_parity_toggle_dfa()),
        ("prev_or_curr_dot", make_prev_or_curr_dot_dfa()),
    ]
    for idx in range(6):
        dfas.append((f"rand_q{2 + idx % 4}_{idx}", make_random_dfa(rng, 2 + idx % 4)))

    # Verify diagonal witness exists and works for all DFAs at n=2k (k=1,2,3)
    # under (1) at-most k vs k-1, (2) exact k vs k-1, and (3) f=n vs g=n-1.
    witness_cnt = 0
    for k in (1, 2, 3):
        n = 2 * k
        a_le = set(subsets_up_to(n, k))
        t_le = subsets_up_to(n, k - 1)
        a_eq = set(subsets_of_size(n, k))
        t_eq = subsets_of_size(n, k - 1)
        a_full = set(subsets_up_to(n, n))
        t_nm1 = subsets_up_to(n, n - 1)
        for name, dfa in dfas:
            # (1) at-most k vs k-1
            f_le = {realized_subset(dfa, n, t) for t in t_le}
            diff_le = sorted(a_le - f_le, key=lambda s: (len(s), sorted(s)))
            assert diff_le, f"empty diff_le for {name} k={k}"
            s_le = diff_le[0]
            assert len(s_le) <= k
            assert realized_subset(m0, n, s_le) == s_le
            assert all(realized_subset(dfa, n, t) != s_le for t in t_le)

            # (2) exact k vs k-1
            f_eq = {realized_subset(dfa, n, t) for t in t_eq}
            diff_eq = sorted(a_eq - f_eq, key=lambda s: sorted(s))
            assert diff_eq, f"empty diff_eq for {name} k={k}"
            s_eq = diff_eq[0]
            assert len(s_eq) == k
            assert realized_subset(m0, n, s_eq) == s_eq
            assert all(realized_subset(dfa, n, t) != s_eq for t in t_eq)

            # (3) f=n vs g=n-1
            f_nm1 = {realized_subset(dfa, n, t) for t in t_nm1}
            diff_nm1 = sorted(a_full - f_nm1, key=lambda s: (len(s), sorted(s)))
            assert diff_nm1, f"empty diff_nm1 for {name} k={k}"
            s_nm1 = diff_nm1[0]
            assert realized_subset(m0, n, s_nm1) == s_nm1
            assert all(realized_subset(dfa, n, t) != s_nm1 for t in t_nm1)
            witness_cnt += 1

    print(f"SUITE 3 PASS: {witness_cnt} concrete (k, DFA) x 3 diagonal separations verified")


def suite_4_remark2_n4():
    n = 4
    m0 = make_m0()
    m0f = make_m0_flipped()
    pt = make_parity_toggle_dfa()
    all_16 = set(subsets_up_to(n, n))
    t_le3 = subsets_up_to(n, 3)

    assert {realized_subset(m0, n, t) for t in subsets_up_to(n, n)} == all_16
    miss_m0 = all_16 - {realized_subset(m0, n, t) for t in t_le3}
    miss_m0f = all_16 - {realized_subset(m0f, n, t) for t in t_le3}
    miss_pt = all_16 - {realized_subset(pt, n, t) for t in t_le3}
    assert miss_m0 == {frozenset([1, 2, 3, 4])}
    assert miss_m0f == {frozenset()}
    assert len(miss_pt) >= 1
    print(f"SUITE 4 PASS: VoR §3 p. 5 Remark at n=4 (miss_M0=full, miss_M0f=empty, miss_pt={len(miss_pt)})")


if __name__ == "__main__":
    ast_self_audit()
    suite_1_m0_correctness()
    suite_2_combinatorial()
    suite_3_concrete_diagonalization()
    suite_4_remark2_n4()
    print("ALL SUITES PASS")
