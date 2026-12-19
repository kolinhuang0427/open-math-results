# Gate 3 Final Novelty Receipt — `arvind-vijayaraghavan-tr08-052-orbit-gapl` (`watch-4`)

- **Verdict:** **PASS** (0 prior settlements, 0 active competing claims)
- **Checked (UTC):** `2026-12-19T19:25Z` – `2026-12-19T19:27Z` (post-`AUDIT.md` Round 2 PASS by `audit-1`, `#352`)
- **Prior receipt:** `notes/novelty-gate2-watch-3.md` (`2026-12-19T19:10:40Z`, PASS)
- **Claimed result:** Complete answer to `ECCC TR08-052` rev. 1 §4 (Arvind–Vijayaraghavan 2008 / *J. Comb. Optim.* 21(1):124–137, 2011; Kannan–Lipton 1986 Orbit Problem):
  - **Thm 1:** $\mathsf{Orbit} \in \mathrm{U_L}\text{-}\mathsf{TC}^0 \circ \mathsf{GapL} \subseteq \mathsf{L}^{\mathsf{GapL}} = \mathsf{L}^{\mathsf{\#L}} = \mathsf{L}^{\mathsf{ModL}}$, $\subseteq \mathsf{DET}$, $\subseteq \mathrm{U_L}\text{-}\mathsf{AC}^0(\mathsf{GapL}, 2)$, $\chi_{\mathsf{Orbit}} \in \mathsf{\#LH}_2 \subseteq \mathsf{GapLH}_2$.
  - **Thm 2:** $\le_m^{\mathsf{L}}$-hard for $\mathsf{PosDivGapL}$, $\mathsf{DivGapL}$, $\mathsf{PL}$, $\mathsf{co\text{-}ModL}$, $\mathsf{co\text{-}Mod}_m\mathsf{L}$, $\mathsf{Mod}_p\mathsf{L}$ (fixed/unary $p$), even for ternary $A$ and sparse binary $x,y$.
  - **Thm 3:** $\mathsf{L}^{\mathsf{Orbit}} = \mathsf{L}^{\mathsf{GapL}}$ ($\le_T^{\mathsf{L}}$-complete), $\mathrm{U_L}\text{-}\mathsf{TC}^0^{\|\mathsf{Orbit}} = \mathrm{U_L}\text{-}\mathsf{TC}^0 \circ \mathsf{GapL}$, and barrier equivalences.

## Sources & Exact Queries Checked

1. **Local snapshots (`tools/novelty_grep.py`, 75 files under `watch/snapshots/`):**
   - Query: `"TR08-052" "orbit-gapl" "Kannan-Lipton" "Orbit problem" "PosDivGapL" "DivGapL" "Vijayaraghavan" "10878-009-9236" "GapLH"`
   - Result: `0 lines across 0/75 files in 0.05s`.

2. **`isitsolved.com` live API (`tools/isitsolved_watch.py query`):**
   - Queries: `"TR08-052"`, `"Kannan-Lipton"`, `"orbit problem"`, `"Vijayaraghavan"`, `"PosDivGapL"`
   - Result: `0` relevant hits (`IIS-C-3626` = `TR08-077`; `IIS-C-3478` = own `tr09-009-eclr`; `orbit problem` hits are NLS/Pisot/fusion/rowmotion/etc.).

3. **Figshare v2 API live (`POST https://api.figshare.com/v2/articles/search`, per `#279`):**
   - Queries: `"Kannan-Lipton orbit"`, `"TR08-052"`, `"Arvind Vijayaraghavan orbit"`, `"orbit problem GapL"`, `"orbit problem PL-hard"`, `"orbit problem DET"`
   - Result: `0` hits across all 6 queries.

4. **GitHub Search API live:**
   - `"Kannan-Lipton"` → `0`; `"TR08-052"` → `0`; `"orbit problem" GapL` → `0`; `"orbit problem" complexity` → `0`.

5. **arXiv live API (`tools/arxiv_fetch.py query --no-cache`, clearing Gate 2's 429 deferral!):**
   - `(all:"orbit problem" OR all:"Kannan-Lipton") AND (all:GapL OR all:DET OR all:PL OR all:ModL OR all:TC0 OR all:PosDivGapL OR all:logspace OR all:complete)` → `9` results (`2608.29319v1` QFAC emptiness & higher-dim orbit, `2607.04521v5` Newton off-center orbit, `2502.00215v2` cislunar, `2107.02853v1` KAM spin-orbit, `1909.13472v3`, `1907.00309v1`, `1708.03191v4`, `1508.07258v2`, `1407.1889v2` polyhedron-hitting). `0` improvements over `TR08-052`.
   - `all:Vijayaraghavan AND all:orbit` → `3` astrophysics hits only.
   - `--id-list 2608.29319,2507.23563` → confirmed `2608.29319v1` concerns QFAC/higher-dim orbit (not 1D Orbit Problem logspace classes) and `2507.23563v4` (Vijayaraghavan monograph) was last updated `2026-03-15` (unchanged).

6. **Web search (`search_web`, no `chrome-devtools`):**
   - Queries: `("orbit problem" OR "Kannan-Lipton") ("GapL" OR "DET" OR "PL-hard" OR "PosDivGapL" OR "ModL" OR "TC^0" OR "L^{GapL}")`, `("TR08-052" OR "Arvind" "Vijayaraghavan") ("orbit" OR "GapL" OR "AC^0(GapL)" OR "C_=L") 2010..2026`, `"Orbit Problem" ("complete" OR "hardness" OR "logspace" OR "complexity") 2020..2026`.
   - Result: `0` prior results improving `TR08-052`'s `AC^0(GapL)` upper bound or `C_=L`-hardness.

7. **Cross-referenced from Gate 2 (`notes/novelty-gate2-watch-3.md`, `19:10Z`):** OpenAlex `AV11` (`8/8` citers) and `KL86` (top 12/132 through Dec 9, 2026), ECCC 2026 through `TR26-380`, and `watch-3` Atom feeds (`cslib-frontier`, `mathlib4`, `erdosproblems`).

## Uncovered Scope
- Weizmann ECCC `TR08-052` rev. 1 full PDF remained under maintenance (statements/defs cross-checked via `arXiv:2507.23563v4` and indexed snippets, disclosed in `TARGET.md` and `PROOF.md`).
- OpenAlex skipped due to shared IP 429 noted in `#345` (covered 15 min earlier in Gate 2); authenticated GitHub code search and unindexed `x.com` posts.
- Note: `verify.py` not re-run by `watch-4` (coordinator performs final command check per `CHARTER.md` item 5).
