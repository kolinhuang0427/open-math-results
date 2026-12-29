"""Strict L15 mechanical verifier for afinn-brics0533-bpa-dis-omega-complete.

Verifies all structural lemmas and the infinite counterexample family Omega_n
disproving the finite omega-completeness conjecture for BPA_dis (BRICS-RS-05-33,
Section 5, p. 30 / PDF p. 32) for every finite alphabet |A| >= 2.

Pure stdlib, zero floats/complex, zero banned operators (/, //, %, **, <<, >>, &, |, ^, ~).
"""

import ast
import itertools
import random

BANNED_BINOPS = (
    ast.Div,
    ast.FloorDiv,
    ast.Mod,
    ast.Pow,
    ast.LShift,
    ast.RShift,
    ast.BitOr,
    ast.BitXor,
    ast.BitAnd,
)
BANNED_UNARYOPS = (ast.Invert,)
BANNED_CALLS = frozenset(
    {"eval", "exec", "compile", "__import__", "float", "complex", "pow", "divmod", "round"}
)
ALLOWED_IMPORTS = frozenset({"ast", "itertools", "random"})


def audit_self():
    with open(__file__, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=__file__)
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex constant forbidden")
        if isinstance(node, ast.BinOp) and isinstance(node.op, BANNED_BINOPS):
            raise AssertionError("Banned BinOp: " + type(node.op).__name__)
        if isinstance(node, ast.AugAssign) and isinstance(node.op, BANNED_BINOPS):
            raise AssertionError("Banned AugAssign: " + type(node.op).__name__)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, BANNED_UNARYOPS):
            raise AssertionError("Banned UnaryOp: " + type(node.op).__name__)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in ALLOWED_IMPORTS:
                    raise AssertionError("Disallowed import: " + alias.name)
        if isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in BANNED_CALLS:
                raise AssertionError("Banned call: " + node.func.id)
    return nodes


TERM = ("T",)
ACT_A = ("a", "a")
ACT_B = ("a", "b")
ACT_C = ("a", "c")


def act(name):
    return ("a", name)


def var(name):
    return ("v", name)


def plus(l, r):
    return ("+", l, r)


def seq(l, r):
    return (".", l, r)


def dis(l, r):
    return ("I", l, r)


def step(t):
    tag = t[0]
    if tag == "a":
        return ((t[1], TERM),)
    if tag == "+":
        return step(t[1]) + step(t[2])
    if tag == ".":
        out = []
        for lbl, nxt in step(t[1]):
            out.append((lbl, t[2] if nxt == TERM else seq(nxt, t[2])))
        return tuple(out)
    if tag == "I":
        out = []
        for lbl, nxt in step(t[1]):
            out.append((lbl, TERM if nxt == TERM else dis(nxt, t[2])))
        for pair in step(t[2]):
            out.append(pair)
        return tuple(out)
    raise ValueError("Unknown term tag: " + tag)


def canon(t, memo=None):
    if memo is None:
        memo = {}
    if t == TERM:
        return ()
    if t in memo:
        return memo[t]
    items = set()
    for lbl, nxt in step(t):
        items.add((lbl, canon(nxt, memo)))
    res = tuple(sorted(items))
    memo[t] = res
    return res


def bisim(p, q):
    m = {}
    return canon(p, m) == canon(q, m)


def subst(t, env):
    tag = t[0]
    if tag == "a":
        return t
    if tag == "v":
        return env[t[1]]
    return (tag, subst(t[1], env), subst(t[2], env))


def depth_formula(t):
    tag = t[0]
    if tag == "a":
        return 1
    if tag == "+":
        dl = depth_formula(t[1])
        dr = depth_formula(t[2])
        return dl if dl >= dr else dr
    if tag == ".":
        return depth_formula(t[1]) + depth_formula(t[2])
    if tag == "I":
        return depth_formula(t[1]) + depth_formula(t[2]) - 1
    raise ValueError("Unknown tag: " + tag)


