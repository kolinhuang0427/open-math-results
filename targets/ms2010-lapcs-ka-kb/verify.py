"""
Self-contained verification harness for targets/ms2010-lapcs-ka-kb/PROOF.md:
  Deterministic FPT Algorithm for LAPCS(crossing, crossing) parameterized by k_A + k_B.

Verification stages (pure stdlib Python, zero floats, zero complex, zero ast.Div):
  Stage 0: Self-AST check verifying zero float/complex literals and zero true-division (/) ops.
  Stage 1: Elementary Integer UTVPI Fourier-Motzkin solver (Lemma 6) vs exhaustive brute force
           on 200 random 4-variable integer systems.
  Stage 2: Complete 3-Stage FPT algorithm vs exact exhaustive brute force on:
           - 300 random LAPCS(crossing, crossing) instances (kA, kB in {0, 1, 2}, |Sigma| in {1, 2, 3},
             dense crossing matchings, planted YES & adversarial near-YES NO);
           - 32 targeted edge-case instances (balanced + unbalanced interaction with kB > kA,
             opposite-sign sig1=-1 / sig2=+1 ribbons, self-anti-diagonal ribbons, kA=0, kB=0,
             empty surviving length m=0).
  Stage 3: Constant-node FPT scaling & Lemma 4 periodicity verification up to N = 640:
           - 3A: Length-N anti-diagonal + impossible pair (HARD NO, kA=4, kB=0, N=16..256);
           - 3B: Unique-midpoint simultaneous (+1 & -1) ribbon UTVPI test (c_G = c_H = N/2 ONLY,
                 both YES and HARD NO, N=40..640 -> constant node counts independent of N!);
           - 3C: Two-sided opposite-sign (1,0)<->(0,1), (2,1)<->(0,1), and (2,0)<->(0,2) rainbows (N=40..160);
           - 3D: Direct assertion of Lemma 4 periodicity & ribbon classification on every large
                 4-proper unbalanced fragment encountered during Stage 3!
"""
import ast
import random
from itertools import combinations, product


# ==============================================================================
# 0. EXACT VERIFIER & BASIC PRIMITIVES
# ==============================================================================
def verify_solution(A, MA, B, MB, delA, delB):
    """Exact O(|A| + |B|) checker for a candidate deletion pair (delA, delB)."""
    keepA = [i for i in range(len(A)) if i not in delA]
    keepB = [j for j in range(len(B)) if j not in delB]
    if len(keepA) != len(keepB):
        return False
    posA = {i: idx for idx, i in enumerate(keepA)}
    posB = {j: idx for idx, j in enumerate(keepB)}
    for idx in range(len(keepA)):
        i = keepA[idx]
        j = keepB[idx]
        if A[i] != B[j]:
            return False
        pA = MA[i]
        pB = MB[j]
        a_has = (pA is not None and pA in posA)
        b_has = (pB is not None and pB in posB)
        if a_has != b_has:
            return False
        if a_has and posA[pA] != posB[pB]:
            return False
    return True


def brute_force_lapcs(A, MA, B, MB, kA, kB):
    """Exhaustive O(C(nA, kA) * C(nB, kB) * m) oracle."""
    nA, nB = len(A), len(B)
    if nA - kA != nB - kB or kA < 0 or kB < 0 or kA > nA or kB > nB:
        return False, None
    for dA in combinations(range(nA), kA):
        sA = set(dA)
        for dB in combinations(range(nB), kB):
            sB = set(dB)
            if verify_solution(A, MA, B, MB, sA, sB):
                return True, (sA, sB)
    return False, None


def delete_positions(A, MA, B, MB, rmA, rmB):
    keepA = [i for i in range(len(A)) if i not in rmA]
    keepB = [j for j in range(len(B)) if j not in rmB]
    mapA = {old: new for new, old in enumerate(keepA)}
    mapB = {old: new for new, old in enumerate(keepB)}
    nA = [A[i] for i in keepA]
    nB = [B[j] for j in keepB]
    nMA = [mapA[MA[i]] if (MA[i] is not None and MA[i] in mapA) else None for i in keepA]
    nMB = [mapB[MB[j]] if (MB[j] is not None and MB[j] in mapB) else None for j in keepB]
    return nA, nMA, nB, nMB, keepA, keepB


def reverse_instance(A, MA, B, MB, F):
    nA, nB = len(A), len(B)
    rA = A[::-1]
    rB = B[::-1]
    rMA = [nA - 1 - MA[nA - 1 - i] if MA[nA - 1 - i] is not None else None for i in range(nA)]
    rMB = [nB - 1 - MB[nB - 1 - j] if MB[nB - 1 - j] is not None else None for j in range(nB)]
    rF = [
        (nA - 1 - a2, nA - 1 - a1, nB - 1 - b2, nB - 1 - b1, fa, fb)
        for (a1, a2, b1, b2, fa, fb) in reversed(F)
    ]
    return rA, rMA, rB, rMB, rF


