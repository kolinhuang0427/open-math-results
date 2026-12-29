"""Exact zero-float, zero-div, zero-bitop verifier for
targets/staworko-0908.0464-completion-optimal-repair-checking/PROOF.md.

Checks:
1. Self AST audit (imports in {'ast', 'itertools', 'sys'}, no float/complex
   constants, no /, //, %, no bitwise operators, no banned builtin names).
2. Lemma 1 (ordering characterization) vs. raw Definition [Completion-optimal]
   (existence of a total priority extension succ' >= succ making I' globally optimal)
   on both 2-FD instances and 3-ary denial-constraint hypergraph instances.
3. Full MCVP -> AMCVP -> (R(A,B,C,D), {A->B, C->D}, I, succ, I') reduction:
   - exhaustive check of all 1-gate (2-input) circuits and the 32 2-gate circuits
     op2(op1(b1, b2), b3),
   - deterministic PRNG batch of 150 diverse monotone circuits (3–8 gates,
     unrestricted depth, including duplicate wire inputs, dead-end gates,
     and non-topologically-ordered gate IDs),
   - exact verification of integer tag encoding (disjoint IDs, no duplicates),
     I' in Rep(I, F), succ is a valid height-2 transitive strict partial order
     on neighboring pairs only, zero double-matches (y.A == x.A and y.C == x.C),
     monotone greedy characterization (Lemma 1) == val_C(g*), AND raw
     total-extension definition == val_C(g*) on small reduced instances.
4. Proposition 2 (single FD LOGSPACE characterization) across 100 instances,
   including repaired Lemma 1 ordering witness verification via
   check_lemma1_order_witness (and the 4-tuple regression succ = {(y2,x2),(x2,y1)}),
   plus exact verification of Remark B (4-tuple counterexample to prop:collapse(iii)
   in arXiv:0908.0464).
5. Remark A (total priority LOGSPACE characterization) across 100 2-FD instances.
"""

import ast
import itertools
import sys


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "itertools", "sys"}
    banned_names = {"float", "complex", "eval", "exec", "__import__", "pow", "divmod"}
    banned_binops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.BitOr,
        ast.BitAnd,
        ast.BitXor,
        ast.LShift,
        ast.RShift,
    )
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("Disallowed import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Disallowed ImportFrom at line " + str(node.lineno))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError("Banned name " + node.id + " at line " + str(node.lineno))
        elif isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise AssertionError("Float/complex constant at line " + str(node.lineno))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned_binops):
            raise AssertionError("Banned BinOp at line " + str(node.lineno))
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, banned_binops):
            raise AssertionError("Banned AugAssign at line " + str(node.lineno))
        elif isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Invert):
            raise AssertionError("Banned Invert at line " + str(node.lineno))


# --- Pure integer PRNG (LCG without %, using subtraction wrap) ---
MOD_M = 2147483647
MUL_A = 16807


def lcg_step(state):
    prod = state * MUL_A
    # Exact remainder mod 2147483647 using repeated subtraction of multiples via binary doubling
    while True:
        cur = MOD_M
        while cur + cur <= prod:
            cur = cur + cur
        if prod >= MOD_M:
            prod = prod - cur
        else:
            break
    if prod == 0:
        prod = 1
    return prod


def rand_below(state, bound):
    state = lcg_step(state)
    rem = state
    while rem >= bound:
        cur = bound
        while cur + cur <= rem:
            cur = cur + cur
        rem = rem - cur
    return state, rem


# --- General denial-constraint hypergraph utilities ---
def is_consistent(subset, conflicts):
    sset = set(subset)
    for conf in conflicts:
        if all(x in sset for x in conf):
            return False
    return True


def is_repair(I, I_prime, conflicts):
    if not set(I_prime).issubset(set(I)):
        return False
    if not is_consistent(I_prime, conflicts):
        return False
    for y in I:
        if y not in I_prime:
            if is_consistent(list(I_prime) + [y], conflicts):
                return False
    return True


def neighbor_pairs(I, conflicts):
    pairs = set()
    for conf in conflicts:
        cl = list(conf)
        for a in range(len(cl)):
            for b in range(a + 1, len(cl)):
                u, v = cl[a], cl[b]
                if u != v:
                    if u < v:
                        pairs.add((u, v))
                    else:
                        pairs.add((v, u))
    return sorted(pairs)


