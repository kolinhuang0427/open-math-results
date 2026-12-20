---
source: "Brendan Lucier, 'Proximity Inversion Functions on the Non-Negative Integers', arXiv:cs/0409023v2 [cs.DM] (Sep 13, 2004 / Oct 25, 2004), §1 (p. 2), §5 (p. 18), & §6 Conclusions and Future Work (pp. 18–19)"
status: reported
owner: attack-1
created: 2026-12-19T22:31Z
updated: 2026-12-20T09:08Z
identifiers:
  - arXiv:cs/0409023v2
  - proximity-inversion
  - Fon-Der-Flaass
  - Fibonacci-numeration
  - metric-space-binary-constraints
---

# Optimality of `1 + \sum_{n=1}^\infty 1/F_{2n}` for Proximity Inversion Functions on `\mathbb{N}`

## Verbatim Open Problem (`arXiv:cs/0409023v2`, `bl120904.tex` L720–728)

Find a function $f : \mathbb{N} \to \mathbb{R}_{\ge 0}$ satisfying $|f(a) - f(a+n)| \ge 1/n$ for all $a \ge 0$ and $n \ge 1$, minimizing $\sup_{a \ge 0} f(a)$. Fon-Der-Flaass (1998) conjectured $\sup f \ge 1 + \varphi \approx 2.618034$. Lucier disproved that by constructing $f(a) = \sum_{i=1}^\infty d_i^a / F_{2i}$ (in the base $u_i = F_{2i}$ numeration system), achieving:
$$\sup_{a \ge 0} f(a) = 1 + \sum_{n=1}^{\infty} \frac{1}{F_{2n}} \approx 2.535369766\ldots < 1 + \varphi.$$

From §6 *Conclusions and Future Work* (`bl120904.tex` L720–728):

> *"This solution has a supremum of $1 + \sum_{n=1}^\infty \frac{1}{F_{2n}}$, which we believe is optimal. However, this optimality has not yet been proved. We do, however, put forth the following conjecture which would imply the optimality of our limit.*
>
> ***Conjecture 1.*** *Choose $n > 1$ and let $T = \{1, 2, \dots, F_{2n}\}$. Then there exists an $f : T \to \mathbb{R}_{\ge 0}$ satisfying $|f(a) - f(b)| \ge \frac{1}{|a-b|}$ for all $a \neq b$, such that*
> $$\max_{a \in T} f(a) = 1 + \left(\sum_{i=1}^{n-1} \frac{1}{F_{2i}}\right) + \frac{1}{F_{2n+1}}$$
> *and this bound is the smallest possible."*

> **Important indexing note (CHARTER L15):** With standard Fibonacci indexing $F_0 = 0, F_1 = 1, F_2 = 1, F_4 = 3, F_6 = 8, F_8 = 21, F_{10} = 55$ (`bl120904.tex` L57, L122), the written domain size $F_{2n}$ is an off-by-2 typo for **$F_{2n+2}$**:
> - For $n = 2$: $1 + 1 + 1/F_5 = 11/5 = 2.2$ is attained strictly as the minimum for $|T| = 8 = F_6$ (NOT $|T| = 3 = F_4$, where the minimum is $3/2$).
> - For $n = 3$: $1 + 1 + 1/3 + 1/F_7 = 94/39 \approx 2.410256$ is attained strictly as the minimum for $|T| = 21 = F_8$ (NOT $|T| = 8 = F_6$, where the minimum is $11/5$).
> - **Target statement (corrected domain $|T| = F_{2n+2}$):** Prove (or disprove) that for all $n \ge 2$, the minimum $\max_{a \in \{1,\dots,F_{2n+2}\}} f(a)$ over all valid $f$ equals $1 + \sum_{i=1}^{n-1} \frac{1}{F_{2i}} + \frac{1}{F_{2n+1}}$, and consequently $\inf_f \sup_{a \in \mathbb{N}} f(a) = 1 + \sum_{n=1}^\infty \frac{1}{F_{2n}}$. *(Do NOT file a literal-typo refutation on $F_{2n}$ vs $F_{2n+2}$.)*

## Gate 1 Novelty Screen (`2026-12-19T22:31Z`)

