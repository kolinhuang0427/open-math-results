"""Exact zero-float verification for Schweimeier & Schroeder (2003) arXiv:cs/0311008."""

import random


def neg(lit):
    return lit[1:] if lit.startswith("~") else "~" + lit


def build_args(rules, max_len=3):
    """Build all acyclic ground arguments up to max_len rules."""
    depth_args = {}
    for _ in range(max_len):
        changed = False
        for rid, h, pb, nb in rules:
            if not pb:
                a = (h, frozenset([h]), frozenset(nb), rid, frozenset([rid]), ())
                lst = depth_args.setdefault(h, set())
                if a not in lst:
                    lst.add(a)
                    changed = True
            elif len(pb) == 1:
                for s1 in list(depth_args.get(pb[0], ())):
                    if h in s1[1] or len(s1[4]) >= max_len:
                        continue
                    a = (h, s1[1] | {h}, s1[2] | frozenset(nb), rid, s1[4] | {rid}, (s1,))
                    lst = depth_args.setdefault(h, set())
                    if a not in lst:
                        lst.add(a)
                        changed = True
            elif len(pb) == 2:
                for s1 in list(depth_args.get(pb[0], ())):
                    if h in s1[1]:
                        continue
                    for s2 in list(depth_args.get(pb[1], ())):
                        if h in s2[1]:
                            continue
                        rids = s1[4] | s2[4] | {rid}
                        if len(rids) > max_len:
                            continue
                        a = (
                            h,
                            s1[1] | s2[1] | {h},
                            s1[2] | s2[2] | frozenset(nb),
                            rid,
                            rids,
                            (s1, s2),
                        )
                        lst = depth_args.setdefault(h, set())
                        if a not in lst:
                            lst.add(a)
                            changed = True
        if not changed:
            break
    out = []
    seen = set()
    for lst in depth_args.values():
        for a in lst:
            k = (a[0], a[1], a[2], a[3], a[4])
            if k not in seen:
                seen.add(k)
                out.append(a)
    return out


def subargs(a):
    res = [a]
    for s in a[5]:
        res.extend(subargs(s))
    return res


def compute_attacks(args, gt, lifting="last_link", strict_only=False):
    """Compute all 8 attack notions under weak PS97 or strict-only preference."""
    n = len(args)
    subs = [subargs(a) for a in args]

    def arg_gt(a1, a2):
        if lifting == "last_link":
            return (a1[3], a2[3]) in gt
        if lifting == "weakest_link_elitist":
            return any(all((r1, r2) in gt for r1 in a1[4]) for r2 in a2[4])
        if lifting == "weakest_link_dem":
            return all(any((r1, r2) in gt for r1 in a1[4]) for r2 in a2[4]) and not all(
                any((r2, r1) in gt for r2 in a2[4]) for r1 in a1[4]
            )
        raise ValueError(lifting)

    u = set()
    r = set()
    rp = set()
    for i in range(n):
        for j in range(n):
            if any(L in args[j][2] for L in args[i][1]):
                u.add((i, j))
            has_r = False
            has_rp = False
            for s1 in subs[i]:
                for s2 in subs[j]:
                    if s1[0] == neg(s2[0]):
                        has_r = True
                        if not strict_only and not arg_gt(s2, s1):
                            has_rp = True
            if has_r:
                r.add((i, j))
            if strict_only:
                if has_r and arg_gt(args[i], args[j]):
                    rp.add((i, j))
            elif has_rp:
                rp.add((i, j))
    # Verify (P1) and (P2) or strict asymmetry
    assert rp <= r
    if strict_only:
        assert all((j, i) not in rp for (i, j) in rp)
    else:
        for (i, j) in r - rp:
            assert (j, i) in rp
    a = u | r
    ap = u | rp
    d = u | {e for e in rp if (e[1], e[0]) not in u}
    sd = {e for e in d if (e[1], e[0]) not in d}
    sa = {e for e in a if (e[1], e[0]) not in u}
    sap = {e for e in ap if (e[1], e[0]) not in u}
    su = {e for e in u if (e[1], e[0]) not in u}
    if strict_only:
        assert sd == sap
    # Verify attack-notion lattice inclusions
    assert su <= u <= d <= ap <= a
    assert su <= sd <= sap <= d
    assert sap <= sa <= a
    return {"u": u, "su": su, "a": a, "ap": ap, "d": d, "sd": sd, "sa": sa, "sap": sap}


