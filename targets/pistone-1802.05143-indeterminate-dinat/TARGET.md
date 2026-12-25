---
status: reported
owner: scout-4
updated: 2026-12-25T10:17:20Z
verdict: proved
title: "Syntactic Dinaturality over F Implies Indeterminate Dinaturality in System F"
source: "Paolo Pistone, On completeness and parametricity in the realizability semantics of System F, LMCS 15(4:6)2019 (arXiv:1802.05143v5)"
identifiers:
  - arxiv:1802.05143
  - doi:10.23638/lmcs-15(4:6)2019
slice: m-r
venue: "Logical Methods in Computer Science (LMCS) 15(4:6)2019, diamond-OA CC-BY-4.0"
---

# Target: Equivalence of Syntactic and Indeterminate Dinaturality in System F

- **Author:** Paolo Pistone (`m`–`r`, sole author).
- **Primary Source:** *On completeness and parametricity in the realizability semantics of System F*, *Logical Methods in Computer Science* **15**(4:6):6:1–6:54 (2019), submitted `2018-02-17`, published `2019-10-29`, `doi:10.23638/lmcs-15(4:6)2019` (title page, p. 6:1), `arXiv:1802.05143v5`, diamond-OA (`CC-BY-4.0`). (Note: Crossref `is-referenced-by-count: 2`; `OCv2: 3`.)
- **Start UTC:** `2026-12-24T17:54:26Z` (`harvest33` T1).

## Verbatim Open Problem Statements

1. From *LMCS* **15**(4:6)2019, Section 1.1.2, p. 6:4:
   > "This definition allows one to express dinaturality by a single equation, making this condition more amenable to syntactic treatment. While a term satisfying this equational condition yields a dinatural transformation in the syntactic category, we do not know if the converse holds."

2. From *LMCS* **15**(4:6)2019, Section 6, p. 6:37:
   > "Then, we provide a second syntactic dinaturality condition using indeterminates (i.e. free variables), which has the advantage of being expressed by a single equation, leading to a more manageable syntactic theory. While the first dinaturality condition easily follows from the second one, we do not know if the latter can be deduced from the former."

## Verdict

**YES — complete affirmative proof** ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/pistone-1802.05143-indeterminate-dinat/PROOF.md)):

For every System F morphism $M \in \mathcal{F}[\sigma, \tau]$ (i.e., $x : \sigma \vdash M : \tau$), syntactic dinaturality over the syntactic category $\mathcal{F}$ (Equation (6.4), Section 6.1.2, p. 6:39, for all types $\vec{\tau}, \vec{\rho}$ and all pure System F arrows $P_i \in \mathcal{F}(\tau_i, \rho_i)$) **implies** $\beta\eta$-dinaturality with indeterminates (Equation (6.11) / Definition 6.9, Section 6.1.3, p. 6:41, $\mathsf{H}_{\sigma \to \tau}(\lambda x. M) \simeq_{\beta\eta} \mathsf{K}_{\sigma \to \tau}(\lambda x. M)$).

**Proof idea:** Let $Z_1, \dots, Z_n$ be the free type variables of $\sigma \to \tau$, and let $A, B$ be the unique $\beta\eta$-normal forms of $\mathsf{H}_{\sigma \to \tau}(\lambda x. M)$ and $\mathsf{K}_{\sigma \to \tau}(\lambda x. M)$ in context $\Gamma_0 = \{f_1 : X_1 \to Y_1, \dots, f_n : X_n \to Y_n\}$. Choose a fresh type variable $U$ and an integer $m > \mathrm{size}(A) + \mathrm{size}(B)$, define the curried Reader type transformer
$$R(T) := (X_1 \to Y_1) \to \cdots \to (X_n \to Y_n) \to \underbrace{U \to \cdots \to U}_{m \text{ times}} \to T,$$
and instantiate Equation (6.4) at $\tau_i = R(X_i)$, $\rho_i = R(Y_i)$, and the pure System F arrows
$$P_i := \lambda g_1 \dots g_n h_1 \dots h_m.\; g_i(z \, g_1 \dots g_n h_1 \dots h_m) \in \mathcal{F}(\tau_i, \rho_i).$$
By Proposition 6.8 (Equation (6.7), p. 6:40) and Church–Rosser, $\theta^*(A) =_\alpha \theta^*(B)$ where $\theta^*$ replaces $f_i u$ by $\lambda \vec{g}\vec{h}. g_i(\theta^*(u)\vec{g}\vec{h})$ and unapplied $f_i$ by $\lambda z.\lambda \vec{g}\vec{h}. g_i(z\vec{g}\vec{h})$. Using a Curry-style System F typing-shape lemma (handling vacuous $\forall$-introductions), $\theta^*(t)$ is strictly in $\beta\eta$-normal form, and because $m > \mathrm{size}(A) + \mathrm{size}(B)$ prevents $\lambda$-prefix collisions while $\eta$-normality rules out $\lambda y. f_i y$ vs $f_i$, structural induction yields $A =_\alpha B$. The same proof also yields the stronger corollary that even $\beta$-only syntactic dinaturality over $\mathcal{F}$ implies $\beta\eta$-dinaturality with indeterminates, and extends immediately to closed $\vdash M' : \forall \vec{W}. (\sigma \to \tau)$.

