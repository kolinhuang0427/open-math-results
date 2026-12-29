"""Exact zero-float verification for truszczynski-cs0002001-co-ssm-wp.

Checks (all integer/boolean/tuple/frozenset arithmetic, zero floats, zero divisions):
1. Exact Gelfond-Lifschitz stable model checker + exact WMCS -> P(C, k) reduction
   from PROOF.md Part B (including all boundary cases k>n, k=0, k=n, C(0^n)=1,
   constant 0/1 gates, out = input wire).
2. Concrete circuit suite (10 cases covering every branch) + exact bijection check
   between stable models with |D| <= k and tuples (i_1,...,i_k) in [n]^k with
   C(x_{i_1,...,i_k}) = 1 (also verifying NO stable model has |D| < k when 1<=k<n, C(0^n)=0).
3. 200 random monotone circuits (n=3..4, k=1..2, m=2..5 gates):
   - Verifies every rule of P(C, k) is normal with body length <= 2 and either pure-positive
     or single-negation body.
   - Exhaustively checks ALL subsets D subset At(P) with |D| <= k (confirming exact
     agreement with WMCS for both STM'_= and STM'_<=, plus exact tuple bijection).
4. Exact W[P] membership circuit C_P (PROOF.md Part A) verified against exact
   Gelfond-Lifschitz stable model check over ALL 2^N assignments d in {0,1}^N on
   5 tricky normal programs (unused-head atom, fact, self-loop a<-a, odd cycle a<-~a,
   conflicting literal a<-c,~c, plus a small P(C, k) instance).
"""

import random
from itertools import combinations, product


# Circuit representation: (n, gates, out_wire)
# wires: ("x", i) for 0 <= i < n, or ("g", j) for 0 <= j < len(gates)
# gate entry: ("and", u, v) | ("or", u, v) | ("const", 0/1)
def eval_monotone_circuit(circuit, x_bits):
    n, gates, out_w = circuit
    vals = {("x", i): x_bits[i] for i in range(n)}
    for j, gate in enumerate(gates):
        kind = gate[0]
        if kind == "const":
            vals[("g", j)] = gate[1]
        elif kind == "and":
            vals[("g", j)] = vals[gate[1]] & vals[gate[2]]
        elif kind == "or":
            vals[("g", j)] = vals[gate[1]] | vals[gate[2]]
        else:
            raise AssertionError(kind)
    return vals[out_w]


def has_wmcs_weight_eq_k(circuit, k):
    n = circuit[0]
    if k < 0 or k > n:
        return False
    for idxs in combinations(range(n), k):
        bits = [0] * n
        for i in idxs:
            bits[i] = 1
        if eval_monotone_circuit(circuit, bits) == 1:
            return True
    return False


# Normal rule: (head, frozenset_pos, frozenset_neg)
def lm_reduct(atoms, rules, m_set):
    # Compute least model of P^M
    reduct = [(h, pos) for (h, pos, neg) in rules if neg.isdisjoint(m_set)]
    cur = set()
    changed = True
    while changed:
        changed = False
        for h, pos in reduct:
            if h not in cur and pos.issubset(cur):
                cur.add(h)
                changed = True
    return cur


def is_stable_model(atoms, rules, m_set):
    return lm_reduct(atoms, rules, m_set) == m_set


