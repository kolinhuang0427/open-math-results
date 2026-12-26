"""Pure exact-integer verifier for goller-lohrey-lmcs2014-semithue-fo-elem.

Constructs finite exact slices of canonical one-step semi-Thue rewrite graphs:
  R1 = {a -> b}
  R2 = {ab -> ba, ba -> ab}
  R3 = {aa -> b, b -> aa} (length-changing, weight-preserving)
Also verifies proof lemmas and sanity checks:
  - Lemma 1 local patch decomposition (R3 and erasing/inserting system)
  - Lemma 2 shift-induced periodicity and Claim 3.1 Fine-Wilf disjointness
  - Lemma 3 marked W0-gram cycle deletion and Case B pumping
  - Remark 2 obstructions (linear order in B_3, long-range pairing in B_2)
  - Theorem 1 / Lemma 4 arithmetic margins (incl. W_Q anchor margin) and d_<=2 BFS
Imports only ast and sys; uses only +, -, * (no /, //, %, **, floats, bitops).
"""

import ast
import sys


def one_step_neighbors(word, rules):
    out = set()
    n = len(word)
    for lhs, rhs in rules:
        m = len(lhs)
        if m <= n:
            for i in range(n - m + 1):
                if word[i : i + m] == lhs:
                    out.add(word[:i] + rhs + word[i + m :])
    return out


def bfs_dist_and_comp(start, rules):
    dist = {start: 0}
    queue = [start]
    head = 0
    edges = 0
    while head < len(queue):
        u = queue[head]
        head = head + 1
        nbrs = one_step_neighbors(u, rules)
        edges = edges + len(nbrs)
        for v in nbrs:
            if v not in dist:
                dist[v] = dist[u] + 1
                queue.append(v)
    return dist, edges


def all_binary_words(alphabet, length):
    layer = [""]
    for _ in range(length):
        nxt = []
        for w in layer:
            for ch in alphabet:
                nxt.append(w + ch)
        layer = nxt
    return layer


def check_r1_hypercube():
    rules = [("a", "b")]
    total_v = 0
    total_e = 0
    for n in range(1, 5):
        words = all_binary_words(("a", "b"), n)
        expected_v = 1
        for _ in range(n):
            expected_v = expected_v * 2
        assert len(words) == expected_v
        edges_n = 0
        for w in words:
            nbrs = one_step_neighbors(w, rules)
            count_a = 0
            for ch in w:
                if ch == "a":
                    count_a = count_a + 1
            assert len(nbrs) == count_a
            edges_n = edges_n + len(nbrs)
        dist, _ = bfs_dist_and_comp("a" * n, rules)
        assert len(dist) == expected_v
        assert dist["b" * n] == n
        total_v = total_v + len(words)
        total_e = total_e + edges_n
    print(
        "R1_HYPERCUBE_OK lengths=1..4 total_verts="
        + str(total_v)
        + " total_edges="
        + str(total_e)
    )


def check_r2_commutation():
    rules = [("ab", "ba"), ("ba", "ab")]
    total_comps = 0
    max_diam = 0
    for n in range(2, 6):
        words = all_binary_words(("a", "b"), n)
        seen = set()
        comps = 0
        for w in words:
            if w in seen:
                continue
            dist, _ = bfs_dist_and_comp(w, rules)
            comps = comps + 1
            for u in dist:
                seen.add(u)
            # Check diameter of component with k 'a's and (n-k) 'b's equals k*(n-k)
            k = 0
            for ch in w:
                if ch == "a":
                    k = k + 1
            d_comp, _ = bfs_dist_and_comp(("a" * k) + ("b" * (n - k)), rules)
            assert d_comp[("b" * (n - k)) + ("a" * k)] == k * (n - k)
            if k * (n - k) > max_diam:
                max_diam = k * (n - k)
        assert comps == n + 1
        total_comps = total_comps + comps
    print(
        "R2_COMM_OK lengths=2..5 components="
        + str(total_comps)
        + " max_diam="
        + str(max_diam)
    )