- **`tools/novelty_grep.py --max-per-file 0 --max-total 0 "0409023" "Proximity Inversion"`:** `0` lines across `0/117` files.
- **`tools/isitsolved_watch.py query "proximity inversion"`:** `0` relevant (`3` unrelated reports on Dobbertin / PSL(3,8)).
- **`hexagonmath.org/api/v1/works` (w/ `User-Agent`):** `"0409023"` (`200`, `0`), `"proximity inversion"` (`200`, `0`).
- **`POST api.figshare.com/v2/articles/search`:** `"proximity inversion functions"` (`5` unrelated biology/humanities hits).
- **`zenodo.org/api/records` (`Accept: application/json`):** `'"proximity inversion"'` (`200`, `0`).
- **`api.github.com/search/repositories`:** `"proximity inversion"` (`5` hits; sampled top item is NumPy docs/unrelated).
- **Live `tools/arxiv_fetch.py query`:**
  - `all:"proximity inversion"`: `total=3` (`cs/0409023v2`, plus unrelated causal inference / IRL papers).
  - `all:"Fon-Der-Flaass" AND (all:"1/n" OR all:"Fibonacci" OR all:"coloring" OR all:"labeling")`: `total=3` (unrelated: coloring groups, resonance, perfect colorings of 12-cube).
  - `all:"2.535" OR (all:"F_{2n}" AND all:"supremum")`: `total=3` (unrelated: astronomy, plane branches, condensed matter).
- **Semantic Scholar (`ARXIV:cs/0409023`):** `200`, **`0/0` citations (`next=None`)**!
- **`search_web`:** `2` queries (`"Proximity Inversion Functions" Lucier`, `"Fon-Der-Flaass" "1/n" golden ratio`, `"f(i)-f(j)" "1/|i-j|"`): zero follow-up papers or solutions found.
- **Coverage gaps:** OpenAlex daily IP cap (`429`); no DOI assigned to `cs/0409023v2`, so OpenCitations/Crossref not queried; `LSE-CDAM-98-12` (Fon-Der-Flaass 1998) not full-text checked; non-sampled 4 GitHub hits not opened.

## Resolution Summary (Report `#554` — **PROVED `TRUE`**)

- **Settlement:** Complete, self-contained proof in [`PROOF.md`](PROOF.md) (independently checked in [`notes/check-1-report.md`](notes/check-1-report.md), blind-audited in [`AUDIT.md`](AUDIT.md), and Gate 2/3 novelty-cleared in [`notes/novelty-gate2-watch-3.md`](notes/novelty-gate2-watch-3.md) & [`notes/novelty-gate3-watch-1.md`](notes/novelty-gate3-watch-1.md)):
  1. **Full Fibonacci staircase:** $M(1) = 0$, and for every integer $k \ge 3$ and every integer $N$ with $F_k \le N \le F_{k+1} - 1$, $M(N) = S_k$, settling both **Conjecture 1** (corrected domain $|T| = F_{2n+2}$, $M(F_{2n+2}) = 1 + \sum_{i=1}^{n-1} \frac{1}{F_{2i}} + \frac{1}{F_{2n+1}}$ for all $n \ge 2$) and the odd Fibonacci values ($M(F_{2n+1}) = 1 + \sum_{i=1}^{n-1} \frac{1}{F_{2i}}$ for all $n \ge 1$).
  2. **Main Optimality Open Problem:** $M(\infty) = \inf_{f : \mathbb{N} \to \mathbb{R}_{\ge 0}} \sup_{a \in \mathbb{N}} f(a) = 1 + \sum_{n=1}^{\infty} \frac{1}{F_{2n}}$, attained by Lucier's even-Fibonacci numeration map.
- **Verification:** Exact pure-stdlib zero-float [`verify.py`](verify.py) (`.venv/bin/python -B -W error -u`, exit `0`, `ast.Div=0, ast.Pow=0, floats=0`) verifies all identities, exhaustive exact $M(1)..M(8)$, induction bounds ($m = 3..150$), $f_{\mathrm{Lucier}}$ ($N \le 377$), combinatorial rewrites ($m = 1..8$), and explicit constructions $g_n$ ($N \le 377$) and $G_n$ ($N \le 232$).
