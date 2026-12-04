"""Exhaustive verifier for Brzozowski-Li-Ye (arXiv:1008.1666v1 / IJFCS 2012) 4-var settlement.

Verifies:
- Suite 0: AST self-audit (0 floats, 0 /, 0 //, 0 %, 0 random).
- Suite 1: Direct transient-digraph D_f(x) (Def. 1) & cube-walk (Thm. 2) verification
           of minimal witness 0x0181 (cost 1 -> 3), cost-drop witness 0x0189 (2 -> 0),
           Prop. 2 equality counterexample 0x01ad (complete char walk cost 2 -> 0),
           0x0199 (1 -> 3), and 5-var Prop. 3 witness from 1008.1666v1.
- Suite 2: Exhaustive partition of all 65,536 4-variable Boolean functions into 222 NPN
           classes (14 degenerate = 942; 16 inconvenient = 7,424; 192 convenient = 57,170),
           proving all 192 convenient classes unconditionally for all proper x in T^4 via
           256-state parity-automaton lower bounds + complete optimal walk certificates
           (and {1,3}^4 cover for 0x0357).
- Suite 3: Exhaustive verification of all 256 3-variable Boolean functions (14 NPN classes,
           218 non-degenerate functions all convenient via 64-state automaton + completeness).
"""

import ast
import itertools
import time


def ast_self_audit(path: str) -> tuple[int, int, int, int, int]:
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    floats = 0
    divs = 0
    fdivs = 0
    mods = 0
    rands = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        if isinstance(node, ast.BinOp):
            if isinstance(node.op, ast.Div):
                divs += 1
            elif isinstance(node.op, ast.FloorDiv):
                fdivs += 1
            elif isinstance(node.op, ast.Mod):
                mods += 1
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "round"):
                floats += 1
        if isinstance(node, ast.Import) and any(a.name == "random" for a in node.names):
            rands += 1
        if isinstance(node, ast.ImportFrom) and node.module == "random":
            rands += 1
    assert floats == 0 and divs == 0 and fdivs == 0 and mods == 0 and rands == 0, (
        f"AST hygiene failed: floats={floats} divs={divs} fdivs={fdivs} mods={mods} rands={rands}"
    )
    return len(src.splitlines()), floats, divs, fdivs, mods


def contract(word: str) -> str:
    if not word:
        return ""
    out = [word[0]]
    for ch in word[1:]:
        if ch != out[-1]:
            out.append(ch)
    return "".join(out)


def is_transient(t: str) -> bool:
    if not t:
        return False
    for i in range(len(t) - 1):
        if t[i] == t[i + 1]:
            return False
    return all(c in ("0", "1") for c in t)


def mk_transient(start_bit: int, delta: int) -> str:
    chars = []
    cur = start_bit
    for _ in range(delta + 1):
        chars.append("1" if cur else "0")
        cur ^= 1
    return "".join(chars)


def char_transient(t: str) -> str:
    assert is_transient(t) and len(t) >= 2
    if (len(t) & 1) == 0:
        return t[:2]
    return t[:3]


