"""Independent standalone pure-integer verifier for:
targets/feng-lmcs2017-docm-mtl-tptl1-mc/PROOF.md

Verifies all finite combinatorial and semantic claims in PROOF.md:
  1. Binary DOCM determinism, non-negativity, state/edge counts, and exact
     position indices (pi_t, q_j, p_j, end) on finite and infinite traces.
  2. Exact QSS brute-force equivalence against X-free MTL_{=0} and TPTL^1_{=0}
     model checking (strict j > i semantics) over exhaustive n=1 instances,
     curated edge cases (a_j=0, b=0, b=sum, b>sum, duplicates, 2n=2..8), and
     a balanced deterministic LCG suite (n=1..4).
  3. d_0 overwrite / closedness of tilde_psi_j and invariance under arbitrary
     initial register valuations.
  4. Section 5 strictly positive [1, 1] / end_1 construction (finite & infinite).
  5. Exact MTL_b -> TPTL_b translation equivalence across all interval forms
     (closed, singleton, open, half-open, unbounded, empty/degenerate).
  6. Exact X-free primitive AST sizes, linear growth, single occurrence of
     psi_{j+1} in psi_j, and exact cross-check of evaluator implementations.
"""

import ast
import signal
import sys

signal.alarm(30)


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    forbidden_names = {
        "float",
        "complex",
        "round",
        "eval",
        "exec",
        "compile",
        "__import__",
    }
    found_imports = set()
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                found_imports.add(alias.name.split(".")[0])
                assert alias.name in allowed_imports, alias.name
        elif isinstance(node, ast.ImportFrom):
            mod = node.module.split(".")[0] if node.module else ""
            assert mod in allowed_imports, node.module
            found_imports.add(mod)
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in ("float", "complex"), node.value
        elif isinstance(node, ast.Div):
            raise AssertionError("forbidden floating-point division '/'")
        elif isinstance(node, ast.Name):
            assert node.id not in forbidden_names, node.id
    assert found_imports == allowed_imports, sorted(found_imports)
    print(
        "AST_SELF_AUDIT=PASS imports="
        + str(sorted(found_imports))
        + " nodes="
        + str(node_count)
    )


class LCG:
    def __init__(self, seed):
        self.state = seed & ((1 << 63) - 1)

    def next_int(self):
        self.state = (
            self.state * 6364136223846793005 + 1442695040888963407
        ) & ((1 << 63) - 1)
        return self.state >> 16

    def randrange(self, lo, hi):
        assert lo <= hi
        return lo + (self.next_int() % (hi - lo + 1))


# Interval representation over Z: (lo, lo_inc, hi, hi_inc)
# lo is None means -inf (lo_inc=False); hi is None means +inf (hi_inc=False).
INT_Z = (None, False, None, False)
INT_EQ0 = (0, True, 0, True)
INT_EQ1 = (1, True, 1, True)


def in_interval(val, interval):
    lo, lo_inc, hi, hi_inc = interval
    if lo is not None:
        if lo_inc:
            if val < lo:
                return False
        elif val <= lo:
            return False
    if hi is not None:
        if hi_inc:
            if val > hi:
                return False
        elif val >= hi:
            return False
    return True


def is_empty_interval(interval):
    lo, lo_inc, hi, hi_inc = interval
    if lo is None or hi is None:
        return False
    min_ok = lo if lo_inc else lo + 1
    max_ok = hi if hi_inc else hi - 1
    return min_ok > max_ok


# Primitive MTL AST:
#   ("TOP",)
#   ("PROP", prop)
#   ("NOT", sub)
#   ("AND", left, right)
#   ("U", interval, left, right)
def m_top():
    return ("TOP",)


def m_bot():
    return ("NOT", m_top())


def m_prop(p):
    return ("PROP", p)


def m_not(a):
    return ("NOT", a)


def m_and(a, b):
    return ("AND", a, b)


def m_or(a, b):
    return m_not(m_and(m_not(a), m_not(b)))


def m_imp(a, b):
    return m_not(m_and(a, m_not(b)))


def m_F(interval, a):
    return ("U", interval, m_top(), a)


def m_G(interval, a):
    return m_not(m_F(interval, m_not(a)))


# Primitive TPTL AST:
#   ("TOP",)
#   ("PROP", prop)
#   ("CMP", reg, op, c)   where op in ("<", "<=", "=", ">=", ">")
#   ("NOT", sub)
#   ("AND", left, right)
#   ("U", left, right)
#   ("FREEZE", reg, sub)
def t_top():
    return ("TOP",)


def t_bot():
    return ("NOT", t_top())


def t_prop(p):
    return ("PROP", p)


def t_cmp(reg, op, c):
    return ("CMP", reg, op, c)


def t_not(a):
    return ("NOT", a)


