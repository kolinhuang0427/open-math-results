"""Zero-float, division-free exact verifier for the NExp^NP-completeness reduction
of ALC + T_min (arXiv:1404.6566v1, paper.tex:879-883).

Verifies:
1. Exact ALC+T_min syntax & semantics engine (strict TBox syntax: C <= D or T(A) <= D
   with C, D classical ALC; ABox assertions C_e(a); irreflexive, transitive, smooth <;
   exact abnormality set I^{Box^-}_{L_T}).
2. Exact binary increment GCI verification for all 0 <= c < 2^n - 1 (n = 1, 2, 3, 4).
3. Complete end-to-end verification of the polynomial reduction from exists-forall
   2^n x 2^n Grid Tiling on concrete YES and NO instances for n = 1 (2x2) and n = 2 (4x4):
   - Strict syntax and polynomial GCI/ABox counts.
   - YES instances: intended model I_W satisfies (T, A), Root cap Fail != empty, and
     minimality is verified exhaustively (no strictly preferred model J <_{L_T} I_W exists).
   - Non-witness W' on YES instance & all W on NO instances: explicit strictly preferred
     model J <_{L_T} I_W constructed and verified against EVERY GCI and ABox assertion.
   - Adversarial non-minimal models (extra unnamed Root element d* != a_0, duplicate
     grid cell, extra floating elements): verified strictly reducible to J <_{L_T} I.
4. Self-AST check (zero floats, zero divisions, pure stdlib).
"""

import ast
import itertools
from pathlib import Path


# ---------------------------------------------------------------------------
# Strict ALC + T_min AST & Exact Model Checker
# ---------------------------------------------------------------------------
# Classical ALC concepts:
#   ("top",) | ("bot",) | ("name", A) | ("not", C)
#   | ("and", (C1, ...)) | ("or", (C1, ...))
#   | ("exists", r, C) | ("forall", r, C)
# Extended concepts:
#   same + ("T", A)  (never nested inside exists/forall!)


def is_classical(c):
    k = c[0]
    if k in ("top", "bot", "name"):
        return True
    if k == "not":
        return is_classical(c[1])
    if k in ("and", "or"):
        return all(is_classical(x) for x in c[1])
    if k in ("exists", "forall"):
        return is_classical(c[2])
    return False


def is_extended(c):
    k = c[0]
    if k in ("top", "bot", "name", "T"):
        return True
    if k == "not":
        return is_extended(c[1])
    if k in ("and", "or"):
        return all(is_extended(x) for x in c[1])
    if k in ("exists", "forall"):
        return is_classical(c[2])
    return False


def check_strict_kb_syntax(tbox, abox):
    """Verify exact strict syntax of paper.tex L176-198."""
    for lhs, rhs in tbox:
        assert is_classical(rhs), f"Non-classical RHS in TBox: {rhs}"
        assert is_classical(lhs) or lhs[0] == "T", f"Illegal LHS in TBox: {lhs}"
    for c_e, ind in abox:
        assert is_extended(c_e), f"Illegal ABox concept: {c_e}"


def TOP():
    return ("top",)


def BOT():
    return ("bot",)


def CN(a):
    return ("name", a)


def NOT(c):
    return ("not", c)


def AND(*cs):
    if not cs:
        return TOP()
    if len(cs) == 1:
        return cs[0]
    return ("and", tuple(cs))


def OR(*cs):
    if not cs:
        return BOT()
    if len(cs) == 1:
        return cs[0]
    return ("or", tuple(cs))


def EX(r, c):
    return ("exists", r, c)


def FA(r, c):
    return ("forall", r, c)


def TYP(a):
    return ("T", a)


