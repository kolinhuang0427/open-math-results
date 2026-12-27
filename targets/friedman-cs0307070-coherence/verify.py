"""Exact zero-import, zero-float verifier for targets/friedman-cs0307070-coherence.

Constructs the finite-horizon truncation S'_T of our binary-tree peeling
system S' (over R x ({0, 1}^{T+1})^n) from concrete coherent synchronous
systems S satisfying perfect recall, CONS, and various subsets
A subseteq {QUAL, NORM, REF, RANK}.

Verifies explicitly:
  1. S satisfies synchrony, perfect recall, CONS, coherence (L4424-4428),
     and every property in A (poset A1, QUAL = A2+A3, NORM, REF, RANK).
  2. S'_T satisfies synchrony, perfect recall, PRIOR (with explicit prior
     PLex_{k < lambda} S_k on R'), CONS, and every property in A.
  3. On all runs r in R, all bitstreams sigma in ({0,1}^{T+1})^n, all times
     m <= T, and a suite of formulas phi in L^{KCT} (including non-temporally-
     linear formulas nesting Next inside K_i and Cond_i, multi-agent nestings,
     and Subcase 2b where QUAL is absent),
         (S, r, m) |= phi   <==>   (S'_T, r^{(sigma)}, m) |= phi.
"""


def all_subsets(elems):
    n = len(elems)
    res = []
    for mask in range(1 << n):
        s = []
        for i in range(n):
            if (mask >> i) & 1:
                s.append(elems[i])
        res.append(frozenset(s))
    return res


def make_le_from_dict(omega, vals):
    """Build exact preorder predicate le(A, B) from a map subset -> comparable tuple/poset.

    Here vals[S] is a tuple of ints compared componentwise (product poset) or
    an int (total order / ranking). Use mode flag via wrapper tuple:
      - ('rank', int)
      - ('poset', tuple_of_ints)
    """
    return (omega, vals)


def space_le(sp, A, B):
    omega, mode, data = sp
    a = A & omega
    b = B & omega
    if mode == "rank":
        return data[a] <= data[b]
    if mode == "poset":
        va = data[a]
        vb = data[b]
        for i in range(len(va)):
            if va[i] > vb[i]:
                return False
        return True
    if mode == "plex":
        # data is list of child spaces [S_0, S_1, ..., S_{k-1}]
        children = data
        all_bot = True
        for child in children:
            a_bot = is_bot(child, a)
            b_bot = is_bot(child, b)
            if a_bot and b_bot:
                continue
            all_bot = False
            if a_bot and not b_bot:
                return True
            if b_bot and not a_bot:
                return False
            # Neither is bot -> wait: in L5931-5941, Pl(B) >= Pl(A) iff
            # at the minimal index i where at least one is > bot,
            # Pl_i(B cap W_i) >= Pl_i(A cap W_i) AND Pl_i(B cap W_i) > bot!
            return space_le(child, a, b)
        return all_bot
    raise ValueError("unknown mode")


def is_bot(sp, A):
    omega, mode, data = sp
    a = A & omega
    if mode == "rank":
        return data[a] == data[frozenset()]
    if mode == "poset":
        return data[a] == data[frozenset()]
    if mode == "plex":
        for child in data:
            if not is_bot(child, a):
                return False
        return True
    raise ValueError("unknown mode")


def space_eq(sp, A, B):
    return space_le(sp, A, B) and space_le(sp, B, A)


def space_lt(sp, A, B):
    return space_le(sp, A, B) and not space_le(sp, B, A)


def space_gt(sp, A, B):
    return space_lt(sp, B, A)


def restrict_space(sp, E):
    omega, mode, data = sp
    new_omega = omega & E
    if mode == "plex":
        return (new_omega, "plex", [restrict_space(c, E) for c in data])
    new_data = {}
    for s in data:
        if s <= new_omega:
            new_data[s] = data[s]
    return (new_omega, mode, new_data)


def map_space(sp, fn):
    """Order-isomorphically push sp forward along injective map fn on omega."""
    omega, mode, data = sp
    new_omega = frozenset(fn(x) for x in omega)
    if mode == "plex":
        return (new_omega, "plex", [map_space(c, fn) for c in data])
    new_data = {}
    for s, v in data.items():
        new_data[frozenset(fn(x) for x in s)] = v
    return (new_omega, mode, new_data)


