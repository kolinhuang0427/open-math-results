# Exact zero-import, zero-float verifier for the Pi_1^0-completeness
# (non-recursive enumerability) reduction M |-> rho_M into NPSA(1)
# (Stewart, arXiv:cs/0112002v1, doi:10.1093/logcom/exn025).


# ---- NPSA(1) AST, Validator, and Compiler ----

def compile_tm_to_npsa1(states, gamma, blank, q0, qacc, qrej, delta):
    # Variables: integer indices; arrays: integer indices (all 1D).
    # First variable (index 0) is x_1 (sole input-output variable).
    var_names = ["x1", "done", "halted", "moved", "h", "u", "hn", "au"]
    var_idx = {}
    for i in range(len(var_names)):
        var_idx[var_names[i]] = i

    def add_var(name):
        idx = len(var_names)
        var_names.append(name)
        var_idx[name] = idx
        return idx

    cur_vars = {}
    for a in gamma:
        cur_vars[a] = add_var("cur_" + a)
    st_vars = {}
    for q in states:
        st_vars[q] = add_var("st_" + q)

    arr_names = ["Alloc", "Prev", "HasNext", "Next"]
    arr_idx = {}
    for i in range(len(arr_names)):
        arr_idx[arr_names[i]] = i
    sym_arrs = {}
    for a in gamma:
        idx = len(arr_names)
        nm = "Sym_" + a
        arr_names.append(nm)
        arr_idx[nm] = idx
        sym_arrs[a] = idx

    # Operands: ("var", idx), ("zero",), ("max",)
    z = ("zero",)
    m = ("max",)
    flag_counter = [0]

    def make_if(cond, body):
        flag_counter[0] = flag_counter[0] + 1
        fv = add_var("flag_" + str(flag_counter[0]))
        guard = ("and", ("eq", ("var", fv), m), cond)
        return [
            ("assign", fv, m),
            ("while", guard, body + [("assign", fv, z)]),
        ]

    stmts = []
    # Initialization
    stmts.append(("arr_write", arr_idx["Alloc"], z, m))
    stmts.append(("arr_write", sym_arrs[blank], z, m))
    stmts.append(("assign", st_vars[q0], m))

    # Main loop body
    body = []
    body.append(("assign", var_idx["moved"], z))
    for a in gamma:
        body.append(("arr_read", cur_vars[a], sym_arrs[a], ("var", var_idx["h"])))
    body.append(("arr_read", var_idx["hn"], arr_idx["HasNext"], ("var", var_idx["h"])))

    for q in states:
        if q == qacc or q == qrej:
            continue
        for a in gamma:
            if (q, a) not in delta:
                continue
            qp, b, direction = delta[(q, a)]
            cond = (
                "and",
                ("eq", ("var", var_idx["moved"]), z),
                (
                    "and",
                    ("eq", ("var", st_vars[q]), m),
                    ("eq", ("var", cur_vars[a]), m),
                ),
            )
            br = [
                ("assign", var_idx["moved"], m),
                ("assign", st_vars[q], z),
                ("assign", st_vars[qp], m),
                ("arr_write", sym_arrs[a], ("var", var_idx["h"]), z),
                ("arr_write", sym_arrs[b], ("var", var_idx["h"]), m),
            ]
            if direction == "L":
                br.append(("arr_read", var_idx["h"], arr_idx["Prev"], ("var", var_idx["h"])))
            else:
                # direction == "R"
                br.extend(make_if(
                    ("eq", ("var", var_idx["hn"]), m),
                    [("arr_read", var_idx["h"], arr_idx["Next"], ("var", var_idx["h"]))],
                ))
                alloc_body = [
                    ("arr_write", arr_idx["Alloc"], ("var", var_idx["u"]), m),
                    ("arr_write", arr_idx["HasNext"], ("var", var_idx["h"]), m),
                    ("arr_write", arr_idx["Next"], ("var", var_idx["h"]), ("var", var_idx["u"])),
                    ("arr_write", arr_idx["Prev"], ("var", var_idx["u"]), ("var", var_idx["h"])),
                    ("arr_write", sym_arrs[blank], ("var", var_idx["u"]), m),
                    ("assign", var_idx["h"], ("var", var_idx["u"])),
                ]
                not_hn_body = [
                    ("guess", var_idx["u"]),
                    ("arr_read", var_idx["au"], arr_idx["Alloc"], ("var", var_idx["u"])),
                ]
                not_hn_body.extend(make_if(
                    ("eq", ("var", var_idx["au"]), m),
                    [("assign", var_idx["done"], m)],
                ))
                not_hn_body.extend(make_if(
                    ("eq", ("var", var_idx["au"]), z),
                    alloc_body,
                ))
                br.extend(make_if(
                    ("eq", ("var", var_idx["hn"]), z),
                    not_hn_body,
                ))
            body.extend(make_if(cond, br))

    # Post-step halting checks guarded by done = 0
    body.extend(make_if(
        ("and", ("eq", ("var", var_idx["done"]), z), ("eq", ("var", st_vars[qacc]), m)),
        [("assign", var_idx["halted"], m), ("assign", var_idx["done"], m)],
    ))
    body.extend(make_if(
        ("and", ("eq", ("var", var_idx["done"]), z), ("eq", ("var", st_vars[qrej]), m)),
        [("assign", var_idx["done"], m)],
    ))

    stmts.append(("while", ("eq", ("var", var_idx["done"]), z), body))

    # Final acceptance check: loop forever unless halted = max and U(0),
    # then set ALL input-output variables x_1..x_k := max and reach output.
    stmts.append(("while", ("eq", ("var", var_idx["halted"]), z), [("assign", var_idx["done"], m)]))
    stmts.append(("while", ("not", ("U", z)), [("assign", var_idx["done"], m)]))
    for i in range(len(var_names)):
        stmts.append(("assign", i, m))

    return {
        "n_vars": len(var_names),
        "n_io": len(var_names),
        "n_arrs": len(arr_names),
        "body": stmts,
    }


