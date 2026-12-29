import ast


def audit_self():
    with open(__file__, "r") as f:
        src = f.read()
    tree = ast.parse(src)
    imports = set()
    node_count = 0
    for node in ast.walk(tree):
        node_count = node_count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, float):
                raise AssertionError("float constant forbidden")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, (ast.Add, ast.Sub, ast.Mult)):
                raise AssertionError("forbidden BinOp: " + str(type(node.op)))
        elif isinstance(node, ast.AugAssign):
            if not isinstance(node.op, (ast.Add, ast.Sub, ast.Mult)):
                raise AssertionError("forbidden AugAssign: " + str(type(node.op)))
        elif isinstance(node, ast.UnaryOp):
            if isinstance(node.op, ast.Invert):
                raise AssertionError("forbidden Invert")
    if imports != {"ast"}:
        raise AssertionError("unexpected imports: " + str(imports))
    print("AST_AUDIT_OK nodes=" + str(node_count))


# ---------------------------------------------------------------------------
# Pure-integer helpers (no div, mod, bitwise, float)
# ---------------------------------------------------------------------------

def all_bit_tuples(k):
    res = [()]
    for _ in range(k):
        nxt = []
        for t in res:
            nxt.append(t + (0,))
            nxt.append(t + (1,))
        res = nxt
    return res


def all_assignments(names):
    tuples = all_bit_tuples(len(names))
    out = []
    for t in tuples:
        d = {}
        i = 0
        for name in names:
            d[name] = t[i]
            i = i + 1
        out.append(d)
    return out


def dict_copy(d):
    res = {}
    for k in d:
        res[k] = d[k]
    return res


def dict_merge(a, b):
    res = dict_copy(a)
    for k in b:
        res[k] = b[k]
    return res


def is_subset_assign(a, b, names):
    for k in names:
        if a[k] > b[k]:
            return False
    return True


def is_strict_subset_assign(a, b, names):
    strict = False
    for k in names:
        if a[k] > b[k]:
            return False
        if a[k] < b[k]:
            strict = True
    return strict


def agrees_outside(a, b, fixed_names):
    for k in fixed_names:
        if a[k] != b[k]:
            return False
    return True


def is_even_count(c):
    # Pure add/sub check
    x = c
    while x >= 2:
        x = x - 2
    return x == 0


def int_to_bits_msb(val, width):
    #val < 2^width, pure subtraction
    powers = [1]
    for _ in range(width):
        powers.append(powers[-1] + powers[-1])
    rem = val
    bits = []
    idx = width - 1
    while idx >= 0:
        p = powers[idx]
        if rem >= p:
            bits.append(1)
            rem = rem - p
        else:
            bits.append(0)
        idx = idx - 1
    if rem != 0:
        raise AssertionError("val out of range")
    return tuple(bits)


# ---------------------------------------------------------------------------
# Formula AST and exact ground-level Lifschitz NAT evaluator
# Node forms:
#   ('const', 0 or 1)
#   ('atom', name)       -- evaluates atom name in merged env (P + Ab)
#   ('not', f)
#   ('and', f1, f2, ...)
#   ('or', f1, f2, ...)
#   ('imp', f1, f2)
#   ('iff', f1, f2)
# Block form:
#   ('block', block_id, c_list, ab_list, items)
#     items: list of formulas or nested ('block', ...)
# ---------------------------------------------------------------------------

def F_const(v):
    return ("const", v)


def F_atom(name):
    return ("atom", name)


def F_not(a):
    return ("not", a)


def F_and(items):
    return ("and", tuple(items))


def F_or(items):
    return ("or", tuple(items))


def F_imp(a, b):
    return ("imp", a, b)


def F_iff(a, b):
    return ("iff", a, b)


def eval_formula(f, env):
    tag = f[0]
    if tag == "const":
        return f[1]
    if tag == "atom":
        return env[f[1]]
    if tag == "not":
        return 1 - eval_formula(f[1], env)
    if tag == "and":
        for sub in f[1]:
            if eval_formula(sub, env) == 0:
                return 0
        return 1
    if tag == "or":
        for sub in f[1]:
            if eval_formula(sub, env) == 1:
                return 1
        return 0
    if tag == "imp":
        if eval_formula(f[1], env) == 1 and eval_formula(f[2], env) == 0:
            return 0
        return 1
    if tag == "iff":
        if eval_formula(f[1], env) == eval_formula(f[2], env):
            return 1
        return 0
    raise AssertionError("unknown formula tag: " + str(tag))


def eval_block(blk, nu, p_names, strict_ab_only=True, memo=None):
    # blk = ('block', bid, c_list, ab_list, items)
    cache_key = None
    if memo is not None:
        cache_key = (blk[1], strict_ab_only, tuple(nu[x] for x in p_names))
        if cache_key in memo:
            return memo[cache_key]
    c_names = list(blk[2])
    ab_names = list(blk[3])
    items = blk[4]

    child_blks = []
    child_fos = []
    for it in items:
        if it[0] == "block":
            child_blks.append(it)
        else:
            child_fos.append(it)

    # Pre-check child blocks at nu (they do not depend on Ab)
    for cb in child_blks:
        if eval_block(cb, nu, p_names, strict_ab_only, memo) == 0:
            if cache_key is not None:
                memo[cache_key] = 0
            return 0

    # Precompute valid nu' agreeing with nu outside c_names and satisfying all child blocks
    valid_nu_primes = []
    for c_asgn in all_assignments(c_names):
        nu_p = dict_merge(nu, c_asgn)
        ok = True
        for cb in child_blks:
            if eval_block(cb, nu_p, p_names, strict_ab_only, memo) == 0:
                ok = False
                break
        if ok:
            valid_nu_primes.append(nu_p)

    ab_assigns = all_assignments(ab_names)
    for a_star in ab_assigns:
        env_star = dict_merge(nu, a_star)
        sat_star = True
        for fo in child_fos:
            if eval_formula(fo, env_star) == 0:
                sat_star = False
                break
        if not sat_star:
            continue
        beaten = False
        for nu_p in valid_nu_primes:
            for a_p in ab_assigns:
                if strict_ab_only:
                    if not is_strict_subset_assign(a_p, a_star, ab_names):
                        continue
                else:
                    # Prose typo version: M' <=_{Ab; C} M* and M' != M*
                    if not is_subset_assign(a_p, a_star, ab_names):
                        continue
                    same = True
                    for x in ab_names:
                        if a_p[x] != a_star[x]:
                            same = False
                            break
                    if same:
                        for x in p_names:
                            if nu_p[x] != nu[x]:
                                same = False
                                break
                    if same:
                        continue
                env_p = dict_merge(nu_p, a_p)
                sat_p = True
                for fo in child_fos:
                    if eval_formula(fo, env_p) == 0:
                        sat_p = False
                        break
                if sat_p:
                    beaten = True
                    break
            if beaten:
                break
        if not beaten:
            if cache_key is not None:
                memo[cache_key] = 1
            return 1
    if cache_key is not None:
        memo[cache_key] = 0
    return 0


def eval_nat(blocks, nu, p_names):
    for blk in blocks:
        if eval_block(blk, nu, p_names, True) == 0:
            return 0
    return 1


def find_witness_ab(blk, nu, p_names):
    c_names = list(blk[2])
    ab_names = list(blk[3])
    child_blks = []
    child_fos = []
    for it in blk[4]:
        if it[0] == "block":
            child_blks.append(it)
        else:
            child_fos.append(it)
    for cb in child_blks:
        if eval_block(cb, nu, p_names, True) == 0:
            return None
    valid_nu_primes = []
    for c_asgn in all_assignments(c_names):
        nu_p = dict_merge(nu, c_asgn)
        ok = True
        for cb in child_blks:
            if eval_block(cb, nu_p, p_names, True) == 0:
                ok = False
                break
        if ok:
            valid_nu_primes.append(nu_p)
    ab_assigns = all_assignments(ab_names)
    for a_star in ab_assigns:
        env_star = dict_merge(nu, a_star)
        sat_star = True
        for fo in child_fos:
            if eval_formula(fo, env_star) == 0:
                sat_star = False
                break
        if not sat_star:
            continue
        beaten = False
        for nu_p in valid_nu_primes:
            for a_p in ab_assigns:
                if not is_strict_subset_assign(a_p, a_star, ab_names):
                    continue
                env_p = dict_merge(nu_p, a_p)
                sat_p = True
                for fo in child_fos:
                    if eval_formula(fo, env_p) == 0:
                        sat_p = False
                        break
                if sat_p:
                    beaten = True
                    break
            if beaten:
                break
        if not beaten:
            return a_star
    return None


# ---------------------------------------------------------------------------
# Suite 1: Prose-typo check (Prop 4.5) and Theorem A (Sigma_3^EXP ∩ Pi_3^EXP)
# ---------------------------------------------------------------------------

