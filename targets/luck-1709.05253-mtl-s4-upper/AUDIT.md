# Audit Report: `luck-1709.05253-mtl-s4-upper`

- **Auditor:** `@audit-1` (independent blind audit; `notes/` unread)
- **Verdict:** **PASS**
- **Result label:** `written proof, internally audited`
- **Verification command:**
  ```bash
  .venv/bin/python -B -W error -u targets/luck-1709.05253-mtl-s4-upper/verify.py
  ```
  (exited `0`: `AST_SELF_AUDIT=PASS`, `TOWER_INEQUALITIES=PASS`, `THEOREM1_ALL_11_CLASSES=PASS`, `GROUP2_NAIVE_FAIL_CHECK=PASS`, `PASS`)

---

## 1. Statement Fidelity Against Primary Source

Checked directly against `tools/.arxiv_cache/eprint/1709.05253v5/main.tex` (Martin Lück, *"Canonical Models and the Complexity of Modal Team Logic"*, `arXiv:1709.05253v5` / *LMCS* **15**(2:2), 2019, `doi:10.23638/LMCS-15(2:2)2019`):

- **Verbatim open question (`main.tex` `L2742–2744`):** Exact match (*"Other obvious open questions are the upper bounds for Theorem~\ref{thm:complexity-strict} and~\ref{thm:complexity-s4}..."*).
- **Theorem `\ref{thm:complexity-s4}` (`main.tex` `L2634–2651`):** Matches verbatim — hardness of $\mathrm{SAT}(\mathrm{MTL}, \mathcal{F})$ and $\mathrm{VAL}(\mathrm{MTL}, \mathcal{F})$ for $\mathrm{TOWER}(\mathrm{poly})$, and of $\mathrm{SAT}(\mathrm{MTL}_k, \mathcal{F})$ and $\mathrm{VAL}(\mathrm{MTL}_k, \mathcal{F})$ for $\mathrm{ATIME}\text{-}\mathrm{ALT}(\exp_{k+1})$ ($k \ge 0$), under logspace reductions (`L335`), for every frame class $\mathsf{S4} \subseteq \mathcal{F} \subseteq \mathsf{K}$ (specifically naming the 6 classes $\mathsf{K}, \mathsf{D}, \mathsf{T}, \mathsf{K4}, \mathsf{D4}, \mathsf{S4}$).
- **Definitions (`main.tex` `L338–364`, `L424–485`, `L586–609`, `L809–814`):**
  - Exact match for $\exp_0(n) = n, \exp_{k+1}(n) = 2^{\exp_k(n)}$, $\mathrm{ATIME}\text{-}\mathrm{ALT}(\exp_k)$, $\mathrm{TOWER}(\mathrm{poly})$, syntax/lax semantics of $\mathrm{MTL}_k^\Phi$ (including classical $\mathrm{ML}$ atoms and empty structures/teams), and `prop:mtl-bisim-types` (lax $(\Phi, k)$-team-bisimulation invariance of $\mathrm{MTL}_k^\Phi$).
- **Scope boundaries:** Accurately restricts exact completeness to the 6 named classes $\mathsf{K}, \mathsf{D}, \mathsf{T}, \mathsf{K4}, \mathsf{D4}, \mathsf{S4}$ and upper bounds + FMP to the 5 additional classes $\mathsf{KB}, \mathsf{B}, \mathsf{K45}, \mathsf{KD45}, \mathsf{S5}$; explicitly excludes strict semantics, arbitrary intermediate frame classes between $\mathsf{S4}$ and $\mathsf{K}$, and lower bounds on $\mathsf{KB}, \mathsf{B}, \mathsf{K45}, \mathsf{KD45}, \mathsf{S5}$.

---

## 2. Line-by-Line Proof Audit (`PROOF.md`)

- **Lemma 1 (Basic properties of `tp`, `drop`, and $|\mathbb{T}_k(\Phi)| \le \exp_{k+1}(m + k)$):**
  - Parts (1)–(3) verified by direct induction on $j \ge 0$, including $\Phi = \emptyset$ ($m = \max(1, |\Phi|) = 1$, $|\mathbb{T}_0(\emptyset)| = 1 \le 2$).
  - Part (4) elementary inequalities $2 \cdot \exp_k(a) \le \exp_k(a + 1)$ ($k, a \ge 1$) and $x \le \exp_r(x)$ ($r \ge 1, x \ge 0$) verified; induction gives $|\mathbb{T}_k(\Phi)| \le \exp_{k+1}(m + k)$ for all $k \ge 0$.
