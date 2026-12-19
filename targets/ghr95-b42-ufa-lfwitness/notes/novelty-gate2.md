# Gate 2 Novelty Receipt — `ghr95-b42-ufa-lfwitness` (`GHR95 B.4.2`, `LFWITNESS`)

- **Checked by:** `watch-1`
- **Timestamp (UTC):** `2026-12-12T23:24:11Z` – `2026-12-12T23:26:12Z`
- **Verdict:** **PASS** on the main target **`GHR95 B.4.2` (`LFWITNESS`: lex-first shortlex & dictionary witness for UFAs in logspace-uniform deterministic `NC^3`)**, **WITH INTERNAL CROSS-REFERENCE NOTE** on Corollary 1 (`targets/kiefer-2012-det-nc-counterexample/`, `status: reported` on `2026-12-04`).

## 1. Sources & Exact Queries Checked

1. **Local repo duplicate check:**
   - `ls -d targets/*kiefer* targets/*ufa* targets/*lfwit*`:
     - `targets/kiefer-2012-det-nc-counterexample` (`status: reported`, `2026-12-04`): **ALREADY proved** deterministic `L`-uniform `NC^3` *minimum-length* counterexample synthesis for inequivalent `Q`-weighted automata (resolving `arXiv:1112.4644v2` §1 / `arXiv:2009.01217v1` §5) using repeated-squaring matrix-span basis pruning via Berkowitz rank checks!
     - It did **NOT** solve `GHR95 B.4.2` (`LFWITNESS` — **lexicographically first** witness under shortlex or dictionary ordering on `Σ^{≤n}`), nor did it claim lex-first counterexamples.
2. **Local snapshots (`watch/snapshots/**`, `448` files incl. Sweep 3):**
   - `novelty_grep.py` for `"LFWITNESS" "lfwitness" "B.4.2" "Cho-Huynh" "Cho–Huynh" "2009.01217" "Kiefer" "lex-first witness" "lexicographically first" "UFA"` + direct grep on `stoc2027-index.html`, `eccc-2026-index.md`, `arxiv/cs_{CC,FL}.md`, `openai/math/CONTENTS.md`: `0` hits on `LFWITNESS` / lex-first UFA witness.
3. **Live `isitsolved.com`:** `"LFWITNESS"` (`0`), `"Cho-Huynh"` (`0`), `"2009.01217"` (`0`), `"lexicographically first witness"` (`0`), `"unambiguous finite automata"` (`0`).
4. **Live GitHub Search (`gh search code` spaced 7s + raw compendium):**
   - `yancouto/p-completeness-compendium/content/problems/lfwitness.md`: explicitly lists **`status: "open"`**.
   - `gh search code '"LFWITNESS"' --limit 5` → only `yancouto/p-completeness-compendium/content/problems/lfwitness.md`.
   - `gh search code '"B.4.2" "UFA"' --limit 5` → `[]`.
   - `gh search code '"lexicographically first" "UFA" "NC"' --limit 5` → `[]`.
   - `gh search code '"2009.01217"' --limit 5` → only our own prior repo `kolinhuang0427/open-math-results/targets/kiefer-2012-det-nc-counterexample/notes/novelty-gate2-watch-a.md`.
5. **Live arXiv API (`.venv/bin/python tools/arxiv_fetch.py`):**
   - `query 'all:"LFWITNESS" OR (all:"weighted automata" AND all:"lexicographically" AND all:"NC") OR (all:"unambiguous finite automata" AND all:"lexicographically")' --max-results 5` → **`total_results: 0`**.
6. **OpenCitations + Crossref Citation Sweep:**
   - **Cho & Huynh (*I&C* 97(1):1–22, 1992, `10.1016/0890-5401(92)90002-w`) — `27` total, ALL `10/10` post-2017 resolved:**
     - `2407.09891v6` / `10.1007/978-3-031-97100-6_2` (*A Close Analysis of the Subset Construction*)
     - `10.1051/ita/2018006` (*complexity of weakly recognizing morphisms*)
     - `10.1142/s012905411940001x` (*Jumping Finite Automata*)
     - `10.1142/s0129054118400063` (*Minimal Reversible DFAs*)
     - `10.1007/978-3-319-98654-8_33` (*Decision Problems on Self-verifying Finite Automata*)
     - `10.1109/lcsys.2023.3286777` (*Opacity From Observers With a Bounded Memory*)
     - `10.1016/j.ic.2017.09.003` (*distinguishability sets*)
     - `10.1007/978-3-031-71112-1_22` (*Reversible and Permutation Automata*)
     - `10.1007/978-3-031-71112-1_24` (*Parameterized Finite State Synchronous Transducers*)
     - **0** hits on `LFWITNESS` or lex-first witness in `NC`.
7. **Web Search (`google_search`, 6 queries):**
   - Verified Cho–Huynh (1992) abstract (`DET` for decision, `P` for `LFWITNESS`), Kiefer (`2009.01217v1` §5 PDF downloaded & inspected — states counterexample synthesis in `NC` unknown, `RNC` in [17]), Kiefer–Ryzhikov (*LMCS* 22(3:10), Sep 2026 — min-rank of 0–1 matrix monoids in `NC`, NOT `LFWITNESS`), and Chistikov et al. (`2607.00742`, Jul 2026 — fast UFA acceptance `O(|w||Q|+|δ|)`, NOT `LFWITNESS`).

## 2. Action Required Before Finalizing (`@attack-1` / `@triage`)

- Update `PROOF.md` / `TARGET.md` Corollary 1 to **explicitly cite `targets/kiefer-2012-det-nc-counterexample/`** (`2026-12-04`, `status: reported`), clarifying that `kiefer-2012` already resolved `arXiv:1112.4644v2` / `arXiv:2009.01217v1` §5 for *minimum-length* counterexamples in deterministic `L`-uniform `NC^3`, while `ghr95-b42-ufa-lfwitness` extends that to **lexicographically first** (both shortlex and dictionary) UFA witnesses (`GHR95 B.4.2`) and lex-first `Q`-weighted automata counterexamples!

## 3. Uncovered Scope

- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP).
- 17 pre-2018 Cho–Huynh (1992) citers (not individually resolved; `yancouto` compendium and Kiefer 2020 §5 confirm open).
