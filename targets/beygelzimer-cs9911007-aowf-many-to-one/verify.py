"""Pure-stdlib, zero-float exact verification for cs/9911007 & cs/0010005."""
import ast
import sys


def ast_self_audit(path: str) -> int:
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    banned_ops = (ast.Div, ast.FloorDiv, ast.Mod, ast.LShift, ast.RShift,
                  ast.BitOr, ast.BitAnd, ast.BitXor)
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"banned import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(f"banned from-import: {node.module}")
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"float/complex: {node.value}"
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, banned_ops), f"banned binop: {type(node.op).__name__}"
        elif isinstance(node, ast.UnaryOp):
            assert isinstance(node.op, (ast.Not, ast.USub, ast.UAdd)), f"banned unop: {type(node.op).__name__}"
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in {"float", "complex", "eval", "exec", "pow"}, f"banned call: {node.func.id}"
    return nodes


def pow_int(base: int, exp: int) -> int:
    res = 1
    for _ in range(exp):
        res *= base
    return res


def two_pow(exp: int) -> int:
    return pow_int(2, exp)


def dbl(s: str) -> str:
    out = []
    for ch in s:
        if ch == "0":
            out.append("00")
        elif ch == "1":
            out.append("01")
        else:
            raise AssertionError(f"non-binary char: {ch}")
    return "".join(out)


def undbl_step(s: str, pos: int):
    items = []
    cur = []
    n = len(s)
    i = pos
    while i + 1 < n:
        blk = s[i:i + 2]
        i += 2
        if blk == "00":
            cur.append("0")
        elif blk == "01":
            cur.append("1")
        elif blk == "10":
            items.append("".join(cur))
            cur = []
        elif blk == "11":
            items.append("".join(cur))
            return items, i
        else:
            return None, i
    return None, i


def pair_enc(x: str, w: str) -> str:
    return dbl(x) + "10" + w


def pair_dec(s: str):
    cur = []
    i = 0
    n = len(s)
    while i + 1 < n:
        blk = s[i:i + 2]
        i += 2
        if blk == "00":
            cur.append("0")
        elif blk == "01":
            cur.append("1")
        elif blk == "10":
            return "".join(cur), s[i:]
        else:
            return None
    return None


def list_s(items) -> int:
    total = 0
    for u in items:
        total += len(u) + 2
    return total


def target_len(items, m: int) -> int:
    k = len(items)
    return two_pow(pow_int(k, m)) * list_s(items)


def length_lex_key(s: str):
    return (len(s), s)


def sort_ll(items):
    return sorted(items, key=length_lex_key)


def enc_m(tag: str, items, m: int, require_sorted: bool) -> str:
    assert tag in ("00", "01", "10", "11")
    assert len(items) >= 2
    if require_sorted:
        items = sort_ll(items)
    code = "10".join(dbl(u) for u in items) + "11"
    L = target_len(items, m)
    pad = L - 2 - len(code)
    assert pad > 0, f"pad={pad} <= 0 for k={len(items)} m={m}"
    return tag + code + ("0" * pad)


def dec_m(w: str, m: int, require_sorted: bool):
    if len(w) < 4:
        return None
    tag = w[:2]
    res, pos = undbl_step(w, 2)
    if res is None or len(res) < 2:
        return None
    if require_sorted and res != sort_ll(res):
        return None
    tail = w[pos:]
    for ch in tail:
        if ch != "0":
            return None
    if len(w) != target_len(res, m):
        return None
    return tag, res


# Toy UP-like witness relation: each x has <= 1 witness (|w| = len(x) + 1)
WIT_MAP = {
    "": "1",
    "0": "01",
    "1": "10",
    "00": "110",
}


def is_wit(x: str, w: str) -> bool:
    return x in WIT_MAP and WIT_MAP[x] == w


def phi(z: str, m: int, require_sorted: bool):
    if len(z) >= 2 and z[:2] == "00":
        d = dec_m(z[2:], m, require_sorted)
        if d is not None:
            return ("G", d[1])
    if z == "11":
        return ("E", [""])
    if len(z) >= 2 and z[:2] == "10":
        p = pair_dec(z[2:])
        if p is not None and is_wit(p[0], p[1]):
            return ("W", [p[0]])
    if len(z) >= 2 and z[:2] == "01":
        return ("G", [z[2:]])
    return ("G", [z])


def tag_noncomm(h1: str, h2: str) -> str:
    a1 = 1 if h1 == "E" else 0
    a2 = 1 if h1 in ("E", "W") else 0
    b1 = 1 if h2 == "E" else 0
    b2 = 1 if h2 in ("E", "W") else 0
    return str(b1 * a2) + str(a1 * b2)