def is_acyclic(nodes, edges):
    adj = {}
    indeg = {}
    for u in nodes:
        adj[u] = []
        indeg[u] = 0
    for u, v in edges:
        adj[u].append(v)
        indeg[v] = indeg[v] + 1
    queue = [u for u in nodes if indeg[u] == 0]
    seen = 0
    idx = 0
    while idx < len(queue):
        u = queue[idx]
        idx = idx + 1
        seen = seen + 1
        for w in adj[u]:
            indeg[w] = indeg[w] - 1
            if indeg[w] == 0:
                queue.append(w)
    return seen == len(nodes)


def is_valid_priority(I, conflicts, succ):
    np_set = set()
    for u, v in neighbor_pairs(I, conflicts):
        np_set.add((u, v))
        np_set.add((v, u))
    for u, v in succ:
        if (u, v) not in np_set:
            return False
    return is_acyclic(I, succ)


def is_transitive(edges):
    eset = set(edges)
    for u, v in edges:
        for w, z in edges:
            if v == w and (u, z) not in eset:
                return False
    return True


def is_globally_optimal(I, I_prime, conflicts, succ):
    ip = set(I_prime)
    rem = [y for y in I if y not in ip]
    ip_list = list(I_prime)
    succ_set = set(succ)
    # Enumerate all nonempty X subseteq I_prime and Y subseteq I \ I_prime
    for rx in range(1, len(ip_list) + 1):
        for X in itertools.combinations(ip_list, rx):
            xset = set(X)
            base = [t for t in ip_list if t not in xset]
            for ry in range(1, len(rem) + 1):
                for Y in itertools.combinations(rem, ry):
                    dom = True
                    for x in X:
                        if not any((y, x) in succ_set for y in Y):
                            dom = False
                            break
                    if dom and is_consistent(base + list(Y), conflicts):
                        return False
    return True


def is_completion_optimal_raw(I, I_prime, conflicts, succ):
    """Exact raw definition: exists total acyclic extension succ' >= succ with I' in GRep(I, F, succ')."""
    if not is_repair(I, I_prime, conflicts):
        return False
    succ_set = set(succ)
    undecided = []
    for u, v in neighbor_pairs(I, conflicts):
        if (u, v) not in succ_set and (v, u) not in succ_set:
            undecided.append((u, v))
    for bits in itertools.product((0, 1), repeat=len(undecided)):
        ext = list(succ)
        for idx in range(len(undecided)):
            u, v = undecided[idx]
            if bits[idx] == 0:
                ext.append((u, v))
            else:
                ext.append((v, u))
        if is_acyclic(I, ext):
            if is_globally_optimal(I, I_prime, conflicts, ext):
                return True
    return False


def is_completion_optimal_lemma1(I, I_prime, conflicts, succ):
    """Monotone greedy closure implementing Lemma 1 conditions (1) and (2)."""
    ip = set(I_prime)
    preds = {t: [] for t in I}
    for u, v in succ:
        preds[v].append(u)
    removed = set()
    J = []
    while True:
        progress = False
        for t in I:
            if t in removed:
                continue
            blocked = False
            for p in preds[t]:
                if p not in removed:
                    blocked = True
                    break
            if blocked:
                continue
            if t in ip:
                removed.add(t)
                J.append(t)
                progress = True
            else:
                if not is_consistent(J + [t], conflicts):
                    removed.add(t)
                    progress = True
        if not progress:
            break
    return len(removed) == len(I) and set(J) == ip


def check_lemma1_order_witness(I, I_prime, conflicts, succ, order):
    ip = set(I_prime)
    if len(order) != len(I) or set(order) != set(I):
        return False
    pos = {}
    for idx in range(len(order)):
        pos[order[idx]] = idx
    for u, v in succ:
        if pos[u] >= pos[v]:
            return False
    for idx in range(len(order)):
        e = order[idx]
        if e not in ip:
            earlier_ip = set(order[j] for j in range(idx) if order[j] in ip)
            found = False
            for conf in conflicts:
                if e in conf:
                    ok = True
                    for x in conf:
                        if x != e and x not in earlier_ip:
                            ok = False
                            break
                    if ok:
                        found = True
                        break
            if not found:
                return False
    return True


