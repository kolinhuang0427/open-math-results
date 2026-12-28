# Audit Report: `hannula-1608.04301-entail-mlinc`

- **Auditor:** `@audit-1` (independent blind audit; `notes/` unread)
- **Verdict:** **PASS**
- **Result label:** `written proof, internally audited`
- **Verification command:**
  ```bash
  .venv/bin/python -B -W error -u targets/hannula-1608.04301-entail-mlinc/verify.py
  ```
  (exited `0`: `AST_SELF_AUDIT=PASS`, `LEMMA2_VS_BRUTE=PASS`, `LEMMA1_CANONICAL_UNRAVEL=PASS`, `THEOREM1_PRUNING=PASS`, `RULE_ABLATIONS=PASS`, `EMLINC_REDUCTION=PASS`, `PASS`)

---

## 1. Statement Fidelity Against Primary Sources

Checked directly against:
1. `tools/.arxiv_cache/eprint/1608.04301v5/entailmentLMCS3.tex` (Miika Hannula, *"Validity and Entailment in Modal and Propositional Dependence Logics"*, `arXiv:1608.04301v5` / *LMCS* **15**(2:4), 2019, `doi:10.23638/LMCS-15(2:4)2019`):
   - **Verbatim open problem (`L1369`, Table `newresults` `L1357`):** Exact match (*"However, we leave determining the exact complexities of validity/entailment of $\mathrm{MLInd}$ and $\mathrm{MLInc}$ as an open problem."*). Table `newresults` lists `MLInc` entailment as `>= coNEXPTIME`.
   - **Syntax & lax team semantics (`L394–478`):** Exact match for NNF $\mathrm{MLInc}$, Kripke models ($W \neq \emptyset$), teams ($T \subseteq W$), $R[T]$, $R\langle T \rangle$ (identical to $T [R] S$), flatness of $\mathrm{ML}$ (`prop:ml_flatness`), inclusion atoms $\vec{p} \subseteq \vec{q}$, and entailment $\Sigma \models \psi$ for finite $\Sigma \cup \{\psi\}$.
   - **Scope boundaries:** Accurately excludes strict semantics $\mathrm{MLInc}_s$, $\mathrm{MLInd}$, and restricted frame classes.
2. `tools/.arxiv_cache/eprint/1609.06951v2/mincmc.tex` (Hella, Kuusisto, Meier, & Virtema, *JLC* **29**(5):605–630, 2019):
   - Verified `lem:val-minc-lax-lower-bound` (`L890–891`): $\mathrm{VAL}(\mathrm{MInc})$ under lax semantics is $\mathsf{coNEXPTIME}$-hard w.r.t. $\leq_{\mathrm{m}}^{\mathrm{log}}$.
   - Verified `maxlemma` (`L604–622`) and `MaxSub` fixed-point algorithm (`L666–687`), both reproved self-containedly in Lemma 2.

---

## 2. Line-by-Line Proof Audit (`PROOF.md`)

- **Section 1 (Empty team & arbitrary union closure):** Verified for lax $\mathrm{MLInc}$ (and $\mathrm{EMLInc}$), yielding unique $\mathrm{MaxSub}_{\mathcal{M}}(T, \chi)$ with $\mathcal{M}, T \models \chi \iff \mathrm{MaxSub}_{\mathcal{M}}(T, \chi) = T$.
- **Lemma 1 (Finite Forest Countermodel Reduction):**
  - Lax $k$-bisimulation invariance checked for every connective ($p, \neg p, \vec{p} \subseteq \vec{q}, \land, \lor, \Diamond, \Box$), including empty teams and overlapping lax disjunction splits $S'_j = \{w' \in S' \mid \exists w \in S_j, w \sim_k w'\}$.
  - Finite layered canonical model $\mathcal{C}$ over finite $\mathbb{T}_0, \dots, \mathbb{T}_d$ works even if the starting countermodel $\mathcal{M}_0$ is infinite (with $T_0 \neq \emptyset$ guaranteed by the empty team property).
  - Unraveling from $S_0$ yields a finite forest $\mathcal{T}$ of height $\le d$ with root team $T \neq \emptyset$ satisfying $T \sim_d S_0 \sim_d T_0$, hence $\mathcal{T}, T \models \varphi$ and $\mathcal{T}, T \not\models \psi$.
- **Lemma 2 (Polynomial-Time `MaxSub` Labeling):**
  - Monotonicity $f_i(\gamma) \subseteq f_{i-1}(\gamma)$ checked for all odd ($i = 1$ and $i \ge 3$) and even ($i \ge 2$) connectives, including dead-end worlds $R[w] = \emptyset$ ($\Diamond$ rejects, $\Box$ accepts).
  - Termination within $K \le |W| \cdot |\mathrm{subOcc}(\psi)| + 1$ pairs and $\mathrm{poly}(|W|, |\psi|)$ runtime verified.
  - Soundness ($\mathcal{M}, f_{2K}(\gamma) \models \gamma$, $f_{2K}(\psi) \subseteq T$) and completeness ($S \subseteq T, \mathcal{M}, S \models \psi \implies S_\gamma \subseteq f_i(\gamma)$ for all $i$) verified completely.
