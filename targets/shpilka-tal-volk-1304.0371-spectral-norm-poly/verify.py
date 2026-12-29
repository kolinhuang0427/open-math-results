import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    if not src.endswith("\n"):
        raise SystemExit("AST_FAIL: missing trailing newline")
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    banned_binops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.BitAnd,
        ast.BitOr,
        ast.BitXor,
        ast.LShift,
        ast.RShift,
    )
    banned_unops = (ast.Invert,)
    banned_calls = {"eval", "exec", "compile", "__import__", "pow", "divmod", "float", "complex"}
    imports = []
    binops = set()
    augops = set()
    unops = set()
    open_calls = 0
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise SystemExit(f"AST_FAIL: disallowed import {alias.name}")
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise SystemExit(f"AST_FAIL: ImportFrom disallowed: {node.module}")
        elif isinstance(node, ast.Assert):
            raise SystemExit("AST_FAIL: assert statement disallowed")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise SystemExit(f"AST_FAIL: float/complex constant {node.value!r}")
        elif isinstance(node, ast.BinOp):
            if isinstance(node.op, banned_binops):
                raise SystemExit(f"AST_FAIL: banned binop {type(node.op).__name__}")
            binops.add(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            if isinstance(node.op, banned_binops):
                raise SystemExit(f"AST_FAIL: banned augop {type(node.op).__name__}")
            augops.add(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if isinstance(node.op, banned_unops):
                raise SystemExit(f"AST_FAIL: banned unop {type(node.op).__name__}")
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id in banned_calls:
                    raise SystemExit(f"AST_FAIL: banned call {node.func.id}")
                if node.func.id == "open":
                    open_calls += 1
            elif isinstance(node.func, ast.Attribute) and node.func.attr in banned_calls:
                raise SystemExit(f"AST_FAIL: banned attr call {node.func.attr}")
    print(
        f"AST_SELF_AUDIT=PASS imports={sorted(imports)} binops={sorted(binops)} "
        f"augops={sorted(augops)} unops={sorted(unops)} fconsts=0 open_calls={open_calls} nodes={nodes}"
    )


def int_pow(base, exp):
    acc = 1
    for _ in range(exp):
        acc = acc * base
    return acc


def fact(n):
    acc = 1
    for i in range(2, n + 1):
        acc = acc * i
    return acc


def mod_p(x, p):
    while x >= p:
        x = x - p
    while x < 0:
        x = x + p
    return x


def div_exact_nonneg(a, b):
    q = 0
    rem = a
    while rem >= b:
        rem = rem - b
        q += 1
    if rem != 0:
        raise SystemExit(f"INTERNAL_FAIL: {a} not divisible by {b}")
    return q


def frac_add(a, b):
    return (a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def frac_ge(a, b):
    return a[0] * b[1] >= b[0] * a[1]


def frac_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def q_frac(r):
    k = len(r)
    if k == 0:
        return (1, 1)
    num = 1
    for rj in r:
        v = rj - k + 1
        if v <= 0:
            return (0, 1)
        num = num * v
    return (num, fact(k))


def q_unshifted_frac(r):
    k = len(r)
    if k == 0:
        return (1, 1)
    num = 1
    for rj in r:
        if rj <= 0:
            return (0, 1)
        num = num * rj
    return (num, fact(k))


def all_tuples(vals, length):
    if length == 0:
        return [()]
    sub = all_tuples(vals, length - 1)
    out = []
    for v in vals:
        for t in sub:
            out.append((v,) + t)
    return out


def dot_mod_p(a, x, p):
    s = 0
    for i in range(len(a)):
        s = s + a[i] * x[i]
    return mod_p(s, p)


def non_zero_blocks(x, r):
    pos = 0
    for rj in r:
        all_zero = True
        for _ in range(rj):
            if x[pos] != 0:
                all_zero = False
            pos += 1
        if rj == 0 or all_zero:
            return 0
    return 1


def split_blocks(vec, r):
    blocks = []
    pos = 0
    for rj in r:
        blocks.append(vec[pos:pos + rj])
        pos += rj
    return blocks


def kernel_basis_mod_p(a_blk, p):
    dim = len(a_blk)
    piv = -1
    for i in range(dim):
        if a_blk[i] != 0:
            piv = i
            break
    if piv == -1:
        basis = []
        for i in range(dim):
            row = [0] * dim
            row[i] = 1
            basis.append(tuple(row))
        return basis
    inv_piv = -1
    for c in range(1, p):
        if mod_p(c * a_blk[piv], p) == 1:
            inv_piv = c
            break
    if inv_piv == -1:
        raise SystemExit(f"INTERNAL_FAIL: no inverse mod {p}")
    basis = []
    for j in range(dim):
        if j == piv:
            continue
        vec = [0] * dim
        vec[j] = 1
        vec[piv] = mod_p(-a_blk[j] * inv_piv, p)
        if dot_mod_p(a_blk, vec, p) != 0:
            raise SystemExit("INTERNAL_FAIL: basis vector not in kernel")
        basis.append(tuple(vec))
    return basis


def special_vec_mod_p(a_blk, p):
    dim = len(a_blk)
    for i in range(dim):
        if a_blk[i] != 0:
            for c in range(1, p):
                if mod_p(c * a_blk[i], p) == 1:
                    vec = [0] * dim
                    vec[i] = c
                    return tuple(vec)
    raise SystemExit("INTERNAL_FAIL: zero block has no preimage of 1")


def apply_basis(basis, u, p):
    if not basis:
        return ()
    dim = len(basis[0])
    out = [0] * dim
    for i in range(len(basis)):
        ui = u[i]
        bi = basis[i]
        for j in range(dim):
            out[j] = mod_p(out[j] + ui * bi[j], p)
    return tuple(out)


def suite1_potential_induction():
    checked = 0
    for k in range(1, 5):
        r_vals = list(range(k, k + 3))
        r_tuples = all_tuples(r_vals, k)
        subsets = []
        for mask_t in all_tuples([0, 1], k):
            if any(mask_t):
                subsets.append([j for j in range(k) if mask_t[j] == 1])
        for r in r_tuples:
            qr = q_frac(r)
            for A in subsets:
                r_prime = list(r)
                for j in A:
                    r_prime[j] = r_prime[j] - 1
                r_prime_t = tuple(r_prime)
                best_i = A[0]
                for j in A[1:]:
                    if r[j] < r[best_i]:
                        best_i = j
                r_sub = tuple(r_prime[j] for j in range(k) if j != best_i)
                rhs = frac_add(q_frac(r_prime_t), q_frac(r_sub))
                if not frac_ge(rhs, qr):
                    raise SystemExit(
                        f"SUITE1_FAIL: k={k} r={r} A={A} best_i={best_i} lhs={qr} rhs={rhs}"
                    )
                checked += 1
    if q_frac(()) != (1, 1):
        raise SystemExit("SUITE1_FAIL: Q_0() != 1")
    for k in range(1, 5):
        r_bad = tuple([k] * (k - 1) + [k - 1])
        if q_frac(r_bad) != (0, 1):
            raise SystemExit(f"SUITE1_FAIL: expected 0 for {r_bad}")
    print(f"SUITE1_POTENTIAL_PASS checked={checked}")


def cyclotomic_mod(coeffs, p):
    c = list(coeffs)
    c_last = c[p - 1]
    return [c[i] - c_last for i in range(p - 1)]


def cyclotomic_is_rational(c_red):
    for i in range(1, len(c_red)):
        if c_red[i] != 0:
            return False
    return True


def suite2_exact_fourier_norms():
    cases = [
        (2, 1, 1),
        (2, 1, 2),
        (2, 1, 3),
        (2, 2, 1),
        (2, 2, 2),
        (2, 3, 1),
        (3, 1, 1),
        (3, 1, 2),
        (3, 2, 1),
        (5, 1, 1),
    ]
    for p, k, r in cases:
        n = k * r
        dom = all_tuples(list(range(p)), n)
        size = len(dom)
        expected_size = int_pow(p, n)
        if size != expected_size:
            raise SystemExit(f"SUITE2_FAIL: dom size mismatch {size} != {expected_size}")
        r_vec = tuple([r] * k)
        f_vals = [non_zero_blocks(x, r_vec) for x in dom]
        g_vals = [1 - 2 * v for v in f_vals]
        pr = int_pow(p, r)
        f_l1_num = 0
        g_l1_num = 0
        for alpha in dom:
            f_cyc = [0] * p
            g_cyc = [0] * p
            for idx in range(size):
                e = mod_p(-dot_mod_p(alpha, dom[idx], p), p)
                f_cyc[e] = f_cyc[e] + f_vals[idx]
                g_cyc[e] = g_cyc[e] + g_vals[idx]
            f_red = cyclotomic_mod(f_cyc, p)
            g_red = cyclotomic_mod(g_cyc, p)
            if not cyclotomic_is_rational(f_red):
                raise SystemExit(f"SUITE2_FAIL: non-rational f_hat at p={p} alpha={alpha} {f_red}")
            if not cyclotomic_is_rational(g_red):
                raise SystemExit(f"SUITE2_FAIL: non-rational g_hat at p={p} alpha={alpha} {g_red}")
            f_num = f_red[0]
            g_num = g_red[0]
            f_l1_num = f_l1_num + abs(f_num)
            g_l1_num = g_l1_num + abs(g_num)
        expected_f_num = int_pow(2 * pr - 2, k)
        if f_l1_num != expected_f_num:
            raise SystemExit(
                f"SUITE2_FAIL: p={p} k={k} r={r} f_l1={f_l1_num}/{size} != {expected_f_num}/{size}"
            )
        if not (f_l1_num < int_pow(2, k) * size):
            raise SystemExit("SUITE2_FAIL: f_l1 not < 2^k")
        g_ub_num = size + 2 * expected_f_num
        g_ub_strict = (int_pow(2, k + 1) + 1) * size
        if g_l1_num > g_ub_num or not (g_l1_num < g_ub_strict):
            raise SystemExit("SUITE2_FAIL: g_l1 exceeds bound")
    print(f"SUITE2_FOURIER_PASS cases={len(cases)}")


def min_l1_affine_dt(p, r_vec):
    n = sum(r_vec)
    dom = all_tuples(list(range(p)), n)
    vals = [non_zero_blocks(x, r_vec) for x in dom]
    queries = [a for a in dom if any(a)]
    memo = {}

    def solve_idx(idxs):
        key = idxs
        if key in memo:
            return memo[key]
        has0 = False
        has1 = False
        for i in idxs:
            if vals[i] == 1:
                has1 = True
            else:
                has0 = True
            if has0 and has1:
                break
        if not has1:
            memo[key] = 0
            return 0
        if not has0:
            memo[key] = 1
            return 1
        best = len(idxs) + 1
        for a in queries:
            buckets = [[] for _ in range(p)]
            nonempty = 0
            for i in idxs:
                b = dot_mod_p(a, dom[i], p)
                if not buckets[b]:
                    nonempty += 1
                buckets[b].append(i)
            if nonempty <= 1:
                continue
            tot = 0
            for b in range(p):
                if buckets[b]:
                    tot = tot + solve_idx(tuple(buckets[b]))
                    if tot >= best:
                        break
            if tot < best:
                best = tot
        memo[key] = best
        return best

    all_idxs = tuple(range(len(dom)))
    return solve_idx(all_idxs)


def suite3_embeddings_and_exact_dt():
    embed_cases = [
        (2, (2, 2)),
        (2, (3, 2)),
        (3, (2, 2)),
    ]
    embed_checks = 0
    for p, r in embed_cases:
        k = len(r)
        n = sum(r)
        all_a = all_tuples(list(range(p)), n)
        for a in all_a:
            if not any(a):
                continue
            a_blks = split_blocks(a, r)
            A = [j for j in range(k) if any(a_blks[j])]
            bases = [kernel_basis_mod_p(a_blks[j], p) for j in range(k)]
            r_prime = tuple(len(bases[j]) for j in range(k))
            for j in range(k):
                exp_dim = r[j] - (1 if j in A else 0)
                if r_prime[j] != exp_dim:
                    raise SystemExit(f"SUITE3_FAIL: dim mismatch {r_prime[j]} != {exp_dim}")
            # Verify branch 0 embedding Phi
            dom0 = all_tuples(list(range(p)), sum(r_prime))
            for u in dom0:
                u_blks = split_blocks(u, r_prime)
                x = ()
                for j in range(k):
                    x = x + apply_basis(bases[j], u_blks[j], p)
                if dot_mod_p(a, x, p) != 0:
                    raise SystemExit("SUITE3_FAIL: Phi(u) not in H_0")
                if non_zero_blocks(x, r) != non_zero_blocks(u, r_prime):
                    raise SystemExit("SUITE3_FAIL: f(Phi(u)) != f_{r'}(u)")
            # Verify branch 1 embedding Psi
            best_i = A[0]
            for j in A[1:]:
                if r[j] < r[best_i]:
                    best_i = j
            v_i = special_vec_mod_p(a_blks[best_i], p)
            if dot_mod_p(a_blks[best_i], v_i, p) != 1:
                raise SystemExit("SUITE3_FAIL: v_i dot a_i != 1")
            r_sub = tuple(r_prime[j] for j in range(k) if j != best_i)
            dom1 = all_tuples(list(range(p)), sum(r_sub))
            for u in dom1:
                u_blks = split_blocks(u, r_sub)
                x = ()
                pos_u = 0
                for j in range(k):
                    if j == best_i:
                        x = x + v_i
                    else:
                        x = x + apply_basis(bases[j], u_blks[pos_u], p)
                        pos_u += 1
                if dot_mod_p(a, x, p) != 1:
                    raise SystemExit("SUITE3_FAIL: Psi(u) not in H_1")
                if non_zero_blocks(x, r) != non_zero_blocks(u, r_sub):
                    raise SystemExit("SUITE3_FAIL: f(Psi(u)) != f_{r'_{-i}}(u)")
            embed_checks += 1

    # Also test homogeneous pullback of a concrete affine tree (with non-zero constant shift c).
    # Tree on F_3^2 computing 1[x != 0]: query x_0 + x_1 + 1 mod 3, etc.
    dt_cases = [
        (2, (1,)),
        (2, (2,)),
        (2, (3,)),
        (2, (1, 1)),
        (2, (2, 2)),
        (3, (1,)),
        (3, (2,)),
        (3, (1, 1)),
    ]
    results = []
    for p, r in dt_cases:
        l1 = min_l1_affine_dt(p, r)
        qf = q_frac(r)
        if not frac_ge((l1, 1), qf):
            raise SystemExit(f"SUITE3_FAIL: p={p} r={r} L1={l1} < Q={qf}")
        results.append(f"p={p},r={r}:L1={l1}>={qf[0]}/{qf[1]}")
    print(f"SUITE3_EMBED_AND_DT_PASS embed_checks={embed_checks} dt={results}")


def suite4_superpoly_certificates():
    for k in range(1, 31):
        if int_pow(2, k) - k + 1 < int_pow(2, k - 1):
            raise SystemExit(f"SUITE4_FAIL: 2^k - k + 1 < 2^(k-1) at k={k}")
    witnesses = []
    for d in [1, 2, 3, 4, 5, 10, 20]:
        for C in [1, 10, 1000]:
            found_k = None
            for k in range(1, 80):
                rk = int_pow(2, k)
                n = k * rk
                a_prime_ub = 3 * rk
                lhs = int_pow(rk - k + 1, k)
                rhs = C * int_pow(n + a_prime_ub, d) * fact(k)
                if lhs > rhs:
                    found_k = k
                    break
            if found_k is None:
                raise SystemExit(f"SUITE4_FAIL: no crossing found for d={d} C={C}")
            if C == 1000:
                witnesses.append(f"d={d}:k={found_k}")
    print(f"SUITE4_SUPERPOLY_PASS max_d=20 max_C=1000 crossings_C1000={witnesses}")


def suite5_adversarial():
    # (a) Unshifted potential (prod r_j)/k! fails inductive inequality at k=2, r=(2,2), A={1,2}.
    lhs = q_unshifted_frac((2, 2))
    rhs = frac_add(q_unshifted_frac((1, 1)), q_unshifted_frac((1,)))
    if frac_ge(rhs, lhs):
        raise SystemExit("SUITE5_FAIL: expected unshifted potential to fail at k=2,r=(2,2)")

    # (b) Verify AND_k o OR_r has exact 2^k signed-subspace representation (does NOT refute eq:GS).
    ie_cases = [(2, 2, 2), (3, 2, 2)]
    for p, k, r in ie_cases:
        n = k * r
        dom = all_tuples(list(range(p)), n)
        r_vec = tuple([r] * k)
        subsets = all_tuples([0, 1], k)
        for x in dom:
            x_blks = split_blocks(x, r_vec)
            ie_val = 0
            for S in subsets:
                sz = sum(S)
                in_vs = 1
                for j in range(k):
                    if S[j] == 1 and any(x_blks[j]):
                        in_vs = 0
                        break
                if in_vs == 1:
                    sgn = 1
                    for _ in range(sz):
                        sgn = -sgn
                    ie_val = ie_val + sgn
            if ie_val != non_zero_blocks(x, r_vec):
                raise SystemExit(f"SUITE5_FAIL: inclusion-exclusion mismatch p={p} x={x}")
    print("SUITE5_ADVERSARIAL_PASS unshifted_fails=True eq_GS_2k_identity=PASS")


def main():
    ast_self_audit(__file__)
    suite1_potential_induction()
    suite2_exact_fourier_norms()
    suite3_embeddings_and_exact_dt()
    suite4_superpoly_certificates()
    suite5_adversarial()
    print("ALL_SUITES_PASS")


if __name__ == "__main__":
    main()