def eval_digraph_direct(f: list[int], x_vec: tuple[str, ...]) -> tuple[int, str, int]:
    """Direct DP on transient digraph D_f(x) from Definition 1 (L275-279) and Def. 3 (L377-381).

    Vertices are prefix tuples (p_1,...,p_n) with 1 <= len(p_i) <= len(x_i).
    Returns (max_delta_output, example_optimal_output_transient, cost_c_f).
    """
    n = len(x_vec)
    lens = tuple(len(t) for t in x_vec)
    # State is prefix lengths (l_1, ..., l_n), 1 <= l_i <= len(x_i).
    # Value at prefix l is f(x_1[l_1-1], ..., x_n[l_n-1]).
    init_state = (1,) * n
    init_val = 0
    for i in range(n):
        bit = 1 if x_vec[i][0] == "1" else 0
        init_val = (init_val << 1) | bit
    init_out = f[init_val]
    # Track (max_changes, witness_output_str) at each vertex
    dp: dict[tuple[int, ...], tuple[int, str]] = {init_state: (0, "1" if init_out else "0")}

    ranges = [range(1, l + 1) for l in lens]
    for state in itertools.product(*ranges):
        if state == init_state:
            continue
        omega = 0
        for i in range(n):
            bit = 1 if x_vec[i][state[i] - 1] == "1" else 0
            omega = (omega << 1) | bit
        f_cur = f[omega]
        best_c = -1
        best_s = ""
        for i in range(n):
            if state[i] > 1:
                prev = list(state)
                prev[i] -= 1
                p_tup = tuple(prev)
                pc, ps = dp[p_tup]
                p_last = 1 if ps[-1] == "1" else 0
                nc = pc + (1 if f_cur != p_last else 0)
                if nc > best_c:
                    best_c = nc
                    best_s = ps + ("1" if f_cur else "0") if f_cur != p_last else ps
        dp[state] = (best_c, best_s)

    max_delta, opt_out = dp[lens]
    assert is_transient(opt_out) and len(opt_out) - 1 == max_delta
    total_delta = sum(l - 1 for l in lens)
    cost = total_delta - max_delta
    return max_delta, opt_out, cost


def verify_walk_on_cube(f: list[int], walk: list[int], alpha: int, ms: tuple[int, ...]) -> int:
    n = len(ms)
    assert walk[0] == alpha
    counts = [0] * n
    dead = 0
    for idx in range(len(walk) - 1):
        u, v = walk[idx], walk[idx + 1]
        diff = u ^ v
        assert diff != 0 and (diff & (diff - 1)) == 0, "Not a cube edge"
        for d in range(n):
            if (diff >> (n - 1 - d)) & 1:
                counts[d] += 1
        if f[u] == f[v]:
            dead += 1
    assert tuple(counts) == ms, f"Counts {counts} != {ms}"
    return dead


def walk_dp_exact(f: list[int], n: int, alpha: int, ms: tuple[int, ...]) -> int:
    dp: dict[tuple[int, ...], int] = {(0,) * n: 0}
    ranges = [range(m + 1) for m in ms]
    for cur in itertools.product(*ranges):
        c = dp[cur]
        v = alpha
        for d in range(n):
            if cur[d] & 1:
                v ^= 1 << (n - 1 - d)
        fv = f[v]
        for d in range(n):
            if cur[d] < ms[d]:
                nxt = list(cur)
                nxt[d] += 1
                ntup = tuple(nxt)
                nv = v ^ (1 << (n - 1 - d))
                nc = c + (1 if fv == f[nv] else 0)
                if ntup not in dp or nc < dp[ntup]:
                    dp[ntup] = nc
    return dp[ms]


def tt_to_list(tt: int, size: int) -> list[int]:
    return [(tt >> x) & 1 for x in range(size)]


