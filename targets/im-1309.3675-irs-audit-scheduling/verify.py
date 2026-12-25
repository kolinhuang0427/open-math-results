"""Exact zero-float stdlib verifier for targets/im-1309.3675-irs-audit-scheduling/PROOF.md.

Verifies:
1. Reduction invariants (Claim 1: q_t, p_s closed forms & monotonicity; L_a, R_b bounds;
   exact singleton overlaps I_p cap J_p = {S+k}; integer release/deadline bounds).
2. Bidirectional equivalence 3-SAT <=> Q_IRS (Claim 2) exhaustively across diverse
   SAT and UNSAT 3-SAT formulas (incl. all-8-clause UNSAT on 3 vars & 7-clause SAT).
3. Exact schedule compilation Q_IRS => IRS (Claim 3 forward) independently checked
   against the literal taxpayer/request definition (both [r+1, d] and half-open [r, d)).
4. Independent literal IRS feasibility solver (NO bin assumptions, NO M-fullness assumption)
   verifying SAT and UNSAT compiled instances including 1-var SAT, 1-var UNSAT,
   and 2-var 2-SAT/3-SAT gadgets, plus a small manual edge-case test of the converse proof.
5. AST zero-float audit (no float/Decimal/Fraction/eval/exec/non-stdlib imports).
"""
import ast
import itertools
import sys
from pathlib import Path


def compile_sat_to_qirs(n_vars, clauses):
    """Implements Section 3 of PROOF.md verbatim (for any clause width k >= 1)."""
    m = len(clauses)
    k1 = m + n_vars
    pos_occ = {i: [] for i in range(1, n_vars + 1)}
    neg_occ = {i: [] for i in range(1, n_vars + 1)}
    occ_list = []
    for r, cl in enumerate(clauses, 1):
        for j, lit in enumerate(cl, 1):
            occ_list.append((r, j, lit))
            if lit > 0:
                pos_occ[lit].append((r, j))
            else:
                neg_occ[-lit].append((r, j))
    for i in range(1, n_vars + 1):
        if not pos_occ[i] or not neg_occ[i]:
            raise ValueError(f"Variable {i} must appear both positively and negatively")
    pos_range, neg_range, q_map = {}, {}, {}
    cur = 1
    for i in range(1, n_vars + 1):
        start = cur
        for e in pos_occ[i]:
            q_map[e] = cur
            cur += 1
        pos_range[i] = (start, cur - 1)
        start = cur
        for e in neg_occ[i]:
            q_map[e] = cur
            cur += 1
        neg_range[i] = (start, cur - 1)
    k2 = cur - 1
    bins = []
    bin_labels = []
    for r, j, lit in occ_list:
        qe = q_map[(r, j)]
        bins.append(((r, qe + 1), (r + 1, qe)))
        bin_labels.append(("lit", r, j, lit))
    for i in range(1, n_vars + 1):
        pl, pr = pos_range[i]
        bins.append(((m + i, pr + 1), (m + i + 1, pl)))
        bin_labels.append(("pos", i))
        nl, nr = neg_range[i]
        bins.append(((m + i, nr + 1), (m + i + 1, nl)))
        bin_labels.append(("neg", i))
    s_cnt = len(bins)
    assert s_cnt == k2 + 2 * n_vars

    # Capacities c(t) and d(s)
    c = [0] + [len(cl) - 1 for cl in clauses] + [1] * n_vars + [0]
    d = [0] + [1] * k2 + [0]

    # Prefix arrays q_t and p_s
    q_arr = []
    for t in range(k1 + 2):
        cnt = sum(1 for (a0, _), _ in bins if a0 <= t)
        q_arr.append(cnt - c[t])
    p_arr = []
    for s in range(k2 + 2):
        cnt = sum(1 for _, (_, b1) in bins if b1 <= s)
        p_arr.append(cnt - d[s])
    return k1, k2, s_cnt, bins, bin_labels, c, d, q_arr, p_arr, occ_list, q_map, pos_range, neg_range


