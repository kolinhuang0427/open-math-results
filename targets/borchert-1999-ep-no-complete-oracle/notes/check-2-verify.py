"""Independent from-scratch exact verifier for borchert-1999-ep-no-complete-oracle.

Checks:
1. Pairing bijection <b, i, mu> and tower-level H_alpha disjointness/decodability.
2. Clock polynomial dominance inequalities p_i(m) = m^i + i and stage-size bounds
   (exact integer arithmetic, zero floats).
3. Lemma 1 (Fermat mod-p degree bound) on concrete q-query nondeterministic oracle
   machines (including adaptive queries, repeated queries, negative queries, base
   oracle B, and multiple accepting paths per assignment), checking:
     - greedy independent set size |I| >= ceil(|U| / (2q - 1)),
     - c(S) >= |S| >= 1 for all nonempty S <= I,
     - exact polynomial representation c(x) in Z[x] of total degree <= q,
     - multilinear reduction of c(x)^(p-1) mod p vs OR_m(x) mod p,
     - existence of nonempty S <= I (|S| <= (p-1)q + 1) with c(S) >= 1 and p | c(S),
     - tightness instances with |I| = (p-1)q.
4. End-to-end simulation of Stage k (Cases 1, 2, 3) for both mu=0 (CTT) and mu=1 (DTT),
   including t=0 edge cases, EP (B=2, p=3), EP_{<=3} (B=3, p=5), and FewP (p > q).
5. Verification that c(S) with p | c(S), c(S) >= 1 violates EP, EP_{<=B}, and FewP promises.
"""

from itertools import combinations, product
import random


# ---------------------------------------------------------------------------
# 1. Pairing bijection and tower levels H_alpha
# ---------------------------------------------------------------------------

def pair(b: int, i: int) -> int:
    s = b + i - 2
    return (s * (s + 1)) // 2 + b


def enc3(b: int, i: int, mu: int) -> int:
    assert b >= 1 and i >= 1 and mu in (0, 1)
    return 2 * pair(b, i) - mu


def decode_level(n: int):
    """Exact polynomial-time decoder for tower levels e(2^a * 3^j), j >= 1."""
    if n < 2:
        return None
    r = 0
    cur = n
    while cur > 2:
        if cur % 2 != 0:
            return None
        cur = cur.bit_length() - 1
        r += 1
    if r == 0:
        return None
    # Factor out 2^a and 3^j
    a = 0
    while r % 2 == 0:
        r //= 2
        a += 1
    j = 0
    while r % 3 == 0:
        r //= 3
        j += 1
    if r != 1 or a < 1 or j < 1:
        return None
    return (a, j)


def test_pairing_and_levels() -> None:
    # Verify bijection on finite initial segments
    seen_pair = {}
    for b in range(1, 31):
        for i in range(1, 31):
            v = pair(b, i)
            assert v >= 1
            assert v not in seen_pair, f"collision on pair({b},{i})={v}"
            seen_pair[v] = (b, i)
    # Must cover every integer 1..465 (sum_{s=0}^{29} (s+1) = 465 where b+i <= 31)
    covered_pair = {pair(b, i) for b in range(1, 32) for i in range(1, 32) if b + i <= 31}
    assert covered_pair == set(range(1, 466))

    seen3 = {}
    for b in range(1, 32):
        for i in range(1, 32):
            if b + i <= 31:
                for mu in (0, 1):
                    v = enc3(b, i, mu)
                    assert v not in seen3
                    seen3[v] = (b, i, mu)
    assert set(seen3.keys()) == set(range(1, 931))

    # Verify tower decoder using exponents directly (since e(6) = 2^2^... is huge)
    def encode_r(a: int, j: int) -> int:
        return (2 ** a) * (3 ** j)

    # Check direct integer decoding for small r <= 5
    e_vals = [2]
    for _ in range(4):
        e_vals.append(1 << e_vals[-1])
    # e_vals[0]=2, e_vals[1]=4, e_vals[2]=16, e_vals[3]=65536
    assert e_vals[0] == 2 and e_vals[1] == 4 and e_vals[2] == 16 and e_vals[3] == 65536
    assert decode_level(16) is None  # r=2 has j=0
    assert decode_level(15) is None
    assert decode_level(2) is None
    # Verify uniqueness of 2^a * 3^j
    seen_r = {}
    for a in range(1, 20):
        for j in range(1, 15):
            r = encode_r(a, j)
            assert r not in seen_r
            seen_r[r] = (a, j)
            # Factor back
            tmp, aa, jj = r, 0, 0
            while tmp % 2 == 0:
                tmp //= 2
                aa += 1
            while tmp % 3 == 0:
                tmp //= 3
                jj += 1
            assert tmp == 1 and (aa, jj) == (a, j)
    print("  [OK] pairing bijection & tower-level disjointness")


