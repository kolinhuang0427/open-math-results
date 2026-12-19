#!/usr/bin/env python3
"""Exact zero-float verification suite for ECCC TR06-009 §7.2 (CC 2009 §7.2):
A Linear-Size, Logspace-Verifiable Representation of Cylindrical Embeddings.

Run: .venv/bin/python -W error targets/limaye-tr06-009-cylindrical-verify-l/verify.py
"""
import ast
import pathlib
import random
from collections import defaultdict


def assert_zero_float_ast():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal found at line {node.lineno}: {node.value}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"True division '/' found at line {node.lineno}")
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                raise AssertionError(f"float() call found at line {node.lineno}")
            if isinstance(node.func, ast.Attribute) and node.func.attr == "random":
                raise AssertionError(f".random() call found at line {node.lineno}")


def rev(h):
    eid, side = h
    return (eid, 1 - side)


def verify_cert(V_G, E_G, V_H, E_H, pi_H, r, s_star=None, t_star=None,
                lms_pi_G=None, lms_order=None, lms_L=None):
    """Exact deterministic-logspace certificate verifier (V1)-(V5).
    Zero floats; uses only exact integer/tuple comparisons.
    """
    V_G_set = set(V_G)
    V_H_set = set(V_H)
    if len(V_G_set) != len(V_G):
        return False, "Duplicate vertices in V_G", None
    if len(V_H_set) != len(V_H):
        return False, "Duplicate vertices in V_H", None
    # (V1) V_H = V_G cup {s*, t*} (if specified), G <= H, no self-loops
    if not V_G_set.issubset(V_H_set):
        return False, "V_G not subset of V_H", None
    if s_star is not None and t_star is not None:
        if s_star == t_star or s_star in V_G_set or t_star in V_G_set:
            return False, "Poles s*, t* must be distinct and fresh", None
        if V_H_set != V_G_set | {s_star, t_star}:
            return False, "V_H != V_G cup {s*, t*}", None
    for eid, (u, v) in E_G.items():
        if eid not in E_H or E_H[eid] != (u, v):
            return False, f"Edge {eid} of G missing/mismatched in H", None
    for eid, (u, v) in E_H.items():
        if u not in V_H_set or v not in V_H_set:
            return False, f"Edge {eid} endpoint outside V_H", None
        if u == v:
            return False, f"Self-loop {eid} at {u}", None

    # (V2) Surjective rank r: V_H -> {1..k} (k>=2, 1<=r(v)<=N), strict on edges, unique poles
    if set(r.keys()) != V_H_set:
        return False, "r domain != V_H", None
    N = len(V_H)
    for v, rv in r.items():
        if type(rv) is not int or not (1 <= rv <= N):
            return False, f"r({v})={rv} not an integer in 1..{N}", None
    vals = sorted(set(r.values()))
    if len(vals) < 2 or vals != list(range(1, len(vals) + 1)):
        return False, "r image not {1..k} with k >= 2", None
    k = len(vals)
    indeg = {v: 0 for v in V_H}
    outdeg = {v: 0 for v in V_H}
    for eid, (u, v) in E_H.items():
        if not (r[u] < r[v]):
            return False, f"Non-increasing edge {eid}: r({u})={r[u]} >= r({v})={r[v]}", None
        outdeg[u] += 1
        indeg[v] += 1
    sources = [v for v in V_H if indeg[v] == 0]
    sinks = [v for v in V_H if outdeg[v] == 0]
    if len(sources) != 1 or len(sinks) != 1:
        return False, f"Expected unique source/sink, got {sources}, {sinks}", None
    s_found, t_found = sources[0], sinks[0]
    if s_star is not None and s_found != s_star:
        return False, f"Source {s_found} != declared s* {s_star}", None
    if t_star is not None and t_found != t_star:
        return False, f"Sink {t_found} != declared t* {t_star}", None
    if [v for v in V_H if r[v] == 1] != [s_found]:
        return False, "r^{-1}(1) != {s*}", None
    if [v for v in V_H if r[v] == k] != [t_found]:
        return False, "r^{-1}(k) != {t*}", None

    # (V3) Valid rotation system on all 2|E_H| half-edges
    expected_inc = defaultdict(set)
    for eid, (u, v) in E_H.items():
        expected_inc[u].add((eid, 0))
        expected_inc[v].add((eid, 1))
    if set(pi_H.keys()) != V_H_set:
        return False, "pi_H keys != V_H", None
    pi_next = {}
    for v in V_H:
        cyc = pi_H[v]
        if len(cyc) != len(expected_inc[v]) or set(cyc) != expected_inc[v]:
            return False, f"pi_H[{v}] does not match incident half-edges", None
        m = len(cyc)
        for i in range(m):
            pi_next[cyc[i]] = cyc[(i + 1) % m]

    # (V4) Exact logspace face counting: count half-edges minimal in their rho-orbit
    # Note: zero visited set needed! Only stores (h, cur, is_min).
    all_h = sorted(pi_next.keys())

    def rho(h):
        return pi_next[rev(h)]

    F = 0
    for h in all_h:
        cur = rho(h)
        is_min = True
        steps = 1
        while cur != h:
            if cur < h:
                is_min = False
            cur = rho(cur)
            steps += 1
            if steps > len(all_h) + 1:
                return False, "rho not a permutation", None
        if is_min:
            F += 1

    euler = len(V_H) - len(E_H) + F
    if euler != 2:
        return False, f"Euler V-E+F = {euler} != 2 (V={len(V_H)}, E={len(E_H)}, F={F})", None

    # (V5) Optional check against supplied LMS tuple (pi_G, order, L)
    if lms_pi_G is not None or lms_order is not None or lms_L is not None:
        E_G_set = set(E_G.keys())
        if lms_pi_G is not None:
            for v in V_G:
                proj = [h for h in pi_H[v] if h[0] in E_G_set]
                exp = lms_pi_G[v]
                if len(proj) != len(exp):
                    return False, f"pi_G[{v}] length mismatch", None
                if proj:
                    if exp[0] not in proj:
                        return False, f"pi_G[{v}] missing half-edge", None
                    idx = proj.index(exp[0])
                    if proj[idx:] + proj[:idx] != list(exp):
                        return False, f"pi_G[{v}] cyclic order mismatch", None
        if lms_order is not None:
            if set(lms_order) != V_G_set or len(lms_order) != len(V_G):
                return False, "lms_order not a permutation of V_G", None
            for i in range(len(lms_order) - 1):
                if r[lms_order[i]] > r[lms_order[i + 1]]:
                    return False, "lms_order inconsistent with r", None
        if lms_L is not None:
            indeg_G = {v: 0 for v in V_G}
            outdeg_G = {v: 0 for v in V_G}
            for eid, (u, v) in E_G.items():
                outdeg_G[u] += 1
                indeg_G[v] += 1
            for v in V_G:
                cyc = pi_H[v]
                m = len(cyc)
                if indeg_G[v] == 0 and outdeg_G[v] > 0:
                    start = next(
                        i for i in range(m)
                        if cyc[i][1] == 0 and cyc[(i - 1) % m][1] == 1
                    )
                    hit = next(
                        cyc[(start + t) % m][0] for t in range(m)
                        if cyc[(start + t) % m][0] in E_G_set
                    )
                    if lms_L.get(v) != hit:
                        return False, f"Source L({v}) mismatch: got {hit}, exp {lms_L.get(v)}", None
                elif outdeg_G[v] == 0 and indeg_G[v] > 0:
                    start = next(
                        i for i in range(m)
                        if cyc[i][1] == 1 and cyc[(i + 1) % m][1] == 0
                    )
                    hit = next(
                        cyc[(start - t) % m][0] for t in range(m)
                        if cyc[(start - t) % m][0] in E_G_set
                    )
                    if lms_L.get(v) != hit:
                        return False, f"Sink L({v}) mismatch: got {hit}, exp {lms_L.get(v)}", None

    # Build face map for proof-invariant checking (not part of L verifier)
    face_of = {}
    for h in all_h:
        if h in face_of:
            continue
        cur = h
        while cur not in face_of:
            face_of[cur] = h
            cur = rho(cur)

    return True, "OK", {
        "k": k, "s_star": s_found, "t_star": t_found,
        "F": F, "face_of": face_of, "pi_next": pi_next,
    }


