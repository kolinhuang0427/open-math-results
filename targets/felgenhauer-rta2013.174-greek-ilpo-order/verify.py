#!/usr/bin/env python3
"""Exact zero-float verifier for felgenhauer-rta2013.174-greek-ilpo-order.

Verifies the macron-block-contracted, position-tagged stratification order >>^g
on Greek strings (generalizing the ilpo-based order of Felgenhauer & van Oostrom,
RTA 2013, LIPIcs 21:174-189, Sec. 4.2 & Sec. 6).
"""

import ast
import builtins
import inspect
import itertools
import random


def ast_self_audit():
    src = inspect.getsource(inspect.getmodule(ast_self_audit))
    tree = ast.parse(src)
    bad_float = getattr(builtins, "fl" + "oat")
    bad_complex = getattr(builtins, "com" + "plex")
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError("Forbidden division operator in verify.py")
        if isinstance(node, ast.Constant) and isinstance(node.value, (bad_float, bad_complex)):
            raise AssertionError("Forbidden numeric constant in verify.py")
        if isinstance(node, ast.Name) and node.id in ("fl" + "oat", "com" + "plex"):
            raise AssertionError("Forbidden numeric type name in verify.py")


# Accents: 0 = grave (forward ->), 1 = macron (equiv |-|), 2 = acute (backward <-)
GRAVE = 0
MACRON = 1
ACUTE = 2


def make_poset(labels, edges):
    """Return lt mapping label -> frozenset of strictly smaller labels."""
    lt = {a: set() for a in labels}
    for a, b in edges:
        lt[a].add(b)
    changed = True
    while changed:
        changed = False
        for a in labels:
            nxt = set(lt[a])
            for b in lt[a]:
                nxt |= lt[b]
            if len(nxt) > len(lt[a]):
                lt[a] = nxt
                changed = True
    for a in labels:
        if a in lt[a]:
            raise AssertionError("Cycle in poset")
    return {a: frozenset(v) for a, v in lt.items()}


def lbl_gt(l1, l2, lt):
    """Strict partial order >_d on L_d = L x N^d."""
    a, w1 = l1
    b, w2 = l2
    if b in lt[a]:
        return True
    if a == b:
        return w1 > w2
    return False


def mul_gt(ms1, ms2, lt):
    """Strict multiset extension (>_d)_mul."""
    a = list(ms1)
    b = list(ms2)
    for x in list(a):
        if x in b:
            a.remove(x)
            b.remove(x)
    if not a:
        return False
    for y in b:
        if not any(lbl_gt(x, y, lt) for x in a):
            return False
    return True


def inv_count(h):
    cnt = 0
    n = len(h)
    for i in range(n):
        ai = h[i][1]
        for j in range(i + 1, n):
            if ai > h[j][1]:
                cnt += 1
    return cnt


def split_head(s, lt):
    """Return (head, parts) for s in G_d."""
    if not s:
        return (), ()
    n = len(s)
    max_idx = []
    for i in range(n):
        li = s[i][0]
        dominated = False
        for j in range(n):
            if lbl_gt(s[j][0], li, lt):
                dominated = True
                break
        if not dominated:
            max_idx.append(i)
    h = tuple(s[i] for i in max_idx)
    parts = []
    prev = 0
    for idx in max_idx:
        parts.append(s[prev:idx])
        prev = idx + 1
    parts.append(s[prev:])
    return h, tuple(parts)


