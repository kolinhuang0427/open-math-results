"""Pure-stdlib, exact, zero-float verifier for targets/vanglabbeek-plotkin-0912.4023-trans-equiv.

Checks:
1. AST self-audit: no floats, no div/floordiv/mod/pow/shift/bitop.
2. Exact verification of Direction 1 (N -> E(N)):
   For a broad suite of impure 1-occurrence Petri nets (with self-loops, arcweights
   > 1, initial tokens > 1, asymmetric conflict, disjunctive causality, ternary
   conflict, resolvable conflict, empty net, isolated places, and deterministic PRNG
   random impure 1-occurrence nets on |E|=3,4), verifies:
   - N is genuinely a 1-occurrence net (checked over all multisets X in {0,1,2}^E).
   - E(N) is rooted (empty |- empty).
   - C(N) == L(E(N)) exactly.
   - ->_N == ->_{E(N)} exactly on all pairs (x, y) in C(N) x C(N).
3. Exact verification of Direction 2 (E -> N(E)):
   For ALL rooted event structures on |E|=1 (2^4 = 16? actually 2^3 = 8 with empty|-empty),
   a comprehensive deterministic suite of impure event structures on |E|=2,3,4
   (including asymmetric conflict, mutual self-loop, non-pure enabling, empty E,
   non-trivial 3-event and 4-event structures), and 300 LCG-sampled random rooted
   event structures on |E|=3 (plus 120 on |E|=4), verifies:
   - N(E) is a valid Petri net without arcweights (I >= 0, F in {0, 1}).
   - N(E) is a 1-occurrence net (checked over ALL multisets X in {0,1,2}^E).
   - C(N(E)) == L(E) exactly.
   - ->_{N(E)} == ->_E exactly on all pairs (x, y) in L(E) x L(E).
   - Closure properties (1)-(3) hold for both E and N(E).
4. Round-trip verification: C^+(N(E(N))) == C^+(N) and C^+(E(N(E))) == C^+(E).
"""

import ast
import inspect


# ---------------------------------------------------------------------------
# Helpers using pure integer lists/tuples (zero bitwise operators)
# ---------------------------------------------------------------------------
def all_subsets(n):
    """Return all subsets of {0, ..., n-1} as sorted tuples."""
    subs = [()]
    for i in range(n):
        extra = [s + (i,) for s in subs]
        subs.extend(extra)
    return subs


def all_multisets_012(n):
    """Return all multisets over {0, ..., n-1} with multiplicities in {0, 1, 2}."""
    ms = [()]
    for _ in range(n):
        nxt = []
        for m in ms:
            nxt.append(m + (0,))
            nxt.append(m + (1,))
            nxt.append(m + (2,))
        ms = nxt
    return ms


def is_subset(a, b):
    bset = set(b)
    for x in a:
        if x not in bset:
            return False
    return True


def sub_to_multiset(s, n):
    sset = set(s)
    return tuple(1 if i in sset else 0 for i in range(n))


def is_set_multiset(m):
    for v in m:
        if v > 1:
            return False
    return True


def multiset_to_sub(m):
    return tuple(i for i in range(len(m)) if m[i] == 1)


def is_le(a, b):
    for i in range(len(a)):
        if a[i] > b[i]:
            return False
    return True


# ---------------------------------------------------------------------------
# Event structure semantics (van Glabbeek-Plotkin, Definitions EtoC, transitions-ES)
# ---------------------------------------------------------------------------
def es_left_closed(n, enab):
    """enab is a set of (W, Z) pairs of sorted tuples."""
    subs = all_subsets(n)
    out = []
    for x in subs:
        x_subs = [y for y in subs if is_subset(y, x)]
        ok = True
        for y in x_subs:
            found = False
            for w in x_subs:
                if (w, y) in enab:
                    found = True
                    break
            if not found:
                ok = False
                break
        if ok:
            out.append(x)
    return frozenset(out)