def suite_1_witnesses() -> None:
    # 1. Weight-3 witness f_* (0x0181): f(x) = 1 iff x in {0000, 0111, 1000}
    f_star = tt_to_list(0x0181, 16)
    assert sum(f_star) == 3
    for x in range(16):
        x1 = (x >> 3) & 1
        x2 = (x >> 2) & 1
        x3 = (x >> 1) & 1
        x4 = x & 1
        formula_val = ((1 ^ x2) & (1 ^ x3) & (1 ^ x4)) | ((1 ^ x1) & x2 & x3 & x4)
        assert f_star[x] == formula_val

    # Check non-degeneracy of f_star
    for d in range(4):
        assert any(f_star[x] != f_star[x ^ (1 << (3 - d))] for x in range(16))

    x_tilde = ("01", "01", "010", "010")
    x_long = ("0101", "01", "010", "010")
    assert tuple(char_transient(t) for t in x_long) == x_tilde

    d_tilde, out_tilde, c_tilde = eval_digraph_direct(f_star, x_tilde)
    d_long, out_long, c_long = eval_digraph_direct(f_star, x_long)
    assert d_tilde == 5 and out_tilde == "101010" and c_tilde == 1
    assert d_long == 5 and out_long == "101010" and c_long == 3
    assert c_tilde != c_long

    # Verify explicit walks from PROOF.md
    w_tilde = [0b0000, 0b0010, 0b0000, 0b0001, 0b0000, 0b1000, 0b1100]
    w_long = [0b0000, 0b0010, 0b0000, 0b0001, 0b0000, 0b1000, 0b0000, 0b1000, 0b1100]
    assert verify_walk_on_cube(f_star, w_tilde, 0b0000, (1, 1, 2, 2)) == 1
    assert verify_walk_on_cube(f_star, w_long, 0b0000, (3, 1, 2, 2)) == 3
    assert walk_dp_exact(f_star, 4, 0b0000, (1, 1, 2, 2)) == 1
    assert walk_dp_exact(f_star, 4, 0b0000, (3, 1, 2, 2)) == 3

    # 2. Cost-drop witness f_down (0x0189): f(x) = 1 iff x in {0000, 0011, 0111, 1000}
    f_down = tt_to_list(0x0189, 16)
    xd_tilde = ("010", "010", "01", "10")
    xd_long = ("010", "010", "01", "1010")
    assert tuple(char_transient(t) for t in xd_long) == xd_tilde
    _, _, cd_tilde = eval_digraph_direct(f_down, xd_tilde)
    _, _, cd_long = eval_digraph_direct(f_down, xd_long)
    assert cd_tilde == 2 and cd_long == 0
    wd_long = [0b0001, 0b0000, 0b0100, 0b0000, 0b0001, 0b0011, 0b1011, 0b0011, 0b0010]
    assert verify_walk_on_cube(f_down, wd_long, 0b0001, (2, 2, 1, 3)) == 0

    # 3. Prop 2 (prop:complete) equality counterexample f_P2 (0x01ad)
    f_p2 = tt_to_list(0x01AD, 16)
    xp_tilde = ("01", "01", "101", "01")
    xp_long = ("0101", "01", "101", "01")
    assert tuple(char_transient(t) for t in xp_long) == xp_tilde
    _, _, cp_tilde = eval_digraph_direct(f_p2, xp_tilde)
    _, _, cp_long = eval_digraph_direct(f_p2, xp_long)
    assert cp_tilde == 2 and cp_long == 0
    wp_complete = [0b0010, 0b0011, 0b0001, 0b0011, 0b0111, 0b1111]
    assert verify_walk_on_cube(f_p2, wp_complete, 0b0010, (1, 1, 2, 1)) == 2
    # Check completeness of wp_complete (live edges in coordinates 1..4)
    live_coords = 0
    for v in wp_complete:
        for d in range(4):
            if f_p2[v] != f_p2[v ^ (1 << (3 - d))]:
                live_coords |= 1 << (3 - d)
    assert live_coords == 0b1111
    wp_long = [0b0010, 0b1010, 0b1000, 0b1010, 0b0010, 0b0110, 0b0111, 0b1111]
    assert verify_walk_on_cube(f_p2, wp_long, 0b0010, (3, 1, 2, 1)) == 0

    # 4. Also verify 0x0199 witness
    f_199 = tt_to_list(0x0199, 16)
    _, _, c199_t = eval_digraph_direct(f_199, ("01", "01", "01", "01"))
    _, _, c199_l = eval_digraph_direct(f_199, ("01", "0101", "01", "01"))
    assert c199_t == 1 and c199_l == 3

    # 5. Verify 5-var Prop 3 witness from 1008.1666v1 L764: S_{2,3}(x1..x4) + x0 x1 x2 x3 x4
    f_5 = []
    for mask in range(32):
        w = (mask & 1) + ((mask >> 1) & 1) + ((mask >> 2) & 1) + ((mask >> 3) & 1)
        s23 = 1 if (w == 2 or w == 3) else 0
        p5 = 1 if mask == 31 else 0
        f_5.append(s23 | p5)
    assert walk_dp_exact(f_5, 5, 0, (1, 1, 1, 2, 2)) == 2
    assert walk_dp_exact(f_5, 5, 0, (3, 1, 1, 2, 2)) == 4

    print("[Suite 1] Direct digraph D_f(x) and explicit walk witnesses PASS")


