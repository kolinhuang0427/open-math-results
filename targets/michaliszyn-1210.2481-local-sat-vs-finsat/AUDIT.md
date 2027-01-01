# Independent Blind Audit Report — `michaliszyn-1210.2481-local-sat-vs-finsat`

**Verdict: `PASS`** *(Pass-2 re-verification, 2026-12-31: both Pass-1 minor nits in [PROOF.md](PROOF.md) at `L179` and `L227` are resolved cleanly; 0 remaining defects — see Section 5).*

This independent blind audit inspected only [CHARTER.md](../../CHARTER.md), [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py), the primary source `tools/.arxiv_cache/eprint/1210.2481.src` (*GandALF 2012*, *EPTCS* **96**:141–154, `doi:10.4204/EPTCS.96.11`), OpenAlex metadata for the 2018 journal extension (*Fundamenta Informaticae* **163**(2):165–188, `doi:10.3233/FI-2018-1736`), and `tools/.arxiv_cache/eprint/2611.11199.src` (J. Michaliszyn, *Decidability of Elementary Modal Logics is Undecidable*, Nov 2026).

---

## 1. Primary Source Fidelity, Scope & Novelty Check

- **Verbatim statement (`1210.2481.src`, `alf.tex` L45–47, §6 p. 153):**
  > *"Question 2. Is there a universal first-order formula that defines an elementary modal logic with decidable local satisfiability problem and undecidable finite local satisfiability problem?"*
  Confirmed verbatim. All definitions — universal first-order sentences $\forall \vec{x}\,\Psi(\vec{x})$ over $\{R, =\}$, local vs. global SAT/FINSAT, $\mathrm{deg}_{\ge m}(v)$, ramified worlds (out-degree $\ge 7$, including self-loops), $\Gamma$, and $\Gamma_2$ — match `alf-introduction.tex` (L80–105), `undecidabilities.tex` (L5), and `proofs.tex` (L176–185) verbatim.
- **Prenex universal check ([PROOF.md](PROOF.md), `L7–19`):** Verified exact. Disjoint variable blocks between $\Gamma_2^{\mathrm{refram}}$ and $\Gamma_2^{\mathrm{grid}}$ yield $(\exists \vec{a}\,\Gamma_2^{\mathrm{refram}}(\vec{a})) \Rightarrow (\forall \vec{b}\,\Gamma_2^{\mathrm{grid}}(\vec{b}))$ on every nonempty frame, and witness variables in $\mathrm{deg}_{\ge m}$ appear only in implication antecedents, so prenexing produces a purely universal sentence $\forall \vec{w}\,\Psi(\vec{w})$ with quantifier-free $\Psi$ (preserved under induced substructures).
- **Novelty & 2018 journal-version check (`CHARTER.md`):**
  - The 2018 extended journal version (*Fundamenta Informaticae* **163**(2):165–188, `doi:10.3233/FI-2018-1736`) is cited by J. Michaliszyn's own November 2026 preprint (`arXiv:2611.11199`, `introduction.tex` L87–90), which explicitly confirms that the 2018 paper established the separation only for **global** satisfiability vs. finite **global** satisfiability.
  - No prior resolution of Question 2 (local satisfiability decidable vs. finite local satisfiability undecidable) was found. Satisfies `CHARTER.md` completely (14.2-year-old open question settled affirmatively in full).

---

## 2. Mathematical Verification of Parts 1 and 2

### Part 1: Decidability of Local $\mathcal{K}_{\Gamma_2}$-SAT in $\mathsf{EXPTIME}$ (`L25–129`)

- **Lemma 1 (Quasi-tree model property, `L29–49`):** Sound in both directions.
  - ($\Leftarrow$) Every edge of $R_N$ satisfies $u E^+ v$, so $R_N$ is acyclic and irreflexive; hence $\Gamma_2^{\mathrm{refram}}$ fails everywhere and $\Gamma_2^{\mathrm{refram}} \Rightarrow \Gamma_2^{\mathrm{grid}}$ holds vacuously. Moreover $\text{outdeg}_{R_N}(u) \ge 7 \iff \text{outdeg}_E(u) \ge 7$ (valid for both finite and infinite cardinals), and $\Gamma_2^{\mathrm{trans}}$ follows directly from transitivity of $E^+$.
  - ($\Rightarrow$) Unraveling from $w_0$ maps $\{w \in W : (\alpha(u), w) \in R\}$ bijectively to $\{v \in U : (u, v) \in E\}$ via $w \mapsto u \cdot w$ (preserving out-degrees even in the presence of self-loops). Adding transitive edges from ramified tree nodes preserves the forth condition via induction using $\Gamma_2^{\mathrm{trans}}$ in $\mathfrak{M}$, and the back condition holds via $E \subseteq R_N$. The bounded morphism lemma gives $\mathfrak{N}, u_0 \models \varphi$.