def validate_operand(op, n_vars):
    if op[0] == "zero" or op[0] == "max":
        return len(op) == 1
    if op[0] == "var":
        return len(op) == 2 and 0 <= op[1] < n_vars
    return False


def validate_formula(phi, n_vars):
    kind = phi[0]
    if kind == "eq":
        return len(phi) == 3 and validate_operand(phi[1], n_vars) and validate_operand(phi[2], n_vars)
    if kind == "U":
        return len(phi) == 2 and validate_operand(phi[1], n_vars)
    if kind == "not":
        return len(phi) == 2 and validate_formula(phi[1], n_vars)
    if kind == "and":
        return len(phi) == 3 and validate_formula(phi[1], n_vars) and validate_formula(phi[2], n_vars)
    return False


def validate_block(stmts, n_vars, n_io, n_arrs):
    for st in stmts:
        kind = st[0]
        if kind == "assign":
            if not (len(st) == 3 and 0 <= st[1] < n_io and validate_operand(st[2], n_vars)):
                return False
        elif kind == "arr_read":
            if not (len(st) == 4 and 0 <= st[1] < n_io and 0 <= st[2] < n_arrs and validate_operand(st[3], n_vars)):
                return False
        elif kind == "arr_write":
            if not (len(st) == 4 and 0 <= st[1] < n_arrs and validate_operand(st[2], n_vars) and validate_operand(st[3], n_vars)):
                return False
        elif kind == "guess":
            if not (len(st) == 2 and 0 <= st[1] < n_io):
                return False
        elif kind == "while":
            if not (len(st) == 3 and validate_formula(st[1], n_vars) and validate_block(st[2], n_vars, n_io, n_arrs)):
                return False
        else:
            return False
    return True


def validate_npsa1(prog):
    n_vars = prog["n_vars"]
    n_io = prog["n_io"]
    n_arrs = prog["n_arrs"]
    if not (n_vars >= 1 and 1 <= n_io <= n_vars and n_arrs >= 0):
        return False
    return validate_block(prog["body"], n_vars, n_io, n_arrs)


# ---- Compile AST to flat PC instructions for exact BFS ----

def flatten_block(stmts, next_pc, code):
    # Returns entry pc
    cur = next_pc
    idx = len(stmts) - 1
    while idx >= 0:
        st = stmts[idx]
        if st[0] == "while":
            guard = st[1]
            body = st[2]
            head_pc = len(code)
            code.append(None)  # placeholder for branch
            body_entry = flatten_block(body, head_pc, code)
            code[head_pc] = ("branch", guard, body_entry, cur)
            cur = head_pc
        else:
            pc = len(code)
            code.append(("step", st, cur))
            cur = pc
        idx = idx - 1
    return cur


def eval_op(op, vs, val0, valmax):
    if op[0] == "zero":
        return val0
    if op[0] == "max":
        return valmax
    return vs[op[1]]


def eval_formula(phi, vs, u_mask, val0, valmax):
    kind = phi[0]
    if kind == "eq":
        return eval_op(phi[1], vs, val0, valmax) == eval_op(phi[2], vs, val0, valmax)
    if kind == "U":
        v = eval_op(phi[1], vs, val0, valmax)
        return ((u_mask >> v) & 1) == 1
    if kind == "not":
        return not eval_formula(phi[1], vs, u_mask, val0, valmax)
    if kind == "and":
        return eval_formula(phi[1], vs, u_mask, val0, valmax) and eval_formula(phi[2], vs, u_mask, val0, valmax)
    raise AssertionError("bad formula")


