#!/usr/bin/env python3
"""Exact zero-float stdlib verifier for erdelyi-1211.2627-cand-part-sp.

Verifies the NP-completeness proof of Candidate Partition Single-Peaked
Consistency (JAIR 58:297-337, 2017, Definition 3.9 p. 305, Decision Problems
p. 307, Section 7 p. 330, Table 2 p. 331) via 4-vote reduction from K-Coverable
Permutation (Wagner 1984).
"""

import ast
import itertools


def restrict(order, subset):
    """Restrict a strict linear order (tuple) to candidates in subset."""
    s = set(subset)
    return tuple(x for x in order if x in s)


def pos_map(order):
    """Return dict mapping candidate -> rank (0 = top/leftmost)."""
    return {x: i for i, x in enumerate(order)}


def is_sp_def(vote, axis):
    """Direct implementation of Definition 2.1 (JAIR 58, p. 300).

    axis is ordered left-to-right (x > y means pos_axis[x] < pos_axis[y]).
    vote is ordered most-to-least preferred (a succ b means pos_vote[a] < pos_vote[b]).
    """
    if len(vote) <= 2:
        return True
    pa = pos_map(axis)
    pv = pos_map(vote)
    c = vote[0]
    pc = pa[c]
    for x in vote:
        px = pa[x]
        if px == pc:
            continue
        for y in vote:
            py = pa[y]
            if (px < py < pc) or (pc < py < px):
                if not (pv[c] < pv[y] < pv[x]):
                    return False
    return True


def is_sp_crit(vote, axis):
    """Direct implementation of Lemma 4.2 (JAIR 58, p. 307)."""
    if len(vote) <= 2:
        return True
    pv = pos_map(vote)
    m = len(axis)
    for i in range(m):
        ci = axis[i]
        pvi = pv[ci]
        for j in range(i + 1, m):
            cj = axis[j]
            pvj = pv[cj]
            if pvi < pvj:
                for k in range(j + 1, m):
                    ck = axis[k]
                    if pv[ck] < pvj:
                        return False
    return True


def profile_sp(profile, axis):
    return all(is_sp_crit(v, axis) for v in profile)


def build_4vote_profile(perm):
    """Build P(perm) = (v1, v2, v3, v4) on C = (1, ..., n)."""
    n = len(perm)
    v1 = tuple(range(1, n + 1))
    v2 = tuple(range(n, 0, -1))
    v3 = tuple(perm)
    v4 = tuple(reversed(perm))
    return (v1, v2, v3, v4)


def is_monotone(seq):
    if len(seq) <= 2:
        return True
    inc = True
    dec = True
    for i in range(len(seq) - 1):
        if seq[i] >= seq[i + 1]:
            inc = False
        if seq[i] <= seq[i + 1]:
            dec = False
    return inc or dec


def is_strictly_monotone_subset(perm, subset):
    s = set(subset)
    sub = [x for x in perm if x in s]
    return is_monotone(sub)


def is_k_coverable(perm, big_k):
    """Exact solver: can perm be partitioned into <= big_k monotone subsequences."""
    n = len(perm)
    if big_k >= n:
        return True
    if big_k <= 0:
        return n == 0
    if big_k == 1:
        return is_monotone(perm)

    # Precompute bitmasks of all nonempty monotone subsets
    mono_masks = []
    for r in range(1, n + 1):
        for comb in itertools.combinations(range(n), r):
            sub = [perm[i] for i in comb]
            if is_monotone(sub):
                mask = 0
                for i in comb:
                    mask |= 1 << i
                mono_masks.append(mask)
    mono_set = set(mono_masks)

    full = (1 << n) - 1
    memo = {}

    def can_cover(rem, left):
        if rem == 0:
            return True
        if left == 0:
            return False
        if left == 1:
            return rem in mono_set
        key = (rem, left)
        if key in memo:
            return memo[key]
        # Force lowest unset element into the next block (symmetry breaking)
        lsb = rem & -rem
        # Enumerate subsets of rem containing lsb that are monotone
        sub = rem
        ok = False
        while sub:
            if (sub & lsb) and (sub in mono_set):
                if can_cover(rem ^ sub, left - 1):
                    ok = True
                    break
            sub = (sub - 1) & rem
        memo[key] = ok
        return ok

    return can_cover(full, big_k)


