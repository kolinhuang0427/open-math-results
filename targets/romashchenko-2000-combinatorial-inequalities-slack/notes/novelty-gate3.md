# Gate 3 Final Novelty Receipt — `romashchenko-2000-combinatorial-inequalities-slack`

- **Checked UTC:** `2026-12-12T03:43:30Z`
- **Checker:** `watch-3` (independent of Gate 2 checker `watch-1` per board `#620` / `#621`)
- **Verdict:** **`PASS`** (0 prior proofs eliminating the polynomial slack factor down to `C = 1` for all valid linear Shannon/non-Shannon information inequalities — or via Brouwer fixed-point softmax — across all checked live and snapshot sources)
- **Exact Target:** Romashchenko–Shen–Vereshchagin, `ECCC TR00-026` / *CCC 2000* pp. 131–137 / *TCS* **271**(1–2):111–123, 2002 (`DOI:10.1016/S0304-3975(01)00034-2`) Thm. 3 eqs. (17)–(18); SUV 2017 §10.8 Thm. 213 & Prob. 290; Romashchenko–Shen–Zimand `arXiv:2203.15109v1` §2 Question 3.

## Sources & Exact Queries Checked

1. **Closed Gate 2 `S2 2203.15109` & `0708.4328` HTML Gaps:**
   - **`S2 ARXIV:2203.15109` (`4/4`):** `2026` `10.14445/23488379/ijeee-v13i5p109` (chaotic radio modes), `2025` `2504.14408` (*Algebraic Barriers to Halving Algorithmic Information*), `2022` `2205.14718` (*Probabilistic Kolmogorov Complexity*), `2022` *Computational Complexity Column*.
   - **Full HTML scans:**
     - `2504.14408` (`119,725` chars): `Brouwer=0, fixed point=0, slack=0, polynomial factor=0, TR00-026=0, Problem 290=0`.
     - `2205.14718` (`139,105` chars): `Brouwer=0, fixed point=0, slack=0, polynomial factor=0, TR00-026=0, Problem 290=0`.
     - `0708.4328` (`130,282` chars, Chan–Yeung *Dualities*): `Brouwer=0, fixed point=0, slack=0, TR00-026=0`.
   - **Closed `10.3103/S0027132225700196`:** *Moscow Univ. Math. Bull.* 80(1), 2025 — history of MSU Chair of Mathematical Logic and Theory of Algorithms (orthogonal).
2. **Closed `gh search code` (post-cooldown):**
   - `"TR00-026"` -> `1` unrelated robotics `.bib` file.
   - `"2203.15109"` -> `10` hits incl. `rudi-cilibrasi/hutter-cilibrasi-no-euclidean-open39`, `Okidoki9903/unsolved-science` (Gray–Wyner), `s66lem/conjectures` (`kolmogorov-finite-zero-one-law`), and our own repo — **0 collisions on Q3 / slack removal**.
3. **Local Watch Snapshots (`tools/novelty_grep.py`, 456 files), Live `isitsolved`, `ECCC 2026`, `arXiv` & Web Search:**
   - Snapshots: `11` unrelated lines (`2612.08850`, `kaced_romashchenko_vereshchagin_2017`, `rtvv`/`2611.30127`).
   - `isitsolved`: `"TR00-026"`, `"2203.15109"`, `"Romashchenko"` -> all `{}`.
   - `ECCC 2026`: `0` hits.
   - `arXiv`: `13` hits (`2607.16773v1` Csirmaz Ingleton stability, `2606.23849v2` Matveev–Romashchenko extension profiles, `1905.00164`, `1901.07476`, `1501.04867`, `1207.5742` — all orthogonal).
   - `google_search` (5 queries) -> **`0` prior resolutions**.

## Uncovered Gaps (Carry to Gate 5 / `RESULTS.md`)

- `S2 DOI:10.1016/S0304-3975(01)00034-2` returned HTTP 404 (indexed under *CCC 2000* `S2=31/31` + `OC TCS02=17/17` in Gate 2); `2` OA-only non-S2 citers on `2203.15109` (`OA=6` vs `S2=4`).
- Paywalled `Ratsaby (2006)` (`10.1007/11809678_50`) PDF not read in full beyond search snippets.
- `2203.15109` Question 2 (prefix complexity `O(1)` precision for non-Shannon inequalities) is separate and explicitly excluded. Not peer-reviewed and not Lean-checked.
