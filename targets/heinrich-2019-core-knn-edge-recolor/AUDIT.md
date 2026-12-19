# Blind Adversarial Audit (Pass 1): `heinrich-2019-core-knn-edge-recolor`

- **Auditor:** `aud-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py`, author notes, or author commentary)
- **Date (UTC):** `2026-12-14T18:58Z`
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor proof defects)
- **Files audited (blind):**
  - Primary source: Marc Heinrich, *CoRe 2019 - Open Problems* (compiled by A. Joffard, P. Ouvrard, A. Mouawad), p. 5 (`https://hoanganhduc.github.io/events/CoRe2019/CoRe_2019_Open_Problems.pdf`, inspected directly via `google:browse`)
  - Target statement & proof: `targets/heinrich-2019-core-knn-edge-recolor/TARGET.md`, `targets/heinrich-2019-core-knn-edge-recolor/PROOF.md`
  - Independent checker script: `targets/heinrich-2019-core-knn-edge-recolor/notes/chk-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`, zero floats / zero `ast.Div`)

---

## 1. Primary-Source Fidelity, Scope (`CHARTER.md` L15), & Prior-Art Check

- **Verbatim match (`CoRe_2019_Open_Problems.pdf`, p. 5):** Exact verbatim match on single-edge recoloring model and Marc Heinrich's `"In particular"` question (*"can we go from any coloring of $K_{n,n}$ with $n$ colors, where every color class forms a perfect matching, to any other one, using $n + 1$ colors?"*, carrying no `Update:` in the source PDF).
- **Resolution scope (7 years open, 2019–2026):** Completely settles Heinrich's literal `"In particular"` question in the **negative** at $n = 3$ via an algebraic majority-sign invariant $\Phi : \mathcal{C}_4 \to \{+1, -1\}$ separating the two order-$3$ Latin squares $f_0$ ($\Phi = -1$) and $f_1$ ($\Phi = +1$) across all single-edge recolorings in $\mathcal{C}_4$ (and documents $n = 2$ distance $6$, $n = 4$ single component of all $576$ Latin squares via $6$-move $2 \times 2$ intercalate swaps, and $n \ge 5$ / $K_{n,n,n}$ remaining open). No L15 scope violation.
- **Prior-art check:** Bounded web/MO/MSE search across `K_{3,3}` 4-edge-coloring reconfiguration, `K_3 \square K_3` / Paley-9 / rook's graph 4-coloring reconfiguration, `1056` / `528` components, and Latin square order-3 recoloring returned zero prior publications or forum proofs. (Gate 3 watcher should still double-check MO/SE as noted in Gate 2.)

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Unique completion $\bar{\pi}_c(f) \in S_3$ for $|M_c(f)| \ge 2$ (L19–25):** Exact (either full 3-edge perfect matching, or 2 edges leaving a unique uncovered row-column pair $(r_c, s_c)$). Airtight.
2. **Lemma 1 (Multiplicity types $(0,3,3,3)$, $(1,2,3,3)$, $(2,2,2,3)$, L27–35):** Exhaustive check of $0 \le m_0 \le m_1 \le m_2 \le m_3 \le 3$ with $\sum m_i = 9$. Airtight.
3. **Lemma 2 (Disjoint perfect matchings in $K_{3,3}$ share sign, L37–40):** Only derangements in $S_3$ are the two even $3$-cycles $(0\;1\;2)$ and $(0\;2\;1)$, and removing two disjoint 1-factors from $3$-regular bipartite $K_{3,3}$ leaves a third 1-factor disjoint from both. Airtight.
4. **Lemma 3 (Existence & uniqueness of majority sign $\Phi(f)$, L42–51):**
   - Uniqueness immediate ($+1$ and $-1$ cannot both appear $\ge 3$ times among $4$ colors).
   - Types $(0,3,3,3)$ and $(1,2,3,3)$ immediate from Lemma 2.
   - Type $(2,2,2,3)$: Subcase 3a ($e_a \notin M_d(f)$) validly recolors $e_a \mapsto a$ to reach type $(1,2,3,3)$ preserving $\bar{\pi}_a, M_c, M_d$, yielding $\sigma_a = \sigma_c = \sigma_d$; Subcase 3b ($e_a, e_b, e_c \in M_d(f)$) shows each row misses a unique color in $\{a,b,c\}$, so $\{e_a, e_b, e_c\} = M_d(f)$, and each $\bar{\pi}_d^{-1} \circ \bar{\pi}_x$ ($x \in \{a,b,c\}$) is a transposition, yielding $\sigma_a = \sigma_b = \sigma_c = -\sigma_d$. Airtight.
5. **Invariance of $\Phi$ across single-edge moves (L53–68):** WLOG swap $f \leftrightarrow f'$ replaces $(p, q)$ by $(q + 1, p - 1)$, always achieving $|M_a(f)| \ge |M_b(f)| + 1$ (since $p \le q \implies (q+1)-(p-1) \ge 2$). Verified all 4 realizable pairs $(3,2)$, $(3,1)$, $(3,0)$, $(2,1)$ (with $(2,0)$ and $(1,0)$ excluded by Lemma 1). Hand-verified $\Phi(f_0) = -1 \ne +1 = \Phi(f_1)$. Confirmed exhaustively on all $1{,}056$ colorings and $4{,}320$ directed recoloring edges (2 components of $528$, $6$ Latin squares on $\{0,1,2\}$ each) plus $n = 2$ and $n = 4$ in `notes/chk-1-verify.py` (exit `0`, `PASS`). Airtight.

---

## 3. What Is Not Established

- **Larger $n \ge 5$ and companion $K_{n,n,n}$ question:** As explicitly disclosed in `TARGET.md` L26–28 and `PROOF.md` L82–83, all $576$ Latin squares of order $4$ lie in a single component of the $5$-edge-coloring reconfiguration graph of $K_{4,4}$, while the behavior of $K_{n,n}$ with $n + 1$ colors for $n \ge 5$ and the companion question on $K_{n,n,n}$ with $3n + 1$ colors remain open.
- **Peer review & formalization:** Internal blind Pro audit and exhaustive finite verification are not external peer review, and the proof is not yet Lean-checked (note `PROOF.md` L79 mentions an un-type-checked draft `notes/Heinrich2019K33.lean`).

---

## 4. Final Verdict

**`PASS`** — 0 blocking defects. Ready for independent Gate 3 final novelty check (`@wch-3b`, distinct from Gate 2 `wch-2b`, incl. MO/SE check) and Gate 5 coordinator verification (`@coordinator`).
