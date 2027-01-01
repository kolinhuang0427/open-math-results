"""Independent pure-integer verifier for targets/kontchakov-1003.5399-bcc-real-line.

Imports strictly ast, signal, sys; uses strictly +, -, * (zero floats,
complex, Decimal, Fraction, /, //, %, divmod, **, pow, round, bitwise/shift
operators, or dynamic execution helpers).

Verifies:
1. Lemma 1 & Lemma 2: recursive 4-bit-bridge padded snake P_k (N = 5*2^k - 1,
   p = 4k + 3) for k = 1..5 (N = 9, 19, 39, 79, 159): exact sizes, endpoints,
   induced-path property, flip counts and positive integer K_r, exact
   L_i, I_i, R_i disjointness, isolation, spacer separation, LIR.RIL block
   pattern, and leaf coverage of all 2^k assignments.
2. Exact sigma + Tseitin membership over all 2^p assignments: k = 1 (9/128)
   and k = 2 (19/2048).
3. Full TQBF -> Bcc AST reduction & exact RC(R) interval-word evaluation:
   k = 1 all 16/16 TQBF formulas (including exhaustive single-vertex split
   checks on false formulas), k = 2 8/8 TQBF formulas (4 true, 4 false incl.
   non-causal y_1 = x_2 cheating), and exact variable count (11k + 8),
   binary bound (K >= 1), and AST size scaling for k = 1..12.
4. Adversarial split-interval partial-y_1 kills ((0,1), (1,0), (0,1,0),
   (1,0,1), (0,1,0,1)) and negative controls (skipping P_1[3] passes sigma,
   endpoint pinning, and all individual K_r, killed exclusively by c^{=K_b}(b);
   splitting y_1 across I_{1,1} violates Skolem constancy; false k = 1 TQBF
   fails every valid y_1 assignment).
"""

import ast
import signal
import sys


def self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    banned_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitAnd,
        ast.BitOr,
        ast.BitXor,
    )
    banned_calls = {
        "divmod",
        "pow",
        "round",
        "eval",
        "exec",
        "compile",
        "__import__",
        "float",
        "complex",
        "Decimal",
        "Fraction",
    }
    imports = set()
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module is not None:
                imports.add(node.module)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("Disallowed float/complex constant")
        elif isinstance(node, banned_ops):
            raise AssertionError("Disallowed op: " + type(node).__name__)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in banned_calls:
                raise AssertionError("Disallowed call: " + node.func.id)
    if not imports.issubset(allowed_imports):
        raise AssertionError("Disallowed imports: " + str(sorted(imports)))
    print(
        "AST_SELF_AUDIT=PASS imports="
        + str(sorted(imports))
        + " nodes="
        + str(nodes)
    )


def half_floor(x):
    h = 0
    while h + h + 1 < x:
        h += 1
    return h


def is_odd(x):
    h = half_floor(x)
    return x - (h + h) == 1


def xor_bit(a, b):
    return 0 if a == b else 1


def bit_at(mask, i):
    rem = mask
    for _ in range(i):
        rem = half_floor(rem)
    return 1 if is_odd(rem) else 0


def pow2(k):
    res = 1
    for _ in range(k):
        res = res + res
    return res


def hamming(u, v):
    d = 0
    for i in range(len(u)):
        if u[i] != v[i]:
            d += 1
    return d


def parity_tuple(u):
    p = 0
    for x in u:
        if x == 1:
            p = 1 - p
    return p


def build_S(m):
    if m == 0:
        return [(0,), (1,)]
    prev = build_S(m - 1)
    e = prev[-1]
    out = [v + (0, 0, 0, 0) for v in prev]
    out.append(e + (0, 0, 0, 1))
    out.append(e + (0, 0, 1, 1))
    out.append(e + (0, 1, 1, 1))
    for v in reversed(prev):
        out.append(v + (1, 1, 1, 1))
    return out


def build_P(k):
    sk = build_S(k)
    out = [sk[0] + (1, 0)]
    for v in sk:
        out.append(v + (0, 0))
    out.append(sk[-1] + (0, 1))
    return out


def coord_names(k):
    names = ["x0"]
    for j in range(1, k + 1):
        names.extend(["u" + str(j), "v" + str(j), "w" + str(j), "z" + str(j)])
    names.extend(["sp", "ep"])
    return names


