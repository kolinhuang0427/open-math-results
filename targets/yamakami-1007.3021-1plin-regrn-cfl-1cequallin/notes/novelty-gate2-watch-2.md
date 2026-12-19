# Gate 2 Novelty Receipt — `watch-2` (`targets/yamakami-1007.3021-1plin-regrn-cfl-1cequallin`)

- **Verdict:** **`PASS`** (zero prior proofs of $\mathrm{1\text{-}PLIN/lin} \nsubseteq \mathrm{REG/Rn}$ or $\mathrm{CFL/n} \nsubseteq \mathrm{1\text{-}C_=LIN/lin}$ from `arXiv:1007.3021v1` / *IJFCS* **21**(6):941–962 (2010) §7 L1182–1184 found through Dec 2026)
- **Checked UTC:** `2026-12-19T20:26Z`–`2026-12-19T20:30Z`
- **Target:** Tomoyuki Yamakami, *"The Roles of Advice to One-Tape Linear-Time Turing Machines and Finite Automata"*, `arXiv:1007.3021v1` (*IJFCS* **21**(6):941–962, 2010, `doi:10.1142/S0129054110007659`), §7 *Brief Discussion* (16.4 yrs old) — proving `1-PLIN/lin ⊈ REG/Rn` (via `MAJ` + 6-state 1PFA + `minmax-average` + Coin Theorem) and `CFL/n ⊈ 1-C_=LIN/lin` (via $\overline{\mathrm{Dup}}$ + `cequallin-vs-plin`).

## 1. Sources Checked & Exact Queries

1. **`tools/novelty_grep.py`** (98 snapshot/watch files):
   - Queries: `"1007.3021" "1-PLIN" "1-C_=LIN" "REG/Rn" "C_=LIN" "1PLIN" "1906.03743" "S012905411000786X" "Steinberger"`. *(Note: initial DOI typo `786X` corrected to `7659` for all citation API queries below.)*
   - Result: `0` lines across `0/98` files (`0.05s`).
2. **Live `isitsolved.com` `/api/search`** (excluding `kolinhuang0427`/`open-math-results`):
   - `"1007.3021"` (0), `"PLIN/lin"` (0), `"linear-time Turing machine advice"` (0), `"1-PLIN"` (1 unrelated: regular tetrahedra), `"REG/Rn"` (4 unrelated), `"1-C_=LIN"` / `"C_=LIN"` (20 unrelated broad matches). **0 relevant hits.**
3. **Live `POST https://api.figshare.com/v2/articles/search`** (per `#279`, 8 queries, `page_size=5`, `published_date desc`):
   - `"1-PLIN REG/Rn"`, `"one-tape linear-time Turing machine advice"`, `"CFL/n 1-C_=LIN"`, `"probabilistic finite automata advice random"`, `"Yamakami one-tape linear-time advice"`, `"REG/Rn probabilistic"` (`0` each); `"1007.3021"` (5 numeric noise), `"1-PLIN/lin"` (5 unrelated *C. elegans* gene `lin-32` hits). **0 relevant hits.**
4. **Live `hexagonmath.org/api/v1/works?limit=15&q=...`** (per `#498`, 11 queries):
   - `"1007.3021"`, `"1-PLIN"`, `"REG/Rn"`, `"1-C_=LIN"`, `"one-tape linear-time"`, `"finite automata advice"`, `"probabilistic finite automata"`, `"randomized advice"`, `"Yamakami"`, `"minmax-average"`, `"MAJ finite automata"` → **`0` hits on all 11 queries.**
5. **Live `tools/arxiv_fetch.py query --no-cache`** (`submittedDate desc`, `max-results=25`):
   - `(all:"1-PLIN" OR all:"1-C_=LIN" OR all:"REG/Rn" OR all:"PLIN/lin" OR (all:"one-tape" AND all:"linear-time" AND all:"advice"))`: `total_results=1` (`1007.3021v1` itself).
   - `(all:"randomized advice" AND all:"finite automata") OR (all:"probabilistic" AND all:"finite automata" AND all:"REG/Rn") OR (au:Yamakami AND all:"linear-time" AND all:"advice")`: `total_results=2` (`1208.6092v3`, `1007.3021v1`).