def check_dual_cycle_invariant(V_H, E_H, pi_H, r, info):
    """Verify Claims A, B, C and the local arc-splice invariant on every level."""
    k = info["k"]
    s_star, t_star = info["s_star"], info["t_star"]
    face_of = info["face_of"]

    # Claim C: bimodality
    for v in V_H:
        cyc = pi_H[v]
        dirs = [h[1] for h in cyc]
        trans = sum(1 for i in range(len(dirs)) if dirs[i] != dirs[(i + 1) % len(dirs)])
        if v in (s_star, t_star):
            assert trans == 0, f"Pole {v} has mixed dirs {dirs}"
        else:
            assert trans == 2, f"Vertex {v} not bimodal: dirs={dirs}"

    # Claims A & B: unique simple dual cycle for every cut j = 1..k-1
    cut_cycles = {}
    for j in range(1, k):
        E_j = [eid for eid, (u, v) in E_H.items() if r[u] <= j < r[v]]
        assert E_j, f"Empty cut at j={j}"
        out_dual = defaultdict(list)
        in_dual = defaultdict(list)
        for eid in E_j:
            fl = face_of[(eid, 0)]
            fr = face_of[(eid, 1)]
            out_dual[fl].append((eid, fr))
            in_dual[fr].append((eid, fl))
        touched = set(out_dual.keys()) | set(in_dual.keys())
        for f in touched:
            assert len(out_dual[f]) == 1 and len(in_dual[f]) == 1, (
                f"Cut j={j}, face {f}: out={out_dual[f]}, in={in_dual[f]}"
            )
        start = min(touched)
        cyc_edges = []
        cur = start
        while True:
            eid, nxt = out_dual[cur][0]
            cyc_edges.append(eid)
            cur = nxt
            if cur == start:
                break
        assert len(cyc_edges) == len(E_j), f"Cut j={j}: multiple dual cycles!"
        cut_cycles[j] = cyc_edges

    # Step 2.4: exact local splice across each v in V_j
    for j in range(2, k):
        Vj = [v for v in V_H if r[v] == j]
        prev_cyc = cut_cycles[j - 1]
        cur_cyc = cut_cycles[j]
        prev_pos = {e: i for i, e in enumerate(prev_cyc)}
        cur_pos = {e: i for i, e in enumerate(cur_cyc)}
        # Also verify W_j contraction gives identical cyclic order from both sides!
        in_owner = {}
        out_owner = {}
        for v in Vj:
            cyc = pi_H[v]
            m = len(cyc)
            start_out = next(
                i for i in range(m) if cyc[i][1] == 0 and cyc[(i - 1) % m][1] == 1
            )
            rotated = cyc[start_out:] + cyc[:start_out]
            out_lr = [h[0] for h in rotated if h[1] == 0]
            in_lr = list(reversed([h[0] for h in rotated if h[1] == 1]))
            p0 = prev_pos[in_lr[0]]
            assert [prev_cyc[(p0 + t) % len(prev_cyc)] for t in range(len(in_lr))] == in_lr
            q0 = cur_pos[out_lr[0]]
            assert [cur_cyc[(q0 + t) % len(cur_cyc)] for t in range(len(out_lr))] == out_lr
            assert face_of[(in_lr[0], 0)] == face_of[(out_lr[0], 0)]
            assert face_of[(in_lr[-1], 1)] == face_of[(out_lr[-1], 1)]
            for e in in_lr:
                in_owner[e] = ("v", v)
            for e in out_lr:
                out_owner[e] = ("v", v)

        def contract(cyc, owner):
            out = []
            for e in cyc:
                tok = owner.get(e, ("e", e))
                if not out or out[-1] != tok:
                    out.append(tok)
            if len(out) > 1 and out[0] == out[-1]:
                out.pop()
            return out

        W_prev = contract(prev_cyc, in_owner)
        W_cur = contract(cur_cyc, out_owner)
        assert len(W_prev) == len(W_cur)
        rot = W_cur.index(W_prev[0])
        assert W_cur[rot:] + W_cur[:rot] == W_prev

    # Check South Pole s* and North Pole t* cyclic orders against E_1^* and E_{k-1}^*
    e1 = cut_cycles[1]
    s_cw = [h[0] for h in pi_H[s_star]]
    rs = s_cw.index(e1[0])
    assert s_cw[rs:] + s_cw[:rs] == e1
    ek = list(reversed(cut_cycles[k - 1]))
    t_cw = [h[0] for h in pi_H[t_star]]
    rt = t_cw.index(ek[0])
    assert t_cw[rt:] + t_cw[:rt] == ek

    return cut_cycles


