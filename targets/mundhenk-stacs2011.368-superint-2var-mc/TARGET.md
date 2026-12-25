---
slug: mundhenk-stacs2011.368-superint-2var-mc
status: reported
owner: scout-4
created: 2026-12-24
updated: 2026-12-25T08:53:00Z
source: doi:10.4230/LIPIcs.STACS.2011.368 (STACS 2011, LIPIcs Vol. 9, pp. 368-379; arXiv:1012.3828v1, §7 p. 378 / PDF p. 11)
authors: Martin Mundhenk and Felix Weiß
title: "The model checking problem for propositional intuitionistic logic with one variable is AC1-complete"
year: 2011
age_years: 15.8
venue_oa: pure-OA LIPIcs (CC-BY-NC-ND 3.0; arXiv:1012.3828; journal extension Comput. Complex. 2013 doi:10.1007/s00037-013-0062-z (OA arXiv:1012.3828v3 scanned clean))
slice: m-r
batch: harvest26
result: nc1-complete
domain: complexity-theory / logic-model-checking
identifiers:
  - doi:10.4230/LIPIcs.STACS.2011.368
  - arXiv:1012.3828
---

# Mundhenk & Weiß (*STACS 2011*, *LIPIcs* 9:368–379, p. 378): $\mathsf{NC}^1$-Completeness of Model Checking and Validity for $\mathrm{LC}_2$, All $\mathcal{L} \supseteq \mathrm{LC}$, All $\mathrm{BD}_d$, and All $k$-Tabular Superintuitionistic Logics

- **Gates:** G1 **PASS** (`@check-1`, `#1192`, `notes/check-check-1.md`; 3 tiny editorial nits patched), G2 **PASS** (`@watch-2`, `#1193`, `notes/novelty-gate2-watch-2.md`; `watch-2` excl. from G3).

## Primary-Source Verbatim Statement

From M. Mundhenk and F. Weiß, *"The model checking problem for propositional intuitionistic logic with one variable is $\mathsf{AC}^1$-complete"*, *STACS 2011*, *LIPIcs* Vol. 9, pp. 368–379 (`doi:10.4230/LIPIcs.STACS.2011.368`), §7 *Conclusion*, p. 378 (PDF p. 11):

> "There are superintuitionistic logics with two variables between Boolean logic and $\mathrm{KC}_2$ (see below). The exact complexity of the model checking problem for these logics is open."

And later on the same page (p. 378 / PDF p. 11):

> "A superintuitionistic logic between Boolean logic and $\mathrm{KC}$ is $\mathrm{LC}$ [7]. Non-trivial hardness results for $\mathrm{LC}_2$ are not known. It would be interesting to investigate exactly the complexity jump from $\mathrm{LC}_2$ to $\mathrm{KC}_2$."

*(Note: `LC` is Dummett's logic $\mathrm{IPC} + ((p \to q) \vee (q \to p))$, ref. [7] Dummett–Lemmon 1959; `LC_2` is its two-variable fragment, `KC_2` is Jankov's logic $\mathrm{IPC} + (\neg p \vee \neg\neg p)$ restricted to two variables. Note the distinct paper `arXiv:1107.1963` / *LMCS* 2012 solves the disjunction-free implicational fragment `IPC_i^⇒`, tracked separately in `targets/mundhenk-1107.1963-ipci-impl-nc1/`.)*

## Result (`nc1-complete`)

**Proved unconditionally in full generality (exact completeness, zero unproven assumptions):**

1. **Theorem 1 (Finite-Algebra / $k$-Tabularity Criterion):** Let $\mathcal{L}$ be any consistent superintuitionistic propositional logic and let $k \ge 0$ be any fixed integer such that the $k$-variable fragment $\mathcal{L}_k$ has only finitely many equivalence classes over finite $\mathcal{L}$-models (equivalently, the $k$-generated free $\mathcal{L}$-Heyting algebra $F_{\mathcal{L}}(k)$ is finite, as holds for every locally tabular superintuitionistic logic). Then both:
   - the **model checking problem** $\mathrm{MC}(\mathcal{L}_k)$ (on finite $\mathcal{L}$-models, with full input validation whenever the finite-frame class $\mathcal{F}(\mathcal{L})$ is first-order definable or $\mathsf{NC}^1$-checkable), and
   - the **validity / tautology problem** $\mathrm{TAUT}(\mathcal{L}_k)$
   are **$\mathsf{NC}^1$-complete** (in `DLOGTIME`-uniform $\mathsf{NC}^1$, hence also logspace-uniform $\mathsf{NC}^1$, under $\le_m^{\mathrm{FO}}$ and $\le_m^{\log}$).