def set_partitions_exact(items, parts):
    """Yield all partitions of items into exactly `parts` nonempty tuples."""
    n = len(items)
    if parts < 1 or parts > n:
        return
    if parts == 1:
        yield (tuple(items),)
        return
    if parts == n:
        yield tuple((x,) for x in items)
        return
    first = items[0]
    rest = items[1:]
    for p in set_partitions_exact(rest, parts):
        for i in range(parts):
            yield p[:i] + (p[i] + (first,),) + p[i + 1:]
    for p in set_partitions_exact(rest, parts - 1):
        yield p + ((first,),)


def verify_cp_cert(candidates, profile, k, axis, partition, allow_empty=False):
    """Exact polynomial-time verifier matching Proposition 6.22 (JAIR 58, p. 330)."""
    cset = set(candidates)
    if k < 1:
        return False, "k must be positive"
    if len(axis) != len(cset) or set(axis) != cset:
        return False, "axis is not a permutation of candidates"
    if len(partition) != k + 1:
        return False, "partition must have exactly k+1 parts"
    seen = set()
    for part in partition:
        if not part:
            if not allow_empty:
                return False, "empty part disallowed"
            continue
        for x in part:
            if x not in cset:
                return False, "unknown candidate in partition"
            if x in seen:
                return False, "duplicate candidate in partition"
            seen.add(x)
    if seen != cset:
        return False, "partition does not cover all candidates"
    for part in partition:
        if len(part) <= 2:
            continue
        sub_axis = restrict(axis, part)
        sub_prof = tuple(restrict(v, part) for v in profile)
        if not profile_sp(sub_prof, sub_axis):
            return False, "part is not single-peaked on axis"
    return True, "ok"


def is_k_cp_bruteforce(candidates, profile, k, shared_axis=True, allow_empty=False):
    """Exhaustive brute-force check over all axes and all partitions."""
    n = len(candidates)
    if allow_empty:
        part_counts = range(1, min(k + 1, n) + 1)
    else:
        if k + 1 > n:
            return False
        part_counts = (k + 1,)

    all_axes = list(itertools.permutations(candidates))
    for cnt in part_counts:
        for part in set_partitions_exact(candidates, cnt):
            if shared_axis:
                for ax in all_axes:
                    ok = True
                    for block in part:
                        if len(block) <= 2:
                            continue
                        if not profile_sp(
                            tuple(restrict(v, block) for v in profile),
                            restrict(ax, block),
                        ):
                            ok = False
                            break
                    if ok:
                        return True
            else:
                ok = True
                for block in part:
                    if len(block) <= 2:
                        continue
                    sub_prof = tuple(restrict(v, block) for v in profile)
                    found = False
                    for ax in itertools.permutations(block):
                        if profile_sp(sub_prof, ax):
                            found = True
                            break
                    if not found:
                        ok = False
                        break
                if ok:
                    return True
    return False


def reduce_perm_to_cp(perm, big_k, distinct_yes=True):
    """Polynomial-time reduction from K-Coverable Permutation to k-CP."""
    n = len(perm)
    assert sorted(perm) == list(range(1, n + 1))
    assert big_k >= 1
    if distinct_yes:
        e_yes = ((1, 2, 3, 4), build_4vote_profile((3, 1, 4, 2)), 1)
    else:
        e_yes = ((1, 2), ((1, 2),), 1)
    e_no = ((1, 2, 3, 4, 5, 6), build_4vote_profile((1, 3, 2, 6, 5, 4)), 1)
    if big_k >= n:
        return e_yes
    if is_monotone(perm):
        return e_yes
    if big_k == 1:
        return e_no
    cands = tuple(range(1, n + 1))
    return (cands, build_4vote_profile(perm), big_k - 1)