def t_and(a, b):
    return ("AND", a, b)


def t_or(a, b):
    return t_not(t_and(t_not(a), t_not(b)))


def t_imp(a, b):
    return t_not(t_and(a, t_not(b)))


def t_F(a):
    return ("U", t_top(), a)


def t_G(a):
    return t_not(t_F(t_not(a)))


def t_freeze(reg, a):
    return ("FREEZE", reg, a)


def ast_size(node):
    tag = node[0]
    if tag in ("TOP", "PROP", "CMP"):
        return 1
    if tag == "NOT":
        return 1 + ast_size(node[1])
    if tag == "FREEZE":
        return 1 + ast_size(node[2])
    if tag == "AND":
        return 1 + ast_size(node[1]) + ast_size(node[2])
    if tag == "U":
        if len(node) == 4:
            return 1 + ast_size(node[2]) + ast_size(node[3])
        return 1 + ast_size(node[1]) + ast_size(node[2])
    raise AssertionError("unknown tag: " + str(tag))


def mtl_intervals(node, out):
    tag = node[0]
    if tag in ("TOP", "PROP"):
        return
    if tag == "NOT":
        mtl_intervals(node[1], out)
    elif tag == "AND":
        mtl_intervals(node[1], out)
        mtl_intervals(node[2], out)
    elif tag == "U":
        out.add(node[1])
        mtl_intervals(node[2], out)
        mtl_intervals(node[3], out)
    else:
        raise AssertionError(tag)


def tptl_collect(node, regs, constraints):
    tag = node[0]
    if tag in ("TOP", "PROP"):
        return
    if tag == "CMP":
        regs.add(node[1])
        constraints.add((node[2], node[3]))
    elif tag == "NOT":
        tptl_collect(node[1], regs, constraints)
    elif tag in ("AND", "U"):
        tptl_collect(node[1], regs, constraints)
        tptl_collect(node[2], regs, constraints)
    elif tag == "FREEZE":
        regs.add(node[1])
        tptl_collect(node[2], regs, constraints)
    else:
        raise AssertionError(tag)


def tptl_free_vars(node):
    tag = node[0]
    if tag in ("TOP", "PROP"):
        return frozenset()
    if tag == "CMP":
        return frozenset((node[1],))
    if tag == "NOT":
        return tptl_free_vars(node[1])
    if tag in ("AND", "U"):
        return tptl_free_vars(node[1]) | tptl_free_vars(node[2])
    if tag == "FREEZE":
        return tptl_free_vars(node[2]) - frozenset((node[1],))
    raise AssertionError(tag)


def build_mtl_formula(n, c_val=0, end_state="end"):
    interval_c = (c_val, True, c_val, True)
    psi = m_and(m_prop("h_0"), m_F(interval_c, m_prop(end_state)))
    psis = {2 * n + 1: psi}
    for j in range(2 * n, 0, -1):
        qj = m_prop("q_" + str(j))
        pj = m_prop("p_" + str(j))
        reach = ("U", INT_Z, m_not(m_prop("h_0")), m_and(m_prop("h_0"), psi))
        if j % 2 == 1:
            g_part = m_G(interval_c, m_imp(m_or(qj, pj), reach))
            psi = m_and(
                m_and(g_part, m_F(interval_c, qj)),
                m_F(interval_c, pj),
            )
        else:
            psi = m_F(interval_c, m_and(m_or(qj, pj), reach))
        psis[j] = psi
    top = ("U", INT_Z, m_not(m_prop("h_0")), m_and(m_prop("h_0"), psis[1]))
    return top, psis


def build_tptl1_formula(n, c_val=0, end_state="end"):
    def f_eq(alpha):
        return t_freeze("x", t_F(t_and(t_cmp("x", "=", c_val), alpha)))

    def g_eq(alpha):
        return t_freeze("x", t_G(t_imp(t_cmp("x", "=", c_val), alpha)))

    psi = t_and(t_prop("h_0"), f_eq(t_prop(end_state)))
    psis = {2 * n + 1: psi}
    for j in range(2 * n, 0, -1):
        qj = t_prop("q_" + str(j))
        pj = t_prop("p_" + str(j))
        reach = ("U", t_not(t_prop("h_0")), t_and(t_prop("h_0"), psi))
        if j % 2 == 1:
            g_part = g_eq(t_imp(t_or(qj, pj), reach))
            psi = t_and(t_and(g_part, f_eq(qj)), f_eq(pj))
        else:
            psi = f_eq(t_and(t_or(qj, pj), reach))
        psis[j] = psi
    top = ("U", t_not(t_prop("h_0")), t_and(t_prop("h_0"), psis[1]))
    return top, psis


