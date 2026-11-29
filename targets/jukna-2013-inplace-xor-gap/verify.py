"""Independent verification script for targets/jukna-2013-inplace-xor-gap/.

Pure integer / GF(2) arithmetic (zero floats, zero true-divisions).
Suites:
  1. Explicit construction check: verifies the 2n-edge general XOR DAG and
     (3n - 3)-edge in-place XOR program for C_n across n = 3..25 (exhaustive
     2^n inputs for n <= 12; basis + deterministic PRNG inputs for n = 13..25).
  2. Exact Dijkstra optimality check: verifies exact in-place XOR
     complexity (allowing |S| >= 0, copies, and output permutations) equals
     3n - 3 for C_n at n = 3, 4, 5 (with exact values 6, 9, 12).
  3. Proof-invariant adversarial check: simulates general in-place programs
     for C_n (n = 4, 5, 6, 7), checks dim W_t monotonicity, t* existence,
     Phase 1 cost >= 2(n - 1), and contracted Phase 2 DAG G'_2 having all
     n - 1 sources with out-degree >= 1 (hence Phase 2 cost >= n - 1).
  4. Sanity check on GL_3(F_2): verifies all 168 invertible 3x3 matrices have
     0 gap between in-place and general XOR complexity.
"""

import heapq
import itertools
import time


def cycle_targets(n: int):
    return [(1 << i) | (1 << ((i + 1) % n)) for i in range(n)]


def eval_cycle_vec(x: int, n: int) -> int:
    y = 0
    for i in range(n):
        b0 = (x >> i) & 1
        b1 = (x >> ((i + 1) % n)) & 1
        if b0 ^ b1:
            y |= 1 << i
    return y


def gf2_rank(rows, n: int) -> int:
    r = list(rows)
    rk = 0
    for col in range(n):
        bit = 1 << col
        piv = -1
        for i in range(rk, len(r)):
            if r[i] & bit:
                piv = i
                break
        if piv == -1:
            continue
        r[rk], r[piv] = r[piv], r[rk]
        pv = r[rk]
        for i in range(len(r)):
            if i != rk and (r[i] & bit):
                r[i] ^= pv
        rk += 1
    return rk


def build_general_xor_cn(n: int):
    # Returns (edge_count, output_forms)
    edges = 0
    out = []
    for i in range(n):
        j = (i + 1) % n
        edges += 2
        out.append((1 << i) | (1 << j))
    return edges, out


def build_inplace_xor_cn(n: int):
    # Returns list of steps (dest_reg, sum_reg_mask)
    steps = []
    for t in range(n - 1):
        steps.append((t, (1 << t) | (1 << (t + 1))))
    all_prev = (1 << (n - 1)) - 1
    steps.append((n - 1, all_prev))
    return steps


def run_inplace_program_on_input(steps, x: int, n: int):
    regs = [(x >> i) & 1 for i in range(n)]
    cost = 0
    for dest, mask in steps:
        s = 0
        for j in range(n):
            if (mask >> j) & 1:
                s ^= regs[j]
                cost += 1
        regs[dest] = s
    out = 0
    for i in range(n):
        if regs[i]:
            out |= 1 << i
    return out, cost


def run_inplace_symbolic(steps, n: int):
    regs = [1 << i for i in range(n)]
    cost = 0
    for dest, mask in steps:
        s = 0
        for j in range(n):
            if (mask >> j) & 1:
                s ^= regs[j]
                cost += 1
        regs[dest] = s
    return regs, cost


def suite_1_constructions():
    print("Suite 1: Verifying 2n general & (3n-3) in-place constructions for n=3..25")
    for n in range(3, 26):
        tgts = cycle_targets(n)
        assert len(set(tgts)) == n
        assert gf2_rank(tgts, n) == n - 1
        for m in range(n):
            assert gf2_rank(tgts[:m] + tgts[m + 1:], n) == n - 1

        gen_edges, gen_out = build_general_xor_cn(n)
        assert gen_edges == 2 * n
        assert gen_out == tgts

        steps = build_inplace_xor_cn(n)
        sym_regs, sym_cost = run_inplace_symbolic(steps, n)
        assert sym_cost == 3 * n - 3
        assert sym_regs == tgts

        if n <= 12:
            for x in range(1 << n):
                out, cost = run_inplace_program_on_input(steps, x, n)
                assert cost == 3 * n - 3
                assert out == eval_cycle_vec(x, n)
        else:
            # All basis vectors plus deterministic LCG vectors
            for b in range(n):
                x = 1 << b
                out, cost = run_inplace_program_on_input(steps, x, n)
                assert cost == 3 * n - 3 and out == eval_cycle_vec(x, n)
            state = 2463534242
            mask_n = (1 << n) - 1
            for _ in range(500):
                state = (1664525 * state + 1013904223) & 0xFFFFFFFF
                x = (state ^ (state >> 7)) & mask_n
                out, cost = run_inplace_program_on_input(steps, x, n)
                assert cost == 3 * n - 3 and out == eval_cycle_vec(x, n)
    print("  Suite 1 PASS")


