#!/usr/bin/env python3
"""Standalone AST-strict zero-float verifier for PROOF.md (Cho-Han-Ng-Salomaa, arXiv:1707.04651v1).

Verifies:
  1. Base 14-word finite language L = L1 u L2 and Lemma latta16 (R1, R2 cross-closure).
  2. Exhaustive non-trivial closure for S2 <- R1|R2, S3^o <- R1|R2, S3^* <- R1|R2.
  3. Exhaustive coupling closure for S3^o <- S2 and S3^* <- S2 (incl. x1*y and |sx|_f<=|y|_f).
  4. Full bounded OGI*(L) frontier BFS up to length 32 (fixed point 604/604 in C, 24/24 in R).
  5. Explicit step-by-step OGI derivations for all (i,j,k) with max(i,k)<=j<=i+k and i,j,k<=3.
  6. Exhaustive Ogden's Lemma check on z = sc(abc)^p ad(fed)^p fg(ihg)^p it for p = 2, 3, 4.
"""

import ast
import pathlib
import re


def ast_audit_self():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        assert not isinstance(node, ast.Div), "True division '/' forbidden"
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float constant forbidden: {node.value}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError("float() call forbidden")


R1_LIST = ["cabd", "bedf", "abce", "cfed", "bcaf", "adfe"]
R2_LIST = ["dfeg", "ehgi", "fedh", "dihg", "edfi", "fgih"]
R1 = set(R1_LIST)
R2 = set(R2_LIST)
L1 = {"scadfgt"} | R1
L2 = {"adfgit"} | R2
L = L1 | L2

M1 = ["ad", "abd", "abed", "abced", "abcfed", "abcafed"]
M2 = ["fg", "feg", "fehg", "fedhg", "fedihg", "fihg"]

PAT_R = re.compile(r"^sc((?:abc)*)ad((?:fed)*)fg((?:ihg)*)it$")
PAT_S2 = re.compile(r"^ad((?:fed)*)(" + "|".join(M2) + r")((?:ihg)*)it$")
PAT_S3_O = re.compile(r"^sc((?:abc)*)(" + "|".join(M1) + r")((?:fed)*)(" + "|".join(M2) + r")t$")
PAT_S3_B = re.compile(r"^sc((?:abc)*)(" + "|".join(M1) + r")((?:fed)*)(" + "|".join(M2) + r")((?:ihg)*)it$")


def in_S2(w):
    m = PAT_S2.match(w)
    if not m:
        return False
    j = len(m.group(1)) // 3
    m2 = m.group(2)
    k = len(m.group(3)) // 3
    return j == k + (1 if m2 == "fihg" else 0)


def in_S3_O(w):
    m = PAT_S3_O.match(w)
    if not m:
        return False
    i = len(m.group(1)) // 3
    j = len(m.group(3)) // 3
    m2 = m.group(4)
    return i == j and m2 in ("fg", "feg")


def in_S3_B(w):
    m = PAT_S3_B.match(w)
    if not m:
        return False
    i = len(m.group(1)) // 3
    j = len(m.group(3)) // 3
    m2 = m.group(4)
    k = len(m.group(5)) // 3
    ke = k + (1 if m2 == "fihg" else 0)
    return i <= j and ke <= j and j <= i + ke


def in_C(w):
    return (w in R1) or (w in R2) or in_S2(w) or in_S3_O(w) or in_S3_B(w)


def ogi_nontrivial(x, y):
    """Return list of (x1, u, z, v, x2, result) for z != '' and u, v != ''."""
    out = []
    ny = len(y)
    u_ok = []
    for lu in range(1, ny):
        if y[:lu] in x:
            u_ok.append(lu)
        else:
            break
    if not u_ok:
        return out
    v_ok = []
    for lv in range(1, ny):
        if y[ny - lv:] in x:
            v_ok.append(lv)
        else:
            break
    if not v_ok:
        return out
    for lu in u_ok:
        u = y[:lu]
        for lv in v_ok:
            if lu + lv >= ny:
                break
            v = y[ny - lv:]
            uv = u + v
            pos = x.find(uv)
            if pos != -1:
                z = y[lu:ny - lv]
                while pos != -1:
                    x1 = x[:pos]
                    x2 = x[pos + len(uv):]
                    out.append((x1, u, z, v, x2, x1 + u + z + v + x2))
                    pos = x.find(uv, pos + 1)
    return out


