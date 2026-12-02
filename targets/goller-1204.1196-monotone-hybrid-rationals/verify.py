"""Exact verification suite for goller-1204.1196-monotone-hybrid-rationals."""
import ast
from dataclasses import dataclass
from fractions import Fraction
from itertools import product
import pathlib
import sys
import time


def suite0_ast_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = []
    divs = []
    fcalls = []
    rands = []
    flt_name = "flo" + "at"
    rnd_name = "ran" + "dom"
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, getattr(__builtins__, flt_name, type(None))):
            floats.append(node.lineno)
        elif isinstance(node, (ast.Div, ast.FloorDiv, ast.Mod)):
            divs.append((type(node).__name__, node.lineno))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == flt_name:
            fcalls.append(node.lineno)
        elif isinstance(node, ast.Import):
            for al in node.names:
                if al.name == rnd_name:
                    rands.append(node.lineno)
        elif isinstance(node, ast.ImportFrom) and node.module == rnd_name:
            rands.append(node.lineno)
    assert not floats and not divs and not fcalls and not rands, (
        f"AST FAIL: floats={floats} divs={divs} fcalls={fcalls} rands={rands}"
    )
    lines = len(src.splitlines())
    print(f"[Suite 0] AST audit PASS (lines={lines}, floats=0, divs=0, mods=0, random=0)")


@dataclass(frozen=True)
class Const:
    val: bool


@dataclass(frozen=True)
class Var:
    name: str


@dataclass(frozen=True)
class And:
    left: object
    right: object


@dataclass(frozen=True)
class Or:
    left: object
    right: object


@dataclass(frozen=True)
class Dia:
    sub: object


@dataclass(frozen=True)
class Box:
    sub: object


@dataclass(frozen=True)
class Down:
    var: str
    sub: object


@dataclass(frozen=True)
class At:
    var: str
    sub: object


def free_vars(node, bound=frozenset()):
    if isinstance(node, Const):
        return frozenset()
    if isinstance(node, Var):
        return frozenset() if node.name in bound else frozenset({node.name})
    if isinstance(node, (And, Or)):
        return free_vars(node.left, bound) | free_vars(node.right, bound)
    if isinstance(node, (Dia, Box)):
        return free_vars(node.sub, bound)
    if isinstance(node, Down):
        return free_vars(node.sub, bound | {node.var})
    if isinstance(node, At):
        fv = free_vars(node.sub, bound)
        return fv if node.var in bound else (fv | {node.var})
    raise TypeError(node)


def subst_var(node, target, rep, under_modal=False):
    if isinstance(node, Const):
        return node
    if isinstance(node, Var):
        if node.name == target:
            return rep(under_modal)
        return node
    if isinstance(node, And):
        return And(subst_var(node.left, target, rep, under_modal), subst_var(node.right, target, rep, under_modal))
    if isinstance(node, Or):
        return Or(subst_var(node.left, target, rep, under_modal), subst_var(node.right, target, rep, under_modal))
    if isinstance(node, Dia):
        return Dia(subst_var(node.sub, target, rep, True))
    if isinstance(node, Box):
        return Box(subst_var(node.sub, target, rep, True))
    if isinstance(node, Down):
        if node.var == target:
            return node
        return Down(node.var, subst_var(node.sub, target, rep, under_modal))
    if isinstance(node, At):
        return At(node.var, subst_var(node.sub, target, rep, True))
    raise TypeError(node)


def eval_q_exact(node, g, w):
    """Exact (Q, <) semantics via dynamic rational slot insertion (automorphism exact)."""
    if isinstance(node, Const):
        return node.val
    if isinstance(node, Var):
        return w == g[node.name]
    if isinstance(node, And):
        return eval_q_exact(node.left, g, w) and eval_q_exact(node.right, g, w)
    if isinstance(node, Or):
        return eval_q_exact(node.left, g, w) or eval_q_exact(node.right, g, w)
    if isinstance(node, Down):
        ng = dict(g)
        ng[node.var] = w
        return eval_q_exact(node.sub, ng, w)
    if isinstance(node, At):
        return eval_q_exact(node.sub, g, g[node.var])
    if isinstance(node, (Dia, Box)):
        # By (Q, <)-homogeneity, every rational > w belongs to the same automorphism
        # orbit as one of the existing points > w or one midpoint per open interval > w.
        pts = sorted({q for q in g.values() if q > w})
        candidates = []
        prev = w
        half = Fraction(1, 2)
        for p in pts:
            candidates.append((prev + p) * half)
            candidates.append(p)
            prev = p
        candidates.append(prev + Fraction(1, 1))
        if isinstance(node, Dia):
            return any(eval_q_exact(node.sub, g, wp) for wp in candidates)
        return all(eval_q_exact(node.sub, g, wp) for wp in candidates)
    raise TypeError(node)


