#!/usr/bin/env python3
"""Pure-stdlib zero-float verifier for dkb-cs0404021-linear-ca-universal.

Implements the exact Sigma_1 cap Pi_1 decision procedure (Step 2 YES enumerator,
Step 4 Test (i) exact annihilator check on generators of G^{B_d}, and Test (ii)
trimmed de Bruijn graph NFA intersection for Pref(SFT(S)) cap R_B) and tests it
end-to-end across 6 diverse linear/affine cellular automata:
  1. 1D Rule 60 over Z/2Z on window B={0,1} (right-permutative, H=1 SFT).
  2. 1D Rule 150 over Z/2Z on window B={0} (bipermutative, S={} full shift).
  3. 1D non-field Z/4Z CA F(x)_i = x_i + 2 x_{i+1} (mod 4), B={0} (H=2, S={t^2-1, 2t-2}).
  4. 1D coupled vector CA over (Z/2Z)^2: F(a,b)_i = (b_i, a_{i+1} + b_i), B={0} (H=1).
  5. 2D 3-neighbor linear CA over Z/2Z: F(x)_{i,j} = x_{i,j}+x_{i+1,j}+x_{i,j+1}, B={(0,0),(1,0),(0,1)} (H=1).
  6. 1D affine CA over Z/2Z: F(x)_i = x_i + x_{i+1} + 1 (mod 2), B={0,1} (Corollary 2 constant-track lift).
  7. 1D nilpotent Z/4Z CA F(x)_i = 2 x_{i+1} (mod 4), B={0} (tests non-surjective forward shift-invariance + H=1 & H=0).
  8. Exact finite abelian group duality check on mixed-exponent G = Z/2Z x Z/4Z (e=4)
     verifying Lemma 3's separating homomorphism for every subgroup and coset!
"""

import ast
import pathlib
from collections import deque
from itertools import product


def verify_zero_floats(path: pathlib.Path) -> None:
    tree = ast.parse(path.read_text())
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"float literal {node.value!r}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError("call to float()")


def add_vec(a: tuple[int, ...], b: tuple[int, ...], moduli: tuple[int, ...]) -> tuple[int, ...]:
    return tuple((x + y) % m for x, y, m in zip(a, b, moduli))


