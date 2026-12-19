#!/usr/bin/env python3
"""Independent zero-float exact verifier for kintali-1011.3840-sgslogcfl-pcomplete.

Written from scratch directly from arXiv:1011.3840v1 (arXiv-RealPaths.tex)
and PROOF.md without reading the author's verify.py.

Pure Python stdlib (zero floating point).
Run with:
    .venv/bin/python -B -W error -u targets/kintali-1011.3840-sgslogcfl-pcomplete/notes/check-2-verify.py
"""

from collections import defaultdict
import random
import sys


# --- 1. Lemma 1: closure (E0, P1, P2) vs direct defn:symgapreal grammar ---
def sg_closure(n: int, vlab: list[int], edges: list[tuple[int, int, str]]) -> list[int]:
    """Compute smallest monochromatic equivalence relation closed under E0, P1, P2."""
    par = list(range(n))

    def find(x: int) -> int:
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x

    def union(a: int, b: int) -> bool:
        ra, rb = find(a), find(b)
        if ra == rb:
            return False
        assert vlab[ra] == vlab[rb], "Non-monochromatic merge!"
        if ra < rb:
            par[rb] = ra
        else:
            par[ra] = rb
        return True

    # Directed adjacency: (u, v, lab) with symmetry push<->pop, eps<->eps
    dir_edges: list[tuple[int, int, str]] = []
    for u, v, lab in edges:
        dir_edges.append((u, v, lab))
        rev = "pop" if lab == "push" else ("push" if lab == "pop" else "eps")
        dir_edges.append((v, u, rev))

    changed = True
    while changed:
        changed = False
        # E0
        for u, v, lab in dir_edges:
            if lab == "eps" and vlab[u] == vlab[v]:
                changed |= union(u, v)
        # P1: u --push--> c, u' --push--> c', u == u', vlab(c) == vlab(c') => c == c'
        buckets_p1: dict[tuple[int, int], int] = {}
        for u, c, lab in dir_edges:
            if lab == "push":
                key = (find(u), vlab[c])
                if key in buckets_p1:
                    changed |= union(buckets_p1[key], c)
                else:
                    buckets_p1[key] = c
        # P2: c --pop--> u, c' --pop--> u', c == c', vlab(u) == vlab(u') => u == u'
        buckets_p2: dict[tuple[int, int], int] = {}
        for c, u, lab in dir_edges:
            if lab == "pop":
                key = (find(c), vlab[u])
                if key in buckets_p2:
                    changed |= union(buckets_p2[key], u)
                else:
                    buckets_p2[key] = u

    return [find(i) for i in range(n)]


def sg_defn_pairs(n: int, vlab: list[int], edges: list[tuple[int, int, str]]) -> set[tuple[int, int]]:
    """Direct recursive closure of defn:symgapreal rules 1-5 on vertex pairs (u, v)."""
    dir_edges = []
    for u, v, lab in edges:
        dir_edges.append((u, v, lab))
        rev = "pop" if lab == "push" else ("push" if lab == "pop" else "eps")
        dir_edges.append((v, u, rev))
    pushes = [(u, v) for u, v, lab in dir_edges if lab == "push"]
    pops = [(u, v) for u, v, lab in dir_edges if lab == "pop"]

    rel = {(i, i) for i in range(n)}  # Rule 1
    for u, v, lab in dir_edges:        # Rule 2
        if lab == "eps" and vlab[u] == vlab[v]:
            rel.add((u, v))
    changed = True
    while changed:
        changed = False
        new_pairs = set()
        # Rule 3: u -push-> c, (c, d) in rel, d -pop-> v, vlab(u)==vlab(v)
        for u, c in pushes:
            for d, v in pops:
                if (c, d) in rel and vlab[u] == vlab[v] and (u, v) not in rel:
                    new_pairs.add((u, v))
        # Rule 4: u -pop-> c, (c, d) in rel, d -push-> v, vlab(u)==vlab(v)
        for u, c in pops:
            for d, v in pushes:
                if (c, d) in rel and vlab[u] == vlab[v] and (u, v) not in rel:
                    new_pairs.add((u, v))
        # Rule 5: (u, w), (w, v) in rel (implies same vlab)
        by_left: dict[int, list[int]] = defaultdict(list)
        for u, w in rel:
            by_left[u].append(w)
        for u, w in list(rel):
            for v in by_left[w]:
                if (u, v) not in rel:
                    new_pairs.add((u, v))
        if new_pairs:
            rel |= new_pairs
            changed = True
    return rel


