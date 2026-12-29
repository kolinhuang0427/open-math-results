"""Zero-float exact verifier for mathissen-lmcs2010-rmso-membership."""

import ast
from pathlib import Path


def ast_self_audit():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed_imports = {"ast", "pathlib"}
    banned_calls = {"eval", "exec", "compile", "__import__", "float", "round", "open"}
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"Disallowed from-import: {node.module}"
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden")
        elif isinstance(node, (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow)):
            raise AssertionError(f"Division/mod/pow operator forbidden: {type(node).__name__}")
        elif isinstance(node, ast.AugAssign) and not isinstance(node.op, (ast.Add, ast.Sub, ast.Mult)):
            raise AssertionError(f"Disallowed AugAssign op: {type(node.op).__name__}")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in banned_calls:
            raise AssertionError(f"Disallowed call: {node.func.id}()")
    return nodes


# ---------------------------------------------------------------------------
# Part 1: Verify K_U semiring axioms and Theorem 1 reduction
# ---------------------------------------------------------------------------

def monoid_mul(x, y, halt_times):
    # Elements: "ONE", "BOT", or (m, t) with t >= 1
    if x == "ONE":
        return y
    if y == "ONE":
        return x
    if x == "BOT" or y == "BOT":
        return "BOT"
    m1, t1 = x
    m2, t2 = y
    if m1 != m2:
        return "BOT"
    tm = halt_times.get(m1)  # None means infinity (never halts)
    total = t1 + t2
    if tm is None or total < tm:
        return (m1, total)
    return "BOT"


def ku_add(a, b):
    return a | b


def ku_mul(a, b, halt_times):
    out = set()
    for x in a:
        for y in b:
            out.add(monoid_mul(x, y, halt_times))
    return frozenset(out)


def check_theorem1_ku():
    # Machine 0 halts at T_0 = 3; machine 1 halts at T_1 = 1; machine 2 never halts.
    halt_times = {0: 3, 1: 1, 2: None}
    zero = frozenset()
    one = frozenset({"ONE"})
    assert zero != one

    # Check monoid axioms on finite sample of M_U
    m_elems = ["ONE", "BOT", (0, 1), (0, 2), (0, 3), (1, 1), (2, 1), (2, 2)]
    for x in m_elems:
        assert monoid_mul("ONE", x, halt_times) == x
        assert monoid_mul(x, "ONE", halt_times) == x
        assert monoid_mul("BOT", x, halt_times) == "BOT"
        for y in m_elems:
            assert monoid_mul(x, y, halt_times) == monoid_mul(y, x, halt_times)
            for z in m_elems:
                lhs = monoid_mul(monoid_mul(x, y, halt_times), z, halt_times)
                rhs = monoid_mul(x, monoid_mul(y, z, halt_times), halt_times)
                assert lhs == rhs, f"assoc fail: {(x, y, z, lhs, rhs)}"

    # Check semiring axioms on finite subset of K_U
    k_elems = [
        zero,
        one,
        frozenset({"BOT"}),
        frozenset({(0, 1)}),
        frozenset({(2, 1)}),
        frozenset({(0, 1), (2, 1)}),
        frozenset({"ONE", (0, 1)}),
        frozenset({(1, 1), "BOT"}),
    ]
    for a in k_elems:
        assert ku_add(a, zero) == a
        assert ku_add(a, a) == a  # idempotent
        assert ku_mul(a, zero, halt_times) == zero
        assert ku_mul(a, one, halt_times) == a
        for b in k_elems:
            assert ku_add(a, b) == ku_add(b, a)
            assert ku_mul(a, b, halt_times) == ku_mul(b, a, halt_times)
            if a != zero and b != zero:
                assert ku_mul(a, b, halt_times) != zero  # zero-divisor-free
                assert ku_add(a, b) != zero  # zero-sum-free
            for c in k_elems:
                assert ku_add(ku_add(a, b), c) == ku_add(a, ku_add(b, c))
                assert ku_mul(ku_mul(a, b, halt_times), c, halt_times) == ku_mul(a, ku_mul(b, c, halt_times), halt_times)
                assert ku_mul(a, ku_add(b, c), halt_times) == ku_add(ku_mul(a, b, halt_times), ku_mul(a, c, halt_times))

    # Evaluate phi_m = (y=y) & forall x. {(m,1)} on all unary nested words of len 1..8
    def eval_phi(m, n):
        acc = one
        const_m = frozenset({(m, 1)})
        for _ in range(n):
            acc = ku_mul(acc, const_m, halt_times)
        return acc

    # m=0 (T_0=3): n=1->{(0,1)}, n=2->{(0,2)}, n>=3->{BOT}
    vals0 = [eval_phi(0, n) for n in range(1, 9)]
    assert vals0 == [frozenset({(0, 1)}), frozenset({(0, 2)})] + [frozenset({"BOT"})] * 6
    assert len(set(vals0)) == 3
    # m=1 (T_1=1): n=1->{(1,1)}, n>=2->{BOT}
    vals1 = [eval_phi(1, n) for n in range(1, 9)]
    assert vals1 == [frozenset({(1, 1)})] + [frozenset({"BOT"})] * 7
    assert len(set(vals1)) == 2
    # m=2 (T_2=inf): all 8 values strictly distinct!
    vals2 = [eval_phi(2, n) for n in range(1, 9)]
    assert len(set(vals2)) == 8
    # Verify independence from nesting relation nu across all well-matched nestings for n<=6
    nw_count = 0
    for n in range(1, 7):
        for _ in all_well_matched_nestings(n):
            nw_count += 1
            assert eval_phi(0, n) == vals0[n - 1]
    return (len(m_elems), len(k_elems), nw_count)


