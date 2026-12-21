"""Exact zero-float verifier for scout-3's NEXPTIME-completeness proof of
SAT(exists*forall*[A]) and FinSAT(exists*forall*[A]) over unbounded-arity
vocabularies (arXiv:1410.5037v2 / MFCS 2016, LIPIcs 58:60).

Checks:
1. Zero-float AST audit (no floats, /, //, **).
2. Non-downwards-closed, substructure-closed generalized atom verification
   (atom_nondc_subclosed: rel(X, (x0, x1)) is symmetric) exhaustively over {0,1}
   plus a 3-element check on {0,1,2}.
3. Exact witness construction in the Small-Model Property (Claim) for lax
   semantics, including shadowed existential prefix (exists x0 exists x1 exists x0)
   and the non-DC lax-exists scenario.
4. Exact equivalence between the NEXPTIME certificate verifier and direct
   recursive team-semantics evaluation on finite models (lax and strict, 92 teams).
5. End-to-end sentence-level Small-Model Property check (shrinking a 3-element
   model to |B| <= max(1, k), covering k=0, shadowed k=3, and (c) the
   forall-shadows-exists counterexample exists x0 exists x1 exists x2 forall x0
   showing unnormalized 4 != 2 vs normalized 4 == 4).
6. Exact integer encoding-size bounds (|A|, |R^A|, |X'|, |rel(Y,z)|) and
   asymptotic bound c*N*ceil(log2(N+1)) <= N^2 for c in {1,2,5,10,20}.
7. Mutation tests (2/2 certificate-verifier mutants: incomplete OR union and
   strict OR overlap).
"""

import ast
import itertools

# ---------------------------------------------------------------------------
# Generalized atoms & closure helpers
# ---------------------------------------------------------------------------

def atom_dep(A, X, args):
    """Dependence atom =(x1,...,xk, y): functionally determined."""
    xs, y = args[:-1], args[-1]
    seen = {}
    for s in X:
        key = tuple(s[v] for v in xs)
        val = s[y]
        if key in seen and seen[key] != val:
            return False
        seen[key] = val
    return True

def atom_nondc_subclosed(A, X, args):
    """Non-downwards-closed, substructure-closed generalized atom of type (1, 1):
    holds iff {(s[x0], s[x1]) : s in X} is symmetric."""
    x0, x1 = args
    pairs = {(s[x0], s[x1]) for s in X}
    return all((b, a) in pairs for (a, b) in pairs)

def restrict_team(X, B):
    return frozenset(s for s in X if all(val in B for val in s))

def extend_team_all(X, var_idx, A):
    out = set()
    for s in X:
        for a in A:
            ns = list(s)
            ns[var_idx] = a
            out.add(tuple(ns))
    return frozenset(out)

def build_shadowed_lax_witness(prefix, Z, B):
    """Construct exact supplementing functions F'_i from PROOF.md §2 Claim
    for any non-empty team Z subseteq B^{V_exists} and any prefix (including
    repeated/shadowed variables). Returns teams Z_0, ..., Z_k."""
    assert len(Z) >= 1 and len(B) >= 1
    b0 = B[0]
    last = {}
    for i, v in enumerate(prefix):
        last[v] = i
    Z_dicts = [dict(r) for r in Z]
    cur = [{}]
    history = [frozenset(tuple(sorted(d.items())) for d in cur)]
    S_prev = set()
    for i, v in enumerate(prefix):
        nxt = []
        if i < last[v]:
            for t in cur:
                nt = dict(t)
                nt[v] = b0
                nxt.append(nt)
        else:
            S_i = S_prev | {v}
            for t in cur:
                base = {u: t[u] for u in S_prev}
                vals = set()
                for r in Z_dicts:
                    if all(r[u] == base[u] for u in S_prev):
                        vals.add(r[v])
                assert vals, f"F'_{i}({t}) became empty!"
                for a in sorted(vals):
                    nt = dict(t)
                    nt[v] = a
                    nxt.append(nt)
            S_prev = S_i
        seen = {}
        for d in nxt:
            seen[tuple(sorted(d.items()))] = d
        cur = list(seen.values())
        history.append(frozenset(seen.keys()))
    target = frozenset(tuple(sorted(r.items())) for r in Z_dicts)
    assert history[-1] == target, f"got {history[-1]} != {target}"
    return history

