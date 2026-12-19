"""Independent pure-integer zero-float + raw PySAT verifier for targets/lyons2011-split-star-coloring (Antipodal-Double PROOF.md v2).

Written directly from PROOF.md BEFORE reading finder's verify.py.
Pure int + pysat Cadical195 (zero float, zero ast.Div).
"""

import ast
import itertools
from pysat.solvers import Cadical195


def build_split_star(n, clauses):
    """Construct G_Phi = (K u I, E) exactly as in PROOF.md §2 Layers 1-3."""
    M0 = 5 * n + len(clauses) + 7
    m = len(clauses)
    L_names = []
    for i in range(1, n + 1):
        L_names.extend([("t", i), ("f", i)])
    P_names = []
    for i in range(1, n + 1):
        P_names.extend([("pt", i), ("pf", i)])
    H_names = [("h", i) for i in range(1, n + 1)]
    G_names = [("g", j) for j in range(1, m + 1)]
    K0_names = L_names + P_names + H_names + G_names + [("bL",), ("bP",)] + [("a", r) for r in range(5)]
    assert len(K0_names) == M0
    idx0 = {nm: i for i, nm in enumerate(K0_names)}
    order = {nm: i for i, nm in enumerate(K0_names)}

    def part_of(nm):
        if nm[0] in ("t", "f"):
            return "L"
        if nm[0] in ("pt", "pf"):
            return "P"
        return nm[0]

    def p_of(lnm):
        return ("pt", lnm[1]) if lnm[0] == "t" else ("pf", lnm[1])

    cl_sets = [set(c) for c in clauses]

    def beats_gad(x, y):
        assert x != y
        px, py = part_of(x), part_of(y)
        # Rule 1
        if px == py and px in ("L", "P", "h", "g"):
            return order[x] < order[y]
        # Rule 2
        if px == "L" and py == "P":
            if x[1] != y[1]:
                return True
            return (x[0] == "t" and y[0] == "pt") or (x[0] == "f" and y[0] == "pf")
        if px == "P" and py == "L":
            return not beats_gad(y, x)
        # Rule 3
        if px == "h" and py == "L":
            return True
        if px == "L" and py == "h":
            return False
        if px == "P" and py == "h":
            return x[1] == y[1]
        if px == "h" and py == "P":
            return x[1] != y[1]
        # Rule 4
        if px == "L" and py == "g":
            return x in cl_sets[y[1] - 1]
        if px == "g" and py == "L":
            return y not in cl_sets[x[1] - 1]
        if px in ("P", "h") and py == "g":
            return True
        if px == "g" and py in ("P", "h"):
            return False
        # Rule 5
        if py == "bL" and px in ("L", "P", "h", "g"):
            return px == "L"
        if px == "bL" and py in ("L", "P", "h", "g"):
            return py != "L"
        if px == "bL" and py == "bP":
            return True
        if px == "bP" and py == "bL":
            return False
        if py == "bP" and px in ("L", "P", "h", "g"):
            return px == "P"
        if px == "bP" and py in ("L", "P", "h", "g"):
            return py != "P"
        # Rule 6
        if px == "a" and py == "a":
            return ((y[1] - x[1]) % 5) in (1, 2)
        # Rule 7
        if px == "a":
            if py in ("L", "P", "h", "g"):
                return x[1] in (0, 1)
            if py == "bL":
                return x[1] == 3
            if py == "bP":
                return x[1] == 4
        if py == "a":
            return not beats_gad(y, x)
        raise AssertionError((x, y))

    # Verify tournament property on K0
    for i in range(M0):
        for j in range(i + 1, M0):
            assert beats_gad(K0_names[i], K0_names[j]) != beats_gad(K0_names[j], K0_names[i])

    # Layer 2: T_base on U = K0 u Q (2*M0)
    U_size = 2 * M0
    base_out = [set() for _ in range(U_size)]
    base_in = [set() for _ in range(U_size)]
    def add_b(u, v):
        base_out[u].add(v)
        base_in[v].add(u)
    for i in range(M0):
        for j in range(i + 1, M0):
            if beats_gad(K0_names[i], K0_names[j]):
                add_b(i, j)
                add_b(M0 + j, M0 + i)
            else:
                add_b(j, i)
                add_b(M0 + i, M0 + j)
    for u in range(M0):
        add_b(M0 + u, u)
        for v in range(M0):
            if v != u:
                add_b(v, M0 + u)

    # Verify Lemma 2 (P1, P2, P3) directly!
    L_idx = {idx0[nm] for nm in L_names}
    nonL = set(range(U_size)) - L_idx
    for z in range(U_size):
        assert any(v in nonL and u in nonL and u in base_out[v] for v in base_in[z] for u in base_out[z]), f"P1 fail {z}"
    for i in range(1, n + 1):
        for lnm in (("t", i), ("f", i)):
            assert idx0[("h", i)] in base_out[idx0[p_of(lnm)]]
            assert idx0[lnm] in base_out[idx0[("h", i)]]
    for x in range(U_size):
        for y in range(U_size):
            if x != y:
                assert not (base_in[x] <= base_in[y]), f"P3 fail ({x},{y})"

    # Layer 3: T_0 on K = U u U' u {star} (4*M0 + 1)
    N = 4 * M0 + 1
    star = 4 * M0
    t0_out = [set() for _ in range(N)]
    def add_t0(u, v):
        t0_out[u].add(v)
    for x in range(U_size):
        add_t0(x, star)
        add_t0(star, U_size + x)
        add_t0(U_size + x, x)
        for y in base_out[x]:
            add_t0(x, y)
            add_t0(U_size + x, U_size + y)
            add_t0(U_size + y, x)
            add_t0(y, U_size + x)
    for a in range(N):
        assert len(t0_out[a]) == 2 * M0
    for x in range(U_size):
        assert t0_out[x].isdisjoint(t0_out[U_size + x])
        assert (t0_out[x] | t0_out[U_size + x]) == (set(range(N)) - {U_size + x})

    # Independent set I: locking, var, cls
    B_list = []
    for a in range(N):
        if a in L_idx:
            pa = idx0[p_of(K0_names[a])]
            assert pa in t0_out[a]
            B_list.append(t0_out[a] - {pa})
        else:
            B_list.append(set(t0_out[a]))
    for i in range(1, n + 1):
        B_list.append({star, idx0[("bP",)], idx0[("h", i)], idx0[("t", i)], idx0[("f", i)]})
    for j, c in enumerate(clauses, 1):
        B_list.append({star, idx0[("bL",)], idx0[("g", j)]} | {idx0[p_of(l)] for l in c})

    assert len(B_list) == N + n + m
    assert N + len(B_list) == 41 * n + 9 * m + 58
    for B in B_list:
        assert len(B) < N
    return N, B_list, idx0, p_of, t0_out, U_size, star


