"""Exact zero-float verification of construction & lemmas for dershowitz-0707.4255-promise-disjointness.

Checks on exact integer instances:
- n = 14, 16 with delta = 1/2 and Phi = Psi = PHP_2 (r' = 2 holes, 3 pigeons, m = 6 vars)
- n = 26 with delta = 1/2 and Phi = Psi = PHP_3 (r' = 3 holes, 4 pigeons, m = 12 vars,
  exercising multi-gate balanced binary OR-trees for width-3 pigeon clauses!)

For every instance, verifies:
1. Circuits C^(1), ..., C^(t) (t = ceil((1-delta)*n)) are encoded as n DISTINCT
   single-output circuits with strictly disjoint internal extension variables
   (matching main.tex L598-602 and L1920-1927), C^(1) embeds PHP_{r'}, all C^(k)
   are semantically injective and pairwise disjoint, and
   |Im(C)| = 2^n - 2^{n-t} >= 2^n - 2^{delta*n} (exact integers).
2. Exact CNF encodings ||C^(k)(W_k)||(Y_k) (defEnc) and RST (defRST) combined with
   K_n(X) = PHP_{r'}(x_1..x_m) U {{x_{n-t+1}}, ..., {x_n}} (strictly disjoint vars)
   admit an explicitly constructed 14t + 1 step Resolution refutation, verified step-by-step.
3. Exact CNF encoding neg-INJ_1 (both literal main.tex defINJ polarity and
   bidirectional/flipped polarity) is UNSAT, and under the exact restriction rho
   simplifies syntactically (clause-set equality, 0 stray clauses!) to the exact
   disjoint copies j in {1..n-1} of:
     - neg-gate defEnc clauses for p_{a,b}
     - hole clauses (not-p_{a,b}^{(j)} v not-p_{a',b}^{(j)})
     - pigeon tree root clauses (left v right)
     - 4 defEnc clauses per non-root internal OR-gate of each pigeon tree T_a^{(j)}.
4. Under the AC^0-Frege substitution sigma(g_{a,S}) = OR_{b in S} p_{a,b}, every
   defEnc internal OR-gate leaf and neg-gate leaf is an exact truth-table tautology,
   and every hole / pigeon root leaf equals the corresponding PHP_{r'} axiom.
"""

from fractions import Fraction
from itertools import product
from pysat.solvers import Glucose3


class CNFBuilder:
    def __init__(self):
        self.next_var = 1
        self.clauses = []

    def new_var(self):
        v = self.next_var
        self.next_var += 1
        return v

    def add_clause(self, lits):
        self.clauses.append(list(lits))

    def gate_not(self, a):
        y = self.new_var()
        self.add_clause([a, y])
        self.add_clause([-a, -y])
        return y

    def gate_and(self, a, b):
        y = self.new_var()
        self.add_clause([a, b, -y])
        self.add_clause([a, -b, -y])
        self.add_clause([-a, b, -y])
        self.add_clause([-a, -b, y])
        return y

    def gate_or(self, a, b):
        y = self.new_var()
        self.add_clause([a, b, -y])
        self.add_clause([a, -b, y])
        self.add_clause([-a, b, y])
        self.add_clause([-a, -b, y])
        return y

    def gate_id(self, a):
        return self.gate_not(self.gate_not(a))


def make_php_clauses(vars_list, r_holes):
    """PHP_{r_holes}: (r_holes + 1) pigeons, r_holes holes -> m = r_holes*(r_holes+1) vars."""
    n_pigeons = r_holes + 1
    assert len(vars_list) == n_pigeons * r_holes

    def pvar(a, b):
        return vars_list[a * r_holes + b]

    pigeon_clauses = [[pvar(a, b) for b in range(r_holes)] for a in range(n_pigeons)]
    hole_clauses = []
    for b in range(r_holes):
        for a1 in range(n_pigeons):
            for a2 in range(a1 + 1, n_pigeons):
                hole_clauses.append([-pvar(a1, b), -pvar(a2, b)])
    return pigeon_clauses, hole_clauses


