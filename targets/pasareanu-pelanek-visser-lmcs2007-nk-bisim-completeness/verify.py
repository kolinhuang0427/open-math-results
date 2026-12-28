"""Pure-integer self-check for pasareanu-pelanek-visser-lmcs2007-nk-bisim-completeness.

Verifies:
1. PPV07 Figure 4 (left-totalized): singleton reachable state {(0,0,0)},
   WP chain y + k*x >= 0, distinct unreachable distances k+2,
   NK00 K=1 success under intended Phi(b,c) (on witness box [-6..6]^2),
   and failure under literal Fig. 3 Phi(c) typo (witnesses for K=1..10).
2. M_3 3-var LIA counterexample to NK00 Theorem 3 for K=1..20:
   left-totality & determinism, simultaneous == sequential update,
   invariance of delta = 2x - y + 1, symbolic BFS closure into F_K / F_{K+1}
   (incl. negation, =/!= splitting, sign flip, +/-1 integer rewriting),
   total agreement of s_good and s_bad on all of F_{K+1}, reachability of
   s_good in K+2 steps, and reachability of pc=1 from s_bad in K+5 steps.
3. Natural-number variant of M_3 (staying strictly in N^3) for K=1..10.
4. Q2 unbounded-termination witness with |Pi_tot| = 2 and x - k >= 0 (k=0..19).
"""
import ast
import sys


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    imports = []
    open_calls = 0
    nodes = 0
    allowed_bin = (ast.Add, ast.Sub, ast.Mult)
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom disallowed")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                open_calls = open_calls + 1
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_bin):
                raise AssertionError("Disallowed BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if isinstance(node.op, (ast.UAdd, ast.USub, ast.Invert)):
                raise AssertionError("Disallowed UnaryOp: " + type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, float) or isinstance(node.value, complex):
                raise AssertionError("Non-integer numeric constant")
    assert sorted(imports) == ["ast", "sys"], imports
    assert open_calls == 1, open_calls
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))


def neg_op(op):
    if op == "<":
        return ">="
    if op == "<=":
        return ">"
    if op == "=":
        return "!="
    if op == ">=":
        return "<"
    if op == ">":
        return "<="
    if op == "!=":
        return "="
    raise AssertionError("Unknown op: " + op)


def flip_op(op):
    if op == "<":
        return ">"
    if op == "<=":
        return ">="
    if op == "=":
        return "="
    if op == ">=":
        return "<="
    if op == ">":
        return "<"
    if op == "!=":
        return "!="
    raise AssertionError("Unknown op: " + op)


def eval_op(lhs, op, rhs):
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
    if op == "!=":
        return lhs != rhs
    raise AssertionError("Unknown op: " + op)


def eval_lin(atom, state):
    """Evaluate linear atom (cx, cy, cz, rhs, op) on (pc, x, y, z)."""
    cx, cy, cz, rhs, op = atom
    _, x, y, z = state
    return eval_op(cx * x + cy * y + cz * z, op, rhs)


def eval_atom(atom, state):
    """Atom is ('pc', val, op) or ('lin', cx, cy, cz, rhs, op)."""
    if atom[0] == "pc":
        return eval_op(state[0], atom[2], atom[1])
    return eval_lin((atom[1], atom[2], atom[3], atom[4], atom[5]), state)


# --- Part 1: PPV07 Figure 4 ---


def fig4_step(state):
    """Exact left-totalized Figure 4 (p. 11) transition relation."""
    pc, x, y = state
    if pc == 0 and y >= 0:
        return (0, x, y + x)
    if pc == 0 and y < 0:
        return (1, x, y)
    if pc == 1:
        return (1, x, y)
    raise AssertionError("Non-total state: " + str(state))


def pred_pk(k, x, y):
    return (y + k * x) >= 0


def fig4_steps_to_pc1(x, y, limit):
    s = (0, x, y)
    for step in range(1, limit + 1):
        s = fig4_step(s)
        if s[0] == 1:
            return step
    return None


def fig4_oldpred1(state):
    """oldPred_1 = newPred_0 = {pc=0, pc=1, x=0, y=0, y>=0, y<0}."""
    pc, x, y = state
    return (pc == 0, pc == 1, x == 0, y == 0, y >= 0, y < 0)