def ogi_set(x, y):
    """Full OGI including trivial step z = ''."""
    res = {w for *_, w in ogi_nontrivial(x, y)}
    ny = len(y)
    for lu in range(1, ny):
        u = y[:lu]
        v = y[lu:]
        if u + v in x:
            res.add(x)
            break
    return res


def check1_base_and_latta16():
    assert len(L) == 14
    assert all(len(w) >= 4 for w in L)
    assert all(in_C(w) for w in L)
    for x in R1:
        for y in R1:
            assert ogi_nontrivial(x, y) == [], f"R1<-R1 fail: {x} <- {y}"
        for y in R2:
            assert ogi_nontrivial(x, y) == [], f"R1<-R2 fail: {x} <- {y}"
    for x in R2:
        for y in R2:
            assert ogi_nontrivial(x, y) == [], f"R2<-R2 fail: {x} <- {y}"
        for y in R1:
            assert ogi_nontrivial(x, y) == [], f"R2<-R1 fail: {x} <- {y}"
    for x in R1 | R2:
        for y in ("adfgit", "scadfgt"):
            assert ogi_nontrivial(x, y) == []
    return "CHECK1_OK (|L|=14, min_len=4, L subset C, R1/R2 latta16 & cross-empty)"


def check2_rules_on_families():
    c_s2_r1 = c_s2_r2 = c_s3o_r1 = c_s3o_r2 = c_s3b_r1 = c_s3b_r2 = 0
    for m2 in M2:
        for k in range(4):
            j = k + (1 if m2 == "fihg" else 0)
            x = "ad" + "fed" * j + m2 + "ihg" * k + "it"
            assert in_S2(x)
            for y in R1_LIST:
                assert ogi_nontrivial(x, y) == [], f"S2<-R1 leak: {x} <- {y}"
                c_s2_r1 += 1
            for y in R2_LIST:
                for *_, w in ogi_nontrivial(x, y):
                    assert in_S2(w), f"S2<-R2 leak: {x} <- {y} -> {w}"
                    c_s2_r2 += 1
    for i in range(4):
        for m1 in M1:
            for m2 in ("fg", "feg"):
                x = "sc" + "abc" * i + m1 + "fed" * i + m2 + "t"
                assert in_S3_O(x)
                for y in R1_LIST:
                    for *_, w in ogi_nontrivial(x, y):
                        assert in_S3_O(w), f"S3o<-R1 leak: {x} <- {y} -> {w}"
                        c_s3o_r1 += 1
                for y in R2_LIST:
                    for *_, w in ogi_nontrivial(x, y):
                        assert in_S3_O(w), f"S3o<-R2 leak: {x} <- {y} -> {w}"
                        c_s3o_r2 += 1
    for i in range(3):
        for j in range(i, 4):
            for m1 in M1:
                for m2 in M2:
                    for k in range(4):
                        ke = k + (1 if m2 == "fihg" else 0)
                        if not (ke <= j <= i + ke):
                            continue
                        x = "sc" + "abc" * i + m1 + "fed" * j + m2 + "ihg" * k + "it"
                        assert in_S3_B(x)
                        for y in R1_LIST:
                            for *_, w in ogi_nontrivial(x, y):
                                assert in_S3_B(w), f"S3b<-R1 leak: {x} <- {y} -> {w}"
                                c_s3b_r1 += 1
                        for y in R2_LIST:
                            for *_, w in ogi_nontrivial(x, y):
                                assert in_S3_B(w), f"S3b<-R2 leak: {x} <- {y} -> {w}"
                                c_s3b_r2 += 1
    return (
        f"CHECK2_OK (S2<-R1:{c_s2_r1} empty, S2<-R2:{c_s2_r2}, "
        f"S3o<-R1:{c_s3o_r1}, S3o<-R2:{c_s3o_r2}, S3b<-R1:{c_s3b_r1}, S3b<-R2:{c_s3b_r2}, violations=0)"
    )


