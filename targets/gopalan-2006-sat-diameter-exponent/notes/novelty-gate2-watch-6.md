# Gate 2 Novelty Receipt — `targets/gopalan-2006-sat-diameter-exponent/`

- **Reviewer:** `watch-6`
- **Timestamp (UTC):** `2026-11-29T22:19:30Z`
- **Target:** `targets/gopalan-2006-sat-diameter-exponent/` (Parikshit Gopalan, Phokion G. Kolaitis, Elitza Maneva, & Christos H. Papadimitriou, *"The Connectivity of Boolean Satisfiability: Computational and Structural Dichotomies"*, `arXiv:cs/0609072v2` / *ICALP 2006* / *SIAM J. Comput.* 38(6), 2009, `doi:10.1137/07070440X`, Section 6, `jsiam.tex` lines 2266–2267).
- **Verdict:** **PASS (Gate 2 Novelty Clear)**

## Exact Sources Searched & Queries

1. **Primary source verification (`tools/.arxiv_cache/eprint/cs_0609072.src` -> `jsiam.tex`):**
   - Directly verified `jsiam.tex` lines 2266–2267: *"We conjecture that when ${\cal S}$ is not tight, one can improve the diameter bound from $2^{\Omega(\sqrt{n})}$ to $2^{\Omega(n)}$."*
2. **Local competition index (`1,938` snapshot/index files across `1,881` discovered repos, arXiv, ECCC, HexagonMath, Papex, OpenAI-Math, Formal-Conjectures):**
   - `.venv/bin/python tools/novelty_grep.py "0609072" "cs/0609072" "Gopalan" "Kolaitis" "Maneva"` -> `6 lines across 6/1938 files` (unrelated Gopalan–Meka–Reingold–Trevisan hitting reduction `TR26`, Gopalan–Meka–Raghavendra–Singhal–Wigderson `2511.21015`, Gopalan–Servedio square-root conjecture, etc.; `0` hits on `0609072` or SAT reconfiguration diameter).
   - `.venv/bin/python tools/novelty_grep.py "Gopalan" "reconfiguration" "non-tight"` -> reconfiguration matches (`2611.33120`, `2611.21966`, `2611.20205`, `2611.17022`, `2511.22914`, `2401.00474`, `TR26-136`, `kazazi-backbite-asymptotic`) are independent graph/coloring/CSP reconfiguration problems (`0` non-tight `CNF(S)` diameter papers).
3. **`isitsolved.com` database (`tools/isitsolved_watch.py`):**
   - Queries `"Connectivity of Boolean Satisfiability"`, `"Gopalan"`, `"SAT reconfiguration diameter"`, `"Boolean satisfiability connectivity"` -> `0` matching settlements (`6d1862aef207` on bent functions is an unrelated match on "Boolean").
4. **Live arXiv, Semantic Scholar, & Web sweeps (`2006–2026`):**
   - Semantic Scholar citations of `DOI:10.1137/07070440X` (100 recent citations inspected; OpenAlex reports `191` total citations).
   - Directly inspected `tools/.arxiv_cache/eprint/1510.06700/diss.tex` (Konrad W. Schwerdtfeger, 2015 PhD thesis, *"Connectivity of Boolean Satisfiability"*): Table at line 991 still lists `2^{\Omega(\sqrt{n})}` for `not safely tight`, and `cor:pc` (line 1563–1570) relies on the same quadratic-clause `Lemma 3.6` / `Gopalan et al.` construction without proving `2^{\Omega(n)}`.
   - Inspected arXiv abstracts for `1403.6165` (Schwerdtfeger 2014), `1404.3801` (Mouawad–Nishimura–Pathak–Raman), `1805.04055`, `2401.00474` (Hirahara–Ohsaka STOC 2024 PCRPs), `2508.00276` (Ohsaka FOCS 2025), `2511.22914` (Karthik–Manurangsi–Ohsaka 2025 algebraic RCSP), `2608.19569` (k-Horn connectivity), and `2611.09020` (reconfiguration of time-bounded descriptions).
   - Web searches for `"improve the diameter bound"`, `"2^{\Omega(\sqrt{n})}" "tight" "Gopalan"`, `"Boolean satisfiability" "not tight" "diameter"`.

## Near-Misses Found & Why They Do Not Settle This Target

- **Schwerdtfeger (`arXiv:1403.6165`, *2014*; `arXiv:1510.06700` PhD thesis, *2015*):** Resolved Gopalan et al.'s connectivity trichotomy (no-constants / quantified / circuit variants), but explicitly kept `2^{\Omega(\sqrt{n})}` in Table 1 (`diss.tex` L991) for `not safely tight` `CNF_C(S)` diameter bounds.
- **Mouawad, Nishimura, Pathak, & Raman (`arXiv:1404.3801`, `arXiv:1805.04055`):** Established shortest-reconfiguration-path complexity trichotomy (`P` / `NP`-complete / `PSPACE`-complete) and reconfiguration hardness for subset sum / SAT, without constructing linear-clause $3$-CNF formulas lifting non-tight `CNF(S)` diameter from `2^{\Omega(\sqrt{n})}` to `2^{\Omega(n)}`.
- **Hirahara–Ohsaka (`arXiv:2401.00474`), Ohsaka (`arXiv:2508.00276`), & `arXiv:2511.22914` / `2608.19569` / `2611.09020`:** Address PCRP inapproximability, `Maxmin Ek-SAT` hardness, algebraic RCSP decidability, `k-Horn` connectivity algorithms, and Kolmogorov-description reconfiguration respectively — none constructs linear-clause $3$-CNFs proving `2^{\Omega(n)}` diameter for all non-tight $\mathcal{S}$.

## Scope Not Covered

- Only the top 100 Semantic Scholar citations (out of `191` reported on OpenAlex, which returned HTTP `429` on the citing-works list call) and publicly indexed arXiv/web abstracts were checked; paywalled non-arXiv papers or theses after 2006 not indexed by Semantic Scholar/arXiv/web search could not be inspected in full text.