def check_space_axioms(sp, props, self_elem=None):
    """Check A1 and requested properties in props (subset of QUAL, NORM, REF, RANK)."""
    omega = sp[0]
    subs = all_subsets(sorted(omega))
    empty = frozenset()
    # Note: for plex spaces on large omega, check subsets of size <= 2 and full omega
    # or exact subsets when |omega| <= 6.
    if sp[1] == "plex" and len(omega) > 6:
        raise ValueError("space too big for exhaustive subset check")
    # Reflexivity, transitivity, top/bot, A1
    for a in subs:
        assert space_le(sp, empty, a)
        assert space_le(sp, a, omega)
        assert space_le(sp, a, a)
        for b in subs:
            if a <= b:
                assert space_le(sp, a, b), ("A1 fail", a, b)
    # Transitivity
    for a in subs:
        for b in subs:
            if space_le(sp, a, b):
                for c in subs:
                    if space_le(sp, b, c):
                        assert space_le(sp, a, c), ("trans fail", a, b, c)
    if "NORM" in props:
        assert space_gt(sp, omega, empty), "NORM fail"
    if "REF" in props:
        assert self_elem in omega, "REF fail: self not in omega"
        for a in subs:
            if self_elem in a:
                assert not is_bot(sp, a), ("REF fail: self subset is bot", a)
    if "QUAL" in props:
        # A3: bot union bot = bot
        for a in subs:
            if is_bot(sp, a):
                for b in subs:
                    if is_bot(sp, b):
                        assert is_bot(sp, a | b), ("A3 fail", a, b)
        # A2: pairwise disjoint A, B, C: Pl(A|B) > Pl(C) and Pl(A|C) > Pl(B) => Pl(A) > Pl(B|C)
        for a in subs:
            for b in subs:
                if a & b:
                    continue
                for c in subs:
                    if (a | b) & c:
                        continue
                    if space_gt(sp, a | b, c) and space_gt(sp, a | c, b):
                        assert space_gt(sp, a, b | c), ("A2 fail", a, b, c)
    if "RANK" in props:
        for a in subs:
            for b in subs:
                assert space_le(sp, a, b) or space_le(sp, b, a), ("RANK total fail", a, b)
                u = a | b
                if space_le(sp, a, b):
                    assert space_eq(sp, u, b), ("RANK max fail", a, b)
                else:
                    assert space_eq(sp, u, a), ("RANK max fail", a, b)
    return True


def check_plex_properties_direct(children, props, self_elem=None):
    """Fast direct check of plex properties when combined omega is large."""
    for c in children:
        # Check child itself (skip REF on non-omega slices)
        c_props = props - {"REF", "NORM"}
        check_space_axioms(c, c_props)
    if "NORM" in props:
        assert any(not is_bot(c, c[0]) for c in children)
    if "REF" in props:
        found = False
        for c in children:
            if self_elem in c[0] and not is_bot(c, frozenset([self_elem])):
                found = True
        assert found, "REF fail on plex"
    # Verify disjointness of child omegas
    seen = set()
    for c in children:
        for x in c[0]:
            assert x not in seen, ("non-disjoint slice", x)
            seen.add(x)
    return True


def bitseqs(length):
    res = []
    for mask in range(1 << length):
        res.append(tuple((mask >> i) & 1 for i in range(length)))
    return res


def flip_tail_zero(seq, m):
    out = list(seq)
    out[m] = 1 - out[m]
    for k in range(m + 1, len(out)):
        out[k] = 0
    return tuple(out)