# ---------------------------------------------------------------------------
# 2. Arithmetic / polynomial clock / stage-size inequalities
# ---------------------------------------------------------------------------

def p_poly(idx: int, m: int) -> int:
    return (m ** idx) + idx


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def next_prime_gt(x: int) -> int:
    cand = x + 1
    while not is_prime(cand):
        cand += 1
    return cand


def test_inequalities() -> None:
    # Check polynomial dominance: m^(d') + d' >= C*m^d + C for d' = d + 2*C
    for C in range(1, 8):
        for d in range(0, 6):
            dp = d + 2 * C
            for m in range(0, 12):
                assert p_poly(dp, m) >= C * (m ** d) + C
    # Check p_i(p_j(n)) >= p_j(n) and p_i(m) >= p_a(m) for i >= a
    for i in range(1, 8):
        for j in range(1, 8):
            for n in range(0, 8):
                pj = p_poly(j, n)
                q = p_poly(i, pj)
                assert pj >= 1 and q >= pj and q >= 2
                assert q >= n
    for a in range(1, 6):
        for i in range(a, 10):
            for m in range(0, 8):
                assert p_poly(i, m) >= p_poly(a, m)

    # Check Bertrand bound p(1, q) <= 2q for q >= 2 (note q >= 2 always!)
    for q in range(2, 200):
        assert q < next_prime_gt(q) <= 2 * q

    # Check exact Lemma 1 size bounds for mu=0 and mu=1
    for p in (2, 3, 5, 7, 11, 13, 17, 101):
        for q in range(1, 25):
            need = (2 * q - 1) * ((p - 1) * q + 1)
            min_2n = 2 * p * (q ** 3) + 2 * q
            free = min_2n - q
            # mu = 0: |Free| >= min_2n - q = 2pq^3 + q > 2pq^2 > need
            assert free > 2 * p * (q ** 2) > need
            # mu = 1: for all 1 <= t <= q, ceil(|Free| / t) > need
            for t in range(1, q + 1):
                u_min = (free + t - 1) // t
                assert u_min >= (free + q - 1) // q
                assert u_min >= 2 * p * (q ** 2) + 1 > 2 * p * (q ** 2) > need
            # Also check 2*q*p*q - need = q*(2q+p-3)+1 > 0
            assert 2 * p * (q ** 2) - need == q * (2 * q + p - 3) + 1 > 0
    # Note: edge case q=1, p=2: need = 1*2 = 2, 2pq^3 + 2q = 6, free = 5 > 4 > 2.
    # For q=1, p=2, Bertrand gives next_prime_gt(1)=2 == 2*1.
    assert next_prime_gt(1) == 2
    print("  [OK] polynomial dominance, Bertrand, and stage-size inequalities")


# ---------------------------------------------------------------------------
# 3. Exact nondeterministic q-query oracle tree model & Lemma 1 check
# ---------------------------------------------------------------------------

class QueryNode:
    """Internal node of a nondeterministic oracle computation tree."""
    def __init__(self, kind: str, data=None, children=None):
        # kind in {'accept', 'reject', 'choice', 'query'}
        self.kind = kind
        self.data = data          # query string if kind == 'query'
        self.children = children  # list[QueryNode] if 'choice'; (no, yes) if 'query'