def solve_raw_star_sat(N, B_list):
    """Exact raw graph Star N-Coloring SAT (K fixed to colors 0..N-1; forbids every 2-colored P4!)."""
    # Variables: col[w, c] for w in I, c in K \ B_list[w]
    nxt = 1
    cvar = {}
    clauses = []
    for w, B in enumerate(B_list):
        allowed = [c for c in range(N) if c not in B]
        vs = []
        for c in allowed:
            cvar[(w, c)] = nxt
            vs.append(nxt)
            nxt += 1
        clauses.append(vs)
        for i in range(len(vs)):
            for j in range(i + 1, len(vs)):
                clauses.append([-vs[i], -vs[j]])
    # For every pair (w1, c1), (w2, c2) with c1 in B[w2] and c2 in B[w1]: forbid both!
    # That is LITERALLY the P4 w1 - c2 - c1 - w2 having colors c1, c2, c1, c2!
    by_col = [set() for _ in range(N)]
    for (w, c) in cvar:
        by_col[c].add(w)
    for w1, B1 in enumerate(B_list):
        for c2 in B1:
            for w2 in by_col[c2]:
                if w1 == w2:
                    continue
                for c1 in B_list[w2]:
                    if (w1, c1) in cvar:
                        clauses.append([-cvar[(w1, c1)], -cvar[(w2, c2)]])
    with Cadical195(bootstrap_with=clauses) as sv:
        ok = sv.solve()
        if not ok:
            return False, None
        model = set(sv.get_model())
        f = {}
        for (w, c), vid in cvar.items():
            if vid in model:
                f[w] = c
        return True, f


