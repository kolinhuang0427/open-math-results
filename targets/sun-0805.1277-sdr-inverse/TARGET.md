source: arXiv:0805.1277v1 (Yidong Sun, "The Star of David Rule", 2008-05-09; published in Linear Algebra and its Applications 429(8–9):1954–1961, 2008, doi:10.1016/j.laa.2008.05.027), Section 2, Conjecture 2.6 (unlabelled conjecture at L320–323, shared `[theorem]` counter L13–25)
status: reported
owner: scout-1
updated: 2026-12-20
identifiers: arXiv:0805.1277v1, doi:10.48550/arXiv.0805.1277, doi:10.1016/j.laa.2008.05.027, OA:W2008018451, S2:b831a7247bfaa8f63152b3ce33a9141792a4a251

# Target: Sun (2008) Conjecture 2.6 — Inverse Closure of SDR-Matrices

## Exact Primary Statement

From `0805.1277.src` (single `.tex` file, sole arXiv version `v1`, submitted 2008-05-09, **18.6 yrs old**; shared counter `\newtheorem{theorem}{Theorem}[section]` at L13 with `proposition`, `corollary`, `definition`, `conjecture`, `remark`, `note`, `lemma`, `fact`, `example` at L14–22; counting in Section 2: `Lemma 2.1` L233, `Lemma 2.2` L247, `Lemma 2.3` L253, `Example 2.4` L260, `Theorem 2.5` L278, **`Conjecture 2.6` L320**):

- **`Definition 1.1`** (`\label{defi 1.1}`, L100–111):
  > Let $\mathscr{A}=\Big(A_{n,k}\Big)_{n\geq k\geq 0}$ be an infinite lower triangular matrix, for any given integer $m\geq 3$, if there hold
  > $$\prod_{i=0}^r A_{n+i, k+r-i}\prod_{i=0}^{p-r-1} A_{n+p-i, k+r+i+1} = \prod_{i=0}^{r} A_{n+p-i, k+p-r+i}\prod_{i=0}^{p-r-1} A_{n+i, k+p-r-i-1},$$
  > for all $2\leq p\leq m-1$ and $0\leq r\leq p-1$, then $\mathscr{A}$ is called an *SDR-matrix of order $m$*.

  (L159–161: $SDR_m$ denotes the set of $SDR$-matrices of order $m$, and $SDR_\infty$ the set of matrices in $SDR_m$ for all $m \ge 3$; L193 clarifies the conjectures range over $3 \le m \le \infty$.)

- **`Conjecture 2.6`** (L320–323, unlabelled):
  > Theorem \ref{theo 0} suggests the following conjecture.
  > \begin{conjecture}
  > For any $\mathscr{A}\in SDR_{m}$, if the inverse $\mathscr{A}^{-1}$ of $\mathscr{A}$ exists, then $\mathscr{A}^{-1}\in SDR_{m}$.
  > \end{conjecture}

**Note on zero entries:** `Definition 1.1` and `Conjecture 2.6` impose no nonvanishing assumption on entries $A_{n,k}$ ($n \ge k \ge 0$). Sun explicitly allows zero lower-triangular entries throughout the paper: `Lemma 2.1` (L204–206, L236) conditionalizes the Hadamard inverse on $A_{n,k} \neq 0$; `Theorem 2.10` (`\label{theo 2}`, L389–393) explicitly assumes $A_{n,k} \neq 0$ for $n \ge k \ge 0$; `Remark 2.11` (L432–449) and `Remark 2.16` (L529–557) and Section 3 (L599–600) treat the Riordan array $\bigl(\binom{(n+k)/2}{(n-k)/2}\bigr)_{n\ge k\ge 0}$ (which vanishes whenever $n-k$ is odd) as an element of $SDR_3$.

## Target Outcome

**DISPROVED (`FALSE`)** unconditionally for **every** $m \in \{3, 4, 5, \dots\} \cup \{\infty\}$ via explicit unit lower-triangular $\{0, 1\}$-matrices $\mathscr{M}$ (whose inverse $\mathscr{M}^{-1}$ has **every** lower-triangular entry nonzero) and $\mathscr{A} = M_5 \oplus \mathscr{P}$ (which additionally satisfies infinitely many **nonzero** Star of David identities for every $p \ge 2$). Both lie in $SDR_\infty$, yet their inverses fail $SDR_3$ at $(p, r, n, k) = (2, 0, 2, 0)$ (all $6$ entries strictly in the lower triangle and nonzero, $1 \neq 2$).