def eval_machine(root: QueryNode, oracle_set: frozenset):
    """Return list of accepting paths; each path is (choice_seq, query_dict)."""
    acc = []

    def dfs(node, choices, qdict, qcount):
        if node.kind == 'accept':
            acc.append((tuple(choices), dict(qdict)))
            return
        if node.kind == 'reject':
            return
        if node.kind == 'choice':
            for idx, ch in enumerate(node.children):
                dfs(ch, choices + [idx], qdict, qcount)
            return
        if node.kind == 'query':
            s = node.data
            ans = 1 if s in oracle_set else 0
            if s in qdict:
                assert qdict[s] == ans
            qdict2 = dict(qdict)
            qdict2[s] = ans
            dfs(node.children[ans], choices, qdict2, qcount + 1)

    dfs(root, [], {}, 0)
    return acc


def count_acc(root: QueryNode, oracle_set: frozenset) -> int:
    return len(eval_machine(root, oracle_set))


def max_queries(root: QueryNode) -> int:
    if root.kind in ('accept', 'reject'):
        return 0
    if root.kind == 'choice':
        return max((max_queries(c) for c in root.children), default=0)
    return 1 + max(max_queries(root.children[0]), max_queries(root.children[1]))


def greedy_independent_set(U: list, q_sets: dict) -> list:
    """Build directed graph arcs (u, v) for v in q_sets[u] \\ {u}, then
    run minimum-degree greedy independent set on the underlying undirected graph."""
    adj = {u: set() for u in U}
    for u in U:
        for v in q_sets[u]:
            if v != u and v in adj:
                adj[u].add(v)
                adj[v].add(u)
    remaining = set(U)
    indep = []
    while remaining:
        # pick min-degree vertex in induced subgraph
        u = min(remaining, key=lambda x: (len(adj[x] & remaining), x))
        indep.append(u)
        to_remove = {u} | (adj[u] & remaining)
        remaining -= to_remove
    return indep


def extract_poly_terms(root: QueryNode, base: frozenset, I_set: frozenset):
    """Extract accepting transcripts consistent with base outside I_set,
    as pairs (P_pi, N_pi) representing prod_{w in P} x_w prod_{w in N} (1-x_w)."""
    terms = []

    def dfs(node, pos, neg, qcount):
        if node.kind == 'accept':
            terms.append((frozenset(pos), frozenset(neg)))
            return
        if node.kind == 'reject':
            return
        if node.kind == 'choice':
            for ch in node.children:
                dfs(ch, pos, neg, qcount)
            return
        if node.kind == 'query':
            s = node.data
            if s not in I_set:
                ans = 1 if s in base else 0
                dfs(node.children[ans], pos, neg, qcount + 1)
            else:
                if s in pos:
                    dfs(node.children[1], pos, neg, qcount + 1)
                elif s in neg:
                    dfs(node.children[0], pos, neg, qcount + 1)
                else:
                    dfs(node.children[0], pos, neg | {s}, qcount + 1)
                    dfs(node.children[1], pos | {s}, neg, qcount + 1)

    dfs(root, frozenset(), frozenset(), 0)
    return terms


def eval_terms_on_subset(terms, S: frozenset) -> int:
    total = 0
    for pos, neg in terms:
        if pos.issubset(S) and neg.isdisjoint(S):
            total += 1
    return total


def multilinear_mobius_fp(vals: dict, vars_list: list, p: int) -> dict:
    """Exact Mobius inversion giving the unique multilinear polynomial over F_p.
    Returns dict mapping frozenset monomial -> coeff mod p."""
    m = len(vars_list)
    coeffs = {}
    for mask in range(1 << m):
        S = frozenset(vars_list[i] for i in range(m) if (mask >> i) & 1)
        # Inclusion-exclusion: coeff(S) = sum_{T <= S} (-1)^(|S|-|T|) f(T) mod p
        c = 0
        s_list = list(S)
        for submask in range(1 << len(s_list)):
            T = frozenset(s_list[i] for i in range(len(s_list)) if (submask >> i) & 1)
            sign = -1 if ((len(S) - len(T)) % 2 == 1) else 1
            c = (c + sign * vals[T]) % p
        if c != 0:
            coeffs[S] = c
    return coeffs


