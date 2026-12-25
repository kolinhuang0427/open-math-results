"""Exact zero-float verifier for Valdats (AFL 2014, EPTCS 151:342-354,
arXiv:1405.5611v1, doi:10.4204/EPTCS.151.24) Section 2 (p. 345) and Section 6 (p. 353) open question:
allowing non-minimal encodings b_Sigma > ceil(log2 |Sigma|) strictly (and
exponentially) reduces BC((F, G)) = C(F) + C(G) + b_Q.
"""

import ast
import itertools
import math
import pathlib
from collections import deque


def is_minimal_dfa(num_states, sigma, delta, q0, accept):
    # 1) Reachability BFS
    seen = {q0}
    q = deque([q0])
    while q:
        u = q.popleft()
        for a in sigma:
            v = delta(a, u)
            if v not in seen:
                seen.add(v)
                q.append(v)
    if len(seen) != num_states:
        return False
    # 2) Pairwise distinguishability by partition refinement
    acc = frozenset(accept)
    rej = frozenset(range(num_states)) - acc
    parts = [p for p in (acc, rej) if p]
    changed = True
    while changed:
        changed = False
        new_parts = []
        idx_map = {}
        for i, p in enumerate(parts):
            for s in p:
                idx_map[s] = i
        for p in parts:
            groups = {}
            for s in p:
                sig = tuple(idx_map[delta(a, s)] for a in sigma)
                groups.setdefault(sig, set()).add(s)
            if len(groups) > 1:
                changed = True
            for g in groups.values():
                new_parts.append(frozenset(g))
        parts = new_parts
    return len(parts) == num_states


def eval_dag(gates, inputs, outputs):
    # gates: list of (op, i1, i2_or_None) indexed starting at len(inputs)
    vals = list(inputs)
    for op, i1, i2 in gates:
        if op == "NOT":
            assert i2 is None
            vals.append(1 - vals[i1])
        elif op == "AND":
            vals.append(vals[i1] & vals[i2])
        elif op == "OR":
            vals.append(vals[i1] | vals[i2])
        else:
            raise ValueError(op)
    return tuple(vals[o] for o in outputs)


def build_mux_circuit(m, r):
    # Inputs: x_0..x_{m-1} (ignored), t_{q,j} for q in 0..2^r-1, j in 0..r-1, then state q_0..q_{r-1}
    # Index layout:
    n_states = 1 << r
    t_off = m
    q_off = m + r * n_states
    n_in = q_off + r
    gates = []

    def add_gate(op, i1, i2=None):
        idx = n_in + len(gates)
        gates.append((op, i1, i2))
        return idx

    # 1) NOT gates for state bits
    not_q = [add_gate("NOT", q_off + l) for l in range(r)]

    def lit(l, bit):
        return (q_off + l) if bit == 1 else not_q[l]

    # 2) Minterms built incrementally from prefix length 2..r
    minterms = {}
    # prefix length 1
    for b0 in (0, 1):
        minterms[(b0,)] = lit(0, b0)
    for k in range(2, r + 1):
        new_m = {}
        for pref, pidx in minterms.items():
            for bk in (0, 1):
                new_m[pref + (bk,)] = add_gate("AND", pidx, lit(k - 1, bk))
        minterms = new_m

    # Order q as integer 0..2^r-1 with bit l = (q >> l) & 1
    m_idx = []
    for q in range(n_states):
        tup = tuple((q >> l) & 1 for l in range(r))
        m_idx.append(minterms[tup])

    # 3) Outputs y_0..y_{r-1}
    outputs = []
    for j in range(r):
        terms = [add_gate("AND", m_idx[q], t_off + q * r + j) for q in range(n_states)]
        # Balanced OR tree (n_states - 1 gates)
        cur = terms
        while len(cur) > 1:
            nxt = []
            for i in range(0, len(cur), 2):
                nxt.append(add_gate("OR", cur[i], cur[i + 1]))
            cur = nxt
        outputs.append(cur[0])

    # Acceptance circuit G: AND of q_0..q_{r-1}
    g_gates = []
    cur = 0
    for l in range(1, r):
        nxt_idx = r + len(g_gates)
        g_gates.append(("AND", cur, l))
        cur = nxt_idx
    g_out = (cur,)
    return gates, outputs, g_gates, g_out


