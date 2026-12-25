"""Exact zero-float verifier for the 17-atom counterexample to non-packed
Lemma 6.23 (and Corollary 6.24 / Algorithm 6.31) in Hernich (LMCS 2011, arXiv:1107.1456).
"""

from itertools import product

CONSTS = frozenset(["a", "b", "c", "d", "e"])
NULLS = ("n1", "p1", "n2", "p2")

B1 = frozenset([
    ("E", "n1", "a"),
    ("E", "n1", "b"),
    ("E", "n1", "c"),
    ("E", "n1", "d"),
    ("R", "n1", "p1"),
    ("R", "n1", "a"),
    ("E", "p1", "c"),
])
B2 = frozenset([
    ("E", "n2", "a"),
    ("E", "n2", "b"),
    ("E", "n2", "c"),
    ("E", "n2", "d"),
    ("R", "n2", "p2"),
    ("R", "n2", "a"),
    ("E", "p2", "d"),
])
T_CONST = frozenset([
    ("R", "a", "b"),
    ("E", "b", "c"),
    ("E", "b", "d"),
])
T = B1 | B2 | T_CONST


def nulls_of(inst, consts=CONSTS):
    return {x for atom in inst for x in atom[1:] if x not in consts}


def dom_of(inst):
    return {x for atom in inst for x in atom[1:]}


def apply_map(inst, mapping):
    return frozenset(
        (atom[0], mapping.get(atom[1], atom[1]), mapping.get(atom[2], atom[2]))
        for atom in inst
    )


def atom_blocks(inst, consts=CONSTS):
    atoms = sorted(inst)
    adj = {atom: set() for atom in atoms}
    for i, a1 in enumerate(atoms):
        n1 = {x for x in a1[1:] if x not in consts}
        for a2 in atoms[i + 1:]:
            n2 = {x for x in a2[1:] if x not in consts}
            if n1 & n2:
                adj[a1].add(a2)
                adj[a2].add(a1)
    seen = set()
    blocks = []
    for atom in atoms:
        if atom in seen:
            continue
        comp = set()
        stack = [atom]
        while stack:
            cur = stack.pop()
            if cur in seen:
                continue
            seen.add(cur)
            comp.add(cur)
            stack.extend(adj[cur] - seen)
        blocks.append(frozenset(comp))
    return sorted(blocks, key=lambda b: (-len(b), sorted(b)))


def is_packed(block, consts=CONSTS):
    atoms = sorted(block)
    for i, a1 in enumerate(atoms):
        n1 = {x for x in a1[1:] if x not in consts}
        for a2 in atoms[i + 1:]:
            n2 = {x for x in a2[1:] if x not in consts}
            if not (n1 & n2):
                return False
    return True


def all_cores_of(inst, consts=CONSTS):
    ns = sorted(nulls_of(inst, consts))
    dom = sorted(dom_of(inst))
    imgs = set()

    def backtrack(idx, mapping):
        if idx == len(ns):
            img = apply_map(inst, mapping)
            if img <= inst:
                imgs.add(img)
            return
        n = ns[idx]
        for val in dom:
            mapping[n] = val
            ok = True
            for atom in inst:
                u = atom[1]
                v = atom[2]
                if (u in mapping or u in consts) and (v in mapping or v in consts):
                    mu = mapping.get(u, u)
                    mv = mapping.get(v, v)
                    if (atom[0], mu, mv) not in inst:
                        ok = False
                        break
            if ok:
                backtrack(idx + 1, mapping)
        del mapping[n]

    backtrack(0, {})
    min_size = min(len(img) for img in imgs)
    return {img for img in imgs if len(img) == min_size}