def pow_exact(base, exp):
    assert exp >= 0
    res = 1
    for _ in range(exp):
        res *= base
    return res

def ceil_log2(x):
    assert x >= 1
    return (x - 1).bit_length()

# ---------------------------------------------------------------------------
# Formula AST & exact recursive vs certificate evaluators
# ---------------------------------------------------------------------------

def eval_qf_rec(A, R_bin, X, f, *, strict=False):
    tag = f[0]
    if tag == "eq":
        u, v = f[1], f[2]
        return all(s[u] == s[v] for s in X)
    if tag == "neq":
        u, v = f[1], f[2]
        return all(s[u] != s[v] for s in X)
    if tag == "rel":
        rname, idxs = f[1], f[2]
        tbl = R_bin[rname]
        return all(tuple(s[i] for i in idxs) in tbl for s in X)
    if tag == "nrel":
        rname, idxs = f[1], f[2]
        tbl = R_bin[rname]
        return all(tuple(s[i] for i in idxs) not in tbl for s in X)
    if tag == "atom":
        fn, idxs = f[1], f[2]
        return fn(A, X, idxs)
    if tag == "and":
        return eval_qf_rec(A, R_bin, X, f[1], strict=strict) and eval_qf_rec(A, R_bin, X, f[2], strict=strict)
    if tag == "or":
        X_list = list(X)
        if strict:
            for mask in range(1 << len(X_list)):
                Y = frozenset(X_list[i] for i in range(len(X_list)) if (mask >> i) & 1)
                Z = frozenset(X_list[i] for i in range(len(X_list)) if not ((mask >> i) & 1))
                if eval_qf_rec(A, R_bin, Y, f[1], strict=True) and eval_qf_rec(A, R_bin, Z, f[2], strict=True):
                    return True
            return False
        else:
            for choices in itertools.product((0, 1, 2), repeat=len(X_list)):
                Y = frozenset(X_list[i] for i in range(len(X_list)) if choices[i] in (0, 2))
                Z = frozenset(X_list[i] for i in range(len(X_list)) if choices[i] in (1, 2))
                if eval_qf_rec(A, R_bin, Y, f[1], strict=False) and eval_qf_rec(A, R_bin, Z, f[2], strict=False):
                    return True
            return False
    raise ValueError(tag)

def verify_qf_cert(A, R_bin, X_top, f, cert, path=(), *, strict=False):
    Y = cert[path]
    if path == ():
        if Y != X_top:
            return False
    tag = f[0]
    if tag in ("eq", "neq", "rel", "nrel", "atom"):
        return eval_qf_rec(A, R_bin, Y, f, strict=strict)
    if tag == "and":
        return (cert[path + (0,)] == Y and cert[path + (1,)] == Y
                and verify_qf_cert(A, R_bin, X_top, f[1], cert, path + (0,), strict=strict)
                and verify_qf_cert(A, R_bin, X_top, f[2], cert, path + (1,), strict=strict))
    if tag == "or":
        Y1, Y2 = cert[path + (0,)], cert[path + (1,)]
        if (Y1 | Y2) != Y:
            return False
        if strict and (Y1 & Y2):
            return False
        return (verify_qf_cert(A, R_bin, X_top, f[1], cert, path + (0,), strict=strict)
                and verify_qf_cert(A, R_bin, X_top, f[2], cert, path + (1,), strict=strict))
    raise ValueError(tag)