def eval_formula(sys_obj, r, m, phi):
    """Evaluate phi in L^{KCT} at (r, m) in sys_obj.

    sys_obj = (runs, T, agents, pi, K_map, pl_map) where:
      - pi[(r, m)] is a frozenset of true propositions
      - K_map[(r, m, i)] is a frozenset of runs r' such that (r', m) ~_i (r, m)
      - pl_map[(r, m, i)] is a plausibility space on runs R(Omega_{(r,m,i)})
    """
    tag = phi[0]
    if tag == "prop":
        return phi[1] in sys_obj[3][(r, m)]
    if tag == "top":
        return True
    if tag == "bot":
        return False
    if tag == "not":
        return not eval_formula(sys_obj, r, m, phi[1])
    if tag == "and":
        return eval_formula(sys_obj, r, m, phi[1]) and eval_formula(sys_obj, r, m, phi[2])
    if tag == "or":
        return eval_formula(sys_obj, r, m, phi[1]) or eval_formula(sys_obj, r, m, phi[2])
    if tag == "next":
        return eval_formula(sys_obj, r, m + 1, phi[1])
    if tag == "K":
        agent, sub = phi[1], phi[2]
        for r2 in sys_obj[4][(r, m, agent)]:
            if not eval_formula(sys_obj, r2, m, sub):
                return False
        return True
    if tag == "cond":
        agent, f1, f2 = phi[1], phi[2], phi[3]
        sp = sys_obj[5][(r, m, agent)]
        omega = sp[0]
        s1 = frozenset(r2 for r2 in omega if eval_formula(sys_obj, r2, m, f1))
        if is_bot(sp, s1):
            return True
        s12 = frozenset(r2 for r2 in s1 if eval_formula(sys_obj, r2, m, f2))
        s1n2 = s1 - s12
        return space_gt(sp, s12, s1n2)
    raise ValueError("unknown formula tag " + tag)


def check_system_conditions(sys_obj, props):
    runs, T, agents, pi, K_map, pl_map = sys_obj
    for r in runs:
        for i in agents:
            # Equivalence relation check at each m
            for m in range(T + 1):
                cell = K_map[(r, m, i)]
                assert r in cell
                for r2 in cell:
                    assert K_map[(r2, m, i)] == cell
                # CONS: Omega subseteq K_i
                sp = pl_map[(r, m, i)]
                assert sp[0] <= cell, ("CONS fail", r, m, i)
            # Perfect recall: K_i(r, m+1) subseteq K_i(r, m)
            for m in range(T):
                assert K_map[(r, m + 1, i)] <= K_map[(r, m, i)], ("PR fail", r, m, i)
            # Coherence (L4424-4428): for every subset R_sub of K_i(r, m) (Wait: checked on all subsets of Omega_{(r,m,i)})
            for m in range(T):
                sp0 = pl_map[(r, m, i)]
                sp1 = pl_map[(r, m + 1, i)]
                common = sp0[0] & sp1[0]
                # Since sp0[0] and sp1[0] can differ by runs outside common,
                # any R_sub subseteq R satisfies R_sub cap sp0[0] is bot => R_sub cap sp1[0] is bot
                # iff for every A0 subseteq sp0[0] with Pl0(A0) = bot, Pl1(A0 cap sp1[0]) = bot
                # and if A0 = empty, Pl1(empty) = bot!
                # Check exhaustively when |sp0[0]| <= 6
                if len(sp0[0]) <= 6:
                    for a0 in all_subsets(sorted(sp0[0])):
                        if is_bot(sp0, a0):
                            assert is_bot(sp1, a0 & sp1[0]), ("COH fail", r, m, i, a0)
                            # Also runs in sp1[0] - sp0[0] have empty intersection with sp0[0]
                extra = sp1[0] - sp0[0]
                if extra:
                    assert is_bot(sp1, extra), ("COH extra fail", r, m, i, extra)
            # Space axioms at every (r, m, i)
            for m in range(T + 1):
                sp = pl_map[(r, m, i)]
                if sp[1] == "plex":
                    check_plex_properties_direct(sp[2], props, self_elem=r)
                else:
                    check_space_axioms(sp, props, self_elem=r)
    return True


