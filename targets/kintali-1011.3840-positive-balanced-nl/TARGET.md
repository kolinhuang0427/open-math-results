---
source: arXiv:1011.3840v1 (Shiva Kintali, 2010, "Realizable Paths and the NL vs L Problem", ECCC TR10-158, Section 8 Open Problems, Bullet 6, p. 20)
status: reported
owner: scout-3
updated: 2026-11-29T04:43:00Z
identifiers: ["arXiv:1011.3840v1", "ECCC:TR10-158", "arXiv:1204.0816v1", "1SLogCFL", "1LogCFL", "1SGSLogCFL", "Positive Balanced ST-Connectivity"]
---

# Kintali (2010): Is $\mathbf{1SLogCFL} = \mathbf{1LogCFL}$ ($\mathrm{POSITIVE\text{ }BALANCED\text{ }ST\text{-}CONNECTIVITY}$ $\mathbf{NL}$-Complete)?

## Exact Quoted Statement

From `tools/.arxiv_cache/pdf/1011.3840v1.pdf` (Section 8, Bullet 6, p. 20):

> "Allender and Lange [AL10] proved that $\mathbf{SLogCFL} = \mathbf{LogCFL}$. Is $\mathbf{1SLogCFL} = \mathbf{1LogCFL}$ ? i.e., is $\mathrm{POSITIVE\text{ }BALANCED\text{ }ST\text{-}CONNECTIVITY}$ $\mathbf{NL}$-complete ?"

Also relevant (Section 4.2.2 p. 9, Section 4.4 p. 10, Theorem 4.4 & Theorem 4.7):
- $\mathbf{1SLogCFL}$ is defined (§4.2.2) as languages logspace-reducible to undirected graph realizability over symmetric edge labels $\{\mathrm{push}, \mathrm{pop}, \epsilon\}$ with $k = 1$ stack symbol (equiv. logspace + poly-time symmetric AuxPDAs with $k = 1$ stack symbol).
- $\mathbf{NL} = \mathbf{1LogCFL}$ (Theorem 4.4).
- $\mathrm{POSITIVE\text{ }BALANCED\text{ }ST\text{-}CONNECTIVITY}$ is stated in §4.4 (p. 10) with `(of length at most n)` and claimed $\mathbf{1SLogCFL}$-complete in Theorem 4.7 (p. 10 & p. 27).

## Origin Year & P-vs-NP Connection

- **Origin year:** November 2010 (`arXiv:1011.3840v1`, ECCC `TR10-158`).
- **P-vs-NP / Space-Complexity connection:** Directly probes the $\mathbf{L}$ vs. $\mathbf{NL}$ vs. $\mathbf{LogCFL}$ lattice between $\mathbf{L}$ and $\mathbf{P}$ via $1$-stack-symbol symmetric vs. nondeterministic auxiliary pushdown automata (complementing Allender–Lange's CCC 2010 / ToC 2014 theorem $\mathbf{SLogCFL} = \mathbf{LogCFL}$ for $k \ge 2$).

## Resolution Summary (Candidate Proof in `PROOF.md`, Verified by `verify.py`)

1. **Unconditional Collapse $\mathbf{1SLogCFL} = \mathbf{L}$ (Theorem 1):** By shift-invariant height excision (any minimum-length accepting walk in a symmetric $1$-symbol graph/AuxPDA has peak stack height $H^* \le n^2 + 1$) and Reingold's theorem ($\mathbf{USTCON} \in \mathbf{L}$) applied to the logspace-constructible undirected height cylinder $\widehat{\mathcal{G}}_H$, $\mathbf{1SLogCFL} = \mathbf{L}$. Hence $\mathbf{1SLogCFL} = \mathbf{1LogCFL} \iff \mathbf{L} = \mathbf{NL}$ (answering Kintali's $k=1$ symmetry question in the negative modulo $\mathbf{L} \neq \mathbf{NL}$).
2. **Walk $\mathbf{1SGSLogCFL}_{\mathrm{walk}} = \mathbf{L}$ (Theorem 2):** The same cylinder lifting on $V \times [-n^2, n^2]$ places the walk semantics of $\mathbf{1SGSLogCFL}$ in $\mathbf{L}$ (sharpening Theorem 7.1's $\mathbf{DSPACE}(\log n \log\log n)$ bound for $k=1$ to $\mathbf{L}$).
3. **$\mathbf{NL}$-Completeness of the $\le n$-Bounded §4.4 Problems (Theorem 3):** Literal `(of length at most n)` $\mathrm{POSITIVE\text{ }BALANCED\text{ }ST\text{-}CONNECTIVITY}$ and $\mathrm{BALANCED\text{ }ST\text{-}CONNECTIVITY}$ are both $\mathbf{NL}$-complete (via a $B$-chain + $T_3$-triangle logspace reduction from undirected bounded distance $\mathrm{dist}_H(s, t) \le d$), whereas their unbounded-length counterparts (as in `1SLogCFL` and `arXiv:1204.0816v1`) are $\mathbf{L}$-complete. This exposes the exact $\le n$ vs. $\Theta(n^2)$ length discrepancy in Theorems 4.6–4.7.

## Gate 1 Novelty Receipt

- Checked at `2026-11-29T03:33Z–03:52Z`.
- `targets/`: no existing folder matching `kintali`, `balanced`, `slogcfl`, `1slogcfl`, or `1011.3840`.
- `tools/novelty_grep.py "SGSLogCFL" "1SLogCFL" "1LogCFL" "Balanced ST-Connectivity"` and `"TR10-158" "17:158"`: `0` relevant hits across `1,735` files (note `1011.3840` appears in `watch/snapshots/arxiv/citing_papers.json` only as metadata).
- `tools/isitsolved_watch.py query "1011.3840" "1SLogCFL" "SGSLogCFL" "1LogCFL" "TR10-158" "Symmetric AuxPDA"`: `counts={}` on all six.
- Checked Kintali & Shapira (`arXiv:1204.0816v1`, 2012, *"A Note on the Balanced ST-Connectivity"*): proves only an $O(n^3)$ walk-length bound for unbounded `Balanced ST-Connectivity`; does not address `1SLogCFL = L`, height-cylinder Reingold reduction, or `NL`-completeness of `(length <= n)`.
- Checked Allender & Lange (*Theory of Computing* 10(8):199–215, 2014, `10.4086/toc.2014.v010a008`) & `search_web`: neither proves $\mathbf{1SLogCFL} = \mathbf{L}$ nor settles §8 Bullet 6 of `1011.3840v1`.
