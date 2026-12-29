---
source: "arXiv:cs/0204002v1 (Erik D. Demaine, Martin L. Demaine, Helena A. Verrill, Coin-Moving Puzzles, More Games of No Chance, MSRI/CUP 2002), Section 4.4 (Labeled Coins), coins.tex L1419-1455"
status: reported
reported_utc: 2026-12-29T07:33:00Z
owner: scout-2
updated: 2026-12-29T07:25:00Z
identifiers:
  - "arXiv:cs/0204002v1"
  - "doi:10.1017/9781316135167.030"
  - "OA:W1560858198"
---

# Target: Labeled Coin Swapping with Two Extra Coins on the Square Grid

## Source Metadata
- **Title:** *Coin-Moving Puzzles*
- **Authors:** Erik D. Demaine, Martin L. Demaine, Helena A. Verrill
- **arXiv:** `cs/0204002v1` (Submitted on 31 Mar 2002; `Comments:` *"25 pages, 33 figures. To appear in the book More Games of No Chance edited by Richard Nowakowski and published by MSRI"*)
- **Published:** *More Games of No Chance*, MSRI Publications / Cambridge University Press, pp. 405–432, 2002-11-25, `doi:10.1017/9781316135167.030` (`OA:W1560858198`, `c=25`)
- **Primary archive:** `tools/.arxiv_cache/eprint/cs_0204002.src` (`SHA256: bd7f3ea61392fff6e2dd58efda64d8e55934078a64b0f9ad80429fcdc96ce9ef`)
- **Member file:** `coins.tex` (`L909-917`, `L1029-1061`, `L1419-1455`)

## Verbatim Problem Statement

Context — `Theorem \ref{square grid}` (`coins.tex:L909-917`):
```latex
\begin{theorem} \label{square grid}
On the square grid with the 2-adjacency restriction and unlabeled coins,
configuration $A$ can be re-arranged into configuration $B$ if there are coins
$e_1$ and $e_2$ such that $\span (A \setminus \{e_1, e_2\}) \supseteq \span (B
\setminus \{e_1, e_2\})$ and each $e_i$ is adjacent to two other coins in $B$
(excluding $e_1$ or $e_2$).
Furthermore, there is an algorithm to find such a re-arranging sequence using
$O(n^3)$ moves and $O(n^3)$ time, where $n$ is the number of coins.
\end{theorem}
```

Open problem — `Subsection \ref{Labeled Coins}` (`coins.tex:L1419-1455`):
```latex
\subsection{Labeled Coins}
\label{Labeled Coins}

We conjecture that Theorem \ref{square grid} holds even when coins are labeled,
subject to a few constraints.  The idea is that permutation of the coins is
relatively easy once we reach the canonical configuration.  Examples of methods
for swapping coins within one L are shown in Figure \ref{swap L}.  The top
figure shows how to swap a pair of coins when the canonical configuration is
nothing more than a canonical L.  The middle figure shows how to perform the
same swap when there are four additional coins.  Note that swapping the corner
coin 3 works in exactly the same way; indeed, this method works whenever the
coins to be swapped have two other coins adjacent to them, and there is another
valid destination.  The bottom figure shows how to swap one of the end coins,
which is more difficult.  This last method begins with moving the bend of the L
toward the end coin, and then works locally on the coins $1,2,3$.

\begin{figure}
\centerline{\includegraphics[scale=0.6]{swap_L.eps}}
\caption{\label{swap L}
  Three cases of swapping coins in the canonical configuration.
  The coins to be swapped have a thick outline.}
\end{figure}

One obvious constraint for these methods is that if there are no valid moves,
permutation is impossible.  Also, if the bounding rectangle of an L has width
or height $1$, then the two end coins of the L cannot be moved.  Subject to
these constraints, Figure \ref{swap L} proves that the coins in a single
connected component of the span, other than the extra coins $e_1$ and $e_2$,
can be permuted arbitrarily.

It only remains to show that a coin can be swapped with $e_1$ or $e_2$, which
implies that coins between different connected components of the span can be
swapped.  We have not proved this in general yet, but one illustrating example
is the puzzle in Figure \ref{swap5}, whose solution is shown in Figure
\ref{swap5 solution}.  The idea is that coins 2 and 4 are $e_1$ and $e_2$, and
so we succeed in swapping $e_2$ with coin 3.  A slight generalization of this
approach may complete a solution to the labeled coins.
```