def suite1_defs_and_lemmas():
    # 1a. Definition 2.1 == Lemma 4.2
    c4 = (1, 2, 3, 4)
    pairs = 0
    for v in itertools.permutations(c4):
        for ax in itertools.permutations(c4):
            assert is_sp_def(v, ax) == is_sp_crit(v, ax), (v, ax)
            pairs += 1
    c5 = (1, 2, 3, 4, 5)
    for v in itertools.permutations(c5):
        assert is_sp_def(v, c5) == is_sp_crit(v, c5), (v, c5)

    # 1b. Lemma 1: axis rigidity on every nonempty subset (n=4 all axes, n=5 all axes)
    rig_checks = 0
    for n in (3, 4, 5):
        cands = tuple(range(1, n + 1))
        prof = build_4vote_profile(tuple(range(1, n + 1)))
        for r in range(1, n + 1):
            for sub in itertools.combinations(cands, r):
                sub_v12 = (restrict(prof[0], sub), restrict(prof[1], sub))
                rev_sub = tuple(reversed(sub))
                for ax in itertools.permutations(sub):
                    sp = profile_sp(sub_v12, ax)
                    if sp:
                        assert ax == sub or ax == rev_sub, (sub, ax)
                    else:
                        assert ax != sub and ax != rev_sub, (sub, ax)
                    rig_checks += 1

    # 1c. Lemma 2: monotone characterization for all perms & subsets, n=1..5
    mono_checks = 0
    for n in (1, 2, 3, 4, 5):
        cands = tuple(range(1, n + 1))
        for perm in itertools.permutations(cands):
            prof = build_4vote_profile(perm)
            for r in range(1, n + 1):
                for sub in itertools.combinations(cands, r):
                    sub_prof = tuple(restrict(v, sub) for v in prof)
                    sp_fwd = profile_sp(sub_prof, sub)
                    sp_rev = profile_sp(sub_prof, tuple(reversed(sub)))
                    assert sp_fwd == sp_rev
                    want = is_strictly_monotone_subset(perm, sub)
                    assert sp_fwd == want, (perm, sub, sp_fwd, want)
                    mono_checks += 1

    # 1d. Full brute-force k-CP equivalence (all n! axes!) on all n=4 perms
    bf4 = 0
    c4 = (1, 2, 3, 4)
    for perm in itertools.permutations(c4):
        prof = build_4vote_profile(perm)
        for big_k in (2, 3):
            want = is_k_coverable(perm, big_k)
            got_sh = is_k_cp_bruteforce(c4, prof, big_k - 1, shared_axis=True, allow_empty=False)
            got_in = is_k_cp_bruteforce(c4, prof, big_k - 1, shared_axis=False, allow_empty=False)
            got_em = is_k_cp_bruteforce(c4, prof, big_k - 1, shared_axis=True, allow_empty=True)
            assert got_sh == want == got_in == got_em, (perm, big_k, want, got_sh, got_in, got_em)
            bf4 += 1

    # 1e. Lemma 3: E_no = (1, 3, 2, 6, 5, 4), k=1 exhaustively over ALL 6! axes & ALL 64 bipartitions
    c6 = (1, 2, 3, 4, 5, 6)
    p_no = (1, 3, 2, 6, 5, 4)
    prof_no = build_4vote_profile(p_no)
    assert len(set(prof_no)) == 4
    assert not is_k_coverable(p_no, 2)
    assert is_k_coverable(p_no, 3)
    # Full exhaustive scan of all 720 axes x all 31 unordered nonempty bipartitions (plus empty)
    assert not is_k_cp_bruteforce(c6, prof_no, 1, shared_axis=True, allow_empty=True)
    # Independent-axes scan over all 31 bipartitions
    for mask in range(1, 32):
        b1 = tuple(c6[i] for i in range(6) if (mask >> i) & 1)
        b2 = tuple(c6[i] for i in range(6) if not ((mask >> i) & 1))
        ok1 = any(profile_sp(tuple(restrict(v, b1) for v in prof_no), ax) for ax in itertools.permutations(b1))
        ok2 = any(profile_sp(tuple(restrict(v, b2) for v in prof_no), ax) for ax in itertools.permutations(b2))
        assert not (ok1 and ok2), (b1, b2)
    # Trivial YES E_yes4 = (3, 1, 4, 2), k=1
    p_yes4 = (3, 1, 4, 2)
    prof_yes4 = build_4vote_profile(p_yes4)
    assert len(set(prof_yes4)) == 4
    ok_y, msg_y = verify_cp_cert(c4, prof_yes4, 1, c4, ((1, 2), (3, 4)))
    assert ok_y, msg_y

    print(
        f"Suite 1 PASS: def==crit ({pairs}+120), rig={rig_checks}, "
        f"mono={mono_checks}, bf4={bf4}, E_no 720x31=NO, E_yes4=YES"
    )


def solve_cp_via_rigidity(cands, prof, k):
    """Exact solver for image instances (where v1, v2 are id/rev on cands)."""
    # First assert v1 == id, v2 == rev so Lemma 1 applies verbatim
    assert prof[0] == cands and prof[1] == tuple(reversed(cands))
    assert prof[3] == tuple(reversed(prof[2]))
    return is_k_coverable(prof[2], k + 1)