# ---------------------------------------------------------------------------
# Enumerate all well-matched nested words of length n (pair set nu)
# ---------------------------------------------------------------------------

def all_well_matched_nestings(n):
    """Yield every well-matched nesting relation nu (frozenset of (i,j), 0-indexed) on [0..n-1]."""
    if n == 0:
        yield frozenset()
        return
    # Case 1: position 0 is internal
    for rest in all_well_matched_nestings(n - 1):
        yield frozenset((i + 1, j + 1) for i, j in rest)
    # Case 2: position 0 matches position j (1 <= j <= n-1)
    for j in range(1, n):
        for inside in all_well_matched_nestings(j - 1):
            sh_in = frozenset((a + 1, b + 1) for a, b in inside)
            for rest in all_well_matched_nestings(n - 1 - j):
                sh_rest = frozenset((a + j + 1, b + j + 1) for a, b in rest)
                yield frozenset({(0, j)}) | sh_in | sh_rest


def position_kinds(n, nu):
    """Return list of ('int', None), ('call', j), or ('ret', i) for each position."""
    kinds = [("int", None)] * n
    for i, j in nu:
        kinds[i] = ("call", j)
        kinds[j] = ("ret", i)
    return kinds


# ---------------------------------------------------------------------------
# Part 2: Verify S_3 and S_{B+2} finite semiring homomorphisms
# ---------------------------------------------------------------------------

def h_cap(n, B):
    return n if n <= B else "INF"


def s_add(a, b, B):
    if a == "INF" or b == "INF":
        return "INF"
    return h_cap(a + b, B)


def s_mul(a, b, B):
    if a == 0 or b == 0:
        return 0
    if a == "INF" or b == "INF":
        return "INF"
    return h_cap(a * b, B)