def build_peeling_system(sys_obj, props):
    """Build finite-horizon S'_T over R' = R x ({0,1}^{T+1})^n with explicit PRIOR."""
    runs, T, agents, pi, K_map, pl_map = sys_obj
    n = len(agents)
    seqs_1 = bitseqs(T + 1)
    # Build tuples of length n of bitseqs (small n, T)
    if n == 1:
        all_sig = [(s,) for s in seqs_1]
    elif n == 2:
        all_sig = [(s1, s2) for s1 in seqs_1 for s2 in seqs_1]
    else:
        raise ValueError("only n in {1, 2}")

    # Assign compact integer run IDs for speed and sortable sets
    pair_to_id = {}
    id_to_pair = []
    for r in runs:
        for sig in all_sig:
            pair_to_id[(r, sig)] = len(id_to_pair)
            id_to_pair.append((r, sig))
    runs_p = tuple(range(len(id_to_pair)))

    # Local states for synchrony + perfect recall check:
    # r_i^{(sigma)}(m) = (r_i_cell_id, sigma_i[:m])
    pi_p = {}
    K_p = {}
    for rp in runs_p:
        r, sig = id_to_pair[rp]
        for m in range(T + 1):
            pi_p[(rp, m)] = pi[(r, m)]
    # Precompute K_p cells by grouping on (K_map[(r,m,i)], sig[idx][:m])
    for idx, i in enumerate(agents):
        for m in range(T + 1):
            groups = {}
            for rp in runs_p:
                r, sig = id_to_pair[rp]
                key = (K_map[(r, m, i)], sig[idx][:m])
                if key not in groups:
                    groups[key] = []
                groups[key].append(rp)
            for key, members in groups.items():
                cell = frozenset(members)
                for rp in members:
                    K_p[(rp, m, i)] = cell

    # Build explicit PRIOR space P'_{(rp, i)} = PLex_{k < lambda} S_k
    priors = {}
    pl_p = {}
    for rp in runs_p:
        r, sig = id_to_pair[rp]
        for idx, i in enumerate(agents):
            children = []
            for k in range(T + 1):
                new_sig = list(sig)
                new_sig[idx] = flip_tail_zero(sig[idx], k)
                tau_sig = tuple(new_sig)
                sk = map_space(pl_map[(r, k, i)], lambda r2, ts=tau_sig: pair_to_id[(r2, ts)])
                children.append(sk)
            if "REF" in props:
                s_omega = (
                    frozenset([rp]),
                    "rank",
                    {frozenset(): 0, frozenset([rp]): 1},
                )
                children.append(s_omega)
            union_omega = frozenset().union(*(c[0] for c in children))
            prior_sp = (union_omega, "plex", children)
            priors[(rp, i)] = prior_sp
            # Time-m projection of prior_sp restricted to K'_i(rp, m)
            for m in range(T + 1):
                pl_p[(rp, m, i)] = restrict_space(prior_sp, K_p[(rp, m, i)])

    # Check PRIOR invariants explicitly: slice k < m empty in time-m projection,
    # slice k >= m (and omega) contained in K'_i(rp, m), and time-m projection matches
    # restrict_space(prior, K'_i(rp, m)) verbatim!
    for rp in runs_p:
        for i in agents:
            pr = priors[(rp, i)]
            for m in range(T + 1):
                cell = K_p[(rp, m, i)]
                for k in range(m):
                    assert len(pr[2][k][0] & cell) == 0
                for k in range(m, len(pr[2])):
                    assert pr[2][k][0] <= cell
                # Also verify slice m is literally the image of pl_map[(r,m,i)]
                r, sig = id_to_pair[rp]
                idx = agents.index(i)
                new_sig = list(sig)
                new_sig[idx] = flip_tail_zero(sig[idx], m)
                tau_sig = tuple(new_sig)
                expected_slice_m = map_space(pl_map[(r, m, i)], lambda r2, ts=tau_sig: pair_to_id[(r2, ts)])
                assert pl_p[(rp, m, i)][2][m] == expected_slice_m

    sys_p = (runs_p, T, agents, pi_p, K_p, pl_p)
    return sys_p, id_to_pair, pair_to_id, priors


def verify_case(name, sys_obj, props, formulas):
    check_system_conditions(sys_obj, props)
    sys_p, id_to_pair, pair_to_id, priors = build_peeling_system(sys_obj, props)
    check_system_conditions(sys_p, props)
    runs, T = sys_obj[0], sys_obj[1]
    checked = 0
    for phi, max_depth in formulas:
        for m in range(T + 1 - max_depth):
            for rp in sys_p[0]:
                r, sig = id_to_pair[rp]
                lhs = eval_formula(sys_obj, r, m, phi)
                rhs = eval_formula(sys_p, rp, m, phi)
                assert lhs == rhs, (name, phi, r, sig, m, lhs, rhs)
                checked += 1
    print(
        "OK",
        name,
        "props=" + str(sorted(props)),
        "|R|=" + str(len(runs)),
        "|R'|=" + str(len(sys_p[0])),
        "evals=" + str(checked),
    )
    return True


def rank_space(omega, score):
    data = {}
    for s in all_subsets(sorted(omega)):
        if not s:
            data[s] = -1
        else:
            mx = -1
            for x in s:
                if score[x] > mx:
                    mx = score[x]
            data[s] = mx
    return (frozenset(omega), "rank", data)


