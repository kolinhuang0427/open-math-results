"""Exact zero-float verification of scout-1's s-LRPD probes for
Buss & Johannsen (2016/2017) Proposition 10 open problem."""


def res128(c, d, even_mask):
    cp, cn = c & even_mask, (c >> 1) & even_mask
    dp, dn = d & even_mask, (d >> 1) & even_mask
    piv = (cp & dn) | (cn & dp)
    if piv == 0 or (piv & (piv - 1)) != 0:
        return None
    return (c | d) & ~(piv | (piv << 1))


def build_pyr(h, far_src=False):
    nv = 0
    vid = {}
    for r in range(h):
        for c in range(h - r):
            vid[(r, c, 0)] = nv; nv += 1
            vid[(r, c, 1)] = nv; nv += 1
    PL = lambda v: 1 << (2 * v)
    NL = lambda v: 1 << (2 * v + 1)
    inp, far0 = [], []
    for c in range(h):
        sc = PL(vid[(0, c, 0)]) | PL(vid[(0, c, 1)])
        (far0 if far_src else inp).append(sc)
    for r in range(1, h):
        for c in range(h - r):
            for i in (0, 1):
                for j in (0, 1):
                    inp.append(
                        NL(vid[(r - 1, c, i)])
                        | NL(vid[(r - 1, c + 1, j)])
                        | PL(vid[(r, c, 0)])
                        | PL(vid[(r, c, 1)])
                    )
    inp.append(NL(vid[(h - 1, 0, 0)]))
    inp.append(NL(vid[(h - 1, 0, 1)]))
    even = 0
    for v in range(nv):
        even |= PL(v)
    return inp, far0, nv, vid, even


def s_lrpd_closure(inp, far0, nv, even, W):
    der = set(inp) | set(far0)
    inp_by = [[] for _ in range(2 * nv)]
    der_by = [[] for _ in range(2 * nv)]
    for d in inp:
        m = d
        while m:
            lb = m & -m; inp_by[lb.bit_length() - 1].append(d); m ^= lb
    for d in der:
        m = d
        while m:
            lb = m & -m; der_by[lb.bit_length() - 1].append(d); m ^= lb
    frontier = list(der)
    rnd = 0
    while frontier:
        rnd += 1
        new = set()
        for c in frontier:
            cw = c.bit_count()
            m = c
            while m:
                lb = m & -m; opp = (lb.bit_length() - 1) ^ 1; m ^= lb
                for d in inp_by[opp]:
                    r = res128(c, d, even)
                    if r is not None and r.bit_count() <= W and r not in der:
                        new.add(r)
                for d in der_by[opp]:
                    dw = d.bit_count()
                    if dw > cw + 1 and cw > dw + 1:
                        continue
                    r = res128(c, d, even)
                    if r is not None and ((r & ~c) == 0 or (r & ~d) == 0) and r.bit_count() <= W and r not in der:
                        new.add(r)
        if not new:
            return False, rnd, der
        for r in new:
            der.add(r)
            m = r
            while m:
                lb = m & -m; der_by[lb.bit_length() - 1].append(r); m ^= lb
        frontier = list(new)
        if 0 in der:
            return True, rnd, der
    return False, rnd, der


def main():
    # 1. Single-node unbounded-width forward obstruction: fixpoint=20, w1|w2 absent.
    PL = lambda v: 1 << (2 * v)
    NL = lambda v: 1 << (2 * v + 1)
    even6 = sum(PL(v) for v in range(6))
    inp1 = [NL(i) | NL(2 + j) | PL(4) | PL(5) for i in (0, 1) for j in (0, 1)]
    far1 = [PL(0) | PL(1), PL(2) | PL(3)]
    hit1, _, der1 = s_lrpd_closure(inp1, far1, 6, even6, 6)
    assert not hit1 and len(der1) == 20 and (PL(4) | PL(5)) not in der1
    print(f"[PASS] 1-node obstruction: fixpoint={len(der1)}, w1|w2 absent")

    # 2. Pi_4 W=4 fixpoint=239, NO EMPTY, exact 2-Type invariant!
    inp4, far4, nv4, vid4, even4 = build_pyr(4, far_src=False)
    hit4, rnd4, der4 = s_lrpd_closure(inp4, far4, nv4, even4, 4)
    assert not hit4 and len(der4) == 239 and rnd4 == 7
    row0_mask = 0
    for c in range(4):
        for i in (0, 1):
            row0_mask |= PL(vid4[(0, c, i)]) | NL(vid4[(0, c, i)])
    inp4_set = set(inp4)
    for cl in der4 - inp4_set:
        if cl & row0_mask:
            ok = False
            for k in range(3):
                p1_pair = PL(vid4[(1, k, 0)]) | PL(vid4[(1, k, 1)])
                cone_mask = p1_pair
                for cc in (k, k + 1):
                    for i in (0, 1):
                        cone_mask |= PL(vid4[(0, cc, i)]) | NL(vid4[(0, cc, i)])
                if (cl & p1_pair) == p1_pair and (cl & ~cone_mask) == 0:
                    ok = True
                    break
            assert ok, f"Clause violated 2-Type invariant: {cl}"
    print(f"[PASS] Pi_4 W=4: FIXPOINT rnd={rnd4}, |der|={len(der4)}, 2-Type invariant 100% verified")

    # 3. FAR-source Pi_2 W=4 EMPTY (81), Pi_3 W=4 FIXPOINT (145), Pi_4 W=4 FIXPOINT (172)
    inp2f, far2f, nv2f, _, even2f = build_pyr(2, far_src=True)
    hit2f, rnd2f, der2f = s_lrpd_closure(inp2f, far2f, nv2f, even2f, 4)
    assert hit2f and rnd2f == 6
    inp3f, far3f, nv3f, _, even3f = build_pyr(3, far_src=True)
    hit3f, rnd3f, der3f = s_lrpd_closure(inp3f, far3f, nv3f, even3f, 4)
    assert not hit3f and rnd3f == 7 and len(der3f) == 145
    inp4f, far4f, nv4f, _, even4f = build_pyr(4, far_src=True)
    hit4f, rnd4f, der4f = s_lrpd_closure(inp4f, far4f, nv4f, even4f, 4)
    assert not hit4f and rnd4f == 7 and len(der4f) == 172
    print(f"[PASS] FAR-src: Pi_2 W=4 EMPTY (rnd={rnd2f}, |der|={len(der2f)}), Pi_3 W=4 FIX ({len(der3f)}), Pi_4 W=4 FIX ({len(der4f)})")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