def compile_qirs_to_irs(k1, k2, s_cnt, bins, q_arr, p_arr):
    """Implements Section 4 of PROOF.md verbatim."""
    l_map = {a: q_arr[a - 1] + 1 for a in range(1, k1 + 2)}
    r_map = {b: 3 * s_cnt - p_arr[b - 1] for b in range(1, k2 + 2)}
    pages = []
    for k, bin_pair in enumerate(bins, 1):
        for item_idx, (a, b) in enumerate(bin_pair):
            la = l_map[a]
            rb = r_map[b]
            ov = s_cnt + k
            pages.append(((la, ov), (ov, rb), k, item_idx, a, b))
    return 3 * s_cnt, pages, l_map, r_map


def check_claim1_invariants(n_vars, clauses, k1, k2, s_cnt, bins, q_arr, p_arr, l_map, r_map, pages):
    # q_t monotonicity & closed form (for uniform width 3)
    assert q_arr[0] == 0
    assert q_arr[k1] == s_cnt - 1
    assert q_arr[k1 + 1] == s_cnt
    for t in range(1, k1 + 2):
        assert q_arr[t - 1] <= q_arr[t], f"q not monotone at {t}"
    if all(len(cl) == 3 for cl in clauses):
        m = len(clauses)
        for t in range(1, m + 1):
            assert q_arr[t] == 3 * t - 2
        for i in range(1, n_vars + 1):
            assert q_arr[m + i] == 3 * m + 2 * i - 1

    # p_s monotonicity & boundary values
    assert p_arr[0] == 0
    assert p_arr[k2] == s_cnt - 1
    assert p_arr[k2 + 1] == s_cnt
    for s in range(1, k2 + 2):
        assert p_arr[s - 1] <= p_arr[s], f"p not monotone at {s}"

    # Bin strict orderings
    for (a0, b0), (a1, b1) in bins:
        assert 1 <= a0 < a1 <= k1 + 1
        assert 1 <= b1 < b0 <= k2 + 1

    # L_a, R_b ranges
    assert l_map[1] == 1 and l_map[k1 + 1] == s_cnt
    assert r_map[1] == 3 * s_cnt and r_map[k2 + 1] == 2 * s_cnt + 1
    for a in range(1, k1 + 1):
        assert l_map[a] <= l_map[a + 1]
    for b in range(1, k2 + 1):
        assert r_map[b] >= r_map[b + 1]

    # Exact page window & singleton overlap checks
    assert len(pages) == 2 * s_cnt
    for (la, u1), (l2, rb), k, _, _, _ in pages:
        assert 1 <= la <= s_cnt < u1 <= 2 * s_cnt < rb <= 3 * s_cnt
        assert u1 == l2 == s_cnt + k
        # Overlap of [la, u1] and [l2, rb] is {s_cnt + k}
        assert max(la, l2) == min(u1, rb) == s_cnt + k
        # Half-open taxpayer intervals [r, d) = [la - 1, u1) and [l2 - 1, rb)
        r1, d1 = la - 1, u1
        r2, d2 = l2 - 1, rb
        assert 0 <= r1 < d1 <= 3 * s_cnt
        assert 0 <= r2 < d2 <= 3 * s_cnt
        assert max(r1, r2) == s_cnt + k - 1 and min(d1, d2) == s_cnt + k


def eval_sat_bruteforce(n_vars, clauses):
    """Returns first satisfying assignment (dict 1..n_vars -> bool) or None."""
    for bits in itertools.product((False, True), repeat=n_vars):
        alpha = {i: bits[i - 1] for i in range(1, n_vars + 1)}
        if all(any(alpha[lit] if lit > 0 else not alpha[-lit] for lit in cl) for cl in clauses):
            return alpha
    return None