def check_prose_typo():
    # Encode CIRC(phi; u; Z) with u AND Z floating in c_list while ab tracks u (u <-> ab).
    # 1. CIRC(a v u; u; a): unique minimal model (a=1, u=0) under BOTH eq. (1) and prose typo.
    blk_avu = ("block", "p45_avu", ["u", "a"], ["ab"], [
        F_or([F_atom("a"), F_atom("u")]),
        F_iff(F_atom("u"), F_atom("ab")),
    ])
    for nu in all_assignments(["a", "u"]):
        exp = 1 if (nu["a"] == 1 and nu["u"] == 0) else 0
        if eval_block(blk_avu, nu, ["a", "u"], True) != exp:
            raise AssertionError("CIRC(a v u; u; a) eq.(1) mismatch on " + str(nu))
        if eval_block(blk_avu, nu, ["a", "u"], False) != exp:
            raise AssertionError("CIRC(a v u; u; a) prose-typo mismatch on " + str(nu))

    # 2. CIRC(u; u; y) (Phi = exists y (bot) in Prop. 4.5, which is FALSE):
    #    eq. (1) -> models {(u=1, y=0), (u=1, y=1)} (does NOT entail ¬u).
    #    prose typo (M' != M*) -> UNSAT (vacuously entails ¬u, breaking Prop. 4.5!).
    blk_u = ("block", "p45_u", ["u", "y"], ["ab"], [
        F_atom("u"),
        F_iff(F_atom("u"), F_atom("ab")),
    ])
    eq1_models = 0
    typo_models = 0
    for nu in all_assignments(["u", "y"]):
        r_eq1 = eval_block(blk_u, nu, ["u", "y"], True)
        r_typo = eval_block(blk_u, nu, ["u", "y"], False)
        if r_eq1 != (1 if nu["u"] == 1 else 0):
            raise AssertionError("CIRC(u; u; y) eq.(1) mismatch on " + str(nu))
        if r_typo != 0:
            raise AssertionError("CIRC(u; u; y) prose typo did not become UNSAT on " + str(nu))
        eq1_models = eq1_models + r_eq1
        typo_models = typo_models + r_typo
    if eq1_models != 2 or typo_models != 0:
        raise AssertionError("unexpected model counts for CIRC(u; u; y)")

    # 3. CIRC(true; u; y): eq. (1) -> {(u=0, y=0), (u=0, y=1)}; prose typo -> UNSAT.
    blk_top = ("block", "p45_top", ["u", "y"], ["ab"], [
        F_iff(F_atom("u"), F_atom("ab")),
    ])
    for nu in all_assignments(["u", "y"]):
        if eval_block(blk_top, nu, ["u", "y"], True) != (1 if nu["u"] == 0 else 0):
            raise AssertionError("CIRC(true; u; y) eq.(1) mismatch on " + str(nu))
        if eval_block(blk_top, nu, ["u", "y"], False) != 0:
            raise AssertionError("CIRC(true; u; y) prose typo did not become UNSAT on " + str(nu))
    print("PROSE_TYPO_COUNTEREXAMPLE_OK")


def collect_blocks(blk, acc):
    acc.append(blk)
    for it in blk[4]:
        if it[0] == "block":
            collect_blocks(it, acc)


def check_sound_complete(blocks_all, nu_list, p_names, f_table, w_table):
    # Returns (sound_ok, complete_ok)
    sound_ok = True
    complete_ok = True
    for blk in blocks_all:
        bid = blk[1]
        c_set = {}
        for x in blk[2]:
            c_set[x] = 1
        fixed_names = [x for x in p_names if x not in c_set]
        ab_names = list(blk[3])
        child_blks = [it for it in blk[4] if it[0] == "block"]
        child_fos = [it for it in blk[4] if it[0] != "block"]
        ab_assigns = all_assignments(ab_names)

        for ni in range(len(nu_list)):
            nu = nu_list[ni]
            val = f_table[bid][ni]
            if val == 1:
                w = w_table[bid][ni]
                # S(1)
                for cb in child_blks:
                    if f_table[cb[1]][ni] != 1:
                        sound_ok = False
                env = dict_merge(nu, w)
                for fo in child_fos:
                    if eval_formula(fo, env) == 0:
                        sound_ok = False
                # S(2)
                if sound_ok:
                    for npi in range(len(nu_list)):
                        nu_p = nu_list[npi]
                        if not agrees_outside(nu_p, nu, fixed_names):
                            continue
                        ok_ch = True
                        for cb in child_blks:
                            if f_table[cb[1]][npi] != 1:
                                ok_ch = False
                                break
                        if not ok_ch:
                            continue
                        for a_p in ab_assigns:
                            if not is_strict_subset_assign(a_p, w, ab_names):
                                continue
                            env_p = dict_merge(nu_p, a_p)
                            ok_fo = True
                            for fo in child_fos:
                                if eval_formula(fo, env_p) == 0:
                                    ok_fo = False
                                    break
                            if ok_fo:
                                sound_ok = False
                                break
                        if not sound_ok:
                            break
            else:
                # C: for every a_star, either (1) child false at nu, (2) fo false, or (3) strictly smaller
                any_ch_false = False
                for cb in child_blks:
                    if f_table[cb[1]][ni] == 0:
                        any_ch_false = True
                        break
                if any_ch_false:
                    continue
                for a_star in ab_assigns:
                    env_star = dict_merge(nu, a_star)
                    fo_false = False
                    for fo in child_fos:
                        if eval_formula(fo, env_star) == 0:
                            fo_false = True
                            break
                    if fo_false:
                        continue
                    found_smaller = False
                    for npi in range(len(nu_list)):
                        nu_p = nu_list[npi]
                        if not agrees_outside(nu_p, nu, fixed_names):
                            continue
                        ok_ch = True
                        for cb in child_blks:
                            if f_table[cb[1]][npi] != 1:
                                ok_ch = False
                                break
                        if not ok_ch:
                            continue
                        for a_p in ab_assigns:
                            if not is_strict_subset_assign(a_p, a_star, ab_names):
                                continue
                            env_p = dict_merge(nu_p, a_p)
                            ok_fo = True
                            for fo in child_fos:
                                if eval_formula(fo, env_p) == 0:
                                    ok_fo = False
                                    break
                            if ok_fo:
                                found_smaller = True
                                break
                        if found_smaller:
                            break
                    if not found_smaller:
                        complete_ok = False
                        break
    return (sound_ok, complete_ok)