def recover_lms_info(V_G, E_G, pi_H, r):
    E_G_set = set(E_G.keys())
    indeg_G = {v: 0 for v in V_G}
    outdeg_G = {v: 0 for v in V_G}
    for eid, (u, v) in E_G.items():
        outdeg_G[u] += 1
        indeg_G[v] += 1
    pi_G = {v: [h for h in pi_H[v] if h[0] in E_G_set] for v in V_G}
    order = sorted(V_G, key=lambda v: (r[v], str(v)))
    L_edge = {}
    for v in V_G:
        cyc = pi_H[v]
        m = len(cyc)
        if indeg_G[v] == 0 and outdeg_G[v] > 0:
            start = next(
                i for i in range(m)
                if cyc[i][1] == 0 and cyc[(i - 1) % m][1] == 1
            )
            L_edge[v] = next(
                cyc[(start + t) % m][0] for t in range(m)
                if cyc[(start + t) % m][0] in E_G_set
            )
        elif outdeg_G[v] == 0 and indeg_G[v] > 0:
            start = next(
                i for i in range(m)
                if cyc[i][1] == 1 and cyc[(i + 1) % m][1] == 0
            )
            L_edge[v] = next(
                cyc[(start - t) % m][0] for t in range(m)
                if cyc[(start - t) % m][0] in E_G_set
            )
    return pi_G, order, L_edge


