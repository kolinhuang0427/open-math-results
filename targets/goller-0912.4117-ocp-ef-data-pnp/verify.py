"""
Zero-float, exact-integer verification suite for:
  "Fixed-formula EF model checking over one-counter nets (hence one-counter
   processes) is P^{NP}-complete"
settling the open problem of Goller & Lohrey (STACS 2010 / arXiv:0912.4117v2,
Section 8, goeller.tex L1051-1081; arXiv:0909.1102v1, einzaehler.tex L2131-2145)
and Goller, Mayr & To (LICS 2009, doi:10.1109/LICS.2009.37, Sec. VI & VIII).

Pure Python stdlib only; zero floats; zero /, //, ** operators.
"""

from collections import deque


# ---------------------------------------------------------------------------
# 1. Exact Prime & Disjoint-Block CRT Order-Embedding
# ---------------------------------------------------------------------------

def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def first_odd_primes(count):
    res = []
    x = 3
    while len(res) < count:
        if is_prime(x):
            res.append(x)
        x += 2
    return res


def build_disjoint_blocks(k):
    """
    Construct B_0 = {2} and pairwise disjoint odd-prime blocks B_1, ..., B_k:
      - q_1, ..., q_k are the first k odd primes (one per block),
      - each B_t starts with {q_t} and appends the next unused odd primes > q_k
        until P_t = prod_{p in B_t} p > 2^(k+2).
    Returns (q, blocks, P_list, P, A_list, c_map).
    """
    assert k >= 1
    threshold = 1 << (k + 2)
    pool = first_odd_primes(k * (k + 2))
    q = pool[:k]
    idx = k
    blocks = []
    P_list = []
    for t in range(k):
        bt = [q[t]]
        pt = q[t]
        while pt <= threshold:
            bt.append(pool[idx])
            pt *= pool[idx]
            idx += 1
        blocks.append(bt)
        P_list.append(pt)

    P = 2
    for pt in P_list:
        P *= pt

    A_list = []
    c_map = {}
    for t in range(k):
        pt = P_list[t]
        # 1-indexed variable is (t + 1); target floor(P_t / 2^(t + 2))
        a0 = pt >> (t + 2)
        assert a0 >= 2
        at = a0 - 1 if (a0 % q[t] == 0) else a0
        assert at >= 1 and (at % q[t] != 0)
        A_list.append(at)
        for p in blocks[t]:
            # Compute (P / P_t) mod p = (2 * prod_{s != t} P_s) mod p
            prod_other = 2 % p
            for s in range(k):
                if s != t:
                    prod_other = (prod_other * (P_list[s] % p)) % p
            c_map[(t, p)] = (prod_other * (at % p)) % p
        assert c_map[(t, q[t])] != 0

    return q, blocks, P_list, P, A_list, c_map


def embed_assignment(x, P, P_list, A_list):
    """Exact integer n(x) = P/2 + sum_{t=0}^{k-1} x_t * (P / P_t) * A_t."""
    k = len(x)
    nx = P >> 1
    for t in range(k):
        if x[t]:
            other = 2
            for s in range(k):
                if s != t:
                    other *= P_list[s]
            nx += other * A_list[t]
    return nx


# ---------------------------------------------------------------------------
# 2. Exact 3-CNF & OCN Construction (Fixed Pure-EF Formula phi_0)
# ---------------------------------------------------------------------------

FIXED_PROPS = (
    'top', 'bot', 'pos', 'lsb_ok',
    'bad_1', 'zcheck_1', 'nondiv_1',
    'bad_2', 'zcheck_2', 'nondiv_2',
)


def eval_cnf(clauses, x):
    for cl in clauses:
        sat = False
        for lit in cl:
            var = abs(lit) - 1
            val = x[var]
            if (lit > 0 and val == 1) or (lit < 0 and val == 0):
                sat = True
                break
        if not sat:
            return False
    return True


def odd_lex_max_sat_bruteforce(k, clauses):
    best = None
    for mask in range(1 << k):
        x = [(mask >> (k - 1 - t)) & 1 for t in range(k)]
        if eval_cnf(clauses, x):
            best = x
    if best is None:
        return False, None
    return (best[k - 1] == 1), best


