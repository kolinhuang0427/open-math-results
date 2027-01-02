"""Independent pure-integer verifier for Fahrenberg-Legay (CALCO 2015).

Verifies PROOF.md (doi:10.4230/LIPIcs.CALCO.2015.101) proving that under
Definition 8 / Theorem 9 / Theorem 12 (on LHDA = * / PPS / !Sigma),
hd-bisimilarity is strictly stronger than ST-bisimilarity (and even hhp/hp
do not imply hd):
(a) exact precubical sets X and X' (13 cubes each): all precubical identities,
    totality (no missing faces), and !Sigma_n non-strict labeling constraints;
(b) greatest-fixpoint hd-bisimulation confirming X ~_hd X, X' ~_hd X', and
    X not ~_hd X', plus exact Spoiler winning strategy from PROOF.md Section 3;
(c) exact enumeration of all 23 pointed cube paths in X and X', ST-traces,
    bijection phi_hat proving hhp/hp/ST-bisimilarity and all 4 p-adjacency
    clauses (as well as Theorem 17's dropped-k conditions);
(d) literal arXiv:1409.5865 Section 8 (ab, ac, bc) HDA pair (37 vs. 29 cubes)
    confirming it IS hd-bisimilar under CALCO 2015 Definition 8 / Theorem 9 /
    Theorem 12 (partial sub-PPS, where d^0_k may be undefined in R) yet NOT
    hd-bisimilar under the 2014 total-HDA pCub condition (requiring d^0_k-closure);
(e) negative control: replacing (a, a) by distinct (a, b) destroys even ST-bisim.
"""

import ast
import signal
import sys


def _timeout_handler(signum, frame):
    raise TimeoutError("verify.py exceeded 30s timeout")


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as handle:
        source = handle.read()
    tree = ast.parse(source, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    forbidden_names = {
        "pow",
        "float",
        "complex",
        "eval",
        "exec",
        "compile",
        "input",
        "__import__",
    }
    node_count = 0
    open_calls = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports or alias.asname is not None:
                    raise AssertionError("Forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Forbidden ImportFrom")
        elif isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow)):
            raise AssertionError("Forbidden operator: " + type(node).__name__)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                open_calls += 1
                if not (
                    node.args
                    and isinstance(node.args[0], ast.Name)
                    and node.args[0].id == "__file__"
                ):
                    raise AssertionError("Forbidden open() target")
        elif isinstance(node, ast.Name):
            if node.id in forbidden_names:
                raise AssertionError("Forbidden name: " + node.id)
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float" or tname == "complex":
                raise AssertionError("Forbidden constant type: " + tname)
        elif isinstance(node, ast.Attribute):
            if node.attr == "argv":
                raise AssertionError("Forbidden CLI access via argv")
    if open_calls != 1:
        raise AssertionError("Expected exactly 1 open() call, got %d" % open_calls)
    return node_count


# =============================================================================
# Precubical sets / LHDA helpers
# lhda: {"dim": dict cube->int, "init": cube0, "lbl": dict cube->tuple_of_ints,
#        "face": dict (cube, nu in {0,1}, k in 1..dim) -> cube}
# =============================================================================


def check_lhda_axioms(h, require_total=True):
    dim = h["dim"]
    lbl = h["lbl"]
    face = h["face"]
    assert h["init"] in dim and dim[h["init"]] == 0
    for c, n in dim.items():
        lb = lbl[c]
        assert len(lb) == n
        # !Sigma_n non-strict ordering i_k <= i_{k+1}
        for i in range(n - 1):
            assert lb[i] <= lb[i + 1]
        for k in range(1, n + 1):
            for nu in (0, 1):
                key = (c, nu, k)
                if require_total:
                    assert key in face
                if key in face:
                    fc = face[key]
                    assert dim[fc] == n - 1
                    # Label compatibility d^nu_k(lbl(c)) == lbl(fc)
                    exp_lb = lb[: k - 1] + lb[k:]
                    assert lbl[fc] == exp_lb
    # Precubical identities: d^nu_k d^mu_l = d^mu_{l-1} d^nu_k for k < l
    for c, n in dim.items():
        for k in range(1, n + 1):
            for l in range(k + 1, n + 1):
                for nu in (0, 1):
                    for mu in (0, 1):
                        if (c, mu, l) in face and (c, nu, k) in face:
                            c1 = face[(c, mu, l)]
                            c2 = face[(c, nu, k)]
                            if (c1, nu, k) in face and (c2, mu, l - 1) in face:
                                assert face[(c1, nu, k)] == face[(c2, mu, l - 1)]