def random_planar_sspd(rng, n_mid):
    """Generate a random planar SSPD triangulation (with rotation system + rank)."""
    E = {0: (0, 2), 1: (0, 1), 2: (1, 2)}
    order = [0, 1, 2]
    pi = {
        0: [(0, 0), (1, 0)],
        1: [(1, 1), (2, 0)],
        2: [(2, 1), (0, 1)],
    }
    faces = [
        [(1, 0), (2, 0), (0, 1)],
        [(0, 0), (2, 1), (1, 1)],
    ]
    next_eid = 3
    for w in range(3, 3 + n_mid):
        fi = rng.randrange(len(faces))
        f_cyc = faces.pop(fi)
        vs = [E[h[0]][h[1]] for h in f_cyc]
        pos_vs = sorted(order.index(v) for v in vs)
        ins = rng.randint(pos_vs[0] + 1, pos_vs[2])
        order.insert(ins, w)
        rank = {v: i + 1 for i, v in enumerate(order)}
        new_hs_at_w = []
        new_eids = []
        for idx in range(3):
            u = vs[idx]
            eid = next_eid
            next_eid += 1
            new_eids.append(eid)
            if rank[u] < rank[w]:
                E[eid] = (u, w)
                h_from_u, h_from_w = (eid, 0), (eid, 1)
            else:
                E[eid] = (w, u)
                h_from_u, h_from_w = (eid, 1), (eid, 0)
            h_curr = f_cyc[idx]
            h_prev_rev = rev(f_cyc[(idx - 1) % 3])
            p_list = pi[u]
            i_prev = p_list.index(h_prev_rev)
            assert p_list[(i_prev + 1) % len(p_list)] == h_curr
            p_list.insert(i_prev + 1, h_from_u)
            new_hs_at_w.append(h_from_w)
        pi[w] = [new_hs_at_w[0], new_hs_at_w[2], new_hs_at_w[1]]
        for idx in range(3):
            nxt = (idx + 1) % 3
            e_nxt = new_eids[nxt]
            e_idx = new_eids[idx]
            h1 = (e_nxt, 0) if E[e_nxt][0] == vs[nxt] else (e_nxt, 1)
            h2 = (e_idx, 0) if E[e_idx][0] == w else (e_idx, 1)
            faces.append([f_cyc[idx], h1, h2])
    V = list(order)
    r = {v: i + 1 for i, v in enumerate(order)}
    return V, E, pi, r