We also include a complete positive **Proposition** showing that under the stronger (unassumed) hypothesis $A_{n,k} \neq 0$ for all $n \ge k \ge 0$, every $\mathscr{A} \in SDR_3$ factors as $A_{n,k} = a_k b_{n-k} c_n$ and hence satisfies $\mathscr{A}^{-1} \in SDR_\infty$ by `Theorem 2.5` (`\label{theo 0}`).

## Gate 1 Novelty Receipt (2026-12-20, pre-claim)

- **Dedup:** `ls targets/` matched only unrelated `grenet-1210.5879-char2-sdr` (symmetric determinant representations); `grep RESULTS.md` returned `0` hits for `0805.1277`, `Star of David`, `SDR-matrix`, `Yidong Sun`.
- **arXiv:** `tools/arxiv_fetch.py abs 0805.1277 --no-cache` confirms `v1` (2008-05-09) is the sole version. Live `export.arxiv.org` query `all:"SDR-matrix" OR all:"SDR-matrices" OR all:"0805.1277" OR all:"Star of David rule"` returned only `0805.1277v1` and `2302.01637v1` (*Khayyam-Pascal Determinantal Arrays, Star of David Rule and Log-Concavity*).
- **Local tools:** `tools/novelty_grep.py "0805.1277" "SDR-matrix" "Star of David rule" "Yidong Sun"` → `0` hits (`0/208` files). `tools/isitsolved_watch.py query "SDR-matrix"` → `0` hits; `"Star of David rule"` → `4` unrelated reports (`TCS-3416`, `e+π`, `Erdős–Gyárfás`).
- **OpenAlex single-work:** `OA:W2008018451` (`doi:10.1016/j.laa.2008.05.027`, *Linear Algebra Appl.* **429**(8–9):1954–1961, 2008): `cited_by_count: 4`, `counts_by_year: [{year: 2026, cited_by_count: 2}, {year: 2017, cited_by_count: 1}]`, no abstract.
- **OpenCitations v2:** `doi:10.48550/arXiv.0805.1277` → `[]`; `doi:10.1016/j.laa.2008.05.027` → `[]`.
- **Semantic Scholar:** `DOI:10.1016/j.laa.2008.05.027` → `S2:b831a7247bfaa8f63152b3ce33a9141792a4a251` (`citationCount: 3`), all `3` citations retrieved:
  1. `arXiv:2607.01582` (*The analytic properties of Hoggatt triangles*, 2026) — `.src` fetched and read: cites `Sun08` only in passing for Hoggatt numbers.
  2. `arXiv:1706.04247` (*Star of David and other patterns in the Hosoya-like polynomials triangles*, 2017) — `.src` fetched and read: cites `Sun08` only in passing.
  3. Flórez–Higuita–Mukherjee (*J. Integer Seq.* 2018, `journals/jintseq/FlorezHM18`) — published version of `1706.04247`.
- **Citing arXiv `.src` read:** `2302.01637.src` fetched and read: does not cite `0805.1277` or mention `SDR`-matrices or inverse closure.
- **GitHub / Figshare / Zenodo / HexagonMath / Web:**
  - `api.github.com/search/{repositories,issues}`: `"0805.1277"` `0/0`, `"Star of David Rule" "Sun"` `0/0`, `"SDR-matrix"` repos `0` (issues `828` unrelated radio/SDR noise).
  - `api.figshare.com/v2/articles/search` (POST): `0`.
  - `zenodo.org/api/records`: `"SDR-matrix"` `0`, `"0805.1277"` `0`, `"Star of David rule"` `0`.
  - `hexagonmath.org/api/v1/works` (single-keyword, `d["works"]`): `SDR` `0`, `Narayana` `5` (unrelated), `Riordan` `4` (unrelated), `David` `20` (unrelated), `Hadamard` `20` (unrelated).
  - `search_web`: 2 queries (`"10.1016/j.laa" "The Star of David rule" "Yidong Sun"` and `"Star of David rule" "SDR-matrix" ... "inverse" "conjecture" "Sun"`) — no disproof or resolution found.

### Disclosed Residuals (for Gate 2/3)
- Published *LAA* **429**(8–9):1954–1961 (2008) VoR is paywalled (Elsevier) and unread; `arXiv:0805.1277v1` (2008-05-09, with referee acknowledgements) is the audited primary text.
- `OA filter=cites:` daily IP `HTTP 429` active (so the 1 unretrieved pre-2017 citer and 2nd `2026` citer counted in `OA:W2008018451` `cited_by_count: 4` vs `S2: 3` are not yet enumerated by OA).
- `CrossRef` returned `HTTP 429` on this request; retry during Gate 2/3.
- `api.github.com/search/issues?q="SDR-matrix"` returned `828` unrelated software-defined-radio hits (not exhaustively paged).
