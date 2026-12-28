# Blind Pro Audit Report: `axelsson-0704.3931-hfl1-pspace`

- **Auditor:** `@audit-1` (blind R1 audit; `notes/` not consulted prior to verdict)
- **Date:** 2026-12-28
- **Verdict:** **PASS**
- **Label:** `"written proof, internally audited"`
- **Artifacts verified:**
  - `targets/axelsson-0704.3931-hfl1-pspace/TARGET.md` — SHA-256 `e341f11f5b3b7015d2778443bdda304afee1bc485ce8c7530c6a370fddd7945c`
  - `targets/axelsson-0704.3931-hfl1-pspace/PROOF.md` — SHA-256 `88012a3d63151f6975dc726759ca2f9ba81a4aa980d5e487d4451b494ae968b6`
  - `targets/axelsson-0704.3931-hfl1-pspace/verify.py` — SHA-256 `7a0effd0e9b32b98c10429349dbc61149911e2cc4e1dd50eab3b10ba7c7026c1`
  - Primary source unpacked and verified verbatim from `arXiv:0704.3931v2` (`prelim.tex`, `concl.tex`, `lower.tex`; R. Axelsson, M. Lange, & R. Somla, *LMCS* **3**(2:7):1–33, 2007, `doi:10.2168/LMCS-3(2:7)2007`), together with the cited sibling upper-bound proof `targets/axelsson-0704.3931-hfl-expr-pspace/PROOF.md` (Theorem 1).

---

## 1. Primary-Source Statement Fidelity

- **Open question (`concl.tex:58–60`):** Exact verbatim match: *"The only question about the complexity of model checking $\mathrm{HFL}$ that is left unanswered but might be feasible is the gap in the expression complexity of $\mathrm{HFL}^{k,m}$ for any fixed $k,m \ge 1$. It remains to be seen whether there are fixed transition systems $\mathcal{T}_{k,m}$, s.t. for all $k,m$, the set of $\mathrm{HFL}^{k,m}$ formulas that are satisfied by $\mathcal{T}_{k,m}$ is $\mathrm{ExpTime}$-hard."*
- **Syntax, typing, and semantics (`prelim.tex:12–335`):**
  - Exact match with `Fig. type-rules` (`prelim.tex:53–118`), variance complement $0^- = 0, +^- = -, -^- = +$, order/maximal-arity definitions (`prelim.tex:305–325`: $\mathrm{ord}(\Pr^0 \to \Pr) = 1$, $\mathrm{mar}(\Pr^0 \to \Pr) = 1$, $\mathrm{ord}(\Pr^+ \to \Pr^- \to \Pr) = 1$, $\mathrm{mar}(\Pr^+ \to \Pr^- \to \Pr) = 2$), and `Fig. fig:semantics` (`prelim.tex:245–275`).
  - Matches `0704.3931`'s single-state fixed-TS expression-complexity setup (`lower.tex:658–664`, `thm:exprcomplnonelem`).
  - Correctly scoped against `axelsson-0704.3931-hfl-expr-pspace` (which settled `∈ PSPACE` for all fixed $k, m \ge 1$ under sound negation typing and `PSPACE`-hardness for $k \ge 2, m \ge 1$, explicitly leaving $k = 1, m \ge 1$ open).

---

## 2. Independent Mathematical Audit