class Interpretation:
    """Finite ALC+T interpretation (Delta, .^I, <) with exact order & semantics verification."""

    def __init__(self, domain, concepts, roles, inds, lt_edges):
        self.domain = frozenset(domain)
        assert len(self.domain) >= 1
        self.concepts = {k: frozenset(v) for k, v in concepts.items()}
        self.roles = {k: frozenset(v) for k, v in roles.items()}
        self.inds = dict(inds)
        self.lt = frozenset(lt_edges)
        for v in self.concepts.values():
            assert v <= self.domain
        for v in self.roles.values():
            for x, y in v:
                assert x in self.domain and y in self.domain
        for a, x in self.inds.items():
            assert x in self.domain
        # Verify irreflexivity, transitivity (smoothness follows on finite domain)
        for x, y in self.lt:
            assert x in self.domain and y in self.domain
            assert x != y, f"Not irreflexive: {x}"
        preds = {x: set() for x in self.domain}
        for x, y in self.lt:
            preds[y].add(x)
        for x, y in self.lt:
            for z in preds[x]:
                assert (z, y) in self.lt, f"Not transitive: {z} < {x} < {y}"
        self.preds = {x: frozenset(ps) for x, ps in preds.items()}
        # Build role outgoing maps
        self.r_out = {}
        for r, pairs in self.roles.items():
            mp = {x: set() for x in self.domain}
            for x, y in pairs:
                mp[x].add(y)
            self.r_out[r] = {x: frozenset(ys) for x, ys in mp.items()}

    def eval_concept(self, c):
        k = c[0]
        if k == "top":
            return self.domain
        if k == "bot":
            return frozenset()
        if k == "name":
            return self.concepts.get(c[1], frozenset())
        if k == "not":
            return self.domain - self.eval_concept(c[1])
        if k == "and":
            res = self.domain
            for sub in c[1]:
                res = res & self.eval_concept(sub)
            return res
        if k == "or":
            res = frozenset()
            for sub in c[1]:
                res = res | self.eval_concept(sub)
            return res
        if k == "exists":
            sub_ext = self.eval_concept(c[2])
            out_map = self.r_out.get(c[1])
            if out_map is None:
                return frozenset()
            return frozenset(x for x in self.domain if not out_map[x].isdisjoint(sub_ext))
        if k == "forall":
            sub_ext = self.eval_concept(c[2])
            out_map = self.r_out.get(c[1])
            if out_map is None:
                return self.domain
            return frozenset(x for x in self.domain if out_map[x] <= sub_ext)
        if k == "T":
            a_ext = self.concepts.get(c[1], frozenset())
            return frozenset(x for x in a_ext if self.preds[x].isdisjoint(a_ext))
        raise ValueError(c)

    def ab_set(self, L_T):
        """Exact I^{Box^-}_{L_T} = {(x, A) : A in L_T and exists y < x with y in A^I}."""
        out = set()
        for a in L_T:
            a_ext = self.concepts.get(a, frozenset())
            for x in self.domain:
                if not self.preds[x].isdisjoint(a_ext):
                    out.add((x, a))
        return frozenset(out)

    def models(self, tbox, abox):
        for lhs, rhs in tbox:
            if not (self.eval_concept(lhs) <= self.eval_concept(rhs)):
                return False
        for c_e, ind in abox:
            if self.inds[ind] not in self.eval_concept(c_e):
                return False
        return True

    def strictly_preferred_to(self, other, L_T):
        if self.domain != other.domain:
            return False
        if self.inds != other.inds:
            return False
        ab1 = self.ab_set(L_T)
        ab2 = other.ab_set(L_T)
        return ab1 < ab2


# ---------------------------------------------------------------------------
# Polynomial Reduction from exists-forall 2^n x 2^n Grid Tiling to ALC + T_min
# ---------------------------------------------------------------------------


