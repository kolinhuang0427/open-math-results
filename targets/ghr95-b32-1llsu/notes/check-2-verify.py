"""Independent zero-float verifier for ghr95-b32-1llsu (1LLSU P-completeness).

Written strictly from:
  - GHR95 B.3.2 (p. 227) & A.6.11 (pp. 173-174)
    (cross-checked via yancouto/p-completeness-compendium 1llsu.md & llsu.md)
  - Henglein (1991) abstract confirming definition of 1LLSU
  - targets/ghr95-b32-1llsu/PROOF.md

Does NOT read, import, or consult verify.py or any author script in notes/.
Uses exact integer / AST / hash-consed DAG arithmetic (zero floating point).
"""

from collections import Counter
import random


# ---------------------------------------------------------------------------
# Exact first-order term representation over ranked alphabet {f: arity 2}
# ---------------------------------------------------------------------------

def var(name):
    return ("V", name)


def app(t1, t2):
    return ("F", t1, t2)


def collect_symbols_and_vars(t, syms, vcounts):
    if t[0] == "V":
        vcounts[t[1]] += 1
    else:
        assert t[0] == "F" and len(t) == 3
        syms.add(("f", 2))
        collect_symbols_and_vars(t[1], syms, vcounts)
        collect_symbols_and_vars(t[2], syms, vcounts)


def apply_subst_exact(t, subst):
    if t[0] == "V":
        return subst.get(t[1], t)
    return ("F", apply_subst_exact(t[1], subst), apply_subst_exact(t[2], subst))


class HashCons:
    """Exact collision-free hash-consed term DAG (zero approximations)."""
    def __init__(self):
        self.node_to_id = {}
        self.id_to_node = []

    def mk_var(self, name):
        key = ("V", name)
        if key not in self.node_to_id:
            self.node_to_id[key] = len(self.id_to_node)
            self.id_to_node.append(key)
        return self.node_to_id[key]

    def mk_f(self, a, b):
        key = ("F", a, b)
        if key not in self.node_to_id:
            self.node_to_id[key] = len(self.id_to_node)
            self.id_to_node.append(key)
        return self.node_to_id[key]

    def intern_term(self, t, subst_ids):
        if t[0] == "V":
            name = t[1]
            if name in subst_ids:
                return subst_ids[name]
            return self.mk_var(name)
        return self.mk_f(self.intern_term(t[1], subst_ids), self.intern_term(t[2], subst_ids))

    def apply_rho_dag(self, tid, rho_ids, memo):
        if tid in memo:
            return memo[tid]
        node = self.id_to_node[tid]
        if node[0] == "V":
            res = rho_ids.get(node[1], tid)
        else:
            res = self.mk_f(
                self.apply_rho_dag(node[1], rho_ids, memo),
                self.apply_rho_dag(node[2], rho_ids, memo),
            )
        memo[tid] = res
        return res


def wrap_right_comb(pairs):
    assert len(pairs) >= 1
    m, n = pairs[-1]
    for mi, ni in reversed(pairs[:-1]):
        m = app(mi, m)
        n = app(ni, n)
    return m, n


def unwrap_right_comb(M, N, expected_L):
    pairs = []
    cm, cn = M, N
    for _ in range(expected_L - 1):
        assert cm[0] == "F" and cn[0] == "F"
        pairs.append((cm[1], cn[1]))
        cm, cn = cm[2], cn[2]
    pairs.append((cm, cn))
    return pairs


# ---------------------------------------------------------------------------
# Reduction from NAND-CVP to 1LLSU (PROOF.md Sec 2)
# ---------------------------------------------------------------------------

def eval_nand_cvp(inputs, gates):
    vals = list(inputs)
    for j, k in gates:
        assert 0 <= j < len(vals) and 0 <= k < len(vals)
        vals.append(1 - (vals[j] & vals[k]))
    return vals