def check3_coupling_closure():
    c_o = c_b = 0
    for i in range(4):
        for m1 in M1:
            for m2 in ("fg", "feg"):
                x = "sc" + "abc" * i + m1 + "fed" * i + m2 + "t"
                for m2p in M2:
                    for kp in range(5):
                        jp = kp + (1 if m2p == "fihg" else 0)
                        y = "ad" + "fed" * jp + m2p + "ihg" * kp + "it"
                        for x1, u, z, v, x2, w in ogi_nontrivial(x, y):
                            c_o += 1
                            assert m1 == "ad" and x1 == "sc" + "abc" * i and x2 == ""
                            assert w == x1 + y and in_S3_B(w)
    for i in range(4):
        for j in range(i, 4):
            for m1 in M1:
                for m2 in M2:
                    for k in range(4):
                        ke = k + (1 if m2 == "fihg" else 0)
                        if not (ke <= j <= i + ke):
                            continue
                        x = "sc" + "abc" * i + m1 + "fed" * j + m2 + "ihg" * k + "it"
                        for m2p in M2:
                            for kp in range(5):
                                jp = kp + (1 if m2p == "fihg" else 0)
                                y = "ad" + "fed" * jp + m2p + "ihg" * kp + "it"
                                for x1, u, z, v, x2, w in ogi_nontrivial(x, y):
                                    c_b += 1
                                    assert m1 == "ad", f"Unexpected non-ad m1={m1}: {x} <- {y}"
                                    assert x1 == "sc" + "abc" * i and x2 == ""
                                    sx = u + v
                                    assert sx.count("f") <= y.count("f")
                                    assert w == x1 + y and in_S3_B(w)
    return f"CHECK3_OK (S3o<-S2:{c_o}, S3b<-S2:{c_b}, all_x1y_m1ad_fcount_ok=True, violations=0)"


