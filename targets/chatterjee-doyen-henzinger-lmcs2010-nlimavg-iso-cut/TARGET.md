---
title: "Omega-Regularity of Isolated Cut-Point Languages for Nondeterministic Limit-Average Automata"
status: reported
outcome: proved
source: "K. Chatterjee, L. Doyen, and T. A. Henzinger, Expressiveness and Closure Properties for Quantitative Languages, Logical Methods in Computer Science 6(3:10), 2010, pp. 1–23 (§1 p. 3, §3.1 p. 10)"
identifiers: ["doi:10.2168/LMCS-6(3:10)2010", "lmcs:1084"]
vor_url: "https://lmcs.episciences.org/1084"
vor_pdf_url: "https://lmcs.episciences.org/1084/pdf"
vor_pdf_sha256: "6248a433cc4740229823b24ea9328959ca056147320aa41f0b3f3e5af90a18c0"
license: "CC BY-ND 2.0"
published: "2010-08-30"
area: "Automata theory / weighted automata / formal verification"
problem_type: "YES/NO (expressiveness / omega-regularity)"
owner: scout-1
updated: "2026-12-26T21:50:33Z"
---

# Omega-Regularity of Isolated Cut-Point Languages for Nondeterministic Limit-Average Automata

## Problem Statement

A finite weighted automaton over infinite words is a tuple $\mathcal{A} = \langle Q, q_I, \Sigma, \delta, \gamma \rangle$, where $\delta \subseteq Q \times \Sigma \times Q$ is a total transition relation and $\gamma : \delta \to \mathbb{Q}$ assigns rational weights to transitions. For an infinite run $r$ with weight sequence $v_0 v_1 \dots$, its limit-average value is
$$\mathrm{LimAvg}(v) = \liminf_{n \to \infty} \frac{1}{n} \sum_{i=0}^{n-1} v_i$$
(with the paper noting on p. 5 that all results hold equally for $\limsup$). A nondeterministic `LimAvg`-automaton defines the quantitative language $L_{\mathcal{A}}(w) = \sup \{ \mathrm{LimAvg}(\gamma(r)) \mid r \text{ is a run of } \mathcal{A} \text{ over } w \}$ for $w \in \Sigma^\omega$.

Given a threshold (cut-point) $\eta \in \mathbb{R}$, the associated cut-point language is $L_{\ge \eta} = \{ w \in \Sigma^\omega \mid L_{\mathcal{A}}(w) \ge \eta \}$. The cut-point $\eta$ is *isolated* if there exists $\varepsilon > 0$ such that $|L_{\mathcal{A}}(w) - \eta| > \varepsilon$ for all $w \in \Sigma^\omega$.

In *Expressiveness and Closure Properties for Quantitative Languages*, *Logical Methods in Computer Science* **6**(3:10), 2010, pp. 1–23 (published Aug. 30, 2010; 16.3 years old), Krishnendu Chatterjee, Laurent Doyen, and Thomas A. Henzinger prove that isolated cut-point languages are $\omega$-regular for nondeterministic discounted-sum automata (Theorem 3.4, p. 10) and for deterministic limit-average automata (Theorem 3.5, p. 11). In §3.1 (p. 10), they state verbatim:

> "Now, we show that the isolated cut-point languages of deterministic discounted-sum and limit-average automata are ω-regular. For nondeterministic automata, the same property holds in the discounted-sum case, but the question is open for limit-average."

**Target question (YES/NO):** Let $L : \Sigma^\omega \to \mathbb{R}$ be a quantitative language defined by a finite nondeterministic `LimAvg`-automaton (with rational weights, total transition relation, and $\sup$ over runs), and let $\eta \in \mathbb{R}$ be an isolated cut-point of $L$. Is the cut-point language $L_{\ge \eta}$ always $\omega$-regular (for both $\liminf$ and $\limsup$ semantics)?

## Resolution Summary (`YES`, Both `liminf` and `limsup`)

**Answer: YES** — proved in full in [PROOF.md](PROOF.md).

For every finite total nondeterministic `LimAvg`-automaton $\mathcal{A} = \langle Q, q_I, \Sigma, \delta, \gamma \rangle$ ($\gamma : \delta \to \mathbb{Q}$) and every isolated cut-point $\eta \in \mathbb{R}$ under either $\mathrm{mode} \in \{\liminf, \limsup\}$, the cut-point language equals the $\omega$-regular language
$$L_{\ge \eta}^{\mathrm{mode}} = R := \bigcup_{(S, E) \text{ good}} P_S \cdot L_E^\omega,$$
where $h : \Sigma^* \to \mathbb{B}^{Q \times Q}$ is the Boolean transition-monoid morphism, $(S, E)$ ranges over idempotent linked pairs ($E^2 = E$, $SE = S$, $S = S(p)$ reachable, $E = h(x)$ nonempty) admitting some $x \in L_E$ with $L_{\mathcal{A}}^{\mathrm{mode}}(p x^\omega) > \eta + \varepsilon$, $P_S = \{p \in \Sigma^* : S(p) = S\}$, and $L_E = \{x \in \Sigma^+ : h(x) = E\}$. Moreover, whenever a rational $\eta' \in (\eta - \varepsilon, \eta + \varepsilon)$ is given (in particular for any $\eta \in \mathbb{Q}$), a nondeterministic Büchi automaton recognizing $L_{\ge \eta}^{\mathrm{mode}}$ is effectively computable via finite BFS in $\mathbb{B}^{Q \times Q}$ and Karp's maximum-cycle-mean algorithm.