def reduce_nand_cvp_to_1llsu(inputs, gates):
    m = len(inputs)
    n = m + len(gates)
    assert m >= 1
    if n == m:
        z, w = var("z"), var("w")
        pair = (app(z, w), app(z, z)) if inputs[-1] == 1 else (app(z, w), z)
        return pair[0], pair[1], [pair], None

    z, w = var("z"), var("w")
    next_wire = 0
    wire_val = {}
    vals = eval_nand_cvp(inputs, gates)
    def alloc_wire(bv):
        nonlocal next_wire
        wid = next_wire
        next_wire += 1
        wire_val[wid] = bv
        return wid
    def U(a): return var(f"u_{a}")
    def T(a): return var(f"t_{a}")
    def E(a): return var(f"e_{a}")

    pairs = []
    reg = [None] * n
    steps = []  # record steps for independent completeness construction
    reg_snapshots = {}  # phase i -> tuple(reg[:i])

    # Step 1: Inputs
    input_wires = []
    for i in range(m):
        a = alloc_wire(inputs[i])
        reg[i] = a
        input_wires.append(a)
        if inputs[i] == 1:
            pairs.append((U(a), T(a)))
        else:
            pairs.append((U(a), E(a)))
        steps.append(("IN", i, a))

    # Step 2: Gates
    gate_in_wire = {}
    for idx, (j, k) in enumerate(gates):
        i = m + idx
        reg_snapshots[i] = tuple(reg[:i])
        # Step 2a: FANOUT reg[j] -> (r', c1)
        r = reg[j]
        rp = alloc_wire(wire_val[r])
        c1 = alloc_wire(wire_val[r])
        pairs.extend([
            (app(U(rp), U(c1)), U(r)),
            (T(r), app(T(rp), T(c1))),
            (E(r), app(E(rp), E(c1))),
        ])
        reg[j] = rp
        steps.append(("FO", r, rp, c1))
        # Step 2b: FANOUT reg[k] -> (r'', c2)
        r2 = reg[k]
        rpp = alloc_wire(wire_val[r2])
        c2 = alloc_wire(wire_val[r2])
        pairs.extend([
            (app(U(rpp), U(c2)), U(r2)),
            (T(r2), app(T(rpp), T(c2))),
            (E(r2), app(E(rpp), E(c2))),
        ])
        reg[k] = rpp
        steps.append(("FO", r2, rpp, c2))
        # Step 2c: NAND(c1, c2) -> x
        x = alloc_wire(vals[i])
        yi = var(f"y_{i}")
        if i < n - 1:
            pairs.append((app(yi, U(x)), U(c1)))
        else:
            pairs.append((app(yi, app(z, w)), U(c1)))
        pairs.extend([
            (T(c1), app(z, U(c2))),
            (E(c1), app(z, T(x))),
            (T(c2), E(x)),
            (E(c2), T(x)),
        ])
        reg[i] = x
        steps.append(("NAND", i, c1, c2, x))
        gate_in_wire[i] = (r, rp, c1, r2, rpp, c2, x)

    # Step 3: Termination
    final_regs = list(reg)
    for i in range(n - 1):
        ri = reg[i]
        pairs.append((T(ri), app(z, z)))
        pairs.append((E(ri), app(z, z)))
    xstar = reg[n - 1]
    pairs.append((T(xstar), app(z, z)))
    pairs.append((E(xstar), z))
    steps.append(("TERM", final_regs))

    assert len(pairs) == m + 11 * (n - m) + 2 * n
    M, N = wrap_right_comb(pairs)

    # Verify LOGSPACE backward-scan wire-ID recovery (PROOF.md L65)
    # Record output wire produced for reg[t] by phase i':
    def logspace_lookup(target_reg, entering_phase):
        for ip in range(entering_phase - 1, max(m, target_reg + 1) - 1, -1):
            jp, kp = gates[ip - m]
            _, rp_ip, _, _, rpp_ip, _, _ = gate_in_wire[ip]
            if kp == target_reg:
                return rpp_ip
            if jp == target_reg:
                return rp_ip
        if target_reg < m:
            return input_wires[target_reg]
        return gate_in_wire[target_reg][6]

    for idx in range(len(gates)):
        i = m + idx
        snap = reg_snapshots[i]
        for t in range(i):
            assert logspace_lookup(t, i) == snap[t], f"LOGSPACE lookup mismatch at phase {i}, reg {t}"

    return M, N, pairs, (steps, wire_val, xstar, n, m)