def check_theorem_a():
    # Build depth-0, depth-1, and depth-2 blocks over p_names = ["p", "q"]
    p_names = ["p", "q"]
    nu_list = all_assignments(p_names)
    b0 = ("block", "B0", ["p"], ["a0", "b0"], [
        F_or([F_atom("p"), F_atom("a0")]),
        F_imp(F_atom("q"), F_iff(F_atom("a0"), F_not(F_atom("b0")))),
    ])
    b1 = ("block", "B1", ["q"], ["a1"], [
        b0,
        F_iff(F_atom("q"), F_not(F_atom("a1"))),
    ])
    b2 = ("block", "B2", ["p"], ["a2"], [
        b1,
        F_iff(F_atom("p"), F_atom("a2")),
    ])
    blocks_all = []
    collect_blocks(b2, blocks_all)

    # Construct true (f*, W*)
    f_star = {}
    w_star = {}
    for blk in blocks_all:
        bid = blk[1]
        f_star[bid] = []
        w_star[bid] = []
        for nu in nu_list:
            w = find_witness_ab(blk, nu, p_names)
            if w is None:
                f_star[bid].append(0)
                z = {}
                for ab in blk[3]:
                    z[ab] = 0
                w_star[bid].append(z)
            else:
                f_star[bid].append(1)
                w_star[bid].append(w)

    snd, cmp = check_sound_complete(blocks_all, nu_list, p_names, f_star, w_star)
    if not (snd and cmp):
        raise AssertionError("true (f*, W*) failed Sound/Complete")

    # Verify f_star matches direct eval_block on every (B, nu)
    for blk in blocks_all:
        bid = blk[1]
        for ni in range(len(nu_list)):
            direct = eval_block(blk, nu_list[ni], p_names, True)
            if f_star[bid][ni] != direct:
                raise AssertionError("mismatch on " + bid)

    # Verify every single-bit flip of f_star fails Sound or Complete (uniqueness!)
    flips_checked = 0
    for blk in blocks_all:
        bid = blk[1]
        for ni in range(len(nu_list)):
            f_bad = {}
            for k in f_star:
                f_bad[k] = list(f_star[k])
            f_bad[bid][ni] = 1 - f_bad[bid][ni]
            snd_b, cmp_b = check_sound_complete(blocks_all, nu_list, p_names, f_bad, w_star)
            if snd_b and cmp_b:
                raise AssertionError("single-bit flip passed Sound & Complete on " + bid)
            flips_checked = flips_checked + 1

    # Verify exhaustive (f_B2) check for Pi_3^EXP form on B2:
    # Check both true and false M values, testing corrupted W on valid f*
    true_cnt = 0
    false_cnt = 0
    for ni in range(len(nu_list)):
        if f_star["B2"][ni] == 1:
            true_cnt = true_cnt + 1
        else:
            false_cnt = false_cnt + 1
    if true_cnt == 0 or false_cnt == 0:
        raise AssertionError("expected mixed truth values for B2")

    # Corrupt W at a true entry of B0 (flip a0 from 0 to 1 if possible) -> must fail Sound
    corrupted_found = False
    for ni in range(len(nu_list)):
        if f_star["B0"][ni] == 1 and w_star["B0"][ni]["a0"] == 0:
            w_bad = {}
            for k in w_star:
                w_bad[k] = [dict_copy(d) for d in w_star[k]]
            w_bad["B0"][ni]["a0"] = 1
            snd_w, _ = check_sound_complete(blocks_all, nu_list, p_names, f_star, w_bad)
            if snd_w:
                raise AssertionError("corrupted W_B0 passed Sound")
            corrupted_found = True
            break
    if not corrupted_found:
        raise AssertionError("no corruptible W_B0 entry found")

    # Also verify FULL uniqueness across ALL 2^12 = 4096 candidate f tables (quantifying over ALL W!)
    # Precompute for each (bid, ni, a_star) whether all child_fos hold.
    blk_info = []
    for blk in blocks_all:
        bid = blk[1]
        c_set = {}
        for x in blk[2]:
            c_set[x] = 1
        fixed_names = [x for x in p_names if x not in c_set]
        ab_names = list(blk[3])
        ab_assigns = all_assignments(ab_names)
        child_bids = [it[1] for it in blk[4] if it[0] == "block"]
        child_fos = [it for it in blk[4] if it[0] != "block"]
        compat = []
        for ni in range(len(nu_list)):
            row = []
            for npi in range(len(nu_list)):
                if agrees_outside(nu_list[npi], nu_list[ni], fixed_names):
                    row.append(npi)
            compat.append(row)
        fo_sat = []
        for ni in range(len(nu_list)):
            row = []
            for a in ab_assigns:
                env = dict_merge(nu_list[ni], a)
                ok = True
                for fo in child_fos:
                    if eval_formula(fo, env) == 0:
                        ok = False
                        break
                row.append(ok)
            fo_sat.append(row)
        strict_sub = []
        for ai in range(len(ab_assigns)):
            row = []
            for aj in range(len(ab_assigns)):
                if is_strict_subset_assign(ab_assigns[aj], ab_assigns[ai], ab_names):
                    row.append(aj)
            strict_sub.append(row)
        blk_info.append((bid, child_bids, compat, fo_sat, strict_sub, len(ab_assigns)))

    valid_f_count = 0
    for bits in all_bit_tuples(12):
        ft = {
            blocks_all[0][1]: bits[0:4],
            blocks_all[1][1]: bits[4:8],
            blocks_all[2][1]: bits[8:12],
        }
        all_ok = True
        for bid, child_bids, compat, fo_sat, strict_sub, nab in blk_info:
            for ni in range(4):
                ch_ok_nu = True
                for cb in child_bids:
                    if ft[cb][ni] == 0:
                        ch_ok_nu = False
                        break
                if ft[bid][ni] == 1:
                    if not ch_ok_nu:
                        all_ok = False
                        break
                    # Need at least one w in ab_assigns satisfying S(1) and S(2)
                    found_w = False
                    for ai in range(nab):
                        if not fo_sat[ni][ai]:
                            continue
                        beaten = False
                        for npi in compat[ni]:
                            ch_ok_np = True
                            for cb in child_bids:
                                if ft[cb][npi] == 0:
                                    ch_ok_np = False
                                    break
                            if not ch_ok_np:
                                continue
                            for aj in strict_sub[ai]:
                                if fo_sat[npi][aj]:
                                    beaten = True
                                    break
                            if beaten:
                                break
                        if not beaten:
                            found_w = True
                            break
                    if not found_w:
                        all_ok = False
                        break
                else:
                    if not ch_ok_nu:
                        continue
                    # Every satisfying a_star must have a strictly smaller (npi, aj)
                    for ai in range(nab):
                        if not fo_sat[ni][ai]:
                            continue
                        found_sm = False
                        for npi in compat[ni]:
                            ch_ok_np = True
                            for cb in child_bids:
                                if ft[cb][npi] == 0:
                                    ch_ok_np = False
                                    break
                            if not ch_ok_np:
                                continue
                            for aj in strict_sub[ai]:
                                if fo_sat[npi][aj]:
                                    found_sm = True
                                    break
                            if found_sm:
                                break
                        if not found_sm:
                            all_ok = False
                            break
                    if not all_ok:
                        break
            if not all_ok:
                break
        if all_ok:
            valid_f_count = valid_f_count + 1
    if valid_f_count != 1:
        raise AssertionError("expected unique valid f across 4096 tables, got " + str(valid_f_count))

    # Test a 2-block theory with a floating 1-ary function symbol f: D->D on D={0,1}
    # encoded via atoms f0=f(0), f1=f(1) alongside 0-ary predicate p (|H| = 8).
    fn_p = ["f0", "f1", "p"]
    fn_nus = all_assignments(fn_p)
    # Inner block enforces f(f(0))=1 or ab0, with f floating; outer block ties p <-> f(0) and floats p.
    # f(f(0)) = (¬f0 & f0) | (f0 & f1) = f0 & f1
    ff0 = F_and([F_atom("f0"), F_atom("f1")])
    fb0 = ("block", "FB0", ["f0", "f1"], ["fa0"], [
        F_or([ff0, F_atom("fa0")]),
        F_imp(F_atom("p"), F_not(F_atom("f0"))),
    ])
    fb1 = ("block", "FB1", ["p"], ["fa1"], [
        fb0,
        F_iff(F_atom("p"), F_not(F_atom("fa1"))),
    ])
    fn_blocks = []
    collect_blocks(fb1, fn_blocks)
    fn_fs = {}
    fn_ws = {}
    for blk in fn_blocks:
        bid = blk[1]
        fn_fs[bid] = []
        fn_ws[bid] = []
        for nu in fn_nus:
            w = find_witness_ab(blk, nu, fn_p)
            if w is None:
                fn_fs[bid].append(0)
                fn_ws[bid].append({ab: 0 for ab in blk[3]})
            else:
                fn_fs[bid].append(1)
                fn_ws[bid].append(w)
    fsnd, fcmp = check_sound_complete(fn_blocks, fn_nus, fn_p, fn_fs, fn_ws)
    if not (fsnd and fcmp):
        raise AssertionError("function-symbol (f*, W*) failed Sound/Complete")
    for blk in fn_blocks:
        for ni in range(len(fn_nus)):
            if fn_fs[blk[1]][ni] != eval_block(blk, fn_nus[ni], fn_p, True):
                raise AssertionError("function-symbol mismatch on " + blk[1])
    print("THEOREM_A_SIGMA3_PI3_OK blocks=3 nu=4 flips_rejected=" + str(flips_checked)
          + " all_4096_unique=1 fn_H=8 B2_true=" + str(true_cnt) + " B2_false=" + str(false_cnt))


# ---------------------------------------------------------------------------
# Suite 2: Theorem B (k=0 T_0 gadget, Succ_q, deterministic TM tableau)
# ---------------------------------------------------------------------------

def build_t0_block(bid, a_names, ap_names, b_names, theta_fn_builder):
    # Builds T_0 = {u : u<->ab0, AND (a_i<->¬ap_i), u -> AND b_j, ¬u -> ¬theta}
    # theta_fn_builder returns a formula over a_names + b_names
    clauses = [F_iff(F_atom("u"), F_atom("ab0"))]
    for i in range(len(a_names)):
        clauses.append(F_iff(F_atom(a_names[i]), F_not(F_atom(ap_names[i]))))
    b_all_one = F_and([F_atom(bn) for bn in b_names])
    clauses.append(F_imp(F_atom("u"), b_all_one))
    theta = theta_fn_builder()
    clauses.append(F_imp(F_not(F_atom("u")), F_not(theta)))
    ab_names = ["ab0"] + list(a_names) + list(ap_names) + list(b_names)
    return ("block", bid, ["u"], ab_names, clauses)


