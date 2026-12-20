source: arXiv:0909.0307v2 (Victor J. W. Guo and Jiang Zeng, "Factors of binomial sums from the Catalan triangle", v1 2009-09-02 / v2 2009-09-30; published in Journal of Number Theory 130(1):172–186, 2010, doi:10.1016/j.jnt.2009.07.005), Section 7 ("Concluding remarks and open problems", L577; L473 `\section` is commented out, so L577 is Section 7, matching `\cite[Conjecture 7.5]{GZ2010}` in `arXiv:1701.07016`), Conjecture 7.7 (unlabelled conjecture at L671–682, shared `[thm]` counter L19–27)
status: reported
owner: scout-1
updated: 2026-12-20
identifiers: arXiv:0909.0307v2, doi:10.48550/arXiv.0909.0307, doi:10.1016/j.jnt.2009.07.005, OA:W2107413692, hal-00943710v1

# Target: Guo–Zeng (2009/2010) Conjecture 7.7 — Congruence for $\sum_{k=1}^n B_{n,k}^r B_{n+1,k}^s$

## Exact Primary Statement

From latest `0909.0307.src` (refreshed `--no-cache`, `v2` 2009-09-30 — post-acceptance version following `2009.07.005`; **17.2 yrs since v2 / 17.3 yrs since v1**; single `.tex` file; `\section` at L473 is commented out so L577 is Section 7; shared counter `\newtheorem{thm}{Theorem}[section]` at L19 with `conj` at L25; counting in Section 7: `7.1` L598, `7.2` L610, `7.3` L624, `7.4` L637, `7.5` L651, `7.6` L659, **`7.7` L671**):

- **Definition of $B_{n,k}$** (Section 1, L83–84):
  > Shapiro~\cite{Shapiro} introduced the *Catalan triangle* $(B_{n,k})_{n\geq k\geq 0}$, where $B_{n,k}:=\frac{k}{n}{2n\choose n-k}$ ($1\leq k\leq n$)

- **`Conjecture 7.7`** (L671–682, unlabelled):
  > Let $n,r,s\geq 1$ such that $r\not\equiv s\pmod 2$. Then
  > $$\sum_{k=1}^n B_{n,k}^{r}B_{n+1,k}^{s} \equiv \begin{cases} \displaystyle {2n\choose n}2^{\min\{r,s\}-1}, & \text{if } \begin{cases} r<s,\ n=2^a-2^b\ (b\geq 1) \\ r>s,\ n=2^a-1 \end{cases} \\ 0, & \text{otherwise.} \end{cases} \pmod{{2n\choose n}2^{\min\{r,s\}}}.$$

