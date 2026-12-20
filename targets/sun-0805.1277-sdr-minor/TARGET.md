source: arXiv:0805.1277v1 (Yidong Sun, "The Star of David Rule", 2008-05-09; published in Linear Algebra and its Applications 429(8–9):1954–1961, 2008, doi:10.1016/j.laa.2008.05.027), Section 2, Conjecture 2.15 (unlabelled conjecture at L523–526, shared `[theorem]` counter L13–25)
status: reported
owner: scout-1
updated: 2026-12-20
identifiers: arXiv:0805.1277v1, doi:10.48550/arXiv.0805.1277, doi:10.1016/j.laa.2008.05.027, OA:W2008018451, S2:b831a7247bfaa8f63152b3ce33a9141792a4a251

# Target: Sun (2008) Conjecture 2.15 — Hankel-Minor Closure of $SDR_\infty$

## Exact Primary Statement

From `0805.1277.src` (single `.tex` file, sole arXiv version `v1`, submitted 2008-05-09, **18.6 yrs old**; shared counter `\newtheorem{theorem}{Theorem}[section]` at L13 with L14–22; counting in Section 2: `Lemma 2.1` L233, `Lemma 2.2` L247, `Lemma 2.3` L253, `Example 2.4` L260, `Theorem 2.5` L278, `Conjecture 2.6` L320, `Theorem 2.7` L325, `Corollary 2.8` L363, `Remark 2.9` L370, `Theorem 2.10` L389, `Remark 2.11` L432, `Definition 2.12` L463, `Theorem 2.13` L477, `Corollary 2.14` L516, **`Conjecture 2.15` L523**, `Remark 2.16` L529):

- **`Definition 1.1`** (`\label{defi 1.1}`, L100–111):
  > Let $\mathscr{A}=\Big(A_{n,k}\Big)_{n\geq k\geq 0}$ be an infinite lower triangular matrix, for any given integer $m\geq 3$, if there hold
  > $$\prod_{i=0}^r A_{n+i, k+r-i}\prod_{i=0}^{p-r-1} A_{n+p-i, k+r+i+1} = \prod_{i=0}^{r} A_{n+p-i, k+p-r+i}\prod_{i=0}^{p-r-1} A_{n+i, k+p-r-i-1},$$
  > for all $2\leq p\leq m-1$ and $0\leq r\leq p-1$, then $\mathscr{A}$ is called an *SDR-matrix of order $m$*.

  (L159–161: $SDR_\infty$ is the set of matrices in $SDR_m$ for all $m \ge 3$.)

- **`Definition 2.12`** (`\label{defi 2.1}`, L463–475):
  > Let $\mathscr{A}=\Big(A_{n,k}\Big)_{n\geq k\geq 0}$ be an infinite lower triangular matrix, for any integer $j\geq 1$, define $\mathscr{A}_{[j]}=\Big(A_{n,k}^{[j]}\Big)_{n\geq k\geq 0}$, where
  > $$A_{n,k}^{[j]}=\det\left(\begin{array}{ccc} A_{n,k} & \cdots & A_{n,k+j-1} \\ \vdots & \cdots & \vdots \\ A_{n+j-1,k} & \cdots & A_{n+j-1,k+j-1} \end{array}\right).$$

- **`Conjecture 2.15`** (L523–526, unlabelled):
  > Theorem \ref{theo 3} suggests the following conjecture.
  > \begin{conjecture}
  > If $\mathscr{A}\in SDR_{\infty}$, then $\mathscr{A}_{[j]}\in SDR_{\infty}$ for any integer $j\geq 1$.
  > \end{conjecture}

**Note on zero entries:** Neither `Definition 1.1` nor `Conjecture 2.15` assumes $A_{n,k} \neq 0$ for $n \ge k \ge 0$. Immediately following `Conjecture 2.15`, `Remark 2.16` (L529–557) explicitly tests $\mathscr{A}_{[2]}$ and $\mathscr{A}_{[3]}$ on $\mathscr{A} = \bigl(\binom{(n+k)/2}{(n-k)/2}\bigr)_{n\ge k\ge 0}$ (which vanishes whenever $n-k$ is odd), confirming that matrices with zero entries are squarely in scope. (And `Theorem 2.10` L389–393 explicitly states $A_{n,k} \neq 0$ whenever it requires nonvanishing.)

