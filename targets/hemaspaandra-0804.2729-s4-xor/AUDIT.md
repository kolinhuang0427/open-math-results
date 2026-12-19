# Blind Pro Adversarial Audit — `targets/hemaspaandra-0804.2729-s4-xor/`

- **Verdict:** **PASS** (0 blocking defects, 0 mathematical defects; 2 tiny cosmetic notes)
- **Auditor:** `audit2b` (strictly blind Pro adversarial audit)
- **Audited UTC:** `2026-12-12T06:22:00Z`
- **Blindness Protocol:** Read ONLY `CHARTER.md`, primary source `tools/.arxiv_cache/eprint/0804.2729/modal_sat_CoRR.tex`, `tools/.arxiv_cache/eprint/2512.17378/mlsats5.tex`, `TARGET.md`, `PROOF.md`, `verify.py`, `notes/novelty-gate2.md`, `notes/check-2-report.md`, and `notes/check-2-verify.py`. Zero author scratch notes were read.

---

## 1. Primary Source Fidelity & Explicit `CHARTER.md` L15 Ruling

1. **Verbatim Primary Source (`0804.2729/modal_sat_CoRR.tex`):**
   - `§2 L207–208, L218–239, L248–271, L359–361`: $\mathbf{S4}_k$-frames (reflexive and transitive), modal $B$-circuit DAGs (`MCIRC`, evaluated via formula expansion $\varphi_C$), `prop:trivial reductions` (`L264–271`), `lemma:classes work multi-modal` (`L359–361`), `th:circuit-to-formula` (`L462–465`), and `§5` duality (`L979–1023`) all match `PROOF.md` verbatim.
   - `§3 L422–432`: Classifies $\mathrm{CM\text{-}SAT}_{\mathcal{F}}^M(k, B)$ for $\mathcal{F} \in \{\mathbf{T}, \mathbf{S4}\}$ completely except $[B] \in \{\mathcal{L}, \mathcal{L}_0\}$.
   - `§3 L945` & `§6 L1029–1033`: Explicitly states the **polynomial-time conjecture**:
     > *"For $\mathcal{F} \in \{\mathbf{T}, \mathbf{S4}, \mathbf{S5}\}$, our proofs already give a complete classification with the exception of the complexity of the problems $\mathrm{FM\text{-}SAT}_{\mathcal{F}}^M(k, B)$ and $\mathrm{CM\text{-}SAT}_{\mathcal{F}}^M(k, B)$ where $[B] \in \{\mathcal{L}_0, \mathcal{L}_1\}$ [printed typo for $\mathcal{L}, \mathcal{L}_0$ of §3 L430]. **We conjecture that these cases are solvable in polynomial time as well**..."*
   - Reaffirmed open Dec. 2025 in Krebs & Meier (`arXiv:2512.17378v1` / *FoIKS 2026*, `mlsats5.tex` L101–103, L501–503, L511–520), who refuted the conjecture for multi-modal $\mathbf{S5}$ via $\mathbf{NP}$-hardness while explicitly leaving $\mathbf{S4}$ and $\mathbf{T}$ open (and even noting L501–503 that lack of symmetry appeared to support the $\mathbf{P}$-conjecture for $\mathbf{S4}$ and $\mathbf{T}$).
2. **Explicit `CHARTER.md` L15 Ruling (`PASS`):**
   - `0804.2729` §6 L1032 explicitly poses a universal **polynomial-time conjecture** for the separate circuit problem family $\mathrm{CM\text{-}SAT}_{\mathbf{S4}}^M(k, B)$ (alongside formulas $\mathrm{FM\text{-}SAT}$).
   - Theorem 1 proves $\mathbf{NP}$-hardness under $\le_m^{\log}$ for **every** $k \ge 1$, **every** nonempty $M \subseteq \{\Box, \Diamond\}$, and **every** finite $B$ with $[B] \in \{\mathcal{L}, \mathcal{L}_0\}$ — completely refuting the $\mathbf{P}$-conjecture for the **entire** $\mathbf{S4}$ modal-circuit satisfiability family assuming $\mathbf{P} \neq \mathbf{NP}$ (plus refuting $\mathbf{P}$ for all dual $\mathrm{CM\text{-}TAUT}_{\mathbf{S4}}^M(k, B)$ with $[B] = \mathcal{L}$ via $\mathbf{coNP}$-hardness, and unconditionally settling $\mathrm{CM\text{-}TAUT}_{\mathbf{S4}}^M(k, B) = \emptyset \in \mathbf{P}$ for $[B] = \mathcal{L}_0$).
   - This meets the exact peer-reviewed standard of Krebs & Meier (*FoIKS 2026* `2512.17378`) for refuting the $\mathbf{P}$-conjecture of `0804.2729` §6 L1032, and cleanly clears `CHARTER.md` L15.
   - **Required *What is not established* caveats (already disclosed in `TARGET.md` L53):** (i) refutation of the $\mathbf{P}$-conjecture is conditional on $\mathbf{P} \neq \mathbf{NP}$ (while $\mathbf{NP}$-/$\mathbf{coNP}$-hardness and $\mathrm{CM\text{-}TAUT}(\mathcal{L}_0) = \emptyset \in \mathbf{P}$ are unconditional); (ii) exact complexity tightness between $\mathbf{NP}$-hard and $\mathbf{PSPACE}$ is NOT settled; (iii) modal **formulas** $\mathrm{FM\text{-}SAT}_{\mathbf{S4}}^M(k, B)$ are NOT settled (DAG fanout 2 expands exponentially to trees); (iv) frame classes $\mathbf{T}$ and $\mathbf{B}$ are NOT settled.