def verify_raw_star_coloring(N, B_list, f):
    """Verify full graph G = (K u I, E) star N-coloring directly on all (c1, c2) pairs."""
    assert len(f) == len(B_list)
    for w, B in enumerate(B_list):
        assert 0 <= f[w] < N and f[w] not in B
    # Check no 2-colored P4: for every distinct pair c1, c2, no (w1, w2) with f(w1)=c1, c2 in B[w1], f(w2)=c2, c1 in B[w2]
    inv = [[] for _ in range(N)]
    for w, c in f.items():
        inv[c].append(w)
    for c1 in range(N):
        for w1 in inv[c1]:
            for c2 in B_list[w1]:
                for w2 in inv[c2]:
                    assert c1 not in B_list[w2], f"2-colored P4: {w1}-{c2}-{c1}-{w2}"


def sat_3sat(n, clauses):
    for mk in range(1 << n):
        ok = True
        for c in clauses:
            if not any((((mk >> (lnm[1] - 1)) & 1) == (1 if lnm[0] == "t" else 0)) for lnm in c):
                ok = False
                break
        if ok:
            return mk
    return None


def main():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    for node in ast.walk(tree):
        assert not (isinstance(node, ast.Constant) and isinstance(node.value, float))
        assert not isinstance(node, ast.Div)

    tests = [
        ("UNSAT_1v", 1, [[("t", 1)], [("f", 1)]]),
        ("SAT_1v", 1, [[("t", 1)]]),
        ("SAT_2v_xor", 2, [[("t", 1), ("t", 2)], [("f", 1), ("f", 2)]]),
        ("UNSAT_2v", 2, [[("t", 1), ("t", 2)], [("f", 1), ("t", 2)], [("t", 1), ("f", 2)], [("f", 1), ("f", 2)]]),
        ("SAT_3v", 3, [[("t", 1), ("t", 2), ("t", 3)], [("f", 1), ("f", 2)], [("f", 2), ("f", 3)], [("f", 1), ("f", 3)]]),
    ]
    for nm, n, cls in tests:
        mk = sat_3sat(n, cls)
        N, B_list, idx0, p_of, t0_out, U_size, star = build_split_star(n, cls)
        # Verify explicit Lemma 4 completeness witness on SAT cases
        if mk is not None:
            f_wit = {}
            for a in range(N):
                f_wit[a] = a
            for i in range(1, n + 1):
                val = (mk >> (i - 1)) & 1
                f_wit[N + i - 1] = idx0[("pf", i) if val == 1 else ("pt", i)]
            for j, c in enumerate(cls, 1):
                lit = next(l for l in c if (((mk >> (l[1] - 1)) & 1) == (1 if l[0] == "t" else 0)))
                f_wit[N + n + j - 1] = idx0[lit]
            verify_raw_star_coloring(N, B_list, f_wit)
        got, f_sat = solve_raw_star_sat(N, B_list)
        assert got == (mk is not None), f"Mismatch {nm}: got={got}, mk={mk}"
        if got:
            verify_raw_star_coloring(N, B_list, f_sat)
        print(f"OK {nm:12s}: N={N} |V|={N+len(B_list)} -> {'YES' if got else 'NO'}")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
