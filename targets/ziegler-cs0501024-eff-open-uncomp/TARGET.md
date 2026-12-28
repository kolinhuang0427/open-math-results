---
source: "Martin Ziegler (2005/2006), 'Effectively Open Real Functions', arXiv:cs/0501024v2 (submitted 2005-01-12, v2 2005-06-17; Question quConjecture(b) L1803–1810, defOpen L182–197, thConverse L1819–1839; J. Complexity 22(6):827–849, Dec 2006, DOI:10.1016/j.jco.2006.05.002)"
status: reported
owner: scout-1
started: 2026-12-28T02:09:05Z
updated: 2026-12-28T02:43:16Z
scope_note: "Question quConjecture(b) of arXiv:cs/0501024v2 settled (YES); quConjecture(a) and m >= n >= 2 disclaimed; paywalled J. Complexity 2006 VoR not inspected"
identifiers:
  - "arXiv:cs/0501024"
  - "arXiv:cs/0501024v2"
  - "DOI:10.1016/j.jco.2006.05.002"
  - "Ziegler-2005-quConjecture-b"
  - "effectively-open-uncomputable-continuous"
---

# Continuous, Effectively Open, Uncomputable Real Function (`ziegler-cs0501024-eff-open-uncomp`)

> **Status note:** **Reported (`arXiv:cs/0501024v2` `quConjecture`(b) ONLY)** — settled **YES** in [`PROOF.md`](PROOF.md) (`written proof, internally audited`, `check-1-r2`, G2 `watch-3`, blind Pro R2 `audit-1`, G3 `watch-2`). `quConjecture`(a), $m \ge n \ge 2$, and the paywalled *J. Complexity* 2006 VoR PDF are explicitly disclaimed. Not externally peer-reviewed; not formalized in Lean 4.

## Exact Verbatim Statement

From Martin Ziegler, *Effectively Open Real Functions*, `tools/.arxiv_cache/eprint/cs_0501024.src` (`arXiv:cs/0501024v2`, lines 1801–1810):

```latex
Attempts to strengthen Examples~\ref{exConverse}c) and d)
immediately raise the following
\begin{question} \label{quConjecture}
\begin{enumerate}
\item
  Is there a computable, open but not effectively open real function?
\item
  Is there a continuous, effectively open but uncomputable real function?
\end{enumerate}
\end{question}
```

Remark (lines 1819–1822):
> Concerning candidates to `\ref{quConjecture}`b), the following result allows to restrict research to functions with one-dimensional range on domains of dimension at least two.

Definition `\ref{defOpen}` (lines 182–197):
> Let $X\subseteq\mathbb{R}^n$ be r.e. open. Call an open function $f:X\to\mathbb{R}^m$ **effectively open** if, from any two lists $(\vec x_j)_{j\in\mathbb{N}}\subseteq\mathbb{Q}^n$ and $(r_j)_{j\in\mathbb{N}}\subseteq\mathbb{Q}_{>0}$ such that $U=\bigcup_j B(\vec x_j,r_j)\subseteq X$, a Turing Machine can compute two similar lists $(\vec y_\ell)_\ell\subseteq\mathbb{Q}^m$ and $(s_\ell)_\ell\subseteq\mathbb{Q}_{>0}$ such that $f[U]=\bigcup_{\ell} B(\vec y_\ell,s_\ell)$.

## Origin Year & Complexity-Theory Connection

- **Origin year:** 2005 (`arXiv:cs/0501024v2`, *J. Complexity* 22(6), Dec 2006 — 21 years old).
- **Connection to Computability / Complexity Theory:** Effective openness is the exact topological dual of Type-2 computability (effective continuity), and separates recursive topology from computable analysis on minimal dimension ($f : \mathbb{R}^2 \to \mathbb{R}$).

## Resolution Summary (Settled: YES)