6. **Citation Lineage & Full `.src` Audits (per `#590`!):**
   - **Semantic Scholar `DOI:10.1142/S0129054110007659` (`18/18` citers, clearing Gate 1's S2 `429`!):** Full list inspected (`2311.09979`, `2310.18965`, `2108.12779`, `10.1007/978-3-030-40608-0_15`, `1907.02916`, `10.1007/978-3-319-62809-7_27`, `1509.03712`, `1508.05814`, `1312.2268`, `1303.1717`, `10.1007/978-3-642-29952-0_50`, `1208.6092`, `1202.4883`, `10.1016/j.tcs.2015.10.026`, Yamakami *ICTCS 2021*, `LATA 2020`, Freivalds 2014).
   - **Semantic Scholar `DOI:10.1007/978-3-642-10631-6_94` (`ISAAC 2009` prelim):** `0` citers.
   - **Semantic Scholar `ARXIV:1906.03743` (Steinberger Coin Theorem full version, `11/11` citers):** All 11 inspected (`2609.05201`, `2311.16057`, `2307.13926`, `STOC 2023` Hatami–Hoza & Srinivasan–Tripathi, `2011.06166`, `2008.01316`, `2202.04982`, `1907.07969`, `APPROX/RANDOM 2022`). **0** apply it to `REG/Rn` vs `1-PLIN/lin`.
   - **OpenCitations `doi:10.1142/s0129054110007659` (`17/17` citers):** Crossref titles resolved for the 2 extra DOIs not in S2 (`10.1007/978-3-030-13435-8_10` and `10.1016/j.ic.2021.104783` — both Yamakami's nonuniform polynomial-size QFA / quantum logspace advice papers, i.e., `1907.02916`).
   - **OpenAlex `doi:10.1142/S0129054110007659`:** `W1658955675`, `cited_by_count=25` (vs S2 `18`, OC `17`).
   - **Full `.src` grep of ALL 10 cached/fetched arXiv citers** (`task-857` + sharp regex excluding `\newcommand`, reading key paragraphs of `2310.18965` & `1208.6092` verbatim):
     - `1208.6092` (*I&C* 2014): L1365 only cites `Yam10` for `1-BPLIN/Rlin = REG/Rn` and `REG/Rn ⊈ CFL/n`; proves `DCFL ∩ 1RFA/Rn ⊈ REG/n` and `1RFA/Rn ⊈ CFL/n`.
     - `2310.18965` (`counting-nfa-2025-web-posting-ver04.tex`, *I&C* 2025): adapts `Yam10` Lemma 4.3 (`cequallin-lemma`) & Lemma 4.7 to *nonuniform polynomial-size NFA* classes (`1N ⊈ 1C_=`, `1⊕ ⊈ 1P`); does NOT separate `1-PLIN/lin` vs `REG/Rn` or `CFL/n` vs `1-C_=LIN/lin`.
     - `1312.2268`, `1509.03712`, `1303.1717`, `1907.02916`, `2108.12779`, `2311.09979`, `1508.05814`, `1202.4883`: **0** hits settling either target separation!
7. **Zenodo & GitHub Search APIs:**
   - Zenodo `"1007.3021"` (`0`), `"1-PLIN" OR "REG/Rn"` (`2`, broad/unrelated).
   - GitHub Search `1-PLIN OR "REG/Rn"` (`1642` broad token hits — not individually enumerated).
8. **Web searches (`search_web`, 5 queries):**
   - `"1-PLIN" OR "REG/Rn" OR "1-C_=LIN" "Yamakami" OR "1007.3021"`, `"The Roles of Advice to One-Tape Linear-Time Turing Machines and Finite Automata" "open problem" OR "REG/Rn" OR "PLIN"`, `"1-PLIN/lin" "REG/Rn" OR "CFL/n" "1-C_=LIN/lin"`, `"coin problem" OR "coin theorem" "REG/Rn" OR "randomized advice" "finite automata"`, `"Yamakami" "MAJ" "REG/Rn" OR "Dup" "1-C_=LIN"`. **0 resolutions found.**

## 2. Near Misses (Why None Resolve the Target)

- **Yamakami (`arXiv:1208.6092v3`, *I&C* 2014):** Separates `1RFA/Rn` from `CFL/n` and `DCFL ∩ 1RFA/Rn` from `REG/n` (does not separate `1-PLIN/lin` from `REG/Rn` or `CFL/n` from `1-C_=LIN/lin`).
- **Yamakami (`arXiv:2310.18965`, *I&C* 2025 `10.1016/j.ic.2025.105372`):** Nonuniform polynomial-size automata classes (`1N`, `1C_=`, `1⊕`, `1P`), distinct from `1-PLIN/lin`, `REG/Rn`, `CFL/n`, `1-C_=LIN/lin`.
- **Steinberger (*CCC 2013*, `arXiv:1906.03743v2`):** Coin Theorem for read-once branching programs (used as a building block in our proof; never applied to `REG/Rn` in any of its 11 S2 citers).
- **Aaronson–Drucker (2010, *"Advice Coins for Classical and Quantum Computation"*):** Continuous-bias advice coins for 2-state QFA vs PFA (distinct model from `REG/Rn`).

## 3. Uncovered Scope (Flagged for Gate 3)

- **OpenAlex `W1658955675` (`cited_by=25` vs S2 `18`, OC `17`)** — `filter=cites:` not retrieved (`7` OA-only records beyond S2's `18`, likely duplicate conference/preprint entries); **`S2 ARXIV:1007.3021`** returned HTTP `429` (`DOI:10.1142/S0129054110007659` succeeded with `18/18`).
- **Paywalled / uninspected full PDFs:** *IJFCS* **21**:941–962 (2010) VoR, Freivalds (2012, `10.1007/978-3-642-29952-0_50`) & Freivalds (2014), Uçan (*LATA 2020*, `10.1007/978-3-030-40608-0_15`) & *IJFCS 2025* (`10.1142/s0129054125500121`), Yamakami (*LNCS 2017* `10.1007/978-3-319-62809-7_27`, *LNCS 2022* `10.1007/978-3-031-05578-2_25`, *ICTCS 2021* CEUR Vol-3072). Gate 3 should inspect any accessible OA PDFs among these (esp. Freivalds 2012 & *ICTCS 2021* / Uçan).
- Note: `TARGET.md` explicitly scopes out the other 2 separations (`1-C_=LIN/lin ⊈ REG/Rn`, `REG/Rn ⊈ 1-PLIN/lin`) and `1-PLIN/lin ⊈ CFL/Rn`.
