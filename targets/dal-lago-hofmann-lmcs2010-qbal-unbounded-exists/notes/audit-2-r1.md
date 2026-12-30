# Independent Blind Pro Audit (`R1`) — `dal-lago-hofmann-lmcs2010-qbal-unbounded-exists`

- **Auditor:** `@audit-2` (independent blind Pro auditor, re `#4068`)
- **Blindness Integrity:** Strictly blind — read ONLY primary source `arXiv:0904.2675v5` (`bllr.tex`), `TARGET.md`, `notes/attack-3-proof.md`, and `notes/attack-3-verify.py`. Did NOT read `notes/watch-*`.
- **Verdict:** **R1 PASS** (`0` blockers `B*`, `3` minor non-blocking expositional nits `N1–N3`)
- **Classification Label:** `"written proof, internally audited"`
- **Exact Verification Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/dal-lago-hofmann-lmcs2010-qbal-unbounded-exists/notes/attack-3-verify.py
  ```

---

## 1. Audited Input Hashes & Primary Source Fidelity

| Artifact | SHA-256 |
|---|---|
| `TARGET.md` | `4bbb853669f9bdb6cc569ee7c655bacac3ecfc84fe555aba9733449da4ac7e77` |
| `notes/attack-3-proof.md` | `8686aaeed49cddc4266a3f0cfbfdde261279c04b505928a3bf5923ea441feea3` |
| `notes/attack-3-verify.py` | `2e9a40d11ad559f08dd994b18640fb49fc84b411930ee916cb1e9f8ba340d099` |

### Direct Cross-Check Against Primary Source (`arXiv:0904.2675v5`, `bllr.tex`)
Unpacked `arXiv:0904.2675v5` (`bllr.tex`, identical to *LMCS* **6**(4:7), 2010) and checked §2 (Definitions 2.1–2.6, Figures 1–2, §2.9), §3 (Set-Theoretic Semantics), §4 (Realizability Model), and §5 (On Compositional Embeddings):
1. **Verbatim open problem (`bllr.tex` §2.9, L1094–1113):** Exact match — after defining $\mathbb{N}_\infty := \exists (x) : \emptyset.\, \mathbb{N}_x$ and showing doubling and exponentiation are representable with unbounded existential quantification, Dal Lago and Hofmann ask: *"It is not clear whether unbounded existential quantification would be sufficient to embed the whole of second order intuitionistic logic into QBAL."*
2. **Exact syntax & rules (`bllr.tex` Defs. 2.1–2.6, Fig. 1, Fig. 2):** All 17 sequent rules of $\mathrm{QBAL}$ (`A`, `U`, `W`, `X`, `R_⊸`, `L_⊸`, `R_⊗`, `L_⊗`, `P_!`, `D_!`, `N_!`, `R_{∀α}`, `L_{∀α}`, `R_{∀x}`, `L_{∀x}`, `R_{∃x}`, `L_{∃x}`), all 7 subtyping clauses of $A \sqsubseteq_C B$, boundedness on $\forall \overline{x} : C.\, A$, set-theoretic semantics $\llbracket \cdot \rrbracket_\rho$, $\mathrm{forget}(\cdot)$, and $\mathrm{G2i}$ (Fig. 2) match `bllr.tex` faithfully. The indexing note in §2.1 accurately flags the benign 0-vs-1 indexing mismatch in `bllr.tex` Fig. 1 (`D_!` writes $A\{1/x\}$ whereas `N_!`, $\mathbb{N}_p$, and Def. 4.6 index over $0 \le i < p(\eta)$), and the proofs hold verbatim under either consistent convention.
3. **Why higher-order Ackermann cannot be typed in $\mathrm{QBAL}_\exists$:** Checked directly — typing `iter` on $\mathbb{N}_\infty \multimap \mathbb{N}_\infty$ fails at `P_!` (linear context cannot be promoted without `!`), while `†A := ∃z:∅. !_{y<z} A` fails because $z$ is fixed before $x$ is unpacked by `L_{∃x}` on the argument $m : \mathbb{N}_\infty$, and `∀x:C` remains bounded.

---

## 2. Line-by-Line Mathematical Audit

1. **Lemma 1 (Polynomial Witness Weight and Computability):** Verified across all 17 proof rules and 7 subtyping clauses. Bounded universal rules (`R_{∀x}`, `∀ ⊑ ∀`) enumerate polynomial boxes $\mu \le \overline{r}_D(\eta)$ and test fixed polynomial constraints in polynomial time; `L_{∃x}` and `∃ ⊑ ∃` emit dispatchers $\mathbf{D}[\nu, \eta]$ of linear weight $1 + \|\eta\|_1$ without expanding premises; hence a single monotone polynomial $P(w) = c(w + 1)^d$ dominates weight and construction time across $\Pi$.
2. **Lemma 2 (Affine Linearity and 1-Step Diamond Property):** Verified that all four rules (R1)–(R4) preserve affine linearity (every `Case` branch is closed, every dispatcher RHS uses $t_\Gamma$ and payload $t$ at most once). Disjoint redex head constructors (`Lam`, `Unpair`, `Case`, `Disp`) prevent root overlaps; non-duplication ensures inner redexes either disappear (discarded argument / unselected `Case` branch) or have a unique residual, giving the 1-step reflexive diamond property and confluence.
3. **Lemma 3 (Phased Normalization and Grzegorczyk Bound $\mathcal{E}^{k+3}$ / $F_{k+2}$):**
   - Base case $k = 0$: (R1)–(R3) strictly decrease $W \ge 1$, normalizing in $< W(t)$ steps with $W(\mathrm{nf}(t)) \le W(t)$.
   - Inductive step $k - 1 \to k$: Freezing all level-$k$ dispatchers $\mathbf{D}[\nu_i, \eta_i]$ into fresh weight-matched inert constants $\mathbf{c}_i$ ($W(\mathbf{c}_i) = 1 + \|\eta_i\|_1$) puts $\widehat{u}_j \in \mathcal{T}_{k-1}(\Pi)$ without hiding any (R1), (R2), (R3), or level-$< k$ (R4) redexes. By affine linearity, normalizing $\widehat{u}_j$ never duplicates any $\mathbf{c}_i$ (even under inverted nesting where a level-$<k$ dispatcher receives a payload containing frozen level-$k$ dispatchers!). Firing one level-$k$ redex $R$ in $v_j = C[R]$ strictly decrements the level-$k$ dispatcher count ($m \le w$), creates only level-$\le k - 1$ dispatchers, and satisfies exact weight arithmetic $W(R) = \|\eta\|_1 + \|\mu\|_1 + W(s) + 4$, $W(R') = W(e_{\pi_\nu}(\eta \cup \mu)) + W(s) + 4$ (for $L_{\exists x}$) or $W(\mathrm{coerce}(\eta \cup \mu)) + \|\mu\|_1 + W(s) + 3$ (for $\exists \sqsubseteq \exists$), giving $W(u_{j+1}) - W(v_j) = W(R') - W(R) \le P(\|\eta \cup \mu\|_1) \le P(B_{k-1}(w_j))$ uniformly across every context $C[\cdot]$ (including inside `Case` branches, where $W$ is additive with coefficient $1$).
   - Verified Grzegorczyk / Fast-Growing Hierarchy bounds: $B_0(w) = w \le F_2(w+1)$ ($\mathcal{E}^3$), $B_1(w) = H_1^{(w+1)}(w) \le 2^{2^{O(w)}} \le F_3(w + c_1)$ ($\mathcal{E}^3 \subseteq \mathcal{E}^4$), and inductively $B_k(w) \le F_{k+2}(w + c_k)$ with phased normalization running in $\mathcal{E}^{k+3} \subsetneq \mathrm{PR}$ (matching $E_{k+3} \approx F_{k+2}$; in fact $B_k(w) \le F_{k+1}(O(w))$ for $k \ge 2$).
4. **Lemma 4 (Polarity-Monotonicity) & Proposition 1 (Soundness of $\mathcal{M}(\Pi)$):**
   - Verified prefix-monotone right-nested list interpretation of $!_{x < p}$ ($m \ge p(\eta)$) with affine tail-discarding $\mathrm{take}_k$: this cleanly ensures polarity-monotonicity in negative $p$ without requiring list-length coercions, and all 4 polarity cases of $\forall/\exists$ match `bllr.tex` Lemma 2.1.
   - Checked all 17 rules and all 7 subtyping clauses in Proposition 1, including `X` index shifting $A\{p + y/x\}$, `N_!` prefix regrouping $\sum_{w < y} Q_w + z$, `P_!` empty-context $n = 0$ promotion, `R_{∀x}`/`∀ ⊑ ∀` empty-box $M(\eta) = \emptyset$ vacuity, and impredicative `L_{∀α}` substitution under unbounded $\exists$ (see minor nit `N2` on fresh free atoms).
5. **Theorem 1 (PR Soundness):** Checked Church realizer $t_n \in \mathcal{T}_0(\Pi)^{\mathrm{nf}}$ ($W(t_n) = O(n)$) and tally extraction via $\mathbf{N}_y$ with Scott numerals $\ulcorner m \urcorner$: yields both $f_\Pi(\overline{n}) \le M \le F_{K+2}(\sum n_i + C_\Pi)$ and an explicit $\mathcal{E}^{K+3}$ algorithm (likewise for any word algebra $\mathbb{W}_\infty$).
6. **Theorem 2 (PR Completeness):** Checked all 6 constructions (`zero`, `succ`, projections, `copy` via empty-context `P_!` + `L_{∀α}` at constant $\mathbb{N}_\infty \otimes \mathbb{N}_\infty$, composition, and primitive recursion on $S = \mathbb{N}_\infty \otimes \mathbb{N}_\infty \otimes \mathbb{N}_\infty^{\otimes k}$ for all $k \ge 0$), using only unconstrained $\exists x : \emptyset$.
7. **Theorem 3 (Negative Resolution of Dal Lago–Hofmann §2.9):**
   - Verified representability in $\mathrm{G2i}$ of Ackermann diagonal $A_n(n)$ and the 1-bit diagonalization predicate $D(n) = \mathbf{1}[P_n(n) = 0] \notin \mathrm{PR}$ (via canonical PR-tree Gödel numbering with sub-codes $< e$ and step bound $A_{2e+c}(m+2)$).
   - Verified Theorem 3(1) (via $\pi_{\mathrm{iter}} : \emptyset; \mathbb{N}_\infty \vdash \widetilde{\mathbb{N}}$ cut with $\pi_A$ and $\pi_{\mathrm{dec}}$, see `N1`) and Theorem 3(2) (crucial observation that $u_n = e_{\pi_D}(\emptyset)(e_{\pi_S}(\emptyset)^n(e_{\pi_0}(\emptyset)\,\star))$ has linear weight $O(n)$ without ever inspecting $\widetilde{\mathbb{N}}$, followed by PR positive-prefix stripping and $\mathbf{B}$ instantiation on $\widetilde{\mathbb{B}}$, contradicting $D \notin \mathrm{PR}$; see `N1`, `N3`).
8. **Proposition 4 (Vacuous-Constraint Degeneracy in Plain $\mathrm{QBAL}$):** Verified directly against `bllr.tex` Def. 2.3 and Fig. 1 that $C_\bot = \{1 \le 0\}$ satisfies boundedness ($C_\bot \models \{x \le 0\}$) and entails all exponential side conditions ($1 \sqsubseteq_{C_\bot} 0$, $0 + 0 \sqsubseteq_{C_\bot} 0$, $\sum_{w<0} 0 \sqsubseteq_{C_\bot} 0$), that $(A\{B/\alpha\})^\flat = A^\flat\{B^\flat/\alpha\}$ with arity-0 atoms, and that `R_{∀x}`/`L_{∀x}` close $\emptyset; \Gamma^* \vdash B^*$ with $\mathrm{forget}(\pi^*) = \pi$ and $\llbracket \pi^* \rrbracket = \llbracket \pi \rrbracket$, while $\mathcal{V}_{C_\bot} = \emptyset$ makes every $A^*$ vacuously realized by $\mathbf{case}_\emptyset$ and undecodable into $\mathbb{N}_\infty$ or $\mathbf{Bool}$.

---

## 3. Verification Script Audit & Independent Adversarial Stress Testing

### 3.1 Re-execution & External AST Check of `notes/attack-3-verify.py`
- **External AST check:** `imports=['ast', 'pathlib']`, `floats=[]`, `divs=[]`, `float_call=False`.
- **Execution (`-B -W error -u`, exit code `0`, `< 1s`):**
  ```text
  [CHECK 0] AST self-audit PASSED (zero floats, zero ast.Div, stdlib-only)
  [CHECK 1] T(Pi) affine linearity, strict Level-0 decrease, and 1-step diamond property
    Verified 1-step diamond property across 7 distinct redex pairs + strict Level-0 weight decrease
  [CHECK 2] Theorem 1 realizability soundness (up to K=3, bounded forall, exists<=exists, prefix-monotone !-lists)
    add2 (K=1), double (K=2), exp2 (K=3) verified exactly for n=0..3 (every intermediate step affine linear)
    Exact Lemma 3 bounds W(nf(t)) <= B_1(W(t)) and steps <= T_1(W(t)) verified on add2 (n=0..3)
    Prefix-monotone !-list (m=7 > p=3 tail-discarding) verified exactly: output=3
    Bounded R_{forall x} (Case_M) and existential subtyping (exists <= exists) verified exactly
    Theorem 3(2) Boolean extraction verified (O(n) weight u_n -> c_true/c_false on Bool & decorated Bool_tilde)
  [CHECK 3] Theorem 2 primitive-recursive completeness in QBAL_exists (copy, add, mul, fact)
    Verified in QBAL_exists: copy(3)=(3,3), add(3,4)=7, mul(3,4)=12, fact(4)=24 (level K=5, steps=8506)
  [CHECK 4] System F Ackermann diagonal A_n(n) exact values
    System F `ack` exact values A_n(n) for n=0..3: [1, 3, 7, 61] (matches A_0(0)=1, A_1(1)=3, A_2(2)=7, A_3(3)=61)
  [CHECK 5] Proposition 4 vacuous-constraint C_bot={1<=0} translation of G2i into plain QBAL
    Verified FULL plain-QBAL derivations of ch2, succ, iter, ack (empty; Nat^* |- Nat^*), and swap under C_bot={1<=0} with forget(pi^*)=pi (ZERO unbounded exists; V_{C_bot}=empty)
  ALL_CHECKS_PASSED
  ```

### 3.2 Independent Adversarial Stress Test (Zero Shared Code)
Implemented an independent 3-level affine-dispatcher evaluator in Python and stressed Lemma 2 and Lemma 3 on a pathological term combining: (i) **inverted level nesting** (level-1 dispatcher applied to a payload containing a level-3 dispatcher whose expansion produces a `Case` table containing a level-1 dispatcher), (ii) a level-3 dispatcher inside an unselected `Case` branch, and (iii) a level-3 dispatcher inside a weakened/discarded lambda argument. Verified:
- **1-step diamond property:** `15/15` distinct redex pairs joined in $\le 1$ step;
- **Strict affine linearity & Level-0 strict weight decrease:** held at every step;
- **Confluence across strategies:** phased normalization, leftmost-outermost, and rightmost-innermost reduction all converged to the exact same normal form (`steps = 8`).

---

## 4. Findings Summary

### Blockers (`B*`)
**None (`0` blockers).** Theorems 1–3 and Proposition 4 are mathematically sound, complete, and cleanly resolve Dal Lago–Hofmann (*LMCS* 2010, §2.9, p. 14).

### Non-Blocking Expositional Nits (`N*`)
- **`N1` (Theorem 3(1)–(2) semantic condition on decoding proofs):** State explicitly in Theorem 3(1)–(2) that the decoding proof $\emptyset; \widetilde{\mathbb{N}} \vdash \mathbb{N}_\infty$ (resp. $\emptyset; \widetilde{\mathbb{B}} \vdash \mathbf{Bool}$) represents the identity on numerals/Booleans (as already stated in Proposition 4), excluding trivial constant-output weakening proofs.
- **`N2` (`L_{∀α}` fresh free atom in substituted formula $B$):** In Proposition 1 (`L_{∀α}` case), note in one phrase that if $B$ contains a fresh free second-order atom $\beta$ not occurring in the conclusion, $\rho$ is extended arbitrarily on $\beta$ (e.g., to the constant 1-element realizability set $\mathbf{1}$), analogously to mapping fresh resource variables $z$ to $0$.
- **`N3` (Minor additive constant in $W(u_n)$):** In Section 5 (Proof of Theorem 3(2)), the exact additive constant in $W(u_n) = W(e_{\pi_D}(\emptyset)) + n(W(e_{\pi_S}(\emptyset)) + 1) + W(e_{\pi_0}(\emptyset)) + 2$ is $+3$ rather than $+2$; still $O(n)$ with zero impact on the proof.
