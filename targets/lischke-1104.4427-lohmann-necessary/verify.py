#!/usr/bin/env python3
"""Exact stdlib-only verifier for Lischke (arXiv:1104.4427v1, Acta Univ. Sapientiae, Informatica 3(1), 2011)
counterexamples to the converse of Theorem 57 (Lohmann / 6-root words) and Theorem 55 (smallest 6-root word).

Zero floats. Checks directly from Definitions 48 and 51:
  - p ⊗ q = {w1 w2 w3 : w1 w3 != eps, w1 w2 = p, w2 w3 = q}
  - v^{⊗0} = {eps}, v^{⊗(k+1)} = v^{⊗k} ⊗ v
  - root(u):   shortest v s.t. ∃n>=1, u = v^n
  - sroot(u):  shortest v s.t. ∃n>=1, u ∈ v^n · Pr(v)
  - hroot(u):  shortest v s.t. ∃n>=1, u ∈ v^{⊗n}
  - ssroot(u): shortest v s.t. ∃n>=1, u ∈ {v^n} ⊗ Pr(v)
  - shroot(u): shortest v s.t. ∃n>=1, u ∈ v^{⊗n} · Pr(v)
  - hhroot(u): shortest v s.t. ∃n>=1, u ∈ v^{⊗n} ⊗ Pr(v)
Also checks stricter variants (proper non-empty prefixes Pr+(v), and w1,w2,w3 all non-empty).
"""


def reachable_ends(u, v, strict_w2=False):
    """All (end_pos, n) pairs such that u[:end_pos] ∈ v^{⊗n} with n >= 1.
    Under Def. 48, step adds occurrence at i with prev_end - len(v) < i <= prev_end
    (strict_w2=True strengthens to i < prev_end, requiring non-empty overlap w2).
    """
    m = len(v)
    L = len(u)
    if u[:m] != v:
        return {}
    occs = [i for i in range(L - m + 1) if u[i:i + m] == v]
    # Map end_pos -> minimum n achieving it (and set of reachable end_pos)
    min_n = {m: 1}
    for i in occs[1:]:
        cand_ns = [
            n + 1
            for e, n in min_n.items()
            if (i < e if strict_w2 else i <= e)
        ]
        if cand_ns:
            ne = i + m
            bn = min(cand_ns)
            if ne not in min_n or bn < min_n[ne]:
                min_n[ne] = bn
    return min_n


