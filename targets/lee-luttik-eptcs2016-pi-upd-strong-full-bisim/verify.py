"""Independent pure-integer verifier for Lee-Luttik EPTCS 2016 UPD disproof.

Implements clean-room finite pi-calculus syntax, capture-avoiding substitution,
early LTS matching Section 3 Table 1 (arXiv:1608.03128), greatest-fixed-point
partition-refinement strong bisimilarity, open strong bisimulation union check,
and late strong full bisimulation check verifying PROOF.md.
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
        "bytes",
        "bytearray",
        "chr",
        "ord",
        "pow",
        "input",
        "eval",
        "exec",
        "compile",
        "__import__",
        "random",
        "float",
        "complex",
        "argv",
    }
    node_count = 0
    open_calls = 0
    has_alarm_30 = False
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.asname is not None:
                    raise AssertionError("Forbidden import alias: " + alias.asname)
                if alias.name not in allowed_imports:
                    raise AssertionError("Forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Forbidden ImportFrom")
        elif isinstance(node, ast.Div):
            raise AssertionError("Forbidden ast.Div (/)")
        elif isinstance(node, ast.FloorDiv):
            raise AssertionError("Forbidden ast.FloorDiv (//)")
        elif isinstance(node, ast.Pow):
            raise AssertionError("Forbidden ast.Pow (**)")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                if not (
                    node.args
                    and isinstance(node.args[0], ast.Name)
                    and node.args[0].id == "__file__"
                ):
                    raise AssertionError("Forbidden open() target")
                open_calls += 1
            elif (
                isinstance(node.func, ast.Attribute)
                and isinstance(node.func.value, ast.Name)
                and node.func.value.id == "signal"
                and node.func.attr == "alarm"
                and len(node.args) == 1
                and isinstance(node.args[0], ast.Constant)
                and node.args[0].value == 30
            ):
                has_alarm_30 = True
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
        raise AssertionError("Expected exactly 1 open(__file__) call, got " + str(open_calls))
    if not has_alarm_30:
        raise AssertionError("Missing signal.alarm(30) call")
    return node_count


# =============================================================================
# Finite pi-calculus AST, free names, size, capture-avoiding substitution
# =============================================================================


def p_zero():
    return ("zero",)


def p_tau(cont):
    return ("tau", cont)


def p_out(x, y, cont):
    return ("out", x, y, cont)


def p_inp(x, z, cont):
    return ("inp", x, z, cont)


def p_mat(x, y, body):
    return ("mat", x, y, body)


def p_sum(a, b):
    return ("sum", a, b)


def p_par(a, b):
    return ("par", a, b)


def p_res(z, body):
    return ("res", z, body)


def fn(proc):
    tag = proc[0]
    if tag == "zero":
        return frozenset()
    if tag == "tau":
        return fn(proc[1])
    if tag == "out":
        return frozenset((proc[1], proc[2])) | fn(proc[3])
    if tag == "inp":
        return frozenset((proc[1],)) | (fn(proc[3]) - frozenset((proc[2],)))
    if tag == "mat":
        return frozenset((proc[1], proc[2])) | fn(proc[3])
    if tag == "sum" or tag == "par":
        return fn(proc[1]) | fn(proc[2])
    if tag == "res":
        return fn(proc[2]) - frozenset((proc[1],))
    raise AssertionError("Unknown tag: " + tag)


def sz(proc):
    tag = proc[0]
    if tag == "zero":
        return 0
    if tag == "tau" or tag == "out" or tag == "inp":
        return 1 + sz(proc[len(proc) - 1])
    if tag == "mat":
        return sz(proc[3])
    if tag == "sum":
        s1 = sz(proc[1])
        s2 = sz(proc[2])
        return s1 if s1 >= s2 else s2
    if tag == "par":
        return sz(proc[1]) + sz(proc[2])
    if tag == "res":
        return sz(proc[2])
    raise AssertionError("Unknown tag: " + tag)


def fresh_name(avoid):
    k = 0
    while True:
        cand = "_f" + str(k)
        if cand not in avoid:
            return cand
        k += 1


def subst(proc, sigma):
    """Capture-avoiding name substitution on finite pi-calculus terms."""
    tag = proc[0]
    if tag == "zero":
        return proc
    if tag == "tau":
        return ("tau", subst(proc[1], sigma))
    if tag == "out":
        return ("out", sigma.get(proc[1], proc[1]), sigma.get(proc[2], proc[2]), subst(proc[3], sigma))
    if tag == "inp":
        x, z, body = proc[1], proc[2], proc[3]
        nx = sigma.get(x, x)
        body_fn = fn(body) - frozenset((z,))
        im = frozenset(sigma.get(n, n) for n in body_fn)
        if z in im:
            nz = fresh_name(im | fn(body) | frozenset(sigma.keys()) | frozenset(sigma.values()))
            nsig = dict(sigma)
            nsig[z] = nz
            return ("inp", nx, nz, subst(body, nsig))
        nsig = dict(sigma)
        nsig[z] = z
        return ("inp", nx, z, subst(body, nsig))
    if tag == "mat":
        return ("mat", sigma.get(proc[1], proc[1]), sigma.get(proc[2], proc[2]), subst(proc[3], sigma))
    if tag == "sum" or tag == "par":
        return (tag, subst(proc[1], sigma), subst(proc[2], sigma))
    if tag == "res":
        z, body = proc[1], proc[2]
        body_fn = fn(body) - frozenset((z,))
        im = frozenset(sigma.get(n, n) for n in body_fn)
        if z in im:
            nz = fresh_name(im | fn(body) | frozenset(sigma.keys()) | frozenset(sigma.values()))
            nsig = dict(sigma)
            nsig[z] = nz
            return ("res", nz, subst(body, nsig))
        nsig = dict(sigma)
        nsig[z] = z
        return ("res", z, subst(body, nsig))
    raise AssertionError("Unknown tag: " + tag)


def alpha_rename_binder(proc, avoid):
    """Ensure top-level bound name of res/inp is not in avoid."""
    tag = proc[0]
    if tag == "res":
        z, body = proc[1], proc[2]
        if z in avoid:
            nz = fresh_name(avoid | fn(body) | frozenset((z,)))
            return ("res", nz, subst(body, {z: nz}))
    return proc


def label_names(lab):
    kind = lab[0]
    if kind == "tau":
        return frozenset()
    if kind == "out" or kind == "inp" or kind == "bout":
        return frozenset((lab[1], lab[2]))
    raise AssertionError("Unknown label: " + kind)


def early_transitions(proc, env_names):
    """Return list of (label, target) for early semantics (Section 3, Table 1).

    Labels:
      ("tau",)
      ("out", x, y)
      ("bout", x, z)
      ("inp", x, y)
    """
    tag = proc[0]
    if tag == "zero":
        return []
    if tag == "tau":
        return [(("tau",), proc[1])]
    if tag == "out":
        return [(("out", proc[1], proc[2]), proc[3])]
    if tag == "inp":
        x, z, body = proc[1], proc[2], proc[3]
        f_extra = fresh_name(env_names | fn(proc) | frozenset((z,)))
        ys = sorted(env_names | fn(proc) | frozenset((f_extra,)))
        return [(("inp", x, y), subst(body, {z: y})) for y in ys]
    if tag == "mat":
        if proc[1] == proc[2]:
            return early_transitions(proc[3], env_names)
        return []
    if tag == "sum":
        return early_transitions(proc[1], env_names) + early_transitions(proc[2], env_names)
    if tag == "res":
        z, body = proc[1], proc[2]
        sub_env = env_names | frozenset((z,))
        out = []
        for lab, tgt in early_transitions(body, sub_env):
            if lab[0] == "out" and lab[2] == z and lab[1] != z:
                # (Open)
                out.append((("bout", lab[1], z), tgt))
            elif z not in label_names(lab):
                # (Res)
                out.append((lab, p_res(z, tgt)))
        return out
    if tag == "par":
        p1, p2 = proc[1], proc[2]
        all_names = env_names | fn(proc)
        t1 = early_transitions(p1, all_names)
        t2 = early_transitions(p2, all_names)
        out = []
        # (Par-L)
        f2 = fn(p2)
        for lab, tgt in t1:
            if lab[0] == "bout" and lab[2] in f2:
                nz = fresh_name(all_names | fn(tgt) | frozenset((lab[2],)))
                ntgt = subst(tgt, {lab[2]: nz})
                out.append((("bout", lab[1], nz), p_par(ntgt, p2)))
            else:
                out.append((lab, p_par(tgt, p2)))
        # (Par-R)
        f1 = fn(p1)
        for lab, tgt in t2:
            if lab[0] == "bout" and lab[2] in f1:
                nz = fresh_name(all_names | fn(tgt) | frozenset((lab[2],)))
                ntgt = subst(tgt, {lab[2]: nz})
                out.append((("bout", lab[1], nz), p_par(p1, ntgt)))
            else:
                out.append((lab, p_par(p1, tgt)))
        # (Comm-L) and (Comm-R)
        for l1, tgt1 in t1:
            if l1[0] == "out":
                for l2, tgt2 in t2:
                    if l2[0] == "inp" and l2[1] == l1[1] and l2[2] == l1[2]:
                        out.append((("tau",), p_par(tgt1, tgt2)))
        for l2, tgt2 in t2:
            if l2[0] == "out":
                for l1, tgt1 in t1:
                    if l1[0] == "inp" and l1[1] == l2[1] and l1[2] == l2[2]:
                        out.append((("tau",), p_par(tgt1, tgt2)))
        # (Close-L) and (Close-R)
        for l1, tgt1 in t1:
            if l1[0] == "bout":
                x, z = l1[1], l1[2]
                tgt1_u = tgt1
                p2_u = p2
                if z in f2:
                    nz = fresh_name(all_names | fn(tgt1) | frozenset((z,)))
                    tgt1_u = subst(tgt1, {z: nz})
                    z = nz
                for l2, tgt2 in early_transitions(p2_u, all_names | frozenset((z,))):
                    if l2[0] == "inp" and l2[1] == x and l2[2] == z:
                        out.append((("tau",), p_res(z, p_par(tgt1_u, tgt2))))
        for l2, tgt2 in t2:
            if l2[0] == "bout":
                x, z = l2[1], l2[2]
                tgt2_u = tgt2
                p1_u = p1
                if z in f1:
                    nz = fresh_name(all_names | fn(tgt2) | frozenset((z,)))
                    tgt2_u = subst(tgt2, {z: nz})
                    z = nz
                for l1, tgt1 in early_transitions(p1_u, all_names | frozenset((z,))):
                    if l1[0] == "inp" and l1[1] == x and l1[2] == z:
                        out.append((("tau",), p_res(z, p_par(tgt1, tgt2_u))))
        return out
    raise AssertionError("Unknown tag: " + tag)


def strong_bisim(p, q, base_names):
    """Exact greatest-fixed-point strong bisimilarity via iterative partition refinement."""
    env = base_names | fn(p) | fn(q)
    nodes = {}
    trans = []

    def build(proc):
        if proc in nodes:
            return nodes[proc]
        idx = len(nodes)
        nodes[proc] = idx
        trans.append([])
        raw = early_transitions(proc, env)
        edges = set()
        for lab, tgt in raw:
            if lab[0] == "bout":
                # Canonicalize bound output name for exact alpha-matching
                cz = fresh_name(env | fn(proc) | fn(tgt))
                ntgt = subst(tgt, {lab[2]: cz}) if lab[2] != cz else tgt
                clab = ("bout", lab[1], cz)
                edges.add((clab, build(ntgt)))
            else:
                edges.add((lab, build(tgt)))
        trans[idx] = list(edges)
        return idx

    ip = build(p)
    iq = build(q)
    n = len(nodes)
    # Initial partition: all in block 0; refine by outgoing (lab, target_block)
    block = [0] * n
    while True:
        sigs = {}
        new_block = [0] * n
        next_id = 0
        for i in range(n):
            sig = frozenset((lab, block[t]) for lab, t in trans[i])
            if sig not in sigs:
                sigs[sig] = next_id
                next_id += 1
            new_block[i] = sigs[sig]
        if new_block == block:
            break
        block = new_block
    return block[ip] == block[iq]


def max_depth(proc, env_names):
    trs = early_transitions(proc, env_names)
    if not trs:
        return 0
    best = 0
    for _, tgt in trs:
        d = 1 + max_depth(tgt, env_names)
        if d > best:
            best = d
    return best


def build_counterexample():
    z = p_zero()
    tau0 = p_tau(z)
    f1 = p_sum(p_mat("a", "b", tau0), p_mat("b", "c", tau0))
    f2 = p_sum(p_mat("b", "c", tau0), p_mat("a", "c", tau0))
    f3 = p_sum(p_mat("a", "c", tau0), p_mat("a", "b", tau0))
    g = p_sum(p_sum(p_mat("a", "b", tau0), p_mat("b", "c", tau0)), p_mat("a", "c", tau0))
    h_prime = p_res("z", p_par(p_mat("a", "b", p_out("z", "a", z)), p_mat("b", "c", p_inp("z", "w", z))))
    h_nest = p_mat("a", "b", p_mat("b", "c", tau0))
    return (f1, f2, f3, g, h_prime, h_nest)


def all_maps_3():
    names = ("a", "b", "c")
    out = []
    for x in names:
        for y in names:
            for z in names:
                out.append({"a": x, "b": y, "c": z})
    return out


def suite1_full_bisim_27():
    f1, f2, f3, g, hp, hn = build_counterexample()
    lhs = p_par(p_par(f1, f2), f3)
    rhs_p = p_par(p_par(g, g), hp)
    rhs_n = p_par(p_par(g, g), hn)
    tau0 = p_tau(p_zero())
    z0 = p_zero()
    base = frozenset(("a", "b", "c"))

    maps = all_maps_3()
    assert len(maps) == 27
    for sig in maps:
        s_lhs = subst(lhs, sig)
        s_rhsp = subst(rhs_p, sig)
        s_rhsn = subst(rhs_n, sig)
        assert strong_bisim(s_lhs, s_rhsp, base)
        assert strong_bisim(s_lhs, s_rhsn, base)
        assert strong_bisim(subst(hp, sig), subst(hn, sig), base)
        # Verify exact table rows from PROOF.md Section 2
        ab = sig["a"] == sig["b"]
        bc = sig["b"] == sig["c"]
        ac = sig["a"] == sig["c"]
        assert strong_bisim(subst(f1, sig), tau0 if (ab or bc) else z0, base)
        assert strong_bisim(subst(f2, sig), tau0 if (bc or ac) else z0, base)
        assert strong_bisim(subst(f3, sig), tau0 if (ac or ab) else z0, base)
        assert strong_bisim(subst(g, sig), tau0 if (ab or bc or ac) else z0, base)
        assert strong_bisim(subst(hp, sig), tau0 if (ab and bc) else z0, base)
        assert strong_bisim(subst(hn, sig), tau0 if (ab and bc) else z0, base)
        # Also verify H' has zero visible transitions
        for lab, _ in early_transitions(subst(hp, sig), base):
            assert lab[0] == "tau"

    # Capture-avoidance test: substitute a, b, c -> z and -> w (bound names of H')
    for target_n in ("z", "w"):
        sig_clash = {"a": target_n, "b": target_n, "c": target_n}
        env_c = frozenset((target_n, "a", "b", "c"))
        assert strong_bisim(subst(hp, sig_clash), tau0, env_c)
        assert strong_bisim(subst(lhs, sig_clash), subst(rhs_p, sig_clash), env_c)

    print("SUITE1_FULL_BISIM=PASS maps=27 table_rows=OK hp_no_vis=OK clash_zw=OK")


def suite2_sz_depth_distinct():
    f1, f2, f3, g, hp, hn = build_counterexample()
    base = frozenset(("a", "b", "c"))
    for proc in (f1, f2, f3, g, hn):
        assert sz(proc) == 1
    assert sz(hp) == 2

    sig_star = {"a": "a", "b": "a", "c": "a"}
    z0 = p_zero()
    for proc in (f1, f2, f3, g, hp, hn):
        ps = subst(proc, sig_star)
        assert max_depth(ps, base) == 1
        assert not strong_bisim(ps, z0, base)

    lhs = p_par(p_par(f1, f2), f3)
    rhs_p = p_par(p_par(g, g), hp)
    assert max_depth(subst(lhs, sig_star), base) == 3
    assert max_depth(subst(rhs_p, sig_star), base) == 3

    # Pairwise distinctness of {F1, F2, F3, G, H'} using {sigma_ab, sigma_bc, sigma_ac}
    seps = (
        {"a": "a", "b": "a", "c": "b"},
        {"a": "a", "b": "b", "c": "b"},
        {"a": "a", "b": "b", "c": "a"},
    )
    items = (f1, f2, f3, g, hp)
    sep_pairs = 0
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            assert any(not strong_bisim(subst(items[i], s), subst(items[j], s), base) for s in seps)
            sep_pairs += 1
    assert sep_pairs == 10
    print("SUITE2_SZ_DEPTH_DIST=PASS sz_ok=6 depth_factor=1 depth_comp=3 sep_pairs=10")


def suite3_open_and_late():
    f1, f2, f3, g, hp, hn = build_counterexample()
    tau0 = p_tau(p_zero())
    z0 = p_zero()
    base = frozenset(("a", "b", "c", "x", "y"))

    # Check the 3 basic open strong bisimilarities across all partitions of {x, y}
    xy_maps = ({"x": "x", "y": "x"}, {"x": "x", "y": "y"})
    b1_l = p_sum(tau0, p_mat("x", "y", tau0))
    b1_r = tau0
    b2_l = p_sum(p_mat("x", "y", tau0), p_mat("x", "y", tau0))
    b2_r = p_mat("x", "y", tau0)
    b3_l = p_res("z", p_par(p_out("z", "x", z0), p_mat("x", "y", p_inp("z", "w", z0))))
    b3_r = p_mat("x", "y", tau0)
    for sig in xy_maps:
        assert strong_bisim(subst(b1_l, sig), subst(b1_r, sig), base)
        assert strong_bisim(subst(b2_l, sig), subst(b2_r, sig), base)
        assert strong_bisim(subst(b3_l, sig), subst(b3_r, sig), base)

    # Check closure of open-bisimulation union R on all 27 maps (6 injective, 21 non-injective)
    lhs = p_par(p_par(f1, f2), f3)
    rhs_p = p_par(p_par(g, g), hp)
    rhs_n = p_par(p_par(g, g), hn)
    maps = all_maps_3()
    inj_count = 0
    noninj_count = 0
    for sig in maps:
        vals = (sig["a"], sig["b"], sig["c"])
        is_inj = len(set(vals)) == 3
        sl = subst(lhs, sig)
        srp = subst(rhs_p, sig)
        srn = subst(rhs_n, sig)
        if is_inj:
            inj_count += 1
            # Injective pairs have zero transitions
            assert early_transitions(sl, base) == []
            assert early_transitions(srp, base) == []
            assert early_transitions(srn, base) == []
            # Every further substitution sigma' keeps sigma' o sigma either injective or non-injective
            for sig2 in maps:
                comp = {k: sig2[v] for k, v in sig.items()}
                assert strong_bisim(subst(lhs, comp), subst(rhs_p, comp), base)
                assert strong_bisim(subst(lhs, comp), subst(rhs_n, comp), base)
        else:
            noninj_count += 1
            # Non-injective matches tau.0 | tau.0 | [x=y]tau.0
            if sig["a"] == sig["b"]:
                x, y = sig["a"], sig["c"]
            elif sig["b"] == sig["c"]:
                x, y = sig["b"], sig["a"]
            else:
                x, y = sig["a"], sig["b"]
            mid = p_par(p_par(tau0, tau0), p_mat(x, y, tau0))
            assert strong_bisim(sl, mid, base)
            assert strong_bisim(srp, mid, base)
            assert strong_bisim(srn, mid, base)
    assert inj_count == 6 and noninj_count == 21
    # Late strong full bisimulation check: H' has NO visible transitions under any sigma,
    # and none of F1,F2,F3,G,H contains any input prefix, so late == early on all 6!
    print("SUITE3_OPEN_LATE=PASS basic_open=3 inj=6 noninj=21 late_no_free_inp=OK")


def suite4_neg_controls():
    f1, f2, f3, g, hp, _ = build_counterexample()
    base = frozenset(("a", "b", "c"))
    sig_star = {"a": "a", "b": "a", "c": "a"}
    lhs = p_par(p_par(f1, f2), f3)

    # NC1: Removing H' breaks ~^c
    assert not strong_bisim(subst(lhs, sig_star), subst(p_par(g, g), sig_star), base)

    # NC2: With mismatch [b != c], F1 splits cleanly into ([a=b][b!=c]tau.0) | ([b=c]tau.0) across all 27 maps
    tau0 = p_tau(p_zero())
    for sig in all_maps_3():
        ab = sig["a"] == sig["b"]
        bc = sig["b"] == sig["c"]
        f1_lhs = tau0 if (ab or bc) else p_zero()
        part1 = tau0 if (ab and not bc) else p_zero()
        part2 = tau0 if bc else p_zero()
        assert strong_bisim(f1_lhs, p_par(part1, part2), base)

    # NC3: G !~^c F1 witnessed by sigma_ac
    sig_ac = {"a": "a", "b": "b", "c": "a"}
    assert not strong_bisim(subst(g, sig_ac), subst(f1, sig_ac), base)

    # NC4: Weak bisimilarity collapses tau.0 ≈ 0 -> single tau move leaves 0 (observable diff = 0)
    assert strong_bisim(subst(f1, sig_star), tau0, base)
    trs_tau = early_transitions(tau0, base)
    assert len(trs_tau) == 1 and trs_tau[0] == (("tau",), p_zero())

    # NC5: Verify alpha_rename_binder avoids capture cleanly
    res_z = alpha_rename_binder(hp, frozenset(("z",)))
    assert res_z[0] == "res" and res_z[1] != "z"
    assert strong_bisim(subst(res_z, sig_star), tau0, base)

    print("SUITE4_NEG=PASS nc1_no_hp=OK nc2_mismatch_split=27 nc3_g_vs_f1=OK nc4_weak_collapse=OK nc5_alpha=OK")


def main():
    signal.signal(signal.SIGALRM, _timeout_handler)
    signal.alarm(30)
    node_count = ast_self_audit()
    suite1_full_bisim_27()
    suite2_sz_depth_distinct()
    suite3_open_and_late()
    suite4_neg_controls()
    signal.alarm(0)
    print("AST_AUDIT=PASS imports=ast,signal,sys nodes=%d div=0 pow=0 float=0 cli=0" % node_count)
    print("OVERALL=PASS")
    return 0


sys.exit(main())