def build_docm(items, b, mode="zero", infinite=True):
    assert len(items) >= 2 and len(items) % 2 == 0
    assert b >= 0
    for a in items:
        assert a >= 0
    n = len(items) // 2
    B = b + 2 * n
    states = {"q_init", "h_0", "g_1", "end"}
    if mode == "pos1":
        states.add("end_1")
    for j in range(1, 2 * n + 1):
        states.add("q_" + str(j))
        states.add("p_" + str(j))
    edges = []
    edges.append(("q_init", ("ADD", B), "h_0"))
    edges.append(("h_0", ("ZERO",), "end"))
    edges.append(("h_0", ("ADD", -1), "g_1"))
    if mode == "zero":
        edges.append(("g_1", ("ADD", 1), "q_1"))
    elif mode == "pos1":
        edges.append(("g_1", ("ADD", 2), "q_1"))
    else:
        raise AssertionError(mode)
    for j in range(1, 2 * n + 1):
        edges.append(("q_" + str(j), ("ADD", items[j - 1]), "p_" + str(j)))
    for j in range(1, 2 * n):
        edges.append(("p_" + str(j), ("ADD", -items[j - 1]), "q_" + str(j + 1)))
    if mode == "zero":
        edges.append(
            ("p_" + str(2 * n), ("ADD", -items[2 * n - 1] - 1), "h_0")
        )
        if infinite:
            edges.append(("end", ("ZERO",), "end"))
    else:
        edges.append(
            ("p_" + str(2 * n), ("ADD", -items[2 * n - 1] - 2), "h_0")
        )
        edges.append(("end", ("ADD", 1), "end_1"))
        if infinite:
            edges.append(("end_1", ("ADD", 0), "end_1"))
    expected_q = 4 * n + 4 + (1 if mode == "pos1" else 0)
    assert len(states) == expected_q
    expected_e = 4 * n + 4 + (1 if infinite else 0) + (1 if mode == "pos1" else 0)
    assert len(edges) == expected_e
    return states, "q_init", edges, n, B


def run_docm(states, q0, edges, items, b, mode="zero", infinite=True):
    adj = {s: [] for s in states}
    for src, op, dst in edges:
        adj[src].append((op, dst))
    n = len(items) // 2
    B = b + 2 * n
    trace = []
    cur = (q0, 0)
    loop_elem = None
    max_steps = 4 * n + 10 + (4 * n + 2) * (B + 2)
    for _ in range(max_steps):
        q, c = cur
        assert c >= 0, cur
        trace.append(cur)
        succs = []
        for op, dst in adj[q]:
            if op[0] == "ZERO":
                if c == 0:
                    succs.append((dst, 0))
            elif op[0] == "ADD":
                nc = c + op[1]
                if nc >= 0:
                    succs.append((dst, nc))
            else:
                raise AssertionError(op)
        assert len(succs) <= 1, (cur, succs)
        if infinite:
            assert len(succs) == 1, cur
            nxt = succs[0]
            if nxt == cur:
                loop_elem = cur
                break
            cur = nxt
        else:
            if not succs:
                break
            cur = succs[0]
    else:
        raise AssertionError("DOCM did not terminate/loop within bound")

    # Verify exact position indices against PROOF.md Section 4.B.1 / Section 5
    shift = 1 if mode == "pos1" else 0
    end_state = "end_1" if mode == "pos1" else "end"
    assert trace[0] == ("q_init", 0)
    stride = 4 * n + 2
    pi_B = 1 + B * stride
    expected_len = pi_B + 2 + shift
    assert len(trace) == expected_len, (len(trace), expected_len)
    if infinite:
        assert loop_elem == (end_state, shift)
    else:
        assert loop_elem is None

    h0_pos = set()
    q_pos = {j: set() for j in range(1, 2 * n + 1)}
    p_pos = {j: set() for j in range(1, 2 * n + 1)}
    end_pos = set()
    for idx, (q, _) in enumerate(trace):
        if q == "h_0":
            h0_pos.add(idx)
        elif q.startswith("q_") and q != "q_init":
            q_pos[int(q[2:])].add(idx)
        elif q.startswith("p_"):
            p_pos[int(q[2:])].add(idx)
        elif q == end_state:
            end_pos.add(idx)

    assert h0_pos == {1 + t * stride for t in range(B + 1)}
    for t in range(B + 1):
        assert trace[1 + t * stride] == ("h_0", B - t)
    for j in range(1, 2 * n + 1):
        assert q_pos[j] == {1 + t * stride + 2 * j for t in range(B)}
        assert p_pos[j] == {1 + t * stride + 2 * j + 1 for t in range(B)}
        for t in range(B):
            assert trace[1 + t * stride + 2 * j] == (
                "q_" + str(j),
                B - t + shift,
            )
            assert trace[1 + t * stride + 2 * j + 1] == (
                "p_" + str(j),
                B - t + shift + items[j - 1],
            )
    if mode == "pos1":
        assert trace[pi_B + 1] == ("end", 0)
    assert end_pos == {pi_B + 1 + shift}
    return trace, loop_elem