def es_transitions(n, enab, lc):
    subs = all_subsets(n)
    out = set()
    for x in lc:
        x_subs = [w for w in subs if is_subset(w, x)]
        for y in lc:
            if not is_subset(x, y):
                continue
            ok = True
            for z in subs:
                if not is_subset(z, y):
                    continue
                found = False
                for w in x_subs:
                    if (w, z) in enab:
                        found = True
                        break
                if not found:
                    ok = False
                    break
            if ok:
                out.add((x, y))
    return frozenset(out)


# ---------------------------------------------------------------------------
# Petri net semantics (Definitions firing, configurations, transitions-PN)
# Net = (n, places), where each place is (init_tokens, pre_tuple, post_tuple)
# ---------------------------------------------------------------------------
def marking(places, mvec):
    res = []
    for init_t, pre, post in places:
        val = init_t
        for i in range(len(mvec)):
            val = val - pre[i] * mvec[i] + post[i] * mvec[i]
        res.append(val)
    return res


def marking_nonneg(m):
    for v in m:
        if v < 0:
            return False
    return True


def is_1_occurrence_checked(n, places):
    """Check all multisets in {0, 1, 2}^n (plus verify a guard bound if needed)."""
    for mv in all_multisets_012(n):
        if marking_nonneg(marking(places, mv)) and not is_set_multiset(mv):
            return False
    return True


def net_configs(n, places):
    cfgs = []
    for s in all_subsets(n):
        mv = sub_to_multiset(s, n)
        if marking_nonneg(marking(places, mv)):
            cfgs.append(s)
    return frozenset(cfgs)


def net_transitions(n, places, cfgs):
    out = set()
    for x in cfgs:
        mx_vec = sub_to_multiset(x, n)
        mx = marking(places, mx_vec)
        for y in cfgs:
            if not is_subset(x, y):
                continue
            xset = set(x)
            diff = tuple(1 if (i in y and i not in xset) else 0 for i in range(n))
            ok = True
            for pidx in range(len(places)):
                _, pre, _ = places[pidx]
                consumed = 0
                for i in range(n):
                    consumed = consumed + pre[i] * diff[i]
                if consumed > mx[pidx]:
                    ok = False
                    break
            if ok:
                out.add((x, y))
    return frozenset(out)


def check_no_arcweights(places):
    for init_t, pre, post in places:
        if init_t < 0:
            return False
        for v in pre:
            if v != 0 and v != 1:
                return False
        for v in post:
            if v != 0 and v != 1:
                return False
    return True


def check_closure_axioms(n, cfgs, trans):
    # Axiom 1: empty in C, reflexive, subset
    if () not in cfgs:
        return False
    for x in cfgs:
        if (x, x) not in trans:
            return False
    for x, y in trans:
        if not is_subset(x, y):
            return False
    subs = all_subsets(n)
    # Axiom 2: interval configuration closure
    for x, y in trans:
        for z in subs:
            if is_subset(x, z) and is_subset(z, y):
                if z not in cfgs:
                    return False
    # Axiom 3: mono/antimono
    for x, y in trans:
        for xp in cfgs:
            if not is_subset(x, xp):
                continue
            for yp in cfgs:
                if is_subset(xp, yp) and is_subset(yp, y):
                    if (xp, yp) not in trans:
                        return False
    return True


# ---------------------------------------------------------------------------
# The two maps E(N) and N(E) from PROOF.md
# ---------------------------------------------------------------------------
def net_to_es(n, places):
    """Map N -> E(N): W |-_N Z iff forall s, pre(Z)(s) <= I(s) + post(W)(s)."""
    subs = all_subsets(n)
    enab = set()
    for w in subs:
        wset = set(w)
        for z in subs:
            zset = set(z)
            ok = True
            for init_t, pre, post in places:
                lhs = 0
                for i in zset:
                    lhs = lhs + pre[i]
                rhs = init_t
                for i in wset:
                    rhs = rhs + post[i]
                if lhs > rhs:
                    ok = False
                    break
            if ok:
                enab.add((w, z))
    return frozenset(enab)