def is_completion_optimal_total_logspace(I, I_prime, conflicts, succ):
    """Remark A characterization for total priorities."""
    if not is_repair(I, I_prime, conflicts):
        return False
    ip = set(I_prime)
    succ_set = set(succ)
    for y in I:
        if y not in ip:
            found = False
            for conf in conflicts:
                if y in conf:
                    ok = True
                    for x in conf:
                        if x != y:
                            if x not in ip or (x, y) not in succ_set:
                                ok = False
                                break
                    if ok:
                        found = True
                        break
            if not found:
                return False
    return True


def is_completion_optimal_1fd_prop2(I, I_prime, succ):
    """Proposition 2 characterization for 1 FD A -> B on tuples (id, A, B, ...)."""
    # Group by A
    clusters = {}
    for t in I:
        a = t[1]
        clusters.setdefault(a, []).append(t)
    ip = set(I_prime)
    succ_set = set(succ)
    for a, grp in clusters.items():
        da = [t for t in grp if t in ip]
        out_da = [t for t in grp if t not in ip]
        if len(da) == 0:
            return False
        bvals = set(t[2] for t in da)
        if len(bvals) != 1:
            return False
        b0 = next(iter(bvals))
        for t in grp:
            if t[2] == b0 and t not in ip:
                return False
        ok = False
        for x in da:
            if all((y, x) not in succ_set for y in out_da):
                ok = True
                break
        if not ok:
            return False
    return True


def build_prop2_order_witness(I, I_prime, succ):
    """Build the repaired Proposition 2 (<=) Lemma 1 ordering:
    place one succ-undominated x_a in D_a per nonempty A-cluster first, then
    place all remaining tuples of I \\ {x_a} in a topological order of succ.
    """
    clusters = {}
    for t in I:
        clusters.setdefault(t[1], []).append(t)
    ip = set(I_prime)
    succ_set = set(succ)
    chosen = []
    for a in sorted(clusters.keys()):
        grp = clusters[a]
        da = [t for t in grp if t in ip]
        out_da = [t for t in grp if t not in ip]
        picked = None
        for x in da:
            if all((y, x) not in succ_set for y in out_da):
                picked = x
                break
        assert picked is not None
        chosen.append(picked)
    chosen_set = set(chosen)
    rem = [t for t in I if t not in chosen_set]
    adj = {u: [] for u in rem}
    indeg = {u: 0 for u in rem}
    for u, v in succ:
        if u not in chosen_set and v not in chosen_set:
            adj[u].append(v)
            indeg[v] = indeg[v] + 1
    queue = [u for u in rem if indeg[u] == 0]
    idx = 0
    while idx < len(queue):
        u = queue[idx]
        idx = idx + 1
        for w in adj[u]:
            indeg[w] = indeg[w] - 1
            if indeg[w] == 0:
                queue.append(w)
    assert len(queue) == len(rem)
    return chosen + queue


# --- Reduction MCVP -> AMCVP -> (R(A,B,C,D), {A->B, C->D}, I, succ, I') ---
def eval_mcvp(inputs, gates, out_gate):
    """Evaluate monotone circuit with arbitrary acyclic gate ordering."""
    val = {}
    for i, b in inputs.items():
        val[("IN", i)] = b
    changed = True
    while changed:
        changed = False
        for u, (op, p, q) in gates.items():
            key = ("G", u)
            if key not in val and p in val and q in val:
                if op == "AND":
                    val[key] = 1 if (val[p] == 1 and val[q] == 1) else 0
                else:
                    val[key] = 1 if (val[p] == 1 or val[q] == 1) else 0
                changed = True
    if ("G", out_gate) not in val:
        raise AssertionError("Cycle in circuit")
    return val[("G", out_gate)] == 1


def to_amcvp(inputs, gates, out_gate):
    """Exact Step 1 conversion from PROOF.md Section 4."""
    k = len(inputs)
    and_ins = {}
    or_ins = {}
    for i in inputs:
        and_ins[i] = [("IN", i)]
    for u, (op, p, q) in gates.items():
        ua = k + u
        uo = u
        if op == "AND":
            ps = ("IN", p[1]) if p[0] == "IN" else ("OR", p[1])
            qs = ("IN", q[1]) if q[0] == "IN" else ("OR", q[1])
            and_ins[ua] = [ps, qs]
            or_ins[uo] = [ua]
        else:
            pa = p[1] if p[0] == "IN" else k + p[1]
            qa = q[1] if q[0] == "IN" else k + q[1]
            or_ins[uo] = [pa, qa]
            and_ins[ua] = [("OR", uo)]
    g_out = k + out_gate
    return and_ins, or_ins, g_out