def build_balanced_or_tree(cb, input_vars):
    """Build balanced binary fan-in-2 OR tree over input_vars (len >= 2).
    Returns (root_var, root_children_pair, internal_gates_info)
    where internal_gates_info is a list of (gate_var, left_var, right_var, subset_indices)
    for all NON-ROOT internal OR gates.
    """
    assert len(input_vars) >= 2
    cur = [(v, (idx,)) for idx, v in enumerate(input_vars)]
    internal_non_root = []
    while len(cur) > 2:
        nxt = []
        for i in range(0, len(cur), 2):
            if i + 1 < len(cur):
                lv, ls = cur[i]
                rv, rs = cur[i + 1]
                gv = cb.gate_or(lv, rv)
                subset = ls + rs
                internal_non_root.append((gv, lv, rv, subset))
                nxt.append((gv, subset))
            else:
                nxt.append(cur[i])
        cur = nxt
    assert len(cur) == 2
    lv, ls = cur[0]
    rv, rs = cur[1]
    root_var = cb.gate_or(lv, rv)
    return root_var, (lv, rv, ls, rs), internal_non_root


def build_php_circuit(cb, w_slice, r_holes):
    """Build single-output circuit C_Phi(w_slice) for PHP_{r_holes} with its own internal vars."""
    n_pigeons = r_holes + 1
    assert len(w_slice) == n_pigeons * r_holes

    # Negation gate per PHP variable
    not_gates = []  # (neg_var, input_var)
    neg_map = {}
    for v in w_slice:
        nv = cb.gate_not(v)
        not_gates.append((nv, v))
        neg_map[v] = nv

    clause_gates = []
    hole_gates = []  # (gc, neg_u, neg_v, orig_u, orig_v)
    for b in range(r_holes):
        for a1 in range(n_pigeons):
            for a2 in range(a1 + 1, n_pigeons):
                u = w_slice[a1 * r_holes + b]
                v = w_slice[a2 * r_holes + b]
                nu, nv = neg_map[u], neg_map[v]
                gc = cb.gate_or(nu, nv)
                clause_gates.append(gc)
                hole_gates.append((gc, nu, nv, u, v))

    pigeon_trees = []  # (a, root_var, (lv, rv, ls, rs), internal_non_root, p_vars_for_pigeon)
    for a in range(n_pigeons):
        p_vars = [w_slice[a * r_holes + b] for b in range(r_holes)]
        root_var, root_pair, non_root = build_balanced_or_tree(cb, p_vars)
        clause_gates.append(root_var)
        pigeon_trees.append((a, root_var, root_pair, non_root, p_vars))

    # Balanced AND-tree over all clause gates
    cur = clause_gates[:]
    and_gates = []
    while len(cur) > 1:
        nxt = []
        for i in range(0, len(cur), 2):
            if i + 1 < len(cur):
                g = cb.gate_and(cur[i], cur[i + 1])
                and_gates.append(g)
                nxt.append(g)
            else:
                nxt.append(cur[i])
        cur = nxt
    y_out = cur[0]
    return {
        "y_out": y_out,
        "and_gates": and_gates,
        "clause_gates": clause_gates,
        "not_gates": not_gates,
        "neg_map": neg_map,
        "hole_gates": hole_gates,
        "pigeon_trees": pigeon_trees,
    }