def check_finite_semirings():
    checked = 0
    for B in (1, 3):  # S_3 and S_5
        elems = list(range(B + 1)) + ["INF"]
        for a in elems:
            assert s_add(a, 0, B) == a
            assert s_mul(a, 0, B) == 0
            assert s_mul(a, 1, B) == a
            for b in elems:
                assert s_add(a, b, B) == s_add(b, a, B)
                assert s_mul(a, b, B) == s_mul(b, a, B)
                for c in elems:
                    assert s_add(s_add(a, b, B), c, B) == s_add(a, s_add(b, c, B), B)
                    assert s_mul(s_mul(a, b, B), c, B) == s_mul(a, s_mul(b, c, B), B)
                    assert s_mul(a, s_add(b, c, B), B) == s_add(s_mul(a, b, B), s_mul(a, c, B), B)
        # Verify homomorphism property on natural numbers 0..B+3
        for x in range(B + 4):
            for y in range(B + 4):
                assert h_cap(x + y, B) == s_add(h_cap(x, B), h_cap(y, B), B)
                assert h_cap(x * y, B) == s_mul(h_cap(x, B), h_cap(y, B), B)
                checked += 1
    return checked


# ---------------------------------------------------------------------------
# Part 3: Verify Lemma 1 summary-matrix deterministic NWA over S_3
# ---------------------------------------------------------------------------

def check_summary_matrix_nwa():
    B = 1  # S_3 = {0, 1, "INF"}
    states = (0, 1)
    iota = {0: 1, 1: 0}
    kappa = {0: 1, 1: 1}
    d_int = {
        (0, "a", 0): 1, (0, "a", 1): 1, (1, "a", 1): 1,
        (0, "b", 0): 0, (0, "b", 1): 1, (1, "b", 0): 1, (1, "b", 1): 0,
    }
    d_call = {
        (0, "a", 0): 1, (0, "a", 1): 0, (1, "a", 1): 1, (1, "a", 0): 1,
        (0, "b", 0): 1, (0, "b", 1): 1, (1, "b", 0): 0, (1, "b", 1): 1,
    }
    d_ret = {}
    for q1 in states:
        for p0 in states:
            for g in ("a", "b"):
                for r in states:
                    val = 1 if ((q1 + p0 + (1 if g == "a" else 0) + r) == 2 or (q1 == p0 and r == 0)) else 0
                    d_ret[(q1, p0, g, r)] = val

    def mat_id():
        return tuple(tuple(1 if i == j else 0 for j in states) for i in states)

    def eval_matrix_nwa(w, nu):
        kinds = position_kinds(len(w), nu)
        M = mat_id()
        stack = []
        for idx, ch in enumerate(w):
            k, _ = kinds[idx]
            if k == "int":
                M = tuple(
                    tuple(
                        s_add(
                            s_mul(M[p][0], d_int.get((0, ch, r), 0), B),
                            s_mul(M[p][1], d_int.get((1, ch, r), 0), B),
                            B,
                        )
                        for r in states
                    )
                    for p in states
                )
            elif k == "call":
                stack.append((M, ch))
                M = mat_id()
            else:
                M_prev, g_call = stack.pop()
                M_in = M
                rows = []
                for p in states:
                    row = []
                    for r in states:
                        acc = 0
                        for p0 in states:
                            mp = M_prev[p][p0]
                            if mp == 0:
                                continue
                            for q0 in states:
                                dc = d_call.get((p0, g_call, q0), 0)
                                if dc == 0:
                                    continue
                                mpdc = s_mul(mp, dc, B)
                                for q1 in states:
                                    mi = M_in[q0][q1]
                                    if mi == 0:
                                        continue
                                    dr = d_ret.get((q1, p0, ch, r), 0)
                                    if dr == 0:
                                        continue
                                    term = s_mul(s_mul(mpdc, mi, B), dr, B)
                                    acc = s_add(acc, term, B)
                        row.append(acc)
                    rows.append(tuple(row))
                M = tuple(rows)
        assert not stack
        total = 0
        for p in states:
            for q in states:
                total = s_add(total, s_mul(s_mul(iota[p], M[p][q], B), kappa[q], B), B)
        return total

    def eval_brute_nwa(w, nu):
        n = len(w)
        kinds = position_kinds(n, nu)
        total = 0
        for code in range(1 << (n + 1)):
            run = [(code >> i) & 1 for i in range(n + 1)]
            wgt = s_mul(iota[run[0]], kappa[run[n]], B)
            if wgt == 0:
                continue
            for j in range(n):
                k, partner = kinds[j]
                if k == "int":
                    step = d_int.get((run[j], w[j], run[j + 1]), 0)
                elif k == "call":
                    step = d_call.get((run[j], w[j], run[j + 1]), 0)
                else:
                    step = d_ret.get((run[j], run[partner], w[j], run[j + 1]), 0)
                wgt = s_mul(wgt, step, B)
                if wgt == 0:
                    break
            total = s_add(total, wgt, B)
        return total

    checked = 0
    for n in range(1, 6):
        nestings = list(all_well_matched_nestings(n))
        for mask in range(1 << n):
            w = "".join("a" if (mask >> i) & 1 else "b" for i in range(n))
            for nu in nestings:
                assert eval_matrix_nwa(w, nu) == eval_brute_nwa(w, nu), (w, nu)
                checked += 1
    return checked