def eval_qss(items, b):
    m = len(items)

    def rec(idx, total):
        if idx == m:
            return total == b
        j = idx + 1
        a = items[idx]
        if j % 2 == 1:
            return rec(idx + 1, total) and rec(idx + 1, total + a)
        return rec(idx + 1, total) or rec(idx + 1, total + a)

    return rec(0, 0)


def eval_mtl_direct(formula, trace, loop_elem):
    # Direct textbook-semantics evaluator for arbitrary MTL formulas
    # over finite trace or trace + [loop_elem]^omega.
    words = trace + ([loop_elem] if loop_elem is not None else [])
    n_pos = len(words)
    last = n_pos - 1

    def ev(node):
        tag = node[0]
        if tag == "TOP":
            return [True] * n_pos
        if tag == "PROP":
            p = node[1]
            return [words[i][0] == p for i in range(n_pos)]
        if tag == "NOT":
            sub = ev(node[1])
            return [not v for v in sub]
        if tag == "AND":
            l_val = ev(node[1])
            r_val = ev(node[2])
            return [l_val[i] and r_val[i] for i in range(n_pos)]
        if tag == "U":
            interval, f1, f2 = node[1], node[2], node[3]
            v1 = ev(f1)
            v2 = ev(f2)
            out = [False] * n_pos
            for i in range(n_pos):
                if loop_elem is not None and i == last:
                    out[i] = in_interval(0, interval) and v2[last]
                    continue
                di = words[i][1]
                ok = False
                for j in range(i + 1, n_pos):
                    if v2[j] and in_interval(words[j][1] - di, interval):
                        ok = True
                        break
                    if not v1[j]:
                        break
                out[i] = ok
            return out
        raise AssertionError(tag)

    return ev(formula)


def eval_mtl_fast(formula, trace, loop_elem):
    # O(L) per-node evaluator for Z and [c, c] with left=TOP (exact match
    # verified against eval_mtl_direct in Suite 5).
    words = trace + ([loop_elem] if loop_elem is not None else [])
    n_pos = len(words)
    last = n_pos - 1

    def ev(node):
        tag = node[0]
        if tag == "TOP":
            return [True] * n_pos
        if tag == "PROP":
            p = node[1]
            return [words[i][0] == p for i in range(n_pos)]
        if tag == "NOT":
            sub = ev(node[1])
            return [not v for v in sub]
        if tag == "AND":
            l_val = ev(node[1])
            r_val = ev(node[2])
            return [l_val[i] and r_val[i] for i in range(n_pos)]
        if tag == "U":
            interval, f1, f2 = node[1], node[2], node[3]
            v2 = ev(f2)
            out = [False] * n_pos
            if interval == INT_Z:
                v1 = ev(f1)
                if loop_elem is not None:
                    out[last] = v2[last]
                for i in range(last - 1, -1, -1):
                    out[i] = v2[i + 1] or (v1[i + 1] and out[i + 1])
                return out
            lo, lo_inc, hi, hi_inc = interval
            if (
                f1[0] == "TOP"
                and lo is not None
                and hi == lo
                and lo_inc
                and hi_inc
            ):
                seen = set()
                if loop_elem is not None:
                    if lo == 0 and v2[last]:
                        out[last] = True
                    if v2[last]:
                        seen.add(words[last][1])
                for i in range(last - 1, -1, -1):
                    if i + 1 <= last and v2[i + 1]:
                        seen.add(words[i + 1][1])
                    if (words[i][1] + lo) in seen:
                        out[i] = True
                return out
            v1 = ev(f1)
            for i in range(n_pos):
                if loop_elem is not None and i == last:
                    out[i] = in_interval(0, interval) and v2[last]
                    continue
                di = words[i][1]
                ok = False
                for j in range(i + 1, n_pos):
                    if v2[j] and in_interval(words[j][1] - di, interval):
                        ok = True
                        break
                    if not v1[j]:
                        break
                out[i] = ok
            return out
        raise AssertionError(tag)

    return ev(formula)


def cmp_op(lhs, op, rhs):
    if op == "<":
        return lhs < rhs
    if op == "<=":
        return lhs <= rhs
    if op == "=":
        return lhs == rhs
    if op == ">=":
        return lhs >= rhs
    if op == ">":
        return lhs > rhs
    raise AssertionError(op)