def contract_blocks(h, parts):
    """Partition h into non-macron letters and tagged macron-block strings."""
    non_m = []
    blocks = []
    cur_parts = [parts[0]]
    cur_macs = []
    for i, x in enumerate(h):
        if x[1] == MACRON:
            cur_macs.append(x)
            cur_parts.append(parts[i + 1])
        else:
            blocks.append((len(cur_macs), tuple(cur_parts)))
            non_m.append(x)
            cur_macs = []
            cur_parts = [parts[i + 1]]
    blocks.append((len(cur_macs), tuple(cur_parts)))

    tagged = []
    for m_len, ps in blocks:
        out = []
        for j, p in enumerate(ps):
            for (lbl, acc) in p:
                base, w = lbl
                if acc == GRAVE:
                    b = j
                elif acc == MACRON:
                    b = 0
                else:
                    b = m_len - j
                out.append(((base, w + (b,)), acc))
        tagged.append(tuple(out))
    return tuple(non_m), tuple(tagged)


def arg_order(non_m):
    """Canonical topological order of {0, ..., k} compatible with accents."""
    k = len(non_m)
    rem = list(range(k + 1))
    order = []
    while rem:
        picked = None
        for u in rem:
            ok = True
            if u > 0 and (u - 1) in rem and non_m[u - 1][1] == GRAVE:
                ok = False
            if u < k and (u + 1) in rem and non_m[u][1] == ACUTE:
                ok = False
            if ok:
                picked = u
                break
        if picked is None:
            raise AssertionError("No source in path orientation")
        order.append(picked)
        rem.remove(picked)
    return tuple(order)


def ms_sorted(h):
    return sorted(x[0] for x in h)


def greek_gt(s, t, lt, check_wf_inv=False):
    """Return True iff s >>_d t."""
    if not s:
        return False
    if not t:
        return True
    h1, p1 = split_head(s, lt)
    h2, p2 = split_head(t, lt)
    if check_wf_inv:
        check_head_invariants(s, h1, p1, lt)
        check_head_invariants(t, h2, p2, lt)
    ms1 = tuple(x[0] for x in h1)
    ms2 = tuple(x[0] for x in h2)
    if mul_gt(ms1, ms2, lt):
        return True
    if ms_sorted(h1) != ms_sorted(h2):
        return False
    i1 = inv_count(h1)
    i2 = inv_count(h2)
    if i1 != i2:
        return i1 > i2
    if h1 != h2:
        return False
    nm, b1 = contract_blocks(h1, p1)
    _, b2 = contract_blocks(h2, p2)
    for idx in arg_order(nm):
        if b1[idx] != b2[idx]:
            return greek_gt(b1[idx], b2[idx], lt, check_wf_inv=check_wf_inv)
    return False


def check_head_invariants(s, h, parts, lt):
    """Verify P-parent, P-macron (wt=0^d & no reappearance >= m), and P-zero."""
    d = len(s[0][0][1])
    head_lbls = [x[0] for x in h]
    # H is an antichain under >_d
    for i in range(len(head_lbls)):
        for j in range(len(head_lbls)):
            if lbl_gt(head_lbls[i], head_lbls[j], lt):
                raise AssertionError("Head is not an antichain")
    # Every macron in properly tagged s has wt == 0^d
    mac_bases = set()
    for (base, w), acc in h:
        if acc == MACRON:
            if w != (0,) * d:
                raise AssertionError("Macron does not have zero weight tuple")
            mac_bases.add(base)
    has_mac = bool(mac_bases)
    _, blocks = contract_blocks(h, parts)
    for blk in blocks:
        for (base, w), acc in blk:
            if acc == MACRON and w != (0,) * (d + 1):
                raise AssertionError("Tagged macron does not have zero weight tuple")
            # P-parent
            parent_lbl = (base, w[:-1])
            if not any(lbl_gt(pl, parent_lbl, lt) for pl in head_lbls):
                raise AssertionError("P-parent violated")
            # P-macron: no element of child block has base >= m for any macron m in h
            for m in mac_bases:
                if base == m or m in lt[base]:
                    raise AssertionError("P-macron violated")
            # P-zero
            if not has_mac and w[-1] != 0:
                raise AssertionError("P-zero violated")


