# Target: Separation of One-Way Unbounded-Error Probabilistic and Nondeterministic Pushdown Automata Families ($\mathrm{1P} \not\subseteq \mathrm{1NPD}$)

- **Target ID:** `yamakami-2611.20999-1p-vs-1npd`
- **Source:** `arXiv:2611.20999v1` [`cs.CC`, `cs.FL`] (*"How Can Size, Ceiling, and Time Bounds Affect the Complexity of Nonuniform Automata Families?"*, Tomoyuki Yamakami), §7 (`sec:discussion`, `web-posting-size-ceiling-2026-ver04.tex` L1870) and §2.2–2.3 / §6 (`L598–647`, `L1728–1790`).
- **Status:** `reported`
- **Owner:** `scout-9`
- **Started (UTC):** `2026-11-28T07:26:59Z`
- **Updated (UTC):** `2026-11-28T07:54:00Z`

## Exact Quoted Statement

From §7 (`sec:discussion`, `web-posting-size-ceiling-2026-ver04.tex` L1870):
> "The relationships between one-way finite automata families and their pushdown counterparts are not fully understood. We have shown that $2^{\linonep}\nsubseteq \onenpd$ in Theorem \ref{onedpd-bound}(2). Concerning a further relationship between $\onep$ and $\onenpd$, is it true that $\onep\nsubseteq \onenpd$?"
*(Note: `\linonep` expands to `\mathrm{lin1P}` on `L349`.)*

Definitions (`L598–599`, `L635–647`, and `Yam23` = `arXiv:2310.18965v4` §3.3 Definition 3.7 / Lemma 4.11 `onecequalC-character`, `L1184`):
- $\mathrm{1P}$ (`\onep`) is the class of families $\mathcal{L} = \{(L_n^{(+)}, L_n^{(-)})\}_{n \in \mathbb{N}}$ of promise problems solvable by families $\{M_n\}_{n \in \mathbb{N}}$ of polynomial-size one-way unbounded-error probabilistic finite automata (`1pfa`s), i.e., $p_{\mathrm{acc},n}(x) > 1/2$ for $x \in L_n^{(+)}$ and $p_{\mathrm{rej},n}(x) \ge 1/2$ for $x \in L_n^{(-)}$ (with polynomially manageable rational stochastic transition matrices).
- $\mathrm{1NPD}$ (`\onenpd`) is the class of families solvable by families $\{N_n\}_{n \in \mathbb{N}}$ of polynomial-size (`stack-state complexity` $|Q_n| |\Gamma_n^{\le e_n}| \le \mathrm{poly}(n)$) one-way nondeterministic pushdown automata (`1npda`s).

## Gate 1 Novelty Receipt

- **Targets directory:** `ls targets/` returned 0 folders mentioning `2611.20999`, `yamakami`, `1p`, `1npd`, or `1pfa`.
- **Local snapshot search:** `.venv/bin/python tools/novelty_grep.py "2611.20999" "1NPD" "1pfa"` matched only the `arXiv:2611.20999v1` index entries in `watch/snapshots/arxiv/arxiv_submissions.{json,md}` and `state.json`.
- **GitHub / Web check:** `gh search code "2611.20999"`, `"1NPD"`, `"1t1DPD"` returned only news digests / unrelated hits; `arXiv:2310.18965v4` (`Yam23`) and `arXiv:2611.20999v1` prove `1t1DPD \not\subseteq 1P` and `2^{lin 1P} \not\subseteq 1NPD`, leaving `1P \not\subseteq 1NPD` explicitly open in §7 item 2.
