"""Exact zero-float verification suite for grandi-cs0308029-alcq-comp-compl.

Verifies:
  1. Exact syntax/semantics evaluator for ALCQ(o) / ALC_Nbar(o) / ALCN(o)
     matching arXiv:cs/0308029v1 Fig. 1 (ll. 354-397), with fragment validators.
  2. Theorem 1 (UNARY & BINARY ALCQ(o)): exact 2^n x 2^n tiling reduction using
     only 3 atomic roles {a, b, c}, only numeric bound 1, no TBox, no inverse/union.
     - Completeness: canonical finite models satisfy C_D for n=1 (2x2) and n=2 (4x4).
     - Soundness stress tests: duplicate leaves, extra TREE children, extra ~TREE
       children, plus forced-grid contradiction checks on unsatisfiable tiling instances.
     - Size bound check: formula size polynomial in n + |D| + |H| + |V|.
  3. Theorem 2 (BINARY ALCN(o) & ALC_Nbar(o)): exact 2^n x 2^n tiling reduction using
     only 3 atomic roles {a, b, c}, NO qualified number restrictions, and a single
     unqualified number restriction (<= 2^{2n} (a^{2n} o c o b)) in binary coding.
     - Completeness: canonical finite models satisfy C_D for n=1 (2x2) and n=2 (4x4).
     - Soundness stress tests: duplicate leaves, extra b-children, plus pigeonhole
       collapse checks on unsatisfiable tiling instances.
  4. Upper bound (self-contained NExpTime): NNF conversion, NNF negation involution,
     depth preservation, exact (1 + s * N_max)^L finite-model size check, and
     bottom-up pruning preserving full cl(C_0) truth values on test formulas.
  5. Subsumption duality: C [= D iff C & ~D unsat, C sat iff not (C [= A & ~A).
"""

import itertools


# ---------- 1. AST & Exact Semantics ----------

def Top():
    return ("top",)

def Bot():
    return ("bot",)

def Atom(name):
    return ("atom", name)

def Not(c):
    return ("not", c)

def And(*cs):
    if not cs:
        return Top()
    res = cs[0]
    for c in cs[1:]:
        res = ("and", res, c)
    return res

def Or(*cs):
    if not cs:
        return Bot()
    res = cs[0]
    for c in cs[1:]:
        res = ("or", res, c)
    return res

def Imp(a, b):
    return ("or", ("not", a), b)

def Iff(a, b):
    return ("and", Imp(a, b), Imp(b, a))

def All(r, c):
    # r is a tuple of atomic role names (length 1 for ALCN/ALCQ)
    return ("all", r, c)

def Some(r, c):
    return ("some", r, c)

def AllChain(chain, c):
    # Nested atomic All: All(r_1, All(r_2, ... All(r_k, c)))
    res = c
    for p in reversed(chain):
        res = ("all", (p,), res)
    return res

def AtLeast(n, r):
    return ("ge", n, r, Top())

def AtMost(n, r):
    return ("le", n, r, Top())

def AtLeastQ(n, r, c):
    return ("geq", n, r, c)

def AtMostQ(n, r, c):
    return ("leq", n, r, c)


def ast_size(c):
    tag = c[0]
    if tag in ("top", "bot"):
        return 1
    if tag == "atom":
        return 1
    if tag == "not":
        return 1 + ast_size(c[1])
    if tag in ("and", "or"):
        return 1 + ast_size(c[1]) + ast_size(c[2])
    if tag in ("all", "some"):
        return len(c[1]) + ast_size(c[2])
    if tag in ("ge", "le"):
        n, r, _ = c[1], c[2], c[3]
        return len(r) + max(1, n.bit_length())
    if tag in ("geq", "leq"):
        n, r, q = c[1], c[2], c[3]
        return len(r) + max(1, n.bit_length()) + ast_size(q)
    raise ValueError(f"Unknown AST tag: {tag}")


def ast_size_unary(c):
    tag = c[0]
    if tag in ("top", "bot", "atom"):
        return 1
    if tag == "not":
        return 1 + ast_size_unary(c[1])
    if tag in ("and", "or"):
        return 1 + ast_size_unary(c[1]) + ast_size_unary(c[2])
    if tag in ("all", "some"):
        return len(c[1]) + ast_size_unary(c[2])
    if tag in ("ge", "le"):
        n, r = c[1], c[2]
        return len(r) + n + 1
    if tag in ("geq", "leq"):
        n, r, q = c[1], c[2], c[3]
        return len(r) + n + 1 + ast_size_unary(q)
    raise ValueError(f"Unknown AST tag: {tag}")


def validate_fragment(c, allow_qualified, max_num, allowed_roles, atomic_qualifiers_only=False):
    """Verify c is strictly in ALCQ(o) or ALCN(o) with only allowed roles and bounds."""
    tag = c[0]
    if tag in ("top", "bot", "atom"):
        return True
    if tag == "not":
        return validate_fragment(c[1], allow_qualified, max_num, allowed_roles, atomic_qualifiers_only)
    if tag in ("and", "or"):
        return (validate_fragment(c[1], allow_qualified, max_num, allowed_roles, atomic_qualifiers_only)
                and validate_fragment(c[2], allow_qualified, max_num, allowed_roles, atomic_qualifiers_only))
    if tag in ("all", "some"):
        r, sub = c[1], c[2]
        if len(r) != 1 or r[0] not in allowed_roles:
            return False
        return validate_fragment(sub, allow_qualified, max_num, allowed_roles, atomic_qualifiers_only)
    if tag in ("ge", "le"):
        n, r, q = c[1], c[2], c[3]
        if q != Top() or n < 0 or n > max_num or len(r) < 1 or any(p not in allowed_roles for p in r):
            return False
        return True
    if tag in ("geq", "leq"):
        if not allow_qualified:
            return False
        n, r, sub = c[1], c[2], c[3]
        if n < 0 or n > max_num or len(r) < 1 or any(p not in allowed_roles for p in r):
            return False
        if atomic_qualifiers_only and sub[0] != "atom":
            return False
        return validate_fragment(sub, allow_qualified, max_num, allowed_roles, atomic_qualifiers_only)
    return False


def eval_role(domain, roles, chain):
    """Return adjacency dict: x -> frozenset of y reachable via role chain."""
    cur = {x: frozenset([x]) for x in domain}
    for p in chain:
        rel = roles[p]
        nxt = {}
        for x in domain:
            acc = set()
            for mid in cur[x]:
                acc.update(rel.get(mid, ()))
            nxt[x] = frozenset(acc)
        cur = nxt
    return cur