def sparsify_sspd(rng, V, E, pi, r, drop_pct=45):
    E2 = dict(E)
    pi2 = {v: list(cyc) for v, cyc in pi.items()}
    indeg = defaultdict(int)
    outdeg = defaultdict(int)
    for u, v in E2.values():
        outdeg[u] += 1
        indeg[v] += 1
    eids = list(E2.keys())
    rng.shuffle(eids)
    for eid in eids:
        u, v = E2[eid]
        if outdeg[u] >= 2 and indeg[v] >= 2 and rng.randrange(100) < drop_pct:
            del E2[eid]
            outdeg[u] -= 1
            indeg[v] -= 1
            pi2[u].remove((eid, 0))
            pi2[v].remove((eid, 1))
    return V, E2, pi2, dict(r)


def compress_ranks_noninjective(rng, V, E, r):
    order = sorted(V, key=lambda v: r[v])
    new_r = {order[0]: 1}
    cur = 1
    adj = set(E.values()) | {(v, u) for (u, v) in E.values()}
    cur_layer = [order[0]]
    for v in order[1:-1]:
        if cur >= 2 and all((u, v) not in adj for u in cur_layer) and rng.randrange(2) == 0:
            new_r[v] = cur
            cur_layer.append(v)
        else:
            cur += 1
            new_r[v] = cur
            cur_layer = [v]
    new_r[order[-1]] = cur + 1
    return new_r


