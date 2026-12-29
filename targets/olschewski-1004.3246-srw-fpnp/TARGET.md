---
source: arXiv:1004.3246v2 [cs.FL; cs.CC] (Olschewski & Ummels, MFCS 2010, LNCS 6281), main.tex lines 80-84 & 528-541, appendix.tex lines 62-135
status: reported
reported_utc: "2026-12-29T08:00:46Z"
owner: scout-2
started: "2026-12-22T21:53:45Z"
updated: "2026-12-22T21:55:00Z"
identifiers:
  - "arXiv:1004.3246"
  - "arXiv:1004.3246v2"
  - "doi:10.1007/978-3-642-15155-2_50"
  - "OA:W1491451231"
---

# `olschewski-1004.3246-srw-fpnp`

## Verbatim Primary-Source Statement

- **Source:** Jörg Olschewski and Michael Ummels, *The Complexity of Finding Reset Words in Finite Automata*, `arXiv:1004.3246v2` [cs.FL; cs.CC], v1 submitted `2010-04-19`, v2 revised `2010-06-23` (16.68 yr old); published in *MFCS 2010*, LNCS 6281, `doi:10.1007/978-3-642-15155-2_50`.
  - arXiv `Comments:` metadata: `"16 pages, revised version"`.
- **Open problem (`main.tex`, lines 80–84; restated lines 528–541):**
```latex
For the more general problem of computing a shortest reset word (not only its
length), we prove membership in \FPNP, the functional analogue of \PNP.
While our lower bound of \FPNPlog on computing the length of a shortest reset
word carries over to this problem, we leave it as an open problem whether
computing a shortest reset word is also \FPNP-hard.
```
- **Restatement (`main.tex`, lines 528–541):**
```latex
For the potentially harder problem of computing a shortest reset word (not only
its length), we can only prove membership in \FPNP, the class of all search
problems that are solvable in polynomial time using an oracle for a problem
in \NP (without
any restriction on the number of queries). Of course, hardness for
\FPNPlog carries over from our previous result. We have not been able to close
the gap between the two bounds. To the best of our knowledge, the same situation
occurs e.g.\ for \MAXSAT, where the aim is to find an assignment of a given
Boolean formula that satisfies as many clauses as possible.

\begin{theorem}
The problem of computing a shortest reset word is in \FPNP and hard for
\FPNPlog.
\end{theorem}
```
- **Definition of $\mathrm{FP}^{\mathrm{NP}[\log]}$ (`main.tex`, lines 351–354):**
```latex
class \FPNPlog of all problems that are solvable by a polynomial-time algorithm
with access to an oracle for a problem in \NP where the number of queries is
restricted to $\Oh(\log n)$.
```
- **Definition of search problem and reduction (`appendix.tex`, lines 64–74 & 107–117):**
```latex
Formally, a \emph{search problem} is a binary
relation $R\subseteq\Sigma^*\times\Sigma^*$.
If $(x,y)\in R$, we say that $y$~is a \emph{solution} for~$x$ (wrt.~$R$).
...
Formally, a reduction
from a search problem $R\subseteq\Sigma^*\times\Sigma^*$ to another search
problem $S\subseteq\Sigma^*\times\Sigma^*$ consists of two
polynomial-time computable functions $f\colon\Sigma^*\to\Sigma^*$ and
$g\colon\Sigma^*\times\Sigma^*\to\Sigma^*$ such that the
following two conditions hold for every $x,y\in\Sigma^*$:
\begin{itemize}
  \item If $x$~has a solution wrt.~$R$, then $f(x)$~has a solution wrt.~$S$.
  \item If $y$ is a solution for~$f(x)$ wrt.~$S$, then $g(x,y)$ is a solution
for~$x$ wrt.~$R$.
\end{itemize}
```

## Settlement Summary