def compute_six_roots(u, pr_mode="all", strict_w2=False, strict_w13=False):
    """Returns dict mapping root name -> (shortest prefix v, witness dict)."""
    L = len(u)

    def in_pr(q, v):
        if pr_mode == "all":
            return v.startswith(q)
        if pr_mode == "proper":
            return len(q) < len(v) and v.startswith(q)
        if pr_mode == "nonempty_proper":
            return 0 < len(q) < len(v) and v.startswith(q)
        raise ValueError(pr_mode)

    out = {}
    for name in ("root", "sroot", "hroot", "ssroot", "shroot", "hhroot"):
        found = None
        for m in range(1, L + 1):
            v = u[:m]
            if name == "root":
                if L % m == 0 and v * (L // m) == u:
                    found = (v, {"n": L // m})
            elif name == "sroot":
                q, rem = divmod(L, m)
                suf = u[q * m:]
                if v * q == u[:q * m] and (rem == 0 or in_pr(suf, v)):
                    # Note: if rem == 0 and pr_mode == 'nonempty_proper', u = v^q = v^{q-1} v (still handled by all/proper; sroot of v^q is v)
                    if pr_mode != "nonempty_proper" or rem > 0 or m == L:
                        found = (v, {"n": q, "q": suf})
            elif name == "hroot":
                ends = reachable_ends(u, v, strict_w2=strict_w2)
                if L in ends:
                    found = (v, {"n": ends[L]})
            elif name == "ssroot":
                n = 1
                while n * m <= L and u[:n * m] == v * n:
                    for w2_len in range(0, min(m, n * m) + 1):
                        w1_len = n * m - w2_len
                        w3_len = L - n * m
                        if strict_w2 and w2_len == 0:
                            continue
                        if strict_w13 and not (w1_len > 0 and w3_len > 0):
                            continue
                        if not (w1_len > 0 or w3_len > 0):
                            continue
                        q = u[w1_len:]
                        if in_pr(q, v):
                            found = (v, {"n": n, "w1_len": w1_len, "w2_len": w2_len, "w3_len": w3_len, "q": q})
                            break
                    if found is not None:
                        break
                    n += 1
            elif name == "shroot":
                ends = reachable_ends(u, v, strict_w2=strict_w2)
                for e, n in sorted(ends.items()):
                    q = u[e:]
                    if in_pr(q, v):
                        found = (v, {"n": n, "end": e, "q": q})
                        break
            elif name == "hhroot":
                ends = reachable_ends(u, v, strict_w2=strict_w2)
                for e, n in sorted(ends.items()):
                    for w2_len in range(0, min(m, e) + 1):
                        w1_len = e - w2_len
                        w3_len = L - e
                        if strict_w2 and w2_len == 0 and w3_len > 0:
                            continue
                        if strict_w13 and not (w1_len > 0 and w2_len > 0 and w3_len > 0):
                            continue
                        if not (w1_len > 0 or w3_len > 0):
                            continue
                        q = u[w1_len:]
                        if in_pr(q, v):
                            found = (v, {"n": n, "end": e, "w1_len": w1_len, "w2_len": w2_len, "w3_len": w3_len, "q": q})
                            break
                    if found is not None:
                        break
            if found is not None:
                break
        assert found is not None, f"Failed to find {name} for {u}"
        out[name] = found
    return out


def verify_explicit_def48_membership(u, v, kind, witness):
    """Independently re-verifies the explicit witness concatenation/overlap identities."""
    if kind == "root":
        assert v * witness["n"] == u and witness["n"] >= 1
    elif kind == "sroot":
        q = witness["q"]
        assert v * witness["n"] + q == u and v.startswith(q) and witness["n"] >= 1
    elif kind == "hroot":
        assert u.startswith(v) and u.endswith(v)
        # Re-verify greedy leftmost cover reaches len(u)
        m = len(v)
        end = m
        cnt = 1
        while end < len(u):
            # pick farthest start i in [end - m + 1, end] where u[i:i+m] == v
            nxt = None
            for i in range(end, end - m, -1):
                if i + m <= len(u) and u[i:i + m] == v:
                    nxt = i
                    break
            assert nxt is not None
            end = nxt + m
            cnt += 1
        assert end == len(u) and cnt >= 1
    elif kind == "ssroot":
        n, w1l, w2l, w3l = witness["n"], witness["w1_len"], witness["w2_len"], witness["w3_len"]
        assert n >= 1 and w1l + w2l == n * len(v) and w1l + w2l + w3l == len(u)
        assert w1l + w3l > 0
        assert u[:n * len(v)] == v * n
        assert v.startswith(u[w1l:])
    elif kind == "shroot":
        e = witness["end"]
        prefix = u[:e]
        q = u[e:]
        assert v.startswith(q)
        verify_explicit_def48_membership(prefix, v, "hroot", {})
    elif kind == "hhroot":
        e, w1l, w2l, w3l = witness["end"], witness["w1_len"], witness["w2_len"], witness["w3_len"]
        assert w1l + w2l == e and w1l + w2l + w3l == len(u) and w1l + w3l > 0
        verify_explicit_def48_membership(u[:e], v, "hroot", {})
        assert v.startswith(u[w1l:])


def matches_t57_form(u, require_ineq=True, min_k1=1):
    """Checks whether u = w^k1 v w^k2 v w^k1 v w^k3 v w^(k3-k1) for any eps < v < w.
    When k1 == 0, w need not be a prefix of u, so scan all substrings w of u (starting with v).
    """
    L = len(u)
    hits = []
    k1_lo = 2 if require_ineq else min_k1
    # k1 >= 1: w must be a prefix of u
    for lw in range(2, L):
        w = u[:lw]
        for lv in range(1, lw):
            v = w[:lv]
            for k1 in range(max(1, k1_lo), L // lw + 1):
                k2_lo = k1 + 1 if require_ineq else 0
                for k2 in range(k2_lo, L // lw + 1):
                    k3_lo = k2 + 1 if require_ineq else k1
                    k3_hi = min(2 * k1, L // lw) if require_ineq else L // lw
                    for k3 in range(k3_lo, k3_hi + 1):
                        k4 = k3 - k1
                        if (2 * k1 + k2 + k3 + k4) * lw + 4 * lv != L:
                            continue
                        if w * k1 + v + w * k2 + v + w * k1 + v + w * k3 + v + w * k4 == u:
                            hits.append((w, v, k1, k2, k3))
    # k1 == 0 (only when not require_ineq and min_k1 == 0): u = v w^k2 v^2 w^k3 v w^k3
    if not require_ineq and min_k1 == 0:
        for lv in range(1, L // 4 + 1):
            v = u[:lv]
            rem_len = L - 4 * lv
            if rem_len < 2:
                continue
            for lw in range(lv + 1, rem_len + 1):
                for k2 in range(0, rem_len // lw + 1):
                    left = rem_len - k2 * lw
                    if left < 0 or left % (2 * lw) != 0:
                        continue
                    k3 = left // (2 * lw)
                    if k2 == 0 and k3 == 0:
                        continue
                    # Extract candidate w from first occurrence after v (if k2 >= 1) or after v^3 (if k2 == 0)
                    start = lv if k2 >= 1 else 3 * lv
                    w = u[start:start + lw]
                    if w.startswith(v) and v + w * k2 + v * 2 + w * k3 + v + w * k3 == u:
                        hits.append((w, v, 0, k2, k3))
    return hits


def main():
    # 1. Cross-check all paper examples (Theorem 53 and Theorem 55)
    t53_expected = {
        "abaabaababaabaabab": (18, 8, 10, 8, 5, 3),
        "abaabaabab": (10, 8, 10, 3, 5, 3),
        "abaababaabaabaab": (16, 11, 5, 11, 3, 3),
        "ababaabababaababaababababaabab": (30, 21, 9, 12, 5, 3),
        "abaababaab": (5, 5, 5, 5, 3, 3),
        ("abbbababbbababbb") * 2: (16, 16, 10, 16, 6, 6),
        ("ababaabababaabab") * 2: (16, 16, 9, 16, 5, 3),
    }
    order = ("root", "sroot", "hroot", "ssroot", "shroot", "hhroot")
    for u, exp in t53_expected.items():
        res = compute_six_roots(u, pr_mode="all")
        got = tuple(len(res[k][0]) for k in order)
        assert got == exp, f"Paper example mismatch for {u}: got {got}, expected {exp}"
        for k in order:
            verify_explicit_def48_membership(u, res[k][0], k, res[k][1])
    print("[PASS] All 7 Theorem 53 / Theorem 55 paper examples match verbatim!")

    # Verify Theorem 55's claimed smallest 6-root word matches Theorem 57 uniquely
    t55_6 = "ababaabababaababaababababaabab"
    assert matches_t57_form(t55_6, require_ineq=True) == [("ab", "a", 2, 3, 4)]

    # 2. Primary counterexample: u* = (ab)^2 a (ab)^2 a (ab)^2 a (ab)^3 a (ab)^2 (length 26)
    u_star = "ab" * 2 + "a" + "ab" * 2 + "a" + "ab" * 2 + "a" + "ab" * 3 + "a" + "ab" * 2
    assert u_star == "ababaababaababaabababaabab" and len(u_star) == 26
    assert len(u_star) < len(t55_6) and u_star < t55_6

    for pr_mode, sw2, sw13, exp in [
        ("all", False, False, (26, 17, 9, 10, 5, 3)),
        ("proper", False, False, (26, 17, 9, 10, 5, 3)),
        ("nonempty_proper", False, False, (26, 17, 9, 10, 5, 3)),
        ("nonempty_proper", True, True, (26, 17, 9, 10, 12, 8)),
    ]:
        res = compute_six_roots(u_star, pr_mode=pr_mode, strict_w2=sw2, strict_w13=sw13)
        got = tuple(len(res[k][0]) for k in order)
        assert got == exp, f"u* mismatch ({pr_mode}, {sw2}, {sw13}): {got} vs {exp}"
        assert len(set(res[k][0] for k in order)) == 6
        if not sw2:
            for k in order:
                verify_explicit_def48_membership(u_star, res[k][0], k, res[k][1])
    assert matches_t57_form(u_star, require_ineq=False, min_k1=0) == []
    print(f"[PASS] Primary CEX u* = {u_star} (L=26 < 30, lex < t55_6): 6 distinct roots under ALL 4 variants, 0 relaxed-t57 matches (incl. k1=0, non-prefix w)!")

    # 3. Secondary counterexample (satisfies 2 <= k1 < k2 < k3 <= 2k1, violates only k4 = k3 - k1):
    u_sec = "ab" * 3 + "a" + "ab" * 4 + "a" + "ab" * 3 + "a" + "ab" * 5 + "a" + "ab" * 3
    assert u_sec == "abababaababababaabababaabababababaababab" and len(u_sec) == 40
    res_sec = compute_six_roots(u_sec, pr_mode="all")
    got_sec = tuple(len(res_sec[k][0]) for k in order)
    assert got_sec == (40, 27, 13, 16, 7, 3)
    assert len(set(res_sec[k][0] for k in order)) == 6
    for k in order:
        verify_explicit_def48_membership(u_sec, res_sec[k][0], k, res_sec[k][1])
    assert matches_t57_form(u_sec, require_ineq=False, min_k1=1) == []
    print(f"[PASS] Secondary CEX u_sec (k=3,4,3,5,3, L=40): 6 distinct roots (40,27,13,16,7,3), 0 relaxed-t57 matches (k1>=1)!")

    # 4. Also verify u_2242 = (ab)^2 a (ab)^2 a (ab)^2 a (ab)^4 a (ab)^2 (L=28 < 30)
    u_2242 = "ab" * 2 + "a" + "ab" * 2 + "a" + "ab" * 2 + "a" + "ab" * 4 + "a" + "ab" * 2
    assert len(u_2242) == 28 and u_2242 < t55_6
    res_2242 = compute_six_roots(u_2242, pr_mode="all")
    assert tuple(len(res_2242[k][0]) for k in order) == (28, 19, 9, 10, 5, 3)
    assert matches_t57_form(u_2242, require_ineq=True) == []
    print(f"[PASS] Tertiary CEX u_2242 (k=2,2,2,4,2, L=28 < 30): 6 distinct roots (28,19,9,10,5,3), 0 strict-t57 matches!")

    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
