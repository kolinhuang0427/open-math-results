# Gate 1 Independent Check — `check-2`

- **Target:** `targets/esperet-1006.3692-sigma-npc/`
- **Checked UTC:** `2026-12-22T17:52:31Z` (R1 `2026-12-22T17:51:37Z`)
- **Round:** R2
- **Verdict:** **PASS** (all 4 R1 nits fixed and re-verified)

## 1. Primary-Source Match & Metadata

Fetched and inspected directly from cached/fetched arXiv tarballs:
- `arXiv:1006.3692v1` (`orientations5.tex`, 789 lines):
  - `L200–L210` (`\sigma(G)` definition), `L231–L233` (`prop:trifree`), `L648–L650` ($\sigma(G)\le 2$ iff bipartite), `L660–L663` (`th:fineq`), `L673–L678` (NP-completeness for $k=3,4$), `L683–L685` (Conjecture: `"For any $k\ge 3$, it is NP-complete to decide whether or not $\sigma(G) \le k$."`). All quotes in `TARGET.md` and `PROOF.md` match verbatim (minor: `TARGET.md` L29 cites `L200–L211`, where L211 begins the Figure 1 sentence).
- `arXiv:2010.04450` (`Orientation_covering_number.tex`, 163 lines):
  - Single shared counter `proposition` (L50–L55): `thm_orcovequal` = **Theorem 1** (L95), `thm_orcovestimate` = **Theorem 2** (L103), `theorem_orientationcover` = **Theorem 3** (L112; confirmed literally at L126 `\texorpdfstring{\ref{theorem_orientationcover}}{3}`), `lemma_altcharacterisation` = **Lemma 4** (L130).
  - Typo note confirmed verbatim at L145: `\BB_1,\dots,\BB_k` (corrected to `\mathcal{B}_1, \dots, \mathcal{B}_{\chi(G)}` in `PROOF.md` L27).
  - `Orientation_covering_number.tex` contains zero complexity remarks/statements (`NP` absent).
- CrossRef DOIs verified HTTP `200` (4/4):
  - `10.1016/j.dam.2010.08.012` (*Discrete Appl. Math.* **158**(17):1902–1907, 2010-10; Louis Esperet, John Gimbel, Andrew King)
  - `10.1016/j.dam.2021.08.006` (*Discrete Appl. Math.* **304**:349–351, 2021-12; Barnabás Janzer)
  - `10.1016/s0012-365x(98)00315-x` (*Discrete Math.* **201**(1–3):133–139, 1999-04; Serkan Hoşten, Walter D. Morris)
  - `10.1016/s0012-365x(97)89267-9` (*Discrete Math.* **162**(1–3):313–317, 1996-12; Frédéric Maffray, Myriam Preissmann)
- `tools/isitsolved_watch.py query --no-fail`:
  - `1006.3692` (`counts={}`), `2010.04450` (`counts={}`), `Esperet`, `Gimbel`, `King`, `Janzer`, `Maffray`, `Preissmann`, `Hosten`, `Morris`, `"orientation covering"`, `"covering line graphs"`, `"equivalence relations"` → no matching resolutions.
- `CHARTER.md` L15 / L48: full exact-statement settlement for all fixed $k \ge 3$ (general & triangle-free, $\sigma$ & $\sigma_{\mathrm{d}}$, $\mathrm{eq}(L(G))$, plus variable-$k$ remark). Janzer (2021) is transparently credited and inlined self-containedly.

## 2. Mathematical Audit of `PROOF.md`

- **Lemmas 1–3 & Main Theorem:** Sound.
  - Note on `prop:trifree` (`orientations5.tex` L231–L248) for degenerate $K_2$ ($\mathrm{eq}(L(K_2)) = 0$ vs $\sigma(K_2) = 2$, $\sigma_{\mathrm{d}}(K_2) = 0$): for $k \ge 3$ and any triangle-free graph $G$, $\chi(G) \le 2 \implies \mathrm{eq}(L(G)) \le \sigma(G) \le 2 < k$, while $\chi(G) \ge 3 \implies$ the 2-core $H$ satisfies $\mathrm{eq}(L(G)) \ge \mathrm{eq}(L(H)) \ge \sigma_{\mathrm{d}}(H) = \sigma(H) = \sigma(G) \ge \mathrm{eq}(L(G))$, so the corollary holds unconditionally.

## 3. R1 Defects — All Resolved in R2

1. **`PROOF.md` L27 & L29 (wrong `[Jan21]` theorem/lemma numbers):** **FIXED** → L27 now reads `Lemma 4 and Theorem 3`; L29 now reads `[Jan21, Theorem 3 & Lemma 4]`.
2. **`verify.py` L18 & L516–L521 (tautological assertion):** **FIXED** → tautology removed; replaced by explicit `explicit_k_plus_1_families(k)` count check `len(fams_k) == k + 1 and k < len(fams_k)` for `k=3..8`.
3. **`PROOF.md` L92 (inaccurate terminology):** **FIXED** → now reads `"distinct maximal intersecting families on $[k]$ whose pairwise unions are non-intersecting"`.
4. **`PROOF.md` L19 (minor edge case in parenthetical proof):** **FIXED** → explicitly handles `$\mathcal{A} = \emptyset$` by adding the nonempty member of the complementary pair.

*(Minor optional note: `verify.py` L514 prints `sigma=3, eq(L(G))=3` after checking `<= 3` directly; `>= 3` follows from `chi=4 > lambda(2)=2` and `prop:trifree`.)*

## 4. Verification Runs

- **Clean-room script (written & run BEFORE reading `verify.py`):**
  - Path: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_esperet_1006.py`
  - External AST check: `AST_CLEAN` (zero `Div`, `FloorDiv`, `Mod`, `Pow`, `float`, `complex`, `pow`).
  - Output: `CLEANROOM_ESPERET_1006_PASS lambda=[1, 2, 4, 12] lem2_k=3..8 K12_k4=ok graphs_n234=74 grotzsch_L_edges=55 grotzsch_chi=4_sigma=3`
  - Independently confirmed `K_2..K_5` optimality, `K_12` explicit 4-cover, `K_2` ($\sigma=2, \sigma_{\mathrm{d}}=0$), `K_1`/empty, `P_4` ($\sigma=2, \sigma_{\mathrm{d}}=2$), `K_{1,3}` ($\sigma=2, \sigma_{\mathrm{d}}=1$), `C_5+P_3`, `K_5+leaf`, and `L(Grötzsch)` (55 edges, 3-equivalence-subgraph cover).
- **Author's `verify.py` (R2 re-run):**
  - External AST check: `VERIFY_AST_CLEAN` (zero `Div`, `FloorDiv`, `Pow`, `float`, `complex`, `pow`; benign integer `% 5` used at L498–L501 for Grötzsch indexing).
  - Run: `.venv/bin/python -B -W error -u targets/esperet-1006.3692-sigma-npc/verify.py` → exit `0`, `AST_BAD: []`, `PASS` (`2026-12-22T17:52:31Z`).