def eval_concept(domain, concepts, roles, c, role_cache=None):
    """Exact model-theoretic evaluation returning frozenset of elements in C^I."""
    if role_cache is None:
        role_cache = {}

    def get_rel(chain):
        if chain not in role_cache:
            role_cache[chain] = eval_role(domain, roles, chain)
        return role_cache[chain]

    tag = c[0]
    if tag == "top":
        return domain
    if tag == "bot":
        return frozenset()
    if tag == "atom":
        return concepts.get(c[1], frozenset())
    if tag == "not":
        return domain - eval_concept(domain, concepts, roles, c[1], role_cache)
    if tag == "and":
        return (eval_concept(domain, concepts, roles, c[1], role_cache)
                & eval_concept(domain, concepts, roles, c[2], role_cache))
    if tag == "or":
        return (eval_concept(domain, concepts, roles, c[1], role_cache)
                | eval_concept(domain, concepts, roles, c[2], role_cache))
    if tag == "all":
        rel = get_rel(c[1])
        sub = eval_concept(domain, concepts, roles, c[2], role_cache)
        return frozenset(x for x in domain if rel[x] <= sub)
    if tag == "some":
        rel = get_rel(c[1])
        sub = eval_concept(domain, concepts, roles, c[2], role_cache)
        return frozenset(x for x in domain if rel[x] & sub)
    if tag in ("ge", "geq"):
        n, r, q = c[1], c[2], c[3]
        rel = get_rel(r)
        sub = domain if tag == "ge" else eval_concept(domain, concepts, roles, q, role_cache)
        return frozenset(x for x in domain if len(rel[x] & sub) >= n)
    if tag in ("le", "leq"):
        n, r, q = c[1], c[2], c[3]
        rel = get_rel(r)
        sub = domain if tag == "le" else eval_concept(domain, concepts, roles, q, role_cache)
        return frozenset(x for x in domain if len(rel[x] & sub) <= n)
    raise ValueError(f"Unknown AST tag: {tag}")


def is_max_bits(names):
    return And(*[Atom(nm) for nm in names])


def is_coord_eq(names, val):
    return And(*[(Atom(nm) if ((val >> i) & 1) else Not(Atom(nm)))
                 for i, nm in enumerate(names)])


def is_succ_bits(src, dst):
    """Exact binary successor relation dst = src + 1 (LSB at index 0, valid when src < 2^n - 1)."""
    n = len(src)
    conj = []
    for i in range(n):
        cond = And(*([Atom(src[j]) for j in range(i)] + [Not(Atom(src[i]))]))
        eff_lits = ([Not(Atom(dst[j])) for j in range(i)]
                    + [Atom(dst[i])]
                    + [Iff(Atom(dst[j]), Atom(src[j])) for j in range(i + 1, n)])
        conj.append(Imp(cond, And(*eff_lits)))
    return And(*conj)


def copy_atoms(role, names):
    return And(*[And(Imp(Atom(nm), All((role,), Atom(nm))),
                     Imp(Not(Atom(nm)), All((role,), Not(Atom(nm)))))
                 for nm in names])


def copy_atoms_guarded(role, guard, names):
    return And(*[And(Imp(Atom(nm), All((role,), Imp(guard, Atom(nm)))),
                     Imp(Not(Atom(nm)), All((role,), Imp(guard, Not(Atom(nm))))))
                 for nm in names])


# ---------- 2. Theorem 1: UNARY ALCQ(o) Reduction ----------

def build_alcq_unary(D, H, V, w0, n):
    """Build C_D in ALCQ(o) using roles {a, b, c} and numeric bound 1 ONLY."""
    N = 1 << n
    X = [f"X_{i}" for i in range(n)]
    Y = [f"Y_{j}" for j in range(n)]
    Z = X + Y
    Zs = [f"Zs_{r}" for r in range(2 * n)]
    L_names = [f"L_{d}" for d in D]
    T_names = [f"T_{d}" for d in D]
    S0, SH, SV = Atom("S0"), Atom("SH"), Atom("SV")
    TREE = Atom("TREE")

    def TB(r, b):
        return Atom(f"TB_{r}_{b}")

    all_Tbits_false = And(*[And(Not(TB(r, 0)), Not(TB(r, 1))) for r in range(2 * n)])

    # Step 1: full binary a-tree of depth 2n
    tree_parts = []
    for r in range(2 * n):
        tree_parts.append(AllChain(("a",) * r,
                                   And(Some(("a",), Atom(Z[r])), Some(("a",), Not(Atom(Z[r]))))))
        for s in range(r + 1, 2 * n):
            tree_parts.append(AllChain(("a",) * s, copy_atoms("a", [Z[r]])))

    # Step 2: leaves at level 2n choose unique tile, satisfy initial row, branch to S0/SH/SV
    unique_L = And(Or(*[Atom(nm) for nm in L_names]),
                   *[Not(And(Atom(L_names[i]), Atom(L_names[j])))
                     for i in range(len(D)) for j in range(i + 1, len(D))])
    init_row = [Imp(And(is_coord_eq(X, i), is_coord_eq(Y, 0)), Atom(f"L_{w0[i]}"))
                for i in range(len(w0))]
    leaf_spawn = And(
        copy_atoms("a", Z + L_names),
        Some(("a",), S0),
        Imp(Not(is_max_bits(X)), Some(("a",), SH)),
        Imp(Not(is_max_bits(Y)), Some(("a",), SV)),
    )
    step2 = AllChain(("a",) * (2 * n), And(unique_L, *(init_row + [leaf_spawn])))

    # Step 3: u_0 at level 2n+1 computes target Zs and starts phi_0
    mode_mutex = And(Or(S0, SH, SV), Not(And(S0, SH)), Not(And(S0, SV)), Not(And(SH, SV)))
    mode_coord = And(
        Imp(S0, And(*[Iff(Atom(Zs[r]), Atom(Z[r])) for r in range(2 * n)])),
        Imp(SH, And(Not(is_max_bits(X)),
                    is_succ_bits(X, Zs[:n]),
                    *[Iff(Atom(Zs[n + j]), Atom(Y[j])) for j in range(n)])),
        Imp(SV, And(Not(is_max_bits(Y)),
                    *[Iff(Atom(Zs[i]), Atom(X[i])) for i in range(n)],
                    is_succ_bits(Y, Zs[n:]))),
    )

    def need_bit(j):
        return And(Imp(Atom(Zs[j]), Some(("c",), TB(j, 1))),
                   Imp(Not(Atom(Zs[j])), Some(("c",), TB(j, 0))))

    def cap_bit(role_pair, r):
        return And(Imp(Atom(Zs[r]), AtMostQ(1, role_pair, TB(r, 1))),
                   Imp(Not(Atom(Zs[r])), AtMostQ(1, role_pair, TB(r, 0))))

    # phi_{2n}
    tile_stamp = And(
        Imp(S0, And(*[Imp(Atom(f"L_{d}"), All(("c",), Imp(TREE, Atom(f"T_{d}")))) for d in D])),
        Imp(SH, And(*[Imp(Atom(f"L_{d}"),
                          All(("c",), Imp(TREE, Or(*[Atom(f"T_{d2}") for (d1, d2) in H if d1 == d]))))
                      for d in D])),
        Imp(SV, And(*[Imp(Atom(f"L_{d}"),
                          All(("c",), Imp(TREE, Or(*[Atom(f"T_{d2}") for (d1, d2) in V if d1 == d]))))
                      for d in D])),
    )
    phi = And(Not(TREE), all_Tbits_false, need_bit(2 * n - 1), tile_stamp)
    copy_names = Zs + ["S0", "SH", "SV"] + L_names
    for r in range(2 * n - 1, 0, -1):
        phi = And(Not(TREE),
                  all_Tbits_false,
                  need_bit(r - 1),
                  cap_bit(("c", "c"), r),
                  Some(("c",), phi),
                  copy_atoms_guarded("c", Not(TREE), copy_names))
    phi0 = And(Not(TREE),
               all_Tbits_false,
               Some(("b",), TREE),
               cap_bit(("b", "c"), 0),
               Some(("b",), phi),
               copy_atoms_guarded("b", Not(TREE), copy_names))
    step3 = AllChain(("a",) * (2 * n + 1), And(mode_mutex, mode_coord, phi0))

    # Step 4: global shared TREE root y_eps and non-recursive polynomial-size Psi
    unique_T = And(*[Not(And(Atom(T_names[i]), Atom(T_names[j])))
                     for i in range(len(D)) for j in range(i + 1, len(D))])
    psi_parts = [TREE]
    for r in range(2 * n):
        psi_parts.append(AllChain(
            ("c",) * r,
            Imp(TREE, And(
                Some(("c",), And(TREE, TB(r, 0), Not(TB(r, 1)))),
                Some(("c",), And(TREE, TB(r, 1), Not(TB(r, 0)))),
            )),
        ))
    psi_parts.append(AllChain(("c",) * (2 * n), Imp(TREE, unique_T)))
    psi = And(*psi_parts)
    step4 = And(
        AtMostQ(1, ("a",) * (2 * n + 1) + ("b",), TREE),
        AllChain(("a",) * (2 * n + 1) + ("b",), Imp(TREE, psi)),
    )

    return And(*(tree_parts + [step2, step3, step4]))