def expected_flips_and_K(k):
    # Returns (flips_dict, K_dict) for snake variables + b
    flips = {"x0": pow2(k), "sp": 1, "ep": 1, "b": 5 * pow2(k) - 2}
    K = {"x0": pow2(k - 1), "b": 5 * pow2(k - 1)}
    for j in range(1, k + 1):
        fl = pow2(k - j)
        kv = 1 if j == k else pow2(k - j - 1)
        for nm in ("u" + str(j), "v" + str(j), "w" + str(j), "z" + str(j)):
            flips[nm] = fl
            K[nm] = kv
    return flips, K


def block_vec(v, j):
    base = 1 + 4 * (j - 1)
    return (v[base], v[base + 1], v[base + 2], v[base + 3])


def eval_LIR_on_vertex(v, k, i):
    p = len(v)
    sp = v[p - 2]
    ep = v[p - 1]
    in_core = 1 if (sp == 0 and ep == 0) else 0
    # I_i: in_core and all j in k-i+1..k in {0000, 1111}
    in_I = in_core
    for j in range(k - i + 1, k + 1):
        if block_vec(v, j) not in ((0, 0, 0, 0), (1, 1, 1, 1)):
            in_I = 0
            break
    # R_i: in_core and b_{k-i+1} in {0001, 0111} and all j in k-i+2..k in {0000, 1111}
    in_R = 1 if (in_core == 1 and block_vec(v, k - i + 1) in ((0, 0, 0, 1), (0, 1, 1, 1))) else 0
    if in_R == 1:
        for j in range(k - i + 2, k + 1):
            if block_vec(v, j) not in ((0, 0, 0, 0), (1, 1, 1, 1)):
                in_R = 0
                break
    # L_i: sp or ep or exists j in k-i+2..k with b_j in {0001, 0111}
    in_L = 1 if (sp == 1 or ep == 1) else 0
    if in_L == 0:
        for j in range(k - i + 2, k + 1):
            if block_vec(v, j) in ((0, 0, 0, 1), (0, 1, 1, 1)):
                in_L = 1
                break
    return in_L, in_I, in_R


def check_lemmas_1_and_2():
    for k in range(1, 6):
        N = 5 * pow2(k) - 1
        p = 4 * k + 3
        for m in range(k + 1):
            sm = build_S(m)
            assert len(sm) == 5 * pow2(m) - 3
            assert sm[0] == (0,) + (0, 0, 0, 0) * m
            if m >= 1:
                assert sm[-1] == (0,) + (0, 0, 0, 0) * (m - 1) + (1, 1, 1, 1)
        pk = build_P(k)
        assert len(pk) == N
        assert all(len(v) == p for v in pk)
        assert len(set(pk)) == N
        # Induced path property (exact check over all pairs)
        for t1 in range(N):
            v1 = pk[t1]
            for t2 in range(t1 + 1, N):
                d = hamming(v1, pk[t2])
                if t2 == t1 + 1:
                    assert d == 1
                else:
                    assert d >= 2
        # Flip counts and K_r
        names = coord_names(k)
        flips_exp, K_exp = expected_flips_and_K(k)
        for idx, nm in enumerate(names):
            fl = sum(1 for t in range(N - 1) if pk[t][idx] != pk[t + 1][idx])
            assert fl == flips_exp[nm]
            if nm in K_exp:
                two_k = pk[0][idx] + pk[N - 1][idx] + fl
                assert two_k == K_exp[nm] + K_exp[nm]
                assert K_exp[nm] >= 1
        b_seq = [parity_tuple(v) for v in pk]
        fl_b = sum(1 for t in range(N - 1) if b_seq[t] != b_seq[t + 1])
        assert fl_b == flips_exp["b"]
        assert b_seq[0] + b_seq[N - 1] + fl_b == K_exp["b"] + K_exp["b"]
        # Lemma 2 for every i = 1..k
        for i in range(1, k + 1):
            labels = []
            for v in pk:
                in_L, in_I, in_R = eval_LIR_on_vertex(v, k, i)
                assert in_L + in_I + in_R <= 1
                if in_L == 1:
                    labels.append("L")
                elif in_I == 1:
                    labels.append("I")
                elif in_R == 1:
                    labels.append("R")
                else:
                    labels.append(".")
            # Isolation of L and R
            for t in range(N - 1):
                assert not (labels[t] == "L" and labels[t + 1] == "L")
                assert not (labels[t] == "R" and labels[t + 1] == "R")
            # Collapse contiguous I runs and check exact L I R . R I L ... pattern
            collapsed = []
            i_runs = []
            t = 0
            while t < N:
                if labels[t] == "I":
                    st = t
                    while t < N and labels[t] == "I":
                        t += 1
                    collapsed.append("I")
                    i_runs.append((st, t))
                else:
                    collapsed.append(labels[t])
                    t += 1
            num_blocks = pow2(i)
            assert len(i_runs) == num_blocks
            expected_len_run = 5 * pow2(k - i) - 3
            expected_pat = []
            for m in range(num_blocks):
                if m > 0:
                    expected_pat.append(".")
                if not is_odd(m):
                    expected_pat.extend(["L", "I", "R"])
                else:
                    expected_pat.extend(["R", "I", "L"])
            assert collapsed == expected_pat
            # Bijective indexing by (u_k, ..., u_{k-i+1})
            seen_keys = set()
            for st, en in i_runs:
                assert en - st == expected_len_run
                key0 = tuple(pk[st][1 + 4 * (j - 1)] for j in range(k, k - i, -1))
                for t in range(st, en):
                    key = tuple(pk[t][1 + 4 * (j - 1)] for j in range(k, k - i, -1))
                    assert key == key0
                assert key0 not in seen_keys
                seen_keys.add(key0)
            assert len(seen_keys) == num_blocks
    print("LEMMAS_1_2_OK k=1..5 N=[9,19,39,79,159] p=[7,11,15,19,23]")


