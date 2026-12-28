"""Exact zero-float AST-audited verification of the universal prefix/monotone TM
symmetry construction refuting Hutter (cs/0306036v1 L1275-1278; cs/0508043 L2004-2008).

Uses only ast and sys, and only exact integer +, -, * arithmetic (no floats,
complex numbers, division, modulo, exponentiation, shifts, or bitwise ops).
"""
import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    banned_ops = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow, ast.LShift, ast.RShift,
                  ast.BitOr, ast.BitXor, ast.BitAnd)
    banned_calls = {"float", "complex", "eval", "exec", "pow", "divmod"}
    imports = []
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Banned float/complex constant")
        if isinstance(node, ast.BinOp) and isinstance(node.op, banned_ops):
            raise AssertionError("Banned operator: " + type(node.op).__name__)
        if isinstance(node, ast.AugAssign) and isinstance(node.op, banned_ops):
            raise AssertionError("Banned augassign operator: " + type(node.op).__name__)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("Banned import: " + alias.name)
                imports.append(alias.name)
        if isinstance(node, ast.ImportFrom):
            raise AssertionError("Banned import-from")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in banned_calls:
                raise AssertionError("Banned call: " + node.func.id)
    return node_count, sorted(set(imports))


def mod_add(a, b, d):
    s = a + b
    while s >= d:
        s = s - d
    while s < 0:
        s = s + d
    return s


def bin_fixed(val, width):
    # Convert 0 <= val < 2^width to fixed-width MSB-first bit string using only +,-,*
    powers = [1]
    for _ in range(width - 1):
        powers.append(powers[-1] * 2)
    bits = []
    rem = val
    for i in range(width - 1, -1, -1):
        if rem >= powers[i]:
            bits.append("1")
            rem = rem - powers[i]
        else:
            bits.append("0")
    assert rem == 0
    return "".join(bits)


def ceil_log2(d):
    k = 0
    p = 1
    while p < d:
        p = p * 2
        k = k + 1
    return k


def elias_gamma(i):
    assert i >= 1
    k = 0
    p = 1
    while p * 2 <= i:
        p = p * 2
        k = k + 1
    return ("0" * k) + bin_fixed(i, k + 1)


def decode_elias_gamma(s):
    m = 0
    while m < len(s) and s[m] == "0":
        m = m + 1
    if m == len(s):
        return None, None
    end = m + m + 1
    if end > len(s):
        return None, None
    val = 0
    for ch in s[m:end]:
        val = val * 2 + (1 if ch == "1" else 0)
    return val, s[end:]


def is_prefix_free(codes):
    s = sorted(codes)
    for i in range(len(s)):
        for j in range(i + 1, len(s)):
            if s[j].startswith(s[i]):
                return False
    return True


def simulate_U(q, machines, d):
    """Simulate U(q) on a finite family of prefix/monotone machines.

    Each machine in machines[i] (1-indexed) maps a prefix-free domain of input
    strings p to (status, output_tuple) where status is 'halt' or 'stream'
    (non-halting output stream prefix emitted so far).
    Returns (status, output_tuple) or ('diverge', ()) if invalid header / r >= d / p not in dom.
    """
    k = ceil_log2(d)
    if len(q) < k:
        return ("diverge", ())
    r = 0
    for ch in q[:k]:
        r = r * 2 + (1 if ch == "1" else 0)
    if r >= d:
        return ("diverge", ())
    i, p = decode_elias_gamma(q[k:])
    if i is None or i < 1 or i > len(machines):
        return ("diverge", ())
    prog_map = machines[i - 1]
    if p not in prog_map:
        return ("diverge", ())
    status, emitted = prog_map[p]
    # Simulate U's exact output-tape behavior
    if r == 0:
        # Unbuffered verbatim simulation
        return (status, emitted)
    # 1-symbol output buffer for r in {1..d-1}
    out = []
    buf = None
    for a in emitted:
        if buf is not None:
            out.append(buf)
        buf = a
    if status == "halt":
        if buf is not None:
            out.append(mod_add(buf, r, d))
        return ("halt", tuple(out))
    # Non-halting: only flushed symbols appear so far
    return ("stream", tuple(out))


def build_machines(d):
    """Build a diverse finite library of prefix/monotone machines over alphabet {0..d-1}."""
    m1 = {"": ("halt", ())}  # outputs epsilon on empty input
    # m2: asymmetric literal emitter favoring strings ending in 0
    m2 = {
        "0": ("halt", (0,)),
        "10": ("halt", (0, 0)),
        "110": ("halt", (0, 1)),
        "111": ("halt", (1, 0, 0)),
    }
    # m3: identity on 1-bit prefix-delimited codes of length-<=3 strings
    m3 = {}
    code_list = ["0", "10", "110", "1110", "11110", "111110", "1111110", "1111111"]
    words = [(), (0,), (1,), (0, 0), (0, 1), (1, 0), (1, 1), (d - 1, 0, 1)]
    for c, w in zip(code_list, words):
        m3[c] = ("halt", w)
    # m4: covers all words of length <= 2 with deliberately skewed input lengths
    m4 = {}
    all_w = [()]
    for a in range(d):
        all_w.append((a,))
    for a in range(d):
        for b in range(d):
            all_w.append((a, b))
    for idx, w in enumerate(all_w):
        code = ("1" * idx) + "0"
        m4[code] = ("halt", w)
    # m5: includes non-halting monotone stream outputs alongside halting outputs
    m5 = {
        "0": ("stream", (0, 1, 0, 1)),
        "10": ("halt", (d - 1,)),
        "11": ("stream", (d - 1,)),
    }
    # m6: covers length-3 words with asymmetric lengths
    m6 = {}
    idx = 0
    for a in range(d):
        for b in range(d):
            for c in range(d):
                if idx < 10:
                    m6[("0" * idx) + "1"] = ("halt", (a, b, c))
                    idx = idx + 1
    libs = [m1, m2, m3, m4, m5, m6]
    for m in libs:
        assert is_prefix_free(list(m.keys())), "Base machine domain not prefix-free"
    return libs


