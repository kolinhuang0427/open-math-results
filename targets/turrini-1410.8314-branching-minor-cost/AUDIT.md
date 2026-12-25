# Adversarial Blind Audit — `turrini-1410.8314-branching-minor-cost`

- **Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and the 58-page published *LMCS* VoR PDF `https://lmcs.episciences.org/1050/pdf`)
- **Target:** `targets/turrini-1410.8314-branching-minor-cost/`
- **Primary Source:** Andrea Turrini and Holger Hermanns, *"Cost Preserving Bisimulations for Probabilistic Automata"*, *LMCS* **10**(4:11):1–58 (2014), `doi:10.2168/LMCS-10(4:11)2014`, `CC-BY-ND 2.0`.
- **Claimed Verdict:** `FALSE` — transitivity fails for branching minor-cost probabilistic bisimilarity (§8 Discussion conjecture, VoR p. 34), and the same counterexample refutes Proposition 6.9 / Result A.11 (VoR pp. 23, 47–48) under Definition 6.6.
- **Audit Verdict (Pass 2):** **`PASS`** — All three Pass-1 `COUNTEREXAMPLE.md` fixes cleanly resolved (`git diff` verified); `TARGET.md` and `verify.py` untouched and re-verified exit `0`.

---

## 1. Primary-Source Verification

Downloaded and inspected the published 58-page *LMCS* VoR PDF (`https://lmcs.episciences.org/1050/pdf`):

- **Verbatim Conjecture (§8 Discussion, VoR p. 34):**
  > *"Another avenue that is worth exploring is to consider branching instead of weak bisimulation [28], not only because our notion of border states fits particularly well to that setting [12]. We conjecture that requiring the underlying weak bisimulations to be branching is enough to achieve the corresponding transitivity and compositional properties, as well as polynomial decision algorithms."*
  Exact word-for-word match with `TARGET.md` and `COUNTEREXAMPLE.md`.
- **Definitions & Theorem Verified Verbatim:**
  - **§2 (VoR p. 4):** Composition $R_1 \circ R_2$ of equivalence relations $R_1$ on $X \cup Y$ and $R_2$ on $Y \cup Z$ is explicitly defined as the symmetric-transitive closure. Lifting $\mathcal{L}(R)$ satisfies $x \mathrel{R} y \iff \delta_x \mathrel{\mathcal{L}(R)} \delta_y$.
  - **Definition 3.1 (VoR p. 4) & Definition 3.2 (VoR p. 5):** PAs allow multiple transitions per $(s, a)$; MDPs require a functional transition relation $P : S \times \Sigma \to \mathrm{Disc}(S)$. Below Definition 3.2 on **VoR p. 5**: finite $S, D$ and every state reachable from $\bar{s}$.
  - **Definition 3.7 (VoR pp. 8–9), Definition 4.1 (VoR p. 13), Definition 4.5 (VoR p. 14):** Weak combined transitions, CPAs with $c : D \to \mathbb{R}^{\ge 0}$, and ray-sum cost $c^\sigma(s \stackrel{a}{\Longrightarrow}_C \mu)$.
  - **Definition 6.5 & Definition 6.6 (VoR p. 22):** Border states $\mathcal{B}(W)$ and minor cost weak probabilistic bisimulation $(W, C)$.
  - **Proposition 6.9 (VoR p. 23) & Result A.11 (VoR pp. 47–48):** Confirmed the exact invalid line on VoR p. 48 claiming that splitting $s_2 \stackrel{a}{\Longrightarrow}_C \rho_2$ as $s_2 \stackrel{\tau}{\Longrightarrow}_C \gamma_2 \xrightarrow{a}_C \rho_2$ with $\mathrm{Supp}(\gamma_2) \subseteq \mathcal{B}(W_{32}) \cap S_2$ implies existence of $\gamma_1 \in \mathrm{Disc}(\mathcal{B}(W_{21}) \cap S_1)$ with $s_1 \stackrel{\tau}{\Longrightarrow}_C \gamma_1$, $\gamma_2 \mathrel{\mathcal{L}(C_{21})} \gamma_1$, and $c_1(s_1 \stackrel{\tau}{\Longrightarrow}_C \gamma_1) \le c_2(s_2 \stackrel{\tau}{\Longrightarrow}_C \gamma_2)$. On our counterexample, $s_2 \xrightarrow{\tau, 1} t_2 \xrightarrow{\tau, 2} b_2$ does not attain the minimum border-reaching cost from $t_2$ ($1$ to $q_2 < 2$ to $b_2$), and the unique $\tau$-path in $A_1$ from $r_1$ to $b_2$'s unique $C_{21}$-partner $p_1$ has cost $12 > 3$.