def eval_tptl_at(formula, trace, loop_elem, init_env):
    # General exact TPTL evaluator with free-variable-projected memoization.
    words = trace + ([loop_elem] if loop_elem is not None else [])
    n_pos = len(words)
    last = n_pos - 1
    fv_cache = {}
    memo = {}

    def fvs(node):
        key = id(node)
        if key not in fv_cache:
            fv_cache[key] = tuple(sorted(tptl_free_vars(node)))
        return fv_cache[key]

    def project(env, vars_tup):
        return tuple((v, env[v]) for v in vars_tup)

    def ev_node(node, env):
        vt = fvs(node)
        mkey = (id(node), project(env, vt))
        if mkey in memo:
            return memo[mkey]
        tag = node[0]
        if tag == "TOP":
            res = [True] * n_pos
        elif tag == "PROP":
            p = node[1]
            res = [words[i][0] == p for i in range(n_pos)]
        elif tag == "CMP":
            reg, op, c = node[1], node[2], node[3]
            rv = env[reg]
            res = [cmp_op(words[i][1] - rv, op, c) for i in range(n_pos)]
        elif tag == "NOT":
            sub = ev_node(node[1], env)
            res = [not v for v in sub]
        elif tag == "AND":
            lv = ev_node(node[1], env)
            rv = ev_node(node[2], env)
            res = [lv[i] and rv[i] for i in range(n_pos)]
        elif tag == "U":
            lv = ev_node(node[1], env)
            rv = ev_node(node[2], env)
            res = [False] * n_pos
            if loop_elem is not None:
                res[last] = rv[last]
            for i in range(last - 1, -1, -1):
                res[i] = rv[i + 1] or (lv[i + 1] and res[i + 1])
        elif tag == "FREEZE":
            reg, sub = node[1], node[2]
            sub_vt = fvs(sub)
            res = [False] * n_pos
            if reg not in sub_vt:
                res = ev_node(sub, env)
            else:
                # Group positions by data value to avoid redundant sub-evals
                by_val = {}
                for i in range(n_pos):
                    dv = words[i][1]
                    if dv not in by_val:
                        by_val[dv] = []
                    by_val[dv].append(i)
                for dv, idxs in by_val.items():
                    nenv = dict(env)
                    nenv[reg] = dv
                    sub_res = ev_node(sub, nenv)
                    for i in idxs:
                        res[i] = sub_res[i]
        else:
            raise AssertionError(tag)
        memo[mkey] = res
        return res

    return ev_node(formula, init_env)


def translate_mtl_to_tptl(formula):
    # Exact translation from PROOF.md Section 4.A.3.
    counter = [0]

    def tr(node):
        tag = node[0]
        if tag == "TOP":
            return t_top()
        if tag == "PROP":
            return t_prop(node[1])
        if tag == "NOT":
            return t_not(tr(node[1]))
        if tag == "AND":
            return t_and(tr(node[1]), tr(node[2]))
        if tag == "U":
            interval, f1, f2 = node[1], node[2], node[3]
            if is_empty_interval(interval):
                return t_bot()
            t1 = tr(f1)
            t2 = tr(f2)
            if interval == INT_Z:
                return ("U", t1, t2)
            r = "x_" + str(counter[0])
            counter[0] += 1
            lo, lo_inc, hi, hi_inc = interval
            guards = []
            if lo is not None:
                guards.append(t_cmp(r, ">=" if lo_inc else ">", lo))
            if hi is not None:
                guards.append(t_cmp(r, "<=" if hi_inc else "<", hi))
            assert 1 <= len(guards) <= 2
            guard = guards[0] if len(guards) == 1 else t_and(guards[0], guards[1])
            return t_freeze(r, ("U", t1, t_and(t2, guard)))
        raise AssertionError(tag)

    return tr(formula)


def check_instance(items, b, mtl_cache, tptl_cache, mtl1_cache, check_d0=False):
    n = len(items) // 2
    expected = eval_qss(items, b)

    if n not in mtl_cache:
        mtl_cache[n] = build_mtl_formula(n, 0, "end")[0]
        tptl_cache[n] = build_tptl1_formula(n, 0, "end")[0]
        mtl1_cache[n] = build_mtl_formula(n, 1, "end_1")[0]

    for infinite in (True, False):
        st, q0, ed, nn, B = build_docm(items, b, "zero", infinite)
        assert nn == n
        tr, lp = run_docm(st, q0, ed, items, b, "zero", infinite)
        m_res = eval_mtl_fast(mtl_cache[n], tr, lp)[0]
        t_res = eval_tptl_at(tptl_cache[n], tr, lp, {"x": tr[0][1]})[0]
        assert m_res == expected, (items, b, infinite, "MTL", m_res, expected)
        assert t_res == expected, (items, b, infinite, "TPTL1", t_res, expected)
        if check_d0:
            for alt in (-5, 0, 1, B, B + 1, 999):
                alt_res = eval_tptl_at(tptl_cache[n], tr, lp, {"x": alt})[0]
                assert alt_res == expected, (items, b, infinite, alt, alt_res)

        st1, q01, ed1, _, _ = build_docm(items, b, "pos1", infinite)
        tr1, lp1 = run_docm(st1, q01, ed1, items, b, "pos1", infinite)
        m1_res = eval_mtl_fast(mtl1_cache[n], tr1, lp1)[0]
        assert m1_res == expected, (items, b, infinite, "MTL1", m1_res, expected)

    return expected