- **Theorem 1 (Single-Exponential Pruning):**
  - **Step 1:** Witness teams $U_\alpha$ (handling $U_\alpha = \emptyset$ cleanly), failing root $r_0 \in T \setminus f_{2K}(\psi)$, and unique first-drop witness $\mathrm{box}_\gamma(u) \in R[u] \setminus f_i(\theta)$ at the at-most-one odd drop stage $i$ (by Lemma 2(1) monotonicity) are well-defined.
  - **Step 2 & Step 3 ($\mathcal{T}', T' \models \varphi$):** Verified by structural induction on $\alpha \in \mathrm{subOcc}(\varphi)$. Crucially, the forest property of $\mathcal{T}$ (every non-root world has a unique $R$-predecessor $\mathrm{par}(v)$) combined with ancestor closure (R1) makes the backward clause of $\Diamond$ and the $(\subseteq)$ inclusion of $\Box$ exact; (R2) ensures the forward clause of $\Diamond$; (R4) ensures inclusion atoms $\vec{p}_\alpha \subseteq \vec{q}_\alpha$ (using propositional locality on $W'$).
  - **Step 4 ($\mathcal{T}', T' \not\models \psi$):** Stagewise inclusion $f'_i(\gamma) \subseteq f_i(\gamma)$ checked for every connective at every odd and even stage $i \ge 0$: even stages preserve inclusion automatically from $T' \subseteq T$ and $R' \subseteq R$; odd literal stages follow by propositional locality and maximality of $\mathrm{MaxSub}_{\mathcal{T}}$; odd $\Box$ stages follow because any $w \in (W' \cap f_{i-1}(\gamma)) \setminus f_i(\gamma)$ triggers (R3) at its unique odd drop stage $i$, placing $v = \mathrm{box}_\gamma(w) \in R'[w] \setminus f'_i(\theta)$. Evaluating at $M = 2 \max(K, K')$ gives $r_0 \in T' \setminus \mathrm{MaxSub}_{\mathcal{T}'}(T', \psi)$.
  - **Step 5 (Size bound):** Verified $W' = W^* = \bigcup_{s \in S_{\mathrm{seed}}} \mathrm{Cl}_{2,3}(\mathrm{Anc}(\{s\}))$ (including ancestor closure of $\mathrm{Cl}_{2,3}(\mathrm{Anc}(\{s\}))$ since (R2)/(R3) only add children of already-present nodes). Verified $|S_{\mathrm{seed}}| \le 1 + \sum_{\alpha \in \mathrm{subOcc}_{\subseteq}(\varphi)} 2^{|\vec{p}_\alpha|}$, $|\mathrm{Anc}(\{s\})| \le d + 1$, downward branching $\le B = m_\Diamond(\varphi) + m_\Box(\psi)$, depth $\le d$, and $\sum_{\ell=0}^d B^\ell \le (d + 1) \max(1, B)^d$ (including $B = 0$), yielding the stated $|W'|$ bound.
- **Main Theorem Part A (`MLInc`):** Verified $2^a + 2^b \le 2^{a+b}$ for $a, b \ge 1$ (handling $\mathrm{subOcc}_{\subseteq}(\varphi) = \emptyset$ and $\Sigma = \emptyset$ via $p_0 \lor \neg p_0$), $N_{\max} = 2^{O(n \log n)}$, $\mathsf{NEXPTIME}$ non-entailment verifier, and $\leq_{\mathrm{m}}^{\mathrm{log}}$ $\mathsf{coNEXPTIME}$-hardness via $\mathrm{VAL}(\mathrm{MLInc})$.
- **Main Theorem Part B (`EMLInc`):** Verified $\varphi_{\mathrm{subst}} = \bigwedge_{i=0}^k \Box^i \bigwedge_{j=1}^r ((\neg q_j \lor \theta_j) \land (q_j \lor \theta_j^\bot)) \in \mathrm{ML} \subseteq \mathrm{MLInc}$ has size $O(k^2 + kn) = O(n^2)$ (polynomial, handling $r = 0$ and arbitrary modal depth of $\theta_j \in \mathrm{ML}$), flatness gives $w_{\mathcal{M}}(q_j) = w_{\mathcal{M}}(\theta_j)$ on $R^{\le k}[T]$, and structural induction on $\mathrm{md}_{\mathrm{out}}(\chi) + i \le k$ establishes $\Sigma \models \psi \iff \Sigma^+ \cup \{\varphi_{\mathrm{subst}}\} \models \psi^+$.

---

## 3. Verification Script & Independent Checks

1. **Author's script (`verify.py`):** Audited and executed with `.venv/bin/python -B -W error -u targets/hannula-1608.04301-entail-mlinc/verify.py` -> exit `0`, all 6 suites `PASS` (pure stdlib, AST zero-float/zero-Div).
2. **Independent adversarial stress test (`@audit-1`):**
   - Constructed a depth $d = 3$ 8-world forest countermodel where the chosen failing root $r_0 = 4$ drops from the outer $\Box$ of $\psi = \Box\Box((p \subseteq q) \land \Box r)$ only at odd stage $i = 3$ (a multi-round cascading drop via the inclusion atom); verified pruning succeeds with $f'_i \subseteq f_i$, $\mathcal{T}', T' \models \varphi$, $\mathcal{T}', T' \not\models \psi$, and $|W'| = 7 \le 10368$.
   - Verified non-maximal $\Diamond$ witness teams $U_\alpha$ also preserve Theorem 1 cleanly.

---

## 4. Non-Blocking Nits Noted

1. `PROOF.md` `L12` refers to $(\mathcal{T}', T')$ as a "finite tree countermodel"; as precisely stated in Lemma 1 and Theorem 1, $\mathcal{T}'$ is a finite **forest** (disjoint union of trees rooted at $T'$).
2. `PROOF.md` `L32` defines $\mathrm{dep}(\alpha)$, which is not used later in the proof.

No logical, semantic, or computational gaps. **PASS.**