def eval_amcvp(inputs, and_ins, or_ins, g_out):
    val_a = {}
    val_o = {}
    changed = True
    while changed:
        changed = False
        for g, ins in and_ins.items():
            if g not in val_a:
                ready = True
                res = 1
                for src in ins:
                    if src[0] == "IN":
                        v = inputs[src[1]]
                    elif src[0] == "OR":
                        if src[1] not in val_o:
                            ready = False
                            break
                        v = val_o[src[1]]
                    else:
                        raise AssertionError("Unexpected AMCVP input: " + repr(src))
                    if v == 0:
                        res = 0
                if ready:
                    val_a[g] = res
                    changed = True
        for v, ins in or_ins.items():
            if v not in val_o:
                ready = True
                res = 0
                for a in ins:
                    if a not in val_a:
                        ready = False
                        break
                    if val_a[a] == 1:
                        res = 1
                if ready:
                    val_o[v] = res
                    changed = True
    assert g_out in val_a
    return val_a[g_out] == 1


def reduce_amcvp_to_2fd(inputs, and_ins, or_ins, g_out):
    """Exact integer-encoded Step 2 reduction from PROOF.md Section 4."""
    def a_in(i):
        return 6 * i

    def a_src(i):
        return 6 * i + 1

    def a_and(g):
        return 6 * g + 2

    def a_or(v):
        return 6 * v + 3

    CLN = 4
    FALL = 5

    out_and = {g: [] for g in and_ins}
    for v, ins in or_ins.items():
        seen = set()
        for g in ins:
            if g not in seen:
                seen.add(g)
                out_and[g].append(a_or(v))
    out_and[g_out].append(CLN)

    # Emit tuples as lists first to verify zero duplicate emission!
    ip_list = []
    for i in sorted(inputs.keys()):
        if inputs[i] == 1:
            ip_list.append((a_src(i), 0, a_in(i), 0))
    for g in sorted(and_ins.keys()):
        for tag in out_and[g]:
            ip_list.append((a_and(g), 0, tag, 0))
    ip_list.append((CLN, 0, FALL, 0))

    del_list = []
    for g in sorted(and_ins.keys()):
        seen_or = set()
        seen_in = set()
        has_false = False
        for src in and_ins[g]:
            if isinstance(src, tuple) and src[0] == "IN":
                i = src[1]
                if inputs[i] == 1:
                    if i not in seen_in:
                        seen_in.add(i)
                        del_list.append((a_and(g), 1, a_in(i), 1))
                else:
                    has_false = True
            else:
                v = src[1] if isinstance(src, tuple) else src
                if v not in seen_or:
                    seen_or.add(v)
                    del_list.append((a_and(g), 1, a_or(v), 1))
        if has_false:
            del_list.append((a_and(g), 1, FALL, 1))
    del_list.append((CLN, 1, CLN, 1))

    # Zero duplicate emissions check
    assert len(ip_list) == len(set(ip_list)), "Duplicate kept tuple emitted"
    assert len(del_list) == len(set(del_list)), "Duplicate deleted tuple emitted"
    assert len(set(ip_list).intersection(set(del_list))) == 0

    I = ip_list + del_list
    conflicts = []
    for a_idx in range(len(I)):
        t1 = I[a_idx]
        for b_idx in range(a_idx + 1, len(I)):
            t2 = I[b_idx]
            if (t1[0] == t2[0] and t1[1] != t2[1]) or (t1[2] == t2[2] and t1[3] != t2[3]):
                conflicts.append((t1, t2))

    succ = []
    for y in del_list:
        for x in ip_list:
            if y[0] == x[0]:
                # Disjointness of A-matches and C-matches (Lemma 3(3))
                assert y[2] != x[2], "Double match on A and C"
                succ.append((y, x))

    return I, ip_list, del_list, conflicts, succ


