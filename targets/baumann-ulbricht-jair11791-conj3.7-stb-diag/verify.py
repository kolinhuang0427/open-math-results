#!/usr/bin/env python3
"""Exact brute-force verifier for the disproof of Conjecture 3.7
(Baumann & Ulbricht, JAIR 66, 2019, p. 1107).
"""
import itertools
import sys

A = tuple(range(7))
R = frozenset({
    (0, 3), (0, 5),
    (1, 2),
    (2, 0), (2, 1), (2, 3), (2, 4),
    (3, 1), (3, 2), (3, 4), (3, 5),
    (4, 0), (4, 5),
    (5, 2), (5, 3), (5, 4), (5, 6),
})
S = frozenset({0})


def stb_extensions(verts, attacks):
    """Return all stable extensions of the induced subframework on verts."""
    vset = set(verts)
    exts = []
    sorted_v = sorted(vset)
    for r in range(len(sorted_v) + 1):
        for comb in itertools.combinations(sorted_v, r):
            E = set(comb)
            if any((a, b) in attacks for a in E for b in E):
                continue
            attacked = {b for a in E for b in vset if (a, b) in attacks}
            if (E | attacked) == vset:
                exts.append(frozenset(E))
    return exts


def is_cred_diag(diag, attacks=R):
    exts = stb_extensions(set(A) - set(diag), attacks)
    union = set().union(*exts) if exts else set()
    return len(union) > 0, exts


def is_scep_diag(diag, attacks=R):
    exts = stb_extensions(set(A) - set(diag), attacks)
    if not exts:
        return False, frozenset(), exts
    inter = frozenset.intersection(*exts)
    return len(inter) > 0, inter, exts


def all_subsets(base):
    base = sorted(base)
    for r in range(len(base) + 1):
        for comb in itertools.combinations(base, r):
            yield frozenset(comb)


def main():
    # Basic graph properties
    assert len(A) == 7
    assert len(R) == 17
    assert all(u in A and v in A and u != v for u, v in R), "Must be self-loop-free on A"

    # Step 1: F itself is inconsistent under stb
    stb_full = stb_extensions(A, R)
    assert stb_full == [], f"Expected stb(G)=[], got {stb_full}"

    # Step 2: S = {0} is a minimal argument-based stb-cred-diagnosis
    ok_cred_S, exts_S = is_cred_diag(S)
    assert ok_cred_S, "S must be a stb-cred-diagnosis"
    assert set(exts_S) == {frozenset({1, 5}), frozenset({3, 6})}, f"Unexpected stb(G_0): {exts_S}"
    ok_scep_S, _, _ = is_scep_diag(S)
    assert not ok_scep_S, "S itself is not a stb-scep-diagnosis"
    # Proper subsets of S
    ok_cred_empty, _ = is_cred_diag(frozenset())
    assert not ok_cred_empty, "Empty set must not be a stb-cred-diagnosis"

    # Step 3: Compute ALL stb-cred and stb-scep diagnoses across all 2^7 = 128 subsets
    cred_diags = set()
    scep_diags = set()
    for D in all_subsets(A):
        if is_cred_diag(D)[0]:
            cred_diags.add(D)
        if is_scep_diag(D)[0]:
            scep_diags.add(D)

    min_cred = {D for D in cred_diags if not any(P < D for P in cred_diags)}
    min_scep = {D for D in scep_diags if not any(P < D for P in scep_diags)}

    assert min_cred == {frozenset({0}), frozenset({3}), frozenset({4}), frozenset({5})}, min_cred
    assert min_scep == {frozenset({3}), frozenset({4}), frozenset({5})}, min_scep

    # Verify exact singletons claimed in proof
    for v, expected in [
        (3, {frozenset({1, 4, 6})}),
        (4, {frozenset({0, 1, 6})}),
        (5, {frozenset({2, 6})}),
    ]:
        ok, inter, exts = is_scep_diag(frozenset({v}))
        assert ok and set(exts) == expected and inter == next(iter(expected))

    # Step 4: NO minimal stb-scep-diagnosis contains S = {0}
    sup_min_scep = [Sp for Sp in min_scep if S <= Sp]
    assert sup_min_scep == [], f"Found minimal stb-scep-diagnosis containing S: {sup_min_scep}"

    # Verify uniform Case 2 argument explicitly on all 8 subsets S' <= {0,1,2,6} containing 0
    for extra in all_subsets({1, 2, 6}):
        Sp = S | extra
        B = set(A) - set(Sp)
        E1 = frozenset(B & {3, 6})
        E2 = frozenset(B & {1, 5})
        exts = set(stb_extensions(B, R))
        assert E1 in exts and E2 in exts and not (E1 & E2)
        assert not is_scep_diag(Sp)[0]

    # Bonus: check edge-minimality (deleting any single edge breaks the counterexample)
    non_essential = []
    for e in sorted(R):
        R2 = R - {e}
        if not is_cred_diag(S, R2)[0] or is_cred_diag(frozenset(), R2)[0]:
            continue
        scep2 = {D for D in all_subsets(A) if is_scep_diag(D, R2)[0]}
        min_scep2 = {D for D in scep2 if not any(P < D for P in scep2)}
        if not any(S <= Sp for Sp in min_scep2):
            non_essential.append(e)
    assert non_essential == [], f"Non-essential edges found: {non_essential}"

    print("PASS: Conjecture 3.7 (Baumann & Ulbricht, JAIR 66, 2019, p. 1107) DISPROVED.")
    print(f"  |A|={len(A)}, |R|={len(R)}, self-loops=0, S={sorted(S)}")
    print(f"  stb(G) = []")
    print(f"  stb(G_{{0}}) = {sorted(tuple(sorted(e)) for e in exts_S)}")
    print(f"  min_cred = {sorted(tuple(sorted(d)) for d in min_cred)}")
    print(f"  min_scep = {sorted(tuple(sorted(d)) for d in min_scep)}")
    print(f"  minimal stb-scep-diagnoses containing S: NONE")
    print(f"  edge-minimal: 17/17 essential")


if __name__ == "__main__":
    sys.exit(main() or 0)
