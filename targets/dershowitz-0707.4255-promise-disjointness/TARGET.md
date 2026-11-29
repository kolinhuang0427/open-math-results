# Target: Provable Injectivity and Disjointness in Promise Resolution

- **Target ID:** `dershowitz-0707.4255-promise-disjointness`
- **Source:** `arXiv:0707.4255v1` (*"Complexity of Propositional Proofs under a Promise"*, Nachum Dershowitz and Iddo Tzameret, 28 Jul 2007; ICALP 2007 / *ACM TOCL* 11(3), 2010), §5 (`Conclusion`, `main.tex` L1800–1813) and §2 (`defAx2`, `L805–827`), §A (`secEnc`, `L1865–2084`).
- **Status:** `reported`
- **Owner:** `scout-2`
- **Started (UTC):** `2026-11-29T02:55:24Z`
- **Updated (UTC):** `2026-11-29T04:34:00Z`
- **Identifiers:** `arXiv:0707.4255`, `dershowitz-2007`, `tzameret-2007`, `promise-resolution`, `provably-injective`, `disjoint-images`

## Exact Quoted Statement

From §5 (`Conclusion`, `0707.4255v1` `main.tex` L1800–1813):
> "Another question that arises is whether the fact that we require the Boolean circuits in the promise axioms to be *provably injective* and to *provably posses disjoint images* (that is, provably inside resolution) constitutes a real restriction. (Note that the lower bound for resolution under the promise $2^{\delta n}$ in Section~\ref{secSmlPro} did not use at all these requirements.) In other words, we ask whether there is a sequence of circuits $C^{(1)},\ldots,C^{(t)}$ for which adding the axiom $\vee_{i = 1}^t {C^{(i)}(\vec W ) \equiv X}$ (where the parameter $t$ and the number of variables in $m$ are taken from the smaller promise axiom~\ref{defAx2}) to resolution (or a stronger proof system) gives a super-polynomial speed-up for some contradictory family of formulas over standard resolution (or the stronger proof system); but that we cannot prove efficiently in resolution (or the stronger proof system) that $C^{(1)},\ldots,C^{(t)}$ are injective or that they have pairwise disjoint images?"

## Origin Year & Connection to P vs NP

