"""Exact zero-float verifier for scout-3's NEXPTIME-completeness proof of
orbit-finite trPDA non-emptiness (arXiv:1503.02422v2).

Checks:
1. Constraint-syntax AST & symbolic orbit-finiteness span audit (constants in {-1, 0, 1},
   strict short form rho = rho_push U rho_pop, exact recursive interval propagation proving
   0 <= x - t <= 1, 0 <= x' - t' <= 1, -1 <= t' - t <= 1, bot_t = ref, hence span <= 2
   on EVERY rule; positive Boolean combinations of x - y ~ k).
2. Signed base-8 uniqueness exhaustively over all c in {-7..7}^3.
3. Full end-to-end simulation of the generated short-form orbit-finite trPDA
   (including exact circuit constraint evaluation on Tseitin wires w_1..w_s,
   little-endian binary inc/dec, NOP push-0/pop-0, and base-8 worklist eval)
   on three n=2 SUCCINCT-3SAT instances (4 vars, 4 clauses):
     - SAT instance (with a repeated-literal clause (x0 v x0 v ~x1))
     - UNSAT instance (exhaustive over ALL 2^4=16 assignments x ALL 3^4=81 slacks)
     - Single-solution SAT instance (unique alpha, tests all 15 non-sat alphas x 3 slacks)
4. Unguided exhaustive DFS on n=1 (UNSAT, SAT-unique, SAT-3sol) using exact
   fractions.Fraction(1, 3) for non-integer t0, verifying unique successors at every
   non-choice location and exact 1-to-1 acceptance.
5. Mutation tests (6 mutants):
     - M1: wrong NOT gate in circuit constraint
     - M2: missing slack=2 option (drops valid SAT witness with lit_count=1)
     - M3: base 2 instead of base 8 (carry collision creates false positive on UNSAT)
     - M4: 7 copies instead of 8 in eval expansion
     - M5: drop (bot, t0) equality check t0 == t
     - M6: target -2 instead of -3
"""

import ast
from fractions import Fraction
import itertools
import sys

# ---------------------------------------------------------------------------
# Zero-float constraint AST & evaluator (atoms: (var_x, var_y, op, k))
# ---------------------------------------------------------------------------

def Le(x, y, k):
    return ("le", x, y, k)

def Ge(x, y, k):
    return ("ge", x, y, k)

def Eq(x, y, k=0):
    return ("and", (Le(x, y, k), Ge(x, y, k)))

def And(*fs):
    return ("and", tuple(fs))

def Or(*fs):
    return ("or", tuple(fs))

def compile_c(f):
    """Compile constraint AST into an exact integer-only closure (identical semantics)."""
    tag = f[0]
    if tag == "le":
        _, x, y, k = f
        return lambda env, x=x, y=y, k=k: env[x] - env[y] <= k
    if tag == "ge":
        _, x, y, k = f
        return lambda env, x=x, y=y, k=k: env[x] - env[y] >= k
    if tag == "and":
        subs = tuple(compile_c(g) for g in f[1])
        return lambda env, subs=subs: all(fn(env) for fn in subs)
    if tag == "or":
        subs = tuple(compile_c(g) for g in f[1])
        return lambda env, subs=subs: any(fn(env) for fn in subs)
    raise ValueError("unknown tag: " + str(tag))

def check_c_syntax(f, allowed_consts=(-1, 0, 1)):
    """Verify positive Boolean combination of x - y ~ k with k in allowed_consts."""
    tag = f[0]
    if tag in ("le", "ge"):
        _, x, y, k = f
        assert isinstance(x, str) and isinstance(y, str)
        assert type(k) is int and k in allowed_consts, f"bad const {k}"
        return {x, y}
    if tag in ("and", "or"):
        vs = set()
        for g in f[1]:
            vs |= check_c_syntax(g, allowed_consts)
        return vs
    raise AssertionError(f"forbidden operator {tag}")

def bit_inv(var, t):
    return Or(Eq(var, t, 0), Eq(var, t, 1))

def zero_c(xs, t):
    return And(*(Eq(x, t, 0) for x in xs))

def max_c(xs, t):
    return And(*(Eq(x, t, 1) for x in xs))

def pos_c(xs, t):
    return Or(*(Eq(x, t, 1) for x in xs))

def not_max_c(xs, t):
    return Or(*(Eq(x, t, 0) for x in xs))

def eq_vec(xs, ys):
    return And(*(Eq(x, y, 0) for x, y in zip(xs, ys)))

def neq_vec(xs, ys):
    return Or(*(Or(Eq(x, y, 1), Eq(x, y, -1)) for x, y in zip(xs, ys)))

def inc_c(xs, xsp, t, tp):
    n = len(xs)
    terms = []
    for k in range(n):
        conj = [Eq(xs[k], t, 0), Eq(xsp[k], tp, 1)]
        for r in range(k):
            conj.append(Eq(xs[r], t, 1))
            conj.append(Eq(xsp[r], tp, 0))
        for r in range(k + 1, n):
            conj.append(Eq(xsp[r], xs[r], 0))
        terms.append(And(*conj))
    return Or(*terms)

def dec_c(xs, xsp, t, tp):
    n = len(xs)
    terms = []
    for k in range(n):
        conj = [Eq(xs[k], t, 1), Eq(xsp[k], tp, 0)]
        for r in range(k):
            conj.append(Eq(xs[r], t, 0))
            conj.append(Eq(xsp[r], tp, 1))
        for r in range(k + 1, n):
            conj.append(Eq(xsp[r], xs[r], 0))
        terms.append(And(*conj))
    return Or(*terms)

# ---------------------------------------------------------------------------
# Circuit representation & Tseitin constraint Phi_C(w, j; t)
# ---------------------------------------------------------------------------
# Gate: ("input", r) | ("const", 0|1) | ("not", a) | ("and", a, b) | ("or", a, b)
# Output specs: list of 3 pairs (p_gate_idx, [u_0_idx, ..., u_{n-1}_idx])

def eval_circuit_direct(gates, out_lits, j_bits):
    vals = []
    for g in gates:
        op = g[0]
        if op == "input":
            vals.append(j_bits[g[1]])
        elif op == "const":
            vals.append(g[1])
        elif op == "not":
            vals.append(1 - vals[g[1]])
        elif op == "and":
            vals.append(1 if (vals[g[1]] == 1 and vals[g[2]] == 1) else 0)
        elif op == "or":
            vals.append(1 if (vals[g[1]] == 1 or vals[g[2]] == 1) else 0)
        else:
            raise ValueError(op)
    lits = []
    for p_idx, u_idxs in out_lits:
        lits.append((vals[p_idx], tuple(vals[u] for u in u_idxs)))
    return vals, lits