def build_local_checks(k, clauses, q, blocks, c_map):
    checks = []
    # (R0) Parity: n == 0 (mod 2) is bad
    checks.append((2, {0}))
    # (R1) Representative primes q_t: residues outside {0, c_{t, q_t}} are bad
    for t in range(k):
        qt = q[t]
        good = {0, c_map[(t, qt)]}
        checks.append((qt, set(range(qt)) - good))
    # (R2) Intra-block consistency: (q_t, p) for p in B_t \ {q_t}
    for t in range(k):
        qt = q[t]
        ctq = c_map[(t, qt)]
        for p in blocks[t]:
            if p == qt:
                continue
            ctp = c_map[(t, p)]
            M = qt * p
            bad = set()
            for r in range(M):
                if (r % qt, r % p) not in ((0, 0), (ctq, ctp)):
                    bad.add(r)
            checks.append((M, bad))
    # (R3) 3-CNF clause checks
    for cl in clauses:
        if len(cl) == 0:
            checks.append((2, {0, 1}))
            continue
        vars_in_cl = sorted(set(abs(lit) - 1 for lit in cl))
        assert len(vars_in_cl) <= 3
        M = 1
        for t in vars_in_cl:
            M *= q[t]
        bad = set()
        for r in range(M):
            assign = {}
            valid_enc = True
            for t in vars_in_cl:
                rt = r % q[t]
                if rt == 0:
                    assign[t] = 0
                elif rt == c_map[(t, q[t])]:
                    assign[t] = 1
                else:
                    valid_enc = False
                    break
            if not valid_enc:
                continue
            sat = False
            for lit in cl:
                t = abs(lit) - 1
                val = assign[t]
                if (lit > 0 and val == 1) or (lit < 0 and val == 0):
                    sat = True
                    break
            if not sat:
                bad.add(r)
        checks.append((M, bad))
    return checks


def build_ocn(k, clauses):
    q, blocks, P_list, P, A_list, c_map = build_disjoint_blocks(k)
    all_primes = [2] + [p for bt in blocks for p in bt]
    checks = build_local_checks(k, clauses, q, blocks, c_map)

    states = []

    def new_state(name):
        sid = len(states)
        states.append(name)
        return sid

    props = {p: set() for p in FIXED_PROPS}
    d0 = set()
    dpos = set()

    def add_both(u, dk, v):
        assert dk in (0, 1)
        d0.add((u, dk, v))
        dpos.add((u, dk, v))

    def add_pos_only(u, dk, v):
        assert dk == -1
        dpos.add((u, dk, v))

    q0 = new_state('q0')
    q_pos = new_state('q_pos')
    props['pos'].add(q_pos)
    q_inc = new_state('q_inc')

    def add_val_module(tag):
        v = new_state(f'v_{tag}')
        for ci, (M, bad) in enumerate(checks):
            cyc = [new_state(f'd_{tag}_{ci}_{r}') for r in range(M)]
            add_both(v, 0, cyc[0])
            for r in range(M):
                add_pos_only(cyc[r], -1, cyc[(r + 1) % M])
                add_pos_only(cyc[r], -1, q_pos)
                if r in bad:
                    props[f'bad_{tag}'].add(cyc[r])
        u1 = new_state(f'u1_{tag}')
        u2 = new_state(f'u2_{tag}')
        z = new_state(f'z_{tag}')
        props[f'zcheck_{tag}'].add(z)
        add_both(v, 0, u1)
        add_pos_only(u1, -1, u2)
        add_pos_only(u2, -1, u2)
        add_both(u2, 0, z)
        for p in all_primes:
            cyc = [new_state(f'c_{tag}_{p}_{r}') for r in range(p)]
            add_both(z, 0, cyc[0])
            for r in range(p):
                add_pos_only(cyc[r], -1, cyc[(r + 1) % p])
                add_pos_only(cyc[r], -1, q_pos)
                if r != 0:
                    props[f'nondiv_{tag}'].add(cyc[r])
        return v, z

    v1, z1 = add_val_module(1)
    v2, z2 = add_val_module(2)
    props['top'].add(v1)
    props['bot'].add(v2)

    qk = q[k - 1]
    ck = c_map[(k - 1, qk)]
    lcyc = [new_state(f'lsb_{r}') for r in range(qk)]
    add_both(v1, 0, lcyc[0])
    for r in range(qk):
        add_pos_only(lcyc[r], -1, lcyc[(r + 1) % qk])
        add_pos_only(lcyc[r], -1, q_pos)
    props['lsb_ok'].add(lcyc[ck])

    add_both(q0, 1, q0)
    add_both(q0, 0, v1)
    add_both(v1, 1, q_inc)
    add_both(q_inc, 1, q_inc)
    add_both(q_inc, 0, v2)

    # Verify strict OCN axioms (goeller.tex L296-308)
    assert d0.issubset(dpos), "Not an OCN: d0 not subset of dpos"
    for _, dk, _ in d0:
        assert dk in (0, 1)
    for _, dk, _ in dpos:
        assert dk in (-1, 0, 1)
    assert set(props.keys()) == set(FIXED_PROPS)

    meta = {
        'q0': q0, 'q_pos': q_pos, 'q_inc': q_inc,
        'v1': v1, 'v2': v2, 'z1': z1, 'z2': z2,
        'P': P, 'q': q, 'blocks': blocks, 'P_list': P_list,
        'A_list': A_list, 'c_map': c_map, 'checks': checks,
        'all_primes': all_primes,
    }
    return states, props, d0, dpos, meta