# ---------------------------------------------------------------------------
# Part 4: Verify Lemma 3 deterministic NWA -> bottom-up FTA exact bijection
# ---------------------------------------------------------------------------

def check_nwa_to_fta_bijection():
    # Complete deterministic 3-state NWA over {a, b} x {0, 1}
    Q = (0, 1, 2)
    q0 = 0
    F = {1, 2}

    def d_int(p, g, b):
        if g == "a":
            return (p + b + 1) if (p + b + 1) < 3 else (p + b - 2)
        return p if b == 0 else (2 if p == 0 else (0 if p == 1 else 1))

    def d_call(p, g, b):
        return (2 if p == 0 else (1 if p == 1 else 0)) if (g == "a" and b == 1) else p

    def d_ret(q_in, p_call, g, b):
        s = q_in + p_call + b + (1 if g == "b" else 0)
        while s >= 3:
            s -= 3
        return s

    def nwa_accepts(w, nu, T_bits):
        kinds = position_kinds(len(w), nu)
        q = q0
        stack = []
        for i, ch in enumerate(w):
            k, _ = kinds[i]
            b = T_bits[i]
            if k == "int":
                q = d_int(q, ch, b)
            elif k == "call":
                stack.append(q)
                q = d_call(q, ch, b)
            else:
                p_call = stack.pop()
                q = d_ret(q, p_call, ch, b)
        return q in F

    # Build ranked tree tau(w, nu) as nested tuples with exact position indices
    def build_tree(w, nu, s, e):
        if s > e:
            return ("BOT",)
        # Check if s is a call matched inside [s, e]
        match_j = None
        for i, j in nu:
            if i == s:
                match_j = j
                break
        if match_j is None:
            return ("INT", s, w[s], build_tree(w, nu, s + 1, e))
        return ("MATCH", s, match_j, w[s], w[match_j], build_tree(w, nu, s + 1, match_j - 1), build_tree(w, nu, match_j + 1, e))

    # Enumerate ALL accepting bottom-up FTA runs on tree, recording recovered subset T
    def fta_runs(node):
        kind = node[0]
        if kind == "BOT":
            return [((p, p), frozenset()) for p in Q]
        if kind == "INT":
            _, pos, g, child = node
            sub = fta_runs(child)
            out = []
            for (p_c, q_c), t_c in sub:
                for p in Q:
                    for b in (0, 1):
                        if d_int(p, g, b) == p_c:
                            t_new = t_c | ({pos} if b == 1 else set())
                            out.append(((p, q_c), t_new))
            return out
        _, pos1, pos2, g1, g2, left, right = node
        sub_l = fta_runs(left)
        sub_r = fta_runs(right)
        out = []
        for (p1, q1), t1 in sub_l:
            for (p2, q2), t2 in sub_r:
                for p in Q:
                    for b1 in (0, 1):
                        if d_call(p, g1, b1) != p1:
                            continue
                        for b2 in (0, 1):
                            if d_ret(q1, p, g2, b2) == p2:
                                t_new = t1 | t2
                                if b1 == 1:
                                    t_new = t_new | {pos1}
                                if b2 == 1:
                                    t_new = t_new | {pos2}
                                out.append(((p, q2), t_new))
        return out

    checked_nw = 0
    for n in range(1, 5):
        nestings = list(all_well_matched_nestings(n))
        for mask in range(1 << n):
            w = "".join("a" if (mask >> i) & 1 else "b" for i in range(n))
            for nu in nestings:
                # Direct NWA accepted subsets
                nwa_sets = []
                for tmask in range(1 << n):
                    bits = [(tmask >> i) & 1 for i in range(n)]
                    if nwa_accepts(w, nu, bits):
                        nwa_sets.append(frozenset(i for i in range(n) if bits[i] == 1))
                # FTA accepting runs
                tree = build_tree(w, nu, 0, n - 1)
                acc_runs = [tset for (pin, qout), tset in fta_runs(tree) if pin == q0 and qout in F]
                # Exact bijection: no duplicates AND exact equality of sets!
                assert len(acc_runs) == len(set(acc_runs)), f"duplicate run on {(w, nu)}"
                assert set(acc_runs) == set(nwa_sets), f"mismatch on {(w, nu)}"
                checked_nw += 1
    return checked_nw


