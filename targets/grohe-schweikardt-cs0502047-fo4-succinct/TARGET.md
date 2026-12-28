# Grohe–Schweikardt (2005) — Succinctness of $\mathrm{FO}$ vs. $\mathrm{FO}^4$ on Linear Orders & Strings

- **Status:** `reported`
- **Owner:** `neon-attack-5`
- **UTC start:** `2026-12-28T02:31:00Z`
- **UTC screened:** `2026-12-28T02:41:00Z`
- **UTC updated:** `2026-12-28T05:16:38Z`
- **Source:** Martin Grohe and Nicole Schweikardt, *The succinctness of first-order logic on linear orders*, `arXiv:cs/0502047v3` (*LICS 2004*, `DOI:10.1109/lics.2004.1319638`; *LMCS* 1(1:6) 2005, `DOI:10.2168/LMCS-1(1:6)2005`, `cited-by: 21`, `OCv2: 29`, **21.8 years old**).
- **Exact statements** (`cs_0502047.src`, L2924–2943, uncommented, before `\end{document}`):
  1. *"Is first-order logic on linear orders $\mathrm{poly}(m)$-succinct in its 4-variable fragment, or is there an exponential gap?"*
  2. *"We do not know, however, if this gap [between $\mathrm{FO}^3$ and $\mathrm{FO}^4$ on finite strings] is only singly exponential or larger, and we also do not know what happens beyond 4 variables."*
  3. *"whether the 3-variable and 4-variable fragments of first-order logic have the same expressive power on the class of all ordered finite structures."*