def check_ppv07_fig4():
    neg1 = 0 - 1
    init = (0, 0, 0)
    assert fig4_step(init) == init

    k_max = 10
    for k in range(k_max):
        assert pred_pk(k, 0, 0)
        for x in range(0 - 3, 4):
            for y in range(0 - 3, 12):
                assert pred_pk(k + 1, x, y) == pred_pk(k, x, y + x)
    for i in range(k_max):
        for j in range(i + 1, k_max):
            assert pred_pk(i, neg1, i)
            assert not pred_pk(j, neg1, i)
    dists = []
    for k in range(k_max):
        d = fig4_steps_to_pc1(neg1, k, k_max + 5)
        assert d == k + 2, (k, d)
        dists.append(d)
    assert len(set(dists)) == k_max

    # Intended NK00 at K=1: unique initial t0, up(t0) = {(0,0,0)} on box [-6..6]^2
    t0 = fig4_oldpred1(init)
    assert t0 == (True, False, True, True, True, False)
    up_t0 = []
    for pc in (0, 1):
        for x in range(0 - 6, 7):
            for y in range(0 - 6, 7):
                if fig4_oldpred1((pc, x, y)) == t0:
                    up_t0.append((pc, x, y))
    assert up_t0 == [init], up_t0
    # Guards at t0: only a1 enabled; forced c = eval(newPred_1, (0,0,0)); post = t0
    assert t0[0] and t0[4]       # a1 enabled
    assert not (t0[0] and t0[5]) # a2 disabled
    assert not t0[1]             # a3 disabled
    assert fig4_oldpred1(fig4_step(init)) == t0

    # Literal Fig. 3 Phi(c) typo (decoupled from b): witness (0, -1, k-1) for k=1..10
    for k in range(1, k_max + 1):
        xw = neg1
        yw = k - 1
        for c in range(k):
            assert yw + c * xw >= 0
        assert yw + k * xw == neg1
        assert yw + k * xw < 0
    # At K=1, X=(0,-1,0) makes y+x < 0 true, letting t0 jump to y<0 then pc=1
    assert 0 + neg1 < 0
    assert fig4_step((0, neg1, 0)) == (0, neg1, neg1)
    assert fig4_step((0, neg1, neg1)) == (1, neg1, neg1)
    return k_max


# --- Part 2: M_3 counterexample to NK00 Theorem 3 ---


def m3_step_sim(state):
    """Simultaneous assignment semantics of M_3."""
    pc, x, y, z = state
    en1 = pc == 0 and z >= 0
    en2 = pc == 0 and z < 0
    en3 = pc == 1
    assert (1 if en1 else 0) + (1 if en2 else 0) + (1 if en3 else 0) == 1
    if en1:
        return (0, x + 1, y + 2, z + 2 * x - y + 1)
    if en2:
        return (1, x, y, z)
    return (1, x, y, z)


def m3_step_seq(state):
    """Sequential assignment semantics: x:=x+1; y:=y+2; z:=z+2x-y+1."""
    pc, x, y, z = state
    if pc == 0 and z >= 0:
        x = x + 1
        y = y + 2
        z = z + 2 * x - y + 1
        return (0, x, y, z)
    if pc == 0 and z < 0:
        pc = 1
        return (pc, x, y, z)
    return (1, x, y, z)


def wlp_a1_atom(atom):
    """Apply M_3 action a1 substitution to a linear/pc atom."""
    if atom[0] == "pc":
        return atom
    _, cx, cy, cz, rhs, op = atom
    # x' = x+1, y' = y+2, z' = z + 2x - y + 1
    return (
        "lin",
        cx + 2 * cz,
        cy - cz,
        cz,
        rhs - cx - 2 * cy - cz,
        op,
    )


def expand_variants(atom):
    """Close atom under negation, sign flip, =/!= split, and +/-1 int rewrite.

    For = and !=, splits into >= & <= and < & >.
    For strict < / >, adds non-strict <= (rhs-1) / >= (rhs+1).
    Does NOT chain +/-1 shifts beyond base rhs in {0, 1}.
    """
    out = set()
    if atom[0] == "pc":
        _, val, op = atom
        out.add(("pc", val, op))
        out.add(("pc", val, neg_op(op)))
        return out
    _, cx, cy, cz, rhs, op = atom
    base_ops = [op, neg_op(op)]
    if op in ("=", "!="):
        base_ops.extend(["<", "<=", ">=", ">"])
    for o in base_ops:
        out.add(("lin", cx, cy, cz, rhs, o))
        out.add(("lin", 0 - cx, 0 - cy, 0 - cz, 0 - rhs, flip_op(o)))
        if o == "<":
            r2 = rhs - 1
            out.add(("lin", cx, cy, cz, r2, "<="))
            out.add(("lin", 0 - cx, 0 - cy, 0 - cz, 0 - r2, ">="))
        elif o == ">":
            r2 = rhs + 1
            out.add(("lin", cx, cy, cz, r2, ">="))
            out.add(("lin", 0 - cx, 0 - cy, 0 - cz, 0 - r2, "<="))
    return out


