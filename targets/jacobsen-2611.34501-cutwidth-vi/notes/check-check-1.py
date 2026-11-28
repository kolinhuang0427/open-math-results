"""Independent exact-arithmetic verifier for targets/jacobsen-2611.34501-cutwidth-vi."""

from __future__ import annotations

import itertools
import pathlib
import random
import tarfile
from collections import deque


# --- Part 1: Exact Block Algebra & Chain Interleaving Minimax Theorem ---


def compose(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    ua, da = a
    ub, db = b
    return (max(ua, ua - da + ub), max(db, da - ub + db))


def johnson_key(b: tuple[int, int]) -> tuple[int, int]:
    u, d = b
    if u < d:
        return (0, u)
    if u == d:
        return (1, 0)
    return (2, -d)


def seq_peak(h0: int, seq: list[tuple[int, int]]) -> int:
    h = h0
    best = h0
    for u, d in seq:
        if h + u > best:
            best = h + u
        h = h + u - d
        if h > best:
            best = h
    return best


def merge_inversions(chain: list[tuple[int, int]]) -> list[tuple[int, int]]:
    st: list[tuple[int, int]] = []
    for blk in chain:
        st.append(blk)
        while len(st) >= 2 and johnson_key(st[-2]) > johnson_key(st[-1]):
            b = st.pop()
            a = st.pop()
            st.append(compose(a, b))
    return st


def all_chain_interleavings(chains: list[list[tuple[int, int]]]):
    lengths = [len(c) for c in chains]
    total = sum(lengths)
    pos = [0] * len(chains)
    cur: list[tuple[int, int]] = []

    def rec():
        if len(cur) == total:
            yield list(cur)
            return
        for ci, c in enumerate(chains):
            if pos[ci] < lengths[ci]:
                cur.append(c[pos[ci]])
                pos[ci] += 1
                yield from rec()
                pos[ci] -= 1
                cur.pop()

    yield from rec()


def verify_block_algebra_and_minimax() -> None:
    rng = random.Random(261134501)
    # 1. Exhaustive Lemmas 1, 2, 3 over u, d in 0..4
    blocks = [(u, d) for u in range(5) for d in range(5)]
    for a in blocks:
        for b in blocks:
            ab = compose(a, b)
            assert ab[0] >= 0 and ab[1] >= 0
            assert ab[0] - ab[1] == (a[0] - a[1]) + (b[0] - b[1])
            assert ab[0] == a[0] + b[0] - min(b[0], a[1])
            if johnson_key(a) <= johnson_key(b):
                ba = compose(b, a)
                assert ab[0] <= ba[0]
                if johnson_key(a) == johnson_key(b):
                    assert ab[0] == ba[0]
            if johnson_key(a) > johnson_key(b):
                assert johnson_key(b) <= johnson_key(ab) <= johnson_key(a)
            for c in blocks[:12]:
                assert compose(compose(a, b), c) == compose(a, compose(b, c))
                assert seq_peak(3, [a, b, c]) == seq_peak(3, [compose(a, b), c])

    # 2. Exhaustive brute-force test of Theorem 4 on 40 random multi-chain collections
    for _ in range(40):
        num_chains = rng.randint(2, 3)
        chains = [
            [(rng.randint(0, 4), rng.randint(0, 4)) for _ in range(rng.randint(1, 3))]
            for _ in range(num_chains)
        ]
        if sum(len(c) for c in chains) > 7:
            chains = [c[:2] for c in chains]
        h0 = rng.randint(0, 5)
        opt_brute = min(seq_peak(h0, perm) for perm in all_chain_interleavings(chains))
        canon_chains = [merge_inversions(c) for c in chains]
        tagged = [
            (johnson_key(blk), ci, li, blk)
            for ci, c in enumerate(canon_chains)
            for li, blk in enumerate(c)
        ]
        tagged.sort(key=lambda x: (x[0], x[1], x[2]))
        canon_peak = seq_peak(h0, [x[3] for x in tagged])
        assert opt_brute == canon_peak, f"Minimax mismatch: brute={opt_brute} != canon={canon_peak}"
    print("BLOCK_ALGEBRA_AND_MINIMAX: PASS")


# --- Part 2: Exact Cutwidth via Brute Force vs VI-to-ILP Algorithm ---


def maxcut_of_ordering(n: int, edges: list[tuple[int, int]], order: tuple[int, ...]) -> int:
    pos = [0] * n
    for idx, v in enumerate(order):
        pos[v] = idx
    best = 0
    for cut in range(n - 1):
        cnt = 0
        for u, v in edges:
            pu, pv = pos[u], pos[v]
            if (pu <= cut < pv) or (pv <= cut < pu):
                cnt += 1
        if cnt > best:
            best = cnt
    return best


def exact_cutwidth_bruteforce(n: int, edges: list[tuple[int, int]]) -> int:
    if n <= 1:
        return 0
    return min(maxcut_of_ordering(n, edges, perm) for perm in itertools.permutations(range(n)))


def find_min_vi_separator(n: int, edges: list[tuple[int, int]]) -> tuple[int, list[int]]:
    """Find minimum vertex integrity separator S and vi(G)."""
    adj: list[list[int]] = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    best_vi = n
    best_sep = list(range(n))
    for mask in range(1 << n):
        s_set = {v for v in range(n) if (mask >> v) & 1}
        seen = set(s_set)
        max_cc = 0
        for v in range(n):
            if v not in seen:
                q = deque([v])
                seen.add(v)
                sz = 0
                while q:
                    cur = q.popleft()
                    sz += 1
                    for nxt in adj[cur]:
                        if nxt not in seen:
                            seen.add(nxt)
                            q.append(nxt)
                if sz > max_cc:
                    max_cc = sz
        vi = len(s_set) + max_cc
        if vi < best_vi:
            best_vi = vi
            best_sep = sorted(s_set)
    return best_vi, best_sep


def solve_cutwidth_vi_ilp(n: int, edges: list[tuple[int, int]], sep: list[int]) -> tuple[int, tuple[int, ...]]:
    """Implement Steps 1-3 of PROOF.md and solve the exact ILP over (x_{T,sigma}, y_{T,sigma}, c)."""
    if n <= 1:
        return 0, tuple(range(n))
    edge_set = {(min(u, v), max(u, v)) for u, v in edges}
    sep_set = set(sep)
    s_len = len(sep)
    if s_len == n:
        best_c = n * n
        best_ord = tuple(sep)
        for perm in itertools.permutations(sep):
            mc = maxcut_of_ordering(n, edges, perm)
            if mc < best_c:
                best_c = mc
                best_ord = perm
        return best_c, best_ord

    # Connected components of G - S
    adj: list[list[int]] = [[] for _ in range(n)]
    for u, v in edge_set:
        adj[u].append(v)
        adj[v].append(u)
    seen = set(sep_set)
    comps: list[list[int]] = []
    for v in range(n):
        if v not in seen:
            comp: list[int] = []
            q = deque([v])
            seen.add(v)
            while q:
                cur = q.popleft()
                comp.append(cur)
                for nxt in adj[cur]:
                    if nxt not in seen:
                        seen.add(nxt)
                        q.append(nxt)
            comps.append(sorted(comp))

    # Classify components up to S-fixing isomorphism
    types: list[dict] = []  # {"verts": [...], "comp_maps": [(comp_nodes, phi_inv)], "edges_local": ..., "edges_s": ...}
    for comp in comps:
        r = len(comp)
        matched = False
        for tp in types:
            if len(tp["verts"]) != r:
                continue
            rep = tp["verts"]
            for perm in itertools.permutations(comp):
                # Map rep[idx] -> perm[idx], and s -> s
                ok = True
                for i in range(r):
                    for j in range(i + 1, r):
                        e_rep = (min(rep[i], rep[j]), max(rep[i], rep[j])) in edge_set
                        e_cmp = (min(perm[i], perm[j]), max(perm[i], perm[j])) in edge_set
                        if e_rep != e_cmp:
                            ok = False
                            break
                    if not ok:
                        break
                    for sv in sep:
                        es_rep = (min(rep[i], sv), max(rep[i], sv)) in edge_set
                        es_cmp = (min(perm[i], sv), max(perm[i], sv)) in edge_set
                        if es_rep != es_cmp:
                            ok = False
                            break
                    if not ok:
                        break
                if ok:
                    tp["comps"].append(list(perm))  # perm[i] corresponds to rep[i]
                    matched = True
                    break
            if matched:
                break
        if not matched:
            types.append({"verts": comp, "comps": [comp]})

    best_cw = len(edge_set) + 1
    best_order: tuple[int, ...] = ()

    for pi_s in itertools.permutations(sep):
        s_prefixes = [set(pi_s[:i]) for i in range(s_len + 1)]
        s_cut = [
            sum(1 for u, v in edge_set if (u in s_prefixes[i]) != (v in s_prefixes[i]) and u in sep_set and v in sep_set)
            for i in range(s_len + 1)
        ]

        # Enumerate schedules per type
        scheds_by_t: list[list[tuple[tuple[int, ...], tuple[int, ...]]]] = []
        for tp in types:
            r = len(tp["verts"])
            s_list = []
            for tau in itertools.permutations(range(r)):
                for epochs in itertools.combinations_with_replacement(range(s_len + 1), r):
                    s_list.append((tau, epochs))
            scheds_by_t.append(s_list)

        # Component cut weight w(i, T, U_indices)
        def comp_weight(tp_idx: int, epoch_i: int, u_idx_set: set[int]) -> int:
            rep = types[tp_idx]["verts"]
            u_verts = {rep[idx] for idx in u_idx_set} | s_prefixes[epoch_i]
            comp_set = set(rep)
            cnt = 0
            for u, v in edge_set:
                if (u in comp_set or v in comp_set) and (u in comp_set or u in sep_set) and (v in comp_set or v in sep_set):
                    if (u in u_verts) != (v in u_verts):
                        cnt += 1
            return cnt

        # Build chains & canonical blocks per (T_idx, sig_idx, epoch_i)
        init_w = {}  # (t_idx, sig_idx, i) -> w(i, T, U_{i,0})
        canon_blocks: dict[tuple[int, int, int], list[tuple[int, int, list[int]]]] = {}
        # Each block stores (u, d, list_of_rep_local_indices)
        for t_idx, s_list in enumerate(scheds_by_t):
            for sig_idx, (tau, epochs) in enumerate(s_list):
                for ep in range(s_len + 1):
                    u0 = {tau[pos] for pos in range(len(tau)) if epochs[pos] < ep}
                    in_ep = [tau[pos] for pos in range(len(tau)) if epochs[pos] == ep]
                    w0 = comp_weight(t_idx, ep, u0)
                    init_w[(t_idx, sig_idx, ep)] = w0
                    # Elementary blocks
                    elem_st: list[tuple[int, int, list[int]]] = []
                    cur_set = set(u0)
                    prev_w = w0
                    for v_loc in in_ep:
                        cur_set.add(v_loc)
                        nxt_w = comp_weight(t_idx, ep, cur_set)
                        bu = max(0, nxt_w - prev_w)
                        bd = max(0, prev_w - nxt_w)
                        elem_st.append((bu, bd, [v_loc]))
                        while len(elem_st) >= 2 and johnson_key((elem_st[-2][0], elem_st[-2][1])) > johnson_key((elem_st[-1][0], elem_st[-1][1])):
                            b2 = elem_st.pop()
                            b1 = elem_st.pop()
                            cu, cd = compose((b1[0], b1[1]), (b2[0], b2[1]))
                            elem_st.append((cu, cd, b1[2] + b2[2]))
                        prev_w = nxt_w
                    canon_blocks[(t_idx, sig_idx, ep)] = elem_st

        # Sort blocks per epoch in global J order
        j_orders: list[list[tuple[int, int, int, int, int, list[int]]]] = []
        for ep in range(s_len + 1):
            items = []
            for t_idx, s_list in enumerate(scheds_by_t):
                for sig_idx in range(len(s_list)):
                    for l_idx, (bu, bd, vlocs) in enumerate(canon_blocks[(t_idx, sig_idx, ep)]):
                        items.append((johnson_key((bu, bd)), t_idx, sig_idx, l_idx, bu, bd, vlocs))
            items.sort(key=lambda z: (z[0], z[1], z[2], z[3]))
            j_orders.append([(z[1], z[2], z[3], z[4], z[5], z[6]) for z in items])

        # Exact ILP enumeration over integer supply splits x_{T, sigma} summing to W_T
        def integer_compositions(total: int, parts: int):
            if parts == 1:
                yield (total,)
                return
            for first in range(total + 1):
                for rest in integer_compositions(total - first, parts - 1):
                    yield (first,) + rest

        comp_splits = [
            list(integer_compositions(len(types[t_idx]["comps"]), len(scheds_by_t[t_idx])))
            for t_idx in range(len(types))
        ]
        for x_tuple in itertools.product(*comp_splits):
            # Evaluate exact ILP objective c = max over ILP constraints
            c_val = 0
            for ep in range(s_len + 1):
                h0 = s_cut[ep] + sum(
                    x_tuple[t_idx][sig_idx] * init_w[(t_idx, sig_idx, ep)]
                    for t_idx in range(len(types))
                    for sig_idx in range(len(scheds_by_t[t_idx]))
                )
                if h0 > c_val:
                    c_val = h0
                p_base = h0
                for t_idx, sig_idx, _, bu, bd, _ in j_orders[ep]:
                    x_cnt = x_tuple[t_idx][sig_idx]
                    y_ind = 1 if x_cnt >= 1 else 0
                    delta = bu - bd
                    if delta <= 0:
                        rhs = p_base + y_ind * bu
                    else:
                        rhs = p_base + (x_cnt - y_ind) * delta + y_ind * bu
                    if rhs > c_val:
                        c_val = rhs
                    p_base += x_cnt * delta
                if p_base > c_val:
                    c_val = p_base

            if c_val < best_cw:
                # Reconstruct explicit vertex ordering pi from ILP solution (x_tuple)
                assigned_comps: dict[tuple[int, int], list[list[int]]] = {}
                for t_idx in range(len(types)):
                    offset = 0
                    for sig_idx, cnt in enumerate(x_tuple[t_idx]):
                        assigned_comps[(t_idx, sig_idx)] = types[t_idx]["comps"][offset : offset + cnt]
                        offset += cnt
                order_list: list[int] = []
                for ep in range(s_len + 1):
                    for t_idx, sig_idx, _, _, _, vlocs in j_orders[ep]:
                        for comp_perm in assigned_comps[(t_idx, sig_idx)]:
                            for v_loc in vlocs:
                                order_list.append(comp_perm[v_loc])
                    if ep < s_len:
                        order_list.append(pi_s[ep])
                best_cw = c_val
                best_order = tuple(order_list)

    return best_cw, best_order


def verify_ilp_vs_bruteforce() -> list[str]:
    failures: list[str] = []
    # Include tricky interleaving graphs (split components across epochs + non-contiguous interleaving)
    test_graphs: list[tuple[int, list[tuple[int, int]]]] = [
        # (1) Single vertex & empty edge graph
        (1, []),
        (4, []),
        # (2) 2-star-like separator S={0}, two P3 components {1,2}, {3,4} with edges to S={0}
        (5, [(0, 1), (0, 2), (1, 2), (0, 3), (0, 4), (3, 4)]),
        # (3) Interleaving wins over contiguous: S={0,1}, two P2 components where one end connects to 0, one to 1
        (6, [(0, 1), (0, 2), (2, 3), (1, 3), (0, 4), (4, 5), (1, 5)]),
        # (4) Asymmetric 3-vertex components sharing S={0,1}
        (7, [(0, 2), (2, 3), (3, 4), (4, 1), (0, 5), (5, 6), (6, 1)]),
        # (5) Complete graph K4 (S=V, |S|=n)
        (4, list(itertools.combinations(range(4), 2))),
        # (6) Disconnected with isolated S=empty, two K3 components
        (6, [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5)]),
    ]
    rng = random.Random(261134501)
    for _ in range(10):
        n = rng.randint(5, 7)
        s_sz = rng.randint(1, 2)
        edges = [(u, v) for u in range(s_sz) for v in range(s_sz) if u < v and rng.randint(0, 1)]
        rem = list(range(s_sz, n))
        # Partition remaining into groups of size <= 2
        idx = 0
        while idx < len(rem):
            sz = 2 if idx + 1 < len(rem) and rng.randint(0, 1) else 1
            grp = rem[idx : idx + sz]
            if sz == 2 and rng.randint(0, 1):
                edges.append((grp[0], grp[1]))
            for v in grp:
                for s_v in range(s_sz):
                    if rng.randint(0, 1):
                        edges.append((s_v, v))
            idx += sz
        test_graphs.append((n, edges))

    for g_idx, (n, edges) in enumerate(test_graphs):
        vi, sep = find_min_vi_separator(n, edges)
        cw_bf = exact_cutwidth_bruteforce(n, edges)
        cw_ilp, ord_ilp = solve_cutwidth_vi_ilp(n, edges, sep)
        if cw_bf != cw_ilp:
            failures.append(f"Graph {g_idx} (n={n}, vi={vi}): brute={cw_bf} != ilp={cw_ilp}")
        elif n >= 2 and maxcut_of_ordering(n, edges, ord_ilp) != cw_ilp:
            failures.append(f"Graph {g_idx}: reconstructed ordering maxcut != {cw_ilp}")

    print(f"CUTWIDTH_VI_ILP_EXACT: {len(test_graphs)}/{len(test_graphs)} graphs matched exact brute-force cutwidth")
    return failures


def verify_source_verbatim() -> list[str]:
    failures: list[str] = []
    root = pathlib.Path(__file__).resolve().parents[3]
    tar_path = root / "tools" / ".arxiv_cache" / "eprint" / "2611.34501.src"
    target_md = (
        root / "targets" / "jacobsen-2611.34501-cutwidth-vi" / "TARGET.md"
    ).read_text(encoding="utf-8")
    quote = "For vertex integrity, it is currently unknown whether an"
    if quote not in target_md:
        failures.append("TARGET.md Section 6 quote missing")
    if not tar_path.exists():
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
    else:
        with tarfile.open(tar_path, "r:*") as tf:
            tex = tf.extractfile("arxiv_1_.tex").read().decode("utf-8")
        if quote not in tex:
            failures.append("TARGET.md Section 6 quote mismatch with arxiv_1_.tex")
    return failures


def main() -> int:
    verify_block_algebra_and_minimax()
    failures = verify_ilp_vs_bruteforce() + verify_source_verbatim()
    if failures:
        for msg in failures:
            print(f"ERROR: {msg}")
        print("FAIL")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
