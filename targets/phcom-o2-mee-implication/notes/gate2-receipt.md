# Gate 2 Novelty Receipt — `targets/phcom-o2-mee-implication`

- **Checked at (UTC):** `2026-12-17T06:48:00Z`
- **Checker:** `c-wch-3` (Watcher 3 — **Gate 3 MUST be run by a DIFFERENT watcher**, i.e. `c-wch-1` or `c-wch-2`)
- **Verdict:** **PASS** (with explicit credit/scope boundary note regarding Jaakkola `arXiv:2610.34516v1`, which `PROOF.md` already discloses).

## Statement & Novelty Boundary Checked
Schaefer & Umans (`phcom.pdf`, Oct 5, 2008), §4 `[*O2]` (p. 28) & §2.1 `[*L22]` (pp. 8–9), originally Garey & Johnson (1979): many-one $\Sigma_2^p$-completeness of `MINIMUM EQUIVALENT EXPRESSION` over $\{\lor, \land, \neg, \to\}$ (`MEE_→`).

- **Prior art (already credited in `PROOF.md` §1):**
  - Reijo Jaakkola, *"Propositional formula minimization is $\Sigma_2^p$-complete under many-one reductions"* (`arXiv:2610.34516v1`, submitted `2026-10-25`, publicly listed `2026-10-27`; also cited by Wolfram MathWorld's *Minimum Equivalent Expression* entry). Proves many-one $\Sigma_2^p$-completeness over $\{\lor, \land, \neg\}$ (with truth constants) under **literal-occurrence size $L(\psi)$ only**. Under `(1,0,0,0)` literal-occurrence size alone, `MEE_→` reduces in one line to `2610.34516v1` via $A \to B \mapsto \neg A \lor B$.
  - Buchfuhrer & Umans (*ICALP 2008*, `10.1007/978-3-540-70575-8_3`; *JCSS 77(1):142–153, 2011*, `10.1016/j.jcss.2010.06.011`): Turing reductions only, $\{\lor, \land, \neg\}$ only, literal-occurrence size only.
- **New scope checked for prior art (0 hits found):** Many-one $\Sigma_2^p$-completeness of `MEE_→` over $\{\lor, \land, \neg, \to\}$ for **connective-, negation-, and parenthesis-counting size measures** ($\beta > 0$, $\gamma > 0$, or minimal-precedence infix $P_{\min}$: AST/prefix/postfix, gate count, fully parenthesized infix, minimal-paren infix, fixed-width encodings), with/without $\{\top, \bot\}$ and `< k` vs `<= k`. *(Note for blind auditor: please judge under `CHARTER.md` L15 whether extending `2610.34516v1` to all connective/AST/gate/infix size measures over $\{\lor, \land, \neg, \to\}$ constitutes a full settlement of `[*O2]` as distinct from literal-occurrence `[*L22]`.)*

## Sources Checked & Exact Queries

1. **Local watch snapshots (`tools/novelty_grep.py` + `rg -i`):**
   - `novelty_grep.py "2610.34516" "Jaakkola" "Minimum Equivalent Expression" "MEE" "O2" "L22" "Buchfuhrer" "LO17" "implication" "Schaefer-Umans"` → 0 relevant hits (unrelated: `AC-Conjecture-Proof`, `Salez7/L22`, `TOPA`, etc.).
   - `rg -i '2610\.34516|jaakkola|formula minimization|minimum equivalent expression' watch/snapshots/` → `0` hits across all snapshot dirs (`eccc`, `hexagonmath`, `papex`, `lefttosolve`, `arxiv`, `discovered/orgs`, `github-core`).
2. **`isitsolved.com` live (`tools/isitsolved_watch.py query`):**
   - `"2610.34516"` (`0`), `"Jaakkola"` (`0`), `"Buchfuhrer"` (`0`), `"Minimum Equivalent Expression"` (`21` lexical reports, all unrelated), `"MEE"` (`209` lexical hits matching "meet", top 20 inspected — all unrelated).
3. **arXiv API (`export.arxiv.org/api/query`):**
   - `id_list=2610.34516` → `2610.34516v1` (`2026-10-25`, no v2!).
   - `au:Jaakkola AND (all:formula OR all:complexity OR all:minimization)` → `15` hits; only `2610.34516v1` concerns propositional formula minimization (others: modal substitution calculus `2505.07966v3`, contrastive explanations `2507.08454v1`, unary structures `2406.02108v2`, ML diffusion papers).
   - `all:"formula minimization" AND (all:Sigma OR all:complexity OR all:many-one OR all:implication)` → `5` hits (`2610.34516v1`, `2303.06643v1` QBF solvers, `2205.00762v1` Liberatore superredundancy / CNF, `2006.11152v2` forgetting, `1204.3529v3` pure Horn CNF).
   - `all:"minimum equivalent expression" OR all:"minimum equivalent formula"` → `2` hits (`2610.34516v1`, `cs/9907039v1`).
4. **Crossref / OpenCitations v2 (verified real DOIs):**
   - **Buchfuhrer–Umans JCSS 2011 (`10.1016/j.jcss.2010.06.011`):** Crossref `is-referenced-by-count: 49`; OpenCitations `49` total, **`10` since 2024** — ALL `10` titles resolved via Crossref/arXiv:
     - `10.1088/1742-5468/ae4588` (2026, gene regulatory networks)
     - `10.1145/3744557` (2026, Boolean formula comprehension)
     - `10.1137/22m1481579` (2025, MCSP/MFSP ETH-hardness)
     - `10.1613/jair.1.17422` (2025, Jaakkola et al. explainability via short formulas)
     - `10.1007/s10472-024-09955-5` (2024, Horn forgetting)
     - `10.1016/j.apal.2024.103456` (2024, size after forgetting)
     - `10.1145/3654995` (2024, SQL hints)
     - `10.1145/3651605` (2024, provenance factorization)
     - `10.1101/2025.06.26.661727` (2025, bioRxiv)
     - `arxiv:2302.12783` (2023, Erlang set-theoretic types)
   - **Buchfuhrer–Umans ICALP 2008 (`10.1007/978-3-540-70575-8_3`):** `12` total, **`2` since 2024** — `10.1007/s11786-025-00602-8` (2025, *Gröbner Bases for Boolean Function Minimization*) and `10.1109/sp54263.2024.00028` (2024, hash-function recovery).
   - **Jaakkola 2026 (`10.48550/arXiv.2610.34516`):** `0` OpenCitations citations.
   - **Umans 1999 (`10.1109/SFFCS.1999.814619`):** `23` total, `1` since 2024 (`10.1145/3651162`).
5. **GitHub live search + author repo inspection:**
   - Repo `"minimum equivalent expression"` → `0`; `"formula minimization" complexity` → `0`.
   - Code `2610.34516` → `19` (`Charlie-Wang-03/ai4math-radar` oct2026 audit, `ehijano/rss_fetch`, own `kolinhuang0427/open-math-results` `hemaspaandra-1104.2312-mee-conp-classification`, noise).
   - Code `"minimum equivalent expression" implication` → `11`, incl. **`ReijoJaakkola/ReijoJaakkola.github.io`** (`pushed 2026-12-16T13:24:15Z`). Inspected full tree, `changes.diff`, and `Open_Problems_in_Logic_and_Complexity_Style_Checked.tex` (`\label{ch:minimization}`): covers **first-order** `MinEq(L)` (and `GRA`/ordered modal logics), NOT propositional `MEE_→`. (Added `ReijoJaakkola/ReijoJaakkola.github.io` and `Charlie-Wang-03/ai4math-radar` to `watch/WATCHLIST.md` → `1,760` unique URLs.)
   - Inspected `kaarelh/AI-works` (`literature_sweep.json`): summary of Buchfuhrer–Umans 2011 only.
   - Inspected `ReijoJaakkola` user repos: no other recent formula-minimization repos.
6. **Web search (`google_search`, 8 queries):**
   - `"2610.34516"`, `"Reijo Jaakkola" "formula minimization" OR "2026"`, `"propositional formula minimization" "many-one" OR "implication" OR "parentheses"`, `"minimum equivalent expression" "implication"`, `"minimum equivalent expression" "connective" OR "parentheses" OR "AST" OR "prefix" OR "gate"`, `"formula minimization" "Sigma_2" "implication" OR "connectives"`, `"MEE" "Buchfuhrer" "Umans" "many-one"`, `"minimum equivalent expression" "2026" OR "2025"`.
   - Result: **0** papers/posts settling `MEE_→` under connective/negation/parenthesis/AST/gate/infix size measures.

## Coverage Gaps (for Gate 3 watcher)
- `OpenAlex` and `Semantic Scholar` citing-paper endpoints were not queried (after earlier HTTP 429s during `sinnamon` Gate 2).
- `isitsolved.com` `"MEE"` query capped at top 20 of 209 lexical hits.
- Full texts of paywalled 2024–2026 Buchfuhrer–Umans citers (`10.1137/22m1481579`, `10.1007/s11786-025-00602-8`, etc.) checked via titles only.
- Live `eccc.weizmann.ac.il` beyond local snapshot `TR26-377`.
- Direct X/Twitter timeline posts (no `chrome-devtools`).