def analyze_npn_convenience(
    f: list[int], n: int
) -> tuple[bool, bool, list[tuple[int, tuple[int, ...]]]]:
    """For n in {3, 4}, run exact (2^n * 2^n)-state 0-1 BFS lower bound and minimal
    completeness DP across all alpha in 2^n and tilde_m in {1,2}^n.
    Returns (all_minimal_have_complete_optimal_walk, all_min_prolong_lb_equal_char_cost, incomp_vecs).
    """
    nverts = 1 << n
    full_mask = nverts - 1
    live_mask = [0] * nverts
    for v in range(nverts):
        lm = 0
        for d in range(n):
            bit = 1 << (n - 1 - d)
            if f[v] != f[v ^ bit]:
                lm |= bit
        live_mask[v] = lm

    # Precompute transitions for 3^n minimal grid
    all_comp = True
    all_lb_match = True
    incomp_vecs: list[tuple[int, tuple[int, ...]]] = []
    inf = 999999

    # Build sparse-reachable DP over (m_0,...,m_{n-1}) in {0,1,2}^n
    for alpha in range(nverts):
        # 1. Automaton lower bound (0-1 BFS over (v, used_mask))
        tot_states = nverts * nverts
        dist = [inf] * tot_states
        start = alpha * nverts
        dist[start] = 0
        # Two-bucket deque using lists (no % needed)
        q0 = [start]
        q1: list[int] = []
        while q0 or q1:
            if not q0:
                q0 = q1
                q1 = []
            s = q0.pop()
            v = s >> n
            mask = s & full_mask
            d = dist[s]
            fv = f[v]
            for coord in range(n):
                bit = 1 << (n - 1 - coord)
                nv = v ^ bit
                ns = (nv << n) | (mask | bit)
                w = 1 if fv == f[nv] else 0
                nd = d + w
                if nd < dist[ns]:
                    dist[ns] = nd
                    if w == 0:
                        q0.append(ns)
                    else:
                        q1.append(ns)

        # 2. Sparse minimal completeness DP on {0,1,2}^n
        # State tuple -> dict {mask: min_cost}
        dp: dict[tuple[int, ...], dict[int, int]] = {(0,) * n: {live_mask[alpha]: 0}}
        ranges = [range(3)] * n
        for cur in itertools.product(*ranges):
            if cur not in dp:
                continue
            v = alpha
            for d in range(n):
                if cur[d] & 1:
                    v ^= 1 << (n - 1 - d)
            fv = f[v]
            cur_masks = dp[cur]
            for d in range(n):
                if cur[d] < 2:
                    nxt = list(cur)
                    nxt[d] += 1
                    ntup = tuple(nxt)
                    nv = v ^ (1 << (n - 1 - d))
                    w = 1 if fv == f[nv] else 0
                    nlm = live_mask[nv]
                    ndict = dp.setdefault(ntup, {})
                    for mask, c in cur_masks.items():
                        nc = c + w
                        nmask = mask | nlm
                        if nmask not in ndict or nc < ndict[nmask]:
                            ndict[nmask] = nc

        # Compare char_cost, complete_cost, and automaton lower bound across {1,2}^n
        for tm in range(nverts):
            ms = tuple(2 if ((tm >> (n - 1 - d)) & 1) else 1 for d in range(n))
            mdict = dp[ms]
            best_c = min(mdict.values())
            if full_mask not in mdict or mdict[full_mask] != best_c:
                all_comp = False
                incomp_vecs.append((alpha, ms))
            omega = alpha ^ (tm ^ full_mask)
            lb = dist[(omega << n) | full_mask]
            if lb < best_c:
                all_lb_match = False

    return all_comp, all_lb_match, incomp_vecs