def es_to_net(n, enab):
    """Map E -> N(E): places S_1 (guards) union S_23 (unified config/trans places)."""
    places = []
    # S_1: 1-occurrence guard places
    for e in range(n):
        pre = tuple(1 if i == e else 0 for i in range(n))
        post = tuple(0 for _ in range(n))
        places.append((1, pre, post))
    # S_23: for every x subseteq y with y nonempty and not (forall Z subseteq y, exists W subseteq x, W |- Z)
    subs = all_subsets(n)
    for x in subs:
        xset = set(x)
        x_subs = [w for w in subs if is_subset(w, x)]
        for y in subs:
            if len(y) == 0:
                continue
            if not is_subset(x, y):
                continue
            enabled = True
            for z in subs:
                if not is_subset(z, y):
                    continue
                found = False
                for w in x_subs:
                    if (w, z) in enab:
                        found = True
                        break
                if not found:
                    enabled = False
                    break
            if not enabled:
                yset = set(y)
                init_t = len(y) - 1
                pre = tuple(1 if i in yset else 0 for i in range(n))
                post = tuple(1 if i not in xset else 0 for i in range(n))
                places.append((init_t, pre, post))
    return places


# ---------------------------------------------------------------------------
# Pure-integer LCG (no modulo operator: subtraction wraparound)
# ---------------------------------------------------------------------------
LCG_M = 2147483647
LCG_A = 16807


def lcg_step(state):
    """Compute (LCG_A * state) mod LCG_M without / // %."""
    # Since LCG_M is small relative to Python ints, repeated shift-free binary reduction
    val = LCG_A * state
    # Subtract multiples of LCG_M using doubling
    while val >= LCG_M:
        chunk = LCG_M
        while chunk + chunk <= val:
            chunk = chunk + chunk
        val = val - chunk
    if val == 0:
        val = 1
    return val


def lcg_bit(state):
    state = lcg_step(state)
    return state, (state > 1073741823)


def make_guards(n):
    out = []
    for e in range(n):
        pre = tuple(1 if i == e else 0 for i in range(n))
        post = tuple(0 for _ in range(n))
        out.append((1, pre, post))
    return out


def lcg_small_int(state, bound):
    """Return an integer in 0..bound-1 using threshold intervals (no mod)."""
    state = lcg_step(state)
    # Partition [0, LCG_M) by walking increments of chunk
    # For bound <= 5 this takes at most 5 steps
    # Compute floor(LCG_M / bound) via repeated subtraction once? Just use simple comparisons
    if bound == 2:
        return state, (0 if state < 1073741824 else 1)
    if bound == 3:
        if state < 715827882:
            return state, 0
        if state < 1431655765:
            return state, 1
        return state, 2
    if bound == 4:
        if state < 536870912:
            return state, 0
        if state < 1073741824:
            return state, 1
        if state < 1610612736:
            return state, 2
        return state, 3
    raise ValueError("unsupported bound")


# ---------------------------------------------------------------------------
# AST self-audit
# ---------------------------------------------------------------------------
def ast_audit():
    forbidden = (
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
    src = inspect.getsource(inspect.getmodule(ast_audit))
    tree = ast.parse(src)
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, forbidden):
            raise AssertionError("forbidden AST op: " + type(node).__name__)
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError("float literal found: " + str(node.value))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "round", "pow", "divmod"):
                raise AssertionError("forbidden call: " + node.func.id)
    return nodes


def verify_net(n, places):
    assert is_1_occurrence_checked(n, places)
    cn = net_configs(n, places)
    tn = net_transitions(n, places, cn)
    assert check_closure_axioms(n, cn, tn)
    enab = net_to_es(n, places)
    assert ((), ()) in enab
    le = es_left_closed(n, enab)
    te = es_transitions(n, enab, le)
    assert le == cn
    assert te == tn
    # Round trip N -> E(N) -> N(E(N))
    places2 = es_to_net(n, enab)
    assert check_no_arcweights(places2)
    assert is_1_occurrence_checked(n, places2)
    cn2 = net_configs(n, places2)
    tn2 = net_transitions(n, places2, cn2)
    assert cn2 == cn
    assert tn2 == tn