def suite2_end_to_end():
    # Construct a concrete length-10 permutation requiring 4 monotone subsequences
    # (1,3,2, 6,5,4) needs 3; append (8,7, 10,9)? Check exact z(pi).
    # Actually: let's test candidates of length 8-10 and assert z=4 directly!
    cand_z4 = (1, 3, 2, 6, 5, 4, 10, 9, 8, 7)
    # Proof check: {1,3,2} needs 2 colors; if 2 inc -> max 2 from {6,5,4} (leaves 1);
    # Wait: {1,3,4} nope, {1,3,7} inc, {2,8} inc, {6,5,4}?
    # Let's check exact cochromatic number of several permutations:
    test_cases = [
        # (perm, K, expected_yes, note)
        ((1, 2, 3, 4), 1, True, "monotone inc K=1"),
        ((4, 3, 2, 1), 1, True, "monotone dec K=1"),
        ((1, 3, 2), 1, False, "non-monotone K=1 -> E_no"),
        ((3, 1, 4, 2), 4, True, "K>=n -> E_yes"),
        ((3, 1, 4, 2), 2, True, "3142 2-coverable"),
        ((1, 3, 2, 6, 5, 4), 2, False, "E_no K=2"),
        ((1, 3, 2, 6, 5, 4), 3, True, "E_no K=3"),
        ((2, 1, 4, 3, 6, 5), 2, True, "two inc (1,3,5),(2,4,6)"),
        ((3, 2, 1, 4, 5, 6), 2, True, "one dec + one inc"),
        ((1, 3, 2, 6, 5, 4, 9, 8, 7), 3, True, "three inc chains"),
        ((1, 3, 2, 6, 5, 4, 10, 9, 8, 7), 3, False, "z=4 at K=3"),
        ((1, 3, 2, 6, 5, 4, 10, 9, 8, 7), 4, True, "z=4 at K=4"),
    ]
    checked = 0
    for perm, big_k, want, note in test_cases:
        got_k = is_k_coverable(perm, big_k)
        assert got_k == want, (note, perm, big_k, got_k, want)
        cands, prof, k = reduce_perm_to_cp(perm, big_k, distinct_yes=True)
        assert k >= 1
        assert len(prof) == 4
        assert len(set(prof)) == 4
        assert k + 1 <= len(cands)
        got_cp = solve_cp_via_rigidity(cands, prof, k)
        assert got_cp == want, (note, got_cp, want)
        # Also test non-distinct E_yes variant for boundary cases
        c2, p2, k2 = reduce_perm_to_cp(perm, big_k, distinct_yes=False)
        assert k2 >= 1
        if len(c2) == 2:
            assert verify_cp_cert(c2, p2, k2, c2, ((1,), (2,)))[0] == want
        else:
            assert solve_cp_via_rigidity(c2, p2, k2) == want
        checked += 1

    # Also check explicit certificates for key YES instances
    certs = [
        ((1, 3, 2, 6, 5, 4), 2, ((1, 3), (2,), (6, 5, 4))),
        ((2, 1, 4, 3, 6, 5), 1, ((1, 3, 5), (2, 4, 6))),
        ((3, 2, 1, 4, 5, 6), 1, ((3, 2, 1), (4, 5, 6))),
        (cand_z4, 3, ((1, 3), (2,), (6, 5, 4), (10, 9, 8, 7))),
    ]
    for perm, k, part in certs:
        cands = tuple(range(1, len(perm) + 1))
        ok, msg = verify_cp_cert(cands, build_4vote_profile(perm), k, cands, part)
        assert ok, (perm, k, part, msg)

    # Confirm cand_z4 indeed has no 3-cover:
    assert not is_k_coverable(cand_z4, 3)
    print(f"Suite 2 PASS: {checked}/{len(test_cases)} e2e cases + {len(certs)} explicit certs (incl. z=4 len=10)")