def verify_0357_cover() -> None:
    """Verify the {1,3}^4 completeness cover for 0x0357 at alpha in {0, 15}."""
    f = tt_to_list(0x0357, 16)
    live_mask = [0] * 16
    for v in range(16):
        lm = 0
        for d in range(4):
            bit = 1 << (3 - d)
            if f[v] != f[v ^ bit]:
                lm |= bit
        live_mask[v] = lm

    for alpha in (0, 15):
        dp: dict[tuple[int, int, int, int], dict[int, int]] = {(0, 0, 0, 0): {live_mask[alpha]: 0}}
        for cur in itertools.product(range(4), range(4), range(4), range(4)):
            if cur not in dp:
                continue
            v = alpha
            for d in range(4):
                if cur[d] & 1:
                    v ^= 1 << (3 - d)
            fv = f[v]
            cur_masks = dp[cur]
            for d in range(4):
                if cur[d] < 3:
                    nxt = list(cur)
                    nxt[d] += 1
                    ntup = (nxt[0], nxt[1], nxt[2], nxt[3])
                    nv = v ^ (1 << (3 - d))
                    w = 1 if fv == f[nv] else 0
                    nlm = live_mask[nv]
                    ndict = dp.setdefault(ntup, {})
                    for mask, c in cur_masks.items():
                        nc = c + w
                        nmask = mask | nlm
                        if nmask not in ndict or nc < ndict[nmask]:
                            ndict[nmask] = nc
        assert min(dp[(1, 1, 1, 1)].values()) == 3
        for bumps in ((3, 1, 1, 1), (1, 3, 1, 1), (1, 1, 3, 1), (1, 1, 1, 3)):
            assert dp[bumps].get(15) == 3, f"0x0357 failed complete cover at alpha={alpha}, {bumps}"


def apply_npn(tt: int, n: int, perm: tuple[int, ...], in_neg: int, out_neg: int) -> int:
    nverts = 1 << n
    res = 0
    for y in range(nverts):
        x = 0
        for i in range(n):
            bit = ((y >> perm[i]) & 1) ^ ((in_neg >> i) & 1)
            x |= bit << i
        val = ((tt >> x) & 1) ^ out_neg
        res |= val << y
    return res


def depends_all(tt: int, n: int) -> bool:
    nverts = 1 << n
    for i in range(n):
        if not any(((tt >> x) & 1) != ((tt >> (x ^ (1 << i))) & 1) for x in range(nverts)):
            return False
    return True


