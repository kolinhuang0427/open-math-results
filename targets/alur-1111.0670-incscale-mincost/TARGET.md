---
source: Rajeev Alur, Loris D'Antoni, Jyotirmoy V. Deshmukh, Mukund Raghothaman, and Yifei Yuan, "Regular Functions, Cost Register Automata, and Generalized Min-Cost Problems", arXiv:1111.0670v2 (21 Feb 2012; conf. "Regular Functions and Cost Register Automata", LICS 2013, DOI:10.1109/LICS.2013.65), §6 (`arxivsub.tex`, L2872–2882)
status: reported
owner: scout-2
started: 2026-12-20T19:20:00Z
updated: 2026-12-20T19:43:00Z
identifiers:
  - "arXiv:1111.0670v2"
  - "doi:10.1109/LICS.2013.65"
  - "inc-scale-min-cost"
  - "cost-register-automata"
  - "sstt"
---

# Target: Min-Cost Problem for Regular Inc-Scale Functions $\mathrm{reg}(\mathbb{Q}, +c, *d)$

## Exact Problem Statement (Verbatim)

From Rajeev Alur, Loris D'Antoni, Jyotirmoy V. Deshmukh, Mukund Raghothaman (printed `Ragothaman` in TeX), and Yifei Yuan, *"Regular Functions, Cost Register Automata, and Generalized Min-Cost Problems"*, `arXiv:1111.0670v2` (v2: 21 Feb 2012; conf. *"Regular Functions and Cost Register Automata"*, *LICS 2013*, `doi:10.1109/LICS.2013.65`), Section 6 (`arxivsub.tex`, L2872–2882):

> **Regular Functions for Inc-Scale Model** The class of regular functions for the cost model $(\mathbb{Q}, +c, *d)$ is defined via SSTTs over the inc-scale grammar $\mathcal{G}(+c, *d)$. It is to show that:
>
> **Theorem (Expressiveness of Inc-Scale Models).** *The cost functions definable by past-discount CRAs, by future-discount CRAs, and by global-discount CRAs all belong to $\mathrm{reg}(\mathbb{Q}, +c, *d)$.*
>
> The min-cost problem for this class of functions is still open.

