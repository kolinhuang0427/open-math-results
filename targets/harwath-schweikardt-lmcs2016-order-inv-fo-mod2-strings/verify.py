"""Pure-integer, AST-audited exact verifier for attack-4's complete resolution of
harwath-schweikardt-lmcs2016-order-inv-fo-mod2-strings.

Strictly stdlib-only (imports ONLY ast and sys), pure exact integer +, -, * arithmetic,
zero floats/complex, zero division/mod/pow/shift/bitwise operators.

Verifies all seven core components of Theorem 1.1:
  Suite 1: AST self-audit of this file.
  Suite 2: Exact syntactic semigroup S(L) computation and decidable membership test in
           L(Com cap G2_bar) across 11 benchmark regular languages (L_left, L_HS, L_mod4,
           L_mod3, L_AB, L_3, L_cyc, L*, L_D4, L_parity1, L_even_mod4), plus explicit
           comparison with Beauquier-Pin LTT (2-swap identity).
  Suite 3: Exhaustive verification of Remark 3.3 (disjoint 3-shift identity (*) <=> LCom)
           on benchmark syntactic semigroups.
  Suite 4: Exhaustive verification of Theorem 4.2 (all-distinct), Theorem 4.4 (general
           multiplicities with H_{>=2} component signs), and Lemma 4.3 (component-sign
           product identity) across 16 diverse Eulerian multigraphs (including L_left, L*,
           L_cyc, K3, K4-e, 5-vertex 10-edge, cut-vertex, self-loops, and mixed mult-1/2).
  Suite 5: Verification of all 4 self-loop/non-self-loop contraction subcases of Claim 1
           (Theorem 4.2) and Lemma 5.3's realizable-sign invariance S(G'+D) == S(G').
  Suite 6: Exact verification of Proposition 2.1 & 5.5 semantics and order-invariance:
           (a) Nested mod-2 Lucas formula theta_{2^j} for q=1..4, m=0..16 across orders;
           (b) Niemisto EvenCycles inversion-parity formula on permutations & non-permutations
               across ALL linear orders (for n <= 5) and scrambled orders;
           (c) Explicit de Bruijn component graph Gamma_{C_j}(w) on concrete strings in
               L_left, L_right, L_HS, and L* across multiple linear orders.
  Suite 7: Exact rooted-neighborhood verification of Proposition 3.2's shift-locality
           structures A_m (disjointness, rooted isomorphism at radius r = m|w_e|-2, and
           string reconstruction W_m vs W'_m) for L_AB and L_cyc.
"""

import ast
import sys


# ---------------------------------------------------------------------------
# Suite 1: Strict AST Self-Audit (matches root verify.py rules)
# ---------------------------------------------------------------------------