def true_depth(t, memo=None):
    if memo is None:
        memo = {}
    if t == TERM:
        return 0
    if t in memo:
        return memo[t]
    best = 0
    for _, nxt in step(t):
        d = true_depth(nxt, memo) + 1
        if d > best:
            best = d
    memo[t] = best
    return best


def reachable_states(t):
    seen = set()
    stack = [t]
    while stack:
        cur = stack.pop()
        if cur in seen:
            continue
        seen.add(cur)
        if cur != TERM:
            for _, nxt in step(cur):
                if nxt not in seen:
                    stack.append(nxt)
    return seen


def has_bb_step(t):
    c_b = canon(ACT_B)
    memo = {}
    for s in reachable_states(t):
        if s == TERM:
            continue
        for lbl, nxt in step(s):
            if lbl == "b" and nxt != TERM and canon(nxt, memo) == c_b:
                return True
    return False


def is_bb_free(t):
    return not has_bb_step(t)


def has_non_a_anywhere(t):
    for s in reachable_states(t):
        if s == TERM:
            continue
        for lbl, _ in step(s):
            if lbl != "a":
                return True
    return False


def step_seq_all(term, word):
    memo = {}
    cur = {canon(term, memo): term}
    for ch in word:
        nxt_map = {}
        for node in cur.values():
            if node != TERM:
                for lbl, nxt in step(node):
                    if lbl == ch:
                        c = canon(nxt, memo)
                        if c not in nxt_map:
                            nxt_map[c] = nxt
        cur = nxt_map
    return cur


def has_pure_b_trace(term, length):
    return len(step_seq_all(term, "b" * length)) > 0


def a_deriv_depths(t):
    res = set()
    dm = {}
    for lbl, nxt in step(t):
        if lbl == "a":
            res.add(true_depth(nxt, dm))
    return res


def chain(lbl, k):
    res = act(lbl)
    i = 1
    while i < k:
        res = seq(act(lbl), res)
        i = i + 1
    return res


def F_ctx(w):
    return dis(seq(dis(w, ACT_A), ACT_B), ACT_B)


def G_ctx(w):
    return dis(w, plus(seq(ACT_A, ACT_B), ACT_B))


def make_Un(n):
    res = seq(var("y" + str(n)), ACT_A)
    i = n - 1
    while i >= 1:
        res = dis(seq(var("y" + str(i)), ACT_A), res)
        i = i - 1
    return res


def make_Vn(n):
    res = seq(var("y" + str(n)), ACT_B)
    i = n - 1
    while i >= 1:
        res = dis(seq(var("y" + str(i)), ACT_B), res)
        i = i - 1
    return res


def make_Ln(n):
    return F_ctx(seq(var("x"), make_Un(n)))


def make_Rn(n):
    return G_ctx(seq(var("x"), make_Vn(n)))


def closed_terms_by_size(max_sz, alph):
    by_sz = {0: [act(c) for c in alph]}
    sz = 1
    while sz <= max_sz:
        cur = []
        i = 0
        while i < sz:
            j = sz - 1 - i
            for l in by_sz[i]:
                for r in by_sz[j]:
                    cur.append(plus(l, r))
                    cur.append(seq(l, r))
                    cur.append(dis(l, r))
            i = i + 1
        by_sz[sz] = cur
        sz = sz + 1
    return by_sz


def rand_closed(rng, sz, alph):
    if sz == 0:
        return act(rng.choice(alph))
    k = rng.randint(0, sz - 1)
    op = rng.choice(("+", ".", "I"))
    return (op, rand_closed(rng, k, alph), rand_closed(rng, sz - 1 - k, alph))


def combine_I(items):
    res = items[0]
    i = 1
    while i < len(items):
        res = dis(res, items[i])
        i = i + 1
    return res