def check_r3_length_changing():
    # R3 = {aa -> b, b -> aa}: preserves weight = count(a) + 2*count(b).
    # Connected component of a^w has size F_{w+1} (1, 2, 3, 5, 8, 13, 21, 34).
    rules = [("aa", "b"), ("b", "aa")]

    def weight(s):
        tot = 0
        for ch in s:
            tot = tot + (1 if ch == "a" else 2)
        return tot

    fib_sizes = []
    total_edges = 0
    f_prev = 1
    f_curr = 1
    for w in range(1, 9):
        dist, edges = bfs_dist_and_comp("a" * w, rules)
        expected = f_curr
        assert len(dist) == expected
        fib_sizes.append(len(dist))
        for u in dist:
            assert weight(u) == w
            for v in one_step_neighbors(u, rules):
                diff = len(u) - len(v)
                assert diff == 1 or diff == -1
                assert weight(v) == w
        total_edges = total_edges + edges
        f_next = f_prev + f_curr
        f_prev = f_curr
        f_curr = f_next
    print(
        "R3_FIB_LEN_CHANGING_OK weights=1..8 fib_sizes="
        + str(fib_sizes)
        + " edges="
        + str(total_edges)
    )


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.Not, ast.USub)
    banned_calls = {"eval", "exec", "compile", "__import__", "float", "complex", "pow", "divmod", "round"}
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, "bad import: " + alias.name
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.AugAssign):
            raise AssertionError("AugAssign forbidden")
        elif isinstance(node, ast.BinOp):
            assert isinstance(node.op, allowed_binops), "bad binop: " + type(node.op).__name__
        elif isinstance(node, ast.UnaryOp):
            assert isinstance(node.op, allowed_unaryops), "bad unaryop: " + type(node.op).__name__
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("non-int numeric constant forbidden")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in banned_calls, "banned call: " + node.func.id
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))


def mod_pure(a, b):
    # Exact non-negative remainder a mod b for a >= 0, b > 0 (no % or //).
    r = a
    while r >= b:
        r = r - b
    return r


def int_pow_pure(base, exp):
    out = 1
    for _ in range(exp):
        out = out * base
    return out


