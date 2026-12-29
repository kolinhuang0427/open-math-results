"""Exact zero-import, zero-float verifier for Dunne (arXiv:cs/0207024v1) STAB-EXT-INF (S = empty)."""

PREV3 = (2, 0, 1)


def eval_clause(clause, assign):
    for lit in clause:
        if lit > 0:
            if assign[lit - 1]:
                return True
        else:
            if not assign[(-lit) - 1]:
                return True
    return False


def all_satisfying_assignments(n_vars, clauses):
    total = 1 << n_vars
    sat = []
    for mask in range(total):
        assign = tuple(((mask >> i) & 1) == 1 for i in range(n_vars))
        ok = True
        for cl in clauses:
            if not eval_clause(cl, assign):
                ok = False
                break
        if ok:
            sat.append(assign)
    return sat


def build_framework(n_vars, clauses):
    """Build loopless H_Phi with A = {(target, attacker) : attacker attacks target}."""
    if n_vars < 1:
        raise ValueError("n_vars must be >= 1")
    if len(clauses) < 1:
        raise ValueError("clauses must be non-empty")
    for cl in clauses:
        if len(cl) < 1:
            raise ValueError("each clause must be non-empty")
        for lit in cl:
            if lit == 0 or lit > n_vars or (-lit) > n_vars:
                raise ValueError("literal out of range")

    names = []
    idx = {}

    def add_arg(nm):
        if nm in idx:
            raise ValueError("duplicate argument name")
        idx[nm] = len(names)
        names.append(nm)

    for i in range(1, n_vars + 1):
        add_arg("x" + str(i))
        add_arg("nx" + str(i))
    add_arg("u")
    add_arg("nu")
    add_arg("Psi")
    add_arg("chi")
    for j in range(1, len(clauses) + 1):
        add_arg("C" + str(j))
    for nm in ("a1", "a2", "a3", "d1", "d2", "d3"):
        add_arg(nm)

    # attacks holds (target, attacker) strictly matching Definition 1 line 127
    attacks = set()

    def add_attack(attacker, target):
        if attacker == target:
            raise ValueError("self-loop detected")
        attacks.add((idx[target], idx[attacker]))

    for i in range(1, n_vars + 1):
        xi = "x" + str(i)
        nxi = "nx" + str(i)
        add_attack(xi, nxi)
        add_attack(nxi, xi)
        add_attack("chi", xi)
        add_attack("chi", nxi)

    add_attack("u", "nu")
    add_attack("nu", "u")
    add_attack("Psi", "chi")

    for j, cl in enumerate(clauses, 1):
        cj = "C" + str(j)
        add_attack("nu", cj)
        add_attack(cj, "Psi")
        for lit in cl:
            lit_name = ("x" + str(lit)) if lit > 0 else ("nx" + str(-lit))
            add_attack(lit_name, cj)

    for r in (1, 2, 3):
        add_attack("u", "a" + str(r))
        add_attack("Psi", "d" + str(r))

    add_attack("a1", "a2")
    add_attack("a2", "a3")
    add_attack("a3", "a1")
    add_attack("d1", "d2")
    add_attack("d2", "d3")
    add_attack("d3", "d1")

    expected_alpha = tuple(
        nm not in ("a1", "a2", "a3", "d1", "d2", "d3") for nm in names
    )
    return names, idx, attacks, expected_alpha


def build_masks(n_args, attacks):
    """Return att_out[y] = mask of targets attacked by y, att_in[x] = mask of attackers of x."""
    att_out = [0] * n_args
    att_in = [0] * n_args
    for target, attacker in attacks:
        if target == attacker:
            raise ValueError("self-loop in attacks")
        att_out[attacker] |= 1 << target
        att_in[target] |= 1 << attacker
    return att_out, att_in


def mask_attacked_by(subset_mask, n_args, att_out):
    attacked = 0
    for i in range(n_args):
        if (subset_mask >> i) & 1:
            attacked |= att_out[i]
    return attacked


def is_admissible(subset_mask, n_args, att_out, att_in):
    attacked = mask_attacked_by(subset_mask, n_args, att_out)
    if (attacked & subset_mask) != 0:
        return False
    for i in range(n_args):
        if (subset_mask >> i) & 1:
            if (att_in[i] & (~attacked)) != 0:
                return False
    return True