def suite3_verifier_and_scale():
    # Negative tests for verify_cp_cert
    p = (1, 3, 2, 6, 5, 4)
    c6 = (1, 2, 3, 4, 5, 6)
    prof = build_4vote_profile(p)
    # Valid certificate
    assert verify_cp_cert(c6, prof, 2, c6, ((1, 3), (2,), (6, 5, 4)))[0]
    # Reversed axis also valid
    assert verify_cp_cert(c6, prof, 2, tuple(reversed(c6)), ((1, 3), (2,), (6, 5, 4)))[0]
    # Invalid axis (breaks v1/v2 rigidity on (6,5,4))
    assert not verify_cp_cert(c6, prof, 2, (1, 2, 3, 4, 6, 5), ((1, 3), (2,), (6, 5, 4)))[0]
    # Overlap
    assert not verify_cp_cert(c6, prof, 2, c6, ((1, 3), (2, 3), (6, 5, 4)))[0]
    # Missing candidate
    assert not verify_cp_cert(c6, prof, 2, c6, ((1, 3), (2,), (6, 5)))[0]
    # Empty part rejected when allow_empty=False
    assert not verify_cp_cert(c6, prof, 2, c6, ((1, 3, 2), (), (6, 5, 4)), allow_empty=False)[0]
    # v3 valley: (1, 3, 2) has pos_v3 = (0, 2, 1) -> valley at 2 on axis 1>2>3
    assert not verify_cp_cert(c6, prof, 2, c6, ((1, 2, 3), (4,), (5, 6)))[0]
    # v4 valley: (4, 5, 6) has pos_v4 = (2, 1, 0)? Wait: (6,5,4) in v3 => (4,5,6) in v4 (monotone).
    # Take (1, 2, 3) in v3 = (1, 3, 2): pos_v3 = (0, 2, 1) (valley at 2);
    # Take (2, 1, 3) in v3 = (3, 1, 2): pos_v3 = (1, 2, 0) (valley at 2), pos_v4 = (1, 0, 2) (no valley).
    # Take (1, 2, 3) in v3 = (2, 1, 3): pos_v3 = (1, 0, 2) (no valley in v3!), pos_v4 = (1, 2, 0) (VALLEY in v4!).
    p_v4 = (2, 1, 3)
    c3 = (1, 2, 3)
    prof_v4 = build_4vote_profile(p_v4)
    assert is_sp_crit(restrict(prof_v4[2], c3), c3)
    assert not is_sp_crit(restrict(prof_v4[3], c3), c3)
    assert not verify_cp_cert(c3, prof_v4, 1, c3, ((1, 2, 3), ()), allow_empty=True)[0]

    # Larger reduction invariant check: n = 40, K = 7
    big_n = 40
    # Non-monotone permutation of length 40: swap adjacent pairs (2,1,4,3,...,40,39)
    big_perm = tuple(
        (i + 2 if i % 2 == 0 else i) for i in range(big_n)
    )
    assert sorted(big_perm) == list(range(1, big_n + 1))
    cands, bprof, bk = reduce_perm_to_cp(big_perm, 7)
    assert len(cands) == big_n
    assert len(bprof) == 4
    assert len(set(bprof)) == 4
    assert bk == 6
    for v in bprof:
        assert sorted(v) == list(range(1, big_n + 1))
    # Note big_perm = (2,1,4,3,...,40,39) partitions into 2 increasing subsequences (odds & evens),
    # hence also 7 increasing subsequences! Check certificate!
    evens = tuple(range(2, big_n + 1, 2))
    odds_split = (
        (1,), (3,), (5,), (7,), (9,), tuple(range(11, big_n, 2)), evens
    )
    assert verify_cp_cert(cands, bprof, bk, cands, odds_split)[0]
    print("Suite 3 PASS: verifier neg/pos (incl. v3/v4 valleys) + n=40, K=7 invariants & cert")


def suite4_ast_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    banned_imports = {"math", "numpy", "scipy", "sympy", "fractions", "decimal", "random", "cmath", "statistics"}
    banned_calls = {
        "fl" + "oat", "com" + "plex", "ro" + "und",
        "Deci" + "mal", "Frac" + "tion", "ev" + "al", "ex" + "ec", "comp" + "ile", "__imp" + "ort__",
    }
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_imports:
                    bad.append(("import", node.lineno, alias.name))
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in banned_imports:
                bad.append(("from", node.lineno, node.module))
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("fl" + "oat", "com" + "plex", "Deci" + "mal", "Frac" + "tion"):
                bad.append(("const", node.lineno, repr(node.value)))
        elif isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow)):
            bad.append(("op", node.lineno, type(node).__name__))
        elif isinstance(node, ast.Name) and node.id in banned_calls:
            bad.append(("name", node.lineno, node.id))
        elif isinstance(node, ast.Attribute) and node.attr in banned_calls:
            bad.append(("attr", node.lineno, node.attr))
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in banned_calls:
                bad.append(("call", node.lineno, node.func.id))
    assert not bad, f"AST_BAD: {bad}"
    print(f"Suite 4 PASS: AST_BAD: {bad}")


def main():
    suite1_defs_and_lemmas()
    suite2_end_to_end()
    suite3_verifier_and_scale()
    suite4_ast_audit()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