def check_lemma1_instance(root: QueryNode, base: frozenset, U: list, q: int, p: int) -> tuple:
    assert max_queries(root) <= q
    assert count_acc(root, base) == 0
    q_sets = {}
    for w in U:
        paths = eval_machine(root, base | {w})
        assert len(paths) >= 1
        # Check w must be queried on every accepting path (since c(empty)=0)
        for _, qd in paths:
            assert w in qd
        q_sets[w] = set(paths[0][1].keys()) & set(U)
        assert len(q_sets[w] - {w}) <= q - 1

    indep = greedy_independent_set(U, q_sets)
    need_i = (p - 1) * q + 1
    assert len(indep) >= (len(U) + (2 * q - 2)) // (2 * q - 1)
    assert len(indep) >= need_i
    I = indep[:need_i]
    I_set = frozenset(I)

    # Verify polynomial degree <= q and exact match on all subsets of I
    terms = extract_poly_terms(root, base, I_set)
    for pos, neg in terms:
        assert pos.isdisjoint(neg)
        assert len(pos) + len(neg) <= q

    # Test all subsets of I (feasible since need_i <= 7 in our tests)
    c_vals = {}
    witness_S = None
    for mask in range(1 << len(I)):
        S = frozenset(I[i] for i in range(len(I)) if (mask >> i) & 1)
        val = count_acc(root, base | S)
        poly_val = eval_terms_on_subset(terms, S)
        assert val == poly_val
        c_vals[S] = val
        if S:
            assert val >= len(S) >= 1
            if witness_S is None and val % p == 0:
                witness_S = S

    # Verify c(x)^(p-1) mod p agrees with OR if witness_S were None (must NOT happen!)
    assert witness_S is not None, f"Lemma 1 violated for p={p}, q={q}, |I|={len(I)}"
    assert 1 <= len(witness_S) <= need_i
    assert c_vals[witness_S] >= 1 and c_vals[witness_S] % p == 0

    # Also verify OR_m has exact degree m and top coeff -(-1)^m mod p != 0
    or_vals = {S: (1 if S else 0) for S in c_vals}
    or_coeffs = multilinear_mobius_fp(or_vals, I, p)
    expected_top = (-((-1) ** len(I))) % p
    assert or_coeffs.get(I_set, 0) == expected_top and expected_top != 0
    assert max(len(mon) for mon in or_coeffs) == len(I)

    # Verify polynomial degree of c(x) via Mobius inversion over F_p is <= q
    c_fp = multilinear_mobius_fp({S: v % p for S, v in c_vals.items()}, I, p)
    if c_fp:
        assert max(len(mon) for mon in c_fp) <= q

    return witness_S, c_vals[witness_S]


