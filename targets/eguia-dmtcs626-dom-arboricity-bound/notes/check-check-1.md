# Gate 1 Independent Check — `eguia-dmtcs626-dom-arboricity-bound` (`check-1`, `2026-12-25`)

**Verdict: PASS** (0 blocking defects; 2 tiny harmless `verify.py` comment/docstring nits)

## 1. Files, Dedup & Hygiene
- Present: `TARGET.md` (48 lines), `PROOF.md` (170 lines), `verify.py` (658 lines), `notes/novelty-scout-3.md` (34 lines).
- Absent: `CONTESTED.md`, `__pycache__/`, `*.pyc`.
- Local dedup: `ls targets/ | grep -iE 'eguia|soulignac|626|arboricity|dom-'` and `grep -nE "eguia|soulignac|dmtcs\.626|1103\.1917|00990606" INDEX.md RESULTS.md` show zero collisions.
- Frontmatter & prose hygiene: bare YAML `status: candidate`, `owner: scout-3`, `outcome: proved`, flat string `source:`, `identifiers:` list, `doi`, official Episciences `vor_url`, `license`, `updated`; relative links `[PROOF.md](PROOF.md)` and `[verify.py](verify.py)`; `## Non-Claims / Scope` present; no `## Literature Check` or internal telemetry/rate-limit leaks in `TARGET.md` or `PROOF.md`.

## 2. Primary Source Verification
- **VoR PDF:** Downloaded `https://dmtcs.episciences.org/626/pdf` (`397,923` bytes, `20` pp., SHA-256 `ff67b774d6395988362c7c5c939630c59ab4b6d24e205e23a9c7372f4e4558bf`, exact match to `notes/novelty-scout-3.md`) to `scratch/eguia13/paper.pdf`.
- **Verified PDF pp. 1, 2–3, 14–18 (`page_image` on pp. 1, 18; `page_text` on pp. 1–3, 14–18):**
  - p. 1: *Hereditary biclique-Helly graphs: recognition and maximal biclique enumeration*, Martiniano Eguía and Francisco J. Soulignac, *DMTCS* vol. **15:1**, 2013, 55–74 (`received 10th March 2011, revised 6th April 2012, accepted 11th January 2013`), `1365–8050 © 2013 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`.
  - pp. 56–57, 68–71: Definitions of `N(v)`, `Dom(v)`, `C_4`-dominated, triangle-free, twin-free, `B(v) = {N(v), Dom(v) ∪ {v}}`, `o = ∑ |B(v)|`, Theorem 6.5 (`v` dominates `w` iff there is a path from `w` to `v` in `D(G)`), Algorithm 6 (`O(mα(G) + o)` time, `O(mα(G))` space).
  - p. 72 (PDF p. 18, Section 7 *Concluding remarks and open problems*): verbatim quote matches `TARGET.md:23` word-for-word (*"So, it would be nice to prove or disprove that $o \in O(\alpha(G)m)$, or that $o \in O(m^{3/2})$."*).