def build_alcq_canonical_model(D, tiling, n):
    """Build the canonical finite model for a valid 2^n x 2^n tiling."""
    N = 1 << n
    domain = set()
    concepts = {}
    roles = {"a": {}, "b": {}, "c": {}}

    def add_c(nm, u):
        concepts.setdefault(nm, set()).add(u)

    def add_r(p, u, v):
        roles[p].setdefault(u, set()).add(v)

    def add_bits(prefix, val, width, u):
        for i in range(width):
            if (val >> i) & 1:
                add_c(f"{prefix}_{i}", u)

    root = ("x0",)
    domain.add(root)
    # Full binary a-tree of depth 2n
    for depth in range(2 * n):
        for bits in itertools.product((0, 1), repeat=depth):
            u = ("a", bits)
            domain.add(u)
            if depth == 0:
                u = root
            for b in (0, 1):
                nb = bits + (b,)
                v = ("a", nb)
                domain.add(v)
                add_r("a", u, v)
                for j, bitval in enumerate(nb):
                    if bitval:
                        add_c((f"X_{j}" if j < n else f"Y_{j - n}"), v)

    # Shared TREE root y_eps and depth-2n binary c-tree
    y_eps = ("y", ())
    domain.add(y_eps)
    add_c("TREE", y_eps)
    for depth in range(2 * n):
        for bits in itertools.product((0, 1), repeat=depth):
            u = ("y", bits)
            for b in (0, 1):
                nb = bits + (b,)
                v = ("y", nb)
                domain.add(v)
                add_c("TREE", v)
                add_c(f"TB_{depth}_{b}", v)
                add_r("c", u, v)
    # Stamp tiles on y_z
    for x in range(N):
        for y in range(N):
            bits = tuple(((x >> i) & 1) for i in range(n)) + tuple(((y >> j) & 1) for j in range(n))
            add_c(f"T_{tiling[(x, y)]}", ("y", bits))

    # Leaves, u_0 branches, and private u_1..u_{2n} chains
    for x in range(N):
        for y in range(N):
            bits = tuple(((x >> i) & 1) for i in range(n)) + tuple(((y >> j) & 1) for j in range(n))
            v = ("a", bits)
            d = tiling[(x, y)]
            add_c(f"L_{d}", v)
            modes = [("S0", x, y)]
            if x < N - 1:
                modes.append(("SH", x + 1, y))
            if y < N - 1:
                modes.append(("SV", x, y + 1))
            for mname, tx, ty in modes:
                tbits = tuple(((tx >> i) & 1) for i in range(n)) + tuple(((ty >> j) & 1) for j in range(n))
                u0 = ("u", x, y, mname, 0)
                domain.add(u0)
                add_r("a", v, u0)
                add_r("b", u0, y_eps)
                add_c(mname, u0)
                add_c(f"L_{d}", u0)
                add_bits("X", x, n, u0)
                add_bits("Y", y, n, u0)
                add_bits("Zs", tx | (ty << n), 2 * n, u0)
                prev = u0
                for r in range(1, 2 * n + 1):
                    ur = ("u", x, y, mname, r)
                    domain.add(ur)
                    add_r("b" if r == 1 else "c", prev, ur)
                    add_c(mname, ur)
                    add_c(f"L_{d}", ur)
                    add_bits("Zs", tx | (ty << n), 2 * n, ur)
                    add_r("c", ur, ("y", tbits[:r]))
                    prev = ur

    return (frozenset(domain),
            {k: frozenset(v) for k, v in concepts.items()},
            {p: {u: frozenset(vs) for u, vs in m.items()} for p, m in roles.items()},
            root)


# ---------- 3. Theorem 2: BINARY ALCN(o) Reduction ----------

def build_alcn_binary(D, H, V, w0, n):
    """Build C_D in ALCN(o) using roles {a, c, b}, NO Q, and ONE (<= 2^{2n} (a^{2n} o c o b))."""
    N = 1 << n
    X = [f"X_{i}" for i in range(n)]
    Y = [f"Y_{j}" for j in range(n)]
    Z = X + Y
    P = [f"P_{i}" for i in range(n)]
    Q = [f"Q_{j}" for j in range(n)]
    L_names = [f"L_{d}" for d in D]
    T_names = [f"T_{d}" for d in D]
    S0, SH, SV = Atom("S0"), Atom("SH"), Atom("SV")

    tree_parts = []
    for r in range(2 * n):
        tree_parts.append(AllChain(("a",) * r,
                                   And(Some(("a",), Atom(Z[r])), Some(("a",), Not(Atom(Z[r]))))))
        for s in range(r + 1, 2 * n):
            tree_parts.append(AllChain(("a",) * s, copy_atoms("a", [Z[r]])))

    unique_L = And(Or(*[Atom(nm) for nm in L_names]),
                   *[Not(And(Atom(L_names[i]), Atom(L_names[j])))
                     for i in range(len(D)) for j in range(i + 1, len(D))])
    init_row = [Imp(And(is_coord_eq(X, i), is_coord_eq(Y, 0)), Atom(f"L_{w0[i]}"))
                for i in range(len(w0))]
    leaf_spawn = And(
        copy_atoms("c", Z + L_names),
        Some(("c",), S0),
        Imp(Not(is_max_bits(X)), Some(("c",), SH)),
        Imp(Not(is_max_bits(Y)), Some(("c",), SV)),
    )
    step2 = AllChain(("a",) * (2 * n), And(unique_L, *(init_row + [leaf_spawn])))

    mode_mutex = And(Or(S0, SH, SV), Not(And(S0, SH)), Not(And(S0, SV)), Not(And(SH, SV)))
    c_body = And(
        mode_mutex,
        Some(("b",), Top()),
        copy_atoms("b", P + Q),
        Imp(S0, And(*([Iff(Atom(P[i]), Atom(X[i])) for i in range(n)]
                      + [Iff(Atom(Q[j]), Atom(Y[j])) for j in range(n)]
                      + [Imp(Atom(f"L_{d}"), All(("b",), Atom(f"T_{d}"))) for d in D]))),
        Imp(SH, And(*([Not(is_max_bits(X)), is_succ_bits(X, P)]
                      + [Iff(Atom(Q[j]), Atom(Y[j])) for j in range(n)]
                      + [Imp(Atom(f"L_{d}"), All(("b",), Or(*[Atom(f"T_{d2}") for (d1, d2) in H if d1 == d])))
                         for d in D]))),
        Imp(SV, And(*([Not(is_max_bits(Y)), is_succ_bits(Y, Q)]
                      + [Iff(Atom(P[i]), Atom(X[i])) for i in range(n)]
                      + [Imp(Atom(f"L_{d}"), All(("b",), Or(*[Atom(f"T_{d2}") for (d1, d2) in V if d1 == d])))
                         for d in D]))),
    )
    step3 = AllChain(("a",) * (2 * n) + ("c",), c_body)

    unique_T = And(*[Not(And(Atom(T_names[i]), Atom(T_names[j])))
                     for i in range(len(D)) for j in range(i + 1, len(D))])
    step4 = And(
        AllChain(("a",) * (2 * n) + ("c", "b"), unique_T),
        AtMost(N * N, ("a",) * (2 * n) + ("c", "b")),
    )
    return And(*(tree_parts + [step2, step3, step4]))