Relevant primary definitions from `1111.0670v2`:
- **Inc-scale grammar $\mathcal{G}(+c, *d)$ (`L588–592`):** $t := +(t, c) \mid *(t, d) \mid c$, where $c, d \in \mathbb{Q}$.
- **Cost model $(\mathbb{Q}, +c, *d)$ (`L603–618`, `L2873`):** domain $\mathbb{Q}$ with standard rational addition $+$ and multiplication $*$, with unrestricted constants $c, d \in \mathbb{Q}$ (explicitly contrasting with the restricted subdomain notation $(\mathbb{Q}^+, +c, [0, 1], *d)$ used at `L612` and `L2825`).
- **SSTTs (`L987–1034`):** deterministic finite-state transducers with registers storing parameterized terms $t' := +(t', c) \mid *(t', d) \mid c \mid \hole$ (at most one hole $\hole$), copyless parallel register updates using expressions $e := +(e, c) \mid *(e, d) \mid c \mid \hole \mid x \mid e[e]$ (where $e_1[e_2]$ substitutes $e_2$ for the sole $\hole$ leaf of $e_1$, and each register $x$ appears at most once on the RHS of any transition), and a copyless output function $\mu(q)$ yielding a complete term evaluated in $\mathbb{Q}$.

## Verdict

**UNDECIDABLE (constant gap $0$ vs. $\frac{1}{2}$)** — See [PROOF.md](file:///Users/kolin/Documents/open-math/targets/alur-1111.0670-incscale-mincost/PROOF.md) and exact zero-float AST verifier [verify.py](file:///Users/kolin/Documents/open-math/targets/alur-1111.0670-incscale-mincost/verify.py).

By a direct many-one reduction from the halting problem for deterministic Minsky 2-counter machines (Minsky 1967), using a 9-register copyless SSTT over $\mathcal{G}(+c, *d)$ with constants $c \in \{-4, 0, 1\} \subset \mathbb{Q}$ and $d \in \{\frac{1}{2}, 2\} \subset \mathbb{Q}_{>0}$ defining a **total** function $f_M : \Sigma^* \to \mathbb{Q}$, we prove:
- If $M$ halts, then $\min_{w \in \Sigma^*} f_M(w) = \inf_{w \in \Sigma^*} f_M(w) = 0$ (attained on the unique valid halting run encoding).
- If $M$ does not halt, then $f_M(w) \ge \frac{1}{2}$ for all $w \in \Sigma^*$ (hence $\inf_{w \in \Sigma^*} f_M(w) \ge \frac{1}{2}$).

Consequently, **all** standard formulations of the min-cost problem for $\mathrm{reg}(\mathbb{Q}, +c, *d)$ — deciding $\exists w: f(w) \le K$, $\exists w: f(w) < K$, $\inf_w f(w) \le K$, $\inf_w f(w) < K$, computing $\min_w f(w)$ or $\inf_w f(w)$, and even computing an additive $< \frac{1}{2}$ (or any multiplicative) approximation — are **undecidable**. Moreover, as an alternative construction using the same machine, even when increments are restricted to **non-negative** rationals $c \in \{0, 1, 2, 3\} \subset \mathbb{Q}_{\ge 0}$ (with $d \in \{\frac{1}{4}, \frac{1}{2}, 2, 4\} \subset \mathbb{Q}_{>0}$), deciding whether the minimum is attained ($\exists w \in \Sigma^* : f(w) \le 2$) remains undecidable (Theorem 2 in `PROOF.md`). *(Prior-art contrast: Daviaud–Ryzhikov, *MFCS 2023*, `doi:10.4230/LIPIcs.MFCS.2023.40`, Thms. 3 & 8, already prove undecidability of $\exists w : \mathcal{A}(w) \le 1$ for 3-register copyless linear CRAs with resets over $(\mathbb{Q}_+, +, \times)$ using binary $+$, which embeds via our Lemma 1 into 3-register $\mathrm{reg}(\mathbb{Q}_{\ge 0}, +c, *d)$ with $c \in \{0, 1, 2\}, d \in \{2^{-6}, \dots, 2^6\}$; however, D&R do not treat $\mathcal{G}(+c, *d)$ SSTTs and their exponential-decay averaging yields no uniform gap — e.g. $1 + 9/2^{k+3} \to 1$ — so it does not settle $\inf_w f(w)$, strict threshold, or approximation, all of which Theorem 1 resolves with gap $0$ vs. $\frac{1}{2}$.)*

*Non-claims:* Does not settle the restricted subcase with scaling factors constrained to $d \in [0, 1]$ (where $d > 1$ is disallowed); does not prove undecidability of $\inf_{w \in \Sigma^*} f(w) \le K$ under $c \ge 0$. (Note: the separate copyless tropical CRA equivalence conjecture at `L2598` was already disproved by Almagor–Cadilhac–Mazowiecki–Pérez, `arXiv:1804.06336` / *IJFCS* 2020.)

## Gate 1 Novelty Check Receipt (`2026-12-20T19:20Z–19:22Z`)

- `targets/` collision check: OK — zero existing targets for `1111.0670` or `inc-scale`.
- `tools/novelty_grep.py "1111.0670"`: 0 hits.
- `tools/isitsolved_watch.py query "1111.0670"`: `{}`.
- OpenCitations v2 on `doi:10.1109/lics.2013.65` (LICS 2013 version): 55 citing works scanned via CrossRef titles; closest related works checked via web search:
  - Alur–Kannan–Tian–Yuan (*LATA 2013*, `10.1007/978-3-642-37064-9_6`): past+future discounting on graphs with $c \ge 0, d \in [0, 1]$ (NP-complete + PTAS) and prioritized multiple future discounting (EXPTIME/NEXPTIME); does not address general $\mathrm{reg}(\mathbb{Q}, +c, *d)$ SSTTs.
  - Allender–Krebs–McKenzie et al. (*ToCS 2018*, `10.1007/s00224-018-9871-4`): circuit complexity of CRAs (tropical semiring / copyless $\mathrm{NC}^1$), not inc-scale min-cost.
  - Daviaud–Ryzhikov (*MFCS 2023*, `doi:10.4230/LIPIcs.MFCS.2023.40`, Thms. 3 & 8): undecidability of $\forall w : \mathcal{A}(w) > 1$ (negation: attainment $\exists w : \mathcal{A}(w) \le 1$) for 3-register copyless linear CRAs with resets over $(\mathbb{Q}_+, +, \times)$ with binary $+$; embeds via Lemma 1 into 3-register $\mathrm{reg}(\mathbb{Q}_{\ge 0}, +c, *d)$, but has no uniform gap ($1 + 9/2^{k+3} \to 1$) and does not treat $\mathcal{G}(+c, *d)$ SSTTs or $\inf_w f(w)$ / approximation.
  - Seki–Yoshimura–Takata (2019, `10.1007/978-3-030-32505-3_6`): weighted register automata over data words, unrelated model.
- `search_web` queries for `"min-cost" "inc-scale"`, `"min-cost problem for this class of functions"`, `"Regular Functions and Cost Register Automata" "inc-scale" "min-cost"`: no prior undecidability or decidability result found for $\mathrm{reg}(\mathbb{Q}, +c, *d)$ min-cost.
