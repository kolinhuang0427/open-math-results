"""Exact zero-float, pure-integer (+, -, *) verifier for liberatore-jair4608-revision-history."""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    banned_calls = {"pow", "round", "eval", "exec", "compile", "__import__", "divmod", "float", "complex", "Decimal", "Fraction"}
    banned_ops = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow, ast.LShift, ast.RShift, ast.BitOr, ast.BitAnd, ast.BitXor)
    banned_aug = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow, ast.LShift, ast.RShift, ast.BitOr, ast.BitAnd, ast.BitXor)
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError(f"disallowed import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(f"disallowed from-import: {node.module}")
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"float/complex literal: {node.value!r}")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned_ops):
            raise AssertionError(f"banned binop: {type(node.op).__name__}")
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, banned_aug):
            raise AssertionError(f"banned augassign: {type(node.op).__name__}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in banned_calls:
                raise AssertionError(f"banned call: {node.func.id}")
            if isinstance(node.func, ast.Attribute) and node.func.attr in banned_calls:
                raise AssertionError(f"banned attr call: {node.func.attr}")
    return nodes


# Represent subsets of {w0, w1, w2, w3} as frozensets of integers {0, 1, 2, 3}
# (no bitwise ops used anywhere!).
ALL_WORLDS = frozenset({0, 1, 2, 3})


def mask_to_fs(m):
    # Pure integer decoding using subtraction only (m in 0..15).
    out = set()
    for w, wt in ((3, 8), (2, 4), (1, 2), (0, 1)):
        if m >= wt:
            out.add(w)
            m -= wt
    assert m == 0
    return frozenset(out)


def fs_to_mask(fs):
    m = 0
    for w in fs:
        if w == 0:
            m += 1
        elif w == 1:
            m += 2
        elif w == 2:
            m += 4
        elif w == 3:
            m += 8
    return m


def gen_nonempty_subsets():
    res = []
    for m in range(1, 16):
        res.append(mask_to_fs(m))
    return res


def gen_total_preorders(rem):
    if not rem:
        return [()]
    res = []
    elems = sorted(rem)
    # Enumerate all non-empty subsets of elems.
    subs = [frozenset()]
    for e in elems:
        nxt = []
        for s in subs:
            nxt.append(s)
            nxt.append(s.union({e}))
        subs = nxt
    for s in subs:
        if not s:
            continue
        for tail in gen_total_preorders(rem.difference(s)):
            res.append((s,) + tail)
    return res


def norm(C):
    return tuple(c for c in C if c)


def first_hit(C, P):
    for idx, c in enumerate(C):
        if c.intersection(P):
            return idx
    raise AssertionError("empty intersection with nonempty P")


def rev_nat(C, P):
    i = first_hit(C, P)
    c0 = C[i].intersection(P)
    out = [c0]
    for c in C:
        out.append(c.difference(c0))
    return norm(out)


def rev_res(C, P):
    i = first_hit(C, P)
    c0 = C[i].intersection(P)
    out = [c0]
    for c in C:
        r = c.difference(c0)
        out.append(r.intersection(P))
        out.append(r.difference(P))
    return norm(out)


def rev_lex(C, P):
    lo = [c.intersection(P) for c in C]
    hi = [c.difference(P) for c in C]
    return norm(lo + hi)


def rev_rei(C, P, keep_internal=False):
    i = first_hit(C, P)
    m = len(C)
    out = []
    for j in range(m + 1):
        a = C[j - 1].difference(P) if 0 <= j - 1 < m else frozenset()
        b = C[j + i].intersection(P) if 0 <= j + i < m else frozenset()
        out.append(a.union(b))
    if keep_internal:
        while out and not out[-1]:
            out.pop()
        return tuple(out)
    return norm(out)


def strict_pairs(C):
    s = set()
    for i in range(len(C)):
        for j in range(i + 1, len(C)):
            for u in C[i]:
                for v in C[j]:
                    s.add((u, v))
    return frozenset(s)


def generates(fn, C, seq):
    # seq is (K0, P1, K1, ..., Pn, Kn) of frozensets
    if not C or C[0] != seq[0]:
        return False
    cur = C
    idx = 1
    while idx < len(seq):
        P = seq[idx]
        K = seq[idx + 1]
        cur = fn(cur, P)
        if not cur or cur[0] != K:
            return False
        idx += 2
    return True


def seq_from_masks(tup):
    return tuple(mask_to_fs(m) for m in tup)


def verify_q1(pre):
    # S1 = [{w3}, {w1}, {w1}, {w0, w2}, {w2}] = (8, 2, 2, 5, 4)
    s1 = seq_from_masks((8, 2, 2, 5, 4))
    expected_gen = set()
    for C in pre:
        sp = strict_pairs(C)
        if C[0] == frozenset({3}) and ((2, 0) in sp):
            expected_gen.add(C)

    revs = {
        "nat": rev_nat,
        "res": rev_res,
        "lex": rev_lex,
        "rei_strip": lambda C, P: rev_rei(C, P, False),
        "rei_keep": lambda C, P: rev_rei(C, P, True),
    }
    ca = (frozenset({3}), frozenset({1, 2}), frozenset({0}))
    cb = (frozenset({3}), frozenset({2}), frozenset({0, 1}))
    spa = strict_pairs(ca)
    spb = strict_pairs(cb)
    assert len(spa) == 5 and len(spb) == 5
    assert not (spa <= spb) and not (spb <= spa)

    for name, fn in revs.items():
        actual_gen = {C for C in pre if generates(fn, C, s1)}
        assert actual_gen == expected_gen, (name, len(actual_gen), len(expected_gen))
        for C in actual_gen:
            sp = strict_pairs(C)
            assert len(sp) >= 5
            assert (spa <= sp) or (spb <= sp)
        sps = [(C, strict_pairs(C)) for C in actual_gen]
        mins = [x[0] for x in sps if not any(y[1] < x[1] for y in sps)]
        assert set(mins) == {ca, cb}, (name, mins)
    return len(pre), 5, 2


def verify_q2(pre):
    nonempty = gen_nonempty_subsets()
    revs = {
        "nat": rev_nat,
        "res": rev_res,
        "lex": rev_lex,
        "rei": lambda C, P: rev_rei(C, P, False),
    }
    rei_keep = lambda C, P: rev_rei(C, P, True)

    # Full n=2 generation sets (encoded by integer masks for fast set ops).
    s2 = {k: set() for k in revs}
    for k, fn in revs.items():
        for C in pre:
            m0 = fs_to_mask(C[0])
            for P1 in nonempty:
                mp1 = fs_to_mask(P1)
                C1 = fn(C, P1)
                m1 = fs_to_mask(C1[0])
                for P2 in nonempty:
                    mp2 = fs_to_mask(P2)
                    C2 = fn(C1, P2)
                    m2 = fs_to_mask(C2[0])
                    s2[k].add((m0, mp1, m1, mp2, m2))

    nonempty_pairs = 0
    zero_pairs = []
    for a in revs:
        for b in revs:
            if a == b:
                continue
            diff = s2[a].difference(s2[b])
            if diff:
                nonempty_pairs += 1
            else:
                zero_pairs.append((a, b))
    assert nonempty_pairs == 11 and zero_pairs == [("res", "nat")], (nonempty_pairs, zero_pairs)

    # Verify every named length-2 witness explicitly (including both strip and keep for rei!).
    witnesses_n2 = [
        ((1, 6, 2, 5, 4), {"lex"}, {"nat", "res", "rei"}),
        ((1, 6, 2, 5, 5), {"rei"}, {"nat", "res", "lex"}),
        ((1, 3, 1, 6, 6), {"nat", "rei"}, {"res", "lex"}),
        ((1, 3, 1, 6, 4), {"nat", "res", "rei"}, {"lex"}),
        ((1, 3, 1, 14, 12), {"nat", "res"}, {"rei"}),
    ]
    checked = 0
    for tup, must_in, must_out in witnesses_n2:
        seq = seq_from_masks(tup)
        for name in must_in:
            assert tup in s2[name], (tup, name)
            assert any(generates(revs[name], C, seq) for C in pre)
            if name == "rei":
                assert any(generates(rei_keep, C, seq) for C in pre)
            checked += 1
        for name in must_out:
            assert tup not in s2[name], (tup, name)
            assert not any(generates(revs[name], C, seq) for C in pre)
            if name == "rei":
                assert not any(generates(rei_keep, C, seq) for C in pre)
            checked += 1

    # Verify length-3 witness for res \ nat: (3, 12, 12, 5, 4, 3, 1).
    tup3 = (3, 12, 12, 5, 4, 3, 1)
    seq3 = seq_from_masks(tup3)
    c_wit = (frozenset({0, 1}), frozenset({2, 3}))
    assert generates(rev_res, c_wit, seq3)
    assert not any(generates(rev_nat, C, seq3) for C in pre)

    # Verify unrestricted length-3 witness for (nat & res) \ rei: (15, 10, 10, 3, 2, 9, 8).
    # Because K0 = W = {w0, w1, w2, w3}, C0 = (W,) is the UNIQUE initial total preorder
    # even when arbitrary empty internal classes are allowed (Definition 2, p. 290).
    tup3_nr = (15, 10, 10, 3, 2, 9, 8)
    seq3_nr = seq_from_masks(tup3_nr)
    c_all = (ALL_WORLDS,)
    assert generates(rev_nat, c_all, seq3_nr)
    assert generates(rev_res, c_all, seq3_nr)
    assert not generates(revs["rei"], c_all, seq3_nr)
    assert not generates(rei_keep, c_all, seq3_nr)
    # Also confirm no intermediate step of rei on C0 = (W,) produces an empty class.
    st1_s = rev_rei(c_all, seq3_nr[1], False)
    st1_k = rev_rei(c_all, seq3_nr[1], True)
    assert st1_s == st1_k and all(st1_s)
    st2_s = rev_rei(st1_s, seq3_nr[3], False)
    st2_k = rev_rei(st1_k, seq3_nr[3], True)
    assert st2_s == st2_k and all(st2_s)
    assert st2_s == (frozenset({1}), frozenset({0, 3}), frozenset({2}))
    return nonempty_pairs, zero_pairs, tup3, tup3_nr, checked


def main():
    nodes = ast_self_audit(__file__)
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")

    pre = gen_total_preorders(ALL_WORLDS)
    npre, msz, mcnt = verify_q1(pre)
    print(f"Q1_ALL_FOUR_OK preorders={npre} min_size={msz} min_count={mcnt}")

    npairs, zpairs, tup3, tup3_nr, checked = verify_q2(pre)
    print(f"Q2_N2_MATRIX_OK pairs_nonempty={npairs} zero_pairs={zpairs}")
    print(f"Q2_N3_RES_NOT_NAT_OK seq={tup3}")
    print(f"Q2_N3_UNRESTRICTED_NR_NOT_REI_OK seq={tup3_nr}")
    print(f"REI_KEEP_AND_STRIP_OK checked={checked}")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