def check_lemma1_patch_decomp():
    # Verify local patch decomposition bounds on R3 = {aa -> b, b -> aa}
    # and erasing/inserting R_eps = {0 -> "", "" -> 1, 01 -> 10}.
    def apply_step_with_patches(word, patches, lhs, rhs, pos):
        # Build flat representation of (kind, orig_idx_or_ch, patch_idx)
        # patches: list of (a, b, beta) with 0 <= a <= b <= len(word), b_j < a_{j+1}
        segs = []
        cursor = 0
        for idx, (a, b, beta) in enumerate(patches):
            for p in range(cursor, a):
                segs.append((0, p, -1))
            for ch in beta:
                segs.append((1, ch, idx))
            cursor = b
        for p in range(cursor, len(word)):
            segs.append((0, p, -1))
        end_pos = pos + len(lhs)
        span = segs[pos:end_pos]
        # Reconstruct current string and check lhs matches
        cur = ""
        for knd, val, _ in span:
            cur = cur + (word[val] if knd == 0 else val)
        assert cur == lhs
        touched_patches = set()
        orig_touched = []
        for knd, val, pidx in span:
            if knd == 0:
                orig_touched.append(val)
            else:
                touched_patches.add(pidx)
        if not span:
            if pos > 0 and segs[pos - 1][0] == 1:
                touched_patches.add(segs[pos - 1][2])
            elif pos < len(segs) and segs[pos][0] == 1:
                touched_patches.add(segs[pos][2])
        if not touched_patches:
            if orig_touched:
                new_a = orig_touched[0]
                new_b = orig_touched[len(orig_touched) - 1] + 1
            else:
                # empty insertion at pos
                if pos == 0:
                    new_a = 0
                    new_b = 0
                elif pos == len(segs):
                    new_a = len(word)
                    new_b = len(word)
                else:
                    knd_r, val_r, pidx_r = segs[pos]
                    if knd_r == 0:
                        new_a = val_r
                        new_b = val_r
                    else:
                        new_a = patches[pidx_r][0]
                        new_b = patches[pidx_r][0]
            cand = list(patches)
            cand.append((new_a, new_b, rhs))
        else:
            p_min = min(touched_patches)
            p_max = max(touched_patches)
            new_a = patches[p_min][0]
            new_b = patches[p_max][1]
            if orig_touched:
                if orig_touched[0] < new_a:
                    new_a = orig_touched[0]
                if orig_touched[len(orig_touched) - 1] + 1 > new_b:
                    new_b = orig_touched[len(orig_touched) - 1] + 1
            # Count prefix chars kept from p_min and suffix chars kept from p_max
            kept_pre = ""
            kept_suf = ""
            left_idx = pos - 1
            while left_idx >= 0 and segs[left_idx][0] == 1 and segs[left_idx][2] == p_min:
                kept_pre = segs[left_idx][1] + kept_pre
                left_idx = left_idx - 1
            right_idx = end_pos
            while right_idx < len(segs) and segs[right_idx][0] == 1 and segs[right_idx][2] == p_max:
                kept_suf = kept_suf + segs[right_idx][1]
                right_idx = right_idx + 1
            new_beta = kept_pre + rhs + kept_suf
            cand = []
            for idx, p in enumerate(patches):
                if idx < p_min or idx > p_max:
                    cand.append(p)
            cand.append((new_a, new_b, new_beta))
        # Sort and merge touching intervals (b_j == a_{j+1})
        cand.sort(key=lambda t: (t[0], t[1]))
        merged = []
        for a, b, beta in cand:
            if merged and merged[len(merged) - 1][1] == a:
                pa, pb, pbeta = merged[len(merged) - 1]
                merged[len(merged) - 1] = (pa, b, pbeta + beta)
            else:
                merged.append((a, b, beta))
        # Compute new concrete word and verify exact match
        cur_w = ""
        for knd, val, _ in segs:
            cur_w = cur_w + (word[val] if knd == 0 else val)
        nxt_w = cur_w[:pos] + rhs + cur_w[end_pos:]
        rec = ""
        cursor = 0
        for a, b, beta in merged:
            rec = rec + word[cursor:a] + beta
            cursor = b
        rec = rec + word[cursor:]
        assert rec == nxt_w
        return nxt_w, merged

    tests = [
        ("aaaaaa", [("aa", "b"), ("b", "aa")], 2, 3),
        ("0101", [("0", ""), ("", "1"), ("01", "10")], 2, 2),
    ]
    checked = 0
    for x, rules, max_m, max_r in tests:
        sym = list(rules)
        for l, r in rules:
            sym.append((r, l))
        stack = [(x, [], 0)]
        while stack:
            w, patches, depth = stack.pop()
            checked = checked + 1
            assert len(patches) <= depth
            sum_i = 0
            sum_b = 0
            for j, (a, b, beta) in enumerate(patches):
                assert 0 <= a <= b <= len(x)
                if j > 0:
                    assert patches[j - 1][1] < a
                sum_i = sum_i + (b - a)
                sum_b = sum_b + len(beta)
            assert sum_i <= depth * max_m
            assert sum_b <= depth * max_m
            if depth < max_r:
                for l, r in sym:
                    m = len(l)
                    if m <= len(w):
                        # Limit empty insertions to boundary/middle positions to keep finite
                        if m == 0:
                            positions = [0, len(w)]
                            if len(w) > 1:
                                positions.append(1)
                        else:
                            positions = [i for i in range(len(w) - m + 1) if w[i : i + m] == l]
                        for pos in positions:
                            nw, np = apply_step_with_patches(x, patches, l, r, pos)
                            stack.append((nw, np, depth + 1))
    print("LEMMA1_PATCH_OK states_checked=" + str(checked))


def check_lemma2_and_fine_wilf():
    # Lemma 2: equal outcomes with shift 0 < |d| <= 2 force period |d| on untouched segment.
    words = all_binary_words(("0", "1"), 8)
    l2_hits = 0
    for w in words:
        for i1 in range(3):
            for i2 in range(i1 + 1, 4):
                d = i2 - i1
                if d <= 2:
                    # Compare w[i1:i1+4] == w[i2:i2+4]
                    if w[i1 : i1 + 4] == w[i2 : i2 + 4]:
                        l2_hits = l2_hits + 1
                        for t in range(4 - d):
                            assert w[i1 + t] == w[i1 + t + d]
    # Claim 3.1: Fine-Wilf trimmed-interior disjointness for P_max = 2, min_len = 8.
    def has_period(s, p):
        for i in range(len(s) - p):
            if s[i] != s[i + p]:
                return False
        return True

    def min_period(s):
        for p in range(1, len(s) + 1):
            if has_period(s, p):
                return p
        return len(s)

    p_max = 2
    min_run = 8
    runs_checked = 0
    for w in all_binary_words(("0", "1"), 11):
        maximal_runs = []
        n = len(w)
        for p in range(1, p_max + 1):
            for a in range(n):
                for b in range(a + min_run, n + 1):
                    sub = w[a:b]
                    if has_period(sub, p) and min_period(sub) == p:
                        ext_l = a > 0 and has_period(w[a - 1 : b], p)
                        ext_r = b < n and has_period(w[a : b + 1], p)
                        if not ext_l and not ext_r:
                            maximal_runs.append((a, b, p))
        maximal_runs.sort()
        for i in range(len(maximal_runs)):
            runs_checked = runs_checked + 1
            for j in range(i + 1, len(maximal_runs)):
                a1, b1, _ = maximal_runs[i]
                a2, b2, _ = maximal_runs[j]
                assert (a2 + 2 * p_max) - (b1 - 2 * p_max) > 2 * p_max
    print("LEMMA2_AND_FW_OK l2_hits=" + str(l2_hits) + " max_runs_checked=" + str(runs_checked))


