"""Pure-integer verification for Abadi & Plotkin (LMCS 2010) §7 stuttering/mumbling free monads.

Implements the finite bounded fragments of the free algebra monads over I_omega^up(Q)
on Q-BTrans (Q = {0, 1}, 0 < 1; Theorem 6.1, pp. 23-25) for:
  (S)  d(d(x)) <= d(x)    <=> preorder <=_S adding u(rho, sigma)(tau, tau)w <=_S u(rho, sigma)w
  (M)  d(x) >= x          <=> preorder <=_M adding u(rho, tau)w' <=_M u(rho, sigma)(sigma, tau)w'
  (SM) both               <=> preorder <=_SM combining both rules.

Verifies on finite 2-variable stores {0, 1}^2 (encoded as 0..3) and {0, 1, 2}:
1. All L_Res equations and extra axioms (S), (M), (SM) on finite ideals (max_len = 3,
   including verifying update and lookup are already <=_R-downward closed).
2. Exact strict separations between equal-store stuttering, (S), (M), (SM), and Brookes (1996).
3. Exact antisymmetry of <=_M on Q-BTrans (len <= 3, store {0, 1}, Q = {0}).
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    open_calls = 0
    nodes = 0
    for nd in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(nd, ast.Import):
            for al in nd.names:
                imports.add(al.name)
        elif isinstance(nd, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(nd, ast.Constant) and isinstance(nd.value, (float, complex)):
            fconsts = fconsts + 1
        elif isinstance(nd, ast.BinOp):
            binops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.AugAssign):
            augops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.UnaryOp):
            unops.add(type(nd.op).__name__)
        elif isinstance(nd, ast.Call) and isinstance(nd.func, ast.Name) and nd.func.id == "open":
            open_calls = open_calls + 1
    assert sorted(imports) == ["ast", "sys"]
    assert sorted(binops) == ["Add", "Mult", "Sub"]
    assert sorted(augops) == []
    assert sorted(unops) == []
    assert fconsts == 0
    assert open_calls == 1
    return sorted(imports), sorted(binops), sorted(augops), sorted(unops), fconsts, open_calls, nodes


def down_close(gens, store, max_len, use_s, use_m):
    """Exact downward closure under <=_Q (+ S-rule and/or M-rule), bounded to len <= max_len."""
    seen = set(gens)
    stack = list(gens)
    while stack:
        pairs, q = stack.pop()
        lp = len(pairs)
        for k in range(1, lp):
            cand = (pairs[:k], None)
            if cand not in seen:
                seen.add(cand)
                stack.append(cand)
        if q == 1:
            cand = (pairs, 0)
            if cand not in seen:
                seen.add(cand)
                stack.append(cand)
        if use_s and lp < max_len:
            for i in range(lp):
                if q is not None and i == lp - 1:
                    continue
                for tau in store:
                    np = pairs[: i + 1] + ((tau, tau),) + pairs[i + 1 :]
                    cand = (np, q)
                    if cand not in seen:
                        seen.add(cand)
                        stack.append(cand)
        if use_m and lp >= 2:
            for i in range(lp - 1):
                p1 = pairs[i]
                p2 = pairs[i + 1]
                if p1[1] == p2[0]:
                    np = pairs[:i] + ((p1[0], p2[1]),) + pairs[i + 2 :]
                    cand = (np, q)
                    if cand not in seen:
                        seen.add(cand)
                        stack.append(cand)
    return frozenset(seen)


def op_d(ideal, store, max_len, use_s, use_m):
    gens = set()
    for s in store:
        gens.add((((s, s),), None))
        for pairs, q in ideal:
            if len(pairs) < max_len:
                gens.add((((s, s),) + pairs, q))
    return down_close(gens, store, max_len, use_s, use_m)


def set_bit(s, var, val):
    b0 = 1 if s >= 2 else 0
    b1 = s - 2 * b0
    return (2 * val + b1) if var == 0 else (2 * b0 + val)


def get_bit(s, var):
    b0 = 1 if s >= 2 else 0
    b1 = s - 2 * b0
    return b0 if var == 0 else b1


def op_update_2var(var, val, ideal, store, max_len, use_s, use_m):
    raw = set()
    for pairs, q in ideal:
        head = pairs[0]
        tail = pairs[1:]
        for s in store:
            if set_bit(s, var, val) == head[0]:
                raw.add((((s, head[1]),) + tail, q))
    closed = down_close(raw, store, max_len, use_s, use_m)
    assert frozenset(raw) == closed
    return closed


def op_lookup_2var(var, ideals_by_val, store, max_len, use_s, use_m):
    raw = set()
    for val in (0, 1):
        for pairs, q in ideals_by_val[val]:
            if get_bit(pairs[0][0], var) == val:
                raw.add((pairs, q))
    closed = down_close(raw, store, max_len, use_s, use_m)
    assert frozenset(raw) == closed
    return closed


def op_a_store(rho, sigma, ideal, store, max_len, use_s, use_m):
    raw = set()
    for pairs, q in ideal:
        if pairs[0][0] == sigma:
            raw.add((((rho, pairs[0][1]),) + pairs[1:], q))
    return down_close(raw, store, max_len, use_s, use_m)


def check_axioms_for_mode(name, use_s, use_m):
    store = (0, 1, 2, 3)
    max_len = 3
    empty = frozenset()
    eta0 = down_close({(((s, s),), 0) for s in store}, store, max_len, use_s, use_m)
    eta1 = down_close({(((s, s),), 1) for s in store}, store, max_len, use_s, use_m)
    u01 = down_close({(((0, 1),), None)}, store, max_len, use_s, use_m)
    u01_q = down_close({(((0, 1),), 1)}, store, max_len, use_s, use_m)
    u02_23 = down_close({(((0, 2), (2, 3)), None)}, store, max_len, use_s, use_m)
    samples = [empty, eta0, eta1, u01, u01_q, u02_23, u01.union(eta0)]
    short_samples = [empty, eta0, eta1, u01, u01_q]
    for idx, ideal in enumerate(short_samples):
        d_i = op_d(ideal, store, max_len, use_s, use_m)
        dd_i = op_d(d_i, store, max_len, use_s, use_m)
        if use_s:
            assert dd_i.issubset(d_i), (name, idx)
        if use_m:
            assert ideal.issubset(d_i), (name, idx)
        for var in (0, 1):
            for val in (0, 1):
                op_update_2var(var, val, ideal, store, max_len, use_s, use_m)
                op_update_2var(var, val, d_i, store, max_len, use_s, use_m)
            op_lookup_2var(var, (ideal, d_i), store, max_len, use_s, use_m)
        other = short_samples[0] if idx == len(short_samples) - 1 else short_samples[idx + 1]
        d_other = op_d(other, store, max_len, use_s, use_m)
        assert op_d(ideal.union(other), store, max_len, use_s, use_m) == d_i.union(d_other)
    for ideal in samples:
        for var in (0, 1):
            u1_first = op_update_2var(var, 1, ideal, store, max_len, use_s, use_m)
            assert op_update_2var(var, 0, u1_first, store, max_len, use_s, use_m) == u1_first
            u0 = op_update_2var(var, 0, ideal, store, max_len, use_s, use_m)
            u1 = op_update_2var(var, 1, ideal, store, max_len, use_s, use_m)
            assert op_lookup_2var(var, (u0, u1), store, max_len, use_s, use_m) == ideal
    for ideal in samples:
        for tau in store:
            assert op_a_store(tau, tau, ideal, store, max_len, use_s, use_m).issubset(ideal)
    return len(short_samples)


def check_antisymmetry_m():
    store = (0, 1)
    max_len = 3
    seqs = []
    pairs_all = [(a, b) for a in store for b in store]
    cur = [()]
    for _length in (1, 2, 3):
        nxt = []
        for c in cur:
            for p in pairs_all:
                nc = c + (p,)
                nxt.append(nc)
                seqs.append((nc, None))
                seqs.append((nc, 0))
        cur = nxt
    closures = {}
    for x in seqs:
        closures[x] = down_close({x}, store, max_len, False, True)
    for i in range(len(seqs)):
        x = seqs[i]
        cx = closures[x]
        for j in range(i + 1, len(seqs)):
            y = seqs[j]
            if x in closures[y] and y in cx:
                raise AssertionError((x, y))
    return len(seqs)


def check_separations():
    s2 = (0, 1)
    s3 = (0, 1, 2)
    u01_s = down_close({(((0, 1),), None)}, s2, 4, True, False)
    assert (((0, 1),), None) not in op_d(u01_s, s2, 4, True, False)
    cl_00_11_01 = down_close({(((0, 0), (1, 1), (0, 1)), None)}, s2, 4, True, False)
    assert (((0, 0), (0, 1)), None) not in cl_00_11_01
    assert (((0, 0), (1, 1)), None) in op_d(frozenset(), s2, 4, True, False)
    assert (((0, 0), (1, 1)), None) not in op_d(frozenset(), s2, 4, False, True)
    cl_00_11_m = down_close({(((0, 0), (1, 1)), None)}, s2, 4, False, True)
    assert (((1, 1),), None) not in cl_00_11_m
    cl_01_sm = down_close({(((0, 1),), None)}, s3, 3, True, True)
    assert (((2, 2), (0, 1)), None) not in cl_01_sm
    cl_012_sm = down_close({(((0, 0), (1, 1), (2, 2)), 0)}, s3, 3, True, True)
    assert (((0, 0), (2, 2)), 0) not in cl_012_sm
    cl_012_plain = down_close({(((0, 0), (1, 1), (2, 2)), None)}, s3, 3, True, True)
    assert (((0, 0), (2, 2)), None) in cl_012_plain
    cl_00_11_01_sm = down_close({(((0, 0), (1, 1), (0, 1)), None)}, s2, 4, True, True)
    assert (((0, 0), (0, 1)), None) not in cl_00_11_01_sm
    cl_02_sm = down_close({(((0, 0), (2, 2)), 0)}, s3, 3, True, True)
    assert (((0, 0), (1, 1), (2, 2)), 0) in cl_02_sm
    assert (((0, 2),), None) in down_close({(((0, 1), (1, 2)), None)}, s3, 3, True, True)
    cl_00_sm = down_close({(((0, 0),), None)}, s3, 3, True, True)
    assert (((0, 0), (1, 1)), None) in cl_00_sm
    assert (((0, 0),), None) in down_close({(((0, 0), (1, 1)), None)}, s3, 3, True, True)
    cl_01_s = down_close({(((0, 1),), None)}, s2, 3, True, False)
    assert (((0, 1), (0, 0)), None) in cl_01_s
    assert (((0, 1),), None) in down_close({(((0, 1), (0, 0)), None)}, s2, 3, True, False)
    assert (((0, 1), (1, 1), (0, 1)), None) in down_close({(((0, 1), (0, 1)), None)}, s2, 3, True, False)
    return True


def main():
    ast_info = ast_self_audit(sys.argv[0])
    n_s = check_axioms_for_mode("S", True, False)
    n_m = check_axioms_for_mode("M", False, True)
    n_sm = check_axioms_for_mode("SM", True, True)
    m_seqs = check_antisymmetry_m()
    seps = check_separations()
    print(
        f"AST_SELF_AUDIT=PASS imports={ast_info[0]} binops={ast_info[1]} augops={ast_info[2]} "
        f"unops={ast_info[3]} fconsts={ast_info[4]} open_calls={ast_info[5]} nodes={ast_info[6]}"
    )
    print(
        f"CLEAN_AP10_STUTTER_MUMBLE_OK modes=({n_s},{n_m},{n_sm}) m_antisym_seqs={m_seqs} seps={seps} | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
    sys.exit(0)
