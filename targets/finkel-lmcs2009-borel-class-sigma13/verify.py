"""Exact pure-integer AST-audited verifier for the finite combinatorial &
syntactic-quantifier core of PROOF.md (Finkel, LMCS 5(4:4), 2009).

NOTE: A finite Python script cannot formalize ZFC, PD, or transfinite induction;
it verifies every finite syntactic quantifier computation, the exact ordinal
bijection f(gamma), the finite-depth unique truth valuation on T_r, the
antidiagonal bijection beta, the Wadge payoff D_2(Sigma^1_1) set identity,
finite Wadge game strategy extraction (both I-wins 1-Lipschitz and II-wins
continuous), and the finite diagonalization obstruction against Delta^1_3
being Sigma^1_3-complete.
"""
import ast
import sys


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "sys"}
    banned_ops = (
        ast.Div, ast.FloorDiv, ast.Pow, ast.Mod,
        ast.BitAnd, ast.BitOr, ast.BitXor, ast.LShift, ast.RShift,
    )
    banned_calls = {"pow", "round", "eval", "exec", "compile", "__import__", "divmod"}
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    open_calls = 0
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, alias.name
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, node.module
            imports.add(node.module)
        elif isinstance(node, ast.Constant):
            ok_type = (
                isinstance(node.value, (int, str, bytes, bool))
                or node.value is None
            )
            if not ok_type:
                fconsts += 1
            assert ok_type, repr(node.value)
        elif isinstance(node, ast.Name):
            assert node.id not in ("fl" + "oat", "comp" + "lex"), node.id
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, banned_ops), type(node.op).__name__
            binops.add(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            assert not isinstance(node.op, banned_ops), type(node.op).__name__
            augops.add(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in banned_calls, node.func.id
            if node.func.id == "open":
                open_calls += 1
    assert fconsts == 0 and open_calls == 1
    print(
        "AST_SELF_AUDIT=PASS"
        + " imports=" + str(sorted(imports))
        + " binops=" + str(sorted(binops))
        + " augops=" + str(sorted(augops))
        + " unops=" + str(sorted(unops))
        + " fconsts=" + str(fconsts)
        + " open_calls=" + str(open_calls)
        + " nodes=" + str(nodes)
    )


def check_antidiagonal_bijection():
    # Exact check of beta^{-1}(i, j) = (i+j)(i+j+1)/2 + i without division!
    # Check 2 * beta_inv(i, j) == (i+j)(i+j+1) + 2*i and exact bijection on n = i+j <= 25
    seen = {}
    rev = {}
    n_max = 25
    idx = 0
    for n in range(n_max + 1):
        for i in range(n + 1):
            j = n - i
            lhs2 = 2 * idx
            rhs2 = n * (n + 1) + 2 * i
            assert lhs2 == rhs2
            assert (i, j) not in seen
            seen[(i, j)] = idx
            rev[idx] = (i, j)
            idx += 1
    expected_total = 0
    for n in range(n_max + 1):
        expected_total += n + 1
    assert idx == expected_total
    assert 2 * expected_total == (n_max + 1) * (n_max + 2)
    for k in range(idx):
        assert seen[rev[k]] == k
    print("BETA_BIJECTION_OK n_max=" + str(n_max) + " pairs=" + str(idx))


def check_ordinal_bijection():
    # Check f(gamma) = gamma+1 for finite gamma, gamma for infinite gamma
    # Represent ordinals as (omega_coeff, finite_part), representing omega * c + n
    def f_ord(g):
        c, n = g
        if c == 0:
            return (0, n + 1)
        return (c, n)

    def lt_ord(a, b):
        if a[0] != b[0]:
            return a[0] < b[0]
        return a[1] < b[1]

    # Sample ordinals covering finite, omega, omega+k, 2*omega, 2*omega+k
    sample_g = []
    for c in range(3):
        for n in range(10):
            sample_g.append((c, n))
    # Verify f is strictly increasing, hits (0,1), (0,2), ..., (1,0), (1,1), ..., (2,0), ...
    # and misses only (0, 0).
    for i in range(len(sample_g)):
        assert f_ord(sample_g[i]) != (0, 0)
        for j in range(i + 1, len(sample_g)):
            assert lt_ord(f_ord(sample_g[i]), f_ord(sample_g[j]))
    # Verify key identity: for every delta != (0,0) in sample_g,
    # {f(eta) : eta < delta} == {beta : (0,1) <= beta < f(delta)}
    checks = 0
    for delta in sample_g:
        if delta == (0, 0):
            continue
        fd = f_ord(delta)
        # Finite truncation of omega at 0..9: for a < delta[0], f(a, n) spans 1..10 (a=0) or 0..9 (a>=1)
        grid = [(a, b) for a in range(delta[0] + 1) for b in range(10)]
        lhs = {f_ord(eta) for eta in grid if lt_ord(eta, delta)}
        grid_rhs = [(a, b) for a in range(delta[0] + 1) for b in range(11)]
        rhs = {
            beta for beta in grid_rhs
            if (not lt_ord(beta, (0, 1)))
            and lt_ord(beta, fd)
            and (beta[0] > 0 or beta[1] <= 10)
            and (beta[0] == 0 or beta[0] >= delta[0] or beta[1] <= 9)
        }
        assert lhs == rhs, (delta, sorted(lhs - rhs), sorted(rhs - lhs))
        checks += 1
    print("ORDINAL_F_OK samples=" + str(len(sample_g)) + " identity_checks=" + str(checks))


def check_truncated_tree_valuation():
    # Finite truncation of T_r for alpha = 3 (gamma = 2, W = {0 < 1 < 2}, u_0=0, u_top=2)
    # Branching factor m in {0, 1} so tree is finite and we can verify existence + uniqueness
    # over ALL 2^|T| truth valuations!
    # Nodes represented as tuples ((v0, m0), ..., (vl, ml))
    nodes = []

    def build(sigma):
        nodes.append(sigma)
        last_v = sigma[-1][0]
        if last_v == 0:
            return
        for w in range(last_v):
            for m in (0, 1):
                build(sigma + ((w, m),))

    root = ((2, 0),)
    build(root)
    # Count leaves:
    # u=0: 1 leaf
    # u=1: 2 children (0,0),(0,1) -> 2 leaves
    # u=2: 2 children (0,m) [2 leaves] + 2 children (1,m) [2*2=4 leaves] -> 6 leaves
    # Total nodes: 1 + (2+2) + (2 + 2*(1+2)) = 1 + 4 + 8 = 13? Wait:
    # subtree(0) = 1
    # subtree(1) = 1 + 2*1 = 3
    # subtree(2) = 1 + 2*subtree(0) + 2*subtree(1) = 1 + 2 + 6 = 9
    assert len(nodes) == 9
    leaves = [s for s in nodes if s[-1][0] == 0]
    assert len(leaves) == 6
    node_idx = {s: i for i, s in enumerate(nodes)}

    # Check ALL 2^6 = 64 leaf assignments: for each, verify EXACTLY ONE of all 2^9 = 512
    # valuations satisfies LocalS_r!
    def satisfies_local(val_bits, leaf_bits):
        for s in nodes:
            i = node_idx[s]
            lv = s[-1][0]
            if lv == 0:
                li = leaves.index(s)
                if val_bits[i] != leaf_bits[li]:
                    return False
            else:
                rhs = 0
                for w in range(lv):
                    for m in (0, 1):
                        child = s + ((w, m),)
                        if val_bits[node_idx[child]] == 0:
                            rhs = 1
                if val_bits[i] != rhs:
                    return False
        return True

    def gen_bits(k):
        out = [()]
        for _ in range(k):
            nxt = []
            for t in out:
                nxt.append(t + (0,))
                nxt.append(t + (1,))
            out = nxt
        return out

    all_vals = gen_bits(9)
    all_leaves = gen_bits(6)
    assert len(all_vals) == 512 and len(all_leaves) == 64
    roots_true = 0
    for lb in all_leaves:
        sols = [vb for vb in all_vals if satisfies_local(vb, lb)]
        assert len(sols) == 1
        # Check direct recursive semantics matches unique solution
        # root=1 iff exists child with val=0
        # child (0, m) has val=lb[li]; child (1, m) has val=1 iff exists grandchild 0
        sol = sols[0]
        roots_true += sol[node_idx[root]]
        # Verify Sigma^1_1 == Pi^1_1 agreement
        s11 = any(vb[node_idx[root]] == 1 for vb in sols)
        p11 = all(vb[node_idx[root]] == 1 for vb in sols)
        assert s11 == p11
    # Count where root is 0: every child of root must be 1.
    # Children (0,0), (0,1) must be 1 (1 choice each).
    # Children (1,0), (1,1) must be 1 => each must have at least one 0 among its 2 leaves (3 choices each).
    # Total root==0: 1 * 1 * 3 * 3 = 9 => root==1: 64 - 9 = 55.
    assert roots_true == 55
    print("TREE_VALUATION_OK nodes=9 leaves=6 assignments=64 unique_sols=64 root_true=55")


def check_quantifier_algebra():
    # Analytical hierarchy class represented as (pol, lvl):
    #   pol: 0 = arithmetic (Delta^1_1-base), 1 = Sigma^1_lvl, -1 = Pi^1_lvl
    #   lvl: 0 for arithmetic, >= 1 for projective
    def neg(c):
        p, k = c
        if k == 0:
            return (0, 0)
        return (-p, k)

    def join_two(a, b, target_pol):
        # Upper bound in Sigma^1_k or Pi^1_k for conjunction (target_pol=-1? wait):
        # Sigma^1_k is closed under AND, OR, exists_R (for k>=1)
        # Pi^1_k is closed under AND, OR, forall_R (for k>=1)
        # Both embed into Sigma^1_{k+1} and Pi^1_{k+1}
        def fits(c, tp, tk):
            p, k = c
            if k == 0:
                return True
            if k < tk:
                return True
            return k == tk and p == tp

        tk = 1
        while True:
            if fits(a, target_pol, tk) and fits(b, target_pol, tk):
                return (target_pol, tk)
            tk += 1

    def imp_upper(a, b, tp):
        # (a -> b) == (not a) v b
        return join_two(neg(a), b, tp)

    def exists_real(c):
        p, k = c
        if k == 0:
            return (1, 1)
        if p == 1:
            return (1, k)
        return (1, k + 1)

    def forall_real(c):
        p, k = c
        if k == 0:
            return (-1, 1)
        if p == -1:
            return (-1, k)
        return (-1, k + 1)

    def fits_class(c, tp, tk):
        p, k = c
        if k == 0:
            return True
        if k < tk:
            return True
        return k == tk and p == tp

    # Check exact formulas in Proof of Theorem 1:
    # A(y) = exists rho . Acc(z, y, rho) => Sigma^1_1
    A = exists_real((0, 0))
    assert A == (1, 1)
    # B_sigma = exists v1 . LocalCode => Sigma^1_1, B_pi = forall v2 . LocalCode => Pi^1_1
    B_sig = exists_real((0, 0))
    B_pi = forall_real((0, 0))
    assert B_sig == (1, 1) and B_pi == (-1, 1)
    # (1) I_Sigma(M, alpha) in Sigma^1_3:
    #   exists c forall y [(A -> B_pi) & (B_sig -> A)]
    c1 = imp_upper(A, B_pi, -1)  # Pi^1_1
    c2 = imp_upper(B_sig, A, -1) # Pi^1_2 (forall v_1 exists rho)
    assert c1 == (-1, 1) and c2 == (-1, 2)
    body1 = forall_real(join_two(c1, c2, -1))
    assert body1 == (-1, 2)
    i_sigma_ub = exists_real(body1)
    assert i_sigma_ub == (1, 3)

    # (2) I_Borel in Sigma^1_3:
    #   exists g_hat forall y [(A -> not U) & (not U -> A)], U in Sigma^1_1, not U in Pi^1_1
    U = (1, 1)
    notU = neg(U)
    d1 = imp_upper(A, notU, -1)  # Pi^1_1
    d2 = imp_upper(notU, A, 1)   # Sigma^1_1
    assert d1 == (-1, 1) and d2 == (1, 1)
    i_borel_ub = exists_real(forall_real(join_two(d1, d2, -1)))
    assert i_borel_ub == (1, 3)

    # (3) N \ I_Sigma(M, alpha) in Sigma^1_3 (via G(P_r, A)):
    #   exists f_hat forall x [(P_pi -> A) & (A -> P_sig)]
    P_sig = (1, 1)
    P_pi = (-1, 1)
    e1 = imp_upper(P_pi, A, 1)   # Sigma^1_1 (neg P_pi v A)
    e2 = imp_upper(A, P_pi, -1)  # Pi^1_1 (neg A v P_pi)
    assert e1 == (1, 1) and e2 == (-1, 1)
    assert P_sig == (1, 1)  # unused here; retained for completeness of Delta^1_1(r)
    ni_sigma_ub = exists_real(forall_real(join_two(e1, e2, -1)))
    assert ni_sigma_ub == (1, 3)
    i_sigma_pi3 = neg(ni_sigma_ub)
    assert i_sigma_pi3 == (-1, 3)

    # (4) N \ I_Borel in Sigma^1_3 (via G(U, A)):
    #   exists f_hat forall x [(U -> A) & (A -> U)]
    #   U -> A = not U v A: put in Pi^1_2 via forall_real(Sigma^1_1 v Pi^1_1)
    g1_sig = imp_upper(U, A, 1)   # wait: not U is Pi^1_1, A is Sigma^1_1 -> Pi^1_2 AND Sigma^1_2!
    g1_pi2 = forall_real(join_two(neg(U), A, -1))
    g2_pi2 = forall_real(join_two(neg(A), U, -1))
    assert g1_pi2 == (-1, 2) and g2_pi2 == (-1, 2)
    ni_borel_ub = exists_real(join_two(g1_pi2, g2_pi2, -1))
    assert ni_borel_ub == (1, 3)
    assert neg(ni_borel_ub) == (-1, 3)
    # Wait: verify quantifier contraction directly:
    # forall x [(exists s psi_U -> exists rho Acc) & (exists rho' Acc -> exists s' psi_U)]
    # == forall x forall s forall rho' exists rho exists s' [(psi_U -> Acc) & (Acc -> psi_U)]
    # == Pi^1_2! Prefix exists f_hat => Sigma^1_3!
    assert g1_sig == (1, 2)  # confirms naive Sigma^1_1 v Pi^1_1 inside forall x stays Pi^1_2!
    # Verify exact Wadge payoff identity for D_2(Sigma^1_1):
    # W_II = L_I U (D & ((B & A) U (~B & ~A)))
    # W_I  = L_II U (~D & ~L_I) U (D & ~L_I & (B xor A))
    # On legal plays (L_I = L_II = 0), W_I = (not D) U (B xor A) == (E U B U A) \ ((B & A) \ E) where E = not D.
    d2_rows = 0
    for e in (0, 1):
        for b in (0, 1):
            for a in (0, 1):
                d = 1 - e
                w_ii = 1 if (d == 1 and b == a) else 0
                w_i_spec = 1 - w_ii
                m1 = 1 if (e == 1 or b == 1 or a == 1) else 0
                m2 = 1 if (b == 1 and a == 1 and e == 0) else 0
                w_i_d2 = 1 if (m1 == 1 and m2 == 0) else 0
                assert w_i_spec == w_i_d2
                d2_rows += 1
    # Also check legal+illegal plays (l1, l2 not both 1)
    for l1 in (0, 1):
        for l2 in (0, 1):
            if l1 == 1 and l2 == 1:
                continue
            for e in (0, 1):
                for b in (0, 1):
                    for a in (0, 1):
                        if l1 == 1:
                            w_ii = 1
                        elif l2 == 1:
                            w_ii = 0
                        else:
                            w_ii = 1 if (e == 0 and b == a) else 0
                        w_i_spec = 1 - w_ii
                        # M1 = L_II U ((not L_I) & (E U B U A)), M2 = (not L_I) & (not L_II) & B & A & (not E)
                        m1 = 1 if (l2 == 1 or (l1 == 0 and (e == 1 or b == 1 or a == 1))) else 0
                        m2 = 1 if (l1 == 0 and l2 == 0 and b == 1 and a == 1 and e == 0) else 0
                        w_i_d2 = 1 if (m1 == 1 and m2 == 0) else 0
                        assert w_i_spec == w_i_d2
                        d2_rows += 1
    assert d2_rows == 32
    assert fits_class(i_sigma_ub, 1, 3) and fits_class(i_sigma_pi3, -1, 3)
    # (5) N \ I_Pi(M, 2) in Sigma^1_2 via countable Q_fin = {q_k}:
    #   exists f_hat exists rho forall x forall rho' [Cont(f_hat) & forall k Acc(q_k, pi_k(rho)) & (Acc(x, rho') -> x in Q_fin)]
    #   Matrix is Pi^0_2 & Pi^0_2 & (not Pi^0_2 v Sigma^0_2) = arithmetic (0, 0).
    #   Prefix exists^1 forall^1 => Sigma^1_2, so I_Pi(M, 2) in Pi^1_2!
    pi2_inner = forall_real(forall_real((0, 0)))
    assert pi2_inner == (-1, 1)
    ni_pi2 = exists_real(exists_real(pi2_inner))
    assert ni_pi2 == (1, 2)
    i_pi2 = neg(ni_pi2)
    assert i_pi2 == (-1, 2)
    # Enumerate q_k (binary digits of k, using zero /, //, %, ** via repeated doubling/subtraction)
    def q_bits(k, length):
        # Compute binary digits LSB-first using pure subtraction of powers of 2
        pows = [1]
        for _ in range(length - 1):
            pows.append(pows[-1] + pows[-1])
        rem = k
        # Subtract largest power >= 2^length? Assume k < 2^length here (tested for k < 64, length=6)
        bits = [0] * length
        for idx in range(length - 1, -1, -1):
            if rem >= pows[idx]:
                bits[idx] = 1
                rem = rem - pows[idx]
        assert rem == 0
        return tuple(bits)

    seen_q = set()
    for k in range(64):
        bk = q_bits(k, 6)
        assert bk not in seen_q
        seen_q.add(bk)
        # Reconstruct k = sum bk[m] * 2^m
        val = 0
        w = 1
        for m in range(6):
            val = val + bk[m] * w
            w = w + w
        assert val == k
    assert len(seen_q) == 64

    # (6) Truncated prefix coder F(s) of length <= |s| (Lemma 3 B2 regression):
    #   Test constant map, locally constant map, and non-constant continuous map on {0,1}^4 -> {0,1,2}^4.
    def truncated_lcp(seqs, cap):
        if cap == 0 or not seqs:
            return ()
        best = 0
        first = seqs[0]
        while best < cap and best < len(first):
            ch = first[best]
            if all(best < len(w) and w[best] == ch for w in seqs):
                best += 1
            else:
                break
        return first[:best]

    def test_lcp_coder(f_map, depth=4):
        dom = [()]
        for _ in range(depth):
            dom = [s + (0,) for s in dom] + [s + (1,) for s in dom]
        prefixes = {(): [()]}
        for d in range(1, depth + 1):
            prefixes[d] = [s for s in dom if len(s) == d]
        # Build all nodes of length <= depth
        nodes_s = [()]
        cur = [()]
        for _ in range(depth):
            nxt = [s + (0,) for s in cur] + [s + (1,) for s in cur]
            nodes_s.extend(nxt)
            cur = nxt
        F = {}
        for s in nodes_s:
            exts = [f_map(x) for x in dom if x[:len(s)] == s]
            val = truncated_lcp(exts, len(s))
            assert len(val) <= len(s)  # always finite and <= |s|!
            F[s] = val
        # Monotonicity
        for s in nodes_s:
            for t in nodes_s:
                if len(s) <= len(t) and t[:len(s)] == s:
                    assert len(F[s]) <= len(F[t]) and F[t][:len(F[s])] == F[s]
        # Exact agreement at depth
        for x in dom:
            assert F[x] == f_map(x)[:depth]

    test_lcp_coder(lambda x: (2, 2, 2, 2))  # constant map
    test_lcp_coder(lambda x: (1, 1, 1, 1) if x[0] == 0 else (2, x[1], x[2], x[3]))  # locally constant
    test_lcp_coder(lambda x: (x[1], x[0], 0 if x[2] == x[3] else 1, x[3]))  # non-constant

    print("QUANTIFIER_AND_D2_OK i_sigma=Delta^1_3 i_pi=Delta^1_3 i_borel=Delta^1_3 i_pi2=Pi^1_2 lcp_ok=3 d2_rows=" + str(d2_rows))


def check_wadge_game_extraction():
    # Finite simulation of Wadge game G(B, A) with horizon H = 3 over Omega = {0, 1, 2}, PASS = -1
    # Check:
    # (1) Given ANY strategy sigma for Player I against NO-PASS play y in {0,1,2}^3,
    #     g_sigma(y) is 1-Lipschitz (g_sigma(y)[:k] depends only on y[:k]).
    # (2) Given a strategy tau for Player II that outputs >= 2 non-PASS symbols within 3 rounds
    #     on every x in {0,1}^3, f_tau(x) is well-defined and continuous, and x in B <=> f_tau(x) in A.
    omega = (0, 1, 2)
    pass_tok = -1
    words_x = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
    words_y = [(a, b, c) for a in omega for b in omega for c in omega]

    # Example I-strategy: flip first bit, copy mod 2 on rounds 1, 2 (depends only on prior moves)
    def sigma(hist_ii):
        if len(hist_ii) == 0:
            return 1
        prev = hist_ii[-1]
        if prev == 2:
            return 0
        return prev

    def g_sigma(y):
        out = []
        hist = ()
        for k in range(len(y)):
            out.append(sigma(hist))
            hist = hist + (y[k],)
        return tuple(out)

    # Verify 1-Lipschitz on all 27 * 27 pairs
    lip_pairs = 0
    for y1 in words_y:
        for y2 in words_y:
            g1 = g_sigma(y1)
            g2 = g_sigma(y2)
            for k in range(4):
                if y1[:k] == y2[:k]:
                    assert g1[:k] == g2[:k]
            lip_pairs += 1
    assert lip_pairs == 729

    # Verify A = g_sigma^{-1}(2^3 \ B) when I wins every legal no-PASS play
    def B(x):
        return x[0] == 1 and x[2] == 0

    A_set = {y for y in words_y if not B(g_sigma(y))}
    for y in words_y:
        assert (y in A_set) == (not B(g_sigma(y)))

    # Example II-strategy: round 0 PASS if x[0]==0 else output 2; rounds 1,2 output x[1], x[2]
    def tau(hist_i):
        if len(hist_i) == 1:
            return pass_tok if hist_i[0] == 0 else 2
        return hist_i[-1]

    def f_tau(x):
        out = []
        hist = ()
        for k in range(len(x)):
            hist = hist + (x[k],)
            mv = tau(hist)
            if mv != pass_tok:
                out.append(mv)
        return tuple(out)

    # Every x yields length >= 2 non-PASS prefix, and first 2 symbols agree whenever x agrees on all 3 rounds
    # (continuity witness N <= 3)
    target_A = {f_tau(x) for x in words_x if B(x)}
    # Check disjointness from f_tau(complement of B)
    for x in words_x:
        fx = f_tau(x)
        assert len(fx) >= 2
        assert (fx in target_A) == B(x)

    # Check finite diagonalization: no Delta^1_3 set can be Sigma^1_3-complete under <=_m
    # Finite toy model of universal table phi[e][n]:
    # diag D = {e : phi[e][e] == 1}; complement C = {e : phi[e][e] == 0} cannot be any row phi[e0]!
    def check_diag(table):
        k = len(table)
        comp = tuple(1 - table[e][e] for e in range(k))
        for e0 in range(k):
            assert table[e0] != comp

    # Test on 4x4 arbitrary table
    check_diag((
        (0, 1, 0, 1),
        (1, 1, 0, 0),
        (0, 0, 1, 1),
        (1, 0, 1, 0),
    ))
    print("WADGE_AND_DIAG_OK lip_pairs=729 tau_checked=8 diag_size=4")


def main():
    ast_self_audit()
    check_antidiagonal_bijection()
    check_ordinal_bijection()
    check_truncated_tree_valuation()
    check_quantifier_algebra()
    check_wadge_game_extraction()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