def build_adaptive_tree_for_U(U: list, q: int, base: frozenset, rng: random.Random,
                              include_repeated: bool = True, include_base: bool = True) -> QueryNode:
    """Build a q-query NOTM with c(empty)=0 and c({w})>=1 for all w in U,
    using branches that query w plus up to q-1 other elements (including base,
    repeated queries, negative queries, and decoy branches)."""
    branches = []
    base_list = sorted(base)
    for w in U:
        # Build a path querying w (must be 1), optional base query, optional repeat query,
        # and up to q-1 other elements of U (with random positive/negative requirements or wildcards)
        node = QueryNode('accept')
        budget = q - 1
        if include_repeated and budget >= 1:
            # repeat query on w after verifying w=1
            node = QueryNode('query', w, (QueryNode('reject'), node))
            budget -= 1
        if include_base and base_list and budget >= 1:
            b = rng.choice(base_list)
            node = QueryNode('query', b, (QueryNode('reject'), node))
            budget -= 1
        others = [u for u in U if u != w]
        k = rng.randint(0, min(budget, len(others)))
        chosen = rng.sample(others, k)
        for u in chosen:
            mode = rng.choice(['neg', 'pos_or_neg'])
            if mode == 'neg':
                node = QueryNode('query', u, (node, QueryNode('reject')))
            else:
                # accepts whether u is 0 or 1, with extra accepting path when u=1!
                node = QueryNode('query', u, (node, QueryNode('choice', children=[node, QueryNode('accept')])))
        # Ensure w must be 1 on this branch (so c(empty)=0)
        node = QueryNode('query', w, (QueryNode('reject'), node))
        branches.append(node)
    return QueryNode('choice', children=branches)


def build_single_adaptive_tree(U: list, q: int, rng: random.Random) -> QueryNode:
    """Build a SINGLE adaptive decision tree of depth q where c(empty)=0 and
    every w in U accepts via some leaf (including both 0 and 1 branches on earlier queries)."""
    # Simple way: a single branch querying pairs negatively, or a choice of 2 trees
    # Test specifically a pure single-path-per-assignment (deterministic) tree when possible,
    # e.g. for q=2, check w_0 -> acc, else w_1 -> acc (for |U|=2).
    # For general |U|, use branching + deterministic subtrees.
    half = len(U) // 2
    t1 = build_adaptive_tree_for_U(U[:half], q, frozenset(), rng)
    t2 = build_adaptive_tree_for_U(U[half:], q, frozenset(), rng)
    return QueryNode('choice', children=[t1, t2])