def eval_npsa1_bfs(prog, n, u_mask, val0, valmax, state_cap):
    # Returns (accepted, visited_count). Raises if state_cap exceeded.
    code = []
    halt_pc = 0
    code.append(("halt",))
    entry_pc = flatten_block(prog["body"], halt_pc, code)

    init_vs = (val0,) * prog["n_vars"]
    zero_arr = (val0,) * n
    init_arrs = (zero_arr,) * prog["n_arrs"]
    start = (entry_pc, init_vs, init_arrs)

    seen = {start}
    queue = [start]
    head = 0
    while head < len(queue):
        pc, vs, arrs = queue[head]
        head = head + 1
        inst = code[pc]
        if inst[0] == "halt":
            all_max = True
            for i in range(prog["n_io"]):
                if vs[i] != valmax:
                    all_max = False
                    break
            if all_max:
                return True, len(seen)
            continue
        if inst[0] == "branch":
            _, guard, t_pc, f_pc = inst
            nxt_pc = t_pc if eval_formula(guard, vs, u_mask, val0, valmax) else f_pc
            nxt = (nxt_pc, vs, arrs)
            if nxt not in seen:
                if len(seen) >= state_cap:
                    raise AssertionError("state cap exceeded")
                seen.add(nxt)
                queue.append(nxt)
            continue
        _, st, nxt_pc = inst
        kind = st[0]
        if kind == "assign":
            _, dst, op = st
            val = eval_op(op, vs, val0, valmax)
            nvs = vs[:dst] + (val,) + vs[dst + 1:]
            nxt = (nxt_pc, nvs, arrs)
            if nxt not in seen:
                if len(seen) >= state_cap:
                    raise AssertionError("state cap exceeded")
                seen.add(nxt)
                queue.append(nxt)
        elif kind == "arr_read":
            _, dst, a_i, idx_op = st
            ix = eval_op(idx_op, vs, val0, valmax)
            val = arrs[a_i][ix]
            nvs = vs[:dst] + (val,) + vs[dst + 1:]
            nxt = (nxt_pc, nvs, arrs)
            if nxt not in seen:
                if len(seen) >= state_cap:
                    raise AssertionError("state cap exceeded")
                seen.add(nxt)
                queue.append(nxt)
        elif kind == "arr_write":
            _, a_i, idx_op, val_op = st
            ix = eval_op(idx_op, vs, val0, valmax)
            val = eval_op(val_op, vs, val0, valmax)
            old_a = arrs[a_i]
            new_a = old_a[:ix] + (val,) + old_a[ix + 1:]
            narrs = arrs[:a_i] + (new_a,) + arrs[a_i + 1:]
            nxt = (nxt_pc, vs, narrs)
            if nxt not in seen:
                if len(seen) >= state_cap:
                    raise AssertionError("state cap exceeded")
                seen.add(nxt)
                queue.append(nxt)
        elif kind == "guess":
            _, dst = st
            for val in range(n):
                nvs = vs[:dst] + (val,) + vs[dst + 1:]
                nxt = (nxt_pc, nvs, arrs)
                if nxt not in seen:
                    if len(seen) >= state_cap:
                        raise AssertionError("state cap exceeded")
                    seen.add(nxt)
                    queue.append(nxt)
        else:
            raise AssertionError("bad stmt")
    return False, len(seen)


def check_tm_case(name, tm, expect_accept_map, n_list, cap):
    states, gamma, blank, q0, qacc, qrej, delta = tm
    prog = compile_tm_to_npsa1(states, gamma, blank, q0, qacc, qrej, delta)
    if not validate_npsa1(prog):
        return False, name + ": invalid NPSA(1) syntax"
    total_runs = 0
    for n in n_list:
        for u_mask in range(1 << n):
            results = {}
            for v0 in range(n):
                for vm in range(n):
                    if v0 == vm:
                        continue
                    acc, _ = eval_npsa1_bfs(prog, n, u_mask, v0, vm, cap)
                    results[(v0, vm)] = acc
                    total_runs = total_runs + 1
            key = (n, u_mask)
            if key in expect_accept_map:
                exp = expect_accept_map[key]
                for pair, acc in results.items():
                    if acc != exp[pair]:
                        return False, name + ": mismatch at n=" + str(n) + " u=" + str(u_mask) + " pair=" + str(pair)
            else:
                for pair, acc in results.items():
                    if acc:
                        return False, name + ": unexpected accept at n=" + str(n) + " u=" + str(u_mask) + " pair=" + str(pair)
    return True, total_runs


