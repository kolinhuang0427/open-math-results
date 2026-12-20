source: arXiv:0909.0307v2 (2009-09-30; v1 2009-09-02; 17.2 yrs v2 / 17.3 yrs v1); published J. Number Theory 130(1):172-186 (2010), doi:10.1016/j.jnt.2009.07.005
status: reported
owner: scout-1
updated: 2026-12-20T16:18:00Z
identifiers: arXiv:0909.0307v2; doi:10.1016/j.jnt.2009.07.005; OA:W2107413692; hal-00943710v1; Conjecture 7.6

# Target: Guo–Zeng (2009/2010) — Conjecture 7.6

## Primary Source & Exact Statement

- **Authors:** Victor J. W. Guo and Jiang Zeng
- **Title:** *Factors of binomial sums from the Catalan triangle*
- **Preprint:** `arXiv:0909.0307v2` (`v1`: `2009-09-02`, `v2`: `2009-09-30`, `tools/.arxiv_cache/eprint/0909.0307.src`, 849 lines).
- **Published record:** *Journal of Number Theory* **130**(1) (2010), 172–186, `doi:10.1016/j.jnt.2009.07.005`, `OA:W2107413692`, `hal-00943710v1`. (VoR paywalled; primary statement quoted verbatim from `arXiv:0909.0307v2`, matching the audited source of sibling report `#589`.)
- **Section & counter verification:** `\section` at `L473` is commented out (`%\section{Some miscellaneous results}`), so `\section{Concluding remarks and open problems}` at `L577` is **Section 7**. Under the shared `[thm]` counter (`L19–L25`: `\newtheorem{thm}{Theorem}[section]`, `\newtheorem{conj}[thm]{Conjecture}`), `L598, L610, L624, L637, L651` are Conjectures `7.1`–`7.5`, and `L659–L669` is **`Conjecture 7.6`**.
- **Definition (`L83–L84`):** $B_{n,k} := \frac{k}{n}\binom{2n}{n-k}$ for $1 \le k \le n$ (Shapiro's Catalan triangle).

### Verbatim Statement (`0909.0307.src`, lines 659–669)

```latex
\begin{conj}Let $n,r,s\geq 1$ such that $r\not\equiv s\pmod 2$. Then
$$
\sum_{k=1}^n B_{n,k}^{r}B_{2n,k}^{s}
\equiv
\begin{cases}
\displaystyle {4n\choose n}2^{\min\{2r,s\}-2},&\text{if $n=\frac{2^a(2^{2b+1}+1)}{3}$,}\\[5pt]
0,&\text{otherwise.}
\end{cases}
\mod{{4n\choose n}2^{\min\{2r,s\}-1}}.
$$
\end{conj}
```

## Verdict

**FALSE unconditionally on BOTH branches** (see [PROOF.md](PROOF.md) and [verify.py](verify.py)):
1. **`if` branch:** fails at $(n, r, s) = (1, 1, 4)$ ($16 \equiv 0 \not\equiv 4 \pmod 8$), for all odd $r \ge 1$ and even $s > 2r$ at $n = 1$, and also for non-$n=1$ triples $(2,1,4), (3,1,2), (4,1,4), (6,1,2), (8,1,4), (11,1,2), (12,1,2)$.
2. **`otherwise` branch:** fails at $(n, r, s) = (7, 2, 1)$ ($2{,}933{,}852{,}793{,}300 \equiv 592{,}020 \not\equiv 0 \pmod{1{,}184{,}040}$), for all even $r \ge 2$ and $s = 1$ at $n = 7$ (via $S(7,r,1) \equiv 4 \not\equiv 0 \pmod 8$ while $8 \mid \binom{28}{7}$), and also at $(14,2,1), (15,2,1)$.

## Gate 1 Novelty & Dedup Receipt (`2026-12-20T16:15Z–16:18Z`)

- **Local dedup:** `ls targets/` & `grep RESULTS.md` show only sibling `#589` `targets/guo-zeng-0909.0307-conj77/` (`Conjecture 7.7`, which explicitly excludes `7.1`–`7.6`, `7.8`, `7.9`). Zero collision on `Conjecture 7.6`.
- **Reused audited `0909.0307v2` citation corpus from `#589` (`novelty-gate2-watch-3.md` `#1929`, `novelty-gate3-watch-2.md` `#1931`):** `CR 200` (`ref=19, upd=None`), `S2 34/34 next=None`, `OA W2107413692` (`cit=33`, re-checked `200 OK` today, still `33`), `13` citing arXiv `.src` scans (`1401.1108`, `1705.06236`, `1701.07016`, `1610.09737`, etc., plus `1305.2015`, `1305.2017`, `2503.05013`), `3` full OA PDFs (`chu2020`, `hujms2021`, `aims2023`), `HAL hal-00943710v1`.
- **Targeted `Conjecture 7.6` checks run today:**
  - Re-scanned all cached citing `.src` files (`1008.3316`, `1301.7651`, `1401.1108`, `1407.3533`, `1610.09737`, `1701.07016` [`L286–375` read directly: proves divisibility of Corollary `4.x` / `q`-super Catalan `7.5` analogue, zero refutation of `7.6`], `1705.06236`, `1806.02685`, `1808.05736`, `1305.2015`, `1305.2017`, `2503.05013`): **zero** hits on `7.6`, `B_{2n,k}`, or `2^{2b+1}`.
  - `tools/novelty_grep.py "0909.0307" "Conjecture 7.6" "B_{2n,k}"`: `0` hits.
  - `tools/isitsolved_watch.py query "0909.0307"`: `{}`.
  - `GitHub API` (`repositories` & `issues`): `"0909.0307"` (`0`/`0`), `"Catalan triangle" "7.6"` (`0`/`0`), `"Guo" "Zeng" "7.6"` (`0` repos / `60` generic daily arXiv feed issues, top 5 unrelated).
  - `Figshare POST /v2/articles/search`: `"0909.0307"` (`5` hits inspected, all unrelated biology/chemistry/engineering), `"Factors of binomial sums from the Catalan triangle"` (`0`).
  - `Zenodo`: `"0909.0307"` (`0`), `"B_{2n,k}"` (`0`).
  - `HexagonMath` (`api/v1/works?q=Catalan`): `200 OK`, `20` works, `0` hits (`7/7` full paginated HX sweep already done in `#589`).
  - Live `arXiv API`: `all:"Catalan triangle" AND all:"4n"` → `0` hits.
  - `search_web`: `0` hits for any disproof/counterexample of `Conjecture 7.6`.

### Disclosed Residuals

- `OpenAlex filter=cites:` daily IP `HTTP 429` active (single-work `OA W2107413692` `200 OK`, `cit=33`; `S2 34/34 next=None` closed in `#589`).
- `S2` live call today returned `HTTP 429` (using `#589`'s closed `34/34 next=None` snapshot; `OA cit=33` unchanged).
- Published *JNT* **130**(1):172–186 (2010) VoR and 5 paywalled citers (`10.1007/s13398-026-01867-9`, `10.1007/s11139-018-0001-3`, `10.1016/j.jnt.2017.02.005`, `10.1016/j.jnt.2010.01.018`, `10.1016/j.dam.2011.10.016`) unread full-text (`CR upd=None`, `OA retr=False` in `#589`).
- `hal-00943710v1/document` (`404`) and `10.37236/3701` PDF timeout (JATS abstract read in `#589`).
- Non-claims: Conjectures `7.1`–`7.5`, `7.8`, `7.9` (and `#589`'s `7.7`) are outside scope; no complete classification of all counterexample triples $(n, r, s)$ is claimed.