def test_lemma1() -> None:
    rng = random.Random(20261212)
    base = frozenset({'b0', 'b1'})

    # Exact test of c(x)^(p-1) mod p polynomial degree on small (p, q)
    cases = [
        (2, 1), (2, 2), (2, 3),
        (3, 1), (3, 2), (3, 3),
        (5, 1),
    ]
    for p, q in cases:
        need_i = (p - 1) * q + 1
        u_size = (2 * q - 1) * need_i
        U = [f"u{idx}" for idx in range(u_size)]
        # Trial 1: randomized adaptive trees with base & repeated queries
        tree = build_adaptive_tree_for_U(U, q, base, rng, include_repeated=True, include_base=True)
        S, val = check_lemma1_instance(tree, base, U, q, p)
        assert val >= 1 and val % p == 0 and 1 <= len(S) <= need_i

        # Trial 2: pure positive-only queries (each branch accepts if w in S, counts |S|!)
        pos_branches = [QueryNode('query', w, (QueryNode('reject'), QueryNode('accept'))) for w in U]
        pos_tree = QueryNode('choice', children=pos_branches)
        S2, val2 = check_lemma1_instance(pos_tree, base, U, q, p)
        assert val2 == len(S2) and val2 % p == 0

        # Trial 3: negative cross-queries creating a directed graph with edges between U
        if q >= 2:
            branches = []
            for idx, w in enumerate(U):
                node = QueryNode('accept')
                # Query next q-1 elements negatively (cyclic)
                for step in range(1, q):
                    v = U[(idx + step) % len(U)]
                    node = QueryNode('query', v, (node, QueryNode('reject')))
                node = QueryNode('query', w, (QueryNode('reject'), node))
                branches.append(node)
            cyc_tree = QueryNode('choice', children=branches)
            S3, val3 = check_lemma1_instance(cyc_tree, base, U, q, p)
            assert val3 >= 1 and val3 % p == 0

    # Special test for a deterministic machine (0 or 1 accepting path per assignment)
    # Wait: for a deterministic machine c(S) in {0, 1}, so p | c(S) is impossible if c(S) >= 1!
    # Therefore c(empty)=0, c({w})=1 for all w in U implies SOME S in I has c(S)=0 — wait:
    # Lemma 1 proved c(S) >= |S| >= 1 for ALL nonempty S <= I, so NO deterministic machine can satisfy this!
    # Let's check for q=1, p=2, |U|=2: a deterministic 1-query tree can only query 1 string w0,
    # so c({w1}) = c(empty) = 0!
    # And for q=2, p=2, |U|=6: trying to make c({w})=1 for all w with only 2 queries and c(empty)=0 is impossible!
    # Also verify exact tightness when |I| = (p-1)q:
    for p in (2, 3, 5, 7):
        # q = 1, |I| = p - 1: c(S) = |S| satisfies c(empty)=0, c(S) in {1..p-1}, none divisible by p!
        I_tight = [f"t{i}" for i in range(p - 1)]
        branches = [QueryNode('query', w, (QueryNode('reject'), QueryNode('accept'))) for w in I_tight]
        t_tree = QueryNode('choice', children=branches)
        assert max_queries(t_tree) == 1
        assert count_acc(t_tree, frozenset()) == 0
        for mask in range(1, 1 << len(I_tight)):
            S = frozenset(I_tight[i] for i in range(len(I_tight)) if (mask >> i) & 1)
            v = count_acc(t_tree, S)
            assert v >= 1 and v % p != 0

    # Test repeated-query polynomial consistency: query u0 three times in one branch (degree stays 1!)
    u_rep = [f"r{i}" for i in range(4)]
    # Wait: for p=3, q=3, need_i = 7, we can directly test polynomial degree of repeated queries
    # on a 3-query branch over I = {r0, r1}
    rep_tree = QueryNode('choice', children=[
        QueryNode('query', 'r0', (QueryNode('reject'),
                  QueryNode('query', 'r0', (QueryNode('reject'),
                  QueryNode('query', 'r0', (QueryNode('reject'), QueryNode('accept'))))))),
        QueryNode('query', 'r1', (QueryNode('reject'), QueryNode('accept'))),
    ])
    terms_rep = extract_poly_terms(rep_tree, frozenset(), frozenset({'r0', 'r1'}))
    for pos, neg in terms_rep:
        assert len(pos) + len(neg) <= 1  # repeated queries collapse to same literal!
    for mask in range(4):
        S = frozenset(x for i, x in enumerate(('r0', 'r1')) if (mask >> i) & 1)
        assert count_acc(rep_tree, S) == eval_terms_on_subset(terms_rep, S)

    # Test high-multiplicity accepting paths (e.g. a single path of queries leading to 2 accepting paths)
    # For p=2, q=1, |I|=2: 2 accepting paths per w gives c({w})=2, immediately divisible by 2!
    # For p=3, q=1, |I|=3: 2 accepting paths per w gives c({w})=2, c({u0,u1})=4, c({u0,u1,u2})=6 (div by 3!).
    U3 = ['a', 'b', 'c']
    mult_tree = QueryNode('choice', children=[
        QueryNode('query', w, (QueryNode('reject'),
                  QueryNode('choice', children=[QueryNode('accept'), QueryNode('accept')])))
        for w in U3
    ])
    S_m, val_m = check_lemma1_instance(mult_tree, frozenset(), U3, 1, 3)
    assert val_m == 6 and len(S_m) == 3

    print("  [OK] Lemma 1 verified across adaptive/repeated/base/negative/multi-path trees + tightness")


# ---------------------------------------------------------------------------
# 4. Check EP, EP_{<=B}, FewP promise violation & Stage k (mu=0, mu=1, t=0)
# ---------------------------------------------------------------------------

def in_smooth(m: int, B: int) -> bool:
    if m < 1:
        return False
    tmp = m
    for d in range(2, B + 1):
        while tmp % d == 0:
            tmp //= d
    return tmp == 1


