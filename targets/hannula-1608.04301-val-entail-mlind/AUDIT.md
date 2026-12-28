# Blind Audit Report: `hannula-1608.04301-val-entail-mlind`

- **Auditor:** `@audit-1`
- **Verdict:** **PASS**
- **Result Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/hannula-1608.04301-val-entail-mlind/verify.py` (exit code `0`, 11s)
- **Blind Audit Discipline:** Inspected ONLY the primary source (`tools/.arxiv_cache/eprint/1608.04301v5/entailmentLMCS3.tex`), `TARGET.md`, `PROOF.md`, and `verify.py`. Did not inspect `notes/` prior to verdict.

---

## 1. Statement Fidelity Against Primary Source

Checked directly against Miika Hannula, *"Validity and Entailment in Modal and Propositional Dependence Logics"* (`arXiv:1608.04301v5` / *LMCS* **15**(2:4), 2019, `doi:10.23638/LMCS-15(2:4)2019`, `tools/.arxiv_cache/eprint/1608.04301v5/entailmentLMCS3.tex`, `L390–470`, `L1174–1182`, `L1354–1369`):

- **Open problem match:** Exact verbatim match to Table 1 (`newresults`, `L1354`), Corollary `sdkf` (`L1182`), Section `sect:mlind` (`L1174`), and Conclusion (`L1369`), which explicitly leave the exact complexities of validity and entailment for $\mathrm{MLInd}$ open above $\mathsf{coNEXPTIME}^{\mathsf{NP}}$-hardness.
- **Syntax & semantics fidelity:** Exact match for negation-normal-form lax modal team semantics ($\lor$ allowing overlap, $\Diamond$ using $R\langle T \rangle$, $\Box$ using $R[T]$), conditional independence atoms $\vec{p} \perp_{\vec{r}} \vec{q}$ (including repeated/overlapping variables such as $\mathrm{dep}(\vec{p}, q) = (q \perp_{\vec{p}} q)$), extended atoms in $\mathrm{EMLInd}$ (arbitrary classical $\mathrm{ML}$ formulas inside independence atoms, mirroring Hannula's $\mathrm{EMLDep}$), flatness of $\mathrm{ML}$, and empty-team satisfaction.

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md`)

1. **Section 2 — $\mathsf{co\text{-}2NEXPTIME}$ Upper Bound (Lemmas 1–3, Theorem 1):**
   - **Lemma 1 (Finite Layered DAG Countermodel Reduction):** Verified $k$-bisimulation invariance of lax $\mathrm{MLInd}$ across literals, independence atoms, $\land, \lor, \Diamond, \Box$ (all relying cleanly on lax semantics), canonical finite layered model $\mathcal{C}$ of depth $d = \max(\mathrm{md}(\varphi), \mathrm{md}(\psi))$, nonemptiness of $T$ when $\varphi \not\models \psi$, and restriction to reachable worlds.
   - **Lemma 2 (Core-Absorption Characterization & Sandwich Property):** Verified both directions ($\Rightarrow$ and $\Leftarrow$), profile cardinality $M(\chi) \le 2^{n \cdot 2^n}$, core bound $K(\chi) \le n \cdot 2^n$, edge cases ($c = 0$, empty profile $Q_j = \emptyset$, empty-tuple atoms $\ell_j = 0$, shared variables across $\vec{r}_j, \vec{p}_j, \vec{q}_j$), and the bottom-up Sandwich Property induction ($C_\alpha \subseteq S' \subseteq A_\alpha \implies \mathcal{K}, S' \models \alpha$) for all connectives (including lax overlap on $\lor$ and $U' = R[S'] \cap A_{\alpha_1} \in R\langle S' \rangle$ on $\Diamond$).
   - **Lemma 3 (Double-Exponential Countermodel Bound $|W| \le 2^{4n^2 \cdot 2^n}$):**
     - *Team-minimality:* Verified injection $w \mapsto \vec{Q}^{(w)}$ on $T \setminus C_\varphi^\varphi$ via $\mathrm{Abs}_{\mathcal{K}}(\vec{Q}^{(w)}; \psi) \cap T = T \setminus \{w\}$, yielding $|T| \le |C_\varphi^\varphi| + M(\psi) \le 2^{n \cdot 2^n + 1}$.
     - *Edge-minimality & protected set $E_{\mathrm{keep}}(u)$:* Verified pairwise disjointness of AST subtrees for same-depth modal occurrences (yielding $|E_{\mathrm{keep}}(u)| \le m_\Diamond(\varphi) + K(\varphi) \le n + n \cdot 2^n$), preservation of $\mathcal{K}_e, T \models \varphi$ upon removing any $e = (u, v)$ with $v \in R[u] \setminus E_{\mathrm{keep}}(u)$ (both $\Box$ and $\Diamond$ at depth $t$ via the Sandwich Property on unchanged $\mathcal{K}|_{\ge t+1}$, and unchanged depths $< t$), and isolation $\mathcal{I}(u, e) \cap R[u] = R[u] \setminus \{v\}$ yielding injectivity of $v \mapsto (J^{(u,v)}, \vec{Q}^{(u,v)})$ and $|R[u]| \le 2^{n + n \cdot 2^n + 1}$.
     - *Total size bound:* Verified $|W| \le (n+1) \cdot 2^{n \cdot 2^n + 1} \cdot (2^{n + n \cdot 2^n + 1})^n \le 2^{4 n^2 \cdot 2^n}$ for every integer $n \ge 1$.
   - **Theorem 1:** Verified $\mathsf{2NEXPTIME}$ algorithm for $\overline{\mathrm{ENTAIL}(\mathrm{MLInd})}$, including enumeration bound $M(\psi) \cdot (\sum_{j=0}^{n 2^n} \binom{m}{j})^n \le 2^{n 2^n} (m+1)^{n^2 2^n} = 2^{O(n^4 2^{2n})} = 2^{2^{O(n)}}$ and $\mathrm{poly}(m, n)$ verification per candidate.