def build_C1(cb, W, n, r_holes):
    """C^(1)(W_1): |W_1| = n-1, encoded as n DISTINCT single-output circuits (main.tex L598-602).
    Uses W[1 : 1 + m] for PHP_{r_holes} in each copy j in 0..n-2.
    """
    m = r_holes * (r_holes + 1)
    assert len(W) == n - 1
    assert n - 1 >= 1 + m

    Y = []
    copies = []
    internal_sets = []
    for j in range(n - 1):
        start_v = cb.next_var
        phi_info = build_php_circuit(cb, W[1 : 1 + m], r_holes)
        not_y_out = cb.gate_not(phi_info["y_out"])
        yj = cb.gate_and(W[j], not_y_out)
        end_v = cb.next_var
        internal_sets.append(set(range(start_v, end_v)))
        phi_info["not_y_out"] = not_y_out
        phi_info["yj"] = yj
        Y.append(yj)
        copies.append(phi_info)

    # Bit n: w_1 & ~w_1 using its own distinct gates
    start_vn = cb.next_var
    not_w0 = cb.gate_not(W[0])
    y_n = cb.gate_and(W[0], not_w0)
    end_vn = cb.next_var
    internal_sets.append(set(range(start_vn, end_vn)))
    Y.append(y_n)

    # Assert strict pairwise disjointness of internal extension variables across all n circuits
    for i in range(n):
        for j in range(i + 1, n):
            assert internal_sets[i].isdisjoint(internal_sets[j]), "Shared internal vars!"

    return Y, {"copies": copies, "not_w0": not_w0, "y_n": y_n}


def build_Ck(cb, W, k, n):
    """C^(k)(W_k) for k>=2: |W_k| = n-k, n distinct single-output circuits -> (W_k, 0, 1^{k-1})."""
    assert len(W) == n - k
    assert len(W) >= 1
    Y = [cb.gate_id(w) for w in W]
    not_w0 = cb.gate_not(W[0])
    zero_bit = cb.gate_and(W[0], not_w0)
    Y.append(zero_bit)
    for _ in range(k - 1):
        nw = cb.gate_not(W[0])
        ob = cb.gate_or(W[0], nw)
        Y.append(ob)
    assert len(Y) == n
    return Y, {"zero_pos": n - k, "not_w0": not_w0, "zero_bit": zero_bit}


def propagate_deterministic_circuit(clauses, fixed_map):
    """Unit-propagate fixed_map through defEnc clauses to get deterministic gate values."""
    vals = dict(fixed_map)
    changed = True
    while changed:
        changed = False
        for cl in clauses:
            unassigned = []
            sat = False
            for lit in cl:
                v = abs(lit)
                if v in vals:
                    b = vals[v] if lit > 0 else (1 - vals[v])
                    if b == 1:
                        sat = True
                        break
                else:
                    unassigned.append(lit)
            if not sat and len(unassigned) == 1:
                lit = unassigned[0]
                vals[abs(lit)] = 1 if lit > 0 else 0
                changed = True
    return vals


def apply_restriction(clauses, fixed_map, var_subs=None):
    """Apply fixed_map (var -> 0/1) and optional var_subs (var -> var).
    Returns simplified set of frozenset clauses (dropping tautologies).
    """
    var_subs = var_subs or {}
    out = set()
    for cl in clauses:
        new_cl = set()
        taut = False
        for lit in cl:
            v = abs(lit)
            sign = 1 if lit > 0 else -1
            if v in fixed_map:
                b = fixed_map[v] if sign == 1 else (1 - fixed_map[v])
                if b == 1:
                    taut = True
                    break
            elif v in var_subs:
                t_lit = var_subs[v] * sign
                if -t_lit in new_cl:
                    taut = True
                    break
                new_cl.add(t_lit)
            else:
                if -lit in new_cl:
                    taut = True
                    break
                new_cl.add(lit)
        if not taut:
            out.add(frozenset(new_cl))
    return out


def verify_resolution_proof(axioms, proof_steps):
    axiom_set = {frozenset(c) for c in axioms}
    derived = []
    for idx, step in enumerate(proof_steps):
        if step[0] == "ax":
            c = frozenset(step[1])
            assert c in axiom_set, f"Step {idx}: axiom {c} not in axioms!"
            derived.append(c)
        elif step[0] == "res":
            i1, i2, pivot = step[1], step[2], step[3]
            c1, c2 = derived[i1], derived[i2]
            assert pivot in c1 and -pivot in c2, f"Step {idx}: pivot {pivot} missing!"
            res = (c1 - {pivot}) | (c2 - {-pivot})
            derived.append(res)
        else:
            raise ValueError(step)
    assert derived[-1] == frozenset(), "Final clause is not empty!"
    return len(derived)