def verify_test1_lemma1():
    state = 1234567
    checked = 0
    yes_cnt = 0
    no_cnt = 0
    # 1a: 40 random 2-FD instances on R(A, B, C, D)
    for _ in range(40):
        state, n = rand_below(state, 3)
        n = n + 4  # 4..6 tuples
        I = []
        used = set()
        while len(I) < n:
            state, a = rand_below(state, 3)
            state, b = rand_below(state, 2)
            state, c = rand_below(state, 3)
            state, d = rand_below(state, 2)
            t = (a, b, c, d)
            if t not in used:
                used.add(t)
                I.append(t)
        I.sort()
        conflicts = []
        for i in range(len(I)):
            for j in range(i + 1, len(I)):
                if (I[i][0] == I[j][0] and I[i][1] != I[j][1]) or (
                    I[i][2] == I[j][2] and I[i][3] != I[j][3]
                ):
                    conflicts.append((I[i], I[j]))
        np = neighbor_pairs(I, conflicts)
        # build a random acyclic priority (respect random permutation)
        perm = list(I)
        for i in range(len(perm) - 1, 0, -1):
            state, j = rand_below(state, i + 1)
            perm[i], perm[j] = perm[j], perm[i]
        pos = {perm[i]: i for i in range(len(perm))}
        succ = []
        for u, v in np:
            state, r = rand_below(state, 3)
            if r == 0:
                if pos[u] < pos[v]:
                    succ.append((u, v))
                else:
                    succ.append((v, u))
        assert is_valid_priority(I, conflicts, succ)
        # test all repairs
        repairs = []
        for mask in itertools.product((0, 1), repeat=len(I)):
            sub = [I[i] for i in range(len(I)) if mask[i] == 1]
            if is_repair(I, sub, conflicts):
                repairs.append(sub)
        for rep in repairs:
            r_raw = is_completion_optimal_raw(I, rep, conflicts, succ)
            r_lem = is_completion_optimal_lemma1(I, rep, conflicts, succ)
            assert r_raw == r_lem, "Lemma 1 mismatch on 2-FD instance"
            checked = checked + 1
            if r_raw:
                yes_cnt = yes_cnt + 1
            else:
                no_cnt = no_cnt + 1

    # 1b: 25 random 3-ary denial-constraint hypergraph instances (5 nodes)
    for _ in range(25):
        I = [0, 1, 2, 3, 4]
        all_triples = list(itertools.combinations(I, 3))
        conflicts = []
        for tr in all_triples:
            state, r = rand_below(state, 4)
            if r == 0:
                conflicts.append(tr)
        if len(conflicts) == 0:
            conflicts.append((0, 1, 2))
        np = neighbor_pairs(I, conflicts)
        perm = list(I)
        for i in range(len(perm) - 1, 0, -1):
            state, j = rand_below(state, i + 1)
            perm[i], perm[j] = perm[j], perm[i]
        pos = {perm[i]: i for i in range(len(perm))}
        succ = []
        for u, v in np:
            state, r = rand_below(state, 3)
            if r == 0:
                if pos[u] < pos[v]:
                    succ.append((u, v))
                else:
                    succ.append((v, u))
        for mask in itertools.product((0, 1), repeat=len(I)):
            sub = [I[i] for i in range(len(I)) if mask[i] == 1]
            if is_repair(I, sub, conflicts):
                r_raw = is_completion_optimal_raw(I, sub, conflicts, succ)
                r_lem = is_completion_optimal_lemma1(I, sub, conflicts, succ)
                assert r_raw == r_lem, "Lemma 1 mismatch on 3-ary hypergraph"
                checked = checked + 1
                if r_raw:
                    yes_cnt = yes_cnt + 1
                else:
                    no_cnt = no_cnt + 1
    print("TEST1_LEMMA1_PASSED pairs=" + str(checked) + " yes=" + str(yes_cnt) + " no=" + str(no_cnt))