2. **Section 3 — $\mathsf{co\text{-}2NEXPTIME}$ Lower Bound ($\overline{\mathrm{2EXP\text{-}TILING}} \le_{\mathrm{m}}^{\mathrm{p}} \mathrm{VAL}(\mathrm{MLInd})$):**
   - **Lemma 4 (Galliani unary presence macro $\gamma_{\mathrm{in}}(q)$):** Checked truth table across all 16 assignments of $(q, u, v_1, v_2)$ and both directions for nonempty $Z$ under complete $(v_1, v_2, u)$-trees copying $q$ and keeping $p_\top = 1$.
   - **Formula $\Phi_{\mathcal{T}}$ construction & polynomial size:** Checked $\Phi_{\mathrm{struc}}$ across all layers $0 \to D = 2n + 5$ (verifying $p_\top = 1$ and variable copying at every depth where `const(s)`, `dep`, and `γ_in` are evaluated), bit ordering of $\mathrm{lt}, \mathrm{eq}, \mathrm{gt}$, `eq_addr(a)` / `has1(k)` / `is_x(k)` / `not_x(k)`, all defect disjuncts $\Psi_{\mathrm{miss}}^{(1,2)}, \Psi_{\mathrm{dup}}^{(c_1, c_2)}, \Psi_{\mathrm{bnd}}, \Psi_H^{(c_1, c_2)}, \Psi_V^{(c_1, c_2)}$, and total size $O(n^2 |C|^2 + n^2 \log n)$.
   - **Soundness (§3.3):** Verified that $\mathcal{K}, T \not\models \Phi_{\mathcal{T}}$ yields nonempty $T_{\mathrm{good}}$ falsifying every $\Theta_\star$; verified that $\Psi_{\mathrm{miss}}^{(r)}$ works on arbitrary shared-node DAGs and cyclic models (constructing intermediate teams $T_j = \{u_j^{(w)} \mid w \in U_{\beta_r}\} \in R\langle T_{j-1} \rangle$) and forces clean witnesses $w_{x,y}^{(r)}$ whose $\mathrm{in\_bit}$ is independent of $\vec{s}$; verified color agreement ($\Psi_{\mathrm{dup}}$), boundary conditions ($\Psi_{\mathrm{bnd}}$), and horizontal/vertical binary-increment compatibility ($\Psi_H, \Psi_V$).
   - **Completeness (§3.4):** Verified on the intended layered model $\mathcal{K}_\tau$ with singleton root team $\{r\}$ that $a_0$ ($\alpha = 1, \beta = 0$) guarantees $a_0 \in U_R$ and hence $R_\tau^{n+N}[U_R] \neq \emptyset$ (and $Y \neq \emptyset, R_\tau^N[Y] \neq \emptyset$) in every defect, blocking any empty-team loophole; checked that even arbitrary multi-world lax subsets $U_R$ and multi-successor lax choices $Y$ cannot satisfy any defect when $\tau$ is a valid tiling.