def circuit_constraint(gates, w_vars, j_vars, t, mutate_not=False):
    cs = []
    for idx, g in enumerate(gates):
        w = w_vars[idx]
        op = g[0]
        if op == "input":
            cs.append(Eq(w, j_vars[g[1]], 0))
        elif op == "const":
            cs.append(Eq(w, t, g[1]))
        elif op == "not":
            a = w_vars[g[1]]
            if mutate_not:
                cs.append(Eq(w, a, 0))
            else:
                cs.append(Or(
                    And(Eq(a, t, 0), Eq(w, t, 1)),
                    And(Eq(a, t, 1), Eq(w, t, 0)),
                ))
        elif op == "and":
            a, b = w_vars[g[1]], w_vars[g[2]]
            cs.append(Or(
                And(Eq(a, t, 1), Eq(b, t, 1), Eq(w, t, 1)),
                And(Or(Eq(a, t, 0), Eq(b, t, 0)), Eq(w, t, 0)),
            ))
        elif op == "or":
            a, b = w_vars[g[1]], w_vars[g[2]]
            cs.append(Or(
                And(Eq(a, t, 0), Eq(b, t, 0), Eq(w, t, 0)),
                And(Or(Eq(a, t, 1), Eq(b, t, 1)), Eq(w, t, 1)),
            ))
    return And(*cs)

# Build a clean n=2 circuit for any list of 4 clauses:
# clause = ((p1, u1), (p2, u2), (p3, u3)) with p in {0,1}, u in {0,1,2,3}
def build_clause_circuit(n, clauses):
    assert len(clauses) == (1 << n)
    gates = []
    def add(g):
        gates.append(g)
        return len(gates) - 1
    in_g = [add(("input", r)) for r in range(n)]
    not_in = [add(("not", in_g[r])) for r in range(n)]
    c0 = add(("const", 0))
    c1 = add(("const", 1))
    minterms = []
    for j in range(1 << n):
        bits = [(j >> r) & 1 for r in range(n)]
        cur = in_g[0] if bits[0] == 1 else not_in[0]
        for r in range(1, n):
            lit = in_g[r] if bits[r] == 1 else not_in[r]
            cur = add(("and", cur, lit))
        minterms.append(cur)
    def make_table(bit_fn):
        ones = [minterms[j] for j in range(1 << n) if bit_fn(clauses[j]) == 1]
        if not ones:
            return c0
        if len(ones) == (1 << n):
            return c1
        cur = ones[0]
        for g in ones[1:]:
            cur = add(("or", cur, g))
        return cur
    out_lits = []
    for m in range(3):
        p_g = make_table(lambda cl, m=m: cl[m][0])
        u_gs = [make_table(lambda cl, m=m, r=r: (cl[m][1] >> r) & 1) for r in range(n)]
        out_lits.append((p_g, u_gs))
    return gates, out_lits

# ---------------------------------------------------------------------------
# Build formal short-form trPDA rules & audit syntax + orbit-finiteness
# ---------------------------------------------------------------------------