def verify_test2_reduction():
    checked = 0
    raw_checked = 0
    tcnt = 0
    fcnt = 0

    # 2a: Exhaustive 1-gate (2-input) circuits with both ops and all input assignments
    for op in ("AND", "OR"):
        for b1, b2 in itertools.product((0, 1), repeat=2):
            inputs = {1: b1, 2: b2}
            gates = {1: (op, ("IN", 1), ("IN", 2))}
            out_gate = 1
            exp = eval_mcvp(inputs, gates, out_gate)
            and_ins, or_ins, g_out = to_amcvp(inputs, gates, out_gate)
            assert eval_amcvp(inputs, and_ins, or_ins, g_out) == exp
            I, ip, dl, conf, succ = reduce_amcvp_to_2fd(inputs, and_ins, or_ins, g_out)
            assert is_repair(I, ip, conf)
            assert is_valid_priority(I, conf, succ)
            assert is_transitive(succ)
            got_lem = is_completion_optimal_lemma1(I, ip, conf, succ)
            assert got_lem == exp
            got_raw = is_completion_optimal_raw(I, ip, conf, succ)
            assert got_raw == exp
            raw_checked = raw_checked + 1
            checked = checked + 1
            if exp:
                tcnt = tcnt + 1
            else:
                fcnt = fcnt + 1

    # 2b: Exhaustive 2-gate circuits (output gate combines input/gate1)
    for op1 in ("AND", "OR"):
        for op2 in ("AND", "OR"):
            for b1, b2, b3 in itertools.product((0, 1), repeat=3):
                inputs = {1: b1, 2: b2, 3: b3}
                gates = {
                    1: (op1, ("IN", 1), ("IN", 2)),
                    2: (op2, ("G", 1), ("IN", 3)),
                }
                exp = eval_mcvp(inputs, gates, 2)
                and_ins, or_ins, g_out = to_amcvp(inputs, gates, 2)
                assert eval_amcvp(inputs, and_ins, or_ins, g_out) == exp
                I, ip, dl, conf, succ = reduce_amcvp_to_2fd(inputs, and_ins, or_ins, g_out)
                assert is_repair(I, ip, conf)
                assert is_valid_priority(I, conf, succ)
                assert is_transitive(succ)
                got_lem = is_completion_optimal_lemma1(I, ip, conf, succ)
                assert got_lem == exp
                checked = checked + 1
                if len(I) <= 12:
                    got_raw = is_completion_optimal_raw(I, ip, conf, succ)
                    assert got_raw == exp
                    raw_checked = raw_checked + 1
                if exp:
                    tcnt = tcnt + 1
                else:
                    fcnt = fcnt + 1

    # 2c: Special edge-case circuits (self-duplicate inputs, dead-end gates, non-topo numbering)
    edge_cases = [
        # Duplicate input to same AND and OR gates (k = 1, m = 1)
        ({1: 0}, {1: ("AND", ("IN", 1), ("IN", 1))}, 1),
        ({1: 1}, {1: ("AND", ("IN", 1), ("IN", 1))}, 1),
        ({1: 0}, {1: ("OR", ("IN", 1), ("IN", 1))}, 1),
        ({1: 1}, {1: ("OR", ("IN", 1), ("IN", 1))}, 1),
        # Non-topological IDs (gate 1 depends on gate 2 and gate 3)
        (
            {1: 1, 2: 0, 3: 1},
            {
                1: ("AND", ("G", 2), ("G", 3)),
                2: ("OR", ("IN", 1), ("IN", 2)),
                3: ("OR", ("IN", 2), ("IN", 3)),
            },
            1,
        ),
        (
            {1: 0, 2: 0, 3: 1},
            {
                1: ("AND", ("G", 2), ("G", 3)),
                2: ("OR", ("IN", 1), ("IN", 2)),
                3: ("OR", ("IN", 2), ("IN", 3)),
            },
            1,
        ),
        # Dead-end FALSE and TRUE gates feeding nothing
        (
            {1: 0, 2: 1},
            {
                1: ("AND", ("IN", 1), ("IN", 2)),
                2: ("OR", ("IN", 1), ("IN", 1)),
                3: ("AND", ("IN", 2), ("IN", 2)),
            },
            3,
        ),
        (
            {1: 0, 2: 1},
            {
                1: ("AND", ("IN", 1), ("IN", 2)),
                2: ("OR", ("G", 1), ("IN", 1)),
                3: ("AND", ("IN", 2), ("G", 2)),
            },
            3,
        ),
    ]
    for inputs, gates, out_gate in edge_cases:
        exp = eval_mcvp(inputs, gates, out_gate)
        and_ins, or_ins, g_out = to_amcvp(inputs, gates, out_gate)
        assert eval_amcvp(inputs, and_ins, or_ins, g_out) == exp
        I, ip, dl, conf, succ = reduce_amcvp_to_2fd(inputs, and_ins, or_ins, g_out)
        assert is_repair(I, ip, conf)
        assert is_valid_priority(I, conf, succ)
        assert is_transitive(succ)
        assert is_completion_optimal_lemma1(I, ip, conf, succ) == exp
        checked = checked + 1
        if exp:
            tcnt = tcnt + 1
        else:
            fcnt = fcnt + 1

    # 2d: 150 deterministic random monotone circuits (with up to 5 inputs, 8 gates)
    state = 9876543
    for _ in range(150):
        state, k = rand_below(state, 4)
        k = k + 2  # 2..5 inputs
        inputs = {}
        for i in range(1, k + 1):
            state, b = rand_below(state, 2)
            inputs[i] = b
        state, m = rand_below(state, 6)
        m = m + 3  # 3..8 gates
        # Build acyclic circuit using internal topo order, then permute gate IDs!
        perm_ids = list(range(1, m + 1))
        for i in range(len(perm_ids) - 1, 0, -1):
            state, j = rand_below(state, i + 1)
            perm_ids[i], perm_ids[j] = perm_ids[j], perm_ids[i]
        avail = [("IN", i) for i in range(1, k + 1)]
        gates = {}
        for idx in range(m):
            gid = perm_ids[idx]
            state, op_bit = rand_below(state, 2)
            op = "AND" if op_bit == 0 else "OR"
            state, p_idx = rand_below(state, len(avail))
            state, q_idx = rand_below(state, len(avail))
            gates[gid] = (op, avail[p_idx], avail[q_idx])
            avail.append(("G", gid))
        out_gate = perm_ids[m - 1]
        exp = eval_mcvp(inputs, gates, out_gate)
        and_ins, or_ins, g_out = to_amcvp(inputs, gates, out_gate)
        assert eval_amcvp(inputs, and_ins, or_ins, g_out) == exp
        I, ip, dl, conf, succ = reduce_amcvp_to_2fd(inputs, and_ins, or_ins, g_out)
        assert is_repair(I, ip, conf)
        assert is_valid_priority(I, conf, succ)
        assert is_transitive(succ)
        # Verify every succ edge goes strictly from I \ I' to I'
        ip_set = set(ip)
        for y, x in succ:
            assert (y not in ip_set) and (x in ip_set)
        assert is_completion_optimal_lemma1(I, ip, conf, succ) == exp
        checked = checked + 1
        if exp:
            tcnt = tcnt + 1
        else:
            fcnt = fcnt + 1

    print(
        "TEST2_REDUCTION_PASSED circuits="
        + str(checked)
        + " raw_ext_checked="
        + str(raw_checked)
        + " true="
        + str(tcnt)
        + " false="
        + str(fcnt)
    )


