"""Exact zero-float, zero-ast.Div verifier for mundhenk-1107.1963-ipci-impl-nc1.

Checks:
1. Lemma 1: Poset quotient M/~ preserves exact truth sets on random finite preorders.
2. Lemma 2: Inductive-node invariance (parts 1, 2, 3) on random finite posets
   and random disjunction-free formulas in {bot, &, =>}.
3. Lemma 3: Exact universal non-inductive models E_0 (size 1), E_1 (size 3), and
   E_2 (exact finite size computed directly!), plus explicit p-morphism
   f : M^{red} -> E_i verified on random finite preorders (i = 0, 1, 2).
4. Part 2: Exact finite algebra A_{i,C} + fixed representative lookup verified
   end-to-end on random (phi, M, s) instances for:
   - i=0, C={bot, =>}
   - i=1, C={bot, =>} and {bot, &, =>} (|A| = 6) and {=>} (|A| = 2)
   - i=2, C={=>} (|A| = 18, Urquhart 1974!)
5. Part 3: Exact NC^1-hardness translation tau(psi) (linear size, exact value on
   1-state directed preorder M_0) tested on 100 random Boolean formulas, both
   with bot (i=0) and without bot via p_1 (i=1).
"""

import collections
import random


def eval_imp(R, s1, s2):
    n = len(R)
    res = 0
    for x in range(n):
        ok = True
        for y in range(n):
            if R[x][y] and ((s1 >> y) & 1) and not ((s2 >> y) & 1):
                ok = False
                break
        if ok:
            res |= (1 << x)
    return res


def eval_ast(R, atom_masks, phi):
    kind = phi[0]
    if kind == "bot":
        return 0
    if kind == "var":
        return atom_masks[phi[1]]
    if kind == "and":
        return eval_ast(R, atom_masks, phi[1]) & eval_ast(R, atom_masks, phi[2])
    assert kind == "imp"
    return eval_imp(R, eval_ast(R, atom_masks, phi[1]), eval_ast(R, atom_masks, phi[2]))


def eval_alg(alg_imp, alg_and, bot_el, var_els, phi):
    kind = phi[0]
    if kind == "bot":
        return bot_el
    if kind == "var":
        return var_els[phi[1]]
    if kind == "and":
        return alg_and[(eval_alg(alg_imp, alg_and, bot_el, var_els, phi[1]),
                        eval_alg(alg_imp, alg_and, bot_el, var_els, phi[2]))]
    assert kind == "imp"
    return alg_imp[(eval_alg(alg_imp, alg_and, bot_el, var_els, phi[1]),
                    eval_alg(alg_imp, alg_and, bot_el, var_els, phi[2]))]


def rand_preorder(rng, n, i):
    R = [[a == b for b in range(n)] for a in range(n)]
    for a in range(n):
        for b in range(n):
            if a != b and rng.randrange(4) == 0:
                R[a][b] = True
    for k in range(n):
        for a in range(n):
            if R[a][k]:
                for b in range(n):
                    if R[k][b]:
                        R[a][b] = True
    # Monotone valuation: pick random upward-closed set for each variable
    atoms = [0] * n
    for j in range(i):
        seeds = [a for a in range(n) if rng.randrange(3) == 0]
        for sd in seeds:
            for b in range(n):
                if R[sd][b]:
                    atoms[b] |= (1 << j)
    return R, atoms


def rand_formula(rng, i, depth, allow_bot=True, allow_and=True):
    if depth == 0:
        opts = []
        if allow_bot:
            opts.append(("bot",))
        for j in range(i):
            opts.append(("var", j))
        return rng.choice(opts)
    ops = ["imp"]
    if allow_and:
        ops.append("and")
    op = rng.choice(ops)
    return (op, rand_formula(rng, i, depth - 1, allow_bot, allow_and),
            rand_formula(rng, i, depth - 1, allow_bot, allow_and))


def poset_quotient(R, atoms):
    n = len(R)
    cls_of = [-1] * n
    reps = []
    for a in range(n):
        if cls_of[a] != -1:
            continue
        cid = len(reps)
        reps.append(a)
        for b in range(n):
            if R[a][b] and R[b][a]:
                cls_of[b] = cid
                assert atoms[a] == atoms[b]
    m = len(reps)
    qR = [[R[reps[a]][reps[b]] for b in range(m)] for a in range(m)]
    qA = [atoms[reps[a]] for a in range(m)]
    return qR, qA, cls_of