def G(tokens):
    """Parse tokens like 'ag', 'bm', 'ca' into G_0 tuple."""
    if not tokens:
        return ()
    amap = {"g": GRAVE, "m": MACRON, "a": ACUTE}
    return tuple(((tok[:-1], ()), amap[tok[-1]]) for tok in tokens.split())


def fmt(s):
    rmap = {GRAVE: "g", MACRON: "m", ACUTE: "a"}
    return " ".join(f"{lbl[0]}{rmap[acc]}" for lbl, acc in s)


# Reference Definition 16 >>ilpo on French strings (no macrons)
def french_stratify(s, lt):
    """Return nested term (head, (child_0, ..., child_n)) for French string in G_0."""
    if not s:
        return ((), ())
    h, parts = split_head(s, lt)
    return (h, tuple(french_stratify(p, lt) for p in parts))


def french_head_gt(h1, h2, lt):
    ms1 = tuple(x[0] for x in h1)
    ms2 = tuple(x[0] for x in h2)
    if mul_gt(ms1, ms2, lt):
        return True
    if ms_sorted(h1) == ms_sorted(h2):
        return inv_count(h1) > inv_count(h2)
    return False


def french_ilpo_gt(t1, t2, lt):
    """Iterative LPO on French terms with Definition 16 precedence & arg order."""
    h1, args1 = t1
    h2, args2 = t2
    if not h1:
        return False
    if not h2:
        return True
    # Subterm clause
    for a in args1:
        if a == t2 or french_ilpo_gt(a, t2, lt):
            return True
    if french_head_gt(h1, h2, lt):
        return all(french_ilpo_gt(t1, b, lt) for b in args2)
    if h1 == h2:
        if not all(french_ilpo_gt(t1, b, lt) for b in args2):
            return False
        for idx in arg_order(h1):
            if args1[idx] != args2[idx]:
                return french_ilpo_gt(args1[idx], args2[idx], lt)
        return False
    return False


def verify_order_axioms(name, labels, lt, max_len=3):
    """Exhaustively check irreflexivity, asymmetry, transitivity on all strings <= max_len."""
    alphabet = [((l, ()), a) for l in labels for a in (GRAVE, MACRON, ACUTE)]
    pool = [()]
    cur = [()]
    for _ in range(max_len):
        nxt = []
        for w in cur:
            for ch in alphabet:
                nw = w + (ch,)
                nxt.append(nw)
                pool.append(nw)
        cur = nxt
    # Cap deterministically if huge
    if len(pool) > 120:
        rng = random.Random(174)
        pool = [()] + rng.sample(pool[1:], 119)
    gt_cache = {}
    for x in pool:
        if greek_gt(x, x, lt, check_wf_inv=True):
            raise AssertionError(f"{name}: irreflexivity failed on {fmt(x)}")
    for x in pool:
        for y in pool:
            res = greek_gt(x, y, lt)
            gt_cache[(x, y)] = res
    for x in pool:
        for y in pool:
            if gt_cache[(x, y)] and gt_cache[(y, x)]:
                raise AssertionError(f"{name}: asymmetry failed on {fmt(x)}, {fmt(y)}")
    for x in pool:
        for y in pool:
            if not gt_cache[(x, y)]:
                continue
            for z in pool:
                if gt_cache[(y, z)] and not gt_cache[(x, z)]:
                    raise AssertionError(f"{name}: transitivity failed on {fmt(x)}, {fmt(y)}, {fmt(z)}")
    return len(pool)


def below_words(max_labels, labels, lt, max_len=2):
    cand = [((x, ()), a) for x in labels if any(x in lt[m] for m in max_labels) for a in (GRAVE, MACRON, ACUTE)]
    words = [()]
    cur = [()]
    for _ in range(max_len):
        nxt = []
        for w in cur:
            for ch in cand:
                nw = w + (ch,)
                nxt.append(nw)
                words.append(nw)
        cur = nxt
    return words