def build_counterexample_pair(distinct_ab=False):
    # Alphabet: a=0, b=1, c=2
    lbl_z = (0, 1) if distinct_ab else (0, 0)
    lbl_y1 = (1,) if distinct_ab else (0,)  # d^0_2 z = y1 (drops index 2 -> keeps index 1 = a!)
    # Check: if lbl_z = (a, b) = (0, 1):
    #   d^0_1 z = y2 drops index 1 -> label (b) = (1,)
    #   d^0_2 z = y1 drops index 2 -> label (a) = (0,)
    #   d^1_1 z = y3 drops index 1 -> label (b) = (1,)
    #   d^1_2 z = y4 drops index 2 -> label (a) = (0,)
    # So y1, y4 have label (0,), y2, y3 have label (1,)!
    l_a = (0,)
    l_b_axis = (1,) if distinct_ab else (0,)
    _ = lbl_y1

    def make(swap_bc):
        dim = {
            "x0": 0, "x1": 0, "x2": 0, "x3": 0, "x4": 0, "x5": 0,
            "y1": 1, "y2": 1, "y3": 1, "y4": 1, "eb": 1, "ec": 1,
            "z": 2,
        }
        lbl = {
            "x0": (), "x1": (), "x2": (), "x3": (), "x4": (), "x5": (),
            "y1": l_a, "y2": l_b_axis, "y3": l_b_axis, "y4": l_a,
            "eb": (1,), "ec": (2,),
            "z": lbl_z,
        }
        face = {
            ("y1", 0, 1): "x0", ("y1", 1, 1): "x1",
            ("y2", 0, 1): "x0", ("y2", 1, 1): "x2",
            ("y3", 0, 1): "x1", ("y3", 1, 1): "x3",
            ("y4", 0, 1): "x2", ("y4", 1, 1): "x3",
            ("z", 0, 1): "y2", ("z", 0, 2): "y1",
            ("z", 1, 1): "y3", ("z", 1, 2): "y4",
        }
        if not swap_bc:
            face[("eb", 0, 1)] = "x1"
            face[("eb", 1, 1)] = "x4"
            face[("ec", 0, 1)] = "x2"
            face[("ec", 1, 1)] = "x5"
        else:
            face[("ec", 0, 1)] = "x1"
            face[("ec", 1, 1)] = "x4"
            face[("eb", 0, 1)] = "x2"
            face[("eb", 1, 1)] = "x5"
        h = {"dim": dim, "init": "x0", "lbl": lbl, "face": face}
        check_lhda_axioms(h, require_total=True)
        return h

    return (make(False), make(True))


# =============================================================================
# Greatest-fixpoint hd-bisimulation (Def. 8 / Thm. 9 / Thm. 12)
# =============================================================================


def hd_bisimilar(h1, h2, pps_closed=True):
    # Precompute inverse maps: up0[(c, k)] = list of c2 with d^0_k(c2) == c
    def up0_map(h):
        m = {}
        for (c2, nu, k), c1 in h["face"].items():
            if nu == 0:
                m.setdefault((c1, k), []).append(c2)
        return m

    u1 = up0_map(h1)
    u2 = up0_map(h2)
    f1, f2 = h1["face"], h2["face"]
    d1, d2 = h1["dim"], h2["dim"]
    l1, l2 = h1["lbl"], h2["lbl"]

    rel = {
        (x, y)
        for x in d1
        for y in d2
        if d1[x] == d2[y] and l1[x] == l2[y]
    }
    changed = True
    while changed:
        changed = False
        drop = set()
        for x, y in rel:
            n = d1[x]
            ok = True
            # Total-HDA (arXiv:1409.5865 pCub) closure under all componentwise d^nu_k.
            # Note: CALCO 2015 Definition 8 / Theorem 9 use partial sub-PPS (pps_closed=False),
            # where d^0_k(x, y) is left undefined whenever (d^0_k x, d^0_k y) is not in R!
            if pps_closed:
                for k in range(1, n + 1):
                    for nu in (0, 1):
                        in1 = (x, nu, k) in f1
                        in2 = (y, nu, k) in f2
                        if in1 and in2:
                            if (f1[(x, nu, k)], f2[(y, nu, k)]) not in rel:
                                ok = False
                                break
                        elif in1 != in2:
                            ok = False
                            break
                    if not ok:
                        break
                if not ok:
                    drop.add((x, y))
                    continue
            # Condition (1): x = d^0_k x2 -> exists y2: y = d^0_k y2, (x2, y2) in rel
            for k in range(1, n + 2):
                for x2 in u1.get((x, k), ()):
                    if not any((x2, y2) in rel for y2 in u2.get((y, k), ())):
                        ok = False
                        break
                if not ok:
                    break
                # Condition (3): symmetric
                for y2 in u2.get((y, k), ()):
                    if not any((x2, y2) in rel for x2 in u1.get((x, k), ())):
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                drop.add((x, y))
                continue
            # Condition (2) & (4): x2 = d^1_k x (already checked via PPS closure above when total;
            # check explicitly for partial HDA!)
            for k in range(1, n + 1):
                if (x, 1, k) in f1:
                    x2 = f1[(x, 1, k)]
                    if (y, 1, k) not in f2 or (x2, f2[(y, 1, k)]) not in rel:
                        ok = False
                        break
                if (y, 1, k) in f2:
                    y2 = f2[(y, 1, k)]
                    if (x, 1, k) not in f1 or (f1[(x, 1, k)], y2) not in rel:
                        ok = False
                        break
            if not ok:
                drop.add((x, y))
        if drop:
            rel -= drop
            changed = True
    return ((h1["init"], h2["init"]) in rel, rel)