def formula_from_truth_table(var_names, tt):
    # tt maps tuple of bits (len == len(var_names)) -> 0 or 1
    disj = []
    for bits in all_bit_tuples(len(var_names)):
        if tt[bits] == 1:
            lits = []
            for i in range(len(var_names)):
                if bits[i] == 1:
                    lits.append(F_atom(var_names[i]))
                else:
                    lits.append(F_not(F_atom(var_names[i])))
            disj.append(F_and(lits))
    if len(disj) == 0:
        return F_const(0)
    return F_or(disj)


def eval_exists_forall(a_len, b_len, tt):
    a_tuples = all_bit_tuples(a_len)
    b_tuples = all_bit_tuples(b_len)
    for a in a_tuples:
        all_ok = True
        for b in b_tuples:
            if tt[a + b] == 0:
                all_ok = False
                break
        if all_ok:
            return 1
    return 0


def check_succ_q(q):
    tuples = all_bit_tuples(q)
    # Build integer value mapping
    vals = []
    for i in range(len(tuples)):
        vals.append(tuples[i])
    for i in range(len(vals)):
        for j in range(len(vals)):
            t = vals[i]
            tp = vals[j]
            # Evaluate Succ_q formula
            res = 0
            for k in range(q):
                if t[k] == 0 and tp[k] == 1:
                    ok = True
                    idx = k + 1
                    while idx < q:
                        if not (t[idx] == 1 and tp[idx] == 0):
                            ok = False
                        idx = idx + 1
                    idx = 0
                    while idx < k:
                        if t[idx] != tp[idx]:
                            ok = False
                        idx = idx + 1
                    if ok:
                        res = 1
            expected = 1 if j == i + 1 else 0
            if res != expected:
                raise AssertionError("Succ_q mismatch at q=" + str(q))


def check_toy_tm_tableau():
    # Toy 5-state TM: states {0:s0(check cell 0), 1:check cell 1, 2:check cell 2, 3:sacc, 4:srej},
    # alphabet {0, 1, 2(blank)}. Accepts iff (x0 == 1 and (y1 == 1 or y2 == 0)) in <= 3 steps (q=2).
    # Transition (s, sym) -> (s', sym', dir)
    def delta(s, sym):
        if s == 0:
            if sym == 1:
                return (1, sym, 1)
            return (4, sym, 0)
        if s == 1:
            if sym == 1:
                return (3, sym, 0)
            return (2, sym, 1)
        if s == 2:
            if sym == 0:
                return (3, sym, 0)
            return (4, sym, 0)
        return (s, sym, 0)

    def run_tm(x0, y1, y2):
        tape = [x0, y1, y2, 2]
        head = 0
        s = 0
        hist = []
        for t in range(4):
            hist.append((list(tape), head, s))
            if t < 3:
                ns, nsym, d = delta(s, tape[head])
                tape[head] = nsym
                head = head + d
                if head < 0:
                    head = 0
                if head > 3:
                    head = 3
                s = ns
        return hist

    def is_valid_5state_hist(h, x0, y1, y2):
        if len(h) != 4:
            return False
        if h[0][0] != [x0, y1, y2, 2] or h[0][1] != 0 or h[0][2] != 0:
            return False
        for t in range(3):
            tape0, hd0, st0 = h[t]
            tape1, hd1, st1 = h[t + 1]
            ns, nsym, d = delta(st0, tape0[hd0])
            exp_hd = hd0 + d
            if exp_hd < 0:
                exp_hd = 0
            if exp_hd > 3:
                exp_hd = 3
            if tape1[hd0] != nsym or st1 != ns or hd1 != exp_hd:
                return False
            for p in range(4):
                if p != hd0 and tape1[p] != tape0[p]:
                    return False
        return True

    # Verify for all 8 inputs (x0, y1, y2) that hist is valid, accepts iff target,
    # and rejects every single-entry corruption of tape, head, or state.
    corruptions_rejected = 0
    for x0 in (0, 1):
        for y1 in (0, 1):
            for y2 in (0, 1):
                h = run_tm(x0, y1, y2)
                expected_acc = 1 if (x0 == 1 and (y1 == 1 or y2 == 0)) else 0
                actual_acc = 1 if h[3][2] == 3 else 0
                if actual_acc != expected_acc or not is_valid_5state_hist(h, x0, y1, y2):
                    raise AssertionError("TM mismatch")
                for t in range(4):
                    for p in range(4):
                        for alt in (0, 1, 2):
                            if alt != h[t][0][p]:
                                hc = [(list(tp), hd, st) for tp, hd, st in h]
                                hc[t][0][p] = alt
                                if is_valid_5state_hist(hc, x0, y1, y2):
                                    raise AssertionError("tape corruption accepted")
                                corruptions_rejected = corruptions_rejected + 1
                    for alt_hd in (0, 1, 2, 3):
                        if alt_hd != h[t][1]:
                            hc = [(list(tp), hd, st) for tp, hd, st in h]
                            hc[t] = (hc[t][0], alt_hd, hc[t][2])
                            if is_valid_5state_hist(hc, x0, y1, y2):
                                raise AssertionError("head corruption accepted")
                            corruptions_rejected = corruptions_rejected + 1
                    for alt_st in (0, 1, 2, 3, 4):
                        if alt_st != h[t][2]:
                            hc = [(list(tp), hd, st) for tp, hd, st in h]
                            hc[t] = (hc[t][0], hc[t][1], alt_st)
                            if is_valid_5state_hist(hc, x0, y1, y2):
                                raise AssertionError("state corruption accepted")
                            corruptions_rejected = corruptions_rejected + 1

    # Full Valid-formula uniqueness over all 2^16 = 65536 candidate tableaux for a q=1 TM
    # (2 states {0:s0, 1:sacc}, 2 symbols {0,1}, 2 time steps, 2 cells):
    # delta(0, 0) = (0, 1, +1), delta(0, 1) = (1, 1, 0), delta(1, s) = (1, s, 0).
    def delta1(s, sym):
        if s == 0 and sym == 0:
            return (0, 1, 1)
        if s == 0 and sym == 1:
            return (1, 1, 0)
        return (1, sym, 0)

    def check_valid_q1(sym_bits, st_bits, x0, x1):
        # sym_bits[t][p][s], st_bits[t][p][st]
        # 1. Cell and head uniqueness
        for t in (0, 1):
            for p in (0, 1):
                if sym_bits[t][p][0] + sym_bits[t][p][1] != 1:
                    return False
            hd_cnt = st_bits[t][0][0] + st_bits[t][0][1] + st_bits[t][1][0] + st_bits[t][1][1]
            if hd_cnt != 1:
                return False
        # 2. Initial configuration
        if st_bits[0][0][0] != 1 or sym_bits[0][0][x0] != 1 or sym_bits[0][1][x1] != 1:
            return False
        # 3. Transition consistency from t=0 to t=1
        for p in (0, 1):
            has_hd = st_bits[0][p][0] + st_bits[0][p][1]
            if has_hd == 0:
                if sym_bits[1][p][0] != sym_bits[0][p][0] or sym_bits[1][p][1] != sym_bits[0][p][1]:
                    return False
            else:
                st = 0 if st_bits[0][p][0] == 1 else 1
                sym = 0 if sym_bits[0][p][0] == 1 else 1
                ns, nsym, d = delta1(st, sym)
                np = p + d
                if np > 1:
                    np = 1
                if sym_bits[1][p][nsym] != 1 or st_bits[1][np][ns] != 1:
                    return False
        return True

    # Enumerate all 2^16 = 65536 bit assignments once, counting valid tableaux for each (x0, x1)
    valid_counts = {(0, 0): 0, (0, 1): 0, (1, 0): 0, (1, 1): 0}
    for bits in all_bit_tuples(16):
        sb = (
            ((bits[0], bits[1]), (bits[2], bits[3])),
            ((bits[4], bits[5]), (bits[6], bits[7])),
        )
        tb = (
            ((bits[8], bits[9]), (bits[10], bits[11])),
            ((bits[12], bits[13]), (bits[14], bits[15])),
        )
        # Fast pre-filter on t=0 cell uniqueness and start head to stay under ~0.1s
        if tb[0][0][0] != 1 or tb[0][0][1] != 0 or tb[0][1][0] != 0 or tb[0][1][1] != 0:
            continue
        if sb[0][0][0] + sb[0][0][1] != 1 or sb[0][1][0] + sb[0][1][1] != 1:
            continue
        for x0 in (0, 1):
            for x1 in (0, 1):
                if check_valid_q1(sb, tb, x0, x1):
                    valid_counts[(x0, x1)] = valid_counts[(x0, x1)] + 1
    for key in valid_counts:
        if valid_counts[key] != 1:
            raise AssertionError("q=1 Valid not unique for " + str(key))

    # Decoupled layout sanity check (B1): b(m) = max(p(m), ceil_log2(m+1)) + 1, q(m) >= b(m) + 3
    def pow2(k):
        r = 1
        for _ in range(k):
            r = r + r
        return r

    def ceil_log2_mp1(m):
        k = 0
        while pow2(k) < m + 1:
            k = k + 1
        return k

    for m, pm in ((0, 1), (1, 1), (2, 1), (4, 2), (5, 1), (8, 3)):
        cl = ceil_log2_mp1(m)
        bm = (pm if pm >= cl else cl) + 1
        qm = bm + 3
        blk_len = pow2(bm)
        plen = pow2(pm)
        if not (m < blk_len and plen < blk_len and qm - bm - 2 >= 1):
            raise AssertionError("decoupled layout invalid at m=" + str(m))
        if not (blk_len + blk_len + blk_len < pow2(qm)):
            raise AssertionError("3 blocks overflow 2^q at m=" + str(m))
    return corruptions_rejected