def check_lemma3_compression_and_pumping():
    # Toy check of Step 2 W0-gram cycle deletion and Case B pumping (W0 = 3, T0 = 2).
    def occ(pat, s):
        cnt = 0
        m = len(pat)
        if m <= len(s):
            for i in range(len(s) - m + 1):
                if s[i : i + m] == pat:
                    cnt = cnt + 1
        return cnt

    def all_grams_up_to(s, w0):
        res = set()
        for m in range(1, w0 + 1):
            for i in range(len(s) - m + 1):
                res.add(s[i : i + m])
        return res

    w0 = 3
    t0 = 2
    x = "abc" + "010" + "101" + "010" + "101" + "010" + "101" + "010" + "xyz"
    # Mark first/last w0 and up to t0 occurrences of each w0-gram
    n = len(x)
    marked = set()
    for i in range(min(w0 + 1, n)):
        marked.add(i)
    for i in range(max(0, n - w0), n):
        marked.add(i)
    seen_cnt = {}
    for i in range(n - w0 + 1):
        g = x[i : i + w0]
        c = seen_cnt.get(g, 0)
        if c < t0:
            marked.add(i)
        seen_cnt[g] = c + 1
    prot = set()
    for m in marked:
        for k in range(m, min(m + w0, n)):
            prot.add(k)
    # Delete repeated w0-gram cycle inside unmarked gap
    s_cur = x
    deleted_c = None
    deleted_s = None
    changed = True
    while changed:
        changed = False
        unmarked = [i for i in range(len(s_cur)) if i not in prot]
        if not unmarked:
            break
        # Find maximal contiguous unmarked run
        start = unmarked[0]
        end = start
        for idx in range(1, len(unmarked)):
            if unmarked[idx] == end + 1:
                end = unmarked[idx]
            else:
                break
        if end - start + 1 > w0:
            pos_map = {}
            for j in range(start, end - w0 + 2):
                g = s_cur[j : j + w0]
                if g in pos_map:
                    j1 = pos_map[g]
                    j2 = j
                    if deleted_c is None:
                        deleted_c = s_cur[j1:j2]
                        deleted_s = g
                    s_cur = s_cur[:j1] + s_cur[j2:]
                    new_prot = set()
                    shift = j2 - j1
                    for p in prot:
                        if p < j1:
                            new_prot.add(p)
                        elif p >= j2:
                            new_prot.add(p - shift)
                    prot = new_prot
                    changed = True
                    break
                pos_map[g] = j
    assert deleted_c is not None and deleted_s is not None
    x_comp = s_cur
    assert len(x_comp) < len(x)
    assert x_comp[:w0] == x[:w0] and x_comp[len(x_comp) - w0 :] == x[len(x) - w0 :]
    # Verify exact occ preservation for ALL lengths 1..w0
    pats = all_grams_up_to(x, w0).union(all_grams_up_to(x_comp, w0))
    for pat in pats:
        ox = occ(pat, x)
        oc = occ(pat, x_comp)
        assert ox == oc or (ox >= t0 and oc >= t0)
    # Verify Case B pumping at surviving occurrence of deleted_s
    idx_s = x_comp.find(deleted_s)
    assert idx_s >= 0
    x_pump = x_comp[:idx_s] + deleted_c + deleted_c + x_comp[idx_s:]
    assert x_pump[:w0] == x[:w0] and x_pump[len(x_pump) - w0 :] == x[len(x) - w0 :]
    for pat in pats.union(all_grams_up_to(x_pump, w0)):
        ox = occ(pat, x)
        op = occ(pat, x_pump)
        assert ox == op or (ox >= t0 and op >= t0)
    print(
        "LEMMA3_DEBRUIJN_OK orig="
        + str(len(x))
        + " comp="
        + str(len(x_comp))
        + " pump="
        + str(len(x_pump))
        + " pats="
        + str(len(pats))
    )