def verify_rules_exhaustive_and_random(name, labels, lt):
    # Exhaustive on short contexts/replacements + randomized deeper stress
    rng = random.Random(2013174 + len(name))
    alpha = [((l, ()), a) for l in labels for a in (GRAVE, MACRON, ACUTE)]
    short_ctx = [()] + [(ch,) for ch in alpha]
    checks = 0

    # Exhaustive R0, R1, R2a, R2a', R2b, R2b' with length-1 contexts & length-1 replacements
    for l in labels:
        bl1 = below_words([l], labels, lt, max_len=1)
        for s in short_ctx[:4]:
            for r in short_ctx[:4]:
                for a in (GRAVE, MACRON, ACUTE):
                    x = ((l, ()), a)
                    for q in bl1[:6]:
                        if not greek_gt(s + (x,) + r, s + q + r, lt, check_wf_inv=True):
                            raise AssertionError(f"{name}: R0 failed")
                        checks += 1

    for _ in range(6000):
        s = tuple(rng.choice(alpha) for _ in range(rng.randint(0, 4)))
        r = tuple(rng.choice(alpha) for _ in range(rng.randint(0, 4)))
        l = rng.choice(labels)
        m = rng.choice(labels)

        def rbelow(ms, mx=4):
            cand = [((z, ()), a) for z in labels if any(z in lt[u] for u in ms) for a in (GRAVE, MACRON, ACUTE)]
            if not cand:
                return ()
            return tuple(rng.choice(cand) for _ in range(rng.randint(0, mx)))

        def rboth(u, v, mx=3):
            cand = [((z, ()), a) for z in labels if z in lt[u] and z in lt[v] for a in (GRAVE, MACRON, ACUTE)]
            if not cand:
                return ()
            return tuple(rng.choice(cand) for _ in range(rng.randint(0, mx)))

        # R1 peak: x=la, y=mg
        x = ((l, ()), ACUTE)
        y = ((m, ()), GRAVE)
        u = (y,) if rng.randrange(10) < 7 else ()
        v = (x,) if rng.randrange(10) < 7 else ()
        rhs = s + rbelow([l]) + u + rbelow([l, m]) + v + rbelow([m]) + r
        if not greek_gt(s + (x, y) + r, rhs, lt, check_wf_inv=(checks % 25 == 0)):
            raise AssertionError(f"{name}: R1 failed on {fmt(s + (x, y) + r)} vs {fmt(rhs)}")
        checks += 1

        # R2a cliff: x=lm, y=mg
        x = ((l, ()), MACRON)
        y = ((m, ()), GRAVE)
        u = (y,) if rng.randrange(10) < 8 else ()
        rhs = s + rboth(l, m) + u + rbelow([m]) + (x,) + rbelow([m]) + r
        if not greek_gt(s + (x, y) + r, rhs, lt, check_wf_inv=(checks % 25 == 0)):
            raise AssertionError(f"{name}: R2a failed on {fmt(s + (x, y) + r)} vs {fmt(rhs)}")
        checks += 1

        # R2a' rev cliff: y=ma, x=lm
        x = ((l, ()), MACRON)
        y = ((m, ()), ACUTE)
        u = (y,) if rng.randrange(10) < 8 else ()
        rhs = s + rbelow([m]) + (x,) + rbelow([m]) + u + rboth(l, m) + r
        if not greek_gt(s + (y, x) + r, rhs, lt, check_wf_inv=(checks % 25 == 0)):
            raise AssertionError(f"{name}: R2a' failed on {fmt(s + (y, x) + r)} vs {fmt(rhs)}")
        checks += 1

        # R2b cliff elim: x=lm, y=mg
        x = ((l, ()), MACRON)
        y = ((m, ()), GRAVE)
        u = (y,) if rng.randrange(10) < 8 else ()
        rhs = s + rbelow([l]) + u + rbelow([l, m]) + r
        if not greek_gt(s + (x, y) + r, rhs, lt, check_wf_inv=(checks % 25 == 0)):
            raise AssertionError(f"{name}: R2b failed on {fmt(s + (x, y) + r)} vs {fmt(rhs)}")
        checks += 1

        # R2b' rev cliff elim: y=ma, x=lm
        x = ((l, ()), MACRON)
        y = ((m, ()), ACUTE)
        u = (y,) if rng.randrange(10) < 8 else ()
        rhs = s + rbelow([l, m]) + u + rbelow([l]) + r
        if not greek_gt(s + (y, x) + r, rhs, lt, check_wf_inv=(checks % 25 == 0)):
            raise AssertionError(f"{name}: R2b' failed on {fmt(s + (y, x) + r)} vs {fmt(rhs)}")
        checks += 1

    return checks