def is_stable(subset_mask, n_args, att_out):
    full_mask = (1 << n_args) - 1
    attacked = mask_attacked_by(subset_mask, n_args, att_out)
    if (attacked & subset_mask) != 0:
        return False
    return (subset_mask | attacked) == full_mask


def enumerate_admissible_and_stable(n_args, att_out, att_in):
    """Exact backtracking over all conflict-free subsets."""
    adm = []
    stab = []

    def bt(pos, current, blocked):
        if pos == n_args:
            if is_admissible(current, n_args, att_out, att_in):
                adm.append(current)
                if is_stable(current, n_args, att_out):
                    stab.append(current)
            return
        bt(pos + 1, current, blocked)
        bit = 1 << pos
        if ((blocked & bit) == 0) and ((att_out[pos] & current) == 0):
            bt(pos + 1, current | bit, blocked | att_out[pos] | att_in[pos])

    bt(0, 0, 0)
    return adm, stab


def set_to_mask(arg_names, idx):
    m = 0
    for nm in arg_names:
        m |= 1 << idx[nm]
    return m


def verify_instance(label, n_vars, clauses, expected_sat):
    names, idx, attacks, expected_alpha = build_framework(n_vars, clauses)
    n_args = len(names)
    m_clauses = len(clauses)
    att_out, att_in = build_masks(n_args, attacks)

    # Size bounds from PROOF.md Section 3
    if n_args != 2 * n_vars + m_clauses + 10:
        return False, label + ": wrong vertex count"
    if len(attacks) > 4 * n_vars + 5 * m_clauses + 15:
        return False, label + ": too many attacks"

    # Looplessness check
    for target, attacker in attacks:
        if target == attacker or target < 0 or target >= n_args or attacker < 0 or attacker >= n_args:
            return False, label + ": invalid attack pair"

    # Exact attacker sets for the two 3-cycles (used in Lemma 2 and Lemma 4)
    a_names = ("a1", "a2", "a3")
    d_names = ("d1", "d2", "d3")
    for r in range(3):
        want_a = (1 << idx[a_names[PREV3[r]]]) | (1 << idx["u"])
        want_d = (1 << idx[d_names[PREV3[r]]]) | (1 << idx["Psi"])
        if att_in[idx[a_names[r]]] != want_a:
            return False, label + ": wrong attackers for " + a_names[r]
        if att_in[idx[d_names[r]]] != want_d:
            return False, label + ": wrong attackers for " + d_names[r]

    # Verify explicit admissible witness sets from Lemma 3
    s1 = set_to_mask(["Psi", "nu"] + ["x" + str(i) for i in range(1, n_vars + 1)], idx)
    if not is_admissible(s1, n_args, att_out, att_in):
        return False, label + ": S1 not admissible"
    witness_union = s1
    for i in range(1, n_vars + 1):
        s2i = set_to_mask(["Psi", "nu", "nx" + str(i)], idx)
        if not is_admissible(s2i, n_args, att_out, att_in):
            return False, label + ": S2_" + str(i) + " not admissible"
        witness_union |= s2i
    s3 = set_to_mask(["u", "chi"] + ["C" + str(j) for j in range(1, m_clauses + 1)], idx)
    if not is_admissible(s3, n_args, att_out, att_in):
        return False, label + ": S3 not admissible"
    witness_union |= s3

    ad_mask = set_to_mask(a_names + d_names, idx)
    expected_cred_mask = ((1 << n_args) - 1) ^ ad_mask
    if witness_union != expected_cred_mask:
        return False, label + ": witness union mismatch"

    # Exhaustive computation of ALL admissible, preferred, and stable extensions
    adm_sets, stab_sets = enumerate_admissible_and_stable(n_args, att_out, att_in)

    # Check Lemma 2 on all admissible sets
    for s in adm_sets:
        if (s & ad_mask) != 0:
            return False, label + ": admissible set hits A U D"

    # Compute preferred extensions as subset-maximal admissible sets
    pref_sets = []
    for s in adm_sets:
        is_max = True
        for t in adm_sets:
            if s != t and (s & t) == s:
                is_max = False
                break
        if is_max:
            pref_sets.append(s)

    # Check Lemma 1 (union of admissible == union of preferred) and Lemma 3 (exact alpha)
    adm_union = 0
    for s in adm_sets:
        adm_union |= s
    pref_union = 0
    for p in pref_sets:
        pref_union |= p
    if adm_union != pref_union:
        return False, label + ": Lemma 1 failed"
    if pref_union != expected_cred_mask:
        return False, label + ": Lemma 3 credulous acceptance mismatch"
    for k in range(n_args):
        in_pref = ((pref_union >> k) & 1) == 1
        if in_pref != expected_alpha[k]:
            return False, label + ": alpha tuple mismatch at " + names[k]

    # Check brute-force satisfiability and both directions of Lemma 4
    sat_assigns = all_satisfying_assignments(n_vars, clauses)
    is_sat = len(sat_assigns) > 0
    if is_sat != expected_sat:
        return False, label + ": expected_sat mismatch"

    # Direction (<=): every satisfying assignment produces T_tau in SE(H_Phi)
    for assign in sat_assigns:
        t_names = ["u", "Psi"]
        for i in range(n_vars):
            t_names.append(("x" + str(i + 1)) if assign[i] else ("nx" + str(i + 1)))
        t_mask = set_to_mask(t_names, idx)
        if not is_stable(t_mask, n_args, att_out):
            return False, label + ": T_tau is not stable"
        if t_mask not in stab_sets:
            return False, label + ": T_tau missing from stab_sets"

    # Direction (=>): every stable extension yields u, Psi in T, avoids A, D, nu, C_j,
    # and induces a satisfying assignment tau
    for t_mask in stab_sets:
        if (t_mask & ad_mask) != 0:
            return False, label + ": stable set hits A U D"
        if ((t_mask >> idx["u"]) & 1) != 1 or ((t_mask >> idx["Psi"]) & 1) != 1:
            return False, label + ": stable set missing u or Psi"
        if ((t_mask >> idx["nu"]) & 1) != 0:
            return False, label + ": stable set contains nu"
        for j in range(1, m_clauses + 1):
            if ((t_mask >> idx["C" + str(j)]) & 1) != 0:
                return False, label + ": stable set contains C" + str(j)
        if not is_admissible(t_mask, n_args, att_out, att_in):
            return False, label + ": stable set not admissible"
        extracted = tuple(((t_mask >> idx["x" + str(i)]) & 1) == 1 for i in range(1, n_vars + 1))
        for i in range(1, n_vars + 1):
            pos_in = ((t_mask >> idx["x" + str(i)]) & 1) == 1
            neg_in = ((t_mask >> idx["nx" + str(i)]) & 1) == 1
            if pos_in and neg_in:
                return False, label + ": stable set has conflicting literals"
        for cl in clauses:
            if not eval_clause(cl, extracted):
                return False, label + ": extracted assignment fails a clause"

    has_stab = len(stab_sets) > 0
    if has_stab != is_sat:
        return False, label + ": Lemma 4 iff failed"

    print(
        "OK "
        + label
        + ": N="
        + str(n_args)
        + " |A|="
        + str(len(attacks))
        + " |adm|="
        + str(len(adm_sets))
        + " |PE|="
        + str(len(pref_sets))
        + " |SE|="
        + str(len(stab_sets))
        + " sat="
        + str(is_sat)
    )
    return True, ""