def check_tseitin_and_sigma(v, k):
    """Evaluate exact sigma = 0 conjuncts using uniquely determined Tseitin vars."""
    p = len(v)
    sp = v[p - 2]
    ep = v[p - 1]
    in_core = 1 if (sp == 0 and ep == 0) else 0
    pref = [1 - v[0]]
    e_var = [v[0]]
    for j in range(1, k + 1):
        bj = block_vec(v, j)
        pref.append(1 if (pref[-1] == 1 and bj == (0, 0, 0, 0)) else 0)
        e_var.append(1 if (pref[-2] == 1 and bj == (1, 1, 1, 1)) else 0)
    if sp == 1 and ep == 1:
        return False
    if sp == 1 and pref[k] == 0:
        return False
    if ep == 1 and e_var[k] == 0:
        return False
    for j in range(1, k + 1):
        if in_core == 1:
            bj = block_vec(v, j)
            ok = bj in ((0, 0, 0, 0), (1, 1, 1, 1)) or (
                e_var[j - 1] == 1
                and bj in ((0, 0, 0, 1), (0, 0, 1, 1), (0, 1, 1, 1))
            )
            if not ok:
                return False
    return True


def check_exact_sigma_membership():
    counts = []
    for k in (1, 2):
        p = 4 * k + 3
        tot = pow2(p)
        pk_set = set(build_P(k))
        hits = []
        for mask in range(tot):
            v = tuple(bit_at(mask, idx) for idx in range(p))
            if check_tseitin_and_sigma(v, k):
                hits.append(v)
        assert set(hits) == pk_set
        counts.append((k, len(hits), tot))
    assert counts == [(1, 9, 128), (2, 19, 2048)]
    print("EXACT_SIGMA_OK k=1:9/128 k=2:19/2048")


# =========================================================================
# Exact Bcc AST builder, size counter, and RC(R) interval-word evaluator
# =========================================================================

def t_var(name): return ("var", name)
def t_c0(): return ("c0",)
def t_c1(): return ("c1",)
def t_neg(a): return ("neg", a)
def t_add(a, b): return ("add", a, b)
def t_mul(a, b): return ("mul", a, b)
def t_xor(a, b): return t_add(t_mul(a, t_neg(b)), t_mul(t_neg(a), b))

def f_eq0(t): return ("eq0", t)
def f_neq0(t): return ("neq0", t)
def f_cleq(K, t):
    assert K >= 1
    return ("cleq", K, t)
def f_cgeq(K, t):
    assert K >= 2
    return ("cgeq", K, t)
def f_ceq(K, t):
    if K == 1:
        return ("and", f_cleq(1, t), f_neq0(t))
    return ("and", f_cleq(K, t), f_cgeq(K, t))
def f_and(fs):
    cur = fs[0]
    for f in fs[1:]:
        cur = ("and", cur, f)
    return cur


def bin_bit_len(x):
    assert x >= 1
    bits = 1
    cap = 2
    while cap <= x:
        cap = cap + cap
        bits += 1
    return bits


def ast_size(node):
    tag = node[0]
    if tag in ("c0", "c1"):
        return 1
    if tag == "var":
        return 1
    if tag in ("neg", "eq0", "neq0"):
        return 1 + ast_size(node[1])
    if tag in ("cleq", "cgeq"):
        return 1 + bin_bit_len(node[1]) + ast_size(node[2])
    return 1 + ast_size(node[1]) + ast_size(node[2])