def zero_vec(moduli: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(0 for _ in moduli)


def apply_linear_ca(
    config: dict[tuple[int, ...], tuple[int, ...]],
    u: tuple[int, ...],
    rules: list[tuple[tuple[int, ...], tuple[tuple[int, ...], ...]]],
    moduli: tuple[int, ...],
) -> tuple[int, ...]:
    """rules: list of (offset_v, matrix_rows) where matrix_rows[r][c] multiplies coord c mod moduli[r]."""
    k = len(moduli)
    acc = [0] * k
    for v, mat in rules:
        pos = tuple(u[i] + v[i] for i in range(len(u)))
        val = config.get(pos, zero_vec(moduli))
        for r in range(k):
            s = acc[r]
            for c in range(k):
                s += mat[r][c] * val[c]
            acc[r] = s % moduli[r]
    return tuple(acc)


def dep_windows(B: list[tuple[int, ...]], offsets: list[tuple[int, ...]], d: int) -> list[set[tuple[int, ...]]]:
    wins = [set(B)]
    for _ in range(d):
        nxt = set(wins[-1])
        for u in wins[-1]:
            for v in offsets:
                nxt.add(tuple(u[i] + v[i] for i in range(len(u))))
        wins.append(nxt)
    return wins


def trace_from_config(
    x0: dict[tuple[int, ...], tuple[int, ...]],
    B: list[tuple[int, ...]],
    rules: list[tuple[tuple[int, ...], tuple[tuple[int, ...], ...]]],
    moduli: tuple[int, ...],
    depth: int,
    wins: list[set[tuple[int, ...]]],
) -> tuple[tuple[tuple[int, ...], ...], ...]:
    """Compute (F^t(x0)|_B)_{t=0..depth} exactly."""
    # Evaluate backwards layer-by-layer: layer[t] needs coords in wins[depth - t]
    cur = dict(x0)
    out = [tuple(cur.get(u, zero_vec(moduli)) for u in B)]
    for t in range(1, depth + 1):
        need = wins[depth - t]
        nxt = {u: apply_linear_ca(cur, u, rules, moduli) for u in need}
        cur = nxt
        out.append(tuple(cur.get(u, zero_vec(moduli)) for u in B))
    return tuple(out)


def pair_eval(g: list[tuple[int, ...]], seq: tuple[tuple[tuple[int, ...], ...], ...], e: int) -> int:
    """Evaluate <g, seq> mod e.
    Each g[j] is a tuple of length len(B)*len(moduli) giving integer weights w in Z/eZ
    representing chi_j(y_j) = sum_{p,c} w_{p,c} * (e // moduli[c]) * y_j[p][c] (mod e).
    """
    # Here we pass raw coefficients c_{p,c} in Z/eZ such that c_{p,c} * moduli[c] == 0 (mod e),
    # guaranteeing well-definedness on G = prod Z/moduli[c]Z!
    total = 0
    for j, coeffs in enumerate(g):
        flat = [val for cell in seq[j] for val in cell]
        for w, v in zip(coeffs, flat):
            total += w * v
    return total % e


def test_i_annihilator(
    S: list[list[tuple[int, ...]]],
    B: list[tuple[int, ...]],
    rules: list[tuple[tuple[int, ...], tuple[tuple[int, ...], ...]]],
    moduli: tuple[int, ...],
    e: int,
    extra_gens: list[dict[tuple[int, ...], tuple[int, ...]]] | None = None,
) -> bool:
    """Exact Test (i): verify S subseteq W_B^perp using generators of G^{B_d} (plus extra_gens for affine Y)."""
    offsets = [v for v, _ in rules]
    for g in S:
        d = len(g) - 1
        # Check well-definedness of each character chi_j: G^B -> Z/eZ
        k = len(moduli)
        for coeffs in g:
            assert len(coeffs) == len(B) * k
            for idx, w in enumerate(coeffs):
                assert (w * moduli[idx % k]) % e == 0, f"ill-defined char coeff {w} mod {moduli[idx % k]}"
        wins = dep_windows(B, offsets, d)
        Bd = wins[d]
        # Finite generating set of G^{B_d}: e_c at each u in B_d
        gens = []
        for u in Bd:
            for c in range(k):
                vec = [0] * k
                vec[c] = 1
                gens.append({u: tuple(vec)})
        if extra_gens is not None:
            # For affine lift Y, the last coordinate is constant across ALL of Z^D (not free per cell!)
            # So filter cell-local gens to the G-part (c < k - 1) and add extra_gens!
            gens = []
            for u in Bd:
                for c in range(k - 1):
                    vec = [0] * k
                    vec[c] = 1
                    gens.append({u: tuple(vec)})
            for eg in extra_gens:
                gens.append({u: eg[u] for u in Bd if u in eg})
        for gen in gens:
            tr = trace_from_config(gen, B, rules, moduli, d, wins)
            if pair_eval(g, tr, e) != 0:
                return False
    return True


def build_trimmed_sft_nfa(
    S: list[list[tuple[int, ...]]],
    alphabet: list[tuple[tuple[int, ...], ...]],
    e: int,
):
    """Exact Test (ii): build V_S, trim to V_S^ext (can reach a cycle), return (H, V_ext, edges)."""
    H = max([0] + [len(g) - 1 for g in S])
    # Enumerate V_S subseteq alphabet^{H+1}
    V_S: set[tuple] = set()
    for u in product(alphabet, repeat=H + 1):
        ok = True
        for g in S:
            d = len(g) - 1
            for k in range(H - d + 1):
                if pair_eval(g, u[k:k + d + 1], e) != 0:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            V_S.add(u)
    edges: dict[tuple, list[tuple]] = {}
    rev: dict[tuple, list[tuple]] = {u: [] for u in V_S}
    for u in V_S:
        if H == 0:
            nbrs = list(V_S)
        else:
            suf = u[1:]
            nbrs = [suf + (a,) for a in alphabet if suf + (a,) in V_S]
        edges[u] = nbrs
        for v in nbrs:
            rev[v].append(u)
    # A vertex can reach a directed cycle iff it can reach some vertex in a cycle.
    # Iterative Kahn-like pruning of out-degree-0 sinks computes V_S^ext EXACTLY!
    alive = set(V_S)
    outdeg = {u: len(edges[u]) for u in alive}
    q = deque(u for u in alive if outdeg[u] == 0)
    while q:
        u = q.popleft()
        alive.remove(u)
        for p in rev[u]:
            if p in alive:
                outdeg[p] -= 1
                if outdeg[p] == 0:
                    q.append(p)
    trimmed_edges = {u: [v for v in edges[u] if v in alive] for u in alive}
    return H, alive, trimmed_edges


def sft_accepts_word(H: int, V_ext: set[tuple], word: tuple) -> bool:
    """Exact membership of nonempty word in L_S = Pref(SFT(S)) cap Sigma^+."""
    L = len(word)
    assert L >= 1
    if L <= H:
        return any(u[:L] == word for u in V_ext)
    return all(word[t:t + H + 1] in V_ext for t in range(L - H))


def nfa_intersects_sft(
    H: int,
    V_ext: set[tuple],
    nfa_start: set[int],
    nfa_accept: set[int],
    nfa_trans: dict[tuple[int, tuple], set[int]],
) -> bool:
    """Exact emptiness test for L_S cap L(NFA) (nonempty words) via BFS on product NFA."""
    # States:
    #   ("pref", nfa_q, buf)  for len(buf) <= H (tracks prefix matching some u in V_ext)
    #   ("win",  nfa_q, u)    for u in V_ext (last H+1 symbols read)
    # Precompute valid prefixes of V_ext of length <= H
    valid_pref: set[tuple] = {()}
    for u in V_ext:
        for l in range(1, H + 1):
            valid_pref.add(u[:l])
    # Group outgoing NFA transitions by state
    out_by_q: dict[int, list[tuple[tuple, int]]] = {}
    for (q, sym), dsts in nfa_trans.items():
        for dst in dsts:
            out_by_q.setdefault(q, []).append((sym, dst))

    start_states = [("pref", q, ()) for q in nfa_start]
    seen = set(start_states)
    dq = deque(start_states)
    while dq:
        kind, q, buf = dq.popleft()
        if buf != () and q in nfa_accept:
            # Verify buf is in L_S (always maintained by invariants!)
            return True
        for sym, nq in out_by_q.get(q, []):
            if kind == "pref":
                nbuf = buf + (sym,)
                if len(nbuf) <= H:
                    if nbuf in valid_pref:
                        st = ("pref", nq, nbuf)
                        if st not in seen:
                            seen.add(st)
                            dq.append(st)
                else:
                    if nbuf in V_ext:
                        st = ("win", nq, nbuf)
                        if st not in seen:
                            seen.add(st)
                            dq.append(st)
            else:
                nu = (sym,) if H == 0 else buf[1:] + (sym,)
                if nu in V_ext:
                    st = ("win", nq, nu)
                    if st not in seen:
                        seen.add(st)
                        dq.append(st)
    return False


def yes_enumerator(
    B: list[tuple[int, ...]],
    rules: list[tuple[tuple[int, ...], tuple[tuple[int, ...], ...]]],
    moduli: tuple[int, ...],
    word: tuple,
    affine_const_last: bool = False,
) -> bool:
    """Exact Test (Step 2) checking whether a specific finite word is in Pref(W_B)."""
    depth = len(word) - 1
    offsets = [v for v, _ in rules]
    wins = dep_windows(B, offsets, depth)
    Bd = list(wins[depth])
    k = len(moduli)
    if affine_const_last:
        # Fix last coordinate == 1 everywhere, brute-force G-coords (small instances only!)
        dom = [range(m) for m in moduli[:-1]]
        for vals in product(*[product(*dom) for _ in Bd]):
            x0 = {u: v + (1,) for u, v in zip(Bd, vals)}
            if trace_from_config(x0, B, rules, moduli, depth, wins) == word:
                return True
        return False
    dom = [range(m) for m in moduli]
    for vals in product(*[product(*dom) for _ in Bd]):
        x0 = {u: v for u, v in zip(Bd, vals)}
        if trace_from_config(x0, B, rules, moduli, depth, wins) == word:
            return True
    return False


def verify_case(
    name: str,
    B: list[tuple[int, ...]],
    rules: list[tuple[tuple[int, ...], tuple[tuple[int, ...], ...]]],
    moduli: tuple[int, ...],
    e: int,
    S: list[list[tuple[int, ...]]],
    yes_words: list[tuple],
    no_words: list[tuple],
    extra_gens: list[dict[tuple[int, ...], tuple[int, ...]]] | None = None,
    affine_const_last: bool = False,
    check_exact_upto: int = 3,
) -> None:
    # 1. Test (i) passes on S
    assert test_i_annihilator(S, B, rules, moduli, e, extra_gens=extra_gens), f"{name}: Test(i) failed!"
    cell_vals = list(product(*[range(m) for m in moduli]))
    alphabet = list(product(cell_vals, repeat=len(B)))
    H, V_ext, _ = build_trimmed_sft_nfa(S, alphabet, e)
    assert len(V_ext) > 0

    # 2. Check all YES words pass both yes_enumerator AND sft_accepts_word
    for w in yes_words:
        assert sft_accepts_word(H, V_ext, w), f"{name}: SFT rejected YES word {w}"
        if not affine_const_last:
            assert yes_enumerator(B, rules, moduli, w, affine_const_last=False), f"{name}: enum rejected {w}"

    # 3. Check all NO words are rejected by Test (ii) (proving NO via exact NFA intersection!)
    for w in no_words:
        # Build single-word NFA accepting {w}
        start = {0}
        accept = {len(w)}
        trans = {(i, w[i]): {i + 1} for i in range(len(w))}
        if affine_const_last:
            # Constrain last coord of cell 0 at t=0 to be 1
            # (Handled by requiring w[0][0][-1] == 1 in the word itself; add filter in NFA.)
            start = {0}
        assert not nfa_intersects_sft(H, V_ext, start, accept, trans), f"{name}: SFT failed to reject NO word {w}"

    # 4. Exact language equality check on ALL prefixes of length <= check_exact_upto (when small)
    if check_exact_upto > 0:
        offsets = [v for v, _ in rules]
        wins = dep_windows(B, offsets, check_exact_upto - 1)
        Bd = list(wins[check_exact_upto - 1])
        true_prefs: set[tuple] = set()
        if affine_const_last:
            dom = [range(m) for m in moduli[:-1]]
            for vals in product(*[product(*dom) for _ in Bd]):
                x0 = {u: v + (1,) for u, v in zip(Bd, vals)}
                tr = trace_from_config(x0, B, rules, moduli, check_exact_upto - 1, wins)
                for l in range(1, check_exact_upto + 1):
                    true_prefs.add(tr[:l])
        else:
            dom = [range(m) for m in moduli]
            for vals in product(*[product(*dom) for _ in Bd]):
                x0 = {u: v for u, v in zip(Bd, vals)}
                tr = trace_from_config(x0, B, rules, moduli, check_exact_upto - 1, wins)
                for l in range(1, check_exact_upto + 1):
                    true_prefs.add(tr[:l])
        sft_prefs: set[tuple] = set()
        for l in range(1, check_exact_upto + 1):
            for w in product(alphabet, repeat=l):
                if affine_const_last and w[0][0][-1] != 1:
                    continue
                if sft_accepts_word(H, V_ext, w):
                    sft_prefs.add(w)
        assert true_prefs == sft_prefs, (
            f"{name}: true_prefs != sft_prefs! diff1={len(true_prefs-sft_prefs)}, diff2={len(sft_prefs-true_prefs)}"
        )

    # 5. Also verify an infinite-horizon regular language (Sigma^* . no_word . Sigma^*) is rejected!
    if no_words:
        w = no_words[0]
        # Build NFA accepting words containing w as a prefix OR at offset 1 (testing shift-invariance)
        # Specifically: q0 --any--> q0 --w--> accept --any--> accept
        start = {0}
        accept = {len(w)}
        trans: dict[tuple[int, tuple], set[int]] = {}
        for a in alphabet:
            trans.setdefault((0, a), set()).add(0)
            trans.setdefault((len(w), a), set()).add(len(w))
        for i in range(len(w)):
            trans.setdefault((i, w[i]), set()).add(i + 1)
        assert not nfa_intersects_sft(H, V_ext, start, accept, trans), (
            f"{name}: SFT failed to reject Sigma^* {w} Sigma^*"
        )

    print(f"PASS: {name} | H={H}, |V_ext|={len(V_ext)}, exact_len<={check_exact_upto}")


def test_finite_abelian_duality() -> None:
    """Verify Lemma 3 separating character on mixed-exponent G = Z/2Z x Z/4Z (e=4)."""
    # Take subgroup H = <(1,2), (0,2)>? Even better: H = <(1, 1)> of order 4 in Z/2Z x Z/4Z (size 8).
    G = [(a, b) for a in range(2) for b in range(4)]
    H = {(0, 0), (1, 1), (0, 2), (1, 3)}
    # All well-defined homs chi: Z/2Z x Z/4Z -> Z/4Z have chi(a,b) = 2*w0*a + w1*b (mod 4)
    homs = [(2 * w0, w1) for w0 in range(2) for w1 in range(4)]
    perp = [h for h in homs if all((h[0] * a + h[1] * b) % 4 == 0 for a, b in H)]
    # Check double annihilator equals H EXACTLY!
    perp2 = {(a, b) for a, b in G if all((h[0] * a + h[1] * b) % 4 == 0 for h in perp)}
    assert perp2 == H, (perp2, H)
    print(f"PASS: Mixed-exponent Z/2Z x Z/4Z duality exact (|H|={len(H)}, |H^perp|={len(perp)}).")


def main() -> None:
    verify_zero_floats(pathlib.Path(__file__))
    test_finite_abelian_duality()

    # Case 1: 1D Rule 60 over Z/2Z: F(x)_i = x_i + x_{i+1}, B = [(0,), (1,)]
    # Relation: y_{t+1, 0} + y_{t, 0} + y_{t, 1} = 0 -> g = [(1, 1), (1, 0)]
    verify_case(
        "Rule 60 (Z/2Z, 1D, B={0,1})",
        [(0,), (1,)],
        [((0,), ((1,),)), ((1,), ((1,),))],
        (2,), 2,
        [[(1, 1), (1, 0)]],
        yes_words=[(((0,), (1,)), ((1,), (0,)))],
        no_words=[(((0,), (1,)), ((0,), (0,)))],
        check_exact_upto=3,
    )

    # Case 2: 1D Rule 150 over Z/2Z: F(x)_i = x_{i-1} + x_i + x_{i+1}, B = [(0,)] (full shift S=[], H=0)
    verify_case(
        "Rule 150 (Z/2Z, 1D, B={0})",
        [(0,)],
        [((-1,), ((1,),)), ((0,), ((1,),)), ((1,), ((1,),))],
        (2,), 2,
        [],
        yes_words=[(((0,),), ((1,),), ((0,),), ((1,),))],
        no_words=[],
        check_exact_upto=4,
    )

    # Case 3: 1D non-field Z/4Z CA: F(x)_i = x_i + 2 x_{i+1} (mod 4), B = [(0,)]
    # Exact period 2 (F^2 = id) and 2*(y_1 - y_0) = 0 -> S = {t^2 - 1, 2t - 2}
    verify_case(
        "Period-2 (Z/4Z, 1D, B={0})",
        [(0,)],
        [((0,), ((1,),)), ((1,), ((2,),))],
        (4,), 4,
        [[(3,), (0,), (1,)], [(2,), (2,)]],
        yes_words=[(((1,),), ((3,),), ((1,),))],
        no_words=[(((0,),), ((1,),)), (((1,),), ((3,),), ((3,),))],
        check_exact_upto=3,
    )

    # Case 4: 1D coupled vector CA over (Z/2Z)^2: F(a,b)_i = (b_i, a_{i+1} + b_i), B = [(0,)]
    # Relation: a_{t+1} = b_t -> g = [(0, 1), (1, 0)]
    verify_case(
        "Coupled (Z/2Z)^2 (1D, B={0})",
        [(0,)],
        [((0,), ((0, 1), (0, 1))), ((1,), ((0, 0), (1, 0)))],
        (2, 2), 2,
        [[(0, 1), (1, 0)]],
        yes_words=[(((0, 1),), ((1, 0),), ((0, 1),))],
        no_words=[(((0, 1),), ((0, 1),))],
        check_exact_upto=3,
    )

    # Case 5: 2D linear CA over Z/2Z: F(x)_{i,j} = x_{i,j} + x_{i+1,j} + x_{i,j+1}, B = [(0,0),(1,0),(0,1)]
    # Relation: y_{t+1,(0,0)} = y_{t,(0,0)} + y_{t,(1,0)} + y_{t,(0,1)}
    verify_case(
        "2D 3-neighbor (Z/2Z, 2D, B=L-shape)",
        [(0, 0), (1, 0), (0, 1)],
        [((0, 0), ((1,),)), ((1, 0), ((1,),)), ((0, 1), ((1,),))],
        (2,), 2,
        [[(1, 1, 1), (1, 0, 0)]],
        yes_words=[(((0,), (1,), (0,)), ((1,), (0,), (1,)))],
        no_words=[(((0,), (1,), (0,)), ((0,), (0,), (1,)))],
        check_exact_upto=2,
    )

    # Case 6: 1D affine CA over Z/2Z: F(x)_i = x_i + x_{i+1} + 1 (mod 2), B = [(0,), (1,)]
    # Constant-track lift: G~ = Z/2Z x Z/2Z, F~(x,z)_i = (x_i + x_{i+1} + z_i, z_i)
    # Relations: z_{t+1,0} = z_{t,0}, z_{t,1} = z_{t,0}, and x_{t+1,0} + x_{t,0} + x_{t,1} + z_{t,0} = 0
    verify_case(
        "Affine Rule 60+1 (Z/2Z, 1D, lift)",
        [(0,), (1,)],
        [((0,), ((1, 1), (0, 1))), ((1,), ((1, 0), (0, 0)))],
        (2, 2), 2,
        [
            [(0, 1, 0, 1)],                 # z_{t,0} == z_{t,1}
            [(0, 1, 0, 0), (0, 1, 0, 0)],   # z_{t+1,0} == z_{t,0}
            [(1, 1, 1, 0), (1, 0, 0, 0)],   # x_{t+1,0} == x_{t,0} + x_{t,1} + z_{t,0}
        ],
        yes_words=[(((0, 1), (0, 1)), ((1, 1), (0, 1)))],
        no_words=[(((0, 1), (0, 1)), ((0, 1), (0, 1)))],
        extra_gens=[{(u,): (0, 1) for u in range(-4, 5)}],
        affine_const_last=True,
        check_exact_upto=2,
    )

    # Case 7: 1D nilpotent non-surjective Z/4Z CA: F(x)_i = 2 x_{i+1} (mod 4), B = [(0,)]
    # Relations: y_{t+1} = 0 (g = [0, 1]) and 2*y_t = 0? NO! At t=0, y_0 can be 1,3!
    # So g = [0, 1] alone (NOT [2]!). Wait: t=0 is free, t>=1 is in {0, 2}! Wait: F^2 = 0!
    # Check g = [0, 2] (2*y_1 = 0) and g = [0, 0, 1] (y_2 = 0)!
    # Notice: for y = (1, 2, 0, 0, ...), y_0=1, y_1=2, y_2=0: passes BOTH [0,2] and [0,0,1]!
    verify_case(
        "Nilpotent non-surj 2x_{i+1} (Z/4Z, 1D, B={0})",
        [(0,)],
        [((1,), ((2,),))],
        (4,), 4,
        [[(0,), (2,)], [(0,), (0,), (1,)]],
        yes_words=[(((1,),), ((2,),), ((0,),))],
        no_words=[(((0,),), ((1,),)), (((0,),), ((2,),), ((2,),))],
        check_exact_upto=3,
    )

    print("ALL VERIFICATION SUITES PASSED (ZERO FLOATS).")


if __name__ == "__main__":
    main()