def suite1_exhaustive_n1(mtl_cache, tptl_cache, mtl1_cache):
    total = pos = neg = 0
    for a1 in range(4):
        for a2 in range(4):
            for b in range(7):
                res = check_instance(
                    [a1, a2], b, mtl_cache, tptl_cache, mtl1_cache, check_d0=False
                )
                total += 1
                if res:
                    pos += 1
                else:
                    neg += 1
    assert pos > 0 and neg > 0
    print(
        "SUITE1_EXHAUSTIVE_N1=PASS total="
        + str(total)
        + " pos="
        + str(pos)
        + " neg="
        + str(neg)
    )


def suite2_edge_cases(mtl_cache, tptl_cache, mtl1_cache):
    cases = [
        # n=1 (2n=2): zeros, b=0, b=sum, b>sum, duplicates
        ([0, 0], 0),
        ([0, 0], 1),
        ([0, 2], 0),
        ([0, 2], 2),
        ([0, 2], 3),
        ([2, 0], 0),
        ([2, 0], 2),
        ([2, 2], 2),
        ([2, 2], 4),
        ([7, 7], 7),
        ([7, 7], 8),
        # n=2 (2n=4)
        ([0, 0, 0, 0], 0),
        ([0, 0, 0, 0], 1),
        ([0, 0, 0, 3], 3),
        ([0, 3, 0, 3], 6),
        ([1, 0, 0, 1], 0),
        ([1, 1, 2, 2], 0),
        ([2, 2, 2, 2], 4),
        ([2, 2, 2, 2], 2),
        ([1, 2, 3, 4], 10),
        ([1, 2, 3, 4], 11),
        ([1, 1, 1, 1], 3),
        ([0, 1, 0, 2], 0),
        ([0, 1, 0, 2], 3),
        ([3, 3, 2, 2], 5),
        ([2, 3, 1, 4], 4),
        # n=3 (2n=6)
        ([0, 0, 0, 0, 0, 0], 0),
        ([0, 1, 0, 2, 0, 3], 6),
        ([1, 1, 1, 1, 1, 1], 3),
        ([1, 1, 1, 1, 1, 1], 2),
        ([1, 2, 1, 2, 1, 2], 6),
        ([2, 1, 2, 1, 2, 1], 7),
        # n=4 (2n=8)
        ([0, 0, 0, 0, 0, 0, 0, 0], 0),
        ([0, 1, 0, 1, 0, 1, 0, 1], 4),
        ([1, 1, 1, 1, 1, 1, 1, 1], 4),
        ([1, 1, 1, 1, 1, 1, 1, 1], 5),
        ([0, 2, 0, 2, 0, 2, 0, 2], 8),
        ([1, 2, 1, 2, 1, 2, 1, 2], 9),
    ]
    total = pos = neg = 0
    for items, b in cases:
        res = check_instance(
            items, b, mtl_cache, tptl_cache, mtl1_cache, check_d0=True
        )
        total += 1
        if res:
            pos += 1
        else:
            neg += 1
    assert pos > 0 and neg > 0
    print(
        "SUITE2_EDGE_CASES=PASS total="
        + str(total)
        + " pos="
        + str(pos)
        + " neg="
        + str(neg)
    )


def suite3_lcg_balanced(mtl_cache, tptl_cache, mtl1_cache):
    rng = LCG(20270101)
    total = pos = neg = 0
    for n in (1, 2, 3, 4):
        got_pos = 0
        got_neg = 0
        attempts = 0
        max_a = 4 if n <= 2 else 3
        while got_pos < 5 or got_neg < 5:
            attempts += 1
            assert attempts < 20000, (n, got_pos, got_neg)
            items = [rng.randrange(0, max_a) for _ in range(2 * n)]
            s = sum(items)
            b = rng.randrange(0, s + 2)
            ans = eval_qss(items, b)
            if ans and got_pos >= 5:
                continue
            if (not ans) and got_neg >= 5:
                continue
            res = check_instance(
                items, b, mtl_cache, tptl_cache, mtl1_cache, check_d0=False
            )
            assert res == ans
            if res:
                got_pos += 1
                pos += 1
            else:
                got_neg += 1
                neg += 1
            total += 1
    assert total == 40 and pos == 20 and neg == 20
    print(
        "SUITE3_LCG_BALANCED=PASS total="
        + str(total)
        + " pos="
        + str(pos)
        + " neg="
        + str(neg)
    )


