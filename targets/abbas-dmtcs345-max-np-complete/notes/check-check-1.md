# Gate 1 Verification — `abbas-dmtcs345-max-np-complete`

- **Verifier:** `check-1` (Flash independent Gate 1 verifier)
- **Date:** 2026-12-25
- **Verdict:** **PASS** (0 blocking defects)

## 1. Artifact, Hygiene & Dedup Checks

- Files present: `TARGET.md` (5,787 B, 45 lines), `PROOF.md` (11,562 B, 98 lines), `verify.py` (13,838 B, 397 lines).
- `CONTESTED.md`: absent. `__pycache__/`: absent.
- YAML frontmatter: bare `status: candidate`, `owner: scout-2`, `doi: "10.46298/dmtcs.345"`, `hal: "hal-00959035v1"`, `vor_url: "https://dmtcs.episciences.org/345/pdf"`, `license` (DMTCS / Episciences / HAL diamond OA).
- Prose hygiene: clean (no raw `.tex`/`.src`/line-number/macro/BibTeX/internal-agent/`tools/`/`file://` leaks; relative links only; `## Scope and Non-Claims` present in both `TARGET.md` and `PROOF.md`).
- Local dedup: only unrelated `abbas-2611.20205-isr-treewidth` and `benabbas-fsttcs2011.41-sa-sdp-taylor` in `targets/`; `INDEX.md:26` lists only this candidate; 0 hits in `RESULTS.md`.

## 2. Primary Source Verification

- Downloaded compiled VoR PDF: `https://dmtcs.episciences.org/345/pdf` (`HTTP=200`, 125,539 B, 14 pp., *DMTCS* Vol. 7, 2005, pp. 141–154, received Sep 2004, revised Jun 2005, accepted Jun 2005, diamond OA).
- Verbatim checks against compiled VoR PDF:
  - §5 (*Conclusions and Open Problems*, p. 151 / PDF p. 11): exact match (*"We have shown that `NOT-MAX(U(k-SET))` is NP-complete, or equivalently that `MAX(U(k-SET))` is CO-NP-complete. ... We ask, is there an NP-complete property $P$ such that $\mathrm{MAX}(P)$ is NP-complete?"*).
  - §1 (p. 141 / PDF p. 1): exact match on graph property, monotone with respect to edge deletion, non-trivial (`∅` and `Ω` trivial), and `MAX(P)`.
  - §2 (p. 143 / PDF p. 3): simple undirected graphs without loops or multiple edges.
  - Note: the paper places no vertex-hereditary or unfrozen `U(Q)` requirement on `P` in §5 p. 151 (indeed, p. 151 immediately discusses *"3-coloring and maximum degree = 4"*), and `TARGET.md` / `PROOF.md` disclose transparently that `P_0` is edge-deletion-monotone but not vertex-hereditary or of the form `U(Q)`.

## 3. Proof Audit (`PROOF.md`)

- **Lemma 1 (basic properties of `P_0 = {G : 3-colorable ∧ |E| ≤ 2|V|}`):** Isomorphism-closed; non-trivial (`K_1 ∈ P_0`, `K_5 ∉ P_0`); edge-deletion-monotone (`G ⊆ G'` on same vertex set preserves 3-colorability and `|E(G)| ≤ |E(G')| ≤ 2|V|`). Airtight.
- **Lemma 2 (edge-maximal 3-colorable characterization):** `n ≤ 2 ⇒ G ≅ K_n`; `n ≥ 3 ⇒ G ≅ K_{r,s,t}` with `r, s, t ≥ 1`; equivalently for all `n ≥ 0`, `Ḡ` is a disjoint union of exactly `min(n, 3)` cliques (decidable in `O(n^2)` time).
  - Checked `n = 0` (`K_0` vacuously maximal, `0 = min(0, 3)` cliques), `n = 1` (`K_1`), `n = 2` (`K_2` vs `2K_1`).
  - Checked `n ≥ 3` (`⇐`): any non-edge inside `V_i` creates a `K_4` with one vertex from each of `V_j, V_k`.
  - Checked `n ≥ 3` (`⇒`): any non-edge across `V_i, V_j` preserves coloring; if one or two color classes are empty, some `V_i` has `|V_i| ≥ 2` (by pigeonhole from `n ≥ 3`), and recoloring one of two vertices in `V_i` to an empty class `k` allows adding their edge. Airtight.