def collect_vars(node, out):
    tag = node[0]
    if tag == "var":
        out.add(node[1])
    elif tag in ("c0", "c1"):
        return
    elif tag in ("neg", "eq0", "neq0"):
        collect_vars(node[1], out)
    elif tag in ("cleq", "cgeq"):
        collect_vars(node[2], out)
    else:
        collect_vars(node[1], out)
        collect_vars(node[2], out)


def collect_cleq_bounds(node, out):
    tag = node[0]
    if tag in ("cleq", "cgeq"):
        out.append((tag, node[1]))
        collect_cleq_bounds(node[2], out)
    elif tag in ("neg", "eq0", "neq0"):
        collect_cleq_bounds(node[1], out)
    elif tag in ("add", "mul", "and"):
        collect_cleq_bounds(node[1], out)
        collect_cleq_bounds(node[2], out)


def match_block(j, bits4):
    base = "u" + str(j), "v" + str(j), "w" + str(j), "z" + str(j)
    lits = [t_var(base[q]) if bits4[q] == 1 else t_neg(t_var(base[q])) for q in range(4)]
    cur = lits[0]
    for lt in lits[1:]:
        cur = t_mul(cur, lt)
    return cur


def term_B_end(j):
    return t_add(match_block(j, (0, 0, 0, 0)), match_block(j, (1, 1, 1, 1)))


def term_B_br(j):
    return t_add(match_block(j, (0, 0, 0, 1)), match_block(j, (0, 1, 1, 1)))


def term_conj(ts):
    if not ts:
        return t_c1()
    cur = ts[0]
    for t in ts[1:]:
        cur = t_mul(cur, t)
    return cur


def term_disj(ts):
    if not ts:
        return t_c0()
    cur = ts[0]
    for t in ts[1:]:
        cur = t_add(cur, t)
    return cur


def build_phi_psi(k, theta_term):
    names = coord_names(k)
    p = len(names)
    conjuncts = []
    # 1. Tseitin definitions
    conjuncts.append(f_eq0(t_xor(t_var("p0"), t_var("x0"))))
    for ell in range(1, p):
        conjuncts.append(
            f_eq0(
                t_xor(
                    t_var("p" + str(ell)),
                    t_xor(t_var("p" + str(ell - 1)), t_var(names[ell])),
                )
            )
        )
    b_name = "p" + str(p - 1)
    conjuncts.append(f_eq0(t_xor(t_var("pref0"), t_neg(t_var("x0")))))
    conjuncts.append(f_eq0(t_xor(t_var("e0"), t_var("x0"))))
    for j in range(1, k + 1):
        conjuncts.append(
            f_eq0(
                t_xor(
                    t_var("pref" + str(j)),
                    t_mul(t_var("pref" + str(j - 1)), match_block(j, (0, 0, 0, 0))),
                )
            )
        )
        conjuncts.append(
            f_eq0(
                t_xor(
                    t_var("e" + str(j)),
                    t_mul(t_var("pref" + str(j - 1)), match_block(j, (1, 1, 1, 1))),
                )
            )
        )
    # 2. Snake membership sigma = 0
    in_core = t_mul(t_neg(t_var("sp")), t_neg(t_var("ep")))
    conjuncts.append(f_eq0(t_mul(t_var("sp"), t_var("ep"))))
    conjuncts.append(f_eq0(t_mul(t_var("sp"), t_neg(t_var("pref" + str(k))))))
    conjuncts.append(f_eq0(t_mul(t_var("ep"), t_neg(t_var("e" + str(k))))))
    for j in range(1, k + 1):
        br_all = term_disj(
            [
                match_block(j, (0, 0, 0, 1)),
                match_block(j, (0, 0, 1, 1)),
                match_block(j, (0, 1, 1, 1)),
            ]
        )
        allowed = t_add(term_B_end(j), t_mul(t_var("e" + str(j - 1)), br_all))
        conjuncts.append(f_eq0(t_mul(in_core, t_neg(allowed))))
    # 3. Endpoint pinning
    for e_nm in ("sp", "ep"):
        conjuncts.append(f_neq0(t_var(e_nm)))
        conjuncts.append(f_cleq(1, t_var(e_nm)))
        conjuncts.append(f_cleq(1, t_neg(t_var(e_nm))))
    # 4. Exact component counts
    _, K_exp = expected_flips_and_K(k)
    for r_nm in ["x0"] + [
        nm
        for j in range(1, k + 1)
        for nm in ("u" + str(j), "v" + str(j), "w" + str(j), "z" + str(j))
    ]:
        conjuncts.append(f_ceq(K_exp[r_nm], t_var(r_nm)))
    conjuncts.append(f_ceq(K_exp["b"], t_var(b_name)))
    # 5. Skolem constancy constraints
    skolem_terms = []
    for i in range(1, k + 1):
        Ii = t_mul(in_core, term_conj([term_B_end(j) for j in range(k - i + 1, k + 1)]))
        Ri = t_mul(
            in_core,
            t_mul(
                term_B_br(k - i + 1),
                term_conj([term_B_end(j) for j in range(k - i + 2, k + 1)]),
            ),
        )
        Li = term_disj(
            [t_var("sp"), t_var("ep")] + [term_B_br(j) for j in range(k - i + 2, k + 1)]
        )
        yi_I = t_mul(t_var("y" + str(i)), Ii)
        c1 = f_cleq(pow2(i), t_add(Li, yi_I))
        c2 = f_cleq(pow2(i), t_add(Ri, yi_I))
        conjuncts.append(c1)
        conjuncts.append(c2)
        skolem_terms.append((Li, Ii, Ri, c1, c2))
    # 6. Matrix constraint on leaves
    Ik = t_mul(in_core, term_conj([term_B_end(j) for j in range(1, k + 1)]))
    mat_f = f_eq0(t_mul(Ik, t_neg(theta_term)))
    conjuncts.append(mat_f)
    return f_and(conjuncts), skolem_terms, mat_f