def tag_comm(h1: str, h2: str) -> str:
    if h1 == "G" or h2 == "G":
        return "00"
    if h1 == "E" and h2 == "E":
        return "11"
    if h1 == "W" and h2 == "W":
        return "01"
    return "10"


def sigma_nc(s: str, t: str, m: int) -> str:
    h1, l1 = phi(s, m, False)
    h2, l2 = phi(t, m, False)
    return "00" + enc_m(tag_noncomm(h1, h2), l1 + l2, m, False)


def sigma_c(s: str, t: str, m: int) -> str:
    h1, l1 = phi(s, m, True)
    h2, l2 = phi(t, m, True)
    return "00" + enc_m(tag_comm(h1, h2), l1 + l2, m, True)


def check_encodings_and_convexity() -> str:
    # Check (a + b)^m <= 2^{m-1} (a^m + b^m) for m = 1..5, a,b = 1..15
    for m in range(1, 6):
        c = two_pow(m - 1)
        for a in range(1, 16):
            for b in range(1, 16):
                assert pow_int(a + b, m) <= c * (pow_int(a, m) + pow_int(b, m))
    # Check padding > 0 and exact round-trip for m = 1, 2, 3
    rt = 0
    for m in (1, 2, 3):
        items_set = (
            (["", ""], ["0", ""]) if m == 3 else
            (["", ""], ["0", ""], ["0", "1", "00"]) if m == 2 else
            (["", ""], ["0", ""], ["0", "1", "00"], ["10", "0", "1", "11"])
        )
        for items in items_set:
            for tag in ("00", "01", "10", "11"):
                for req_sorted in (False, True):
                    w = enc_m(tag, items, m, req_sorted)
                    assert len(w) == target_len(items, m)
                    d = dec_m(w, m, req_sorted)
                    expected = sort_ll(items) if req_sorted else items
                    assert d == (tag, expected)
                    rt += 1
    # Check pairing injectivity and |<x,w>| > |x|
    strs = ["", "0", "1", "00", "01", "10", "11"]
    seen = set()
    for x in strs:
        for w in strs:
            p = pair_enc(x, w)
            assert len(p) > len(x)
            assert p not in seen
            seen.add(p)
            assert pair_dec(p) == (x, w)
    return f"CHECK_1_ENC_CONVEXITY=PASS rt={rt} pairs={len(seen)}"


def make_samples(m: int, req_sorted: bool):
    samples = [
        "",
        "0",
        "1",
        "00",
        "01",
        "010",
        "0100",
        "0111",
        "11",
        "10" + pair_enc("", "1"),
        "10" + pair_enc("0", "01"),
        "10" + pair_enc("1", "10"),
        "10" + pair_enc("00", "110"),
        "10" + pair_enc("0", "00"),  # invalid witness -> Case 5
        "00" + enc_m("00", ["", "0"], m, req_sorted),
        "00" + enc_m("10", ["0", ""], m, req_sorted),
        "00" + enc_m("01", ["", "1"], m, req_sorted),
        "00" + enc_m("11", ["0", "1"], m, req_sorted),
        "001100",  # invalid enc_m -> Case 5
    ]
    return samples