def lfp(n, x_rel, y_rel):
    """Exact least fixpoint J_{x/y}."""
    S = frozenset()
    while True:
        nxt = frozenset(
            A for A in range(n) if all(any((C, B) in y_rel for C in S) for (B, t) in x_rel if t == A)
        )
        if nxt == S:
            return S
        S = nxt


NAMES = ["a", "ap", "d", "sa", "sap", "u", "sd", "su"]
ALL_PAIRS = [(x, y) for x in NAMES for y in NAMES]

ATK_LE = {
    "su": {"su", "u", "sd", "sap", "d", "ap", "sa", "a"},
    "u": {"u", "d", "ap", "a"},
    "sd": {"sd", "sap", "d", "ap", "sa", "a"},
    "sap": {"sap", "d", "ap", "sa", "a"},
    "d": {"d", "ap", "a"},
    "ap": {"ap", "a"},
    "sa": {"sa", "a"},
    "a": {"a"},
}

CLASSES_27 = [
    ["a/a", "a/ap", "a/d", "a/sa", "a/sap", "a/sd", "a/su", "a/u"],
    ["ap/a", "ap/ap", "ap/d", "ap/sa", "ap/sap", "ap/sd"],
    ["ap/su", "ap/u"],
    ["d/a", "d/ap", "d/d", "d/sa", "d/sap", "d/sd"],
    ["d/su", "d/u"],
    ["sa/a", "sa/ap", "sa/d", "sa/u"],
    ["sa/sa", "sa/sap", "sa/sd", "sa/su"],
    ["sap/a", "sap/ap", "sap/d"],
    ["sap/sa", "sap/sap", "sap/sd"],
    ["sap/u"],
    ["sap/su"],
    ["u/a", "u/sa"],
    ["u/ap", "u/d", "u/sap"],
    ["u/su", "u/u"],
    ["u/sd"],
    ["sd/a", "sd/ap", "sd/d"],
    ["sd/sa", "sd/sap"],
    ["sd/u"],
    ["sd/sd"],
    ["sd/su"],
    ["su/a"],
    ["su/ap", "su/d"],
    ["su/sa"],
    ["su/sap"],
    ["su/u"],
    ["su/sd"],
    ["su/su"],
]

CLASSES_24 = [
    ["a/a", "a/ap", "a/d", "a/sa", "a/sap", "a/sd", "a/su", "a/u"],
    ["ap/a", "ap/sa"],
    ["ap/ap", "ap/d", "ap/sap", "ap/sd"],
    ["ap/su", "ap/u"],
    ["d/a", "d/sa"],
    ["d/ap", "d/d", "d/sap", "d/sd"],
    ["d/su", "d/u"],
    ["sa/a", "sa/ap", "sa/d", "sa/u"],
    ["sa/sa", "sa/sap", "sa/sd", "sa/su"],
    ["sap/a", "sd/a"],
    ["sap/ap", "sap/d", "sd/ap", "sd/d"],
    ["sap/sa", "sd/sa"],
    ["sap/sap", "sap/sd", "sd/sap", "sd/sd"],
    ["sap/u", "sd/u"],
    ["sap/su", "sd/su"],
    ["u/a", "u/sa"],
    ["u/ap", "u/d", "u/sap", "u/sd"],
    ["u/su", "u/u"],
    ["su/a"],
    ["su/ap", "su/d"],
    ["su/sa"],
    ["su/sap", "su/sd"],
    ["su/u"],
    ["su/su"],
]