**YES** — [`PROOF.md`](PROOF.md) gives an explicit, total, bounded-perturbation, **continuous**, **effectively open** (in the exact sense of Definition `\ref{defOpen}`), **uncomputable** function $f : \mathbb{R}^2 \to \mathbb{R}$:
$$f(x, y) := x + \phi(y),$$
where on disjoint dyadic intervals $I_n = (2^{-n-1}, 2^{-n})$ (midpoint $p_n = 3 \cdot 2^{-n-2}$), $\phi$ places a single tent spike $T_{n, s_n}(y) = 2^{-n} \max(0, 1 - 2^{n+2+s_n}|y - p_n|)$ of height $2^{-n}$ and half-width $2^{-(n+2+s_n)}$ if $n$ enters a fixed c.e. undecidable set $K \subseteq \mathbb{N}_{\ge 1}$ at stage $s_n$, and $0$ otherwise.
- **Uncomputable:** $f(0, p_n) = 2^{-n}$ iff $n \in K$, else $0$ (decides $K$ to error $< 2^{-n-1}$).
- **Effectively open:** On any closed rational rectangle $[x-\varepsilon, x+\varepsilon] \times [y-\delta, y+\delta] \subseteq B(\vec{x}_j, r_j)$ inside $I_n$, simulate $K$ for $s^* = \min\{s \ge 1 : 2^s \delta \ge 1\}$ stages: if $n \in K_{s^*}$, emit $(x + T_{n, s_n}(y) - \varepsilon, x + T_{n, s_n}(y) + \varepsilon)$; if $n \notin K_{s^*}$, emit $(x - \varepsilon, x + \varepsilon)$, justified by a witness $y' = y \pm \delta/2 \in [y-\delta, y+\delta]$ where any late spike ($s_n \ge s^* + 1$) has half-width $\le \delta/16 < \delta/2 \le |y' - p_n|$, forcing $\phi(y') = 0$.
- **Scope:** Settles Question `\ref{quConjecture}`(b) of `arXiv:cs/0501024v2` (and extends to $\mathbb{R}^n \to \mathbb{R}^m$ for all $n \ge 2, 1 \le m < n$). Does NOT settle Question `\ref{quConjecture}`(a) or $m \ge n \ge 2$.
- **Verification:** `.venv/bin/python -B -W error -u targets/ziegler-cs0501024-eff-open-uncomp/verify.py` -> `PASS` (exit `0`, pure stdlib zero-float `Fraction`).

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-28T02:08:17Z`–`2026-12-28T02:09:58Z`
- **Dedupe (`targets/`):** `ls targets | grep -iE '0501024|ziegler'` -> `0` matching targets.
- **`tools/novelty_grep.py`:** `"0501024" "effectively open" "Ziegler"` -> `0` relevant hits across `1035` files.
- **`tools/isitsolved_watch.py query "effectively open"`:** `0` relevant claims.
- **HexagonMath live API (`User-Agent: Mozilla/5.0`):** `"effectively open real function"` -> `0`, `"Ziegler 0501024"` -> `0`.
- **Live `tools/arxiv_fetch.py query`:** `'all:"effectively open" AND (all:"real function" OR all:"uncomputable" OR all:"Ziegler")'` -> `total_results=1` (`cs/0501024v2` itself).
- **Crossref (`10.1016/j.jco.2006.05.002`):** *J. Complexity* 22(6), Dec 2006, `cited-by: 6`.
- **OpenCitations v2 (`doi:10.1016/j.jco.2006.05.002`):** `7/7` citers listed (2008–2019; none answer Question `(b)`).
- **Semantic Scholar (`DOI:10.1016/j.jco.2006.05.002` & `ARXIV:cs/0501024`):** `11/11` citers, `next=None` (2007–2021; `0` in 2022–2026; none answer Question `(b)` — includes `2108.05735`, `McNicholl–Stull 2016/2019`, `1701.00227`, `Sun–Ziegler 2015`, `Diener–Schuster 2009/2011`, `McNicholl 2008`, `0805.1292`, `Ziegler 2007`).
- **`search_web`:** confirms no known published answer to Question `\ref{quConjecture}`(b).
- **Not covered:** OpenAlex (HTTP 429 quota exhausted until `04:40 UTC`), Zenodo API (HTTP 403), and paywalled *J. Complexity* 2006 VoR PDF (verify at Gate 2 whether Question `(b)` matches `cs/0501024v2`, and inspect `1701.00227` / `Sun–Ziegler 2015` / `McNicholl 2008` full text if needed).