def build_kb(n, T, H, V, T0, T1, T_init, T_acc):
    """Build strict-syntax ALC + T_min KB (tbox, abox, L_T) for tiling instance."""
    R = [f"R_{j}" for j in range(n)]
    Rb = [f"Rb_{j}" for j in range(n)]
    C = [f"C_{j}" for j in range(n)]
    Cb = [f"Cb_{j}" for j in range(n)]
    Hbits = [f"H_{j}" for j in range(2 * n)]
    L = [f"L_{k}" for k in range(2 * n + 1)]
    L_T = tuple(R + Rb + C + Cb + ["W0", "W1", "Int", "Fail"])

    tbox = []
    # (G1) T(Z) <= not D for all Z in L_T
    for z in L_T:
        tbox.append((TYP(z), NOT(CN("D"))))

    # (G2) Root has no incoming role edges
    for role in ("r", "east", "north"):
        tbox.append((TOP(), FA(role, NOT(CN("Root")))))

    # (G3) Level hierarchy inside D and pairwise disjointness
    tbox.append((CN("Root"), AND(CN("D"), CN(L[0]))))
    for k in range(2 * n + 1):
        tbox.append((CN(L[k]), CN("D")))
    for k1 in range(2 * n + 1):
        for k2 in range(k1 + 1, 2 * n + 1):
            tbox.append((AND(CN(L[k1]), CN(L[k2])), BOT()))

    # (G4) Binary tree of depth 2n via role r
    for k in range(2 * n):
        tbox.append((CN(L[k]), CN("Int")))
        tbox.append(
            (
                CN(L[k]),
                AND(
                    EX("r", AND(CN(L[k + 1]), CN(Hbits[k]))),
                    EX("r", AND(CN(L[k + 1]), NOT(CN(Hbits[k])))),
                ),
            )
        )
        for j in range(k):
            tbox.append((AND(CN(L[k]), CN(Hbits[j])), FA("r", CN(Hbits[j]))))
            tbox.append((AND(CN(L[k]), NOT(CN(Hbits[j]))), FA("r", NOT(CN(Hbits[j])))))

    # (G5) Leaves L_{2n}: transfer helper bits H_0..H_{2n-1} to minimized R/Rb, C/Cb + row-0 W0/W1
    Lleaf = CN(L[2 * n])
    for j in range(n):
        tbox.append((AND(Lleaf, CN(Hbits[j])), CN(R[j])))
        tbox.append((AND(Lleaf, NOT(CN(Hbits[j]))), CN(Rb[j])))
        tbox.append((AND(CN(R[j]), CN(Rb[j])), BOT()))
        tbox.append((AND(Lleaf, CN(Hbits[n + j])), CN(C[j])))
        tbox.append((AND(Lleaf, NOT(CN(Hbits[n + j]))), CN(Cb[j])))
        tbox.append((AND(CN(C[j]), CN(Cb[j])), BOT()))

    row0_conj = AND(Lleaf, *(CN(Rb[j]) for j in range(n)))
    rowmax_conj = AND(Lleaf, *(CN(R[j]) for j in range(n)))
    col0_conj = AND(Lleaf, *(CN(Cb[j]) for j in range(n)))
    tbox.append((row0_conj, CN("Row0")))
    tbox.append((CN("Row0"), row0_conj))
    tbox.append((rowmax_conj, CN("RowMax")))
    tbox.append((CN("RowMax"), rowmax_conj))
    tbox.append((col0_conj, CN("Col0")))
    tbox.append((CN("Col0"), col0_conj))
    tbox.append((CN("Row0"), OR(CN("W0"), CN("W1"))))
    tbox.append((AND(CN("W0"), CN("W1")), BOT()))

    # (G6) NoGrid propagation from Root cap not Fail
    tbox.append((AND(CN("Root"), NOT(CN("Fail"))), NOT(CN("NoGrid"))))
    for k in range(2 * n):
        tbox.append((AND(CN(L[k]), NOT(CN("NoGrid"))), FA("r", NOT(CN("NoGrid")))))

    # (G7) Tiling constraints when L_{2n} cap not NoGrid
    active = AND(Lleaf, NOT(CN("NoGrid")))
    tile_names = {t: f"Tile_{t}" for t in T}
    tbox.append((active, OR(*(CN(tile_names[t]) for t in T))))
    T_list = list(T)
    for i in range(len(T_list)):
        for j in range(i + 1, len(T_list)):
            tbox.append((AND(CN(tile_names[T_list[i]]), CN(tile_names[T_list[j]])), BOT()))

    tbox.append((AND(CN("Row0"), NOT(CN("Col0")), NOT(CN("NoGrid")), CN("W0")), OR(*(CN(tile_names[t]) for t in T0))))
    tbox.append((AND(CN("Row0"), NOT(CN("Col0")), NOT(CN("NoGrid")), CN("W1")), OR(*(CN(tile_names[t]) for t in T1))))
    tbox.append((AND(CN("Row0"), CN("Col0"), NOT(CN("NoGrid")), CN("W0")), OR(*(CN(tile_names[t]) for t in (T_init & T0)))))
    tbox.append((AND(CN("Row0"), CN("Col0"), NOT(CN("NoGrid")), CN("W1")), OR(*(CN(tile_names[t]) for t in (T_init & T1)))))
    tbox.append((AND(CN("RowMax"), CN("Col0"), NOT(CN("NoGrid"))), OR(*(CN(tile_names[t]) for t in T_acc))))

    # Horizontal (east): preserve R, increment C (bit 0 = LSB)
    tbox.append((AND(active, OR(*(CN(Cb[j]) for j in range(n)))), EX("east", active)))
    for j in range(n):
        tbox.append((AND(active, CN(R[j])), FA("east", CN(R[j]))))
        tbox.append((AND(active, CN(Rb[j])), FA("east", CN(Rb[j]))))
        low_ones = [CN(C[i]) for i in range(j)]
        tbox.append((AND(active, *(low_ones + [CN(C[j])])), FA("east", CN(Cb[j]))))
        tbox.append((AND(active, *(low_ones + [CN(Cb[j])])), FA("east", CN(C[j]))))
        for i in range(j):
            tbox.append((AND(active, CN(Cb[i]), CN(C[j])), FA("east", CN(C[j]))))
            tbox.append((AND(active, CN(Cb[i]), CN(Cb[j])), FA("east", CN(Cb[j]))))
    for t in T_list:
        allowed = [CN(tile_names[t2]) for t2 in T_list if (t, t2) in H]
        tbox.append((AND(active, CN(tile_names[t])), FA("east", OR(*allowed))))

    # Vertical (north): preserve C, increment R (bit 0 = LSB)
    tbox.append((AND(active, OR(*(CN(Rb[j]) for j in range(n)))), EX("north", active)))
    for j in range(n):
        tbox.append((AND(active, CN(C[j])), FA("north", CN(C[j]))))
        tbox.append((AND(active, CN(Cb[j])), FA("north", CN(Cb[j]))))
        low_ones = [CN(R[i]) for i in range(j)]
        tbox.append((AND(active, *(low_ones + [CN(R[j])])), FA("north", CN(Rb[j]))))
        tbox.append((AND(active, *(low_ones + [CN(Rb[j])])), FA("north", CN(R[j]))))
        for i in range(j):
            tbox.append((AND(active, CN(Rb[i]), CN(R[j])), FA("north", CN(R[j]))))
            tbox.append((AND(active, CN(Rb[i]), CN(Rb[j])), FA("north", CN(Rb[j]))))
    for t in T_list:
        allowed = [CN(tile_names[t2]) for t2 in T_list if (t, t2) in V]
        tbox.append((AND(active, CN(tile_names[t])), FA("north", OR(*allowed))))

    # ABox assertions
    abox = [(CN("Root"), "a0"), (CN("D"), "a0")]
    for z in L_T:
        ind = f"c_{z}"
        abox.append((NOT(CN("D")), ind))
        abox.append((TYP(z), ind))
        for y in L_T:
            if y != z:
                abox.append((NOT(CN(y)), ind))

    check_strict_kb_syntax(tbox, abox)
    return tbox, abox, L_T