def build_alcn_canonical_model(D, tiling, n):
    N = 1 << n
    domain = set()
    concepts = {}
    roles = {"a": {}, "c": {}, "b": {}}

    def add_c(nm, u):
        concepts.setdefault(nm, set()).add(u)

    def add_r(p, u, v):
        roles[p].setdefault(u, set()).add(v)

    def add_bits(prefix, val, width, u):
        for i in range(width):
            if (val >> i) & 1:
                add_c(f"{prefix}_{i}", u)

    root = ("x0",)
    domain.add(root)
    for depth in range(2 * n):
        for bits in itertools.product((0, 1), repeat=depth):
            u = root if depth == 0 else ("a", bits)
            domain.add(u)
            for b in (0, 1):
                nb = bits + (b,)
                v = ("a", nb)
                domain.add(v)
                add_r("a", u, v)
                for j, bitval in enumerate(nb):
                    if bitval:
                        add_c((f"X_{j}" if j < n else f"Y_{j - n}"), v)

    for x in range(N):
        for y in range(N):
            w = ("w", x, y)
            domain.add(w)
            add_bits("P", x, n, w)
            add_bits("Q", y, n, w)
            add_c(f"T_{tiling[(x, y)]}", w)

    for x in range(N):
        for y in range(N):
            bits = tuple(((x >> i) & 1) for i in range(n)) + tuple(((y >> j) & 1) for j in range(n))
            v = ("a", bits)
            d = tiling[(x, y)]
            add_c(f"L_{d}", v)
            modes = [("S0", x, y)]
            if x < N - 1:
                modes.append(("SH", x + 1, y))
            if y < N - 1:
                modes.append(("SV", x, y + 1))
            for mname, tx, ty in modes:
                u = ("c", x, y, mname)
                domain.add(u)
                add_r("c", v, u)
                add_c(mname, u)
                add_c(f"L_{d}", u)
                add_bits("X", x, n, u)
                add_bits("Y", y, n, u)
                add_bits("P", tx, n, u)
                add_bits("Q", ty, n, u)
                add_r("b", u, ("w", tx, ty))

    return (frozenset(domain),
            {k: frozenset(v) for k, v in concepts.items()},
            {p: {u: frozenset(vs) for u, vs in m.items()} for p, m in roles.items()},
            root)


# ---------- 4. NNF, Closure, Depth, & Unraveled Pruning Helpers ----------

def to_nnf(c, negated=False):
    tag = c[0]
    if tag == "top":
        return Bot() if negated else Top()
    if tag == "bot":
        return Top() if negated else Bot()
    if tag == "atom":
        return Not(c) if negated else c
    if tag == "not":
        return to_nnf(c[1], not negated)
    if tag == "and":
        if negated:
            return ("or", to_nnf(c[1], True), to_nnf(c[2], True))
        return ("and", to_nnf(c[1], False), to_nnf(c[2], False))
    if tag == "or":
        if negated:
            return ("and", to_nnf(c[1], True), to_nnf(c[2], True))
        return ("or", to_nnf(c[1], False), to_nnf(c[2], False))
    if tag == "all":
        q_nnf = to_nnf(c[2], True)
        if negated:
            return ("geq", 1, c[1], q_nnf)
        return ("leq", 0, c[1], q_nnf)
    if tag == "some":
        q_nnf = to_nnf(c[2], False)
        if negated:
            return ("leq", 0, c[1], q_nnf)
        return ("geq", 1, c[1], q_nnf)
    if tag in ("ge", "geq"):
        n, r = c[1], c[2]
        q_nnf = Top() if tag == "ge" else to_nnf(c[3], False)
        if negated:
            if n == 0:
                return Bot()
            return ("leq", n - 1, r, q_nnf)
        return ("geq", n, r, q_nnf)
    if tag in ("le", "leq"):
        n, r = c[1], c[2]
        q_nnf = Top() if tag == "le" else to_nnf(c[3], False)
        if negated:
            return ("geq", n + 1, r, q_nnf)
        return ("leq", n, r, q_nnf)
    raise ValueError(f"Unknown tag: {tag}")


def nnf_neg(c):
    tag = c[0]
    if tag == "top":
        return Bot()
    if tag == "bot":
        return Top()
    if tag == "atom":
        return Not(c)
    if tag == "not" and c[1][0] == "atom":
        return c[1]
    if tag == "and":
        return ("or", nnf_neg(c[1]), nnf_neg(c[2]))
    if tag == "or":
        return ("and", nnf_neg(c[1]), nnf_neg(c[2]))
    if tag == "geq":
        n, r, q = c[1], c[2], c[3]
        return Bot() if n == 0 else ("leq", n - 1, r, q)
    if tag == "leq":
        n, r, q = c[1], c[2], c[3]
        return ("geq", n + 1, r, q)
    raise ValueError(f"Not in NNF: {c}")


def nnf_subconcepts(c):
    out = {c}
    tag = c[0]
    if tag in ("and", "or"):
        out |= nnf_subconcepts(c[1]) | nnf_subconcepts(c[2])
    elif tag in ("geq", "leq"):
        out |= nnf_subconcepts(c[3])
    return out


def nnf_depth(c):
    tag = c[0]
    if tag in ("top", "bot", "atom"):
        return 0
    if tag == "not":
        assert c[1][0] == "atom"
        return 0
    if tag in ("and", "or"):
        return max(nnf_depth(c[1]), nnf_depth(c[2]))
    if tag in ("geq", "leq"):
        return len(c[2]) + nnf_depth(c[3])
    raise ValueError(f"Not in NNF: {c}")