---

## 2. Pass-2 Diff & Full Counterexample Audit

### Pass-1 Issues — ALL RESOLVED
1. **`COUNTEREXAMPLE.md` line 15:** Removed false claim that $(A_1, c_1), (A_2, c_2)$ with $H = \{\tau\}$ are MDPs; now states `(so they are simultaneously valid CPAs and labelled transition systems; moreover, relabeling the internal transitions with two hidden actions H = {tau_1, tau_2} yields functional transition relations, hence valid MDPs under Definition 3.2 as well)` (independently verified).
2. **`COUNTEREXAMPLE.md` line 161:** Deleted the inaccurate clause criticizing $W_{31} = W_{32} \circ W_{21}$ (which VoR p. 4 already defines as the equivalence closure), preserving the accurate observation on VoR p. 48's erroneous $t'_3 \mathrel{W_{31}} t_3 \Rightarrow t'_3 \mathrel{W_{32}} t_3$ claim.
3. **`COUNTEREXAMPLE.md` line 22:** Updated PA reachability convention citation from `VoR p. 7` to `VoR p. 5`.

### Core Counterexample & Computational Verification — VERIFIED AIRTIGHT
- **$(A_1, c_1), (A_2, c_2), (A_3, c_3)$:** Valid finite acyclic reachable CPAs with positive integer costs and Dirac distributions.
- **$(A_1, c_1) \lessapprox_p (A_2, c_2)$ & $(A_2, c_2) \lessapprox_p (A_3, c_3)$:** Verified under both literal $\exists$-minimizer and stronger $\forall$-minimizer readings of Definition 6.6 (every clause-(1) challenger transition has a **unique** minimizer $\rho$), with strict branching probabilistic bisimulations $W_{21}, W_{32}$ and strictly branching defending transitions.
- **$(A_1, c_1) \not\lessapprox_p (A_3, c_3)$:** Verified both analytically (unique $b$-enabling state $x_1 \in S_1$, unique transition per $(u, \alpha, v)$ in $A_1$ making $c_1^\sigma(\varphi_i) \in \{11, 13, 21\}$ scheduler-independent, so every randomized scheduler has cost $\ge 11 > 4$) and by exhaustive enumeration over all $B_9 = 21{,}147$ equivalence relations on $S_1 \uplus S_3$.
- **Target `verify.py` (re-run in Pass 2):** `.venv/bin/python -B -W error -u targets/turrini-1410.8314-branching-minor-cost/verify.py` exited `0`:
  ```
  PASS A1<=A2(bisim=92,steps=6,b1=['p1', 's1', 'x1'],b2=['b2', 'q2', 'x2']) A2<=A3(bisim=34,steps=2,b3=['s3', 'x3']) t2_outs=[('q2', 1), ('b2', 2)] A1_a_costs=[11, 13, 21] A3_a_cost=4 A11_gap=(r1->p1:12>s2->b2:3)
  ```
  AST clean: 369 lines, zero `float`, zero `complex`, zero `/`, zero `//`.
- **Independent zero-shared-code verifier (`/tmp/audit4_turrini_independent.py`):** Exited `0` (verified AST purity, both literal & $\forall$-minimizer Definition 6.6 + strict branching, exhaustive all $B_9 = 21{,}147$ partitions of $S_1 \uplus S_3$, and the $H = \{\tau_1, \tau_2\}$ MDP relabeling).

---

## Verdict

**`PASS`** — All Pass-1 issues resolved cleanly; counterexample refuting both the Section 8 branching minor-cost transitivity conjecture and Proposition 6.9 / Result A.11 is complete, exact, and airtight.