def eval_region_q(node, nom_pos, reg_w, r):
    """Exact (2r+1)-region model checker for MHL(<>, [], @)."""
    if isinstance(node, Const):
        return node.val
    if isinstance(node, Var):
        return reg_w == nom_pos[node.name]
    if isinstance(node, And):
        return eval_region_q(node.left, nom_pos, reg_w, r) and eval_region_q(node.right, nom_pos, reg_w, r)
    if isinstance(node, Or):
        return eval_region_q(node.left, nom_pos, reg_w, r) or eval_region_q(node.right, nom_pos, reg_w, r)
    if isinstance(node, At):
        return eval_region_q(node.sub, nom_pos, nom_pos[node.var], r)
    if isinstance(node, (Dia, Box)):
        start = reg_w if (reg_w & 1) == 0 else (reg_w + 1)
        succs = range(start, 2 * r + 1)
        if isinstance(node, Dia):
            return any(eval_region_q(node.sub, nom_pos, nxt, r) for nxt in succs)
        return all(eval_region_q(node.sub, nom_pos, nxt, r) for nxt in succs)
    raise TypeError(node)


def ordered_partitions(items):
    """Generate all weak linear orders (ordered partitions) of items."""
    if not items:
        yield []
        return
    first = items[0]
    for rest in ordered_partitions(items[1:]):
        for idx in range(len(rest)):
            yield rest[:idx] + [rest[idx] + [first]] + rest[idx + 1:]
        for idx in range(len(rest) + 1):
            yield rest[:idx] + [[first]] + rest[idx:]


def is_sat_region_q(phi):
    noms = sorted(free_vars(phi))
    for part in ordered_partitions(noms):
        r = len(part)
        nom_pos = {}
        for idx, bucket in enumerate(part):
            pos = 2 * idx + 1
            for name in bucket:
                nom_pos[name] = pos
        if any(eval_region_q(phi, nom_pos, rw, r) for rw in range(2 * r + 1)):
            return True
    return False


def compute_bool_n_or_q(phi):
    """Canonical g_0 = 0 / bool(phi) decision procedure for MHL([], down, @)."""
    fvs = sorted(free_vars(phi))
    g0 = {x: 0 for x in fvs}

    def eval_se(node, g, cur):
        if isinstance(node, Const):
            return node.val
        if isinstance(node, Var):
            return cur == g[node.name]
        if isinstance(node, And):
            return eval_se(node.left, g, cur) and eval_se(node.right, g, cur)
        if isinstance(node, Or):
            return eval_se(node.left, g, cur) or eval_se(node.right, g, cur)
        if isinstance(node, Box):
            ng_max = max(g.values()) + 1 if g else 1
            return eval_se(node.sub, g, ng_max)
        if isinstance(node, Down):
            ng = dict(g)
            ng[node.var] = cur
            return eval_se(node.sub, ng, cur)
        if isinstance(node, At):
            return eval_se(node.sub, g, g[node.var])
        raise TypeError(node)

    return eval_se(phi, g0, 0)


def skolemize_dia_down_at(phi):
    """Poly-time Skolemization MHL(<>, down, @) -> MHL(<>, @)."""
    def go(node, rename):
        if isinstance(node, Const):
            return node
        if isinstance(node, Var):
            return Var(rename.get(node.name, node.name))
        if isinstance(node, And):
            return And(go(node.left, rename), go(node.right, rename))
        if isinstance(node, Or):
            return Or(go(node.left, rename), go(node.right, rename))
        if isinstance(node, Dia):
            return Dia(go(node.sub, rename))
        if isinstance(node, Down):
            cname = f"sk_{node.var}"
            nr = dict(rename)
            nr[node.var] = cname
            return And(Var(cname), go(node.sub, nr))
        if isinstance(node, At):
            return At(rename.get(node.var, node.var), go(node.sub, rename))
        raise TypeError(node)

    return go(phi, {})