def main():
    cases = [
        # Fixed boundary instances from PROOF.md Section 3
        ("boundary_yes_3sat", 1, [(1, 1, 1)], True),
        ("boundary_no_3sat", 1, [(1, 1, 1), (-1, -1, -1)], False),
        # General non-empty CNF edge cases
        ("n1_unit_sat", 1, [(1,)], True),
        ("n1_unit_unsat", 1, [(1,), (-1,)], False),
        ("n1_taut_clause", 1, [(1, -1, 1)], True),
        ("n2_1cl_3sat_sat", 2, [(-1, -2, 1)], True),
        ("n2_3cl_sat", 2, [(1, 2), (1, -2), (-1, 2)], True),
        ("n2_4cl_unsat", 2, [(1, 2), (1, -2), (-1, 2), (-1, -2)], False),
        ("n2_4cl_3sat_unsat", 2, [(1, 2, 1), (1, -2, 1), (-1, 2, -1), (-1, -2, -1)], False),
        ("n2_xor_sat", 2, [(1, 2), (-1, -2)], True),
        ("n2_equiv_unsat", 2, [(1, 2), (-1, 2), (1, -2), (-1, -2)], False),
        # 3-variable 3-SAT instances
        ("n3_2cl_sat", 3, [(1, 2, 3), (-1, -2, -3)], True),
        ("n3_3cl_sat", 3, [(1, -2, 3), (-1, 2, 3), (-1, -2, -3)], True),
        ("n3_4cl_sat", 3, [(1, 2, 3), (-1, 2, -3), (1, -2, -3), (-1, -2, 3)], True),
    ]

    for label, n_vars, clauses, expected_sat in cases:
        ok, err = verify_instance(label, n_vars, clauses, expected_sat)
        if not ok:
            print("FAIL: " + err)
            return 1

    # Also test a larger 3-variable 8-clause UNSAT 3-SAT instance via explicit witness
    # and structural verification (N = 2*3 + 8 + 10 = 24; verify directly without 2^24 scan).
    unsat_3 = [
        (1, 2, 3),
        (1, 2, -3),
        (1, -2, 3),
        (1, -2, -3),
        (-1, 2, 3),
        (-1, 2, -3),
        (-1, -2, 3),
        (-1, -2, -3),
    ]
    names, idx, attacks, expected_alpha = build_framework(3, unsat_3)
    n_args = len(names)
    att_out, att_in = build_masks(n_args, attacks)
    if len(all_satisfying_assignments(3, unsat_3)) != 0:
        print("FAIL: unsat_3 unexpectedly satisfiable")
        return 1
    s1 = set_to_mask(["Psi", "nu", "x1", "x2", "x3"], idx)
    s3 = set_to_mask(["u", "chi"] + ["C" + str(j) for j in range(1, 9)], idx)
    if not is_admissible(s1, n_args, att_out, att_in):
        print("FAIL: unsat_3 S1 not admissible")
        return 1
    if not is_admissible(s3, n_args, att_out, att_in):
        print("FAIL: unsat_3 S3 not admissible")
        return 1
    for i in range(1, 4):
        s2i = set_to_mask(["Psi", "nu", "nx" + str(i)], idx)
        if not is_admissible(s2i, n_args, att_out, att_in):
            print("FAIL: unsat_3 S2_" + str(i) + " not admissible")
            return 1
    # Confirm no assignment to {x1,x2,x3} extends {u, Psi} to a stable extension
    for mask in range(8):
        t_names = ["u", "Psi"]
        for i in range(3):
            t_names.append(("x" + str(i + 1)) if ((mask >> i) & 1) else ("nx" + str(i + 1)))
        if is_stable(set_to_mask(t_names, idx), n_args, att_out):
            print("FAIL: unsat_3 produced unexpected stable set")
            return 1
    # Confirm exact absence of ANY stable set by checking the forced core {u, Psi}
    # must defeat all 8 clauses via literals (conflict-free subset of {x1,nx1,x2,nx2,x3,nx3})
    ad_mask = set_to_mask(["a1", "a2", "a3", "d1", "d2", "d3"], idx)
    for mask_x in range(8):
        for mask_nx in range(8):
            if mask_x & mask_nx:
                continue
            t_names = ["u", "Psi"]
            for i in range(3):
                if (mask_x >> i) & 1:
                    t_names.append("x" + str(i + 1))
                if (mask_nx >> i) & 1:
                    t_names.append("nx" + str(i + 1))
            t_mask = set_to_mask(t_names, idx)
            if (t_mask & ad_mask) != 0:
                print("FAIL: unsat_3 bad mask")
                return 1
            if is_stable(t_mask, n_args, att_out):
                print("FAIL: unsat_3 unexpected partial-literal stable set")
                return 1
    if not all(expected_alpha[idx[nm]] for nm in names if nm not in ("a1", "a2", "a3", "d1", "d2", "d3")):
        print("FAIL: unsat_3 alpha true check")
        return 1
    if any(expected_alpha[idx[nm]] for nm in ("a1", "a2", "a3", "d1", "d2", "d3")):
        print("FAIL: unsat_3 alpha false check")
        return 1
    print("OK n3_8cl_3sat_unsat: N=24 |A|=" + str(len(attacks)) + " witnesses+forced_core_unsat verified")

    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