(The canonical $L$ is defined in `coins.tex:L1029-1061` as the $\lceil (w+h)/2 \rceil$-coin chain starting at the top-left corner $(0, h-1)$, descending along the left edge $x=0$ to $(0,0)$, and continuing right along $y=0$ to $(w-1, 0)$, with consecutive pairs at distance $2$ except possibly the final pair at distance $1$ when $w+h$ is odd.)

## Step-0 Novelty Receipt (`2026-12-23T05:36Z–05:39Z`)
- `targets/`: `0` duplicates (`ls targets/ | grep -iE '0204002|verrill|coin-mov|labeled-coin'`).
- `tools/novelty_grep.py "0204002" "Coin-Moving" "Labeled Coins" "Verrill"`: `0` lines across `0/462` files.
- `tools/isitsolved_watch.py query --no-fail`: `0204002` `{}`, `Verrill` `{}`; `Demaine` returned unrelated `IIS-C-3490`/`IIS-C-2277`/`42193d96f705`; `coin-moving`/`labeled coins` returned only unrelated broad hits.
- `OpenAlex`: `OA:W1560858198` (`doi:10.1017/9781316135167.030`, `c=25`); `filter=cites:W1560858198` returned `HTTP 200`, `24/24` citers inspected by title. Relevant follow-up checked directly in cache:
  - `arXiv:2307.06767` (Galliot–Gravier–Sivignon, *An update on the coin-moving game on the square grid*, 2023; CUP 2025 `doi:10.1017/9781009565486.017`): `.tex` scanned — `label` hits are solely `\label`/enumerate options (`0` discussion of labeled coins, `0` proof of $e$-swapping). However, `2307.06767` **refutes the unlabeled `Theorem \ref{square grid}`** when $\operatorname{span}(A)$ splits into two separated components of $\operatorname{span}(B)$ (`coro_counterexample`, $n \ge 9$).
  - `OA` title search `A coin-moving game on graphs` (Galliot 2019 MSc thesis) defines both unlabeled and labeled versions; `search_web` found no settlement of the labeled $e$-swap problem.
  - `Zenodo 25070354` (2026) studies shortest-solution NP-hardness (unlabeled).
  - `arXiv:2610.09084` studies single-move labeled token routing (unrelated neutral-atom model).
- `HexagonMath`: `0204002` = `0`, `coin-moving` = `0`.
- `Zenodo`: `0` hits; `HAL`: `0` hits; `DataCite`: `1` unrelated GBIF hit (`10.15468/dl.mam7n7`); `GitHub issues`: `0` relevant hits; `CrossRef`: `HTTPError` on bibliographic query (`@check-3` confirmed `doi:10.1017/9781316135167.030` `200 OK`, pp. 405–432, `2002-11-25`).

## Verdict
- **Resolved ([PROOF.md](PROOF.md), verified by [verify.py](verify.py)):** **Complete YES** to the exact open $e$-swap and canonical-configuration permutation problem of `coins.tex:L1419-1455` across **every non-full DDV canonical density $|L| + 2 \le n_R \le wh - 1$** on every rectangle $R = [0, w-1] \times [0, h-1]$ with $w \ge 2, h \ge 2, \max(w, h) \ge 3$:
  - **Main Theorem ($n_R = |L| + 2$):** Full $S_{|L|+2}$ via explicit $O(w+h)$-move span-preserving $e$-swaps from every **sequentially $2$-adjacent** extra-coin placement $(p, q) \in (R \setminus L)^2$ (with full round-trip normalization and $\le 5$-move swap at standard $(s_1, s_2)$, $\le 9$ at any sequentially $2$-adjacent $(p, q)$).
  - **Theorem 2 ($n_R = wh - 1$) & Theorem 3 ($|L| + 3 \le n_R \le wh - 2$):** Full $S_{n_R}$ across every near-full and every intermediate DDV row-major canonical density (`coins.tex:L1053-1060`, `canonical.eps`).
  - **Proposition 3 (Sharp cross-component swaps):** Full round-trip swaps for $R_1 = 2 \times 2$ into any non-full canonical $R_2$ ($w_2, h_2 \ge 2, \max(w_2, h_2) \ge 3$, using the non-literal return refilling $s_1$ before $s_2$); $4$-move exact $3$-cycles $\gamma = (c \mapsto s_1 \mapsto s_2 \mapsto c)$ for $1 \times 4$ (and step-$1$ interior coins of even $1 \times k$), yielding exact transpositions $\gamma\sigma, \sigma\gamma$ (in $\le 9$ moves at standard $(s_1, s_2)$) plus a minimal $5$-move direct transposition when $s_2$ is independently $2$-adjacent (e.g., $2 \times 2$); exact swaps for every interior coin of every $1 \times k$ with $k \ge 6$ into any non-full canonical $R_2$ ($w_2, h_2 \ge 2, \max(w_2, h_2) \ge 3$); and for the sharp threshold $R_1 = 1 \times 5$ ($\ge 6$ moves necessary), exact $6$-move $3$-cycles + $R_2$ swaps whenever canonical $R_2$ has odd half-perimeter $w_2 + h_2$ or $n_{R_2} \ge |L_2| + 3$.