def reduce_wmcs_to_co_ssm(circuit, k):
    n, gates, out_w = circuit
    p_yes = ({("a",)}, [(("a",), frozenset(), frozenset())], 0, True)
    p_no = ({("a",)}, [(("a",), frozenset(), frozenset([("a",)]))], 0, True)

    if k > n:
        return p_no
    if k == 0:
        return p_yes if eval_monotone_circuit(circuit, [0] * n) == 1 else p_no
    if k == n:
        return p_yes if eval_monotone_circuit(circuit, [1] * n) == 1 else p_no
    if eval_monotone_circuit(circuit, [0] * n) == 1:
        return p_yes

    # Main case: 1 <= k < n and C(0^n) = 0
    selectors = {("p", r, i) for r in range(k) for i in range(n)}
    w_atoms = {("x", i) for i in range(n)} | {("g", j) for j in range(len(gates))}
    atoms = selectors | w_atoms
    rules = []

    # 1. Selectors
    for r in range(k):
        for i in range(n):
            for j in range(n):
                if i != j:
                    rules.append((("p", r, i), frozenset(), frozenset([("p", r, j)])))

    # 2. Input activation
    for r in range(k):
        for i in range(n):
            rules.append((("x", i), frozenset(), frozenset([("p", r, i)])))

    # 3. Monotone circuit rules
    for j, gate in enumerate(gates):
        g = ("g", j)
        kind = gate[0]
        if kind == "and":
            rules.append((g, frozenset([gate[1], gate[2]]), frozenset()))
        elif kind == "or":
            rules.append((g, frozenset([gate[1]]), frozenset()))
            rules.append((g, frozenset([gate[2]]), frozenset()))
        elif kind == "const" and gate[1] == 1:
            rules.append((g, frozenset(), frozenset()))

    # 4. Flood rules
    for a in w_atoms:
        rules.append((a, frozenset([out_w]), frozenset()))

    # Verify every atom in atoms occurs in some rule head
    heads = {h for (h, _, _) in rules}
    assert heads == atoms, f"Head mismatch: {atoms ^ heads}"
    # Verify body size <= 2 and pure-positive or single-negation
    for _h, pos, neg in rules:
        assert len(pos) + len(neg) <= 2
        assert len(pos) == 0 or len(neg) == 0
        if len(neg) > 0:
            assert len(neg) == 1

    return atoms, rules, k, False


def find_stable_models_with_d_at_most_k(atoms, rules, k):
    atom_list = sorted(atoms)
    eq_k = []
    lt_k = []
    for size_d in range(k + 1):
        for d_tup in combinations(atom_list, size_d):
            d_set = set(d_tup)
            m_set = atoms - d_set
            if is_stable_model(atoms, rules, m_set):
                if size_d == k:
                    eq_k.append(frozenset(d_set))
                else:
                    lt_k.append(frozenset(d_set))
    return eq_k, lt_k


def eval_membership_circuit_cp(atoms, rules, d_set):
    """Exact evaluation of the unrolled T_0..T_N Boolean circuit C_P from PROOF.md Part A."""
    n = len(atoms)
    t_layer = {a: 0 for a in atoms}
    for _ in range(n):
        nxt = {}
        for a in atoms:
            val = t_layer[a]
            for h, pos, neg in rules:
                if h == a:
                    # AND over pos of t_layer[b], AND over neg of (1 if c in d_set else 0)
                    r_ok = 1
                    for b in pos:
                        if t_layer[b] == 0:
                            r_ok = 0
                            break
                    if r_ok:
                        for c in neg:
                            if c not in d_set:
                                r_ok = 0
                                break
                    val |= r_ok
            nxt[a] = val
        t_layer = nxt
    for a in atoms:
        da = 1 if a in d_set else 0
        if t_layer[a] != (1 - da):
            return 0
    return 1


def check_instance(circuit, k, label=""):
    want = has_wmcs_weight_eq_k(circuit, k)
    atoms, rules, kp, is_trivial = reduce_wmcs_to_co_ssm(circuit, k)
    eq_k, lt_k = find_stable_models_with_d_at_most_k(atoms, rules, kp)
    got_eq = len(eq_k) > 0
    got_le = (len(eq_k) + len(lt_k)) > 0
    assert got_eq == want and got_le == want, (
        f"{label}: mismatch want={want}, got_eq={got_eq}, got_le={got_le}, |eq|={len(eq_k)}, |lt|={len(lt_k)}"
    )
    if not is_trivial:
        assert lt_k == [], f"{label}: unexpected stable model with |D| < k: {lt_k}"
        # Verify EXACT bijection between eq_k and tuples (i_1,...,i_k) in [n]^k with C(x_S) = 1
        n = circuit[0]
        want_d_sets = set()
        for tup in product(range(n), repeat=k):
            bits = [0] * n
            for i in tup:
                bits[i] = 1
            if eval_monotone_circuit(circuit, bits) == 1:
                want_d_sets.add(frozenset(("p", r, tup[r]) for r in range(k)))
        assert set(eq_k) == want_d_sets, f"{label}: bijection failed!"