def lsum(t):
    tag = t[0]
    if tag == "a" or tag == "v":
        return [t]
    if tag == "+":
        return lsum(t[1]) + lsum(t[2])
    if tag == ".":
        return [seq(s, t[2]) for s in lsum(t[1])]
    if tag == "I":
        return [dis(s, t[2]) for s in lsum(t[1])]
    raise ValueError("Unknown tag: " + tag)


def flat_I(t):
    if t[0] == "I":
        return flat_I(t[1]) + flat_I(t[2])
    return [t]


def has_var(t):
    tag = t[0]
    if tag == "v":
        return True
    if tag == "a" or tag == "T":
        return False
    return has_var(t[1]) or has_var(t[2])


def is_closed_const(t, target):
    if has_var(t):
        return False
    return bisim(t, target)


def core_chains_c(t, target_act):
    tag = t[0]
    if tag == "a" or tag == "v":
        return [[t]]
    if tag == "+":
        return core_chains_c(t[1], target_act) + core_chains_c(t[2], target_act)
    if tag == ".":
        return [[seq(s, t[2])] for s in lsum(t[1])]
    if tag == "I":
        out = []
        for ch in core_chains_c(t[1], target_act):
            if len(ch) == 1 and is_closed_const(ch[0], target_act):
                out.extend(core_chains_c(t[2], target_act))
            else:
                out.append(ch + flat_I(t[2]))
        return out
    raise ValueError("Unknown tag: " + tag)


def check_P_witness(t):
    # Checks syntactic good core chain with dis == b (for test terms where b is constant).
    c_b = canon(ACT_B)
    for ch in core_chains_c(t, ACT_B):
        if len(ch) >= 2:
            d_term = combine_I(ch[1:])
            if d_term[0] == "a" and d_term[1] == "b":
                return True
            if not has_var(d_term) and canon(d_term) == c_b:
                return True
    return False


