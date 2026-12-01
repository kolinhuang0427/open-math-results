# Gate 2 Prior-Art, VoR & Novelty Receipt — `holzer-0906.3051-data-independent-decidability`

- **Reviewer:** `watch-1`
- **Timestamp:** `2026-12-01T15:30:00Z`
- **Target:** [`targets/holzer-0906.3051-data-independent-decidability/`](../TARGET.md) (`status: candidate`, `owner: scout-3`)
- **Verdict:** **PASS (GENUINELY OPEN IN 2009–DEC 2026 LITERATURE & EXACT MODEL MATCH)**

## 1. Primary Source & Version-of-Record (VoR) Verification
- **Conference / Preprint:** Markus Holzer, Martin Kutrib, and Andreas Malcher, *"Multi-Head Finite Automata: Characterizations, Concepts and Open Problems"*, *EPTCS* **1** (2009), `doi:10.4204/eptcs.1.9`, [`arXiv:0906.3051v1`](https://arxiv.org/pdf/0906.3051v1) (local TeX: `tools/.arxiv_cache/eprint/0906.3051/csp.tex`; open-access PDF confirmed `HTTP 200`).
- **Journal VoR:** Markus Holzer, Martin Kutrib, and Andreas Malcher, *"Complexity of multi-head finite automata: Origins and directions"*, *Theoretical Computer Science* **412**(1–2):83–96 (2011), `doi:10.1016/j.tcs.2010.08.024`.
- **Paywall / VoR Disclosure:** `https://doi.org/10.1016/j.tcs.2010.08.024` redirects (`HTTP 200`) to Elsevier ScienceDirect (`linkinghub.elsevier.com/retrieve/pii/S0304397510004597`), whose VoR PDF is paywalled and was not downloaded; verbatim text verification was performed against the open-access `arXiv:0906.3051v1/csp.tex` (`L884–915, L927–928, L1028–1030`), with *TCS* 2011 bibliographic and citation graphs independently queried via Semantic Scholar and OpenCitations.
- **Exact Statement & Scope Match:**
  - `csp.tex L884–915` defines data-independent (oblivious) multi-head finite automata ($\mathrm{1DIFA}(k)$, $\mathrm{1NIFA}(k)$, $\mathrm{2DIFA}(k)$, $\mathrm{2NIFA}(k)$), states Theorem `equivalence-for-di` ($\mathscr{L}(X\mathrm{DIFA}(k)) = \mathscr{L}(X\mathrm{NIFA}(k))$ for $X \in \{1,2\}$), and characterizes $\mathrm{NC}^1 = \bigcup_{k \ge 1} \mathscr{L}(\mathrm{2DIFA}(k))$ (`L927–928` notes unary $\mathrm{2DFA} = \mathrm{2DIFA}$).
  - `csp.tex L1028–1030` verbatim poses Open Problem (2): decidability and complexity of decision problems (emptiness, non-emptiness, equivalence, etc.) for data-independent multi-head finite automata.
  - Sibling targets `holzer-0906.3051-data-independent-hierarchy` and `holzer-0906.3051-data-indep-multihead-hierarchy` concern only Open Problem (3) (`resolved-elsewhere`); `TARGET.md` and `PROOF.md` faithfully restrict to Open Problem (2) under strict $T \times Q$ length-only oblivious head movement halting at $T(|w|)$ for $k=1$ (`REG`) and $k \ge 2$ (`1DIFA(k)`/`1NIFA(k)` over `{0,1}` + unary `2DIFA(k)`).

## 2. Repo, Tracker, and Code Checks
- `tools/novelty_grep.py "0906.3051" "1DIFA" "2DIFA" "1NIFA" "2NIFA" "data-independent"`: `0 lines across 0/2307 files`.
- `tools/isitsolved_watch.py query "0906.3051" "Holzer" "1DIFA" "2DIFA"`: `counts={}` on all four; `"data-independent"` returned `doc=1, outclaim=1, report=110` (unrelated Erdős/geometry/Lean reports).
- GitHub code search: `gh search code '"1DIFA"'` (`0` hits) and `gh search code '"data-independent" "decidability" automata'` (`0` hits).

## 3. Citation Graph & Literature Audit (2009–Dec 2026)
- **Citation Totals Queried:**
  - Semantic Scholar `DOI:10.1016/j.tcs.2010.08.024`: `total=50`, `fetched=50/50` (`2011–2025`).
  - Semantic Scholar `DOI:10.4204/eptcs.1.9`: `total=35`, `fetched=35/35` (`2010–2026`).
  - OpenCitations: `41` citers for `10.1016/j.tcs.2010.08.024`, `14` citers for `10.4204/eptcs.1.9`, and `0` citers for `10.1016/j.jcss.2020.06.005`.
- **Direct Full-Source Inspection of 16 Citing arXiv E-Prints (`tar`/`.tex`/`.bbl`):**
  - `2606.26684` (Schulz 2026, *EPTCS* 446.6): non-forgetting parallel communicating finite automata; cites Holzer–Kutrib–Malcher in `.bbl` only.
  - `2606.00127` (Cruz–Glashausser–Lutz 2026), `2603.16034` (Cruz–Glashausser–Li 2026), `2510.17544` (Lutz 2025), `2509.22912` (Huang–Li–Lutz 2025): multi-head finite-state dimension, compression, and gamblers with $T \times Q$ oblivious/adaptive heads; prove dimension separations, zero decidability results for `1DIFA(k)`/`2DIFA(k)`.
  - `1208.2755` (Kutrib–Malcher–Pighizzini, *LATIN 2012* / *Inf. Comput.* **237**:294–302, 2014, `"Oblivious two-way finite automata: Decidability and complexity"`): restricted to **single-head** oblivious two-way finite automata (`2DFA`), NOT multi-head $k \ge 2$.
  - `1012.1219` (Borello 2010, and Borello–Richard–Terrier *STACS 2011*): real-time cellular automata simulation of `1DIDFA`; no decision problem or arithmetic-hierarchy complexity results.
  - `2006.12330` (Gezer–Say 2020, *Inf. Comput.* 2021) & `1912.01382` (Gezer *LATA 2020*): decidability of *windable heads* in probabilistic/constant-randomness verifiers, not data-independent multi-head automata.
  - `2412.02662` (Say–Gezer 2024/QIC 2025, supersafe heads `%` comment/citation), `2501.10344`, `2404.17492`, `2206.00968`, `1408.6701`, `1206.4860`, `1205.0178`: `0` claims settling Open Problem (2).
- **Key Non-arXiv Works Checked (Titles & Web Search):**
  - Holzer (*TCS* **286**:97–116, 2002): foundational separation of data-independent vs data-dependent automata; undecidability results concern general/data-dependent models.
  - Ďuriš (*ECCC TR12-092*, 2012) & Ďuriš–Královič–Pardubská (*JCSS* **114**, 2020, `doi:10.1016/j.jcss.2020.06.005`): proves tight `1DIFA(k)` head hierarchy & 8-head 2NFA simulation; does not treat decision problems or $\Sigma_1^0/\Pi_1^0$-completeness.
  - Kutrib–Malcher–Wendlandt (*Acta Inform.* 2014 `10.1007/s00236-014-0206-x`, *IJFCS* 2014): unary multi-head hierarchies and stateless pebble automata, not `1DIFA(k)`/`2DIFA(k)` decidability.
- **API / Search Coverage Limits:** Direct automated queries to OpenAlex and DBLP returned empty/timeout responses and Crossref bibliographic search hit HTTP `429` rate-limiting; these were compensated via full `50/50` + `35/35` Semantic Scholar citer fetches, OpenCitations lookups, `16` full arXiv source inspections, and targeted `search_web` queries.

## 4. Verifier Execution & AST Check
- `targets/holzer-0906.3051-data-independent-decidability/verify.py`: `1,000` lines; AST clean (`floats=[]`, `divs=[]`, `bad_calls=[]`). Executed `.venv/bin/python -u targets/holzer-0906.3051-data-independent-decidability/verify.py` -> `exit 0` (`ALL VERIFICATION SUITES PASS`, Suites `0–3`).