def main():
    cap = 50000
    total = 0

    # 1. M_halt: q0,B -> (q1,1,R); q1,B -> (qacc,1,L) (uses 2 cells)
    m_halt = (
        ("q0", "q1", "qacc", "qrej"), ("B", "1"), "B", "q0", "qacc", "qrej",
        {("q0", "B"): ("q1", "1", "R"), ("q1", "B"): ("qacc", "1", "L")},
    )
    exp_halt = {}
    for n in (2, 3):
        for u_mask in range(1 << n):
            d = {}
            for v0 in range(n):
                for vm in range(n):
                    if v0 != vm:
                        d[(v0, vm)] = (((u_mask >> v0) & 1) == 1)
            exp_halt[(n, u_mask)] = d
    ok, info = check_tm_case("M_halt", m_halt, exp_halt, (2, 3), cap)
    if not ok:
        print("FAIL:", info)
        return 1
    total = total + info

    # 2. M_left: moves L at cell 0 (stays at 0), writes 1, halts in qacc (1 cell)
    m_left = (
        ("q0", "q1", "qacc", "qrej"), ("B", "1"), "B", "q0", "qacc", "qrej",
        {("q0", "B"): ("q1", "1", "L"), ("q1", "1"): ("qacc", "1", "L")},
    )
    exp_left = {}
    for u_mask in range(4):
        d = {}
        for v0 in range(2):
            for vm in range(2):
                if v0 != vm:
                    d[(v0, vm)] = (((u_mask >> v0) & 1) == 1)
        exp_left[(2, u_mask)] = d
    ok, info = check_tm_case("M_left", m_left, exp_left, (2,), cap)
    if not ok:
        print("FAIL:", info)
        return 1
    total = total + info

    # 3. M_overwrite: writes 1 at 0, R to 1, writes 1, L to 0, overwrites B, R to 1, sees 1 -> qacc
    m_overwrite = (
        ("q0", "q1", "q2", "q3", "qacc", "qrej"), ("B", "1"), "B", "q0", "qacc", "qrej",
        {
            ("q0", "B"): ("q1", "1", "R"),
            ("q1", "B"): ("q2", "1", "L"),
            ("q2", "1"): ("q3", "B", "R"),
            ("q3", "1"): ("qacc", "1", "L"),
        },
    )
    exp_ow = {}
    for u_mask in range(4):
        d = {}
        for v0 in range(2):
            for vm in range(2):
                if v0 != vm:
                    d[(v0, vm)] = (((u_mask >> v0) & 1) == 1)
        exp_ow[(2, u_mask)] = d
    ok, info = check_tm_case("M_overwrite", m_overwrite, exp_ow, (2,), cap)
    if not ok:
        print("FAIL:", info)
        return 1
    total = total + info

    # 4. M_halt_r_abort: takes 3 cells (0->1->2) and enters qacc moving R from 1 to 2.
    # On n=2 it MUST reject for all (u, v0, vm) because cell 2 fails Alloc check before qacc check!
    # On n=3 it accepts iff U(v0).
    m_halt3 = (
        ("q0", "q1", "qacc", "qrej"), ("B", "1"), "B", "q0", "qacc", "qrej",
        {("q0", "B"): ("q1", "1", "R"), ("q1", "B"): ("qacc", "1", "R")},
    )
    exp_h3 = {}
    for u_mask in range(8):
        d = {}
        for v0 in range(3):
            for vm in range(3):
                if v0 != vm:
                    d[(v0, vm)] = (((u_mask >> v0) & 1) == 1)
        exp_h3[(3, u_mask)] = d
    ok, info = check_tm_case("M_halt3", m_halt3, exp_h3, (2, 3), cap)
    if not ok:
        print("FAIL:", info)
        return 1
    total = total + info

    # 5. M_rej: rejects in 2 steps -> must reject everywhere
    m_rej = (
        ("q0", "q1", "qacc", "qrej"), ("B", "1"), "B", "q0", "qacc", "qrej",
        {("q0", "B"): ("q1", "1", "R"), ("q1", "B"): ("qrej", "1", "L")},
    )
    ok, info = check_tm_case("M_rej", m_rej, {}, (2, 3), cap)
    if not ok:
        print("FAIL:", info)
        return 1
    total = total + info

    # 6. M_loop: moves R forever writing 1 -> must reject everywhere
    m_loop = (
        ("q0", "qacc", "qrej"), ("B", "1"), "B", "q0", "qacc", "qrej",
        {("q0", "B"): ("q0", "1", "R")},
    )
    ok, info = check_tm_case("M_loop", m_loop, {}, (2, 3), cap)
    if not ok:
        print("FAIL:", info)
        return 1
    total = total + info

    print("PASS (6 TMs compiled to validated NPSA(1) ASTs; " + str(total) + " exact BFS structure/pair evaluations passed)")
    return 0


raise SystemExit(main())