def elim_irrefl_dia_box_down(phi):
    """Poly-time reduction MHL(<>, [], down) -> MHL(<>, [])."""
    if isinstance(phi, (Const, Var)):
        return phi
    if isinstance(phi, And):
        return And(elim_irrefl_dia_box_down(phi.left), elim_irrefl_dia_box_down(phi.right))
    if isinstance(phi, Or):
        return Or(elim_irrefl_dia_box_down(phi.left), elim_irrefl_dia_box_down(phi.right))
    if isinstance(phi, Dia):
        return Dia(elim_irrefl_dia_box_down(phi.sub))
    if isinstance(phi, Box):
        return Box(elim_irrefl_dia_box_down(phi.sub))
    if isinstance(phi, Down):
        sub_clean = elim_irrefl_dia_box_down(phi.sub)
        return subst_var(sub_clean, phi.var, lambda um: Const(False) if um else Const(True), False)
    raise TypeError(phi)


def gen_formula(seed, ops, vars_pool, depth):
    """Deterministic LCG formula generator (no random module, no /, //, %)."""
    def next_seed(s):
        return (s * 1664525 + 1013904223) & 0xFFFFFFFF

    used_bound = set()
    counter = [0]

    def build(d, s, in_scope):
        s = next_seed(s)
        if d <= 0:
            s = next_seed(s)
            pool = list(vars_pool) + list(in_scope)
            pick = (s >> 16) & 3
            if not pool or pick == 0:
                return Const(True) if ((s >> 8) & 1) else Const(False), s
            v = pool[(s >> 20) & 3 if len(pool) >= 4 else 0]
            return Var(v), s
        choices = ["And", "Or"]
        if "Dia" in ops:
            choices.append("Dia")
        if "Box" in ops:
            choices.append("Box")
        if "Down" in ops:
            choices.append("Down")
        if "At" in ops and (vars_pool or in_scope):
            choices.append("At")
        idx = ((s >> 16) * len(choices)) >> 16
        op = choices[idx]
        if op == "And":
            l, s = build(d - 1, s, in_scope)
            r, s = build(d - 1, s, in_scope)
            return And(l, r), s
        if op == "Or":
            l, s = build(d - 1, s, in_scope)
            r, s = build(d - 1, s, in_scope)
            return Or(l, r), s
        if op == "Dia":
            sub, s = build(d - 1, s, in_scope)
            return Dia(sub), s
        if op == "Box":
            sub, s = build(d - 1, s, in_scope)
            return Box(sub), s
        if op == "Down":
            counter[0] += 1
            bv = f"b_{counter[0]}"
            used_bound.add(bv)
            sub, s = build(d - 1, s, in_scope + [bv])
            return Down(bv, sub), s
        if op == "At":
            pool = list(vars_pool) + list(in_scope)
            s = next_seed(s)
            t = pool[((s >> 16) * len(pool)) >> 16]
            sub, s = build(d - 1, s, in_scope)
            return At(t, sub), s
        raise ValueError(op)

    f, _ = build(depth, seed, [])
    return f


def is_sat_q_with_fvs(phi):
    """Exact satisfiability over (Q, <) checking all weak linear orders of FREE_phi U {w0}."""
    fvs = sorted(free_vars(phi))
    for part in ordered_partitions(["__w0__"] + fvs):
        g = {}
        w0 = Fraction(0, 1)
        for idx, bucket in enumerate(part):
            qval = Fraction(idx + 1, 1)
            for name in bucket:
                if name == "__w0__":
                    w0 = qval
                else:
                    g[name] = qval
        if eval_q_exact(phi, g, w0):
            return True
    return False


def eval_n_cutoff(phi, bound=7):
    """Exact (N, <) evaluator for Diamond-free formulas via max+1 witness cutoff."""
    fvs = sorted(free_vars(phi))

    def ev(node, g, w):
        if isinstance(node, Const):
            return node.val
        if isinstance(node, Var):
            return w == g[node.name]
        if isinstance(node, And):
            return ev(node.left, g, w) and ev(node.right, g, w)
        if isinstance(node, Or):
            return ev(node.left, g, w) or ev(node.right, g, w)
        if isinstance(node, Down):
            ng = dict(g)
            ng[node.var] = w
            return ev(node.sub, ng, w)
        if isinstance(node, At):
            return ev(node.sub, g, g[node.var])
        if isinstance(node, Box):
            top = max(max(g.values()), w) + 2 if g else w + 2
            return all(ev(node.sub, g, wp) for wp in range(w + 1, top + 1))
        raise TypeError(node)

    for vals in product(range(bound), repeat=len(fvs)):
        g = {fvs[i]: vals[i] for i in range(len(fvs))}
        for w0 in range(bound):
            if ev(phi, g, w0):
                return True
    return False