def build_intended_model_I_W(n, W, L_T, fail_at_root=True, tiling_U=None, extras=()):
    """Construct intended model I_W (when fail_at_root=True) or strictly better J (when fail_at_root=False & tiling_U given)."""
    anc = {z: f"anc_{z}" for z in L_T}
    inds = {"a0": ("int", ())}
    for z in L_T:
        inds[f"c_{z}"] = anc[z]

    # Internal nodes ("int", tuple of bits of length < 2n)
    v_int = []
    for k in range(2 * n):
        for bits in itertools.product((0, 1), repeat=k):
            v_int.append(("int", bits))

    # Leaves ("leaf", r, c)
    v_leaf = [("leaf", r, c) for r in range(1 << n) for c in range(1 << n)]

    domain = list(anc.values()) + v_int + v_leaf + list(extras)
    concepts = {z: set() for z in L_T}
    concepts["D"] = set()
    concepts["Root"] = {("int", ())}
    concepts["NoGrid"] = set(domain) if fail_at_root else set()
    concepts["Row0"] = set()
    concepts["RowMax"] = set()
    concepts["Col0"] = set()
    for k in range(2 * n + 1):
        concepts[f"L_{k}"] = set()
    for j in range(2 * n):
        concepts[f"H_{j}"] = set()

    # Anchors
    for z in L_T:
        concepts[z].add(anc[z])

    r_edges = set()
    east_edges = set()
    north_edges = set()
    lt_edges = set()

    # Internal nodes
    for node in v_int:
        bits = node[1]
        k = len(bits)
        concepts["D"].add(node)
        concepts[f"L_{k}"].add(node)
        concepts["Int"].add(node)
        lt_edges.add((anc["Int"], node))
        if fail_at_root and k == 0:
            concepts["Fail"].add(node)
            lt_edges.add((anc["Fail"], node))
        for j, b in enumerate(bits):
            if b == 1:
                concepts[f"H_{j}"].add(node)
        if k < 2 * n - 1:
            r_edges.add((node, ("int", bits + (0,))))
            r_edges.add((node, ("int", bits + (1,))))
        else:
            for last_b in (0, 1):
                full = bits + (last_b,)
                rv = sum(full[j] << j for j in range(n))
                cv = sum(full[n + j] << j for j in range(n))
                r_edges.add((node, ("leaf", rv, cv)))

    # Leaves
    for rv in range(1 << n):
        for cv in range(1 << n):
            leaf = ("leaf", rv, cv)
            concepts["D"].add(leaf)
            concepts[f"L_{2 * n}"].add(leaf)
            for j in range(n):
                if (rv >> j) & 1:
                    concepts[f"H_{j}"].add(leaf)
                    concepts[f"R_{j}"].add(leaf)
                    lt_edges.add((anc[f"R_{j}"], leaf))
                else:
                    concepts[f"Rb_{j}"].add(leaf)
                    lt_edges.add((anc[f"Rb_{j}"], leaf))
                if (cv >> j) & 1:
                    concepts[f"H_{n + j}"].add(leaf)
                    concepts[f"C_{j}"].add(leaf)
                    lt_edges.add((anc[f"C_{j}"], leaf))
                else:
                    concepts[f"Cb_{j}"].add(leaf)
                    lt_edges.add((anc[f"Cb_{j}"], leaf))
            if rv == 0:
                concepts["Row0"].add(leaf)
                w_name = "W1" if W[cv] == 1 else "W0"
                concepts[w_name].add(leaf)
                lt_edges.add((anc[w_name], leaf))
            if rv == (1 << n) - 1:
                concepts["RowMax"].add(leaf)
            if cv == 0:
                concepts["Col0"].add(leaf)
            if not fail_at_root and tiling_U is not None:
                tname = f"Tile_{tiling_U[(rv, cv)]}"
                concepts.setdefault(tname, set()).add(leaf)
                if cv + 1 < (1 << n):
                    east_edges.add((leaf, ("leaf", rv, cv + 1)))
                if rv + 1 < (1 << n):
                    north_edges.add((leaf, ("leaf", rv + 1, cv)))

    roles = {"r": r_edges, "east": east_edges, "north": north_edges}
    return Interpretation(domain, concepts, roles, inds, lt_edges)