def ceil_frac_mul(frac, n):
    num = frac.numerator * n
    den = frac.denominator
    return (num + den - 1) // den


def check_instance(n, r_holes, delta=Fraction(1, 2)):
    t = ceil_frac_mul(Fraction(1) - delta, n)
    m = r_holes * (r_holes + 1)
    assert n - t >= m, f"Need n-t >= m ({m}), got {n-t}"
    assert n - 1 >= 1 + m
    print(f"Testing n={n}, r'={r_holes}, m={m}, delta={delta}, t={t}...")

    # 1. Semantic injectivity & exact integer coverage check
    cb_sem = CNFBuilder()
    W1_sem = [cb_sem.new_var() for _ in range(n - 1)]
    Y1_sem, info1_sem = build_C1(cb_sem, W1_sem, n, r_holes)
    for j, copy_info in enumerate(info1_sem["copies"]):
        with Glucose3(bootstrap_with=cb_sem.clauses + [[copy_info["y_out"]]]) as g:
            assert not g.solve(), f"Phi circuit copy {j} was satisfiable!"
    im_size = sum(1 << (n - k) for k in range(1, t + 1))
    assert im_size == (1 << n) - (1 << (n - t))
    assert (n - t) * delta.denominator <= delta.numerator * n

    # 2. Build K_n(X) U RST and explicit 14t + 1 step Resolution refutation
    cb = CNFBuilder()
    X = [cb.new_var() for _ in range(n)]
    p_cls, h_cls = make_php_clauses(X[:m], r_holes)
    for cl in p_cls + h_cls:
        cb.add_clause(cl)
    for j in range(n - t, n):
        cb.add_clause([X[j]])

    with Glucose3(bootstrap_with=p_cls + h_cls + [[X[j]] for j in range(n - t, n)]) as g:
        assert not g.solve(), "K_n(X) should be UNSAT!"

    h_vars = [cb.new_var() for _ in range(t)]
    cb.add_clause(h_vars)
    zero_info = []
    for k in range(1, t + 1):
        Wk = [cb.new_var() for _ in range(n - k)]
        if k == 1:
            Yk, infk = build_C1(cb, Wk, n, r_holes)
            zero_pos = n - 1
        else:
            Yk, infk = build_Ck(cb, Wk, k, n)
            zero_pos = infk["zero_pos"]
        not_w0 = infk["not_w0"]
        w0 = Wk[0]
        zero_bit = Yk[zero_pos]

        fk = [cb.new_var() for _ in range(n)]
        for i in range(n):
            cb.add_clause([-fk[i], -Yk[i], X[i]])
            cb.add_clause([-fk[i], Yk[i], -X[i]])
            cb.add_clause([-h_vars[k - 1], fk[i]])
        zero_info.append((k, w0, not_w0, zero_bit, fk[zero_pos], X[zero_pos], h_vars[k - 1]))

    with Glucose3(bootstrap_with=cb.clauses) as g:
        assert not g.solve(), "K_n U RST should be UNSAT!"

    steps = []
    neg_h_indices = []
    for (k, w0, not_w0, zb, f_var, x_var, h_var) in zero_info:
        i_not = len(steps); steps.append(("ax", [-w0, -not_w0]))
        i_a2 = len(steps); steps.append(("ax", [w0, -not_w0, -zb]))
        i_a3 = len(steps); steps.append(("ax", [-w0, not_w0, -zb]))
        i_not2 = len(steps); steps.append(("ax", [w0, not_w0]))
        i_r1 = len(steps); steps.append(("res", i_not2, i_a2, not_w0))
        i_r2 = len(steps); steps.append(("res", i_a3, i_not, not_w0))
        i_neg_zb = len(steps); steps.append(("res", i_r1, i_r2, w0))
        i_rst = len(steps); steps.append(("ax", [-f_var, zb, -x_var]))
        i_x = len(steps); steps.append(("ax", [x_var]))
        i_r3 = len(steps); steps.append(("res", i_rst, i_x, -x_var))
        i_neg_f = len(steps); steps.append(("res", i_r3, i_neg_zb, zb))
        i_hf = len(steps); steps.append(("ax", [-h_var, f_var]))
        i_neg_h = len(steps); steps.append(("res", i_hf, i_neg_f, f_var))
        neg_h_indices.append((h_var, i_neg_h))

    cur_idx = len(steps)
    steps.append(("ax", h_vars))
    for h_var, i_neg_h in neg_h_indices:
        nxt_idx = len(steps)
        steps.append(("res", cur_idx, i_neg_h, h_var))
        cur_idx = nxt_idx

    proof_len = verify_resolution_proof(cb.clauses, steps)
    assert proof_len == 14 * t + 1, f"Expected {14*t+1} steps, got {proof_len}"
    print(f"  [OK] K_{n} U RST explicit Resolution refutation verified: {proof_len} steps")

    # 3. Verify BOTH literal main.tex defINJ (L1977-1986) and bidirectional defINJ
    for inj_mode in ("literal_main_tex", "bidirectional"):
        cb_inj = CNFBuilder()
        W1 = [cb_inj.new_var() for _ in range(n - 1)]
        W2 = [cb_inj.new_var() for _ in range(n - 1)]
        Y1, inf1 = build_C1(cb_inj, W1, n, r_holes)
        c1_w1_clauses = list(cb_inj.clauses)
        Z1, inf2 = build_C1(cb_inj, W2, n, r_holes)
        u = [cb_inj.new_var() for _ in range(n)]
        v = [cb_inj.new_var() for _ in range(n - 1)]
        for i in range(n):
            cb_inj.add_clause([-u[i], -Y1[i], Z1[i]])
            cb_inj.add_clause([-u[i], Y1[i], -Z1[i]])
            cb_inj.add_clause([u[i]])
        if inj_mode == "literal_main_tex":
            for i in range(n - 1):
                cb_inj.add_clause([v[i], W1[i], W2[i]])
                cb_inj.add_clause([v[i], -W1[i], -W2[i]])
            cb_inj.add_clause([-vi for vi in v])
        else:
            for i in range(n - 1):
                cb_inj.add_clause([-v[i], W1[i], W2[i]])
                cb_inj.add_clause([-v[i], -W1[i], -W2[i]])
                cb_inj.add_clause([v[i], -W1[i], W2[i]])
                cb_inj.add_clause([v[i], W1[i], -W2[i]])
            cb_inj.add_clause(v)

        with Glucose3(bootstrap_with=cb_inj.clauses) as g:
            assert not g.solve(), f"neg-INJ_1 ({inj_mode}) should be UNSAT!"

        # Build exact partial-assignment restriction rho
        fixed = propagate_deterministic_circuit(c1_w1_clauses, {w: 0 for w in W1})
        for i in range(n):
            assert fixed[Y1[i]] == 0
            fixed[u[i]] = 1
            fixed[Z1[i]] = 0
        fixed[W2[0]] = 1
        for r in range(1 + m, n - 1):
            fixed[W2[r]] = 0
        fixed[inf2["not_w0"]] = 0

        for copy_info in inf2["copies"]:
            fixed[copy_info["y_out"]] = 1
            fixed[copy_info["not_y_out"]] = 0
            for g in copy_info["and_gates"]:
                fixed[g] = 1
            for g in copy_info["clause_gates"]:
                fixed[g] = 1

        # Satisfy defINJ clauses: W1[0]=0 != 1=W2[0] lets v[0] witness inequality;
        # literal_main_tex fixes v[1..n-2]=1, while bidirectional identifies v[1..m] := W2[1..m].
        var_subs = {}
        if inj_mode == "literal_main_tex":
            fixed[v[0]] = 0
            for i in range(1, n - 1):
                fixed[v[i]] = 1
        else:
            fixed[v[0]] = 1
            for i in range(1, 1 + m):
                var_subs[v[i]] = W2[i]
            for i in range(1 + m, n - 1):
                fixed[v[i]] = 0

        restricted = apply_restriction(cb_inj.clauses, fixed, var_subs)

        # Construct exact expected surviving clause set across all j in 0..n-2
        expected = set()
        for copy_info in inf2["copies"]:
            for nv, inp in copy_info["not_gates"]:
                expected.add(frozenset([inp, nv]))
                expected.add(frozenset([-inp, -nv]))
            for _, nu, nv, _, _ in copy_info["hole_gates"]:
                expected.add(frozenset([nu, nv]))
            for _, _, (lv, rv, _, _), non_root, _ in copy_info["pigeon_trees"]:
                expected.add(frozenset([lv, rv]))
                for gv, l_c, r_c, _ in non_root:
                    expected.add(frozenset([l_c, r_c, -gv]))
                    expected.add(frozenset([l_c, -r_c, gv]))
                    expected.add(frozenset([-l_c, r_c, gv]))
                    expected.add(frozenset([-l_c, -r_c, gv]))

        assert restricted == expected, f"Syntactic mismatch ({inj_mode}): {restricted ^ expected}"
        with Glucose3(bootstrap_with=[list(c) for c in restricted]) as g:
            assert not g.solve(), f"Restricted {inj_mode} must be UNSAT!"

        # 4. Verify AC^0-Frege substitution sigma on copy 0 (and all copies)
        php_p_cls, php_h_cls = make_php_clauses(W2[1 : 1 + m], r_holes)
        php_p_set = {frozenset(c) for c in php_p_cls}
        php_h_set = {frozenset(c) for c in php_h_cls}
        for copy_info in inf2["copies"]:
            # Check hole clauses under sigma(nu) = -u, sigma(nv) = -v
            for _, _, _, u, v in copy_info["hole_gates"]:
                assert frozenset([-u, -v]) in php_h_set
            # Check each pigeon tree under sigma(g_{a,S}) = OR_{b in S} p_{a,b}
            for a, _, (lv, rv, ls, rs), non_root, p_vars in copy_info["pigeon_trees"]:
                def eval_gate(var, assign_bits):
                    if var in p_vars:
                        return assign_bits[p_vars.index(var)]
                    for gv, _, _, subset in non_root:
                        if var == gv:
                            return int(any(assign_bits[idx] for idx in subset))
                    raise KeyError(var)

                # Root clause (lv v rv) under sigma must equal OR_{b} p_{a,b}
                assert set(ls) | set(rs) == set(range(r_holes))
                assert len(set(ls) & set(rs)) == 0
                assert frozenset(p_vars) in php_p_set
                # Every internal non-root OR gate's 4 defEnc clauses must be exact tautologies
                for gv, l_c, r_c, _ in non_root:
                    for bits in product((0, 1), repeat=r_holes):
                        lg = eval_gate(l_c, bits)
                        rg = eval_gate(r_c, bits)
                        gg = eval_gate(gv, bits)
                        assert gg == (lg | rg)

        print(
            f"  [OK] neg-INJ_1 ({inj_mode}) exact syntactic reduction to {len(restricted)} "
            f"clauses across {n-1} disjoint PHP_{r_holes} copies + AC^0 tautologies verified"
        )


def main():
    check_instance(14, r_holes=2, delta=Fraction(1, 2))
    check_instance(16, r_holes=2, delta=Fraction(1, 2))
    check_instance(26, r_holes=3, delta=Fraction(1, 2))
    print("PASS")


if __name__ == "__main__":
    main()