def build_qf_cert_if_sat(A, R_bin, X, f, out, path=(), *, strict=False):
    out[path] = X
    tag = f[0]
    if tag in ("eq", "neq", "rel", "nrel", "atom"):
        return eval_qf_rec(A, R_bin, X, f, strict=strict)
    if tag == "and":
        return (build_qf_cert_if_sat(A, R_bin, X, f[1], out, path + (0,), strict=strict)
                and build_qf_cert_if_sat(A, R_bin, X, f[2], out, path + (1,), strict=strict))
    if tag == "or":
        X_list = list(X)
        if strict:
            for mask in range(1 << len(X_list)):
                Y = frozenset(X_list[i] for i in range(len(X_list)) if (mask >> i) & 1)
                Z = frozenset(X_list[i] for i in range(len(X_list)) if not ((mask >> i) & 1))
                c1, c2 = {}, {}
                if (build_qf_cert_if_sat(A, R_bin, Y, f[1], c1, path + (0,), strict=True)
                        and build_qf_cert_if_sat(A, R_bin, Z, f[2], c2, path + (1,), strict=True)):
                    out.update(c1)
                    out.update(c2)
                    return True
            return False
        else:
            for choices in itertools.product((0, 1, 2), repeat=len(X_list)):
                Y = frozenset(X_list[i] for i in range(len(X_list)) if choices[i] in (0, 2))
                Z = frozenset(X_list[i] for i in range(len(X_list)) if choices[i] in (1, 2))
                c1, c2 = {}, {}
                if (build_qf_cert_if_sat(A, R_bin, Y, f[1], c1, path + (0,), strict=False)
                        and build_qf_cert_if_sat(A, R_bin, Z, f[2], c2, path + (1,), strict=False)):
                    out.update(c1)
                    out.update(c2)
                    return True
            return False
    raise ValueError(tag)