def check_lemma1() -> None:
    rng = random.Random(20261212)
    for trial in range(60):
        n = rng.randint(2, 8)
        k = rng.randint(1, 3)
        vlab = [rng.randrange(k) for _ in range(n)]
        m = rng.randint(0, 2 * n)
        edges = []
        for _ in range(m):
            u, v = rng.randrange(n), rng.randrange(n)
            if u == v:
                continue
            lab = rng.choice(("push", "pop", "eps"))
            edges.append((u, v, lab))
        reps = sg_closure(n, vlab, edges)
        rel_def = sg_defn_pairs(n, vlab, edges)
        for i in range(n):
            for j in range(n):
                assert ((reps[i] == reps[j]) == ((i, j) in rel_def)), f"Lemma 1 mismatch trial {trial}"
    print("CHECK 1 PASS: Lemma 1 (E0,P1,P2 == defn:symgapreal) verified on 60 random graphs (k=1..3)")


# --- 2. Lemma 2: MCVP <=_L FGMP with exact Sym(Omega) partial-injection soundness ---
# Token = (sym_name, sign) where sign in (+1, -1)
Tok = tuple[str, int]


def inv_word(w: list[Tok]) -> list[Tok]:
    return [(s, -sgn) for s, sgn in reversed(w)]


def is_reduced(w: list[Tok]) -> bool:
    for i in range(len(w) - 1):
        if w[i][0] == w[i + 1][0] and w[i][1] == -w[i + 1][1]:
            return False
    return True


def free_reduce(w: list[Tok]) -> list[Tok]:
    stk: list[Tok] = []
    for s, sgn in w:
        if stk and stk[-1][0] == s and stk[-1][1] == -sgn:
            stk.pop()
        else:
            stk.append((s, sgn))
    return stk


def mcvp_eval(gates: list[tuple]) -> list[int]:
    vals: list[int] = []
    for g in gates:
        kind = g[0]
        if kind == "IN0":
            vals.append(0)
        elif kind == "IN1":
            vals.append(1)
        elif kind == "AND":
            _, u, v = g
            assert 0 <= u < v < len(vals)
            vals.append(vals[u] & vals[v])
        elif kind == "OR":
            _, u, v = g
            assert 0 <= u < v < len(vals)
            vals.append(vals[u] | vals[v])
        else:
            raise AssertionError(kind)
    return vals


def mcvp_to_fgmp(gates: list[tuple]) -> tuple[list[str], list[list[Tok]], list[Tok]]:
    sigma: list[str] = []
    gens: list[list[Tok]] = []
    n = len(gates)
    for i in range(n):
        sigma.append(f"x{i}")
    for i, g in enumerate(gates):
        kind = g[0]
        if kind == "IN0":
            pass
        elif kind == "IN1":
            gens.append([(f"x{i}", 1)])
        elif kind == "OR":
            _, u, v = g
            c1, c2 = f"c{i}_1", f"c{i}_2"
            sigma.extend([c1, c2])
            gens.append([(c1, 1)])
            gens.append([(c2, 1)])
            gens.append([(f"x{u}", 1), (c1, 1), (f"x{u}", -1), (f"x{i}", -1)])
            gens.append([(f"x{v}", 1), (c2, 1), (f"x{v}", -1), (f"x{i}", -1)])
        elif kind == "AND":
            _, u, v = g
            d1, d2 = f"d{i}_1", f"d{i}_2"
            sigma.extend([d1, d2])
            ui = [(f"x{u}", 1), (d1, 1), (f"x{u}", -1)]
            vi = [(f"x{v}", 1), (d2, 1), (f"x{v}", -1)]
            gens.append([(d1, 1)])
            gens.append([(d2, 1)])
            gens.append(ui + vi + inv_word(ui) + inv_word(vi) + [(f"x{i}", -1)])
    target = [(f"x{n - 1}", 1)]
    for w in gens + [target]:
        assert w and is_reduced(w)
    return sigma, gens, target


