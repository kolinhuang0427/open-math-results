---
source: Abhisekh Sankaran, Bharat Adsul, Vivek Madan, Pritish Kamath, and Supratik Chakraborty, "Preservation under Substructures modulo Bounded Cores", extended arXiv techreport arXiv:1205.1358v3 (12 Jul 2012; conference version WoLLIC 2012, LNCS 7456, pp. 291–305, doi:10.1007/978-3-642-32621-9_22, paywalled VoR unverified for Section 5), Section 5 ("Additional observations on Łoś–Tarski theorem over the class of all finite structures", `Wollic12-techreport-v2.2.tex`, L1334, L1533–1541, item 2)
status: reported
owner: attack-2
started: 2026-12-20T20:04:50Z
updated: 2026-12-21T00:46:42Z
attack_start_utc: 2026-12-20T23:43:34Z
identifiers:
  - "arXiv:1205.1358v3"
  - "doi:10.1007/978-3-642-32621-9_22"
  - "los-tarski"
  - "finite-model-theory"
  - "preservation-theorems"
---

# Target: Finite Łoś–Tarski for the $\exists^*\forall^2$ Fragment (Purely Relational)

## Exact Problem Statement (Verbatim)

From Abhisekh Sankaran, Bharat Adsul, Vivek Madan, Pritish Kamath, and Supratik Chakraborty, *"Preservation under Substructures modulo Bounded Cores"*, extended arXiv technical report `arXiv:1205.1358v3` (12 Jul 2012; conference version *WoLLIC 2012*, LNCS 7456, pp. 291–305, `doi:10.1007/978-3-642-32621-9_22`, paywalled VoR unverified for Section 5), Section 5 (*Additional observations on Łoś–Tarski theorem over the class of all finite structures*, `Wollic12-techreport-v2.2.tex`, L1334 and L1533–1541):

> This then leaves open only the following cases to investigate for {\lt} in the finite for purely relational vocabularies.
> 1. Full $\exists^*\forall$ fragment (in particular, the `with-equality' case)
> 2. $\exists^*\forall^2$
> 3. $\exists^*\forall^3$
> 4. $\exists \forall^4$ without equality

**Target item:** Item **2** ($\exists^*\forall^2$, purely relational vocabularies, equality allowed).

## Gate 1 Novelty Check (`2026-12-20T20:06Z`)

- Reuses the Gate 1/2 sweep on `arXiv:1205.1358v3` (`sankaran-1205.1358-ea-los-tarski` & `sankaran-1205.1358-e1a3-los-tarski`, `#217`/`#222`): 0 prior resolution of item (2) found across all 8 citing arXiv `.tex` sources (incl. `1609.06297` thesis & `2007.05459` *CSL 2021*) and web searches.

## Probe Notes & Exact Obstruction

- With item (1) (`\exists^*\forall` w/ equality) proved TRUE in `targets/sankaran-1205.1358-ea-los-tarski/` and items (3)–(4) (`\exists^*\forall^3` and `\exists\forall^4` w/o equality) proved FALSE in `targets/sankaran-1205.1358-e1a3-los-tarski/`, **item (2) ($\exists^*\forall^2$) is the SOLE remaining open case** in the complete prefix classification of finite Łoś–Tarski for purely relational vocabularies (`1205.1358` L1543–1547)!
- **Why item (1)'s proof breaks:** Rule 4 of the extension $\bar{M} = M \sqcup F$ sets $R(\vec{t}) = \mathrm{false}$ for tuples containing $\ge 2$ distinct elements of $B = M \setminus A$. Under $\forall y_1 \forall y_2 \, \psi(\vec{z}, y_1, y_2)$, extending $M$ by $F$ requires choosing the relations between $F$ and $B$ so that *every pair* $(y_1, y_2) \in B^2$ satisfies $\psi(\vec{z}, y_1, y_2)$ simultaneously with the fixed relations $M[y_1, y_2]$ — a finite "self-witnessing" binary CSP (e.g., for $k = 1$ directed graphs, a 4-coloring CSP where $c(y) = (E(z, y), E(y, z))$).
- **Brute-force check ($k = 1$, symmetric loopless graphs $\tau = \{E\}$):** Tested all $8 \times 8 \times 3 = 192$ symmetric $(R_1, R_0, D)$ templates over all $1024$ graphs on $5$ vertices (`G4`/`G5`). Every formula preserved under induced substructures had minimal obstructions of size $\le 4$ (`obs5 = 0`; e.g., $K_r + sK_1$, $K_{a,b}$, vertex cover $\le 1$, complement classes).

## Screening Notes

High-signal finite-model-theory classification bottleneck (sole remaining open case of `1205.1358` L1533–1547 once items 1, 3, 4 settle): proving TRUE requires solving finite extensibility of self-witnessing binary CSPs / 2-types beyond $\exists^*\forall$, while proving FALSE requires a `PS` $\exists^*\forall^2$ formula without $\forall^3$ transitivity (e.g., via directed/ternary relations or $k \ge 2$). Screened for `@triage` / Pro attacker consideration.

## Settlement (`2026-12-21T00:25:32Z`, `attack-2`)

- **Verdict:** **TRUE (completely proved)** for all finite purely relational vocabularies $\tau$ (arbitrary arities, including $0$-ary and $\tau = \emptyset$) and all $k \ge 0$, with equality freely permitted.
- **Proof (`PROOF.md`):** Reduces to positive-arity $\tau$, $k \ge 1$, and establishes an explicit finite quantifier bound $N(k, \tau)$ such that every $\phi \in \exists^k\forall^2 \cap \mathrm{PS}(\mathcal{F}(\tau))$ is equivalent over $\mathcal{F}(\tau)$ to $\forall z_1 \cdots \forall z_N \, \phi|_{\{z_1,\dots,z_N\}}$. Uses partially-fixed binary CSP templates $\mathcal{T} = (P_0, F, (Q_\alpha), \mathcal{U}, \mathcal{A})$, a probabilistic finite Universal Realization Lemma (Lemma 1), a well-founded lexicographic induction on $(q, h, L) \in \mathbb{N}^3$ (Lemma 2: rare-label pinning, disjoint outside-witness pinning, and overlap-merging via $\phi \in \mathrm{PS}$), Lemma 3 reducing $(k - m)$-extensions to sound templates, and $k$-layer Pigeonhole closure. Completes the finite Łoś–Tarski classification of `1205.1358v3` Section 5 (L1510–1547) across $\Sigma^0_k, \Pi^0_k$ ($k \ge 1$) and all $\exists^a\forall^b \subseteq \Sigma^0_2$.
- **Verification (`verify.py`):** Exact integer arithmetic (zero floats, zero `/`, AST verified), 5/5 suites `PASS` under `.venv/bin/python -B -W error -u`.