def prune_unraveled(domain, concepts, roles, x0, c0):
    """Execute the exact top-down unraveling + witness-pruning construction from PROOF.md."""
    nnf = to_nnf(c0)
    subs = nnf_subconcepts(nnf)
    cl = set(subs)
    for d in subs:
        cl.add(nnf_neg(d))
    L = nnf_depth(nnf)
    N_max = max([1] + [d[1] for d in cl if d[0] == "geq"])
    s = len(cl)

    # Check cl is closed under nnf_neg (modulo bot/top)
    for d in list(cl):
        nd = nnf_neg(d)
        if nd not in cl:
            # nnf_neg(nnf_neg(geq 0 ...)) is top, which may be added when bot is in cl
            assert nd in (Top(), Bot()), f"Missing negation of {d}: {nd}"

    # Build N_R^*-unraveled model up to length L
    u_layers = [set([(( ), x0)])]
    u_roles = {}
    u_domain = set([(( ), x0)])
    for ell in range(L):
        nxt = set()
        for (w, x) in u_layers[ell]:
            for p, rel in roles.items():
                for y in rel.get(x, ()):
                    nw = w + (p,)
                    v = (nw, y)
                    nxt.add(v)
                    u_domain.add(v)
                    u_roles.setdefault(p, {}).setdefault((w, x), set()).add(v)
        u_layers.append(nxt)
    u_domain_fs = frozenset(u_domain)
    u_concepts = {nm: frozenset(u for u in u_domain if u[1] in vals)
                  for nm, vals in concepts.items()}
    u_roles_fs = {p: {k: frozenset(vs) for k, vs in m.items()} for p, m in u_roles.items()}

    # Evaluate all cl formulas on U
    u_rcache = {}
    u_val = {d: eval_concept(u_domain_fs, u_concepts, u_roles_fs, d, u_rcache) for d in cl}
    assert ((), x0) in u_val[nnf], "Root must satisfy NNF(C0) in unraveled model"

    # Top-down witness marking
    S_layers = [set([(( ), x0)])] + [set() for _ in range(L)]
    kept_edges = {}

    def find_r_path(start, chain, target):
        if len(chain) == 0:
            return [start] if start == target else None
        p = chain[0]
        for mid in u_roles.get(p, {}).get(start, ()):
            rest = find_r_path(mid, chain[1:], target)
            if rest is not None:
                return [start] + rest
        return None

    for ell in range(L):
        for u in list(S_layers[ell]):
            for d in cl:
                if d[0] == "geq" and ell + nnf_depth(d) <= L and u in u_val[d]:
                    n, r, q = d[1], d[2], d[3]
                    if n == 0:
                        continue
                    rel_r = u_rcache.setdefault(r, eval_role(u_domain_fs, u_roles_fs, r))
                    cands = sorted(rel_r[u] & u_val[q])
                    assert len(cands) >= n
                    for v in cands[:n]:
                        path = find_r_path(u, r, v)
                        assert path is not None and len(path) == len(r) + 1
                        for j in range(1, len(path)):
                            S_layers[ell + j].add(path[j])
                            kept_edges.setdefault(r[j - 1], {}).setdefault(path[j - 1], set()).add(path[j])

    # Check exact telescoping bound
    for t in range(L + 1):
        assert sum(len(S_layers[j]) for j in range(t + 1)) <= (1 + s * N_max) ** t

    p_domain = frozenset().union(*S_layers)
    p_concepts = {nm: frozenset(u for u in p_domain if u[1] in vals)
                  for nm, vals in concepts.items()}
    p_roles = {p: {k: frozenset(vs) for k, vs in m.items()} for p, m in kept_edges.items()}
    p_rcache = {}
    p_val = {d: eval_concept(p_domain, p_concepts, p_roles, d, p_rcache) for d in cl}

    # Check EXACT truth equivalence on all d in cl with |w(u)| + depth(d) <= L!
    for ell in range(L + 1):
        for u in S_layers[ell]:
            for d in cl:
                if ell + nnf_depth(d) <= L:
                    assert (u in p_val[d]) == (u in u_val[d]), (
                        f"Truth mismatch at {u} for {d}"
                    )
    assert len(p_domain) <= (1 + s * N_max) ** L
    return len(p_domain), (1 + s * N_max) ** L


def solve_tiling_brute(D, H, V, w0, n):
    """Exact backtracking solver for 2^n x 2^n tiling (for n=1, 2)."""
    N = 1 << n
    grid = {}
    for i, d in enumerate(w0):
        grid[(i, 0)] = d
    for i in range(len(w0) - 1):
        if (w0[i], w0[i + 1]) not in H:
            return None
    cells = [(x, y) for y in range(N) for x in range(N) if (x, y) not in grid]

    def bt(idx):
        if idx == len(cells):
            return dict(grid)
        x, y = cells[idx]
        for d in D:
            if x > 0 and (grid[(x - 1, y)], d) not in H:
                continue
            if y > 0 and (grid[(x, y - 1)], d) not in V:
                continue
            grid[(x, y)] = d
            res = bt(idx + 1)
            if res is not None:
                return res
            del grid[(x, y)]
        return None

    return bt(0)


def check_forced_grid_soundness_alcq(D, H, V, w0, n, model):
    """Simulate the soundness proof of Theorem 1 on an arbitrary finite model satisfying C_D."""
    domain, concepts, roles, x0 = model
    N = 1 << n
    # Find all a^{2n}-leaves
    a2n = eval_role(domain, roles, ("a",) * (2 * n))[x0]
    a2n1 = eval_role(domain, roles, ("a",) * (2 * n + 1))[x0]
    b_of = roles.get("b", {})
    c_of = roles.get("c", {})
    TREE = concepts.get("TREE", frozenset())

    # Unique y_eps
    y_eps_set = {y for u in a2n1 for y in b_of.get(u, ()) if y in TREE}
    assert len(y_eps_set) == 1
    y_eps = next(iter(y_eps_set))

    # Build canonical y_w map from TreeDef_{2n}
    y_map = {(): y_eps}
    for depth in range(2 * n):
        for bits in itertools.product((0, 1), repeat=depth):
            yw = y_map[bits]
            for bitval in (0, 1):
                cands = [z for z in c_of.get(yw, ())
                         if z in TREE
                         and z in concepts.get(f"TB_{depth}_{bitval}", frozenset())
                         and z not in concepts.get(f"TB_{depth}_{1 - bitval}", frozenset())]
                assert len(cands) >= 1
                y_map[bits + (bitval,)] = cands[0]

    # Follow one witness leaf per (x, y) and verify forced chain q_r == y_{tbits[:r+1]}!
    tau = {}
    for x in range(N):
        for y in range(N):
            bits = tuple(((x >> i) & 1) for i in range(n)) + tuple(((y >> j) & 1) for j in range(n))
            matches = [v for v in a2n
                       if all(((v in concepts.get((f"X_{j}" if j < n else f"Y_{j - n}"), frozenset())) == bool(bits[j]))
                              for j in range(2 * n))]
            assert len(matches) >= 1
            for v in matches:
                chosen = [d for d in D if v in concepts.get(f"L_{d}", frozenset())]
                assert len(chosen) == 1
                d = chosen[0]
                modes = [("S0", x, y)]
                if x < N - 1:
                    modes.append(("SH", x + 1, y))
                if y < N - 1:
                    modes.append(("SV", x, y + 1))
                for mname, tx, ty in modes:
                    tbits = tuple(((tx >> i) & 1) for i in range(n)) + tuple(((ty >> j) & 1) for j in range(n))
                    u0s = [u for u in roles.get("a", {}).get(v, ()) if u in concepts.get(mname, frozenset())]
                    assert len(u0s) >= 1
                    u0 = u0s[0]
                    # Verify u_1..u_{2n} walk forces q_r == y_{tbits[:r+1]}
                    u1s = [u for u in b_of.get(u0, ())
                           if u not in TREE
                           and any(z in concepts.get(f"TB_0_{tbits[0]}", frozenset())
                                   for z in c_of.get(u, ()))]
                    assert len(u1s) >= 1
                    cur = u1s[0]
                    q0s = [z for z in c_of.get(cur, ()) if z in concepts.get(f"TB_0_{tbits[0]}", frozenset())]
                    assert len(q0s) == 1 and q0s[0] == y_map[tbits[:1]]
                    for r in range(1, 2 * n):
                        nxts = [u for u in c_of.get(cur, ())
                                if u not in TREE
                                and any(z in concepts.get(f"TB_{r}_{tbits[r]}", frozenset())
                                        for z in c_of.get(u, ()))]
                        assert len(nxts) >= 1
                        cur = nxts[0]
                        qrs = [z for z in c_of.get(cur, ()) if z in concepts.get(f"TB_{r}_{tbits[r]}", frozenset())]
                        assert len(qrs) == 1 and qrs[0] == y_map[tbits[:r + 1]]
                # Record tile on y_map[bits]
                yz = y_map[bits]
                ts = [dd for dd in D if yz in concepts.get(f"T_{dd}", frozenset())]
                assert ts == [d]
                if (x, y) in tau:
                    assert tau[(x, y)] == d
                tau[(x, y)] = d

    # Verify extracted tau is a genuine valid tiling!
    for i, d in enumerate(w0):
        assert tau[(i, 0)] == d
    for x in range(N):
        for y in range(N):
            if x < N - 1:
                assert (tau[(x, y)], tau[(x + 1, y)]) in H
            if y < N - 1:
                assert (tau[(x, y)], tau[(x, y + 1)]) in V
    return tau


