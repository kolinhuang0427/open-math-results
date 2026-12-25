"""Exact zero-float verification of the counterexample WCT_3 =/=> CT_0 (Weihrauch, LMCS 9(3:5):1-24, 2013, doi:10.2168/LMCS-9(3:5)2013, arXiv:1306.4078)."""

import ast
import pathlib
import sys


def iota(w: str) -> str:
    """Weihrauch's wrapping function iota(a_1 ... a_k) = 110 a_1 0 ... a_k 0 11."""
    return "110" + "".join(ch + "0" for ch in w) + "11"


def extract_wrapped(s: str) -> list[str]:
    """Find all words u such that iota(u) is a substring of s (brute force over all substrings)."""
    out = []
    n = len(s)
    for i in range(n):
        if s[i : i + 3] != "110":
            continue
        j = i + 3
        while j + 1 < n and s[j : j + 2] != "11":
            j += 1
        if j + 1 < n and s[j : j + 2] == "11":
            interior = s[i + 3 : j]
            if len(interior) % 2 == 0 and all(interior[k] == "0" for k in range(1, len(interior), 2)):
                u = "".join(interior[k] for k in range(0, len(interior), 2))
                if iota(u) == s[i : j + 2]:
                    out.append(u)
    return out


def encode_c(n: int) -> str:
    return ("0" * n) + "1"


def encode_a(n: int) -> str:
    return ("0" * n) + "10"


def encode_b(n: int) -> str:
    return ("0" * n) + "100"


def encode_d(n: int, s: int) -> str:
    return ("0" * n) + "11" + ("0" * s) + "1"


def encode_e(n: int, s: int) -> str:
    return ("0" * n) + "11" + ("0" * s) + "10"


def parse_code(w: str) -> tuple[str, int, int] | None:
    """Parse w in dom(nu) = L(0* 1 (eps + 0 + 00 + 1 0* 1 (eps + 0)))."""
    if not w or any(ch not in ("0", "1") for ch in w):
        return None
    i = 0
    while i < len(w) and w[i] == "0":
        i += 1
    if i >= len(w) or w[i] != "1":
        return None
    n = i
    rest = w[i + 1 :]
    if rest == "":
        return ("c", n, -1)
    if rest == "0":
        return ("a", n, -1)
    if rest == "00":
        return ("b", n, -1)
    if rest.startswith("1"):
        rest2 = rest[1:]
        j = 0
        while j < len(rest2) and rest2[j] == "0":
            j += 1
        if j >= len(rest2) or rest2[j] != "1":
            return None
        s = j
        tail = rest2[j + 1 :]
        if tail == "":
            return ("d", n, s)
        if tail == "0":
            return ("e", n, s)
    return None


def nu(w: str, halt_time: dict[int, int | None]) -> frozenset[int]:
    """Base notation nu(w) given a halting-time oracle t(n) in N union {None}."""
    parsed = parse_code(w)
    assert parsed is not None, f"invalid code {w!r}"
    tag, n, s = parsed
    tn = halt_time[n]
    pair = frozenset((2 * n, 2 * n + 1))
    if tag == "c":
        return pair
    if tag == "a":
        return frozenset((2 * n,)) if tn is None else pair
    if tag == "b":
        return frozenset((2 * n + 1,)) if tn is None else pair
    if tag == "d":
        return frozenset((2 * n,)) if (tn is not None and tn == s) else pair
    if tag == "e":
        return frozenset((2 * n + 1,)) if (tn is not None and tn == s) else pair
    raise AssertionError(f"unexpected tag {tag}")