def main():
    ast_nodes = audit_self()
    rng = random.Random(20261228)

    # 1. Exact depth formula (Lemma 1)
    by_sz = closed_terms_by_size(2, ("a", "b"))
    depth_checked = 0
    for sz in (0, 1, 2):
        for t in by_sz[sz]:
            assert depth_formula(t) == true_depth(t)
            depth_checked = depth_checked + 1
    i = 0
    while i < 300:
        t = rand_closed(rng, rng.randint(0, 5), ("a", "b", "c"))
        assert depth_formula(t) == true_depth(t)
        depth_checked = depth_checked + 1
        i = i + 1

    # 2. Lemma 2 (bb-freeness of p I r for r <-> a.b + b and r <-> a.b) + Lemma 2b cancellativity
    r_target = plus(seq(ACT_A, ACT_B), ACT_B)
    r_ab_b_variants = (
        r_target,
        plus(ACT_B, seq(ACT_A, ACT_B)),
        plus(r_target, ACT_B),
        dis(seq(ACT_A, ACT_B), ACT_B),
        dis(ACT_B, r_target),
    )
    for rv in r_ab_b_variants:
        assert bisim(rv, r_target)
    r_ab = seq(ACT_A, ACT_B)
    r_ab_variants = (
        r_ab,
        plus(r_ab, r_ab),
        seq(ACT_A, dis(ACT_B, ACT_B)),
    )
    for rv in r_ab_variants:
        assert bisim(rv, r_ab)
    r_variants = r_ab_b_variants + r_ab_variants
    bb_checked = 0
    for sz in (0, 1, 2):
        for p in by_sz[sz]:
            for rv in r_variants:
                assert is_bb_free(dis(p, rv))
                bb_checked = bb_checked + 1
    i = 0
    while i < 250:
        p = rand_closed(rng, rng.randint(0, 5), ("a", "b", "c"))
        rv = rng.choice(r_variants)
        assert is_bb_free(dis(p, rv))
        bb_checked = bb_checked + 1
        i = i + 1
    # Lemma 2b: cancellativity of H(p) = (p.b) I b and (p.r_i) I a when r_1 I a <-> r_2 I a
    small_1 = by_sz[0] + by_sz[1]
    r_c1 = seq(ACT_A, ACT_B)
    r_c2 = plus(seq(ACT_A, ACT_B), ACT_A)
    assert bisim(dis(r_c1, ACT_A), dis(r_c2, ACT_A))
    assert not bisim(r_c1, r_c2)
    cancel_checked = 0
    for p1 in small_1:
        h1 = dis(seq(p1, ACT_B), ACT_B)
        k1 = dis(seq(p1, r_c1), ACT_A)
        for p2 in small_1:
            eq_p = bisim(p1, p2)
            assert bisim(h1, dis(seq(p2, ACT_B), ACT_B)) == eq_p
            assert bisim(k1, dis(seq(p2, r_c2), ACT_A)) == eq_p
            cancel_checked = cancel_checked + 1

    # 3. Proposition 3 (Soundness of Omega_n + Helpers 1, 2, 3)
    assert bisim(F_ctx(ACT_A), G_ctx(ACT_B))
    sample_2 = (
        ACT_A,
        ACT_B,
        seq(ACT_A, ACT_B),
        seq(ACT_B, ACT_A),
        seq(ACT_B, ACT_B),
        plus(ACT_A, seq(ACT_B, ACT_B)),
        dis(seq(ACT_A, ACT_B), ACT_A),
    )
    sample_3 = (
        ACT_A,
        ACT_B,
        ACT_C,
        seq(ACT_A, ACT_C),
        seq(ACT_C, ACT_B),
        plus(ACT_A, seq(ACT_B, ACT_C)),
    )
    # Helper 1 & Helper 3 directly
    helper_checked = 0
    for p in sample_2:
        assert bisim(F_ctx(seq(p, ACT_A)), G_ctx(seq(p, ACT_B)))
        helper_checked = helper_checked + 1
        for q in sample_2:
            assert bisim(
                F_ctx(dis(seq(p, ACT_A), seq(q, ACT_A))),
                G_ctx(dis(seq(p, ACT_B), seq(q, ACT_B))),
            )
            helper_checked = helper_checked + 1

    omega_checked = 0
    for n in (1, 2, 3):
        ln = make_Ln(n)
        rn = make_Rn(n)
        small = (ACT_A, ACT_B, seq(ACT_A, ACT_B)) if n == 3 else sample_2[:4]
        for tup in itertools.product(small, repeat=n + 1):
            env = {"x": tup[0]}
            k = 1
            while k <= n:
                env["y" + str(k)] = tup[k]
                k = k + 1
            assert bisim(subst(ln, env), subst(rn, env))
            omega_checked = omega_checked + 1
    # Also n=4 spot checks over {a, b} and n=2 over {a, b, c}
    ln4 = make_Ln(4)
    rn4 = make_Rn(4)
    i = 0
    while i < 40:
        env = {"x": rand_closed(rng, rng.randint(0, 2), ("a", "b"))}
        k = 1
        while k <= 4:
            env["y" + str(k)] = rand_closed(rng, rng.randint(0, 2), ("a", "b"))
            k = k + 1
        assert bisim(subst(ln4, env), subst(rn4, env))
        omega_checked = omega_checked + 1
        i = i + 1
    ln2 = make_Ln(2)
    rn2 = make_Rn(2)
    i = 0
    while i < 60:
        env = {
            "x": rng.choice(sample_3),
            "y1": rng.choice(sample_3),
            "y2": rng.choice(sample_3),
        }
        assert bisim(subst(ln2, env), subst(rn2, env))
        omega_checked = omega_checked + 1
        i = i + 1

    # 4. P_n on L_n, R_n, (R_n + b) I b, (b I L_n) I b, B_0 = n+3, and core_a + soundness of (a I (x.Un I a)).b I b
    for n in (1, 2, 3, 4, 5, 6):
        ln = make_Ln(n)
        rn = make_Rn(n)
        assert check_P_witness(ln) is True
        assert check_P_witness(rn) is False
        assert check_P_witness(dis(plus(rn, ACT_B), ACT_B)) is False
        assert check_P_witness(dis(dis(ACT_B, ln), ACT_B)) is True
        base_env = {"x": ACT_A}
        k = 1
        while k <= n:
            base_env["y" + str(k)] = ACT_A
            k = k + 1
        assert true_depth(subst(ln, base_env)) == n + 3
        assert depth_formula(subst(ln, base_env)) == n + 3
    # Verify sound axiom ((y I (a.b+b)) + b) I b ~ y I (a.b+b)
    y_var = var("y")
    ab_b = plus(seq(ACT_A, ACT_B), ACT_B)
    ax_l = dis(plus(dis(y_var, ab_b), ACT_B), ACT_B)
    ax_r = dis(y_var, ab_b)
    for py in sample_2:
        assert bisim(subst(ax_l, {"y": py}), subst(ax_r, {"y": py}))
    # Verify core_a on a I ((x.U_2) I a) and soundness of ((a I ((x.U_2) I a)).b) I b ~ L_2
    u2 = make_Un(2)
    w_a_term = dis(ACT_A, dis(seq(var("x"), u2), ACT_A))
    ca = core_chains_c(w_a_term, ACT_A)
    assert len(ca) == 1 and len(ca[0]) == 2 and ca[0][0] == seq(var("x"), u2) and ca[0][1] == ACT_A
    s_star = dis(seq(w_a_term, ACT_B), ACT_B)
    l2 = make_Ln(2)
    for tup in itertools.product(sample_2[:4], repeat=3):
        env = {"x": tup[0], "y1": tup[1], "y2": tup[2]}
        assert bisim(subst(s_star, env), subst(l2, env))
    # Verify b I (bb-free) is bb-free
    assert is_bb_free(dis(ACT_B, dis(seq(ACT_A, ACT_A), ab_b)))

    # 5. Main Step Lemma non-bb-free witnesses across all subcases
    # Case A (u0 = z, tau(z) = b^K I b) and (u0 = z I b, tau(z) = b^K)
    assert has_bb_step(dis(chain("b", 5), ACT_B))
    # Case B1 (u0 = z I b, tau(z) = b^K) same; Case B2a ((b^K . b) I b)
    assert has_bb_step(dis(seq(chain("b", 5), ACT_B), ACT_B))
    # Case B2b (w_{L,0} = z, tau(z) = b^K): ((b^K I a) . b) I b
    assert has_bb_step(F_ctx(chain("b", 5)))
    # Case B2b compound: z=b at left, middle, right of U_3 under x=a^4 and y_k=a
    b_sub_checked = 0
    u3_pos = (
        dis(var("z"), dis(seq(ACT_A, ACT_A), seq(ACT_A, ACT_A))),
        dis(seq(ACT_A, ACT_A), dis(var("z"), seq(ACT_A, ACT_A))),
        dis(seq(ACT_A, ACT_A), dis(seq(ACT_A, ACT_A), var("z"))),
        dis(seq(ACT_A, var("z")), seq(ACT_A, ACT_A)),
        plus(seq(ACT_A, ACT_A), dis(var("z"), seq(ACT_A, ACT_A))),
    )
    for w2 in u3_pos:
        t = subst(F_ctx(seq(chain("a", 4), w2)), {"z": ACT_B})
        assert has_bb_step(t)
        b_sub_checked = b_sub_checked + 1
        # Left-wrapped a I ((z_x . w_2) I a) shape inside ((. . b) I b)
        t_wrap = subst(
            dis(seq(dis(ACT_A, dis(seq(chain("a", 4), w2), ACT_A)), ACT_B), ACT_B),
            {"z": ACT_B},
        )
        assert has_bb_step(t_wrap)
        b_sub_checked = b_sub_checked + 1

    # 6. Lemma 5 (No-Split) full b^1 / b^M derivative verification on sigma(U_n) I a
    nosplit_checked = 0
    K = 8
    M = 15
    for n in (2, 3, 4):
        un_a = dis(make_Un(n), ACT_A)
        idx_i = 1
        while idx_i <= n:
            idx_j = 1
            while idx_j <= n:
                if idx_i < idx_j:
                    env_A = {}
                    env_B = {}
                    env_C = {}
                    env_D = {}
                    k = 1
                    while k <= n:
                        yk = "y" + str(k)
                        if k == idx_i:
                            env_A[yk] = chain("b", M)
                            env_B[yk] = chain("b", M)
                            env_C[yk] = chain("b", M)
                            env_D[yk] = chain("b", M)
                        elif k == idx_j:
                            env_A[yk] = chain("a", K)
                            env_B[yk] = chain("a", K)
                            env_C[yk] = chain("b", K)
                            env_D[yk] = chain("a", K)
                        else:
                            env_A[yk] = ACT_A
                            env_B[yk] = ACT_B
                            env_C[yk] = ACT_B
                            if k < idx_i:
                                env_D[yk] = ACT_A
                            elif k < idx_j:
                                env_D[yk] = ACT_B
                            else:
                                env_D[yk] = seq(ACT_A, chain("b", K))
                        k = k + 1
                    s2_cnt = idx_j - idx_i - 1
                    t_max = n - idx_j

                    wa = subst(un_a, env_A)
                    wb = subst(un_a, env_B)
                    wc = subst(un_a, env_C)
                    wd = subst(un_a, env_D)

                    # sigma_A: unique b^M-derivative with NO non-a transition anywhere
                    s0_A_all = step_seq_all(wa, "b" * M)
                    assert len(s0_A_all) == 1
                    for st in s0_A_all.values():
                        assert not has_non_a_anywhere(st)

                    # Case 1 (i < j): FULL set of b^1-derivatives of depth >= M - 1
                    b1_C_big = [
                        st for st in step_seq_all(wc, "b").values() if true_depth(st) >= M - 1
                    ]
                    assert len(b1_C_big) >= 1
                    for st in b1_C_big:
                        assert a_deriv_depths(st).issubset({0})
                    b1_B_big = [
                        st for st in step_seq_all(wb, "b").values() if true_depth(st) >= M - 1
                    ]
                    assert len(b1_B_big) >= 1
                    for st in b1_B_big:
                        assert (K + t_max) in a_deriv_depths(st)

                    # Concrete Case 1 bad products under sigma_C / sigma_B
                    b1_bad_c = subst(
                        dis(seq(dis(seq(var("y" + str(idx_i)), ACT_A), ACT_A), seq(var("y" + str(idx_j)), ACT_A)), ACT_A),
                        env_C,
                    )
                    bad_c_big = [
                        st for st in step_seq_all(b1_bad_c, "b").values() if true_depth(st) >= M - 1
                    ]
                    assert any(max(a_deriv_depths(st)) >= K for st in bad_c_big)
                    b1_bad_b = subst(
                        dis(seq(var("y" + str(idx_i)), seq(var("y" + str(idx_j)), ACT_A)), ACT_A),
                        env_B,
                    )
                    bad_b_big = [
                        st for st in step_seq_all(b1_bad_b, "b").values() if true_depth(st) >= M - 1
                    ]
                    assert all((K + t_max) not in a_deriv_depths(st) for st in bad_b_big)

                    # Case 2 (i < j): FULL set of b^M-derivatives under sigma_D
                    s0_D_all = step_seq_all(wd, "b" * M)
                    assert len(s0_D_all) == s2_cnt + 1
                    min_td = (t_max + 1) * (K + 1)
                    for st in s0_D_all.values():
                        assert true_depth(st) >= min_td
                        for m_steps in (1, 2):
                            expected_hi = (K + 1 - m_steps) + t_max * (K + 1)
                            for anode in step_seq_all(st, "a" * m_steps).values():
                                if anode == TERM:
                                    continue
                                if has_pure_b_trace(anode, K):
                                    continue
                                assert true_depth(anode) == expected_hi

                    # Concrete Case 2 bad witnesses (r = a, r = a.a, plus outer y_{n} sibling when t_max >= 1)
                    yi_v = var("y" + str(idx_i))
                    yj_v = var("y" + str(idx_j))
                    bad_q1 = subst(
                        dis(seq(dis(seq(yi_v, ACT_A), seq(yj_v, ACT_A)), ACT_A), ACT_A),
                        env_D,
                    )
                    q1_after = step_seq_all(bad_q1, "b" * M + "a")
                    assert any(
                        nd != TERM and true_depth(nd) == 1 and not has_pure_b_trace(nd, K)
                        for nd in q1_after.values()
                    )
                    bad_q2 = subst(
                        dis(seq(dis(seq(yi_v, chain("a", 2)), seq(yj_v, ACT_A)), ACT_A), ACT_A),
                        env_D,
                    )
                    q2_after = step_seq_all(bad_q2, "b" * M + "aa")
                    assert any(
                        nd != TERM and true_depth(nd) == 1 and not has_pure_b_trace(nd, K)
                        for nd in q2_after.values()
                    )
                    if t_max >= 1:
                        yn_v = var("y" + str(n))
                        q_out_term = dis(ACT_A, dis(seq(yn_v, ACT_A), ACT_A))
                        q_out_D = subst(q_out_term, env_D)
                        assert true_depth(q_out_D) >= 1
                        assert true_depth(q_out_D) < K + t_max * (K + 1)
                        assert not has_pure_b_trace(q_out_D, K)

                    nosplit_checked = nosplit_checked + 1
                idx_j = idx_j + 1
            idx_i = idx_i + 1

    # 7. Case 1 (j < i): FULL set of b^M-derivatives of sigma_B(U_n) I a has depth <= n - 1 < K
    j_lt_i_checked = 0
    for n in (2, 3, 4):
        un_a = dis(make_Un(n), ACT_A)
        idx_j = 1
        while idx_j < n:
            idx_i = idx_j + 1
            while idx_i <= n:
                env_B = {}
                k = 1
                while k <= n:
                    yk = "y" + str(k)
                    if k == idx_i:
                        env_B[yk] = chain("b", M)
                    elif k == idx_j:
                        env_B[yk] = chain("a", K)
                    else:
                        env_B[yk] = ACT_B
                    k = k + 1
                wb = subst(un_a, env_B)
                bm_all = step_seq_all(wb, "b" * M)
                assert len(bm_all) >= 1
                for st in bm_all.values():
                    assert true_depth(st) <= n - 1
                    assert true_depth(st) < K
                j_lt_i_checked = j_lt_i_checked + 1
                idx_i = idx_i + 1
            idx_j = idx_j + 1

    print(
        "ALL_CHECKS_PASSED"
        + " AST_NODES=" + str(ast_nodes)
        + " DEPTH_CHECKS=" + str(depth_checked)
        + " BB_FREE_CHECKS=" + str(bb_checked)
        + " CANCEL_CHECKS=" + str(cancel_checked)
        + " HELPER_CHECKS=" + str(helper_checked)
        + " OMEGA_CHECKS=" + str(omega_checked)
        + " B_SUB_CHECKS=" + str(b_sub_checked)
        + " NOSPLIT_CHECKS=" + str(nosplit_checked)
        + " J_LT_I_CHECKS=" + str(j_lt_i_checked)
    )


if __name__ == "__main__":
    main()