def main():
    # 1. Concrete boundary & structural cases
    c_and3 = (3, [("and", ("x", 0), ("x", 1)), ("and", ("g", 0), ("x", 2))], ("g", 1))
    c_or_and = (
        4,
        [("and", ("x", 0), ("x", 1)), ("and", ("x", 2), ("x", 3)), ("or", ("g", 0), ("g", 1))],
        ("g", 2),
    )
    c_const0 = (3, [("const", 0)], ("g", 0))
    c_const1 = (3, [("const", 1)], ("g", 0))
    c_input_out = (3, [], ("x", 1))

    concrete = [
        (c_and3, 0, "and3_k0"),
        (c_and3, 2, "and3_k2_no"),
        (c_and3, 3, "and3_k3_yes"),
        (c_and3, 4, "and3_k4_gt_n"),
        (c_or_and, 1, "or_and_k1_no"),
        (c_or_and, 2, "or_and_k2_yes"),
        (c_const0, 1, "const0_k1"),
        (c_const1, 1, "const1_k1_C0_is_1"),
        (c_input_out, 1, "input_out_k1"),
        (c_input_out, 2, "input_out_k2_lt_weight"),
        # Also test non-trivial gate with unused const-0 and const-1 inputs
        ((3, [("const", 0), ("const", 1), ("or", ("g", 0), ("x", 2)), ("and", ("g", 1), ("g", 2))], ("g", 3)), 1, "const_mix_k1"),
    ]
    for circ, k, lbl in concrete:
        check_instance(circ, k, lbl)
    print(f"PASS concrete suite ({len(concrete)} cases, exact bijection & boundary checks)")

    # 2. 200 random monotone circuits (n=3..4, k=1..2, m=2..5 gates)
    rng = random.Random(20261223)
    yes_cnt = 0
    no_cnt = 0
    nontrivial_cnt = 0
    for idx in range(200):
        n = rng.choice([3, 4])
        k = rng.choice([1, 2])
        m = rng.randint(2, 5)
        wires = [("x", i) for i in range(n)]
        gates = []
        for j in range(m):
            kind = rng.choice(["and", "and", "or", "or", "const0", "const1"])
            if kind == "const0":
                gates.append(("const", 0))
            elif kind == "const1":
                gates.append(("const", 1))
            else:
                u = rng.choice(wires)
                v = rng.choice(wires)
                gates.append((kind, u, v))
            wires.append(("g", j))
        out_w = rng.choice(wires)
        circ = (n, gates, out_w)
        check_instance(circ, k, f"rand_{idx}")
        if has_wmcs_weight_eq_k(circ, k):
            yes_cnt += 1
        else:
            no_cnt += 1
        if 1 <= k < n and eval_monotone_circuit(circ, [0] * n) == 0:
            nontrivial_cnt += 1
    print(f"PASS 200 random circuits: yes={yes_cnt}, no={no_cnt}, nontrivial_reductions={nontrivial_cnt}")

    # 3. Exact W[P] membership circuit C_P over ALL 2^N assignments
    test_programs = [
        ("unused_head", {"a", "b", "u"}, [("a", frozenset(), frozenset()), ("b", frozenset(["u"]), frozenset())]),
        ("self_loop", {"a", "b"}, [("a", frozenset(["a"]), frozenset()), ("b", frozenset(), frozenset(["a"]))]),
        ("odd_cycle", {"a", "b"}, [("a", frozenset(), frozenset(["a"])), ("a", frozenset(["b"]), frozenset()), ("b", frozenset(), frozenset())]),
        ("pos_neg_same", {"a", "c"}, [("a", frozenset(["c"]), frozenset(["c"])), ("c", frozenset(), frozenset(["c"]))]),
        ("small_co_ssm", *reduce_wmcs_to_co_ssm((3, [("and", ("x", 0), ("x", 1))], ("g", 0)), 1)[:2]),
    ]
    total_d = 0
    for pname, atoms, rules in test_programs:
        atom_list = sorted(atoms)
        for mask in range(1 << len(atom_list)):
            d_set = {atom_list[i] for i in range(len(atom_list)) if (mask >> i) & 1}
            m_set = atoms - d_set
            got_cp = eval_membership_circuit_cp(atoms, rules, d_set)
            want_gl = 1 if is_stable_model(atoms, rules, m_set) else 0
            assert got_cp == want_gl, f"C_P mismatch on {pname} D={d_set}"
            total_d += 1
    print(f"PASS W[P] membership circuit C_P ({len(test_programs)} programs, {total_d} total D subsets)")

    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