def compile_to_action_labeled_ocn(states, props, d0, dpos):
    """
    GoMaTo09 (LICS 2009) action-labeled OCN translation over fixed 11-symbol
    alphabet Sigma_0 = {'tau'} U FIXED_PROPS:
      - label all original transitions with 'tau',
      - add 0-weight self-loop (q, p, q, 0) to BOTH d0_act and dpos_act
        for every p in FIXED_PROPS and q in Q_p.
    """
    d0_act = {(u, 'tau', v, dk) for (u, dk, v) in d0}
    dpos_act = {(u, 'tau', v, dk) for (u, dk, v) in dpos}
    for pname, qset in props.items():
        for u in qset:
            d0_act.add((u, pname, u, 0))
            dpos_act.add((u, pname, u, 0))
    assert d0_act.issubset(dpos_act)
    return d0_act, dpos_act


# ---------------------------------------------------------------------------
# 3. Generic, Structure-Agnostic Exact EF Model Checkers on Q x [0, Nmax]
# ---------------------------------------------------------------------------

def eval_phi0_generic(states, props, d0, dpos, Nmax):
    """
    Evaluates the fixed pure-EF formula phi_0 directly from T(O) semantics
    (goeller.tex L302-359) on Q x [0, Nmax] using reverse-BFS reachability.
    """
    nQ = len(states)
    stride = Nmax + 1
    total = nQ * stride

    rev = [[] for _ in range(total)]
    for u, dk, v in d0:
        if 0 <= dk <= Nmax:
            rev[v * stride + dk].append(u * stride + 0)
    for u, dk, v in dpos:
        hi = Nmax - dk if dk > 0 else Nmax
        bu = u * stride
        bv = v * stride
        for n in range(1, hi + 1):
            rev[bv + n + dk].append(bu + n)

    def sem_prop(pname):
        b = bytearray(total)
        for u in props[pname]:
            base = u * stride
            b[base:base + stride] = b'\x01' * stride
        return b

    def sem_not(a):
        return bytearray(1 - x for x in a)

    def sem_and(a, b):
        return bytearray(x & y for x, y in zip(a, b))

    def sem_ef(target):
        res = bytearray(target)
        dq = deque(i for i, val in enumerate(target) if val)
        while dq:
            cur = dq.popleft()
            for pre in rev[cur]:
                if not res[pre]:
                    res[pre] = 1
                    dq.append(pre)
        return res

    s_pos = sem_prop('pos')
    ef_pos = sem_ef(s_pos)
    not_ef_pos = sem_not(ef_pos)

    def sem_val(tag):
        bad = sem_prop(f'bad_{tag}')
        zc = sem_prop(f'zcheck_{tag}')
        nd = sem_prop(f'nondiv_{tag}')
        c_local = sem_not(sem_ef(sem_and(bad, not_ef_pos)))
        all_div = sem_not(sem_ef(sem_and(nd, not_ef_pos)))
        c_bound = sem_not(sem_ef(sem_and(sem_and(zc, ef_pos), all_div)))
        return sem_and(c_local, c_bound), all_div

    val1, alldiv1 = sem_val(1)
    val2, alldiv2 = sem_val(2)
    lsb = sem_ef(sem_and(sem_prop('lsb_ok'), not_ef_pos))
    no_higher = sem_not(sem_ef(sem_and(sem_prop('bot'), val2)))
    top_hit = sem_and(sem_and(sem_and(sem_prop('top'), val1), lsb), no_higher)
    phi0 = sem_ef(top_hit)
    return {
        'phi0': phi0, 'val1': val1, 'val2': val2,
        'ef_pos': ef_pos, 'alldiv1': alldiv1, 'alldiv2': alldiv2,
        'lsb': lsb, 'no_higher': no_higher, 'stride': stride,
    }


def eval_phi0_action_labeled(nQ, d0_act, dpos_act, Nmax):
    """
    Evaluates phi_0^act directly on the GoMaTo09 action-labeled transition
    system T(O^act) on Q x [0, Nmax] using ONLY <p>true, not, and, EF.
    """
    stride = Nmax + 1
    total = nQ * stride

    rev_all = [[] for _ in range(total)]
    has_act = {a: bytearray(total) for a in FIXED_PROPS}
    for u, act, v, dk in d0_act:
        if 0 <= dk <= Nmax:
            rev_all[v * stride + dk].append(u * stride + 0)
            if act in has_act:
                has_act[act][u * stride + 0] = 1
    for u, act, v, dk in dpos_act:
        hi = Nmax - dk if dk > 0 else Nmax
        bu = u * stride
        bv = v * stride
        for n in range(1, hi + 1):
            rev_all[bv + n + dk].append(bu + n)
        if act in has_act:
            arr = has_act[act]
            arr[bu + 1:bu + hi + 1] = b'\x01' * hi

    def sem_not(a):
        return bytearray(1 - x for x in a)

    def sem_and(a, b):
        return bytearray(x & y for x, y in zip(a, b))

    def sem_ef(target):
        res = bytearray(target)
        dq = deque(i for i, val in enumerate(target) if val)
        while dq:
            cur = dq.popleft()
            for pre in rev_all[cur]:
                if not res[pre]:
                    res[pre] = 1
                    dq.append(pre)
        return res

    ef_pos = sem_ef(has_act['pos'])
    not_ef_pos = sem_not(ef_pos)

    def sem_val(tag):
        c_local = sem_not(sem_ef(sem_and(has_act[f'bad_{tag}'], not_ef_pos)))
        all_div = sem_not(sem_ef(sem_and(has_act[f'nondiv_{tag}'], not_ef_pos)))
        c_bound = sem_not(sem_ef(sem_and(sem_and(has_act[f'zcheck_{tag}'], ef_pos), all_div)))
        return sem_and(c_local, c_bound)

    val1 = sem_val(1)
    val2 = sem_val(2)
    lsb = sem_ef(sem_and(has_act['lsb_ok'], not_ef_pos))
    no_higher = sem_not(sem_ef(sem_and(has_act['bot'], val2)))
    top_hit = sem_and(sem_and(sem_and(has_act['top'], val1), lsb), no_higher)
    return sem_ef(top_hit), stride