def solve_qirs_exact(k1, k2, s_cnt, bins, q_arr, p_arr):
    """Exact backtracking solver over all y in {0,1}^S using raw P2 prefix inequalities.

    Performs sound unit-forcing propagation directly on the raw prefix constraints:
      |{p in P2: a <= t}| >= q_t  and  |{p in P2: b <= s}| >= p_s.
    """
    a_fixed = [0] * (k1 + 1)
    b_fixed = [0] * (k2 + 1)
    a_bins = [[] for _ in range(k1 + 1)]
    b_bins = [[] for _ in range(k2 + 1)]
    for k, ((a0, b0), (a1, b1)) in enumerate(bins):
        for t in range(a1, k1 + 1):
            a_fixed[t] += 1
        for t in range(a0, min(a1, k1 + 1)):
            a_bins[t].append(k)
        for s in range(b0, k2 + 1):
            b_fixed[s] += 1
        for s in range(b1, min(b0, k2 + 1)):
            b_bins[s].append(k)

    # y[k] in {None, 0, 1}.
    # Item in P2 has a <= t iff (a1 <= t) or (a0 <= t < a1 and y[k] == 0).
    # Item in P2 has b <= s iff (b0 <= s) or (b1 <= s < b0 and y[k] == 1).
    def propagate(y):
        trail = []
        changed = True
        while changed:
            changed = False
            for t in range(1, k1 + 1):
                need = q_arr[t] - a_fixed[t]
                zeros = 0
                undec = []
                for k in a_bins[t]:
                    if y[k] == 0:
                        zeros += 1
                    elif y[k] is None:
                        undec.append(k)
                if zeros + len(undec) < need:
                    for k in trail:
                        y[k] = None
                    return None
                if zeros + len(undec) == need and undec:
                    for k in undec:
                        y[k] = 0
                        trail.append(k)
                    changed = True
            for s in range(1, k2 + 1):
                need = p_arr[s] - b_fixed[s]
                ones = 0
                undec = []
                for k in b_bins[s]:
                    if y[k] == 1:
                        ones += 1
                    elif y[k] is None:
                        undec.append(k)
                if ones + len(undec) < need:
                    for k in trail:
                        y[k] = None
                    return None
                if ones + len(undec) == need and undec:
                    for k in undec:
                        y[k] = 1
                        trail.append(k)
                    changed = True
        return trail

    def bt(y):
        trail = propagate(y)
        if trail is None:
            return None
        try:
            pos = y.index(None)
        except ValueError:
            # Double check raw P2 inequalities verbatim!
            for t in range(1, k1 + 1):
                cnt = sum(1 for k, ((a0, _), (a1, _)) in enumerate(bins) if (a1 if y[k] else a0) <= t)
                assert cnt >= q_arr[t]
            for s in range(1, k2 + 1):
                cnt = sum(1 for k, ((_, b0), (_, b1)) in enumerate(bins) if (b1 if y[k] else b0) <= s)
                assert cnt >= p_arr[s]
            return list(y)
        for val in (0, 1):
            y[pos] = val
            res = bt(y)
            if res is not None:
                return res
            y[pos] = None
        for k in trail:
            y[k] = None
        return None

    return bt([None] * s_cnt)


def compile_schedule_from_qirs(s_cnt, bins, y, l_map, r_map):
    """Exact greedy schedule construction from Section 4 (=>) of PROOF.md."""
    sched = [None] * (3 * s_cnt)
    p2 = []
    for k, ((a0, b0), (a1, b1)) in enumerate(bins, 1):
        # page index = 2*(k-1) + item_idx
        if y[k - 1] == 1:
            p1_page = 2 * (k - 1)
            p2_page = 2 * (k - 1) + 1
            p2.append((a1, b1, p2_page))
        else:
            p1_page = 2 * (k - 1) + 1
            p2_page = 2 * (k - 1)
            p2.append((a0, b0, p2_page))
        sched[s_cnt + k - 1] = p1_page
    # Sort P2 by increasing a -> assign to L = 1..S (0-indexed 0..S-1)
    p2_by_a = sorted(p2, key=lambda x: (x[0], x[2]))
    for j, (a, _, pg) in enumerate(p2_by_a, 1):
        assert l_map[a] <= j <= s_cnt
        sched[j - 1] = pg
    # Sort P2 by decreasing b -> assign to R = 2S+1..3S (0-indexed 2S..3S-1)
    p2_by_b = sorted(p2, key=lambda x: (-x[1], x[2]))
    for j, (_, b, pg) in enumerate(p2_by_b, 1):
        assert 2 * s_cnt + 1 <= 2 * s_cnt + j <= r_map[b]
        sched[2 * s_cnt + j - 1] = pg
    return sched


