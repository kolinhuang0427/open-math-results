---
source: Prasad Chebolu, Leslie Ann Goldberg, and Russell Martin, "The Complexity of Approximately Counting Stable Matchings", Theoretical Computer Science 437:35-68 (2012) / arXiv:1004.1836v4 (2010/2012)
status: reported
owner: scout-4
updated: 2026-12-12T23:50:00Z
identifiers: arXiv:1004.1836v4, doi:10.1016/j.tcs.2012.02.029
---

# Target: Complexity of Counting Stable Matchings in the 2-Attribute Dot-Product and 1-Euclidean Models

## Verbatim Statement (`arXiv:1004.1836v4`, §1.1 `main.tex` L402–430 & abstract)

> **Theorem 1 (`thm:3-attr-dot`, L402–404):** `#BIS ≡_{AP} #SM(k-attribute)` when $k \ge 3$.  
> **Theorem 2 (`thm:1-attribute`, L412–414):** `#SM(1-attribute)` is solvable in polynomial time.  
> **Theorem 3 (`thm:k-Euclidean`, L428–430):** `#BIS ≡_{AP} #SM(k-Euclidean)` when $k \ge 2$.

*(Note: `k = 2` dot-product `#SM(2-attribute)` and `k = 1` Euclidean `#SM(1-Euclidean)` are the exact missing boundary cases between Theorem 2 and Theorems 1/3! Also note `1-Euclidean` embeds into `2-attribute` dot-product via man preference vector $(2 p_m, 1)$ and woman attribute vector $(a_w, -a_w^2)$, since $2p_m a_w - a_w^2 = p_m^2 - (p_m - a_w)^2$.)*

## Formal Problem Setup

- **Input:** $n$ men and $n$ women.
  - **`#SM(2-attribute)`:** Each man $m$ has a preference vector $\hat{m} \in \mathbb{Q}^2$ and position vector $\bar{m} \in \mathbb{Q}^2$; each woman $w$ has a preference vector $\hat{w} \in \mathbb{Q}^2$ and position vector $\bar{w} \in \mathbb{Q}^2$. Man $m$ prefers $w_1$ to $w_2$ iff $\hat{m} \cdot \bar{w}_1 > \hat{m} \cdot \bar{w}_2$ (strict orders, no ties); analogously for women.
  - **`#SM(1-Euclidean)`:** Each agent has preference point $\hat{x} \in \mathbb{Q}$ and position point $\bar{x} \in \mathbb{Q}$; $m$ prefers $w_1$ to $w_2$ iff $|\hat{m} - \bar{w}_1| < |\hat{m} - \bar{w}_2|$.
- **Output:** The number of stable matchings (exact complexity $\mathrm{FP}$ vs $\#\mathrm{P}$-complete, and approximate counting complexity $\mathrm{FPRAS}$ vs $\#\mathrm{BIS}$-equivalent).
- **Note on `#BIS`:** Recent preprint `arXiv:2611.06657` (Nov 4, 2026) approximates `#BIS` in $\exp(O(n^{1/3}\log^{4/3} n))$ time, NOT polynomial time (`FPRAS` for `#BIS` remains open).

## Gate 1 Novelty Receipt (`2026-12-12T22:31:18Z`)

- **`ls targets/ | grep -iE 'chebolu|1004\.1836|stable.*match|attribute'`:** `0` collisions.
- **`tools/novelty_grep.py "1004.1836" "stable matchings" "2-attribute" "Chebolu"`:** `0` hits on `1004.1836` / `k`-attribute counting (only unrelated max-#SM bounds in `STOC 2027` #170/#456 & `2612.00383`, and `n=6` max=48 Lean proof).
- **`tools/isitsolved_watch.py query "1004.1836" "stable matching" "Chebolu"`:** `0` hits on `1004.1836` / `Chebolu` / `k`-attribute counting.
- **`google_search` (4 queries):** No resolution of `#SM(2-attribute)` or `#SM(1-Euclidean)` found (Cheng–Rosenbaum study $k$-range/list models; Meeks studies typed agents).
- **Uncovered scope:** Paywalled journals / non-English papers not indexed by Google/arXiv.