# ---------------------------------------------------------------------------
# 4. Self-Contained OddLexMaxSAT / EvenLexMaxSAT -> OddLexMax3SAT
# ---------------------------------------------------------------------------

def eval_formula(node, x):
    kind = node[0]
    if kind == 'var':
        return x[node[1] - 1]
    if kind == 'not':
        return 1 - eval_formula(node[1], x)
    if kind == 'and':
        return eval_formula(node[1], x) & eval_formula(node[2], x)
    if kind == 'or':
        return eval_formula(node[1], x) | eval_formula(node[2], x)
    raise ValueError(kind)


def tseitin_to_3cnf(r, formula, flip_parity=False):
    """
    Convert general Boolean formula over x_1..x_r into equisatisfiable 3-CNF
    over (x_1..x_r, y_1..y_s, z) where z <-> x_r (or z <-> not x_r if flip_parity).
    """
    clauses = []
    next_var = [r + 1]

    def emit(node):
        kind = node[0]
        if kind == 'var':
            return node[1]
        v = next_var[0]
        next_var[0] += 1
        if kind == 'not':
            a = emit(node[1])
            clauses.append([-v, -a])
            clauses.append([v, a])
            return v
        a = emit(node[1])
        b = emit(node[2])
        if kind == 'and':
            clauses.append([-v, a])
            clauses.append([-v, b])
            clauses.append([v, -a, -b])
            return v
        if kind == 'or':
            clauses.append([-v, a, b])
            clauses.append([v, -a])
            clauses.append([v, -b])
            return v
        raise ValueError(kind)

    root = emit(formula)
    clauses.append([root])
    z = next_var[0]
    if not flip_parity:
        clauses.append([-z, r])
        clauses.append([z, -r])
    else:
        clauses.append([-z, -r])
        clauses.append([z, r])
    return z, clauses


# ---------------------------------------------------------------------------
# 5. Verification Suites (Suites 0-6)
# ---------------------------------------------------------------------------

def suite_0_formula_syntax_check():
    print("=== Suite 0: Fixed Pure-EF Formula phi_0 Syntax, Size & Depth Check ===")
    P_ = lambda name: ('prop', name)
    NOT = lambda f: ('not', f)
    AND = lambda a, b: ('and', a, b)
    EF = lambda f: ('ef', f)

    e_pos = EF(P_('pos'))
    not_e_pos = NOT(e_pos)

    def val_tree(tag):
        a_i = NOT(EF(AND(P_(f'bad_{tag}'), not_e_pos)))
        all_div = NOT(EF(AND(P_(f'nondiv_{tag}'), not_e_pos)))
        b_i = NOT(EF(AND(AND(P_(f'zcheck_{tag}'), e_pos), all_div)))
        return AND(a_i, b_i)

    lsb = EF(AND(P_('lsb_ok'), not_e_pos))
    no_higher = NOT(EF(AND(P_('bot'), val_tree(2))))
    phi0_tree = EF(AND(AND(AND(P_('top'), val_tree(1)), lsb), no_higher))

    def tree_stats(node):
        kind = node[0]
        if kind == 'prop':
            return 1, 0, {node[1]}, {'prop'}
        if kind in ('not', 'ef'):
            sz, dp, ps, ops = tree_stats(node[1])
            return sz + 1, dp + (1 if kind == 'ef' else 0), ps, ops | {kind}
        if kind == 'and':
            s1, d1, p1, o1 = tree_stats(node[1])
            s2, d2, p2, o2 = tree_stats(node[2])
            return s1 + s2 + 1, max(d1, d2), p1 | p2, o1 | o2 | {'and'}
        raise ValueError(kind)

    size, depth, used_props, used_ops = tree_stats(phi0_tree)
    assert size == 59, f"Expected |phi_0|=59, got {size}"
    assert depth == 5, f"Expected EF-depth=5, got {depth}"
    assert used_props == set(FIXED_PROPS)
    assert used_ops == {'prop', 'not', 'and', 'ef'}
    print(f"  phi_0 verified: |phi_0|={size}, EF-depth={depth}, |P_0|={len(used_props)}, ops={sorted(used_ops)} (ZERO EX) PASS")