Proof outline (after normalizing trivial cases and shifting to integer weights $c(e) = D(\gamma(e) - \eta') \in \{-W, \dots, W\}$ with gap $|L_c^{\mathrm{mode}}(w)| > 2\varepsilon_0$):
1. **Idempotent Monochromaticity (Lemma 1) & $L_{\ge \eta}^{\mathrm{mode}} \subseteq R$ (Proposition 1):** Hold identically for both $\liminf$ and $\limsup$ via cycle-insertion interpolation on $p(x^{N M |y|} y^{b M |x|})^\omega$ and Infinite Ramsey's Theorem.
2. **`limsup` inclusion ($R \subseteq L_{\ge \eta}^{\limsup}$):** Infinite Ramsey's Theorem on $\varepsilon_0/4$-quantized maximum-weight averages extracts a single good state $q^* \in S$ with $(q^*, q^*) \in E$ supporting arbitrarily long high-weight segments.
3. **`liminf` inclusion ($R \subseteq L_{\ge \eta}^{\liminf}$):**
   - **Multi-Idempotent Non-Nilpotency (Lemma 2):** For every multi-idempotent decomposition $z = \alpha_0 u_1 \alpha_1 \cdots u_m \alpha_m \in L_E$, the Boolean matrix $M(z; u_1, \dots, u_m)$ restricted to $S \times S$ is not nilpotent, proved via continuity of the geometric-block payoff $g(x) = L_c^{\liminf}(w_{1/x})$ on $(0, 1)$ and the Intermediate Value Theorem.
   - **Factorization-Forest Bounded-Drop Theorem (Lemma 3):** By induction on Simon's Factorization Forest height $d = 0, \dots, H$ ($H = 9|\mathcal{M}|$, I. Simon 1990, Thm. 6.1), every word $x \in \Sigma^+$ admits a multi-idempotent decomposition whose matrix certifies runs with uniformly bounded internal energy drop $D(\rho) \ge -C_d$ and linear weight growth $W(\rho) \ge \alpha_d |x| - C_d$, using a two-threshold greedy partition (`TINY` / `MEDIUM` / `HUGE`) and a 4-line boundary-replacement lemma.
   - **Closure & bounded-energy corollary:** Applying Lemmas 2–3 to all prefixes $v_k = x_1 \cdots x_k \in L_E$ yields runs of energy drop $\ge -B := -C_H$; König's Lemma extracts an infinite run with $\mathrm{LimAvg}_c^{\liminf}(\hat{\rho}) \ge 0$, hence $w \in L_{\ge \eta}^{\liminf}$ by isolation.

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/chatterjee-doyen-henzinger-lmcs2010-nlimavg-iso-cut/verify.py
```

Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=5458
THM35_DET_SCC_OK cycles=6 eta=1/2 isolated=True
THM36_BOOL_RED_OK words=31 steps_checked=1256
NLIMAVG_MIXING_OK pairs=400 hit_half=True min_3branch=2/3
IH_INDUCTION_EXACT_OK heights=3 sequences=24
FOUR_LINE_LEMMA_OK words=32 noncomplete_idempotent_checked=True
ENERGY_AND_MI_OK states_2st=3 states_3st=4 bad_mi_nilpotent=True
LIMSUP_LIMINF_SEPARATION_OK k_checked=14 exact_hit=1/3
ALL_CHECKS_PASSED
```

`verify.py` imports only `ast` and uses only exact integer arithmetic (`+`, `-`, `*`) and boolean operations (zero floats, complex numbers, division, floor division, modulo, exponentiation, bitwise, or shift operations). It validates both the baseline paper-model checks (Theorem 3.5 deterministic SCC gap, Theorem 3.6 Boolean-weight reduction, and $(a^p b^q)^\omega$ mixing bounds) and the key proof mechanisms (Lemma 3 integer-scaled induction constants and greedy Trigger-1/Trigger-2 partitioning across heights $d = 1..3$, the 4-line chunk lemma on complete and non-complete idempotents, bounded-energy survival vs. multi-idempotent nilpotency on non-isolated automata, and the `limsup`-vs-`liminf` isolation separation at $\eta = 1/3$).

## Scope and Non-Claims

- The resolution applies to the exact *LMCS* 2010 §2 (pp. 4–5) model: finite $Q$ and $\Sigma$, total transition relation $\delta \subseteq Q \times \Sigma \times Q$, rational weights $\gamma : \delta \to \mathbb{Q}$, and $\sup$ over runs, for both $\liminf$ and $\limsup$ semantics.
- Real-valued weights, non-total automata, $\inf$-over-runs semantics, infinite-state/alphabet automata, and non-isolated cut-points (Theorem 3.1) are outside scope.
- Effective NBA construction assumes a rational $\eta' \in (\eta - \varepsilon, \eta + \varepsilon)$ is provided (in particular whenever $\eta \in \mathbb{Q}$); arbitrary uncomputable $\eta \in \mathbb{R}$ without such a witness yields existence ($\omega$-regularity) only.
- Relies on Infinite Ramsey's Theorem, König's Lemma, and Simon's Factorization Forest Theorem (*Theor. Comput. Sci.* **72**(1):65–94, 1990, Theorem 6.1; sharpened to $3|\mathcal{M}| - 1$ in Kufleitner, MFCS 2008, LNCS 5162, pp. 443–454). No optimization of the finite energy bound $B = C_H$ or NBA state complexity is claimed.
- This target document, [PROOF.md](PROOF.md), and [verify.py](verify.py) are **not externally peer-reviewed** and **not formalized in Lean 4**.