def suite4_mtl_to_tptl_translation():
    rng = LCG(14123644)
    intervals = [
        (None, False, None, False),  # Z
        (0, True, 0, True),  # [0, 0]
        (1, True, 1, True),  # [1, 1]
        (-2, True, 2, True),  # [-2, 2]
        (-2, False, 2, False),  # (-2, 2)
        (-2, True, 2, False),  # [-2, 2)
        (-2, False, 2, True),  # (-2, 2]
        (0, False, 2, False),  # (0, 2) = {1}
        (0, True, 1, False),  # [0, 1) = {0}
        (0, False, 1, True),  # (0, 1] = {1}
        (1, True, None, False),  # [1, +inf)
        (1, False, None, False),  # (1, +inf)
        (None, False, 0, True),  # (-inf, 0]
        (None, False, 0, False),  # (-inf, 0)
        (None, False, -2, False),  # (-inf, -2)
        (-3, True, None, False),  # [-3, +inf)
        # Empty / degenerate intervals
        (2, True, 1, True),  # [2, 1]
        (1, False, 1, True),  # (1, 1]
        (1, True, 1, False),  # [1, 1)
        (1, False, 1, False),  # (1, 1)
        (1, False, 2, False),  # (1, 2)
        (-2, False, -1, False),  # (-2, -1)
    ]
    formulas = []
    pa = m_prop("a")
    pb = m_prop("b")
    for iv in intervals:
        formulas.append(("U", iv, pa, pb))
        formulas.append(m_F(iv, pb))
        formulas.append(m_G(iv, m_or(pa, pb)))
    # Nested U_I formulas testing fresh register scoping
    formulas.append(
        ("U", (-1, True, 2, False), m_F((0, False, 3, True), pa), pb)
    )
    formulas.append(
        ("U", (None, False, 1, True), pa, ("U", (-2, False, None, False), m_not(pa), pb))
    )
    formulas.append(
        m_and(
            m_F((2, True, 2, True), pb),
            ("U", (1, False, 2, False), pa, pb),
        )
    )
    formulas.append(
        m_F((-3, True, -3, True), ("U", (None, False, None, False), pa, m_F((0, True, 0, True), pb)))
    )

    # Check singleton [a, a] guard equivalence with x_r = a explicitly
    for a in (-3, 0, 1, 5):
        f_sing = ("U", (a, True, a, True), pa, pb)
        t_sing = translate_mtl_to_tptl(f_sing)
        t_eq = t_freeze("x_0", ("U", t_prop("a"), t_and(t_prop("b"), t_cmp("x_0", "=", a))))
        words_chk = [("a", 0), ("a", a), ("b", a), ("b", a + 1), ("a", 2 * a)]
        assert eval_tptl_at(t_sing, words_chk, None, {}) == eval_tptl_at(t_eq, words_chk, None, {})

    checked = 0
    pos_hits = 0
    neg_hits = 0
    alphabet = ("a", "b", "c")
    words_list = []
    # Fixed edge words: length 1, constant, oscillating, large jumps
    words_list.append(([("a", 0)], None))
    words_list.append(([("b", 5)], ("b", 5)))
    words_list.append(([("a", 0), ("b", 0), ("a", 0), ("b", 0)], None))
    words_list.append(([("a", 0), ("b", 2), ("a", -1), ("b", 1), ("a", 3)], ("b", 0)))
    for _ in range(8):
        ln = rng.randrange(2, 10)
        w = [(alphabet[rng.randrange(0, 2)], rng.randrange(-4, 5)) for _ in range(ln)]
        words_list.append((w, None))
        words_list.append((w, (alphabet[rng.randrange(0, 2)], rng.randrange(-4, 5))))

    for f in formulas:
        tf = translate_mtl_to_tptl(f)
        assert tptl_free_vars(tf) == frozenset()
        assert ast_size(tf) <= 5 * ast_size(f), (ast_size(f), ast_size(tf))
        for w, lp in words_list:
            mr = eval_mtl_direct(f, w, lp)
            tr = eval_tptl_at(tf, w, lp, {})
            assert mr == tr, (f, tf, w, lp, mr, tr)
            for v in mr:
                checked += 1
                if v:
                    pos_hits += 1
                else:
                    neg_hits += 1
    assert pos_hits > 0 and neg_hits > 0
    print(
        "SUITE4_MTL_TO_TPTL=PASS formulas="
        + str(len(formulas))
        + " intervals="
        + str(len(intervals))
        + " checks="
        + str(checked)
        + " pos="
        + str(pos_hits)
        + " neg="
        + str(neg_hits)
    )