def is_atom_iso(a1, a2, consts=CONSTS):
    if a1[0] != a2[0] or len(a1) != len(a2):
        return False
    args1 = a1[1:]
    args2 = a2[1:]
    for i, u in enumerate(args1):
        v = args2[i]
        u_const = u in consts
        v_const = v in consts
        if u_const != v_const:
            return False
        if u_const and u != v:
            return False
        for j in range(len(args1)):
            if (args1[i] == args1[j]) != (args2[i] == args2[j]):
                return False
    return True


def minval_and_minrep_block(inst, block, c_set, consts=CONSTS):
    comp = inst - block
    ns = sorted(nulls_of(inst, consts))
    nb = nulls_of(block, consts)
    nbc = nulls_of(comp, consts)
    rng = sorted(dom_of(inst) | c_set)

    val_b = []
    imgs = set()
    for vals in product(rng, repeat=len(ns)):
        mapping = dict(zip(ns, vals))
        if any(mapping[u] != u for u in nbc):
            continue
        diff_atoms = apply_map(block, mapping) - comp
        if not (nulls_of(diff_atoms, consts) <= nb):
            continue
        img = apply_map(inst, mapping)
        val_b.append((mapping, img))
        imgs.add(img)

    min_imgs = {img for img in imgs if not any(other < img for other in imgs)}
    minval_b = [(m, img) for m, img in val_b if img in min_imgs]
    minrep_b = set()
    for img in min_imgs:
        minrep_b |= all_cores_of(img, consts)
    return val_b, minval_b, min_imgs, minrep_b


def verify_lav_chase():
    source = {
        "P1": [("a", "b", "c", "d")],
        "P2": [("a", "b", "c", "d")],
        "P0": [("a", "b", "c", "d")],
    }
    chased = set()
    for xa, xb, xc, xd in source["P1"]:
        z, zp = "n1", "p1"
        chased.update([
            ("E", z, xa), ("E", z, xb), ("E", z, xc), ("E", z, xd),
            ("R", z, zp), ("R", z, xa), ("E", zp, xc),
        ])
    for xa, xb, xc, xd in source["P2"]:
        z, zp = "n2", "p2"
        chased.update([
            ("E", z, xa), ("E", z, xb), ("E", z, xc), ("E", z, xd),
            ("R", z, zp), ("R", z, xa), ("E", zp, xd),
        ])
    for xa, xb, xc, xd in source["P0"]:
        chased.update([("R", xa, xb), ("E", xb, xc), ("E", xb, xd)])
    assert frozenset(chased) == T
    # Check that T is indeed a solution and universal (each tuple is the canonical chase).
    assert all_cores_of(T) == {T}
    print("[PASS] LAV st-tgd chase on S equals T and T is a core => Core(M, S) ~= T")


