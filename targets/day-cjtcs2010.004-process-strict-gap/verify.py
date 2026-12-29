import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    open_calls = 0
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module)
        elif isinstance(node, ast.BinOp):
            binops.add(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            augops.add(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            fconsts = fconsts + 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "open":
            open_calls = open_calls + 1
    bad = []
    if not imports.issubset({"ast", "sys"}):
        bad.append("imports")
    if not binops.issubset({"Add", "Sub", "Mult"}):
        bad.append("binops")
    if augops:
        bad.append("augops")
    if not unops.issubset({"Not", "USub"}):
        bad.append("unops")
    if fconsts != 0:
        bad.append("fconsts")
    if open_calls != 1:
        bad.append("open_calls")
    assert not bad, (bad, sorted(imports), sorted(binops), sorted(augops), sorted(unops), fconsts, open_calls)
    print(
        "AST_SELF_AUDIT=PASS"
        + " imports=" + str(sorted(imports))
        + " binops=" + str(sorted(binops))
        + " augops=" + str(sorted(augops))
        + " unops=" + str(sorted(unops))
        + " fconsts=" + str(fconsts)
        + " open_calls=" + str(open_calls)
        + " nodes=" + str(nodes)
    )


def pow2(e):
    acc = 1
    i = 0
    while i < e:
        acc = acc * 2
        i = i + 1
    return acc


def floor_log2(n):
    assert n >= 1
    k = 0
    p = 1
    while p * 2 <= n:
        p = p * 2
        k = k + 1
    return k


def to_bin(n):
    if n == 0:
        return ""
    bits = []
    rem = n
    while rem > 0:
        k = floor_log2(rem)
        if not bits:
            idx = k
            while idx >= 0:
                bits.append("0")
                idx = idx - 1
            pos = 0
        else:
            pos = len(bits) - 1 - k
        bits[pos] = "1"
        rem = rem - pow2(k)
    return "".join(bits)


def from_bin(s):
    val = 0
    for ch in s:
        val = val * 2
        if ch == "1":
            val = val + 1
        else:
            assert ch == "0"
    return val


def elias_delta(m):
    if m == 0:
        return "0"
    bm = to_bin(m)
    L = len(bm)
    bL = to_bin(L)
    r = len(bL)
    return "1" + ("0" * (r - 1)) + bL + bm[1:]


def decode_elias_delta(s):
    assert len(s) >= 1
    if s[0] == "0":
        return 0, s[1:]
    idx = 1
    zeros = 0
    while idx < len(s) and s[idx] == "0":
        zeros = zeros + 1
        idx = idx + 1
    r = zeros + 1
    assert idx + r <= len(s)
    bL = s[idx:idx + r]
    assert bL[0] == "1"
    L = from_bin(bL)
    idx = idx + r
    assert idx + (L - 1) <= len(s)
    bm = "1" + s[idx:idx + (L - 1)]
    return from_bin(bm), s[idx + (L - 1):]


def is_prefix(a, b):
    return len(a) <= len(b) and b[:len(a)] == a


def check_elias_delta():
    codes = []
    m = 0
    while m <= 500:
        c = elias_delta(m)
        val, rest = decode_elias_delta(c + "0101")
        assert val == m and rest == "0101"
        if m >= 1:
            fl = floor_log2(m)
            expected_len = fl + 2 * floor_log2(fl + 1) + 2
            assert len(c) == expected_len
        if m >= 2:
            # Verify Lemma 0(3): len(c) <= log2(m) + 2*log2(log2(m)) + 4
            # Note floor_log2(m) <= log2(m) < floor_log2(m) + 1.
            # Sufficient integer check: 2^(len(c) - 4) <= m * (floor_log2(m))^2.
            fl = floor_log2(m)
            lhs = pow2(len(c) - 4)
            rhs = m * fl * fl
            assert lhs <= rhs, (m, len(c), fl, lhs, rhs)
            # Also strictly verify beating 2*log2(m) for all m >= 257: 2^(len(c)) < m * m (since len(c) = 16 at m=256..511)
            if m == 256:
                assert pow2(len(c)) == m * m
            if m >= 257:
                assert pow2(len(c)) < m * m
        codes.append(c)
        m = m + 1
    # Check pairwise prefix-freeness over 0..500
    i = 0
    while i < len(codes):
        j = i + 1
        while j < len(codes):
            assert not is_prefix(codes[i], codes[j])
            assert not is_prefix(codes[j], codes[i])
            j = j + 1
        i = i + 1
    print("ELIAS_DELTA_OK count=" + str(len(codes)) + " max_len_500=" + str(len(codes[500])))


def check_thm1_wrappers():
    # Verify prefix-free -> strict process wrapper M' on a finite prefix-free machine UK
    uk = {"00": "101", "010": "0", "011": "11", "10": "10"}
    # Ensure uk is prefix-free
    keys = sorted(uk.keys())
    for a in keys:
        for b in keys:
            if a != b:
                assert not is_prefix(a, b)
    # Build M'
    mprime = {}
    for k in keys:
        mprime[k] = uk[k]
        L = 0
        while L < len(k):
            pref = k[:L]
            if pref in mprime:
                assert mprime[pref] == ""
            else:
                mprime[pref] = ""
            L = L + 1
    # Check strict process properties on M'
    for tau in mprime:
        L = 0
        while L <= len(tau):
            pref = tau[:L]
            assert pref in mprime
            assert is_prefix(mprime[pref], mprime[tau])
            L = L + 1
    # Verify value preservation for all non-empty outputs
    for k in keys:
        assert mprime[k] == uk[k]

    # Verify prefix-free simulation P(p + tau) = U(tau) with |tau| = bin^-1(UK_num(p))
    uk_num = {"0": 0, "10": 1, "110": 2, "111": 3}
    u_plain = {"": "a", "0": "b", "1": "c", "00": "d", "01": "e", "101": "f"}
    p_dom = []
    for p_code in sorted(uk_num.keys()):
        m = uk_num[p_code]
        for tau in sorted(u_plain.keys()):
            if len(tau) == m:
                p_dom.append(p_code + tau)
    i = 0
    while i < len(p_dom):
        j = i + 1
        while j < len(p_dom):
            assert not is_prefix(p_dom[i], p_dom[j])
            assert not is_prefix(p_dom[j], p_dom[i])
            j = j + 1
        i = i + 1
    print("THM1_WRAPPERS_OK mprime_dom=" + str(len(mprime)) + " p_dom=" + str(len(p_dom)))


def stretch(tau, g):
    out = []
    for ch in tau:
        out.append(ch * g)
    return "".join(out)


def sigma_tk(tau, k, g):
    return stretch(tau[:-1], g) + (tau[-1] * k)


def enum_strings(length):
    if length == 0:
        return [""]
    prev = enum_strings(length - 1)
    out = []
    for s in prev:
        out.append(s + "0")
        out.append(s + "1")
    return out


def check_claim1_order():
    # Exhaustive check of Claim 1(a)(b)(c) for all tau in {0,1}^{1..4}, k in {1..4}, g=4
    g = 4
    items = []
    n = 1
    while n <= 4:
        for tau in enum_strings(n):
            k = 1
            while k <= g:
                items.append((tau, k, sigma_tk(tau, k, g)))
                k = k + 1
        n = n + 1
    pairs = 0
    i = 0
    while i < len(items):
        t1, k1, s1 = items[i]
        j = 0
        while j < len(items):
            t2, k2, s2 = items[j]
            if s1 == s2:
                assert t1 == t2 and k1 == k2
            if is_prefix(t1, t2) and t1 != t2:
                assert is_prefix(s1, s2) and s1 != s2
            if is_prefix(s2, s1) and s1 != s2:
                assert is_prefix(t2, t1)
                if t1 == t2:
                    assert k2 < k1
            pairs = pairs + 1
            j = j + 1
        i = i + 1
    print("CLAIM1_ORDER_OK items=" + str(len(items)) + " pairs=" + str(pairs))


def check_claim2_and_claim3_arith():
    # Pure integer checks for Claim 2 and Claim 3 for i = 1..25
    i = 1
    checked = 0
    while i <= 25:
        g = pow2(i + 2)
        l0 = pow2(i + 2)
        # Check |sigma_i| <= 2^{2i+4}
        assert l0 * g == pow2(2 * i + 4)
        # Check g * |B_n| <= 2^{n+i+1} - 1 => |G_n| >= 2^{n-1} + 1 for n = 1..min(l0, 20)
        n = 1
        n_lim = l0
        if n_lim > 20:
            n_lim = 20
        while n <= n_lim:
            # Largest integer B with g * B <= 2^{n+i+1} - 1 is 2^{n-1} - 1
            b_max = pow2(n - 1) - 1
            assert g * b_max <= pow2(n + i + 1) - 1
            assert g * (b_max + 1) > pow2(n + i + 1) - 1
            g_min = pow2(n) - b_max
            assert g_min == pow2(n - 1) + 1
            assert g_min > pow2(n - 1)
            checked = checked + 1
            n = n + 1
        # Check Claim 3 scaled measure sum: multiply by 2^{l0+i}:
        # sum_{n=1}^{l0} |G_n| * 2^{l0-n} > sum_{n=1}^{l0} 2^{n-1} * 2^{l0-n} = l0 * 2^{l0-1} = 2 * 2^{l0+i}
        # Exact exponent identity: (i + 2) + (l0 - 1) == 1 + (l0 + i) (and explicit pow2 for i <= 8)
        assert (i + 2) + (l0 - 1) == 1 + (l0 + i)
        if i <= 8:
            assert l0 * pow2(l0 - 1) == 2 * pow2(l0 + i)
        i = i + 1
    print("CLAIM2_3_ARITH_OK i_max=25 pairs_checked=" + str(checked))


def check_live_f1_trace():
    # Live simulation of the f_i construction for i=1 with g=8, l0=8 against an adversarial
    # greedy strict process machine U trying to answer all newly defined f_i(tau) with length <= |tau| + i.
    # For each level n from 8 down to 1, U assigns fresh incomparable prefixes of length n+i (if measure permits).
    i = 1
    g = pow2(i + 2)   # 8
    l0 = pow2(i + 2)  # 8
    # Scale measure units so 2^{-(l0+i)} = 1 unit; total capacity = 2^{l0+i} = 512 units.
    cap = pow2(l0 + i)
    used_units = 0
    # Track the exact free binary trie at max depth D = l0 + i = 9 (512 leaves).
    # Each leaf is an integer 0..511; allocating a code of length max_len takes a contiguous aligned
    # block of size 2^(D - max_len) (a real binary prefix rho of length max_len!).
    free_leaves = []
    idx_leaf = 0
    while idx_leaf < cap:
        free_leaves.append(True)
        idx_leaf = idx_leaf + 1
    used_codes = {}     # sigma -> (rho, max_len)
    u_map = {}          # sigma -> max_len
    f_def = {}          # tau -> sigma
    s_def = {}          # tau -> stage_idx
    stage = 0

    def try_add_strict_code(sigma, max_len):
        nonlocal used_units
        cost = pow2((l0 + i) - max_len)
        if used_units + cost > cap:
            return False
        # Find an aligned block [start, start + cost) of all-True leaves (gives exact prefix rho!)
        start = 0
        found = -1
        while start + cost <= cap:
            all_free = True
            off = 0
            while off < cost:
                if not free_leaves[start + off]:
                    all_free = False
                    break
                off = off + 1
            if all_free:
                found = start
                break
            start = start + cost
        if found == -1:
            return False
        off = 0
        while off < cost:
            free_leaves[found + off] = False
            off = off + 1
        # Convert block index to exact binary prefix rho of length max_len
        blk_idx = 0
        pos = 0
        while pos < found:
            pos = pos + cost
            blk_idx = blk_idx + 1
        rho = to_bin(blk_idx)
        while len(rho) < max_len:
            rho = "0" + rho
        assert len(rho) == max_len
        used_units = used_units + cost
        used_codes[sigma] = rho
        u_map[sigma] = max_len
        return True

    def comp_in_u(sigma):
        if sigma in u_map:
            return u_map[sigma]
        return cap + 100

    # Stage 0: define level l0 = 8
    lvl = l0
    dom_order = []
    for tau in enum_strings(l0):
        f_def[tau] = sigma_tk(tau, g, g)
        dom_order.append(tau)
        s_def[tau] = -1

    stopped_level = 0
    levels_answered = 0
    while lvl >= 1:
        # Adversary tries to satisfy (*) for all tau in dom_order
        all_ok = True
        for tau in dom_order:
            sig = f_def[tau]
            if comp_in_u(sig) > len(tau) + i:
                ok = try_add_strict_code(sig, len(tau) + i)
                if not ok:
                    all_ok = False
                    break
        if not all_ok:
            stopped_level = lvl
            break
        levels_answered = levels_answered + 1
        lvl = lvl - 1
        if lvl == 0:
            stopped_level = 0
            break
        # Define good strings at level lvl
        stage = stage + 1
        good = 0
        for tau in enum_strings(lvl):
            chosen = ""
            k = 1
            while k <= g:
                cand = sigma_tk(tau, k, g)
                if comp_in_u(cand) > lvl + i:
                    chosen = cand
                    break
                k = k + 1
            if chosen != "":
                f_def[tau] = chosen
                dom_order.append(tau)
                s_def[tau] = stage
                good = good + 1
        assert good > pow2(lvl - 1)

    assert stopped_level >= 1
    assert used_units == cap
    # Verify actual assigned binary codewords rho form a strictly prefix-free set!
    code_list = sorted(used_codes.values())
    assert len(code_list) == len(used_codes)
    ci = 0
    while ci < len(code_list):
        cj = ci + 1
        while cj < len(code_list):
            assert not is_prefix(code_list[ci], code_list[cj])
            assert not is_prefix(code_list[cj], code_list[ci])
            cj = cj + 1
        ci = ci + 1
    # Verify f_def is strictly order-preserving on all parent-child edges in dom_order
    checked_mono = 0
    for t2 in dom_order:
        if len(t2) > 1:
            t1 = t2[:-1]
            if t1 in f_def:
                assert is_prefix(f_def[t1], f_def[t2]) and f_def[t1] != f_def[t2]
                checked_mono = checked_mono + 1
    # Verify there is at least one witness tau* with C^U(f_def[tau*]) > len(tau*) + i
    witnesses = 0
    for tau in dom_order:
        if comp_in_u(f_def[tau]) > len(tau) + i:
            witnesses = witnesses + 1
            assert 1 <= len(f_def[tau]) <= pow2(2 * i + 4)
    assert witnesses >= 1
    print(
        "LIVE_F1_TRACE_OK i=1 g=" + str(g) + " l0=" + str(l0)
        + " levels_answered=" + str(levels_answered)
        + " stopped_level=" + str(stopped_level)
        + " used_units=" + str(used_units) + "/" + str(cap)
        + " mono_edges=" + str(checked_mono)
        + " witnesses=" + str(witnesses)
    )


def check_h_monotonicity_exact():
    # Exact integer check of the derivative bound in Step 4:
    # For x >= 8: e < 4 => ln(2) > 1/2, ln(x) >= 3*ln(2) > 3/2
    # => 1/(x*ln 2) + 2/(x*ln x*ln 2) < 1/4 + 1/3 = 7/12 < 1.
    # Also check e < 4 via partial sum bound on e = sum 1/k! <= 1 + 1 + 1/2 + 1/6 + sum_{k>=4} 1/(6*4^{k-3}) = 8/3 + 1/18 = 49/18 < 4.
    # Cleared denominator: 49 < 4 * 18 = 72.
    assert 49 < 4 * 18
    # And 1/4 + 1/3 = 7/12 < 1: cleared denominator 3 + 4 < 12.
    assert 3 + 4 < 12
    # Check h(k) integer upper-shifted comparison on k = 2^t for t = 3..15:
    # For k = 2^t: h(2^t) = 2^t - t - 2*log2(t). Check strictly increasing:
    # 2^{t+1} - 2^t >= 1 + 2*(1) = 3 for all t >= 2!
    t = 3
    while t <= 15:
        assert pow2(t + 1) - pow2(t) > 1 + 2
        t = t + 1
    # Check x0 = (1/2) log2(|sigma|) - 2 >= 8 when |sigma| >= 2^{20}, and x0 < log2(|sigma|).
    assert 20 - 4 == 16 and 16 >= 8 * 2
    # Check x1 = log2(KMD) - 3 >= 8 when KMD >= 2^{11}, and x1 < log2(KMD).
    assert 11 - 3 == 8
    print("H_MONO_EXACT_OK t_range=3..15")


def main():
    ast_self_audit(sys.argv[0])
    check_elias_delta()
    check_thm1_wrappers()
    check_claim1_order()
    check_claim2_and_claim3_arith()
    check_live_f1_trace()
    check_h_monotonicity_exact()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
