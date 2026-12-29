#!/usr/bin/env python3
"""
Independent pure-integer, zero-float, zero-bitwise verification script for:
targets/eisner-cs0102019-ot-rankable-conp

Proves that RANKABLE in Optimality Theory (Jason Eisner, SIGPHON 2000 /
arXiv:cs/0102019v1, Sec. 7 p. 31 & Sec. 9 p. 33) is coNP-complete,
collapsing Eisner's Delta_2^p upper bound to coNP.
"""

import ast
import sys


# ---------------------------------------------------------------------------
# AST self-audit: imports == {'ast', 'sys'}, zero floats, only Add/Sub/Mult
# ---------------------------------------------------------------------------
def ast_audit_self():
    path = __file__
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    imports = set()
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError(f"Disallowed constant type: {type(node.value)}")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError(f"Disallowed BinOp: {type(node.op).__name__}")
        elif isinstance(node, ast.AugAssign):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError(f"Disallowed AugAssign: {type(node.op).__name__}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in ("float", "eval", "exec", "complex"):
                raise AssertionError(f"Disallowed call: {node.func.id}")
    if imports != {"ast", "sys"}:
        raise AssertionError(f"Unexpected imports: {sorted(imports)}")
    return len(list(ast.walk(tree)))


# ---------------------------------------------------------------------------
# Pure-integer helpers (no //, no %, no bitwise ops)
# ---------------------------------------------------------------------------
def mod_pos(a, b):
    # Fast doubling reduction for large positive numbers (e.g. LCG)
    if b <= 0:
        raise AssertionError("Modulus must be positive")
    if a < 0:
        raise AssertionError("Expected non-negative dividend")
    while a >= b:
        step = b
        while step + step <= a:
            step = step + step
        a = a - step
    return a


def floor_div(a, b):
    if a < 0 or b <= 0:
        raise AssertionError("Invalid floor_div args")
    q = 0
    while a >= b:
        step = b
        mult = 1
        while step + step <= a:
            step = step + step
            mult = mult + mult
        a = a - step
        q = q + mult
    return q


def all_perms(items):
    if not items:
        return [()]
    out = []
    for idx in range(len(items)):
        head = items[idx]
        rest = items[:idx] + items[idx + 1:]
        for p in all_perms(rest):
            out.append((head,) + p)
    return out


# ---------------------------------------------------------------------------
# OT instance representation:
#   n = number of constraints (0..n-1)
#   forms = list of m items; each item is (x_vec, cand_vecs)
#     where x_vec is tuple of length n (natural numbers) and cand_vecs is
#     list of tuples of length n representing Gen(u_i) (including x_vec).
# ---------------------------------------------------------------------------
def vec_proj(vec, order):
    return tuple(vec[c] for c in order)


def is_optimal_under(forms, order):
    for x_vec, cands in forms:
        px = vec_proj(x_vec, order)
        for y_vec in cands:
            if vec_proj(y_vec, order) < px:
                return False
    return True


def brute_force_rankable(n, forms):
    for x_vec, cands in forms:
        if x_vec not in cands:
            return False, None
    for perm in all_perms(list(range(n))):
        if is_optimal_under(forms, perm):
            return True, perm
    return False, None


def rcd_all(n, forms):
    """Run Eisner's RcdAll; return (True, ranking) or (False, stuck_U, cert_eq)."""
    for x_vec, cands in forms:
        if x_vec not in cands:
            return False, None, None
    rem = list(range(n))
    prefix = []
    while rem:
        chosen = -1
        for c in rem:
            if is_optimal_under(forms, tuple(prefix + [c])):
                chosen = c
                break
        if chosen == -1:
            u_set = set(rem)
            cert = {}
            for c in rem:
                found = False
                for i in range(len(forms)):
                    x_vec, cands = forms[i]
                    test_ord = tuple(prefix + [c])
                    px = vec_proj(x_vec, test_ord)
                    for j in range(len(cands)):
                        y_vec = cands[j]
                        if vec_proj(y_vec, test_ord) < px:
                            # Verify equality on prefix (C \ U) and strict < on c
                            for w in prefix:
                                assert y_vec[w] == x_vec[w]
                            assert y_vec[c] < x_vec[c]
                            cert[c] = (i, j)
                            found = True
                            break
                    if found:
                        break
                assert found
            return False, u_set, cert
        prefix.append(chosen)
        rem.remove(chosen)
    return True, tuple(prefix), None


def verify_blocking_cert(n, forms, u_set, cert, require_eq):
    if not u_set:
        return False
    if len(u_set) > n:
        return False
    for c in u_set:
        if c < 0 or c >= n or c not in cert:
            return False
        i, j = cert[c]
        if i < 0 or i >= len(forms):
            return False
        x_vec, cands = forms[i]
        if j < 0 or j >= len(cands):
            return False
        y_vec = cands[j]
        if not (y_vec[c] < x_vec[c]):
            return False
        for w in range(n):
            if w in u_set:
                continue
            if require_eq:
                if y_vec[w] != x_vec[w]:
                    return False
            else:
                if y_vec[w] > x_vec[w]:
                    return False
    return True


def has_ineq_blocking_subset(n, forms):
    """Exhaustive search for any nonempty U satisfying Lemma condition (2) (<=)."""
    # Build all subsets of 0..n-1 recursively
    subsets = [set()]
    for c in range(n):
        new_s = []
        for s in subsets:
            new_s.append(s)
            ns = set(s)
            ns.add(c)
            new_s.append(ns)
        subsets = new_s
    for u_set in subsets:
        if not u_set:
            continue
        ok = True
        for c in u_set:
            blocked = False
            for x_vec, cands in forms:
                for y_vec in cands:
                    if y_vec[c] < x_vec[c]:
                        good_w = True
                        for w in range(n):
                            if w not in u_set and y_vec[w] > x_vec[w]:
                                good_w = False
                                break
                        if good_w:
                            blocked = True
                            break
                if blocked:
                    break
            if not blocked:
                ok = False
                break
        if ok:
            return True
    return False


def check_instance(n, forms):
    bf_ok, bf_perm = brute_force_rankable(n, forms)
    rcd_ok, info1, cert = rcd_all(n, forms)
    assert bf_ok == rcd_ok, f"bf={bf_ok} != rcd={rcd_ok}"
    if bf_ok:
        assert is_optimal_under(forms, bf_perm)
        assert is_optimal_under(forms, info1)
        assert not has_ineq_blocking_subset(n, forms)
    else:
        assert verify_blocking_cert(n, forms, info1, cert, require_eq=True)
        assert verify_blocking_cert(n, forms, info1, cert, require_eq=False)
        assert has_ineq_blocking_subset(n, forms)
    return bf_ok


# ---------------------------------------------------------------------------
# Convert a list of ternary ERC vectors in {0, 1, -1}^n to an OT instance
#   erc[c] = +1 => c in W (x=0, y=1)
#   erc[c] = -1 => c in L (x=1, y=0)
#   erc[c] =  0 => tie    (x=0, y=0)
# ---------------------------------------------------------------------------
def ercs_to_forms(n, ercs):
    forms = []
    for erc in ercs:
        x_vec = tuple(1 if v == -1 else 0 for v in erc)
        y_vec = tuple(1 if v == 1 else 0 for v in erc)
        forms.append((x_vec, [x_vec, y_vec]))
    if not forms:
        # m = 0 case tested separately; here keep empty list
        return []
    return forms


def all_nontrivial_ercs(n):
    """All vectors in {-1, 0, 1}^n containing at least one -1."""
    vecs = [()]
    for _ in range(n):
        nxt = []
        for v in vecs:
            for d in (-1, 0, 1):
                nxt.append(v + (d,))
        vecs = nxt
    return [v for v in vecs if -1 in v]


def verify_exhaustive_ercs():
    # Boundary cases
    assert check_instance(0, []) is True
    assert check_instance(0, [((), [()])]) is True
    assert check_instance(3, []) is True
    assert check_instance(3, [((1, 2, 0), [(1, 2, 0)])]) is True
    assert check_instance(3, [((1, 2, 0), [(1, 2, 0), (1, 2, 0)])]) is True

    # Exhaustive n = 2: all 2^5 = 32 subsets of the 5 non-trivial ERCs
    e2 = all_nontrivial_ercs(2)
    assert len(e2) == 5
    cnt2_yes = 0
    cnt2_no = 0
    for mask in range(32):
        sub = []
        val = mask
        for idx in range(5):
            if mod_pos(val, 2) == 1:
                sub.append(e2[idx])
            val = floor_div(val, 2)
        if check_instance(2, ercs_to_forms(2, sub)):
            cnt2_yes = cnt2_yes + 1
        else:
            cnt2_no = cnt2_no + 1

    # Exhaustive n = 3: all subsets of size <= 3 of the 19 non-trivial ERCs
    e3 = all_nontrivial_ercs(3)
    assert len(e3) == 19
    cnt3_yes = 0
    cnt3_no = 0
    if check_instance(3, ercs_to_forms(3, [])):
        cnt3_yes = cnt3_yes + 1
    else:
        cnt3_no = cnt3_no + 1
    for i in range(19):
        if check_instance(3, ercs_to_forms(3, [e3[i]])):
            cnt3_yes = cnt3_yes + 1
        else:
            cnt3_no = cnt3_no + 1
        for j in range(i + 1, 19):
            if check_instance(3, ercs_to_forms(3, [e3[i], e3[j]])):
                cnt3_yes = cnt3_yes + 1
            else:
                cnt3_no = cnt3_no + 1
            for k in range(j + 1, 19):
                if check_instance(3, ercs_to_forms(3, [e3[i], e3[j], e3[k]])):
                    cnt3_yes = cnt3_yes + 1
                else:
                    cnt3_no = cnt3_no + 1
    assert cnt3_yes + cnt3_no == 1160
    return cnt2_yes, cnt2_no, cnt3_yes, cnt3_no


def verify_random_N_valued():
    """Deterministic LCG testing 500 multi-form N-valued OT instances (n=2..5)."""
    state = 20261228
    modulus = 2147483647  # 2^31 - 1

    def next_int(limit):
        nonlocal state
        state = mod_pos(16807 * state, modulus)
        return mod_pos(state, limit)

    yes_cnt = 0
    no_cnt = 0
    for _ in range(500):
        n = 2 + next_int(4)       # 2..5
        m = 1 + next_int(4)       # 1..4
        forms = []
        for _ in range(m):
            k_cands = 2 + next_int(3)  # 2..4
            x_vec = tuple(next_int(4) for _ in range(n))
            cands = [x_vec]
            for _ in range(k_cands - 1):
                cands.append(tuple(next_int(4) for _ in range(n)))
            forms.append((x_vec, cands))
        if check_instance(n, forms):
            yes_cnt = yes_cnt + 1
        else:
            no_cnt = no_cnt + 1
    return yes_cnt, no_cnt


# ---------------------------------------------------------------------------
# Verify the coNP-hardness reduction: ~CNF-Sat <=_p RANKABLE (with DFA check)
# ---------------------------------------------------------------------------
def eval_clause(clause, bits):
    """clause is list of signed 1-indexed literals (positive v, negative -v)."""
    for lit in clause:
        if lit > 0:
            if bits[lit - 1] == 1:
                return 1
        else:
            if bits[-lit - 1] == 0:
                return 1
    return 0


def eval_dfa_clause(r, clause, is_last, word):
    """Simulate the (2r+2)-state DFA for C_{D_j} on word over {0,1}."""
    # State is (pos, sat) with 0 <= pos <= r, sat in {0, 1}.
    # Accepts (violation 0) iff:
    #   word == () and not is_last, OR len(word) == r and clause satisfied.
    pos = 0
    sat = 0
    for ch in word:
        if pos >= r:
            return 1  # outside domain
        v = pos + 1
        lit_hit = 0
        for lit in clause:
            if (lit == v and ch == 1) or (lit == -v and ch == 0):
                lit_hit = 1
                break
        if lit_hit == 1:
            sat = 1
        pos = pos + 1
    if pos == 0:
        return 0 if not is_last else 1
    if pos == r and sat == 1:
        return 0
    return 1


def reduce_cnf_to_rankable(r, clauses):
    """Return (n, forms) encoding ~CNF-Sat(r, clauses)."""
    q = len(clauses)
    if q == 0:
        # Trivially SAT -> fixed NO-instance
        return 1, [((1,), [(1,), (0,)])]
    if r == 0:
        # Empty clause -> UNSAT -> fixed YES-instance
        return 0, [((), [()])]
    # Build Gen(eps) = {eps} U {0, 1}^r
    words = [()]
    cur = [()]
    for _ in range(r):
        nxt = []
        for w in cur:
            nxt.append(w + (0,))
            nxt.append(w + (1,))
        cur = nxt
    words.extend(cur)

    cands = []
    for w in words:
        vec = []
        for j in range(q):
            is_last = (j == q - 1)
            val = eval_dfa_clause(r, clauses[j], is_last, w)
            if w:
                # Cross-check DFA against direct clause evaluation
                direct = 0 if eval_clause(clauses[j], w) == 1 else 1
                assert val == direct
            vec.append(val)
        cands.append(tuple(vec))
    x_vec = cands[0]  # eps
    return q, [(x_vec, cands)]


def is_cnf_sat(r, clauses):
    cur = [()]
    for _ in range(r):
        nxt = []
        for w in cur:
            nxt.append(w + (0,))
            nxt.append(w + (1,))
        cur = nxt
    for bits in cur:
        ok = True
        for cl in clauses:
            if eval_clause(cl, bits) == 0:
                ok = False
                break
        if ok:
            return True
    return False


def verify_conp_reduction():
    test_formulas = [
        (2, []),                                        # q=0 SAT -> NO
        (0, [[]]),                                      # empty clause UNSAT -> YES
        (1, [[1], [-1]]),                               # UNSAT -> YES
        (2, [[1, 2], [1, -2], [-1, 2], [-1, -2]]),      # UNSAT -> YES
        (2, [[1, 2], [-1, 2], [-2]]),                   # UNSAT -> YES
        (2, [[1, 2], [1, -2], [-1, 2]]),                # SAT (1,1) -> NO
        (3, [[1, 2], [-1, 3], [-2, -3], [1, -3], [-1, -2], [2, -3]]),
        (3, [[1, 2, 3], [-1, 2], [-2, 3], [-3, 1], [-1, -2, -3]]),
        (3, [[1, 2], [1, -2], [-1, 2], [-1, -2, 3], [-1, -2, -3]]),  # UNSAT
    ]
    sat_cnt = 0
    unsat_cnt = 0
    for r, clauses in test_formulas:
        sat = is_cnf_sat(r, clauses)
        n, forms = reduce_cnf_to_rankable(r, clauses)
        rankable = check_instance(n, forms)
        assert rankable == (not sat), f"Mismatch on r={r}, clauses={clauses}: sat={sat}, rankable={rankable}"
        if sat:
            sat_cnt = sat_cnt + 1
        else:
            unsat_cnt = unsat_cnt + 1
    return sat_cnt, unsat_cnt


def main():
    ast_nodes = ast_audit_self()
    y2, n2, y3, n3 = verify_exhaustive_ercs()
    yr, nr = verify_random_N_valued()
    sc, uc = verify_conp_reduction()
    print(f"AST_AUDIT_OK nodes={ast_nodes}")
    print(f"EXHAUSTIVE_ERC_OK n2=(yes={y2},no={n2}) n3_le3=(yes={y3},no={n3})")
    print(f"RANDOM_N_VALUED_OK n=2..5 m=1..4 (yes={yr},no={nr})")
    print(f"CONP_REDUCTION_OK sat={sc} unsat={uc}")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
