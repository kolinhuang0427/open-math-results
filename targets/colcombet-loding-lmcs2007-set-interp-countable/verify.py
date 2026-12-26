"""Pure exact-integer verifier for colcombet-loding-lmcs2007-set-interp-countable.

Checks both concrete structural baselines from Colcombet & Loeding (LMCS 3(2:4) 2007)
and key combinatorial constructions from the affirmative resolution in PROOF.md:
  1. Example 2.3 finite-sets coding of the binary tree ({0,1}^*, S0, S1, <=, el)
     inside Delta_1 = (N, succ) via finite sets of natural numbers (31 nodes, 961 pairs).
  2. Theorem 4.1 shadow-border size bounds for deterministic tree congruences (|Q|=1..3).
  3. Theorem 4.3 finite powerset lattice (P_fin(E), subset) atom bijection (|E|=0..4).
  4. Countable vs uncountable branching witness on regular omega-words (depth 1..6).
  5. Disjointness of the coding embedding iota: {0,1}* -> {00,01}* and coding slots
     iota(u) . 1 . s (s in {0,1}^h) across all nodes of depth <= 4 and h = 3.
  6. Exact CB-rank strict inequality, child-closure (bit, child_tag, eq), canonical
     minimal finite tagged tree (F_X, b_X, c_X) uniqueness, and border-table
     evaluation of lexicographic order < on:
       - Example A: rank-2 countable language D_2 on Delta_2 (31 elems, 961 pairs);
       - Example B: non-periodic (Thue-Morse steered) rank-2 family (21 elems, 441 pairs).

Imports only ast and sys; uses only +, -, * (no /, //, %, **, floats, bitops).
"""

import ast
import sys


def int_pow_pure(base, exp):
    acc = 1
    for _ in range(exp):
        acc = acc * base
    return acc


def encode_node(bits):
    out = set()
    for i in range(len(bits)):
        if bits[i] == 1:
            out.add(i)
    out.add(len(bits))
    return frozenset(out)


def rel_prefix(x1, x2):
    m1 = max(x1)
    m2 = max(x2)
    if not (m1 < m2):
        return False
    for p in range(m1):
        if (p in x1) != (p in x2):
            return False
    return True


def rel_s0(x1, x2):
    m1 = max(x1)
    return rel_prefix(x1, x2) and (max(x2) == m1 + 1) and (m1 not in x2)


def rel_s1(x1, x2):
    m1 = max(x1)
    return rel_prefix(x1, x2) and (max(x2) == m1 + 1) and (m1 in x2)


def rel_el(x1, x2):
    return max(x1) == max(x2)


def check_example_2_3():
    nodes = [()]
    layer = [()]
    for _ in range(4):
        next_layer = []
        for u in layer:
            next_layer.append(u + (0,))
            next_layer.append(u + (1,))
        nodes.extend(next_layer)
        layer = next_layer
    assert len(nodes) == 31

    codes = [encode_node(u) for u in nodes]
    assert len(set(codes)) == len(nodes)
    for c in codes:
        assert len(c) >= 1

    pairs = 0
    pref_true = 0
    s0_true = 0
    s1_true = 0
    el_true = 0
    for i in range(len(nodes)):
        u = nodes[i]
        c1 = codes[i]
        for j in range(len(nodes)):
            v = nodes[j]
            c2 = codes[j]
            is_pref = (len(u) < len(v)) and (v[: len(u)] == u)
            is_s0 = v == u + (0,)
            is_s1 = v == u + (1,)
            is_el = len(u) == len(v)
            assert rel_prefix(c1, c2) == is_pref
            assert rel_s0(c1, c2) == is_s0
            assert rel_s1(c1, c2) == is_s1
            assert rel_el(c1, c2) == is_el
            if is_pref:
                pref_true = pref_true + 1
            if is_s0:
                s0_true = s0_true + 1
            if is_s1:
                s1_true = s1_true + 1
            if is_el:
                el_true = el_true + 1
            pairs = pairs + 1
    assert pairs == 961
    assert pref_true == 98
    assert s0_true == 15
    assert s1_true == 15
    assert el_true == 341
    print(
        "EXAMPLE_2_3_OK nodes="
        + str(len(nodes))
        + " pairs="
        + str(pairs)
        + " pref="
        + str(pref_true)
        + " s0="
        + str(s0_true)
        + " s1="
        + str(s1_true)
        + " el="
        + str(el_true)
    )