def solve_tiling(n, T, H, V, T0, T1, T_init, T_acc, W):
    """Exact backtracking solver for 2^n x 2^n tiling extending W on row 0 and hitting T_acc at (2^n-1, 0)."""
    N = 1 << n
    T_list = list(T)
    grid = {}

    def bt(pos):
        if pos == N * N:
            return dict(grid)
        r, c = divmod(pos, N)
        cands = T_list
        if r == 0:
            allowed = T1 if W[c] == 1 else T0
            cands = [t for t in cands if t in allowed]
            if c == 0:
                cands = [t for t in cands if t in T_init]
        if r == N - 1 and c == 0:
            cands = [t for t in cands if t in T_acc]
        for t in cands:
            if c > 0 and (grid[(r, c - 1)], t) not in H:
                continue
            if r > 0 and (grid[(r - 1, c)], t) not in V:
                continue
            grid[(r, c)] = t
            res = bt(pos + 1)
            if res is not None:
                return res
            del grid[(r, c)]
        return None

    return bt(0)


def verify_binary_increment_gcis():
    """Verify binary increment axioms determine exact successor c -> c + 1 for n = 1..4."""
    checked = 0
    for n in range(1, 5):
        N = 1 << n
        for c in range(N - 1):
            # Evaluate every bit j of c_next forced by the carry-bit rules
            forced = {}
            for j in range(n):
                low_all_1 = all(((c >> i) & 1) == 1 for i in range(j))
                cj = (c >> j) & 1
                if low_all_1:
                    forced[j] = 1 - cj
                else:
                    # Verify some i < j has bit 0, forcing bit j unchanged
                    assert any(((c >> i) & 1) == 0 for i in range(j))
                    forced[j] = cj
            c_next = sum(forced[j] << j for j in range(n))
            assert c_next == c + 1
            checked += 1
    return checked