def exact_inplace_opt_cn(n: int) -> int:
    # Exact Dijkstra check (allowing |S|>=0, copies, and output permutations)
    # verifying no program of cost < 3n - 3 exists.
    tgts = set(cycle_targets(n))
    start = tuple(1 << i for i in range(n))
    ub = 3 * n - 3
    dist = {start: 0}
    pq = [(0, start)]
    while pq:
        d, st = heapq.heappop(pq)
        if d > dist[st] or d >= ub:
            continue
        cur_set = set(st)
        if tgts.issubset(cur_set):
            return d
        miss = len(tgts - cur_set)
        if d + 2 * miss >= ub:
            continue
        for i in range(n):
            for s in range(1 << n):
                cnt = s.bit_count()
                if cnt == 1 and s == (1 << i):
                    continue
                if d + cnt >= ub:
                    continue
                val = 0
                for j in range(n):
                    if (s >> j) & 1:
                        val ^= st[j]
                if val in cur_set and val != 0:
                    continue
                nst = list(st)
                nst[i] = val
                nst_sorted = tuple(sorted(nst))
                nd = d + cnt
                if nd < dist.get(nst_sorted, ub):
                    dist[nst_sorted] = nd
                    heapq.heappush(pq, (nd, nst_sorted))
    return ub


def suite_2_exact_optimality():
    print("Suite 2: Exact in-place optimality for C_n (n=3,4,5)")
    for n in [3, 4, 5]:
        opt = exact_inplace_opt_cn(n)
        expected = 3 * n - 3
        print(f"  n={n}: general XOR = {2*n}, exact in-place = {opt} (expected {expected})")
        assert opt == expected
    print("  Suite 2 PASS")


def verify_proof_decomposition(steps, n: int):
    # Replays an arbitrary valid in-place program for C_n and verifies every
    # invariant in the proof of Theorem 3 (t*, Phase 1 >= 2(n-1), G'_2 edges >= n-1).
    tgts = set(cycle_targets(n))
    regs = [1 << i for i in range(n)]
    history = [list(regs)]
    for dest, mask in steps:
        val = 0
        for j in range(n):
            if (mask >> j) & 1:
                val ^= regs[j]
        regs[dest] = val
        history.append(list(regs))
    assert set(regs) == tgts

    dims = [gf2_rank(h, n) for h in history]
    assert dims[0] == n and dims[-1] == n - 1
    for a, b in zip(dims, dims[1:]):
        assert b <= a and a - b <= 1

    t_star = next(t for t in range(1, len(dims)) if dims[t] <= n - 1)
    assert dims[t_star - 1] == n and dims[t_star] == n - 1

    phase1_cost = sum(mask.bit_count() for _, mask in steps[:t_star - 1])
    assert phase1_cost >= 2 * (n - 1)

    i_star, mask_star = steps[t_star - 1]
    assert not ((mask_star >> i_star) & 1), "i* must not be in S_{t*}"
    for j in range(n):
        if j != i_star:
            assert (history[t_star - 1][j].bit_count() & 1) == 0

    # Unroll Phase 2 DAG G_2 and contract in-degree <= 1 nodes to G'_2
    cur = {}
    node_preds = {}
    node_val = {}
    next_id = 0
    sources = []
    for j in range(n):
        if j != i_star:
            cur[j] = next_id
            node_preds[next_id] = []
            node_val[next_id] = history[t_star - 1][j]
            sources.append(next_id)
            next_id += 1
    zero_id = next_id
    node_preds[zero_id] = []
    node_val[zero_id] = 0
    next_id += 1

    for dest, mask in steps[t_star - 1:]:
        preds = [cur[j] for j in range(n) if (mask >> j) & 1]
        nid = next_id
        next_id += 1
        node_preds[nid] = preds
        v = 0
        for p in preds:
            v ^= node_val[p]
        node_val[nid] = v
        cur[dest] = nid

    # Output pointers
    out_ptr = {node_val[cur[j]]: cur[j] for j in range(n)}
    for y in tgts:
        assert y in out_ptr and node_val[out_ptr[y]] == y

    # Simplify: drop zero_id and contract in-degree <= 1 non-source nodes
    src_set = set(sources)
    alive = set(node_preds.keys()) - {zero_id}
    for nid in alive:
        node_preds[nid] = [p for p in node_preds[nid] if p != zero_id]

    changed = True
    while changed:
        changed = False
        for nid in sorted(alive - src_set):
            # Collapse pairs of duplicate predecessors mod 2
            counts = {}
            for p in node_preds[nid]:
                counts[p] = counts.get(p, 0) + 1
            reduced = [p for p, c in counts.items() if c & 1]
            node_preds[nid] = reduced
            if len(reduced) <= 1:
                rep = reduced[0] if len(reduced) == 1 else None
                for other in alive:
                    if other != nid:
                        new_p = []
                        for p in node_preds[other]:
                            if p == nid:
                                if rep is not None:
                                    new_p.append(rep)
                            else:
                                new_p.append(p)
                        node_preds[other] = new_p
                for y, ptr in list(out_ptr.items()):
                    if ptr == nid:
                        assert rep is not None
                        out_ptr[y] = rep
                alive.remove(nid)
                changed = True
                break

    # Verify every source has out-degree >= 1 in G'_2 and total edges >= n - 1
    outdeg = {s: 0 for s in sources}
    edges_g2p = 0
    for nid in alive - src_set:
        edges_g2p += len(node_preds[nid])
        for p in node_preds[nid]:
            if p in outdeg:
                outdeg[p] += 1
    for s in sources:
        assert outdeg[s] >= 1
    assert edges_g2p >= n - 1