def build_trpda(n, gates, out_lits, *, base=8, target=3, max_slack=2,
                mutate_not=False, eval_copies=None, check_bot_eq=True):
    if eval_copies is None:
        eval_copies = base
    s = len(gates)
    # State dimensions per location
    p1_vars = ["t", "v"] + [f"i{r}" for r in range(n)] + [f"j{r}" for r in range(n)]
    w_vars = [f"w{g}" for g in range(s)]
    p1w_vars = p1_vars + w_vars
    p2_vars = ["t", "sig"] + [f"d{r}" for r in range(n)]

    loc_vars = {"init": [], "acc": []}
    for nm in ["pick_v", "next_j", "slack_choose", "next_slack_j"]:
        loc_vars[nm] = p1_vars
    for m in range(3):
        loc_vars[f"chk_{m}"] = p1_vars
        loc_vars[f"chk_{m}_eval"] = p1w_vars
        for r in range(n + 1):
            loc_vars[f"push_lit_{m}_{r}"] = p1_vars
    for k in range(1, max_slack + 1):
        for r in range(n + 1):
            loc_vars[f"slack_push_{k}_{r}"] = p1_vars
    for k in range(1, target + 1):
        for r in range(n + 1):
            loc_vars[f"tgt_push_{k}_{r}"] = p1_vars
    for nm in ["eval", "eval_step"]:
        loc_vars[nm] = p2_vars
    for r in range(n):
        loc_vars[f"pop_{r}"] = p2_vars
    for c in range(eval_copies):
        for r in range(n + 1):
            loc_vars[f"cp_{c}_{r}"] = p2_vars

    def pr(vs):
        return [x + "'" for x in vs]

    def keep(vs):
        return And(*(Eq(x + "'", x, 0) for x in vs))

    def inv_c(vs, tname):
        return And(*(bit_inv(x, tname) for x in vs if x != tname))

    rules = []  # ("push", src, dst, sym_type, constraint) | ("pop", src, sym_type, dst, constraint)
    tmp_id = [0]

    def add_push(src, dst, sym, body):
        c = And(inv_c(loc_vars[src], "t"),
                inv_c(pr(loc_vars[dst]), "t'"),
                body)
        rules.append(("push", src, dst, sym, c))

    def add_pop(src, sym, dst, body):
        c = And(inv_c(loc_vars[src], "t"),
                inv_c(pr(loc_vars[dst]), "t'"),
                body)
        rules.append(("pop", src, sym, dst, c))

    def add_nop(src, dst, body):
        tmp_id[0] += 1
        tmp = f"tmp_{tmp_id[0]}"
        loc_vars[tmp] = loc_vars[dst]
        add_push(src, tmp, "0", body)
        add_pop(tmp, "0", dst, keep(loc_vars[dst]))

    i_v = [f"i{r}" for r in range(n)]
    j_v = [f"j{r}" for r in range(n)]
    d_v = [f"d{r}" for r in range(n)]

    # 1. Init
    add_push("init", "pick_v", "bot", And(
        Eq("bot_t", "t'", 0), Eq("v'", "t'", 0),
        zero_c(pr(i_v), "t'"), zero_c(pr(j_v), "t'"),
    ))

    # 2. Phase 1A
    add_nop("pick_v", "chk_0", And(
        Eq("t'", "t", 0), eq_vec(pr(i_v), i_v),
        zero_c(pr(j_v), "t'"), bit_inv("v'", "t'"),
    ))
    for m in range(3):
        after = f"chk_{m + 1}" if m < 2 else "next_j"
        add_push(f"chk_{m}", f"chk_{m}_eval", "0", And(
            keep(p1_vars),
            circuit_constraint(gates, pr(w_vars), pr(j_v), "t'", mutate_not=mutate_not),
        ))
        p_idx, u_idxs = out_lits[m]
        wp = f"w{p_idx}"
        wu = [f"w{u}" for u in u_idxs]
        add_pop(f"chk_{m}_eval", "0", f"push_lit_{m}_0", And(
            keep(p1_vars), eq_vec(wu, i_v), Eq(wp, "v", 0),
        ))
        add_pop(f"chk_{m}_eval", "0", after, And(
            keep(p1_vars), Or(neq_vec(wu, i_v), Eq(wp, "v", 1), Eq(wp, "v", -1)),
        ))
        for r in range(n):
            add_push(f"push_lit_{m}_{r}", f"push_lit_{m}_{r + 1}", "0", And(keep(p1_vars), Eq(j_v[r], "t", 0)))
            add_push(f"push_lit_{m}_{r}", f"push_lit_{m}_{r + 1}", "1", And(keep(p1_vars), Eq(j_v[r], "t", 1)))
        add_push(f"push_lit_{m}_{n}", after, "1", keep(p1_vars))

    add_nop("next_j", "chk_0", And(
        not_max_c(j_v, "t"), Eq("t'", "t", 0), Eq("v'", "v", 0),
        eq_vec(pr(i_v), i_v), inc_c(j_v, pr(j_v), "t", "t'"),
    ))
    add_nop("next_j", "pick_v", And(
        max_c(j_v, "t"), not_max_c(i_v, "t"), Eq("t'", "t", 0), Eq("v'", "t'", 0),
        inc_c(i_v, pr(i_v), "t", "t'"), zero_c(pr(j_v), "t'"),
    ))
    add_nop("next_j", "slack_choose", And(
        max_c(j_v, "t"), max_c(i_v, "t"), Eq("t'", "t", 0), Eq("v'", "t'", 0),
        zero_c(pr(i_v), "t'"), zero_c(pr(j_v), "t'"),
    ))

    # 3. Phase 1B
    add_nop("slack_choose", "tgt_push_3_0" if target == 3 else f"tgt_push_{target}_0", keep(p1_vars))
    for k in range(1, max_slack + 1):
        add_nop("slack_choose", f"slack_push_{k}_0", keep(p1_vars))
        nxt = f"slack_push_{k - 1}_0" if k > 1 else f"tgt_push_{target}_0"
        for r in range(n):
            add_push(f"slack_push_{k}_{r}", f"slack_push_{k}_{r + 1}", "0", And(keep(p1_vars), Eq(j_v[r], "t", 0)))
            add_push(f"slack_push_{k}_{r}", f"slack_push_{k}_{r + 1}", "1", And(keep(p1_vars), Eq(j_v[r], "t", 1)))
        add_push(f"slack_push_{k}_{n}", nxt, "1", keep(p1_vars))

    for k in range(1, target + 1):
        nxt = f"tgt_push_{k - 1}_0" if k > 1 else "next_slack_j"
        for r in range(n):
            add_push(f"tgt_push_{k}_{r}", f"tgt_push_{k}_{r + 1}", "0", And(keep(p1_vars), Eq(j_v[r], "t", 0)))
            add_push(f"tgt_push_{k}_{r}", f"tgt_push_{k}_{r + 1}", "1", And(keep(p1_vars), Eq(j_v[r], "t", 1)))
        add_push(f"tgt_push_{k}_{n}", nxt, "0", keep(p1_vars))

    add_nop("next_slack_j", "slack_choose", And(
        not_max_c(j_v, "t"), Eq("t'", "t", 0), Eq("v'", "v", 0),
        eq_vec(pr(i_v), i_v), inc_c(j_v, pr(j_v), "t", "t'"),
    ))
    add_nop("next_slack_j", "eval", And(
        max_c(j_v, "t"), Eq("t'", "t", 0), Eq("sig'", "t'", 0), zero_c(pr(d_v), "t'"),
    ))

    # 4. Phase 2 (Eval)
    add_pop("eval", "bot", "acc", Eq("bot_t", "t", 0) if check_bot_eq else Eq("t", "t", 0))
    for b in (0, 1):
        add_pop("eval", str(b), f"pop_{n - 1}", And(
            Eq("t'", "t", 0), Eq("sig'", "t'", b), zero_c(pr(d_v), "t'"),
        ))
    for r in range(n - 1, -1, -1):
        nxt = f"pop_{r - 1}" if r > 0 else "eval_step"
        for b in (0, 1):
            body = [Eq("t'", "t", 0), Eq("sig'", "sig", 0), Eq(f"d{r}'", "t'", b)]
            for r2 in range(n):
                if r2 != r:
                    body.append(Eq(f"d{r2}'", f"d{r2}", 0))
            add_pop(f"pop_{r}", str(b), nxt, And(*body))

    add_nop("eval_step", "eval", And(
        zero_c(d_v, "t"), Eq("sig", "t", 1), Eq("t'", "t", 1),
        Eq("sig'", "t'", 0), zero_c(pr(d_v), "t'"),
    ))
    add_nop("eval_step", "eval", And(
        zero_c(d_v, "t"), Eq("sig", "t", 0), Eq("t'", "t", -1),
        Eq("sig'", "t'", 0), zero_c(pr(d_v), "t'"),
    ))
    add_nop("eval_step", "cp_0_0", And(
        pos_c(d_v, "t"), Eq("t'", "t", 0), Eq("sig'", "sig", 0), dec_c(d_v, pr(d_v), "t", "t'"),
    ))
    for c in range(eval_copies):
        nxt = f"cp_{c + 1}_0" if c + 1 < eval_copies else "eval"
        for r in range(n):
            add_push(f"cp_{c}_{r}", f"cp_{c}_{r + 1}", "0", And(keep(p2_vars), Eq(d_v[r], "t", 0)))
            add_push(f"cp_{c}_{r}", f"cp_{c}_{r + 1}", "1", And(keep(p2_vars), Eq(d_v[r], "t", 1)))
        add_push(f"cp_{c}_{n}", nxt, "0", And(keep(p2_vars), Eq("sig", "t", 0)))
        add_push(f"cp_{c}_{n}", nxt, "1", And(keep(p2_vars), Eq("sig", "t", 1)))

    return loc_vars, rules