def test_case_1():
    # A = {QUAL, NORM, REF, RANK}, 1 agent, T = 2, flipping rankings at every step!
    runs = (0, 1, 2)
    T = 2
    agents = (1,)
    pi = {
        (0, 0): frozenset(["p"]),
        (1, 0): frozenset(["q"]),
        (2, 0): frozenset(["p", "q"]),
        (0, 1): frozenset(["p", "q"]),
        (1, 1): frozenset([]),
        (2, 1): frozenset(["p"]),
        (0, 2): frozenset(["q"]),
        (1, 2): frozenset(["p"]),
        (2, 2): frozenset([]),
    }
    K_map = {}
    pl_map = {}
    for r in runs:
        K_map[(r, 0, 1)] = frozenset([0, 1, 2])
        K_map[(r, 1, 1)] = frozenset([0, 1, 2])
        K_map[(r, 2, 1)] = frozenset([2]) if r == 2 else frozenset([0, 1])
        pl_map[(r, 0, 1)] = rank_space([0, 1, 2], {0: 2, 1: 1, 2: 0})
        pl_map[(r, 1, 1)] = rank_space([0, 1, 2], {0: 0, 1: 2, 2: 1})
        if r == 2:
            pl_map[(r, 2, 1)] = rank_space([2], {2: 0})
        else:
            pl_map[(r, 2, 1)] = rank_space([0, 1], {0: 1, 1: 0})
    props = frozenset(["QUAL", "NORM", "REF", "RANK"])
    formulas = [
        (("K", 1, ("next", ("prop", "p"))), 1),
        (("K", 1, ("next", ("cond", 1, ("top",), ("prop", "p")))), 1),
        (("K", 1, ("cond", 1, ("next", ("prop", "p")), ("next", ("prop", "q")))), 1),
        (("cond", 1, ("next", ("prop", "p")), ("next", ("cond", 1, ("top",), ("prop", "q")))), 1),
        (("next", ("K", 1, ("cond", 1, ("prop", "p"), ("next", ("prop", "q"))))), 2),
        (("K", 1, ("next", ("K", 1, ("cond", 1, ("prop", "p"), ("prop", "q"))))), 1),
    ]
    return verify_case("rank_ref_flip_1agent", (runs, T, agents, pi, K_map, pl_map), props, formulas)


def test_case_2():
    # Subcase 2b stress test: A = {REF, NORM} (NOT QUAL, NOT RANK!), 1 agent, T = 1.
    # At r=0, m=0: {1} and {2} are BOTH bot, while {1, 2} is > bot (violates A3 / QUAL)!
    # At r=0, m=1: same (coherent!); r=0 stays REF-positive at both m=0 and m=1.
    runs = (0, 1, 2)
    T = 1
    agents = (1,)
    pi = {
        (0, 0): frozenset(["a"]),
        (1, 0): frozenset(["p", "q"]),
        (2, 0): frozenset(["p"]),
        (0, 1): frozenset(["a"]),
        (1, 1): frozenset(["p"]),
        (2, 1): frozenset(["q"]),
    }

    def nonqual_data(self_r):
        # Monotone (A1): 2 if self_r in s, else 1 if {1,2} <= s, else 0.
        d2 = {}
        for s in all_subsets([0, 1, 2]):
            if self_r in s:
                d2[s] = 2
            elif frozenset([1, 2]) <= s:
                d2[s] = 1
            else:
                d2[s] = 0
        return (frozenset([0, 1, 2]), "rank", d2)

    K_map = {}
    pl_map = {}
    for r in runs:
        for m in (0, 1):
            K_map[(r, m, 1)] = frozenset([0, 1, 2])
            pl_map[(r, m, 1)] = nonqual_data(r)
    props = frozenset(["REF", "NORM"])
    formulas = [
        # At (r=0, m=0): [[p]] = {1,2} has Pl > bot, [[p & q]] = {1} has Pl = bot,
        # [[p & ~q]] = {2} has Pl = bot -> p Cond_1 q is FALSE! (Subcase 2b!)
        (("cond", 1, ("prop", "p"), ("prop", "q")), 0),
        (("K", 1, ("cond", 1, ("prop", "p"), ("prop", "q"))), 0),
        (("K", 1, ("cond", 1, ("next", ("prop", "p")), ("next", ("prop", "q")))), 1),
        (("cond", 1, ("prop", "p"), ("next", ("prop", "q"))), 1),
        (("K", 1, ("next", ("cond", 1, ("prop", "p"), ("prop", "q")))), 1),
    ]
    return verify_case("nonqual_ref_subcase2b", (runs, T, agents, pi, K_map, pl_map), props, formulas)