def check_remark2_obstructions():
    # (i) Linear order recovery on $0^N inside B_3($0^N)
    rules = [("0", ""), ("0", "c"), ("0", "d"), ("0", "e")]
    pairs_ok = 0
    for n in (6, 7):
        x = "$" + ("0" * n)

        def step_by(w, lhs, rhs):
            out = set()
            m = len(lhs)
            for i in range(len(w) - m + 1):
                if w[i : i + m] == lhs:
                    out.add(w[:i] + rhs + w[i + m :])
            return out

        def mark_pos(w, k, ch):
            # Position k in 0..n-1 corresponds to index k+1 in $0^n
            return w[: k + 1] + ch + w[k + 2 :]

        pe1 = mark_pos(x, 1, "e")
        le1 = "$e" + ("0" * (n - 2))
        assert le1 in step_by(pe1, "0", "") and le1.startswith("$e")
        # Define L_c(k) and R_c(k) for 2 <= k <= n-2
        l_map = {}
        r_map = {}
        for k in range(2, n - 1):
            pc = mark_pos(x, k, "c")
            dels = list(step_by(pc, "0", ""))
            assert len(dels) == 2
            pec = mark_pos(pc, 1, "e")
            dels_ec = step_by(pec, "0", "")
            found_l = []
            found_r = []
            for v in dels:
                hit = False
                for z in dels_ec:
                    if (z in step_by(le1, "0", "c")) and (z in step_by(v, "0", "e")):
                        hit = True
                if hit:
                    found_l.append(v)
                else:
                    found_r.append(v)
            assert len(found_l) == 1 and len(found_r) == 1
            assert found_l[0] == "$" + ("0" * (k - 1)) + "c" + ("0" * (n - 1 - k))
            assert found_r[0] == "$" + ("0" * k) + "c" + ("0" * (n - 2 - k))
            l_map[k] = found_l[0]
            r_map[k] = found_r[0]
        # Test k1 < k2 for all distinct 2 <= k1, k2 <= n-2 (with |k1-k2| >= 2)
        for k1 in range(2, n - 1):
            for k2 in range(2, n - 1):
                if k1 == k2 or k1 - k2 == 1 or k2 - k1 == 1:
                    continue
                pc = mark_pos(x, k1, "c")
                pd = mark_pos(x, k2, "d")
                pcd = mark_pos(pc, k2, "d")
                ld2 = l_map[k2].replace("c", "d")
                dels_cd = step_by(pcd, "0", "")
                pred = False
                for z in dels_cd:
                    if (z in step_by(r_map[k1], "0", "d")) and (z in step_by(ld2, "0", "c")):
                        pred = True
                assert pred == (k1 < k2)
                pairs_ok = pairs_ok + 1
    # (ii) Long-range pairing a 0^L b vs a 0^L c, d 0^L b in B_2(x)
    # Using R_pair = {0->e, 0->f, ae->Ae, fb->fB, e0->e, 0f->f} (unlabelled!)
    r_pair = [("0", "e"), ("0", "f"), ("ae", "Ae"), ("fb", "fB"), ("e0", "e"), ("0f", "f")]
    x_has = "a00000b#a00000c#d00000b"
    x_no = "a00000c#d00000b"

    def has_paired_run(w):
        nbrs_w = one_step_neighbors(w, r_pair)
        pe_list = [u for u in nbrs_w if "e" in u and one_step_neighbors(u, [("ae", "Ae")])]
        pf_list = [u for u in nbrs_w if "f" in u and one_step_neighbors(u, [("fb", "fB")])]
        for pe in pe_list:
            # Unique e0->e out-neighbor of pe (only neighbor shorter by 1)
            re_set = [v for v in one_step_neighbors(pe, r_pair) if len(v) == len(pe) - 1]
            for pf in pf_list:
                lf_set = [v for v in one_step_neighbors(pf, r_pair) if len(v) == len(pf) - 1]
                for re_w in re_set:
                    out_re = one_step_neighbors(re_w, r_pair)
                    for lf_w in lf_set:
                        out_lf = one_step_neighbors(lf_w, r_pair)
                        for z in out_re.intersection(out_lf):
                            if len(z) == len(w) - 1 and ("e" in z) and ("f" in z):
                                return True
        return False

    assert has_paired_run(x_has)
    assert not has_paired_run(x_no)
    print("REMARK2_OBSTRUCTIONS_OK linear_order_pairs=" + str(pairs_ok) + " pair_sep=True")