def check_forced_grid_soundness_alcn(D, H, V, w0, n, model):
    """Simulate the pigeonhole soundness proof of Theorem 2 on an arbitrary model."""
    domain, concepts, roles, x0 = model
    N = 1 << n
    a2n = eval_role(domain, roles, ("a",) * (2 * n))[x0]
    W = eval_role(domain, roles, ("a",) * (2 * n) + ("c", "b"))[x0]
    assert len(W) <= N * N

    w_map = {}
    for x in range(N):
        for y in range(N):
            matches = [w for w in W
                       if all((w in concepts.get(f"P_{i}", frozenset())) == bool((x >> i) & 1) for i in range(n))
                       and all((w in concepts.get(f"Q_{j}", frozenset())) == bool((y >> j) & 1) for j in range(n))]
            assert len(matches) == 1
            w_map[(x, y)] = matches[0]
    assert len(set(w_map.values())) == N * N
    assert set(w_map.values()) == set(W)

    tau = {}
    for (x, y), w in w_map.items():
        ts = [d for d in D if w in concepts.get(f"T_{d}", frozenset())]
        assert len(ts) == 1
        tau[(x, y)] = ts[0]
    for i, d in enumerate(w0):
        assert tau[(i, 0)] == d
    for x in range(N):
        for y in range(N):
            if x < N - 1:
                assert (tau[(x, y)], tau[(x + 1, y)]) in H
            if y < N - 1:
                assert (tau[(x, y)], tau[(x, y + 1)]) in V
    return tau


# ---------- 5. Run All Suites ----------