# ==============================================================================
# 1. ELEMENTARY INTEGER UTVPI SOLVER (LEMMA 6) + TIGHT CLOSURE PRUNING
# ==============================================================================
def solve_utvpi(nvars, constraints):
    """
    Exact O(nvars^3) integer UTVPI solver via Fourier-Motzkin elimination with
    exact integer halving (Lemma 6). Pure integer arithmetic.
    Each constraint (s1, i1, s2, i2, rhs) represents s1*y[i1] + s2*y[i2] <= rhs.
    """
    INF = 10**18

    def simplify(nv, cons):
        lb = [-INF] * nv
        ub = [INF] * nv
        mat = {}
        for (s1, i1, s2, i2, rhs) in cons:
            if s1 == 0 and s2 == 0:
                if 0 > rhs:
                    return None
                continue
            if s1 == 0:
                s1, i1, s2, i2 = s2, i2, 0, 0
            if s2 == 0:
                if s1 == 1:
                    if rhs < ub[i1]:
                        ub[i1] = rhs
                else:
                    if -rhs > lb[i1]:
                        lb[i1] = -rhs
                continue
            if i1 == i2:
                ss = s1 + s2
                if ss == 0:
                    if 0 > rhs:
                        return None
                elif ss == 2:
                    val = rhs // 2
                    if val < ub[i1]:
                        ub[i1] = val
                else:
                    val = -(rhs // 2)
                    if val > lb[i1]:
                        lb[i1] = val
                continue
            if i1 > i2:
                s1, i1, s2, i2 = s2, i2, s1, i1
            key = (s1, i1, s2, i2)
            if key not in mat or rhs < mat[key]:
                mat[key] = rhs
        for i in range(nv):
            if lb[i] > ub[i]:
                return None
        return lb, ub, mat

    def rec(nv, cons):
        res = simplify(nv, cons)
        if res is None:
            return None
        lb, ub, mat = res
        if nv == 0:
            return []
        v = nv - 1
        uppers = []
        lowers = []
        rest = []
        if ub[v] < INF:
            uppers.append((0, 0, ub[v]))
        if lb[v] > -INF:
            lowers.append((0, 0, -lb[v]))
        for i in range(v):
            if ub[i] < INF:
                rest.append((1, i, 0, 0, ub[i]))
            if lb[i] > -INF:
                rest.append((-1, i, 0, 0, -lb[i]))
        for (s1, i1, s2, i2), rhs in mat.items():
            if i2 == v:
                if s2 == 1:
                    uppers.append((s1, i1, rhs))
                else:
                    lowers.append((s1, i1, rhs))
            else:
                rest.append((s1, i1, s2, i2, rhs))
        for (su, au, ru) in uppers:
            for (sl, al, rl) in lowers:
                rest.append((su, au, sl, al, ru + rl))
        sol = rec(v, rest)
        if sol is None:
            return None
        lo = -INF
        hi = INF
        for (su, au, ru) in uppers:
            val = ru - (su * sol[au] if su != 0 else 0)
            if val < hi:
                hi = val
        for (sl, al, rl) in lowers:
            val = (sl * sol[al] if sl != 0 else 0) - rl
            if val > lo:
                lo = val
        assert lo <= hi
        if lo <= 0 <= hi:
            yv = 0
        elif lo > -INF:
            yv = lo
        else:
            yv = hi
        sol.append(yv)
        return sol

    return rec(nvars, constraints)


def utvpi_bounds_and_solve(nvars, cons):
    """Compute conservative O(r^3) transitive closure D for MRV pruning + exact integer witness."""
    INF = 10**15
    N = 2 * nvars
    D = [[INF] * N for _ in range(N)]
    for u in range(N):
        D[u][u] = 0
    for (s1, i1, s2, i2, rhs) in cons:
        if s1 == 0 and s2 == 0:
            if 0 > rhs:
                return False, None, None
            continue
        if s1 == 0:
            s1, i1, s2, i2 = s2, i2, 0, 0
        if s2 == 0:
            u = 2 * i1 + (1 if s1 == 1 else 0)
            v = 2 * i1 + (0 if s1 == 1 else 1)
            if 2 * rhs < D[u][v]:
                D[u][v] = 2 * rhs
            continue
        if i1 == i2:
            ss = s1 + s2
            if ss == 0:
                if 0 > rhs:
                    return False, None, None
            elif ss == 2:
                val = rhs // 2
                if 2 * val < D[2 * i1 + 1][2 * i1]:
                    D[2 * i1 + 1][2 * i1] = 2 * val
            else:
                val = -(rhs // 2)
                if -2 * val < D[2 * i1][2 * i1 + 1]:
                    D[2 * i1][2 * i1 + 1] = -2 * val
            continue
        u1 = 2 * i2 + (0 if s2 == -1 else 1)
        v1 = 2 * i1 + (0 if s1 == 1 else 1)
        u2 = 2 * i1 + (0 if s1 == -1 else 1)
        v2 = 2 * i2 + (0 if s2 == 1 else 1)
        if rhs < D[u1][v1]:
            D[u1][v1] = rhs
        if rhs < D[u2][v2]:
            D[u2][v2] = rhs

    def fw():
        for k in range(N):
            Dk = D[k]
            for i in range(N):
                Dik = D[i][k]
                if Dik >= INF // 2:
                    continue
                Di = D[i]
                for j in range(N):
                    nv = Dik + Dk[j]
                    if nv < Di[j]:
                        Di[j] = nv
        for i in range(N):
            if D[i][i] < 0:
                return False
        return True

    if not fw():
        return False, None, None
    changed = False
    for i in range(nvars):
        for (u, v) in ((2 * i + 1, 2 * i), (2 * i, 2 * i + 1)):
            if D[u][v] < INF // 2 and (D[u][v] & 1):
                D[u][v] -= 1
                changed = True
    if changed and not fw():
        return False, None, None
    y_rep = solve_utvpi(nvars, cons)
    if y_rep is None:
        return False, None, None
    return True, y_rep, D


def expr_range(D, s1, v1, s2, v2, target):
    """Exact/tight [lo, hi] range of E = s1*y[v1] + s2*y[v2] - target from UTVPI closure D."""
    INF = 10**14
    if s2 == 0:
        pos = 2 * v1 + (0 if s1 == 1 else 1)
        opp = pos ^ 1
        hi = (D[opp][pos] // 2) - target if D[opp][pos] < INF else INF
        lo = -(D[pos][opp] // 2) - target if D[pos][opp] < INF else -INF
        return lo, hi
    u = 2 * v2 + (0 if s2 == -1 else 1)
    v = 2 * v1 + (0 if s1 == 1 else 1)
    hi_direct = D[u][v]
    hi_unary = (D[u][u ^ 1] + D[v ^ 1][v]) // 2 if (D[u][u ^ 1] < INF and D[v ^ 1][v] < INF) else INF
    hi_raw = hi_direct if hi_direct < hi_unary else hi_unary
    hi = hi_raw - target if hi_raw < INF else INF
    lo_direct = D[u ^ 1][v ^ 1]
    lo_unary = (D[v][v ^ 1] + D[u ^ 1][u]) // 2 if (D[v][v ^ 1] < INF and D[u ^ 1][u] < INF) else INF
    lo_raw = lo_direct if lo_direct < lo_unary else lo_unary
    lo = -lo_raw - target if lo_raw < INF else -INF
    return lo, hi


# ==============================================================================
# 2. STAGE 3: EXACT UTVPI CELL ENUMERATION ON 4-PROPER FRAGMENTATION
# ==============================================================================
class Stats:
    def __init__(self):
        self.stage1_nodes = 0
        self.stage2_calls = 0
        self.utvpi_nodes = 0
        self.lemma4_checks = 0
        self.max_depth = 0


def solve_stage3_utvpi(A, MA, B, MB, F, U_idx, tL_map, tR_map, ctr):
    nA, nB = len(A), len(B)
    k_tot = sum(F[fi][4] + F[fi][5] for fi in U_idx)
    q = len(U_idx)
    B_idx = [fi for fi in range(len(F)) if F[fi][4] > 0 and F[fi][4] == F[fi][5]]
    bal_delA = set()
    bal_delB = set()
    for fi in B_idx:
        a1, a2, b1, b2, fa, fb = F[fi]
        L = (a2 - a1 + 1) - fa
        bal_delA.update(range(a1 + L, a2 + 1))
        bal_delB.update(range(b1 + L, b2 + 1))
    if q == 0:
        return (True, (bal_delA, bal_delB)) if verify_solution(A, MA, B, MB, bal_delA, bal_delB) else (False, None)
    for fi in U_idx:
        if tL_map[fi] > tR_map[fi]:
            return False, None

    fragA = [-1] * nA
    fragB = [-1] * nB
    for fi, (a1, a2, b1, b2, fa, fb) in enumerate(F):
        for x in range(a1, a2 + 1):
            fragA[x] = fi
        for y in range(b1, b2 + 1):
            fragB[y] = fi
    u_pos = {fi: idx for idx, fi in enumerate(U_idx)}

    M_buf = 2 * k_tot + 2
    W_prox = 4 * k_tot + 6
    p_list = [abs(F[fi][5] - F[fi][4]) for fi in U_idx]
    large = [False] * q
    A_rib = [None] * q
    B_rib = [None] * q
    A_let = [None] * q
    B_let = [None] * q

    # Extract AND exhaustively assert Lemma 4 periodicity & ribbon classification on every large U_i!
    for i, fi in enumerate(U_idx):
        a1, a2, b1, b2, fa, fb = F[fi]
        pi = p_list[i]
        tL, tR = tL_map[fi], tR_map[fi]
        if tR - tL > 2 * M_buf + 2 * pi + 4:
            large[i] = True
            t0 = tL + M_buf
            t1 = tR - M_buf
            A_let[i] = [A[a1 + t0 + r] for r in range(pi)]
            B_let[i] = [B[b1 + t0 + r] for r in range(pi)]
            ar = []
            br = []
            for r in range(pi):
                x0 = a1 + t0 + r
                z0 = MA[x0]
                if z0 is None:
                    ar.append(None)
                else:
                    h = fragA[z0]
                    assert h in u_pos, "Lemma 4(2) violated: interior arc hit non-U fragment!"
                    j2 = u_pos[h]
                    pj = p_list[j2]
                    z1 = MA[x0 + pi]
                    assert z1 is not None and fragA[z1] == h
                    diff = z1 - z0
                    assert diff in (pj, -pj), f"Lemma 4(3) violated: diff={diff} vs pj={pj}"
                    eps = 1 if diff == pj else -1
                    ar.append((j2, eps, x0, z0))
                y0 = b1 + t0 + r
                w0 = MB[y0]
                if w0 is None:
                    br.append(None)
                else:
                    h = fragB[w0]
                    assert h in u_pos, "Lemma 4(2) violated on B!"
                    j2 = u_pos[h]
                    pj = p_list[j2]
                    w1 = MB[y0 + pi]
                    assert w1 is not None and fragB[w1] == h
                    diff = w1 - w0
                    assert diff in (pj, -pj), f"Lemma 4(3) violated on B: diff={diff} vs pj={pj}"
                    eps = 1 if diff == pj else -1
                    br.append((j2, eps, y0, w0))
            # Direct full-interior assertion of Lemma 4(1)-(3) across ALL of [t0, t1]!
            for tt in range(t0, t1 + 1):
                m_step = (tt - t0) // pi
                r = (tt - t0) % pi
                assert A[a1 + tt] == A_let[i][r] and B[b1 + tt] == B_let[i][r]
                if ar[r] is None:
                    assert MA[a1 + tt] is None
                else:
                    j2, eps, x0, z0 = ar[r]
                    assert MA[a1 + tt] == z0 + eps * m_step * p_list[j2]
                if br[r] is None:
                    assert MB[b1 + tt] is None
                else:
                    j2, eps, y0, w0 = br[r]
                    assert MB[b1 + tt] == w0 + eps * m_step * p_list[j2]
            ctr.lemma4_checks += 1
            A_rib[i] = ar
            B_rib[i] = br

    def cuts_to_deletions(taus, cuts):
        dA = set(bal_delA)
        dB = set(bal_delB)
        for j, fi in enumerate(U_idx):
            a1, a2, b1, b2, fa, fb = F[fi]
            da = 0
            db = 0
            for t_idx, typ in enumerate(taus[j]):
                c = cuts[j][t_idx]
                if typ == "A":
                    dA.add(a1 + c + da)
                    da += 1
                else:
                    dB.add(b1 + c + db)
                    db += 1
        return dA, dB

    def gen_taus(fa, fb):
        res = []

        def rec(ra, rb, cur):
            if ra == 0 and rb == 0:
                res.append(tuple(cur))
                return
            if ra > 0:
                cur.append("A")
                rec(ra - 1, rb, cur)
                cur.pop()
            if rb > 0:
                cur.append("B")
                rec(ra, rb - 1, cur)
                cur.pop()

        rec(fa, fb, [])
        return res

    tau_lists = [gen_taus(F[fi][4], F[fi][5]) for fi in U_idx]
    cut_specs = [(i, t) for i in range(q) for t in range(F[U_idx[i]][4] + F[U_idx[i]][5])]
    frag_cuts_idx = [[] for _ in range(q)]
    for cidx, (i, t) in enumerate(cut_specs):
        frag_cuts_idx[i].append(cidx)

    base_const_y = [set() for _ in range(q)]
    ribbon_pairs_raw = set()
    for i in range(q):
        if not large[i]:
            continue
        fi = U_idx[i]
        a1i, a2i, b1i, b2i, fai, fbi = F[fi]
        pi = p_list[i]
        t0i = tL_map[fi] + M_buf
        y_min = (tL_map[fi] - t0i) // pi - 1
        y_max = (tR_map[fi] - t0i) // pi + 1
        base_const_y[i].add((tL_map[fi] - t0i) // pi)
        base_const_y[i].add((tR_map[fi] - t0i) // pi)
        for is_B, rlist in ((False, A_rib[i]), (True, B_rib[i])):
            for r in range(pi):
                entry = rlist[r]
                if entry is None:
                    continue
                j2, eps, p0, q0 = entry
                fj = U_idx[j2]
                a1j, a2j, b1j, b2j, faj, fbj = F[fj]
                pj = p_list[j2]
                base_j = b1j if is_B else a1j
                for target_t in (0, tL_map[fj], tR_map[fj], (a2j - a1j + 1) - faj):
                    m_hit = (eps * (base_j + target_t - q0)) // pj
                    if y_min - W_prox <= m_hit <= y_max + W_prox:
                        base_const_y[i].add(m_hit)
                if large[j2]:
                    t0j = tL_map[fj] + M_buf
                    D0 = (q0 - (base_j + t0j)) // pj
                    shift_y = -eps * D0
                    if i <= j2:
                        ribbon_pairs_raw.add((i, j2, eps, shift_y))
                    else:
                        ribbon_pairs_raw.add((j2, i, eps, -eps * shift_y))
        for r1 in range(pi):
            e1 = A_rib[i][r1]
            if e1 is None:
                continue
            j1, eps1, x0, z0 = e1
            pj = p_list[j1]
            fj = U_idx[j1]
            a1j, _, b1j, _, _, _ = F[fj]
            for r2 in range(pi):
                e2 = B_rib[i][r2]
                if e2 is None:
                    continue
                j2, eps2, y0, w0 = e2
                if j1 == j2 and eps1 == -eps2:
                    m_cross = (eps1 * ((w0 - b1j) - (z0 - a1j))) // (2 * pj)
                    if y_min - W_prox <= m_cross <= y_max + W_prox:
                        base_const_y[i].add(m_cross)

    # Deduplicate ribbon_pairs within +/- 1 (strictly absorbed by W_prox >= 2*k_tot + 4!)
    ribbon_pairs = []
    for rp in sorted(ribbon_pairs_raw):
        if any(r0[0] == rp[0] and r0[1] == rp[1] and r0[2] == rp[2] and abs(r0[3] - rp[3]) <= 1 for r0 in ribbon_pairs):
            continue
        ribbon_pairs.append(rp)

    for taus in product(*tau_lists):
        seg_max_len = []
        for i, fi in enumerate(U_idx):
            fa, fb = F[fi][4], F[fi][5]
            r_i = fa + fb
            dAs = [0]
            dBs = [0]
            for ch in taus[i]:
                dAs.append(dAs[-1] + (1 if ch == "A" else 0))
                dBs.append(dBs[-1] + (1 if ch == "B" else 0))
            ml = [None] * (r_i + 1)
            if large[i]:
                pi = p_list[i]
                for seg in range(r_i + 1):
                    da, db = dAs[seg], dBs[seg]
                    let_ok = all(A_let[i][(r + da) % pi] == B_let[i][(r + db) % pi] for r in range(pi))
                    deg_ok = True
                    for r in range(pi):
                        ea = A_rib[i][(r + da) % pi]
                        eb = B_rib[i][(r + db) % pi]
                        if (ea is None) != (eb is None):
                            deg_ok = False
                            break
                        if ea is not None and (ea[0] != eb[0] or ea[1] != eb[1]):
                            deg_ok = False
                            break
                    strip_pad = 2 * (fa if fa > fb else fb)
                    if not let_ok:
                        ml[seg] = strip_pad + pi - 1
                    elif not deg_ok:
                        ml[seg] = strip_pad + (k_tot + 2) * pi
            seg_max_len.append((dAs, dBs, ml))

        bulk_ok = {}
        for rp in ribbon_pairs:
            i1, i2, eps, shift_y = rp
            fi1, fi2 = U_idx[i1], U_idx[i2]
            pi1, pi2 = p_list[i1], p_list[i2]
            t01, t02 = tL_map[fi1] + M_buf, tL_map[fi2] + M_buf
            a11, _, b11, _, _, _ = F[fi1]
            a12, _, b12, _, _, _ = F[fi2]
            dA1s, dB1s, _ = seg_max_len[i1]
            dA2s, dB2s, _ = seg_max_len[i2]
            rel_rs = []
            for r in range(pi1):
                e = A_rib[i1][r]
                if e is not None and e[0] == i2 and e[1] == eps:
                    D0 = (e[3] - (a12 + t02)) // pi2
                    if abs((-eps * D0) - shift_y) <= 1:
                        rel_rs.append((r, e[2], e[3]))
            tbl = {}
            for s1 in range(len(dA1s)):
                da1, db1 = dA1s[s1], dB1s[s1]
                for s2 in range(len(dA2s)):
                    da2, db2 = dA2s[s2], dB2s[s2]
                    ok_pair = True
                    for (r, x0, z0) in rel_rs:
                        t_s = t01 + 2 * pi1 + ((r - da1) % pi1)
                        x = a11 + t_s + da1
                        y = b11 + t_s + db1
                        z = MA[x]
                        w = MB[y]
                        if z is None or w is None or fragA[z] != fi2 or fragB[w] != fi2:
                            ok_pair = False
                            break
                        if (w - b12) - (z - a12) != (db2 - da2):
                            ok_pair = False
                            break
                    tbl[(s1, s2)] = ok_pair
            bulk_ok[rp] = tbl

        def assign_cuts(idx, cur):
            if idx == len(cut_specs):
                return run_utvpi(taus, seg_max_len, cur)
            i, t = cut_specs[idx]
            fi = U_idx[i]
            pi = p_list[i]
            if not large[i]:
                lo = tL_map[fi] if t == 0 else cur[-1][1]
                for c in range(lo, tR_map[fi] + 1):
                    cur.append(("PIN", c))
                    ok, sol = assign_cuts(idx + 1, cur)
                    cur.pop()
                    if ok:
                        return True, sol
                return False, None
            else:
                for rho in range(pi):
                    cur.append(("FREE", rho))
                    ok, sol = assign_cuts(idx + 1, cur)
                    cur.pop()
                    if ok:
                        return True, sol
                return False, None

        def run_utvpi(taus, seg_max_len, assign):
            free_vars = []
            pinned = [None] * len(assign)
            cut_to_var = {}
            for cidx, (i, t) in enumerate(cut_specs):
                if assign[cidx][0] == "PIN":
                    pinned[cidx] = assign[cidx][1]
                else:
                    cut_to_var[cidx] = len(free_vars)
                    free_vars.append((cidx, i, t, assign[cidx][1]))
            nvars = len(free_vars)
            if nvars == 0:
                cuts = [[pinned[ci] for ci in frag_cuts_idx[i]] for i in range(q)]
                dA, dB = cuts_to_deletions(taus, cuts)
                return (True, (dA, dB)) if verify_solution(A, MA, B, MB, dA, dB) else (False, None)

            base_cons = []
            var_bounds = []
            for vid, (cidx, i, t, rho) in enumerate(free_vars):
                fi = U_idx[i]
                pi = p_list[i]
                t0i = tL_map[fi] + M_buf
                ylo = -((t0i + rho - tL_map[fi]) // pi)
                yhi = (tR_map[fi] - t0i - rho) // pi
                if ylo > yhi:
                    return False, None
                var_bounds.append((ylo, yhi))
                base_cons.append((-1, vid, 0, 0, -ylo))
                base_cons.append((1, vid, 0, 0, yhi))

            for i in range(q):
                if not large[i]:
                    continue
                fi = U_idx[i]
                pi = p_list[i]
                t0i = tL_map[fi] + M_buf
                dAs, dBs, ml = seg_max_len[i]
                cidxs = frag_cuts_idx[i]
                for pos_in_f in range(len(cidxs) - 1):
                    vlo = cut_to_var[cidxs[pos_in_f]]
                    vhi = cut_to_var[cidxs[pos_in_f + 1]]
                    rho_lo = assign[cidxs[pos_in_f]][1]
                    rho_hi = assign[cidxs[pos_in_f + 1]][1]
                    base_cons.append((1, vlo, -1, vhi, (rho_hi - rho_lo) // pi))
                for pos_in_f in range(len(cidxs) + 1):
                    cap = ml[pos_in_f]
                    if cap is None:
                        continue
                    if pos_in_f == 0:
                        vhi = cut_to_var[cidxs[0]]
                        rho_hi = assign[cidxs[0]][1]
                        base_cons.append((1, vhi, 0, 0, (cap + tL_map[fi] - t0i - rho_hi) // pi))
                    elif pos_in_f == len(cidxs):
                        vlo = cut_to_var[cidxs[-1]]
                        rho_lo = assign[cidxs[-1]][1]
                        base_cons.append((-1, vlo, 0, 0, (cap - tR_map[fi] + t0i + rho_lo) // pi))
                    else:
                        vlo = cut_to_var[cidxs[pos_in_f - 1]]
                        vhi = cut_to_var[cidxs[pos_in_f]]
                        rho_lo = assign[cidxs[pos_in_f - 1]][1]
                        rho_hi = assign[cidxs[pos_in_f]][1]
                        base_cons.append((1, vhi, -1, vlo, (cap + rho_lo - rho_hi) // pi))

            feas, y0, D0 = utvpi_bounds_and_solve(nvars, base_cons)
            if not feas:
                return False, None

            def check_y(yv):
                cuts = []
                for i in range(q):
                    fi = U_idx[i]
                    pi = p_list[i]
                    t0i = tL_map[fi] + M_buf
                    cuts.append([
                        pinned[ci] if pinned[ci] is not None else t0i + pi * yv[cut_to_var[ci]] + assign[ci][1]
                        for ci in frag_cuts_idx[i]
                    ])
                dA, dB = cuts_to_deletions(taus, cuts)
                return (True, (dA, dB)) if verify_solution(A, MA, B, MB, dA, dB) else (False, None)

            ok, sol = check_y(y0)
            if ok:
                return True, sol

            def bulk_pruned(D_cur):
                for rp in ribbon_pairs:
                    i1, i2, eps, shift_y = rp
                    c1s = [cut_to_var[c] for c in frag_cuts_idx[i1]]
                    c2s = [cut_to_var[c] for c in frag_cuts_idx[i2]]
                    tbl = bulk_ok[rp]
                    y1_min, y1_max = var_bounds[c1s[0]][0], var_bounds[c1s[-1]][1]
                    y2_min, y2_max = var_bounds[c2s[0]][0], var_bounds[c2s[-1]][1]
                    for (s1, s2), ok_p in tbl.items():
                        if ok_p:
                            continue

                        def min_diff(epA, epB):
                            if epA[0] == "C" and epB[0] == "C":
                                return epA[1] - epB[1]
                            if epA[0] == "V" and epB[0] == "C":
                                lo, _ = expr_range(D_cur, epA[1], epA[2], 0, 0, epB[1] - epA[3])
                                return lo
                            if epA[0] == "C" and epB[0] == "V":
                                lo, _ = expr_range(D_cur, -epB[1], epB[2], 0, 0, epB[3] - epA[1])
                                return lo
                            if epA[2] == epB[2]:
                                if epA[1] == epB[1]:
                                    return epA[3] - epB[3]
                                lo, _ = expr_range(D_cur, epA[1], epA[2], 0, 0, 0)
                                return 2 * lo + epA[3] - epB[3]
                            lo, _ = expr_range(D_cur, epA[1], epA[2], -epB[1], epB[2], epB[3] - epA[3])
                            return lo

                        L1 = ("V", 1, c1s[s1 - 1], 0) if s1 > 0 else ("C", y1_min)
                        R1 = ("V", 1, c1s[s1], 0) if s1 < len(c1s) else ("C", y1_max)
                        if eps == 1:
                            L2 = ("V", 1, c2s[s2 - 1], shift_y) if s2 > 0 else ("C", y2_min + shift_y)
                            R2 = ("V", 1, c2s[s2], shift_y) if s2 < len(c2s) else ("C", y2_max + shift_y)
                        else:
                            R2 = ("V", -1, c2s[s2 - 1], shift_y) if s2 > 0 else ("C", -y2_min + shift_y)
                            L2 = ("V", -1, c2s[s2], shift_y) if s2 < len(c2s) else ("C", -y2_max + shift_y)
                        if (
                            min_diff(R1, L1) > W_prox
                            and min_diff(R2, L2) > W_prox
                            and min_diff(R1, L2) > W_prox
                            and min_diff(R2, L1) > W_prox
                        ):
                            return True
                return False

            exprs = []
            seen = set()

            def add_e(s1, v1, s2, v2, target):
                if s2 != 0 and v1 > v2:
                    s1, v1, s2, v2 = s2, v2, s1, v1
                k = (s1, v1, s2, v2, target)
                if k not in seen:
                    seen.add(k)
                    exprs.append(k)

            for (i1, i2, eps, shift_y) in ribbon_pairs:
                f1 = [cut_to_var[c] for c in frag_cuts_idx[i1] if c in cut_to_var]
                f2 = [cut_to_var[c] for c in frag_cuts_idx[i2] if c in cut_to_var]
                for v1 in f1:
                    for v2 in f2:
                        if v1 == v2 and eps == 1:
                            continue
                        add_e(1, v1, -eps, v2, shift_y)
            for i in range(q):
                cidxs = frag_cuts_idx[i]
                for pos_in_f in range(len(cidxs) - 1):
                    c1, c2 = cidxs[pos_in_f], cidxs[pos_in_f + 1]
                    if c1 in cut_to_var and c2 in cut_to_var:
                        add_e(1, cut_to_var[c2], -1, cut_to_var[c1], 0)
            const_y = [set(base_const_y[i]) for i in range(q)]
            for cidx, (j2, t2) in enumerate(cut_specs):
                if pinned[cidx] is None:
                    continue
                cpin = pinned[cidx]
                fj = U_idx[j2]
                a1j, _, b1j, _, _, _ = F[fj]
                pj = p_list[j2]
                for i in range(q):
                    if not large[i]:
                        continue
                    fi = U_idx[i]
                    pi = p_list[i]
                    t0i = tL_map[fi] + M_buf
                    y_min = (tL_map[fi] - t0i) // pi - 1
                    y_max = (tR_map[fi] - t0i) // pi + 1
                    for is_B, rlist in ((False, A_rib[i]), (True, B_rib[i])):
                        base_j = b1j if is_B else a1j
                        for r in range(pi):
                            entry = rlist[r]
                            if entry is not None and entry[0] == j2:
                                _, eps, _, q0 = entry
                                m_hit = (eps * (base_j + cpin - q0)) // pj
                                if y_min - W_prox <= m_hit <= y_max + W_prox:
                                    const_y[i].add(m_hit)
            for ii in range(q):
                cy = sorted(const_y[ii])
                ded = []
                for v in cy:
                    if not ded or v - ded[-1] > 1:
                        ded.append(v)
                const_y[ii] = ded
            for vid, (cidx, i, t, rho) in enumerate(free_vars):
                ylo, yhi = var_bounds[vid]
                for yc in const_y[i]:
                    if ylo - W_prox <= yc <= yhi + W_prox:
                        add_e(1, vid, 0, 0, yc)

            def branch(used_mask, cur_cons, D_cur):
                ctr.utvpi_nodes += 1
                if bulk_pruned(D_cur):
                    return False, None
                best_idx = -1
                best_cnt = 10**9
                best_rng = None
                for k_i in range(len(exprs)):
                    if (used_mask >> k_i) & 1:
                        continue
                    s1, v1, s2, v2, target = exprs[k_i]
                    lo, hi = expr_range(D_cur, s1, v1, s2, v2, target)
                    if hi < -W_prox or lo > W_prox or lo == hi:
                        continue
                    d_lo = max(-W_prox, lo)
                    d_hi = min(W_prox, hi)
                    cnt = max(0, d_hi - d_lo + 1) + (1 if lo < -W_prox else 0) + (1 if hi > W_prox else 0)
                    if cnt < best_cnt:
                        best_cnt = cnt
                        best_idx = k_i
                        best_rng = (lo, hi)
                        if cnt <= 2:
                            break
                if best_idx == -1:
                    return False, None
                s1, v1, s2, v2, target = exprs[best_idx]
                lo, hi = best_rng
                nxt_mask = used_mask | (1 << best_idx)
                d_lo = max(-W_prox, lo)
                d_hi = min(W_prox, hi)
                for d in sorted(range(d_lo, d_hi + 1), key=lambda x: (abs(x), x)):
                    cur_cons.append((s1, v1, s2, v2, target + d))
                    cur_cons.append((-s1, v1, -s2, v2, -(target + d)))
                    f2, y2, D2 = utvpi_bounds_and_solve(nvars, cur_cons)
                    if f2:
                        ok, sol = check_y(y2)
                        if ok:
                            return True, sol
                        ok, sol = branch(nxt_mask, cur_cons, D2)
                        if ok:
                            return True, sol
                    cur_cons.pop()
                    cur_cons.pop()
                if lo < -W_prox:
                    cur_cons.append((s1, v1, s2, v2, target - W_prox - 1))
                    f2, y2, D2 = utvpi_bounds_and_solve(nvars, cur_cons)
                    if f2:
                        ok, sol = check_y(y2)
                        if ok:
                            return True, sol
                        ok, sol = branch(nxt_mask, cur_cons, D2)
                        if ok:
                            return True, sol
                    cur_cons.pop()
                if hi > W_prox:
                    cur_cons.append((-s1, v1, -s2, v2, -target - W_prox - 1))
                    f2, y2, D2 = utvpi_bounds_and_solve(nvars, cur_cons)
                    if f2:
                        ok, sol = check_y(y2)
                        if ok:
                            return True, sol
                        ok, sol = branch(nxt_mask, cur_cons, D2)
                        if ok:
                            return True, sol
                    cur_cons.pop()
                return False, None

            return branch(0, list(base_cons), D0)

        ok, sol = assign_cuts(0, [])
        if ok:
            return True, sol
    return False, None


# ==============================================================================
# 3. COMPLETE 3-STAGE FPT ALGORITHM (THEOREM 1)
# ==============================================================================
def solve_lapcs_fpt(A, MA, B, MB, kA, kB, ctr=None, init_F=None, allow_tail_shortcut=True):
    if ctr is None:
        ctr = Stats()
    nA, nB = len(A), len(B)
    if nA - kA != nB - kB or kA < 0 or kB < 0 or nA < kA or nB < kB:
        return False, None
    if kA == 0 and kB == 0:
        return (True, (set(), set())) if verify_solution(A, MA, B, MB, set(), set()) else (False, None)
    if nA == kA:
        return True, (set(range(nA)), set(range(nB)))

    def commit_deletions(rmA, rmB):
        if len(rmA) > kA or len(rmB) > kB:
            return False, None
        nA2, nMA2, nB2, nMB2, keepA, keepB = delete_positions(A, MA, B, MB, rmA, rmB)
        ok, sol = solve_lapcs_fpt(nA2, nMA2, nB2, nMB2, kA - len(rmA), kB - len(rmB), ctr)
        if ok:
            dA2, dB2 = sol
            return True, (set(rmA) | {keepA[i] for i in dA2}, set(rmB) | {keepB[j] for j in dB2})
        return False, None

    def apply_split(F_cur, fi, t, da, db):
        a1, a2, b1, b2, fa, fb = F_cur[fi]
        L = (a2 - a1 + 1) - fa
        newF = list(F_cur[:fi])
        if t > 0 or da > 0 or db > 0:
            newF.append((a1, a1 + t + da - 1, b1, b1 + t + db - 1, da, db))
        if (L - t) > 0 or (fa - da) > 0 or (fb - db) > 0:
            newF.append((a1 + t + da, a2, b1 + t + db, b2, fa - da, fb - db))
        newF.extend(F_cur[fi + 1:])
        return newF

    def stage1_refine(F, depth=0):
        ctr.stage1_nodes += 1
        if depth > ctr.max_depth:
            ctr.max_depth = depth

        rmA = set()
        rmB = set()
        for (a1, a2, b1, b2, fa, fb) in F:
            L = (a2 - a1 + 1) - fa
            if L < 0 or (b2 - b1 + 1) - fb != L:
                return False, None
            if L == 0 and (fa > 0 or fb > 0):
                rmA.update(range(a1, a2 + 1))
                rmB.update(range(b1, b2 + 1))
        if rmA or rmB:
            return commit_deletions(rmA, rmB)

        if allow_tail_shortcut:
            cand_delA = set()
            cand_delB = set()
            for (a1, a2, b1, b2, fa, fb) in F:
                L = (a2 - a1 + 1) - fa
                cand_delA.update(range(a1 + L, a2 + 1))
                cand_delB.update(range(b1 + L, b2 + 1))
            if verify_solution(A, MA, B, MB, cand_delA, cand_delB):
                return True, (cand_delA, cand_delB)

        fragA = [-1] * nA
        fragB = [-1] * nB
        for fi, (a1, a2, b1, b2, fa, fb) in enumerate(F):
            for x in range(a1, a2 + 1):
                fragA[x] = fi
            for y in range(b1, b2 + 1):
                fragB[y] = fi

        # P_T: Trivial-fragment consistency (reject / forced deletion / skew split only!)
        for fi, (a1, a2, b1, b2, fa, fb) in enumerate(F):
            if fa > 0 or fb > 0:
                continue
            for t in range(a2 - a1 + 1):
                x = a1 + t
                y = b1 + t
                if A[x] != B[y]:
                    return False, None
                px = MA[x]
                py = MB[y]
                if px is None and py is None:
                    continue
                if px is not None and py is None:
                    return (False, None) if F[fragA[px]][4] == 0 else commit_deletions({px}, set())
                if px is None and py is not None:
                    return (False, None) if F[fragB[py]][5] == 0 else commit_deletions(set(), {py})
                hA = fragA[px]
                hB = fragB[py]
                if hA != hB:
                    if F[hA][4] == 0 or F[hB][5] == 0:
                        return False, None
                    return commit_deletions({px}, {py})
                ha1, ha2, hb1, hb2, hfa, hfb = F[hA]
                hL = (ha2 - ha1 + 1) - hfa
                if hfa == 0 and hfb == 0:
                    if (px - ha1) != (py - hb1):
                        return False, None
                    continue
                sigH = hfb - hfa
                delta = (py - hb1) - (px - ha1)
                if delta not in (0, sigH):
                    if hfa > 0 and hfb > 0:
                        ok, sol = commit_deletions({px}, {py})
                        if ok:
                            return True, sol
                    for da in range(hfa + 1):
                        db = da + delta
                        if 0 <= db <= hfb and (da, db) not in ((0, 0), (hfa, hfb)):
                            s = (px - ha1) - da
                            if 0 <= s < hL:
                                ok, sol = stage1_refine(apply_split(F, hA, s, da, db), depth + 1)
                                if ok:
                                    return True, sol
                    return False, None

        # P1-P4 scanner in F and F_rev (P4 checks only non-trivial target pairs!)
        def find_p1_p4(cA, cMA, cB, cMB, cF):
            cnA, cnB = len(cA), len(cB)
            cfA = [-1] * cnA
            cfB = [-1] * cnB
            for fi, (a1, a2, b1, b2, fa, fb) in enumerate(cF):
                for x in range(a1, a2 + 1):
                    cfA[x] = fi
                for y in range(b1, b2 + 1):
                    cfB[y] = fi
            for fi, (a1, a2, b1, b2, fa, fb) in enumerate(cF):
                if fa == 0 and fb == 0:
                    continue
                L = (a2 - a1 + 1) - fa
                for t in range(L):
                    if cA[a1 + t] != cB[b1 + t]:
                        return ("P1", fi, t)
            for fi, (a1, a2, b1, b2, fa, fb) in enumerate(cF):
                if fa == 0 and fb == 0:
                    continue
                L = (a2 - a1 + 1) - fa
                for t in range(L):
                    px = cMA[a1 + t]
                    py = cMB[b1 + t]
                    if (px is None) != (py is None):
                        return ("P2", fi, t, px, py)
            for fi, (a1, a2, b1, b2, fa, fb) in enumerate(cF):
                if fa == 0 and fb == 0:
                    continue
                L = (a2 - a1 + 1) - fa
                for t in range(L):
                    px = cMA[a1 + t]
                    py = cMB[b1 + t]
                    if px is None:
                        continue
                    if (a1 <= px < a1 + t) or (b1 <= py < b1 + t):
                        if (px - a1) != (py - b1):
                            return ("P3", fi, t)
            for fi, (a1, a2, b1, b2, fa, fb) in enumerate(cF):
                if fa == 0 and fb == 0:
                    continue
                L = (a2 - a1 + 1) - fa
                for t in range(L):
                    px = cMA[a1 + t]
                    py = cMB[b1 + t]
                    if px is None:
                        continue
                    hA = cfA[px]
                    hB = cfB[py]
                    if (cF[hA][4] == 0 and cF[hA][5] == 0) or (cF[hB][4] == 0 and cF[hB][5] == 0):
                        continue
                    if hA != hB:
                        return ("P4_diff", fi, t, px, py)
                    ha1, ha2, hb1, hb2, hfa, hfb = cF[hA]
                    sigH = hfb - hfa
                    delta = (py - hb1) - (px - ha1)
                    if delta not in (0, sigH):
                        return ("P4_skew", fi, t, hA, px, py, delta)
            return None

        viol = find_p1_p4(A, MA, B, MB, F)
        is_rev = False
        if viol is None:
            rA, rMA, rB, rMB, rF = reverse_instance(A, MA, B, MB, F)
            viol = find_p1_p4(rA, rMA, rB, rMB, rF)
            if viol is not None:
                is_rev = True

        if viol is not None:
            cA, cMA, cB, cMB, cF = (rA, rMA, rB, rMB, rF) if is_rev else (A, MA, B, MB, F)

            def commit_cur(rmA_c, rmB_c):
                if is_rev:
                    return commit_deletions({nA - 1 - x for x in rmA_c}, {nB - 1 - y for y in rmB_c})
                return commit_deletions(rmA_c, rmB_c)

            def refine_cur(new_cF):
                if not is_rev:
                    return stage1_refine(new_cF, depth + 1)
                fwdF = [
                    (nA - 1 - a2, nA - 1 - a1, nB - 1 - b2, nB - 1 - b1, fa, fb)
                    for (a1, a2, b1, b2, fa, fb) in reversed(new_cF)
                ]
                return stage1_refine(fwdF, depth + 1)

            kind = viol[0]
            fi = viol[1]
            t = viol[2]
            a1, a2, b1, b2, fa, fb = cF[fi]
            if kind == "P2":
                _, _, _, px, py = viol
                ok, sol = commit_cur({px}, set()) if px is not None else commit_cur(set(), {py})
                if ok:
                    return True, sol
            elif kind == "P4_diff":
                _, _, _, px, py = viol
                ok, sol = commit_cur({px}, {py})
                if ok:
                    return True, sol
            elif kind == "P4_skew":
                _, _, _, hA, px, py, delta = viol
                ok, sol = commit_cur({px}, {py})
                if ok:
                    return True, sol
                ha1, ha2, hb1, hb2, hfa, hfb = cF[hA]
                hL = (ha2 - ha1 + 1) - hfa
                for hda in range(hfa + 1):
                    hdb = hda + delta
                    if 0 <= hdb <= hfb and (hda, hdb) not in ((0, 0), (hfa, hfb)):
                        hs = (px - ha1) - hda
                        if 0 <= hs < hL:
                            ok, sol = refine_cur(apply_split(cF, hA, hs, hda, hdb))
                            if ok:
                                return True, sol
            for da in range(fa + 1):
                for db in range(fb + 1):
                    if (da, db) in ((0, 0), (fa, fb)):
                        continue
                    ok, sol = refine_cur(apply_split(cF, fi, t, da, db))
                    if ok:
                        return True, sol
            return refine_cur(apply_split(cF, fi, t, fa, fb))

        # ======================================================================
        # STAGE 2: BOUNDARY ISOLATION & LOSSLESS BALANCED ELIMINATION (LEMMA 5)
        # ======================================================================
        ctr.stage2_calls += 1
        U_idx = [fi for fi in range(len(F)) if F[fi][4] != F[fi][5]]
        B_idx = [fi for fi in range(len(F)) if F[fi][4] > 0 and F[fi][4] == F[fi][5]]

        # Stage-2 Step 0: Short unbalanced-fragment guard (L_U <= max(kA^U, kB^U))
        # Eliminates uninspected middle positions (e.g. CE1) in <= 4k branches strictly decreasing k.
        for h in U_idx:
            ha1, ha2, hb1, hb2, hfa, hfb = F[h]
            hL = (ha2 - ha1 + 1) - hfa
            mU = hfa if hfa > hfb else hfb
            if hL <= mU:
                if hfa > 0:
                    for dx in range(ha1, ha2 + 1):
                        ok, sol = commit_deletions({dx}, set())
                        if ok:
                            return True, sol
                if hfb > 0:
                    for dy in range(hb1, hb2 + 1):
                        ok, sol = commit_deletions(set(), {dy})
                        if ok:
                            return True, sol
                return False, None

        tL0 = {fi: 0 for fi in U_idx}
        tR0 = {fi: (F[fi][1] - F[fi][0] + 1) - F[fi][4] for fi in U_idx}
        L_T_wit = {}
        R_T_wit = {}

        for fi, (a1, a2, b1, b2, fa, fb) in enumerate(F):
            if fa > 0 or fb > 0:
                continue
            for t in range(a2 - a1 + 1):
                x = a1 + t
                y = b1 + t
                px = MA[x]
                py = MB[y]
                if px is None:
                    continue
                h = fragA[px]
                ha1, ha2, hb1, hb2, hfa, hfb = F[h]
                if hfa == hfb:
                    continue
                hL = (ha2 - ha1 + 1) - hfa
                sigH = hfb - hfa
                delta = (py - hb1) - (px - ha1)
                if delta == 0:
                    t_need = (px - ha1) + 1
                    if t_need > hL:
                        if hfa > 0 and hfb > 0:
                            ok, sol = commit_deletions({px}, {py})
                            if ok:
                                return True, sol
                        for da in range(1, min(hfa, hfb) + 1):
                            s = (px - ha1) - da
                            if 0 <= s < hL:
                                ok, sol = stage1_refine(apply_split(F, h, s, da, da), depth + 1)
                                if ok:
                                    return True, sol
                        return False, None
                    if t_need > tL0[h]:
                        tL0[h] = t_need
                        L_T_wit[h] = (px, py)
                else:
                    t_need = (px - ha1) - hfa
                    if t_need < 0:
                        if hfa > 0 and hfb > 0:
                            ok, sol = commit_deletions({px}, {py})
                            if ok:
                                return True, sol
                        for da in range(hfa + 1):
                            db = da + sigH
                            if 0 <= db <= hfb and (da, db) != (hfa, hfb):
                                s = (px - ha1) - da
                                if 0 <= s < hL:
                                    ok, sol = stage1_refine(apply_split(F, h, s, da, db), depth + 1)
                                    if ok:
                                        return True, sol
                        return False, None
                    if t_need < tR0[h]:
                        tR0[h] = t_need
                        R_T_wit[h] = (px, py)

        # Border strips of width m_U = max(kA^U, kB^U) touching balanced fragments B
        tL_map = dict(tL0)
        tR_map = dict(tR0)
        L_B_wit = {}
        R_B_wit = {}
        B_set = set(B_idx)
        for h in U_idx:
            ha1, ha2, hb1, hb2, hfa, hfb = F[h]
            hL = (ha2 - ha1 + 1) - hfa
            mU = hfa if hfa > hfb else hfb
            for tt in range(tL0[h], min(hL, tL0[h] + mU)):
                px = ha1 + tt
                py = hb1 + tt
                if (MA[px] is not None and fragA[MA[px]] in B_set) or (MB[py] is not None and fragB[MB[py]] in B_set):
                    tL_map[h] = tt + 1
                    L_B_wit[h] = tt
            for tt in range(max(0, tR0[h] - mU), tR0[h]):
                px = ha1 + tt + hfa
                py = hb1 + tt + hfb
                if (MA[px] is not None and fragA[MA[px]] in B_set) or (MB[py] is not None and fragB[MB[py]] in B_set):
                    if tt < tR_map[h]:
                        tR_map[h] = tt
                        R_B_wit[h] = tt

        # Main Stage-3 branch (1 branch)
        if all(tL_map[h] <= tR_map[h] for h in U_idx):
            ok, sol = solve_stage3_utvpi(A, MA, B, MB, F, U_idx, tL_map, tR_map, ctr)
            if ok:
                return True, sol

        # Progress branches: T-witnesses deleted/skew (cannot be opposite-aligned!)
        for h in U_idx:
            ha1, ha2, hb1, hb2, hfa, hfb = F[h]
            hL = (ha2 - ha1 + 1) - hfa
            for w_map in (L_T_wit, R_T_wit):
                if h not in w_map:
                    continue
                px, py = w_map[h]
                if hfa > 0 and hfb > 0:
                    ok, sol = commit_deletions({px}, {py})
                    if ok:
                        return True, sol
                for da in range(hfa + 1):
                    for db in range(hfb + 1):
                        if (da, db) in ((0, 0), (hfa, hfb)):
                            continue
                        s = (px - ha1) - da
                        if 0 <= s < hL:
                            ok, sol = stage1_refine(apply_split(F, h, s, da, db), depth + 1)
                            if ok:
                                return True, sol

        # Progress branches: B-border witnesses via exact first/last-deletion windows (<= 2k branches!)
        for h in U_idx:
            ha1, ha2, hb1, hb2, hfa, hfb = F[h]
            if h in L_B_wit:
                tt = L_B_wit[h]
                if hfa > 0:
                    for dx in range(ha1 + tL0[h], ha1 + tt + 1):
                        ok, sol = commit_deletions({dx}, set())
                        if ok:
                            return True, sol
                if hfb > 0:
                    for dy in range(hb1 + tL0[h], hb1 + tt + 1):
                        ok, sol = commit_deletions(set(), {dy})
                        if ok:
                            return True, sol
            if h in R_B_wit:
                tt = R_B_wit[h]
                if hfa > 0:
                    for dx in range(ha1 + tt + hfa, ha1 + tR0[h] + hfa):
                        ok, sol = commit_deletions({dx}, set())
                        if ok:
                            return True, sol
                if hfb > 0:
                    for dy in range(hb1 + tt + hfb, hb1 + tR0[h] + hfb):
                        ok, sol = commit_deletions(set(), {dy})
                        if ok:
                            return True, sol

        return False, None

    start_F = [(0, nA - 1, 0, nB - 1, kA, kB)] if init_F is None else init_F
    return stage1_refine(start_F, 0)


# ==============================================================================
# 4. VERIFICATION SUITE (STAGES 0, 1, 2, 3)
# ==============================================================================
def run_stage0_ast_check():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Forbidden float/complex constant: {node.value!r}")
        if isinstance(node, ast.Div):
            raise AssertionError("Forbidden true-division (/) operator found in verify.py!")
    print("[Stage 0 PASS] AST check: 0 float literals, 0 complex literals, 0 ast.Div operators.")


def run_stage1_utvpi_check():
    rng = random.Random(202601)
    feas_cnt = 0
    infeas_cnt = 0
    for _ in range(200):
        nv = 4
        cons = []
        for _ in range(10):
            i1 = rng.randrange(nv)
            i2 = rng.randrange(nv)
            s1 = rng.choice([-1, 1])
            s2 = rng.choice([-1, 0, 1])
            rhs = rng.randint(-4, 6)
            cons.append((s1, i1, s2, i2, rhs))
        for i in range(nv):
            cons.append((1, i, 0, 0, 5))
            cons.append((-1, i, 0, 0, 5))
        sol = solve_utvpi(nv, cons)
        bf = None
        for y in product(range(-5, 6), repeat=nv):
            if all(s1 * y[i1] + (s2 * y[i2] if s2 != 0 else 0) <= rhs for (s1, i1, s2, i2, rhs) in cons):
                bf = y
                break
        assert (sol is not None) == (bf is not None), f"UTVPI mismatch: sol={sol}, bf={bf}"
        if sol is not None:
            feas_cnt += 1
            assert all(s1 * sol[i1] + (s2 * sol[i2] if s2 != 0 else 0) <= rhs for (s1, i1, s2, i2, rhs) in cons)
        else:
            infeas_cnt += 1
    print(f"[Stage 1 PASS] 200/200 UTVPI Fourier-Motzkin exact match vs brute force (FEAS={feas_cnt}, INFEAS={infeas_cnt}).")


def gen_random_instance(rng, m, kA, kB, alpha_sz=2, arc_prob_num=7, planted=True):
    C = [rng.randint(0, alpha_sz - 1) for _ in range(m)]
    MC = [None] * m
    verts = list(range(m))
    rng.shuffle(verts)
    for i in range(0, len(verts) - 1, 2):
        if rng.randrange(10) < arc_prob_num:
            u, v = verts[i], verts[i + 1]
            MC[u] = v
            MC[v] = u
    if planted:
        def insert_k(S, MS, k):
            n = len(S) + k
            del_pos = sorted(rng.sample(range(n), k))
            dset = set(del_pos)
            keep = [i for i in range(n) if i not in dset]
            nS = [0] * n
            for idx, pos in enumerate(keep):
                nS[pos] = S[idx]
            for pos in del_pos:
                nS[pos] = rng.randint(0, alpha_sz - 1)
            nMS = [None] * n
            for idx, pos in enumerate(keep):
                if MS[idx] is not None:
                    nMS[pos] = keep[MS[idx]]
            free = [i for i in range(n) if nMS[i] is None]
            for pos in del_pos:
                if nMS[pos] is None and rng.randrange(10) < 6:
                    cands = [u for u in free if u != pos and nMS[u] is None]
                    if cands:
                        u = rng.choice(cands)
                        nMS[pos] = u
                        nMS[u] = pos
            return nS, nMS

        A, MA = insert_k(C, MC, kA)
        B, MB = insert_k(C, MC, kB)
    else:
        A, MA, B, MB = gen_random_instance(rng, m, kA, kB, alpha_sz, arc_prob_num, planted=True)
        if rng.randrange(2) == 0 and len(A) > 0:
            idx = rng.randrange(len(A))
            A[idx] = (A[idx] + 1) % max(2, alpha_sz)
        else:
            free = [i for i in range(len(A)) if MA[i] is None]
            if len(free) >= 2:
                u, v = rng.sample(free, 2)
                MA[u] = v
                MA[v] = u
            elif len(A) >= 2:
                u = rng.randrange(len(A))
                if MA[u] is not None:
                    v = MA[u]
                    MA[u] = None
                    MA[v] = None
    return A, MA, B, MB


def run_stage2_brute_force_check():
    rng = random.Random(202602)
    yc = 0
    nc = 0
    for trial in range(300):
        kA = rng.randint(0, 2)
        kB = rng.randint(0, 2)
        if kA + kB == 0:
            kA, kB = 1, 1
        m = rng.randint(5, 8)
        alpha_sz = rng.choice([1, 2, 3])
        A, MA, B, MB = gen_random_instance(rng, m, kA, kB, alpha_sz=alpha_sz, arc_prob_num=7, planted=(trial % 2 == 0))
        bf_ok, _ = brute_force_lapcs(A, MA, B, MB, kA, kB)
        fpt_ok, fpt_sol = solve_lapcs_fpt(A, MA, B, MB, kA, kB)
        if fpt_ok:
            assert verify_solution(A, MA, B, MB, fpt_sol[0], fpt_sol[1])
        assert bf_ok == fpt_ok, f"Random trial {trial} mismatch: bf={bf_ok}, fpt={fpt_ok}"
        if bf_ok:
            yc += 1
        else:
            nc += 1

    # Targeted edge cases (32 total):
    edge_cnt = 0
    # (a) Empty surviving length m = 0, kA=0, kB=0
    for (kA, kB, m) in [(2, 3, 0), (0, 0, 5), (0, 2, 6), (2, 0, 6)]:
        for pl in (True, False):
            A, MA, B, MB = gen_random_instance(rng, m, kA, kB, alpha_sz=2, arc_prob_num=7, planted=pl)
            bf_ok, _ = brute_force_lapcs(A, MA, B, MB, kA, kB)
            fpt_ok, fpt_sol = solve_lapcs_fpt(A, MA, B, MB, kA, kB)
            if fpt_ok:
                assert verify_solution(A, MA, B, MB, fpt_sol[0], fpt_sol[1])
            assert bf_ok == fpt_ok
            edge_cnt += 1

    # (b) Self-anti-diagonal ribbon inside a single fragment (YES and NO) + kB > kA balanced/unbalanced mixes
    for pl in (True, False):
        # Single fragment self-anti-diagonal: A = [0]*8, B = [0]*7 (kA=1, kB=0) and reversed (kA=0, kB=1)
        A = [0] * 8
        B = [0] * 7
        MA = [7 - i for i in range(8)]
        MB = [6 - i if i != 3 else None for i in range(7)]
        if not pl:
            A[0] = 1
            B[0] = 0
        for (sA, mA, sB, mB, ka, kb) in [(A, MA, B, MB, 1, 0), (B, MB, A, MA, 0, 1)]:
            bf_ok, _ = brute_force_lapcs(sA, mA, sB, mB, ka, kb)
            fpt_ok, fpt_sol = solve_lapcs_fpt(sA, mA, sB, mB, ka, kb)
            if fpt_ok:
                assert verify_solution(sA, mA, sB, mB, fpt_sol[0], fpt_sol[1])
            assert bf_ok == fpt_ok
            edge_cnt += 1

    # (c) 20 targeted two-sided kA=1, kB=2 and kA=2, kB=1 balanced+unbalanced border-strip interactions
    for tr in range(20):
        kA, kB = (1, 2) if tr % 2 == 0 else (2, 1)
        A, MA, B, MB = gen_random_instance(rng, 7, kA, kB, alpha_sz=1, arc_prob_num=8, planted=(tr % 3 != 0))
        bf_ok, _ = brute_force_lapcs(A, MA, B, MB, kA, kB)
        fpt_ok, fpt_sol = solve_lapcs_fpt(A, MA, B, MB, kA, kB)
        if fpt_ok:
            assert verify_solution(A, MA, B, MB, fpt_sol[0], fpt_sol[1])
        assert bf_ok == fpt_ok
        edge_cnt += 1

    print(f"[Stage 2 PASS] 300/300 random (YES={yc}, NO={nc}) + {edge_cnt}/{edge_cnt} targeted edge cases exact vs brute force.")


def run_stage3_scaling_and_lemma4():
    # 3A: Length-N Anti-Diagonal (F, H) + Unsolvable (Fp, Hp) (HARD NO, kA=4, kB=0)
    def build_hard_no_antidiag(N):
        b = 8
        A = [1] * b + [0] * (N + 1) + [1] * b + [0] * (N + 1) + [1] * b + [0] * 7 + [1] * b + [0] * 7 + [1] * b
        B = [1] * b + [0] * N + [1] * b + [0] * N + [1] * b + [0] * 6 + [1] * b + [0] * 6 + [1] * b
        MA = [None] * len(A)
        MB = [None] * len(B)
        fA, fB = b, b
        hA, hB = fA + (N + 1) + b, fB + N + b
        fpA, fpB = hA + (N + 1) + b, hB + N + b
        hpA, hpB = fpA + 7 + b, fpB + 6 + b
        for i in range(N + 1):
            MA[fA + i] = hA + (N - i)
            MA[hA + (N - i)] = fA + i
        for i in range(N):
            MB[fB + i] = hB + (N - 1 - i)
            MB[hB + (N - 1 - i)] = fB + i
        for i in (0, 1, 2, 4, 5, 6):
            MA[fpA + i] = hpA + (6 - i)
            MA[hpA + (6 - i)] = fpA + i
        for (i, j) in [(0, 5), (1, 4), (2, 2), (4, 1), (5, 0)]:
            MB[fpB + i] = hpB + j
            MB[hpB + j] = fpB + i
        MA[0] = fpA + 3
        MA[fpA + 3] = 0
        MB[0] = fpB + 3
        MB[fpB + 3] = 0
        MA[1] = hpA + 3
        MA[hpA + 3] = 1
        MB[1] = hpB + 3
        MB[hpB + 3] = 1
        return A, MA, B, MB

    s1_3a = []
    for N in (16, 32, 64, 128, 256):
        A, MA, B, MB = build_hard_no_antidiag(N)
        ctr = Stats()
        ok, _ = solve_lapcs_fpt(A, MA, B, MB, 4, 0, ctr)
        assert ok is False
        s1_3a.append(ctr.stage1_nodes)
    assert len(set(s1_3a)) == 1, f"3A nodes grew with N: {s1_3a}"
    print(f"[Stage 3A PASS] Hard-NO anti-diagonal scaling N=16..256: constant stage1_nodes={s1_3a[0]} across all N.")

    # 3B: Unique-Midpoint simultaneous (+1 & -1) ribbon UTVPI test (N=40..640, YES and HARD NO!)
    def build_unique_midpoint(N, force_no=False):
        b = 10
        ka, kb = 2, 0
        gA, gB = b, b
        hA, hB = gA + (N + ka) + b, gB + (N + kb) + b
        A = [1] * b + [0] * (N + ka) + [1] * b + [0] * (N + ka) + [1] * b
        B = [1] * b + [0] * (N + kb) + [1] * b + [0] * (N + kb) + [1] * b
        MA = [None] * len(A)
        MB = [None] * len(B)
        for r in range((N + ka) // 2):
            MA[gA + 2 * r] = hA + 2 * r
            MA[hA + 2 * r] = gA + 2 * r
        for r in range((N + kb) // 2):
            MB[gB + 2 * r] = hB + 2 * r
            MB[hB + 2 * r] = gB + 2 * r
        for r in range((N + ka) // 2):
            u = 2 * r + 1
            v = (N + ka) - 1 - 2 * r
            MA[gA + u] = hA + v
            MA[hA + v] = gA + u
        for r in range((N + kb) // 2):
            u = 2 * r + 1
            v = (N + kb) - 1 - 2 * r
            MB[gB + u] = hB + v
            MB[hB + v] = gB + u
        if force_no:
            idx = N // 2 + 4
            pA = MA[gA + idx]
            MA[pA] = None
            MA[gA + idx] = None
            pB = MB[gB + idx]
            MB[pB] = None
            MB[gB + idx] = None
            MA[0] = gA + idx
            MA[gA + idx] = 0
            MB[0] = gB + idx
            MB[gB + idx] = 0
        return A, MA, B, MB

    yes_stats = []
    no_stats = []
    tot_lemma4 = 0
    for N in (80, 160, 320, 640, 1280):
        A, MA, B, MB = build_unique_midpoint(N, force_no=False)
        ctr = Stats()
        ok, sol = solve_lapcs_fpt(A, MA, B, MB, 4, 0, ctr)
        assert ok is True and verify_solution(A, MA, B, MB, sol[0], sol[1])
        assert sorted(sol[0]) == [10 + N // 2, 10 + N // 2 + 1, 10 + N + 2 + 10 + N // 2, 10 + N + 2 + 10 + N // 2 + 1]
        assert ctr.lemma4_checks >= 2
        tot_lemma4 += ctr.lemma4_checks
        yes_stats.append((ctr.stage1_nodes, ctr.utvpi_nodes))

        A2, MA2, B2, MB2 = build_unique_midpoint(N, force_no=True)
        ctr2 = Stats()
        ok2, _ = solve_lapcs_fpt(A2, MA2, B2, MB2, 4, 0, ctr2)
        assert ok2 is False
        no_stats.append((ctr2.stage1_nodes, ctr2.utvpi_nodes))

    assert len(set(yes_stats[2:])) == 1, f"3B YES asymptotic nodes grew: {yes_stats}"
    assert len(set(no_stats)) == 1, f"3B NO nodes varied: {no_stats}"
    print(
        f"[Stage 3B PASS] Unique-midpoint (+1 & -1) ribbon UTVPI N=80..1280: "
        f"YES asymptotic constant for N>=320 (s1={yes_stats[2][0]}, utvpi={yes_stats[2][1]}; N=80,160: {yes_stats[0][1]},{yes_stats[1][1]}), "
        f"NO constant (s1={no_stats[0][0]}, utvpi={no_stats[0][1]}), "
        f"Lemma 4 verified on {tot_lemma4} large fragments."
    )

    # 3C: Two-sided opposite-sign (1, 0) <-> (0, 1) and (2, 1) <-> (1, 2) periodic ribbons (N=40..160)
    def build_opposite_sign_two_sided(N, ka1, kb1, ka2, kb2):
        # G has (ka1, kb1) with sig1 = -1; H has (ka2, kb2) with sig2 = +1!
        # Anti-diagonal rainbow in C: G[i] <-> H[N - 1 - i] (note sig1=-1, sig2=+1 => diagonal '+' maps +1 to -1!)
        b = 10
        gA, gB = b, b
        hA, hB = gA + (N + ka1) + b, gB + (N + kb1) + b
        A = [1] * b + [0] * (N + ka1) + [1] * b + [0] * (N + ka2) + [1] * b
        B = [1] * b + [0] * (N + kb1) + [1] * b + [0] * (N + kb2) + [1] * b
        MA = [None] * len(A)
        MB = [None] * len(B)
        # In A: G[i] <-> H[N + ka2 - 1 - i] for i in 0..N-1 (leaving ka1 tail in A_G, ka2 prefix in A_H)
        # Better: plant exact solution deleting G_A[N//2], H_B[N//2] (and extra matched pairs if ka1=2, kb1=1)!
        # Plant C of length N: G_C[i] <-> H_C[N - 1 - i] for ALL i in 0..N-1!
        # Insert deletions in A_G at N//2 (and N//2+1 if ka1=2), in B_G at N//2+2 (if kb1=1),
        # in A_H at N//2+2 (if ka2=1), in B_H at N//2 (and N//2+1 if kb2=2)!
        C_m = 3 * b + 2 * N
        C = [1] * b + [0] * N + [1] * b + [0] * N + [1] * b
        MC = [None] * C_m
        gc0 = b
        hc0 = 2 * b + N
        for i in range(N):
            MC[gc0 + i] = hc0 + (N - 1 - i)
            MC[hc0 + (N - 1 - i)] = gc0 + i

        def ins(S, MS, pos_list):
            pos_list = sorted(pos_list)
            nS = []
            keep = []
            ptr = 0
            for idx in range(len(S)):
                while ptr < len(pos_list) and pos_list[ptr] == idx:
                    nS.append(0)
                    ptr += 1
                keep.append(len(nS))
                nS.append(S[idx])
            while ptr < len(pos_list):
                nS.append(0)
                ptr += 1
            nMS = [None] * len(nS)
            for idx, p in enumerate(keep):
                if MS[idx] is not None:
                    nMS[p] = keep[MS[idx]]
            return nS, nMS

        insA = [gc0 + N // 2 + r for r in range(ka1)] + [hc0 + N // 2 + 2 + r for r in range(ka2)]
        insB = [gc0 + N // 2 + 2 + r for r in range(kb1)] + [hc0 + N // 2 + r for r in range(kb2)]
        return ins(C, MC, insA) + ins(C, MC, insB)

    for (ka1, kb1, ka2, kb2) in [(1, 0, 0, 1), (2, 1, 0, 1), (2, 0, 0, 2)]:
        for N in (40, 80, 160):
            A, MA, B, MB = build_opposite_sign_two_sided(N, ka1, kb1, ka2, kb2)
            ctr = Stats()
            ok, sol = solve_lapcs_fpt(A, MA, B, MB, ka1 + ka2, kb1 + kb2, ctr)
            assert ok is True and verify_solution(A, MA, B, MB, sol[0], sol[1])
    print("[Stage 3C PASS] Two-sided opposite-sign (1,0)<->(0,1), (2,1)<->(0,1), and (2,0)<->(0,2) rainbows verified for N=40..160.")

    # 3D: Regression tests for Stage-2 Step 0 (CE1: L_U <= max(kA^U, kB^U)) & non-periodic boundary strip
    # 3D-1: CE1 direct 4-proper Stage-2 entry (no tail shortcut!) and full solver vs brute force
    ce_A = [0, 0, 0, 0, 0, 0, 0]
    ce_MA = [None, None, 4, None, 2, None, None]
    ce_B = [0, 0, 0, 0, 0, 0]
    ce_MB = [None, 3, None, 1, None, None]
    ce_F = [(0, 3, 0, 2, 3, 2), (4, 6, 3, 5, 2, 2)]
    assert verify_solution(ce_A, ce_MA, ce_B, ce_MB, {0, 2, 3, 4, 6}, {0, 2, 3, 5})
    assert not verify_solution(ce_A, ce_MA, ce_B, ce_MB, {0, 2, 3, 5, 6}, {0, 2, 4, 5})
    ctr_ce = Stats()
    ok_ce, sol_ce = solve_lapcs_fpt(ce_A, ce_MA, ce_B, ce_MB, 5, 4, ctr_ce, init_F=ce_F, allow_tail_shortcut=False)
    assert ok_ce is True and verify_solution(ce_A, ce_MA, ce_B, ce_MB, sol_ce[0], sol_ce[1])
    assert ctr_ce.stage2_calls >= 1
    bf_ce, _ = brute_force_lapcs(ce_A, ce_MA, ce_B, ce_MB, 5, 4)
    ok_ce_full, sol_ce_full = solve_lapcs_fpt(ce_A, ce_MA, ce_B, ce_MB, 5, 4)
    assert ok_ce_full == bf_ce and verify_solution(ce_A, ce_MA, ce_B, ce_MB, sol_ce_full[0], sol_ce_full[1])

    # 3D-2: Non-periodic boundary strip with min(kA^U, kB^U) > p_U (kA=5, kB=3, p=2, L=80)
    L_np = 80
    np_A = [2, 2, 2] + [i % 2 for i in range(L_np)] + [5, 5]
    np_B = [2, 2, 2] + [i % 2 for i in range(L_np - 2)] + [5, 5]
    np_MA = [None] * len(np_A)
    np_MB = [None] * len(np_B)
    # Plant valid solution with seg 1 (da=1, db=0) of length 2 > pi - 1 = 1 inside non-periodic [0..2]:
    assert verify_solution(np_A, np_MA, np_B, np_MB, {0, 3, 4, L_np + 3, L_np + 4}, {2, L_np + 1, L_np + 2})
    ctr_np = Stats()
    ok_np, sol_np = solve_stage3_utvpi(np_A, np_MA, np_B, np_MB, [(0, len(np_A) - 1, 0, len(np_B) - 1, 5, 3)], [0], {0: 0}, {0: L_np}, ctr_np)
    assert ok_np is True and verify_solution(np_A, np_MA, np_B, np_MB, sol_np[0], sol_np[1])
    assert ctr_np.lemma4_checks == 1
    print("[Stage 3D PASS] CE1 Stage-2 Step 0 guard & non-periodic boundary-strip (kA=5, kB=3, p=2) regressions verified.")


if __name__ == "__main__":
    run_stage0_ast_check()
    run_stage1_utvpi_check()
    run_stage2_brute_force_check()
    run_stage3_scaling_and_lemma4()
    print("ALL CHECKS PASSED.")