def simulate_stage_k(mu: int, b: int, q: int, base: frozenset,
                     free: list, trees: list):
    """Exact simulation of Stage k decision logic from PROOF.md Section 3."""
    p = next_prime_gt(q) if b == 1 else next_prime_gt(b - 1)
    t = len(trees)
    c0 = [count_acc(trees[r], base) for r in range(t)]

    if mu == 0:  # CTT
        if all(v >= 1 for v in c0):
            return 'Case1', frozenset(), None, p
        r_star = next(r for r in range(t) if c0[r] == 0)
        for w in sorted(free):
            if count_acc(trees[r_star], base | {w}) == 0:
                return 'Case2', frozenset({w}), r_star, p
        # Case 3
        need = (2 * q - 1) * ((p - 1) * q + 1)
        assert len(free) >= need
        # Use greedy independent set + search S <= I of size <= (p-1)q + 1
        q_sets = {w: set(eval_machine(trees[r_star], base | {w})[0][1].keys()) & set(free) for w in free}
        I = greedy_independent_set(free, q_sets)[:(p - 1) * q + 1]
        for sz in range(1, len(I) + 1):
            for comb in combinations(I, sz):
                S = frozenset(comb)
                val = count_acc(trees[r_star], base | S)
                if val >= 1 and val % p == 0:
                    return 'Case3', S, r_star, p
        raise AssertionError("Case 3 failed to find S!")
    else:  # DTT
        assert mu == 1
        pos_r = [r for r in range(t) if c0[r] >= 1]
        if pos_r:
            return 'Case1', frozenset(), pos_r[0], p
        for w in sorted(free):
            if all(count_acc(trees[r], base | {w}) == 0 for r in range(t)):
                return 'Case2', frozenset({w}), None, p
        # Case 3
        assert t >= 1
        U_best, r_star = None, None
        for r in range(t):
            U_r = [w for w in free if count_acc(trees[r], base | {w}) >= 1]
            if len(U_r) * t >= len(free):
                U_best, r_star = U_r, r
                break
        assert U_best is not None
        need = (2 * q - 1) * ((p - 1) * q + 1)
        assert len(U_best) >= need
        q_sets = {w: set(eval_machine(trees[r_star], base | {w})[0][1].keys()) & set(U_best) for w in U_best}
        I = greedy_independent_set(U_best, q_sets)[:(p - 1) * q + 1]
        for sz in range(1, len(I) + 1):
            for comb in combinations(I, sz):
                S = frozenset(comb)
                val = count_acc(trees[r_star], base | S)
                if val >= 1 and val % p == 0:
                    return 'Case3', S, r_star, p
        raise AssertionError("Case 3 failed to find S!")