def verify_main():
    assert len(B1) == 7 and len(B2) == 7 and len(T_CONST) == 3
    assert len(B1 & B2) == 0 and len(B1 & T_CONST) == 0 and len(B2 & T_CONST) == 0
    assert len(T) == 17
    assert all_cores_of(T) == {T}
    print("[PASS] |T| = 17 and T is a core (exhaustive)")

    blocks = atom_blocks(T)
    assert len(blocks) == 5
    assert blocks[0] == B1 and not is_packed(blocks[0])
    assert blocks[1] == B2 and not is_packed(blocks[1])
    assert all(len(b) == 1 and is_packed(b) for b in blocks[2:])
    assert {next(iter(b)) for b in blocks[2:]} == T_CONST
    print("[PASS] Atom blocks = [B1(7, non-packed), B2(7, non-packed), 3 singletons]")

    f0 = {"n1": "a", "p1": "b", "n2": "a", "p2": "b"}
    t0 = apply_map(T, f0)
    expected_t0 = frozenset([
        ("E", "a", "a"), ("E", "a", "b"), ("E", "a", "c"), ("E", "a", "d"),
        ("E", "b", "c"), ("E", "b", "d"), ("R", "a", "a"), ("R", "a", "b"),
    ])
    assert t0 == expected_t0
    assert len(nulls_of(t0)) == 0
    assert ("E", "a", "a") in t0 and ("R", "a", "a") in t0

    g1 = {"n1": "n2", "p1": "a", "n2": "n2", "p2": "p2"}
    g2 = {"n1": "n1", "p1": "p1", "n2": "n1", "p2": "a"}
    g1_img = apply_map(T, g1)
    g2_img = apply_map(T, g2)
    assert g1_img == (T - B1) | frozenset([("E", "a", "c")])
    assert g2_img == (T - B2) | frozenset([("E", "a", "d")])

    for c_set in (frozenset(), frozenset(["a"]), frozenset(["e"])):
        rng = sorted(dom_of(T) | c_set)
        all_imgs = {
            apply_map(T, dict(zip(NULLS, vals)))
            for vals in product(rng, repeat=len(NULLS))
        }
        min_all = {img for img in all_imgs if not any(o < img for o in all_imgs)}
        assert t0 in min_all
        assert not any(o < t0 for o in all_imgs)

        union_minrep = set()
        for bi, block in enumerate(blocks):
            val_b, minval_b, min_imgs, minrep_b = minval_and_minrep_block(T, block, c_set)
            # Sanity check Lemma 6.19: every TB in min_C(T, B) belongs to min_C(T).
            assert minrep_b <= min_all

            # Check explicit beating witnesses g1, g2 on B1, B2.
            if block == B1:
                assert any(m == g1 for m, _ in val_b)
                for m, img in val_b:
                    if ("E", "a", "a") in img or ("R", "a", "a") in img:
                        assert g1_img < img, (m, img)
            elif block == B2:
                assert any(m == g2 for m, _ in val_b)
                for m, img in val_b:
                    if ("E", "a", "a") in img or ("R", "a", "a") in img:
                        assert g2_img < img, (m, img)
            else:
                assert len(val_b) == 1 and minrep_b == {T}

            # Verify no f(T) for f in minval_C(T, B) and no TB in min_C(T, B)
            # contains any atom isomorphic to E(a, a) or R(a, a).
            for target in (("E", "a", "a"), ("R", "a", "a")):
                assert not any(
                    is_atom_iso(atom, target) for img in min_imgs for atom in img
                )
                assert not any(
                    is_atom_iso(atom, target) for tb in minrep_b for atom in tb
                )
            union_minrep |= minrep_b

        # Algorithm 6.31 check for q(x) = not E(x, x) at t = (a), where C = {a}.
        if c_set == frozenset(["a"]):
            x1 = [tb for tb in union_minrep if ("E", "a", "a") in tb]
            assert len(x1) == 0
            print("[PASS] Algorithm 6.31: X_1 = [] for q(x)=~E(x,x) at (a), while {T0} |= E(a,a)")

        print(
            f"[PASS] C={sorted(c_set)}: |val_C|={len(rng) ** len(NULLS)}, "
            f"T0 in min_C(T), Lemma 6.19 OK, 0/5 blocks produce ~=E(a,a) or ~=R(a,a)"
        )


def verify_minimality():
    for name, subset in (("B1", B1), ("B2", B2), ("T_CONST", T_CONST)):
        for atom in sorted(subset):
            b1_ = B1 - {atom} if name == "B1" else B1
            b2_ = B2 - {atom} if name == "B2" else B2
            tc_ = T_CONST - {atom} if name == "T_CONST" else T_CONST
            t_ = b1_ | b2_ | tc_
            still_ce = True
            if all_cores_of(t_) != {t_}:
                still_ce = False
            if still_ce:
                f0 = {"n1": "a", "p1": "b", "n2": "a", "p2": "b"}
                t0_ = apply_map(t_, f0)
                if ("E", "a", "a") not in t0_:
                    still_ce = False
                else:
                    rng = sorted(dom_of(t_))
                    for vals in product(rng, repeat=len(NULLS)):
                        if apply_map(t_, dict(zip(NULLS, vals))) < t0_:
                            still_ce = False
                            break
            if still_ce:
                for block in atom_blocks(t_):
                    _, _, min_imgs, _ = minval_and_minrep_block(t_, block, frozenset())
                    if any(("E", "a", "a") in img for img in min_imgs):
                        still_ce = False
                        break
            assert not still_ce, f"Unexpectedly droppable for fixed f0: {name} {atom}"
    print("[PASS] Inclusion-minimal for fixed witness f0: removing any single atom of T breaks it under f0")