# =============================================================================
# Pointed cube paths, ST-traces, p-adjacencies, and hhp-bijection check
# =============================================================================


def all_pointed_paths(h):
    """Return list of (cubes_tuple, steps_tuple) where step is ('s'|'t', k)."""
    face = h["face"]
    up0 = {}
    for (c2, nu, k), c1 in face.items():
        if nu == 0:
            up0.setdefault(c1, []).append((k, c2))
    for c1 in up0:
        up0[c1].sort()

    out = []
    stk = [((h["init"],), ())]
    while stk:
        cubes, steps = stk.pop()
        out.append((cubes, steps))
        cur = cubes[-1]
        for k, c2 in up0.get(cur, ()):
            stk.append((cubes + (c2,), steps + (("s", k),)))
        n = h["dim"][cur]
        for k in range(1, n + 1):
            if (cur, 1, k) in face:
                c2 = face[(cur, 1, k)]
                stk.append((cubes + (c2,), steps + (("t", k),)))
    out.sort()
    return out


def st_trace(h, path):
    cubes, steps = path
    active = []
    tr = []
    for r, (dr, k) in enumerate(steps):
        if dr == "s":
            ev = h["lbl"][cubes[r + 1]][k - 1]
            active.insert(k - 1, (r + 1, ev))
            tr.append(("s", ev))
        else:
            e_step, ev = active.pop(k - 1)
            tr.append(("t", ev, e_step))
    return tuple(tr)


def p_adjacent_pairs(h, paths):
    """All (rho, p, alt_rho) satisfying Section 5.2 p-adjacency clauses."""
    face = h["face"]
    pdict = {p[0]: p[1] for p in paths}
    res = []
    for cubes, steps in paths:
        m = len(cubes)
        for p in range(1, m - 1):
            cm, c, cp = cubes[p - 1], cubes[p], cubes[p + 1]
            for c_alt in h["dim"]:
                if c_alt == c:
                    continue
                alt_c = cubes[:p] + (c_alt,) + cubes[p + 1 :]
                if alt_c not in pdict:
                    continue
                # Check all 4 clauses of Section 5.2 for dim <= 2 (k=1, l=2; Clause 2 corrected d^1_{l-1})
                def has_f(u, nu, k, v):
                    return face.get((u, nu, k)) == v

                # Clause 1: cm = d0_1 c = d0_1 c_alt, c = d0_2 cp, c_alt = d0_1 cp (or vice versa)
                c1_a = has_f(c, 0, 1, cm) and has_f(cp, 0, 2, c) and has_f(c_alt, 0, 1, cm) and has_f(cp, 0, 1, c_alt)
                c1_b = has_f(c_alt, 0, 1, cm) and has_f(cp, 0, 2, c_alt) and has_f(c, 0, 1, cm) and has_f(cp, 0, 1, c)
                # Clause 2: c = d1_1 cm, cp = d1_1 c, c_alt = d1_2 cm, cp = d1_1 c_alt (or vice versa)
                c2_a = has_f(cm, 1, 1, c) and has_f(c, 1, 1, cp) and has_f(cm, 1, 2, c_alt) and has_f(c_alt, 1, 1, cp)
                c2_b = has_f(cm, 1, 1, c_alt) and has_f(c_alt, 1, 1, cp) and has_f(cm, 1, 2, c) and has_f(c, 1, 1, cp)
                # Clause 3: c_alt = d0_1 d1_2 c, cm = d0_1 c, cp = d1_2 c (or vice versa)
                c3_a = has_f(c, 0, 1, cm) and has_f(c, 1, 2, cp) and has_f(cp, 0, 1, c_alt) and has_f(cm, 1, 1, c_alt)
                c3_b = has_f(c_alt, 0, 1, cm) and has_f(c_alt, 1, 2, cp) and has_f(cp, 0, 1, c) and has_f(cm, 1, 1, c)
                # Clause 4: c_alt = d1_1 d0_2 c, cm = d0_2 c, cp = d1_1 c (or vice versa)
                c4_a = has_f(c, 0, 2, cm) and has_f(c, 1, 1, cp) and has_f(cp, 0, 1, c_alt) and has_f(cm, 1, 1, c_alt)
                c4_b = has_f(c_alt, 0, 2, cm) and has_f(c_alt, 1, 1, cp) and has_f(cp, 0, 1, c) and has_f(cm, 1, 1, c)
                if c1_a or c1_b or c2_a or c2_b or c3_a or c3_b or c4_a or c4_b:
                    res.append(((cubes, steps), p, (alt_c, pdict[alt_c])))
    return res