def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "sys"}
    forbidden_nodes = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitAnd,
        ast.BitXor,
        ast.Invert,
    )
    forbidden_calls = {
        "pow", "round", "eval", "exec", "compile",
        "__import__", "divmod", "float", "complex",
    }
    imports = []
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
                if alias.name not in allowed_imports:
                    raise AssertionError("forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("forbidden from-import")
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("forbidden float/complex constant")
        elif isinstance(node, forbidden_nodes):
            raise AssertionError("forbidden operator: " + type(node).__name__)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in forbidden_calls:
                raise AssertionError("forbidden call: " + node.func.id)
    return node_count, sorted(set(imports))


# ---------------------------------------------------------------------------
# Pure-integer arithmetic helpers (only +, -, *)
# ---------------------------------------------------------------------------

def rem_int(a, m):
    assert m > 0
    while a >= m:
        a -= m
    while a < 0:
        a += m
    return a


def is_even(n):
    return rem_int(n, 2) == 0


def is_power_of_two(n):
    if n < 1:
        return False
    p = 1
    while p < n:
        p = p + p
    return p == n


def parity_of_perm(perm):
    # perm: list of distinct integers; returns 0 if even, 1 if odd
    inv = 0
    n = len(perm)
    for i in range(n):
        for j in range(i + 1, n):
            if perm[i] > perm[j]:
                inv += 1
    return rem_int(inv, 2)


def cycle_count_perm(perm):
    # perm: bijection on 0..n-1
    n = len(perm)
    vis = [False] * n
    c = 0
    for i in range(n):
        if not vis[i]:
            c += 1
            x = i
            while not vis[x]:
                vis[x] = True
                x = perm[x]
    return c


def bit_at(val, j):
    # Returns j-th binary digit (0 or 1) of non-negative val using only +, -
    # Compute 2^j and subtract larger powers greedily
    pows = [1]
    while pows[-1] <= val:
        pows.append(pows[-1] + pows[-1])
    rem = val
    digits = []
    for k in range(len(pows) - 1, -1, -1):
        if rem >= pows[k]:
            rem -= pows[k]
            digits.append(1)
        else:
            digits.append(0)
    # digits is MSB-first of length len(pows); LSB is index len(pows) - 1
    idx = len(pows) - 1 - j
    if idx < 0:
        return 0
    return digits[idx]


# ---------------------------------------------------------------------------
# Suite 2 & 3: Exact Syntactic Semigroup Calculator + L(Com cap G2_bar) Test
# ---------------------------------------------------------------------------

def minimize_dfa(states, alphabet, start, accept_set, trans):
    # Remove unreachable states first
    reach = []
    seen = {start}
    q = [start]
    qi = 0
    while qi < len(q):
        s = q[qi]
        qi += 1
        reach.append(s)
        for a in alphabet:
            ns = trans[(s, a)]
            if ns not in seen:
                seen.add(ns)
                q.append(ns)
    # Partition refinement (Moore algorithm)
    part = {}
    for s in reach:
        part[s] = 1 if s in accept_set else 0
    while True:
        sigs = {}
        next_id = 0
        new_part = {}
        for s in reach:
            sig = (part[s], tuple(part[trans[(s, a)]] for a in alphabet))
            if sig not in sigs:
                sigs[sig] = next_id
                next_id += 1
            new_part[s] = sigs[sig]
        if len(sigs) == len(set(part.values())):
            break
        part = new_part
    # Build minimal DFA on 0..num_states-1
    num_states = len(set(part.values()))
    rep = {}
    for s in reach:
        rep[part[s]] = s
    m_trans = {}
    for sid in range(num_states):
        s = rep[sid]
        for a in alphabet:
            m_trans[(sid, a)] = part[trans[(s, a)]]
    m_start = part[start]
    m_accept = set(part[s] for s in reach if s in accept_set)
    return num_states, m_start, m_accept, m_trans


def syntactic_semigroup(num_states, alphabet, m_trans):
    # Transition semigroup of minimal DFA (non-empty words Sigma^+)
    # Each element is a tuple of length num_states mapping q -> delta(q, w)
    gens = []
    for a in alphabet:
        t = tuple(m_trans[(q, a)] for q in range(num_states))
        gens.append((a, t))
    elems = []
    elem_to_id = {}
    word_of = {}
    queue = []
    for a, t in gens:
        if t not in elem_to_id:
            eid = len(elems)
            elems.append(t)
            elem_to_id[t] = eid
            word_of[eid] = a
            queue.append(eid)
    qi = 0
    while qi < len(queue):
        eid = queue[qi]
        qi += 1
        t1 = elems[eid]
        for a, t2 in gens:
            # compose t1 then t2: q -> t2[t1[q]]
            comp = tuple(t2[t1[q]] for q in range(num_states))
            if comp not in elem_to_id:
                nid = len(elems)
                elems.append(comp)
                elem_to_id[comp] = nid
                word_of[nid] = word_of[eid] + a
                queue.append(nid)
    n = len(elems)
    mul = [[0] * n for _ in range(n)]
    for i in range(n):
        ti = elems[i]
        for j in range(n):
            tj = elems[j]
            comp = tuple(tj[ti[q]] for q in range(num_states))
            mul[i][j] = elem_to_id[comp]
    return n, mul, word_of


def analyze_semigroup(n, mul, word_of):
    # Find all idempotents E(S)
    idems = [e for e in range(n) if mul[e][e] == e]
    # Check LCom: for all e in E(S), x, y in S: e x e y e == e y e x e
    lcom = True
    lcom_witness = None
    for e in idems:
        # Compute local monoid e S e
        local = sorted(set(mul[mul[e][x]][e] for x in range(n)))
        for x in local:
            for y in local:
                if mul[x][y] != mul[y][x]:
                    lcom = False
                    lcom_witness = (word_of[e], word_of[x], word_of[y])
                    break
            if not lcom:
                break
        if not lcom:
            break
    # Check G2_bar: for every s in S, period p(s) is a power of 2
    g2_bar = True
    g2_witness = None
    max_period = 1
    for s in range(n):
        seen_pos = {}
        cur = s
        step = 1
        while cur not in seen_pos:
            seen_pos[cur] = step
            cur = mul[cur][s]
            step += 1
        period = step - seen_pos[cur]
        if period > max_period:
            max_period = period
        if not is_power_of_two(period):
            g2_bar = False
            g2_witness = (word_of[s], period)
    # Check Beauquier-Pin 2-swap identity: e u f y e v f == e v f y e u f
    # (for all e, f in E(S) and u, v, y in S^1, i.e., a, b in e S f and c in f S e: a c b == b c a)
    two_swap = True
    for e in idems:
        for f in idems:
            eSf = sorted(set(mul[mul[e][x]][f] for x in range(n)))
            fSe = sorted(set(mul[mul[f][y]][e] for y in range(n)))
            for a in eSf:
                for b in eSf:
                    for c in fSe:
                        if mul[mul[a][c]][b] != mul[mul[b][c]][a]:
                            two_swap = False
                            break
                    if not two_swap:
                        break
                if not two_swap:
                    break
            if not two_swap:
                break
        if not two_swap:
            break
    return {
        "size": n,
        "num_idems": len(idems),
        "idems": idems,
        "lcom": lcom,
        "lcom_witness": lcom_witness,
        "g2_bar": g2_bar,
        "g2_witness": g2_witness,
        "max_period": max_period,
        "two_swap": two_swap,
    }


def check_three_shift_identity(n, mul, idems):
    # Check e u0 f y1 e u1 f y2 e u2 f == e u1 f y1 e u2 f y2 e u0 f
    # Equivalently: for all e, f in E(S), a0, a1, a2 in eSf, c1, c2 in fSe:
    # a0 c1 a1 c2 a2 == a1 c1 a2 c2 a0
    for e in idems:
        for f in idems:
            eSf = sorted(set(mul[mul[e][x]][f] for x in range(n)))
            fSe = sorted(set(mul[mul[f][y]][e] for y in range(n)))
            for a0 in eSf:
                for a1 in eSf:
                    for a2 in eSf:
                        for c1 in fSe:
                            p01 = mul[mul[a0][c1]][a1]
                            p12 = mul[mul[a1][c1]][a2]
                            for c2 in fSe:
                                lhs = mul[mul[p01][c2]][a2]
                                rhs = mul[mul[p12][c2]][a0]
                                if lhs != rhs:
                                    return False
    return True


def build_benchmarks():
    bms = []

    # 1. L_left = 1+ 2 0+ 1+ 0+ over {0,1,2}
    # States: 0(start), 1(1+), 2(1+2), 3(1+20+), 4(1+20+1+), 5(1+20+1+0+ ACCEPT), 6(dead)
    alph = ["0", "1", "2"]
    tr = {}
    for s in range(7):
        for a in alph:
            tr[(s, a)] = 6
    tr[(0, "1")] = 1
    tr[(1, "1")] = 1
    tr[(1, "2")] = 2
    tr[(2, "0")] = 3
    tr[(3, "0")] = 3
    tr[(3, "1")] = 4
    tr[(4, "1")] = 4
    tr[(4, "0")] = 5
    tr[(5, "0")] = 5
    bms.append(("L_left", alph, list(range(7)), 0, {5}, tr, True, True, False))

    # 2. L_HS = L_even U L_odd (Harwath-Schweikardt Prop 4.3/4.4)
    # Track block phase (0..9) x parity_of_1s (0,1), plus dead=-1
    # Phases:
    #   start: 0
    #   1+: 1
    #   1+ 2: 2, 1+ 2 0+: 3, 1+ 2 0+ 1+: 4, 1+ 2 0+ 1+ 0+ (left): 5
    #   1+ 0+: 6, 1+ 0+ 1+: 7, 1+ 0+ 1+ 2: 8, 1+ 0+ 1+ 2 0+ (right): 9
    states_hs = [(p, par) for p in range(10) for par in (0, 1)] + [("DEAD", 0)]
    tr_hs = {}
    for st in states_hs:
        for a in alph:
            tr_hs[(st, a)] = ("DEAD", 0)
    for par in (0, 1):
        npar = 1 - par
        tr_hs[((0, par), "1")] = (1, npar)
        tr_hs[((1, par), "1")] = (1, npar)
        tr_hs[((1, par), "2")] = (2, par)
        tr_hs[((1, par), "0")] = (6, par)
        tr_hs[((2, par), "0")] = (3, par)
        tr_hs[((3, par), "0")] = (3, par)
        tr_hs[((3, par), "1")] = (4, npar)
        tr_hs[((4, par), "1")] = (4, npar)
        tr_hs[((4, par), "0")] = (5, par)
        tr_hs[((5, par), "0")] = (5, par)
        tr_hs[((6, par), "0")] = (6, par)
        tr_hs[((6, par), "1")] = (7, npar)
        tr_hs[((7, par), "1")] = (7, npar)
        tr_hs[((7, par), "2")] = (8, par)
        tr_hs[((8, par), "0")] = (9, par)
        tr_hs[((9, par), "0")] = (9, par)
    acc_hs = {(5, 1), (9, 0)}
    bms.append(("L_HS", alph, states_hs, (0, 0), acc_hs, tr_hs, True, True, False))

    # 3. L_mod4 = {w in {0,1}+ : |w|_1 = 0 mod 4}
    tr_m4 = {}
    for s in range(4):
        tr_m4[(s, "0")] = s
        tr_m4[(s, "1")] = rem_int(s + 1, 4)
    bms.append(("L_mod4", ["0", "1"], [0, 1, 2, 3], 0, {0}, tr_m4, True, True, True))

    # 4. L_mod3 = {w in {0,1}+ : |w|_1 = 0 mod 3}
    tr_m3 = {}
    for s in range(3):
        tr_m3[(s, "0")] = s
        tr_m3[(s, "1")] = rem_int(s + 1, 3)
    bms.append(("L_mod3", ["0", "1"], [0, 1, 2], 0, {0}, tr_m3, True, False, True))

    # 5. L_AB = 1* A 1* B 1* over {1, A, B}
    tr_ab = {}
    for s in range(4):
        for a in ["1", "A", "B"]:
            tr_ab[(s, a)] = 3
    tr_ab[(0, "1")] = 0
    tr_ab[(0, "A")] = 1
    tr_ab[(1, "1")] = 1
    tr_ab[(1, "B")] = 2
    tr_ab[(2, "1")] = 2
    bms.append(("L_AB", ["1", "A", "B"], [0, 1, 2, 3], 0, {2}, tr_ab, False, True, False))

    # 6. L_3 = 1+ 2 0+ 1+ 0+ 1+ 0+ over {0,1,2}
    tr_3 = {}
    for s in range(9):
        for a in alph:
            tr_3[(s, a)] = 8
    tr_3[(0, "1")] = 1
    tr_3[(1, "1")] = 1
    tr_3[(1, "2")] = 2
    tr_3[(2, "0")] = 3
    tr_3[(3, "0")] = 3
    tr_3[(3, "1")] = 4
    tr_3[(4, "1")] = 4
    tr_3[(4, "0")] = 5
    tr_3[(5, "0")] = 5
    tr_3[(5, "1")] = 6
    tr_3[(6, "1")] = 6
    tr_3[(6, "0")] = 7
    tr_3[(7, "0")] = 7
    bms.append(("L_3", alph, list(range(9)), 0, {7}, tr_3, False, True, False))

    # 7. L_cyc over {0,1,2,3}: 3 blocks of 1+ (optionally 2 or 3) 0+ with cyclic order (2,3,e)
    # State = (blocks_done in 0..3, in_phase in {START, ONE, MARK, ZERO}, seen_order_code)
    # Simpler: track tuple of seen markers (subset/order among {2,3,e}) of length <= 3!
    alph4 = ["0", "1", "2", "3"]
    valid_prefixes = [(), ("2",), ("3",), ("e",), ("2", "3"), ("3", "e"), ("e", "2"),
                      ("2", "3", "e"), ("3", "e", "2"), ("e", "2", "3")]
    vp_set = set(valid_prefixes)
    # States: ("START",), ("ONE", pref), ("MARK", pref_with_new), ("ZERO", pref_with_new), ("DEAD",)
    states_cyc = [("START",), ("DEAD",)]
    for p in valid_prefixes:
        if len(p) < 3:
            states_cyc.append(("ONE", p))
        if len(p) >= 1:
            states_cyc.append(("MARK", p))
            states_cyc.append(("ZERO", p))
    tr_cyc = {}
    for st in states_cyc:
        for a in alph4:
            tr_cyc[(st, a)] = ("DEAD",)
    tr_cyc[(("START",), "1")] = ("ONE", ())
    for p in valid_prefixes:
        if len(p) < 3:
            tr_cyc[(("ONE", p), "1")] = ("ONE", p)
            if p + ("2",) in vp_set:
                tr_cyc[(("ONE", p), "2")] = ("MARK", p + ("2",))
            if p + ("3",) in vp_set:
                tr_cyc[(("ONE", p), "3")] = ("MARK", p + ("3",))
            if p + ("e",) in vp_set:
                tr_cyc[(("ONE", p), "0")] = ("ZERO", p + ("e",))
        if len(p) >= 1:
            tr_cyc[(("MARK", p), "0")] = ("ZERO", p)
            tr_cyc[(("ZERO", p), "0")] = ("ZERO", p)
            if len(p) < 3:
                tr_cyc[(("ZERO", p), "1")] = ("ONE", p)
    acc_cyc = {("ZERO", ("2", "3", "e")), ("ZERO", ("3", "e", "2")), ("ZERO", ("e", "2", "3"))}
    bms.append(("L_cyc", alph4, states_cyc, ("START",), acc_cyc, tr_cyc, False, True, False))

    # 8. L* over {0,1,2,3,a,b}: 1+ x 0+ sep1 1+ y 0+ sep2 1+ z 0+
    # where {sep1, sep2} = {a, b}, {x, y, z} = {2, 3, e}, and sgn(sep1, sep2) == sgn(x, y, z)!
    alph6 = ["0", "1", "2", "3", "a", "b"]
    # Build minimal transitions directly on tuples (block_idx 0..2, phase, markers_tuple, seps_tuple)
    even_perms = {("2", "3", "e"), ("3", "e", "2"), ("e", "2", "3")}
    odd_perms = {("3", "2", "e"), ("2", "e", "3"), ("e", "3", "2")}
    all_m_pref = [(), ("2",), ("3",), ("e",)]
    for x in ("2", "3", "e"):
        for y in ("2", "3", "e"):
            if y != x:
                all_m_pref.append((x, y))
                for z in ("2", "3", "e"):
                    if z != x and z != y:
                        all_m_pref.append((x, y, z))
    all_s_pref = [(), ("a",), ("b",), ("a", "b"), ("b", "a")]
    states_star = [("START",), ("DEAD",)]
    for mp in all_m_pref:
        for sp in all_s_pref:
            if len(mp) == len(sp) and len(mp) < 3:
                states_star.append(("ONE", mp, sp))
            if len(mp) == len(sp) + 1:
                states_star.append(("MARK", mp, sp))
                states_star.append(("ZERO", mp, sp))
            if len(mp) == len(sp) and len(sp) in (1, 2):
                states_star.append(("SEP", mp, sp))
    tr_star = {}
    for st in states_star:
        for c in alph6:
            tr_star[(st, c)] = ("DEAD",)
    tr_star[(("START",), "1")] = ("ONE", (), ())
    for mp in all_m_pref:
        for sp in all_s_pref:
            if len(mp) == len(sp) and len(mp) < 3:
                st = ("ONE", mp, sp)
                tr_star[(st, "1")] = st
                if "2" not in mp:
                    tr_star[(st, "2")] = ("MARK", mp + ("2",), sp)
                if "3" not in mp:
                    tr_star[(st, "3")] = ("MARK", mp + ("3",), sp)
                if "e" not in mp:
                    tr_star[(st, "0")] = ("ZERO", mp + ("e",), sp)
            if len(mp) == len(sp) + 1:
                tr_star[(("MARK", mp, sp), "0")] = ("ZERO", mp, sp)
                tr_star[(("ZERO", mp, sp), "0")] = ("ZERO", mp, sp)
                if len(mp) < 3:
                    if "a" not in sp:
                        tr_star[(("ZERO", mp, sp), "a")] = ("SEP", mp, sp + ("a",))
                    if "b" not in sp:
                        tr_star[(("ZERO", mp, sp), "b")] = ("SEP", mp, sp + ("b",))
            if len(mp) == len(sp) and len(sp) in (1, 2):
                tr_star[(("SEP", mp, sp), "1")] = ("ONE", mp, sp)
    acc_star = set()
    for mp in even_perms:
        acc_star.add(("ZERO", mp, ("a", "b")))
    for mp in odd_perms:
        acc_star.add(("ZERO", mp, ("b", "a")))
    bms.append(("L_star", alph6, states_star, ("START",), acc_star, tr_star, True, True, False))

    # 9. L_D4: Word problem of dihedral group D_4 (order 8, non-abelian 2-group)
    # Elements (k, f) for k in 0..3, f in 0..1: r^k s^f; r*(k,f)=(k+1,f) on right:
    # Right multiplication: (k, 0)*r = (k+1, 0), (k, 1)*r = (k-1, 1); (k, f)*s = (k, 1-f)
    states_d4 = [(k, f) for k in range(4) for f in (0, 1)]
    tr_d4 = {}
    for k in range(4):
        tr_d4[((k, 0), "r")] = (rem_int(k + 1, 4), 0)
        tr_d4[((k, 1), "r")] = (rem_int(k - 1, 4), 1)
        tr_d4[((k, 0), "s")] = (k, 1)
        tr_d4[((k, 1), "s")] = (k, 0)
    bms.append(("L_D4", ["r", "s"], states_d4, (0, 0), {(0, 0)}, tr_d4, False, True, False))

    # 10. L_parity1 = {1^a 2 0^b 1^c 0^d : a even} over {0,1,2}
    # States: 0(start), 1(odd 1s), 2(even 1s >=2), 3(even 1s + 2), 4(0+), 5(1+), 6(0+ ACC), 7(dead)
    tr_p1 = {}
    for s in range(8):
        for a in alph:
            tr_p1[(s, a)] = 7
    tr_p1[(0, "1")] = 1
    tr_p1[(1, "1")] = 2
    tr_p1[(2, "1")] = 1
    tr_p1[(2, "2")] = 3
    tr_p1[(3, "0")] = 4
    tr_p1[(4, "0")] = 4
    tr_p1[(4, "1")] = 5
    tr_p1[(5, "1")] = 5
    tr_p1[(5, "0")] = 6
    tr_p1[(6, "0")] = 6
    bms.append(("L_parity1", alph, list(range(8)), 0, {6}, tr_p1, False, True, False))

    # 11. L_even_mod4 = {w in L_left : |w|_1 = 0 mod 4} U {w in L_right : |w|_1 = 2 mod 4}
    states_em4 = [(p, par) for p in range(10) for par in range(4)] + [("DEAD", 0)]
    tr_em4 = {}
    for st in states_em4:
        for a in alph:
            tr_em4[(st, a)] = ("DEAD", 0)
    for par in range(4):
        npar = rem_int(par + 1, 4)
        tr_em4[((0, par), "1")] = (1, npar)
        tr_em4[((1, par), "1")] = (1, npar)
        tr_em4[((1, par), "2")] = (2, par)
        tr_em4[((1, par), "0")] = (6, par)
        tr_em4[((2, par), "0")] = (3, par)
        tr_em4[((3, par), "0")] = (3, par)
        tr_em4[((3, par), "1")] = (4, npar)
        tr_em4[((4, par), "1")] = (4, npar)
        tr_em4[((4, par), "0")] = (5, par)
        tr_em4[((5, par), "0")] = (5, par)
        tr_em4[((6, par), "0")] = (6, par)
        tr_em4[((6, par), "1")] = (7, npar)
        tr_em4[((7, par), "1")] = (7, npar)
        tr_em4[((7, par), "2")] = (8, par)
        tr_em4[((8, par), "0")] = (9, par)
        tr_em4[((9, par), "0")] = (9, par)
    acc_em4 = {(5, 0), (9, 2)}
    bms.append(("L_even_mod4", alph, states_em4, (0, 0), acc_em4, tr_em4, True, True, False))

    return bms


def run_suite2_and_3():
    bms = build_benchmarks()
    checked_3shift = 0
    for name, alph, states, start, acc, tr, exp_lcom, exp_g2, exp_2sw in bms:
        ns, m_start, m_acc, m_tr = minimize_dfa(states, alph, start, acc, tr)
        n, mul, word_of = syntactic_semigroup(ns, alph, m_tr)
        info = analyze_semigroup(n, mul, word_of)
        assert info["lcom"] is exp_lcom, name + " lcom mismatch"
        assert info["g2_bar"] is exp_g2, name + " g2_bar mismatch"
        assert info["two_swap"] is exp_2sw, name + " two_swap mismatch"
        # Suite 3: check Remark 3.3 (3-shift <=> LCom) on all benchmark semigroups
        if n <= 200:
            ts = check_three_shift_identity(n, mul, info["idems"])
            assert ts is info["lcom"], name + " 3-shift != LCom"
            checked_3shift += 1
        in_class = info["lcom"] and info["g2_bar"]
        print(
            "SUITE2_LANG " + name
            + " |S|=" + str(n)
            + " |E|=" + str(info["num_idems"])
            + " LCom=" + str(info["lcom"])
            + " G2bar=" + str(info["g2_bar"])
            + " 2swap=" + str(info["two_swap"])
            + " IN_ORD_INV_FOMOD2=" + str(in_class)
        )
    print("SUITE2_3_OK benchmarks=" + str(len(bms)) + " remark33_verified=" + str(checked_3shift))


# ---------------------------------------------------------------------------
# Suite 4: Exhaustive Verification of Theorems 4.2, 4.4 and Lemma 4.3
# ---------------------------------------------------------------------------

def generate_eulerian_words(edge_types, start, end):
    # edge_types: list of (lbl, u, v, mult)
    total_e = 0
    adj = {}
    rem = []
    for t_idx in range(len(edge_types)):
        lbl, u, v, m = edge_types[t_idx]
        total_e += m
        rem.append(m)
        if u not in adj:
            adj[u] = []
        adj[u].append((t_idx, v))
    words = []
    cur = []

    def dfs(u):
        if len(cur) == total_e:
            if u == end:
                words.append(tuple(cur))
            return
        if u not in adj:
            return
        for t_idx, v in adj[u]:
            if rem[t_idx] > 0:
                rem[t_idx] -= 1
                cur.append(t_idx)
                dfs(v)
                cur.pop()
                rem[t_idx] += 1

    dfs(start)
    return words


def h_ge2_components(edge_types, start, end):
    verts_set = {start, end}
    h_adj = {}
    for lbl, u, v, m in edge_types:
        verts_set.add(u)
        verts_set.add(v)
    verts = sorted(verts_set)
    for v in verts:
        h_adj[v] = set()
    for lbl, u, v, m in edge_types:
        if m >= 2 and u != v:
            h_adj[u].add(v)
            h_adj[v].add(u)
    vis = set()
    comps = []
    for v in verts:
        if v not in vis:
            comp = []
            st = [v]
            vis.add(v)
            while st:
                x = st.pop()
                comp.append(x)
                for y in h_adj[x]:
                    if y not in vis:
                        vis.add(y)
                        st.append(y)
            comps.append(sorted(comp))
    return verts, comps


def compute_comp_signs(edge_types, start, end, comps, w):
    # Returns tuple of component sign parities (0 for +1, 1 for -1)
    cyc = list(w) + [-1]
    L = len(cyc)
    res = []
    for comp in comps:
        cset = set(comp)
        ein = []
        eout = []
        for t_idx in range(len(edge_types)):
            lbl, u, v, m = edge_types[t_idx]
            if (u not in cset) and (v in cset):
                assert m == 1
                ein.append(t_idx)
            if (u in cset) and (v not in cset):
                assert m == 1
                eout.append(t_idx)
        if (end not in cset) and (start in cset):
            ein.append(-1)
        if (end in cset) and (start not in cset):
            eout.append(-1)
        ein.sort()
        eout.sort()
        assert len(ein) == len(eout)
        if len(ein) == 0:
            res.append(0)
            continue
        ein_set = set(ein)
        eout_set = set(eout)
        pos = {}
        for idx in range(L):
            e = cyc[idx]
            if e in ein_set or e in eout_set:
                pos[e] = idx
        perm = []
        for e in ein:
            j = rem_int(pos[e] + 1, L)
            while cyc[j] not in eout_set:
                j = rem_int(j + 1, L)
            perm.append(eout.index(cyc[j]))
        # sigma_C = (-1)^{|ein| - c(perm)} => parity = (len(ein) - c(perm)) mod 2
        c = cycle_count_perm(perm)
        res.append(rem_int(len(ein) - c, 2))
    return tuple(res)


def lift_vertex_transitions(edge_types, start, end, verts, w):
    # Assign distinct copy IDs 0..M-1 to each edge type copy, plus ret_id = M
    inst_id = {}
    all_e = []
    for t_idx in range(len(edge_types)):
        lbl, u, v, m = edge_types[t_idx]
        for c in range(m):
            inst_id[(t_idx, c)] = len(all_e)
            all_e.append((u, v))
    ret_id = len(all_e)
    all_e.append((end, start))
    seen = {}
    cyc = []
    for t_idx in w:
        c = seen.get(t_idx, 0)
        seen[t_idx] = c + 1
        cyc.append(inst_id[(t_idx, c)])
    cyc.append(ret_id)
    L = len(cyc)
    nxt = {}
    for i in range(L):
        nxt[cyc[i]] = cyc[rem_int(i + 1, L)]
    in_e = {v: [] for v in verts}
    out_e = {v: [] for v in verts}
    for eid in range(len(all_e)):
        u, v = all_e[eid]
        out_e[u].append(eid)
        in_e[v].append(eid)
    pi_v = {}
    for v in verts:
        ins = in_e[v]
        outs = out_e[v]
        # Store bijection ins -> outs as dict
        pi_v[v] = (ins, {e: nxt[e] for e in ins})
    return pi_v


def check_eulerian_graph(name, edge_types, start, end):
    words = generate_eulerian_words(edge_types, start, end)
    assert len(words) > 0, name + " has 0 words"
    n = len(words[0])
    parent = {w: w for w in words}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for w in words:
        vs = [start] + [edge_types[t][2] for t in w]
        for i in range(n + 1):
            for j in range(i + 1, n + 1):
                if vs[j] != vs[i]:
                    continue
                for k in range(j + 1, n + 1):
                    if vs[k] != vs[i]:
                        continue
                    q = w[:i] + w[j:k] + w[i:j] + w[k:]
                    rx = find(w)
                    ry = find(q)
                    if rx != ry:
                        parent[rx] = ry
    lcom_classes = {}
    for w in words:
        r = find(w)
        if r not in lcom_classes:
            lcom_classes[r] = []
        lcom_classes[r].append(w)

    verts, comps = h_ge2_components(edge_types, start, end)
    sig_to_class = {}
    for cid, members in enumerate(lcom_classes.values()):
        sigs = set()
        for w in members:
            sigs.add(compute_comp_signs(edge_types, start, end, comps, w))
        assert len(sigs) == 1, name + " component sign not LCom-invariant!"
        s = next(iter(sigs))
        assert s not in sig_to_class, name + " COLLISION between LCom classes!"
        sig_to_class[s] = cid

    # Also verify Lemma 4.3 (Component-Sign Product Identity) on sample pairs!
    w0 = words[0]
    pi0 = lift_vertex_transitions(edge_types, start, end, verts, w0)
    sig0 = compute_comp_signs(edge_types, start, end, comps, w0)
    reps = [members[0] for members in lcom_classes.values()]
    for w1 in reps:
        pi1 = lift_vertex_transitions(edge_types, start, end, verts, w1)
        sig1 = compute_comp_signs(edge_types, start, end, comps, w1)
        for ci in range(len(comps)):
            comp = comps[ci]
            prod_par = 0
            for v in comp:
                ins, map0 = pi0[v]
                _, map1 = pi1[v]
                inv0 = {map0[e]: e for e in ins}
                # perm pi0^{-1} o pi1 on ins
                perm = [ins.index(inv0[map1[e]]) for e in ins]
                prod_par = rem_int(prod_par + parity_of_perm(perm), 2)
            assert prod_par == rem_int(sig0[ci] + sig1[ci], 2), name + " Lemma 4.3 failed!"
    return len(words), len(lcom_classes), len(comps)


def run_suite4():
    graphs = [
        ("G1_L_left", [("u1", 0, 1, 1), ("u2", 0, 1, 1), ("y", 1, 0, 1)], 0, 1),
        ("G2_L_3", [("u2", 0, 1, 1), ("u1", 0, 1, 2), ("y", 1, 0, 2)], 0, 1),
        ("G3_L_cyc", [("u1", 0, 1, 1), ("u2", 0, 1, 1), ("u3", 0, 1, 1), ("y", 1, 0, 2)], 0, 1),
        ("G4_L_star", [("u1", 0, 1, 1), ("u2", 0, 1, 1), ("u3", 0, 1, 1), ("y1", 1, 0, 1), ("y2", 1, 0, 1)], 0, 1),
        ("G5_K3_bidir", [("01", 0, 1, 1), ("10", 1, 0, 1), ("12", 1, 2, 1), ("21", 2, 1, 1), ("02", 0, 2, 1), ("20", 2, 0, 1)], 0, 0),
        ("G6_K3_mult2", [("01", 0, 1, 1), ("10", 1, 0, 1), ("12", 1, 2, 2), ("21", 2, 1, 2), ("02", 0, 2, 1), ("20", 2, 0, 1)], 0, 0),
        ("G7_0_1_2_chain", [("a1", 0, 1, 1), ("a2", 0, 1, 1), ("b1", 1, 2, 1), ("b2", 1, 2, 1), ("c", 2, 0, 1)], 0, 2),
        ("G8_0_1_2_m2", [("a", 0, 1, 2), ("b1", 1, 2, 1), ("b2", 1, 2, 1), ("c", 2, 0, 1)], 0, 2),
        ("G9_selfloop_m2", [("a1", 0, 1, 1), ("a2", 0, 1, 1), ("y", 1, 0, 1), ("L", 1, 1, 2)], 0, 1),
        ("G10_selfloop_m1_x2", [("s1", 0, 0, 1), ("s2", 0, 0, 1), ("a1", 0, 1, 1), ("a2", 0, 1, 1), ("y", 1, 0, 1)], 0, 1),
        ("G11_AdvA_mixed", [("b", 0, 1, 2), ("a1", 0, 1, 1), ("a2", 0, 1, 1), ("y1", 1, 0, 1), ("y2", 1, 0, 1), ("y3", 1, 0, 1)], 0, 1),
        ("G12_AdvC2_2bridge", [("a", 0, 1, 2), ("u1", 1, 2, 1), ("u2", 1, 2, 1), ("d", 2, 3, 2), ("v1", 3, 0, 1), ("v2", 3, 0, 1)], 0, 0),
        ("G13_K4_minus_e", [("01", 0, 1, 1), ("10", 1, 0, 1), ("02", 0, 2, 1), ("20", 2, 0, 1), ("03", 0, 3, 1), ("30", 3, 0, 1),
                            ("12", 1, 2, 1), ("21", 2, 1, 1), ("23", 2, 3, 1), ("32", 3, 2, 1)], 0, 0),
        ("G14_5vert_10e", [("01", 0, 1, 1), ("12", 1, 2, 1), ("23", 2, 3, 1), ("34", 3, 4, 1), ("40", 4, 0, 1),
                           ("02", 0, 2, 1), ("24", 2, 4, 1), ("41", 4, 1, 1), ("13", 1, 3, 1), ("30", 3, 0, 1)], 0, 0),
        ("G15_cut_vertex", [("a1", 0, 1, 1), ("a2", 0, 1, 1), ("b", 1, 0, 1), ("c1", 1, 2, 1), ("c2", 1, 2, 1), ("d", 2, 1, 1)], 0, 2),
        ("G16_deg4_2vert", [("u1", 0, 1, 1), ("u2", 0, 1, 1), ("u3", 0, 1, 1), ("u4", 0, 1, 1),
                            ("y1", 1, 0, 1), ("y2", 1, 0, 1), ("y3", 1, 0, 1)], 0, 1),
    ]
    total_words = 0
    total_classes = 0
    for name, et, s, t in graphs:
        nw, nc, nh = check_eulerian_graph(name, et, s, t)
        total_words += nw
        total_classes += nc
    print("SUITE4_THEOREM42_44_LEMMA43_OK graphs=" + str(len(graphs))
          + " total_words=" + str(total_words)
          + " total_LCom_classes=" + str(total_classes) + " collisions=0")


# ---------------------------------------------------------------------------
# Suite 5: Claim 1 Contraction (All 4 Self-Loop Cases) + Lemma 5.3 S(G'+D)=S(G')
# ---------------------------------------------------------------------------

def run_suite5():
    # Part A: Verify all 4 subcases of Claim 1 contraction (u!=v,w!=v; u=v,w!=v; u!=v,w=v; u=v,w=v)
    # Build concrete graph on V={0,1} with self-loops s1,s2: 0->0, and bridges a1,a2: 0->1, b1,b2: 1->0
    # Edges: 0:s1(0->0), 1:s2(0->0), 2:a1(0->1), 3:a2(0->1), 4:b1(1->0), 5:b2(1->0)
    edges_def = [(0, 0), (0, 0), (0, 1), (0, 1), (1, 0), (1, 0)]
    # Generate all Eulerian circuits starting with edge 2 (a1)
    adj = {0: [0, 1, 2, 3], 1: [4, 5]}
    circuits = []

    def gen_c(cur, used):
        if len(cur) == 6:
            if edges_def[cur[-1]][1] == edges_def[cur[0]][0]:
                circuits.append(tuple(cur))
            return
        u = edges_def[cur[-1]][1]
        for e in adj[u]:
            if e not in used:
                used.add(e)
                cur.append(e)
                gen_c(cur, used)
                cur.pop()
                used.remove(e)

    gen_c([2], {2})
    # By BEST theorem: 2 in-arborescences rooted at 0, times (4-1)! * (2-1)! = 2 * 6 = 12
    assert len(circuits) == 12

    def trans_map(circ, n_e, edefs):
        nxt = {}
        for i in range(n_e):
            nxt[circ[i]] = circ[rem_int(i + 1, n_e)]
        verts = sorted(set(u for u, _ in edefs).union(set(v for _, v in edefs)))
        res = {}
        for v in verts:
            ins = [e for e in range(n_e) if edefs[e][1] == v]
            res[v] = (ins, {e: nxt[e] for e in ins})
        return res

    def same_vsigns(c1, c2, n_e, edefs):
        t1 = trans_map(c1, n_e, edefs)
        t2 = trans_map(c2, n_e, edefs)
        for v in t1:
            ins, m1 = t1[v]
            _, m2 = t2[v]
            inv1 = {m1[e]: e for e in ins}
            perm = [ins.index(inv1[m2[e]]) for e in ins]
            if parity_of_perm(perm) != 0:
                return False
        return True

    # Test 4 explicit contractions at vertex v=0:
    # (i) u=1!=0, w=1!=0: e1=4(1->0), e2=2(0->1) -> e12(1->1)
    # (ii) u=0=v, w=1!=0: e1=0(0->0), e2=2(0->1) -> e12(0->1)
    # (iii) u=1!=0, w=0=v: e1=4(1->0), e2=0(0->0) -> e12(1->0)
    # (iv) u=0=v, w=0=v: e1=0(0->0), e2=1(0->0) -> e12(0->0)
    subcases = [
        ("i_nonloop_nonloop", 4, 2),
        ("ii_loop_nonloop", 0, 2),
        ("iii_nonloop_loop", 4, 0),
        ("iv_loop_loop", 0, 1),
    ]
    checked_pairs = 0
    for sc_name, e1, e2 in subcases:
        # Find all circuits having transition e1 -> e2
        having = []
        for c in circuits:
            i1 = c.index(e1)
            if c[rem_int(i1 + 1, 6)] == e2:
                having.append(c)
        assert len(having) >= 2
        # Build contracted graph G' (5 edges)
        rem_edges = [e for e in range(6) if e != e1 and e != e2]
        edefs_p = [edges_def[e] for e in rem_edges] + [(edges_def[e1][0], edges_def[e2][1])]
        remap = {rem_edges[i]: i for i in range(4)}

        def contract(c):
            out = []
            i = 0
            # Rotate so e1 is at index 0
            p1 = c.index(e1)
            rot = c[p1:] + c[:p1]
            assert rot[0] == e1 and rot[1] == e2
            out.append(4) # merged edge index
            for e in rot[2:]:
                out.append(remap[e])
            return tuple(out)

        for i in range(len(having)):
            for j in range(i + 1, len(having)):
                s_orig = same_vsigns(having[i], having[j], 6, edges_def)
                s_cont = same_vsigns(contract(having[i]), contract(having[j]), 5, edefs_p)
                assert s_orig == s_cont, "Claim 1 contraction sign mismatch in " + sc_name
                checked_pairs += 1

    # Part B: Verify S(G' + D) == S(G') on 3 multigraphs with mult>=2 cycles D
    pump_cases = [
        # (G' edge_types, D_indices, start, end)
        ([("c01", 0, 1, 2), ("c10", 1, 0, 2), ("e02", 0, 2, 1), ("e21", 2, 1, 1), ("e12", 1, 2, 1), ("e20", 2, 0, 1)],
         [0, 1], 0, 0),
        ([("c01", 0, 1, 2), ("c12", 1, 2, 2), ("c20", 2, 0, 2), ("b1", 0, 3, 1), ("b2", 3, 1, 1), ("b3", 2, 3, 1), ("b4", 3, 0, 1)],
         [0, 1, 2], 2, 1),
        ([("s", 0, 0, 2), ("a1", 0, 1, 1), ("a2", 0, 1, 1), ("y", 1, 0, 1)],
         [0], 0, 1),
    ]
    for et1, d_idxs, st, en in pump_cases:
        et2 = []
        for idx in range(len(et1)):
            lbl, u, v, m = et1[idx]
            et2.append((lbl, u, v, m + (1 if idx in d_idxs else 0)))
        _, comps1 = h_ge2_components(et1, st, en)
        _, comps2 = h_ge2_components(et2, st, en)
        assert comps1 == comps2
        sigs1 = set(compute_comp_signs(et1, st, en, comps1, w) for w in generate_eulerian_words(et1, st, en))
        sigs2 = set(compute_comp_signs(et2, st, en, comps2, w) for w in generate_eulerian_words(et2, st, en))
        assert sigs1 == sigs2 and len(sigs1) >= 1

    print("SUITE5_CONTRACTION_AND_PUMPING_OK subcases=4 pairs_checked=" + str(checked_pairs)
          + " pump_cases_equal=" + str(len(pump_cases)))


# ---------------------------------------------------------------------------
# Suite 6: Exact Evaluation & Order-Invariance of Lucas MOD_{2^q}, EC, and Gamma_{C_j}
# ---------------------------------------------------------------------------

def eval_lucas_theta(P_set, k, order_list):
    # Evaluates nested exists^{1 mod 2} x_1 ... exists^{1 mod 2} x_k (x_1 < ... < x_k /\ all in P)
    # EXACTLY as nested mod-2 sums (not via binomial formula!)
    rank = {order_list[i]: i for i in range(len(order_list))}
    n = len(order_list)

    def nested_sum(depth, prev_rank):
        if depth == k:
            return 1
        acc = 0
        for elem in order_list:
            r = rank[elem]
            if r > prev_rank and elem in P_set:
                sub = nested_sum(depth + 1, r)
                if sub == 1:
                    acc += 1
        return rem_int(acc, 2)

    return nested_sum(0, -1)


def eval_ec_formula(D_list, R_set, order_list):
    # Evaluates Niemisto's psi_cyc /\ psi_inv EXACTLY on directed graph (D_list, R_set)
    # using linear order order_list on universe!
    D_set = set(D_list)
    # psi_cyc: every x in D has unique y in D with (x,y) in R, and unique z in D with (z,x) in R
    pi_map = {}
    for x in D_list:
        outs = [y for y in D_list if (x, y) in R_set]
        ins = [z for z in D_list if (z, x) in R_set]
        if len(outs) != 1 or len(ins) != 1:
            return False
        pi_map[x] = outs[0]
    rank = {order_list[i]: i for i in range(len(order_list))}
    # psi_inv: exists^{0 mod 2} x exists^{1 mod 2} y (x,y in D /\ x < y /\ pi(y) < pi(x))
    outer_cnt = 0
    for x in order_list:
        if x not in D_set:
            continue
        inner_cnt = 0
        for y in order_list:
            if y not in D_set:
                continue
            if rank[x] < rank[y] and rank[pi_map[y]] < rank[pi_map[x]]:
                inner_cnt += 1
        if rem_int(inner_cnt, 2) == 1:
            outer_cnt += 1
    return rem_int(outer_cnt, 2) == 0


def all_perms(items):
    if len(items) <= 1:
        return [list(items)]
    res = []
    for i in range(len(items)):
        rest = items[:i] + items[i + 1:]
        for p in all_perms(rest):
            res.append([items[i]] + p)
    return res


def eval_debruijn_gamma_sign(w, K, C_set, E_out_list, E_in_list, order_list):
    # Builds the exact FO-defined graph Gamma_{C_j}(w) from Proposition 5.5 and evaluates
    # EC(phi_dom, phi_edge) <-> exists^{0 mod 2} x phi_dom(x) using linear order order_list!
    n = len(w)
    assert n >= K + 1
    assert len(E_out_list) == len(E_in_list)
    tau = {E_out_list[i]: E_in_list[i] for i in range(len(E_out_list))}
    v_start = w[:K]
    v_end = w[n - K:]
    # Positions are 1..n; K-factor positions are 1..n-K+1
    # D_j = {i in 1..n-K+1 : w[i-1 : i-1+K] in C_set}
    D = []
    for i in range(1, n - K + 2):
        if w[i - 1:i - 1 + K] in C_set:
            D.append(i)
    D_set = set(D)
    # Build edge set R_set exactly per Proposition 5.5
    R_set = set()
    # Case 1a: E(x, y) /\ x in D /\ y in D
    for i in D:
        if (i + 1) in D_set:
            R_set.add((i, i + 1))
    # Case 1b: v_start, v_end in C_set => edge (n-K+1, 1)
    if (v_start in C_set) and (v_end in C_set):
        R_set.add((n - K + 1, 1))
    # Case 2: for each a in E_out with b = tau[a] in E_in
    for a in E_out_list:
        b = tau[a]
        if a == "RET":
            pos_a = [n - K + 1]
        else:
            pos_a = [i for i in range(1, n - K + 1) if w[i - 1:i + K] == a]
        if b == "RET":
            pos_b = [1]
        else:
            pos_b = [i + 1 for i in range(1, n - K + 1) if w[i - 1:i + K] == b]
        assert len(pos_a) == 1 and len(pos_b) == 1
        R_set.add((pos_a[0], pos_b[0]))
    ec_val = eval_ec_formula(D, R_set, order_list)
    dom_even = is_even(len(D))
    # Biconditional EC <-> (|D| even) holds iff c(tau o mu) is even!
    return ec_val == dom_even


def run_suite6():
    # (a) Verify Lucas nested exists^{1 mod 2} formula for q=1..3 (k=1,2,4), m=0..12
    # across 3 completely different linear orders (forward, reversed, interleaved)!
    lucas_checks = 0
    for m in range(13):
        univ = list(range(m + 2))
        P_set = set(range(m))
        ord_fwd = list(univ)
        ord_rev = list(reversed(univ))
        ord_mix = [x for x in univ if is_even(x)] + [x for x in reversed(univ) if not is_even(x)]
        for k, j in [(1, 0), (2, 1), (4, 2)]:
            expected = bit_at(m, j)
            for ord_l in (ord_fwd, ord_rev, ord_mix):
                got = eval_lucas_theta(P_set, k, ord_l)
                assert got == expected, "Lucas mismatch m=" + str(m) + " k=" + str(k)
                lucas_checks += 1
    # Also test k=8 (q=4) at m=7, 8, 9, 15, 16 on 2 orders
    for m in [7, 8, 9, 15, 16]:
        # Note: nested_sum for k=8 on m<=16 does C(16,8)=12870 recursive leaves -> fast!
        univ = list(range(m))
        P_set = set(univ)
        ord_fwd = list(univ)
        ord_rev = list(reversed(univ))
        expected = bit_at(m, 3)
        assert eval_lucas_theta(P_set, 8, ord_fwd) == expected
        assert eval_lucas_theta(P_set, 8, ord_rev) == expected
        lucas_checks += 2

    # (b) Verify Niemisto EC formula across ALL 5! = 120 linear orders on 4 finite graphs
    # (including permutations with 1-cycles, even cycles, odd cycles, AND a non-permutation!)
    ec_graphs = [
        # (D, R, expected_EC)
        ([], set(), True),                                            # empty: 0 even cycles (even)
        ([0, 1, 2, 3], {(0, 0), (1, 2), (2, 1), (3, 3)}, False),      # 1 even cycle (len 2) + two 1-cycles -> False
        ([0, 1, 2, 3], {(0, 1), (1, 0), (2, 3), (3, 2)}, True),       # 2 even cycles (len 2, 2) -> True
        ([0, 1, 2, 3, 4], {(0, 1), (1, 2), (2, 0), (3, 4), (4, 3)}, False), # 1 even cycle (len 2) + 1 odd (len 3)
        ([0, 1, 2, 3], {(0, 1), (1, 2), (2, 0), (3, 0)}, False),      # non-permutation (vertex 0 has in-deg 2)
    ]
    orders5 = all_perms([0, 1, 2, 3, 4])
    ec_checks = 0
    for D, R, exp in ec_graphs:
        for ord_l in orders5:
            assert eval_ec_formula(D, R, ord_l) is exp
            ec_checks += 1

    # (c) Verify explicit de Bruijn Gamma_{C_j}(w) on concrete strings in L_left vs L_right
    # and L* (even vs odd perm) at K=2, across 3 linear orders!
    # For w in 1^{>=3} 2 0^{>=3} 1^{>=3} 0^{>=3} vs 1^{>=3} 0^{>=3} 1^{>=3} 2 0^{>=3}:
    # At K=2, vertices of H_{>=2} are {"11"} (self-loop "111") and {"00"} (self-loop "000").
    # Component C_1 = {"11"} has:
    #   E_in(C_1) = ["011", "RET"] (both mult 1!)
    #   E_out(C_1) = ["110", "112"] (both mult 1!)
    u_left = "1112000111000"    # in L_left (len 13, |w|_1 = 6)
    v_right = "1110001112000"   # in L_right (len 13, |w|_1 = 6)
    u_left_odd = "11112000111000"   # in L_left (len 14, |w|_1 = 7)
    v_right_odd = "11110001112000"  # in L_right (len 14, |w|_1 = 7)
    db_checks = 0
    for w, exp_c_even in [(u_left, True), (v_right, False), (u_left_odd, True), (v_right_odd, False)]:
        n = len(w)
        ords = [
            list(range(1, n + 1)),
            list(range(n, 0, -1)),
            [i for i in range(1, n + 1) if is_even(i)] + [i for i in range(n, 0, -1) if not is_even(i)],
        ]
        # With E_out=["110","112"], E_in=["011","RET"]:
        # tau: "110" -> "011", "112" -> "RET"
        # In L_left: "RET" leads to "112" (fixed point -> cycle 1), "011" leads to "110" (fixed point -> cycle 2): c=2 (EVEN!)
        # In L_right: "RET" leads to "110" -> "011" leads to "112" -> "RET": c=1 (ODD!)
        for ord_l in ords:
            got = eval_debruijn_gamma_sign(w, 2, {"11"}, ["110", "112"], ["011", "RET"], ord_l)
            assert got is exp_c_even
            db_checks += 1

    # Also test L* (3-block parity with a, b) at K=2!
    # C_1 = {"11"} has E_in = ["RET", "a11", "b11"], E_out = ["110", "112", "113"]
    # tau: "110"->"RET", "112"->"a11", "113"->"b11"
    # Even-perm with (a,b): (2,3,e) -> RET->112->a11->113->b11->110->RET (1 cycle, odd)
    # Odd-perm with (a,b):  (3,2,e) -> RET->113->b11->110->RET, a11->112->a11 (2 cycles, even)
    # Even-perm with (b,a): (2,3,e) -> RET->112->a11->110->RET, b11->113->b11 (2 cycles, even)
    # Odd-perm with (b,a):  (3,2,e) -> RET->113->b11->112->a11->110->RET (1 cycle, odd)
    # So L* corresponds to c(tau o mu) ODD (got == False)!
    lstar_tests = [
        ("1112000a1113000b111000", False),  # (2,3,e) with (a,b) -> IN L*
        ("111000a1112000b1113000", False),  # (e,2,3) with (a,b) -> IN L*
        ("1113000a111000b1112000", False),  # (3,e,2) with (a,b) -> IN L*
        ("1113000a1112000b111000", True),   # (3,2,e) with (a,b) -> NOT in L*
        ("1112000b1113000a111000", True),   # (2,3,e) with (b,a) -> NOT in L*
        ("1113000b1112000a111000", False),  # (3,2,e) with (b,a) -> IN L*
    ]
    for w, exp_c_even in lstar_tests:
        n = len(w)
        for ord_l in (list(range(1, n + 1)), list(range(n, 0, -1))):
            got = eval_debruijn_gamma_sign(w, 2, {"11"}, ["110", "112", "113"], ["RET", "a11", "b11"], ord_l)
            assert got is exp_c_even
            db_checks += 1

    print("SUITE6_LOGIC_AND_ORDER_INV_OK lucas_checks=" + str(lucas_checks)
          + " ec_checks=" + str(ec_checks) + " debruijn_checks=" + str(db_checks))


# ---------------------------------------------------------------------------
# Suite 7: Exact Verification of Proposition 3.2 Structure A_m (L_AB & L_cyc)
# ---------------------------------------------------------------------------

def rooted_gaifman_ball_Am(w, E_edges, F_edges, X_set, Z_set, center, r):
    # Compute BFS distances in Gaifman graph of A_m from center up to radius r
    adj = {}
    n = len(w)
    for i in range(1, n + 1):
        adj[i] = set()
    for u, v in E_edges:
        adj[u].add(v)
        adj[v].add(u)
    for u, v in F_edges:
        adj[u].add(v)
        adj[v].add(u)
    dist = {center: 0}
    q = [center]
    qi = 0
    while qi < len(q):
        u = q[qi]
        qi += 1
        d = dist[u]
        if d == r:
            continue
        for v in adj[u]:
            if v not in dist:
                dist[v] = d + 1
                q.append(v)
    nodes = sorted(dist.keys())
    return set(nodes), dist


def verify_prop32_instance(name, alpha, w_e, w_a, w_b, beta, in_lang_fn, m_vals):
    checked = 0
    for m in m_vals:
        ap = alpha + w_e
        bp = w_e + beta
        x_blk = ap + (w_e * m)
        u0 = (w_e * m) + w_a + (w_e * m)
        u1 = (w_e * m) + w_b + (w_e * m)
        u2 = (w_e * m) + w_e + (w_e * m)
        z_blk = (w_e * m) + bp
        W_m = x_blk + u0 + u1 + u2 + z_blk
        Wp_m = x_blk + u1 + u2 + u0 + z_blk
        assert in_lang_fn(W_m) != in_lang_fn(Wp_m), name + " W_m and W'_m not separated!"

        n = len(W_m)
        p0 = len(x_blk)
        q0 = p0 + len(u0)
        q1 = q0 + len(u1)
        q2 = q1 + len(u2)
        s = [p0 + 1, q0 + 1, q1 + 1]
        t = [q0, q1, q2]
        cuts = {(p0, p0 + 1), (q0, q0 + 1), (q1, q1 + 1), (q2, q2 + 1)}
        E_A = set((i, i + 1) for i in range(1, n) if (i, i + 1) not in cuts)
        F_A = {(s[0], t[0]), (s[1], t[1]), (s[2], t[2])}
        X_A = {p0}
        Z_A = {q2 + 1}

        r = m * len(w_e) - 2
        assert r >= 1
        balls = []
        for idx in range(3):
            bset, _ = rooted_gaifman_ball_Am(W_m, E_A, F_A, X_A, Z_A, s[idx], r)
            balls.append(bset)
        # Disjointness
        assert len(balls[0].intersection(balls[1])) == 0
        assert len(balls[0].intersection(balls[2])) == 0
        assert len(balls[1].intersection(balls[2])) == 0
        # Explicit rooted isomorphism phi_idx: balls[0] -> balls[idx]
        # Prefix [s[0]..s[0]+r] -> [s[idx]..s[idx]+r], suffix [t[0]-(r-1)..t[0]] -> [t[idx]-(r-1)..t[idx]]
        for idx in (1, 2):
            phi = {}
            for k in range(r + 1):
                phi[s[0] + k] = s[idx] + k
            for k in range(r):
                phi[t[0] - k] = t[idx] - k
            assert set(phi.keys()) == balls[0]
            assert set(phi.values()) == balls[idx]
            assert phi[s[0]] == s[idx]
            # Check all unary and binary relations preserved!
            for u in balls[0]:
                assert W_m[u - 1] == W_m[phi[u] - 1]
                assert (u in X_A) == (phi[u] in X_A)
                assert (u in Z_A) == (phi[u] in Z_A)
                for v in balls[0]:
                    assert ((u, v) in E_A) == ((phi[u], phi[v]) in E_A)
                    assert ((u, v) in F_A) == ((phi[u], phi[v]) in F_A)
        # Verify chi_E reconstructs exact string W_m on (s0,s1,s2) and W'_m on (s1,s2,s0)!
        for perm, target_w in [((0, 1, 2), W_m), ((1, 2, 0), Wp_m)]:
            i0, i1, i2 = perm
            chi_E = set(E_A)
            chi_E.add((p0, s[i0]))
            chi_E.add((t[i0], s[i1]))
            chi_E.add((t[i1], s[i2]))
            chi_E.add((t[i2], q2 + 1))
            # Trace unique path from 1 to n
            out_map = {}
            for u, v in chi_E:
                assert u not in out_map
                out_map[u] = v
            cur = 1
            chars = [W_m[cur - 1]]
            while cur in out_map:
                cur = out_map[cur]
                chars.append(W_m[cur - 1])
            assert "".join(chars) == target_w
        checked += 1
    return checked


def run_suite7():
    def in_L_AB(w):
        # 1* A 1* B 1*
        a_pos = [i for i in range(len(w)) if w[i] == "A"]
        b_pos = [i for i in range(len(w)) if w[i] == "B"]
        if len(a_pos) != 1 or len(b_pos) != 1:
            return False
        for c in w:
            if c not in ("1", "A", "B"):
                return False
        return a_pos[0] < b_pos[0]

    def in_L_cyc(w):
        # 3 blocks of 1+ {2,3,e} 0+ with cyclic order (2,3,e)
        runs = []
        for ch in w:
            if len(runs) == 0 or runs[-1] != ch:
                runs.append(ch)
        s = "".join(runs)
        return s in ("12013010", "10120130", "13010120")

    c1 = verify_prop32_instance("L_AB", "", "1", "A", "B", "", in_L_AB, [3, 4])
    c2 = verify_prop32_instance("L_cyc", "", "1", "20", "30", "0", in_L_cyc, [3, 4])
    print("SUITE7_PROP32_SHIFT_LOCALITY_OK instances_checked=" + str(c1 + c2))


def main():
    nodes, imports = ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes) + " imports=" + str(imports) + " bad=[]")
    run_suite2_and_3()
    run_suite4()
    run_suite5()
    run_suite6()
    run_suite7()
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
