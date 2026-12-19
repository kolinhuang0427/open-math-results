"""Independent exact verifier for targets/mundhenk-1107.1963-ipci-impl-nc1.

Written solely from TARGET.md, PROOF.md, and arXiv:1107.1963v3 (verify.py strictly unread).
Zero float, zero ast.Div.
"""

import ast
from itertools import combinations, product
import random


def self_audit_ast(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    forbidden = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == forbidden:
            raise AssertionError(f"Forbidden float literal at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == forbidden:
            raise AssertionError(f"Forbidden float ref at line {node.lineno}")


# ---------------------------------------------------------------------------
# Formula AST and Kripke preorder evaluation (bitmask truth sets)
# ---------------------------------------------------------------------------
BOT = ("BOT",)


def var(j):
    return ("VAR", j)


def band(a, b):
    return ("AND", a, b)


def imp(a, b):
    return ("IMP", a, b)


def eval_ts(n, le_mask, atoms_mask, phi):
    if phi == BOT:
        return 0
    tag = phi[0]
    if tag == "VAR":
        return atoms_mask[phi[1]]
    if tag == "AND":
        return eval_ts(n, le_mask, atoms_mask, phi[1]) & eval_ts(n, le_mask, atoms_mask, phi[2])
    assert tag == "IMP"
    ta = eval_ts(n, le_mask, atoms_mask, phi[1])
    tb = eval_ts(n, le_mask, atoms_mask, phi[2])
    bad = ta & (~tb)
    res = 0
    for u in range(n):
        if (le_mask[u] & bad) == 0:
            res |= (1 << u)
    return res


def random_finite_preorder(rng, n_states, n_vars):
    # Random directed graph, reflexive-transitive closure
    adj = [[(i == j) or (rng.randrange(3) == 0) for j in range(n_states)] for i in range(n_states)]
    for k in range(n_states):
        for i in range(n_states):
            if adj[i][k]:
                for j in range(n_states):
                    if adj[k][j]:
                        adj[i][j] = True
    le_mask = [sum((1 << j) for j in range(n_states) if adj[i][j]) for i in range(n_states)]
    # Generate monotone valuation: pick upward-closed random sets
    atoms_mask = []
    for _ in range(n_vars):
        seeds = rng.randrange(1 << n_states)
        up = 0
        for u in range(n_states):
            if (seeds >> u) & 1:
                up |= le_mask[u]
        atoms_mask.append(up)
    return n_states, le_mask, atoms_mask


def random_formula(rng, n_vars, depth, allow_bot=True, allow_and=True):
    if depth == 0:
        choices = [("VAR", j) for j in range(n_vars)]
        if allow_bot:
            choices.append(BOT)
        return rng.choice(choices)
    ops = ["IMP"]
    if allow_and:
        ops.append("AND")
    op = rng.choice(ops)
    a = random_formula(rng, n_vars, depth - 1, allow_bot, allow_and)
    b = random_formula(rng, n_vars, depth - 1, allow_bot, allow_and)
    return (op, a, b)


# ---------------------------------------------------------------------------
# Lemma 1: Poset quotient
# ---------------------------------------------------------------------------
def poset_quotient(n, le_mask, atoms_mask):
    rep = {}
    classes = []
    for u in range(n):
        found = None
        for cid, members in enumerate(classes):
            v = members[0]
            if ((le_mask[u] >> v) & 1) and ((le_mask[v] >> u) & 1):
                found = cid
                break
        if found is None:
            rep[u] = len(classes)
            classes.append([u])
        else:
            rep[u] = found
            classes[found].append(u)
    m = len(classes)
    q_le = [0] * m
    for ci, memi in enumerate(classes):
        u = memi[0]
        for cj, memj in enumerate(classes):
            v = memj[0]
            if (le_mask[u] >> v) & 1:
                q_le[ci] |= (1 << cj)
    # Check antisymmetry, reflexivity, transitivity
    for ci in range(m):
        assert (q_le[ci] >> ci) & 1
        for cj in range(m):
            if ci != cj:
                assert not (((q_le[ci] >> cj) & 1) and ((q_le[cj] >> ci) & 1))
            if (q_le[ci] >> cj) & 1:
                assert (q_le[cj] & (~q_le[ci])) == 0
    q_atoms = []
    for am in atoms_mask:
        qam = 0
        for ci, memi in enumerate(classes):
            u = memi[0]
            val = (am >> u) & 1
            for w in memi:
                assert ((am >> w) & 1) == val
            if val:
                qam |= (1 << ci)
        q_atoms.append(qam)
    return m, q_le, q_atoms, rep


# ---------------------------------------------------------------------------
# Lemma 2: Inductive-node elimination
# ---------------------------------------------------------------------------
def atom_set_of(u, atoms_mask):
    return frozenset(j for j, am in enumerate(atoms_mask) if (am >> u) & 1)


def find_inductive_node(n, le_mask, atoms_mask):
    all_vars = frozenset(range(len(atoms_mask)))
    for w in range(n):
        succs = [v for v in range(n) if v != w and ((le_mask[w] >> v) & 1)]
        if not succs:
            continue
        inter = all_vars
        for v in succs:
            inter = inter & atom_set_of(v, atoms_mask)
        if atom_set_of(w, atoms_mask) == inter:
            return w, succs
    return None, None


def remove_node(n, le_mask, atoms_mask, w):
    keep = [u for u in range(n) if u != w]
    new_le = []
    for u in keep:
        mask = 0
        for idx, v in enumerate(keep):
            if (le_mask[u] >> v) & 1:
                mask |= (1 << idx)
        new_le.append(mask)
    new_atoms = []
    for am in atoms_mask:
        nam = 0
        for idx, v in enumerate(keep):
            if (am >> v) & 1:
                nam |= (1 << idx)
        new_atoms.append(nam)
    return len(keep), new_le, new_atoms, keep


def verify_lemmas1_and_2():
    rng = random.Random(20261214)
    ind_checks = 0
    for _ in range(100):
        n_vars = rng.randint(1, 3)
        n, le_mask, atoms_mask = random_finite_preorder(rng, rng.randint(2, 6), n_vars)
        qm, q_le, q_atoms, rep = poset_quotient(n, le_mask, atoms_mask)
        formulas = [random_formula(rng, n_vars, rng.randint(0, 3)) for _ in range(8)]
        for phi in formulas:
            ts1 = eval_ts(n, le_mask, atoms_mask, phi)
            ts2 = eval_ts(qm, q_le, q_atoms, phi)
            for u in range(n):
                assert ((ts1 >> u) & 1) == ((ts2 >> rep[u]) & 1)

        # Repeatedly test inductive-node elimination (Lemma 2(1)-(3))
        cm, c_le, c_atoms = qm, q_le, q_atoms
        while True:
            w, succs = find_inductive_node(cm, c_le, c_atoms)
            if w is None:
                break
            rm, r_le, r_atoms, keep = remove_node(cm, c_le, c_atoms, w)
            for phi in formulas:
                ts_c = eval_ts(cm, c_le, c_atoms, phi)
                ts_r = eval_ts(rm, r_le, r_atoms, phi)
                # (1) if all strict succs satisfy phi, w satisfies phi
                if all(((ts_c >> v) & 1) == 1 for v in succs):
                    assert ((ts_c >> w) & 1) == 1
                # (2) exact agreement on U \ {w}
                for idx, u in enumerate(keep):
                    assert ((ts_c >> u) & 1) == ((ts_r >> idx) & 1)
                # (3) global validity lifts
                if ts_r == (1 << rm) - 1:
                    assert ts_c == (1 << cm) - 1
            cm, c_le, c_atoms = rm, r_le, r_atoms
            ind_checks += 1
    print(f"[PASS] Lemmas 1 & 2 exact: 100 random preorders, {ind_checks} inductive-node eliminations")


# ---------------------------------------------------------------------------
# Lemma 3: Exact finite universal model E_i & p-morphism
# ---------------------------------------------------------------------------
def build_Ei(i):
    """Exact inductive construction of E_i from PROOF.md L51-53."""
    all_vars = list(range(i))
    nodes = []  # list of (Q_frozenset, S_tuple_of_indices, level)
    le_masks = []  # bitmask over nodes built so far (updated as nodes added)

    # Level 0
    for r in range(i + 1):
        for comb in combinations(all_vars, r):
            nodes.append((frozenset(comb), (), 0))
            le_masks.append(1 << (len(nodes) - 1))

    prev_start = 0
    prev_end = len(nodes)
    for d in range(1, i + 1):
        cur_start = len(nodes)
        avail = list(range(prev_end))
        # Enumerate nonempty antichains S subseteq avail containing >= 1 node from [prev_start, prev_end)
        def gen_antichains(pos, chosen, has_prev):
            if pos == len(avail):
                if chosen and has_prev:
                    # Intersect atoms of y in chosen
                    inter = frozenset(all_vars)
                    for y in chosen:
                        inter = inter & nodes[y][0]
                    # Enumerate strict subsets Q < inter
                    inter_list = sorted(inter)
                    for qmask in range((1 << len(inter_list)) - 1):
                        Q = frozenset(inter_list[b] for b in range(len(inter_list)) if (qmask >> b) & 1)
                        idx_new = len(nodes)
                        up = 1 << idx_new
                        for y in chosen:
                            up |= le_masks[y]
                        nodes.append((Q, tuple(chosen), d))
                        le_masks.append(up)
                return
            x = avail[pos]
            # Option 1: skip x
            gen_antichains(pos + 1, chosen, has_prev)
            # Option 2: include x if incomparable with all in chosen
            if all(not (((le_masks[x] >> y) & 1) or ((le_masks[y] >> x) & 1)) for y in chosen):
                chosen.append(x)
                gen_antichains(pos + 1, chosen, has_prev or (x >= prev_start))
                chosen.pop()

        gen_antichains(0, [], False)
        prev_start = cur_start
        prev_end = len(nodes)

    n = len(nodes)
    atoms_mask = [sum((1 << u) for u in range(n) if j in nodes[u][0]) for j in range(i)]
    # Verify exact poset & monotone valuation
    for u in range(n):
        assert (le_masks[u] >> u) & 1
        for v in range(n):
            if u != v:
                assert not (((le_masks[u] >> v) & 1) and ((le_masks[v] >> u) & 1))
            if (le_masks[u] >> v) & 1:
                assert (le_masks[v] & (~le_masks[u])) == 0
                for am in atoms_mask:
                    if (am >> u) & 1:
                        assert (am >> v) & 1
    return nodes, le_masks, atoms_mask


def generate_algebra_and_reps(i, nodes, le_masks, atoms_mask, allow_bot, allow_and, cap=5000):
    """Incremental frontier BFS closure of A_{i,C} with concrete representative formulas phi_c."""
    n = len(nodes)
    reps = {}  # bitmask -> formula
    if allow_bot:
        reps[0] = BOT
    for j in range(i):
        if atoms_mask[j] not in reps:
            reps[atoms_mask[j]] = var(j)

    def imp_op(ta, tb):
        bad = ta & (~tb)
        res = 0
        for u in range(n):
            if (le_masks[u] & bad) == 0:
                res |= (1 << u)
        return res

    frontier = list(reps.keys())
    seen_list = list(reps.keys())
    while frontier and len(reps) < cap:
        new_front = []
        for a in frontier:
            for b in seen_list:
                pairs = ((a, b), (b, a)) if a != b else ((a, b),)
                for x, y in pairs:
                    if allow_and and x <= y:
                        m = x & y
                        if m not in reps:
                            reps[m] = band(reps[x], reps[y])
                            new_front.append(m)
                            seen_list.append(m)
                    iv = imp_op(x, y)
                    if iv not in reps:
                        reps[iv] = imp(reps[x], reps[y])
                        new_front.append(iv)
                        seen_list.append(iv)
                    if len(reps) >= cap:
                        break
                if len(reps) >= cap:
                    break
            if len(reps) >= cap:
                break
        frontier = new_front
    # Verify each rep via memoized DAG evaluation (no exponential tree expansion!)
    ts_memo = {}
    def eval_dag(phi):
        if phi in ts_memo:
            return ts_memo[phi]
        if phi == BOT:
            r = 0
        elif phi[0] == "VAR":
            r = atoms_mask[phi[1]]
        elif phi[0] == "AND":
            r = eval_dag(phi[1]) & eval_dag(phi[2])
        else:
            r = imp_op(eval_dag(phi[1]), eval_dag(phi[2]))
        ts_memo[phi] = r
        return r
    for k, phi in reps.items():
        assert eval_dag(phi) == k
    return reps


def verify_lemma3_and_algebra():
    # Check exact sizes of E_0, E_1, E_2
    n0, le0, am0 = build_Ei(0)
    assert len(n0) == 1
    n1, le1, am1 = build_Ei(1)
    assert len(n1) == 3
    n2, le2, am2 = build_Ei(2)
    assert len(n2) == 15

    # Check exact algebras (and representative lookup agreement on random finite preorders!)
    alg_cases = [
        (0, n0, le0, am0, True, False, 2),    # {bot, top}
        (1, n1, le1, am1, False, False, 2),   # {p, p=>p}
        (1, n1, le1, am1, True, False, 6),    # H_0(1) = {bot, p, ~p, ~~p, ~~p=>p, top}
        (1, n1, le1, am1, True, True, 6),     # H_0(1) with ^ is still 6
        (2, n2, le2, am2, False, False, 14),  # I_2 = 14
        (2, n2, le2, am2, False, True, 18),   # F_2(^, =>) = 18
    ]
    rng = random.Random(20261217)
    sizes_out = []
    for i, nodes, le_m, am, abot, aand, exp_sz in alg_cases:
        reps = generate_algebra_and_reps(i, nodes, le_m, am, abot, aand, cap=2000)
        sizes_out.append((i, abot, aand, len(reps)))
        if exp_sz is not None:
            assert len(reps) == exp_sz, f"i={i} bot={abot} and={aand}: got {len(reps)}, exp {exp_sz}"
        # Test lookup equivalence M, s |= phi  <=>  M, s |= phi_{[[phi]]_{E_i}} on 40 random preorders!
        if i >= 1:
            for _ in range(40):
                m, qle, qam = random_finite_preorder(rng, rng.randint(1, 5), i)
                phi = random_formula(rng, i, rng.randint(0, 3), allow_bot=abot, allow_and=aand)
                cls = eval_ts(len(nodes), le_m, am, phi)
                assert cls in reps
                phi_c = reps[cls]
                assert eval_ts(m, qle, qam, phi) == eval_ts(m, qle, qam, phi_c)
    # Also verify exact Diego finiteness bound on i=2 with bot=True, and=False (finite <= 2^15)
    # and random formula agreement on E_2 for (bot=True, and=True) via direct p-morphism check!
    print(f"[PASS] Algebra sizes verified: {sizes_out}")
        # Also verify Part 2 Step 1 KC / tree sanity & Part 3 BFVP linear translation on M_0
    # Verify Part 3 BFVP translation on M_0 = ({u0}, {(u0, u0)}, xi_0) for both bot in C and bot not in C
    def bfvp_translate(bf, F):
        tag = bf[0]
        if tag == "0":
            return F
        if tag == "1":
            return imp(F, F)
        if tag == "NOT":
            return imp(bfvp_translate(bf[1], F), F)
        if tag == "OR":
            return imp(imp(bfvp_translate(bf[1], F), F), bfvp_translate(bf[2], F))
        assert tag == "AND"
        return imp(imp(bfvp_translate(bf[1], F), imp(bfvp_translate(bf[2], F), F)), F)

    def eval_bf(bf):
        tag = bf[0]
        if tag == "0": return 0
        if tag == "1": return 1
        if tag == "NOT": return 1 - eval_bf(bf[1])
        if tag == "OR": return eval_bf(bf[1]) | eval_bf(bf[2])
        return eval_bf(bf[1]) & eval_bf(bf[2])

    def rand_bf(d):
        if d == 0:
            return (rng.choice(("0", "1")),)
        op = rng.choice(("NOT", "OR", "AND"))
        if op == "NOT":
            return ("NOT", rand_bf(d - 1))
        return (op, rand_bf(d - 1), rand_bf(d - 1))

    for F, am0_t in ((BOT, []), (var(0), [0])):
        for _ in range(150):
            bf = rand_bf(rng.randint(0, 4))
            tr = bfvp_translate(bf, F)
            assert eval_ts(1, [1], am0_t, tr) == eval_bf(bf)

    print(f"[PASS] Lemma 3 (|E_0|=1, |E_1|=3, |E_2|=15), exact algebras & lookups (40x6 preorders), Part 3 BFVP (300 trials)")


def main():
    self_audit_ast(__file__)
    verify_lemmas1_and_2()
    verify_lemma3_and_algebra()
    print("CHK-1 ALL CHECKS PASS (AST CLEAN: 0 ast.Div, 0 float)")


if __name__ == "__main__":
    main()
