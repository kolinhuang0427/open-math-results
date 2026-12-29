"""Exact pure-stdlib verifier for the minimal n=5 quasi-flag simplicial complex
with a non-flag f-vector (answering Constantinescu-Varbaro arXiv:1004.0170v2,
L185 and Remark L567).

Zero floats, zero complex numbers, zero true division, zero exponentiation.
"""

from itertools import combinations


def closure(facets):
    faces = set()
    for fc in facets:
        fc_set = frozenset(fc)
        for r in range(len(fc_set) + 1):
            for sub in combinations(fc_set, r):
                faces.add(frozenset(sub))
    return frozenset(faces)


def f_vector(faces):
    if not faces:
        return ()
    max_sz = max(len(f) for f in faces)
    counts = [0] * (max_sz + 1)
    for f in faces:
        counts[len(f)] += 1
    return tuple(counts)


def is_flag(faces):
    verts = sorted(next(iter(f)) for f in faces if len(f) == 1)
    edges = {f for f in faces if len(f) == 2}

    def check(avail, cur):
        if len(cur) >= 3 and frozenset(cur) not in faces:
            return False
        for i, u in enumerate(avail):
            nxt = [w for w in avail[i + 1:] if frozenset((u, w)) in edges]
            if not check(nxt, cur + [u]):
                return False
        return True

    return check(verts, [])


def graph_fvec(n, adj):
    counts = [0] * (n + 1)
    counts[0] = 1

    def dfs(avail, sz):
        if sz > 0:
            counts[sz] += 1
        while avail:
            lsb = avail & -avail
            v = lsb.bit_length() - 1
            avail ^= lsb
            dfs(avail & adj[v], sz + 1)

    dfs((1 << n) - 1, 0)
    while len(counts) > 1 and counts[-1] == 0:
        counts.pop()
    return tuple(counts)


def all_flag_fvecs(n):
    edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
    res = set()
    for mask in range(1 << len(edges)):
        adj = [0] * n
        for b, (i, j) in enumerate(edges):
            if (mask >> b) & 1:
                adj[i] |= 1 << j
        res.add(graph_fvec(n, adj))
    return res


def maximal_faces(faces):
    """Return the set of inclusion-maximal faces (facets) of a simplicial complex."""
    return frozenset(f for f in faces if not any(f < g for g in faces))


def all_complexes_on(n):
    """Enumerate all simplicial complexes on [n] whose vertex set is [n] (n <= 4)."""
    assert n <= 4
    verts = [frozenset((i,)) for i in range(n)]
    edges = [frozenset(p) for p in combinations(range(n), 2)]
    out = []
    for em in range(1 << len(edges)):
        E = [edges[b] for b in range(len(edges)) if (em >> b) & 1]
        E_set = set(E)
        base = frozenset([frozenset()] + verts + E)
        # Triangles whose 3 boundary edges are all in E_set
        tris = [
            frozenset(t)
            for t in combinations(range(n), 3)
            if frozenset((t[0], t[1])) in E_set
            and frozenset((t[0], t[2])) in E_set
            and frozenset((t[1], t[2])) in E_set
        ]
        for tm in range(1 << len(tris)):
            T = [tris[b] for b in range(len(tris)) if (tm >> b) & 1]
            cpx = base | frozenset(T)
            out.append(cpx)
            # For n == 4, optionally add the tetrahedron {0,1,2,3} when all 4 triangles are present
            if n == 4 and len(tris) == 4 and tm == 15:
                out.append(cpx | {frozenset((0, 1, 2, 3))})
    return out


def is_induced_subcomplex(sub, comp):
    """Return True iff sub == comp_W for some vertex subset W (necessarily W = vertices of sub)."""
    W = frozenset(next(iter(f)) for f in sub if len(f) == 1)
    ind = frozenset(f for f in comp if f <= W)
    return sub == ind