def compute_KU_and_dom(machines, d):
    k = ceil_log2(d)
    dom = []
    ku = {}
    for r in range(d):
        rbits = bin_fixed(r, k)
        for i in range(1, len(machines) + 1):
            ibits = elias_gamma(i)
            for p in machines[i - 1]:
                q = rbits + ibits + p
                status, out = simulate_U(q, machines, d)
                if status == "halt":
                    dom.append(q)
                    if out not in ku or len(q) < ku[out]:
                        ku[out] = len(q)
    return dom, ku


def compute_unpaired_KV(machines):
    kv = {}
    for i in range(1, len(machines) + 1):
        ibits = elias_gamma(i)
        for p in machines[i - 1]:
            status, out = machines[i - 1][p]
            if status == "halt":
                q = ibits + p
                if out not in kv or len(q) < kv[out]:
                    kv[out] = len(q)
    return kv


def main():
    node_count, imports = ast_self_audit(__file__)

    # 1. Verify Elias gamma code prefix-freeness and round-trip for i = 1..64
    gammas = [elias_gamma(i) for i in range(1, 65)]
    assert is_prefix_free(gammas)
    for i, g in enumerate(gammas, 1):
        dec, rest = decode_elias_gamma(g + "101")
        assert dec == i and rest == "101"

    total_pairs = 0
    for d in (2, 3, 4):
        machines = build_machines(d)
        dom, ku = compute_KU_and_dom(machines, d)

        # 2. Exact prefix-freeness of dom(U)
        assert is_prefix_free(dom), "dom(U) failed prefix-freeness"

        # 3. Exact verbatim simulation U(0^k <i> p) == T_i(p) (halting & non-halting!)
        k = ceil_log2(d)
        zero_r = bin_fixed(0, k)
        for i in range(1, len(machines) + 1):
            ci = zero_r + elias_gamma(i)
            for p, expected in machines[i - 1].items():
                assert simulate_U(ci + p, machines, d) == expected

        # 4. Exact invalid-header divergence (when r >= d, e.g. d = 3, r = 3)
        if d == 3:
            assert simulate_U("11" + elias_gamma(1), machines, d) == ("diverge", ())
            assert simulate_U("11" + elias_gamma(2) + "0", machines, d) == ("diverge", ())

        # 5. Exact non-halting buffered behavior check for r = 1
        assert simulate_U(bin_fixed(1, k) + elias_gamma(5) + "0", machines, d) == (
            "stream", (0, 1, 0)
        )
        assert simulate_U(bin_fixed(1, k) + elias_gamma(5) + "11", machines, d) == (
            "stream", ()
        )
        # Check exact halting wrap-around (d-1) + 1 = 0 mod d
        assert simulate_U(bin_fixed(1, k) + elias_gamma(5) + "10", machines, d) == (
            "halt", (0,)
        )

        # 6. Exact equality K_U(w a) == K_U(w b) for ALL w, a, b represented in ku
        by_prefix = {}
        for out, length in ku.items():
            if len(out) >= 1:
                w = out[:-1]
                a = out[-1]
                if w not in by_prefix:
                    by_prefix[w] = {}
                by_prefix[w][a] = length
        for w, sym_map in by_prefix.items():
            # Every symbol a in {0..d-1} must be present and share identical K_U
            assert len(sym_map) == d, "Missing symbol for prefix"
            vals = list(sym_map.values())
            for v in vals:
                assert v == vals[0], "Asymmetry found!"
            total_pairs = total_pairs + d

        # 7. Check empty string preserved
        assert () in ku

        # 8. Check strict flips DO exist on unpaired V(<i> p) = T_i(p)
        if d == 2:
            kv = compute_unpaired_KV(machines)
            assert (0, 0) in kv and (0, 1) in kv
            assert kv[(0, 0)] != kv[(0, 1)]
            assert kv[(0, 0)] < kv[(0, 1)] or kv[(0, 1)] < kv[(0, 0)]

    print(
        f"AST_SELF_AUDIT=PASS nodes={node_count} imports={imports} | "
        f"GAMMA_PF=PASS n=64 | ALPHABETS=[2,3,4] DOM_PF=PASS VERBATIM_SIM=PASS "
        f"SYMMETRY_ENTRIES={total_pairs} UNPAIRED_CONTRAST=PASS | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
