"""Exact pure-integer verifier for the undecidability proof of Boudet (DMTCS 4, 2000).

Verifies concrete instances of the reduction M -> E_{M, pi} from 2-counter Minsky
machine halting to Boudet's variable-permutation invariance problem:
  A. Boudet, "Unification of Higher-order Patterns modulo Simple Syntactic
  Equational Theories", DMTCS Vol. 4 (2000), pp. 11-30, Sec. 6 p. 26 & Sec. 7 p. 27
  (doi:10.46298/dmtcs.270).

Checks performed (zero shortcuts, raw BFS equational closure):
1. AST self-audit: imports strictly {'ast', 'sys'}, pure integer ops (+, -, *) only.
2. Regularity and size-preservation of every axiom in E_{M, d} for d = 2 and d = 3.
3. Exact Spine Equivalence Lemma: raw BFS == analytical characterization ~.
4. 1-Lambda-step syntacticness (resolvent presentation): 0-1 BFS confirms every
   equational proof uses at most 1 root Lambda-step for both d = 2 and d = 3.
5. Completeness on M_halt and soundness on M_loop (with unreachable predecessor
   qd -> qf), including exhaustive small-term non-existence check on M_loop.
6. Stage 1 + Stage 2 + Stage 3 Class-DAG bounded-height unifier construction
   (sigma -> sigma*) on adversarial general first-order E_M-unification instances,
   re-verified via raw BFS and checked against exact class bounds.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.USub, ast.Not)
    count = 0
    for node in ast.walk(tree):
        count = count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("Disallowed import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Disallowed ImportFrom")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError("Disallowed BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError("Disallowed AugAssign: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, allowed_unaryops):
                raise AssertionError("Disallowed UnaryOp: " + type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("Disallowed float/complex constant")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in (
                "float",
                "complex",
                "pow",
                "divmod",
            ):
                raise AssertionError("Disallowed call: " + node.func.id)
    return count


def mod_int(x, d):
    while x < 0:
        x = x + d
    while x >= d:
        x = x - d
    return x


def pow2(k):
    res = 1
    i = 0
    while i < k:
        res = res * 2
        i = i + 1
    return res


def is_var(t):
    return isinstance(t, str)


def term_size(t):
    if is_var(t):
        return 1
    total = 1
    for arg in t[1:]:
        total = total + term_size(arg)
    return total


def term_height(t):
    if is_var(t) or len(t) == 1:
        return 0
    best = 0
    for arg in t[1:]:
        h = term_height(arg)
        if h > best:
            best = h
    return best + 1


def vars_of(t):
    if is_var(t):
        return {t}
    out = set()
    for arg in t[1:]:
        for v in vars_of(arg):
            out.add(v)
    return out


def match_pat(pat, term, env):
    if is_var(pat):
        if pat in env:
            if env[pat] == term:
                return env
            return None
        new_env = dict(env)
        new_env[pat] = term
        return new_env
    if is_var(term) or pat[0] != term[0] or len(pat) != len(term):
        return None
    cur = env
    idx = 1
    while idx < len(pat):
        cur = match_pat(pat[idx], term[idx], cur)
        if cur is None:
            return None
        idx = idx + 1
    return cur


def apply_pat(pat, env):
    if is_var(pat):
        return env[pat]
    args = [pat[0]]
    for sub in pat[1:]:
        args.append(apply_pat(sub, env))
    return tuple(args)


def build_axioms_d(transitions, d):
    axioms = []
    c0 = ("cfg", ("q0",), ("0",), ("0",))
    cf = ("cfg", ("qf",), ("0",), ("0",))
    syms = ["S" + str(i) for i in range(d)]

    # 1. Top
    for a in range(d):
        for b in range(a + 1, d):
            axioms.append((("init", (syms[a], c0, "U")), ("init", (syms[b], c0, "U"))))

    # 2. Step (Z/dZ-charge conserving)
    for q, op, q2 in transitions:
        if op == "inc1":
            left_c = ("cfg", (q,), "X", "Y")
            right_c = ("cfg", (q2,), ("s", "X"), "Y")
        elif op == "dec1":
            left_c = ("cfg", (q,), ("s", "X"), "Y")
            right_c = ("cfg", (q2,), "X", "Y")
        elif op == "jz1":
            left_c = ("cfg", (q,), ("0",), "Y")
            right_c = ("cfg", (q2,), ("0",), "Y")
        elif op == "inc2":
            left_c = ("cfg", (q,), "X", "Y")
            right_c = ("cfg", (q2,), "X", ("s", "Y"))
        elif op == "dec2":
            left_c = ("cfg", (q,), "X", ("s", "Y"))
            right_c = ("cfg", (q2,), "X", "Y")
        elif op == "jz2":
            left_c = ("cfg", (q,), "X", ("0",))
            right_c = ("cfg", (q2,), "X", ("0",))
        else:
            raise AssertionError("Unknown op: " + op)
        seen_pairs = set()
        for a in range(d):
            for b in range(d):
                for c in range(1, d):
                    a2 = mod_int(a + c, d)
                    b2 = mod_int(b - c, d)
                    p1 = (a, b)
                    p2 = (a2, b2)
                    key = (p1, p2) if p1 <= p2 else (p2, p1)
                    if key in seen_pairs:
                        continue
                    seen_pairs.add(key)
                    axioms.append(
                        (
                            (syms[a], left_c, (syms[b], right_c, "U")),
                            (syms[a2], left_c, (syms[b2], right_c, "U")),
                        )
                    )

    # 3. Bot (cyclic shift of d-ary symbol cyc)
    xs = tuple(["X" + str(i) for i in range(d)])
    seen_bot = set()
    for a in range(d):
        for c in range(1, d):
            a2 = mod_int(a + c, d)
            xs2 = xs[c:] + xs[:c]
            key = (a, a2, c) if a < a2 else (a2, a, mod_int(d - c, d))
            if key in seen_bot:
                continue
            seen_bot.add(key)
            axioms.append(
                (
                    (syms[a], cf, ("cyc",) + xs),
                    (syms[a2], cf, ("cyc",) + xs2),
                )
            )

    # 4. Escape
    for a in range(d):
        for b in range(a + 1, d):
            axioms.append(((syms[a], "X", ("bot",)), (syms[b], "X", ("bot",))))

    # Verify regularity and strict size preservation on every axiom
    for l_term, r_term in axioms:
        assert term_size(l_term) == term_size(r_term)
        assert vars_of(l_term) == vars_of(r_term)

    sym_axioms = []
    for l_term, r_term in axioms:
        sym_axioms.append((l_term, r_term))
        sym_axioms.append((r_term, l_term))
    return axioms, sym_axioms


def one_step_root(t, sym_axioms):
    out = set()
    for l_pat, r_pat in sym_axioms:
        env = match_pat(l_pat, t, {})
        if env is not None:
            out.add(apply_pat(r_pat, env))
    return out


def one_step_all(t, sym_axioms):
    out = one_step_root(t, sym_axioms)
    if not is_var(t):
        idx = 1
        while idx < len(t):
            for sub in one_step_all(t[idx], sym_axioms):
                out.add(t[:idx] + (sub,) + t[idx + 1 :])
            idx = idx + 1
    return out


def bfs_min_root_steps(start, sym_axioms, limit):
    """Exact 0-1 BFS (using two lists) computing minimum Lambda-steps from start to all u in [start]."""
    dist = {start: 0}
    zero_q = [start]
    one_q = []
    z_head = 0
    o_head = 0
    while z_head < len(zero_q) or o_head < len(one_q):
        if z_head < len(zero_q):
            cur = zero_q[z_head]
            z_head = z_head + 1
        else:
            cur = one_q[o_head]
            o_head = o_head + 1
        d = dist[cur]
        # 0-cost non-root steps
        if not is_var(cur):
            idx = 1
            while idx < len(cur):
                for sub in one_step_all(cur[idx], sym_axioms):
                    nxt = cur[:idx] + (sub,) + cur[idx + 1 :]
                    if nxt not in dist or d < dist[nxt]:
                        dist[nxt] = d
                        zero_q.append(nxt)
                idx = idx + 1
        # 1-cost root steps
        for nxt in one_step_root(cur, sym_axioms):
            nd = d + 1
            if nxt not in dist or nd < dist[nxt]:
                dist[nxt] = nd
                one_q.append(nxt)
        assert len(dist) <= limit
    return dist


def make_analytic_eq_d(transitions, d):
    c0 = ("cfg", ("q0",), ("0",), ("0",))
    cf = ("cfg", ("qf",), ("0",), ("0",))
    sym_to_tag = {}
    for i in range(d):
        sym_to_tag["S" + str(i)] = i
    memo = {}

    def eq(t1, t2):
        if t1 == t2:
            return True
        k = (t1, t2) if str(t1) <= str(t2) else (t2, t1)
        if k in memo:
            return memo[k]
        res = _eq(t1, t2)
        memo[k] = res
        return res

    def step_ext(cfg1, cfg2):
        if cfg1[0] != "cfg" or cfg2[0] != "cfg":
            return False
        q1, u1, v1 = cfg1[1], cfg1[2], cfg1[3]
        q2, u2, v2 = cfg2[1], cfg2[2], cfg2[3]
        for q, op, qp in transitions:
            if q1 != (q,) or q2 != (qp,):
                continue
            if op == "inc1" and u2[0] == "s" and eq(u2[1], u1) and eq(v1, v2):
                return True
            if op == "dec1" and u1[0] == "s" and eq(u1[1], u2) and eq(v1, v2):
                return True
            if op == "jz1" and eq(u1, ("0",)) and eq(u2, ("0",)) and eq(v1, v2):
                return True
            if op == "inc2" and v2[0] == "s" and eq(v2[1], v1) and eq(u1, u2):
                return True
            if op == "dec2" and v1[0] == "s" and eq(v1[1], v2) and eq(u1, u2):
                return True
            if op == "jz2" and eq(v1, ("0",)) and eq(v2, ("0",)) and eq(u1, u2):
                return True
        return False

    def unroll(t):
        tags = []
        cfgs = []
        cur = t
        while cur[0] in sym_to_tag:
            tags.append(sym_to_tag[cur[0]])
            cfgs.append(cur[1])
            cur = cur[2]
        return tags, cfgs, cur

    def sum_slice(arr, lo, hi):
        s = 0
        idx = lo
        while idx <= hi:
            s = s + arr[idx]
            idx = idx + 1
        return s

    def check_spine(t1, t2, under_init):
        a1, c1, b1 = unroll(t1)
        a2, c2, b2 = unroll(t2)
        k = len(a1)
        if k != len(a2):
            return False
        for i in range(k):
            if not eq(c1[i], c2[i]):
                return False
        blocks = []
        start = 0
        for i in range(k - 1):
            if not step_ext(c1[i], c1[i + 1]):
                blocks.append((start, i))
                start = i + 1
        blocks.append((start, k - 1))
        has_top = under_init and eq(c1[0], c0)
        num_b = len(blocks)
        for bi in range(num_b - 1):
            if bi == 0 and has_top:
                continue
            lo, hi = blocks[bi]
            if mod_int(sum_slice(a1, lo, hi) - sum_slice(a2, lo, hi), d) != 0:
                return False
        lo, hi = blocks[num_b - 1]
        last_has_top = (num_b == 1) and has_top
        delta = mod_int(sum_slice(a2, lo, hi) - sum_slice(a1, lo, hi), d)
        if b1 == ("bot",):
            return b2 == ("bot",)
        if b1[0] == "cyc" and eq(c1[k - 1], cf):
            if b2[0] != "cyc" or len(b1) != d + 1 or len(b2) != d + 1:
                return False
            args1 = b1[1:]
            args2 = b2[1:]
            if last_has_top:
                for shift in range(d):
                    ok = True
                    for idx in range(d):
                        if not eq(args1[mod_int(idx + shift, d)], args2[idx]):
                            ok = False
                            break
                    if ok:
                        return True
                return False
            for idx in range(d):
                if not eq(args1[mod_int(idx + delta, d)], args2[idx]):
                    return False
            return True
        if not eq(b1, b2):
            return False
        if last_has_top:
            return True
        return delta == 0

    def _eq(t1, t2):
        h1 = t1[0]
        h2 = t2[0]
        if h1 in sym_to_tag and h2 in sym_to_tag:
            return check_spine(t1, t2, False)
        if h1 != h2:
            return False
        if h1 == "init":
            if t1[1][0] in sym_to_tag and t2[1][0] in sym_to_tag:
                return check_spine(t1[1], t2[1], True)
            return eq(t1[1], t2[1])
        if len(t1) != len(t2):
            return False
        idx = 1
        while idx < len(t1):
            if not eq(t1[idx], t2[idx]):
                return False
            idx = idx + 1
        return True

    return eq


def permute_term(t, mapping):
    if len(t) == 1 and t[0] in mapping:
        return (mapping[t[0]],)
    out = [t[0]]
    for arg in t[1:]:
        out.append(permute_term(arg, mapping))
    return tuple(out)


def run_stages_123(v0, eq_vv, eq_vc, sigma, transitions, eq_fn):
    """Exact implementation of Stage 1 + Stage 2 + Stage 3 Class-DAG construction for d = 2."""
    c0 = ("cfg", ("q0",), ("0",), ("0",))
    cf = ("cfg", ("qf",), ("0",), ("0",))
    reps = []

    def get_cid(term):
        idx = 0
        while idx < len(reps):
            if eq_fn(reps[idx], term):
                return idx
            idx = idx + 1
        reps.append(term)
        return len(reps) - 1

    for x, y in eq_vv:
        assert eq_fn(sigma[x], sigma[y])
    for x, f, ys in eq_vc:
        rhs = (f,) + tuple([sigma[y] for y in ys])
        assert eq_fn(sigma[x], rhs)

    edges = set()
    for x in v0:
        get_cid(sigma[x])
    for x, f, ys in eq_vc:
        edges.add((get_cid(sigma[x]), f, tuple([get_cid(sigma[y]) for y in ys])))

    def is_constructed(c):
        for e in edges:
            if e[0] == c:
                return True
        return False

    def explicit_spines(w):
        out = []

        def dfs(cur, uinit, cfgs, tags):
            found = False
            for c, f, ch in list(edges):
                if c == cur and (f == "S0" or f == "S1"):
                    found = True
                    dfs(ch[1], uinit, cfgs + (ch[0],), tags + (0 if f == "S0" else 1,))
            if (not found) and (len(tags) > 0 or uinit):
                out.append((uinit, cfgs, tags, cur))

        dfs(w, False, (), ())
        for c, f, ch in list(edges):
            if c == w and f == "init":
                dfs(ch[0], True, (), ())
        return out

    # Stage 1: Rule 1 closure
    changed = True
    while changed:
        changed = False
        for w in range(len(reps)):
            sps = explicit_spines(w)
            for ui1, cf1, t1_tags, r1 in sps:
                if is_constructed(r1):
                    continue
                for ui2, cf2, t2_tags, r2 in sps:
                    if ui1 != ui2:
                        continue
                    if len(t1_tags) < len(t2_tags) or (
                        len(t1_tags) == len(t2_tags) and is_constructed(r2)
                    ):
                        rep1 = reps[r1]
                        assert rep1[0] in ("S0", "S1", "cyc")
                        edges.add((r1, rep1[0], (get_cid(rep1[1]), get_cid(rep1[2]))))
                        changed = True
                        break
                if changed:
                    break
            if changed:
                break

    c1_count = len(reps)
    v_num = len(v0)
    assert c1_count <= v_num * pow2(v_num - 1)

    # Stage 2: Rule 2 transition witness closure
    a_set = set()
    adj_pairs = set()
    for w in range(len(reps)):
        for ui, cfgs, tags, tail in explicit_spines(w):
            for c in cfgs:
                a_set.add(c)
            for idx in range(len(cfgs) - 1):
                adj_pairs.add((cfgs[idx], cfgs[idx + 1]))

    def ensure_ground(term):
        cid = get_cid(term)
        ch = tuple([ensure_ground(sub) for sub in term[1:]])
        edges.add((cid, term[0], ch))
        return cid

    for c in list(a_set):
        if eq_fn(reps[c], c0):
            ensure_ground(c0)
        if eq_fn(reps[c], cf):
            ensure_ground(cf)

    for ca, cb in adj_pairs:
        ta = reps[ca]
        tb = reps[cb]
        if ta[0] != "cfg" or tb[0] != "cfg":
            continue
        q1, u1, v1 = ta[1], ta[2], ta[3]
        q2, u2, v2 = tb[1], tb[2], tb[3]
        for q, op, qp in transitions:
            if q1 != (q,) or q2 != (qp,):
                continue
            ok = False
            if op == "inc1" and u2[0] == "s" and eq_fn(u2[1], u1) and eq_fn(v1, v2):
                ok = True
                edges.add((get_cid(u2), "s", (get_cid(u1),)))
            elif op == "dec1" and u1[0] == "s" and eq_fn(u1[1], u2) and eq_fn(v1, v2):
                ok = True
                edges.add((get_cid(u1), "s", (get_cid(u2),)))
            elif op == "jz1" and eq_fn(u1, ("0",)) and eq_fn(u2, ("0",)) and eq_fn(v1, v2):
                ok = True
                ensure_ground(("0",))
            elif op == "inc2" and v2[0] == "s" and eq_fn(v2[1], v1) and eq_fn(u1, u2):
                ok = True
                edges.add((get_cid(v2), "s", (get_cid(v1),)))
            elif op == "dec2" and v1[0] == "s" and eq_fn(v1[1], v2) and eq_fn(u1, u2):
                ok = True
                edges.add((get_cid(v1), "s", (get_cid(v2),)))
            elif op == "jz2" and eq_fn(v1, ("0",)) and eq_fn(v2, ("0",)) and eq_fn(u1, u2):
                ok = True
                ensure_ground(("0",))
            if ok:
                edges.add((ca, "cfg", (ensure_ground(q1), get_cid(u1), get_cid(v1))))
                edges.add((cb, "cfg", (ensure_ground(q2), get_cid(u2), get_cid(v2))))
                break

    c2_count = len(reps)
    bound_c2 = v_num * pow2(v_num - 1) + 6 * v_num * v_num * pow2(2 * v_num - 2) + 3
    assert c2_count <= bound_c2

    # Stage 3: bottom-up evaluation with free classes mapped to bot
    order = sorted(range(c2_count), key=lambda c: term_size(reps[c]))
    tau = {}
    for c in order:
        out_e = [e for e in edges if e[0] == c]
        if not out_e:
            tau[c] = ("bot",)
        else:
            out_e.sort()
            _, f, ch = out_e[0]
            tau[c] = (f,) + tuple([tau[k] for k in ch])

    for c, f, ch in edges:
        rhs = (f,) + tuple([tau[k] for k in ch])
        assert eq_fn(tau[c], rhs)

    sigma_star = {}
    for x in v0:
        sigma_star[x] = tau[get_cid(sigma[x])]
    for x, y in eq_vv:
        assert eq_fn(sigma_star[x], sigma_star[y])
    for x, f, ys in eq_vc:
        rhs = (f,) + tuple([sigma_star[y] for y in ys])
        assert eq_fn(sigma_star[x], rhs)
    return sigma_star, c1_count, c2_count


def main():
    nodes = ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))

    m_halt = [("q0", "inc1", "q1"), ("q1", "dec1", "q2"), ("q2", "jz1", "qf")]
    m_loop = [("q0", "inc1", "q1"), ("q1", "dec1", "q0"), ("qd", "jz1", "qf")]
    c0 = ("cfg", ("q0",), ("0",), ("0",))
    c1 = ("cfg", ("q1",), ("s", ("0",)), ("0",))
    c2 = ("cfg", ("q2",), ("0",), ("0",))
    cd = ("cfg", ("qd",), ("0",), ("0",))
    cf = ("cfg", ("qf",), ("0",), ("0",))
    vx = ("x",)
    vy = ("y",)
    vz = ("z",)
    pxy = ("cyc", vx, vy)
    pyx = ("cyc", vy, vx)
    pxx = ("cyc", vx, vx)
    bot = ("bot",)

    # 1. Check d = 2 (swap (x y)) on M_halt and M_loop: raw BFS vs analytic + 1-Lambda syntacticness
    for name, mach in (("M_halt", m_halt), ("M_loop", m_loop)):
        axioms, sym_ax = build_axioms_d(mach, 2)
        eq_an = make_analytic_eq_d(mach, 2)
        samples = [
            ("init", ("S0", c0, ("S0", c1, ("S0", c2, ("S0", cf, pxy))))),
            ("init", ("S0", c0, ("S0", c1, ("S0", cd, ("S0", cf, pxy))))),
            ("S0", c0, ("S0", c1, ("S0", c2, ("S0", cf, pxy)))),
            ("S0", c0, ("S1", c1, ("S0", c2, ("S1", cf, pxx)))),
            ("S0", c0, ("S0", c1, ("S0", c2, bot))),
            ("init", ("S0", c0, ("S0", c1, ("S0", c0, ("S0", c1, vx))))),
            ("init", ("S1", c0, ("S0", cd, ("S0", cf, pxy)))),
            (
                "S0",
                ("cfg", ("q0",), ("S0", cf, pxy), ("0",)),
                ("S1", ("cfg", ("q1",), ("s", ("S1", cf, pyx)), ("0",)), bot),
            ),
            ("init", ("S0", c0, ("S0", c1, ("S1", c0, ("f", ("S0", cf, pxy)))))),
        ]
        pairs_checked = 0
        max_lam = 0
        for t in samples:
            dist = bfs_min_root_steps(t, sym_ax, 5000)
            for u, d_root in dist.items():
                pairs_checked = pairs_checked + 1
                if d_root > max_lam:
                    max_lam = d_root
                assert d_root <= 1
                assert eq_an(t, u)
            st = permute_term(t, {"x": "y", "y": "x"})
            assert eq_an(t, st) == (st in dist)
        witness = ("init", ("S0", c0, ("S0", c1, ("S0", c2, ("S0", cf, pxy)))))
        sw_witness = permute_term(witness, {"x": "y", "y": "x"})
        assert witness != sw_witness
        w_dist = bfs_min_root_steps(witness, sym_ax, 5000)
        found = sw_witness in w_dist
        assert found == (name == "M_halt")
        print(
            "D2_CHECK_OK machine="
            + name
            + " axioms="
            + str(len(axioms))
            + " bfs_pairs="
            + str(pairs_checked)
            + " max_lambda="
            + str(max_lam)
            + " witness_invariant="
            + str(found)
        )

    # 2. Check d = 3 (3-cycle (x y z)) on M_halt and M_loop
    for name, mach in (("M_halt", m_halt), ("M_loop", m_loop)):
        axioms3, sym_ax3 = build_axioms_d(mach, 3)
        eq_an3 = make_analytic_eq_d(mach, 3)
        t3 = ("init", ("S0", c0, ("S0", c1, ("S0", c2, ("S0", cf, ("cyc", vx, vy, vz))))))
        t3_p = permute_term(t3, {"x": "y", "y": "z", "z": "x"})
        assert t3 != t3_p
        dist3 = bfs_min_root_steps(t3, sym_ax3, 5000)
        max_lam3 = 0
        for u, d_root in dist3.items():
            if d_root > max_lam3:
                max_lam3 = d_root
            assert d_root <= 1
            assert eq_an3(t3, u)
        found3 = t3_p in dist3
        assert found3 == (name == "M_halt")
        assert eq_an3(t3, t3_p) == found3
        print(
            "D3_CHECK_OK machine="
            + name
            + " axioms="
            + str(len(axioms3))
            + " class_size="
            + str(len(dist3))
            + " max_lambda="
            + str(max_lam3)
            + " witness_invariant="
            + str(found3)
        )

    # 3. Exhaustive small-term soundness check on M_loop (with unreachable qd -> qf):
    # Enumerate all candidate spine/init/free terms up to depth 3 over {C0, C1, Cd, Cf, x, y, bot, cyc(x,y), cyc(y,x), f(x)}
    _, sym_ax_loop = build_axioms_d(m_loop, 2)
    eq_loop = make_analytic_eq_d(m_loop, 2)
    cfg_pool = [c0, c1, cd, cf]
    bottom_pool = [vx, vy, bot, pxy, pyx, ("f", vx)]
    layer = list(bottom_pool)
    all_small = set(layer)
    for _depth in range(3):
        nxt_layer = []
        for c in cfg_pool:
            for b in layer:
                for tag in ("S0", "S1"):
                    tm = (tag, c, b)
                    nxt_layer.append(tm)
                    all_small.add(tm)
                    all_small.add(("init", tm))
        layer = nxt_layer
    nontriv_hits = 0
    for tm in all_small:
        st = permute_term(tm, {"x": "y", "y": "x"})
        if tm != st and eq_loop(tm, st):
            nontriv_hits = nontriv_hits + 1
    assert nontriv_hits == 0
    print("MLOOP_SMALL_SOUNDNESS_OK terms_checked=" + str(len(all_small)) + " nontriv_hits=0")

    # 4. Stage 1 + Stage 2 + Stage 3 bounded-height unifier construction on 4 adversarial problems
    _, sym_ax_h = build_axioms_d(m_halt, 2)
    eq_h = make_analytic_eq_d(m_halt, 2)

    # Problem A: deep halting tail in free variable Z -> collapses to bot
    deep_tail = ("S0", c1, ("S0", c2, ("S0", cf, pxx)))
    v_a = ["W1", "W2", "C", "Z"]
    sig_a = {"W1": ("S0", c0, deep_tail), "W2": ("S1", c0, deep_tail), "C": c0, "Z": deep_tail}
    ss_a, c1_a, c2_a = run_stages_123(
        v_a,
        [("W1", "W2")],
        [("W1", "S0", ("C", "Z")), ("W2", "S1", ("C", "Z"))],
        sig_a,
        m_halt,
        eq_h,
    )
    assert ss_a["Z"] == bot
    assert ss_a["W2"] in bfs_min_root_steps(ss_a["W1"], sym_ax_h, 5000)

    # Problem B: uneven init spines with pair swap at depth 4
    z1_b = ("S0", c2, ("S0", cf, pxy))
    z2_b = ("S0", c2, ("S0", cf, pyx))
    y1_b = ("S0", c1, z1_b)
    y2_b = ("S1", c1, z2_b)
    v_b = ["W1", "W2", "I1", "I2", "A0", "A1", "Y1", "Y2", "Z1"]
    sig_b = {
        "W1": ("init", ("S0", c0, y1_b)),
        "W2": ("init", ("S1", c0, y2_b)),
        "I1": ("S0", c0, y1_b),
        "I2": ("S1", c0, y2_b),
        "A0": c0,
        "A1": c1,
        "Y1": y1_b,
        "Y2": y2_b,
        "Z1": z1_b,
    }
    ss_b, c1_b, c2_b = run_stages_123(
        v_b,
        [("W1", "W2")],
        [
            ("W1", "init", ("I1",)),
            ("W2", "init", ("I2",)),
            ("I1", "S0", ("A0", "Y1")),
            ("I2", "S1", ("A0", "Y2")),
            ("Y1", "S0", ("A1", "Z1")),
        ],
        sig_b,
        m_halt,
        eq_h,
    )
    assert ss_b["Z1"] == bot
    assert ss_b["W2"] in bfs_min_root_steps(ss_b["W1"], sym_ax_h, 5000)

    # Problem C: deep Peano s^5(0) inside free config variables -> shrinks to bot / s(bot)
    s5 = ("s", ("s", ("s", ("s", ("s", ("0",))))))
    s6 = ("s", s5)
    a_hi = ("cfg", ("q0",), s5, s5)
    b_hi = ("cfg", ("q1",), s6, s5)
    c_hi = ("cfg", ("q2",), s5, s5)
    v_c = ["W1", "W2", "T1", "T2", "U1", "U2", "A", "B", "C", "L"]
    sig_c = {
        "A": a_hi,
        "B": b_hi,
        "C": c_hi,
        "L": vx,
        "U1": ("S0", c_hi, vx),
        "U2": ("S1", c_hi, vx),
        "T1": ("S0", b_hi, ("S0", c_hi, vx)),
        "T2": ("S0", b_hi, ("S1", c_hi, vx)),
        "W1": ("S0", a_hi, ("S0", b_hi, ("S0", c_hi, vx))),
        "W2": ("S1", a_hi, ("S0", b_hi, ("S1", c_hi, vx))),
    }
    ss_c, c1_c, c2_c = run_stages_123(
        v_c,
        [("W1", "W2")],
        [
            ("W1", "S0", ("A", "T1")),
            ("W2", "S1", ("A", "T2")),
            ("T1", "S0", ("B", "U1")),
            ("T2", "S0", ("B", "U2")),
            ("U1", "S0", ("C", "L")),
            ("U2", "S1", ("C", "L")),
        ],
        sig_c,
        m_halt,
        eq_h,
    )
    assert term_height(ss_c["A"]) < term_height(a_hi)
    assert ss_c["W2"] in bfs_min_root_steps(ss_c["W1"], sym_ax_h, 5000)

    # Problem D: nested spine inside cfg argument + shared free variable
    inner1 = ("S0", c0, ("S0", c1, bot))
    inner2 = ("S1", c0, ("S1", c1, bot))
    ca_d = ("cfg", ("q0",), inner1, ("0",))
    cb_d = ("cfg", ("q1",), ("s", inner2), ("0",))
    v_d = ["W1", "W2", "T1", "T2", "A", "B", "L"]
    sig_d = {
        "A": ca_d,
        "B": cb_d,
        "L": vx,
        "T1": ("S0", cb_d, vx),
        "T2": ("S1", cb_d, vx),
        "W1": ("S0", ca_d, ("S0", cb_d, vx)),
        "W2": ("S1", ca_d, ("S1", cb_d, vx)),
    }
    ss_d, c1_d, c2_d = run_stages_123(
        v_d,
        [("W1", "W2")],
        [
            ("W1", "S0", ("A", "T1")),
            ("W2", "S1", ("A", "T2")),
            ("T1", "S0", ("B", "L")),
            ("T2", "S1", ("B", "L")),
        ],
        sig_d,
        m_halt,
        eq_h,
    )
    assert ss_d["W2"] in bfs_min_root_steps(ss_d["W1"], sym_ax_h, 5000)

    print(
        "STAGES_123_OK "
        + "A(c1="
        + str(c1_a)
        + ",c2="
        + str(c2_a)
        + ",h="
        + str(term_height(ss_a["W1"]))
        + ") "
        + "B(c1="
        + str(c1_b)
        + ",c2="
        + str(c2_b)
        + ",h="
        + str(term_height(ss_b["W1"]))
        + ") "
        + "C(c1="
        + str(c1_c)
        + ",c2="
        + str(c2_c)
        + ",h="
        + str(term_height(ss_c["W1"]))
        + ") "
        + "D(c1="
        + str(c1_d)
        + ",c2="
        + str(c2_d)
        + ",h="
        + str(term_height(ss_d["W1"]))
        + ")"
    )

    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