def verify_lemma2_soundness_action(gates: list[tuple], vals: list[int], sigma: list[str], gens: list[list[Tok]]) -> None:
    """Build exact Sym(Omega) partial injections from PROOF.md L113-133 and verify zero collisions."""
    n = len(gates)
    t_set = {i for i in range(n) if vals[i] == 1}
    f_set = {i for i in range(n) if vals[i] == 0}
    assert (n - 1) in f_set

    # Map letter -> (fwd dict, bwd dict)
    fwd: dict[str, dict] = {a: {} for a in sigma}
    bwd: dict[str, dict] = {a: {} for a in sigma}

    def add_arc(src, letter: str, dst) -> None:
        assert letter in fwd
        assert src not in fwd[letter], f"Source collision on {letter}: {src} -> {fwd[letter][src]} vs {dst}"
        assert dst not in bwd[letter], f"Target collision on {letter}: {bwd[letter][dst]} vs {src} -> {dst}"
        fwd[letter][src] = dst
        bwd[letter][dst] = src

    omega = {"0"} | {f"p{i}" for i in f_set}
    # 1. Base arcs
    for k in range(n):
        if k in t_set:
            add_arc("0", f"x{k}", "0")
        else:
            add_arc("0", f"x{k}", f"p{k}")
    # 2 & 3. Gate arcs
    for i, g in enumerate(gates):
        kind = g[0]
        if kind == "OR":
            _, u, v = g
            c1, c2 = f"c{i}_1", f"c{i}_2"
            add_arc("0", c1, "0")
            add_arc("0", c2, "0")
            if i in t_set:
                if u in f_set:
                    add_arc(f"p{u}", c1, f"p{u}")
                if v in f_set:
                    add_arc(f"p{v}", c2, f"p{v}")
            else:
                assert u in f_set and v in f_set
                s1, s2 = f"s{i}_1", f"s{i}_2"
                omega |= {s1, s2}
                add_arc(f"p{u}", c1, s1)
                add_arc(f"p{i}", f"x{u}", s1)
                add_arc(f"p{v}", c2, s2)
                add_arc(f"p{i}", f"x{v}", s2)
        elif kind == "AND":
            _, u, v = g
            d1, d2 = f"d{i}_1", f"d{i}_2"
            add_arc("0", d1, "0")
            add_arc("0", d2, "0")
            if i in t_set:
                pass
            elif u in t_set and v in f_set:
                b1, r1, cp1, cp2, r2, e1, e2 = (
                    f"b{i}_1", f"r{i}_1", f"cp{i}_1", f"cp{i}_2", f"r{i}_2", f"e{i}_1", f"e{i}_2"
                )
                omega |= {b1, r1, cp1, cp2, r2, e1, e2}
                add_arc(f"p{v}", d2, b1)
                add_arc(r1, f"x{v}", b1)
                add_arc(r1, f"x{u}", cp1)
                add_arc(cp2, d1, cp1)
                add_arc(r2, f"x{u}", cp2)
                add_arc(r2, f"x{v}", e1)
                add_arc(e2, d2, e1)
                add_arc(f"p{i}", f"x{v}", e2)
            else:
                assert u in f_set
                a1, r1, b1, b2, r2, cp1, cp2, r3, e1, e2 = (
                    f"a{i}_1", f"r{i}_1", f"b{i}_1", f"b{i}_2", f"r{i}_2",
                    f"cp{i}_1", f"cp{i}_2", f"r{i}_3", f"e{i}_1", f"e{i}_2"
                )
                omega |= {a1, r1, b1, b2, r2, cp1, cp2, r3, e1, e2}
                add_arc(f"p{u}", d1, a1)
                add_arc(r1, f"x{u}", a1)
                add_arc(r1, f"x{v}", b1)
                add_arc(b1, d2, b2)
                add_arc(r2, f"x{v}", b2)
                add_arc(r2, f"x{u}", cp1)
                add_arc(cp2, d1, cp1)
                add_arc(r3, f"x{u}", cp2)
                add_arc(r3, f"x{v}", e1)
                add_arc(e2, d2, e1)
                add_arc(f"p{i}", f"x{v}", e2)

    # Verify every generator fixes 0, and target sends 0 -> p_{n-1} != 0
    for w in gens:
        cur = "0"
        for letter, sgn in w:
            cur = fwd[letter][cur] if sgn == 1 else bwd[letter][cur]
        assert cur == "0", f"Generator {w} did not fix 0 (ended at {cur})"
    assert fwd[f"x{n - 1}"]["0"] == f"p{n - 1}" != "0"