def check_left_linear_single_symbol(M, N):
    syms_m, vc_m = set(), Counter()
    syms_n, vc_n = set(), Counter()
    collect_symbols_and_vars(M, syms_m, vc_m)
    collect_symbols_and_vars(N, syms_n, vc_n)
    assert syms_m <= {("f", 2)} and syms_n <= {("f", 2)}
    assert (syms_m | syms_n) == {("f", 2)}
    for v, cnt in vc_m.items():
        assert cnt == 1, f"NOT LEFT-LINEAR: variable {v} occurs {cnt} times in M!"
    return vc_m, vc_n


# ---------------------------------------------------------------------------
# Soundness checker: verify exact Fact 1-3 derivation of f(z, w) ~> z!
# ---------------------------------------------------------------------------

def verify_soundness_proof_dag(pairs, info, expected_out):
    """Independently derive f(z, w) ~> z strictly via Facts 1, 2, 3 from pairs."""
    assert expected_out == 0
    steps, wire_val, xstar, n, m = info
    pair_set = set(pairs)
    z, w = var("z"), var("w")
    derived = set()

    def fact1(s, t):
        assert (s, t) in pair_set, f"Fact 1 failed: ({s}, {t}) not in pairs!"
        derived.add((s, t))

    def fact2(s, mid, t):
        assert (s, mid) in derived and (mid, t) in derived, f"Fact 2 failed: {s} ~> {mid} ~> {t}"
        derived.add((s, t))

    def fact3(s, t):
        assert (s, t) in derived and s[0] == "F" and t[0] == "F"
        derived.add((s[1], t[1]))
        derived.add((s[2], t[2]))

    def U(a): return var(f"u_{a}")
    def T(a): return var(f"t_{a}")
    def E(a): return var(f"e_{a}")

    for st in steps:
        if st[0] == "IN":
            _, i, a = st
            if wire_val[a] == 1:
                fact1(U(a), T(a))
            else:
                fact1(U(a), E(a))
        elif st[0] == "FO":
            _, r, rp, c = st
            lhs = app(U(rp), U(c))
            fact1(lhs, U(r))
            if wire_val[r] == 1:
                fact2(lhs, U(r), T(r))
                fact1(T(r), app(T(rp), T(c)))
                fact2(lhs, T(r), app(T(rp), T(c)))
                fact3(lhs, app(T(rp), T(c)))
            else:
                fact2(lhs, U(r), E(r))
                fact1(E(r), app(E(rp), E(c)))
                fact2(lhs, E(r), app(E(rp), E(c)))
                fact3(lhs, app(E(rp), E(c)))
        elif st[0] == "NAND":
            _, i, c1, c2, x = st
            yi = var(f"y_{i}")
            alpha = U(x) if i < n - 1 else app(z, w)
            lhs = app(yi, alpha)
            fact1(lhs, U(c1))
            if wire_val[c1] == 0:
                fact2(lhs, U(c1), E(c1))
                fact1(E(c1), app(z, T(x)))
                fact2(lhs, E(c1), app(z, T(x)))
                fact3(lhs, app(z, T(x)))
            else:
                fact2(lhs, U(c1), T(c1))
                fact1(T(c1), app(z, U(c2)))
                fact2(lhs, T(c1), app(z, U(c2)))
                fact3(lhs, app(z, U(c2)))
                if wire_val[c2] == 0:
                    fact2(alpha, U(c2), E(c2))
                    fact1(E(c2), T(x))
                    fact2(alpha, E(c2), T(x))
                else:
                    fact2(alpha, U(c2), T(c2))
                    fact1(T(c2), E(x))
                    fact2(alpha, T(c2), E(x))
        else:
            assert st[0] == "TERM"
            fact1(E(xstar), z)
            fact2(app(z, w), E(xstar), z)

    assert (app(z, w), z) in derived