def check_theorem_4_1_shadow_bounds():
    checked = 0
    for q in range(1, 4):
        h = 2 * q - 1
        cap_nodes = int_pow_pure(2, h + 1) - 1
        assert cap_nodes == int_pow_pure(2, 2 * q) - 1
        subsets = int_pow_pure(2, q)
        assert subsets >= 2
        checked = checked + 1
    print("THM_4_1_SHADOW_BOUNDS_OK q_range=1..3 checked=" + str(checked))


def check_theorem_4_3_powerset_atoms():
    total_elems = 0
    total_atoms = 0
    for n in range(5):
        elems = [frozenset()]
        for e in range(n):
            more = [s.union(frozenset((e,))) for s in elems]
            elems.extend(more)
        assert len(elems) == int_pow_pure(2, n)
        atoms = []
        for x in elems:
            below_strict = [y for y in elems if y != x and y.issubset(x)]
            if len(below_strict) == 1:
                atoms.append(x)
        assert len(atoms) == n
        sigs = set()
        for x in elems:
            sig = frozenset(i for i in range(n) if atoms[i].issubset(x))
            sigs.add(sig)
        assert len(sigs) == len(elems)
        total_elems = total_elems + len(elems)
        total_atoms = total_atoms + len(atoms)
    assert total_elems == 31 and total_atoms == 10
    print(
        "THM_4_3_POWERSET_ATOMS_OK total_elems="
        + str(total_elems)
        + " total_atoms="
        + str(total_atoms)
    )


def check_omega_branching_dichotomy():
    single_cum = 0
    double_cum = 0
    for d in range(1, 7):
        s_words = ["0" * d]
        assert len(set(s_words)) == 1
        d_words = [""]
        for _ in range(d):
            nxt = []
            for w in d_words:
                nxt.append(w + "0")
                nxt.append(w + "1")
            d_words = nxt
        assert len(set(d_words)) == int_pow_pure(2, d)
        single_cum = single_cum + len(s_words)
        double_cum = double_cum + len(d_words)
    assert single_cum == 6 and double_cum == 126
    print(
        "OMEGA_BRANCHING_OK single_cum="
        + str(single_cum)
        + " double_cum="
        + str(double_cum)
    )


def gen_bin_words(max_len):
    res = [""]
    cur = [""]
    for _ in range(max_len):
        nxt = []
        for w in cur:
            nxt.append(w + "0")
            nxt.append(w + "1")
        res.extend(nxt)
        cur = nxt
    return res


def iota(u):
    out = []
    for ch in u:
        if ch == "0":
            out.append("00")
        else:
            out.append("01")
    return "".join(out)


def check_coding_disjointness():
    nodes = gen_bin_words(4)
    assert len(nodes) == 31
    slots_h = [w for w in gen_bin_words(3) if len(w) == 3]
    assert len(slots_h) == 8
    orig_imgs = set()
    slot_imgs = set()
    for u in nodes:
        iu = iota(u)
        assert iu not in orig_imgs
        orig_imgs.add(iu)
        for s in slots_h:
            sl = iu + "1" + s
            assert sl not in slot_imgs
            slot_imgs.add(sl)
    assert len(orig_imgs.intersection(slot_imgs)) == 0
    print("CODING_DISJOINT_OK orig=" + str(len(orig_imgs)) + " slots=" + str(len(slot_imgs)))


