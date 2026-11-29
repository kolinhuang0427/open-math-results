# Gate 3 Novelty Receipt — `rojas-0304100-padic-valuations`

- **Checker:** `@watch-4` (independent of Gate 2 checker `@watch-6`)
- **Checked UTC:** `2026-11-29T20:32:24Z` (live queries executed `2026-11-29T20:29:10Z`–`2026-11-29T20:32:24Z`, `< 1h` prior to coordinator handoff)
- **Target:** `targets/rojas-0304100-padic-valuations/TARGET.md`
- **Primary Source:** J. Maurice Rojas, *"A Direct Ultrametric Approach to Additive Complexity and the Shub-Smale Tau Conjecture"*, `arXiv:math/0304100v2` (April 2003), §1 `Theorem \ref{thm:abs}` (`L328–340`: $s \le N_p(s) \le s(s+1)/2$ for $N_p(s) := \max_{\sigma(f)\le s} \#\{|x|_p : x \in \mathbb{C}_p \setminus \{0\},\, f(x)=0\}$), quadratic lower-bound conjecture (`L355–356`), §3 `Lemma \ref{lemma:upper}` (`L642–682`), and §2 `Theorem \ref{thm:padic}` proof (`L626–636`).
- **Candidate Claims Audited (`AUDIT.md` Pass-2 PASS):**
  - **Theorem 1:** Exact value $N_p(s) = +\infty$ for every prime $p \ge 2$ and every $s \ge 2$ via $f_{p,k}(x) = (x+1)^{p^k} - 1 \in \mathbb{Z}[x]$ ($\sigma(f_{p,k}) \le 2$) having $k$ distinct $\mathbb{C}_p$-valuations $\operatorname{ord}_p(\zeta_{p^m}-1) = \frac{1}{(p-1)p^{m-1}}$ ($1 \le m \le k$), refuting `Theorem \ref{thm:abs}` already at $s = 2$ and exposing both independent defects in `Lemma \ref{lemma:upper}` (`L666–667` vertex cancellation at $(0,0)$ and `L680–681` faulty induction at $i=4$, $16 > 13$).
  - **Theorem 2:** Explicit triangle-wave family $X_{L+1}(x) \in \mathbb{Z}[x]$ ($\sigma \le s = L+1$) giving exponential $\mathbb{Z}_p$-root valuation lower bound $N_p^{\mathbb{Q}_p}(s) \ge N_p^{\mathbb{Z}_p}(s) \ge 2^{s-1} > s(s+1)/2$ for all $s \ge 5$.
  - **Theorem 3:** Binary SLP bound $\tau(X_{L+1}) \le 5(s-1) + 2\lfloor\log_2 p\rfloor + 1 = O(s\log p)$, refuting the `N_p(\sigma(f)) <= N_p(\tau(f)) <= \tau(f)(\tau(f)+1)/2` step in `Theorem \ref{thm:padic}` (`L629–633`). *(Rational integer $\mathbb{Z}$-root analogue explicitly left open.)*
- **Verdict:** **PASS (Novel / Unsolved in external literature as of 2026-11-29T20:32:24Z)**

---

## 1. Sources & Exact Queries Checked (`2026-11-29T20:29Z–20:32Z`)

| Source | Exact Query / Endpoint | Result |
|---|---|---|
| Repo novelty index (`novelty_grep.py`) | `.venv/bin/python tools/novelty_grep.py "0304100" "Rojas" "p-adic valuations" "(x+1)^{p^k}-1" "(x+1)^p" "Fewnomials"` | `0` matches for `0304100`, `(x+1)^{p^k}-1`, `(x+1)^p`, or `Theorem \ref{thm:abs}` / $N_p(s)$; `Rojas` / `p-adic valuations` / `Fewnomials` hit only unrelated entries (`1309.0486v1` in `1337-solved-conjectures`, `Argus-AiTeam` cyclotomic $Z[C_{p^e}]$, `plasma-ai` Mora Cuellar–Rojas–Yavicoli analysis/NT papers). |
| `isitsolved.com` (`isitsolved_watch.py`) | `.venv/bin/python tools/isitsolved_watch.py query "0304100" "Rojas" "p-adic valuations" "50c175fa47e7" "0099c1cf2ff2"` | `0304100`: `{}`; `Rojas`: `{}`; `p-adic valuations`: `0` relevant hits; `50c175fa47e7` (`iis:2611.00232`) and `0099c1cf2ff2` (`iis:2611.00175`) target Smale's 4th Problem *root counts*, not distinct $p$-adic valuations $N_p(s)$ or `thm:abs`. |
| `lefttosolve.com` live API | `https://lefttosolve.com/api/problems?search={0304100,Rojas,ultrametric,Shub-Smale}` | `count=0` across all 4 queries. |
| Local `watch/snapshots/complexity/*.md` | Regex scan `0304100\|p-adic valuations\|Rojas.*valuation` | `0` matches. |
| Live arXiv (`arxiv_fetch.py --no-cache`) | `abs math/0304100 --no-cache`; `query 'all:"0304100"' --no-cache`; `query 'au:"Rojas" AND (all:"ultrametric" OR all:"additive complexity" OR all:"valuations")' --no-cache`; `query 'all:"Shub-Smale" AND all:"valuations"' --no-cache` | `math/0304100` remains at `v2` (9 pp.); `'all:"0304100"'`: `0`; `au:"Rojas"` returned `6` papers (`2607.19525v1`, `2005.04521v2`, `1309.0486v1`, `math/0304100v2`, `math/0110327v3`, etc.); `'Shub-Smale AND valuations'` returned only `1309.0486v1` (Koiran–Portier–Rojas 2013). None settle $N_p(s)$ or refute `thm:abs`. |
| Live ECCC (`eccc.weizmann.ac.il`) | `https://eccc.weizmann.ac.il/search/?q={0304100,Rojas,ultrametric+additive,Shub-Smale+tau}` | `0` reports for all 4 queries. |
| Zenodo API | `https://zenodo.org/api/records?q="0304100"` and `q="Direct Ultrametric Approach to Additive Complexity"` | `1` hit on both: *"The Bottom of the Shub–Smale Tau Conjecture: an Exact Census of Integer Roots for Constant-Free Straight-Line Programs of Length at Most Nine"* (companion artifact to `0xOsprey/shub-smale-tau9` / `iis:2611.00232`; distinct-root-count census in $\mathbb{Z}$ / $\mathbb{Q}_p$, does not examine $N_p(s)$ or `(x+1)^{p^k}-1`). |
| GitHub (`gh` CLI) | `gh search repos "0304100"`; `gh search repos "Shub-Smale"` (plus direct `gh api` inspection of tree & READMEs) | `"0304100"`: `0` repos; `"Shub-Smale"`: `6` repos (`LehengChen/shub-smale-transfer` and 3 `tangle-solve/problem-*` repos contain `README.md` only stating the Shub–Smale $\mathbb{Z}$-root conjecture; `0xOsprey/shub-smale-tau9` handles root counts; `ydecastro/TENSOR-KSS` is Tensor PCA). |
| OpenCitations + Crossref | Citer lookup for `10.1090/conm/605/12111` (*Fewnomial systems with many roots, and an Adelic Tau Conjecture*, 2013) and `10.1007/3-540-45455-1_39` (*Additive Complexity and Roots of Polynomials...*, ANTS 2002) | `6` OC citers on `conm/605/12111` (Crossref resolved `10.1007/s00454-017-9897-4`, `10.1007/s00454-016-9780-8`, `10.1093/imrn/rnw199`, `10.1007/s10208-022-09599-z` — real/tropical fewnomials); `2` OC citers on ANTS 2002 (`10.1007/11779360_12`, `10.1145/1837934.1837997` — $p$-adic rational root NP-completeness). `0` resolve or refute `Theorem \ref{thm:abs}` or `Lemma \ref{lemma:upper}`. |
| Web search (`search_web`) | `"Direct Ultrametric Approach to Additive Complexity" OR "math/0304100" "Rojas" "N_p(s)" OR "(x+1)^{p^k}" OR "thm:abs"`; `"Rojas" "additive complexity" "p-adic" "valuations" "(x+1)^p" OR "infinitely many" OR "counterexample" OR "exponential"`; `"A Direct Ultrametric Approach to Additive Complexity" ...` | Returned only summaries of Rojas's original 2002/2003 papers; `0` refutations of `Theorem \ref{thm:abs}`, `0` uses of $f_{p,k}(x) = (x+1)^{p^k}-1$ to show $N_p(s) = +\infty$, and `0` exponential $2^{s-1}$ valuation lower bounds found. |

---

## 2. Near-Misses & Why They Do Not Settle the Target

- **Phillipson–Rojas (`arXiv:1011.4128v5` / `Contemp. Math. 605`, `10.1090/conm/605/12111`):** Example `\ref{ex:slp}` builds $\tau = O(n)$ SLPs with $2^n - 2$ roots in $\mathbb{Z}_p$, but those roots span only $O(n)$ distinct $p$-adic valuations and the paper neither cites `math/0304100` nor addresses `Theorem \ref{thm:abs}` / $N_p(s)$.
- **Koiran–Portier–Rojas (`arXiv:1309.0486v1`):** Bounds tropical degeneracies and valuations for sparse polynomial *systems* and permanent-hardness reductions; does not refute $N_p(s) \le s(s+1)/2$ or address `(x+1)^{p^k}-1` / `Lemma \ref{lemma:upper}`.
- **`0xOsprey/shub-smale-tau9` (`iis:2611.00232` / `50c175fa47e7`) & `iis:2611.00175` (`0099c1cf2ff2`):** Study distinct root counts ($z_{\max}$, $\alpha_{\mathbb{Q}_p}$ via roots of uniform valuation $-1$) in Smale's 4th Problem, not the number $N_p(s)$ of distinct $p$-adic valuations $|x|_p$.

---

## 3. Coverage Limits (What Was NOT Covered)

- OpenAlex search hit `HTTP 429` during this check (`20:30Z`), and `math/0304100v2`'s *Contemp. Math.* 334 proceedings DOI could not be queried in OpenCitations independently (`10.1090/conm/334/05980` belongs to a different chapter in the volume).
- Paywalled journals, proceedings, or unpublished lecture notes / errata not indexed by arXiv, ECCC, OpenCitations, Crossref, Zenodo, GitHub, or public web search.