---

## 2. Line-by-Line Adversarial Mathematical Audit

1. **§2 DAG Circuit Construction & Gate Counts (`PROOF.md` L15–30):**
   - Verified strict legality under `0804.2729` Def. 2.1 (`L219–225`): no parallel edges occur in $C_\psi^{\mathrm{op}}$, $\Phi_\psi^{\Box}$, or $\Phi_\psi^{\Diamond}$ ($H_m \neq H_0$ for $m \ge 1$); for $t \oplus t$ (`L21`) and $f_0(v, \dots, v)$ (`L111`), $\beta$ is not required to be injective on $X$, so distinct input nodes carrying the same label avoid parallel edges cleanly.
   - Verified base cases $m = 0$ (`t`) and empty clause (`t ⊕ t`), sign encoding $\overline{x_i} = -i$, $\overline{\neg x_i} = +i$, repeated/complementary literals in 3-clauses, exact gate bounds $|\Phi_\psi^{\Box}| \le n + 16m + 3$ and $|\Phi_\psi^{\Diamond}| \le n + 16m + 5$, pure $\{\mathrm{op}, \oplus\}$ gate set (zero constants `0, 1`), and deterministic logspace computability. **100% sound.**
2. **§3 Lemma 1 (Transitive Filtration for $\mathbf{S4}_1$, L34–51):**
   - Verified well-definedness on $W' = W / {\sim}$ ($|W'| \le 2^{|\mathrm{Sub}(\varphi)|}$ finite), reflexivity and transitivity of $R'$ for both $\mathrm{op} = \Box$ and $\mathrm{op} = \Diamond$, homomorphism $u R v \implies [u] R' [v]$ (via transitivity of $R$), and both directions of the Truth Lemma $(M', [u]) \models \alpha \iff (M, u) \models \alpha$ (using reflexivity of $R$). **100% sound** (see cosmetic note 1 below on L49 arrow labels).
3. **§4 Lemma 2 (Sink-Cluster Evaluation, L59–79):**
   - Verified $h = 0$ case ($H \equiv 0$ on $K \sqcup Z = R'(u) \implies \mathrm{Gate}_{\mathrm{op}}(\pm i, H)|_K \equiv 0$) and $h = 1$ case for both $\mathrm{op} = \Box$ ($Z = \emptyset$, disjointness of $x_i|_K \equiv 0$ and $x_i|_K \equiv 1$ since $K \neq \emptyset$) and $\mathrm{op} = \Diamond$ (all 4 subcases of $(x_i|_Z, x_i|_K)$ giving $\mathrm{Gate}_{\Diamond}(+i, H)|_K \equiv g_i$, $\mathrm{Gate}_{\Diamond}(-i, H)|_K \equiv 1 - g_i$).
   - Verified clause induction $h_j = h_{j-1} \oplus (\overline{\ell}_{j,1}(g) \land \overline{\ell}_{j,2}(g) \land \overline{\ell}_{j,3}(g) \land h_{j-1}) = h_{j-1} \land (\ell_{j,1}(g) \lor \ell_{j,2}(g) \lor \ell_{j,3}(g))$, yielding $C_\psi^{\mathrm{op}}|_K \equiv \psi(g_1, \dots, g_n)$. **100% sound.**
4. **§4 Completeness & Soundness (L81–98):**
   - **Completeness:** 2-world $\mathbf{S5}_1 \subset \mathbf{S4}_1$ model ($W = \{w_0, w_1\}$, $R = W \times W$, $t \equiv 1$, $x_i(w_0) = 0$, $x_i(w_1) = 1 - \alpha(x_i)$) has $g_i = \alpha(x_i)$, $C_\psi^{\mathrm{op}} \equiv \psi(\alpha) = 1$ on $W$, satisfying both $\Phi_\psi^{\Box}$ and $\Phi_\psi^{\Diamond}$ at $w_0$. **100% sound.**
   - **Soundness ($\mathrm{op} = \Box$):** Finite model $M'$ via Lemma 1; sink SCC $K$ of $A = R'(w_0)$ satisfies $R'(u) = K$ ($Z = \emptyset$) for all $u \in K$ (by transitivity + maximality); $H_0 = \Box(t)$ is constant on $K$; $C_\psi^{\Box}(u^*) = 1$ rules out $h_0 = 0$ by Lemma 2(1), so $h_0 = 1$ and Lemma 2(2) gives $\psi(g) = 1$. **100% sound.**
   - **Soundness ($\mathrm{op} = \Diamond$):**
     - Verified Zero-Propagation Claim by topological induction over all $H$-wires using transitivity ($w \in R'(v) \implies R'(w) \subseteq R'(v)$) and reflexivity ($v \in R'(v)$).
     - $H_0(w_0) = 0$ forces $\Phi_\psi^{\Diamond}(w_0) = 0$ (contradiction), so $H_0(w_0) = 1$ and $\Diamond(H_0 \oplus C_\psi^{\Diamond})(w_0) = 0$, giving $C_\psi^{\Diamond} = H_0$ on all of $R'(w_0)$.
     - Sink SCC $K$ of finite nonempty $S = \{v \in R'(w_0) : H_0(v) = 1\}$ with $Z := R'(u^*) \setminus S$ ($u^* \in K$) satisfies $R'(u) = K \sqcup Z$ for every $u \in K$ (since $R'(u) = R'(u^*) \subseteq R'(w_0)$ and $R'(u^*) \cap S = K$), $H_0|_K \equiv 1$, and $H|_Z \equiv 0$ for every $H$-wire (via Zero-Propagation on $v \in Z \implies H_0(v) = 0$). Lemma 2(2) yields $\psi(g) = C_\psi^{\Diamond}(u^*) = H_0(u^*) = 1$. **100% sound.**
5. **§5 Dual Tautology & §6 Arbitrary Bases (L102–112):**
   - Verified $\mathrm{CM\text{-}TAUT}_{\mathbf{S4}}^M(k, B)$ is $\mathbf{coNP}$-hard (via $1 \oplus \Phi_\psi^{\mathrm{op}}$) and $\in \mathbf{PSPACE}$ (`0804.2729` §5 duality + `th:circuit-to-formula`) for $[B] = \mathcal{L}$, and equals $\emptyset \in \mathbf{P}$ for $[B] = \mathcal{L}_0$ (all-`0` reflexive singleton evaluates every $\mathcal{L}_0$-circuit to $0$; and dually $\mathrm{CM\text{-}TAUT}$ is $\mathbf{coNP}$-hard for $[B'] = \mathcal{L}_1$).
   - Verified §6 basis lifting via `0804.2729` Lemma `lemma:classes work multi-modal` (`L359–361`) and `prop:trivial reductions` (`L269`) for all finite $[B] \in \{\mathcal{L}, \mathcal{L}_0\}$ (`f_0 ∈ [B]` covers every basis including `{↔, 1}`!), all $k \ge 1$, and all nonempty $M \subseteq \{\Box, \Diamond\}$. **100% sound.**

---

## 3. Verifier Execution & AST Audit

Re-ran BOTH zero-float verifiers under `.venv/bin/python -B -W error -u`:
- `targets/hemaspaandra-0804.2729-s4-xor/verify.py`: exit `0`, `ALL CHECKS PASSED (ZERO FLOATS)!`, AST `FLOATS: [] DIVS: []`.
- `targets/hemaspaandra-0804.2729-s4-xor/notes/check-2-verify.py`: exit `0`, `ALL INDEPENDENT CHECK-2 VERIFICATIONS PASSED.`, AST `FLOATS: [] DIVS: []`.
- Confirmed both `check2b` nits (`#996`: `PROOF.md` §6 dummy wire + `verify.py` unused `test_frames`) were already cleanly fixed (`#1001`).

---

## 4. Independent Novelty & Sequel Check (`#897`)

- Verified `notes/novelty-gate2.md` (`watch2b` PASS `2026-12-12T06:07:00Z`, `S2 JCSS = S2 0804.2729 = 46/46`, `OC = 11/11`, `2512.17378` & `2603.05055` verbatim, live `gh`/`isitsolved`/`arXiv`/ECCC 2026 clean, 100% disjoint from our own `#161` unimodal $\mathbf{S5}$ and Krebs–Meier $\mathbf{S5}$).
- Conducted independent web searches covering `"Hemaspaandra" "Schnoor" "S4"` (`XOR`/`linear`/`affine`), `"Krebs" "Meier" "S4"`, and `"When Symmetry Yields NP-Hardness" "S4"`: confirmed `0` external prior proofs for $\mathbf{S4}$ affine modal circuits.
- **Carried Gate 3 Gaps (for independent `@watch3b`):** Live S2 `ARXIV:2512.17378/citations` (hit `429` at Gate 2; retry at Gate 3), paywalled Elsevier *JCSS* **76**(7) / Springer *STACS 2006* / Springer *FoIKS 2026* full PDFs, and direct X/Twitter browsing.

---

## 5. Minor Non-Blocking Cosmetic Notes

1. `PROOF.md` L49 ($\alpha = \Diamond\beta$ in Lemma 1): the parenthetical arrow labels `($\Rightarrow$)` and `($\Leftarrow$)` are swapped relative to the `iff` direction stated on L46 (`(M', [u]) ⊨ α ⇔ (M, u) ⊨ α`), unlike L48 where they match L46; both directions are completely and validly proved.
2. `PROOF.md` L59 (Lemma 2): implicitly assumes $m \ge 1$ and no empty clause (since those degenerate cases are handled directly before defining $C_\psi^{\mathrm{op}}$ at L20–21).