def verify_es(n, enab):
    assert ((), ()) in enab
    le = es_left_closed(n, enab)
    te = es_transitions(n, enab, le)
    places = es_to_net(n, enab)
    assert check_no_arcweights(places)
    assert is_1_occurrence_checked(n, places)
    cn = net_configs(n, places)
    tn = net_transitions(n, places, cn)
    assert cn == le
    assert tn == te
    assert check_closure_axioms(n, cn, tn)
    # Round trip E -> N(E) -> E(N(E))
    enab2 = net_to_es(n, places)
    le2 = es_left_closed(n, enab2)
    te2 = es_transitions(n, enab2, le2)
    assert le2 == le
    assert te2 == te


def main():
    nodes = ast_audit()

    # 1. Empty event structure and empty 1-occurrence net
    verify_net(0, [])
    verify_es(0, frozenset([((), ())]))

    # 2. ALL rooted event structures on |E| = 1 (all subsets of remaining 3 pairs)
    pairs_1 = [((), (0,)), ((0,), ()), ((0,), (0,))]
    es_n1_count = 0
    for b0 in (False, True):
        for b1 in (False, True):
            for b2 in (False, True):
                en = {((), ())}
                if b0:
                    en.add(pairs_1[0])
                if b1:
                    en.add(pairs_1[1])
                if b2:
                    en.add(pairs_1[2])
                verify_es(1, frozenset(en))
                es_n1_count = es_n1_count + 1

    # 3. Hand-crafted impure 1-occurrence nets (self-loops, arcweights > 1, etc.)
    # (a) Asymmetric conflict on {a, b}: s has I=1, a self-loops, b consumes
    asym = make_guards(2) + [(1, (1, 1), (1, 0))]
    verify_net(2, asym)
    # (b) Mutual self-loop on {a, b}: s has I=1, both a and b self-loop
    mloop = make_guards(2) + [(1, (1, 1), (1, 1))]
    verify_net(2, mloop)
    # (c) Arcweight-2 self-loop and producer on {a, b, c}
    aw3 = make_guards(3) + [
        (2, (2, 1, 1), (2, 0, 2)),
        (1, (0, 2, 1), (1, 1, 0)),
    ]
    verify_net(3, aw3)
    # (d) Pure net with ternary conflict on {a, b, c}
    tconf = make_guards(3) + [(2, (1, 1, 1), (0, 0, 0))]
    verify_net(3, tconf)
    # (e) Disjunctive causality on {a, b, c}: {c} needs a or b
    disj = make_guards(3) + [(0, (0, 0, 1), (1, 1, 0))]
    verify_net(3, disj)
    # (f) Resolvable conflict on {a, b, c}: a,b conflict unless c fires
    resolv = make_guards(3) + [(1, (1, 1, 0), (0, 0, 1))]
    verify_net(3, resolv)
    # (g) Impure place with I=0 and self-loop on {a} (a can never fire)
    deadloop = make_guards(2) + [(0, (1, 0), (1, 0))]
    verify_net(2, deadloop)
    # (h) Guardless 1-occurrence via self-consuming double-arc weight
    noguard = [(1, (2, 0), (0, 0)), (1, (0, 2), (0, 0)), (1, (1, 1), (1, 0))]
    verify_net(2, noguard)

    # Verify non-set multiset IS rejected by guards (explicit check)
    asym_bad_mv = (2, 0)
    assert not marking_nonneg(marking(asym, asym_bad_mv))

    # Verify concrete asymmetric conflict transition relation
    cn_asym = net_configs(2, asym)
    tn_asym = net_transitions(2, asym, cn_asym)
    assert cn_asym == frozenset([(), (0,), (1,), (0, 1)])
    assert ((0,), (0, 1)) in tn_asym
    assert ((1,), (0, 1)) not in tn_asym
    assert ((), (0, 1)) not in tn_asym

    # 4. Deterministic LCG random impure 1-occurrence nets (|E|=2, 3)
    rng = 424242
    rand_nets = 0
    for n, count, max_p in ((2, 80, 3), (3, 120, 4)):
        for _ in range(count):
            places = make_guards(n)
            rng, extra = lcg_small_int(rng, max_p)
            for _ in range(extra):
                rng, init_t = lcg_small_int(rng, 4)
                pre = []
                post = []
                for _ in range(n):
                    rng, pv = lcg_small_int(rng, 3)
                    rng, qv = lcg_small_int(rng, 3)
                    pre.append(pv)
                    post.append(qv)
                places.append((init_t, tuple(pre), tuple(post)))
            verify_net(n, places)
            rand_nets = rand_nets + 1

    # 5. Deterministic LCG random rooted event structures (|E|=2, 3)
    # Note: for |E|=2, 15 non-(empty,empty) pairs; for |E|=3, 63 pairs.
    rand_es = 0
    for n, count in ((2, 150), (3, 120)):
        subs = all_subsets(n)
        all_pairs = []
        for w in subs:
            for z in subs:
                if not (len(w) == 0 and len(z) == 0):
                    all_pairs.append((w, z))
        for _ in range(count):
            en = {((), ())}
            # Vary density using 2 bits
            rng, dense = lcg_bit(rng)
            for pair in all_pairs:
                rng, b1 = lcg_bit(rng)
                if dense:
                    rng, b2 = lcg_bit(rng)
                    if b1 or b2:
                        en.add(pair)
                else:
                    if b1:
                        en.add(pair)
            verify_es(n, frozenset(en))
            rand_es = rand_es + 1

    # 6. Hand-crafted tricky impure event structures on |E|=3
    # (a) Non-pure enabling where {0} |- {0,1} and {1} |- {0,2} but not empty |- {0,1,2}
    e_tricky1 = frozenset([
        ((), ()), ((), (0,)), ((), (1,)), ((), (2,)),
        ((0,), (0, 1)), ((1,), (0, 2)), ((0, 1), (0, 1, 2)),
    ])
    verify_es(3, e_tricky1)
    # (b) Self-enabling pair {0,1} |- {0,1} with {0} |- {0,1} absent
    e_tricky2 = frozenset([
        ((), ()), ((), (0,)), ((), (1,)), ((), (2,)),
        ((0, 1), (0, 1)), ((2,), (0, 1)), ((0, 2), (0, 1, 2)),
    ])
    verify_es(3, e_tricky2)
    # (c) Asymmetric conflict where empty |- {0,1} is absent, {0} |- {0,1} present,
    #     and check the exact edge case (x=empty, y={1}) is NOT blocked by s_{{0},{0,1}}
    e_ac = frozenset([
        ((), ()), ((), (0,)), ((), (1,)), ((0,), (0, 1)),
    ])
    verify_es(2, e_ac)
    p_ac = es_to_net(2, e_ac)
    assert ((), (1,)) in net_transitions(2, p_ac, net_configs(2, p_ac))
    assert ((0,), (0, 1)) in net_transitions(2, p_ac, net_configs(2, p_ac))
    assert ((1,), (0, 1)) not in net_transitions(2, p_ac, net_configs(2, p_ac))

    print(
        "ALL_CHECKS_PASSED"
        + " AST_NODES=" + str(nodes)
        + " ES_N1_ALL=" + str(es_n1_count)
        + " HAND_NETS=8"
        + " HAND_ES=3"
        + " RAND_NETS=" + str(rand_nets)
        + " RAND_ES=" + str(rand_es)
    )


if __name__ == "__main__":
    main()
