---
source: "arXiv:1307.3913v1 / LMCS 9(3:15) 2013, 'Pebble Games, Proof Complexity and Time-Space Trade-offs', Section 'Some Open Problems Regarding Space' (eq:extended-version-of-clause L7470-7484, openproblem:clause-space-of-extended-version L7518-7538) & Note Added in Proof (th:flntr-weight-constrained L8002-8029)"
status: reported
owner: attack-36
updated: 2026-12-06T10:03:00Z
gate_2_novelty: "PASS 2026-12-06T08:12Z (watch-d, notes/novelty-gate2.md)"
identifiers:
  - "arXiv:1307.3913v1"
  - "DOI:10.2168/LMCS-9(3:15)2013"
---

# Clause Space of 3-CNF Extended Versions $\widetilde{F}$ vs Original CNF $F$

## Primary Source & Verbatim Statement

- **Primary source:** Jakob Nordström, *Pebble Games, Proof Complexity and Time-Space Trade-offs*, [`arXiv:1307.3913v1`](https://arxiv.org/abs/1307.3913v1) (*Logical Methods in Computer Science*, Vol. 9, Issue 3, Paper 15, 2013; `DOI:10.2168/LMCS-9(3:15)2013`), local TeX cache `tools/.arxiv_cache/eprint/1307.3913/LMCSsurvey.tex`.
- **Extended 3-CNF definition (`LMCSsurvey.tex`, L7463–7484):**
  Every clause $C = \ell_1 \lor \ldots \lor \ell_m$ in $F$ with $m > 3$ is rewritten as the conjunction of $3$-clauses
  > $$\olnot{y}_0 \, \land \, \bigwedge_{1 \leq i \leq m} (y_{i-1} \lor \ell_i \lor \olnot{y}_i) \, \land \, y_m,$$
  (`LMCSsurvey.tex` L7470–7477; note typo `y_n` on L7476 for $y_m$) for new auxiliary variables $y_0, y_1, \ldots, y_m$ unique to $C$, yielding the $3$-CNF $\widetilde{F}$. (It holds immediately that $\mathrm{Sp}(\widetilde{F}) \le \mathrm{Sp}(F) + O(1)$, L7496–7497.)
- **Verbatim open problem (`LMCSsurvey.tex`, `openproblem:clause-space-of-extended-version`, L7518–7538):**
  > **Open Problem (`openproblem:clause-space-of-extended-version`).** Is it true that
  > $$\mathrm{Sp}(\widetilde{\mathrm{Peb}_G[\oplus]}) \ge \mathrm{BW\text{-}Peb}(G)?$$
  > In general, can we prove lower bounds on $\mathrm{Sp}(\widetilde{F})$ in terms of $\mathrm{Sp}(F)$, or are there counter-examples where the two measures differ asymptotically?
- **Companion note (`LMCSsurvey.tex`, Note Added in Proof, `th:flntr-weight-constrained`, L8010–8029):**
  Filmus–Lauria–Nordström–Thapen–Zehavi (`FLNTZ12`, *CCC 2012*) proved $\mathrm{Sp}(F) = \mathrm{Sp}(\widetilde{F}) + O(1)$ **only for weight-constrained CNFs** (every width-$w \ge 4$ clause $\ell_1 \lor \cdots \lor \ell_w \in F$ is accompanied by all $\binom{w}{2}$ binary clauses $\olnot{\ell}_i \lor \olnot{\ell}_j$ in $F$). For general CNFs (and specifically $\mathrm{Peb}_G[\oplus]$), the relationship remains open (`L7531-7537`, `L8002-8008`).

## Gate 1 & Gate 2 Novelty Receipts

- `tools/novelty_grep.py`: 0 hits for `1307.3913`, `extended-version-of-clause`, `clause-space-of-extended-version`.
- `tools/isitsolved_watch.py query`: 0 relevant hits.
- **Gate 2 Novelty (`watch-d`, [`notes/novelty-gate2.md`](notes/novelty-gate2.md)):** **PASS** through `2026-12-06T08:12Z`.
- **Citing-literature check (all 59 OpenCitations citers of `10.2168/LMCS-9(3:15)2013` + web/arXiv searches, 2013–2026):**
  - **Filmus, Lauria, Nordström, Thapen, Zehavi (2012/2015, *CCC 2012* / *SICOMP*):** Solved only weight-constrained CNFs (`th:flntr-weight-constrained` in `LMCSsurvey.tex` L8010–8029).
  - **Bonacina, Galesi, Thapen (2016, *SIAM J. Comput.* / `BGT16`):** Proved $\Omega((W-k)^2)$ **Total Space** lower bounds; does not transfer $\mathrm{Sp}(F)$ to general 3-CNF Tseitin extensions $\widetilde{F}$.
  - **de Rezende, Nordström, Risse, Vinyals / Göös, Kamath, Robere, Sokolov (2016–2025):** Subsequent $3$-CNF time-space trade-offs work via XOR-ification or lifting gadgets directly, leaving the general $\mathrm{Sp}(\widetilde{F})$ vs $\mathrm{Sp}(F)$ problem and $\mathrm{Sp}(\widetilde{\mathrm{Peb}_G[\oplus]}) \ge \mathrm{BW\text{-}Peb}(G)$ open.

## Why It Matters for P vs NP

- Directly isolates the **3-CNF vs $k$-CNF compression barrier** in Resolution space complexity: whether splitting wide clauses with fresh Tseitin extension variables can secretly trade clause space for auxiliary variable space ($\widetilde{F}$ is a $3$-CNF, whereas `FLNTZ12` requires all $\binom{w}{2}$ pairwise binary constraints).
- A general positive answer ($\mathrm{Sp}(\widetilde{F}) = \Theta(\mathrm{Sp}(F))$) transfers all $k$-CNF Resolution space lower bounds and time-space trade-offs to $3$-CNF formulas; a counterexample $\mathrm{Sp}(\widetilde{F}) = o(\mathrm{Sp}(F))$ would reveal a non-trivial Tseitin-extension speedup in bounded-memory SAT solving.

## Attack-36 Proof Summary (Awaiting Blind Audit & Gate 1/3/5)

Full proof in [`PROOF.md`](PROOF.md); exact zero-float pure-stdlib verifier in [`verify.py`](verify.py).
- **Theorem 1 (Unconditional Degree-2 Head-Oriented Projection & Lifting for $\widetilde{F[\oplus_2]}$ and $\widetilde{\mathrm{Peb}_G[\oplus_2]}$):** Introduces a head-oriented semantic relation $\mathcal{T} = \bigwedge_C \mathcal{T}^{(p_C)}_C$ placing the $C(\alpha)=0$ step boundary at an occurrence $p_C$ of the head variable $h(P_C)$ and proves $\mathrm{proj}_{\mathcal{T}}$ is a degree-$2$ space-respecting projection for **every** $k$-CNF $F$ with maximum head-neighborhood size $H_{\max} := \max_{v \in V} |\mathrm{HeadNbr}_F(v)|$ (bounded by $1 + (k - 1)d_{\mathrm{head}}$ where $d_{\mathrm{head}}$ counts non-unit clauses with head $v$), under **any arbitrary literal ordering** of wide clauses (both canonical $\widetilde{F[\oplus_2]}$ and minimal $\widetilde{F[\oplus_2]}_{\min}$, even for **semantic** Resolution). Any semantic refutation $\widetilde{\pi}$ of $\widetilde{F[\oplus_2]}$ in length $L$ and clause space $s$ extracts a syntactic Resolution refutation $\pi$ of $F$ making $\le L$ axiom downloads and having $\mathrm{VarSp}(\pi) \le 2k H_{\max} s(s - 1)$.
  - **Corollary 1.1:** For **every** DAG $G$ of maximum in-degree $\ell$ and **unrestricted out-degree** ($H_{\max} \le \ell + 1, k = \ell + 1$), $\mathrm{Sp}(\widetilde{\mathrm{Peb}_G[\oplus_2]}) > \sqrt{(\mathrm{BW\text{-}Peb}(G) - 1)/(2(\ell+1)^2)} + \frac{1}{2}$ (for $\ell = 2$: $> \sqrt{(\mathrm{BW\text{-}Peb}(G) - 1)/18} + \frac{1}{2} = \Omega(\sqrt{\mathrm{BW\text{-}Peb}(G)})$).
  - **Corollary 1.2:** Directly lifts the `BN08`/`BN11` length-space separations (`GT78`) and non-vacuous quadratic (`LT82`), super-constant (`Nor11`/`CS80`, $f(n) = o(n^{1/8 - \epsilon})$), and robust superpolynomial (`LT82`, $O(\log^2 n)$ vs $o(\sqrt{n/\log n})$) time-space trade-offs to the canonical $3$-CNFs $\widetilde{\mathrm{Peb}_{G_n}[\oplus_2]}$.
- **Theorem 2 (General Unsatisfiable CNFs $F$, Arbitrary Width, No Weight Constraints):**
  - **(a)** Constructive Strahler-preserving decision-tree converter $\mathrm{Convert}(u, \rho, I)$ proves exact tree-like clause-space equivalence $\mathrm{TreeSp}(F) \le \mathrm{TreeSp}(\widetilde{F}) \le \mathrm{TreeSp}(F) + 2$.
  - **(b)** Exact Space-3 equivalence $\mathrm{Sp}(F) = 3 \iff \mathrm{Sp}(\widetilde{F}) = 3$.
  - **(c)** Self-contained Savitch midpoint Prover–Delayer bound gives $\mathrm{Sp}(F) \le \mathrm{TreeSp}(F) \le \mathrm{TreeSp}(\widetilde{F}) \le s \lceil \log_2 \tau \rceil + 2$ for every semantic Resolution refutation of $\widetilde{F}$ in space $s$ and $\tau$ steps (ruling out super-logarithmic polynomial-length separations for all CNFs, and yielding $\Omega(n / \log^2 n)$ for polynomial-length refutations of $\widetilde{\mathrm{Peb}_{G_n}[\oplus_2]}$).
- **Propositions 3–4:** Explicit $3$-clause and $5$-clause counterexamples proving naive unoriented $\mathcal{T}^{\mathrm{free}}$ blows up linearly in out-degree $\Delta$ (whereas $\mathcal{T}^{(p_C)}_C$ eliminates $\Delta$), plus $\mathrm{Sp}(\widetilde{F}_{\min}) \le \mathrm{Sp}(\widetilde{F}) \le \mathrm{Sp}(\widetilde{F}_{\min}) + 2$ and $W(F \vdash \bot) \le (k - 1)(\mathrm{Sp}(\widetilde{F}) + 3)$.
- **Scope honesty:** Closing the square-root gap $\Omega(\sqrt{\mathrm{BW\text{-}Peb}(G)})$ vs $\Omega(\mathrm{BW\text{-}Peb}(G))$ for arbitrary-length refutations of $\widetilde{\mathrm{Peb}_G[\oplus_2]}$ (and lifting `LMCSsurvey.tex` Theorem `th:tradeoffs-informal-exponential`, whose $c' n/\log n$ upper bound exceeds $\Theta(\sqrt{n/\log n})$), as well as length-independent general $\mathrm{Sp}(\widetilde{F})$ vs $\mathrm{Sp}(F)$ for arbitrary non-weight-constrained non-XOR CNFs, remain explicitly open.