def check_theorem_b():
    # r=1: a_names=[a0,a1], b_names=[b0,b1] -> 16 input combinations, test structured suite
    # including ALL-1s B edge case (only false when b0=b1=1)!
    a_names = ["a0", "a1"]
    b_names = ["b0", "b1"]
    all_vars = a_names + b_names
    all_16 = all_bit_tuples(4)
    tts = []
    # 1. Constant 0 and 1
    tts.append({t: 0 for t in all_16})
    tts.append({t: 1 for t in all_16})
    # 2. Each single falsified point (incl. B=(1,1)!)
    for bad in all_16:
        tts.append({t: (0 if t == bad else 1) for t in all_16})
    # 3. Each single accepted point (incl. B=(1,1)!)
    for good in all_16:
        tts.append({t: (1 if t == good else 0) for t in all_16})
    # 4. Equality A == B, complement A == ¬B, A0==1, B0==1, A0^B1, (A0==B0 and A1==B1)
    tts.append({t: (1 if (t[0] == t[2] and t[1] == t[3]) else 0) for t in all_16})
    tts.append({t: (1 if (t[0] != t[2] and t[1] != t[3]) else 0) for t in all_16})
    tts.append({t: (1 if (t[0] == 1 and t[1] == 0) else 0) for t in all_16})
    tts.append({t: (1 if (t[2] == 1 and t[3] == 1) else 0) for t in all_16})
    tts.append({t: (1 if (t[0] != t[3] or t[1] == 1) else 0) for t in all_16})
    # 5. Deterministic-style: for A=(0,1), falsified ONLY at B=(1,1) -> tests ab0!
    tts.append({t: (0 if (t[0] == 0 and t[1] == 1 and t[2] == 1 and t[3] == 1) else 1) for t in all_16})
    # 6. Only A=(1,1) works, and at A=(1,1) ALL B work; other A fail at B=(1,1)
    tts.append({t: (1 if ((t[0] == 1 and t[1] == 1) or not (t[2] == 1 and t[3] == 1)) else 0) for t in all_16})
    # 7. Every A fails at B=(1,1) only!
    tts.append({t: (0 if (t[2] == 1 and t[3] == 1) else 1) for t in all_16})

    count_true = 0
    count_false = 0
    for idx in range(len(tts)):
        tt = tts[idx]
        blk = build_t0_block("T0_" + str(idx), a_names, ["ap0", "ap1"], b_names,
                             lambda cur=tt: formula_from_truth_table(all_vars, cur))
        got = eval_block(blk, {"u": 1}, ["u"], True)
        exp = eval_exists_forall(2, 2, tt)
        if got != exp:
            raise AssertionError("T0 mismatch at case " + str(idx) + ": got=" + str(got) + " exp=" + str(exp))
        if exp == 1:
            count_true = count_true + 1
        else:
            count_false = count_false + 1

    # Also test r=1 single-bit (exhaustive over ALL 2^4 = 16 truth tables of theta(A0, B0)!)
    all_4 = all_bit_tuples(2)
    ex_true = 0
    for mask_bits in all_bit_tuples(4):
        tt1 = {}
        for i in range(4):
            tt1[all_4[i]] = mask_bits[i]
        blk1 = build_t0_block("T0_1b", ["a0"], ["ap0"], ["b0"],
                              lambda cur=tt1: formula_from_truth_table(["a0", "b0"], cur))
        got1 = eval_block(blk1, {"u": 1}, ["u"], True)
        exp1 = eval_exists_forall(1, 1, tt1)
        if got1 != exp1:
            raise AssertionError("exhaustive 1-bit T0 mismatch")
        if exp1 == 1:
            ex_true = ex_true + 1
    if ex_true != 7:
        # For each a in {0,1}, 1 of 4 functions of b is all-1; so (4-1)^2=9 false, 16-9=7 true
        raise AssertionError("unexpected ex_true=" + str(ex_true))

    # Succ_q exhaustive for q=1,2,3
    check_succ_q(1)
    check_succ_q(2)
    check_succ_q(3)
    # Toy TM tableau + corruption + full q=1 Valid uniqueness + B1 decoupled layout
    corrupt_ok = check_toy_tm_tableau()
    print("THEOREM_B_K0_OK r1_all_16_tt=16 ex_true=7 r2_cases=" + str(len(tts))
          + " true=" + str(count_true) + " false=" + str(count_false)
          + " succ_q=1,2,3 tm_ok=8 corrupt_rej=" + str(corrupt_ok) + " q1_valid_65536=1")


# ---------------------------------------------------------------------------
# Suite 3: Lemmas 1-2 (oracle gates) and Theorem C k=1 (D_2^EXP)
# ---------------------------------------------------------------------------

def build_bhat_oracle(bid, q_var, gamma_fo, o_tt, prefix):
    # O(q) = exists a forall b theta(q, a, b), encoded by o_tt on (q,) -> {0,1}
    # Use theta(q, a, b) = (o_tt[q] == 1) ? 1 : 0? Even better: non-trivial genuine exists-a forall-b!
    # For o_tt = (0,0): theta = 0; (1,0): theta = (q=0 and a=1); (0,1): theta = (q=1 and a=b);
    # (1,1): theta = (a=1). Wait: for (0,1), exists a forall b (q=1 and a=b) is FALSE!
    # Use theta(q, a, b) = (o_tt[q]==1 and (a==1)) or (o_tt[q]==0 and (a != b))!
    # Check: if o_tt[q]==1, a=1 gives forall b True -> 1.
    # If o_tt[q]==0, for every a, choosing b=a gives False -> 0!
    a_n = prefix + "_a"
    ap_n = prefix + "_ap"
    b_n = prefix + "_b"
    ab0_n = prefix + "_ab0"
    q_expr = F_atom(q_var)
    o_expr_parts = []
    if o_tt[0] == 1:
        o_expr_parts.append(F_not(q_expr))
    if o_tt[1] == 1:
        o_expr_parts.append(q_expr)
    o_is_1 = F_const(0) if len(o_expr_parts) == 0 else F_or(o_expr_parts)
    theta = F_or([
        F_and([o_is_1, F_atom(a_n)]),
        F_and([F_not(o_is_1), F_not(F_iff(F_atom(a_n), F_atom(b_n)))]),
    ])
    clauses = [
        F_iff(F_atom("u0"), F_atom(ab0_n)),
        F_iff(F_atom(a_n), F_not(F_atom(ap_n))),
        F_imp(gamma_fo, F_and([
            F_imp(F_atom("u0"), F_atom(b_n)),
            F_imp(F_not(F_atom("u0")), F_not(theta)),
        ])),
        F_imp(F_not(gamma_fo), F_and([
            F_atom("u0"),
            F_not(F_atom(a_n)),
            F_not(F_atom(b_n)),
        ])),
    ]
    return ("block", bid, ["u0"], [ab0_n, a_n, ap_n, b_n], clauses)


def build_bhat_const_oracle(bid, val, gamma_fo, prefix):
    # Oracle predicate with known constant truth value val in {0,1} (still uses genuine exists-a forall-b theta)
    a_n = prefix + "_a"
    ap_n = prefix + "_ap"
    b_n = prefix + "_b"
    ab0_n = prefix + "_ab0"
    if val == 1:
        theta = F_atom(a_n)
    else:
        theta = F_not(F_iff(F_atom(a_n), F_atom(b_n)))
    clauses = [
        F_iff(F_atom("u0"), F_atom(ab0_n)),
        F_iff(F_atom(a_n), F_not(F_atom(ap_n))),
        F_imp(gamma_fo, F_and([
            F_imp(F_atom("u0"), F_atom(b_n)),
            F_imp(F_not(F_atom("u0")), F_not(theta)),
        ])),
        F_imp(F_not(gamma_fo), F_and([
            F_atom("u0"),
            F_not(F_atom(a_n)),
            F_not(F_atom(b_n)),
        ])),
    ]
    return ("block", bid, ["u0"], [ab0_n, a_n, ap_n, b_n], clauses)