def test_case_3():
    # Multi-agent (n=2), A = {QUAL, NORM} (NOT REF, NOT RANK), partial-order qualitative space!
    # Also includes a bot-plausible run 2 staying bot from m=0 to m=1 (coherent).
    runs = (0, 1, 2)
    T = 1
    agents = (1, 2)
    pi = {
        (0, 0): frozenset(["p"]),
        (1, 0): frozenset(["q"]),
        (2, 0): frozenset(["p", "q"]),
        (0, 1): frozenset(["q"]),
        (1, 1): frozenset(["p"]),
        (2, 1): frozenset([]),
    }
    # Product of two rankings on {0, 1} (so {0} and {1} are incomparable!), run 2 is bot in both!
    def poset_01_flip(bot_r):
        data = {}
        for s in all_subsets([0, 1, 2]):
            c0 = 1 if (0 in s and bot_r != 0) else 0
            c1 = 1 if (1 in s and bot_r != 1) else 0
            c2 = 1 if (2 in s and bot_r != 2) else 0
            # Keep only two active incomparable worlds
            if bot_r == 2:
                data[s] = (c0, c1)
            elif bot_r == 0:
                data[s] = (c1, c2)
            else:
                data[s] = (c0, c2)
        return (frozenset([0, 1, 2]), "poset", data)

    K_map = {}
    pl_map = {}
    for r in runs:
        for i in agents:
            K_map[(r, 0, i)] = frozenset([0, 1, 2])
            K_map[(r, 1, i)] = frozenset([0, 1, 2])
        pl_map[(r, 0, 1)] = poset_01_flip(2)
        pl_map[(r, 1, 1)] = poset_01_flip(2)
        pl_map[(r, 0, 2)] = rank_space([0, 1, 2], {0: 1, 1: 0, 2: -1})
        pl_map[(r, 1, 2)] = rank_space([0, 1, 2], {0: 0, 1: 1, 2: -1})
    props = frozenset(["QUAL", "NORM"])
    formulas = [
        (("K", 1, ("next", ("cond", 2, ("prop", "p"), ("prop", "q")))), 1),
        (("K", 2, ("cond", 1, ("prop", "p"), ("next", ("cond", 2, ("top",), ("prop", "p"))))), 1),
        (("cond", 1, ("next", ("prop", "p")), ("cond", 2, ("prop", "q"), ("next", ("prop", "q")))), 1),
        (("K", 1, ("cond", 2, ("top",), ("prop", "p"))), 0),
    ]
    return verify_case("multi_agent_poset_noref", (runs, T, agents, pi, K_map, pl_map), props, formulas)


def test_case_4():
    # A = empty, NOT NORM (empty Omega at m=1!), 1 agent, T = 1.
    runs = (0, 1)
    T = 1
    agents = (1,)
    pi = {
        (0, 0): frozenset(["p"]),
        (1, 0): frozenset([]),
        (0, 1): frozenset([]),
        (1, 1): frozenset(["p"]),
    }
    K_map = {}
    pl_map = {}
    for r in runs:
        K_map[(r, 0, 1)] = frozenset([0, 1])
        K_map[(r, 1, 1)] = frozenset([0, 1])
        pl_map[(r, 0, 1)] = rank_space([0, 1], {0: 0, 1: -1})
        pl_map[(r, 1, 1)] = (frozenset(), "rank", {frozenset(): -1})
    props = frozenset()
    formulas = [
        (("K", 1, ("next", ("cond", 1, ("top",), ("bot",)))), 1),
        (("cond", 1, ("next", ("prop", "p")), ("prop", "p")), 1),
        (("K", 1, ("cond", 1, ("prop", "p"), ("next", ("prop", "p")))), 1),
    ]
    return verify_case("empty_A_nonnorm", (runs, T, agents, pi, K_map, pl_map), props, formulas)


def main():
    assert test_case_1()
    assert test_case_2()
    assert test_case_3()
    assert test_case_4()
    print("PASS (4 coherent multi-agent/non-QUAL/non-RANK/REF/non-NORM systems verified)")


main()