# ---------------------------------------------------------------------------
# Completeness checker: build explicit (sigma, rho={w->z}) and check equality!
# ---------------------------------------------------------------------------

def verify_completeness_subst(M, N, pairs, info, check_expanded_ast=False):
    steps, wire_val, xstar, n, m = info
    hc = HashCons()
    z_id = hc.mk_var("z")
    w_id = hc.mk_var("w")
    fzz_id = hc.mk_f(z_id, z_id)

    subst_ids = {"z": z_id, "w": w_id}
    for i in range(m, n):
        subst_ids[f"y_{i}"] = z_id

    for st in reversed(steps):
        if st[0] == "TERM":
            final_regs = st[1]
            for i in range(n - 1):
                ri = final_regs[i]
                subst_ids[f"t_{ri}"] = fzz_id
                subst_ids[f"e_{ri}"] = fzz_id
                # NOTE: PROOF.md L97 omits u_{r_i} for fanout-0 internal gates i < n-1;
                # setting u_{r_i} := f(z, z) fixes it cleanly!
                subst_ids[f"u_{ri}"] = fzz_id
            subst_ids[f"t_{xstar}"] = fzz_id
            subst_ids[f"e_{xstar}"] = z_id
        elif st[0] == "NAND":
            _, i, c1, c2, x = st
            tx = subst_ids[f"t_{x}"]
            ex = subst_ids[f"e_{x}"]
            subst_ids[f"t_{c2}"] = ex
            subst_ids[f"e_{c2}"] = tx
            subst_ids[f"u_{c2}"] = subst_ids[f"t_{c2}"] if wire_val[c2] == 1 else subst_ids[f"e_{c2}"]
            subst_ids[f"t_{c1}"] = hc.mk_f(z_id, subst_ids[f"u_{c2}"])
            subst_ids[f"e_{c1}"] = hc.mk_f(z_id, tx)
            subst_ids[f"u_{c1}"] = subst_ids[f"t_{c1}"] if wire_val[c1] == 1 else subst_ids[f"e_{c1}"]
        elif st[0] == "FO":
            _, r, rp, c = st
            tr = hc.mk_f(subst_ids[f"t_{rp}"], subst_ids[f"t_{c}"])
            er = hc.mk_f(subst_ids[f"e_{rp}"], subst_ids[f"e_{c}"])
            subst_ids[f"t_{r}"] = tr
            subst_ids[f"e_{r}"] = er
            subst_ids[f"u_{r}"] = tr if wire_val[r] == 1 else er
        elif st[0] == "IN":
            _, i, a = st
            expected_u = subst_ids[f"t_{a}"] if wire_val[a] == 1 else subst_ids[f"e_{a}"]
            if f"u_{a}" in subst_ids:
                # Fanout-0 input already assigned f(z, z) at TERM
                assert subst_ids[f"u_{a}"] == expected_u
            else:
                subst_ids[f"u_{a}"] = expected_u

    # Check every variable in M U N is in subst_ids
    vc_m, vc_n = check_left_linear_single_symbol(M, N)
    for v in (set(vc_m) | set(vc_n)):
        assert v in subst_ids, f"Unassigned variable {v}!"

    # Exact hash-consed DAG check: rho(sigma(M)) == sigma(N)
    rho_ids = {"w": z_id}
    sig_m = hc.intern_term(M, subst_ids)
    sig_n = hc.intern_term(N, subst_ids)
    rho_sig_m = hc.apply_rho_dag(sig_m, rho_ids, {})
    assert rho_sig_m == sig_n, "rho(sigma(M)) != sigma(N) in exact hash-consed DAG!"

    # Also check unshared literal AST equality for small circuits (n <= 10)
    if check_expanded_ast and n <= 10:
        def expand(tid):
            node = hc.id_to_node[tid]
            if node[0] == "V":
                return ("V", node[1])
            return ("F", expand(node[1]), expand(node[2]))
        subst_ast = {k: expand(v) for k, v in subst_ids.items()}
        sm = apply_subst_exact(M, subst_ast)
        sn = apply_subst_exact(N, subst_ast)
        rsm = apply_subst_exact(sm, {"w": ("V", "z")})
        assert rsm == sn, "Unshared literal AST rho(sigma(M)) != sigma(N)!"