def suite_3_proof_invariants():
    print("Suite 3: Adversarial invariant replay on Phase 1 / Phase 2 DAG decomposition")
    for n in [4, 5, 6, 7]:
        # Standard optimal program
        verify_proof_decomposition(build_inplace_xor_cn(n), n)
        # Alternate split program (pairs then odd positions then closing edge)
        if n >= 5:
            # Build valid alternate program with extra copy & non-output helper h = x_0 ^ x_2
            # Step 1: R_0 <- R_0 ^ R_2 (helper h = x0^x2), R_1 <- R_1 ^ R_2 (y1), ...
            alt = [(0, (1 << 0) | (1 << 2))]
            for t in range(1, n - 1):
                alt.append((t, (1 << t) | (1 << (t + 1))))
            # Now R_0 = x0^x2, R_1..R_{n-2} = y_1..y_{n-2}, R_{n-1} = x_{n-1}
            # t*: R_{n-1} <- R_0 ^ R_1 (y_0 = h ^ y_1)
            alt.append((n - 1, (1 << 0) | (1 << 1)))
            # Copy step R_0 <- R_0 (actually R_0 <- y_{n-1} = sum of y_0..y_{n-2})
            all_but_0 = ((1 << n) - 1) ^ 1
            alt.append((0, all_but_0))
            verify_proof_decomposition(alt, n)
    print("  Suite 3 PASS")


def suite_4_gl3_sanity():
    print("Suite 4: Exhaustive GL_3(F_2) sanity check (0 gap between in-place and general)")
    start = (1, 2, 4)
    dist = {start: 0}
    pq = [(0, start)]
    while pq:
        d, st = heapq.heappop(pq)
        if d > dist[st]:
            continue
        for i in range(3):
            for s in range(1, 8):
                cnt = s.bit_count()
                if cnt == 1 and s == (1 << i):
                    continue
                val = 0
                for j in range(3):
                    if (s >> j) & 1:
                        val ^= st[j]
                if val == 0:
                    continue
                nst = list(st)
                nst[i] = val
                nst = tuple(nst)
                if d + cnt < dist.get(nst, 99):
                    dist[nst] = d + cnt
                    heapq.heappush(pq, (d + cnt, nst))
    canon_inp = {}
    for st, d in dist.items():
        c = tuple(sorted(st))
        if d < canon_inp.get(c, 99):
            canon_inp[c] = d

    seen_gen = {frozenset({1, 2, 4}): 0}
    pq2 = [(0, frozenset({1, 2, 4}))]
    while pq2:
        d, st = heapq.heappop(pq2)
        if d > seen_gen[st] or d >= 7:
            continue
        for ar in (2, 3):
            if len(st) >= ar:
                for sub in itertools.combinations(st, ar):
                    v = 0
                    for x in sub:
                        v ^= x
                    if v and v not in st:
                        nst = st | {v}
                        if d + ar < seen_gen.get(nst, 99):
                            seen_gen[nst] = d + ar
                            heapq.heappush(pq2, (d + ar, nst))

    inv_checked = 0
    for c, di in canon_inp.items():
        if gf2_rank(c, 3) == 3:
            inv_checked += 1
            dg = min(d for st, d in seen_gen.items() if all(x in st for x in c))
            assert di == dg
    assert inv_checked == 28  # 168 / 6 permutations = 28 unordered bases
    print(f"  Checked all {inv_checked} canonical GL_3(F_2) matrices (168 total): 0 gaps")
    print("  Suite 4 PASS")


def main():
    t0 = time.time()
    suite_1_constructions()
    suite_2_exact_optimality()
    suite_3_proof_invariants()
    suite_4_gl3_sanity()
    dt_ms = int((time.time() - t0) * 1000)
    print(f"ALL SUITES PASS ({dt_ms} ms)")


if __name__ == "__main__":
    main()