def closure_order(classes):
    k = len(classes)
    p2c = {tuple(s.split("/")): i for i, c in enumerate(classes) for s in c}
    assert len(p2c) == 64
    le = [[i == j for j in range(k)] for i in range(k)]
    for (x1, y1), i in p2c.items():
        for (x2, y2), j in p2c.items():
            if x1 in ATK_LE[x2] and y2 in ATK_LE[y1]:
                le[i][j] = True
    for m in range(k):
        for i in range(k):
            for j in range(k):
                if le[i][m] and le[m][j]:
                    le[i][j] = True
    # Check antisymmetry!
    for i in range(k):
        for j in range(k):
            if i != j:
                assert not (le[i][j] and le[j][i]), (i, j)
    return le


def verify_thm1_27_classes():
    le = closure_order(CLASSES_27)
    k = len(CLASSES_27)
    strict_le = sum(le[i][j] for i in range(k) for j in range(k) if i != j)
    need = {(i, j) for i in range(k) for j in range(k) if not le[i][j]}
    assert strict_le == 224 and len(need) == 478

    # Verify exact Hasse covers count (46)
    covers = 0
    for i in range(k):
        for j in range(k):
            if i != j and le[i][j] and not any(m not in (i, j) and le[i][m] and le[m][j] for m in range(k)):
                covers += 1
    assert covers == 46, covers

    # Exact 3 flat 5-rule counterexample programs P1, P2, P3
    P1 = (
        [(0, "r", (), ("r",)), (1, "~p", (), ("r", "~p")), (2, "~s", (), ("~q", "~s")), (3, "s", (), ()), (4, "~s", (), ("q",))],
        [],
    )
    P2 = (
        [(0, "s", (), ()), (1, "~s", (), ("~q",)), (2, "r", (), ("~s",)), (3, "p", (), ("~r",)), (4, "~r", (), ("q", "s"))],
        [(0, 1)],
    )
    P3 = (
        [(0, "~s", (), ("~s",)), (1, "r", (), ()), (2, "q", (), ()), (3, "~r", (), ("r", "~q")), (4, "q", (), ("p", "~p"))],
        [],
    )

    killed = set()
    for name, (rules, gt_list) in [("P1", P1), ("P2", P2), ("P3", P3)]:
        gt = set(gt_list)
        args = build_args(rules, max_len=1)
        assert len(args) == 5
        # Verify all 3 liftings agree identically on flat programs!
        atk_ll = compute_attacks(args, gt, lifting="last_link")
        atk_we = compute_attacks(args, gt, lifting="weakest_link_elitist")
        atk_wd = compute_attacks(args, gt, lifting="weakest_link_dem")
        assert atk_ll == atk_we == atk_wd
        Js = {p: lfp(len(args), atk_ll[p[0]], atk_ll[p[1]]) for p in ALL_PAIRS}
        # Verify all class equalities
        for c in CLASSES_27:
            vals = {Js[tuple(s.split("/"))] for s in c}
            assert len(vals) == 1, (name, c, vals)
        # Verify all theoretical inclusions
        c_vals = [Js[tuple(c[0].split("/"))] for c in CLASSES_27]
        for i in range(k):
            for j in range(k):
                if le[i][j]:
                    assert c_vals[i] <= c_vals[j], (name, i, j)
                elif not (c_vals[i] <= c_vals[j]):
                    killed.add((i, j))
    assert killed == need, (len(need - killed))

    # Verify sub-hierarchies: 6 classic notions (20 classes) and 5 original SS03 notions (13 classes)
    classic_6 = {"a", "d", "sa", "u", "sd", "su"}
    orig_5 = {"a", "d", "sa", "u", "su"}
    c6 = [c for c in CLASSES_27 if any(set(s.split("/")) <= classic_6 for s in c)]
    c5 = [c for c in CLASSES_27 if any(set(s.split("/")) <= orig_5 for s in c)]
    assert len(c6) == 20 and len(c5) == 13, (len(c6), len(c5))
    print(f"thm1_27_classes: PASS (classes=27, covers=46, le_pairs=224, separated=478/478 via 3 flat 5-rule ELPs; 6-notion=20, 5-notion=13)")