def test_handcrafted_and_adversarial():
    # 1. Crown cycle C_6 (non-UP cylindrical DAG, 3 sources + 3 sinks)
    V_G = ["u0", "u1", "u2", "v0", "v1", "v2"]
    E_G = {
        0: ("u0", "v0"), 1: ("u1", "v0"),
        2: ("u1", "v1"), 3: ("u2", "v1"),
        4: ("u2", "v2"), 5: ("u0", "v2"),
    }
    V_H = ["s*"] + V_G + ["t*"]
    E_H = dict(E_G)
    E_H.update({
        6: ("s*", "u0"), 7: ("s*", "u1"), 8: ("s*", "u2"),
        9: ("v0", "t*"), 10: ("v1", "t*"), 11: ("v2", "t*"),
    })
    pi_H = {
        "s*": [(6, 0), (7, 0), (8, 0)],
        "u0": [(5, 0), (0, 0), (6, 1)],
        "u1": [(1, 0), (2, 0), (7, 1)],
        "u2": [(3, 0), (4, 0), (8, 1)],
        "v0": [(9, 0), (1, 1), (0, 1)],
        "v1": [(10, 0), (3, 1), (2, 1)],
        "v2": [(11, 0), (5, 1), (4, 1)],
        "t*": [(9, 1), (11, 1), (10, 1)],
    }
    r_inj = {"s*": 1, "u0": 2, "u1": 3, "u2": 4, "v0": 5, "v1": 6, "v2": 7, "t*": 8}
    r_lay = {"s*": 1, "u0": 2, "u1": 2, "u2": 2, "v0": 3, "v1": 3, "v2": 3, "t*": 4}
    exp_L = {"u0": 5, "u1": 1, "u2": 3, "v0": 0, "v1": 2, "v2": 4}
    for name, r in [("crown-inj", r_inj), ("crown-lay", r_lay)]:
        ok, msg, info = verify_cert(V_G, E_G, V_H, E_H, pi_H, r, s_star="s*", t_star="t*")
        assert ok, f"{name}: {msg}"
        check_dual_cycle_invariant(V_H, E_H, pi_H, r, info)
        pi_G, ord_G, L_G = recover_lms_info(V_G, E_G, pi_H, r)
        assert L_G == exp_L, f"{name}: {L_G} != {exp_L}"
        ok2, msg2, _ = verify_cert(
            V_G, E_G, V_H, E_H, pi_H, r, s_star="s*", t_star="t*",
            lms_pi_G=pi_G, lms_order=ord_G, lms_L=L_G,
        )
        assert ok2, f"{name} V5: {msg2}"

    # 2. Empty graph |V|=0 -> H = s* -> t* (|E_H| = 1 = max(1, 3*0))
    V_e, E_e = ["s*", "t*"], {0: ("s*", "t*")}
    pi_e = {"s*": [(0, 0)], "t*": [(0, 1)]}
    r_e = {"s*": 1, "t*": 2}
    ok, msg, info = verify_cert([], {}, V_e, E_e, pi_e, r_e, s_star="s*", t_star="t*")
    assert ok, msg
    check_dual_cycle_invariant(V_e, E_e, pi_e, r_e, info)

    # 3. Isolated vertex
    V_i, E_i = ["s*", "v", "t*"], {0: ("s*", "v"), 1: ("v", "t*")}
    pi_i = {"s*": [(0, 0)], "v": [(0, 1), (1, 0)], "t*": [(1, 1)]}
    r_i = {"s*": 1, "v": 2, "t*": 3}
    ok, msg, info = verify_cert(["v"], {}, V_i, E_i, pi_i, r_i, s_star="s*", t_star="t*")
    assert ok, msg
    check_dual_cycle_invariant(V_i, E_i, pi_i, r_i, info)

    # 3. Parallel edges wrapping around cylinder
    V_m = ["s*", "u", "v", "t*"]
    E_m = {0: ("s*", "u"), 1: ("u", "v"), 2: ("u", "v"), 3: ("v", "t*")}
    pi_m = {
        "s*": [(0, 0)],
        "u": [(1, 0), (2, 0), (0, 1)],
        "v": [(3, 0), (2, 1), (1, 1)],
        "t*": [(3, 1)],
    }
    r_m = {"s*": 1, "u": 2, "v": 3, "t*": 4}
    ok, msg, info = verify_cert(
        ["u", "v"], {1: ("u", "v"), 2: ("u", "v")}, V_m, E_m, pi_m, r_m, s_star="s*", t_star="t*"
    )
    assert ok, msg
    check_dual_cycle_invariant(V_m, E_m, pi_m, r_m, info)

    # 4. Cut-vertex hourglass
    V_c = ["s*", "a", "b", "c", "d", "e", "t*"]
    E_c = {
        0: ("s*", "a"), 1: ("s*", "b"), 2: ("a", "c"), 3: ("b", "c"),
        4: ("c", "d"), 5: ("c", "e"), 6: ("d", "t*"), 7: ("e", "t*"),
    }
    pi_c = {
        "s*": [(0, 0), (1, 0)], "a": [(2, 0), (0, 1)], "b": [(3, 0), (1, 1)],
        "c": [(4, 0), (5, 0), (3, 1), (2, 1)],
        "d": [(6, 0), (4, 1)], "e": [(7, 0), (5, 1)], "t*": [(6, 1), (7, 1)],
    }
    r_c = {"s*": 1, "a": 2, "b": 2, "c": 3, "d": 4, "e": 4, "t*": 5}
    ok, msg, info = verify_cert(
        ["a", "b", "c", "d", "e"], {2: ("a", "c"), 3: ("b", "c"), 4: ("c", "d"), 5: ("c", "e")},
        V_c, E_c, pi_c, r_c, s_star="s*", t_star="t*",
    )
    assert ok, msg
    check_dual_cycle_invariant(V_c, E_c, pi_c, r_c, info)

    # Adversarial negative cases (7 checks)
    pi_bad_genus = dict(pi_H)
    pi_bad_genus["s*"] = [(6, 0), (8, 0), (7, 0)]
    ok, msg, _ = verify_cert(V_G, E_G, V_H, E_H, pi_bad_genus, r_lay, s_star="s*", t_star="t*")
    assert not ok and "Euler" in msg

    E_2src = {k: v for k, v in E_H.items() if k != 8}
    pi_2src = {v: [h for h in hs if h[0] != 8] for v, hs in pi_H.items()}
    ok, msg, _ = verify_cert(V_G, E_G, V_H, E_2src, pi_2src, r_lay, s_star="s*", t_star="t*")
    assert not ok and "unique source/sink" in msg

    r_bad = dict(r_inj)
    r_bad["u0"], r_bad["v0"] = r_bad["v0"], r_bad["u0"]
    ok, msg, _ = verify_cert(V_G, E_G, V_H, E_H, pi_H, r_bad, s_star="s*", t_star="t*")
    assert not ok and "Non-increasing" in msg

    r_bad1 = dict(r_lay)
    r_bad1["u0"] = 1
    ok, msg, _ = verify_cert(V_G, E_G, V_H, E_H, pi_H, r_bad1, s_star="s*", t_star="t*")
    assert not ok

    V_cyc = V_H + ["x", "y"]
    E_cyc = dict(E_H)
    E_cyc[12] = ("x", "y")
    E_cyc[13] = ("y", "x")
    pi_cyc = dict(pi_H)
    pi_cyc["x"] = [(12, 0), (13, 1)]
    pi_cyc["y"] = [(13, 0), (12, 1)]
    r_cyc = dict(r_lay)
    r_cyc["x"], r_cyc["y"] = 2, 3
    ok, msg, _ = verify_cert(V_G, E_G, V_cyc, E_cyc, pi_cyc, r_cyc)
    assert not ok

    pi_nonbi = dict(pi_H)
    pi_nonbi["v0"] = [(9, 0), (0, 1), (1, 1)]
    ok, msg, _ = verify_cert(V_G, E_G, V_H, E_H, pi_nonbi, r_lay, s_star="s*", t_star="t*")
    assert not ok and "Euler" in msg

    E_miss = {k: v for k, v in E_G.items() if k != 0}
    E_H_miss = {k: v for k, v in E_H.items() if k != 0}
    pi_H_miss = {v: [h for h in hs if h[0] != 0] for v, hs in pi_H.items()}
    ok, msg, _ = verify_cert(V_G, E_G, V_H, E_H_miss, pi_H_miss, r_lay, s_star="s*", t_star="t*")
    assert not ok and "missing/mismatched" in msg

    print("PASS: 5 handcrafted positive (incl. |V|=0 & V5 L-recovery) + 7 adversarial negative cases.")