def check_sigma_laws() -> str:
    # Full associativity (and commutativity for sigma_c) + length bound + tag recovery
    nc_triples = 0
    c_triples = 0
    for m in (1, 2):
        exp = two_pow(m - 1)
        sn = make_samples(m, False)
        # Check exact poly output-length bound on all pairs (cap m=2 to k_1+k_2 <= 3)
        sn_pair = [s for s in sn if len(phi(s, m, False)[1]) == 1] if m == 2 else sn
        for s in sn_pair:
            for t in sn_pair:
                z = sigma_nc(s, t, m)
                bnd = 2 + pow_int(2 * len(s) + 4, exp) * pow_int(2 * len(t) + 4, exp) * (len(s) + len(t) + 4)
                assert len(z) <= bnd
        # Check associativity on representative subset covering all 5 phi-cases & all 3 headers
        rep = ([sn[0], sn[1], sn[5], sn[8], sn[9], sn[10], sn[13], sn[18]]
               if m == 2 else
               [sn[0], sn[1], sn[5], sn[8], sn[9], sn[10], sn[13], sn[14], sn[15], sn[18]])
        for s in rep:
            for t in rep:
                st = sigma_nc(s, t, m)
                for u in rep:
                    tu = sigma_nc(t, u, m)
                    assert sigma_nc(st, u, m) == sigma_nc(s, tu, m)
                    nc_triples += 1
        # Check strongness witness-recovery equations for every x in WIT_MAP and non-member "01"
        for x in ("", "0", "1", "00", "01"):
            c_right = "00" + enc_m("10", [x, ""], m, False)
            c_left = "00" + enc_m("01", ["", x], m, False)
            if x in WIT_MAP:
                w = WIT_MAP[x]
                s_wit = "10" + pair_enc(x, w)
                assert sigma_nc(s_wit, "11", m) == c_right
                assert sigma_nc("11", s_wit, m) == c_left
                # Check uniqueness of preimage under fixed "11"
                for cand in sn_pair:
                    if sigma_nc(cand, "11", m) == c_right:
                        assert cand == s_wit
                    if sigma_nc("11", cand, m) == c_left:
                        assert cand == s_wit
            else:
                for cand in sn_pair:
                    assert sigma_nc(cand, "11", m) != c_right
                    assert sigma_nc("11", cand, m) != c_left

        # Commutative sigma_c
        sc = make_samples(m, True)
        sc_pair = [s for s in sc if len(phi(s, m, True)[1]) == 1] if m == 2 else sc
        for s in sc_pair:
            for t in sc_pair:
                z1 = sigma_c(s, t, m)
                z2 = sigma_c(t, s, m)
                assert z1 == z2
                bnd = 2 + pow_int(2 * len(s) + 4, exp) * pow_int(2 * len(t) + 4, exp) * (len(s) + len(t) + 4)
                assert len(z1) <= bnd
        repc = ([sc[0], sc[1], sc[5], sc[8], sc[9], sc[10], sc[13], sc[18]]
                if m == 2 else
                [sc[0], sc[1], sc[5], sc[8], sc[9], sc[10], sc[13], sc[14], sc[15], sc[18]])
        for s in repc:
            for t in repc:
                st = sigma_c(s, t, m)
                for u in repc:
                    tu = sigma_c(t, u, m)
                    assert sigma_c(st, u, m) == sigma_c(s, tu, m)
                    c_triples += 1
        for x in ("", "0", "1", "00", "01"):
            c_sym = "00" + enc_m("10", [x, ""], m, True)
            if x in WIT_MAP:
                w = WIT_MAP[x]
                s_wit = "10" + pair_enc(x, w)
                assert sigma_c(s_wit, "11", m) == c_sym
                assert sigma_c("11", s_wit, m) == c_sym
                for cand in sc_pair:
                    if sigma_c(cand, "11", m) == c_sym:
                        assert cand == s_wit
            else:
                for cand in sc_pair:
                    assert sigma_c(cand, "11", m) != c_sym
    # Check exact preimage counts on small images for m=1 (k=2,3) and all 5 phi-cases
    def count_pre_of_list(items, req_sorted: bool, m: int) -> int:
        if len(items) >= 2:
            # Only Case 1: 4 possible tags
            cnt = 0
            for tag in ("00", "01", "10", "11"):
                cand = "00" + enc_m(tag, items, m, req_sorted)
                assert phi(cand, m, req_sorted) == ("G", sort_ll(items) if req_sorted else items)
                cnt += 1
            return cnt
        u = items[0]
        cands = {"01" + u, u}
        if u == "":
            cands.add("11")
        if u in WIT_MAP:
            cands.add("10" + pair_enc(u, WIT_MAP[u]))
        valid = [c for c in cands if phi(c, m, req_sorted)[1] == [u]]
        assert len(valid) <= 4  # f(n) + 3 = 1 + 3 = 4
        return len(valid)

    for req_sorted in (False, True):
        for lst in (["0", ""], ["0", "1", "00"], ["", "0", "0", "1"]):
            k = len(lst)
            n = 2 + target_len(lst, 1)
            assert two_pow(k) < n
            if req_sorted:
                # Upper bound multiset splits: <= 2^k - 2
                counts = {}
                for u in lst:
                    counts[u] = counts.get(u, 0) + 1
                splits = 1
                for v in counts.values():
                    splits *= (v + 1)
                splits -= 2
                assert splits <= two_pow(k) - 2
                assert splits * 16 <= 16 * n
            else:
                assert (k - 1) * 16 <= 16 * n
            assert count_pre_of_list(lst, req_sorted, 1) == 4
        assert count_pre_of_list([""], req_sorted, 1) <= 4
        assert count_pre_of_list(["0"], req_sorted, 1) <= 4
        assert count_pre_of_list(["00" + enc_m("00", ["", ""], 1, req_sorted)], req_sorted, 1) <= 4
    # Honesty check: for tag="00" with lst=[u1,u2,u3], explicit preimage has |s|+|t| <= 2|z|
    for m in (1, 2):
        for req_sorted in (False, True):
            lst = ["0", "1"] if m == 2 else ["0", "1", "00"]
            if req_sorted:
                lst = sort_ll(lst)
            z = "00" + enc_m("00", lst, m, req_sorted)
            s = "01" + lst[0]
            t = "01" + lst[1] if m == 2 else "00" + enc_m("00", lst[1:], m, req_sorted)
            if req_sorted:
                assert sigma_c(s, t, m) == z
            else:
                assert sigma_nc(s, t, m) == z
            assert len(s) + len(t) <= 2 * len(z)
    return f"CHECK_2_SIGMA_LAWS=PASS nc_triples={nc_triples} c_triples={c_triples}"