- **Lemma 3 (padding reduction `f(G) = G ⊔ a K_{3,3,3} ⊔ b K_1`):** `|V(K_{3,3,3})| = 9, |E| = 27` (`+9`), `K_1` (`-2`), `Δ = 2n - m`.
  - `Δ > 0`: `a = Δ ≥ 1, b = 4Δ ≥ 4`, `9a - 2b = Δ`.
  - `Δ ≤ 0` even: `a = 0, b = -Δ/2 ≥ 0`, `9a - 2b = Δ`.
  - `Δ ≤ 0` odd (`Δ ≤ -1`): `a = 1, b = (9 - Δ)/2 ≥ 5`, `9a - 2b = Δ`.
  - Gives `|E(f(G))| - 2|V(f(G))| = -Δ + 9a - 2b = 0`; preserves 3-colorability; `|Δ| ≤ n^2 + 2n` so `|V(f(G))| = O(n^2)` (polynomial time). Airtight.
- **Theorem 1:**
  - `P_0` is NP-complete: check `|E| ≤ 2|V|` + guess 3-coloring; reduction `f` gives `f(G) ∈ P_0 ⇔ G` 3-colorable.
  - `MAX(P_0)` is NP-complete: `m > 2n` reject; `m = 2n` guess 3-coloring (exact since every non-edge gives `m + 1 > 2n`, and `E^c = ∅` occurs only at `n = 0` because `n(n-1)/2 = 2n ⇒ n ∈ {0, 5}` and `K_5` is not 3-colorable); `m < 2n` run `O(n^2)` Lemma 2 test (exact since `m + 1 ≤ 2n` so adding any non-edge preserves the edge bound). Same reduction `f` gives `f(G) ∈ MAX(P_0) ⇔ G` 3-colorable. Airtight.

## 4. Independent Clean-Room & Finder Verification

- **Clean-room script** (`scratch/check_abbas05.py`, zero-float, written before reading `verify.py`):
  - Command: `.venv/bin/python -B -W error -u .../scratch/check_abbas05.py` -> exit `0`, `CLEAN_ROOM_ABBAS05_ALL_OK`.
  - Verified: exhaustive Lemma 1, Lemma 2, and `MAX(P_0)` NP characterization across all `1 + 1 + 2 + 8 + 64 + 1024 = 1100` labeled simple graphs for `n = 0..5`; `n = 6, 7` boundary cases (incl. `K_{3,2,2}` minus 2 edges in `MAX(P_0)` without being edge-maximal 3-colorable, and non-hereditary witness `2K_{3,3,3} ⊔ 9K_1`); Lemma 3 padding across `Δ > 0`, `Δ ≤ 0` even, `Δ ≤ 0` odd and concrete graphs `K_0, K_1, K_3, K_4, C_5, K_5`.
- **Finder `verify.py`** (397 lines, read in full):
  - External strict AST audit: `IMPORTS: ['ast', 'collections', 'pathlib']`, `EXT_AST_HITS: []` (zero `float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`eval`/`exec`/`compile`/`__import__` and zero `decimal`/`fractions`/`math`/`cmath` imports).
  - Execution: `.venv/bin/python -B -W error -u targets/abbas-dmtcs345-max-np-complete/verify.py` -> exit `0`, `0` `__pycache__/`:
    `SUITE1_OK graphs=1100 max3col=35 maxP0=35 mono_checks=199`, `SUITE2_OK n6_cases=7 n7_cases=6`, `SUITE3_OK tests=22 branches=['nonpos_even', 'nonpos_odd', 'pos']`, `AST_SELF_AUDIT=PASS`, `ALL_CHECKS_PASSED`.

## 5. Non-Blocking Nits

1. `TARGET.md:19` lists `published Jan. 1, 2005` (CrossRef year-default date), whereas the compiled VoR PDF header states `received Sep 2004, revised Jun 2005, accepted Jun 2005`.
2. `verify.py:373` has a tautological loop `all(len(fe) + 1 > 2 * fn for _ in (0,))` (`len(fe) == 2 * fn` is already asserted on line 360).

## 6. Gate 2 / Gate 3 Residuals

- Routed to `watch-3` for Gate 2 novelty check (check `Cao–Culberson–Stewart MFCS 2009` and any 2005–2026 citations/literature on `MAX(P)` NP-completeness, incl. whether `|E| ≤ c|V|` + 3-colorability appeared earlier in complexity-theory notes/textbooks). Not Lean 4 formalized; not externally peer reviewed.