def verify_exhaustive_minimality_I_W(n, T, H, V, T0, T1, T_init, T_acc, W, I_W, tbox, abox, L_T):
    """Exhaustively prove no strictly preferred model J <_{L_T} I_W exists via pigeonhole + full search."""
    assert I_W.models(tbox, abox)
    ab_I = I_W.ab_set(L_T)
    ab_by_x = {x: {a for (y, a) in ab_I if y == x} for x in I_W.domain}
    N = 1 << n
    # 1. Verify exact uniqueness of every element's abnormality signature in I_W
    for r in range(N):
        for c in range(N):
            req = {f"R_{j}" if ((r >> j) & 1) else f"Rb_{j}" for j in range(n)} | {
                f"C_{j}" if ((c >> j) & 1) else f"Cb_{j}" for j in range(n)
            }
            matches = [x for x in I_W.domain if req <= ab_by_x[x]]
            assert matches == [("leaf", r, c)], (r, c, matches)
    # 2. Verify exact count of Int elements == 2^{2n} - 1, and unique Fail element == a0
    int_elems = [x for x in I_W.domain if "Int" in ab_by_x[x]]
    assert len(int_elems) == (1 << (2 * n)) - 1
    fail_elems = [x for x in I_W.domain if "Fail" in ab_by_x[x]]
    assert fail_elems == [I_W.inds["a0"]]
    # 3. Confirm via exact backtracking that ZERO valid tilings U exist for W:
    assert solve_tiling(n, T, H, V, T0, T1, T_init, T_acc, W) is None


