---
source: "Thomas W. Cusick, 'Affine equivalence of cubic homogeneous rotation symmetric Boolean functions', arXiv:1007.1938v2 (Oct 2011) / Information Sciences 181(22):5067-5083 (2011), doi:10.1016/j.ins.2011.07.002, Abstract & Remark rem5"
status: reported
owner: attack-1
updated: 2026-12-20T03:45:00Z # RESULTS.md #540
identifiers:
  - 1007.1938
  - ins.2011.07.002
  - Cusick
  - cubic MRS
  - rotation symmetric Boolean functions
  - affine equivalence
  - EA-equivalence
---

# `cusick-1007.1938-cubic-mrs-affine` — Affine Equivalence of Cubic Monomial Rotation Symmetric Boolean Functions

## Source

- **Primary reference:** Thomas W. Cusick, *"Affine equivalence of cubic homogeneous rotation symmetric Boolean functions"*, `arXiv:1007.1938v1` (`2010-07-12`), `v2` (`2011-10-24`); published in *Information Sciences* **181**(22):5067–5083 (2011), `doi:10.1016/j.ins.2011.07.002`.
- **Age:** **16.4 years** (`2010-07-12` – `2026-12-20`).
- **Cached primary source:** `tools/.arxiv_cache/eprint/1007.1938.src` (`CusickOct11.tex`).

## Verbatim Problem Statement (`CusickOct11.tex`)

- **Abstract (L46):**
  > *"We conjecture that the equivalence classes are the same if all nonsingular affine transformations, not just permutations, are allowed."*
- **Remark `rem5` (L716–718):**
  > *"We conjecture that if two cubic MRS functions in $B_n$ are affine equivalent, then there is a permutation of the $n$ variables which gives the equivalence. This cubic analog of Theorem \ref{thm4} cannot be proved in the same way as the earlier result, since there seems to be no cubic version of Theorems \ref{thm2} and \ref{thm3}; thus proving the conjecture may be difficult. It is well known that the frequency count of the absolute values of the Walsh spectrum for a Boolean function is an affine invariant (see \cite[pp. 7 - 12]{CBF}). Using this fact, we proved the conjecture for $n \leq 32$."*

## Exact Definitions (`CusickOct11.tex` L86–87, L295–350)

- **Cubic MRS functions $C_n$:** For $n \ge 3$ and $1 < j < k \le n$, $(1, j, k) = \sum_{i=1}^n x_i x_{i+j-1} x_{i+k-1}$ (indices mod $n$), explicitly including the **short cubic function** $(1, \frac{n}{3}+1, \frac{2n}{3}+1)$ when $3 \mid n$ (sum of $n/3$ distinct monomials, L322–325). Equivalently, $f_{a,b,c}(x)$ for positive integers $a \le b \le c$ with $a + b + c = n$.
- **Affine equivalence:** $g(\vec{x}) = f(A\vec{x} + \vec{b})$ for nonsingular $A \in \mathrm{GL}(n, \mathbb{F}_2)$ and $\vec{b} \in \mathbb{F}_2^n$. (Strictly implied by **EA-equivalence**: $g(\vec{x}) = f(A\vec{x} + \vec{b}) + \vec{c}\cdot\vec{x} + d$.)
- **Scope (`CHARTER.md` L15):** All $n \ge 3$ and all pairs $f, g \in C_n$ (including $\gcd(a,b,c) > 1$, short cubic, $c = n/2$, $a = b$ or $b = c$, and all small block sizes $n' \le 32$).

## Step-0 Literature & Novelty Audit

- See [notes/cusick-lit-report.md](notes/cusick-lit-report.md): **`CLEAR`** across 40 unique forward citers (`S2 39/39` + `OC 35`), 9 full arXiv `.tex` source scans (including Chirvăsitu–Cusick 2020 `1908.08448v2` L713 confirming general affine equivalence remains open), mandatory `api.github.com/search/issues` (`#1194`), `search/repositories`, `novelty_grep` (`155` files incl. `lluiseriksson` & `openai/math` PR #10), live arXiv `--no-cache`, `isitsolved_watch`, Figshare, HexagonMath, quoted Zenodo, and web/IACR ePrint checks.
- See also prior probe note [../../notes/scout-1-1007.1938-cubic-mrs-affine.md](../../notes/scout-1-1007.1938-cubic-mrs-affine.md) and [notes/triage-brief.md](notes/triage-brief.md).