def build_bprime_oracle(bid, q_var, w_var, guard_fo, o_tt, prefix):
    bhat = build_bhat_oracle(bid + "_hat", q_var, F_and([F_not(guard_fo), F_atom(w_var)]), o_tt, prefix + "h")
    abp = prefix + "_abp"
    return ("block", bid, [w_var], [abp], [
        bhat,
        F_imp(F_not(guard_fo), F_iff(F_atom(w_var), F_not(F_atom(abp)))),
        F_imp(guard_fo, F_not(F_atom(abp))),
    ])


def build_bprime_const_oracle(bid, val, w_var, guard_fo, prefix):
    bhat = build_bhat_const_oracle(bid + "_hat", val, F_and([F_not(guard_fo), F_atom(w_var)]), prefix + "h")
    abp = prefix + "_abp"
    return ("block", bid, [w_var], [abp], [
        bhat,
        F_imp(F_not(guard_fo), F_iff(F_atom(w_var), F_not(F_atom(abp)))),
        F_imp(guard_fo, F_not(F_atom(abp))),
    ])


def check_oracle_gates_and_d2():
    all_o = [(0, 0), (0, 1), (1, 0), (1, 1)]
    p_names = ["u0", "q", "w", "g"]
    # Lemma 1: u0=1 -> B_hat(q, w) <=> (w -> O(q))
    l1_cnt = 0
    for o_tt in all_o:
        bhat = build_bhat_oracle("BH", "q", F_atom("w"), o_tt, "l1")
        for qv in (0, 1):
            for wv in (0, 1):
                got = eval_block(bhat, {"u0": 1, "q": qv, "w": wv, "g": 0}, p_names, True)
                exp = 1 if (wv == 0 or o_tt[qv] == 1) else 0
                if got != exp:
                    raise AssertionError("Lemma 1 mismatch")
                l1_cnt = l1_cnt + 1
    # Lemma 2: u0=1 -> g=1 => True; g=0 => (w == O(q))
    l2_cnt = 0
    for o_tt in all_o:
        bp = build_bprime_oracle("BP", "q", "w", F_atom("g"), o_tt, "l2")
        for gv in (0, 1):
            for qv in (0, 1):
                for wv in (0, 1):
                    got = eval_block(bp, {"u0": 1, "q": qv, "w": wv, "g": gv}, p_names, True)
                    exp = 1 if gv == 1 else (1 if wv == o_tt[qv] else 0)
                    if got != exp:
                        raise AssertionError("Lemma 2 mismatch")
                    l2_cnt = l2_cnt + 1
    # Theorem C k=1: D_2^EXP (both 2-block and merged 1-block!)
    p_d2 = ["u0", "q1", "q2", "w1", "w2"]
    d2_cnt = 0
    for o1 in all_o:
        for o2 in all_o:
            bp1 = build_bprime_oracle("D1", "q1", "w1", F_const(0), o1, "d1")
            bp2 = build_bprime_oracle("D2", "q2", "w2", F_const(0), o2, "d2")
            bh1 = build_bhat_oracle("DH1", "q1", F_atom("w1"), o1, "m1")
            bh2 = build_bhat_oracle("DH2", "q2", F_atom("w2"), o2, "m2")
            merged = ("block", "DM", ["w1", "w2"], ["ma1", "ma2"], [
                bh1, bh2,
                F_iff(F_atom("w1"), F_not(F_atom("ma1"))),
                F_iff(F_atom("w2"), F_not(F_atom("ma2"))),
            ])
            for q1 in (0, 1):
                for q2 in (0, 1):
                    nu = {"u0": 1, "q1": q1, "q2": q2, "w1": 1, "w2": 0}
                    got2 = eval_nat([bp1, bp2], nu, p_d2)
                    gotm = eval_block(merged, nu, p_d2, True)
                    exp = 1 if (o1[q1] == 1 and o2[q2] == 0) else 0
                    if got2 != exp or gotm != exp:
                        raise AssertionError("D2 mismatch")
                    d2_cnt = d2_cnt + 1
    print("ORACLE_GATES_AND_D2_OK l1=" + str(l1_cnt) + " l2=" + str(l2_cnt) + " d2=" + str(d2_cnt))


# ---------------------------------------------------------------------------
# Suite 4: Theorem C k=2 (shifted Wagner + B_top)
# ---------------------------------------------------------------------------

def check_shifted_wagner():
    # t=2: all 16 Boolean functions R: {0,1}^2 -> {0,1} x all 4 oracle vectors
    checked_2 = 0
    for r_bits in all_bit_tuples(4):
        r_map = {}
        pairs = all_bit_tuples(2)
        for i in range(4):
            r_map[pairs[i]] = r_bits[i]
        for t_vec in pairs:
            # Compute O'(i) for i=1..6 (m=3)
            op = []
            for i in range(1, 7):
                if i == 1:
                    op.append(1)
                else:
                    found = 0
                    for s_vec in pairs:
                        sub_ok = True
                        sz = 0
                        for j in range(2):
                            if s_vec[j] == 1:
                                sz = sz + 1
                                if t_vec[j] == 0:
                                    sub_ok = False
                        if sub_ok and (sz + sz + r_map[s_vec] >= i - 1):
                            found = 1
                            break
                    op.append(found)
            # Check monotone decreasing
            for i in range(5):
                if op[i] < op[i + 1]:
                    raise AssertionError("Wagner O' not monotone")
            # Count 1s
            cnt = 0
            for v in op:
                cnt = cnt + v
            if is_even_count(cnt) != (r_map[t_vec] == 1):
                raise AssertionError("Wagner parity mismatch t=2")
            # Check no-(1,0)-pair equivalence
            has_10 = False
            for k in range(3):
                if op[k + k] == 1 and op[k + k + 1] == 0:
                    has_10 = True
            if (not has_10) != is_even_count(cnt):
                raise AssertionError("Wagner pair mismatch t=2")
            checked_2 = checked_2 + 1

    # t=3: 8 sample R functions (const0, const1, AND, OR, XOR, maj, only_101, not_010) x all 8 t_vec
    triples = all_bit_tuples(3)
    sample_r = [
        lambda s: 0,
        lambda s: 1,
        lambda s: 1 if (s[0] == 1 and s[1] == 1 and s[2] == 1) else 0,
        lambda s: 1 if (s[0] == 1 or s[1] == 1 or s[2] == 1) else 0,
        lambda s: 1 if is_even_count(s[0] + s[1] + s[2]) else 0,
        lambda s: 1 if (s[0] + s[1] + s[2] >= 2) else 0,
        lambda s: 1 if s == (1, 0, 1) else 0,
        lambda s: 0 if s == (0, 1, 0) else 1,
    ]
    checked_3 = 0
    for r_fn in sample_r:
        for t_vec in triples:
            op = []
            for i in range(1, 9):
                if i == 1:
                    op.append(1)
                else:
                    found = 0
                    for s_vec in triples:
                        sub_ok = True
                        sz = 0
                        for j in range(3):
                            if s_vec[j] == 1:
                                sz = sz + 1
                                if t_vec[j] == 0:
                                    sub_ok = False
                        if sub_ok and (sz + sz + r_fn(s_vec) >= i - 1):
                            found = 1
                            break
                    op.append(found)
            for i in range(7):
                if op[i] < op[i + 1]:
                    raise AssertionError("Wagner t=3 not monotone")
            cnt = 0
            for v in op:
                cnt = cnt + v
            if is_even_count(cnt) != (r_fn(t_vec) == 1):
                raise AssertionError("Wagner parity mismatch t=3")
            checked_3 = checked_3 + 1
    return (checked_2, checked_3)


def eq_s_formula(s_names, val):
    bits = int_to_bits_msb(val, len(s_names))
    lits = []
    for i in range(len(s_names)):
        if bits[i] == 1:
            lits.append(F_atom(s_names[i]))
        else:
            lits.append(F_not(F_atom(s_names[i])))
    return F_and(lits)