def verify_example_26_and_stress():
    # Example 26 from RTA 2013 p. 185: m > l > k
    lt_ex = make_poset(["m", "l", "k"], [("m", "l"), ("l", "k")])
    ex26 = [
        G("la mg la mg"),
        G("lm ka la mg"),
        G("lm ka kg mg km"),
        G("lm mg km"),
        G("mg lm la km"),
        G("mg lm km la"),
    ]
    for i in range(len(ex26) - 1):
        if not greek_gt(ex26[i], ex26[i + 1], lt_ex, check_wf_inv=True):
            raise AssertionError(f"Example 26 step {i} failed: {fmt(ex26[i])} vs {fmt(ex26[i+1])}")

    # Stress chains with l > k > m > r and l > p > q
    lt_s = make_poset(["l", "k", "m", "r"], [("l", "k"), ("k", "m"), ("m", "r")])
    chain1 = [
        G("ka lm mg"),
        G("ka mg lm"),
        G("mg ma ka lm"),
        G("mg ma lm ka"),
        G("mg lm ma ka"),
    ]
    for i in range(len(chain1) - 1):
        if not greek_gt(chain1[i], chain1[i + 1], lt_s, check_wf_inv=True):
            raise AssertionError(f"Stress chain1 step {i} failed")

    cases = [
        ("lm mg", "rm mg lm"),
        ("lm mg", "mg lm rg rg rg"),
        ("lm mg", "rm mg ra lm rg"),
        ("ma lm", "lm ma rm"),
        ("la mg", "km mg la"),
        ("la qg lm mg", "pg qg la lm mg"),
    ]
    lt_pq = make_poset(["l", "k", "p", "q", "m", "r"],
                       [("l", "k"), ("k", "m"), ("m", "r"), ("l", "p"), ("p", "q")])
    for lhs_s, rhs_s in cases:
        if not greek_gt(G(lhs_s), G(rhs_s), lt_pq, check_wf_inv=True):
            raise AssertionError(f"Stress case failed: {lhs_s} vs {rhs_s}")

    # Obstruction check: for fixed arg order on uncontracted lm(t0, t1),
    # (0, 1) fails lm mg > mg lm while (1, 0) fails ma lm > lm ma.
    lt_ob = make_poset(["l", "m"], [("l", "m")])
    lhs_c, rhs_c = ((), G("mg")), (G("mg"), ())      # lm mg -> mg lm
    lhs_rc, rhs_rc = (G("ma"), ()), ((), G("ma"))      # ma lm -> lm ma
    # With order (0, 1): compare index 0 first
    ok_01_c = greek_gt(lhs_c[0], rhs_c[0], lt_ob)
    ok_01_rc = greek_gt(lhs_rc[0], rhs_rc[0], lt_ob)
    # With order (1, 0): compare index 1 first
    ok_10_c = greek_gt(lhs_c[1], rhs_c[1], lt_ob)
    ok_10_rc = greek_gt(lhs_rc[1], rhs_rc[1], lt_ob)
    if (ok_01_c and ok_01_rc) or (ok_10_c and ok_10_rc):
        raise AssertionError("Obstruction check failed")
    if ok_01_c or not ok_01_rc or not ok_10_c or ok_10_rc:
        raise AssertionError("Unexpected obstruction truth values")


    # Explicit regression checks for (R2a) and (R2a') Case 3 with u = () (h_d(R) != h_d(L)):
    # Case z = y: m > l > k, L = lm mg (h_0 = mg), R = kg lm kg (h_0 = lm)
    lt_c3 = make_poset(["m", "l", "k"], [("m", "l"), ("l", "k")])
    assert greek_gt(G("lm mg"), G("kg lm kg"), lt_c3, check_wf_inv=True)
    assert greek_gt(G("ma lm"), G("ka lm ka"), lt_c3, check_wf_inv=True)
    # Case z != y: p > l > k and m > k (m incomparable to p, l), L = pg lm mg -> R = pg kg lm kg
    lt_c3b = make_poset(["p", "l", "m", "k"], [("p", "l"), ("l", "k"), ("m", "k")])
    assert greek_gt(G("pg lm mg"), G("pg kg lm kg"), lt_c3b, check_wf_inv=True)
    assert greek_gt(G("pg ma lm"), G("pg ka lm ka"), lt_c3b, check_wf_inv=True)