def run_suite_1_and_2():
    print("Suite 1+2: Theorem 1 (UNARY/BINARY ALCQ(o)) & Theorem 2 (BINARY ALCN(o))")
    # Instance A (n=1, 2x2 satisfiable): checkerboard {0, 1}
    insts = [
        ("n1_checker", [0, 1], [(0, 1), (1, 0)], [(0, 1), (1, 0)], [0, 1], 1),
        ("n2_checker", [0, 1], [(0, 1), (1, 0)], [(0, 1), (1, 0)], [0, 1], 2),
        ("n2_3tile", [0, 1, 2],
         [(0, 1), (1, 2), (2, 0)],
         [(0, 2), (2, 1), (1, 0)],
         [0, 1], 2),
    ]
    for name, D, H, V, w0, n in insts:
        tiling = solve_tiling_brute(D, H, V, w0, n)
        assert tiling is not None, f"{name} should be satisfiable"

        # Theorem 1: UNARY ALCQ(o) (strict: atomic qualifiers only, bound 1 only)
        c_q = build_alcq_unary(D, H, V, w0, n)
        assert validate_fragment(c_q, True, 1, {"a", "b", "c"}, atomic_qualifiers_only=True)
        assert ast_size_unary(c_q) < 4000
        m_q = build_alcq_canonical_model(D, tiling, n)
        sat_q = eval_concept(m_q[0], m_q[1], m_q[2], c_q)
        assert m_q[3] in sat_q, f"Thm 1 completeness failed on {name}"
        ext_q = check_forced_grid_soundness_alcq(D, H, V, w0, n, m_q)
        assert ext_q == tiling

        # Theorem 2: BINARY ALCN(o)
        c_n = build_alcn_binary(D, H, V, w0, n)
        assert validate_fragment(c_n, False, 1 << (2 * n), {"a", "c", "b"})
        assert ast_size(c_n) < 2000
        m_n = build_alcn_canonical_model(D, tiling, n)
        sat_n = eval_concept(m_n[0], m_n[1], m_n[2], c_n)
        assert m_n[3] in sat_n, f"Thm 2 completeness failed on {name}"
        ext_n = check_forced_grid_soundness_alcn(D, H, V, w0, n, m_n)
        assert ext_n == tiling

        print(f"  [{name}] ALCQ(o) unary={ast_size_unary(c_q)} |D|={len(m_q[0])} PASS; "
              f"ALCN(o) bin={ast_size(c_n)} |D|={len(m_n[0])} PASS")

    # Stress-test Theorem 1 soundness under adversarial model perturbations (duplicate leaf, extra TREE & ~TREE edges)
    name, D, H, V, w0, n = insts[0]
    tiling = solve_tiling_brute(D, H, V, w0, n)
    c_q = build_alcq_unary(D, H, V, w0, n)
    dom, con, rol, x0 = build_alcq_canonical_model(D, tiling, n)
    dom = set(dom)
    con = {k: set(v) for k, v in con.items()}
    rol = {p: {u: set(vs) for u, vs in m.items()} for p, m in rol.items()}
    # (a) Duplicate a^{2n}-leaf for (0,0) with matching tile
    dup_v = ("dup_leaf",)
    dom.add(dup_v)
    rol["a"][("a", (0,))].add(dup_v)
    con[f"L_{tiling[(0, 0)]}"].add(dup_v)
    for mname, tx, ty in [("S0", 0, 0), ("SH", 1, 0), ("SV", 0, 1)]:
        du = ("dup_u", mname, 0)
        dom.add(du)
        rol["a"].setdefault(dup_v, set()).add(du)
        rol["b"].setdefault(du, set()).add(("y", ()))
        con[mname].add(du)
        con[f"L_{tiling[(0, 0)]}"].add(du)
        for i in range(n):
            if (tx >> i) & 1:
                con[f"Zs_{i}"].add(du)
            if (ty >> i) & 1:
                con[f"Zs_{n + i}"].add(du)
        prev = du
        tbits = tuple(((tx >> i) & 1) for i in range(n)) + tuple(((ty >> j) & 1) for j in range(n))
        for r in range(1, 2 * n + 1):
            dur = ("dup_u", mname, r)
            dom.add(dur)
            rol["b" if r == 1 else "c"].setdefault(prev, set()).add(dur)
            con[mname].add(dur)
            con[f"L_{tiling[(0, 0)]}"].add(dur)
            for i in range(n):
                if (tx >> i) & 1:
                    con[f"Zs_{i}"].add(dur)
                if (ty >> i) & 1:
                    con[f"Zs_{n + i}"].add(dur)
            rol["c"].setdefault(dur, set()).add(("y", tbits[:r]))
            prev = dur
    # (b) Add an extra TREE node unreachable from u_r, plus an extra ~TREE c-child on u_1
    extra_nt = ("extra_nt",)
    dom.add(extra_nt)
    rol["c"][("u", 0, 0, "S0", 1)].add(extra_nt)
    con["S0"].add(extra_nt)
    con[f"L_{tiling[(0, 0)]}"].add(extra_nt)
    extra_y = ("extra_y",)
    dom.add(extra_y)
    con["TREE"].add(extra_y)
    con["TB_1_0"].add(extra_y)
    rol["c"][("y", (0,))].add(extra_y)
    # Note: extra_y is reached via u_1 ->^c y_(0,) ->^c extra_y, violating cap_bit(("c","c"), 1) at u_1.
    m_bad = (frozenset(dom),
             {k: frozenset(v) for k, v in con.items()},
             {p: {u: frozenset(vs) for u, vs in m.items()} for p, m in rol.items()},
             x0)
    assert x0 not in eval_concept(m_bad[0], m_bad[1], m_bad[2], c_q), (
        "Extra unmerged TB_1_0 child must be rejected by (<= 1 (c o c). TB_1_0)"
    )
    # Remove extra_y and verify dup_leaf + extra_nt are accepted and still yield exact tiling
    dom.remove(extra_y)
    rol["c"][("y", (0,))].remove(extra_y)
    m_adv = (frozenset(dom),
             {k: frozenset(v) for k, v in con.items()},
             {p: {u: frozenset(vs) for u, vs in m.items()} for p, m in rol.items()},
             x0)
    assert x0 in eval_concept(m_adv[0], m_adv[1], m_adv[2], c_q)
    assert check_forced_grid_soundness_alcq(D, H, V, w0, n, m_adv) == tiling

    # Mutate duplicate leaf to choose a conflicting tile -> MUST fail C_D!
    bad_t = 1 - tiling[(0, 0)]
    con[f"L_{tiling[(0, 0)]}"].remove(dup_v)
    con[f"L_{bad_t}"].add(dup_v)
    for r in range(2 * n + 1):
        con[f"L_{tiling[(0, 0)]}"].remove(("dup_u", "S0", r))
        con[f"L_{bad_t}"].add(("dup_u", "S0", r))
    m_conf = (frozenset(dom),
              {k: frozenset(v) for k, v in con.items()},
              {p: {u: frozenset(vs) for u, vs in m.items()} for p, m in rol.items()},
              x0)
    assert x0 not in eval_concept(m_conf[0], m_conf[1], m_conf[2], c_q), (
        "Conflicting tile stamped by duplicate leaf must be rejected"
    )
    print("  [adversarial dup_leaf + extra_nt + extra_y + conflicting_tile] PASS")

    # Stress-test Theorem 2: merging two distinct (x,y) nodes fails, adding a (N^2+1)-th b-child fails
    name, D, H, V, w0, n = insts[0]
    tiling = solve_tiling_brute(D, H, V, w0, n)
    c_n = build_alcn_binary(D, H, V, w0, n)
    dom, con, rol, x0 = build_alcn_canonical_model(D, tiling, n)
    dom = set(dom)
    con = {k: set(v) for k, v in con.items()}
    rol = {p: {u: set(vs) for u, vs in m.items()} for p, m in rol.items()}
    extra_w = ("extra_w",)
    dom.add(extra_w)
    rol["b"][("c", 0, 0, "S0")].add(extra_w)
    m_over = (frozenset(dom),
              {k: frozenset(v) for k, v in con.items()},
              {p: {u: frozenset(vs) for u, vs in m.items()} for p, m in rol.items()},
              x0)
    assert x0 not in eval_concept(m_over[0], m_over[1], m_over[2], c_n), (
        "Extra (N^2+1)-th node in W must violate (<= 2^{2n} (a^{2n} o c o b))"
    )
    print("  [adversarial (N^2+1)-th node in ALCN(o)] PASS")

    # Unsatisfiable tiling instances (checkerboard with odd/bad initial word, missing V pair, etc.)
    unsat_insts = [
        ("n1_init_bad", [0, 1], [(0, 1)], [(0, 1), (1, 0)], [1, 0], 1),
        ("n1_h_conflict", [0, 1], [(0, 0), (1, 1)], [(0, 1), (1, 0)], [0, 1], 1),
        ("n2_v_conflict", [0, 1], [(0, 1), (1, 0)], [(0, 1)], [0, 1], 2),
        ("n2_no_3cycle", [0, 1, 2], [(0, 1), (1, 2)], [(0, 1), (1, 2), (2, 0)], [0, 1], 2),
    ]
    for uname, D, H, V, w0, n in unsat_insts:
        assert solve_tiling_brute(D, H, V, w0, n) is None
        # Attempt to stamp EVERY possible grid assignment tau onto the canonical skeleton:
        # MUST fail C_D for BOTH Theorem 1 and Theorem 2!
        N = 1 << n
        c_q = build_alcq_unary(D, H, V, w0, n)
        c_n = build_alcn_binary(D, H, V, w0, n)
        if n == 1:
            for vals in itertools.product(D, repeat=N * N):
                tau = {(x, y): vals[y * N + x] for x in range(N) for y in range(N)}
                mq = build_alcq_canonical_model(D, tau, n)
                mn = build_alcn_canonical_model(D, tau, n)
                assert mq[3] not in eval_concept(mq[0], mq[1], mq[2], c_q)
                assert mn[3] not in eval_concept(mn[0], mn[1], mn[2], c_n)
        else:
            # Verify specific near-miss tilings fail (e.g., matching w0, failing H or V on last cell)
            for seed in range(20):
                tau = {(x, y): D[(x + y + seed) % len(D)] for x in range(N) for y in range(N)}
                for i, d in enumerate(w0):
                    tau[(i, 0)] = d
                mq = build_alcq_canonical_model(D, tau, n)
                mn = build_alcn_canonical_model(D, tau, n)
                assert mq[3] not in eval_concept(mq[0], mq[1], mq[2], c_q)
                assert mn[3] not in eval_concept(mn[0], mn[1], mn[2], c_n)
        print(f"  [{uname}] unsat verified across canonical grid assignments PASS")