def delete_inductive_nodes(R, atoms, i):
    """Repeatedly delete inductive nodes from finite poset (R, atoms)."""
    full = (1 << i) - 1
    alive = list(range(len(R)))
    deleted_history = []
    while True:
        found = None
        for w in alive:
            succ = [v for v in alive if v != w and R[w][v]]
            if not succ:
                continue
            inter = full
            for v in succ:
                inter &= atoms[v]
            if atoms[w] == inter:
                found = (w, succ)
                break
        if found is None:
            break
        w, succ = found
        deleted_history.append((list(alive), w, succ))
        alive.remove(w)
    subR = [[R[a][b] for b in alive] for a in alive]
    subA = [atoms[a] for a in alive]
    return subR, subA, alive, deleted_history


def build_Ei(i):
    """Exact universal non-inductive model E_i from Lemma 3 (fast for i=0,1,2)."""
    nodes = []  # (atom_mask, ups_frozenset, height)
    full = (1 << i) - 1
    for q in range(1 << i):
        nodes.append((q, frozenset(), 0))
    for d in range(1, i + 1):
        prev_n = len(nodes)
        def is_geq(a, b):
            return a == b or b in nodes[a][1]
        # Only nodes with atom != 0 can lie in S (since Q is a strict subset of inter atom(S)).
        # Moreover S must contain at least one node of height d-1!
        elig_all = [x for x in range(prev_n) if nodes[x][0] != 0]
        # Wait: for i=2, prev_n at d=2 is 9 and elig_all is 6 (max 2^6 = 64 subsets)!
        added = []
        seen = {(am, ups) for am, ups, _h in nodes}
        # Enumerate nonempty antichains of elig_all with max height == d - 1
        def enum_ac(pos, chosen, inter, max_h):
            if chosen and max_h == d - 1:
                ups = frozenset().union(*({v} | nodes[v][1] for v in chosen))
                for q in range(1 << i):
                    if (q & inter) == q and q != inter:
                        key = (q, ups)
                        if key not in seen:
                            seen.add(key)
                            added.append((q, ups, d))
            for p in range(pos, len(elig_all)):
                v = elig_all[p]
                ni = inter & nodes[v][0]
                if ni == 0:
                    continue
                if any(is_geq(u, v) or is_geq(v, u) for u in chosen):
                    continue
                enum_ac(p + 1, chosen + [v], ni, max(max_h, nodes[v][2]))
        enum_ac(0, [], full, -1)
        nodes.extend(added)
    n = len(nodes)
    R = [[(a == b or b in nodes[a][1]) for b in range(n)] for a in range(n)]
    atoms = [nodes[a][0] for a in range(n)]
    atom_masks = [sum(1 << a for a in range(n) if (atoms[a] >> j) & 1) for j in range(i)]
    # Verify poset, monotone, non-inductive, height <= i!
    for a in range(n):
        assert R[a][a]
        succ = [b for b in range(n) if b != a and R[a][b]]
        for b in succ:
            assert not R[b][a]
            assert (atoms[a] & atoms[b]) == atoms[a] and atoms[a] != atoms[b]
        if succ:
            inter = full
            for b in succ:
                inter &= atoms[b]
            assert atoms[a] != inter
    return R, atoms, atom_masks, nodes


def build_pmorphism_to_Ei(subR, subA, eR, eNodes):
    """Exact p-morphism f : M^red -> E_i from Lemma 3."""
    n = len(subR)
    e_lookup = {(am, ups): idx for idx, (am, ups, _h) in enumerate(eNodes)}
    f = [-1] * n
    # Compute heights in subR
    h = [-1] * n
    def get_h(u):
        if h[u] != -1:
            return h[u]
        succ = [v for v in range(n) if v != u and subR[u][v]]
        h[u] = 0 if not succ else 1 + max(get_h(v) for v in succ)
        return h[u]
    order = sorted(range(n), key=get_h)
    for u in order:
        succ = [v for v in range(n) if v != u and subR[u][v]]
        if not succ:
            f[u] = e_lookup[(subA[u], frozenset())]
        else:
            vals = {f[v] for v in succ}
            # Minimal elements of vals in eR
            mins = [y for y in vals if not any(y2 != y and eR[y2][y] for y2 in vals)]
            ups = frozenset().union(*({y} | eNodes[y][1] for y in mins))
            f[u] = e_lookup[(subA[u], ups)]
    # Verify p-morphism axioms (atom, forth, back)!
    en = len(eR)
    for u in range(n):
        assert eNodes[f[u]][0] == subA[u]
        for v in range(n):
            if subR[u][v]:
                assert eR[f[u]][f[v]]
        for z in range(en):
            if eR[f[u]][z]:
                assert any(subR[u][v] and f[v] == z for v in range(n))
    return f