def s_outputs_ordered(u: str, v: str, halt_time: dict[int, int | None]) -> set[str]:
    """Exact set {w : (u, v, w) in S} for the r.e. intersection set S."""
    pu = parse_code(u)
    pv = parse_code(v)
    assert pu is not None and pv is not None
    tu, nu_idx, su = pu
    tv, nv_idx, sv = pv
    if nu_idx != nv_idx:
        return set()
    n = nu_idx
    out: set[str] = set()
    tn = halt_time[n]

    def H(m: int, s: int) -> bool:
        tm = halt_time[m]
        return tm is not None and tm == s

    # Clause 1: (c_n, v, v) and (v, c_n, v)
    if tu == "c":
        out.add(v)
    if tv == "c":
        out.add(u)
    # Clause 2: (u, u, u)
    if u == v:
        out.add(u)
    # Clause 3: (a_n, b_n, c_n) iff n in K
    if {tu, tv} == {"a", "b"}:
        if tn is not None:
            out.add(encode_c(n))
    # Clauses 4-7: {a_n, b_n} x {d_{n,s}, e_{n,s}}
    if (tu in ("a", "b") and tv in ("d", "e")) or (tv in ("a", "b") and tu in ("d", "e")):
        if tu in ("a", "b"):
            ab_code, de_code, de_s = u, v, sv
        else:
            ab_code, de_code, de_s = v, u, su
        out.add(de_code if H(n, de_s) else ab_code)
    # Clause 8: (d_{n,s}, d_{n,s'}) with s != s'
    if tu == "d" and tv == "d" and su != sv:
        if H(n, su):
            out.add(u)
        elif H(n, sv):
            out.add(v)
        else:
            out.add(encode_c(n))
    # Clause 9: (e_{n,s}, e_{n,s'}) with s != s'
    if tu == "e" and tv == "e" and su != sv:
        if H(n, su):
            out.add(u)
        elif H(n, sv):
            out.add(v)
        else:
            out.add(encode_c(n))
    # Clause 10: (d_{n,s}, e_{n,s'}) for any s, s'
    if {tu, tv} == {"d", "e"}:
        d_code, d_s = (u, su) if tu == "d" else (v, sv)
        e_code, e_s = (u, su) if tu == "e" else (v, sv)
        hd = H(n, d_s)
        he = H(n, e_s)
        if hd and he:
            pass
        elif hd:
            out.add(d_code)
        elif he:
            out.add(e_code)
        else:
            out.add(encode_c(n))
    return out


def build_p_prefix(n: int, s_max: int, halt_time: dict[int, int | None]) -> str:
    tn = halt_time[n]
    parts = [iota(encode_c(n)), iota(encode_a(n))]
    for s in range(s_max + 1):
        if tn is not None and tn == s:
            parts.append(iota(encode_d(n, s)))
            parts.append(iota(encode_b(n)))
        else:
            parts.append(iota(encode_d(n, s)))
            parts.append(iota(encode_e(n, s)))
    return "".join(parts)


def build_q_prefix(n: int, s_max: int, halt_time: dict[int, int | None]) -> str:
    tn = halt_time[n]
    parts = [iota(encode_c(n)), iota(encode_b(n))]
    for s in range(s_max + 1):
        if tn is not None and tn == s:
            parts.append(iota(encode_e(n, s)))
            parts.append(iota(encode_a(n)))
        else:
            parts.append(iota(encode_e(n, s)))
            parts.append(iota(encode_d(n, s)))
    return "".join(parts)


def slice_codes(n: int, s_max: int) -> list[str]:
    codes = [encode_c(n), encode_a(n), encode_b(n)]
    for s in range(s_max + 1):
        codes.append(encode_d(n, s))
        codes.append(encode_e(n, s))
    return codes


def verify_ast_purity(path: pathlib.Path) -> dict[str, list[str]]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    bad_types = ("fl" + "oat", "comp" + "lex")
    bad_names = {"fl" + "oat", "comp" + "lex", "Deci" + "mal", "Frac" + "tion", "ev" + "al", "ex" + "ec"}
    report: dict[str, list[str]] = {"consts": [], "divs": [], "names": []}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in bad_types:
            report["consts"].append(f"L{node.lineno}:{node.value!r}")
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            report["divs"].append(f"L{node.lineno}:{type(node).__name__}")
        elif isinstance(node, ast.Name) and node.id in bad_names:
            report["names"].append(f"L{node.lineno}:{node.id}")
    return report