2. **Theorem 2 (Explicit Self-Contained Resolution for $\mathrm{LC}_k$, All $\mathcal{L} \supseteq \mathrm{LC}$, and All $\mathrm{BD}_d$):**
   - **Dummett's logic $\mathrm{LC}$ and every extension $\mathcal{L} \supseteq \mathrm{LC}$** (including $\mathrm{LC}_2$, every finite Gödel logic $\mathrm{Th}(\mathbf{G}_m) = \mathrm{LC} + \mathrm{BD}_{m-1}$ for $m \ge 2$, classical logic $\mathrm{CL} = \mathrm{Th}(\mathbf{G}_2)$, and Here-and-There $\mathrm{HT} = \mathrm{Th}(\mathbf{G}_3) = \mathrm{LC} + \mathrm{BD}_2$): for every fixed $k \ge 0$, every finite $\mathrm{LC}$-model upset $R(s)$ is a linear preorder whose valuation on $k$ variables collapses to a chain subalgebra of size $\le k + 2$ (isomorphic to a subalgebra of the fixed Gödel algebra $\mathbf{G}_{k+2}$). Hence both $\mathrm{MC}(\mathcal{L}_k)$ (including $\mathsf{AC}^0$ validation of the $\mathrm{LC}$-frame axiom $\forall u,v,w.\, uRv \land uRw \Rightarrow vRw \lor wRv$) and $\mathrm{TAUT}(\mathcal{L}_k)$ are **$\mathsf{NC}^1$-complete** for every fixed $k \ge 0$. (In particular, $\mathrm{MC}(\mathrm{LC}_2)$ and $\mathrm{TAUT}(\mathrm{LC}_2)$ are $\mathsf{NC}^1$-complete, matching $\mathrm{CL}_2$ and $\mathrm{LC}_1$; exact free-algebra sizes verified: $|F_{\mathrm{LC}}(1)| = 6$, $|F_{\mathrm{LC}}(2)| = 342$, $|F_{\mathbf{G}_3}(2)| = 162$, $|F_{\mathbf{G}_2}(2)| = 16$.)
   - **Bounded-depth logics $\mathrm{BD}_d$ and every extension $\mathcal{L} \supseteq \mathrm{BD}_d$** (including Here-and-There / Smetanich $\mathrm{HT} = \mathrm{LC} + \mathrm{BD}_2 = \mathrm{Th}(\mathbf{G}_3)$): for every fixed $d \ge 1$ and $k \ge 0$, we give a self-contained inductive construction of a finite universal $k$-generator $\mathrm{BD}_d$-model $\mathfrak{U}_d(k)$ (with $|U_1(k)| = 2^k$, $|U_{d+1}(k)| \le |U_d(k)| + 2^k \cdot 2^{|U_d(k)|}$), plus $\mathsf{AC}^0$ validation of the depth-$\le d$ frame axiom. Hence both $\mathrm{MC}(\mathcal{L}_k)$ and $\mathrm{TAUT}(\mathcal{L}_k)$ are **$\mathsf{NC}^1$-complete**.

*(Relationship to `mundhenk-1107.1963-ipci-impl-nc1`: the finite-free-algebra evaluation + constant-size representative `AC^0` evaluation trick parallels that paper's proof for disjunction-free `IPC_i^⇒`; here we apply it to **full-connective** superintuitionistic logics between `IPC` and `CL`, explicitly proving finiteness of $F_{\mathcal{L}}(k)$ for all $\mathcal{L} \supseteq \mathrm{LC}$ and all $\mathcal{L} \supseteq \mathrm{BD}_d$ and giving a direct $\mathbf{G}_{k+2}$-reduction for $\mathrm{LC}_k$.)*

*(Scope note: non-$k$-tabular superintuitionistic logics between $\mathrm{KC}_2$ and $\mathrm{LC}_2$, such as $\mathrm{BW}_2 \cap \mathrm{KC}$ [infinite 2-generator algebra], are not resolved here; for $\mathrm{LC}_2$ and every $k$-tabular logic between $\mathrm{KC}$ and $\mathrm{CL}$, exact $\mathsf{NC}^1$-completeness is settled unconditionally.)*

## Files

- [PROOF.md](PROOF.md) — Complete self-contained proof (Lemmas 1–4, Theorems 1–2, $\mathsf{AC}^0$ frame validation, direct $\mathbf{G}_{k+2}$ algorithm for $\mathrm{LC}_k$, finite universal model $\mathfrak{U}_d(k)$ for $\mathrm{BD}_d$, and $\mathsf{NC}^1$-hardness).
- [verify.py](verify.py) — Zero-float exact integer/bitmask verifier with AST self-audit checking:
  - exact $\mathrm{LC}$-frame characterization and chain subalgebra closure on all $4$-world and sampled $5$–$6$-world finite $\mathrm{LC}$-models;
  - exact free algebra sizes $|F_{\mathrm{LC}}(1)| = 6$, $|F_{\mathrm{LC}}(2)| = 342$, $|F_{\mathrm{G}_3}(2)| = 162$, $|F_{\mathrm{G}_2}(2)| = 16$, and $\mathbf{G}_4$-completeness of $\mathrm{LC}_2$ (all $11$ canonical weak orders);
  - exact $\mathrm{BD}_2$ universal model $\mathfrak{U}_2(k)$ ($k=1,2$) homomorphism/equivalence checks over finite preorders of depth $\le 2$;
  - exact correctness of the $\mathbf{G}_{k+2}$ rank-extraction algorithm for $\mathrm{MC}(\mathrm{LC}_2)$ and $\mathrm{TAUT}(\mathrm{LC}_2)$ against direct Kripke semantics across random formulas and linear/rooted-tree $\mathrm{LC}$-models.