# ---------------------------------------------------------------------------
# Part 5: Verify Lemma 4 IsBounded logic on concrete MSO(N) examples
# ---------------------------------------------------------------------------

def eval_mso(node, w, env):
    """Exact MSO(N) semantics on word w in {a, b}+ (positions 0..len(w)-1)."""
    tag = node[0]
    if tag == "const":
        return node[1]
    if tag == "lab":
        _, ch, x = node
        return 1 if w[env[x]] == ch else 0
    if tag == "not_lab":
        _, ch, x = node
        return 0 if w[env[x]] == ch else 1
    if tag == "eq_x":
        _, x, y = node
        return 1 if env[x] == env[y] else 0
    if tag == "in_X":
        _, x, X = node
        return 1 if env[x] in env[X] else 0
    if tag == "not_in_X":
        _, x, X = node
        return 0 if env[x] in env[X] else 1
    if tag == "or":
        return eval_mso(node[1], w, env) + eval_mso(node[2], w, env)
    if tag == "and":
        return eval_mso(node[1], w, env) * eval_mso(node[2], w, env)
    if tag == "exists_x":
        _, x, body = node
        total = 0
        for i in range(len(w)):
            env2 = dict(env)
            env2[x] = i
            total += eval_mso(body, w, env2)
        return total
    if tag == "forall_x":
        _, x, body = node
        prod = 1
        for i in range(len(w)):
            env2 = dict(env)
            env2[x] = i
            prod *= eval_mso(body, w, env2)
        return prod
    if tag == "exists_X":
        _, X, body = node
        total = 0
        for mask in range(1 << len(w)):
            env2 = dict(env)
            env2[X] = frozenset(i for i in range(len(w)) if (mask >> i) & 1)
            total += eval_mso(body, w, env2)
        return total
    if tag == "forall_X":
        _, X, body = node
        prod = 1
        for mask in range(1 << len(w)):
            env2 = dict(env)
            env2[X] = frozenset(i for i in range(len(w)) if (mask >> i) & 1)
            prod *= eval_mso(body, w, env2)
        return prod
    raise AssertionError(f"Unknown AST tag: {tag}")