def test_random_sspds_and_completeness():
    rng = random.Random(20261219)
    n_cuts = 0
    n_sub = 0
    for trial in range(100):
        n_mid = rng.randint(2, 22)
        V, E, pi, r = random_planar_sspd(rng, n_mid)
        s_star = next(v for v in V if r[v] == 1)
        t_star = next(v for v in V if r[v] == len(V))

        ok, msg, info = verify_cert(V, E, V, E, pi, r, s_star=None, t_star=None)
        assert ok, f"tri {trial}: {msg}"
        n_cuts += len(check_dual_cycle_invariant(V, E, pi, r, info))

        V2, E2, pi2, r2 = sparsify_sspd(rng, V, E, pi, r, drop_pct=45)
        ok, msg, info2 = verify_cert(V2, E2, V2, E2, pi2, r2)
        assert ok, f"sparse {trial}: {msg}"
        n_cuts += len(check_dual_cycle_invariant(V2, E2, pi2, r2, info2))

        r3 = compress_ranks_noninjective(rng, V2, E2, r2)
        ok, msg, info3 = verify_cert(V2, E2, V2, E2, pi2, r3)
        assert ok, f"layered {trial}: {msg}"
        n_cuts += len(check_dual_cycle_invariant(V2, E2, pi2, r3, info3))

        # Completeness proxy: take a random spanning subgraph G on V2\{s*,t*}
        # (possibly disconnected, with isolated vertices, multiple sources/sinks),
        # keep the SSPD supergraph H=(V2,E2), check (V1)-(V5) and |E_H| <= 3|V_G|!
        V_G = [v for v in V2 if v not in (s_star, t_star)]
        E_G = {
            eid: (u, v) for eid, (u, v) in E2.items()
            if u not in (s_star, t_star) and v not in (s_star, t_star) and rng.randrange(100) < 60
        }
        pi_G, ord_G, L_G = recover_lms_info(V_G, E_G, pi2, r3)
        ok4, msg4, _ = verify_cert(
            V_G, E_G, V2, E2, pi2, r3, s_star=s_star, t_star=t_star,
            lms_pi_G=pi_G, lms_order=ord_G, lms_L=L_G,
        )
        assert ok4, f"subgraph {trial}: {msg4}"
        assert len(E2) <= max(1, 3 * len(V_G)), f"size bound failed: |E_H|={len(E2)}, |V_G|={len(V_G)}"
        n_sub += 1

    print(
        f"PASS: 100 tri + 100 sparse + 100 non-injective-rank SSPDs ({n_cuts} level cuts) "
        f"+ {n_sub} random subgraph V1-V5/size-bound checks (AST zero floats)."
    )


if __name__ == "__main__":
    assert_zero_float_ast()
    test_handcrafted_and_adversarial()
    test_random_sspds_and_completeness()