def verify_thm2_24_classes():
    le = closure_order(CLASSES_24)
    k = len(CLASSES_24)
    need = {(i, j) for i in range(k) for j in range(k) if not le[i][j]}
    rng = random.Random(2026)
    lits = ["p", "~p", "q", "~q", "r", "~r", "s", "~s"]
    killed = set()
    checked_trials = 0
    for _ in range(1500):
        nr = rng.randint(2, 5)
        rules = [(rid, rng.choice(lits), (), tuple(sorted(set(rng.sample(lits, rng.randint(0, 2)))))) for rid in range(nr)]
        gt = set()
        for i in range(nr):
            for j in range(i + 1, nr):
                if rng.randrange(2) == 0:
                    gt.add((i, j))
        for m in range(nr):
            for i in range(nr):
                for j in range(nr):
                    if (i, m) in gt and (m, j) in gt:
                        gt.add((i, j))
        args = build_args(rules, max_len=1)
        atk = compute_attacks(args, gt, strict_only=True)
        Js = {p: lfp(len(args), atk[p[0]], atk[p[1]]) for p in ALL_PAIRS}
        for c in CLASSES_24:
            assert len({Js[tuple(s.split("/"))] for s in c}) == 1
        c_vals = [Js[tuple(c[0].split("/"))] for c in CLASSES_24]
        for i in range(k):
            for j in range(k):
                if le[i][j]:
                    assert c_vals[i] <= c_vals[j]
                elif not (c_vals[i] <= c_vals[j]):
                    killed.add((i, j))
        checked_trials += 1
    assert killed == need, (len(need - killed), need - killed)
    print(f"thm2_24_classes: PASS (classes=24, le_pairs={sum(le[i][j] for i in range(k) for j in range(k) if i != j)}, separated={len(killed)}/{len(need)}, trials={checked_trials})")


def verify_chained_stress_test():
    """Stress-test all 27-class (weak) & 24-class (strict-only) equalities & inclusions on multi-premise chained arguments."""
    le27 = closure_order(CLASSES_27)
    le24 = closure_order(CLASSES_24)
    rng = random.Random(31415)
    lits = ["p", "~p", "q", "~q", "r", "~r", "s", "~s"]
    tested_w = 0
    tested_s = 0
    for strict_only in (False, True):
        classes = CLASSES_24 if strict_only else CLASSES_27
        le = le24 if strict_only else le27
        k = len(classes)
        for mode in ("last_link", "weakest_link_elitist"):
            for _ in range(1000):
                nr = rng.randint(2, 6)
                rules = []
                for rid in range(nr):
                    h = rng.choice(lits)
                    pb_k = rng.choice([0, 0, 1, 2])
                    pb = tuple(rng.sample(lits, pb_k))
                    nb = tuple(sorted(set(rng.sample(lits, rng.randint(0, 2)))))
                    rules.append((rid, h, pb, nb))
                gt = set()
                for i in range(nr):
                    for j in range(i + 1, nr):
                        if rng.randrange(2) == 0:
                            gt.add((i, j))
                for m in range(nr):
                    for i in range(nr):
                        for j in range(nr):
                            if (i, m) in gt and (m, j) in gt:
                                gt.add((i, j))
                args = build_args(rules, max_len=3)
                if not args or len(args) > 14:
                    continue
                atk = compute_attacks(args, gt, lifting=mode, strict_only=strict_only)
                Js = {p: lfp(len(args), atk[p[0]], atk[p[1]]) for p in ALL_PAIRS}
                for c in classes:
                    assert len({Js[tuple(s.split("/"))] for s in c}) == 1, (strict_only, mode, c, rules, gt)
                c_vals = [Js[tuple(c[0].split("/"))] for c in classes]
                for i in range(k):
                    for j in range(k):
                        if le[i][j]:
                            assert c_vals[i] <= c_vals[j], (strict_only, mode, i, j, rules, gt)
                if strict_only:
                    tested_s += 1
                else:
                    tested_w += 1
    print(f"chained_stress_test: PASS (weak={tested_w}, strict_only={tested_s} multi-premise prioritized ELPs across last-link & weakest-link elitist)")


if __name__ == "__main__":
    verify_thm1_27_classes()
    verify_thm2_24_classes()
    verify_chained_stress_test()
    print("ALL CHECKS PASSED")