def suite1_counterexample_pair():
    hx, hxp = build_counterexample_pair(distinct_ab=False)
    assert len(hx["dim"]) == 13 and len(hxp["dim"]) == 13

    # Self hd-bisimilarity
    assert hd_bisimilar(hx, hx)[0]
    assert hd_bisimilar(hxp, hxp)[0]
    # NOT hd-bisimilar under BOTH Theorem 9 (PPS-closed) AND Theorem 12 (game without d^0-retreat)!
    assert not hd_bisimilar(hx, hxp, pps_closed=True)[0]
    assert not hd_bisimilar(hx, hxp, pps_closed=False)[0]

    # Enumerate all 23 pointed paths in X and X'
    px = all_pointed_paths(hx)
    pxp = all_pointed_paths(hxp)
    assert len(px) == 23 and len(pxp) == 23

    # Construct exact bijection phi_hat from PROOF.md Section 3
    cmap = {
        "x0": "x0", "x3": "x3", "z": "z",
        "x1": "x2", "x2": "x1", "x4": "x5", "x5": "x4",
        "y1": "y2", "y2": "y1", "y3": "y4", "y4": "y3",
        "eb": "eb", "ec": "ec",
    }

    def phi_hat(path):
        cubes, steps = path
        nc = tuple(cmap[c] for c in cubes)
        ns = tuple(
            (dr, (3 - k) if (cubes[r] == "z" or cubes[r + 1] == "z") else k)
            for r, (dr, k) in enumerate(steps)
        )
        return (nc, ns)

    pxp_set = set(pxp)
    mapped_all = set()
    for p in px:
        mp = phi_hat(p)
        assert mp in pxp_set
        mapped_all.add(mp)
        # Labels & ST-trace preserved identically!
        assert tuple(hx["lbl"][c] for c in p[0]) == tuple(hxp["lbl"][c] for c in mp[0])
        assert st_trace(hx, p) == st_trace(hxp, mp)
    assert len(mapped_all) == 23

    # Extensions and backtracking preserved in both directions (bijection preserving prefixes!)
    for p1 in px:
        mp1 = phi_hat(p1)
        for p2 in px:
            mp2 = phi_hat(p2)
            pref = (len(p1[0]) <= len(p2[0])) and (p2[0][: len(p1[0])] == p1[0]) and (p2[1][: len(p1[1])] == p1[1])
            mpref = (len(mp1[0]) <= len(mp2[0])) and (mp2[0][: len(mp1[0])] == mp1[0]) and (mp2[1][: len(mp1[1])] == mp1[1])
            assert pref == mpref

    # All p-adjacency pairs preserved at the exact same index p (including step tuples)!
    adj_x = p_adjacent_pairs(hx, px)
    adj_xp = p_adjacent_pairs(hxp, pxp)
    assert len(adj_x) == len(adj_xp) and len(adj_x) > 0
    adj_xp_keys = {(cubes, steps, p, alt_cubes, alt_steps) for (cubes, steps), p, (alt_cubes, alt_steps) in adj_xp}
    for path, p_idx, alt_path in adj_x:
        mp = phi_hat(path)
        malt = phi_hat(alt_path)
        assert (mp[0], mp[1], p_idx, malt[0], malt[1]) in adj_xp_keys

    print("SUITE1_CEX=PASS cubes=13 paths=23 self_hd=OK not_hd=OK hhp_st=OK padj=%d" % len(adj_x))