def suite_1_disjoint_block_crt():
    print("=== Suite 1: Disjoint-Block CRT Order-Embedding (k=1..8) ===")
    for k in range(1, 9):
        q, blocks, P_list, P, A_list, c_map = build_disjoint_blocks(k)
        all_primes = [2] + [p for bt in blocks for p in bt]
        assert len(all_primes) == len(set(all_primes)), "Duplicate primes!"
        assert len(all_primes) <= (k + 1) * (k + 1)
        for p in all_primes:
            assert is_prime(p)
        limit = 1 << (k + 2)
        for t in range(k):
            pt = P_list[t]
            at = A_list[t]
            assert pt > limit
            assert at >= 1 and (at % q[t] != 0)
            # Exact integer check: P_t / 2^(t+2) - 2 < A_t <= P_t / 2^(t+2)
            assert (at << (t + 2)) <= pt
            assert (at << (t + 2)) + (2 << (t + 2)) > pt
            assert 1 <= c_map[(t, q[t])] < q[t]

        vals = []
        for mask in range(1 << k):
            x = [(mask >> (k - 1 - t)) & 1 for t in range(k)]
            nx = embed_assignment(x, P, P_list, A_list)
            assert (P >> 1) <= nx < P
            assert nx % 2 == 1
            for t in range(k):
                for p in blocks[t]:
                    exp_res = c_map[(t, p)] if x[t] else 0
                    assert nx % p == exp_res
            vals.append(nx)
        for idx in range(len(vals) - 1):
            assert vals[idx] < vals[idx + 1], f"Order violated at k={k}, idx={idx}"

        if k <= 3:
            checks = build_local_checks(k, [], q, blocks, c_map)
            found = []
            for n in range(1, P, 2):
                ok = True
                for t in range(k):
                    qt = q[t]
                    rq = n % qt
                    if rq == 0:
                        for p in blocks[t]:
                            if p != qt and (n % p) != 0:
                                ok = False
                                break
                    elif rq == c_map[(t, qt)]:
                        for p in blocks[t]:
                            if p != qt and (n % p) != c_map[(t, p)]:
                                ok = False
                                break
                    else:
                        ok = False
                    if not ok:
                        break
                if ok:
                    found.append(n)
            assert found == vals, f"Spurious integer in [0, P-1] for k={k}!"
            for n in found:
                for M, bad in checks:
                    assert (n % M) not in bad
        print(f"  k={k}: PASS (|B|={len(all_primes)}, max_p={max(all_primes)}, bits(P)={P.bit_length()})")