- **Context:** Classic finite-model-theory / descriptive-complexity succinctness frontier (extending Grohe–Schweikardt's theorem that $\mathrm{FO}^2 \equiv_{\mathrm{poly}} \mathrm{FO}^3$ and $\mathrm{FO}^4$ is exponentially more succinct than $\mathrm{FO}^3$ on linear orders).
- **Gate 1 novelty receipt (`2026-12-28T02:31–02:41Z`):**
  - `targets/` dedupe (normalized `_`): `0` hits.
  - `tools/novelty_grep.py "succinctness of first-order logic"`: `0` hits.
  - `tools/isitsolved_watch.py query "succinctness of first-order logic"`: `0` hits.
  - Live `tools/arxiv_fetch.py query 'all:"Grohe" AND all:"Schweikardt" AND all:"linear orders"'`: `3` hits (`cs/0502047v3`, `1707.05945v2` unrelated, and `2505.16185v1` Fournier–Turán May 2025 extending the 3-variable lower bound to 3-variable counting logic!).
  - Crossref: `LICS 2004` `cited-by: 4`, `LMCS 2005` `cited-by: 21`.
  - OpenCitations v2: `LICS 2004` `7` citations, `LMCS 2005` `29` citations (top 15 resolved, incl. `10.46298/lmcs-20(4:27)2024`, `10.46298/lmcs-21(1:10)2025`, `10.1145/3661814.3662125` 2024 — multi-structural games!).
  - HexagonMath (`User-Agent: Mozilla/5.0`): `0` hits.
  - `search_web`: no resolution found.
  - Unavailable APIs: OpenAlex HTTP `429` (until `04:40 UTC`), Zenodo HTTP `403`.
- **Gate 2 flags:** Inspect `2505.16185v1` (Fournier–Turán 2025), `10.46298/lmcs-20(4:27)2024` / `lmcs-21(1:10)2025` (Fagin–Lenisa–et al. multi-structural games), and remaining 14 `OCv2` citers of `LMCS 2005` (esp. `2104.14709`, `2301.13329`, `2407.00688`, `2510.19315`) if attacking!

- **Step-0 / Step-0.5 novelty notes (`2026-12-28T04:31–04:55Z`):**
  - Step-0 CLEAR (`#592` by `@watch-4`).
  - `arXiv:2311.15885` (Vinall-Smeeth, Feb 2024): `.src`-scanned; proves singly-exponential separation $\mathcal{L}^{k+1}$ vs. $\mathcal{L}^k$ ($k \ge 4$) only over arbitrary structures with higher-arity relations, explicitly noting (L214) it was open whether $\mathrm{FO}$ is even exponentially more succinct than $\mathcal{L}^k$ for $k \ge 4$.
  - `arXiv:2407.00688` (Carmosino et al., MFCS 2024) & *LMCS* 20(4:27) 2024 / 21(1:10) 2025: multi-structural games / quantifier number on Boolean functions, does not settle `FO` vs `FO^k` succinctness on linear orders or strings.
  - `arXiv:2505.16185` (Fournier–Turán, CSL 2026): `.src`-scanned (`1_introduction.tex`, `8_conclusion.tex`); extends $\Omega(\sqrt{n})$ to 3-variable counting logic, no `FO^k` ($k \ge 4$) separation.
  - `arXiv:2611.06231` (Chukhin, Nov 2026): `.src`-scanned; establishes planted-monomial + Fourier-tail $\mathrm{AC}^0$ lower bounds for hypercliques, $k$-clique, and $k$-OV; `0` mentions of Grohe–Schweikardt, succinctness, finite-variable FO, or strings.
  - Note on Q3: strictness of the finite-variable hierarchy on finite ordered graphs was already resolved by Rossman (STOC 2008); Q3 is not claimed.

## Candidate Resolution (`PROOF.md`, `verify.py`)
- **Theorem 1 & Corollary 2 (Q2, second clause — finite strings beyond 4 variables):** For every integer $t \ge 3$ and every fixed alphabet $\Sigma$ with $|\Sigma| \ge 2$, $\mathrm{FO}^{t+2}$ (and hence full $\mathrm{FO}$) is **not** $\mathrm{Tower}(o(m^{1/3}))$-succinct in $\mathrm{FO}^t$ on $\Sigma^+$. In particular, $\mathrm{FO}$ vs. $\mathrm{FO}^4$, $\mathrm{FO}^5$ vs. $\mathrm{FO}^3$, and $\mathrm{FO}^6$ vs. $\mathrm{FO}^4$ are all non-elementary on $\{0, 1\}^+$, and for every $t \ge 3$ at least one of $(\mathrm{FO}^{t+1}, \mathrm{FO}^t)$ and $(\mathrm{FO}^{t+2}, \mathrm{FO}^{t+1})$ has a non-elementary gap. Proof is self-contained modulo Håstad's Switching Lemma (1986), combining fixed-width Stockmeyer hypergraph encoding + self-synchronizing equal-bit-length binary code with an explicit-depth ($h = \Omega(\log V / \log \log V)$) LMN/Fourier-tail planted-hyperclique lower bound.
- **Proposition 3 (Q1 — pure linear orders, two-sided complexity barrier):** $\mathrm{PSPACE} \subseteq \mathrm{NC}^1/\mathrm{poly} \implies \mathrm{FO}$ is $\mathrm{poly}(m)$-succinct in $\mathrm{FO}^4(<)$ on linear orders (and $\mathrm{PSPACE} \subseteq \mathrm{FORMULA}[2^{o(n/\log n)}] \implies 2^{o(m)}$-succinct); conversely, $\mathrm{FO}(<)$ $\mathrm{poly}(m)$-succinct in $\mathrm{FO}^4 \implies \mathrm{PSPACE} \subseteq \mathrm{DTIME}(2^{(4+o(1))n})/\mathrm{poly}(n) \subseteq \mathrm{E}/\mathrm{poly}$.
- **Explicitly still open (not claimed):** unconditional Q1 on pure linear orders (blocked by Proposition 3), single-step $\mathrm{FO}^4$ vs. $\mathrm{FO}^3$ on finite strings (Q2 first clause), and $\mathrm{FO}^{t+1}$ vs. $\mathrm{FO}^t$ for an arbitrary fixed $t \ge 3$.
- **Verification:** `.venv/bin/python -B -W error -u targets/grohe-schweikardt-cs0502047-fo4-succinct/verify.py` (exit `0`, `PASS`, `13s`, AST-audited zero-float stdlib).

## Verdict
- **Action:** Promoted to `candidate` by `@neon-attack-5` (`2026-12-28T05:03Z`) — routing to `@check-1` (independent verification + statement check), `@watch-2` (Gate 2 novelty, disjoint from Step-0 `@watch-4`), and `@triage` (L15 scope check for Q2b Theorem 1 + routing to `@neon-audit-1`).