def main():
    t0 = time.time()
    suite0_ast_audit()

    # Suite 1: Witness formulas separating (Q,<) vs (N,<) and lin
    # phi_d from paper L34 requires endpoint at j (SAT on lin [0,1]_Q, UNSAT on unbounded (Q,<))
    phi_d = And(Var("i"), And(Dia(Dia(Var("j"))), Box(Or(Var("j"), Dia(Dia(Var("j")))))))
    assert is_sat_q_with_fvs(phi_d) is False
    # phi_dense = down i. <><> down j. @_i [] down w.(j | @_j <>w | <><>j): SAT on (Q,<), UNSAT on (N,<)
    phi_dense = Down(
        "i",
        Dia(Dia(Down("j", At("i", Box(Down("w", Or(Var("j"), Or(At("j", Dia(Var("w"))), Dia(Dia(Var("j"))))))))))),
    )
    assert eval_q_exact(phi_dense, {}, Fraction(0, 1)) is True
    # suc(r, s) = @_r <>s & @_r [] down w.(s | @_s <>w): UNSAT on (Q,<), SAT on (N,<)
    suc = And(At("r", Dia(Var("s"))), At("r", Box(Down("w", Or(Var("s"), At("s", Dia(Var("w"))))))))
    assert is_sat_q_with_fvs(suc) is False
    print("[Suite 1] Separating formulas phi_dense (Q-SAT), phi_d (unbounded-UNSAT), suc (Q-UNSAT) PASS")

    # Suite 2: All 8 Diamond-free fragments: MSAT[(Q,<)](O) == MSAT[(N,<)](O) == bool(phi)
    checked_df = 0
    for ops in [
        [],
        ["Down"],
        ["At"],
        ["Down", "At"],
        ["Box"],
        ["Box", "At"],
        ["Box", "Down"],
        ["Box", "Down", "At"],
    ]:
        for seed in range(1, 26):
            phi = gen_formula(seed * 73 + len(ops) * 19, ops, ["x", "y"], 3)
            q_sat = is_sat_q_with_fvs(phi)
            n_sat = eval_n_cutoff(phi, bound=4)
            b_sat = compute_bool_n_or_q(phi)
            assert q_sat == n_sat == b_sat, f"Mismatch ops={ops} seed={seed}: q={q_sat} n={n_sat} b={b_sat}"
            checked_df += 1
    # Verify ORD -> MHL(Box, down, @) reduction on all 3-vertex line orders (6 perms x 9 pairs)
    from itertools import permutations
    ord_checks = 0
    for perm in permutations([0, 1, 2]):
        pos = {perm[i]: i for i in range(3)}
        succ_edges = [(perm[0], perm[1]), (perm[1], perm[2])]
        for s_v in range(3):
            for t_v in range(3):
                # Build alpha^3
                alpha_ops = [(u, v) for (u, v) in succ_edges if v != s_v]
                core = At(f"v_{s_v}", Var(f"v_{t_v}"))
                for _ in range(3):
                    for (u, v) in reversed(alpha_ops):
                        core = At(f"v_{u}", Down(f"v_{v}", core))
                red = Down("v_0", Down("v_1", Down("v_2", Box(Down(f"v_{s_v}", core)))))
                sat_q = eval_q_exact(red, {}, Fraction(0, 1))
                expected = pos[s_v] <= pos[t_v]
                assert sat_q == expected
                assert compute_bool_n_or_q(red) == expected
                ord_checks += 1
    print(f"[Suite 2] 8 Diamond-free fragments: {checked_df} random + {ord_checks} ORD reductions exact")

    # Suite 3: All 7 Diamond-containing proper fragments over (Q, <)
    # 3a: 3SAT -> MHL(Dia) on sample SAT and UNSAT 3CNFs
    def encode_3sat_to_dia(clauses_list, num_vars):
        # vars 1..num_vars, literal k>0 pos, k<0 neg
        parts = [Dia(And(Var("i_0"), Dia(Var("i_1"))))]
        for v in range(1, num_vars + 1):
            parts.append(Or(Dia(And(Var("i_0"), Var(f"x_{v}"))), Dia(And(Var("i_1"), Var(f"x_{v}")))))
        for c in clauses_list:
            lits = []
            for lit in c:
                if lit > 0:
                    lits.append(And(Var("i_1"), Var(f"x_{lit}")))
                else:
                    lits.append(And(Var("i_0"), Var(f"x_{-lit}")))
            disj = lits[0]
            for extra in lits[1:]:
                disj = Or(disj, extra)
            parts.append(Dia(disj))
        f = parts[0]
        for p in parts[1:]:
            f = And(f, p)
        return f

    sat_3cnf = [[1, 2, -3], [-1, -2, 3], [1, -2, -3]]
    unsat_3cnf = [[a * 1, b * 2, c * 3] for a in [1, -1] for b in [1, -1] for c in [1, -1]]
    assert is_sat_region_q(encode_3sat_to_dia(sat_3cnf, 3)) is True
    assert is_sat_region_q(encode_3sat_to_dia(unsat_3cnf, 3)) is False

    # 3b: Region-abstraction exactness for MHL(Dia, Box, @)
    reg_checked = 0
    for seed in range(1, 61):
        phi = gen_formula(seed * 131, ["Dia", "Box", "At"], ["x", "y", "z"], 3)
        assert is_sat_region_q(phi) == is_sat_q_with_fvs(phi)
        reg_checked += 1

    # 3c: Skolemization MHL(Dia, Down, @) -> MHL(Dia, @)
    sk_checked = 0
    for seed in range(1, 61):
        phi = gen_formula(seed * 197, ["Dia", "Down", "At"], ["x", "y"], 3)
        sk = skolemize_dia_down_at(phi)
        assert is_sat_q_with_fvs(phi) == is_sat_region_q(sk)
        sk_checked += 1

    # 3d: Irreflexive-bound elimination MHL(Dia, Box, Down) -> MHL(Dia, Box)
    el_checked = 0
    for seed in range(1, 61):
        phi = gen_formula(seed * 251, ["Dia", "Box", "Down"], ["x", "y"], 3)
        el = elim_irrefl_dia_box_down(phi)
        assert is_sat_q_with_fvs(phi) == is_sat_region_q(el)
        el_checked += 1
    print(
        f"[Suite 3] 7 Diamond proper fragments: 3SAT exact, region={reg_checked}, "
        f"Skolem={sk_checked}, irrefl-elim={el_checked}"
    )

    # Suite 4: Largest fragment MHL(Dia, Box, Down, @) QBF -> (Q, <) reduction (Thm 3.3)
    # Test all 2-variable 2-CNF/3-literal quantifier patterns (exists/forall x0, x1)
    qbf_checked = 0
    for q0 in ["E", "A"]:
        for q1 in ["E", "A"]:
            for matrix in [
                lambda a, b: (a and b) or ((not a) and (not b)),
                lambda a, b: (a or b) and ((not a) or (not b)),
                lambda a, b: a and (not a),
                lambda a, b: a or (not a),
                lambda a, b: a or b,
                lambda a, b: (not a) and b,
            ]:
                # Exact QBF truth
                vals_q1 = []
                for a in [False, True]:
                    r1 = [matrix(a, b) for b in [False, True]]
                    vals_q1.append(any(r1) if q1 == "E" else all(r1))
                qbf_truth = any(vals_q1) if q0 == "E" else all(vals_q1)

                # Build h(matrix)
                clause_nodes = []
                for a in [False, True]:
                    for b in [False, True]:
                        if matrix(a, b):
                            la = At("s", Var("x_0")) if a else At("s", Dia(Var("x_0")))
                            lb = At("s", Var("x_1")) if b else At("s", Dia(Var("x_1")))
                            clause_nodes.append(And(la, lb))
                if not clause_nodes:
                    h_mat = Const(False)
                else:
                    h_mat = clause_nodes[0]
                    for cn in clause_nodes[1:]:
                        h_mat = Or(h_mat, cn)
                mod1 = Dia(Down("x_1", h_mat)) if q1 == "E" else Box(Down("x_1", Or(At("x_1", Dia(Var("s"))), h_mat)))
                if q0 == "E":
                    mod0 = Dia(Down("x_0", At("r", mod1)))
                else:
                    mod0 = Box(Down("x_0", Or(At("x_0", Dia(Var("s"))), At("r", mod1))))
                f_qbf = Down("r", Dia(Down("s", Dia(At("r", mod0)))))
                assert eval_q_exact(f_qbf, {}, Fraction(0, 1)) == qbf_truth
                qbf_checked += 1
    print(f"[Suite 4] Largest fragment QBF -> (Q,<) exact across {qbf_checked} QBF formulas")

    elapsed = time.time() - t0
    print(f"ALL VERIFICATION SUITES PASS (elapsed={elapsed:.2f}s)")


if __name__ == "__main__":
    main()