def family_fk(m):
    """Return F_m with all signed/flipped variants (base b in {0,1} + +/-1)."""
    neg1 = 0 - 1
    fam = set()
    for val in (0, 1):
        fam.add(("pc", val, "="))
        fam.add(("pc", val, "!="))
    ops = ("<", "<=", "=", ">=", ">", "!=")
    for c in range(m):
        for b in (neg1, 0, 1, 2):
            for op in ops:
                # x + c op b
                fam.add(("lin", 1, 0, 0, b - c, op))
                fam.add(("lin", neg1, 0, 0, c - b, flip_op(op)))
                # y + 2c op b
                fam.add(("lin", 0, 1, 0, b - 2 * c, op))
                fam.add(("lin", 0, neg1, 0, 2 * c - b, flip_op(op)))
                # z + c(2x - y + 1) op b  <=>  2c*x - c*y + z op (b - c)
                fam.add(("lin", 2 * c, 0 - c, 1, b - c, op))
                fam.add(("lin", 0 - 2 * c, c, neg1, c - b, flip_op(op)))
    return fam


def check_m3():
    neg1 = 0 - 1
    # 1. Verify sim == seq and delta invariance on [-5..5]^3
    checked_pts = 0
    for pc in (0, 1):
        for x in range(0 - 5, 6):
            for y in range(0 - 5, 6):
                for z in range(0 - 5, 6):
                    s = (pc, x, y, z)
                    ns = m3_step_sim(s)
                    assert ns == m3_step_seq(s)
                    if pc == 0 and z >= 0:
                        d_old = 2 * x - y + 1
                        d_new = 2 * ns[1] - ns[2] + 1
                        assert d_old == d_new
                    checked_pts = checked_pts + 1

    # 2. Verify concrete reachable states s_t = (0, t, 2t, t+1) for t=0..100
    cur = (0, 0, 0, 1)
    reach = [cur]
    for t in range(100):
        assert cur == (0, t, 2 * t, t + 1)
        assert cur[0] == 0 and cur[3] >= 1
        cur = m3_step_sim(cur)
        reach.append(cur)

    # 3. Symbolic BFS closure for K = 1..20 (track canonical base atoms, expand to F_m)
    k_max = 20
    # Base atoms of AP, I, T (b in {0, 1})
    base_init = {
        ("pc", 0, "="),
        ("pc", 1, "="),
        ("lin", 1, 0, 0, 0, "="),   # x = 0
        ("lin", 0, 1, 0, 0, "="),   # y = 0
        ("lin", 0, 0, 1, 1, "="),   # z = 1
        ("lin", 0, 0, 1, 0, ">="),  # z >= 0
        ("lin", 0, 0, 1, 0, "<"),   # z < 0
    }
    new_base = set(base_init)
    old_base = set()
    # Keep expanded closure separately so we never re-shift already shifted atoms
    for k in range(1, k_max + 1):
        old_base = old_base.union(new_base)
        old_exp = set()
        for a in old_base:
            old_exp = old_exp.union(expand_variants(a))
        fk = family_fk(k)
        assert old_exp.issubset(fk), "oldPred_K escaped F_K at K=" + str(k)

        # Compute fresh predicates from new_base under a1, a2, a3
        # Note a2 and a3 leave (x, y, z) unchanged and only reference pc=0, pc=1, z<0
        fresh_base = set()
        for a in new_base:
            fresh_base.add(wlp_a1_atom(a))
            if a[0] == "lin":
                fresh_base.add(a)
        new_base = fresh_base.difference(old_base)
        new_exp = set()
        for a in new_base:
            new_exp = new_exp.union(expand_variants(a))
        all_exp = old_exp.union(new_exp)
        fk1 = family_fk(k + 1)
        assert all_exp.issubset(fk1), "oldPred_K U newPred_K escaped F_{K+1} at K=" + str(k)

        # Check indistinguishable pair s_good and s_bad
        s_good = (0, k + 2, 2 * k + 4, k + 3)
        s_bad = (0, k + 2, 2 * k + 6, k + 3)
        assert s_good == reach[k + 2]
        assert 2 * s_good[1] - s_good[2] + 1 == 1
        assert 2 * s_bad[1] - s_bad[2] + 1 == neg1

        # Verify agreement on ALL atoms in F_{K+1} (hence all of oldPred_K U newPred_K)
        for a in fk1:
            assert eval_atom(a, s_good) == eval_atom(a, s_bad), (k, a)

        # Verify s_bad reaches pc = 1 in exactly k + 5 steps
        u = s_bad
        for j in range(k + 4):
            assert u == (0, k + 2 + j, 2 * k + 6 + 2 * j, k + 3 - j)
            assert u[3] >= 0
            u = m3_step_sim(u)
        assert u == (0, 2 * k + 6, 4 * k + 14, neg1)
        u_err = m3_step_sim(u)
        assert u_err == (1, 2 * k + 6, 4 * k + 14, neg1)
        assert u_err[0] == 1

    return (k_max, checked_pts)