- **Origin Year:** **2007** (`arXiv:0707.4255v1` / ICALP 2007; 19 years old).
- **Connection to P vs NP / Proof Complexity:** Investigates whether syntactic soundness certification (requiring Resolution to prove injectivity and disjointness of circuit images inside $\mathrm{PRM}_{C,\Lambda}$) strictly weakens promise proof systems compared to semantic soundness under promise $\Lambda = 2^{\delta n}$, bridging circuit hardness (hard-to-certify injective maps) with proof-system speed-ups.

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-11-29T02:53:57Z` – `2026-11-29T02:54:48Z`
- **Local snapshot search:** `.venv/bin/python tools/novelty_grep.py 0707.4255 "Complexity of Propositional Proofs under a Promise" "promise resolution"` -> `0` lines across `1,719` files.
- **Live isitsolved check:** `.venv/bin/python tools/isitsolved_watch.py query 0707.4255 "promise resolution"` -> `0` hits.
- **arXiv & Web literature search (2007–2026):**
  - `.venv/bin/python tools/arxiv_fetch.py query "(cat:cs.CC OR cat:cs.LO OR cat:math.LO) AND (abs:\"promise resolution\" OR (abs:\"promise\" AND abs:\"proof complexity\"))"` -> `2` hits (`0707.4255v1` itself and an unrelated 2025 LLM theorem-proving paper `2504.19188v1`).
  - Web searches (`"Complexity of Propositional Proofs under a Promise" "provably injective" OR "disjoint images" ... 2008..2026`, `"Dershowitz" "Tzameret" "promise" "proof complexity" cited ...`) -> `0` resolutions of the §5 Question 2.
- **Bounded search caveat:** Full *ACM TOCL* (2010) journal PDF behind ACM paywall, though arXiv `0707.4255v1` comment notes it is the full 32-page journal version (`ACM TOCL, 11(3):1-29, 2010`); Gate 2 watcher check requested.

## Candidate Resolution Summary

- **Answer:** **YES** — unconditionally proved for **Resolution** and every fixed-depth **$\mathsf{AC}^0$-Frege** system.
- **Construction & Proof (`PROOF.md` + `verify.py`):**
  1. For any fixed $0 < \delta < 1$, set $t = \lceil (1-\delta)n \rceil$, $r' = \lfloor \sqrt{\lfloor \delta n / 2 \rfloor} \rfloor - 1 = \Theta(\sqrt{n})$, and $m = r'(r'+1) \le n - t - 1$. Construct semantically injective, pairwise-disjoint polynomial-size circuits $C^{(1)}, \dots, C^{(t)}$ ($C^{(k)} : \{0,1\}^{n-k} \to \{0,1\}^n$), each encoded as $n$ distinct single-output circuits with disjoint internal extension variables (`main.tex` L598–602, L1920–1927): for $1 \le j \le n-1$, $C_j^{(1)}(\vec W_1)$ embeds an independent copy $C_{\Phi,j}(w_2,\dots,w_{m+1})$ evaluating $\mathrm{PHP}_{r'}$ (using balanced binary fan-in-2 $\lor$-trees for the width-$r'$ pigeon clauses) via $y_j^{(1)} = w_j \land \neg y_{\mathrm{out}, j}$, while $C_n^{(1)}(\vec W_1)$ computes $y_n^{(1)} = w_1 \land \neg w_1 \equiv 0$, and $C^{(k)}(\vec W_k) = (\vec W_k, 0, 1^{k-1})$ for $k \ge 2$.
  2. Since $\mathrm{PHP}_{r'}$ is unsatisfiable, $C^{(1)}(\vec W_1) = (\vec W_1, 0)$ identically, so all $C^{(k)}$ are injective, pairwise disjoint, and cover $2^n - 2^{n-t} \ge 2^n - 2^{\delta n}$ assignments (sound under $\Lambda = 2^{\delta n}$).
  3. For $K_n(X) := \mathrm{PHP}_{r'}(x_1,\dots,x_m) \cup \{\{x_{n-t+1}\}, \dots, \{x_n\}\}$ (variable-disjoint $\mathrm{PHP}_{r'}$ plus unit clauses $x_{n-t+1}=\dots=x_n=1$), Resolution without $\mathrm{RST}$ requires $2^{\Omega(\sqrt{n})}$ size (Haken 1985) and depth-$d$ $\mathsf{AC}^0$-Frege requires $2^{\Omega(n^{\epsilon_d/2})}$ size (Pitassi–Beame–Impagliazzo 1993; Krajíček–Pudlák–Woods 1995), whereas $K_n(X) \cup \mathrm{RST}$ admits an explicit $14t + 1 = O(n)$-step Resolution refutation (`verify.py` constructs and checks every step syntactically on $n \in \{14,16,26\}$).
  4. Under a partial-assignment restriction $\rho$ ($\vec W_1 = \vec 0$, $w_1^{(2)} = 1$, $y_{\mathrm{out},j} = 1$, internal $\land$-gates $= 1$, top clause-gates $= 1$; handling both literal `main.tex` `defINJ` and bidirectional `defINJ`) followed by the unbounded-fan-in depth-$1$ De Morgan substitution $\sigma(g_{a,S_\alpha}^{(j)}) = \bigvee_{b \in S_\alpha} p_{a,b}$, any size-$S$ Resolution or depth-$d$ $\mathsf{AC}^0$-Frege refutation of $\neg \mathrm{INJ}_1$ yields a depth-$(d + O(1))$ (depth $\le 3$ for Resolution) $\mathsf{AC}^0$-Frege refutation of $\mathrm{PHP}_{r'}$ of size $O(S \cdot \mathrm{poly}(n) + n^{2.5})$, requiring $S \ge 2^{\Omega(n^{\epsilon'_d})}$ by Pitassi–Beame–Impagliazzo (1993) and Krajíček–Pudlák–Woods (1995).