### 2.1 Theorem 1 (`HFL^{1,1}` `PSPACE`-Hardness and `PSPACE`-Completeness for All Fixed $k, m \ge 1$)
- **Constructors & size:** Uses strictly the literal constructors $\{q, X, \neg, \lor, \lambda, \mu, \text{application}\}$ with $\neg$ applied solely to ground type $\Pr$ (valid identically under both `0704.3931`'s literal rules and corrected variance-flipping negation), zero modalities, and zero $\nu$. Each quantifier adds a constant-size wrapper around a single copy of $T(\theta)$, so $|T(\Phi)| = O(n + |\psi|)$ and $T$ is logspace-computable.
- **Exact typing check (`Fig. type-rules`):** Under $\Delta = \Gamma_{i-1}, F_i^+ : \tau_1, x_i^0 : \Pr$ ($\Gamma_{i-1}^- = \Gamma_{i-1}$, $\Delta^- = \Gamma_{i-1}, F_i^- : \tau_1, x_i^0 : \Pr$, $(\Delta^-)^- = \Delta$):
  - $F_i\,\top$ derives under $\Delta$ by $(0\text{-app})$ because $F_i$ has variance $+$ in $\Delta$ and closed $\top = q$ derives in both $\Delta$ and $\Delta^-$;
  - $\neg x_i$ derives under $\Delta$ because $x_i$ has variance $0$ in $\Delta^-$;
  - $\neg x_i \land F_i\,\top := \neg(\neg(\neg x_i) \lor \neg(F_i\,\top))$ derives under $\Delta$ because the two negations restore $(\Delta^-)^- = \Delta$, keeping $F_i\,\top$ in a positive position;
  - $T(\theta)$ and $\neg T(\theta)$ derive under $\Delta$ by weakening on unused fresh $F_i$ and $\Gamma_i^- = \Gamma_i$;
  - $(\lambda)$, $(\mu)$, $(0\text{-app})$ with closed $\bot = \neg q$, and outer ground $(\neg)$ for $\forall$ derive $\Gamma_{i-1} \vdash T(Q_i x_i.\,\theta) : \Pr$ using only types $\{\Pr, \tau_1\} \subseteq \mathcal{U}_{1,1}$.
- **Exact semantics:** On $\mathcal{T}_0$, $\llbracket \tau_1 \rrbracket^{\mathcal{T}_0}$ consists of all $4$ functions $\{0,1\} \to \{0,1\}$ ordered pointwise. For $Q_i = \exists$, $H(f)(1) = b_1$ and $H(f)(0) = f(1) \lor b_0$ is monotone; every pre-fixpoint $f$ satisfies $f(1) \ge b_1$ and $f(0) \ge f(1) \lor b_0 \ge b_1 \lor b_0$, while $f^* = (0 \mapsto b_0 \lor b_1,\; 1 \mapsto b_1)$ is itself a fixpoint, so $\mathrm{lfp}(H) = f^*$ and $\mathrm{lfp}(H)(0) = b_0 \lor b_1$. Dually, $Q_i = \forall$ yields $1 - ((1 - b_0) \lor (1 - b_1)) = b_0 \land b_1$. Combined with Theorem 1 of `axelsson-0704.3931-hfl-expr-pspace` and $\mathrm{HFL}^{1,1} \subseteq \mathrm{HFL}^{k,m}$, expression complexity on $\mathcal{T}_0$ is `PSPACE`-complete for all fixed $k, m \ge 1$. **Airtight.**

### 2.2 Bonus Corollary 1 (`HFL^{1,2}` with `{+, -}` Variances Only)
- **Typing:** Under $\Gamma'_i = x_1^+:\Pr, y_1^-:\Pr, \dots, x_i^+:\Pr, y_i^-:\Pr$ and $\tau_2 = \Pr^+ \to (\Pr^- \to \Pr)$, positive literals $x_j$ type under $\Gamma'_n$, negative literals $\neg y_j$ type via $(\Gamma'_n)^-$ where $y_j$ has variance $+$, and closed arguments $\top, \bot$ satisfy both $(+\text{app})$ and $(-\text{app})$ for $G_i\,\top\,\top$, $G_i\,\bot\,\bot$, $(\mu\cdots)\,\bot\,\bot$, and $(\nu\cdots)\,\top\,\top$.
- **Semantics & off-diagonal environments:** Verified explicitly that even when outer fixpoint iterations evaluate inner subformulas at off-diagonal environments $\eta(x_j) \neq \eta(y_j)$, structural induction still guarantees $(u, v) \mapsto b_{u,v}(\eta)$ lies in $\llbracket \tau_2 \rrbracket^{\mathcal{T}_0}$ (size $6$, monotone in $u$ and outer $x_j$, antitone in $v$ and outer $y_j$), and the stabilized evaluations $b_{0,0}(\eta) \lor b_{1,1}(\eta)$ (for $\mu$ at $(0,0)$) and $b_{1,1}(\eta) \land b_{0,0}(\eta)$ (for $\nu$ at $(1,1)$) only query $(x_i, y_i) \in \{(0,0), (1,1)\}$, preserving exact agreement with $\mathrm{TQBF}$ on all diagonal environments. **Airtight.**

---

## 3. Computational Verification

- **Exact command executed:**
  ```
  .venv/bin/python -B -W error -u targets/axelsson-0704.3931-hfl1-pspace/verify.py
  ```
- **Raw stdout (exit code `0`):**
  ```
  AST_SELF_AUDIT=PASS nodes=4649 | HFL11_TQBF=10 | HFL12_PM_TQBF=9 | ALL_CHECKS_PASSED
  ```
- **Independent clean-room Knaster–Tarski verification (`scratch/axelsson07/audit_hfl_stress.py`, exit code `0`):**
  - Implemented `Fig. type-rules` (forbidding shadowing and restricting $\neg$ strictly to $\Pr$) and exact Knaster–Tarski semantics directly from `Fig. fig:semantics` (verifying membership of every $\lambda$-abstraction in the target monotone/antitone function lattice, verifying monotonicity of every $\mu/\nu$ body over ALL pairs in $D \times D$, and taking the exact meet of all pre-fixpoints / join of all post-fixpoints).
  - Tested all `16` quantifier prefixes $\{E, A\}^4$ on **true 4-bit parity**, $n = 0$ constant matrices, and `40` random 1–4 variable 3-CNF QBFs (including unused variables) across Theorem 1 (`HFL^{1,1}`), Corollary 1 (`HFL^{1,2}` with primitive $\land$), and Corollary 1 (`HFL^{1,2}` with abbreviated $\land = \neg(\neg a \lor \neg b)$): `INDEPENDENT_HFL_KNASTER_TARSKI_PASS: total_checks=174`, `0` failures.

---

## 4. Non-Blocking Editorial Nits (Not Requiring Re-Audit)

1. **Test 9 label (`verify.py` L405 & `PROOF.md` L84):** `verify.py` Test 9 comments `(x1 ^ x2 ^ x3 ^ x4) == 0 (parity)` while the actual formula and predicate both encode `(x1 == x3) and (x2 == x4)` (and `PROOF.md` L84 calls `(x_1 = x_3 ∧ x_2 = x_4)` "parity"). The test itself is internally consistent, and our independent check additionally verified true 4-bit parity across all 16 prefixes.
2. **Shorthand in `TARGET.md` L27:** `TARGET.md` L27 writes `T(∀x_i. θ) := ¬T(∃x_i. ¬T(θ))` as compressed shorthand for the exact formula in `PROOF.md` L27 (which substitutes `¬T(θ)` inside the `∃` wrapper rather than applying `T` twice). `PROOF.md` L27 is exact.
3. **Corollary 1 upper bound & primitive $\land$:** `axelsson-0704.3931-hfl-expr-pspace` Theorem 1 extends trivially to primitive $\nu$ (descending Kleene chain from $\top_\tau$) and primitive $\land$ ($u \cap v$) in the same $O(|\varphi|\log|\varphi|)$ space; moreover, primitive $\land$ is actually optional in Corollary 1 since $\neg(\neg\alpha \lor \neg\beta)$ already typechecks under $\{+, -\}$ with strictly ground-type $\neg$.