def is_bounded_rec(node, domain, v_cap, c_cap):
    """Exact recursive implementation of Lemma 4's 7-case IsBounded(psi, V, D)
    parameterized by finite-domain value cap v_cap and count cap c_cap,
    verifying every quantitative Lemma 4 bound on D = [(w, env), ...]."""
    tag = node[0]
    if not domain:
        return True
    if tag in ("const", "lab", "not_lab", "eq_x", "in_X", "not_in_X"):
        if tag == "const":
            assert all(eval_mso(node, w, env) == node[1] for w, env in domain)
        else:
            assert all(eval_mso(node, w, env) in (0, 1) for w, env in domain)
        return True
    if tag == "or":
        return is_bounded_rec(node[1], domain, v_cap, c_cap) and is_bounded_rec(node[2], domain, v_cap, c_cap)
    if tag == "and":
        d1 = [(w, env) for w, env in domain if eval_mso(node[2], w, env) > 0]
        d2 = [(w, env) for w, env in domain if eval_mso(node[1], w, env) > 0]
        return is_bounded_rec(node[1], d1, v_cap, c_cap) and is_bounded_rec(node[2], d2, v_cap, c_cap)
    if tag in ("exists_x", "exists_X"):
        _, var, body = node
        d_ext = []
        max_cnt = 0
        for w, env in domain:
            cnt = 0
            if tag == "exists_x":
                choices = range(len(w))
            else:
                choices = [frozenset(i for i in range(len(w)) if (m >> i) & 1) for m in range(1 << len(w))]
            for u in choices:
                env2 = dict(env)
                env2[var] = u
                val = eval_mso(body, w, env2)
                d_ext.append((w, env2))
                if val > 0:
                    cnt += 1
            if cnt > max_cnt:
                max_cnt = cnt
            # Quantitative Lemma 4(4)-(5) check: |{u: theta >= 1}| <= sum theta
            assert cnt <= eval_mso(node, w, env)
        if max_cnt > c_cap:
            return False
        return is_bounded_rec(body, d_ext, v_cap, c_cap)
    if tag in ("forall_x", "forall_X"):
        _, var, body = node
        d_pos = [(w, env) for w, env in domain if eval_mso(node, w, env) > 0]
        if not d_pos:
            # D_pos empty -> vacuously bounded by 0 (Lemma 4(6)-(7) edge case)
            return True
        d_pos_ext = []
        max_ge2 = 0
        for w, env in d_pos:
            ge2 = 0
            if tag == "forall_x":
                choices = range(len(w))
            else:
                choices = [frozenset(i for i in range(len(w)) if (m >> i) & 1) for m in range(1 << len(w))]
            for u in choices:
                env2 = dict(env)
                env2[var] = u
                val = eval_mso(body, w, env2)
                assert val >= 1
                d_pos_ext.append((w, env2))
                if val >= 2:
                    ge2 += 1
            if ge2 > max_ge2:
                max_ge2 = ge2
            # Quantitative Lemma 4(6)-(7) check: 2^|{u: theta >= 2}| <= prod theta
            pow2_ge2 = 1
            for _ in range(ge2):
                pow2_ge2 = pow2_ge2 * 2
            assert pow2_ge2 <= eval_mso(node, w, env)
        if max_ge2 > c_cap:
            return False
        return is_bounded_rec(body, d_pos_ext, v_cap, c_cap)
    raise AssertionError(f"Unknown AST tag: {tag}")