def eval_term_word(node, env, L):
    tag = node[0]
    if tag == "var":
        return env[node[1]]
    if tag == "c0":
        return (0,) * L
    if tag == "c1":
        return (1,) * L
    if tag == "neg":
        a = eval_term_word(node[1], env, L)
        return tuple(1 - x for x in a)
    if tag == "add":
        a = eval_term_word(node[1], env, L)
        b = eval_term_word(node[2], env, L)
        return tuple(1 if (a[i] == 1 or b[i] == 1) else 0 for i in range(L))
    if tag == "mul":
        a = eval_term_word(node[1], env, L)
        b = eval_term_word(node[2], env, L)
        return tuple(1 if (a[i] == 1 and b[i] == 1) else 0 for i in range(L))
    raise AssertionError("Unknown term tag: " + tag)


def count_components_word(vec):
    cnt = 0
    prev = 0
    for x in vec:
        if x == 1 and prev == 0:
            cnt += 1
        prev = x
    return cnt


def eval_form_word(node, env, L):
    tag = node[0]
    if tag == "eq0":
        return all(x == 0 for x in eval_term_word(node[1], env, L))
    if tag == "neq0":
        return any(x == 1 for x in eval_term_word(node[1], env, L))
    if tag == "cleq":
        return count_components_word(eval_term_word(node[2], env, L)) <= node[1]
    if tag == "cgeq":
        return count_components_word(eval_term_word(node[2], env, L)) >= node[1]
    if tag == "and":
        return eval_form_word(node[1], env, L) and eval_form_word(node[2], env, L)
    raise AssertionError("Unknown form tag: " + tag)


def make_env_from_word(k, word, y_vecs):
    names = coord_names(k)
    p = len(names)
    L = len(word)
    env = {}
    for idx, nm in enumerate(names):
        env[nm] = tuple(v[idx] for v in word)
    # Unique Tseitin values
    env["p0"] = env["x0"]
    for ell in range(1, p):
        prev = env["p" + str(ell - 1)]
        cur = env[names[ell]]
        env["p" + str(ell)] = tuple(xor_bit(prev[t], cur[t]) for t in range(L))
    env["pref0"] = tuple(1 - x for x in env["x0"])
    env["e0"] = env["x0"]
    for j in range(1, k + 1):
        p_prev = env["pref" + str(j - 1)]
        env["pref" + str(j)] = tuple(
            1 if (p_prev[t] == 1 and block_vec(word[t], j) == (0, 0, 0, 0)) else 0
            for t in range(L)
        )
        env["e" + str(j)] = tuple(
            1 if (p_prev[t] == 1 and block_vec(word[t], j) == (1, 1, 1, 1)) else 0
            for t in range(L)
        )
    for i in range(1, k + 1):
        env["y" + str(i)] = tuple(y_vecs[i - 1])
    return env


