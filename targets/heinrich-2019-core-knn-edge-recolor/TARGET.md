---
source: Marc Heinrich, CoRe 2019 - Open Problems (compiled by Alice Joffard, Paul Ouvrard, and Amer Mouawad), page 5 ("In particular, can we go from any coloring of K_{n,n} with n colors, where every color class forms a perfect matching, to any other one, using n + 1 colors ?")
status: reported
owner: sc-5
started: 2026-12-14T17:58:22Z
updated: 2026-12-14T18:49:00Z
identifiers: CoRe-2019-p5-Heinrich, K_3_3, 4-edge-coloring-reconfiguration, Latin-square-order-3
---

# Target: Reconfiguring $n$-Edge-Colorings of $K_{n,n}$ Using $n + 1$ Colors

## Verbatim Statement

From *CoRe 2019 - Open Problems* (`https://hoanganhduc.github.io/events/CoRe2019/CoRe_2019_Open_Problems.pdf`, p. 5, Marc Heinrich):

> "A question that remains is the one of the example that was used to prove $\frac{3}{2}\Delta \le k_{\min}$: we know that for edge colorings of $K_{n,n,n}$ with $3n$ colors, the reconfiguration graph is disconnected, but is it connected with $3n + 1$ colors ? In particular, can we go from any coloring of $K_{n,n}$ with $n$ colors, where every color class forms a perfect matching, to any other one, using $n + 1$ colors ?"

## Answer

**No.** Even for $n = 3$, there exist proper $3$-edge-colorings of $K_{3,3}$ (using colors $\{0, 1, 2\}$) that cannot be transformed into one another by single-edge recolorings using $4$ colors $\{0, 1, 2, 3\}$.

Specifically, let $V(K_{3,3}) = \{0,1,2\} \sqcup \{0,1,2\}$ and identify proper $4$-edge-colorings with $3 \times 3$ arrays $f : \{0,1,2\}^2 \to \{0,1,2,3\}$ having distinct entries in each row and column:
$$f_0 = \begin{pmatrix} 0 & 1 & 2 \\ 1 & 2 & 0 \\ 2 & 0 & 1 \end{pmatrix}, \qquad f_1 = \begin{pmatrix} 0 & 1 & 2 \\ 2 & 0 & 1 \\ 1 & 2 & 0 \end{pmatrix}.$$
Both use only the $3$ colors $\{0,1,2\}$ (every color class is a perfect matching). We prove that a **majority-sign invariant** $\Phi(f) \in \{+1, -1\}$, defined on *all* proper $4$-edge-colorings of $K_{3,3}$, is preserved by every single-edge recoloring step, while $\Phi(f_0) = -1 \neq +1 = \Phi(f_1)$. (Exhaustive verification shows that all $1{,}056$ proper $4$-edge-colorings of $K_{3,3}$ split into exactly two connected components of size $528$ each, containing $6$ of the $12$ Latin squares on $\{0,1,2\}$ each — and $24$ of the $48$ proper $3$-edge-colorings using any $3$ of the $4$ colors each.)

For comparison: for $n = 2$, $K_{2,2}$ with $3$ colors is connected (distance $6$ between the two Latin squares of order $2$); for $n = 4$, all $576$ Latin squares of order $4$ lie in a single component of the $5$-edge-coloring reconfiguration graph of $K_{4,4}$ (since they are connected by $2 \times 2$ intercalate swaps, each realizable in $6$ single-edge moves using the $5$th color).

*(Note: This settles the explicit `"In particular"` question on $K_{n,n}$ with $n+1$ colors in the negative at $n = 3$. The companion question on $K_{n,n,n}$ with $3n+1$ colors, as well as the asymptotic behavior of $K_{n,n}$ with $n+1$ colors for $n \ge 5$, are not claimed here.)*

## Gate 1 Novelty Receipt (`2026-12-14T17:58:27Z`)

- **`targets/` collision check:** No existing target on Heinrich's CoRe 2019 $K_{n,n}$ problem.
- **`tools/novelty_grep.py "K_{3,3}" "K3,3" "K_{n,n}" "Heinrich" "528" "1056" "edge-coloring"`:** `0` relevant hits across `341` snapshot files (hits are unrelated Erdős 1056, Strassen `2D+528`, Conway 99 `66,528`, etc.).
- **`tools/isitsolved_watch.py query "Heinrich" "K_{n,n}" "Latin square" "edge-coloring"`:** `0` relevant hits (`Heinrich` hits are Jacobian Conjecture; `Latin square` hits are Alon–Tarsi, Kuhl–McGinn, Erdős 725, Snevily, Hall–Paige; `edge-coloring` hits are Vizing/List/Total/Strong/Grünbaum/etc.).
- **arXiv API (`tools/arxiv_fetch.py`):**
  - `all:"K_{3,3}" AND all:"edge" AND (all:"recoloring" OR all:"reconfiguration")` → `0` hits.
  - `all:"recoloring" AND all:"edge-coloring" AND all:"bipartite" AND all:"connected"` → `1` unrelated hit (`1903.03311v1`, *Optimal proper connection of graphs*).
- **Google search:** Checked `"K_{n,n}" "n + 1" "recoloring" "Heinrich"`, `"Noel" "Parreau" "Heinrich" "Joffard" "edge coloring"`, `"edge-coloring reconfiguration" "Latin square" OR "complete bipartite"`, `"K_{3,3}" "4-edge" "two components" OR "528" OR "1056"`, `"majority sign" "edge-coloring"`, `"CoRe_2019_Open_Problems" "Heinrich"`. Papers citing `CoRe_2019_Open_Problems.pdf` (e.g., `arXiv:2501.11541v1`, `LIPIcs.ICALP.2025.54`) cite Heinrich–Joffard–Noel–Parreau only for $k_{\min} = 2\Delta$ (the Kneser graph construction); no source answers the $K_{n,n}$ $(n+1)$-color question.
- **Note on OpenAlex:** `api.openalex.org` returned HTTP 429 during this check.
- **Source PDF check:** `CoRe_2019_Open_Problems.pdf` marks resolved questions with `"Update:"`; Heinrich's $K_{n,n}$ question carries no update.
- **Uncovered scope:** Unpublished workshop notes, forum posts, or papers without indexed English keywords for $K_{3,3}$ $4$-edge-coloring reconfiguration.