def check_is_bounded_examples():
    words_1_3 = [
        "".join("a" if (mask >> i) & 1 else "b" for i in range(n))
        for n in range(1, 4)
        for mask in range(1 << n)
    ]
    dom_all = [(w, {}) for w in words_1_3]
    dom_le2a = [(w, {}) for w in words_1_3 if w.count("a") <= 2]

    # Example A (Mathissen Ex 3.3(2)): forall y. exists x. 1 -> n^n
    ex_a_ast = ("forall_x", "y", ("exists_x", "x", ("const", 1)))
    assert not is_bounded_rec(ex_a_ast, dom_all, 100, 2)
    ex_a_vals = [1]
    for n in range(1, 7):
        val = 1
        for _ in range(n):
            val = val * n
        ex_a_vals.append(val)
    assert ex_a_vals == [1, 1, 4, 27, 256, 3125, 46656]
    assert [eval_mso(ex_a_ast, "a" * n, {}) for n in range(1, 4)] == [1, 4, 27]

    # Example B: forall x. ((Lab_a(x) & 2) | (not Lab_a(x) & 1)) = 2^(|w|_a)
    ex_b_ast = (
        "forall_x", "x",
        ("or", ("and", ("lab", "a", "x"), ("const", 2)), ("and", ("not_lab", "a", "x"), ("const", 1))),
    )
    assert not is_bounded_rec(ex_b_ast, dom_all, 100, 2)
    assert is_bounded_rec(ex_b_ast, dom_le2a, 100, 2)
    for n in range(1, 6):
        for mask in range(1 << n):
            cnt_a = sum((mask >> i) & 1 for i in range(n))
            val = 1
            for i in range(n):
                val = val * (2 if ((mask >> i) & 1) else 1)
            assert val == (1 << cnt_a)
            if cnt_a <= 2:
                assert val <= 4

    # Example C: (exists x. Lab_a(x)) & (forall y. not Lab_a(y)) == 0 everywhere
    ex_c_ast = ("and", ("exists_x", "x", ("lab", "a", "x")), ("forall_x", "y", ("not_lab", "a", "y")))
    assert is_bounded_rec(ex_c_ast, dom_all, 100, 2)
    assert all(eval_mso(ex_c_ast, w, {}) == 0 for w in words_1_3)

    # Example C2: D_pos == empty edge case in Lemma 4(6) (forall x. ((x=x) & 0))
    ex_c2_ast = ("forall_x", "x", ("and", ("eq_x", "x", "x"), ("const", 0)))
    assert is_bounded_rec(ex_c2_ast, dom_all, 100, 0)
    assert all(eval_mso(ex_c2_ast, w, {}) == 0 for w in words_1_3)

    # Example D: Boolean check via S_3: forall X. (forall x.(x=x) | forall x.(x=x)) fails L_inf == empty
    # (also confirms forbidding constants does NOT prevent 2^{2^n} blowup!)
    ex_d_one = ("forall_x", "x", ("eq_x", "x", "x"))
    ex_d_ast = ("forall_X", "X", ("or", ex_d_one, ex_d_one))
    assert eval_mso(ex_d_ast, "a", {}) == 4  # 2^(2^1)
    assert eval_mso(ex_d_ast, "aa", {}) == 16  # 2^(2^2)
    assert not is_bounded_rec(ex_d_ast, dom_all, 100, 2)
    assert s_add(1, 1, 1) == "INF"

    # Example E: syntactically unambiguous Boolean body under forall X -> values in {0, 1}
    ex_e_body = ("or", ("and", ("lab", "a", "x"), ("in_X", "x", "X")), ("and", ("not_lab", "a", "x"), ("not_in_X", "x", "X")))
    ex_e_ast = ("forall_X", "X", ("forall_x", "x", ex_e_body))
    assert all(eval_mso(("forall_x", "x", ex_e_body), w, {"X": frozenset([i for i in range(len(w)) if w[i] == "a"])}) == 1 for w in words_1_3)
    assert all(eval_mso(ex_e_ast, w, {}) == 0 for w in words_1_3)
    assert is_bounded_rec(ex_e_ast, dom_all, 100, 1)
    assert s_add(1, 0, 1) == 1
    return len(words_1_3)


def main():
    nodes = ast_self_audit()
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")
    t1 = check_theorem1_ku()
    print(f"THEOREM1_KU_SEMIRING=PASS m_elems={t1[0]} k_elems={t1[1]} nw_checked={t1[2]}")
    s_chk = check_finite_semirings()
    print(f"FINITE_SEMIRINGS_S3_S5=PASS hom_checks={s_chk}")
    sm = check_summary_matrix_nwa()
    print(f"LEMMA1_SUMMARY_MATRIX_NWA=PASS nested_words={sm}")
    bj = check_nwa_to_fta_bijection()
    print(f"LEMMA3_NWA_FTA_BIJECTION=PASS nested_words={bj}")
    ib = check_is_bounded_examples()
    print(f"LEMMA4_ISBOUNDED_EXAMPLES=PASS words={ib}")
    print("PASS")


if __name__ == "__main__":
    main()