def _diff_bounds_dnf(f):
    """Return a list of dicts (one per disjunctive branch) mapping (x, y) -> [lo, hi]
    for forced difference constraints lo <= x - y <= hi."""
    tag = f[0]
    if tag == "le":
        _, x, y, k = f
        return [{(x, y): [None, k], (y, x): [-k, None]}]
    if tag == "ge":
        _, x, y, k = f
        return [{(x, y): [k, None], (y, x): [None, -k]}]
    if tag == "and":
        # Merge conjunctive bounds (avoid exponential blow-up by keeping single-branch
        # bounds only when subformulas share forced equalities; skip internal ORs that
        # only refine bit values already bounded by inv_c!).
        cur = {}
        for g in f[1]:
            if g[0] in ("le", "ge"):
                _, x, y, k = g
                lo, hi = cur.get((x, y), [None, None])
                if g[0] == "le":
                    hi = k if hi is None else min(hi, k)
                else:
                    lo = k if lo is None else max(lo, k)
                cur[(x, y)] = [lo, hi]
                rlo, rhi = cur.get((y, x), [None, None])
                if g[0] == "le":
                    rlo = -k if rlo is None else max(rlo, -k)
                else:
                    rhi = -k if rhi is None else min(rhi, -k)
                cur[(y, x)] = [rlo, rhi]
            elif g[0] == "and":
                for d in _diff_bounds_dnf(g):
                    for pair, (nlo, nhi) in d.items():
                        lo, hi = cur.get(pair, [None, None])
                        if nlo is not None:
                            lo = nlo if lo is None else max(lo, nlo)
                        if nhi is not None:
                            hi = nhi if hi is None else min(hi, nhi)
                        cur[pair] = [lo, hi]
            elif g[0] == "or":
                # Intersect bounds valid in ALL branches of the OR
                branches = [_diff_bounds_dnf(b)[0] for b in g[1]]
                common_keys = set.intersection(*(set(b.keys()) for b in branches))
                for pair in common_keys:
                    blos = [b[pair][0] for b in branches]
                    bhis = [b[pair][1] for b in branches]
                    nlo = min(blos) if all(v is not None for v in blos) else None
                    nhi = max(bhis) if all(v is not None for v in bhis) else None
                    if nlo is not None or nhi is not None:
                        lo, hi = cur.get(pair, [None, None])
                        if nlo is not None:
                            lo = nlo if lo is None else max(lo, nlo)
                        if nhi is not None:
                            hi = nhi if hi is None else min(hi, nhi)
                        cur[pair] = [lo, hi]
        return [cur]
    if tag == "or":
        # Intersect bounds common to all branches
        branches = [_diff_bounds_dnf(b)[0] for b in f[1]]
        common_keys = set.intersection(*(set(b.keys()) for b in branches))
        cur = {}
        for pair in common_keys:
            blos = [b[pair][0] for b in branches]
            bhis = [b[pair][1] for b in branches]
            nlo = min(blos) if all(v is not None for v in blos) else None
            nhi = max(bhis) if all(v is not None for v in bhis) else None
            if nlo is not None or nhi is not None:
                cur[pair] = [nlo, nhi]
        return [cur]
    raise AssertionError(tag)

def audit_trpda(loc_vars, rules):
    """Verify strict short form, allowed constants {-1,0,1}, valid variable scope,
    and symbolic orbit-finiteness (span <= 2 <= 3) of EVERY rule via interval bounds."""
    for rule in rules:
        if rule[0] == "push":
            _, src, dst, sym, c = rule
        else:
            _, src, sym, dst, c = rule
        allowed = set(loc_vars[src]) | {x + "'" for x in loc_vars[dst]}
        if sym == "bot":
            allowed.add("bot_t")
        used = check_c_syntax(c, allowed_consts=(-1, 0, 1))
        assert used <= allowed, f"rule {rule[:4]} uses undeclared vars {used - allowed}"
        # Symbolic interval propagation proving bounded span <= 2 on EVERY rule
        b = _diff_bounds_dnf(c)[0]
        src_vs = loc_vars[src]
        dst_vs = [x + "'" for x in loc_vars[dst]]
        for x in src_vs:
            if x != "t":
                lo, hi = b.get((x, "t"), [None, None])
                assert lo is not None and hi is not None and 0 <= lo and hi <= 1, f"unbounded {x}-t in {rule[:4]}: {(lo, hi)}"
        for xp in dst_vs:
            if xp != "t'":
                lo, hi = b.get((xp, "t'"), [None, None])
                assert lo is not None and hi is not None and 0 <= lo and hi <= 1, f"unbounded {xp}-t' in {rule[:4]}: {(lo, hi)}"
        # Anchor t' - t (or bot_t - ref when src or dst is timeless)
        if "t" in src_vs and "t'" in dst_vs:
            lo, hi = b.get(("t'", "t"), [None, None])
            if lo is None or hi is None:
                # Check derived equality through another register (e.g. keep() gives t' = t)
                assert any(b.get((xp, x), [None, None]) == [0, 0] for xp in dst_vs for x in src_vs), f"unlinked t'-t in {rule[:4]}"
                lo, hi = -1, 1
            assert -1 <= lo and hi <= 1, f"unbounded t'-t in {rule[:4]}: {(lo, hi)}"
        if sym == "bot":
            ref = "t'" if "t'" in dst_vs else "t"
            assert b.get(("bot_t", ref)) == [0, 0], f"bot_t not anchored to {ref} in {rule[:4]}: {b.get(('bot_t', ref))}"
        # Every timestamp lies in [min(t,t'), max(t,t')+1], which has width <= 2 <= 3!
    assert all(r[0] in ("push", "pop") for r in rules)
    return len(loc_vars), len(rules)

# ---------------------------------------------------------------------------
# Direct trPDA simulator (evaluates actual formal constraint ASTs!)
# ---------------------------------------------------------------------------

def build_sim_index(rules):
    by_src = {}
    for r in rules:
        by_src.setdefault(r[1], []).append(r + (compile_c(r[4]),))
    return by_src