**NO (conditional on standard structural-complexity separations):** Under the paper's exact search-problem reduction (`appendix.tex` L107–117) — and even under arbitrary polynomial-time **non-adaptive (parallel)** Turing reductions making $t = \mathrm{poly}(n)$ parallel calls to `F-SRW` — computing a shortest reset word (`F-SRW`) is **not** $\mathrm{FP}^{\mathrm{NP}}$-hard unless $\Delta_2^{\mathrm{p}} = \Theta_2^{\mathrm{p}}$ ($\mathrm{P}^{\mathrm{NP}} = \mathrm{P}^{\mathrm{NP}[O(\log n)]} = \mathrm{P}^{\mathrm{NP}_{||}}$), and in fact unless $\mathrm{FP}^{\mathrm{NP}} = \mathrm{FP}^{\mathrm{NP}_{||}}$ (hence also $\mathrm{NPMV} \subseteq_c \mathrm{FP}^{\mathrm{NP}_{||}}$ and $\mathrm{FNP} \subseteq_c \mathrm{FP}^{\mathrm{NP}_{||}}$). The proof is completely self-contained, including the greedy $\frac{n(n-1)^2}{2}$ reset-word length bound, the polynomial-time pair-graph synchronizability test, and the Buss–Hay census reduction $\mathrm{P}^{\mathrm{NP}_{||}} = \mathrm{P}^{\mathrm{NP}[O(\log n)]}$. (By contrast, under unrestricted *adaptive* polynomial-time Turing reductions, `F-SRW` is trivially $\mathrm{FP}^{\mathrm{NP}}$-complete since `SHORTEST-RESET-WORD` is $\mathrm{DP}$-complete.)

## Gate 1 Novelty Check (UTC: `2026-12-22T21:52Z`)

- **`targets/` collision check:** `ls targets/ | grep -iE "1004\.3246|olschewski|ummels|reset.*word|shortest.*reset"` → **0 hits**.
- **`tools/novelty_grep.py`:** `"1004.3246" "Olschewski" "Ummels" "shortest reset word"` → 4 lines in `watch/snapshots/watch-3/oa-recheck-batchA-2026-12-21.md` (unrelated Rodaro 2018 & Szykuła 2017 reset-length upper bounds).
- **`tools/isitsolved_watch.py query --no-fail`:**
  - `1004.3246`, `Olschewski`, `Ummels`: `{}` (0 hits).
  - `shortest reset word`: `IIS-O-1319` (Černý Conjecture) + `9941af4323d4` (reset-threshold bounds; unrelated).
  - `FP^NP`: `IIS-O-7340` (`FP = #P from P = NP`) + 2 unrelated reports.
- **`tools/arxiv_fetch.py query`:**
  - `'all:"shortest reset word" AND (all:"FP" OR all:"Delta_2" OR all:"Theta_2" OR all:"Olschewski" OR all:"Ummels")'` → `1` hit (`1004.3246v2` itself).
  - `'all:"Olschewski" AND all:"Ummels"'` → `2` hits (`1004.3246v2`, `1102.3615v2` parity games).
  - `'all:"F-MAXSAT" OR (all:"MAXSAT" AND all:"Theta_2") OR (all:"optimal assignment" AND all:"P^NP[log]")'` → `0` hits.
- **OpenCitations v2 (`doi:10.1007/978-3-642-15155-2_50`):** `24` citers enumerated via CrossRef titles (2011–2025: Berlinkov, Kisielewicz, Szykuła, Gusev, Vorel, Rodaro, Volkov, etc.); all concern reset-length bounds, approximability, Eulerian/cyclic/planar/nested-word/PDA automata, or heuristics — **0** titles concern `FP^NP`-hardness or $\Delta_2^{\mathrm{p}}/\Theta_2^{\mathrm{p}}$ collapse.
- **OpenAlex:** `OA:W1491451231` (`cited_by_count: 64`, `2025: 2`, `2024: 0`, `2023: 2`, `2022: 4`, `0` in `2026`).
- **CrossRef, DataCite, Zenodo, HAL, GitHub Issues, Palomar, Figshare:**
  - CrossRef (`shortest reset word FPNP OR Delta_2 OR Theta_2`): top 5 hits unrelated (`2011–2018` + `1970`).
  - DataCite (`"shortest reset word"`): `17` records, none on `FP^NP`.
  - Zenodo (`"Olschewski" "Ummels"` `83`, `"shortest reset word" "FP^NP"` `18`): top hits unrelated noisy matches.
  - HAL: `numFound: 0`.
  - GitHub unquoted issues: `1004.3246` (`0`), `Olschewski Ummels` (`0`), `shortest reset word FPNP` (`1` unrelated `trureturing-books#3967`).
  - Palomar CC0 API (`rev=3886`, `3908` results): `0` matches for `1004.3246`/`olschewski`/`ummels`/`reset word`/`synchronizing`.
  - Figshare (`"shortest reset word"`): `5` noisy unrelated hits.
- **Residuals (not covered by this bounded search):** `S2` returned HTTP `429`; `HexagonMath` DNS lookup failed; `OA filter=cites:` not queried (rate-limited until `~2026-12-23T04:40Z`); LNCS Springer VoR and full texts of the 24 OC citers (especially `10.1007/978-3-662-48057-1_19`, `10.1007/978-3-662-48057-1_8`, `10.1007/978-3-319-09698-8_6`, `10.4213/rm10005e`) not full-text read.