def suite_2_full_4var_classification() -> None:
    perms = list(itertools.permutations(range(4)))
    seen = bytearray(65536)
    deg_classes = 0
    deg_funcs = 0
    nondeg_reps: list[tuple[int, int]] = []

    for tt in range(65536):
        if seen[tt]:
            continue
        orb = set()
        for p in perms:
            for in_n in range(16):
                for out_n in (0, 1):
                    g = apply_npn(tt, 4, p, in_n, out_n)
                    seen[g] = 1
                    orb.add(g)
        if depends_all(tt, 4):
            nondeg_reps.append((tt, len(orb)))
        else:
            deg_classes += 1
            deg_funcs += len(orb)

    assert deg_classes == 14 and deg_funcs == 942
    assert len(nondeg_reps) == 208
    assert deg_funcs + sum(sz for _, sz in nondeg_reps) == 65536

    # Explicit minimal inconvenient witnesses (all 16 NPN classes, max m_i = 3)
    inconv_witnesses: dict[int, tuple[int, tuple[int, int, int, int], int, int]] = {
        0x0181: (0x0, (3, 1, 2, 2), 1, 3),
        0x0189: (0x1, (2, 2, 1, 3), 2, 0),
        0x0199: (0x0, (1, 3, 1, 1), 1, 3),
        0x01AD: (0x2, (3, 1, 2, 1), 2, 0),
        0x01AF: (0x0, (1, 1, 3, 1), 1, 3),
        0x01BF: (0x1, (3, 1, 1, 2), 2, 0),
        0x0358: (0x0, (1, 3, 2, 2), 2, 0),
        0x035A: (0x2, (3, 1, 2, 2), 2, 0),
        0x035B: (0x1, (1, 3, 2, 1), 2, 0),
        0x035E: (0x3, (1, 3, 1, 2), 2, 0),
        0x035F: (0x0, (1, 1, 2, 3), 2, 4),
        0x03D9: (0x4, (3, 2, 1, 1), 2, 0),
        0x03DD: (0x2, (3, 1, 1, 2), 2, 0),
        0x06B6: (0x8, (2, 3, 1, 2), 2, 0),
        0x07B6: (0x9, (2, 3, 1, 1), 2, 0),
        0x1698: (0x5, (2, 2, 1, 3), 2, 0),
    }

    conv_proved = 0
    conv_funcs = 0
    inconv_proved = 0
    inconv_funcs = 0
    prop2_counterexamples = 0

    for tt, orb_sz in nondeg_reps:
        f = tt_to_list(tt, 16)
        all_comp, all_lb_match, incomp_vecs = analyze_npn_convenience(f, 4)
        if tt in inconv_witnesses:
            alpha, ms, exp_char, exp_long = inconv_witnesses[tt]
            char_ms = tuple(1 if (m & 1) else 2 for m in ms)
            c_ch = walk_dp_exact(f, 4, alpha, char_ms)
            c_lg = walk_dp_exact(f, 4, alpha, ms)
            assert c_ch == exp_char and c_lg == exp_long and c_ch != c_lg
            if all_comp:
                prop2_counterexamples += 1
            inconv_proved += 1
            inconv_funcs += orb_sz
        elif tt == 0x0357:
            assert (not all_comp) and all_lb_match
            assert set(incomp_vecs) == {(0, (1, 1, 1, 1)), (15, (1, 1, 1, 1))}
            verify_0357_cover()
            conv_proved += 1
            conv_funcs += orb_sz
        else:
            assert all_comp and all_lb_match, f"Class 0x{tt:04x} unclosed: comp={all_comp} lb={all_lb_match}"
            conv_proved += 1
            conv_funcs += orb_sz

    assert inconv_proved == 16 and inconv_funcs == 7424
    assert conv_proved == 192 and conv_funcs == 57170
    assert prop2_counterexamples == 11
    print(
        f"[Suite 2] All 65,536 4-var functions (222 NPN classes) classified: "
        f"deg=14({deg_funcs}), conv=192({conv_funcs}), inconv=16({inconv_funcs}), "
        f"prop2_refuters={prop2_counterexamples} PASS"
    )


def suite_3_3var_baseline() -> None:
    perms = list(itertools.permutations(range(3)))
    seen = bytearray(256)
    deg_c, nondeg_c = 0, 0
    deg_f, nondeg_f = 0, 0
    for tt in range(256):
        if seen[tt]:
            continue
        orb = set()
        for p in perms:
            for in_n in range(8):
                for out_n in (0, 1):
                    g = apply_npn(tt, 3, p, in_n, out_n)
                    seen[g] = 1
                    orb.add(g)
        if depends_all(tt, 3):
            f = tt_to_list(tt, 8)
            all_comp, all_lb_match, incomp_3 = analyze_npn_convenience(f, 3)
            assert all_comp and all_lb_match and len(incomp_3) == 0, f"3-var 0x{tt:02x} failed"
            nondeg_c += 1
            nondeg_f += len(orb)
        else:
            deg_c += 1
            deg_f += len(orb)
    assert deg_c == 4 and deg_f == 38
    assert nondeg_c == 10 and nondeg_f == 218
    print("[Suite 3] All 256 3-var functions (14 NPN classes, 218 non-deg) verified convenient PASS")


def main() -> None:
    t0 = time.monotonic_ns()
    lines, fl, dv, fd, md = ast_self_audit(__file__)
    print(f"[Suite 0] AST audit PASS (lines={lines}, floats={fl}, divs={dv}, floordivs={fd}, mods={md})")
    suite_1_witnesses()
    suite_2_full_4var_classification()
    suite_3_3var_baseline()
    elapsed_ms = (time.monotonic_ns() - t0) >> 20
    print(f"ALL VERIFICATION SUITES PASS: BRZOZOWSKI_1008_1666_TRANSIENT_4VAR_PASS (~{elapsed_ms} Mi-ns)")


if __name__ == "__main__":
    main()
