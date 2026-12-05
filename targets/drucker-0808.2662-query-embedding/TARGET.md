---
source: Andrew Drucker, "Multitask Efficiencies in the Decision Tree Model", arXiv:0808.2662v3 (CCC 2009; MIT PhD thesis 2012), Section 1 Conjecture (main.tex L137–156)
status: reported
owner: attack-7
started: 2026-11-29T03:14:28Z
updated: 2026-12-05T11:10:00Z
identifiers: ["arXiv:0808.2662", "Andrew Drucker", "Query-Model Embedding Conjecture", "cc(g o f)", "economic cost functions"]
---

# Target: drucker-0808.2662-query-embedding

- **Source:** Andrew Drucker, *"Multitask Efficiencies in the Decision Tree Model"*, `arXiv:0808.2662v3` (Aug 2008 / CCC 2009), `main.tex` lines 137–156 (`\begin{conjecture}`, *"Query-Model Embedding Conjecture"*).
- **Status:** reported
- **Owner:** attack-7
- **Started (UTC):** 2026-11-29T03:14:28Z
- **Updated (UTC):** 2026-12-05T11:10:00Z
- **Identifiers:** `arXiv:0808.2662`, `Andrew Drucker`, `Query-Model Embedding Conjecture`, `cc(g o f)`, `economic cost functions`

## Exact Quoted Statement

From `tools/.arxiv_cache/eprint/0808.2662/main.tex`, lines 137–145:
> Let $n, k > 0$ be integers. Given $f(x, y): \{0, 1\}^{2n} \rightarrow \{0, 1\}$, and a function $g(z): \{0, 1\}^{k} \rightarrow \mathbb{N}$, define a function $(g \circ f): \{0, 1\}^{2nk} \rightarrow \mathbb{N}$ by
> \[(g \circ f)(x_1, y_1, x_2, y_2, \ldots x_k, y_k) = g(f(x_1, y_1,), \ldots f(x_k, y_k)). \]
> In the communication problem for $g \circ f$ we understand Alice to receive all $x$-inputs and Bob all $y$-inputs. Let $\cc(h)$ denote the (adaptive, deterministic) communication complexity of computing the ($\mathbb{N}$-valued) function $h$, by a protocol in which Alice speaks first, and both parties learn the function value. As usual let $D(g)$ denote the decision tree complexity of computing $g$.
>
> \begin{conjecture} For every $k\in \mathbb{N}$ and $\delta \in (0, 1)$, there exists $n> 0$ and a function $f: \{0, 1\}^{2n} \rightarrow \{0, 1\}$ (with $\cc(f) > 0$) such that for all $g: \{0, 1\}^{k} \rightarrow \mathbb{N}$, we have
> \[\cc(g \circ f) \geq (1 - \delta)\cc(f) D(g).  \]
> \end{conjecture}

## Origin Year & P vs NP Connection

Originates in **2008** (`arXiv:0808.2662`, 18 years open). Directly addresses deterministic query-to-communication lifting with a sharp $(1-\delta)$ leading constant (strictly stronger than Göös–Pitassi–Watson 2015's $\Omega(D(g) \log m)$ bound up to constant factors) and implies that the deterministic communication model is universal for economic cost functions (`main.tex` L135), governing direct-sum and multitask composition limits.

## Gate 1 Novelty Receipt (`2026-11-29T03:14:28Z`)

- `ls targets/`: 0 targets matching `drucker`, `0808.2662`, `multitask`, or `embedding`.
- `.venv/bin/python tools/novelty_grep.py "0808.2662" "Query-Model Embedding"`: 0 hits.
- `.venv/bin/python tools/isitsolved_watch.py query "0808.2662"`: 0 hits.
- `gh search code '"0808.2662"'` and `'"Query-Model Embedding"'`: 0 hits.
- `tools/arxiv_fetch.py` (`all:"Query-Model Embedding"`) & web search: still listed open in Drucker's MIT PhD thesis (*The Complexity of Joint Computation*, 2012); GPW15 (`ECCC TR15-050`) proves lifting with a small constant factor $< 1$ on $\mathrm{IND}_m$, leaving the sharp $(1-\delta)\mathrm{cc}(f) D(g)$ bound open.

## Screening Summary (`notes/scout-6-screen.md`)

- **Verdict:** **Genuinely open through 2026 (`status: screened`)**.
- Exact C++ DP over all 16 $n=1$ gadgets at $k=3$ shows best ratio $2/3$ (`AND_1`: $\mathrm{cc}(f)=2$, $\mathrm{cc}(\mathrm{OR}_3\circ f)=4 < 6$). For random $f$ on $n$ bits, $\mathrm{cc}(f)=n+1$ and Kronecker rank bounds reach $2n$ on $\mathrm{OR}_2\circ f$ at $n=4$, while $\deg(\mathrm{NAE}_3)=2 < 3 = D(\mathrm{NAE}_3)$ collapses $\log_2 \operatorname{rank}_{\mathbb{R}}(\mathrm{NAE}_3 \circ f) \le 2n + 2$. Isolates the sharp min-entropy threshold $\delta n$ needed for a GPW-style simulation proof (or union-bound obstacle at $k\delta > 2$).