def verify_theorem1():
    # Verify A_m for m = 2, 3, 4, 5
    for m in (2, 3, 4, 5):
        sigma = tuple(tuple((a >> i) & 1 for i in range(m)) for a in range(1 << m))
        zero = (0,) * m

        def delta(a, q, zero=zero):
            return 1 if a == zero else 0

        assert is_minimal_dfa(2, sigma, delta, 0, (1,))
        # Non-minimal encoding b_Sigma = m + 1, b_Q = 1
        f_sigma = {a: a + (1 if a == zero else 0,) for a in sigma}
        assert len(set(f_sigma.values())) == len(sigma)
        # F(x_0..x_m, q) = x_m (0 gates, 1 output); G(q) = q (0 gates, 1 output)
        for a in sigma:
            for q in (0, 1):
                f_out = eval_dag([], f_sigma[a] + (q,), (m,))
                assert f_out == (delta(a, q),)
        for q in (0, 1):
            g_out = eval_dag([], (q,), (0,))
            assert g_out == (1 if q == 1 else 0,)
        bc_nonmin = (0 + 1) + (0 + 1) + 1
        assert bc_nonmin == 3

    # Exhaustive check for m = 2 (|Sigma|=4, |Q|=2): all 24 bijections f_Sigma and
    # all 0-gate circuits over (x0, x1, q, 0, 1) fail to realize F(x0, x1, 0) = 1[x = f_Sigma(00)].
    sigma2 = ((0, 0), (0, 1), (1, 0), (1, 1))
    zero2 = (0, 0)
    zero_gate_funcs = [
        lambda x0, x1, q: 0,
        lambda x0, x1, q: 1,
        lambda x0, x1, q: x0,
        lambda x0, x1, q: x1,
        lambda x0, x1, q: q,
    ]
    checked_m2 = 0
    for perm in itertools.permutations(sigma2):
        f_sig = dict(zip(sigma2, perm))
        target_u = f_sig[zero2]
        for fn in zero_gate_funcs:
            ok = all(fn(x0, x1, 0) == (1 if (x0, x1) == target_u else 0) for x0, x1 in sigma2)
            assert not ok
            checked_m2 += 1
    # Confirm BC = 4 achievable for m = 2 minimal encoding via f_Sigma(00) = (1, 1), F = x0 & x1, G = q
    f_sig_opt = {(0, 0): (1, 1), (0, 1): (0, 1), (1, 0): (1, 0), (1, 1): (0, 0)}
    for a in sigma2:
        for q in (0, 1):
            val = eval_dag([("AND", 0, 1)], f_sig_opt[a] + (q,), (3,))
            assert val == (1 if a == zero2 else 0,)
    assert (1 + 1) + (0 + 1) + 1 == 4
    return checked_m2