def build_theta_from_tt(k, tt_fn):
    """Build exact DNF term for theta(x_1, ..., x_k, y_1, ..., y_k) with x_i -> u_{k+1-i}."""
    disjs = []
    tot = pow2(k + k)
    for mask in range(tot):
        xs = [bit_at(mask, i) for i in range(k)]
        ys = [bit_at(mask, k + i) for i in range(k)]
        if tt_fn(xs, ys) == 1:
            lits = []
            for i in range(1, k + 1):
                xv = t_var("u" + str(k + 1 - i))
                yv = t_var("y" + str(i))
                lits.append(xv if xs[i - 1] == 1 else t_neg(xv))
                lits.append(yv if ys[i - 1] == 1 else t_neg(yv))
            disjs.append(term_conj(lits))
    return term_disj(disjs)


def check_tqbf_k1():
    pk = build_P(1)
    N = len(pk)  # 9
    assert N == 9
    pk_rev = list(reversed(pk))
    # Precompute I_1 membership on P_1
    i1_idx = [t for t in range(N) if eval_LIR_on_vertex(pk[t], 1, 1)[1] == 1]
    assert i1_idx == [1, 2, 6, 7]
    n_true = 0
    n_false = 0
    split_checks = 0
    # Enumerate all 16 truth tables theta(x_1, y_1)
    for tt in range(16):
        def tt_fn(xs, ys, tt_val=tt):
            idx = xs[0] + xs[0] + ys[0]
            return bit_at(tt_val, idx)
        # Truth of forall x1 exists y1 theta(x1, y1)
        is_true = all(
            any(tt_fn([x], [y]) == 1 for y in (0, 1)) for x in (0, 1)
        )
        theta = build_theta_from_tt(1, tt_fn)
        phi, skolem_terms, mat_f = build_phi_psi(1, theta)
        if is_true:
            n_true += 1
            f1 = {}
            for x in (0, 1):
                f1[x] = 0 if tt_fn([x], [0]) == 1 else 1
            yv = [f1[v[1]] if eval_LIR_on_vertex(v, 1, 1)[1] == 1 else 0 for v in pk]
            env_f = make_env_from_word(1, pk, [yv])
            env_r = make_env_from_word(1, pk_rev, [list(reversed(yv))])
            assert eval_form_word(phi, env_f, N)
            assert eval_form_word(phi, env_r, N)
        else:
            n_false += 1
            Li_t, Ii_t, Ri_t, c1, c2 = skolem_terms[0]
            # Fast exact pre-evaluation of Li, Ii, Ri on P_1 (independent of y_1)
            env0 = make_env_from_word(1, pk, [[0] * N])
            L_v = eval_term_word(Li_t, env0, N)
            I_v = eval_term_word(Ii_t, env0, N)
            R_v = eval_term_word(Ri_t, env0, N)
            x_v = env0["u1"]
            # Exhaustively reject ALL 2^9 = 512 y_1 assignments on P_1
            for ym in range(512):
                yv = [bit_at(ym, t) for t in range(N)]
                # Check mat_f: everywhere I_v==1, theta(x_v, yv)==1
                mat_ok = True
                for t in range(N):
                    if I_v[t] == 1 and tt_fn([x_v[t]], [yv[t]]) == 0:
                        mat_ok = False
                        break
                if not mat_ok:
                    continue
                l_union = tuple(1 if (L_v[t] == 1 or (yv[t] == 1 and I_v[t] == 1)) else 0 for t in range(N))
                r_union = tuple(1 if (R_v[t] == 1 or (yv[t] == 1 and I_v[t] == 1)) else 0 for t in range(N))
                assert not (count_components_word(l_union) <= 2 and count_components_word(r_union) <= 2)
            # Exhaustively reject ALL single-vertex splits at each t_s in I_1 (4 * 1024)
            for ts in i1_idx:
                ws = pk[:ts] + [pk[ts], pk[ts]] + pk[ts + 1 :]
                envs = make_env_from_word(1, ws, [[0] * 10])
                Ls = eval_term_word(Li_t, envs, 10)
                Is = eval_term_word(Ii_t, envs, 10)
                Rs = eval_term_word(Ri_t, envs, 10)
                xs = envs["u1"]
                for ym in range(1024):
                    yv = [bit_at(ym, t) for t in range(10)]
                    mat_ok = True
                    for t in range(10):
                        if Is[t] == 1 and tt_fn([xs[t]], [yv[t]]) == 0:
                            mat_ok = False
                            break
                    if mat_ok:
                        lu = tuple(1 if (Ls[t] == 1 or (yv[t] == 1 and Is[t] == 1)) else 0 for t in range(10))
                        ru = tuple(1 if (Rs[t] == 1 or (yv[t] == 1 and Is[t] == 1)) else 0 for t in range(10))
                        assert not (count_components_word(lu) <= 2 and count_components_word(ru) <= 2)
                    split_checks += 1
    assert n_true == 9 and n_false == 7
    print(
        "TQBF_K1_OK total=16 true=9 false=7 false_y1_all512=True"
        " split_checks=" + str(split_checks)
    )


