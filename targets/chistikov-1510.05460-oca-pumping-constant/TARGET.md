---
source: arXiv:1510.05460v5
status: reported
owner: scout-5
updated: "2026-12-21T22:32:28Z"
identifiers:
  - "arXiv:1510.05460v5"
  - "doi:10.23638/LMCS-15(1:19)2019"
  - "doi:10.1007/978-3-662-49630-5_27"
  - "doi:10.48550/arXiv.1510.05460"
  - "OA:W2919155194"
  - "OA:W2215731810"
---

# Quadratic Upper Bound for the Pumping Constant of One-Counter Languages (Chistikov et al., 2015 / LMCS 2019)

- **Authors:** Dmitry Chistikov, Wojciech Czerwiński, Piotr Hofman, Michał Pilipczuk, Michael Wehar
- **Title:** *Shortest paths in one-counter systems*
- **Primary source:** `arXiv:1510.05460v5` (`lmcs-master.tex`, submitted 2015-10-19 v1, revised 2019-03-04 v5; `Comments: "28 pages, 2 figures"`; `Journal-ref: "Logical Methods in Computer Science, Volume 15, Issue 1 (March 5, 2019) lmcs:4037"`; `cs.FL; cs.LO`).
- **Age:** 11.2 years (2015–2026).

## Exact Primary Statement (verbatim from `lmcs-master.tex`)

**Definitions (`lmcs-master.tex`, L2376–2405, Section `\ref{s:pumping-constant}`):**
```tex
Indeed, consider the following forms of the \df{pumping lemma},
stated for one-counter automata (OCA):
For every OCA~\OCA
there exist nonnegative constants $N_1, \ldots, N_4$
for which the following statements hold (for $i = 1, 2, 3, 4$, respectively):
each word $w$ of length at least~$N_i$ in the language $L$ of \OCA
has a decomposition $w = x u y v z$ with $\len(u) + \len(v) > 0$
such that
\begin{equation*}
\begin{array}{ll}
(i = 1) & x y z \in L, \\
(i = 2) & x u^n y v^n z \in L \text{\ for all\ } n \ge 1, \\
(i = 3) & x u^n y v^n z \in L \text{\ for all\ } n \ge 0, \\
(i = 4) & \text{for some $k, \ell \ge 1$ it holds that
$x u^{1 + k n} y v^{1 + \ell n} z \in L$ for all $n \ge 0$.}
\end{array}
\end{equation*}
```
*(Here $N_i$ are the smallest such constants for an $n$-state OCA $\mathcal{O}$ with counter updates in $\{-1,0,+1\}$ and zero tests, with $N_3 = \max(N_1, N_2)$, $N_2 \ge N_4 = O(n^2)$, lower bound $N_i = \Omega(n^2)$ for all $i$, and previously known upper bound $N_i = O(n^3)$ — Claims `\ref{c:disc1}`–`\ref{c:disc4}`, L2413–2435.)*

**Open Problems (`lmcs-master.tex`, L2453–2464 & L2536–2539):**
```tex
The optimal choice of $N_1$, $N_2$, and $N_3$ presents an open
problem. For $N_1$, the reason that the technique from the present paper fails to deliver
a quadratic upper bound is as follows: we not only remove fragments
of the path, but also, crucially, insert several additional copies of positive
and negative cycles, as well as auxiliary paths in the middle of the computation.
In fact, our core ``unpumping modulo $\gcd(\cdot, \cdot)$'' technique may need
to first insert fresh copies of cycles in order to shorten the path.
This goes beyond subsequence-oriented unpumping and seems to be incompatible
with it. In fact, it is not known if an even weaker version of the pumping
lemma, one that permits arbitrary removal of subpaths, allows a subcubic
pumping constant. A positive answer to this question could lead to a new
proof of our main result.
```
```tex
\item
Is there a quadratic upper bound for the pumping constant
for one-counter languages? See Section~\ref{s:pumping-constant}
for discussion.
```

*(Note: settling **either** $N_1 = O(n^2)$ / $N_2 = O(n^2)$ / $N_3 = O(n^2)$ **or** constructing an $\omega(n^2)$ / $\Omega(n^3)$ family for $N_1$, $N_2$, or $N_3$ — or even the weaker subsequence-unpumping bound — directly answers this exact open question!)*

## Gate 1 Novelty Receipt (`2026-12-21T17:03Z`)

- **`tools/novelty_grep.py`:** `0` hits for `"1510.05460"`, `"pumping constant"`.
- **`tools/isitsolved_watch.py`:** timed out (`Errno 60` contacting `isitsolved.com`, transient residual).
- **Semantic Scholar (`ARXIV:1510.05460/citations`):** **`25/25`** (`next=None`) through Nov 2026 (`2611.18175`, `2611.16779`, `2503.04525`, `2502.13916`, `2501.14725`, `2411.08815`, `2408.11908`, etc.) — zero papers resolving the one-counter pumping constant $N_1, N_2, N_3$ gap.
- **OpenCitations v2 (`doi:10.23638/lmcs-15(1:19)2019`):** `7` citations indexed (residual: verify LMCS paper-number DOI at Gate 2).
- **DataCite (`api.datacite.org/dois`):** `"1510.05460" OR ("pumping constant" AND "one-counter")` → `0` hits.
- **Zenodo (`zenodo.org/api/records`):** `"1510.05460"` → `0` hits (verified cleanly in R1 audit without stray query tokens).
- **GitHub Issues API:** `"1510.05460"` → `0` hits.
- **`search_web`:** confirms only the $O(n^2)$ shortest-path bound from `1510.05460` is cited; no $O(n^2)$ or $\omega(n^2)$ bound for $N_1, N_2, N_3$ found.

## Settlement (`status: reported`, `#670`)
See [PROOF.md](PROOF.md) and [verify.py](verify.py): **DISPROVED** any quadratic (or $o(n^3)$) upper bound for both $N_2$ and the usual pumping constant $N_3 = \max(N_1, N_2)$ of one-counter languages. For every $p \ge 3$, an explicit deterministic $\varepsilon$-free $6$-letter OCA $\mathcal{O}_p$ with $n = 5p - 4$ states (where $F \times \{0\}$ and $F \times \mathbb{N}$ coincide) accepts a word $w_p$ of length $2p^3 - 5p^2 + 5p > n^3 / 63$ with no decomposition $w_p = xuyvz$ ($|u|+|v|>0$) satisfying $x u^2 y v^2 z \in L(\mathcal{O}_p)$. Hence $N_2(n) = \Theta(n^3)$ and $N_3(n) = \Theta(n^3)$ (answering Open Problem 5 in the negative; $N_1$ alone and subsequence-unpumping remain explicitly unclaimed).

## Attack-Angle Summary
See [scout-5-probe.md](notes/scout-5-probe.md). Note the **exact** contrast with `N_4`: `N_1` (unpumping) forbids inserting auxiliary cycles, and `N_2` (simultaneous pumping $x u^n y v^n z$ for all $n \ge 1$) requires the **effects** of $u$ and $v$ to cancel **identically** ($\Delta(u) + \Delta(v) = 0$) while preserving nonnegativity! **Super promising falsification route for $N_1$ and $N_2$:** construct an $n$-state OCA accepting a word of length $\Omega(n^3)$ (or $\Omega(n^{2+\varepsilon})$) where a hill-valley sequence uses coprime ascending/descending cycle lengths $A \approx n$, $-B \approx -n$ with state-tagged letters forcing `u` and `v` to match on $\Delta(u) = -\Delta(v)$ **or** breaking the hill height — testable directly via exact Python integer simulation on small $n$!