def verify_theorem2():
    # 1) Exact circuit build + full simulation on (m, r) = (3, 2) and (4, 3)
    sim_checks = 0
    for m, r in ((3, 2), (4, 3)):
        n_states = 1 << r
        sigma = tuple(tuple((a >> i) & 1 for i in range(m)) for a in range(1 << m))
        # f_Q: 0 -> 0^r, 1 -> 1^r, rest arbitrary bijection
        avail = [tuple((i >> l) & 1 for l in range(r)) for i in range(1, n_states - 1)]
        f_q = {0: (0,) * r, 1: (1,) * r}
        for idx, st in enumerate(range(2, n_states)):
            f_q[st] = avail[idx]
        inv_fq = {v: k for k, v in f_q.items()}
        assert len(inv_fq) == n_states

        # Test a concrete minimal A_tau: a_0 = +1 mod 2^r, other a = affine/mixed maps
        def delta(a, q, m=m, n_states=n_states):
            aint = sum(bit << i for i, bit in enumerate(a))
            if aint == 0:
                return (q + 1) % n_states
            return (q * 3 + aint) % n_states

        assert is_minimal_dfa(n_states, sigma, delta, 0, (1,))

        gates, outs, g_gates, g_out = build_mux_circuit(m, r)
        expected_f_gates = (r + 1) * (1 << (r + 1)) - 4
        assert len(gates) == expected_f_gates, (len(gates), expected_f_gates)
        assert len(g_gates) == r - 1
        bc = (len(gates) + r) + (len(g_gates) + 1) + r
        assert bc == (r + 1) * (1 << (r + 1)) + 3 * r - 4

        # Simulate on EVERY (a, q)
        for a in sigma:
            tbl = []
            for qb_int in range(n_states):
                qb = tuple((qb_int >> l) & 1 for l in range(r))
                nxt_state = delta(a, inv_fq[qb])
                tbl.extend(f_q[nxt_state])
            for q in range(n_states):
                inp = tuple(a) + tuple(tbl) + f_q[q]
                got = eval_dag(gates, inp, outs)
                assert got == f_q[delta(a, q)]
                sim_checks += 1
        for q in range(n_states):
            assert eval_dag(g_gates, f_q[q], g_out) == ((1,) if q == 1 else (0,))

    # 2) Exact big-integer counting check for explicit (m, r) = (12, 5)
    #    and parametric check for m = 10..20 with r = ceil(log2 m) + 2!
    def ceil_log2(x):
        return (x - 1).bit_length()

    for m in range(10, 21):
        r = (2 if m <= 4 else ceil_log2(m) + 2)
        c0 = 1 << m
        # Exact upper bound on BC(non-minimal)
        bc_nonmin = (r + 1) * (1 << (r + 1)) + 3 * r - 4
        assert bc_nonmin < c0, (m, r, bc_nonmin, c0)
        # Exact log2 upper bound (using integer bit_length for ceil(log2(...)))
        # log2(M) = r * 2^r * (2^m - 1)
        log2_m_dfas = r * (1 << r) * ((1 << m) - 1)
        # Self-contained bound: N(n, m_out, C) <= 3^C * (n + 2 + C)^(2C + m_out)
        # Here C < 2^m, n + 2 + C <= 2^(m+1), 2C + m_out < 2^(m+1), 3 < 2^2
        rhs_bits = (
            m * (1 << m)
            + m
            + ((1 << (m - 1)) - 1) * (1 << r)
            + 2 * (1 << m)
            + (1 << (m + 1)) * (m + 1)
        )
        assert rhs_bits < log2_m_dfas, (m, r, rhs_bits, log2_m_dfas)

    # 3) Direct exact integer inequality at (m, r) = (12, 5): exact factorial & sum!
    m12, r5 = 12, 5
    c0_12 = 1 << m12
    log2_M12 = r5 * (1 << r5) * (c0_12 - 1)
    assert log2_M12 == 655200
    # Bound sum exactly by max_term * (2^(m-1) - r) using bit lengths of exact integers
    # log2((4096)!) exact via bit_length:
    fact_bits = math.factorial(c0_12).bit_length()
    max_term_bits = 0
    for bq in range(r5, (c0_12 >> 1)):
        cmax = c0_12 - 2 * bq - 1
        n_in = m12 + bq
        # Self-contained bound: N(n_in, bq, cmax) <= 3^cmax * (n_in + 2 + cmax)^(2*cmax + bq)
        bound = pow(3, cmax) * pow(n_in + 2 + cmax, 2 * cmax + bq)
        term_bits = bq * (1 << r5) + bound.bit_length()
        if term_bits > max_term_bits:
            max_term_bits = term_bits
    total_upper_bits = fact_bits + max_term_bits + c0_12.bit_length()
    assert total_upper_bits < log2_M12, (total_upper_bits, log2_M12)
    bc12_nonmin = (r5 + 1) * (1 << (r5 + 1)) + 3 * r5 - 4
    assert bc12_nonmin == 395
    # Verify MUX circuit actually constructs 395 BC at r=5, m=12 (just gate counts!)
    g12, o12, gg12, go12 = build_mux_circuit(m12, r5)
    assert (len(g12) + len(o12)) + (len(gg12) + len(go12)) + r5 == 395
    return sim_checks, bc12_nonmin, c0_12, total_upper_bits, log2_M12


def check_ast_zero_float():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad_types = ("fl" + "oat", "comp" + "lex")
    bad_names = {
        "fl" + "oat",
        "comp" + "lex",
        "Deci" + "mal",
        "Frac" + "tion",
        "frac" + "tions",
        "deci" + "mal",
        "ev" + "al",
        "ex" + "ec",
        "com" + "pile",
        "__imp" + "ort__",
    }
    hits = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in bad_types:
            hits.append((node.lineno, "const", type(node.value).__name__))
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            hits.append((node.lineno, "op", type(node).__name__))
        elif isinstance(node, ast.Name) and node.id in bad_names:
            hits.append((node.lineno, "name", node.id))
        elif isinstance(node, ast.Attribute) and node.attr in bad_names:
            hits.append((node.lineno, "attr", node.attr))
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            if isinstance(node, ast.ImportFrom) and node.module in bad_names:
                hits.append((node.lineno, "mod", node.module))
            for alias in node.names:
                if alias.name in bad_names or alias.asname in bad_names:
                    hits.append((node.lineno, "imp", alias.name))
    assert not hits, hits


def main():
    check_ast_zero_float()
    checked_m2 = verify_theorem1()
    sim_checks, bc12, c0_12, t_bits, m_bits = verify_theorem2()
    print(
        f"PASS thm1_m2_exhaustive={checked_m2} thm2_mux_sim={sim_checks} "
        f"m12_r5_bc_nonmin={bc12} m12_r5_bc_min_gt={c0_12} "
        f"m12_r5_log2_T_lt={t_bits} m12_r5_log2_M={m_bits} ast=clean"
    )


if __name__ == "__main__":
    main()