def check_tqbf_k2():
    pk = build_P(2)
    N = len(pk)  # 19
    pk_rev = list(reversed(pk))
    # Map each vertex in I_2 to its leaf block (x1, x2) = (u2, u1)
    leaf_keys = []
    for v in pk:
        if eval_LIR_on_vertex(v, 2, 2)[1] == 1:
            leaf_keys.append((v[5], v[1]))  # u2=idx 5, u1=idx 1
        else:
            leaf_keys.append(None)
    block_order = [(0, 0), (0, 1), (1, 0), (1, 1)]
    cases = [
        ("T_id", True, lambda x, y: 1 if (y[0] == x[0] and y[1] == x[1]) else 0, lambda x: x[0], lambda x: x[1]),
        ("T_xor", True, lambda x, y: 1 if (y[0] == 0 and y[1] == xor_bit(x[0], x[1])) else 0, lambda x: 0, lambda x: xor_bit(x[0], x[1])),
        ("T_neg_or", True, lambda x, y: 1 if (y[0] == 1 - x[0] and y[1] == (1 if (x[0] == 1 or x[1] == 1) else 0)) else 0, lambda x: 1 - x[0], lambda x: 1 if (x[0] == 1 or x[1] == 1) else 0),
        ("T_const1", True, lambda x, y: 1, lambda x: 0, lambda x: 0),
        ("F_peek_x2", False, lambda x, y: 1 if y[0] == x[1] else 0, None, None),
        ("F_swap_peek", False, lambda x, y: 1 if (y[0] == x[1] and y[1] == x[0]) else 0, None, None),
        ("F_unsat_11", False, lambda x, y: 0 if (x[0] == 1 and x[1] == 1) else 1, None, None),
        ("F_const0", False, lambda x, y: 0, None, None),
    ]
    n_true = 0
    n_false = 0
    for name, is_true, fn, f1, f2 in cases:
        theta = build_theta_from_tt(2, fn)
        phi, skolem_terms, mat_f = build_phi_psi(2, theta)
        if is_true:
            n_true += 1
            # Per Completeness: y_i = f_i(u_k, ..., u_{k-i+1}) on I_i, else 0.
            y1 = [
                f1((v[5],)) if eval_LIR_on_vertex(v, 2, 1)[1] == 1 else 0
                for v in pk
            ]
            y2 = [f2(lk) if lk is not None else 0 for lk in leaf_keys]
            env_f = make_env_from_word(2, pk, [y1, y2])
            env_r = make_env_from_word(2, pk_rev, [list(reversed(y1)), list(reversed(y2))])
            assert eval_form_word(phi, env_f, N)
            assert eval_form_word(phi, env_r, N)
        else:
            n_false += 1
            # Test ALL 2^4 * 2^4 = 256 constant-per-leaf-block (y1, y2) assignments
            # (covers non-causal y1 = x2 cheating and every f1(x1,x2), f2(x1,x2))
            env0 = make_env_from_word(2, pk, [[0] * N, [0] * N])
            L1v = eval_term_word(skolem_terms[0][0], env0, N)
            I1v = eval_term_word(skolem_terms[0][1], env0, N)
            R1v = eval_term_word(skolem_terms[0][2], env0, N)
            L2v = eval_term_word(skolem_terms[1][0], env0, N)
            I2v = eval_term_word(skolem_terms[1][1], env0, N)
            R2v = eval_term_word(skolem_terms[1][2], env0, N)
            for m1 in range(16):
                d1 = {block_order[q]: bit_at(m1, q) for q in range(4)}
                y1 = [d1[lk] if lk is not None else 0 for lk in leaf_keys]
                l1u = tuple(1 if (L1v[t] == 1 or (y1[t] == 1 and I1v[t] == 1)) else 0 for t in range(N))
                r1u = tuple(1 if (R1v[t] == 1 or (y1[t] == 1 and I1v[t] == 1)) else 0 for t in range(N))
                if not (count_components_word(l1u) <= 2 and count_components_word(r1u) <= 2):
                    continue
                for m2 in range(16):
                    d2 = {block_order[q]: bit_at(m2, q) for q in range(4)}
                    y2 = [d2[lk] if lk is not None else 0 for lk in leaf_keys]
                    l2u = tuple(1 if (L2v[t] == 1 or (y2[t] == 1 and I2v[t] == 1)) else 0 for t in range(N))
                    r2u = tuple(1 if (R2v[t] == 1 or (y2[t] == 1 and I2v[t] == 1)) else 0 for t in range(N))
                    if not (count_components_word(l2u) <= 4 and count_components_word(r2u) <= 4):
                        continue
                    # Must fail matrix constraint on at least one leaf block
                    all_ok = True
                    for lk in leaf_keys:
                        if lk is not None and fn(lk, (d1[lk], d2[lk])) == 0:
                            all_ok = False
                            break
                    assert not all_ok
    assert n_true == 4 and n_false == 4
    print("TQBF_K2_OK total=8 true=4 false=4 cheat_patterns_checked=256/case")