def verify_test3_prop2_and_remark_b():
    # Remark B: 4-tuple counterexample to arXiv:0908.0464 prop:collapse(iii)
    x1 = (1, 0, 0, 0)
    x2 = (2, 0, 0, 1)
    y1 = (3, 0, 1, 0)
    y2 = (4, 0, 2, 0)
    I = [x1, x2, y1, y2]
    conflicts = []
    for i in range(len(I)):
        for j in range(i + 1, len(I)):
            if I[i][1] == I[j][1] and I[i][2] != I[j][2]:
                conflicts.append((I[i], I[j]))
    succ = [(y1, x1), (y2, x2)]
    I_prime = [x1, x2]
    assert is_repair(I, I_prime, conflicts)
    assert is_valid_priority(I, conflicts, succ)
    assert is_globally_optimal(I, I_prime, conflicts, succ)
    assert not is_completion_optimal_raw(I, I_prime, conflicts, succ)
    assert not is_completion_optimal_1fd_prop2(I, I_prime, succ)

    # Regression for Proposition 2 (<=) ordering construction (B1):
    # succ = {(y2, x2), (x2, y1)}; unique valid x_0 is x1, and x2 must precede y1.
    succ_reg = [(y2, x2), (x2, y1)]
    assert is_valid_priority(I, conflicts, succ_reg)
    assert is_completion_optimal_raw(I, I_prime, conflicts, succ_reg)
    assert is_completion_optimal_1fd_prop2(I, I_prime, succ_reg)
    reg_order = build_prop2_order_witness(I, I_prime, succ_reg)
    assert check_lemma1_order_witness(I, I_prime, conflicts, succ_reg, reg_order)

    # Proposition 2: 100 random 1-FD instances (also verifying repaired ordering witness)
    state = 424242
    checked = 0
    witnesses = 1
    for _ in range(100):
        state, n = rand_below(state, 3)
        n = n + 4  # 4..6 tuples
        I = []
        for idx in range(n):
            state, a = rand_below(state, 2)
            state, b = rand_below(state, 3)
            I.append((idx, a, b))
        conflicts = []
        for i in range(len(I)):
            for j in range(i + 1, len(I)):
                if I[i][1] == I[j][1] and I[i][2] != I[j][2]:
                    conflicts.append((I[i], I[j]))
        np = neighbor_pairs(I, conflicts)
        perm = list(I)
        for i in range(len(perm) - 1, 0, -1):
            state, j = rand_below(state, i + 1)
            perm[i], perm[j] = perm[j], perm[i]
        pos = {perm[i]: i for i in range(len(perm))}
        succ = []
        for u, v in np:
            state, r = rand_below(state, 2)
            if r == 0:
                if pos[u] < pos[v]:
                    succ.append((u, v))
                else:
                    succ.append((v, u))
        for mask in itertools.product((0, 1), repeat=len(I)):
            sub = [I[i] for i in range(len(I)) if mask[i] == 1]
            if is_repair(I, sub, conflicts):
                r_raw = is_completion_optimal_raw(I, sub, conflicts, succ)
                r_p2 = is_completion_optimal_1fd_prop2(I, sub, succ)
                assert r_raw == r_p2, "Prop 2 mismatch"
                if r_p2:
                    order = build_prop2_order_witness(I, sub, succ)
                    assert check_lemma1_order_witness(I, sub, conflicts, succ, order)
                    witnesses = witnesses + 1
                checked = checked + 1
    print("TEST3_PROP2_AND_REMARK_B_PASSED pairs=" + str(checked) + " witnesses=" + str(witnesses))