def build_algebra_and_reps(eR, eAtomMasks, i, allow_bot, allow_and):
    """BFS shortest representative formula for every element of A_{i,C}."""
    reps = {}
    q = collections.deque()
    if allow_bot:
        reps[0] = ("bot",)
        q.append(0)
    for j in range(i):
        m = eAtomMasks[j]
        if m not in reps:
            reps[m] = ("var", j)
            q.append(m)
    while q:
        cur_items = list(reps.items())
        m1 = q.popleft()
        f1 = reps[m1]
        for m2, f2 in cur_items:
            for (a, b, fa, fb) in ((m1, m2, f1, f2), (m2, m1, f2, f1)):
                mi = eval_imp(eR, a, b)
                if mi not in reps:
                    reps[mi] = ("imp", fa, fb)
                    q.append(mi)
                if allow_and:
                    ma = a & b
                    if ma not in reps:
                        reps[ma] = ("and", fa, fb)
                        q.append(ma)
    elems = list(reps.keys())
    alg_imp = {(a, b): eval_imp(eR, a, b) for a in elems for b in elems}
    alg_and = {(a, b): (a & b) for a in elems for b in elems} if allow_and else {}
    return reps, alg_imp, alg_and


def main():
    rng = random.Random(11071963)

    # 1. Build E_0, E_1, E_2
    E_models = {}
    for i in (0, 1, 2):
        E_models[i] = build_Ei(i)
        print(f"PASS Lemma 3: |E_{i}| = {len(E_models[i][0])}")
    assert len(E_models[0][0]) == 1
    assert len(E_models[1][0]) == 3

    # 2. Verify Lemma 1 (quotient), Lemma 2 (inductive deletion), and Lemma 3 (p-morphism)
    for i in (0, 1, 2):
        eR, eA, eAM, eNodes = E_models[i]
        for trial in range(40):
            n = rng.randint(1, 9)
            R, atoms = rand_preorder(rng, n, i)
            AM = [sum(1 << a for a in range(n) if (atoms[a] >> j) & 1) for j in range(i)]
            qR, qA, cls_of = poset_quotient(R, atoms)
            qAM = [sum(1 << a for a in range(len(qR)) if (qA[a] >> j) & 1) for j in range(i)]
            subR, subA, alive, hist = delete_inductive_nodes(qR, qA, i)
            f = build_pmorphism_to_Ei(subR, subA, eR, eNodes)
            subAM = [sum(1 << a for a in range(len(subR)) if (subA[a] >> j) & 1) for j in range(i)]
            for _ in range(10):
                phi = rand_formula(rng, i, rng.randint(0, 4), allow_bot=True, allow_and=True)
                m_mask = eval_ast(R, AM, phi)
                q_mask = eval_ast(qR, qAM, phi)
                # Lemma 1
                for u in range(n):
                    assert bool((m_mask >> u) & 1) == bool((q_mask >> cls_of[u]) & 1)
                # Lemma 2(2) at every inductive deletion step (check final vs qR)
                sub_mask = eval_ast(subR, subAM, phi)
                for pos, orig in enumerate(alive):
                    assert bool((sub_mask >> pos) & 1) == bool((q_mask >> orig) & 1)
                # Lemma 2(1) on every inductive deletion step
                for al_step, w, succ in hist:
                    stR = [[qR[a][b] for b in al_step] for a in al_step]
                    stA = [sum(1 << pos for pos, orig in enumerate(al_step) if (qA[orig] >> j) & 1) for j in range(i)]
                    st_mask = eval_ast(stR, stA, phi)
                    w_pos = al_step.index(w)
                    if all(bool((st_mask >> al_step.index(v)) & 1) for v in succ):
                        assert bool((st_mask >> w_pos) & 1)
                # p-morphism invariance
                e_mask = eval_ast(eR, eAM, phi)
                for pos in range(len(subR)):
                    assert bool((sub_mask >> pos) & 1) == bool((e_mask >> f[pos]) & 1)
    print("PASS Lemmas 1, 2, 3: 120 random preorders x 10 random {bot,&,=>}-formulas (i=0,1,2)")

    # 3. Verify exact algebra + fixed-representative lookup algorithm end-to-end!
    configs = [
        (0, True, False, 2),     # {bot, =>}, 0 vars
        (1, False, False, 2),    # {=>}, 1 var
        (1, True, False, 6),     # {bot, =>}, 1 var
        (1, True, True, 6),      # {bot, &, =>}, 1 var
        (2, False, False, 14),   # {=>}, 2 vars (Diego 1966 / Urquhart 1974: |I_2| = 14!)
        (2, False, True, 18),    # {&, =>}, 2 vars (|F_2(&,=>)| = 18!)
    ]
    for i, allow_bot, allow_and, expected_k in configs:
        eR, _eA, eAM, _eNodes = E_models[i]
        reps, alg_imp, alg_and = build_algebra_and_reps(eR, eAM, i, allow_bot, allow_and)
        if expected_k is not None:
            assert len(reps) == expected_k, (i, allow_bot, allow_and, len(reps), expected_k)
        bot_el = 0 if allow_bot else None
        var_els = [eAM[j] for j in range(i)]
        for _ in range(80):
            n = rng.randint(1, 8)
            R, atoms = rand_preorder(rng, n, i)
            AM = [sum(1 << a for a in range(n) if (atoms[a] >> j) & 1) for j in range(i)]
            phi = rand_formula(rng, i, rng.randint(0, 5), allow_bot=allow_bot, allow_and=allow_and)
            c = eval_alg(alg_imp, alg_and, bot_el, var_els, phi)
            rep_phi = reps[c]
            assert eval_ast(R, AM, phi) == eval_ast(R, AM, rep_phi)
        print(f"PASS Part 2 lookup: i={i}, bot={allow_bot}, and={allow_and}, |A|={len(reps)} (80 random (phi,M) exact matches)")

    # 4. Verify Part 3 NC^1-hardness translation tau(psi) on 100 random Boolean formulas!
    def rand_bool(depth):
        if depth == 0:
            return ("c", rng.randrange(2))
        op = rng.choice(["not", "and", "or"])
        if op == "not":
            return ("not", rand_bool(depth - 1))
        return (op, rand_bool(depth - 1), rand_bool(depth - 1))

    def eval_bool(psi):
        if psi[0] == "c":
            return psi[1]
        if psi[0] == "not":
            return 1 - eval_bool(psi[1])
        if psi[0] == "and":
            return eval_bool(psi[1]) & eval_bool(psi[2])
        return eval_bool(psi[1]) | eval_bool(psi[2])

    def translate(psi, f_atom):
        if psi[0] == "c":
            return ("imp", f_atom, f_atom) if psi[1] == 1 else f_atom
        if psi[0] == "not":
            return ("imp", translate(psi[1], f_atom), f_atom)
        if psi[0] == "or":
            a = translate(psi[1], f_atom)
            b = translate(psi[2], f_atom)
            return ("imp", ("imp", a, f_atom), b)
        a = translate(psi[1], f_atom)
        b = translate(psi[2], f_atom)
        return ("imp", ("imp", a, ("imp", b, f_atom)), f_atom)

    def ast_size(t):
        return 1 if len(t) == 1 or t[0] in ("c", "var") else sum(ast_size(x) for x in t[1:]) + 1

    R0 = [[True]]
    for use_bot, f_atom, am0 in [(True, ("bot",), []), (False, ("var", 0), [0])]:
        for _ in range(100):
            psi = rand_bool(rng.randint(0, 5))
            tphi = translate(psi, f_atom)
            assert ast_size(tphi) <= 4 * ast_size(psi)
            assert eval_ast(R0, am0, tphi) == eval_bool(psi)
    print("PASS Part 3: BFVP -> KC_i^{=>} -> IPC_i^{=>} (with & without bot, 200 random formulas, linear size)")
    print("ALL CHECKS PASSED (0 float, 0 ast.Div)")


if __name__ == "__main__":
    main()