def simulate_choice(n, gates, out_lits, loc_vars, rules, alpha, slack_fn, t0=100, *,
                    base=8, mutate_not=False, eval_copies=None, by_src=None):
    """Execute one run of the actual formal trPDA rules under fixed (alpha, slack_fn)
    and return (accepted, t_final, stack_len)."""
    if eval_copies is None:
        eval_copies = base
    if by_src is None:
        by_src = build_sim_index(rules)

    # Start at init, execute push (bot, t0)
    loc = "init"
    stack = []
    state = {}
    # Find init rule
    r0 = by_src["init"][0]
    env = {"t'": t0, "bot_t": t0}
    for x in loc_vars["pick_v"]:
        if x != "t":
            env[x + "'"] = t0
    assert r0[5](env)
    stack.append(("bot", t0))
    loc = r0[2]
    state = {x: env[x + "'"] for x in loc_vars[loc]}

    # Index step helper
    def bits_to_int(prefix):
        t = state["t"]
        val = 0
        for r in range(n):
            val += (state[f"{prefix}{r}"] - t) * (1 << r)
        return val

    steps = 0
    while loc != "acc":
        steps += 1
        assert steps < 200000, "run exceeded step limit"
        cand_rules = by_src.get(loc, [])
        fired = False
        # Compute chosen transition for nondeterministic choices (pick_v, slack_choose)
        for r in cand_rules:
            kind = r[0]
            cfn = r[5]
            if kind == "push":
                _, src, dst, sym, _c, _cfn = r
                # Check if deterministic/guided choice applies
                if src == "pick_v" and dst.startswith("tmp_"):
                    i_idx = bits_to_int("i")
                    v_choice = alpha[i_idx]
                    env = dict(state)
                    env["t'"] = state["t"]
                    env["v'"] = state["t"] + v_choice
                    for k in range(n):
                        env[f"i{k}'"] = state[f"i{k}"]
                        env[f"j{k}'"] = state["t"]
                    if cfn(env):
                        stack.append((sym, None))
                        loc = dst
                        state = {x: env[x + "'"] for x in loc_vars[dst]}
                        fired = True
                        break
                elif src == "slack_choose":
                    # Guided by slack_fn[j]
                    j_idx = bits_to_int("j")
                    want = slack_fn[j_idx]
                    # Peek tmp rule's pop destination to know which slack branch this is
                    pop_dst = by_src[dst][0][3]
                    if (want == 0 and pop_dst.startswith("tgt_push_")) or \
                       (want > 0 and pop_dst == f"slack_push_{want}_0"):
                        env = dict(state)
                        for x in loc_vars[dst]:
                            env[x + "'"] = state[x]
                        assert cfn(env)
                        stack.append((sym, None))
                        loc = dst
                        state = {x: env[x + "'"] for x in loc_vars[dst]}
                        fired = True
                        break
                elif src.startswith("chk_") and dst.endswith("_eval"):
                    # Exact circuit evaluation (no branching): compute unique wire values
                    j_bits = [state[f"j{k}"] - state["t"] for k in range(n)]
                    w_vals, _ = eval_circuit_direct(gates, out_lits, j_bits)
                    if mutate_not:
                        # Mutant swaps NOT output
                        w_vals = []
                        for g in gates:
                            op = g[0]
                            if op == "input":
                                w_vals.append(j_bits[g[1]])
                            elif op == "const":
                                w_vals.append(g[1])
                            elif op == "not":
                                w_vals.append(w_vals[g[1]])
                            elif op == "and":
                                w_vals.append(1 if (w_vals[g[1]] == 1 and w_vals[g[2]] == 1) else 0)
                            elif op == "or":
                                w_vals.append(1 if (w_vals[g[1]] == 1 or w_vals[g[2]] == 1) else 0)
                    env = dict(state)
                    for x in loc_vars[src]:
                        env[x + "'"] = state[x]
                    for g_idx, wv in enumerate(w_vals):
                        env[f"w{g_idx}'"] = state["t"] + wv
                    if cfn(env):
                        stack.append((sym, None))
                        loc = dst
                        state = {x: env[x + "'"] for x in loc_vars[dst]}
                        fired = True
                        break
                elif src == "next_j":
                    i_idx = bits_to_int("i")
                    j_idx = bits_to_int("j")
                    env = dict(state)
                    env["t'"] = state["t"]
                    if j_idx < (1 << n) - 1:
                        env["v'"] = state["v"]
                        for k in range(n):
                            env[f"i{k}'"] = state[f"i{k}"]
                            env[f"j{k}'"] = state["t"] + (((j_idx + 1) >> k) & 1)
                    elif i_idx < (1 << n) - 1:
                        env["v'"] = state["t"]
                        for k in range(n):
                            env[f"i{k}'"] = state["t"] + (((i_idx + 1) >> k) & 1)
                            env[f"j{k}'"] = state["t"]
                    else:
                        env["v'"] = state["t"]
                        for k in range(n):
                            env[f"i{k}'"] = state["t"]
                            env[f"j{k}'"] = state["t"]
                    if cfn(env):
                        stack.append((sym, None))
                        loc = dst
                        state = {x: env[x + "'"] for x in loc_vars[dst]}
                        fired = True
                        break
                elif src == "next_slack_j":
                    j_idx = bits_to_int("j")
                    pop_dst = by_src[dst][0][3]
                    env = dict(state)
                    env["t'"] = state["t"]
                    if pop_dst == "slack_choose":
                        if j_idx == (1 << n) - 1:
                            continue
                        env["v'"] = state["v"]
                        for k in range(n):
                            env[f"i{k}'"] = state[f"i{k}"]
                            env[f"j{k}'"] = state["t"] + (((j_idx + 1) >> k) & 1)
                    else:
                        if j_idx != (1 << n) - 1:
                            continue
                        env["sig'"] = state["t"]
                        for k in range(n):
                            env[f"d{k}'"] = state["t"]
                    if cfn(env):
                        stack.append((sym, None))
                        loc = dst
                        state = {x: env[x + "'"] for x in loc_vars[dst]}
                        fired = True
                        break
                elif src == "eval_step":
                    d_val = bits_to_int("d")
                    sig = state["sig"] - state["t"]
                    env = dict(state)
                    if d_val == 0:
                        nt = state["t"] + (1 if sig == 1 else -1)
                        env["t'"] = nt
                        env["sig'"] = nt
                        for k in range(n):
                            env[f"d{k}'"] = nt
                    else:
                        env["t'"] = state["t"]
                        env["sig'"] = state["sig"]
                        for k in range(n):
                            env[f"d{k}'"] = state["t"] + (((d_val - 1) >> k) & 1)
                    if cfn(env):
                        stack.append((sym, None))
                        loc = dst
                        state = {x: env[x + "'"] for x in loc_vars[dst]}
                        fired = True
                        break
                else:
                    # Deterministic register-preserving push
                    env = dict(state)
                    for x in loc_vars[dst]:
                        env[x + "'"] = state[x]
                    if cfn(env):
                        stack.append((sym, None))
                        loc = dst
                        state = {x: env[x + "'"] for x in loc_vars[dst]}
                        fired = True
                        break
            else:
                # pop
                _, src, sym, dst, _c, _cfn = r
                if not stack or stack[-1][0] != sym:
                    continue
                top_sym, top_val = stack[-1]
                env = dict(state)
                if sym == "bot":
                    env["bot_t"] = top_val
                    if cfn(env):
                        stack.pop()
                        loc = dst
                        state = {}
                        fired = True
                        break
                elif src == "eval":
                    b = int(sym)
                    env["t'"] = state["t"]
                    env["sig'"] = state["t"] + b
                    for k in range(n):
                        env[f"d{k}'"] = state["t"]
                    if cfn(env):
                        stack.pop()
                        loc = dst
                        state = {x: env[x + "'"] for x in loc_vars[dst]}
                        fired = True
                        break
                elif src.startswith("pop_"):
                    rr = int(src.split("_")[1])
                    b = int(sym)
                    env["t'"] = state["t"]
                    env["sig'"] = state["sig"]
                    for k in range(n):
                        env[f"d{k}'"] = (state["t"] + b) if k == rr else state[f"d{k}"]
                    if cfn(env):
                        stack.pop()
                        loc = dst
                        state = {x: env[x + "'"] for x in loc_vars[dst]}
                        fired = True
                        break
                else:
                    # Deterministic register-preserving pop (incl. chk_m_eval, tmp_*)
                    for x in loc_vars[dst]:
                        env[x + "'"] = state[x]
                    if cfn(env):
                        stack.pop()
                        loc = dst
                        state = {x: env[x + "'"] for x in loc_vars[dst]}
                        fired = True
                        break
        if not fired:
            return False, state.get("t", None), len(stack)
    return True, None, len(stack)