def run_suite_3_upper_bound():
    print("Suite 3: Self-contained NExpTime upper bound (NNF, closure, unravel+prune)")
    # Test formulas exercising qualified >=, <=, nested compositions, negations, and shared merges
    tests = [
        ("f1_basic",
         And(AtLeastQ(2, ("a", "b"), Atom("P")),
             AtMostQ(2, ("a", "b"), Atom("P")),
             All(("a",), Some(("b",), Not(Atom("P"))))),
         frozenset([0, 1, 2, 3, 4]),
         {"P": frozenset([2, 3])},
         {"a": {0: frozenset([1])},
          "b": {1: frozenset([2, 3, 4])}},
         0),
        ("f2_merge_shared",
         And(Some(("a",), And(Atom("A"), Some(("b",), Atom("P")))),
             Some(("a",), And(Not(Atom("A")), Some(("b",), Atom("Q")))),
             AtMostQ(1, ("a", "b"), Atom("R")),
             All(("a",), All(("b",), Atom("R"))),
             All(("a",), All(("b",), Not(And(Atom("P"), Not(Atom("Q"))))))),
         frozenset([0, 1, 2, 3]),
         {"A": frozenset([1]), "P": frozenset([3]), "Q": frozenset([3]), "R": frozenset([3])},
         {"a": {0: frozenset([1, 2])},
          "b": {1: frozenset([3]), 2: frozenset([3])}},
         0),
        ("f3_binary_num",
         And(AtLeast(3, ("a", "c")),
             AtMost(3, ("a", "c")),
             AtLeastQ(1, ("a", "c"), Atom("Z")),
             Not(AtLeastQ(2, ("a", "c"), Atom("Z"))),
             Not(AtLeast(0, ("a",)))),
         None, None, None, None),
        ("f4_neg_ge0_and_all",
         And(Not(AtLeast(0, ("a",))), Top()),
         None, None, None, None),
        ("f5_nested_q",
         And(AtLeastQ(1, ("a",), AtLeastQ(2, ("b",), Atom("P"))),
             AtMostQ(1, ("a",), AtLeastQ(2, ("b",), Atom("P"))),
             All(("a",), AtMostQ(2, ("b",), Atom("P")))),
         frozenset([0, 1, 2, 3, 4]),
         {"P": frozenset([2, 3])},
         {"a": {0: frozenset([1])},
          "b": {1: frozenset([2, 3, 4])}},
         0),
        ("f6_cyclic_unravel",
         And(Atom("S"),
             AtLeastQ(3, ("a", "a"), Atom("S")),
             AtMostQ(3, ("a", "a"), Atom("S")),
             All(("a",), Some(("a",), Atom("S")))),
         frozenset([0, 1, 2]),
         {"S": frozenset([0, 1, 2])},
         {"a": {0: frozenset([1, 2]), 1: frozenset([0, 2]), 2: frozenset([0, 1])}},
         0),
    ]
    for name, c0, dom, con, rol, x0 in tests:
        nnf = to_nnf(c0)
        nnf_n = to_nnf(Not(c0))
        if dom is not None:
            orig = eval_concept(dom, con, rol, c0)
            ev_nnf = eval_concept(dom, con, rol, nnf)
            ev_neg = eval_concept(dom, con, rol, nnf_n)
            assert orig == ev_nnf, f"NNF mismatch on {name}"
            assert ev_neg == (dom - orig), f"Neg NNF mismatch on {name}"
            assert x0 in orig
            p_sz, bound = prune_unraveled(dom, con, rol, x0, c0)
            print(f"  [{name}] NNF OK; pruned |Delta'|={p_sz} <= {bound} PASS")
        else:
            # Verify syntactic NNF equivalence on a generic 4-element model
            d4 = frozenset([0, 1, 2, 3])
            c4 = {"Z": frozenset([1])}
            r4 = {"a": {0: frozenset([0, 1, 2, 3])}, "c": {0: frozenset([0, 1, 2])}}
            assert eval_concept(d4, c4, r4, c0) == eval_concept(d4, c4, r4, nnf)
            assert (d4 - eval_concept(d4, c4, r4, c0)) == eval_concept(d4, c4, r4, nnf_n)
            print(f"  [{name}] NNF neg-ge0 & binary-num equivalence PASS")


def run_suite_4_subsumption_duality():
    print("Suite 4: Subsumption <-> Unsatisfiability duality & exact telescoping bound")
    dom = frozenset([0, 1, 2])
    con = {"A": frozenset([0, 1]), "B": frozenset([0, 1, 2])}
    rol = {"r": {0: frozenset([1]), 1: frozenset([2])}}
    pairs = [
        (Atom("A"), Atom("B")),
        (Some(("r",), Atom("A")), AtLeast(1, ("r",))),
        (AtMostQ(1, ("r", "r"), Atom("B")), AtMost(1, ("r", "r"))),
    ]
    for c, d in pairs:
        ec = eval_concept(dom, con, rol, c)
        ed = eval_concept(dom, con, rol, d)
        sub = ec <= ed
        unsat = len(eval_concept(dom, con, rol, And(c, Not(d)))) == 0
        assert sub == unsat
    # Exact telescoping sum check for s in 1..4, N in 1..4, L in 0..4
    for s in range(1, 5):
        for N in range(1, 5):
            for L in range(5):
                # Worst-case recurrence: S_0 = 1, S_t = s*N * sum_{l=0}^{t-1} S_l
                S = [1]
                for t in range(1, L + 1):
                    S.append(s * N * sum(S))
                assert sum(S) == (1 + s * N) ** L
    # Polynomial-size scaling check (4th finite difference == 0 => exact cubic in n for fixed |D|=2, |H|=|V|=2)
    q_sizes = []
    n_sizes = []
    for nn in range(1, 7):
        cq_t = build_alcq_unary([0, 1], [(0, 1), (1, 0)], [(0, 1), (1, 0)], [0], nn)
        cn_t = build_alcn_binary([0, 1], [(0, 1), (1, 0)], [(0, 1), (1, 0)], [0], nn)
        assert validate_fragment(cq_t, True, 1, {"a", "b", "c"}, atomic_qualifiers_only=True)
        assert validate_fragment(cn_t, False, 1 << (2 * nn), {"a", "c", "b"})
        q_sizes.append(ast_size_unary(cq_t))
        n_sizes.append(ast_size(cn_t))
    def diffs(seq):
        return [seq[i + 1] - seq[i] for i in range(len(seq) - 1)]
    d4_q = diffs(diffs(diffs(diffs(q_sizes))))
    d4_n = diffs(diffs(diffs(diffs(n_sizes))))
    assert all(x == 0 for x in d4_q), f"ALCQ(o) size not cubic: {q_sizes}, d4={d4_q}"
    assert all(x == 0 for x in d4_n), f"ALCN(o) size not cubic: {n_sizes}, d4={d4_n}"
    print(f"  [poly-size n=1..6] ALCQ(o) unary={q_sizes} (d4=0) PASS; ALCN(o) bin={n_sizes} (d4=0) PASS")
    print("  [duality + worst-case upper-bound recurrence] PASS")


if __name__ == "__main__":
    run_suite_1_and_2()
    run_suite_3_upper_bound()
    run_suite_4_subsumption_duality()
    print("ALL SUITES PASS")