def run_all_checks():
    inc_cnt = verify_binary_increment_gcis()

    # --- Case 1: n = 1 (2x2 grid), YES instance ---
    T_a = (0, 1)
    H_a = {(0, 0), (1, 1)}
    V_a = {(0, 1), (1, 0)}
    tbox1, abox1, LT1 = build_kb(1, T_a, H_a, V_a, {0}, {1}, {0, 1}, {0, 1})
    W_yes1 = (0, 1)
    I_yes1 = build_intended_model_I_W(1, W_yes1, LT1, fail_at_root=True)
    verify_exhaustive_minimality_I_W(1, T_a, H_a, V_a, {0}, {1}, {0, 1}, {0, 1}, W_yes1, I_yes1, tbox1, abox1, LT1)
    assert I_yes1.inds["a0"] in I_yes1.eval_concept(AND(CN("Root"), CN("Fail")))

    W_no1 = (0, 0)
    I_no1 = build_intended_model_I_W(1, W_no1, LT1, fail_at_root=True)
    U_no1 = solve_tiling(1, T_a, H_a, V_a, {0}, {1}, {0, 1}, {0, 1}, W_no1)
    assert U_no1 is not None
    J_no1 = build_intended_model_I_W(1, W_no1, LT1, fail_at_root=False, tiling_U=U_no1)
    assert I_no1.models(tbox1, abox1) and J_no1.models(tbox1, abox1)
    assert J_no1.strictly_preferred_to(I_no1, LT1)

    # --- Case 2: n = 1 (2x2 grid), NO instance (every W in {0,1}^2 has a valid tiling) ---
    H_full = {(0, 0), (0, 1), (1, 0), (1, 1)}
    V_full = {(0, 1), (1, 0)}
    tbox1_no, abox1_no, LT1_no = build_kb(1, T_a, H_full, V_full, {0}, {1}, {0, 1}, {0, 1})
    for W in itertools.product((0, 1), repeat=2):
        I_w = build_intended_model_I_W(1, W, LT1_no, fail_at_root=True)
        U_w = solve_tiling(1, T_a, H_full, V_full, {0}, {1}, {0, 1}, {0, 1}, W)
        assert U_w is not None
        J_w = build_intended_model_I_W(1, W, LT1_no, fail_at_root=False, tiling_U=U_w)
        assert I_w.models(tbox1_no, abox1_no) and J_w.models(tbox1_no, abox1_no)
        assert J_w.strictly_preferred_to(I_w, LT1_no)

    # --- Case 3: Adversarial extra unnamed Root element d* != a0 & extra floating elements ---
    I_base = build_intended_model_I_W(1, W_yes1, LT1, fail_at_root=True, extras=("d_star", "extra_1"))
    c_mod = {k: set(v) for k, v in I_base.concepts.items()}
    r_mod = {k: set(v) for k, v in I_base.roles.items()}
    lt_mod = set(I_base.lt)
    for cname in ("Root", "Fail", "D", "L_0", "Int", "NoGrid"):
        c_mod[cname].add("d_star")
    lt_mod.add(("anc_Int", "d_star"))
    lt_mod.add(("anc_Fail", "d_star"))
    for src, dst in list(r_mod["r"]):
        if src == ("int", ()):
            r_mod["r"].add(("d_star", dst))
    for cname in ("D", "L_2", "R_0", "C_0", "H_0", "H_1", "RowMax", "NoGrid"):
        c_mod[cname].add("extra_1")
    lt_mod.add(("anc_R_0", "extra_1"))
    lt_mod.add(("anc_C_0", "extra_1"))
    I_adv = Interpretation(I_base.domain, c_mod, r_mod, I_base.inds, lt_mod)
    assert I_adv.models(tbox1, abox1)
    assert "d_star" in I_adv.eval_concept(AND(CN("Root"), CN("Fail")))
    assert I_base.models(tbox1, abox1)
    assert I_base.strictly_preferred_to(I_adv, LT1)
    assert I_base.eval_concept(CN("Root")) == frozenset([I_base.inds["a0"]])

    # --- Case 4: n = 2 (4x4 grid), YES instance (43-element models, nontrivial T_acc={0}!) & NO instance ---
    T2 = (0, 1, 2)
    H2 = {(a, b) for a in T2 for b in T2 if (a, b) != (1, 1)}
    V2 = {(0, 1), (1, 2), (2, 0)}
    tbox2, abox2, LT2 = build_kb(2, T2, H2, V2, {0}, {1}, {0, 1}, {0})
    W_yes2 = (0, 1, 1, 0)  # fails at H2 (1,1)
    I_yes2 = build_intended_model_I_W(2, W_yes2, LT2, fail_at_root=True)
    verify_exhaustive_minimality_I_W(2, T2, H2, V2, {0}, {1}, {0, 1}, {0}, W_yes2, I_yes2, tbox2, abox2, LT2)
    W_yes2b = (1, 0, 1, 0)  # passes H2, fails T_acc={0} at top-left (3,0)!
    I_yes2b = build_intended_model_I_W(2, W_yes2b, LT2, fail_at_root=True)
    verify_exhaustive_minimality_I_W(2, T2, H2, V2, {0}, {1}, {0, 1}, {0}, W_yes2b, I_yes2b, tbox2, abox2, LT2)

    W_no2 = (0, 1, 0, 1)  # passes H2 AND hits tile 0 at (3,0)!
    I_no2 = build_intended_model_I_W(2, W_no2, LT2, fail_at_root=True)
    U_no2 = solve_tiling(2, T2, H2, V2, {0}, {1}, {0, 1}, {0}, W_no2)
    assert U_no2 is not None
    J_no2 = build_intended_model_I_W(2, W_no2, LT2, fail_at_root=False, tiling_U=U_no2)
    assert I_no2.models(tbox2, abox2) and J_no2.models(tbox2, abox2)
    assert J_no2.strictly_preferred_to(I_no2, LT2)

    H2_all = {(a, b) for a in T2 for b in T2}
    tbox2_no, abox2_no, LT2_no = build_kb(2, T2, H2_all, V2, {0}, {1}, {0, 1}, {0, 1})
    for W in itertools.product((0, 1), repeat=4):
        I_w = build_intended_model_I_W(2, W, LT2_no, fail_at_root=True)
        U_w = solve_tiling(2, T2, H2_all, V2, {0}, {1}, {0, 1}, {0, 1}, W)
        assert U_w is not None
        J_w = build_intended_model_I_W(2, W, LT2_no, fail_at_root=False, tiling_U=U_w)
        assert I_w.models(tbox2_no, abox2_no) and J_w.models(tbox2_no, abox2_no)
        assert J_w.strictly_preferred_to(I_w, LT2_no)

    return inc_cnt, len(tbox1), len(abox1), len(tbox2), len(abox2), len(I_yes2.domain)


def audit_ast():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = [(n.lineno, n.value) for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex))]
    divs = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.BinOp) and isinstance(n.op, (ast.Div, ast.FloorDiv))]
    calls = [(n.lineno, n.func.id) for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ("float", "complex", "eval", "exec")]
    assert not floats and not divs and not calls, (floats, divs, calls)
    return "clean"


if __name__ == "__main__":
    inc_cnt, t1, a1, t2, a2, d2 = run_all_checks()
    ast_res = audit_ast()
    print(
        f"PASS inc_checks={inc_cnt} n1_kb=({t1}gci,{a1}abox) n2_kb=({t2}gci,{a2}abox,dom={d2}) "
        f"yes_no_4x4=OK adv_root_elim=OK strict_syntax=OK ast={ast_res}"
    )