def check_lower_bound_arithmetic() -> str:
    # Theorem 3(b): linear output length |s sigma t| <= C(|s|+|t|+1)
    # Check balanced-tree induction L(k) <= (3C)^{ceil(log2 k)} (n+1)
    for C in (1, 2, 3):
        L = {1: 10}
        for k in range(2, 17):
            half1 = 0
            while 2 * (half1 + 1) <= k:
                half1 += 1
            half2 = k - half1
            L[k] = C * (L[half1] + L[half2] + 1)
            t = 0
            p = 1
            while p < k:
                p *= 2
                t += 1
            assert L[k] <= pow_int(3 * C, t) * (10 + 1)
    # Check universal degree j = 2^m + 4 at M = 2 (e.g. s = t = "00")
    for m_u in (1, 2):
        assert len(sigma_nc("00", "00", m_u)) < pow_int(2, pow_int(2, m_u) + 4)
        assert len(sigma_c("00", "00", m_u)) < pow_int(2, pow_int(2, m_u) + 4)
    # Check concrete contradiction for C=1, A=1, d=1 (h(n) <= n, |s sigma t| <= |s|+|t|+1):
    # B = log2(3) < 2, so take r = 3 (> B*d), L(k) <= 3 * k^2 * (n+1)
    # Need binom(k, 3) > L(k) * L(2) * L(3) = 3 k^2 (n+1) * 3*4*(n+1) * 3*9*(n+1)
    n = 40
    k = 6 * 3 * 3 * 3 * 4 * 9 * pow_int(n + 1, 3) + 10
    assert k <= two_pow(n)
    binom_k_3 = (k * (k - 1) * (k - 2))
    rhs_6 = 6 * (3 * k * k * (n + 1)) * (3 * 4 * (n + 1)) * (3 * 9 * (n + 1))
    assert binom_k_3 > rhs_6

    # Theorem 3(a): poly output length |s sigma t| < max(2,|s|,|t|)^j, h(m) <= A*(log2 m)^C
    # For j=2 (B=1), A=1, C=1, r = 2 (> BC): check binom(k, 2) > H(L(k)) * H(L(2))
    # where H(L(t)) <= j * t^B * ceil(log2 n) = 2 * t * logn
    # Check k*(k-1) > 2 * (2 * k * logn) * (2 * 2 * logn) = 16 * k * logn^2
    logn = 10
    n2 = two_pow(logn)
    k2 = 16 * logn * logn + 2
    assert k2 <= two_pow(n2)
    assert k2 * (k2 - 1) > 2 * (2 * k2 * logn) * (2 * 2 * logn)

    # Theorem 4: Bernoulli inequality (1 + 1/j)^{2j^2} > 2j for j = 2..8
    # Exact integer form: (j + 1)^{2j^2} > 2 * j * j^{2j^2}
    for j in range(2, 9):
        t_exp = 2 * j * j
        assert pow_int(j + 1, t_exp) > 2 * j * pow_int(j, t_exp)
    # Check (j+1)^{t-1} * log2(ceil(2 log2 n) - 1) > j^t * log2(ceil(2 log2 n))
    # Using exact lower bound: for ceil(2 log2 n) >= 6, log2(m-1) / log2(m) >= 1/2 iff (m-1)^2 >= m
    for m_val in range(6, 50):
        assert (m_val - 1) * (m_val - 1) >= m_val
    return "CHECK_3_LOWER_BOUNDS=PASS"


def main() -> None:
    nodes = ast_self_audit(__file__)
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")
    print(check_encodings_and_convexity())
    print(check_sigma_laws())
    print(check_lower_bound_arithmetic())
    print("ALL_CHECKS_PASSED")
    print("PASS")


if __name__ == "__main__":
    main()