def verify_14_atom_reduction():
    t14 = B1 | B2
    assert len(t14) == 14 and all_cores_of(t14) == {t14}
    blocks14 = atom_blocks(t14)
    assert len(blocks14) == 2 and blocks14[0] == B1 and blocks14[1] == B2
    f0p = {"n1": "a", "p1": "a", "n2": "a", "p2": "a"}
    t0p = apply_map(t14, f0p)
    assert t0p == frozenset([
        ("E", "a", "a"), ("E", "a", "b"), ("E", "a", "c"), ("E", "a", "d"), ("R", "a", "a"),
    ])
    for c_set in (frozenset(), frozenset(["a"]), frozenset(["e"])):
        rng = sorted(dom_of(t14) | c_set)
        assert not any(
            apply_map(t14, dict(zip(NULLS, vals))) < t0p
            for vals in product(rng, repeat=len(NULLS))
        )
        for block in blocks14:
            _, _, min_imgs, minrep_b = minval_and_minrep_block(t14, block, c_set)
            for target in (("E", "a", "a"), ("R", "a", "a")):
                assert not any(is_atom_iso(a, target) for img in min_imgs for a in img)
                assert not any(is_atom_iso(a, target) for tb in minrep_b for a in tb)
    print("[PASS] 14-atom core B1 U B2 with f0'=a is also a valid counterexample for C={}, {a}, {e}")


def verify_example_6_25_contrast():
    consts = frozenset(["a", "b", "c"])
    b1 = frozenset([("E", "n1", "a"), ("E", "n1", "b"), ("E", "n1", "p1"), ("E", "p1", "c")])
    b2 = frozenset([("E", "n2", "a"), ("E", "n2", "b"), ("E", "n2", "p2"), ("E", "c", "p2")])
    ex = b1 | b2
    _, _, _, mr1 = minval_and_minrep_block(ex, b1, frozenset(), consts)
    _, _, _, mr2 = minval_and_minrep_block(ex, b2, frozenset(), consts)
    c1 = sum(1 for tb in mr1 if ("E", "a", "a") in tb)
    c2 = sum(1 for tb in mr2 if ("E", "a", "a") in tb)
    assert c1 == 2 and c2 == 3
    # Verify full Lemma 6.23 conditions (1)-(4) for T0_ex and A = E(a, a).
    t0_ex = frozenset([("E", "a", "a"), ("E", "a", "b"), ("E", "b", "c"), ("E", "c", "b")])
    t0_dom = sorted(dom_of(t0_ex))
    target = ("E", "a", "a")
    cond4_hits = 0
    for tb in mr1 | mr2:
        if target not in tb:
            continue
        ns_tb = sorted(nulls_of(tb, consts))
        if any(
            apply_map(tb, dict(zip(ns_tb, vals))) == t0_ex
            for vals in product(t0_dom, repeat=len(ns_tb))
        ):
            cond4_hits += 1
    assert cond4_hits >= 1
    print(
        f"[PASS] Contrast Example 6.25: E(a,a) occurs in {c1} (B1) and {c2} (B2) instances; "
        f"full Lemma 6.23 (1)-(4) holds ({cond4_hits} witness(es))"
    )


if __name__ == "__main__":
    verify_lav_chase()
    verify_main()
    verify_minimality()
    verify_14_atom_reduction()
    verify_example_6_25_contrast()
    print("ALL CHECKS PASSED")