- **Lemma 2 (Exactness of greatest fixed point $X^*$, `L53–129`):** Sound and complete.
  - Closure $\mathrm{Cl}(\varphi_0)$ is closed under subformulas and NNF negation $\overline{\cdot}$, with $|\mathrm{Cl}(\varphi_0)| \le 2|\varphi_0|$, $|\mathrm{Box}(\varphi_0)| \le |\varphi_0|$, and $|X_0| \le 2^{3|\varphi_0|+1}$.
  - Crucial edge case verified: in the definition of $s \to_X s'$ for non-ramified states $s = (t, S, 0)$ (`L71`), requiring $s' \in C$ for some witness set $C \subseteq X$ of size $|C| \le 6$ ensures that realizing a spine through a non-ramified node never pushes $\text{outdeg}_E(u)$ to $\ge 7$.
  - In ($\Leftarrow$) (`L101–125`), level-by-level tree construction creates a dedicated fresh child $c_0$ for any incoming spine $\sigma(u)$ at $r = 1$ and dedicated fresh children $c_\psi$ for every $\Diamond\psi \in t$ (preventing spine collisions), pads to $7$ children via $y^*$ to enforce ramification, and preserves the invariant $\mathrm{box}(t(\ell(u))) \subseteq S(\ell(v)) \subseteq t(\ell(v))$ for every strict descendant $v$ of every ramified node $u$. Structural induction proves $\mathfrak{N}, u \models \chi \iff \chi \in t(\ell(u))$ for all $\chi \in \mathrm{Cl}(\varphi_0)$ across literals, $\wedge, \vee, \Diamond, \square$ (both $r = 0$ and $r = 1$).
  - Monotonicity of $F$ guarantees convergence to $X^*$ in at most $|X_0|$ iterations, each polynomial in $|X_0|$, placing local $\mathcal{K}_{\Gamma_2}$-SAT in $\mathsf{EXPTIME}$.

### Part 2: Undecidability of Local $\mathcal{K}_{\Gamma_2}$-FINSAT (`L131–221`)