def check4_bounded_bfs():
    cur = set(L)
    prev = set(L)
    maxl = 32
    steps = 0
    for step in range(1, 40):
        added = set()
        for x in cur:
            if len(x) >= maxl:
                continue
            ys = cur if x in prev else prev
            for y in ys:
                if len(y) > maxl or y[0] not in x or y[-1] not in x:
                    continue
                if x[0] == "s" and y[0] == "s":
                    continue
                for *_, w in ogi_nontrivial(x, y):
                    if len(w) <= maxl and w not in cur:
                        added.add(w)
        if not added:
            steps = step
            break
        cur |= added
        prev = added
    assert steps > 0, "BFS did not reach fixed point"
    for w in cur:
        assert in_C(w), f"Word escaped C: {w}"
    no_st = {w for w in cur if "s" not in w and "t" not in w}
    only_t = {w for w in cur if "s" not in w and "t" in w}
    assert no_st == (R1 | R2)
    assert all(in_S2(w) for w in only_t)
    actual = sorted({
        (len(m.group(1)) // 3, len(m.group(2)) // 3, len(m.group(3)) // 3)
        for w in cur
        if (m := PAT_R.match(w))
    })
    expected = sorted(
        (i, j, k)
        for i in range(5)
        for j in range(5)
        for k in range(5)
        if max(i, k) <= j <= i + k and 8 + 3 * (i + j + k) <= maxl
    )
    assert actual == expected
    return f"CHECK4_OK (maxl={maxl}, fixed_pt_step={steps}, |cur|={len(cur)}, C_leaks=0, R_triples={len(actual)}/{len(expected)})"


def apply_step(pool, x, y, target):
    assert x in pool and y in pool
    assert target in ogi_set(x, y), f"Illegal step {x} <- {y} -> {target}"
    pool.add(target)
    return target


def check5_constructive_derivations():
    pool = set(L)
    # Build S2 diagonal words ad(fed)^n fg(ihg)^n it for n = 0..4
    s2 = {0: "adfgit"}
    w = s2[0]
    for n in range(4):
        w = apply_step(pool, w, "dfeg", "ad" + "fed" * n + "feg" + "ihg" * n + "it")
        w = apply_step(pool, w, "ehgi", "ad" + "fed" * n + "fehg" + "ihg" * n + "it")
        w = apply_step(pool, w, "fedh", "ad" + "fed" * n + "fedhg" + "ihg" * n + "it")
        w = apply_step(pool, w, "dihg", "ad" + "fed" * n + "fedihg" + "ihg" * n + "it")
        w = apply_step(pool, w, "edfi", "ad" + "fed" * (n + 1) + "fihg" + "ihg" * n + "it")
        w = apply_step(pool, w, "fgih", "ad" + "fed" * (n + 1) + "fg" + "ihg" * (n + 1) + "it")
        s2[n + 1] = w
    # Build S1 words sc(abc)^n ad(fed)^n fgt for n = 0..4
    s1 = {0: "scadfgt"}
    w = s1[0]
    for n in range(4):
        w = apply_step(pool, w, "cabd", "sc" + "abc" * n + "abd" + "fed" * n + "fgt")
        w = apply_step(pool, w, "bedf", "sc" + "abc" * n + "abed" + "fed" * n + "fgt")
        w = apply_step(pool, w, "abce", "sc" + "abc" * n + "abced" + "fed" * n + "fgt")
        w = apply_step(pool, w, "cfed", "sc" + "abc" * n + "abcfed" + "fed" * n + "fgt")
        w = apply_step(pool, w, "bcaf", "sc" + "abc" * n + "abcafed" + "fed" * n + "fgt")
        w = apply_step(pool, w, "adfe", "sc" + "abc" * (n + 1) + "ad" + "fed" * (n + 1) + "fgt")
        s1[n + 1] = w
    # Coupling: derive all (m, m, m) for m = 0..3
    diag = {}
    for m in range(4):
        diag[m] = apply_step(pool, s1[m], s2[m], "sc" + "abc" * m + "ad" + "fed" * m + "fg" + "ihg" * m + "it")
    # Derive ALL (i, j, k) with max(i, k) <= j <= i + k and i, j, k <= 3 (plus (2,4,2))
    targets = [
        (i, j, k)
        for i in range(4)
        for j in range(4)
        for k in range(4)
        if max(i, k) <= j <= i + k
    ] + [(2, 4, 2)]
    for i, j, k in targets:
        m = i + k - j
        a0 = j - k
        c0 = j - i
        w = diag[m]
        for t in range(a0):
            ci, cj, ck = m + t, m + t, m
            w = apply_step(pool, w, "cabd", "sc" + "abc" * ci + "abd" + "fed" * cj + "fg" + "ihg" * ck + "it")
            w = apply_step(pool, w, "bedf", "sc" + "abc" * ci + "abed" + "fed" * cj + "fg" + "ihg" * ck + "it")
            w = apply_step(pool, w, "abce", "sc" + "abc" * ci + "abced" + "fed" * cj + "fg" + "ihg" * ck + "it")
            w = apply_step(pool, w, "cfed", "sc" + "abc" * ci + "abcfed" + "fed" * cj + "fg" + "ihg" * ck + "it")
            w = apply_step(pool, w, "bcaf", "sc" + "abc" * ci + "abcafed" + "fed" * cj + "fg" + "ihg" * ck + "it")
            w = apply_step(pool, w, "adfe", "sc" + "abc" * (ci + 1) + "ad" + "fed" * (cj + 1) + "fg" + "ihg" * ck + "it")
        for t in range(c0):
            ci, cj, ck = i, m + a0 + t, m + t
            w = apply_step(pool, w, "dfeg", "sc" + "abc" * ci + "ad" + "fed" * cj + "feg" + "ihg" * ck + "it")
            w = apply_step(pool, w, "ehgi", "sc" + "abc" * ci + "ad" + "fed" * cj + "fehg" + "ihg" * ck + "it")
            w = apply_step(pool, w, "fedh", "sc" + "abc" * ci + "ad" + "fed" * cj + "fedhg" + "ihg" * ck + "it")
            w = apply_step(pool, w, "dihg", "sc" + "abc" * ci + "ad" + "fed" * cj + "fedihg" + "ihg" * ck + "it")
            w = apply_step(pool, w, "edfi", "sc" + "abc" * ci + "ad" + "fed" * (cj + 1) + "fihg" + "ihg" * ck + "it")
            w = apply_step(pool, w, "fgih", "sc" + "abc" * ci + "ad" + "fed" * (cj + 1) + "fg" + "ihg" * (ck + 1) + "it")
        assert w == "sc" + "abc" * i + "ad" + "fed" * j + "fg" + "ihg" * k + "it"
        assert w in pool
    return f"CHECK5_OK (constructive derivations verified for {len(targets)} triples incl. (3,3,3) and (2,4,2))"


def in_M(w):
    m = PAT_R.match(w)
    if not m:
        return False
    i = len(m.group(1)) // 3
    j = len(m.group(2)) // 3
    k = len(m.group(3)) // 3
    return max(i, k) <= j <= i + k


def check6_ogden():
    for p in (2, 3, 4):
        z = "sc" + "abc" * p + "ad" + "fed" * p + "fg" + "ihg" * p + "it"
        assert in_M(z)
        nz = len(z)
        # B1 = [1, 3p+2], B2 = [3p+3, 6p+4], B3 = [6p+5, 9p+6]
        b1_l, b1_r = 1, 3 * p + 2
        b2_l, b2_r = 3 * p + 3, 6 * p + 4
        b3_l, b3_r = 6 * p + 5, 9 * p + 6
        valid_factors = []
        for l in range(nz):
            for r in range(l + 1, nz + 1):
                sig = z[l:r]
                # If sig^2 occurs in a word of R, check z[:l] + sig + sig + z[r:] in R
                if PAT_R.match(z[:l] + sig + sig + z[r:]):
                    in_b1 = b1_l <= l and r - 1 <= b1_r
                    in_b2 = b2_l <= l and r - 1 <= b2_r
                    in_b3 = b3_l <= l and r - 1 <= b3_r
                    assert (in_b1 or in_b2 or in_b3), f"Factor crossed block: {(p, l, r, sig)}"
                    assert len(sig) % 3 == 0
                    valid_factors.append((l, r))
        # Verify NO pair (v, x) with v before x and |vx|_h >= 1 satisfies r=0 and r=2 in M
        for l1, r1 in valid_factors:
            v = z[l1:r1]
            for l2, r2 in valid_factors:
                if l2 < r1:
                    continue
                x = z[l2:r2]
                if (v + x).count("h") < 1:
                    continue
                w0 = z[:l1] + z[r1:l2] + z[r2:]
                w2 = z[:l1] + v + v + z[r1:l2] + x + x + z[r2:]
                assert not (in_M(w0) and in_M(w2)), f"Ogden counterexample: p={p}, {(l1, r1, l2, r2)}"
    return "CHECK6_OK (Ogden block-isolation & pumping contradiction verified exhaustively for p=2,3,4)"


def main():
    ast_audit_self()
    print("AST_AUDIT_CLEAN")
    for fn in (
        check1_base_and_latta16,
        check2_rules_on_families,
        check3_coupling_closure,
        check4_bounded_bfs,
        check5_constructive_derivations,
        check6_ogden,
    ):
        print(fn())
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