def check_btop_k2():
    c2, c3 = check_shifted_wagner()
    # m = 2 (2m = 4 monotone instances): s in {0, 1, 2} (2 bits: s0, s1; value 3 excluded!)
    s_names = ["s0", "s1"]
    p_names = ["u0", "s0", "s1", "w1", "w2"]
    monotone_vecs = [
        (1, 1, 1, 1),
        (1, 1, 1, 0),
        (1, 1, 0, 0),
        (1, 0, 0, 0),
        (0, 0, 0, 0),
    ]
    checked = 0
    for vec in monotone_vecs:
        items = [
            F_or([eq_s_formula(s_names, 0), eq_s_formula(s_names, 1), eq_s_formula(s_names, 2)]),
            F_iff(eq_s_formula(s_names, 0), F_atom("ab_top")),
        ]
        for k in (1, 2):
            odd_val = vec[k + k - 2]
            even_val = vec[k + k - 1]
            s_eq_k = eq_s_formula(s_names, k)
            items.append(build_bhat_const_oracle("BO_" + str(k), odd_val, s_eq_k, "o" + str(k)))
            items.append(build_bprime_const_oracle("BE_" + str(k), even_val, "w" + str(k), F_not(s_eq_k), "e" + str(k)))
        btop = ("block", "BTOP", s_names, ["ab_top"], items)
        nu = {"u0": 1, "s0": 0, "s1": 0, "w1": 0, "w2": 0}
        got = eval_block(btop, nu, p_names, True)
        cnt = vec[0] + vec[1] + vec[2] + vec[3]
        exp = 1 if is_even_count(cnt) else 0
        if got != exp:
            raise AssertionError("B_top mismatch on " + str(vec) + " got=" + str(got) + " exp=" + str(exp))
        checked = checked + 1
    print("THEOREM_C_K2_WAGNER_OK wagner_t2=" + str(c2) + " wagner_t3=" + str(c3) + " btop_vecs=" + str(checked))


# ---------------------------------------------------------------------------
# Suite 5: Theorem C unbounded k (T''_n lifting Theorem 4.11 + Savitch)
# ---------------------------------------------------------------------------

def build_t_double_prime(n, psi_w_builder, q_var, o_tt, guard_phig=False):
    # n=1 (depth 2) or any even n >= 2 (depth n+1); X_i = ["x" + str(i)], X_{n+1} = ["x" + str(n+1)]
    # W = ["w1"], guard = (x_n and v)
    guard = F_and([F_atom("x" + str(n)), F_atom("v")])
    phi_w = F_or([psi_w_builder(), F_atom("u"), guard])
    if n == 1:
        phi_w = F_and([phi_w, F_imp(guard, F_atom("u"))])
    bp = build_bprime_oracle("BPO_n" + str(n) + ("g" if guard_phig else ""), q_var, "w1", guard, o_tt, "to")
    phi_g_core = F_iff(F_atom("abn1"), F_not(F_atom("abn1p")))
    phi_g = F_imp(guard, phi_g_core) if guard_phig else phi_g_core
    phi_c = F_imp(F_not(guard), F_iff(F_atom("x" + str(n + 1)), F_atom("abn1")))
    if n == 1:
        return ("block", "T1_top", ["x1", "x2", "w1", "u", "v"], ["ab1", "abn1", "abn1p"], [
            phi_w, F_iff(F_atom("u"), F_atom("ab1")), bp, phi_g, phi_c,
        ])
    cur = ("block", "T1_n" + str(n), ["x1", "w1", "u"], ["ab1"], [
        phi_w,
        F_iff(F_atom("u"), F_atom("ab1")),
        bp,
    ])
    j = 2
    while j <= n - 1:
        c_vars = ["x" + str(i) for i in range(1, j + 1)] + ["w1", "u"]
        ab_name = "ab" + str(j)
        if is_even_count(j):
            phi_u = F_iff(F_atom("u"), F_not(F_atom(ab_name)))
        else:
            phi_u = F_iff(F_atom("u"), F_atom(ab_name))
        cur = ("block", "T" + str(j) + "_n" + str(n), c_vars, [ab_name], [cur, phi_u])
        j = j + 1
    top_c = ["x" + str(i) for i in range(1, n + 2)] + ["w1", "u", "v"]
    top_ab = "ab" + str(n)
    top_phi_u = F_iff(F_atom("u"), F_not(F_atom(top_ab)))
    return ("block", "T" + str(n) + "_top", top_c, [top_ab, "abn1", "abn1p"], [
        cur, top_phi_u, phi_g, phi_c,
    ])


def eval_qbf_oracle(n, psi_fn, q_idx_fn, o_tt):
    if n == 1:
        # Phi = forall x2 exists x1 psi(x1, x2, O(q))
        for x2 in (0, 1):
            ex1 = False
            for x1 in (0, 1):
                qv = q_idx_fn(x1, x2, 0)
                if psi_fn(x1, x2, 0, o_tt[qv]) == 1:
                    ex1 = True
                    break
            if not ex1:
                return 0
        return 1
    # n == 2: Phi = exists x3 forall x2 exists x1 psi(x1, x2, x3, O(q))
    for x3 in (0, 1):
        all2 = True
        for x2 in (0, 1):
            ex1 = False
            for x1 in (0, 1):
                qv = q_idx_fn(x1, x2, x3)
                if psi_fn(x1, x2, x3, o_tt[qv]) == 1:
                    ex1 = True
                    break
            if not ex1:
                all2 = False
                break
        if all2:
            return 1
    return 0