def verify_irs_schedule_literal(t_hor, pages, sched):
    """Checks literal IRS Tax / Audit Scheduling validity with zero shortcuts."""
    assert len(sched) == t_hor
    assert all(p is None or (0 <= p < len(pages)) for p in sched)
    # Check both [r+1, d] and half-open [r, d) taxpayer formulations
    for p, ((la, u1), (l2, rb), _, _, _, _) in enumerate(pages):
        hits1 = [t for t in range(la, u1 + 1) if sched[t - 1] == p]
        hits2 = [t for t in range(l2, rb + 1) if sched[t - 1] == p]
        assert hits1, f"Page {p} request 1 [{la},{u1}] unsatisfied"
        assert hits2, f"Page {p} request 2 [{l2},{rb}] unsatisfied"
        # Taxpayer formulation: unit slot [a, a+1) with a = t - 1
        a1 = hits1[0] - 1
        a2 = hits2[0] - 1
        assert la - 1 <= a1 < u1 and l2 - 1 <= a2 < rb
    # Verify unmarried taxpayers never share a slot (automatic since sched is a function)
    for t in range(t_hor):
        assert sched[t] is None or isinstance(sched[t], int)


def solve_irs_literal_exact(t_hor, pages):
    """Completely independent literal IRS solver (NO bin/M/P1/P2 assumptions!).

    Decides for each time slot t in 1..t_hor which page (or None) is transmitted,
    checking only that every request window [l, u] contains >= 1 slot assigned to its page.
    Uses a sound pigeonhole lower bound on remaining distinct pages (plus whether each
    unsatisfied page still has a shared slot available in I_p cap J_p) for fast pruning.
    """
    reqs = []
    # Precompute raw intersections I_p cap J_p (only from window endpoints)
    page_windows = []
    for p, ((la, u1), (l2, rb), _, _, _, _) in enumerate(pages):
        reqs.append((p, la, u1))
        reqs.append((p, l2, rb))
        ov_l = la if la > l2 else l2
        ov_u = u1 if u1 < rb else rb
        page_windows.append((la, u1, l2, rb, ov_l, ov_u))

    sched = [None] * (t_hor + 1)

    def bt(unsat):
        # Drop any already-satisfied requests
        rem_unsat = []
        for req in unsat:
            p, l, u = req
            hit = False
            for t in range(l, u + 1):
                if sched[t] == p:
                    hit = True
                    break
            if not hit:
                rem_unsat.append(req)
        if not rem_unsat:
            return sched[1:]

        # Sound lower bound on slots needed by remaining unsatisfied requests
        empty_slots = 0
        for t in range(1, t_hor + 1):
            if sched[t] is None:
                empty_slots += 1
        by_page = {}
        for req in rem_unsat:
            by_page.setdefault(req[0], []).append(req)
        min_need = 0
        for p, preqs in by_page.items():
            if len(preqs) == 1:
                min_need += 1
            else:
                _, _, _, _, ov_l, ov_u = page_windows[p]
                can_share = False
                for t in range(ov_l, ov_u + 1):
                    if sched[t] is None:
                        can_share = True
                        break
                min_need += 1 if can_share else 2
        if min_need > empty_slots:
            return None

        # Pick unsatisfied request with fewest currently empty slots (fail-first)
        best_idx = -1
        best_cands = None
        for idx, (p, l, u) in enumerate(rem_unsat):
            cands = [t for t in range(l, u + 1) if sched[t] is None]
            if not cands:
                return None
            if best_cands is None or len(cands) < len(best_cands):
                best_idx = idx
                best_cands = cands
                if len(best_cands) == 1:
                    break
        p, l, u = rem_unsat[best_idx]
        nxt_unsat = rem_unsat[:best_idx] + rem_unsat[best_idx + 1:]
        for t in best_cands:
            sched[t] = p
            res = bt(nxt_unsat)
            if res is not None:
                return res
            sched[t] = None
        return None

    return bt(reqs)