def main():
    # 1. Verify the n=5 witness Delta and its exact antichain facet set F(Delta).
    delta_facets = [(1, 2), (1, 3), (1, 4), (4, 5), (2, 3, 5)]
    facet_sets = [frozenset(fc) for fc in delta_facets]
    assert len(facet_sets) == len(set(facet_sets)) == 5
    for i, fi in enumerate(facet_sets):
        for j, fj in enumerate(facet_sets):
            if i != j:
                assert not (fi <= fj), f"non-maximal facet {fi} <= {fj}"
    delta = closure(delta_facets)
    assert frozenset(facet_sets) == maximal_faces(delta), "delta_facets != F(Delta)"
    f_delta = f_vector(delta)
    assert f_delta == (1, 5, 7, 1), f"unexpected f(Delta)={f_delta}"
    assert not is_flag(delta), "Delta should not be flag (empty triangle {1,2,3})"

    # 2. Verify Definition \ref{quasi-flag} at v=5, W={2,3,4}.
    del5 = frozenset(f for f in delta if 5 not in f)
    f_del5 = f_vector(del5)
    assert f_del5 == (1, 4, 4), f"unexpected f(Delta\\5)={f_del5}"
    c4 = closure([(1, 2), (2, 3), (3, 4), (1, 4)])
    assert is_flag(c4) and f_vector(c4) == f_del5

    lk5 = frozenset(f - {5} for f in delta if 5 in f)
    W = frozenset({2, 3, 4})
    ind_W = frozenset(f for f in delta if f <= W)
    assert lk5 == ind_W, f"lk_Delta(5) != Delta_W: {lk5} vs {ind_W}"
    assert is_flag(lk5) and f_vector(lk5) == (1, 3, 1)

    # Also note Delta \ 5 is itself NOT flag (empty triangle {1,2,3}).
    assert not is_flag(del5)
    print(f"Delta f={f_delta}, |F(Delta)|={len(facet_sets)}, Delta\\5 f={f_del5} (=f(C_4)), lk(5)=Delta_{{2,3,4}} f={f_vector(lk5)} (flag)")

    # 3. Exhaustively verify (1,5,7,1) is NOT the f-vector of any flag complex.
    flag_f_5 = all_flag_fvecs(5)
    assert (1, 5, 7, 1) not in flag_f_5
    f1_eq_7 = sorted(f for f in flag_f_5 if len(f) >= 3 and f[2] == 7)
    assert f1_eq_7 == [(1, 5, 7, 2), (1, 5, 7, 3), (1, 5, 7, 4, 1)]
    print(f"Exhaustive 5-vertex flag graphs ({1 << 10} graphs): f1=7 -> {f1_eq_7}; (1,5,7,1) absent")

    # 4. Exhaustively verify minimality directly across ALL simplicial complexes on n <= 4
    #    using the literal recursive Definition \ref{quasi-flag}.
    qf_fvecs_by_n = {}
    counts_by_n = []
    for n in (0, 1, 2, 3, 4):
        comps = all_complexes_on(n)
        flag_fn = all_flag_fvecs(n)
        qf_set = set()
        for comp in comps:
            fv = f_vector(comp)
            if n == 0:
                is_qf = True
            else:
                is_qf = False
                for v in range(n):
                    del_v = frozenset(f for f in comp if v not in f)
                    lk_v = frozenset(f - {v} for f in comp if v in f)
                    lk_n = sum(1 for f in lk_v if len(f) == 1)
                    if (
                        f_vector(del_v) in qf_fvecs_by_n[n - 1]
                        and is_induced_subcomplex(lk_v, comp)
                        and f_vector(lk_v) in qf_fvecs_by_n[lk_n]
                    ):
                        is_qf = True
                        break
            if is_qf:
                assert is_flag(comp), f"non-flag quasi-flag complex at n={n}: {fv}"
                assert fv in flag_fn
                qf_set.add(fv)
            elif n == 3 and fv == (1, 3, 3):
                # Explicitly verify K_3 (1,3,3) fails Definition \ref{quasi-flag}
                for v in range(3):
                    lk_v = frozenset(f - {v} for f in comp if v in f)
                    assert not is_induced_subcomplex(lk_v, comp)
        assert qf_set == flag_fn
        qf_fvecs_by_n[n] = qf_set
        counts_by_n.append(len(comps))
    assert counts_by_n == [1, 1, 2, 9, 114]
    print(f"Exhaustive minimality verified across all n<=4 complexes ({counts_by_n}, total={sum(counts_by_n)}): every quasi-flag complex is flag, so n=5 is minimal")

    print("PASS")


if __name__ == "__main__":
    main()