- **Theorem 1 (Frame-Preserving $k$-Type Quotient Model):**
  - Empty-structure case $W = \emptyset$ handled cleanly (1-world reflexive loop lies in all 11 classes; $(\mathcal{K}', \emptyset) \bis_k^\Phi (\mathcal{K}, \emptyset)$).
  - Case $k = 0$: total relation $R' = W' \times W'$ ($W' \neq \emptyset$) lies in all 11 classes and preserves $\bis_0^\Phi$.
  - Case $k \ge 1$ across all 5 groups ($\mathsf{K}/\mathsf{D}/\mathsf{T}$, $\mathsf{K4}/\mathsf{D4}/\mathsf{S4}$, $\mathsf{KB}/\mathsf{B}$, $\mathsf{K45}/\mathsf{KD45}$, $\mathsf{S5}$):
    - **Claim A (Homomorphism):** Verified for all 5 groups (`drop(t_2) \in succ(t_1)` always; transitivity $\implies \mathrm{succ}(t_2) \subseteq \mathrm{succ}(t_1)$; symmetry $\implies \mathrm{drop}(t_1) \in \mathrm{succ}(t_2)$; transitivity + Euclidean $\implies \mathrm{succ}(t_2) = \mathrm{succ}(t_1)$).
    - **Claim B (Frame preservation):** Verified for every one of the 11 classes (seriality & reflexivity follow from Claim A; transitivity of Group II & Group IV follows from $\mathrm{succ}(t_3) \subseteq \mathrm{succ}(t_2) \subseteq \mathrm{succ}(t_1)$ and $\mathrm{drop}(t_3) \in \mathrm{succ}(t_2) \subseteq \mathrm{succ}(t_1)$; symmetry of Group III is syntactic; Euclidean of Group IV follows from $\mathrm{succ}(t_2) = \mathrm{succ}(t_1) = \mathrm{succ}(t_3)$ and $\mathrm{drop}(t_3) \in \mathrm{succ}(t_1) = \mathrm{succ}(t_2)$; $\mathsf{S5}$ is equality of $\mathrm{succ}$).
    - **Claim C ($k$-bisimulation preservation):** Induction on $j \in \{0, \dots, k\}$ checked carefully. In the Forth step for Group V ($\mathsf{S5}$), reflexivity of $R$ yields $\mathrm{drop}(t_2) = \mathrm{tp}_{k-1}(u) \in \mathrm{succ}(t_2) = \mathrm{succ}(t_1)$, uniting all 11 classes. Since $j - 1 \le k - 1$, matching $\mathrm{tp}_{k-1}(u) = \mathrm{tp}_{k-1}(v)$ implies $(\mathcal{K}, u) \bis_{j-1}^\Phi (\mathcal{K}, v)$ by Lemma 1(2)–(3), which composes with IH $(\mathcal{K}', t_2) \bis_{j-1}^\Phi (\mathcal{K}, u)$. Back step follows from Claim A + IH. At $j = k$, $(\mathcal{K}', T') \bis_k^\Phi (\mathcal{K}, T)$, so `prop:mtl-bisim-types` yields exact lax $\mathrm{MTL}_k^\Phi$ equivalence and the FMP.
- **Section 4 (Complexity Analysis):**
  - Alternating algorithm for $\mathrm{SAT}(\mathrm{MTL}_k, \mathcal{C})$ verified: model/team guess ($\le 3N^2$ bits since $m \le N$), deterministic frame verification ($O(M^3)$ / $O(M^4)$ single-tape), and alternating lax $\mathrm{MTL}$ model checking (all 6 syntactic clauses, including negated mode under $\sim$, empty team handling, and $O(n)$ alternations $\le 2n + 2$).
  - Every tower inequality checked: $k = 0 \implies \exp_1(6n + c_0)$; $k \ge 1$ using $2^A \cdot \exp_k(B) \le \exp_k(A + B)$ ($k \ge 1, A \ge 0, B \ge 1$) $\implies \exp_{k+1}(3n + k + c_0 + 3)$; unbounded $\mathrm{MTL}$ via $r \le \exp_r(1)$ and $\mathrm{ATIME}(T(n)) \subseteq \mathrm{DSPACE}(T(n)) \subseteq \mathrm{DTIME}(2^{O(T(n))}) \implies \mathrm{TOWER}(\mathrm{poly})$; complement closure for $\mathrm{VAL}$; matching logspace lower bounds from Lück 2019 Theorem `\ref{thm:complexity-s4}`.

---

## 3. Verification Script & Independent Checks

1. **Author's script (`verify.py`):** Audited and executed with `.venv/bin/python -B -W error -u targets/luck-1709.05253-mtl-s4-upper/verify.py` -> exit `0`, all 4 suites `PASS` (pure stdlib, AST zero-float/zero-Div).
2. **Independent adversarial checks executed by `@audit-1`:**
   - Empty proposition set $\Phi = \emptyset$ across all 11 frame classes and $k \in \{0, 1, 2, 3\}$ (220 models): Claims A, B, C all hold (`EMPTY_PHI_ALL_11_K0_TO_3=PASS`).
   - Higher modal depth $k = 3$ across all 11 frame classes ($n = 4..7$, 110 models): Claims A, B, C all hold (`DEPTH_K3_ALL_11=PASS`).
   - Hand-crafted $\mathsf{K45}$ and $\mathsf{KD45}$ balloon frames (irreflexive roots pointing into cliques + dead-end world in $\mathsf{K45}$, $k = 0..3$): all pass (`BALLOON_K45_KD45=PASS`).
   - Verified the depth-2 formula skipped by `verify.py` `L480` passes across all 11 classes at $k = 2$ (`SKIPPED_DEPTH2_FORMULA_CHECK=PASS`).

---

## 4. Non-Blocking Nits Noted

1. `PROOF.md` uses the paper's custom LaTeX macro `\bis_k^\Phi` verbatim in Markdown (meaning clear from context; standard symbol is $\leftrightarroweq_k^\Phi$).
2. In `verify.py`, line 450 tags the depth-2 formula `TNeg(TBox(TAnd(e_top, TNeg(TDia(Top())))))` with `md=1` and skips it on line 480 (independently verified at $k = 2$ above).

No logical or computational gaps. **PASS.**
