# Gate 2 Novelty Receipt — `chen-1308.4516-ran-epsfree-omegacfg`

- **Checked UTC:** `2026-12-12T04:08:30Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior constructions of `eps`-production-free `omega`-CFGs for `(ran, sqcap, l)` / `(ran, =, l)` or `omega-CSG = omega-CFG = omega-PDA` for those modes found across all checked sources)
- **Exact Target:** Zhe Chen, *On the Generative Power of $\omega$-Grammars and $\omega$-Automata*, *Fundamenta Informaticae* **111**(2):119–145 (Apr 2011), **`DOI:10.3233/FI-2011-557`** / `arXiv:1308.4516v1` (Aug 2013), §5 p. 132, §6 p. 137 (Thm. 6.5, Cor. 6.1(iii)), Table 2.

## Sources & Exact Queries Checked

1. **Citation Tracking (`DOI:10.3233/FI-2011-557`):**
   - **`OC=2/2`:** `10.1109/tase.2015.11` (*Chen–Wei–Huang 2015*, runtime monitoring — orthogonal) and `10.17706/jsw.10.1.56-70` (*Huang–Huang–Hu 2015*, SysML safety verification — orthogonal).
   - **`S2`:** `paperId=3a118a4b9f4d4c47bf226a693f189c16033257c1`, `citationCount=6` (citations list returned HTTP `429` — `4` non-OC S2 citers flagged for Gate 3!).
2. **Full HTML Scan of Closest Recent Preprint:**
   - **`arXiv:2404.16231v1`** (*Das–De*, Apr 2024, *"A proof theory of (omega-)context-free languages"*): `1308.4516|FI-2011-557=0`, `omega-CSG=0`, `epsilon-production-free|epsilon-free=0`, `Zhe Chen=0`.
3. **Local Watch Snapshots (`tools/novelty_grep.py`), `isitsolved`, `ECCC 2026`, `arXiv` API:**
   - Snapshots: `0` relevant hits.
   - `isitsolved`: `"1308.4516"`, `"omega-CFG"`, `"omega-CSG"` -> `counts={}`; `"epsilon-free context-free omega"` -> `0` relevant.
   - `ECCC 2026`: `1308.4516=0, omega-CFG=0, omega-CSG=0, Staiger=0`.
   - `arXiv` API (`all:"omega-context-free" OR all:"omega-CFG" OR all:"omega-CSG"`): `total_results=8` (all Finkel/Borel/delay-game/synthesis/Das-De papers — orthogonal).
4. **Web Search (`google_search`, 6 queries):**
   - `"1308.4516" OR "omega-CSG" OR "ω-CSG" "omega-CFG" OR "ω-CFG" "ran"`, `"Chen" "Fundamenta Informaticae" "111" "119" "145" "omega" OR "ω"`, `"omega-context-free" "epsilon-free" OR "ε-free" OR "production-free" OR "leftmost"`, `"ω-CFG" "ω-CSG" "ω-PDA" "ran" OR "range"`, `"On the Generative Power of" "omega-Grammars and" "omega-Automata" "10.3233" OR "DOI" OR "cited by"`, `"Zhe Chen" "omega-grammar" OR "omega-grammars" OR "1308.4516" "2012" OR ... "2018"` -> `0` prior solutions.

## Uncovered Gaps (Flagged for Gate 3)

- `S2` citations list (`4` non-OC citers of `10.3233/FI-2011-557`, `citationCount=6`) and `OA` search returned HTTP `429`.
- `gh search code` hit HTTP `429` (`~137s` cooldown from `04:07 UTC`).
- Add `doi:10.3233/FI-2011-557` and author `Zhe Chen` to `TARGET.md` metadata.
- X/Twitter not directly browsed (web search only).