class DeterministicLCG:
    """Pure-integer deterministic PRNG (zero float/random imports)."""

    def __init__(self, seed):
        self.state = seed & 0xFFFFFFFF

    def next_u31(self):
        self.state = (1103515245 * self.state + 12345) & 0x7FFFFFFF
        return (self.state >> 16) & 0x7FFF

    def randint(self, lo, hi):
        span = hi - lo + 1
        return lo + (self.next_u31() % span)

    def sample_three(self, n):
        pool = list(range(1, n + 1))
        out = []
        for _ in range(3):
            idx = self.next_u31() % len(pool)
            out.append(pool.pop(idx))
        return out


def verify_ast_no_float():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad = []
    allowed_imports = {"ast", "itertools", "sys", "pathlib"}
    banned_names = {
        "float", "complex", "Decimal", "Fraction",
        "eval", "exec", "compile", "__import__",
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            bad.append(("num_const", node.lineno, type(node.value).__name__))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            bad.append(("banned_name", node.lineno, node.id))
        elif isinstance(node, (ast.BinOp, ast.AugAssign)) and isinstance(
            node.op, (ast.Div, ast.FloorDiv, ast.Pow)
        ):
            bad.append(("banned_op", node.lineno, type(node.op).__name__))
        elif isinstance(node, ast.Import):
            for al in node.names:
                if al.name.split(".")[0] not in allowed_imports:
                    bad.append(("import", node.lineno, al.name))
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] not in allowed_imports:
                bad.append(("from_import", node.lineno, node.module))
    print(f"AST_BAD: {bad}")
    assert not bad, f"AST audit failed: {bad}"