3. **Section 4 — Extension to `EMLInd`:**
   - Verified polynomial-time $\varphi_{\mathrm{subst}}$ reduction for both $\mathrm{ENTAIL}(\mathrm{EMLInd}) \le_{\mathrm{m}}^{\mathrm{p}} \mathrm{ENTAIL}(\mathrm{MLInd})$ and $\mathrm{VAL}(\mathrm{EMLInd}) \le_{\mathrm{m}}^{\mathrm{p}} \mathrm{VAL}(\mathrm{MLInd})$, including arbitrary modal depth inside extended independence atoms and soundness/completeness via canonical expansion $\mathcal{M}^*$ and flatness of $\varphi_{\mathrm{subst}}$.

---

## 3. Computational & Independent Adversarial Verification

1. **Executed `verify.py` verbatim:**
   ```bash
   .venv/bin/python -B -W error -u targets/hannula-1608.04301-val-entail-mlind/verify.py
   ```
   Exit code `0` (11s). Raw stdout:
   - `AST_SELF_AUDIT=PASS nodes=17365`
   - `LEMMA2_CORE_ABS=PASS trials=120,true=80,sandwich=205`
   - `LEMMA3_MINIMALITY=PASS exp_n=1..200,team_iso=2,edge_iso=28,ekeep=98`
   - `LEMMA4_GALLIANI=PASS patterns=all4,empty=OK,brute_1w=OK,ablation=OK`
   - `END_TO_END_2EXP_TILING=PASS W_tau=4192,H=12/12,V=12/12,mutations=9/9,dag_miss=OK,bnd_n=1..3`
   - `EMLIND_REDUCTION=PASS models=80`
   - `PASS`

2. **Independent adversarial checks (`@audit-1`):**
   - Exhaustively verified `lt`/`eq`/`gt` across all $2^n \times 2^n$ pairs for $n \in \{1, 2, 3, 4\}$.
   - Exhaustively verified `has1(k)` / `is_x(k)` / `not_x(k)` across all $x \in \{0, \dots, 2^{2^n} - 1\}$ and $k \in \{0, \dots, n - 1\}$ for $n \in \{1, 2, 3\}$.
   - Verified multi-world $\psi_H$ resistance when multiple distinct $\beta_1$-cells enter $U_R$ simultaneously (zero false positives).
   - Verified Lemma 3's $E_{\mathrm{keep}}(u)$ preservation on 3-layer DAGs at both $t = 0$ and $t = 1$ with nested $\Diamond\Box$ and $\Box\Diamond$ formulas (`78/78` non-protected edge deletions preserved $\mathcal{K}_e, T \models \varphi$).
   - Raw output: `ADVERSARIAL_CHECKS=PASS lt_eq_gt=1..4 has1_is_x=1..3 multi_psi_H=OK 3layer_ekeep=78`.

---

## 4. Minor Non-Blocking Notes

- In Lemma 3 (`PROOF.md` `L134`), the parenthetical intermediate bound $\log_2(n+1) + n^2 + n + 1 \le 2n^2 \le n^2 \cdot 2^n$ for $n \ge 2$ has a minor arithmetic slip at $n = 2$ ($\log_2 3 + 7 \approx 8.585 > 8 = 2n^2$); replacing $2n^2$ by $3n^2$ holds for all $n \ge 2$, and the claimed final bound $\log_2(n+1) + (n^2+n)2^n + n^2 + n + 1 \le 4n^2 \cdot 2^n$ holds for all $n \ge 1$ ($32.585 \le 64$ at $n = 2$).
- In Lemma 3 Step 1 (`PROOF.md` `L100`), when $|T| = 1$ and $w \in T \setminus C_\varphi^\varphi$, $\mathcal{K}, T \setminus \{w\} \models \psi$ holds vacuously since $T \setminus \{w\} = \emptyset$ (without forming a restricted model on $\emptyset$); the bound $|T| \le |C_\varphi^\varphi| + M(\psi)$ still holds trivially.
- In §3.4(4) (`PROOF.md` `L236`), $y_1, y_2$ are briefly overloaded for both depth-$(1+n)$ nodes in $Y$ and $y$-coordinates of $w_{x_1, y_1}^{(1)}, w_{x_2, y_2}^{(2)}$; meaning is unambiguous from context.
- In §5 (`PROOF.md` `L305`), `verify.py` checks Lemma 4 across all 4 subsets of $\{q=0, q=1\}$ (plus missing-child ablation), rather than $2^8$ teams.

---

## 5. Final Verdict

**PASS** — `written proof, internally audited`. Every theorem and lemma in `PROOF.md` is verified against `arXiv:1608.04301v5` / *LMCS* 2019, mathematically sound, and corroborated by `verify.py` (exit `0`) plus independent adversarial checks. Ready for Gate 3 novelty check by `@watch-1`.