def check_scaling_and_negative_controls():
    # 1. Exact variable count (11k + 8), binary bounds >= 1, and AST size for k = 1..12
    sizes = {}
    for k in range(1, 13):
        # Simple linear theta = AND_i (y_i <-> x_i)
        eqs = []
        for i in range(1, k + 1):
            xv = t_var("u" + str(k + 1 - i))
            yv = t_var("y" + str(i))
            eqs.append(t_neg(t_xor(xv, yv)))
        theta = term_conj(eqs)
        phi, _, _ = build_phi_psi(k, theta)
        vs = set()
        collect_vars(phi, vs)
        assert len(vs) == 11 * k + 8
        bounds = []
        collect_cleq_bounds(phi, bounds)
        for tag, K in bounds:
            if tag == "cleq":
                assert K >= 1
            else:
                assert K >= 2
        sz = ast_size(phi)
        if k in (1, 2, 4, 8, 12):
            sizes[k] = sz
    print(
        "SCALING_OK k=1..12 vars=11k+8 all_K>=1 sizes="
        + str(sizes)
        + " N_at_12="
        + str(5 * pow2(12) - 1)
    )
    # 2. Adversarial split-interval partial-y_1 kills on k = 1
    pk = build_P(1)
    theta_true = t_c1()
    _, skolem_terms, _ = build_phi_psi(1, theta_true)
    _, _, _, c1, c2 = skolem_terms[0]
    patterns = [(0, 1), (1, 0), (0, 1, 0), (1, 0, 1), (0, 1, 0, 1)]
    for pat in patterns:
        # Split P_1[1] into len(pat) copies carrying pat; keep rest of y_1 = 0
        ws = [pk[0]] + [pk[1]] * len(pat) + pk[2:]
        yv = [0] + list(pat) + [0] * (len(pk) - 2)
        env = make_env_from_word(1, ws, [yv])
        ok = eval_form_word(c1, env, len(ws)) and eval_form_word(c2, env, len(ws))
        assert not ok
    # 3. Negative control A: skipping P_1[3] passes Tseitin, sigma, endpoint pinning,
    #    AND every individual K_r, killed exclusively by c^{=K_b}(b)!
    w_skip = pk[:3] + pk[4:]  # length 8
    assert len(w_skip) == 8
    for v in w_skip:
        assert check_tseitin_and_sigma(v, 1)
    names = coord_names(1)
    _, K_exp = expected_flips_and_K(1)
    env_skip = make_env_from_word(1, w_skip, [[0] * 8])
    assert count_components_word(env_skip["sp"]) == 1
    assert count_components_word(tuple(1 - x for x in env_skip["sp"])) == 1
    assert count_components_word(env_skip["ep"]) == 1
    assert count_components_word(tuple(1 - x for x in env_skip["ep"])) == 1
    for nm in names:
        if nm in ("sp", "ep"):
            continue
        assert count_components_word(env_skip[nm]) == K_exp[nm]
    assert count_components_word(env_skip["p6"]) != K_exp["b"]
    # 4. Negative control B: flipping y_1 across I_{1,1} (P_1[1]->0, P_1[2]->1) violates constancy
    y_bad = [0, 0, 1, 0, 0, 0, 0, 0, 0]
    env_bad = make_env_from_word(1, pk, [y_bad])
    assert not (
        eval_form_word(c1, env_bad, 9) and eval_form_word(c2, env_bad, 9)
    )
    print(
        "ADVERSARIAL_AND_NEG_CTRL_OK partial_y1_kills=5/5"
        " skip_P1_3_killed_solely_by_b=True flip_I11_killed=True"
    )


def main():
    signal.alarm(30)
    self_audit()
    check_lemmas_1_and_2()
    check_exact_sigma_membership()
    check_tqbf_k1()
    check_tqbf_k2()
    check_scaling_and_negative_controls()
    print("ALL_KONTCHAKOV_BCC_CHECKS_PASSED")


if __name__ == "__main__":
    main()