# --- Part 3: Natural-number variant of M_3 ---


def m3_nat_step(state):
    pc, x, y, z = state
    if pc == 0 and z >= 1 and z + 2 * x + 1 >= y:
        return (0, x + 1, y + 2, z + 2 * x - y + 1)
    if pc == 0 and (z == 0 or z + 2 * x + 1 < y):
        return (1, x, y, z)
    if pc == 1:
        return (1, x, y, z)
    raise AssertionError("Non-total N^3 state: " + str(state))


def check_m3_nat():
    k_max = 10
    for k in range(1, k_max + 1):
        # Reachable trajectory stays in N^3
        s = (0, 0, 0, 1)
        for t in range(k + 2):
            assert s[1] >= 0 and s[2] >= 0 and s[3] >= 0
            s = m3_nat_step(s)
        s_good = (0, k + 2, 2 * k + 4, k + 3)
        s_bad = (0, k + 2, 2 * k + 6, k + 3)
        assert s == s_good
        # Note newPred_0 includes z + 2x - y + 1 >= 0 (c=1, b=0), so oldPred_K <= F_{K+1}
        # Pick one larger: use (k+3) so all atoms in F_{K+2} agree!
        sg = (0, k + 3, 2 * k + 6, k + 4)
        sb = (0, k + 3, 2 * k + 8, k + 4)
        fk2 = family_fk(k + 2)
        for a in fk2:
            assert eval_atom(a, sg) == eval_atom(a, sb), (k, a)
        u = sb
        for j in range(k + 4):
            assert u[0] == 0 and u[1] >= 0 and u[2] >= 0 and u[3] >= 1
            assert u[3] + 2 * u[1] + 1 >= u[2]
            u = m3_nat_step(u)
        assert u == (0, 2 * k + 7, 4 * k + 16, 0)
        u_err = m3_nat_step(u)
        assert u_err[0] == 1 and u_err[1] >= 0 and u_err[2] >= 0 and u_err[3] >= 0
    return k_max


# --- Part 4: Q2 newPred != empty witness with |Pi_tot| = 2 ---


def q2_step(state):
    pc, x = state
    if pc == 0 and x >= 0:
        return (0, x - 1)
    if pc == 0 and x < 0:
        return (0, x)
    if pc == 1:
        return (1, x)
    raise AssertionError("Non-total Q2 state: " + str(state))


def check_q2_nonterm():
    # Check |Pi_tot| = 2 on x in [-10..10]: pc=0 stays pc=0, pc=1 stays pc=1
    for x in range(0 - 10, 11):
        assert q2_step((0, x))[0] == 0
        assert q2_step((1, x))[0] == 1
    # Check WP chain x - k >= 0 under x := x - 1 for k = 0..19
    k_max = 20
    for k in range(k_max):
        for x in range(0 - 5, 25):
            assert ((x - (k + 1)) >= 0) == (((x - 1) - k) >= 0)
    # Pairwise inequivalent EVEN restricted to guard region pc=0, x >= 0!
    for i in range(k_max):
        for j in range(i + 1, k_max):
            # At x = i >= 0 (inside guard g_{a_1}): x - i >= 0 is True, x - j >= 0 is False
            x_sep = i
            assert x_sep >= 0
            assert (x_sep - i) >= 0
            assert not ((x_sep - j) >= 0)
    return k_max


def main():
    ast_self_audit()
    f4_k = check_ppv07_fig4()
    m3_k, m3_pts = check_m3()
    m3n_k = check_m3_nat()
    q2_k = check_q2_nonterm()
    print(
        "PPV07_NK00_OK fig4_k="
        + str(f4_k)
        + " m3_k="
        + str(m3_k)
        + " m3_pts="
        + str(m3_pts)
        + " m3_nat_k="
        + str(m3n_k)
        + " q2_k="
        + str(q2_k)
        + " | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