def check_theorem1_margins():
    # Verify all arithmetic margins in Lemma 4 and Theorem 1 for k=1..5, R,M=1..5.
    checked = 0
    for k in range(1, 6):
        r = [int_pow_pure(5, k - i) for i in range(1, k + 1)]
        for a in range(k):
            # sum_{j=a+1}^{k-1} 2 * r[j] < r[a] / 2 -> 2 * sum < r[a] -> 4 * sum < r[a]
            s = 0
            for j in range(a + 1, k):
                s = s + 2 * r[j]
            assert 2 * s < r[a]
            # Cluster separation: 2*r[a] - s - s > r[a] >= 5*r[t] > 2*r[t]
            for t in range(a + 1, k):
                assert 2 * r[a] - 2 * s > r[a]
                assert r[a] >= 5 * r[t]
                assert 5 * r[t] > 2 * r[t]
        for rad in range(1, 6):
            for m in range(1, 6):
                p_max = 4 * rad * m + 2 * m
                v_q = 20 * rad * rad * m + 20 * rad * m + 20 * m
                # Packing margin in Lemma 4 (with 4*R*M boundary overshoot):
                pack = 10 * rad * m + (2 * rad + 1) * (4 * rad * m + 4 * m)
                assert pack < v_q - rad * m
                # Level-2 split margin: 3*V_{t+1} - P_max - R*M >= V_{t+1}
                assert 2 * v_q - p_max - rad * m > 0
                # Non-periodic anchor margin (W_Q = 10 * R * V_0, using V_0 >= V_Q):
                w_q_lb = 10 * rad * v_q
                assert w_q_lb - 4 * rad * m - 2 * rad >= (2 * rad + 1) * (v_q + 4 * p_max)
                # H_t separation: (7/2)*r_a*M - 4*r_t*M >= (27/2)*r_t*M > 2*r_t*M (doubled)
                for a in range(k):
                    for t in range(a + 1, k):
                        assert 7 * r[a] * m - 8 * r[t] * m >= 27 * r[t] * m
                        assert 27 * r[t] * m > 4 * r[t] * m
                checked = checked + 1
    # Check degenerate Lemma 4 ball matching on $0^8 vs $0^10 with R={0->"", 0->00, 0->c}
    # including equality, directed 1-step edges, and exact undirected d_<=2 BFS.
    rules_p = [("0", ""), ("0", "00"), ("0", "c")]
    rules_sym = rules_p + [(rhs, lhs) for lhs, rhs in rules_p]

    def within_d2(src, dst):
        if src == dst:
            return True
        n1 = one_step_neighbors(src, rules_sym)
        if dst in n1:
            return True
        for mid in n1:
            if dst in one_step_neighbors(mid, rules_sym):
                return True
        return False

    # Anchor c at offset 3 from left -> gap_L=3 (exact), gap_R=4 vs 6 (both >=4, mod 1)
    u_list = ["$00000000", "$000c0000", "$000c000"]
    v_list = ["$0000000000", "$000c000000", "$000c00000"]
    for i in range(len(u_list)):
        for j in range(len(u_list)):
            assert (u_list[i] == u_list[j]) == (v_list[i] == v_list[j])
            assert (u_list[j] in one_step_neighbors(u_list[i], rules_p)) == (
                v_list[j] in one_step_neighbors(v_list[i], rules_p)
            )
            assert within_d2(u_list[i], u_list[j]) == within_d2(v_list[i], v_list[j])
    print("THEOREM1_MARGINS_OK configs=" + str(checked))


def main():
    check_r1_hypercube()
    check_r2_commutation()
    check_r3_length_changing()
    check_lemma1_patch_decomp()
    check_lemma2_and_fine_wilf()
    check_lemma3_compression_and_pumping()
    check_remark2_obstructions()
    check_theorem1_margins()
    ast_self_audit()
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