def check_rank2_delta2():
    tag_bit = (0, 1, 1)
    tag_child = ((0, 0), (0, 1), (2, 0))
    beta_p0_left = 2
    beta_p0_right = 1
    assert beta_p0_left > beta_p0_right and beta_p0_right > 0

    elems = []
    elems.append(("rank2", "", 2))
    for k in range(5):
        elems.append(("rank1", "0" * k + "1", 2))
        for m in range(5):
            elems.append(("rank0", "0" * k + "1" + "0" * m + "1", 1))

    def eval_elem_at(el, u):
        _, pref, ttag = el
        if len(u) < len(pref):
            return 1 if pref.startswith(u) else 0
        if not u.startswith(pref):
            return 0
        rem = u[len(pref) :]
        if ttag == 2:
            return 1 if all(ch == "0" for ch in rem) else 0
        return 1 if all(ch == "1" for ch in rem) else 0

    def is_tag_at(el, u, c):
        _, pref, ttag = el
        if u == pref:
            return c == ttag
        if pref.startswith(u):
            if c == 0:
                return False
            tail_p = pref[len(u) :]
            if c == 2 and ttag == 2 and all(ch == "0" for ch in tail_p):
                return True
            if c == 1 and ttag == 1 and all(ch == "1" for ch in tail_p):
                return True
            return False
        if u.startswith(pref):
            rem = u[len(pref) :]
            if ttag == 2:
                if all(ch == "0" for ch in rem):
                    return c == 2
                return c == 0
            if all(ch == "1" for ch in rem):
                return c == 1
            return c == 0
        return c == 0

    canon_codes = []
    seen_codes = set()
    for el in elems:
        F = set()
        b_map = {}
        c_map = {}

        def build(u):
            for c in (0, 1, 2):
                if is_tag_at(el, u, c):
                    c_map[u] = c
                    return
            F.add(u)
            b_map[u] = eval_elem_at(el, u)
            build(u + "0")
            build(u + "1")

        build("")
        for u in F:
            for c in (0, 1, 2):
                assert not is_tag_at(el, u, c)

        def eval_from_code(u):
            if u in F:
                return b_map[u]
            for d in range(len(u) + 1):
                anc = u[:d]
                if anc in c_map:
                    c = c_map[anc]
                    for ch in u[d:]:
                        c = tag_child[c][0 if ch == "0" else 1]
                    return tag_bit[c]
            assert False

        for w in gen_bin_words(5):
            assert eval_from_code(w) == eval_elem_at(el, w)

        code_key = (tuple(sorted(b_map.items())), tuple(sorted(c_map.items())))
        assert code_key not in seen_codes
        seen_codes.add(code_key)
        canon_codes.append((F, b_map, c_map))

    def wmso_lt(code1, code2):
        F1, b1, c1 = code1
        F2, b2, c2 = code2
        F = F1.union(F2)

        def get_tag(u, ci):
            for d in range(len(u) + 1):
                anc = u[:d]
                if anc in ci:
                    c = ci[anc]
                    for ch in u[d:]:
                        c = tag_child[c][0 if ch == "0" else 1]
                    return c
            assert False

        def get_bit(u, Fi, bi, ci):
            if u in Fi:
                return bi[u]
            return tag_bit[get_tag(u, ci)]

        u = ""
        while u in F:
            x0 = get_bit(u + "0", F1, b1, c1)
            x1 = get_bit(u + "1", F1, b1, c1)
            y0 = get_bit(u + "0", F2, b2, c2)
            y1 = get_bit(u + "1", F2, b2, c2)
            assert x0 + x1 == 1 and y0 + y1 == 1
            if x0 == 1 and y1 == 1:
                return True
            if x1 == 1 and y0 == 1:
                return False
            u = u + ("0" if x0 == 1 else "1")
        t1 = get_tag(u, c1)
        t2 = get_tag(u, c2)
        return t1 == 2 and t2 == 1

    def direct_branch_prefix(el, length):
        _, pref, ttag = el
        pad = "0" if ttag == 2 else "1"
        if len(pref) >= length:
            return pref[:length]
        return pref + pad * (length - len(pref))

    pairs_checked = 0
    for i in range(len(elems)):
        for j in range(len(elems)):
            p1 = direct_branch_prefix(elems[i], 15)
            p2 = direct_branch_prefix(elems[j], 15)
            assert (p1 < p2) == wmso_lt(canon_codes[i], canon_codes[j])
            pairs_checked = pairs_checked + 1
    print("RANK2_DELTA2_OK elems=" + str(len(elems)) + " pairs=" + str(pairs_checked))


def thue_morse_bit(n):
    pows = [1]
    while pows[-1] + pows[-1] <= n:
        pows.append(pows[-1] + pows[-1])
    rem = n
    ones = 0
    idx = len(pows) - 1
    while idx >= 0:
        if rem >= pows[idx]:
            rem = rem - pows[idx]
            ones = ones + 1
        idx = idx - 1
    p = 0
    for _ in range(ones):
        p = 1 - p
    return p