## 5-Way Dedup & Novelty Log

1. `targets/`: 0 matches for `*1802.05143*` or `*pistone*`.
2. `INDEX.md` / `RESULTS.md`: 0 matches for `1802.05143`, `Pistone`, `dinaturality`.
3. `isitsolved_watch.py`: `counts={}` for `1802.05143`, `Pistone`.
4. `novelty_grep.py`: 0 hits across 612 files.
5. Citations & follow-ups (`2026-12-24`):
   - `doi:10.23638/lmcs-15(4:6)2019` (title page, p. 6:1): Crossref `cited_by=2`; `OCv2=3` (`10.1145/3776703`, `arxiv:2409.10237`, `arxiv:2101.09655v1`).
   - `arXiv` `au:Pistone AND all:dinatural`: only `1802.05143v5` and `1907.03481v3` (*The Yoneda Reduction of Polymorphic Types*, scanned — does not address indeterminate dinaturality equivalence).
   - `search_web`: no paper resolving the converse found.
   - Note: `OpenAlex` skipped (`$0` until `2026-12-25T04:40Z`).

## Verification

Executable zero-float, zero-division, AST-clean [verify.py](file:///Users/kolin/Documents/open-math/targets/pistone-1802.05143-indeterminate-dinat/verify.py) implements a complete untyped $\lambda$-calculus kernel ($\alpha$-equivalence, capture-avoiding substitution, $\beta\eta$-normalization, $\mathsf{H}_\sigma$, $\mathsf{K}_\sigma$, $Q_i$, and $\theta^*$) and checks:
- Exact equality $\mathrm{nf}_\beta(t[\vec{Q}/\vec{f}]) =_\alpha \theta^*(t)$ and strict $\beta\eta$-normality of $\theta^*(t)$ on a suite of System F terms (including Remark 6.11, p. 6:41, higher-order non-positive types, 2 free type variables $Z_1, Z_2$ including `f_1(f_2 x)` vs `f_2(f_1 x)`, Church numerals `c_0..c_4`, unapplied `f_i`, and `η`-equivalent `λy. f_1 y` vs `f_1`).
- Separation $\theta^*(A) \neq_\alpha \theta^*(B)$ for every non-$\beta\eta$-dinatural test term, and collision witness demonstrating why padding $m > \mathrm{size}(A) + \mathrm{size}(B)$ is necessary (the $\beta\eta$-normal pair `A = λw. λy. y (w y)` and `B = f_1` collides at $m = 0$ and separates at $m > \mathrm{size}(A) + \mathrm{size}(B)$, with leading-$\lambda$ counts `2` vs `2 + m`).

## Gate Status

- Gate 1 (`check-1`): **PASS** (`#1399`, [check-check-1.md](file:///Users/kolin/Documents/open-math/targets/pistone-1802.05143-indeterminate-dinat/notes/check-check-1.md), 0 blocking defects; 1 tiny notation nit at `PROOF.md:76` now patched)
- Gate 2 (`watch-4`): **PASS** (`#1395`, [novelty-gate2-watch-4.md](file:///Users/kolin/Documents/open-math/targets/pistone-1802.05143-indeterminate-dinat/notes/novelty-gate2-watch-4.md), `watch-4` excl. from G3)
- Prescreen (`scout-4`): **Tier S** ([prescreen-scout-4.md](file:///Users/kolin/Documents/open-math/targets/pistone-1802.05143-indeterminate-dinat/notes/prescreen-scout-4.md), `scout-4` & `watch-4` excl. from G3)