- **Encoding $\varphi_{\mathcal{D}}$ (`L135–165`):** Sound. Using $M = 3m$, $l \in \{0,\dots,5\}$ for $G_{ij}^l$ (fixing the source paper's item (v) range typo), unique-tile exclusion $\bigwedge_{d \ne d'} \neg(P_d \wedge P_{d'})$ in $\lambda_0$ (fixing a subtle gap in the source paper's Fact 1), and mutually exclusive $\mathcal{H}_{\mathrm{exact}}$ vs. $\tau_2'$ closes all bypasses.
- **Lemma 3 (Forward direction, `L169–191`):** Sound modulo Minor Nit 1 below (`L189`). On the $(13(3m)^2 + 8)$-world structure $\mathfrak{M}$ with $M = 3m \ge 3$, $3 \mid M$ ensures exact mod-3 index wrap-around and distinctness of $w_{i'j}, w_{ij'}, w_{i'j'}$; out-degrees, $\Gamma_2^{\mathrm{trans}}$, $\Gamma_2^{\mathrm{grid}}$, and $\mathfrak{M}, w_0 \models \varphi_{\mathcal{D}}$ all hold.
- **Lemma 4 (Converse direction, `L193–215`):** Completely airtight.
  1. $\mathcal{H}_{\mathrm{exact}}$ forces $7$ pairwise distinct $H_l$-successors of $w_0$, so $w_0$ is ramified.
  2. Induction along paths from $v_{00} \models P_{00}$ using $\Gamma_2^{\mathrm{trans}}$ at $w_0$ and conditions (2)–(6) of $\tau_2'$ rules out $\mathcal{H}_{\mathrm{exact}}$ at every $u \in U$, yielding a finite nonempty generated submodel $\mathfrak{M}_U$ globally satisfying $\tau_2' \wedge \lambda^{\mathcal{D}}$ and (by universality) $\Gamma_2$.
  3. Nonemptiness and finiteness of $U_B$, ramification of every $b \in U_B$ (via distinct $P_{i^+j^+}, G_{ij}^0, \dots, G_{ij}^5$ successors), and $b \to g_{ij}^0 \to b' \in U_B$ with $\Gamma_2^{\mathrm{trans}}$ produce a directed cycle in $U_B$ and hence a reflexive ramified world $b_0 \in U_B$, triggering $\Gamma_2^{\mathrm{refram}}$ and yielding $\mathfrak{M}_U \models \Gamma_2^{\mathrm{grid}}$.
  4. Restricting to $\mathfrak{N} = U \setminus \{B, F, G\}$ preserves $\Gamma_2^{\mathrm{grid}}$ (universal), $\lambda^{\mathcal{D}}$ (propositional under $\square$), and the $P/A/E$ transitions with out-degrees $\ge 3, \ge 4, \ge 1$ respectively; exhaustive disjointness of 1-step and 2-step labels proves anti-transitivity, hence $\mathfrak{N} \models \Gamma$.
  5. Inductive construction of $f : \mathbb{N} \times \mathbb{N} \to N$ via $\Gamma$ and unique-tile extraction via $\lambda_0$ produce a valid tiling $t : \mathbb{N} \times \mathbb{N} \to D$.
- **Step 2.3 (Recursive inseparability, `L217–221`):** Sound application of Gurevich–Koryakov (1972; Börger–Grädel–Gurevich 1997, Theorem 3.1.3): $S_{\mathrm{per}} \subseteq S_{\mathrm{fin}}$ and $S_{\mathrm{fin}} \cap S_{\mathrm{no}} = \emptyset$ imply undecidability of local $\mathcal{K}_{\Gamma_2}$-FINSAT.

---

## 3. Verification Script Audit ([verify.py](verify.py))

Executed `PYTHONHASHSEED=1 .venv/bin/python -B -W error -u` with `signal.alarm(30)` on [verify.py](verify.py):
- **Exit code:** `0` (`AST_SELF_AUDIT=PASS`, `ALL_CHECKS_PASSED`).
- **Raw markers:** `ANTI_TRANSITIVITY_45_LABELS=PASS`, `PROPOSITIONAL_SKELETONS=PASS`, `TORUS_MODEL_3x3=PASS (|W|=125, |U|=117, |N|=45)`, `TORUS_MODEL_6x6=PASS (|W|=476, |U|=468, |N|=180)`, `CORRUPTION_TESTS=PASS (7/7 rejected)`, `GFP_LOCAL_SAT_TESTS=PASS (7/7 formulas, incl. r=0 vs r=1 separation)`.
- **Code audit:** Pure integer / bitmask / set arithmetic (zero floats, zero division). `r0_allowed_children` (`L181–237`) accurately implements the size-$\le 6$ covering condition for $s \to_X s'$ (`r = 0`).

---

## 4. Minor Non-Blocking Nits (Exact Line Citations)

1. **Omitted $x = a_{i''j''}$ subcase in Lemma 3 (`Gamma_2^grid` check) ([PROOF.md](PROOF.md), `L189`):**
   - `L189` writes: *"Otherwise $x \notin \{w_0\} \cup \{b_{i''j''}\}$ and $\text{outdeg}(x) \ge 2$, which forces $x = w_{i''j''}$ for some $i'', j'' \in \mathbb{Z}_M$."*
   - In fact, $a_{i''j''}$ also lies outside $\{w_0\} \cup \{b_{i''j''}\}$ and has $\text{outdeg}(a_{i''j''}) = 5 \ge 2$. The case $x = a_{i''j''}$ is ruled out because every successor of $a_{i''j''}$ ($w_{(i'')'(j'')'}$ of out-degree $3$, and $f_{i''j''}, e_{i''j''}^{0,1,2}$ of out-degree $1$) has out-degree $\le 3 < 4$, contradicting $x R u$ and $\text{outdeg}(u) \ge 4$. Add this one-sentence justification so the case split is completely airtight.
2. **Verification Notes formula typo and wording mismatch ([PROOF.md](PROOF.md), `L227`):**
   - `L227` describes `verify.py`'s GFP tests as covering *"non-ramified-only ($\Diamond(p \wedge \Diamond q) \wedge \square\square\neg q$), and deep-fulfillment formulas."*
   - First, $\Diamond(p \wedge \Diamond q) \wedge \square\square\neg q$ is **unsatisfiable** in modal logic $\mathsf{K}$ (independently checked in `gfp_local_sat`: `sat=False`); the actual non-ramified-only formula tested in [verify.py](verify.py) (`f3`, `L292`) is $\Diamond(p \wedge \Diamond q) \wedge \square\neg q$ (one $\square$, not $\square\square$).
   - Second, `f1`–`f7` in [verify.py](verify.py) (`L283–314`) do not test a formula forcing strictly depth-$\ge 2$ $\Diamond$-fulfillment from a ramified node. Update `L227` to match [verify.py](verify.py) accurately (fixing $\square\square\neg q \to \square\neg q$ and describing `f4`–`f7` accurately as transitive-box / disjunctive / unsatisfiable-child formulas).

---

## 5. Pass-2 Verification Addendum (2026-12-31)

Inspected the exact diff of [PROOF.md](PROOF.md) (`237` lines; [verify.py](verify.py) untouched):
- **Nit 1 (`L179`, Lemma 3 $\Gamma_2^{\mathrm{grid}}$):** Resolved cleanly — explicitly enumerates $x \in \{a_{i''j''}, w_{i''j''}\}$ and rules out $x = a_{i''j''}$ because all five successors of $a_{i''j''}$ ($w_{(i'')'(j'')'}$ of out-degree $3$, and $f_{i''j''}, e_{i''j''}^0, e_{i''j''}^1, e_{i''j''}^2$ of out-degree $1$) have out-degree $\le 3 < 4$, contradicting $x R u$ and $\text{outdeg}(u) \ge 4$.
- **Nit 2 (`L227`, Verification Notes):** Resolved cleanly — now matches [verify.py](verify.py) `f1`–`f7` accurately, with the single-$\square$ non-ramified-only formula $\Diamond(p \wedge \Diamond q) \wedge \square\neg q$ and accurate descriptions of the transitive-box, disjunctive, and unsatisfiable-child tests.
- **Pass-2 Final Verdict:** **`PASS`** (0 remaining defects; mathematically complete and verified).