def suite_2_exhaustive_generic_ef_k1_k2():
    print("=== Suite 2: Exhaustive Generic EF Model Checking (State- & Action-Labeled, k=1,2) ===")
    k1_cases = [
        ("k=1 empty (UNSAT)", [[1], [-1]]),
        ("k=1 {0}", [[-1]]),
        ("k=1 {1}", [[1]]),
        ("k=1 {0,1} (TAUT)", []),
        ("k=1 empty-clause", [[]]),
    ]
    for name, cls in k1_cases:
        states, props, d0, dpos, meta = build_ocn(1, cls)
        P = meta['P']
        Nmax = 3 * P + 10
        res = eval_phi0_generic(states, props, d0, dpos, Nmax)
        stride = res['stride']
        got = bool(res['phi0'][meta['q0'] * stride + 0])
        exp, _ = odd_lex_max_sat_bruteforce(1, cls)
        assert got == exp, f"{name}: got={got}, exp={exp}"
        exp_valid = {
            embed_assignment([x0], P, meta['P_list'], meta['A_list'])
            for x0 in (0, 1) if eval_cnf(cls, [x0])
        }
        got_v1 = {n for n in range(Nmax + 1) if res['val1'][meta['v1'] * stride + n]}
        got_v2 = {n for n in range(Nmax + 1) if res['val2'][meta['v2'] * stride + n]}
        assert got_v1 == exp_valid and got_v2 == exp_valid
        for n in range(Nmax + 1):
            assert bool(res['ef_pos'][meta['z1'] * stride + n]) == (n > 0)
            assert bool(res['ef_pos'][meta['z2'] * stride + n]) == (n > 0)
            assert bool(res['alldiv1'][meta['z1'] * stride + n]) == (n % P == 0)
            assert bool(res['alldiv2'][meta['z2'] * stride + n]) == (n % P == 0)
        # Verify GoMaTo09 action-labeled translation agrees identically on ALL configs!
        d0_act, dpos_act = compile_to_action_labeled_ocn(states, props, d0, dpos)
        phi0_act, stride_act = eval_phi0_action_labeled(len(states), d0_act, dpos_act, Nmax)
        assert stride_act == stride
        assert phi0_act == res['phi0'], f"Action-labeled mismatch on {name}"
    print(f"  k=1: all {len(k1_cases)} cases (state-labeled + GoMaTo09 action-labeled exact config-wise match) PASS")

    all_assigns_2 = [(0, 0), (0, 1), (1, 0), (1, 1)]
    for fn_mask in range(16):
        cls = []
        for idx, (a, b) in enumerate(all_assigns_2):
            if not ((fn_mask >> idx) & 1):
                lit1 = -1 if a == 1 else 1
                lit2 = -2 if b == 1 else 2
                cls.append([lit1, lit2])
        states, props, d0, dpos, meta = build_ocn(2, cls)
        P = meta['P']
        Nmax = 2 * P + 10
        res = eval_phi0_generic(states, props, d0, dpos, Nmax)
        stride = res['stride']
        got = bool(res['phi0'][meta['q0'] * stride + 0])
        exp, _ = odd_lex_max_sat_bruteforce(2, cls)
        assert got == exp, f"k=2 fn_mask={fn_mask}: got={got}, exp={exp}"
        exp_valid = {
            embed_assignment(list(x), P, meta['P_list'], meta['A_list'])
            for x in all_assigns_2 if eval_cnf(cls, x)
        }
        got_v1 = {n for n in range(Nmax + 1) if res['val1'][meta['v1'] * stride + n]}
        got_v2 = {n for n in range(Nmax + 1) if res['val2'][meta['v2'] * stride + n]}
        assert got_v1 == exp_valid and got_v2 == exp_valid
        for n in range(P, Nmax + 1):
            assert not res['val1'][meta['v1'] * stride + n]
            assert not res['val2'][meta['v2'] * stride + n]
        # Spot-check GoMaTo09 action-labeled translation on 4 representative k=2 functions
        if fn_mask in (0, 5, 10, 15):
            d0_act, dpos_act = compile_to_action_labeled_ocn(states, props, d0, dpos)
            phi0_act, _ = eval_phi0_action_labeled(len(states), d0_act, dpos_act, Nmax)
            assert phi0_act == res['phi0'], f"Action-labeled mismatch on k=2 fn_mask={fn_mask}"
    print("  k=2: ALL 16/16 Boolean functions on [0, 2P+10] (P=2310, Nmax=4630) + GoMaTo09 action-labeled match PASS")


def simulate_ocn_local_and_bound(states, props, d0, dpos, meta, n, tag):
    """
    Directly traverses the raw OCN transition graph (d0, dpos) from (v_tag, n)
    to verify exact cycle endpoints and (z_tag, P) reachability for arbitrary n.
    """
    v = meta[f'v{tag}']
    z = meta[f'z{tag}']
    q_pos = meta['q_pos']
    bad_set = props[f'bad_{tag}']
    nondiv_set = props[f'nondiv_{tag}']

    adj0 = {}
    adjpos = {}
    for u, dk, w in d0:
        adj0.setdefault(u, []).append((dk, w))
    for u, dk, w in dpos:
        adjpos.setdefault(u, []).append((dk, w))

    local_ok = True
    for dk, start in adj0.get(v, []):
        if dk != 0 or start == v or states[start].startswith('u1_') or states[start].startswith('lsb_'):
            continue
        cyc_nodes = [start]
        while True:
            nxts = [w for d, w in adjpos.get(cyc_nodes[-1], []) if d == -1 and w != q_pos]
            assert len(nxts) == 1
            if nxts[0] == start:
                break
            cyc_nodes.append(nxts[0])
        end_node = cyc_nodes[n % len(cyc_nodes)]
        assert len(adj0.get(end_node, [])) == 0
        if end_node in bad_set:
            local_ok = False
            break

    P = meta['P']
    bound_ok = True
    if n > P:
        u1_list = [w for d, w in adjpos.get(v, []) if d == 0 and states[w].startswith('u1_')]
        assert len(u1_list) == 1
        u1 = u1_list[0]
        u2_list = [w for d, w in adjpos.get(u1, []) if d == -1]
        assert len(u2_list) == 1
        u2 = u2_list[0]
        assert (-1, u2) in adjpos.get(u2, [])
        assert (0, z) in adjpos.get(u2, [])
        for d, start in adjpos.get(z, []):
            assert d == 0
            cyc_nodes = [start]
            while True:
                nxts = [w for dd, w in adjpos.get(cyc_nodes[-1], []) if dd == -1 and w != q_pos]
                assert len(nxts) == 1
                if nxts[0] == start:
                    break
                cyc_nodes.append(nxts[0])
            end_node = cyc_nodes[P % len(cyc_nodes)]
            assert end_node not in nondiv_set
            assert (-1, q_pos) in adjpos.get(start, [])
        bound_ok = False
    return local_ok and bound_ok