*(Guo–Zeng's numerical sanity examples at L617–622 match our $B_{n,k}$ verbatim: $\sum_{k=1}^7 B_{7,k}^3 = 354{,}331{,}692$ and $\sum_{k=1}^{12} B_{12,k}^3 = 96{,}906{,}387{,}191{,}038{,}334$.)*

## Target Outcome

**DISPROVED (`FALSE`)** unconditionally via the smallest counterexample $(n, r, s) = (6, 3, 4)$ ($n = 6 = 2^3 - 2^1$, $r < s$, $r \not\equiv s \pmod 2$), where
$$\sum_{k=1}^6 B_{6,k}^3 B_{7,k}^4 = 604{,}023{,}456{,}342{,}391{,}008 = 81{,}713{,}129{,}916{,}449 \cdot 7392 \equiv 0 \not\equiv 3696 \pmod{7392},$$
and via an elementary $2$-adic proof showing failure for **infinitely many pairs $(r, s)$** at $n = 6$: namely **every** odd $r \ge 3$ and **every** even $s > r$, where $v_2(S(6, r, s)) \ge r + 2 > r + 1 = v_2\bigl(\binom{12}{6} 2^{r-1}\bigr)$. (Additional failures occur at $(n, r, s) = (12, 3, 4)$ and $(14, 3, 4)$.)

## Gate 1 Novelty Receipt (2026-12-20, pre-claim)

- **Dedup:** `ls targets/ | grep -iE '0909\.0307|guo.*zeng'` → `0` hits; `grep -iE '0909\.0307|guo.*zeng.*catalan|catalan triangle' RESULTS.md` → `0` hits.
- **arXiv:** `tools/arxiv_fetch.py abs 0909.0307 --no-cache` and `eprint 0909.0307 --no-cache` confirm `v2` (2009-09-30) is latest. Live `export.arxiv.org` query returned `0909.0307v2` and `1701.07016v2` (Guo, *"Factors of sums involving $q$-binomial coefficients and powers of $q$-integers"*, `.src` fetched and read: cites `GZ2010` `Conjecture 7.5` only, no refutation of `7.7`).
- **OpenAlex & OpenCitations:** `OA:W2107413692` (`doi:10.1016/j.jnt.2009.07.005`, `cited_by_count: 33`); `OC v2` for `doi:10.48550/arXiv.0909.0307` → `0`; `OC v2` for `doi:10.1016/j.jnt.2009.07.005` → `17/17` citing DOIs retrieved and ALL `17` titles checked via single-work `OA` lookups! Key citing papers checked:
  - Pan–Sun `W2100372665` (*J. Number Theory* 2010, `10.1016/j.jnt.2010.06.007`, `0909.4945`): proves `Conjecture 7.1` (`conj:alpha`).
  - Guo–Krattenthaler `W1982210080` (*J. Number Theory* 2014, `10.1016/j.jnt.2013.08.012`, `1301.7651`): $\binom{an+bn}{an}$ vs $bn+1$.
  - Miana–Ohtsuka–Romero `W2276040025` (*Discrete Math.* 2017, `10.1016/j.disc.2017.05.006`, `1602.04347`): sums of squares/cubes of Catalan triangle numbers.
  - Guo–Lian `W2963449831` (*J. Difference Equ. Appl.* 2018, `10.1080/10236198.2018.1501041`, `1806.02685`): proves two Miana et al. (2017) conjectures.
  - Brian Y. Sun `W2802582926` (*Ramanujan J.* 2019, `10.1007/s11139-018-0001-3`): WZ method binomial sums.
  - None of the 17 OC citers refute `Conjecture 7.7` (remaining 12 titles are unrelated moments/Riordan/ballot-matrix/Bernoulli/q-Catalan identities).
- **Local / GH / FS / ZN / HX / HAL / Web:**
  - `tools/novelty_grep.py` → `0` hits on `0909.0307`/`jnt.2009.07.005`/`B_{n+1,k}`; `isitsolved_watch.py query "0909.0307"` → `{}` (note HTTP 500 on endpoint during call).
  - `api.github.com/search/{repositories,issues}`: `"0909.0307"` `0/0`, `"jnt.2009.07.005"` `0/0`.
  - `api.figshare.com/v2/articles/search` (POST): `0`.
  - `zenodo.org/api/records`: `"0909.0307"` `0`.
  - `hexagonmath.org/api/v1/works` (single-keyword `d["works"]`): `ballot` `6` (unrelated), `Catalan` `20` (unrelated), `Guo` `20` (unrelated).
  - `HAL`: `hal-00943710v1` (author deposit of same 2010 *JNT* paper, 2014-02-08).
  - `search_web`: 5 queries (title, `10.1016/j.jnt.2009.07.005`, `B_{n,k}` `B_{n+1,k}`, `Conjecture 7.7`, Pan–Sun / Guo–Krattenthaler / Brian Sun) — zero disproofs found.

### Disclosed Residuals (for Gate 2/3)
- Published *JNT* **130**(1):172–186 (2010) VoR is paywalled (Elsevier) and unread; `arXiv:0909.0307v2` (2009-09-30, post-acceptance) is the audited primary text (`hal-00943710v1` metadata checked).
- `OA filter=cites:` daily IP `HTTP 429` active (`OA:W2107413692` reports `33` citations vs `17` enumerated in `OC v2`; the remaining `16` citers and `S2`/`CR` [both `429` here] should be checked during Gate 2/3).
- `isitsolved_watch.py` returned HTTP 500 on live API call (local snapshot returned `{}`).
- `OA` abstracts absent for several older paywalled citers (`W2276040025`, `W2100372665`, `W2802582926`, `W2600967331`, `W1982210080`).
- `HX Catalan` / `HX Guo` returned page-1 `20` hits only.