def check_lemma2_and_lemma3() -> None:
    rng = random.Random(999111)
    true_cnt = 0
    false_cnt = 0
    # 120 random MCVP circuits up to size N=12
    for _ in range(120):
        n = rng.randint(2, 12)
        gates: list[tuple] = []
        for i in range(n):
            if i < 2:
                gates.append((rng.choice(("IN0", "IN1")),))
            else:
                kind = rng.choice(("IN0", "IN1", "AND", "OR", "AND", "OR"))
                if kind in ("IN0", "IN1"):
                    gates.append((kind,))
                else:
                    u, v = sorted(rng.sample(range(i), 2))
                    gates.append((kind, u, v))
        vals = mcvp_eval(gates)
        sigma, gens, target = mcvp_to_fgmp(gates)
        if vals[-1] == 0:
            false_cnt += 1
            verify_lemma2_soundness_action(gates, vals, sigma, gens)
        else:
            true_cnt += 1
            # Verify completeness by explicit subgroup words
            rep: dict[int, list[Tok]] = {}
            gen_set = {tuple(w) for w in gens}
            for i, g in enumerate(gates):
                if vals[i] == 0:
                    continue
                if g[0] == "IN1":
                    assert ((f"x{i}", 1),) in gen_set
                    rep[i] = [(f"x{i}", 1)]
                elif g[0] == "OR":
                    _, u, v = g
                    if vals[u] == 1:
                        w_prod = inv_word([(f"x{u}", 1), (f"c{i}_1", 1), (f"x{u}", -1), (f"x{i}", -1)]) + rep[u] + [(f"c{i}_1", 1)] + inv_word(rep[u])
                    else:
                        w_prod = inv_word([(f"x{v}", 1), (f"c{i}_2", 1), (f"x{v}", -1), (f"x{i}", -1)]) + rep[v] + [(f"c{i}_2", 1)] + inv_word(rep[v])
                    assert free_reduce(w_prod) == [(f"x{i}", 1)]
                    rep[i] = w_prod
                elif g[0] == "AND":
                    _, u, v = g
                    u_w = rep[u] + [(f"d{i}_1", 1)] + inv_word(rep[u])
                    v_w = rep[v] + [(f"d{i}_2", 1)] + inv_word(rep[v])
                    ui = [(f"x{u}", 1), (f"d{i}_1", 1), (f"x{u}", -1)]
                    vi = [(f"x{v}", 1), (f"d{i}_2", 1), (f"x{v}", -1)]
                    w_prod = inv_word(ui + vi + inv_word(ui) + inv_word(vi) + [(f"x{i}", -1)]) + u_w + v_w + inv_word(u_w) + inv_word(v_w)
                    assert free_reduce(w_prod) == [(f"x{i}", 1)]
                    rep[i] = w_prod
            assert free_reduce(rep[n - 1]) == target

    # Lemma 3: psi(a_j) = a^j b a^{-j} injectivity & reducedness on 200 random nonempty reduced words
    for _ in range(200):
        r = rng.randint(1, 6)
        length = rng.randint(1, 15)
        w: list[tuple[int, int]] = []
        while len(w) < length:
            j = rng.randint(1, r)
            sgn = rng.choice((-1, 1))
            if w and w[-1] == (j, -sgn):
                continue
            w.append((j, sgn))
        img: list[Tok] = []
        for j, sgn in w:
            img.extend([("a", 1)] * j + [("b", sgn)] + [("a", -1)] * j)
        red = free_reduce(img)
        assert len(red) >= 3
        assert sum(1 for s, _ in red if s == "b") == len(w)

    print(
        f"CHECK 2 PASS: Lemma 2 verified on 120 random MCVP circuits (true={true_cnt}, false={false_cnt}; "
        f"zero Sym(Omega) collisions, all generators fix 0); Lemma 3 verified on 200 reduced words"
    )