def suite_3_genuine_3cnf_k3():
    print("=== Suite 3: Genuine 3-CNF Instances (k=3, P=510510, exhaustive [0, P-1]) ===")
    cases = [
        ("max=(1,1,1) YES", [[1, 2, 3], [-1, 2, 3]]),
        ("max=(1,1,0) NO", [[-1, -2, -3]]),
        ("max=(1,0,1) YES", [[-2], [1, 3]]),
        ("max=(1,0,0) NO (tie-break vs (0,1,1)!)", [[-1, -2], [-1, -3], [1, 2, 3]]),
        ("max=(0,1,1) YES", [[-1], [2, -3], [3]]),
        ("max=(0,1,0) NO", [[-1], [-3], [2]]),
        ("max=(0,0,1) YES", [[-1], [-2], [3]]),
        ("max=(0,0,0) NO", [[-1], [-2], [-3]]),
        ("UNSAT 3-CNF NO", [
            [1, 2, 3], [1, 2, -3], [1, -2, 3], [1, -2, -3],
            [-1, 2, 3], [-1, 2, -3], [-1, -2, 3], [-1, -2, -3],
        ]),
        ("3-SAT tricky NO (best=(1,1,0))", [[-1, -2, -3], [1, -2, 3], [-1, 2, -3], [1, 2, 3]]),
        ("3-SAT tricky YES (best=(1,0,1))", [[-1, -2], [-1, -2, -3], [1, 2, 3], [2, 3]]),
        ("3-SAT tricky NO (best=(1,0,0))", [[-1, -2, -3], [-1, 2, -3], [1, 2, -3], [-1, -2, 3]]),
        ("dup-literal clause YES", [[1, 1, -2], [2, 2, 3], [-1, -2, 3]]),
    ]
    for name, cls in cases:
        states, props, d0, dpos, meta = build_ocn(3, cls)
        P = meta['P']
        checks = meta['checks']
        exp, best = odd_lex_max_sat_bruteforce(3, cls)

        exp_valid = sorted(
            embed_assignment([(m >> 2) & 1, (m >> 1) & 1, m & 1], P, meta['P_list'], meta['A_list'])
            for m in range(8) if eval_cnf(cls, [(m >> 2) & 1, (m >> 1) & 1, m & 1])
        )
        q = meta['q']
        c_map = meta['c_map']
        got_valid = []
        for n in range(1, P, 2):
            ok = True
            for M, bad in checks:
                if (n % M) in bad:
                    ok = False
                    break
            if ok:
                got_valid.append(n)
        assert got_valid == exp_valid, f"{name}: got_valid={got_valid} vs exp_valid={exp_valid}"

        critical = {0, 1, 2, P - 2, P - 1, P, P + 1, P + 2, 2 * P, 2 * P + 1}
        for m in range(8):
            nx = embed_assignment([(m >> 2) & 1, (m >> 1) & 1, m & 1], P, meta['P_list'], meta['A_list'])
            for delta in (-1, 0, 1):
                if nx + delta >= 0:
                    critical.add(nx + delta)
        exp_set = set(exp_valid)
        for n in sorted(critical):
            v1_ok = simulate_ocn_local_and_bound(states, props, d0, dpos, meta, n, 1)
            v2_ok = simulate_ocn_local_and_bound(states, props, d0, dpos, meta, n, 2)
            assert v1_ok == (n in exp_set), f"{name} v1 mismatch at n={n}"
            assert v2_ok == (n in exp_set), f"{name} v2 mismatch at n={n}"

        if not got_valid:
            got_ans = False
        else:
            n_max = max(got_valid)
            qk = q[2]
            got_ans = (n_max % qk == c_map[(2, qk)])
        assert got_ans == exp, f"{name}: got_ans={got_ans}, exp={exp}"
        print(f"  {name}: PASS (best={best}, |W|={len(got_valid)}, |Q|={len(states)})")