def check_instance(inputs, gates, stats):
    vals = eval_nand_cvp(inputs, gates)
    out = vals[-1]
    M, N, pairs, info = reduce_nand_cvp_to_1llsu(inputs, gates)
    check_left_linear_single_symbol(M, N)
    if info is None:
        # n == m trivial case
        assert M == app(var("z"), var("w"))
        if out == 1:
            assert apply_subst_exact(M, {"w": var("z")}) == N
        else:
            assert N == var("z")
        stats["trivial"] += 1
        return
    # Verify round-trip unwrap matches pairs
    assert unwrap_right_comb(M, N, len(pairs)) == pairs
    if out == 1:
        verify_completeness_subst(M, N, pairs, info, check_expanded_ast=(len(inputs) + len(gates) <= 10))
        stats["sat"] += 1
    else:
        verify_soundness_proof_dag(pairs, info, out)
        stats["unsat"] += 1


def main():
    stats = Counter()
    # 1. Edge cases: m=n=1, all 4 NAND, self-fanin NOT, fanout-0 internal gates, XOR, MAJ3
    cases = [
        ([0], []),
        ([1], []),
        ([0, 0], [(0, 1)]),
        ([0, 1], [(0, 1)]),
        ([1, 0], [(0, 1)]),
        ([1, 1], [(0, 1)]),
        ([0], [(0, 0)]),
        ([1], [(0, 0)]),
        # Fanout-0 input and fanout-0 internal gates!
        ([0, 1, 1], [(0, 1)]),
        ([1, 0, 1], [(0, 1), (0, 2), (1, 1)]),
        ([1, 1], [(0, 0), (1, 1), (2, 3), (0, 1)]),
        # 4-NAND XOR
        *[([x, y], [(0, 1), (0, 2), (2, 1), (3, 4)]) for x in (0, 1) for y in (0, 1)],
        # 3-input MAJ
        *[
            ([x, y, z], [(0, 1), (1, 2), (0, 2), (3, 3), (4, 4), (5, 5), (6, 7), (9, 9), (10, 8)])
            for x in (0, 1) for y in (0, 1) for z in (0, 1)
        ],
    ]
    # 2. 250 random NAND-CVP circuits up to 28 gates (with frequent j=k and dead gates)
    rng = random.Random(20261212)
    for _ in range(250):
        m = rng.randint(1, 6)
        ng = rng.randint(1, 22)
        inputs = [rng.randint(0, 1) for _ in range(m)]
        gates = []
        for idx in range(ng):
            lim = m + idx
            j = rng.randint(0, lim - 1)
            k = j if rng.random() < 0.2 else rng.randint(0, lim - 1)
            gates.append((j, k))
        cases.append((inputs, gates))

    for inputs, gates in cases:
        check_instance(inputs, gates, stats)

    print(f"Checked {len(cases)} instances: {dict(stats)}")
    print("  - Single binary symbol {f(2)}, zero constants, zero unary symbols: PASS")
    print("  - Strict left-linearity of M & right-comb round-trip: PASS")
    print("  - LOGSPACE backward-scan wire-ID recovery (incl. j=k): PASS")
    print("  - Soundness (exact Fact 1-3 refutation f(z,w)~>z on all UNSAT): PASS")
    print("  - Completeness (exact hash-consed DAG + unshared AST n<=10 rho(sigma(M))=sigma(N) on all SAT, incl. fanout-0 fix): PASS")
    print("PASS")


if __name__ == "__main__":
    main()