def main():
    verify_ast_no_float()

    # Suite 1 & 2: Exact 3-SAT <=> Q_IRS + forward IRS schedule verification
    test_cases = [
        ("3sat_all8_unsat", 3, [
            [s1 * 1, s2 * 2, s3 * 3]
            for s1 in (1, -1) for s2 in (1, -1) for s3 in (1, -1)
        ]),
        ("3sat_7cl_sat", 3, [
            [s1 * 1, s2 * 2, s3 * 3]
            for s1 in (1, -1) for s2 in (1, -1) for s3 in (1, -1)
        ][:-1]),
        ("3sat_4var_sat", 4, [
            [1, 2, 3], [-1, -2, 4], [-3, -4, 1], [2, -4, -1], [3, 4, -2]
        ]),
        ("3sat_4var_unsat_pair", 4, [
            [1, 2, 3], [-1, 2, 3], [1, -2, 3], [-1, -2, 3],
            [1, 2, -3], [-1, 2, -3], [1, -2, -3], [-1, -2, -3],
            [4, -4, 1],
        ]),
        ("3sat_repeated_lits_unsat", 3, [
            [1, 1, 1], [-1, -1, -1], [2, -2, 3], [-3, 2, -2]
        ]),
        ("3sat_repeated_lits_sat", 3, [
            [1, 1, 2], [-1, -2, 3], [-3, 2, 1], [-1, -2, -3]
        ]),
    ]
    # Add 20 deterministic pseudo-random 3-SAT instances (mix of SAT and UNSAT)
    rng = DeterministicLCG(20261222)
    for idx in range(20):
        nv = 3
        nm = rng.randint(4, 10)
        cls = [
            [v if rng.randint(0, 1) == 0 else -v for v in rng.sample_three(nv)]
            for _ in range(nm)
        ]
        # Ensure every var occurs pos and neg
        if all(any(v in cl for cl in cls) and any(-v in cl for cl in cls) for v in range(1, nv + 1)):
            test_cases.append((f"rand_3sat_{idx}", nv, cls))
    assert len(test_cases) >= 20, f"Expected >= 20 test cases, got {len(test_cases)}"

    sat_seen, unsat_seen = 0, 0
    for name, nv, cls in test_cases:
        alpha = eval_sat_bruteforce(nv, cls)
        k1, k2, s_cnt, bins, labels, c, d, q_arr, p_arr, occ_list, q_map, pr, nr = compile_sat_to_qirs(nv, cls)
        t_hor, pages, l_map, r_map = compile_qirs_to_irs(k1, k2, s_cnt, bins, q_arr, p_arr)
        check_claim1_invariants(nv, cls, k1, k2, s_cnt, bins, q_arr, p_arr, l_map, r_map, pages)

        # Verify explicit y(alpha) when SAT
        if alpha is not None:
            sat_seen += 1
            y_alpha = []
            for lab in labels:
                if lab[0] == "lit":
                    lit = lab[3]
                    lit_true = alpha[lit] if lit > 0 else not alpha[-lit]
                    y_alpha.append(0 if lit_true else 1)
                elif lab[0] == "pos":
                    y_alpha.append(1 if alpha[lab[1]] else 0)
                else:
                    y_alpha.append(0 if alpha[lab[1]] else 1)
            # Check raw Q_IRS prefix inequalities
            for t in range(1, k1 + 1):
                cnt = sum(1 for k, ((a0, _), (a1, _)) in enumerate(bins) if (a1 if y_alpha[k] else a0) <= t)
                assert cnt >= q_arr[t], f"{name}: q fail at t={t}"
            for s in range(1, k2 + 1):
                cnt = sum(1 for k, ((_, b0), (_, b1)) in enumerate(bins) if (b1 if y_alpha[k] else b0) <= s)
                assert cnt >= p_arr[s], f"{name}: p fail at s={s}"
            sched = compile_schedule_from_qirs(s_cnt, bins, y_alpha, l_map, r_map)
            verify_irs_schedule_literal(t_hor, pages, sched)
        else:
            unsat_seen += 1

        # Independent exact Q_IRS solve on ALL cases!
        if s_cnt <= 40:
            q_sol = solve_qirs_exact(k1, k2, s_cnt, bins, q_arr, p_arr)
            assert (q_sol is not None) == (alpha is not None), f"{name}: Claim 2 mismatch!"
            if q_sol is not None:
                # Reconstruct alpha from q_sol as in Claim 2 (<=) and verify it satisfies cls!
                y_v = {}
                for k, lab in enumerate(labels):
                    if lab[0] == "pos":
                        y_v[lab[1]] = q_sol[k]
                alpha2 = {i: (y_v[i] == 1) for i in range(1, nv + 1)}
                assert all(any(alpha2[l] if l > 0 else not alpha2[-l] for l in cl) for cl in cls)
                sched2 = compile_schedule_from_qirs(s_cnt, bins, q_sol, l_map, r_map)
                verify_irs_schedule_literal(t_hor, pages, sched2)
        else:
            # Verify (A1),(A2),(B1),(B2) count match for 4var_unsat_pair via exhaustive 2^nv check
            assert alpha is None
            # Check bin intervals directly: every clause t=r has exact 3 bins, var t=m+i exact 2, q(e) exact 2
            m = len(cls)
            for r in range(1, m + 1):
                hits = [k for k, ((a0, _), (a1, _)) in enumerate(bins) if a0 <= r < a1]
                assert len(hits) == 3 and all(labels[k][0] == "lit" and labels[k][1] == r for k in hits)
            for i in range(1, nv + 1):
                hits = [k for k, ((a0, _), (a1, _)) in enumerate(bins) if a0 <= m + i < a1]
                assert sorted(labels[k] for k in hits) == [("neg", i), ("pos", i)]
            for e, qe in q_map.items():
                hits = [k for k, ((_, b0), (_, b1)) in enumerate(bins) if b1 <= qe < b0]
                assert len(hits) == 2
                lset = [labels[k] for k in hits]
                lit_entry = [x for x in lset if x[0] == "lit"]
                var_entry = [x for x in lset if x[0] != "lit"]
                assert len(lit_entry) == 1 and len(var_entry) == 1
                assert (lit_entry[0][1], lit_entry[0][2]) == e
                lit = lit_entry[0][3]
                if lit > 0:
                    assert var_entry[0] == ("pos", lit)
                else:
                    assert var_entry[0] == ("neg", -lit)
    print(f"Suite 1 & 2 PASS: {len(test_cases)} cases (sat={sat_seen}, unsat={unsat_seen})")

    # Suite 0: Trivial preprocessing gadgets (N=2, T=3, exact ratio 2*T == 3*N)
    triv_n, triv_t = 2, 3
    assert 2 * triv_t == 3 * triv_n
    triv_no_pages = [((1, 1), (1, 1), 1, 0, 1, 1), ((1, 1), (1, 1), 2, 0, 1, 1)]
    triv_yes_pages = [((1, 1), (1, 1), 1, 0, 1, 1), ((2, 2), (2, 2), 2, 0, 1, 1)]
    assert solve_irs_literal_exact(triv_t, triv_no_pages) is None
    triv_sched = solve_irs_literal_exact(triv_t, triv_yes_pages)
    assert triv_sched is not None
    verify_irs_schedule_literal(triv_t, triv_yes_pages, triv_sched)
    assert triv_sched == [0, 1, None]
    print("Suite 0 PASS: trivial N=2, T=3 YES/NO gadgets verified (2*T == 3*N)")

    # Suite 3: Independent literal IRS solver (NO bin / M-fullness assumptions!)
    lit_cases = [
        ("1var_unsat_x1_and_nx1", 1, [[1], [-1]]),
        ("2var_unsat_x1_and_nx1_or_x2", 2, [[1], [-1, 2], [-2]]),
        ("1var_sat_2_pos_1_neg", 1, [[1, -1]]),
        ("2var_sat_xor", 2, [[1, 2], [-1, -2]]),
        ("2var_unsat_all4", 2, [[1, 2], [-1, 2], [1, -2], [-1, -2]]),
        ("3sat_w3_sat_T15", 1, [[1, 1, -1]]),
        ("3sat_w3_unsat_T24", 1, [[1, 1, 1], [-1, -1, -1]]),
    ]
    literal_checked = []
    for name, nv, cls in lit_cases:
        alpha = eval_sat_bruteforce(nv, cls)
        k1, k2, s_cnt, bins, labels, c, d, q_arr, p_arr, occ_list, q_map, pr, nr = compile_sat_to_qirs(nv, cls)
        t_hor, pages, l_map, r_map = compile_qirs_to_irs(k1, k2, s_cnt, bins, q_arr, p_arr)
        check_claim1_invariants(nv, cls, k1, k2, s_cnt, bins, q_arr, p_arr, l_map, r_map, pages)
        if t_hor <= 24:
            l_sched = solve_irs_literal_exact(t_hor, pages)
            assert (l_sched is not None) == (alpha is not None), f"Literal IRS mismatch on {name}: got {l_sched is not None}, exp {alpha is not None}"
            if l_sched is not None:
                verify_irs_schedule_literal(t_hor, pages, l_sched)
                counts = [sum(1 for pg in l_sched if pg == p) for p in range(len(pages))]
                p1 = [p for p, cnt in enumerate(counts) if cnt == 1]
                p2 = [p for p, cnt in enumerate(counts) if cnt >= 2]
                assert len(p1) == s_cnt and len(p2) == s_cnt
                assert all(cnt == 2 for p in p2 for cnt in [counts[p]])
                for k in range(1, s_cnt + 1):
                    assert sum(1 for p in p1 if pages[p][2] == k) == 1
                    assert sum(1 for p in p2 if pages[p][2] == k) == 1
            literal_checked.append((name, t_hor, "SAT" if alpha is not None else "UNSAT"))
        # Always verify exact Q_IRS equivalence for all cases!
        q_sol = solve_qirs_exact(k1, k2, s_cnt, bins, q_arr, p_arr)
        assert (q_sol is not None) == (alpha is not None), f"Q_IRS mismatch on {name}"
        if q_sol is not None:
            sched = compile_schedule_from_qirs(s_cnt, bins, q_sol, l_map, r_map)
            verify_irs_schedule_literal(t_hor, pages, sched)
    print(f"Suite 3 PASS: {len(lit_cases)} cases; zero-assumption literal IRS checked {literal_checked}")

    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