def check_unbounded_k_and_savitch():
    # n=1 (odd): M |= T''_1 <=> ¬Phi
    # Test all 4 non-trivial oracle functions O(x2) across 4 psi_w formulas
    all_o = [(0, 0), (0, 1), (1, 0), (1, 1)]
    psi1_specs = [
        (lambda: F_iff(F_atom("x1"), F_atom("w1")), lambda x1, x2, x3, w: 1 if x1 == w else 0),
        (lambda: F_and([F_atom("x1"), F_iff(F_atom("x2"), F_atom("w1"))]), lambda x1, x2, x3, w: 1 if (x1 == 1 and x2 == w) else 0),
        (lambda: F_and([F_atom("x2"), F_atom("w1")]), lambda x1, x2, x3, w: 1 if (x2 == 1 and w == 1) else 0),
        (lambda: F_or([F_not(F_atom("x2")), F_atom("w1")]), lambda x1, x2, x3, w: 1 if (x2 == 0 or w == 1) else 0),
    ]
    cnt_n1 = 0
    for o_tt in all_o:
        for bld, fn in psi1_specs:
            t1 = build_t_double_prime(1, bld, "x2", o_tt)
            nu = {"x1": 1, "x2": 0, "w1": 0, "u": 1, "v": 1, "u0": 1}
            got = eval_block(t1, nu, ["x1", "x2", "w1", "u", "v", "u0"], True)
            phi = eval_qbf_oracle(1, fn, lambda x1, x2, x3: x2, o_tt)
            exp = 1 - phi
            if got != exp:
                raise AssertionError("T''_1 mismatch o=" + str(o_tt) + " got=" + str(got) + " exp=" + str(exp))
            cnt_n1 = cnt_n1 + 1

    # n=2 (even): M |= T''_2 <=> Phi = exists x3 forall x2 exists x1 psi(x1, x2, x3, O(x1))
    # (Tests oracle depending on innermost floating variable x1!)
    psi2_specs = [
        (lambda: F_and([F_iff(F_atom("x1"), F_atom("x3")), F_iff(F_atom("x2"), F_atom("w1"))]),
         lambda x1, x2, x3, w: 1 if (x1 == x3 and x2 == w) else 0),
        (lambda: F_iff(F_atom("x2"), F_and([F_atom("x1"), F_atom("w1")])),
         lambda x1, x2, x3, w: 1 if (x2 == (1 if (x1 == 1 and w == 1) else 0)) else 0),
        (lambda: F_or([F_and([F_atom("x3"), F_atom("w1")]), F_and([F_not(F_atom("x3")), F_iff(F_atom("x1"), F_atom("x2"))])]),
         lambda x1, x2, x3, w: 1 if ((x3 == 1 and w == 1) or (x3 == 0 and x1 == x2)) else 0),
        (lambda: F_and([F_iff(F_atom("x1"), F_not(F_atom("x2"))), F_iff(F_atom("x3"), F_atom("w1"))]),
         lambda x1, x2, x3, w: 1 if (x1 != x2 and x3 == w) else 0),
    ]
    cnt_n2 = 0
    for o_tt in all_o:
        for bld, fn in psi2_specs:
            t2 = build_t_double_prime(2, bld, "x1", o_tt)
            nu = {"x1": 1, "x2": 1, "x3": 0, "w1": 0, "u": 0, "v": 1, "u0": 1}
            got = eval_block(t2, nu, ["x1", "x2", "x3", "w1", "u", "v", "u0"], True)
            exp = eval_qbf_oracle(2, fn, lambda x1, x2, x3: x1, o_tt)
            if got != exp:
                raise AssertionError("T''_2 mismatch o=" + str(o_tt) + " got=" + str(got) + " exp=" + str(exp))
            if eval_block(t2, nu, ["x1", "x2", "x3", "w1", "u", "v", "u0"], True, {}) != exp:
                raise AssertionError("memo mismatch on T''_2")
            cnt_n2 = cnt_n2 + 1

    # Erratum (ii): guarded phi_g falsely rejects valid witness on Phi = exists x3 forall x2 exists x1 (x3)
    t2_buggy = build_t_double_prime(2, lambda: F_atom("x3"), "x1", (0, 0), guard_phig=True)
    t2_fixed = build_t_double_prime(2, lambda: F_atom("x3"), "x1", (0, 0), guard_phig=False)
    nu2 = {"x1": 1, "x2": 1, "x3": 0, "w1": 0, "u": 0, "v": 1, "u0": 1}
    p2 = ["x1", "x2", "x3", "w1", "u", "v", "u0"]
    if eval_block(t2_buggy, nu2, p2, True, {}) != 0:
        raise AssertionError("buggy guarded phi_g did not fail as expected")
    if eval_block(t2_fixed, nu2, p2, True, {}) != 1:
        raise AssertionError("unconditional phi_g failed on exists x3 (x3)")

    # n=4 (depth 5, exercising intermediate blocks T''_2 and T''_3) via memoized exact evaluator
    p4 = ["x1", "x2", "x3", "x4", "x5", "w1", "u", "v", "u0"]
    nu4 = {"x1": 1, "x2": 1, "x3": 1, "x4": 1, "x5": 0, "w1": 0, "u": 0, "v": 1, "u0": 1}
    def eval_qbf4(psi_fn, o_tt):
        for x5 in (0, 1):
            ok4 = True
            for x4 in (0, 1):
                ok3 = False
                for x3 in (0, 1):
                    ok2 = True
                    for x2 in (0, 1):
                        ok1 = False
                        for x1 in (0, 1):
                            if psi_fn(x1, x2, x3, x4, x5, o_tt[x1]) == 1:
                                ok1 = True
                                break
                        if not ok1:
                            ok2 = False
                            break
                    if ok2:
                        ok3 = True
                        break
                if not ok3:
                    ok4 = False
                    break
            if ok4:
                return 1
        return 0

    psi4_specs = [
        (lambda: F_atom("x2"), lambda x1, x2, x3, x4, x5, w: x2),
        (lambda: F_and([F_iff(F_atom("x3"), F_atom("x4")), F_iff(F_atom("x5"), F_atom("w1"))]),
         lambda x1, x2, x3, x4, x5, w: 1 if (x3 == x4 and x5 == w) else 0),
        (lambda: F_or([F_iff(F_atom("x2"), F_atom("x1")), F_and([F_atom("x4"), F_not(F_atom("x3"))]), F_atom("w1")]),
         lambda x1, x2, x3, x4, x5, w: 1 if (x2 == x1 or (x4 == 1 and x3 == 0) or w == 1) else 0),
    ]
    cnt_n4 = 0
    for bld, fn in psi4_specs:
        for o_tt in all_o:
            t4 = build_t_double_prime(4, bld, "x1", o_tt, guard_phig=False)
            got4 = eval_block(t4, nu4, p4, True, {})
            exp4 = eval_qbf4(fn, o_tt)
            if got4 != exp4:
                raise AssertionError("T''_4 mismatch o=" + str(o_tt) + " got=" + str(got4) + " exp=" + str(exp4))
            cnt_n4 = cnt_n4 + 1

    # Single-call multiplexed Savitch AST: verify linear formula size 1 + 7*d and BFS match
    def ast_size(f):
        tag = f[0]
        if tag == "const" or tag == "atom":
            return 1
        if tag == "not":
            return 1 + ast_size(f[1])
        total = 1
        if tag == "and" or tag == "or":
            for sub in f[1]:
                total = total + ast_size(sub)
            return total
        return 1 + ast_size(f[1]) + ast_size(f[2])

    def build_mux_chain(depth, init_f):
        cur = init_f
        for d in range(1, depth + 1):
            b = F_atom("b" + str(d))
            mid = F_atom("m" + str(d))
            cur = F_or([F_and([F_not(b), cur]), F_and([b, mid])])
        return cur

    # mux(b, cur, mid) = (¬b & cur) | (b & mid): adds 7 AST nodes per level (or, and, not, b, and, b, mid)
    sz3 = ast_size(build_mux_chain(3, F_atom("e0")))
    sz10 = ast_size(build_mux_chain(10, F_atom("e0")))
    if sz3 != 22 or sz10 != 71:
        raise AssertionError("mux AST size mismatch: " + str(sz3) + "," + str(sz10))

    # Build unfolded 3-bit multiplexed endpoint ASTs for depth=3 (8-node digraph, single-call form)
    def build_mux_endpoints(depth, src_bits, dst_bits):
        e1 = [F_const(v) for v in src_bits]
        e2 = [F_const(v) for v in dst_bits]
        d = depth
        while d >= 1:
            b = F_atom("b" + str(d))
            ne1 = []
            ne2 = []
            for i in range(3):
                m = F_atom("m" + str(d) + "_" + str(i))
                ne1.append(F_or([F_and([F_not(b), e1[i]]), F_and([b, m])]))
                ne2.append(F_or([F_and([F_not(b), m]), F_and([b, e2[i]])]))
            e1 = ne1
            e2 = ne2
            d = d - 1
        return e1, e2

    def eval_mux_qbf(depth, e1_ast, e2_ast, env, o_fn):
        if depth == 0:
            u_val = eval_formula(e1_ast[0], env) * 4 + eval_formula(e1_ast[1], env) * 2 + eval_formula(e1_ast[2], env)
            v_val = eval_formula(e2_ast[0], env) * 4 + eval_formula(e2_ast[1], env) * 2 + eval_formula(e2_ast[2], env)
            return step_edge(u_val, v_val, o_fn)
        for mid_bits in all_bit_tuples(3):
            env["m" + str(depth) + "_0"] = mid_bits[0]
            env["m" + str(depth) + "_1"] = mid_bits[1]
            env["m" + str(depth) + "_2"] = mid_bits[2]
            ok_all = True
            for bv in (0, 1):
                env["b" + str(depth)] = bv
                if not eval_mux_qbf(depth - 1, e1_ast, e2_ast, env, o_fn):
                    ok_all = False
                    break
            if ok_all:
                return True
        return False

    # Also test Savitch midpoint recursion equivalence to BFS on 8-node oracle-gated digraph
    # Edges gated by O(u) in {0,1} (parity/threshold)
    def step_edge(u, v, o_fn):
        if u == v:
            return True
        if u == 0 and v == 1 and o_fn(0) == 1:
            return True
        if u == 0 and v == 2 and o_fn(0) == 0:
            return True
        if u == 1 and v == 3:
            return True
        if u == 2 and v == 4:
            return True
        if u == 3 and v == 5 and o_fn(3) == 1:
            return True
        if u == 4 and v == 5 and o_fn(4) == 1:
            return True
        if u == 5 and v == 6:
            return True
        if u == 6 and v == 7 and o_fn(6) == 1:
            return True
        return False

    def savitch_reach(u, v, depth, o_fn):
        if depth == 0:
            return step_edge(u, v, o_fn)
        for mid in range(8):
            ok_both = True
            for b in (0, 1):
                if b == 0 and not savitch_reach(u, mid, depth - 1, o_fn):
                    ok_both = False
                    break
                if b == 1 and not savitch_reach(mid, v, depth - 1, o_fn):
                    ok_both = False
                    break
            if ok_both:
                return True
        return False

    def bfs_reach(src, dst, o_fn):
        seen = {src: 1}
        queue = [src]
        head = 0
        while head < len(queue):
            cur = queue[head]
            head = head + 1
            if cur == dst:
                return True
            for nxt in range(8):
                if nxt not in seen and step_edge(cur, nxt, o_fn):
                    seen[nxt] = 1
                    queue.append(nxt)
        return False

    sav_cnt = 0
    for bits in all_bit_tuples(4):
        def cur_o(node, bb=bits):
            if node == 0:
                return bb[0]
            if node == 3:
                return bb[1]
            if node == 4:
                return bb[2]
            return bb[3]
        for dst in (5, 7):
            e1_a, e2_a = build_mux_endpoints(3, int_to_bits_msb(0, 3), int_to_bits_msb(dst, 3))
            got_mux = eval_mux_qbf(3, e1_a, e2_a, {}, cur_o)
            got_rec = savitch_reach(0, dst, 3, cur_o)
            got_bfs = bfs_reach(0, dst, cur_o)
            if got_mux != got_bfs or got_rec != got_bfs:
                raise AssertionError("Savitch mismatch")
            sav_cnt = sav_cnt + 1

    print("THEOREM_C_UNBOUNDED_K_OK n1_cases=" + str(cnt_n1) + " n2_cases=" + str(cnt_n2)
          + " n4_cases=" + str(cnt_n4) + " phig_bug=1 mux_sz=22,71 savitch=" + str(sav_cnt))


def main():
    audit_self()
    check_prose_typo()
    check_theorem_a()
    check_theorem_b()
    check_oracle_gates_and_d2()
    check_btop_k2()
    check_unbounded_k_and_savitch()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