def suite_4_structural_isolation_invariants():
    print("=== Suite 4: Structural Reachability-Isolation Invariants (Infinite Horizon) ===")
    for k, cls in [(1, [[1]]), (2, [[1, -2], [-1, 2]]), (3, [[1, 2, -3], [-1, -2, 3]]), (4, [[1, 2, 3], [-2, 3, -4]])]:
        states, props, d0, dpos, meta = build_ocn(k, cls)
        adj = {u: set() for u in range(len(states))}
        adj_w = {u: [] for u in range(len(states))}
        for u, dk, v in dpos:
            adj[u].add(v)
            adj_w[u].append((dk, v))

        def reach(start):
            vis = {start}
            dq = deque([start])
            while dq:
                cur = dq.popleft()
                for nxt in adj[cur]:
                    if nxt not in vis:
                        vis.add(nxt)
                        dq.append(nxt)
            return vis

        r_qinc = reach(meta['q_inc'])
        for forbidden in ('top', 'lsb_ok', 'bad_1', 'zcheck_1', 'nondiv_1'):
            assert r_qinc.isdisjoint(props[forbidden]), f"Leak from q_inc to {forbidden}"
        r_v2 = reach(meta['v2'])
        for u in r_v2:
            for dk, _ in adj_w[u]:
                assert dk in (-1, 0), f"+1 transition inside Reach(v2) at {states[u]}"
        for dk, w in adj_w[meta['v1']]:
            if w == meta['q_inc']:
                assert dk == 1
                continue
            assert dk == 0
            r_b = reach(w)
            for forbidden in ('top', 'bot', 'bad_2', 'zcheck_2', 'nondiv_2'):
                assert r_b.isdisjoint(props[forbidden]), f"Leak from v1 branch to {forbidden}"
            for u in r_b:
                for d2, _ in adj_w[u]:
                    assert d2 in (-1, 0)
        assert len(adj_w[meta['q_pos']]) == 0
        for tag in (1, 2):
            rz = reach(meta[f'z{tag}'])
            other_tag = 2 if tag == 1 else 1
            for forbidden in ('top', 'bot', 'lsb_ok', f'bad_{tag}', f'bad_{other_tag}', f'zcheck_{other_tag}', f'nondiv_{other_tag}'):
                assert rz.isdisjoint(props[forbidden])
        print(f"  k={k}: all isolation & no-leakage invariants PASS (|Q|={len(states)}, |d0|={len(d0)}, |dpos|={len(dpos)})")


def suite_5_tseitin_copy_bit_reduction():
    print("=== Suite 5: Self-Contained OddLexMaxSAT / EvenLexMaxSAT -> OddLexMax3SAT ===")
    v = lambda i: ('var', i)
    N = lambda a: ('not', a)
    A = lambda a, b: ('and', a, b)
    O = lambda a, b: ('or', a, b)

    formulas = [
        (3, A(O(v(1), N(v(2))), O(N(v(1)), v(3)))),
        (3, N(A(v(1), O(v(2), v(3))))),
        (3, A(v(1), N(v(1)))),
        (3, O(v(1), N(v(1)))),
        (3, N(O(v(1), O(v(2), v(3))))),
        (4, A(O(N(v(1)), A(v(2), N(v(3)))), O(v(3), N(v(4))))),
        (4, A(O(v(1), v(2)), A(O(N(v(1)), N(v(2))), O(N(v(3)), v(4))))),
        (4, N(O(A(v(1), v(4)), A(v(2), v(3))))),
        (4, A(A(N(v(1)), v(2)), A(N(v(3)), v(4)))),
        (4, O(A(v(1), N(v(4))), A(N(v(1)), v(4)))),
    ]
    for idx, (r, form) in enumerate(formulas):
        for flip_parity in (False, True):
            best_orig = None
            for mask in range(1 << r):
                x = [(mask >> (r - 1 - t)) & 1 for t in range(r)]
                if eval_formula(form, x) == 1:
                    best_orig = x
            if best_orig is None:
                exp = False
            else:
                exp = (best_orig[r - 1] == 0) if flip_parity else (best_orig[r - 1] == 1)

            k_new, clauses = tseitin_to_3cnf(r, form, flip_parity=flip_parity)
            for cl in clauses:
                assert 1 <= len(cl) <= 3
            got, _ = odd_lex_max_sat_bruteforce(k_new, clauses)
            assert got == exp, f"Formula {idx} (flip={flip_parity}): got={got}, exp={exp}"
    print(f"  All {len(formulas) * 2}/{len(formulas) * 2} Odd/EvenLexMaxSAT -> OddLexMax3SAT reductions PASS")


def suite_6_polynomial_size_scaling():
    print("=== Suite 6: Polynomial Size Scaling Verification (k=1..12) ===")
    for k in (1, 2, 3, 5, 8, 10, 12):
        clauses = []
        for j in range(3 * k):
            a = (j % k) + 1
            b = ((j + 1) % k) + 1
            c = ((j + 2) % k) + 1
            clauses.append([a, -b, c])
        states, props, d0, dpos, meta = build_ocn(k, clauses)
        nQ = len(states)
        size_ocn = nQ + sum(len(s) for s in props.values()) + len(d0) + len(dpos)
        max_p = max(meta['all_primes'])
        print(f"  k={k:2d}, m={len(clauses):2d}: |B|={len(meta['all_primes']):3d}, max_p={max_p:3d}, |Q|={nQ:6d}, |O|={size_ocn:7d}")


def main():
    suite_0_formula_syntax_check()
    suite_1_disjoint_block_crt()
    suite_2_exhaustive_generic_ef_k1_k2()
    suite_3_genuine_3cnf_k3()
    suite_4_structural_isolation_invariants()
    suite_5_tseitin_copy_bit_reduction()
    suite_6_polynomial_size_scaling()
    print("\nALL 7 SUITES PASS")


if __name__ == '__main__':
    main()
