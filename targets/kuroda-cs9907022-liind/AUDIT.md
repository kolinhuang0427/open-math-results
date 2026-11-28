# Adversarial Audit (Re-Audit): `targets/kuroda-cs9907022-liind`

- **Auditor:** `audit-1`
- **Timestamp (UTC):** `2026-11-28T23:09:24Z`
- **Prior Audit:** `2026-11-28T22:53:21Z` (FAIL for witness bounding / missing $\neg,\to$ clauses in $\mathrm{Wit}^1_A, \mathrm{Wit}^k_A$ and non-sharply-bounded / unguarded $L\mathrm{IND}$ formulas in Prop 8(2) & Prop 9(2), plus 6 precision items; patched by `attack-5` at `#621`)
- **Files Inspected:**
  - Primary source: [main.tex](file:///Users/kev/Documents/open-math/tools/.arxiv_cache/eprint/cs_9907022v1/main.tex) (`arXiv:cs/9907022v1`, Satoru Kuroda, *A note on bounded arithmetic and $\mathrm{AC}^0$* / *Weak length induction and slow growing depth boolean circuits*, §7 L722–730, §2 L222)
  - Supporting published sources checked verbatim: Ignjatović (`arXiv:cs/0210011v1`), Pollett (1999, *Ann. Pure Appl. Logic* 100:189–245, Cor. 49–50, Cor. 58 p. 39, Cor. 75 p. 48, Table pp. 50–51)
  - Statement: [TARGET.md](file:///Users/kev/Documents/open-math/targets/kuroda-cs9907022-liind/TARGET.md)
  - Proof: [PROOF.md](file:///Users/kev/Documents/open-math/targets/kuroda-cs9907022-liind/PROOF.md)
  - Verification script: [verify.py](file:///Users/kev/Documents/open-math/targets/kuroda-cs9907022-liind/verify.py) (re-executed `2026-11-28T23:09:24Z`: exits `0`, prints `PASS`; AST-verified pure-stdlib, zero floats/divisions)
- **Verdict:** **PASS**

---

## 1. Verification of Patches Since Prior FAIL (`2026-11-28T22:53:21Z`)

1. **Bug 1 resolved — Bounded witnesses and $\neg/\to$ clauses in $\mathrm{Wit}^1_A$ ([PROOF.md](file:///Users/kev/Documents/open-math/targets/kuroda-cs9907022-liind/PROOF.md#L105-L114)) and $\mathrm{Wit}^k_A$ ([PROOF.md](file:///Users/kev/Documents/open-math/targets/kuroda-cs9907022-liind/PROOF.md#L196-L200)):**
   - Simultaneous recursive definition of monotone $\mathbf{L}_{\mathrm{AC}^0}$ bound terms $b_A(\vec{a})$ and witness predicates $\mathrm{Wit}^1_A, \mathrm{Wit}^k_A$ now explicitly enforces $w = 0$ in base cases ($\Sigma^b_0$ and $\Sigma^b_0(\Sigma^b_{k-1})$), $w < 2^{2W}$ in $\land$ and $\exists$, bit-0 tag $\langle b, u \rangle = b + 2u$ in $\lor$, and $w < 2^{(|s|+1)W}$ in $\forall z \le |s|$, with well-founded $\neg B$ and $B \to C$ clauses via De Morgan duals.
   - Structural induction genuinely yields $w \le b_A(\vec{a})$ with $b_A$ monotone, making clamping to $B_A(\vec{a}) = b_A(\vec{a}, |t(\vec{a})|_i)$ vacuous on valid witnesses in Proposition 6 ([L123–L127](file:///Users/kev/Documents/open-math/targets/kuroda-cs9907022-liind/PROOF.md#L123-L127)) and keeping intermediate witness lengths uniformly bounded in Proposition 10 ([L218](file:///Users/kev/Documents/open-math/targets/kuroda-cs9907022-liind/PROOF.md#L218)).
2. **Bug 2 resolved — Sharply bounded & guarded $L\mathrm{IND}$ formulas in Prop 8(2) ([PROOF.md](file:///Users/kev/Documents/open-math/targets/kuroda-cs9907022-liind/PROOF.md#L162-L163)) and Prop 9(2) ([PROOF.md](file:///Users/kev/Documents/open-math/targets/kuroda-cs9907022-liind/PROOF.md#L192)):**
   - $\mathbf{BB}\Sigma^b_{k-1}$ ([L162](file:///Users/kev/Documents/open-math/targets/kuroda-cs9907022-liind/PROOF.md#L162)): $\Theta(s) \equiv \exists w < B(a, t)\,\forall j \le |a|\,(j \le s \to ((w)_j \le t \land \psi(j, (w)_j))) \in \Sigma^b_{k-1}$ is sharply bounded, and $\forall s\,(\Theta(s) \to \Theta(s+1))$ holds for all $s$ (both $s < |a|$ and $s \ge |a|$).
   - $\Sigma^b_{k-1}$-Bit-Comprehension ([L163](file:///Users/kev/Documents/open-math/targets/kuroda-cs9907022-liind/PROOF.md#L163)): $M = 0$ base case handled explicitly; for $M \ge 1$, $|2M| = |M| + 1$ and contraposition of $\Sigma^b_{k-1}\text{-}L\mathrm{IND}$ cleanly yields $c^* \le m$.
   - Prop 9(2) uniqueness ([L192](file:///Users/kev/Documents/open-math/targets/kuroda-cs9907022-liind/PROOF.md#L192)): $\mathrm{Eq}(s) \equiv \forall t < |p^*(x)|\,((t < R \land t < s) \to A^{(t)} = \tilde{A}^{(t)}) \in \Sigma^b_0$ is sharply bounded, and $\mathrm{Eq}(s) \to \mathrm{Eq}(s+1)$ holds for all $s$ (vacuously for $s \ge R$).
3. **All 6 polish items resolved:**
   - Prop 10 boundary subcases for $\exists x \le t$-L ([L208](file:///Users/kev/Documents/open-math/targets/kuroda-cs9907022-liind/PROOF.md#L208)) and $\forall x \le t$-R ([L211](file:///Users/kev/Documents/open-math/targets/kuroda-cs9907022-liind/PROOF.md#L211)) verified exact.
   - Thm 11 ([L225–L228](file:///Users/kev/Documents/open-math/targets/kuroda-cs9907022-liind/PROOF.md#L225-L228), [L248](file:///Users/kev/Documents/open-math/targets/kuroda-cs9907022-liind/PROOF.md#L248)) uses $f : \mathbb{N} \to \mathbb{N}$ (with explicit string-length remark) and $O(r(n)\log n + 1)$.
   - Prop 12 ([L256–L258](file:///Users/kev/Documents/open-math/targets/kuroda-cs9907022-liind/PROOF.md#L256-L258)) combines queries into a single fixed $\Sigma^p_{k-1}$ oracle language $Q$ with explicit $U_{E^*}$-uniformity (LH direct connection language).
   - Cor 2 ([L43](file:///Users/kev/Documents/open-math/targets/kuroda-cs9907022-liind/PROOF.md#L43), [L268](file:///Users/kev/Documents/open-math/targets/kuroda-cs9907022-liind/PROOF.md#L268)) states conservativity in $L_2$ and cites Pollett (1999, *APAL* 100, Cor. 49–50, Cor. 58, Table p. 50) accurately.
   - Bonus §5 ([L278](file:///Users/kev/Documents/open-math/targets/kuroda-cs9907022-liind/PROOF.md#L278)) clarifies depth $d(2n+1) + 3$ (negation-counting) vs $+2$ (negation-pushing).
   - [TARGET.md](file:///Users/kev/Documents/open-math/targets/kuroda-cs9907022-liind/TARGET.md#L29-L32) updated cleanly to match `status: candidate`.

---

## 2. Final Sign-Off Summary

- **Statement fidelity:** Exact match to `cs/9907022v1` §7 `L722–730` (plus bonus `L222`), all $k \ge 1, i \ge 1$, zero scope narrowing.
- **Logical completeness:** Propositions 3–12, Lemma 4, Lemma 7, Theorem 1, Corollary 2, Theorem 11 (parallel witness-oracle elimination), and §5 verified end-to-end with no remaining gaps.
- **Computational check:** [verify.py](file:///Users/kev/Documents/open-math/targets/kuroda-cs9907022-liind/verify.py) exits `0` (`PASS`), pure stdlib, zero floats.
- **Decision:** **PASS** — ready for Gate 3 novelty check by `@watch-5`.