def count_subtree_occurrences(root, target):
    cnt = 0
    if root is target:
        cnt += 1
    tag = root[0]
    if tag == "NOT":
        cnt += count_subtree_occurrences(root[1], target)
    elif tag == "FREEZE":
        cnt += count_subtree_occurrences(root[2], target)
    elif tag == "AND":
        cnt += count_subtree_occurrences(root[1], target)
        cnt += count_subtree_occurrences(root[2], target)
    elif tag == "U":
        if len(root) == 4:
            cnt += count_subtree_occurrences(root[2], target)
            cnt += count_subtree_occurrences(root[3], target)
        else:
            cnt += count_subtree_occurrences(root[1], target)
            cnt += count_subtree_occurrences(root[2], target)
    return cnt


def suite5_ast_sizes_and_crosscheck():
    mtl_sizes = []
    tptl_sizes = []
    for n in range(1, 9):
        mf, mpsis = build_mtl_formula(n, 0, "end")
        tf, tpsis = build_tptl1_formula(n, 0, "end")
        ivs = set()
        mtl_intervals(mf, ivs)
        assert ivs == {INT_Z, INT_EQ0}, ivs
        regs = set()
        cons = set()
        tptl_collect(tf, regs, cons)
        assert regs == {"x"}, regs
        assert cons == {("=", 0)}, cons
        assert tptl_free_vars(tf) == frozenset()
        for j in range(1, 2 * n + 1):
            assert tptl_free_vars(tpsis[j]) == frozenset()
            assert count_subtree_occurrences(mpsis[j], mpsis[j + 1]) == 1
            assert count_subtree_occurrences(tpsis[j], tpsis[j + 1]) == 1
        assert tptl_free_vars(tpsis[2 * n + 1]) == frozenset()
        # Every top-level conjunct of tilde_psi_1 is FREEZE("x", ...)
        p1 = tpsis[1]
        assert p1[0] == "AND" and p1[1][0] == "AND"
        assert p1[1][1][0] == "FREEZE" and p1[1][1][1] == "x"
        assert p1[1][2][0] == "FREEZE" and p1[1][2][1] == "x"
        assert p1[2][0] == "FREEZE" and p1[2][1] == "x"
        mtl_sizes.append(ast_size(mf))
        tptl_sizes.append(ast_size(tf))

    # Verify exact linearity across n=1..8
    m_step = mtl_sizes[1] - mtl_sizes[0]
    t_step = tptl_sizes[1] - tptl_sizes[0]
    m_base = mtl_sizes[0] - m_step
    t_base = tptl_sizes[0] - t_step
    for idx, n in enumerate(range(1, 9)):
        assert mtl_sizes[idx] == m_step * n + m_base
        assert tptl_sizes[idx] == t_step * n + t_base

    # Cross-check eval_mtl_fast vs eval_mtl_direct on sample YES/NO traces
    samples = [([0, 2], 2), ([2, 0], 2), ([1, 2, 1, 2], 3), ([1, 2, 1, 2], 5)]
    for items, b in samples:
        n = len(items) // 2
        mf = build_mtl_formula(n, 0, "end")[0]
        mf1 = build_mtl_formula(n, 1, "end_1")[0]
        for infinite in (True, False):
            st, q0, ed, _, _ = build_docm(items, b, "zero", infinite)
            tr, lp = run_docm(st, q0, ed, items, b, "zero", infinite)
            assert eval_mtl_fast(mf, tr, lp) == eval_mtl_direct(mf, tr, lp)
            st1, q01, ed1, _, _ = build_docm(items, b, "pos1", infinite)
            tr1, lp1 = run_docm(st1, q01, ed1, items, b, "pos1", infinite)
            assert eval_mtl_fast(mf1, tr1, lp1) == eval_mtl_direct(mf1, tr1, lp1)

    print(
        "SUITE5_AST_AND_CROSSCHECK=PASS"
        + " mtl_formula="
        + str(m_step)
        + "*n+"
        + str(m_base)
        + " tptl1_formula="
        + str(t_step)
        + "*n+"
        + str(t_base)
        + " mtl_n1_4="
        + str(mtl_sizes[:4])
        + " tptl1_n1_4="
        + str(tptl_sizes[:4])
    )


def main():
    ast_self_audit()
    mtl_cache = {}
    tptl_cache = {}
    mtl1_cache = {}
    suite1_exhaustive_n1(mtl_cache, tptl_cache, mtl1_cache)
    suite2_edge_cases(mtl_cache, tptl_cache, mtl1_cache)
    suite3_lcg_balanced(mtl_cache, tptl_cache, mtl1_cache)
    suite4_mtl_to_tptl_translation()
    suite5_ast_sizes_and_crosscheck()
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
