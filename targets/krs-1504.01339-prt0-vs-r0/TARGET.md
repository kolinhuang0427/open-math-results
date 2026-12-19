---
source: "Robin Kothari, David Racicot-Desloges, and Miklos Santha, 'Separating decision tree complexity from subcube partition complexity' (arXiv:1504.01339v1 [cs.CC], Apr 2015 / APPROX-RANDOM 2015, LIPIcs 40:915–930, Section 2.2 L455 & Section 5 'Discussion and open problems', partition17_arxiv.tex L900–912)"
status: reported
owner: scout-3
updated: 2026-12-19T18:42:00Z
identifiers:
  - "arXiv:1504.01339"
  - "arXiv:1504.01339v1"
  - "doi:10.4230/LIPIcs.APPROX-RANDOM.2015.915"
---

# Zero-Error Partition Bound vs. Zero-Error (Expected) Randomized Query Complexity

## Verbatim Open Problem (`arXiv:1504.01339v1`, `partition17_arxiv.tex`)

Section 2.2 (`Partition bounds`, L455):
> Recall that both partition bounds lower bound randomized query complexity, as shown in \cite{JLV14}. In particular, for all $\varepsilon > 0$, $\text{PRT}_\varepsilon(f) \leq \text{PPRT}_\varepsilon(f) \leq R_\varepsilon(f)$ and, when $\varepsilon=0$, we have that $\text{PRT}_0(f) \leq \text{PPRT}_0(f) \leq D(f)$. It is not known if the zero-error partition bound also lower bounds zero-error randomized query complexity.

Section 5 (`Discussion and open problems`, `sec:disc`, L900–902, L912):
> Formally, the \emph{$\varepsilon$-error expected randomized query complexity of $f$} is $R_\varepsilon^{\e}(f)= \min_{B \in \mathcal{R}_{\varepsilon}(f)}\max_{x} C(B,x))$. Observe that since this generalizes zero-error randomized query complexity, $R^\e_0(f) = R_0(f)$, and it is immediate that, for all $\varepsilon \geq 0$, we have that $R^{\e}_{\varepsilon}(f) \leq R_{\varepsilon}(f) \leq D(f)$.
>
> Finally it would be interesting to know if the partition bounds also lower bound expected randomized query complexity, and in particular whether the zero-error partition bound lower bounds zero-error randomized query complexity.

## Exact Definitions (`partition17_arxiv.tex` L261–264, L407–432)

- **Zero-error randomized query complexity $R_0(f) = R_0^{\mathsf{E}}(f)$:** $\min_{B \in \mathcal{R}_0(f)} \max_x \mathbb{E}_{A \sim b}[C(A,x)]$, where $\mathcal{R}_0(f)$ is the set of distributions $b$ over deterministic decision trees computing $f$ with zero error.
- **Zero-error partition bound $\mathrm{PRT}_0(f) \defeq \frac{1}{2}\log_2(\mathrm{prt}_0(f))$** (`def:prt` at $\varepsilon = 0$):
  $$\mathrm{prt}_0(f) = \min_{w_{S,z} \ge 0} \sum_{z=0}^1 \sum_{S \in \mathcal{S}_n} w_{S,z} \cdot 2^{|I_S|} \quad \text{s.t.} \quad \sum_{S: x \in S} w_{S,f(x)} \ge 1,\; \sum_{S: x \in S} \sum_{z=0}^1 w_{S,z} = 1 \;\; (\forall x \in \{0,1\}^n).$$
  Equivalently, restricting to monochromatic subcubes $S$ of $f$ with $\sum_{S: x \in S} w_S = 1$ ($\forall x$). The exact LP dual is:
  $$\mathrm{prt}_0(f) = \max_{y \in \mathbb{R}^{2^n}} \sum_{x \in \{0,1\}^n} y_x \quad \text{s.t.} \quad \sum_{x \in S} y_x \le 2^{|I_S|} \;\; (\text{all monochromatic subcubes } S).$$
- **Zero-error public-coin partition bound $\mathrm{PPRT}_0(f) \defeq \frac{1}{2}\log_2(\mathrm{pprt}_0(f))$** (`def:pprt` at $\varepsilon = 0$), satisfying $\mathrm{PRT}_0(f) \le \mathrm{PPRT}_0(f)$ (Proposition in §2.2, L437–440).

(Note: matching `JLV14` `arXiv:1401.4512v1` L334, where $\frac{1}{2}\log_2 \mathrm{prt}_\varepsilon(f) \le R_\varepsilon(f)$ for worst-case $R_\varepsilon$.)

## Gate 1 Novelty Receipt (`2026-12-19T18:22Z`)

- `targets/` & `RESULTS.md`: 0 duplicates (only `jain-klauck-0910.4266-adv-vs-prt`, which covers bounded-error $R_{1/3}$ and $\mathrm{adv}$ vs. $\log \mathrm{prt}_{1/3}$, not $\mathrm{PRT}_0$ vs. $R_0$).
- `tools/novelty_grep.py "1504.01339" "prt_0" "pprt_0" "zero-error partition" "subcube partition"`: `0 lines across 0/64 files in 0.03s`.
- `tools/isitsolved_watch.py query "1504.01339" "partition bound" "zero-error partition" "subcube partition"`: `0` hits for `1504.01339` or zero-error query partition bound.
- OpenAlex citers checked in full:
  - `KRS15` (`W1810597274`, 14 citers incl. `2612.06977` [counting subcube partitions, 0 hits], `1512.00661` [$D$ vs $D^{sc}$], Al-Dhalaan–Ben-David STOC 2026 [Monte Carlo to Las Vegas], Köhler-Schindler–Steif 2026 [distributional measures], `1605.09071` [BDK16, sabotage], CCC 2016 AKK16 / Göös–Jayram, ICALP 2017 GPW): 0 resolutions of $\mathrm{PRT}_0$ vs. $R_0$.
  - `JLV14` (`W1812653166`, 18 citers) and `JK10` (`W2107933515`, 94 citers; checked `2609.26757` [quantum $Q_0$/$Q_E$ certification] and `2610.31638` [randomized composition]): 0 resolutions.
- arXiv API: `all:"partition bound" AND all:"zero-error"` → 1 result (`1605.09071v2`, BDK16, checked TeX: no `prt_0`/`R_0` comparison); `all:"public-coin partition bound"` → 2 results (`1401.4512v1`, `1504.01339v1`).
- Web searches: 0 prior counterexamples or proofs of $\mathrm{PRT}_0(f) \le R_0(f)$ (or $\Omega$/$O$ asymptotic relation).