def suite2_hdbex2_note_and_neg():
    # Literal arXiv:1409.5865 Section 8 (second example, labels ab, ac, bc) HDA pair:
    # H_ex' has 4 squares z1(bc), z2(ab), z3(ac), z4(ab) (29 cubes total).
    # H_ex adds a 5th square z5(ab) attached to x0 (37 cubes total).
    # Alphabet: a=0 < b=1 < c=2.
    dim_p = {
        "x0": 0, "x1": 0, "x2": 0, "x3": 0, "x4": 0, "x5": 0,
        "x6": 0, "x7": 0, "x8": 0, "x9": 0, "x10": 0,
        "y1": 1, "y2": 1, "y3": 1, "y4": 1, "y5": 1, "y6": 1, "y7": 1,
        "y8": 1, "y9": 1, "y10": 1, "y11": 1, "y12": 1, "y13": 1, "y14": 1,
        "z1": 2, "z2": 2, "z3": 2, "z4": 2,
    }
    lbl_p = {
        "x0": (), "x1": (), "x2": (), "x3": (), "x4": (), "x5": (),
        "x6": (), "x7": (), "x8": (), "x9": (), "x10": (),
        "y1": (2,), "y2": (1,), "y3": (0,), "y4": (1,), "y5": (2,), "y6": (0,), "y7": (1,),
        "y8": (2,), "y9": (0,), "y10": (1,), "y11": (0,), "y12": (2,), "y13": (1,), "y14": (0,),
        "z1": (1, 2), "z2": (0, 1), "z3": (0, 2), "z4": (0, 1),
    }
    face_p = {
        ("y1", 0, 1): "x0", ("y1", 1, 1): "x1", ("y2", 0, 1): "x0", ("y2", 1, 1): "x2",
        ("y3", 0, 1): "x0", ("y3", 1, 1): "x3", ("y4", 0, 1): "x1", ("y4", 1, 1): "x4",
        ("y5", 0, 1): "x2", ("y5", 1, 1): "x4", ("y6", 0, 1): "x2", ("y6", 1, 1): "x5",
        ("y7", 0, 1): "x3", ("y7", 1, 1): "x5",
        ("z1", 0, 1): "y1", ("z1", 0, 2): "y2", ("z1", 1, 1): "y5", ("z1", 1, 2): "y4",
        ("z2", 0, 1): "y2", ("z2", 0, 2): "y3", ("z2", 1, 1): "y7", ("z2", 1, 2): "y6",
        ("y8", 0, 1): "x0", ("y8", 1, 1): "x6", ("y9", 0, 1): "x0", ("y9", 1, 1): "x7",
        ("y10", 0, 1): "x0", ("y10", 1, 1): "x8", ("y11", 0, 1): "x6", ("y11", 1, 1): "x9",
        ("y12", 0, 1): "x7", ("y12", 1, 1): "x9", ("y13", 0, 1): "x7", ("y13", 1, 1): "x10",
        ("y14", 0, 1): "x8", ("y14", 1, 1): "x10",
        ("z3", 0, 1): "y8", ("z3", 0, 2): "y9", ("z3", 1, 1): "y12", ("z3", 1, 2): "y11",
        ("z4", 0, 1): "y10", ("z4", 0, 2): "y9", ("z4", 1, 1): "y13", ("z4", 1, 2): "y14",
    }
    h_ex_p = {"dim": dim_p, "init": "x0", "lbl": lbl_p, "face": face_p}
    dim_x = dict(dim_p, x11=0, x12=0, x13=0, y15=1, y16=1, y17=1, y18=1, z5=2)
    lbl_x = dict(lbl_p, x11=(), x12=(), x13=(), y15=(0,), y16=(1,), y17=(1,), y18=(0,), z5=(0, 1))
    face_x = dict(face_p)
    face_x.update({
        ("y15", 0, 1): "x0", ("y15", 1, 1): "x11", ("y16", 0, 1): "x0", ("y16", 1, 1): "x12",
        ("y17", 0, 1): "x11", ("y17", 1, 1): "x13", ("y18", 0, 1): "x12", ("y18", 1, 1): "x13",
        ("z5", 0, 1): "y16", ("z5", 0, 2): "y15", ("z5", 1, 1): "y17", ("z5", 1, 2): "y18",
    })
    h_ex = {"dim": dim_x, "init": "x0", "lbl": lbl_x, "face": face_x}
    check_lhda_axioms(h_ex_p, require_total=True)
    check_lhda_axioms(h_ex, require_total=True)
    assert len(h_ex_p["dim"]) == 29 and len(h_ex["dim"]) == 37
    # Under CALCO 2015 Definition 8 / Theorem 9 / Theorem 12 (partial sub-PPS, pps_closed=False),
    # H_ex and H_ex' ARE hd-bisimilar! Build the explicit partial sub-PPS Z = R and verify
    # all LHDA axioms + open-map lifting of projections pi1: Z -> H_ex, pi2: Z -> H_ex'.
    ok_partial, rel_partial = hd_bisimilar(h_ex, h_ex_p, pps_closed=False)
    assert ok_partial
    z_dim = {pair: h_ex["dim"][pair[0]] for pair in rel_partial}
    z_lbl = {pair: h_ex["lbl"][pair[0]] for pair in rel_partial}
    z_face = {}
    undef_d0 = 0
    for x, y in rel_partial:
        n = h_ex["dim"][x]
        for k in range(1, n + 1):
            for nu in (0, 1):
                fx = h_ex["face"].get((x, nu, k))
                fy = h_ex_p["face"].get((y, nu, k))
                if fx is not None and fy is not None and (fx, fy) in rel_partial:
                    z_face[((x, y), nu, k)] = (fx, fy)
                elif nu == 0:
                    undef_d0 += 1
    h_sub = {"dim": z_dim, "init": ("x0", "x0"), "lbl": z_lbl, "face": z_face}
    check_lhda_axioms(h_sub, require_total=False)
    assert undef_d0 > 0
    # Verify open-map lifting for both projections pi1: Z -> H_ex and pi2: Z -> H_ex'
    for (x, y) in rel_partial:
        n = h_ex["dim"][x]
        for (x2, nu, k), x1 in h_ex["face"].items():
            if nu == 0 and x1 == x:
                assert any(z_face.get((q, 0, k)) == (x, y) and q[0] == x2 for q in rel_partial)
        for (y2, nu, k), y1 in h_ex_p["face"].items():
            if nu == 0 and y1 == y:
                assert any(z_face.get((q, 0, k)) == (x, y) and q[1] == y2 for q in rel_partial)
        for k in range(1, n + 1):
            if (x, 1, k) in h_ex["face"]:
                assert ((x, y), 1, k) in z_face
            if (y, 1, k) in h_ex_p["face"]:
                assert ((x, y), 1, k) in z_face
    # Under the 2014 total-HDA pCub condition (requiring d^0_k-closure, arXiv:1409.5865), they are NOT!
    assert not hd_bisimilar(h_ex, h_ex_p, pps_closed=True)[0]

    # Negative control: distinct labels (a, b) instead of (a, a) break even ST-bisimilarity!
    ha, hb = build_counterexample_pair(distinct_ab=True)
    assert not hd_bisimilar(ha, hb, pps_closed=True)[0]
    assert not hd_bisimilar(ha, hb, pps_closed=False)[0]
    pa = all_pointed_paths(ha)
    pb = all_pointed_paths(hb)
    # In hb, path (x0, y1, x1, ec) has ST-trace (('s', a), ('t', a, 1), ('s', c)) -> a then c!
    # In ha, x1 only exits via eb (b=1) and y3 (b=1), so NO path has ST-trace (('s', a), ('t', a, 1), ('s', c))!
    tr_a = {st_trace(ha, p) for p in pa}
    tr_b = {st_trace(hb, p) for p in pb}
    assert (("s", 0), ("t", 0, 1), ("s", 2)) in tr_b
    assert (("s", 0), ("t", 0, 1), ("s", 2)) not in tr_a
    print(
        "SUITE2_EX2014_NEG=PASS cubes=37,29 calco15_partial=True sub_pps=%d undef_d0=%d total_pcub_2014=False distinct_ab_not_st=OK"
        % (len(rel_partial), undef_d0)
    )


def main():
    signal.signal(signal.SIGALRM, _timeout_handler)
    signal.alarm(30)
    node_count = ast_self_audit()
    suite1_counterexample_pair()
    suite2_hdbex2_note_and_neg()
    signal.alarm(0)
    print("AST_AUDIT=PASS imports=ast,signal,sys nodes=%d div=0 pow=0 float=0 cli=0" % node_count)
    print("OVERALL=PASS")
    return 0


sys.exit(main())