def main() -> int:
    s_max = 5
    ns = [0, 1, 2]
    all_codes: list[str] = []
    for n in ns:
        all_codes.extend(slice_codes(n, s_max))

    # 1. Encoding/decoding bijectivity and pairwise disjointness
    seen_codes: set[str] = set()
    for n in ns:
        expected_items = [("c", n, -1), ("a", n, -1), ("b", n, -1)]
        codes_n = [encode_c(n), encode_a(n), encode_b(n)]
        for s in range(s_max + 1):
            expected_items.extend([("d", n, s), ("e", n, s)])
            codes_n.extend([encode_d(n, s), encode_e(n, s)])
        for code, exp in zip(codes_n, expected_items):
            assert code not in seen_codes, f"collision on {code}"
            seen_codes.add(code)
            assert parse_code(code) == exp, f"parse mismatch {code} -> {parse_code(code)} != {exp}"
    # Reject invalid words
    for bad in ["", "0", "00", "1000", "11", "11100", "110011", "110100", "2", "0101", "101"]:
        assert parse_code(bad) is None, f"should reject {bad!r}"
    # Exhaustive check of parse_code over all binary words up to length 9
    for length in range(10):
        for mask in range(1 << length):
            w = format(mask, f"0{length}b") if length > 0 else ""
            p = parse_code(w)
            if p is not None:
                tag, n, s = p
                rebuilt = {
                    "c": lambda: encode_c(n),
                    "a": lambda: encode_a(n),
                    "b": lambda: encode_b(n),
                    "d": lambda: encode_d(n, s),
                    "e": lambda: encode_e(n, s),
                }[tag]()
                assert rebuilt == w, f"roundtrip fail {w} -> {p} -> {rebuilt}"
    print("[PASS] 1. Encoding/decoding bijectivity, disjointness, and exhaustive binary check (len <= 9)")

    # 2. Wrapping function non-overlap check on iota(eps) and all codewords
    sample_words = ["", "0", "1"] + all_codes
    for i in range(len(sample_words)):
        w1 = sample_words[i]
        w2 = sample_words[(i * 7 + 3) % len(sample_words)]
        w3 = sample_words[(i * 5 + 1) % len(sample_words)]
        stream = iota(w1) + iota(w2) + iota(w3)
        assert extract_wrapped(stream) == [w1, w2, w3], f"wrapping fail on {(w1, w2, w3)}"
    print("[PASS] 2. Wrapping function iota non-overlap & injectivity check")

    # 3. NE, D (singletons), all 10 intersection clauses of S, delta-names p_n & q_n,
    #    and separation-word characterization across all t(n) in {None, 0, ..., s_max}.
    t_values: list[int | None] = [None] + list(range(s_max + 1))
    pair_checks = 0
    for tn in t_values:
        # Cross-slice table: test n=0,1,2 with varied halting times
        halt_time = {0: tn, 1: None if tn is None else (tn + 1) % (s_max + 1), 2: (tn % 2) if tn is not None else 0}
        # NE and singletons for every slice
        for n in ns:
            codes_n = slice_codes(n, s_max)
            for w in codes_n:
                nw = nu(w, halt_time)
                assert len(nw) in (1, 2), f"NE violated for {w}: {nw}"
                assert nw <= frozenset((2 * n, 2 * n + 1))
            assert frozenset((2 * n,)) in {nu(w, halt_time) for w in codes_n}
            assert frozenset((2 * n + 1,)) in {nu(w, halt_time) for w in codes_n}

        # Exhaustive intersection check over ALL pairs (u, v) in all_codes x all_codes
        for u in all_codes:
            nu_u = nu(u, halt_time)
            for v in all_codes:
                nu_v = nu(v, halt_time)
                ws = s_outputs_ordered(u, v, halt_time)
                ws_sym = s_outputs_ordered(v, u, halt_time)
                assert ws == ws_sym, f"S not symmetric on ({u}, {v})"
                union_ws: set[int] = set()
                for w in ws:
                    assert parse_code(w) is not None
                    union_ws.update(nu(w, halt_time))
                assert frozenset(union_ws) == (nu_u & nu_v), (
                    f"S mismatch tn={tn} u={parse_code(u)} v={parse_code(v)} "
                    f"got={union_ws} exp={nu_u & nu_v} ws={[parse_code(w) for w in ws]}"
                )
                pair_checks += 1

        # Exact p_n, q_n verification (duplicate-free, no accidental iota collisions, exact membership)
        for n in ns:
            codes_n = slice_codes(n, s_max)
            p_pref = build_p_prefix(n, s_max, halt_time)
            q_pref = build_q_prefix(n, s_max, halt_time)
            p_words = extract_wrapped(p_pref)
            q_words = extract_wrapped(q_pref)
            assert len(p_words) == len(set(p_words)), f"duplicate in p_{n} for halt={halt_time[n]}"
            assert len(q_words) == len(set(q_words)), f"duplicate in q_{n} for halt={halt_time[n]}"
            expected_p = {w for w in codes_n if (2 * n) in nu(w, halt_time)}
            expected_q = {w for w in codes_n if (2 * n + 1) in nu(w, halt_time)}
            assert set(p_words) == expected_p, f"p_{n} mismatch"
            assert set(q_words) == expected_q, f"q_{n} mismatch"
            # Verify no word from other slices appears
            assert all(parse_code(w)[1] == n for w in p_words + q_words)  # type: ignore[index]
            # Exact separating-word characterization for {2n, 2n+1}
            seps = {w for w in all_codes if len(nu(w, halt_time) & frozenset((2 * n, 2 * n + 1))) == 1}
            if halt_time[n] is None:
                expected_seps = {encode_a(n), encode_b(n)}
            else:
                expected_seps = {encode_d(n, halt_time[n]), encode_e(n, halt_time[n])}  # type: ignore[arg-type]
            assert seps == expected_seps, f"sep set mismatch for n={n} t={halt_time[n]}: {seps} != {expected_seps}"
            # Verify K-decider mapping on every separating word and every theta-output slice-n word
            for w in all_codes:
                p = parse_code(w)
                assert p is not None
                if p[1] == n and nu(w, halt_time) != frozenset((2 * n, 2 * n + 1)):
                    assert w in seps
                    tag = p[0]
                    assert tag in ("a", "b", "d", "e")
                    decides_in_k = tag in ("d", "e")
                    assert decides_in_k == (halt_time[n] is not None)
    print(f"[PASS] 3. NE, D, all 10 S-clauses ({pair_checks} ordered pairs), p_n/q_n, and sep/theta-decider checks")

    # 4. Prefix indistinguishability: t(n)=None vs t(n)=s_read+1 agree identically on u_{n,0}..u_{n,s_read}
    for n in ns:
        for s_read in range(s_max):
            h_none = {0: None, 1: None, 2: None}
            h_late = {0: None, 1: None, 2: None}
            h_late[n] = s_read + 1
            assert build_p_prefix(n, s_read, h_none) == build_p_prefix(n, s_read, h_late)
            assert build_q_prefix(n, s_read, h_none) == build_q_prefix(n, s_read, h_late)
    print("[PASS] 4. Finite-prefix indistinguishability between t(n)=None and t(n)>s_read")

    # 5. AST purity check (zero float/complex/Decimal/Fraction/Div/FloorDiv/eval/exec)
    purity = verify_ast_purity(pathlib.Path(__file__))
    assert purity == {"consts": [], "divs": [], "names": []}, f"AST purity failed: {purity}"
    print(f"[PASS] 5. AST purity: {purity}")
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