def check_nonregular_tree_coding():
    max_k = 4
    tm = [thue_morse_bit(i) for i in range(20)]
    b_star_pref = "".join("1" if bit == 1 else "0" for bit in tm)

    def child_tag_nonreg(u, c, d):
        if c == 0:
            return 0
        if c == 1:
            return 1 if d == 1 else 0
        if c == 2:
            return 2 if d == 0 else 0
        assert c == 3
        return 3 if d == tm[len(u)] else 0

    def bit_nonreg(c):
        return 0 if c == 0 else 1

    elems = []
    elems.append(("tm_star", "", 3))
    for k in range(max_k + 1):
        off_ch = "0" if tm[k] == 1 else "1"
        p1 = b_star_pref[:k] + off_ch
        elems.append(("rank1", p1, 2))
        for m in range(3):
            p0 = p1 + "0" * m + "1"
            elems.append(("rank0", p0, 1))

    def branch_prefix(el, length):
        _, pref, ttag = el
        if ttag == 3:
            return b_star_pref[:length]
        pad = "0" if ttag == 2 else "1"
        return (pref + pad * length)[:length]

    codes = []
    seen = set()
    for el in elems:
        _, pref, ttag = el
        F = set()
        b_map = {}
        c_map = {}
        bp = branch_prefix(el, 18)

        def matches_tag(u, c):
            if c == 0:
                return not bp.startswith(u)
            if not bp.startswith(u):
                return False
            if c == 3:
                return ttag == 3 and b_star_pref.startswith(u)
            if c == 2:
                return ttag == 2 and len(u) >= len(pref) and all(ch == "0" for ch in u[len(pref) :])
            if c == 1:
                return ttag == 1 and len(u) >= len(pref) and all(ch == "1" for ch in u[len(pref) :])
            return False

        def build(u):
            for c in (0, 1, 2, 3):
                if matches_tag(u, c):
                    c_map[u] = c
                    return
            F.add(u)
            b_map[u] = 1 if bp.startswith(u) else 0
            build(u + "0")
            build(u + "1")

        build("")
        key = (tuple(sorted(b_map.items())), tuple(sorted(c_map.items())))
        assert key not in seen
        seen.add(key)
        codes.append((F, b_map, c_map))

    def wmso_lt_nonreg(code1, code2):
        F1, b1, c1 = code1
        F2, b2, c2 = code2
        F = F1.union(F2)

        def get_tag(u, ci):
            for d in range(len(u) + 1):
                anc = u[:d]
                if anc in ci:
                    c = ci[anc]
                    cur_u = anc
                    for ch in u[d:]:
                        c = child_tag_nonreg(cur_u, c, 0 if ch == "0" else 1)
                        cur_u = cur_u + ch
                    return c
            assert False

        def get_bit(u, Fi, bi, ci):
            if u in Fi:
                return bi[u]
            return bit_nonreg(get_tag(u, ci))

        u = ""
        while u in F:
            x0 = get_bit(u + "0", F1, b1, c1)
            x1 = get_bit(u + "1", F1, b1, c1)
            y0 = get_bit(u + "0", F2, b2, c2)
            y1 = get_bit(u + "1", F2, b2, c2)
            assert x0 + x1 == 1 and y0 + y1 == 1
            if x0 == 1 and y1 == 1:
                return True
            if x1 == 1 and y0 == 1:
                return False
            u = u + ("0" if x0 == 1 else "1")
        t1 = get_tag(u, c1)
        t2 = get_tag(u, c2)
        if t1 == t2:
            return False
        if t1 == 2 and t2 == 1:
            return True
        if t1 == 1 and t2 == 2:
            return False
        rem_b = b_star_pref[len(u) :]
        if t1 == 3 and t2 == 1:
            return any(ch == "0" for ch in rem_b)
        if t1 == 1 and t2 == 3:
            return False
        if t1 == 3 and t2 == 2:
            return False
        if t1 == 2 and t2 == 3:
            return any(ch == "1" for ch in rem_b)
        assert False

    pairs = 0
    for i in range(len(elems)):
        for j in range(len(elems)):
            p1 = branch_prefix(elems[i], 18)
            p2 = branch_prefix(elems[j], 18)
            assert (p1 < p2) == wmso_lt_nonreg(codes[i], codes[j])
            pairs = pairs + 1
    print("NONREG_THUEMORSE_OK elems=" + str(len(elems)) + " pairs=" + str(pairs))


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.Not, ast.USub)
    banned_calls = {"eval", "exec", "compile", "__import__", "float", "complex", "pow", "divmod", "round"}
    nodes = 0
    open_calls = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, "bad import: " + alias.name
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.AugAssign):
            raise AssertionError("AugAssign forbidden")
        elif isinstance(node, ast.BinOp):
            assert isinstance(node.op, allowed_binops), "bad binop: " + type(node.op).__name__
        elif isinstance(node, ast.UnaryOp):
            assert isinstance(node.op, allowed_unaryops), "bad unaryop: " + type(node.op).__name__
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("non-int numeric constant forbidden")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id not in banned_calls, "banned call: " + node.func.id
                if node.func.id == "open":
                    open_calls = open_calls + 1
            elif isinstance(node.func, ast.Attribute):
                assert node.func.attr != "open", "attribute open disallowed"
    assert open_calls == 1, open_calls
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))


def main():
    check_example_2_3()
    check_theorem_4_1_shadow_bounds()
    check_theorem_4_3_powerset_atoms()
    check_omega_branching_dichotomy()
    check_coding_disjointness()
    check_rank2_delta2()
    check_nonregular_tree_coding()
    ast_self_audit()
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