def main():
    # Suite 0: Zero-float AST audit
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            bad.append(("float", node.lineno))
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow)):
            bad.append((type(node).__name__, getattr(node, "lineno", -1)))
    assert not bad, f"AST_BAD: {bad}"
    print("AST_BAD: []")

    # Suite 1: Non-DC, substructure-closed generalized atom verification
    A3 = (0, 1, 2)
    X_sym = frozenset([(0, 1), (1, 0)])
    X_sub = frozenset([(0, 1)])
    assert atom_nondc_subclosed(A3, X_sym, (0, 1))
    assert not atom_nondc_subclosed(A3, X_sub, (0, 1))
    checked_sc = 0
    all_pairs = list(itertools.product((0, 1), repeat=2))
    for mask in range(1 << len(all_pairs)):
        X = frozenset(all_pairs[i] for i in range(len(all_pairs)) if (mask >> i) & 1)
        if atom_nondc_subclosed((0, 1), X, (0, 1)):
            for bmask in range(1, 4):
                B = {i for i in (0, 1) if (bmask >> i) & 1}
                assert atom_nondc_subclosed(tuple(sorted(B)), restrict_team(X, B), (0, 1))
                checked_sc += 1
    X_crit = frozenset([(0, 1), (1, 0), (2, 2)])
    assert atom_nondc_subclosed(A3, X_crit, (0, 1))
    for b in ((0,), (1,), (2,), (0, 1), (0, 2), (1, 2)):
        assert atom_nondc_subclosed(b, restrict_team(X_crit, set(b)), (0, 1))
    print(f"SUITE 1 PASS: atom_nondc_subclosed non-DC verified & substructure-closed ({checked_sc} pairs + 3-elt check)")

    # Suite 2: Shadowed & non-DC lax existential witness construction
    prefix = ("x0", "x1", "x0")
    B2 = (0, 1)
    Z_samples = [
        [{"x0": 0, "x1": 1}, {"x0": 1, "x1": 0}],
        [{"x0": 0, "x1": 0}],
        [{"x0": 0, "x1": 0}, {"x0": 0, "x1": 1}, {"x0": 1, "x1": 1}],
        [{"x0": 0, "x1": 1}, {"x0": 1, "x1": 0}, {"x0": 1, "x1": 1}, {"x0": 0, "x1": 0}],
    ]
    for Z in Z_samples:
        hist = build_shadowed_lax_witness(prefix, Z, B2)
        assert len(hist) == len(prefix) + 1
    prefix3 = ("x0", "x1", "x2")
    hist3 = build_shadowed_lax_witness(prefix3, [{"x0": 0, "x1": 1, "x2": 0}], (0, 1))
    assert hist3[-1] == frozenset([(("x0", 0), ("x1", 1), ("x2", 0))])
    print("SUITE 2 PASS: shadowed & non-DC lax existential witness construction exact (5/5 cases)")

    # Suite 3: NEXPTIME certificate verifier matches recursive eval (lax & strict)
    phi = ("and",
           ("or", ("rel", "E", (0, 1)), ("atom", atom_nondc_subclosed, (0, 1))),
           ("atom", atom_dep, (0, 2)))
    R_tbl = {"E": frozenset([(0, 0), (1, 1)])}
    for strict_mode in (False, True):
        ok_cnt = 0
        no_cnt = 0
        triples = list(itertools.product((0, 1), repeat=3))
        for ksz in (1, 2, 3):
            for comb in itertools.combinations(triples, ksz):
                X = frozenset(comb)
                rec = eval_qf_rec((0, 1), R_tbl, X, phi, strict=strict_mode)
                cert = {}
                built = build_qf_cert_if_sat((0, 1), R_tbl, X, phi, cert, strict=strict_mode)
                assert rec == built
                if rec:
                    assert verify_qf_cert((0, 1), R_tbl, X, phi, cert, strict=strict_mode)
                    ok_cnt += 1
                else:
                    no_cnt += 1
        assert ok_cnt > 0 and no_cnt > 0
        print(f"SUITE 3 PASS [strict={strict_mode}]: cert matches recursive eval ({ok_cnt} accept, {no_cnt} reject)")

    # Suite 4: End-to-end sentence-level Small-Model Property check
    # (a) k=0 universal sentence: forall y. R(y, y) on A={0,1,2} shrinks to |B|=1
    phi_k0 = ("rel", "R", (0, 0))
    R_k0 = {"R": frozenset([(0, 0), (1, 1), (2, 2)])}
    X_k0_A = frozenset([(0,), (1,), (2,)])
    assert eval_qf_rec(A3, R_k0, X_k0_A, phi_k0, strict=False)
    B_k0 = (0,)
    R_k0_B = {"R": frozenset(t for t in R_k0["R"] if all(v in B_k0 for v in t))}
    X_k0_B = frozenset([(0,)])
    assert len(B_k0) == 1 and eval_qf_rec(B_k0, R_k0_B, X_k0_B, phi_k0, strict=False)
    # (b) shadowed k=3 sentence: exists x0 exists x1 exists x0 forall y. (atom_nondc(x0, x1) & E(y, y))
    # X on A={0,1,2}: {(x0=0,x1=1), (x0=1,x1=0), (x0=2,x1=2)}; pick s=(0,1) -> B={0,1} (|B|=2 <= max(1,3)=3)
    phi_sh = ("and", ("atom", atom_nondc_subclosed, (0, 1)), ("rel", "E", (2, 2)))
    R_sh = {"E": frozenset([(0, 0), (1, 1), (2, 2)])}
    X_ex_A = frozenset([(0, 1, 0), (1, 0, 0), (2, 2, 0)])
    X_all_A = extend_team_all(X_ex_A, 2, A3)
    assert eval_qf_rec(A3, R_sh, X_all_A, phi_sh, strict=False)
    Z_ex_B = restrict_team(frozenset([(0, 1), (1, 0), (2, 2)]), {0, 1})
    Z_dicts = [{"x0": a, "x1": b} for (a, b) in Z_ex_B]
    hist_sh = build_shadowed_lax_witness(("x0", "x1", "x0"), Z_dicts, (0, 1))
    assert len(hist_sh) == 4
    X_ex_B = frozenset([(a, b, 0) for (a, b) in Z_ex_B])
    X_all_B = extend_team_all(X_ex_B, 2, (0, 1))
    R_sh_B = {"E": frozenset(t for t in R_sh["E"] if all(v in (0, 1) for v in t))}
    cert_sh = {}
    assert build_qf_cert_if_sat((0, 1), R_sh_B, X_all_B, phi_sh, cert_sh, strict=False)
    assert verify_qf_cert((0, 1), R_sh_B, X_all_B, phi_sh, cert_sh, strict=False)
    # (c) forall-shadows-exists counterexample (check-3 #1157):
    #     exists x0 exists x1 exists x2 forall x0 on A={0,1,2}, B={0,1}, X={(0,0,1),(2,1,0)}
    #     Unnormalized (X[A/x0])|B has size 4 != 2 = |(X|B)[B/x0]|; normalized prefix
    #     exists x1 exists x2 forall x0 drops x0 from V'_exists and matches identically!
    X_raw = frozenset([(0, 0, 1), (2, 1, 0)])
    lhs_unnorm = restrict_team(extend_team_all(X_raw, 0, A3), {0, 1})
    rhs_unnorm = extend_team_all(restrict_team(X_raw, {0, 1}), 0, (0, 1))
    assert len(lhs_unnorm) == 4 and len(rhs_unnorm) == 2 and lhs_unnorm != rhs_unnorm
    # Normalized X' restricts to V'_exists = {x1, x2} (slots 1, 2)
    X_norm = frozenset((s[1], s[2]) for s in X_raw)
    # Apply forall x0 over A3 (appending slot x0) vs over B=(0,1):
    def ext_fresh_all(Xp, dom):
        return frozenset((s[0], s[1], a) for s in Xp for a in dom)
    lhs_norm = restrict_team(ext_fresh_all(X_norm, A3), {0, 1})
    rhs_norm = ext_fresh_all(restrict_team(X_norm, {0, 1}), (0, 1))
    assert lhs_norm == rhs_norm and len(lhs_norm) == 4
    # Also confirm exact equality of final universal teams: X[A/x0] == X'[A/x0] (reordered to (x1,x2,x0))
    assert frozenset((s[1], s[2], s[0]) for s in extend_team_all(X_raw, 0, A3)) == ext_fresh_all(X_norm, A3)
    print("SUITE 4 PASS: end-to-end Small-Model Property verified (k=0 -> |B|=1; shadowed k=3 -> |B|=2<=3; forall-shadows-exists normalized 4==4)")

    # Suite 5: Exact integer encoding & asymptotic bounds (no floats/divs/pows)
    # Check |A|<=N, bit_vec_A, tuple_list_A, tuple_list_X, rel_bit_vec all <= 2^{(N+3)*ceil(log2(N+1))}
    # and c * N * ceil(log2(N+1)) <= N^2 for explicit thresholds for c in {1,2,5,10,20}.
    for N in (2, 4, 8, 12):
        cl = ceil_log2(N + 1)
        NN = pow_exact(N, N)
        bit_vec_A = N * NN
        tuple_list_A = N * NN * N * cl
        tuple_list_X = NN * N * cl
        rel_bit_vec = N * NN
        cap = 1 << ((N + 3) * cl)
        assert bit_vec_A <= cap and tuple_list_A <= cap and tuple_list_X <= cap and rel_bit_vec <= cap
    for c in (1, 2, 5, 10, 20):
        n0 = None
        for N in range(2, 500):
            if c * N * ceil_log2(N + 1) <= N * N:
                if all(c * M * ceil_log2(M + 1) <= M * M for M in range(N, N + 100)):
                    n0 = N
                    break
        assert n0 is not None, f"no threshold for c={c}"
    print("SUITE 5 PASS: exact integer encoding & asymptotic bounds c*N*ceil(log2(N+1)) <= N^2 verified")

    # Suite 6: Mutation tests (2/2)
    X_m = frozenset([(0, 1, 0), (1, 0, 1)])
    cert_m = {}
    assert build_qf_cert_if_sat((0, 1), R_tbl, X_m, phi, cert_m, strict=False)
    assert verify_qf_cert((0, 1), R_tbl, X_m, phi, cert_m, strict=False)
    bad_cert = dict(cert_m)
    bad_cert[(0, 1)] = frozenset()
    assert not verify_qf_cert((0, 1), R_tbl, X_m, phi, bad_cert, strict=False)

    X_ov = frozenset([(0, 0, 0)])
    cert_ov = {}
    assert build_qf_cert_if_sat((0, 1), R_tbl, X_ov, phi, cert_ov, strict=True)
    bad_ov = dict(cert_ov)
    bad_ov[(0, 0)] = X_ov
    bad_ov[(0, 1)] = X_ov
    assert not verify_qf_cert((0, 1), R_tbl, X_ov, phi, bad_ov, strict=True)
    print("SUITE 6 PASS: 2/2 certificate-verifier mutants caught (incomplete union & strict overlap)")
    print("PASS")

if __name__ == "__main__":
    main()