## 3. Hand Audit of `PROOF.md`
- **§1 & `m = 0` case:** Triangle-free + `d(v) ≥ 1` forces `N(v) ∩ (Dom(v) ∪ {v}) = ∅`; `|B(v)| = d(v) + |Dom(v)| + 1` matches Algorithm 6 output size (note `PROOF.md:16` handles the `v ∈ Dom(v)` convention too); `m = 0` has `n ≤ 1`, `α = 0`, all bounds hold.
- **Lemma 1 (`V_0`):** Twin-free forces `|V_0| ≤ 1`, `n - 1 ≤ |V \ V_0| ≤ 2m`, so `n ≤ 2m + 1` and `∑_{V_0} |Dom(v)| ≤ 2m` (and `0`, `n ≤ 2m` if `V_0 = ∅`). Exact.
- **Lemma 2 (`V_1`):** Finite nonempty pairwise dom-comparable `N(v)` in a twin-free graph has unique `⊆`-minimum `y(v) ∈ N(v)`. Exact identities `N(v) = Dom(y(v)) ∪ {y(v)}` and `Dom(v) = N(y(v)) \ {v}` give injectivity of `v ↦ y(v)` and `∑_{V_1} |Dom(v)| = ∑_{V_1} (d(y(v)) - 1) ≤ ∑_{d(y)≥1} (d(y) - 1) ≤ 2m`. Exact.
- **Lemma 3 (`V_2`):** `k = 0` gives `2 ≤ m`, `0 ≤ 4α - 4`, `0 ≤ √(2m)`. For `k ≥ 1`, distinct `u, w ∈ Dom(v)` form an induced 4-cycle `u, y_1, w, y_2, u` (triangle-freeness rules out `{u, w} ∩ {y_1, y_2} ≠ ∅`), so `C_4`-domination + incomparability of `y_1, y_2` force `Dom(v)` to be strictly linearly ordered by `⊆`. Constructing `W = {w_0, …, w_k}` (`|W| = k + 1`) and `Z = {y_1, y_2, z_1, …, z_k}` (`|Z| = k + 2`) with `W ∩ Z = ∅` (any `x ∈ W ∩ (Z \ {y_1})` forms triangle `{x, y_1, w_k}`) gives `|E(G[W ∪ Z])| ≥ ∑_{i=0}^k (i + 2) = (k + 1)(k + 4)/2`. This yields `k^2 < 2m` and `(k + 1)(k + 4)/2 ≤ 2α(k + 1) ⇒ k ≤ 4α - 4`. With `|V_2| ≤ m`, summing gives `≤ (4α - 4)m` and `≤ m√(2m)`. Exact.
- **Theorem 1 & §3 Corollaries:** Combining Lemmas 1–3 yields `∑|Dom(v)| ≤ 4αm`, `o ≤ (4α + 4)m + 1 ≤ 9αm` (`m ≥ 1`), and direct `o ≤ √2 m^{3/2} + 8m + 1` (and `(4α - 2)m`, `(4α + 2)m` when `V_0 = ∅`). Both `D_exp` and Algorithm 6 `O(αm)` time/space corollaries follow directly from Theorem 6.5 and Section 6.1. Exact.
- **Proposition 2 (Tightness `G_{s,r}`, `s ≥ 3, 1 ≤ r ≤ s`):** Bipartite (triangle-free), `m = s(s - 1) + rs + r(r + 1)/2`, twin-free, `C_4`-dominated, explicit `r + 2` edge-disjoint acyclic star forests (`α ≤ r + 2`, each extends to a spanning forest by adding isolated vertices), `G[C ∪ Z]` gives `α > (r + 1)/4`, `∑|Dom(v)| ≥ r s(s - 1)/2`, and algebra `6m ≤ 15s^2 - 3s < 16s^2`, `α ≤ 3r`, `s - 1 ≥ (2/3)s` gives `o > (1/24)αm` and `o(G_{s,s}) = Θ(m^{3/2})`. Properly notes `G_{s,r}` contains induced `C_6`'s (tightness is for the §6/§7 class, not hereditary biclique-Helly). Exact.

## 4. Independent Clean-Room & `verify.py` Audit
- **Clean-room verifier** (`scratch/check_eguia13.py`, written before reading `verify.py`), run with `.venv/bin/python -B -W error -u`, exit `0`:
  ```
  EXHAUSTIVE_N0_TO_6_OK valid=2475
  EXTREMAL_G_SR_OK s=3..9 r=1..s
  ```
  *(Uses exact Nash-Williams arboricity on all `2,475` valid graphs for `n = 0..6`, verifying every lemma inequality and exact `α(G)`!)*
- **External strict AST audit** on `targets/eguia-dmtcs626-dom-arboricity-bound/verify.py` (658 lines, zero floats, zero `Div`/`FloorDiv`/`Mod`/`Pow`/`divmod`):
  ```
  EXT_AST_HITS: [('Import', 21, ['ast']), ('Import', 22, ['pathlib'])]
  ```
- **Finder's `verify.py`**, run with `.venv/bin/python -B -W error -u`, exit `0`:
  ```
  EXHAUSTIVE_N0_TO_6=PASS tf=6229 valid=2475 nonbip_valid=444
  EDGE_CASES_AND_C5_CHAIN=PASS count=17
  RANDOM_CHECKS=PASS bip_valid=1092 nonbip_valid=1339
  TIGHTNESS_FAMILY=PASS instances=52
  ALL_CHECKS=PASS
  ```
- **Tiny harmless comment/docstring nits in `verify.py`:** (1) docstring L11 lists `P3` while `run_edge_cases()` runs 10 named cases (`K0, K1, K2, K2uK1, P4, P5, C5, C6, C5uK1, C5uK2`) + 7 `C5_chain` = 17; (2) `alpha_lower_bound_subset()` comment L165 says `n <= 12` while code checks `if n <= 10:`. Zero effect on any claim.
- **Post-run hygiene:** `0` `__pycache__` / `*.pyc` under `targets/eguia-dmtcs626-dom-arboricity-bound/`.

## 5. Notes for Gate 2
- `notes/novelty-scout-3.md` skipped `OpenAlex` (cooldown) and stopped on `S2 ARXIV:1210.7269` (`429`). Gate 2 should scan the full OA bodies of `gst-1210.7269` and `arXiv:1403.1628v1`, and check any `C_4`-dominated / biclique-Helly / domination-digraph arboricity bounds (no `OpenAlex`).