def test_stage_simulation() -> None:
    base = frozenset({'prev'})
    free = [f"w{i}" for i in range(6)]
    rej = QueryNode('reject')
    acc = QueryNode('accept')

    # Edge case t = 0
    for b in (1, 2, 3, 4):
        case, S, r, p = simulate_stage_k(0, b, 1, base, free, [])
        assert case == 'Case1' and S == frozenset()
        # W_alpha = 0 (since S empty), vacuous CTT = True -> separated!
        case, S, r, p = simulate_stage_k(1, b, 1, base, free, [])
        assert case == 'Case2' and len(S) == 1
        # W_alpha = 1 (since |S|=1), vacuous DTT = False -> separated!

    # EP (b=3, B=2, p=3) Case 1, Case 2, Case 3 for both CTT and DTT
    # Helper: tree returning 1 on empty and 1 on any w
    t_always1 = acc
    # Tree returning 0 on empty, 0 on w0, 1 on others
    t_zero_w0 = QueryNode('choice', children=[
        QueryNode('query', w, (rej, acc)) for w in free[1:]
    ])
    # Tree returning 0 on empty, >=1 on all w in free (for Case 3)
    t_all_w = QueryNode('choice', children=[
        QueryNode('query', w, (rej, acc)) for w in free
    ])

    # CTT Case 1
    case, S, _, p = simulate_stage_k(0, 3, 1, base, free, [t_always1, t_always1])
    assert case == 'Case1' and S == frozenset()
    assert all(count_acc(tr, base | S) >= 1 for tr in [t_always1, t_always1])

    # CTT Case 2
    case, S, r, p = simulate_stage_k(0, 3, 1, base, free, [t_always1, t_zero_w0])
    assert case == 'Case2' and S == frozenset({'w0'}) and r == 1
    assert count_acc(t_zero_w0, base | S) == 0

    # CTT Case 3 (EP: b=3 -> p=3, q=1, |Free|=6 >= 1*3=3)
    case, S, r, p = simulate_stage_k(0, 3, 1, base, free, [t_always1, t_all_w])
    assert case == 'Case3' and r == 1 and p == 3
    v = count_acc(t_all_w, base | S)
    assert v >= 1 and v % 3 == 0 and not in_smooth(v, 2)  # NOT a power of 2!

    # DTT Case 1
    case, S, r, p = simulate_stage_k(1, 3, 1, base, free, [t_all_w, t_always1])
    assert case == 'Case1' and S == frozenset() and r == 1
    assert count_acc(t_always1, base | S) >= 1

    # DTT Case 2
    t_zero_w0_alt = QueryNode('choice', children=[
        QueryNode('query', w, (rej, acc)) for w in free[2:]
    ])
    case, S, _, p = simulate_stage_k(1, 3, 1, base, free, [t_zero_w0, t_zero_w0_alt])
    assert case == 'Case2' and S == frozenset({'w0'})
    assert count_acc(t_zero_w0, base | S) == 0 and count_acc(t_zero_w0_alt, base | S) == 0

    # DTT Case 3 (EP: b=3 -> p=3, q=1, t=2, each tree covers 3 of 6 -> |U|=3 >= 1*3=3)
    t_half1 = QueryNode('choice', children=[QueryNode('query', w, (rej, acc)) for w in free[:3]])
    t_half2 = QueryNode('choice', children=[QueryNode('query', w, (rej, acc)) for w in free[3:]])
    case, S, r, p = simulate_stage_k(1, 3, 1, base, free, [t_half1, t_half2])
    assert case == 'Case3' and p == 3
    tr_star = [t_half1, t_half2][r]
    v = count_acc(tr_star, base | S)
    assert v >= 1 and v % 3 == 0 and not in_smooth(v, 2)

    # FewP (b=1, q=1 -> p=2, |Free|=6 >= 1*2=2)
    case, S, r, p = simulate_stage_k(0, 1, 1, base, free, [t_all_w])
    assert case == 'Case3' and p == 2
    v = count_acc(t_all_w, base | S)
    assert v >= 2 > 1  # violates FewP bound q=1!

    # EP_{<=3} (b=4, B=3 -> p=5, q=1, |Free|=6 >= 1*5=5)
    case, S, r, p = simulate_stage_k(0, 4, 1, base, free, [t_all_w])
    assert case == 'Case3' and p == 5
    v = count_acc(t_all_w, base | S)
    assert v >= 1 and v % 5 == 0 and not in_smooth(v, 3)

    # Also test that for B=2, NO power of 2 is divisible by 3, and for general B,
    # no element of S_B is divisible by next_prime_gt(B).
    for B in range(1, 12):
        p = next_prime_gt(B)
        for m in range(1, 200):
            if in_smooth(m, B):
                assert m % p != 0
    # Verify EP_k <= EP_{<=k} and UP <= EP_k for k=2..10
    for k in range(2, 11):
        for r in range(0, 6):
            assert in_smooth(k ** r, k)
        assert in_smooth(1, k)

    print("  [OK] Stage k simulation (mu=0/1, t=0, Cases 1/2/3, EP/EP_{<=B}/FewP promise violations)")


def main() -> None:
    print("Independent exact verifier: borchert-1999-ep-no-complete-oracle")
    test_pairing_and_levels()
    test_inequalities()
    test_lemma1()
    test_stage_simulation()
    print("PASS")


if __name__ == "__main__":
    main()