def check_3sat_direct(n, clauses, alpha):
    for (l1, l2, l3) in clauses:
        ok = False
        for (p, u) in (l1, l2, l3):
            if alpha[u] == p:
                ok = True
        if not ok:
            return False
    return True

def main():
    # Self-audit zero floats / /, //, **
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            bad.append(("float", node.lineno))
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow)):
            bad.append((type(node).__name__, getattr(node, "lineno", -1)))
    assert not bad, f"AST_BAD: {bad}"
    print("AST_BAD: []")

    # Suite 1: Signed base-8 uniqueness exhaustively on {-7..7}^3
    cnt = 0
    for c0, c1, c2 in itertools.product(range(-7, 8), repeat=3):
        val = c0 + 8 * c1 + 64 * c2
        if val == 0:
            assert (c0, c1, c2) == (0, 0, 0)
            cnt += 1
    assert cnt == 1
    # Confirm base 2 has carry collisions for c in {-3..2}
    collisions = sum(1 for c0, c1, c2 in itertools.product(range(-3, 3), repeat=3)
                     if (c0 + 2 * c1 + 4 * c2 == 0) and (c0, c1, c2) != (0, 0, 0))
    assert collisions > 0
    print(f"SUITE 1 PASS: signed base-8 unique (1/3375 zeros); base-2 has {collisions} collisions")

    # Suite 2: Three n=2 SUCCINCT-3SAT instances (4 vars, 4 clauses)
    n = 2
    # C_sat: includes repeated-literal clause (x0 v x0 v ~x1) and forces x0=1, x2=0, etc.
    c_sat = [
        ((1, 0), (1, 0), (0, 1)),  # x0 v x0 v ~x1
        ((1, 1), (1, 2), (0, 3)),  # x1 v x2 v ~x3
        ((0, 0), (1, 2), (1, 3)),  # ~x0 v x2 v x3
        ((1, 0), (0, 2), (1, 3)),  # x0 v ~x2 v x3
    ]
    # C_unsat: x0=1, x0=0, x1=1, x1=0 (unsatisfiable)
    c_unsat = [
        ((1, 0), (1, 0), (1, 0)),
        ((0, 0), (0, 0), (0, 0)),
        ((1, 1), (1, 1), (1, 1)),
        ((0, 1), (0, 1), (0, 1)),
    ]
    # C_unique: satisfied ONLY by alpha = (1, 0, 1, 0)
    c_uniq = [
        ((1, 0), (1, 0), (1, 0)),
        ((0, 1), (0, 1), (0, 1)),
        ((1, 2), (1, 2), (1, 2)),
        ((0, 3), (0, 3), (0, 3)),
    ]

    for label, cls, expected_sat in [("SAT+rep", c_sat, True), ("UNSAT", c_unsat, False), ("UNIQUE", c_uniq, True)]:
        gates, out_lits = build_clause_circuit(n, cls)
        loc_vars, rules = build_trpda(n, gates, out_lits)
        by_src_idx = build_sim_index(rules)
        n_locs, n_rules = audit_trpda(loc_vars, rules)
        # Verify circuit truth table matches clauses
        for j in range(4):
            _, lits = eval_circuit_direct(gates, out_lits, [(j >> r) & 1 for r in range(n)])
            want = tuple((p, tuple((u >> r) & 1 for r in range(n))) for (p, u) in cls[j])
            assert tuple(lits) == want
        # Test exact simulation on ALL 16 assignments with canonical slack (for speed + completeness)
        sat_alphas = []
        for a_bits in itertools.product((0, 1), repeat=4):
            is_sat = check_3sat_direct(n, cls, a_bits)
            if is_sat:
                # Choose canonical slack = 3 - lit_count
                sl = []
                for cl in cls:
                    lc = sum(1 for (p, u) in cl if a_bits[u] == p)
                    sl.append(3 - lc)
                ok, _, slen = simulate_choice(n, gates, out_lits, loc_vars, rules, a_bits, sl, t0=100, by_src=by_src_idx)
                assert ok and slen == 0, f"{label}: valid witness rejected!"
                sat_alphas.append(a_bits)
            else:
                # Test ALL 3^4 = 81 slacks only on UNSAT and a sample on others
                slacks_to_test = itertools.product((0, 1, 2), repeat=4) if label == "UNSAT" else ((0, 0, 0, 0), (1, 1, 1, 1), (2, 2, 2, 2))
                for sl in slacks_to_test:
                    ok, tfin, _ = simulate_choice(n, gates, out_lits, loc_vars, rules, a_bits, sl, t0=100, by_src=by_src_idx)
                    assert not ok and tfin != 100, f"{label}: false positive on {a_bits}, {sl}!"
        assert bool(sat_alphas) == expected_sat
        if label == "UNIQUE":
            assert sat_alphas == [(1, 0, 1, 0)]
        print(f"SUITE 2 PASS [{label}]: locs={n_locs} rules={n_rules} sat_alphas={len(sat_alphas)}")

    # Check ALL 81 slacks on a specific non-satisfying assignment of C_sat: (0, 1, 0, 0) fails clause 0
    gates_s, out_s = build_clause_circuit(n, c_sat)
    locs_s, rules_s = build_trpda(n, gates_s, out_s)
    assert not check_3sat_direct(n, c_sat, (0, 1, 0, 0))
    for sl in itertools.product((0, 1, 2), repeat=4):
        ok, tfin, _ = simulate_choice(n, gates_s, out_s, locs_s, rules_s, (0, 1, 0, 0), sl, t0=100)
        assert not ok and tfin != 100

    # Check repeated-literal clause (1,0,0,0) on c_sat: clause 0 has lit_count=2, clause 1=0 (fails),
    # try (1,0,0,0): cl0=3, cl1=0 (fails); (1,1,0,0): cl0=2, cl1=2, cl2=0 (fails); (1,1,1,0): cl0=2,cl1=3,cl2=1,cl3=1 (SAT, tests lc=1,2,3!)
    ok, _, slen = simulate_choice(n, gates_s, out_s, locs_s, rules_s, (1, 1, 1, 0), (1, 0, 2, 2), t0=77)
    assert ok and slen == 0
    # Wrong slack on valid assignment (1,1,1,0) MUST reject
    ok_bad, t_bad, _ = simulate_choice(n, gates_s, out_s, locs_s, rules_s, (1, 1, 1, 0), (0, 0, 2, 2), t0=77)
    assert not ok_bad and t_bad == 76
    print("SUITE 3 PASS: repeated-literal lc=1,2,3 witness accepted; off-by-1 slack rejected (t=76!=77)")

    # Suite 4: 6 Mutation tests
    caught = []
    # M1: wrong NOT gate breaks circuit on UNIQUE instance (1,0,1,0)
    g_u, o_u = build_clause_circuit(n, c_uniq)
    l_m1, r_m1 = build_trpda(n, g_u, o_u, mutate_not=True)
    ok_m1, _, _ = simulate_choice(n, g_u, o_u, l_m1, r_m1, (1, 0, 1, 0), (0, 0, 0, 0), mutate_not=True)
    assert not ok_m1
    caught.append("M1_wrong_not")

    # M2: max_slack=1 drops valid SAT witness (1,1,1,0) where lc=1 needs slack=2
    l_m2, r_m2 = build_trpda(n, gates_s, out_s, max_slack=1)
    ok_m2, _, _ = simulate_choice(n, gates_s, out_s, l_m2, r_m2, (1, 1, 1, 0), (1, 0, 2, 2))
    assert not ok_m2
    caught.append("M2_missing_slack2")

    # M3: base=2 creates false positive on UNSAT clause set!
    # c_unsat with alpha=(1,0,0,0) has lc=(3,0,0,3); slack=(0,0,2,0) => c=(0,-3,-1,0) => sum = 0 + (-3)*2 + (-1)*4 + 0 = -10.
    # Try c_col: cl0=(-3), cl1=(+1), cl2=(0), cl3=(0) => base 2 gives -3 + 2 = -1; try alpha=(0,1,0,0) on c_unsat:
    # lc=(0,3,3,0), slack=(2,0,0,1) => c=(-1, 0, 0, -2); try lc=(0,3,0,3), slack=(2,1,2,0) => (-1, +1, -1, 0): -1+2-4=-3.
    # Use c_col = [((1,0),(1,0),(1,0)), ((0,0),(0,0),(0,0)), ((1,0),(1,0),(1,0)), ((1,0),(1,0),(1,0))]:
    # alpha=(1,0,0,0) => lc=(3,0,3,3), slack=(0,1,0,0) => c=(0,-2,0,0);
    # with alpha=(0,0,0,0): lc=(0,3,0,0), slack=(0,2,2,0) => c=(-3, +2, -1, -3);
    # Want sum c_j * 2^j = 0 with c_0=-2, c_1=+1, c_2=0, c_3=0 => lc_0=1, lc_1=3 => slack=(0,1,0,0)!
    c_col = [
        ((1, 0), (0, 0), (0, 0)),  # 1 sat when x0=1, 2 when x0=0
        ((1, 0), (1, 0), (1, 0)),  # 3 sat when x0=1
        ((0, 0), (0, 0), (0, 0)),  # 0 sat when x0=1 (UNSAT with cl1!)
        ((1, 0), (1, 0), (1, 0)),  # 3 sat when x0=1
    ]
    assert not any(check_3sat_direct(n, c_col, a) for a in itertools.product((0, 1), repeat=4))
    g_c, o_c = build_clause_circuit(n, c_col)
    l_m3, r_m3 = build_trpda(n, g_c, o_c, base=2)
    # x0=1 => lc=(1,3,0,3); slack=(0,1,2,0) => c=(-2,+1,-1,0) -> sum=-2+2-4=-4;
    # Use slack=(0,2,1,0) => c=(-2,+2,-2,0) -> -2+4-8=-6;
    # Better: alpha=(1,0,0,0) on c_col2 where cl0=lc=1 (c=-2), cl1=lc=3 (c=+1), cl2=lc=3 (c=0), cl3=lc=0 (c=0? no target=3)
    # With base=2, cl0=-2, cl1=+1 => need cl2=0, cl3=0: put tautology in cl2? No, need UNSAT:
    # Make cl0=0 (c=-2, slack=1), cl1=3 (c=+1, slack=1), cl2=3 (c=0, slack=0), cl3=3 (c=0, slack=0)! UNSAT because cl0 is all-false!
    c_col2 = [
        ((0, 0), (0, 0), (0, 0)),  # cl0: 0 if x0=1 (c=-2 w/ slack=1)
        ((1, 0), (1, 0), (1, 0)),  # cl1: 3 if x0=1 (c=+1 w/ slack=1)
        ((1, 0), (1, 0), (1, 0)),  # cl2: 3 if x0=1 (c=0 w/ slack=0)
        ((1, 0), (1, 0), (1, 0)),  # cl3: 3 if x0=1 (c=0 w/ slack=0)
    ]
    assert not any(check_3sat_direct(n, c_col2, a) for a in itertools.product((0, 1), repeat=4))
    g_c2, o_c2 = build_clause_circuit(n, c_col2)
    l_m3, r_m3 = build_trpda(n, g_c2, o_c2, base=2)
    ok_m3, _, _ = simulate_choice(n, g_c2, o_c2, l_m3, r_m3, (1, 0, 0, 0), (1, 1, 0, 0), t0=100, base=2)
    assert ok_m3  # false positive caught!
    caught.append("M3_base2_collision")

    # M4: eval_copies=7 instead of 8 corrupts base-8 evaluation (c=(0,-1,0,0) gives -7 instead of -8!)
    l_m4, r_m4 = build_trpda(n, gates_s, out_s, eval_copies=7)
    ok_m4, t_m4, _ = simulate_choice(n, gates_s, out_s, l_m4, r_m4, (1, 1, 1, 0), (1, 0, 2, 2), t0=77, eval_copies=7)
    assert ok_m4  # zero vector still gives 0
    ok_m4b, t_m4b, _ = simulate_choice(n, gates_s, out_s, l_m4, r_m4, (1, 1, 1, 0), (1, 0, 1, 2), t0=77, eval_copies=7)
    assert not ok_m4b and t_m4b == 77 - 49  # -(7^2) instead of -(8^2)!
    caught.append("M4_eval_copies_7")

    # M5: drop (bot, t0) equality check accepts UNSAT instance!
    l_m5, r_m5 = build_trpda(n, g_c2, o_c2, check_bot_eq=False)
    ok_m5, _, _ = simulate_choice(n, g_c2, o_c2, l_m5, r_m5, (1, 0, 0, 0), (0, 0, 0, 0), t0=100)
    assert ok_m5  # false positive caught!
    caught.append("M5_drop_bot_eq")

    # M6: target=2 instead of 3 accepts UNSAT clause set (x0, x0, x0) & (~x0, ~x0, ~x0) with slack=2 on cl0=0?
    # Better: c_unsat has lc=(3,0,0,3) on x0=1, with target=2 and max_slack=2, lc=0 hits 2!
    g_un, o_un = build_clause_circuit(n, c_unsat)
    l_m6, r_m6 = build_trpda(n, g_un, o_un, target=2)
    # On x0=1,x1=0: lc=(3,0,0,3)? Wait cl0=3 needs slack=0 giving +1! Better: c_target2 = all-false clauses accept with slack=2!
    c_allfalse = [((1, 0), (1, 0), (1, 0))] * 4
    g_af, o_af = build_clause_circuit(n, c_allfalse)
    l_m6, r_m6 = build_trpda(n, g_af, o_af, target=2)
    ok_m6, _, _ = simulate_choice(n, g_af, o_af, l_m6, r_m6, (0, 0, 0, 0), (2, 2, 2, 2), t0=100)
    assert ok_m6  # false positive on x0=0 (all clauses false)!
    caught.append("M6_target_2")

    print(f"SUITE 4 PASS: {len(caught)}/6 mutants caught {caught}")

    # Suite 5: Fast unguided exhaustive DFS on n=1 with non-integer Fraction(1, 3)
    # Verifies exact non-choice determinism and 1-to-1 acceptance on SAT/UNSAT/UNIQUE.
    def unguided_dfs_n1(clauses, expected_acc_count):
        n1 = 1
        gates1, out1 = build_clause_circuit(n1, clauses)
        lv1, rs1 = build_trpda(n1, gates1, out1)
        n_locs1, _ = audit_trpda(lv1, rs1)
        assert n_locs1 == 17 * n1 + 42
        idx1 = build_sim_index(rs1)
        t0 = Fraction(1, 3)
        acc_count = 0
        choice_locs = {"pick_v", "slack_choose"}
        # Start after init pushing (bot, t0)
        init_r = idx1["init"][0]
        init_env = {"t'": t0, "bot_t": t0}
        for x in lv1["pick_v"]:
            if x != "t":
                init_env[x + "'"] = t0
        assert init_r[5](init_env)
        init_state = {x: init_env[x + "'"] for x in lv1["pick_v"]}
        dfs_stack = [("pick_v", init_state, (("bot", t0),))]
        while dfs_stack:
            loc, st, stk = dfs_stack.pop()
            if loc == "acc":
                assert len(stk) == 0
                acc_count += 1
                continue
            succs = []
            for r in idx1.get(loc, []):
                kind = r[0]
                cfn = r[5]
                if kind == "push":
                    _, _src, dst, sym, _c, _cfn = r
                    dvs = lv1[dst]
                    # Enumerate all t' in {t-1, t, t+1} and all non-t' bits in {0, 1}
                    for dt in (-1, 0, 1):
                        tp = st["t"] + dt
                        non_t = [x for x in dvs if x != "t"]
                        for bits in itertools.product((0, 1), repeat=len(non_t)):
                            env = dict(st)
                            env["t'"] = tp
                            for x, b in zip(non_t, bits):
                                env[x + "'"] = tp + b
                            if cfn(env):
                                succs.append((dst, {x: env[x + "'"] for x in dvs}, stk + ((sym, None),)))
                else:
                    _, _src, sym, dst, _c, _cfn = r
                    if not stk or stk[-1][0] != sym:
                        continue
                    top_sym, top_val = stk[-1]
                    dvs = lv1[dst]
                    if dst == "acc":
                        env = dict(st)
                        env["bot_t"] = top_val
                        if cfn(env):
                            succs.append(("acc", {}, stk[:-1]))
                    else:
                        non_t = [x for x in dvs if x != "t"]
                        for dt in (-1, 0, 1):
                            tp = st["t"] + dt
                            for bits in itertools.product((0, 1), repeat=len(non_t)):
                                env = dict(st)
                                env["t'"] = tp
                                if sym == "bot":
                                    env["bot_t"] = top_val
                                for x, b in zip(non_t, bits):
                                    env[x + "'"] = tp + b
                                if cfn(env):
                                    succs.append((dst, {x: env[x + "'"] for x in dvs}, stk[:-1]))
            if loc == "pick_v":
                assert len(succs) == 2
            elif loc == "slack_choose":
                assert len(succs) == 3
            elif loc == "eval" and stk and stk[-1][0] == "bot" and st["t"] != stk[-1][1]:
                assert len(succs) == 0
            else:
                assert len(succs) == 1, f"non-unique successor at {loc}: {len(succs)}"
            dfs_stack.extend(succs)
        assert acc_count == expected_acc_count, f"got {acc_count}, want {expected_acc_count}"

    # n=1 has 2 vars (0, 1) and 2 clauses; each sat alpha has a UNIQUE slack -> acc_count == #sat_alphas!
    unguided_dfs_n1([((1, 0), (1, 0), (1, 0)), ((0, 0), (0, 0), (0, 0))], 0)  # UNSAT
    unguided_dfs_n1([((1, 0), (1, 0), (1, 0)), ((0, 1), (0, 1), (0, 1))], 1)  # UNIQUE (1,0)
    unguided_dfs_n1([((1, 0), (1, 1), (1, 1)), ((0, 0), (1, 0), (1, 1))], 3)  # 3 sat alphas: (0,1),(1,0),(1,1)
    print("SUITE 5 PASS: unguided exhaustive DFS on n=1 with t0=Fraction(1,3) (acc=0,1,3, unique non-choice succs)")
    print("PASS")

if __name__ == "__main__":
    main()