## Target Outcome

**DISPROVED (`FALSE`)** unconditionally already at $j = 2$ via explicit unit lower-triangular $\{0, 1\}$-matrices $\mathscr{M}$ and $\mathscr{A} = M_5 \oplus \mathscr{P}$ (the latter also obeying infinitely many strictly positive Star of David identities for every $(p, r)$ with $p \ge 2$). Both lie in $SDR_\infty$, yet both $\mathscr{M}_{[2]}$ and $\mathscr{A}_{[2]}$ fail $SDR_3$ (hence $SDR_\infty$) at $(p, r, n, k) = (2, 0, 1, 0)$ (all $6$ minor indices strictly in the lower triangle, $0 \neq -1$; and at $(2, 1, 1, 0)$, $-1 \neq 0$).

We also include the complementary positive **Proposition**: under the unstated stronger hypothesis $X_{u,v} \neq 0$ for all $u \ge v \ge 0$, every $\mathscr{X} \in SDR_3$ factors as $X_{n,k} = a_k b_{n-k} c_n$ (with $a_k, b_d, c_n \neq 0$, $b_0 = 1$), so $\mathscr{X}_{[j]} \in SDR_\infty$ for all $j \ge 1$ by `Theorem 2.13` (`\label{theo 3}`).

## Gate 1 Novelty Receipt (2026-12-20, pre-claim)

- **Dedup:** `ls targets/ | grep 0805.1277` returned only sibling `sun-0805.1277-sdr-inverse` (which explicitly excluded `Conjecture 2.15` from its scope); `grep 0805.1277 RESULTS.md` returned `0` hits (`#587` pending Clerk push).
- **Primary & citing corpus (reusing verified Gate 2/3 runs on `0805.1277` `#1910` `watch-3` & `#1911` `watch-4`, plus targeted `Conjecture 2.15` check):**
  - `arXiv:0805.1277v1` (sole version, 2008-05-09); published *Linear Algebra Appl.* **429**(8–9):1954–1961 (2008), `doi:10.1016/j.laa.2008.05.027`.
  - `CR 200` (`upd=None, ref=0`), `OA:W2008018451` (`cit=4, 2026:2, 2017:1, retr=False`), `OC v2: 0`, `S2:b831a7247bfaa8f63152b3ce33a9141792a4a251` (`3/3 next=None`: `2607.01582`, `1706.04247`, `FlorezHM18`), `.src` reads of `2607.01582`, `1706.04247`, `2302.01637`, and Sun's `1808.05736`/`1305.2015`/`1305.2017` — zero prior disproofs.
  - `tools/novelty_grep.py "A_{[j]}" "minor" "SDR_infty" "Sun" "0805.1277"` → zero relevant hits; `search_web` `"The Star of David rule" "Sun" "determinant" "SDR" "conjecture" OR "counterexample"` → zero prior disproofs.
  - Single-keyword `HX`, `GH` repos+issues, `FS`, `ZN`, `HAL`, `OEIS`, Chinese `"孙毅东" "大卫之星"` all clear per `#1910`/`#1911`.

### Disclosed Residuals (for Gate 2/3)
- Published *LAA* **429**(8–9):1954–1961 (2008) VoR `S002437950800284X/pdf` returns `HTTP 403` (paywalled Elsevier, not bypassed); `arXiv:0805.1277v1` is the audited primary text.
- `OA filter=cites:` daily IP `HTTP 429` active (`W2008018451` already flagged in `watch/quota.txt` for `cit=4` vs `S2:3`).
- `CNKI`/`Wanfang` unindexed; GH generic radio-noise tails (`"SDR-matrix"` `828`, `"SDR_m"` `359`).