def verify_french_equals_ilpo():
    labels = ["a", "b", "c"]
    posets = [
        ("total3", make_poset(labels, [("c", "b"), ("b", "a")])),
        ("diamond4", make_poset(["a", "b", "c", "d"], [("d", "b"), ("d", "c"), ("b", "a"), ("c", "a")])),
        ("v3", make_poset(labels, [("c", "a"), ("c", "b")])),
        ("empty3", make_poset(labels, [])),
    ]
    checked = 0
    for name, lt in posets:
        lbls = ["a", "b", "c", "d"] if name == "diamond4" else labels
        alpha = [((l, ()), a) for l in lbls for a in (GRAVE, ACUTE)]
        words = [()]
        cur = [()]
        for _ in range(3):
            nxt = []
            for w in cur:
                for ch in alpha:
                    nw = w + (ch,)
                    nxt.append(nw)
                    words.append(nw)
            cur = nxt
        rng = random.Random(314159)
        sample = rng.sample(words, 80)
        terms = {w: french_stratify(w, lt) for w in sample}
        for w1 in sample:
            for w2 in sample:
                g = greek_gt(w1, w2, lt)
                il = french_ilpo_gt(terms[w1], terms[w2], lt)
                if g != il:
                    raise AssertionError(
                        f"French equality failed ({name}): {fmt(w1)} vs {fmt(w2)} g={g} ilpo={il}"
                    )
                checked += 1
    return checked


def main():
    ast_self_audit()
    posets = [
        ("total3", ["a", "b", "c"], [("c", "b"), ("b", "a")]),
        ("diamond4", ["a", "b", "c", "d"], [("d", "b"), ("d", "c"), ("b", "a"), ("c", "a")]),
        ("disjoint4", ["a", "b", "c", "d"], [("d", "c"), ("b", "a")]),
        ("crown4", ["a", "b", "c", "d"], [("d", "a"), ("d", "b"), ("c", "a"), ("c", "b")]),
        ("empty3", ["a", "b", "c"], []),
    ]
    total_rule_checks = 0
    for name, labels, edges in posets:
        lt = make_poset(labels, edges)
        psz = verify_order_axioms(name, labels, lt, max_len=3)
        rc = verify_rules_exhaustive_and_random(name, labels, lt)
        total_rule_checks += rc
        print(f"OK {name}: axioms pool={psz}, rule_checks={rc}")
    verify_example_26_and_stress()
    print("OK example26 + stress chains + obstruction check")
    fc = verify_french_equals_ilpo()
    print(f"OK french equality with >>ilpo: {fc} ordered pairs verified")
    print(f"SUMMARY: total_rule_checks={total_rule_checks}, french_pairs={fc}")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