# --- 3. Lemma 4: end-to-end MCVP -> FGMP -> FGMP(F_2) -> SGUSTREAL_{k=2,no-eps,bipartite} ---
def fgmp_f2_to_sgustreal(gens_f2: list[list[Tok]], target_f2: list[Tok]) -> tuple[int, int, list[int], list[tuple[int, int, str]]]:
    # 0 = s, 1 = t (both label 0 = alpha_1)
    vlab = [0, 0]
    side = [0, 0]  # 0 = V_base, 1 = V_mid
    edges: list[tuple[int, int, str]] = []

    def new_v(lab: int, sd: int) -> int:
        idx = len(vlab)
        vlab.append(lab)
        side.append(sd)
        return idx

    def add_word(u_end: int, v_end: int, w: list[Tok]) -> None:
        assert len(w) >= 2
        zs = [u_end] + [new_v(0, 0) for _ in range(len(w) - 1)] + [v_end]
        for idx, (sym, sgn) in enumerate(w):
            m = new_v(0 if sym == "a" else 1, 1)
            if sgn == 1:
                edges.append((zs[idx], m, "push"))
                edges.append((m, zs[idx + 1], "push"))
            else:
                edges.append((zs[idx], m, "pop"))
                edges.append((m, zs[idx + 1], "pop"))

    for g in gens_f2:
        add_word(0, 0, g)
    add_word(1, 0, target_f2)

    # Check bipartite, simple, k=2, no eps
    edge_pairs = set()
    for u, v, lab in edges:
        assert u != v
        assert lab in ("push", "pop")
        assert side[u] != side[v]
        p = (u, v) if u < v else (v, u)
        assert p not in edge_pairs
        edge_pairs.add(p)
    assert set(vlab).issubset({0, 1})
    return 0, 1, vlab, edges


def psi_map(sigma: list[str], w: list[Tok]) -> list[Tok]:
    idx_map = {s: i + 1 for i, s in enumerate(sigma)}
    out: list[Tok] = []
    for s, sgn in w:
        j = idx_map[s]
        out.extend([("a", 1)] * j + [("b", sgn)] + [("a", -1)] * j)
    return free_reduce(out)


def check_lemma4_end_to_end() -> None:
    rng = random.Random(314159)
    # 24 random end-to-end MCVP circuits (mix of true/false, sizes 2..6)
    t_cnt, f_cnt = 0, 0
    for _ in range(24):
        n = rng.randint(2, 6)
        gates: list[tuple] = []
        for i in range(n):
            if i < 2:
                gates.append((rng.choice(("IN0", "IN1")),))
            else:
                kind = rng.choice(("IN0", "IN1", "AND", "OR"))
                if kind in ("IN0", "IN1"):
                    gates.append((kind,))
                else:
                    u, v = sorted(rng.sample(range(i), 2))
                    gates.append((kind, u, v))
        val = mcvp_eval(gates)[-1]
        sigma, gens, target = mcvp_to_fgmp(gates)
        gens_f2 = [psi_map(sigma, g) for g in gens]
        targ_f2 = psi_map(sigma, target)
        s, t, vlab, edges = fgmp_f2_to_sgustreal(gens_f2, targ_f2)
        reps = sg_closure(len(vlab), vlab, edges)
        got = (reps[s] == reps[t])
        assert got == (val == 1), f"E2E mismatch on {gates}: got={got}, val={val}"
        if val == 1:
            t_cnt += 1
        else:
            f_cnt += 1

    # Also explicitly test a in H edge case for Lemma 4: H = <a^2, a^3> => a in H!
    s1, t1, vl1, ed1 = fgmp_f2_to_sgustreal([[("a", 1), ("a", 1)], [("a", 1), ("a", 1), ("a", 1)]], [("a", 1), ("b", 1)])
    r1 = sg_closure(len(vl1), vl1, ed1)
    assert r1[s1] != r1[t1]  # ab not in <a>
    s2, t2, vl2, ed2 = fgmp_f2_to_sgustreal([[("a", 1), ("a", 1)], [("a", 1), ("a", 1), ("a", 1)]], [("a", 1), ("a", 1)])
    r2 = sg_closure(len(vl2), vl2, ed2)
    assert r2[s2] == r2[t2]  # a^2 in <a^2, a^3>
    # Target a*a^-1? No, len>=2: target a^3*b*b^-1? Not reduced; target b*b -> not in <a>; target a*a*a*a -> in <a^2, a^3>!
    # Target a^4 vs b*a*b^-1:
    s3, t3, vl3, ed3 = fgmp_f2_to_sgustreal([[("a", 1), ("a", 1)], [("a", 1), ("a", 1), ("a", 1)]], [("a", 1)] * 5)
    r3 = sg_closure(len(vl3), vl3, ed3)
    assert r3[s3] == r3[t3]

    print(
        f"CHECK 3 PASS: End-to-end MCVP -> SGUSTREAL_{{k=2,no-eps,bipartite}} matched on 24 circuits "
        f"(true={t_cnt}, false={f_cnt}) + a-in-H edge cases (<a^2,a^3>)"
    )


def main() -> int:
    check_lemma1()
    check_lemma2_and_lemma3()
    check_lemma4_end_to_end()
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