def verify_test4_remark_a():
    state = 777777
    checked = 0
    for _ in range(100):
        state, n = rand_below(state, 3)
        n = n + 4
        I = []
        used = set()
        while len(I) < n:
            state, a = rand_below(state, 3)
            state, b = rand_below(state, 2)
            state, c = rand_below(state, 3)
            state, d = rand_below(state, 2)
            t = (a, b, c, d)
            if t not in used:
                used.add(t)
                I.append(t)
        conflicts = []
        for i in range(len(I)):
            for j in range(i + 1, len(I)):
                if (I[i][0] == I[j][0] and I[i][1] != I[j][1]) or (
                    I[i][2] == I[j][2] and I[i][3] != I[j][3]
                ):
                    conflicts.append((I[i], I[j]))
        np = neighbor_pairs(I, conflicts)
        perm = list(I)
        for i in range(len(perm) - 1, 0, -1):
            state, j = rand_below(state, i + 1)
            perm[i], perm[j] = perm[j], perm[i]
        pos = {perm[i]: i for i in range(len(perm))}
        succ = []
        for u, v in np:
            if pos[u] < pos[v]:
                succ.append((u, v))
            else:
                succ.append((v, u))
        for mask in itertools.product((0, 1), repeat=len(I)):
            sub = [I[i] for i in range(len(I)) if mask[i] == 1]
            if is_repair(I, sub, conflicts):
                r_raw = is_completion_optimal_raw(I, sub, conflicts, succ)
                r_tot = is_completion_optimal_total_logspace(I, sub, conflicts, succ)
                assert r_raw == r_tot, "Remark A mismatch"
                checked = checked + 1
    print("TEST4_REMARK_A_PASSED pairs=" + str(checked))


def main():
    ast_audit(__file__)
    print("AST_AUDIT_PASSED")
    verify_test1_lemma1()
    verify_test2_reduction()
    verify_test3_prop2_and_remark_b()
    verify_test4_remark_a()
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