- **Exact small-component and parity obstructions also proved (Proposition 4):** Beyond Galliot–Gravier–Sivignon (`2307.06767`, unlabeled splitting, prior art NOT claimed here) and DDV's stated exceptions (no valid moves; $1 \times k$ endpoints):
  1. Non-$2$-adjacent extra coins on odd $w, h \ge 3$ ($p=(w-1,h-1), q=(w-2,h-2)$): in-degree $0$ ($3 \times 3$: $1/120$ perm across $11,061$ states), showing sequential $2$-adjacency is necessary.
  2. Single full $2 \times 2$ ($1$ state) and $(R_1 = 2 \times 2, R_2 = 2 \times 2)$ ($1,248$ states, $24/720$ perms preserving three diagonal pairs).
  3. **Infinite Even-Half-Perimeter Bottleneck Obstruction:** For $R_1 = 1 \times 3$ or $R_1 = 1 \times 5$ (canonical $L_1$) paired with **any** rectangle $R_2 = w_2 \times h_2$ ($w_2, h_2 \ge 2$) of even half-perimeter $w_2 + h_2 = 2m$ holding exactly $m + 2$ coins, every coin of $L_1$ (including interior $(0, 2)$ of $1 \times 5$) has orbit size $1$ in the reachable permutation group fixing the occupied set $C$ under all valid $2$-adjacent move sequences (e.g., `1x3+2x2`: $52$ states, $4$ perms; `1x5+2x2`: $10,716$ states, $4$ perms, orbits $[1,1,1,2,2,2,2]$).

## Verification Receipt & Artifact SHA-256 Checksums

**Command:**
```sh
.venv/bin/python -B -W error -u targets/demaine-cs0204002-labeled-coins/verify.py
```

**Exit code:** `0` (`stderr`: empty; pure stdlib `collections.deque` + `itertools.combinations`, zero floats, zero `Div`/`FloorDiv`/`Pow`/`Mod`)

**Verbatim stdout:**
```text
Suite 1 PASS: Lemma 1 (2x3 5-coin full S_5, 120/120 perms, 720 span-preserving states)
Suite 2 PASS: Lemma 2 & Thm 2 (Gbar_R connected 48 rects; 72 U_k-path covers; 3x3 odd perm)
Suite 3 PASS: Main Theorem verified (99 rects, 673 e-swaps max_len=34; 235 seq-2-adj round-trips; 3x3 deg-0 neg control: 1/120 perm in 11061 states)
Suite 4 PASS: Theorem 3 verified across all 1316 intermediate canonical densities (2<=w,h<=9)
Suite 5 PASS: Obstructions verified (2x2: 1; 1x3+2x2: 52/4 exact orbits; 1x5+2x2: 10716/4 trapped (0,2); 2x2+2x2: 1248/24; 3x3 & 2x4 bottleneck exact; 1x4+2x2: 1920/120)
Suite 6 PASS: Cross-component swaps verified (2x2<->2x3 round-trip + neg ctrl; 1x4 4-move 3-cycle + 7-move transpositions + 5-move 2x2 min; 1x5>=6-move + 12 odd-perim R2 + 3 |L2|+3 R2; 1x6 & 1x7 exact transpositions with 3x3)
PASS
```

**Artifact SHA-256 Checksums:**
- `PROOF.md`: `e2e5b84443ef701a1d8fd116dce77fd4651f6d0e6b80cfc87a615a7bf2577714`
- `verify.py`: `c3573e02682c54cee0ce008b899542bf8a8c2e5c4e5f96363caf4a3647bbba2f`
