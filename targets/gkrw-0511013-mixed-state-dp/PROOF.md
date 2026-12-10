# Complete Resolution of the Mixed-State Direct Product Problem for Bounded-Error Quantum State Identification (Gavinsky–Kempe–Regev–de Wolf 2005)

## 1. Origin, Problem Statement, and Main Results

### 1.1 Primary Source and Exact Open Problem

In Dmitry Gavinsky, Julia Kempe, Oded Regev, and Ronald de Wolf, *"Bounded-Error Quantum State Identification and Exponential Separations in Communication Complexity"*, `arXiv:quant-ph/0511013` (2 Nov 2005), *Proc. 38th Annual ACM Symposium on Theory of Computing (STOC 2006)*, pp. 594–603 (`DOI:10.1145/1132516.1132602`), and *SIAM Journal on Computing*, **39**(1):1–24, 2009 (`DOI:10.1137/060665798`), the authors introduce the **bounded-error quantum state identification** quantity $D_\varepsilon(\alpha_0, \alpha_1)$ and prove a two-register direct product theorem when at least one side consists of pure states (`main.tex`, §1.1, Eq. (1) / `\eqref{eq:main_stat}`, L174–180):

> "More precisely, we show
> $$D_{\varepsilon/2}(\alpha_0 \otimes \beta_0, \alpha_0 \otimes \beta_1, \alpha_1 \otimes \beta_0, \alpha_1 \otimes \beta_1) \leq O\!\left(D_\varepsilon(\alpha_0, \alpha_1) \cdot D_\varepsilon(\beta_0, \beta_1)\right).$$
> Notice that because of the $\varepsilon/2$ on the left hand side, this bound is slightly weaker than what we have promised; as we indicate in Section 3.1, this modification is (somewhat surprisingly) necessary."

In §6 (*Conclusion and future work*, `main.tex` L1087–1093), they state their first open problem:

> "We identify some interesting problems left open by our work. First, for the bounded-error quantum state identification problem, prove the direct product theorem $p \leq O(ab)$ in the general case where both sides have mixed states instead of one side pure and one side mixed. That result would lift, for instance, our quantum communication lower bound for the problem $P_1$ to the optimal $\Omega(\sqrt{n})$."

### 1.2 Summary of Main Results (Sharp Dichotomy at $\varepsilon' = \varepsilon^2$)

We completely and unconditionally settle this 21-year-old problem by establishing a **sharp threshold at $\varepsilon' = \varepsilon^2$** for arbitrary mixed states in all finite dimensions, together with the optimal $\Omega(\sqrt{n})$ quantum simultaneous-message-passing (SMP) communication lower bound for $P_1$:

- **Theorem 1 (Disproof for every $\varepsilon' > \varepsilon^2$, §3):** For **every** $\varepsilon \in (0, 1/2)$ and **every** $\varepsilon' \in (\varepsilon^2, 1/2)$ — in particular, for GKRW's conjectured $\varepsilon' = \varepsilon/2$ (since $\varepsilon^2 < \varepsilon/2$ for all $\varepsilon \in (0, 1/2)$), and for every linear schedule $\varepsilon' = c\varepsilon$ ($c > 0$) whenever $\varepsilon \in (0, \min(c, 1/2, \frac{1}{2c}))$ — there exists an explicit 1-parameter family of $3 \times 3$ real symmetric rank-2 mixed density matrices $(\alpha_0(\delta), \alpha_1(\delta))$ (with $\beta_0 = \alpha_0$, $\beta_1 = \alpha_1$) such that as $\delta \to 0^+$,
  $$D_\varepsilon(\alpha_0, \alpha_1) = D_\varepsilon(\beta_0, \beta_1) = O_{\varepsilon,\varepsilon'}(\delta^2), \qquad D_{\varepsilon'}(\alpha_0\otimes\beta_0, \alpha_0\otimes\beta_1, \alpha_1\otimes\beta_0, \alpha_1\otimes\beta_1) = \Omega_{\varepsilon,\varepsilon'}(\delta^2),$$
  and consequently
  $$\frac{D_{\varepsilon'}(\alpha_0\otimes\beta_0, \alpha_0\otimes\beta_1, \alpha_1\otimes\beta_0, \alpha_1\otimes\beta_1)}{D_\varepsilon(\alpha_0, \alpha_1)\cdot D_\varepsilon(\beta_0, \beta_1)} \;=\; \Omega_{\varepsilon,\varepsilon'}\!\left(\frac{1}{\delta^2}\right) \;\longrightarrow\; +\infty.$$
  Thus the pure-state hypothesis in GKRW Theorem 1 cannot be dropped at $\varepsilon' = \varepsilon/2$, nor at any linear error schedule $\varepsilon' = c\varepsilon$.

- **Theorem 2 (Matching Sharp Positive Theorem at $\varepsilon' = \varepsilon^2$, §4):** For all finite dimensions $d_A, d_B \ge 1$, all mixed density matrices $\alpha_0, \alpha_1 \in \mathcal{D}(\mathbb{C}^{d_A})$ and $\beta_0, \beta_1 \in \mathcal{D}(\mathbb{C}^{d_B})$, and all $\varepsilon \in [0, 1/2)$,
  $$D_{\varepsilon^2}(\alpha_0\otimes\beta_0, \alpha_0\otimes\beta_1, \alpha_1\otimes\beta_0, \alpha_1\otimes\beta_1) \;\le\; 4\, D_\varepsilon(\alpha_0, \alpha_1) \cdot D_\varepsilon(\beta_0, \beta_1).$$
  At $\varepsilon = 0$, the proof sharpens the constant to $1$: $D_0(\alpha_0\otimes\beta_0, \dots) \le D_0(\alpha_0, \alpha_1) D_0(\beta_0, \beta_1)$.

- **Corollary 3 (Optimal $\Omega(\sqrt{n})$ Quantum SMP Lower Bound for $P_1$, §5):** Although GKRW's $\varepsilon/2$ mixed-state bound is false, Theorem 2 at $\varepsilon' = \varepsilon^2$ is strong enough to realize GKRW's intended communication complexity application: for every constant error $\varepsilon_0 \in [0, 1/4)$ (covering GKRW's entire regime $\varepsilon_0 < 1/8$), every quantum SMP protocol without shared randomness or entanglement solving $P_1$ with worst-case error at most $\varepsilon_0$ requires $\Omega_{\varepsilon_0}(\sqrt{n})$ qubits of communication (explicitly, $q \ge \frac{1 - H(\sqrt{2\varepsilon_0})}{4}\sqrt{n}$ per party for $\varepsilon_0 \in (0, 1/8)$, and $q \ge \sqrt{n/2}$ for $\varepsilon_0 = 0$), which for every constant $\varepsilon_0 \in (0, 1/4)$ matches the $O_{\varepsilon_0}(\sqrt{n})$ classical private-coin upper bound (`main.tex` §4.3, L857–864) to give $Q_{\varepsilon_0}^{\parallel}(P_1) = \Theta(\sqrt{n})$.

---

## 2. Formal Definitions, Primal/Dual SDPs, and Basic Properties

Let $\mathcal{H}$ be a finite-dimensional complex Hilbert space. We write $M \succeq 0$ ($M \succ 0$) to mean $M$ is Hermitian positive semidefinite (positive definite), $M \succeq N$ to mean $M - N \succeq 0$, and $\mathcal{D}(\mathcal{H}) = \{\rho : \rho \succeq 0,\; \operatorname{Tr}[\rho] = 1\}$ for the set of density matrices on $\mathcal{H}$. Throughout, $\alpha_0, \alpha_1 \in \mathcal{D}(\mathcal{H}_A)$ with $\alpha := \frac{1}{2}(\alpha_0 + \alpha_1)$, and $\beta_0, \beta_1 \in \mathcal{D}(\mathcal{H}_B)$ with $\beta := \frac{1}{2}(\beta_0 + \beta_1)$, so $\alpha \otimes \beta = \frac{1}{4}\sum_{x,y\in\{0,1\}} \alpha_x \otimes \beta_y$.

### 2.1 Predictors and Primal SDPs

Following GKRW §1.1 (L137–146) and §3.2 (`main.tex` L489–520), for random variables $A$ and $B$ (with the range of $B$ including the "don't know" symbol $\dono$), $B$ is an **$(a, \varepsilon)$-predictor** for $A$ if $\Pr[B \neq \dono] \ge a$ and $\Pr[A = B \mid B \neq \dono] \ge 1 - \varepsilon$.

For $\varepsilon \in [0, 1/2)$, $a = D_\varepsilon(\alpha_0, \alpha_1)$ is the optimal value of the single-register primal SDP (`eq:primalsingle`, `main.tex` L492–499):
$$\begin{aligned}
\text{maximize} \quad & \operatorname{Tr}\big[(E_0 + E_1)\alpha\big] \\
\text{subject to} \quad & E_0 \succeq 0, \quad E_1 \succeq 0, \quad E_0 + E_1 \preceq I_A, \\
& \tfrac{1}{2}\operatorname{Tr}[E_0 \alpha_1] + \tfrac{1}{2}\operatorname{Tr}[E_1 \alpha_0] \;\le\; \varepsilon\,\operatorname{Tr}\big[(E_0 + E_1)\alpha\big].
\end{aligned} \tag{P1}$$
The POVM element $E_\dono := I_A - E_0 - E_1 \succeq 0$ completes the 3-outcome measurement. Analogously, $b = D_\varepsilon(\beta_0, \beta_1)$ is defined by (P1) for $(\beta_0, \beta_1)$.

For $\varepsilon' \in [0, 1/2)$, $p = D_{\varepsilon'}(\alpha_0\otimes\beta_0, \alpha_0\otimes\beta_1, \alpha_1\otimes\beta_0, \alpha_1\otimes\beta_1)$ is the optimal value of the two-register primal SDP (`main.tex` L506–517, with error parameter $\varepsilon'$):
$$\begin{aligned}
\text{maximize} \quad & \operatorname{Tr}\!\left[\Big(\sum_{x,y \in \{0,1\}} E_{xy}\Big)(\alpha \otimes \beta)\right] \\
\text{subject to} \quad & E_{xy} \succeq 0 \;\; (\forall\, x, y \in \{0, 1\}), \qquad \sum_{x,y \in \{0,1\}} E_{xy} \preceq I_A \otimes I_B, \\
& \frac{1}{4}\sum_{x,y \in \{0,1\}} \operatorname{Tr}\!\left[\Big(\sum_{(u,v)\neq (x,y)} E_{uv}\Big)(\alpha_x \otimes \beta_y)\right] \;\le\; \varepsilon'\,\operatorname{Tr}\!\left[\Big(\sum_{x,y \in \{0,1\}} E_{xy}\Big)(\alpha \otimes \beta)\right].
\end{aligned} \tag{P2}$$
Note that since $E_0 = E_1 = 0$ is feasible in (P1) and $E_{xy} = 0$ is feasible in (P2), and $\sum E_{xy} \preceq I$ implies objective $\le \operatorname{Tr}[\alpha \otimes \beta] = 1$, both primal SDPs are feasible with compact feasible sets and optimal values in $[0, 1]$.

### 2.2 Dual SDPs, Weak Duality, and Strong Duality

The single-register dual SDP (`eq:dualsingle`, `main.tex` L551–558) for $(\alpha_0, \alpha_1)$ at error $\varepsilon \in [0, 1/2)$ is:
$$\begin{aligned}
\text{minimize} \quad & \operatorname{Tr}[X_a] \\
\text{subject to} \quad & X_a \succeq 0, \quad z_a \ge 0, \\
& X_a \succeq \tfrac{1}{2}\big((1 + \varepsilon z_a)\alpha_0 + (1 - (1-\varepsilon)z_a)\alpha_1\big) =: A_0(z_a), \\
& X_a \succeq \tfrac{1}{2}\big((1 + \varepsilon z_a)\alpha_1 + (1 - (1-\varepsilon)z_a)\alpha_0\big) =: A_1(z_a).
\end{aligned} \tag{D1}$$

The two-register dual SDP (`eq:dualdouble`, `main.tex` L563–576, written for general $\varepsilon' \in [0, 1/2)$) is:
$$\begin{aligned}
\text{minimize} \quad & \operatorname{Tr}[X] \\
\text{subject to} \quad & X \succeq 0, \quad z \ge 0, \\
& X \succeq X'_{xy}(z) \qquad \forall\, x, y \in \{0, 1\},
\end{aligned} \tag{D2}$$
where, writing $S_{\alpha\beta} := (\alpha_0 + \alpha_1) \otimes (\beta_0 + \beta_1) = 4(\alpha \otimes \beta)$,
$$X'_{xy}(z) \;:=\; \frac{1}{4}\Big((1 + \varepsilon' z)\,(\alpha_x \otimes \beta_y) + \big(1 - (1-\varepsilon')z\big)\,\big(S_{\alpha\beta} - \alpha_x \otimes \beta_y\big)\Big).$$
(Expanding $S_{\alpha\beta} - \alpha_0\otimes\beta_0 = \alpha_1\otimes\beta_0 + (\alpha_0+\alpha_1)\otimes\beta_1$ recovers `main.tex` L567–574 identically.)

**Lemma 2.1 (Weak and Strong Duality).**
1. *(Weak duality for (P1)/(D1))* For any feasible $(E_0, E_1)$ of (P1) and any feasible $(X_a, z_a)$ of (D1), $\operatorname{Tr}[(E_0 + E_1)\alpha] \le \operatorname{Tr}[X_a]$.
2. *(Strong duality for (P1)/(D1))* The infimum of $\operatorname{Tr}[X_a]$ over feasible solutions of (D1) equals $a = D_\varepsilon(\alpha_0, \alpha_1)$.
3. *(Weak duality for (P2)/(D2))* For any feasible $\{E_{xy}\}$ of (P2) and any feasible $(X, z)$ of (D2), $\operatorname{Tr}[(\sum_{x,y} E_{xy})(\alpha\otimes\beta)] \le \operatorname{Tr}[X]$.

*Proof.*
1. Observe that for $x \in \{0, 1\}$,
   $$A_x(z_a) = \alpha + \frac{z_a}{2}\big(\varepsilon(\alpha_0 + \alpha_1) - \alpha_{1-x}\big) = \alpha + z_a\Big(\varepsilon\alpha - \frac{1}{2}\alpha_{1-x}\Big).$$
   Since $z_a \ge 0$, the primal error constraint of (P1) gives $z_a\big(\varepsilon\operatorname{Tr}[(E_0+E_1)\alpha] - \frac{1}{2}\operatorname{Tr}[E_0\alpha_1 + E_1\alpha_0]\big) \ge 0$. Adding this nonnegative quantity to $\operatorname{Tr}[(E_0+E_1)\alpha]$ and using $E_0, E_1 \succeq 0$, $A_x(z_a) \preceq X_a$, $E_0 + E_1 \preceq I_A$, and $X_a \succeq 0$:
   $$\operatorname{Tr}[(E_0+E_1)\alpha] \;\le\; \operatorname{Tr}[E_0 A_0(z_a)] + \operatorname{Tr}[E_1 A_1(z_a)] \;\le\; \operatorname{Tr}[(E_0+E_1)X_a] \;\le\; \operatorname{Tr}[X_a].$$
2. As observed in GKRW (`main.tex` L559–560), (D1) is **strictly feasible** (Slater's condition): take $z_a = 1/2 > 0$ and $X_a = 2 I_A \succ 0$. Since $\alpha_0, \alpha_1 \preceq I_A$ and $\varepsilon \in [0, 1/2)$,
   $$A_x(1/2) = \frac{1 + \varepsilon/2}{2}\alpha_x + \frac{1 + \varepsilon}{4}\alpha_{1-x} \;\preceq\; \left(\frac{1 + \varepsilon/2}{2} + \frac{1+\varepsilon}{4}\right)I_A = \frac{3 + 2\varepsilon}{4} I_A \;\prec\; I_A \;\prec\; 2 I_A.$$
   Since (P1) is feasible (with $E_0 = E_1 = 0$) and has finite optimal value $a \in [0, 1]$, conic strong duality for finite-dimensional semidefinite programs implies $\inf_{(X_a, z_a)\text{ feas.}} \operatorname{Tr}[X_a] = a$.
3. Grouping the sum in the error constraint of (P2) by $E_{xy}$, the coefficient of $E_{xy}$ is $\frac{1}{4}\sum_{(u,v)\neq(x,y)} \alpha_u\otimes\beta_v = \frac{1}{4}(S_{\alpha\beta} - \alpha_x\otimes\beta_y) = \alpha\otimes\beta - \frac{1}{4}\alpha_x\otimes\beta_y$. Hence
   $$X'_{xy}(z) = \alpha\otimes\beta + z\Big(\varepsilon'(\alpha\otimes\beta) - \frac{1}{4}(S_{\alpha\beta} - \alpha_x\otimes\beta_y)\Big).$$
   Multiplying the primal error inequality by $z \ge 0$ and using $E_{xy} \succeq 0$, $X'_{xy}(z) \preceq X$, $\sum_{x,y} E_{xy} \preceq I_A \otimes I_B$, and $X \succeq 0$:
   $$\operatorname{Tr}\!\left[\Big(\sum_{x,y} E_{xy}\Big)(\alpha\otimes\beta)\right] \;\le\; \sum_{x,y} \operatorname{Tr}\big[E_{xy} X'_{xy}(z)\big] \;\le\; \operatorname{Tr}\!\left[\Big(\sum_{x,y} E_{xy}\Big) X\right] \;\le\; \operatorname{Tr}[X]. \qquad \square$$

### 2.3 Marginal Monotonicity

**Lemma 2.2 (Marginal Monotonicity).** For all $\alpha_0, \alpha_1 \in \mathcal{D}(\mathcal{H}_A)$, $\beta_0, \beta_1 \in \mathcal{D}(\mathcal{H}_B)$, and $0 \le \varepsilon' \le \varepsilon < 1/2$,
$$D_{\varepsilon'}(\alpha_0\otimes\beta_0, \alpha_0\otimes\beta_1, \alpha_1\otimes\beta_0, \alpha_1\otimes\beta_1) \;\le\; \min\big(D_\varepsilon(\alpha_0, \alpha_1),\; D_\varepsilon(\beta_0, \beta_1)\big).$$

*Proof.* Let $\{E_{xy}\}_{x,y\in\{0,1\}}$ be any feasible solution to (P2) at error $\varepsilon'$. Define operators on $\mathcal{H}_A$ by taking the partial trace over $\mathcal{H}_B$:
$$\widetilde{E}_0 := \operatorname{Tr}_B\!\big[(I_A \otimes \beta)(E_{00} + E_{01})\big], \qquad \widetilde{E}_1 := \operatorname{Tr}_B\!\big[(I_A \otimes \beta)(E_{10} + E_{11})\big].$$
Because $E_{xy} \succeq 0$ and $\beta \succeq 0$, for any $|\phi\rangle \in \mathcal{H}_A$,
$$\langle \phi|\widetilde{E}_x|\phi\rangle = \operatorname{Tr}\!\big[(\ketbra{\phi}{\phi}\otimes \beta)(E_{x0} + E_{x1})\big] \ge 0,$$
so $\widetilde{E}_0, \widetilde{E}_1 \succeq 0$. Moreover, since $\sum_{x,y} E_{xy} \preceq I_A \otimes I_B$ and $\operatorname{Tr}[\beta] = 1$,
$$\langle \phi|(\widetilde{E}_0 + \widetilde{E}_1)|\phi\rangle = \operatorname{Tr}\!\Big[(\ketbra{\phi}{\phi}\otimes\beta)\sum_{x,y} E_{xy}\Big] \le \operatorname{Tr}[\ketbra{\phi}{\phi}\otimes\beta] = \langle\phi|\phi\rangle,$$
so $\widetilde{E}_0 + \widetilde{E}_1 \preceq I_A$. The objective value is preserved identically:
$$\operatorname{Tr}\big[(\widetilde{E}_0 + \widetilde{E}_1)\alpha\big] = \operatorname{Tr}\!\left[\Big(\sum_{x,y} E_{xy}\Big)(\alpha\otimes\beta)\right].$$
For the error term, expanding $\beta = \frac{1}{2}(\beta_0 + \beta_1)$ gives
$$\begin{aligned}
\tfrac{1}{2}\operatorname{Tr}[\widetilde{E}_0\alpha_1] + \tfrac{1}{2}\operatorname{Tr}[\widetilde{E}_1\alpha_0]
&= \tfrac{1}{4}\operatorname{Tr}\big[(E_{00}+E_{01})(\alpha_1\otimes\beta_0 + \alpha_1\otimes\beta_1) + (E_{10}+E_{11})(\alpha_0\otimes\beta_0 + \alpha_0\otimes\beta_1)\big] \\
&\le \tfrac{1}{4}\operatorname{Tr}\big[(E_{01}+E_{10}+E_{11})(\alpha_0\otimes\beta_0) + (E_{00}+E_{10}+E_{11})(\alpha_0\otimes\beta_1) \\
&\qquad\quad + (E_{00}+E_{01}+E_{11})(\alpha_1\otimes\beta_0) + (E_{00}+E_{01}+E_{10})(\alpha_1\otimes\beta_1)\big] \\
&\le \varepsilon'\,\operatorname{Tr}\!\left[\Big(\sum_{x,y} E_{xy}\Big)(\alpha\otimes\beta)\right] \;\le\; \varepsilon\,\operatorname{Tr}\big[(\widetilde{E}_0 + \widetilde{E}_1)\alpha\big],
\end{aligned}$$
where the first inequality drops four nonnegative terms $\frac{1}{4}\operatorname{Tr}[E_{01}(\alpha_0\otimes\beta_0) + E_{00}(\alpha_0\otimes\beta_1) + E_{11}(\alpha_1\otimes\beta_0) + E_{10}(\alpha_1\otimes\beta_1)] \ge 0$, and the last inequality uses $\varepsilon' \le \varepsilon$ and $\operatorname{Tr}[(\widetilde{E}_0+\widetilde{E}_1)\alpha] \ge 0$. Hence $(\widetilde{E}_0, \widetilde{E}_1)$ is feasible for (P1) at error $\varepsilon$, proving $D_{\varepsilon'}(\alpha\otimes\beta) \le D_\varepsilon(\alpha_0, \alpha_1)$. Swapping the roles of $A$ and $B$ yields $D_{\varepsilon'}(\alpha\otimes\beta) \le D_\varepsilon(\beta_0, \beta_1)$. $\square$

---

## 3. Part I: Disproof of GKRW's Mixed-State Conjecture for All $\varepsilon' \in (\varepsilon^2, 1/2)$

**Theorem 1 (Sharp Refutation for $\varepsilon' > \varepsilon^2$).** *Let $\varepsilon \in (0, 1/2)$ and $\varepsilon' \in (\varepsilon^2, 1/2)$ be arbitrary. Then there exist constants $t_0 > 1$, $p_0 \in (0, 1/2)$, $C_1, C_2, \delta_0 > 0$ depending only on $(\varepsilon, \varepsilon')$, and an explicit family of $3 \times 3$ real symmetric rank-2 density matrices $\alpha_0(\delta), \alpha_1(\delta) \in \mathcal{D}(\mathbb{C}^3)$ for $\delta \in (0, \delta_0)$, such that setting $\beta_0 = \alpha_0(\delta)$ and $\beta_1 = \alpha_1(\delta)$ gives:*
1. $0 < a = b = D_\varepsilon(\alpha_0(\delta), \alpha_1(\delta)) \le C_1\,\delta^2$,
2. $p = D_{\varepsilon'}(\alpha_0(\delta)\otimes\beta_0(\delta), \alpha_0(\delta)\otimes\beta_1(\delta), \alpha_1(\delta)\otimes\beta_0(\delta), \alpha_1(\delta)\otimes\beta_1(\delta)) \ge C_2\,\delta^2$,
3. *and consequently*
   $$\frac{p}{a \cdot b} \;\ge\; \frac{C_2}{C_1^2}\,\delta^{-2} \;\longrightarrow\; +\infty \qquad \text{as } \delta \to 0^+.$$
*In particular, for every $\varepsilon \in (0, 1/2)$, the conjectured bound $D_{\varepsilon/2}(\alpha\otimes\beta) \le O(D_\varepsilon(\alpha) D_\varepsilon(\beta))$ is false (since $\varepsilon^2 < \varepsilon/2$), and for every constant $c > 0$, $D_{c\varepsilon}(\alpha\otimes\beta) \le O(D_\varepsilon(\alpha) D_\varepsilon(\beta))$ fails for every $\varepsilon \in (0, \min(c, 1/2, \frac{1}{2c}))$.*

*Proof.*

### Step 3.1: Parameter Selection

Let $t_{\max} := \frac{1-\varepsilon}{\varepsilon} = \frac{1}{\varepsilon} - 1$. Since $\varepsilon \in (0, 1/2)$ and $\varepsilon^2 < \varepsilon' < 1/2$:
- $1 < \frac{1}{\varepsilon} - 1 = t_{\max}$, and
- $\frac{1}{\sqrt{\varepsilon'}} - 1 < \frac{1}{\varepsilon} - 1 = t_{\max}$.

Thus the open interval $\big(\max(1, \frac{1}{\sqrt{\varepsilon'}} - 1),\; t_{\max}\big)$ is nonempty. Fix any $t_0$ in this interval (for definiteness, $t_0 := \frac{1}{2}\big(\max(1, \frac{1}{\sqrt{\varepsilon'}} - 1) + t_{\max}\big)$, or any rational number in the interval). Then
$$t_0 > 1, \qquad t_0 < t_{\max}, \qquad \frac{1}{(t_0 + 1)^2} < \varepsilon'. \tag{3.1}$$
Define the auxiliary constants:
$$t := \frac{t_0 + t_{\max}}{2} \in (t_0, t_{\max}), \qquad r := \frac{t}{t_0} > 1, \qquad u := 1 - \varepsilon(1 + t), \qquad p_0 := \frac{t - 1}{2t}, \qquad c := \frac{t_0 + 1}{t_0 + 2}.$$
Let us check every positivity and range condition on these constants:
- Since $t < t_{\max} = \frac{1-\varepsilon}{\varepsilon}$, we have $\varepsilon(1 + t) < 1$, so $u \in (0, 1)$.
- Since $t > t_0 > 1$, we have $p_0 = \frac{t - 1}{2t} \in (0, 1/2)$, and hence $0 < \frac{p_0}{t_0} < p_0 < \frac{1}{2} < 1$.
- Since $t_0 > 1$, we have $c = \frac{t_0+1}{t_0+2} \in (2/3, 1)$.
- Moreover, two key scalar inequalities hold for the $|2\rangle$-coordinate:
  $$(1 - p_0) - t\!\left(1 - \frac{p_0}{t_0}\right) \;<\; 0 \tag{3.2}$$
  (because $1 - p_0 < 1 - \frac{p_0}{t_0}$ and $t > 1$), and
  $$\left(1 - \frac{p_0}{t_0}\right) - t(1 - p_0) \;<\; 0 \tag{3.3}$$
  (because $t(1 - p_0) = t - \frac{t - 1}{2} = \frac{t + 1}{2} > 1 > 1 - \frac{p_0}{t_0}$).

### Step 3.2: Explicit $3 \times 3$ Mixed Density Matrices

Let $\{|0\rangle, |1\rangle, |2\rangle\}$ be the standard orthonormal basis of $\mathbb{C}^3$. For any $\delta \in (0, 1)$, set $\gamma := \sqrt{1 - \delta^2} \in (0, 1)$ and the unit vector $|\psi_\delta\rangle := \gamma|0\rangle + \delta|1\rangle$. Define:
$$\alpha_0 := p_0 \ketbra{0}{0} + (1 - p_0)\ketbra{2}{2}, \qquad \alpha_1 := \frac{p_0}{t_0}\ketbra{\psi_\delta}{\psi_\delta} + \left(1 - \frac{p_0}{t_0}\right)\ketbra{2}{2}, \tag{3.4}$$
and set $\beta_0 := \alpha_0$, $\beta_1 := \alpha_1$.

Both $\alpha_0$ and $\alpha_1$ are valid real symmetric density matrices of rank $2$:
- $\alpha_0$ has orthogonal eigenvectors $|0\rangle, |1\rangle, |2\rangle$ with eigenvalues $p_0 > 0$, $0$, and $1 - p_0 > 0$, summing to $1$.
- $\alpha_1$ has orthogonal eigenvectors $|\psi_\delta\rangle$, $-\delta|0\rangle + \gamma|1\rangle$, and $|2\rangle$ with eigenvalues $\frac{p_0}{t_0} > 0$, $0$, and $1 - \frac{p_0}{t_0} > 0$, summing to $1$.

*(Remark: Setting $\gamma_m = \frac{m^2 - 1}{m^2 + 1}$ and $\delta_m = \frac{2m}{m^2 + 1}$ for integers $m \ge 2$ satisfies $\gamma_m^2 + \delta_m^2 = 1$ identically, so with rational $t_0$ every matrix entry below is an exact rational number.)*

### Step 3.3: Single-Register Upper Bound $a = b = O(\delta^2)$ via Explicit Dual Certificate

Assume $0 < \delta < \sqrt{1 - 1/r}$, so that $r\gamma^2 - 1 = r(1 - \delta^2) - 1 > 0$. Define the candidate solution $(X_a, z_a)$ to the single-register dual SDP (D1):
$$z_a := \frac{1 + t}{u} > 0, \qquad \lambda := \frac{p_0 r\,\delta^2}{r\gamma^2 - 1} > 0, \qquad X_a := \frac{\lambda}{2u}\ketbra{1}{1} \succeq 0.$$
First verify the exact coefficient identities connecting $z_a$ to $(t, u)$:
$$1 + \varepsilon z_a = 1 + \frac{\varepsilon(1 + t)}{1 - \varepsilon(1 + t)} = \frac{1}{u}, \qquad 1 - (1 - \varepsilon)z_a = \frac{1 - \varepsilon(1 + t) - (1 - \varepsilon)(1 + t)}{u} = -\frac{t}{u}.$$
Therefore, $A_0(z_a) = \frac{1}{2u}(\alpha_0 - t\alpha_1)$ and $A_1(z_a) = \frac{1}{2u}(\alpha_1 - t\alpha_0)$, so the two dual LMIs of (D1) are equivalent (after multiplying by $2u > 0$) to:
$$\lambda\ketbra{1}{1} - (\alpha_0 - t\alpha_1) \succeq 0 \qquad \text{and} \qquad \lambda\ketbra{1}{1} - (\alpha_1 - t\alpha_0) \succeq 0.$$
Both left-hand sides are block-diagonal with respect to $\operatorname{span}\{|0\rangle, |1\rangle\} \oplus \operatorname{span}\{|2\rangle\}$:

1. **First LMI ($\lambda\ketbra{1}{1} - \alpha_0 + t\alpha_1 \succeq 0$):**
   - On $\operatorname{span}\{|2\rangle\}$: the $(2, 2)$ entry is $-(1 - p_0) + t(1 - p_0/t_0) > 0$ by (3.2).
   - On $\operatorname{span}\{|0\rangle, |1\rangle\}$: since $\frac{t}{t_0} = r$, the $2 \times 2$ block is
     $$M_1 := \begin{pmatrix} p_0(r\gamma^2 - 1) & p_0 r \gamma \delta \\ p_0 r \gamma \delta & \lambda + p_0 r \delta^2 \end{pmatrix}.$$
     Its top-left entry is $p_0(r\gamma^2 - 1) > 0$, its bottom-right entry is $\lambda + p_0 r\delta^2 > 0$, and its determinant is
     $$\det(M_1) = p_0(r\gamma^2 - 1)(\lambda + p_0 r\delta^2) - (p_0 r\gamma\delta)^2 = p_0\big(\lambda(r\gamma^2 - 1) - p_0 r\delta^2\big) = 0,$$
     by definition of $\lambda$ (note $p_0^2 r^2 \gamma^2 \delta^2 - p_0^2 r^2 \gamma^2 \delta^2 = 0$, leaving $-p_0^2 r\delta^2$). A $2 \times 2$ real symmetric matrix with positive trace and nonnegative determinant is PSD, so $M_1 \succeq 0$.

2. **Second LMI ($\lambda\ketbra{1}{1} - \alpha_1 + t\alpha_0 \succeq 0$):**
   - On $\operatorname{span}\{|2\rangle\}$: the $(2, 2)$ entry is $-(1 - p_0/t_0) + t(1 - p_0) > 0$ by (3.3).
   - On $\operatorname{span}\{|0\rangle, |1\rangle\}$: the $2 \times 2$ block is
     $$M_2 := \begin{pmatrix} p_0\big(t - \frac{\gamma^2}{t_0}\big) & -\frac{p_0}{t_0}\gamma\delta \\ -\frac{p_0}{t_0}\gamma\delta & \lambda - \frac{p_0}{t_0}\delta^2 \end{pmatrix}.$$
     Since $t_0 > 1 > \gamma^2$ and $t > t_0 > 1$, we have the strict inequality
     $$\left(t - \frac{\gamma^2}{t_0}\right) - (r\gamma^2 - 1) = t - \frac{\gamma^2}{t_0} - \frac{t\gamma^2}{t_0} + 1 = (t + 1)\!\left(1 - \frac{\gamma^2}{t_0}\right) > 0. \tag{3.5}$$
     In particular, the top-left entry satisfies $p_0(t - \gamma^2/t_0) > p_0(r\gamma^2 - 1) > 0$. Computing the determinant and using $p_0 r \delta^2 = \lambda(r\gamma^2 - 1)$:
     $$\begin{aligned}
     \det(M_2) &= p_0\!\left(t - \frac{\gamma^2}{t_0}\right)\!\left(\lambda - \frac{p_0}{t_0}\delta^2\right) - \frac{p_0^2}{t_0^2}\gamma^2\delta^2 \\
     &= p_0\left[\left(t - \frac{\gamma^2}{t_0}\right)\lambda - \frac{p_0 t}{t_0}\delta^2\right] = p_0\lambda\left[\left(t - \frac{\gamma^2}{t_0}\right) - (r\gamma^2 - 1)\right] \;>\; 0,
     \end{aligned}$$
     by (3.5). Because the top-left entry and determinant of $M_2$ are both strictly positive, its bottom-right entry is also strictly positive (as $(M_2)_{00}(M_2)_{11} = \det(M_2) + (M_2)_{01}^2 > 0$), so $M_2 \succ 0$.

Thus $(X_a, z_a)$ is feasible for (D1). By weak duality (Lemma 2.1(1)), for all $0 < \delta \le \sqrt{\frac{r - 1}{2r}}$ (so that $r(1 - \delta^2) - 1 \ge \frac{r - 1}{2}$):
$$a = b = D_\varepsilon(\alpha_0, \alpha_1) \;\le\; \operatorname{Tr}[X_a] = \frac{p_0 r}{2u\big(r(1-\delta^2) - 1\big)}\,\delta^2 \;\le\; \frac{p_0 r}{u(r - 1)}\,\delta^2 =: C_1\,\delta^2. \tag{3.6}$$

### Step 3.4: Two-Register Lower Bound $p = \Omega(\delta^2)$ via Explicit Entangled POVM

Define the unnormalized entangled vector $|\tilde{\psi}\rangle \in \mathbb{C}^3 \otimes \mathbb{C}^3$ by
$$|\tilde{\psi}\rangle := \delta|00\rangle - c|01\rangle - c|10\rangle, \qquad \|\tilde{\psi}\|^2 = \delta^2 + 2c^2,$$
the normalized unit vector $|\psi\rangle := \frac{1}{\sqrt{\delta^2 + 2c^2}}|\tilde{\psi}\rangle$, and the two-register POVM:
$$E_{00} := \ketbra{\psi}{\psi}, \qquad E_{01} = E_{10} = E_{11} := 0, \qquad E_\dono := I_9 - E_{00}.$$
Clearly $E_{xy} \succeq 0$ and $\sum_{x,y} E_{xy} = E_{00} \preceq I_9$.

Because $|\tilde{\psi}\rangle \in \operatorname{span}\{|0\rangle, |1\rangle\}^{\otimes 2}$ is orthogonal to every basis state involving $|2\rangle$, all terms of $\alpha_x \otimes \beta_y$ containing $\ketbra{2}{2}$ vanish identically in $q_{xy} := \langle \tilde{\psi}|(\alpha_x \otimes \beta_y)|\tilde{\psi}\rangle$. Computing all four inner products explicitly:
- $(x, y) = (0, 0)$: $\langle 0, 0 | \tilde{\psi} \rangle = \delta$, so
  $$q_{00} = p_0^2\,\delta^2.$$
- $(x, y) = (0, 1)$: $\langle 0, \psi_\delta | \tilde{\psi} \rangle = \delta\gamma - c\delta = \delta(\gamma - c)$, so
  $$q_{01} = \frac{p_0^2}{t_0}\,\delta^2(\gamma - c)^2.$$
- $(x, y) = (1, 0)$: $\langle \psi_\delta, 0 | \tilde{\psi} \rangle = \delta\gamma - c\delta = \delta(\gamma - c)$, so
  $$q_{10} = \frac{p_0^2}{t_0}\,\delta^2(\gamma - c)^2.$$
- $(x, y) = (1, 1)$: $\langle \psi_\delta, \psi_\delta | \tilde{\psi} \rangle = \delta\gamma^2 - 2c\gamma\delta = \delta\gamma(\gamma - 2c)$, so
  $$q_{11} = \frac{p_0^2}{t_0^2}\,\delta^2\gamma^2(\gamma - 2c)^2.$$

Therefore $\operatorname{Tr}[E_{00}(\alpha_x \otimes \beta_y)] = \frac{q_{xy}}{\delta^2 + 2c^2}$. Canceling the common positive factor $\frac{p_0^2 \delta^2}{4(\delta^2 + 2c^2)}$ from numerator and denominator, the conditional error probability of this POVM is
$$\frac{\frac{1}{4}\sum_{(x,y)\neq (0,0)} \operatorname{Tr}[E_{00}(\alpha_x\otimes\beta_y)]}{\operatorname{Tr}[E_{00}(\alpha\otimes\beta)]} \;=\; \frac{q_{01} + q_{10} + q_{11}}{q_{00} + q_{01} + q_{10} + q_{11}} \;=\; \frac{R(\gamma)}{1 + R(\gamma)},$$
where
$$R(\gamma) \;:=\; \frac{2}{t_0}(\gamma - c)^2 + \frac{1}{t_0^2}\gamma^2(\gamma - 2c)^2.$$
At $\gamma = 1$, using $1 - c = \frac{1}{t_0 + 2}$ and $1 - 2c = -\frac{t_0}{t_0 + 2}$, we obtain the exact cancellation:
$$R(1) = \frac{2}{t_0(t_0 + 2)^2} + \frac{1}{t_0^2}\cdot\frac{t_0^2}{(t_0 + 2)^2} = \frac{2 + t_0}{t_0(t_0 + 2)^2} = \frac{1}{t_0(t_0 + 2)}, \qquad \frac{R(1)}{1 + R(1)} = \frac{1}{(t_0 + 1)^2} < \varepsilon'.$$
Now let $\eta := 1 - \gamma = 1 - \sqrt{1 - \delta^2} = \frac{\delta^2}{1 + \sqrt{1 - \delta^2}} \in (0, \delta^2)$. Since $c > 2/3 > 1/2$ and $\gamma \in (0, 1)$, we have $2c - \gamma > 0$, hence
$$0 \;<\; \gamma(2c - \gamma) = (1 - \eta)\!\left(\frac{t_0}{t_0 + 2} + \eta\right) = \frac{t_0 + 2\eta}{t_0 + 2} - \eta^2 \;<\; \frac{t_0 + 2\eta}{t_0 + 2}.$$
Squaring yields $\gamma^2(\gamma - 2c)^2 < \frac{t_0^2 + 4t_0\eta + 4\eta^2}{(t_0+2)^2}$, while $(\gamma - c)^2 = \frac{1}{(t_0+2)^2} - \frac{2\eta}{t_0+2} + \eta^2$. Substituting into $R(\gamma) - R(1)$:
$$\begin{aligned}
R(\gamma) - R(1) &< \frac{2}{t_0}\!\left(-\frac{2\eta}{t_0 + 2} + \eta^2\right) + \frac{4t_0\eta + 4\eta^2}{t_0^2(t_0 + 2)^2} \\
&= \frac{-4t_0(t_0 + 1)\eta + \big(2t_0(t_0 + 2)^2 + 4\big)\eta^2}{t_0^2(t_0 + 2)^2} \\
&= \frac{2\eta}{t_0^2(t_0 + 2)^2}\Big(\big(t_0(t_0 + 2)^2 + 2\big)\eta - 2t_0(t_0 + 1)\Big).
\end{aligned}$$
Whenever $0 < \delta \le \frac{1}{\sqrt{t_0 + 2}}$, we have $\eta < \delta^2 \le \frac{1}{t_0 + 2}$, and since $t_0 > 1$:
$$\big(t_0(t_0 + 2)^2 + 2\big)\eta - 2t_0(t_0 + 1) < t_0(t_0 + 2) + \frac{2}{t_0 + 2} - 2t_0(t_0 + 1) = \frac{2}{t_0 + 2} - t_0^2 < \frac{2}{3} - 1 < 0.$$
Thus $R(\gamma) < R(1)$. Since $x \mapsto \frac{x}{1 + x}$ is strictly increasing on $[0, \infty)$,
$$\frac{R(\gamma)}{1 + R(\gamma)} \;<\; \frac{R(1)}{1 + R(1)} = \frac{1}{(t_0 + 1)^2} \;<\; \varepsilon'.$$
Hence $\{E_{00}, 0, 0, 0\}$ is strictly feasible for the two-register primal SDP (P2) at error $\varepsilon'$. Because $\delta < 1$ and $c < 1$ imply $\delta^2 + 2c^2 < 3$, its objective value satisfies
$$p \;\ge\; \operatorname{Tr}[E_{00}(\alpha \otimes \beta)] = \frac{q_{00} + q_{01} + q_{10} + q_{11}}{4(\delta^2 + 2c^2)} \;>\; \frac{p_0^2}{12}\,\delta^2 =: C_2\,\delta^2. \tag{3.7}$$

### Step 3.5: Conclusion

Setting $\delta_0 := \min\!\left(\sqrt{\frac{r - 1}{2r}},\; \frac{1}{\sqrt{t_0 + 2}}\right) > 0$, note first that for all $\delta \in (0, \delta_0)$ the zero-error POVM $(E_0, E_1) = (0, \ketbra{1}{1})$ is feasible for (P1) (since $\langle 1|\alpha_0|1\rangle = 0$), giving $a = b = D_\varepsilon(\alpha_0, \alpha_1) \ge D_0(\alpha_0, \alpha_1) \ge \frac{1}{2}\langle 1|\alpha_1|1\rangle = \frac{p_0}{2t_0}\delta^2 > 0$. Combining (3.6) and (3.7) therefore yields for all $\delta \in (0, \delta_0)$:
$$\frac{p}{a \cdot b} \;>\; \frac{u^2(r - 1)^2}{12 r^2}\,\delta^{-2} \;\longrightarrow\; +\infty \qquad \text{as } \delta \to 0^+.$$
Since $\varepsilon^2 < \varepsilon/2$ for every $\varepsilon \in (0, 1/2)$, setting $\varepsilon' = \varepsilon/2$ disproves GKRW's mixed-state conjecture for every $\varepsilon \in (0, 1/2)$, and for any universal constant $c > 0$, choosing any $\varepsilon \in (0, \min(c, 1/2, \frac{1}{2c}))$ gives both $\varepsilon \in (0, 1/2)$ and $\varepsilon' = c\varepsilon \in (\varepsilon^2, 1/2)$, disproving $D_{c\varepsilon}(\alpha\otimes\beta) \le O(D_\varepsilon(\alpha)D_\varepsilon(\beta))$. $\square$

---

## 4. Part II: Matching Sharp Mixed-State Direct Product Theorem at $\varepsilon' = \varepsilon^2$

We now prove that $\varepsilon' = \varepsilon^2$ is the exact threshold by establishing $D_{\varepsilon^2} \le 4 D_\varepsilon \cdot D_\varepsilon$ for all mixed density matrices in all finite dimensions. The proof requires only three elementary matrix lemmas and produces an explicit tensor-product dual solution to (D2).

### 4.1 Three Elementary Operator Lemmas

**Lemma 4.1 (Explicit Operator Splitting via Moore–Penrose Pseudoinverse).** *Let $A, B, P$ be finite-dimensional positive semidefinite matrices of the same size such that $A \preceq B + P$. Let $S := B + P \succeq 0$ and let $S^+$ denote its Moore–Penrose pseudoinverse. Define*
$$L_1 := B S^+ A^{1/2}, \qquad L_2 := P S^+ A^{1/2}.$$
*Then:*
1. $L_1 + L_2 = A^{1/2}$,
2. $L_1 L_1^\dagger \preceq B$,
3. $L_2 L_2^\dagger \preceq P$.

*Proof.* Let $\Pi_S := S S^+ = S^+ S$ be the orthogonal projector onto $\operatorname{range}(S) = \ker(S)^\perp$. Since $0 \preceq A \preceq S$, for every $|v\rangle \in \ker(S)$ we have $0 \le \|A^{1/2}|v\rangle\|^2 = \langle v|A|v\rangle \le \langle v|S|v\rangle = 0$, so $\ker(S) \subseteq \ker(A^{1/2})$. Taking orthogonal complements (as $A^{1/2}$ is Hermitian) gives $\operatorname{range}(A^{1/2}) \subseteq \operatorname{range}(S)$, hence $\Pi_S A^{1/2} = A^{1/2}$. Therefore
$$L_1 + L_2 = (B + P) S^+ A^{1/2} = S S^+ A^{1/2} = \Pi_S A^{1/2} = A^{1/2},$$
proving (1).

For (2), conjugating $A \preceq S$ by the Hermitian matrix $S^+$ gives $S^+ A S^+ \preceq S^+ S S^+ = S^+$. Conjugating again by the Hermitian matrix $B$ gives
$$L_1 L_1^\dagger = B S^+ A S^+ B \;\preceq\; B S^+ B = B^{1/2}\big(B^{1/2} S^+ B^{1/2}\big) B^{1/2}.$$
To bound $B^{1/2} S^+ B^{1/2} \preceq I$, set $K := (S^+)^{1/2} B^{1/2}$ (well-defined since $S^+ \succeq 0$). Conjugating $B \preceq S$ by $(S^+)^{1/2}$ gives
$$K K^\dagger = (S^+)^{1/2} B (S^+)^{1/2} \;\preceq\; (S^+)^{1/2} S (S^+)^{1/2} = \Pi_S \;\preceq\; I.$$
Hence $\|K\|_{\mathrm{op}}^2 = \|K K^\dagger\|_{\mathrm{op}} \le 1$, which implies $B^{1/2} S^+ B^{1/2} = K^\dagger K \preceq \|K\|_{\mathrm{op}}^2 I \preceq I$. Conjugating by $B^{1/2}$ yields $B S^+ B \preceq B$, and thus $L_1 L_1^\dagger \preceq B$. Property (3) follows identically upon swapping $B$ and $P$. $\square$

**Lemma 4.2 (Weighted Operator Cauchy–Schwarz).** *Let $M_1, \dots, M_m$ be finite-dimensional matrices of the same shape, and let $w_1, \dots, w_m > 0$ satisfy $\sum_{k=1}^m w_k = 1$. Then*
$$\left(\sum_{k=1}^m M_k\right)\left(\sum_{k=1}^m M_k\right)^\dagger \;\preceq\; \sum_{k=1}^m \frac{1}{w_k}\, M_k M_k^\dagger.$$

*Proof.* Expanding the sum of positive semidefinite outer products yields an exact algebraic identity:
$$\begin{aligned}
\sum_{1 \le i < j \le m} &\left(\sqrt{\frac{w_j}{w_i}}\, M_i - \sqrt{\frac{w_i}{w_j}}\, M_j\right)\left(\sqrt{\frac{w_j}{w_i}}\, M_i - \sqrt{\frac{w_i}{w_j}}\, M_j\right)^\dagger \\
&= \sum_{1 \le i < j \le m}\left(\frac{w_j}{w_i} M_i M_i^\dagger + \frac{w_i}{w_j} M_j M_j^\dagger - M_i M_j^\dagger - M_j M_i^\dagger\right) \\
&= \sum_{i=1}^m \frac{1 - w_i}{w_i} M_i M_i^\dagger - \sum_{i \neq j} M_i M_j^\dagger \;=\; \sum_{k=1}^m \frac{1}{w_k} M_k M_k^\dagger - \left(\sum_{k=1}^m M_k\right)\left(\sum_{k=1}^m M_k\right)^\dagger.
\end{aligned}$$
Since the left-hand side is a sum of PSD matrices, the right-hand side is PSD. $\square$

**Lemma 4.3 (Tensor-Product Operator Domination).** *Let $\rho, \rho', P_A \succeq 0$ on $\mathcal{H}_A$, $\sigma, \sigma', P_B \succeq 0$ on $\mathcal{H}_B$, and $t, s > 0$ satisfy*
$$\rho \preceq t\rho' + P_A \qquad \text{and} \qquad \sigma \preceq s\sigma' + P_B.$$
*Then for every real scalar $T > t + s + ts$, setting $w_4 := 1 - \frac{t + s + ts}{T} \in (0, 1)$, we have*
$$\rho \otimes \sigma - T\big(\rho' \otimes \sigma + \rho \otimes \sigma' + \rho' \otimes \sigma'\big) \;\preceq\; \frac{1}{w_4}\, P_A \otimes P_B.$$

*Proof.* Apply Lemma 4.1 to $\rho \preceq t\rho' + P_A$ and $\sigma \preceq s\sigma' + P_B$ to obtain operators $A_1, A_2$ on $\mathcal{H}_A$ and $B_1, B_2$ on $\mathcal{H}_B$ satisfying:
$$\rho^{1/2} = A_1 + A_2, \qquad A_1 A_1^\dagger \preceq t\rho', \qquad A_2 A_2^\dagger \preceq P_A,$$
$$\sigma^{1/2} = B_1 + B_2, \qquad B_1 B_1^\dagger \preceq s\sigma', \qquad B_2 B_2^\dagger \preceq P_B.$$
Observe the exact four-term algebraic identity:
$$\begin{aligned}
A_1 \otimes \sigma^{1/2} + \rho^{1/2} \otimes B_1 - A_1 \otimes B_1 + A_2 \otimes B_2
&= A_1 \otimes (B_1 + B_2) + (A_1 + A_2) \otimes B_1 - A_1 \otimes B_1 + A_2 \otimes B_2 \\
&= (A_1 + A_2) \otimes (B_1 + B_2) \;=\; \rho^{1/2} \otimes \sigma^{1/2}.
\end{aligned} \tag{4.1}$$
Define $M_1 := A_1 \otimes \sigma^{1/2}$, $M_2 := \rho^{1/2} \otimes B_1$, $M_3 := -A_1 \otimes B_1$, $M_4 := A_2 \otimes B_2$, and positive weights
$$w_1 := \frac{t}{T}, \qquad w_2 := \frac{s}{T}, \qquad w_3 := \frac{ts}{T}, \qquad w_4 := 1 - \frac{t + s + ts}{T},$$
which satisfy $w_1, w_2, w_3, w_4 > 0$ (since $T > t + s + ts > 0$) and $\sum_{k=1}^4 w_k = 1$. Recall that for PSD matrices $0 \preceq U_1 \preceq U_2$ and $0 \preceq V_1 \preceq V_2$, we have $U_1 \otimes V_1 \preceq U_2 \otimes V_2$ (as $U_2\otimes V_2 - U_1\otimes V_1 = (U_2 - U_1)\otimes V_2 + U_1\otimes(V_2 - V_1) \succeq 0$). Applying this to each $M_k M_k^\dagger$:
- $M_1 M_1^\dagger = (A_1 A_1^\dagger) \otimes \sigma \preceq t\,(\rho' \otimes \sigma)$, so $w_1^{-1} M_1 M_1^\dagger \preceq T\,(\rho' \otimes \sigma)$;
- $M_2 M_2^\dagger = \rho \otimes (B_1 B_1^\dagger) \preceq s\,(\rho \otimes \sigma')$, so $w_2^{-1} M_2 M_2^\dagger \preceq T\,(\rho \otimes \sigma')$;
- $M_3 M_3^\dagger = (A_1 A_1^\dagger) \otimes (B_1 B_1^\dagger) \preceq ts\,(\rho' \otimes \sigma')$, so $w_3^{-1} M_3 M_3^\dagger \preceq T\,(\rho' \otimes \sigma')$;
- $M_4 M_4^\dagger = (A_2 A_2^\dagger) \otimes (B_2 B_2^\dagger) \preceq P_A \otimes P_B$, so $w_4^{-1} M_4 M_4^\dagger \preceq w_4^{-1} P_A \otimes P_B$.

Applying Lemma 4.2 to (4.1) gives
$$\rho \otimes \sigma = (\rho^{1/2}\otimes\sigma^{1/2})(\rho^{1/2}\otimes\sigma^{1/2})^\dagger \;\preceq\; T\big(\rho' \otimes \sigma + \rho \otimes \sigma' + \rho' \otimes \sigma'\big) + \frac{1}{w_4}\, P_A \otimes P_B,$$
which rearranges to the desired inequality. $\square$

### 4.2 Proof of Theorem 2

**Theorem 2 (Sharp Mixed-State Direct Product Theorem at $\varepsilon' = \varepsilon^2$).** *For all finite dimensions $d_A, d_B \ge 1$, all density matrices $\alpha_0, \alpha_1 \in \mathcal{D}(\mathbb{C}^{d_A})$ and $\beta_0, \beta_1 \in \mathcal{D}(\mathbb{C}^{d_B})$, and all $\varepsilon \in [0, 1/2)$:*
$$D_{\varepsilon^2}(\alpha_0\otimes\beta_0, \alpha_0\otimes\beta_1, \alpha_1\otimes\beta_0, \alpha_1\otimes\beta_1) \;\le\; 4\, D_\varepsilon(\alpha_0, \alpha_1) \cdot D_\varepsilon(\beta_0, \beta_1).$$
*Moreover, at $\varepsilon = 0$, $D_0(\alpha_0\otimes\beta_0, \alpha_0\otimes\beta_1, \alpha_1\otimes\beta_0, \alpha_1\otimes\beta_1) \le D_0(\alpha_0, \alpha_1) \cdot D_0(\beta_0, \beta_1)$.*

*Proof.* Set $a := D_\varepsilon(\alpha_0, \alpha_1)$, $b := D_\varepsilon(\beta_0, \beta_1)$, and $p := D_{\varepsilon^2}(\alpha_0\otimes\beta_0, \alpha_0\otimes\beta_1, \alpha_1\otimes\beta_0, \alpha_1\otimes\beta_1)$. We treat three exhaustive cases.

#### Case 1: $\varepsilon = 0$

Let $(X_a, z_a)$ and $(X_b, z_b)$ be arbitrary feasible solutions to the single-register dual SDP (D1) at $\varepsilon = 0$ for $(\alpha_0, \alpha_1)$ and $(\beta_0, \beta_1)$, respectively. At $\varepsilon = 0$, the dual LMIs of (D1) are
$$X_a \succeq \tfrac{1}{2}\big(\alpha_x + (1 - z_a)\alpha_{1-x}\big) \qquad (x \in \{0, 1\}).$$
Because $\alpha_{1-x} \succeq 0$, increasing $z_a$ only decreases the right-hand sides in the Loewner order. Hence replacing $z_a$ by $\tilde{z}_a := \max(z_a, 2) \ge 2$ preserves feasibility of $(X_a, \tilde{z}_a)$ with the same matrix $X_a$, and similarly $\tilde{z}_b := \max(z_b, 2) \ge 2$ preserves feasibility of $(X_b, \tilde{z}_b)$. Setting $t := \tilde{z}_a - 1 \ge 1 > 0$ and $s := \tilde{z}_b - 1 \ge 1 > 0$, we have
$$\alpha_x \preceq t\alpha_{1-x} + 2 X_a \quad (x \in \{0, 1\}), \qquad \beta_y \preceq s\beta_{1-y} + 2 X_b \quad (y \in \{0, 1\}).$$
For any $T > t + s + ts$, set $z := 1 + T > 0$ and $w_4 := 1 - \frac{t + s + ts}{T} \in (0, 1)$. At $\varepsilon' = 0$, the four matrices in (D2) are
$$X'_{xy}(z) = \frac{1}{4}\Big(\alpha_x \otimes \beta_y - T\big(S_{\alpha\beta} - \alpha_x\otimes\beta_y\big)\Big).$$
Applying Lemma 4.3 to each pair $(x, y) \in \{0, 1\}^2$ with $P_A = 2 X_a$ and $P_B = 2 X_b$ gives
$$X'_{xy}(z) \;\preceq\; \frac{1}{4 w_4}\,(2 X_a) \otimes (2 X_b) = \frac{1}{w_4}\, X_a \otimes X_b \qquad \forall\, x, y \in \{0, 1\}.$$
Hence $(X, z) := (w_4^{-1} X_a \otimes X_b,\, 1 + T)$ is feasible for (D2) at $\varepsilon' = 0$, so by weak duality (Lemma 2.1(3)),
$$p \;\le\; \operatorname{Tr}[X] = \frac{1}{w_4}\,\operatorname{Tr}[X_a]\,\operatorname{Tr}[X_b].$$
Letting $T \to +\infty$ sends $w_4 \to 1$, yielding $p \le \operatorname{Tr}[X_a]\,\operatorname{Tr}[X_b]$. Taking the infimum over all feasible $(X_a, z_a)$ and $(X_b, z_b)$ via strong duality (Lemma 2.1(2)) yields $p \le ab \le 4ab$.

#### Case 2: $\varepsilon \in (0, 1/2)$ and $\max(a, b) \ge 1/2$

Since $\varepsilon^2 < \varepsilon < 1/2$, Lemma 2.2 gives $p \le \min(a, b)$. Because $\max(a, b) \ge 1/2$, we have $1 \le 2\max(a, b)$, and therefore
$$p \;\le\; \min(a, b) \;\le\; 2\min(a, b)\max(a, b) = 2ab \;\le\; 4ab.$$

#### Case 3: $\varepsilon \in (0, 1/2)$ and $a < 1/2,\; b < 1/2$

By strong duality (Lemma 2.1(2)), let $(X_a, z_a)$ and $(X_b, z_b)$ be any feasible solutions to (D1) for $(\alpha_0, \alpha_1)$ and $(\beta_0, \beta_1)$, respectively, satisfying $\operatorname{Tr}[X_a] < 1/2$ and $\operatorname{Tr}[X_b] < 1/2$.

We first verify that $z_a > \frac{1}{1-\varepsilon}$ (and symmetrically $z_b > \frac{1}{1-\varepsilon}$). Indeed, if $0 \le z_a \le \frac{1}{1-\varepsilon}$, then $1 - (1 - \varepsilon)z_a \ge 0$, so $A_0(z_a) = \frac{1+\varepsilon z_a}{2}\alpha_0 + \frac{1-(1-\varepsilon)z_a}{2}\alpha_1 \succeq 0$, and hence
$$\operatorname{Tr}[X_a] \;\ge\; \operatorname{Tr}[A_0(z_a)] = \frac{(1 + \varepsilon z_a) + (1 - (1-\varepsilon)z_a)}{2} = 1 - \frac{1 - 2\varepsilon}{2}\,z_a \;\ge\; 1 - \frac{1 - 2\varepsilon}{2(1-\varepsilon)} = \frac{1}{2(1-\varepsilon)} > \frac{1}{2},$$
contradicting $\operatorname{Tr}[X_a] < 1/2$.

Now define the positive scalars
$$u := \frac{1}{1 + \varepsilon z_a} \in (0, 1), \qquad v := \frac{1}{1 + \varepsilon z_b} \in (0, 1),$$
$$t := \big((1 - \varepsilon)z_a - 1\big)u > 0, \qquad s := \big((1 - \varepsilon)z_b - 1\big)v > 0.$$
Verify the exact identities:
$$1 + t = \frac{1 + \varepsilon z_a + (1 - \varepsilon)z_a - 1}{1 + \varepsilon z_a} = \frac{z_a}{1 + \varepsilon z_a} = \frac{1 - u}{\varepsilon}, \qquad 1 + s = \frac{1 - v}{\varepsilon}.$$
Moreover, since $1 + \varepsilon z_a = 1/u$ and $1 - (1-\varepsilon)z_a = -t/u$, the dual constraints $X_a \succeq A_x(z_a)$ and $X_b \succeq B_y(z_b)$ rewrite identically as:
$$\alpha_x \;\preceq\; t\alpha_{1-x} + 2u X_a \quad (x \in \{0, 1\}), \qquad \beta_y \;\preceq\; s\beta_{1-y} + 2v X_b \quad (y \in \{0, 1\}). \tag{4.2}$$

Define
$$M := (1 + t)(1 + s) = 1 + t + s + ts = \frac{(1 - u)(1 - v)}{\varepsilon^2}.$$
Because $u, v \in (0, 1)$, we have $0 < (1 - u)(1 - v) < 1$, and $t, s > 0$ gives $1 < M < \varepsilon^{-2}$. Set
$$T := \frac{1}{2}\!\left(M + \frac{1}{\varepsilon^2}\right) - 1, \qquad z := \frac{1 + T}{1 - \varepsilon^2(1 + T)}. \tag{4.3}$$
Let us verify every inequality needed for $(X, z)$ in (D2) at $\varepsilon' = \varepsilon^2$:

1. **Range of $T$ and $z$:**
   $$1 + T = \frac{M + \varepsilon^{-2}}{2} \in (M, \varepsilon^{-2}),$$
   so $T = (1 + T) - 1 > M - 1 = t + s + ts > 0$, and
   $$1 - \varepsilon^2(1 + T) = \frac{1 - \varepsilon^2 M}{2} = \frac{1 - (1 - u)(1 - v)}{2} = \frac{u + v - uv}{2} > 0, \tag{4.4}$$
   which gives $z > 0$. Furthermore,
   $$1 + \varepsilon^2 z = \frac{1}{1 - \varepsilon^2(1 + T)}, \qquad 1 - (1 - \varepsilon^2)z = \frac{1 - \varepsilon^2(1+T) - (1-\varepsilon^2)(1+T)}{1 - \varepsilon^2(1+T)} = -\frac{T}{1 - \varepsilon^2(1+T)}.$$
   Hence for every $(x, y) \in \{0, 1\}^2$,
   $$X'_{xy}(z) = \frac{1}{4\big(1 - \varepsilon^2(1 + T)\big)}\Big(\alpha_x \otimes \beta_y - T\big(S_{\alpha\beta} - \alpha_x\otimes\beta_y\big)\Big).$$

2. **Lower bound on $w_4$:** Set $w_4 := 1 - \frac{t + s + ts}{T} = \frac{(1 + T) - M}{T} \in (0, 1)$. Since $(1 + T) - M = \frac{\varepsilon^{-2} - M}{2} = \frac{u + v - uv}{2\varepsilon^2}$ and $0 < T < 1 + T < \varepsilon^{-2}$, we have
   $$w_4 = \frac{u + v - uv}{2\varepsilon^2 T} \;>\; \frac{u + v - uv}{2}. \tag{4.5}$$

3. **Dual feasibility of the tensor-product matrix $X$:** Define
   $$X := \frac{uv}{\big(1 - \varepsilon^2(1 + T)\big)w_4}\, X_a \otimes X_b \;\succeq\; 0.$$
   For each $(x, y) \in \{0, 1\}^2$, applying Lemma 4.3 to (4.2) with $P_A = 2u X_a$ and $P_B = 2v X_b$ yields
   $$\alpha_x \otimes \beta_y - T\big(S_{\alpha\beta} - \alpha_x\otimes\beta_y\big) \;\preceq\; \frac{1}{w_4}\,(2u X_a) \otimes (2v X_b) = \frac{4uv}{w_4}\, X_a \otimes X_b.$$
   Dividing by $4(1 - \varepsilon^2(1 + T)) > 0$ gives $X'_{xy}(z) \preceq X$ simultaneously for all four $(x, y) \in \{0, 1\}^2$. Thus $(X, z)$ is feasible for (D2) at $\varepsilon' = \varepsilon^2$.

4. **Trace bound:** Since $u, v \in (0, 1)$, we have both
   $$u + v - uv = u + v(1 - u) > u \qquad \text{and} \qquad u + v - uv = v + u(1 - v) > v.$$
   Multiplying these two positive inequalities gives $(u + v - uv)^2 > uv$, so by (4.4) and (4.5) the scalar prefactor satisfies
   $$\frac{uv}{\big(1 - \varepsilon^2(1 + T)\big)w_4} \;<\; \frac{4uv}{(u + v - uv)^2} \;<\; 4.$$
   Since $\operatorname{Tr}[X_a]\,\operatorname{Tr}[X_b] \ge 0$, weak duality (Lemma 2.1(3)) gives
   $$p \;\le\; \operatorname{Tr}[X] = \frac{uv}{\big(1 - \varepsilon^2(1 + T)\big)w_4}\,\operatorname{Tr}[X_a]\,\operatorname{Tr}[X_b] \;\le\; 4\,\operatorname{Tr}[X_a]\,\operatorname{Tr}[X_b].$$

Taking the infimum over all dual-feasible $(X_a, z_a)$ and $(X_b, z_b)$ (with traces $< 1/2$) via strong duality (Lemma 2.1(2)) gives $p \le 4ab$. $\square$

---

## 5. Part III: Optimal $\Omega(\sqrt{n})$ Quantum SMP Lower Bound for $P_1$

Recall the relational problem $P_1$ in the simultaneous message passing (SMP) model from GKRW §4.1 (`main.tex` L766–772): for an even integer $n \ge 2$,
- **Alice's input:** strings $x, s \in \{0, 1\}^n$ with Hamming weight $|s| = n/2$;
- **Bob's input:** a string $y \in \{0, 1\}^n$;
- **Goal:** Alice and Bob simultaneously send quantum messages (using private randomness, with no shared randomness and no prior entanglement) to a referee, who must output a triple $(i, x_i, y_i)$ for some $i \in [n]$ satisfying $s_i = 1$.

Let $H(p) := -p\log_2 p - (1-p)\log_2(1-p)$ denote the binary entropy function (with $H(0) = 0$). Recall GKRW's Random Access Code lemma (`main.tex` Lemma 1, L322–327, extending Nayak 1999 via Holevo's theorem):

> **Lemma 5.1 (GKRW Lemma 1 — Random Access Code Argument).** Let $X = X_1 \dots X_n \in \{0, 1\}^n$ be uniformly distributed. If for each $x \in \{0, 1\}^n$ we have a $q$-qubit mixed state $M_x$, and for each $i \in [n]$ there exists a measurement on $M_X$ yielding a $(\lambda_i, \varepsilon_i)$-predictor for $X_i$, then $\sum_{i=1}^n \lambda_i(1 - H(\varepsilon_i)) \le q$.

**Corollary 3 (Optimal Quantum SMP Lower Bound for $P_1$).** *Let $n \ge 2$ be even, and let $\varepsilon_0 \in [0, 1/4)$. Consider any quantum SMP protocol without shared randomness or entanglement solving $P_1$ with worst-case error probability at most $\varepsilon_0$, where Alice sends at most $q_A$ qubits and Bob sends at most $q_B$ qubits. Then:*
1. *For $\varepsilon_0 = 0$: $\sqrt{q_A q_B} \ge \sqrt{n/2}$, and hence $q_A + q_B \ge \sqrt{2n}$.*
2. *For $\varepsilon_0 \in (0, 1/8)$: $\sqrt{q_A q_B} \ge \frac{1 - H(\sqrt{2\varepsilon_0})}{4}\sqrt{n}$, and hence $q_A + q_B \ge \frac{1 - H(\sqrt{2\varepsilon_0})}{2}\sqrt{n}$.*
3. *More generally, for every $\varepsilon_0 \in (0, 1/4)$ and any $\tau \in (\varepsilon_0, 1/4)$ (e.g. $\tau = \frac{1}{2}(\varepsilon_0 + \frac{1}{4})$):*
   $$\sqrt{q_A q_B} \;\ge\; \frac{1 - H(\sqrt{\tau})}{2\sqrt{2}}\sqrt{1 - \frac{\varepsilon_0}{\tau}}\,\sqrt{n} \;=\; \Omega_{\varepsilon_0}(\sqrt{n}).$$
*In particular, in GKRW's symmetric-cost notation ($q_A, q_B \le q$), $Q_{\varepsilon_0}^{\parallel}(P_1) = \Omega_{\varepsilon_0}(\sqrt{n})$ for every constant $\varepsilon_0 \in [0, 1/4)$, and for every constant $\varepsilon_0 \in (0, 1/4)$ this matches the $O_{\varepsilon_0}(\sqrt{n})$ classical private-coin protocol of GKRW §4.3 (`main.tex` L857–864) to give $Q_{\varepsilon_0}^{\parallel}(P_1) = \Theta(\sqrt{n})$.*

*Proof.* Fix any protocol meeting the hypotheses, and set $\tau := 0$ if $\varepsilon_0 = 0$, $\tau := 2\varepsilon_0 \in (0, 1/4)$ if $\varepsilon_0 \in (0, 1/8)$, or any $\tau \in (\varepsilon_0, 1/4)$ if $\varepsilon_0 \in [1/8, 1/4)$. Let $\varepsilon := \sqrt{\tau} \in [0, 1/2)$, so that $\varepsilon^2 = \tau$ and $1 - H(\varepsilon) > 0$.

1. **Bob's message and choice of $S$:** Let $\beta_y$ be the $q_B$-qubit mixed state sent by Bob on input $y \in \{0, 1\}^n$. For each $i \in [n]$, define the uniform mixtures
   $$\beta_{i0} := \frac{1}{2^{n-1}}\sum_{y : y_i = 0} \beta_y, \qquad \beta_{i1} := \frac{1}{2^{n-1}}\sum_{y : y_i = 1} \beta_y, \qquad b_i := D_\varepsilon(\beta_{i0}, \beta_{i1}).$$
   Since by definition of $D_\varepsilon$ there exists a measurement on $\beta_Y$ (for uniform $Y \in \{0, 1\}^n$) yielding a $(b_i, \varepsilon)$-predictor for $Y_i$, Lemma 5.1 gives
   $$\sum_{i=1}^n b_i\big(1 - H(\varepsilon)\big) \;\le\; q_B.$$
   Let $M := \frac{2 q_B}{n(1 - H(\varepsilon))}$, and let $k$ be the number of indices $i \in [n]$ with $b_i > M$. If $k \ge 1$, then $k M < \sum_{i=1}^n b_i \le \frac{q_B}{1 - H(\varepsilon)} = \frac{n}{2} M$, hence $k < n/2$ (and if $k = 0$, then $k = 0 < n/2$ trivially). Thus at least $n/2$ indices satisfy $b_i \le M$. Choose a subset $S \subseteq [n]$ of size exactly $n/2$ such that $b_i \le M$ for all $i \in S$, and fix Alice's second input $s \in \{0, 1\}^n$ to be the indicator vector of $S$.

2. **Alice's message (replacing trace distance with $D_\varepsilon$):** Let $\alpha_x$ be the $q_A$-qubit mixed state sent by Alice on input $(x, s)$ (with $s$ fixed above). For each $i \in [n]$, define
   $$\alpha_{i0} := \frac{1}{2^{n-1}}\sum_{x : x_i = 0} \alpha_x, \qquad \alpha_{i1} := \frac{1}{2^{n-1}}\sum_{x : x_i = 1} \alpha_x, \qquad a_i := D_\varepsilon(\alpha_{i0}, \alpha_{i1}).$$
   Applying Lemma 5.1 to Alice's $q_A$-qubit state $\alpha_X$ (for uniform $X \in \{0, 1\}^n$) yields
   $$\sum_{i=1}^n a_i\big(1 - H(\varepsilon)\big) \;\le\; q_A, \qquad \text{i.e.,} \qquad \sum_{i=1}^n a_i \;\le\; \frac{q_A}{1 - H(\varepsilon)}. \tag{5.1}$$

3. **Good indices and application of Theorem 2:** Run the protocol on independent uniform $X, Y \in \{0, 1\}^n$ (with $s = \mathbf{1}_S$), and let $(I, B_1, B_2)$ be the referee's output, with $p_i := \Pr[I = i]$. Call $i \in [n]$ **good** if $i \in S$, $p_i > 0$, and $\Pr[B_1 = X_i,\, B_2 = Y_i \mid I = i] \ge 1 - \tau$, and **bad** otherwise.
   - If $\varepsilon_0 = 0$ ($\tau = 0$), the protocol never errs, so every $i$ with $p_i > 0$ belongs to $S$ and has conditional correctness $1$, giving $\sum_{\text{good } i} p_i = 1$.
   - If $\varepsilon_0 > 0$ ($\tau > \varepsilon_0$), any bad $i$ with $p_i > 0$ either satisfies $i \notin S$ (conditional success probability $0 \le 1 - \tau$) or $i \in S$ with conditional success probability $< 1 - \tau$. Because the worst-case (hence average) success probability is at least $1 - \varepsilon_0$,
     $$1 - \varepsilon_0 \;\le\; \sum_{\text{good } i} p_i + (1 - \tau)\!\left(1 - \sum_{\text{good } i} p_i\right) = 1 - \tau + \tau \sum_{\text{good } i} p_i \implies \sum_{\text{good } i} p_i \;\ge\; 1 - \frac{\varepsilon_0}{\tau}. \tag{5.2}$$

   Now fix any good index $i \in S$. Because Alice and Bob share neither randomness nor entanglement and $X, Y$ are independent, conditioned on $(X_i, Y_i) = (u, v) \in \{0, 1\}^2$ the referee receives the product state $\alpha_{iu} \otimes \beta_{iv}$. Running the referee's measurement and outputting $(B_1, B_2)$ when $I = i$ and $\dono$ when $I \neq i$ yields a $(p_i, \tau)$-predictor for $(X_i, Y_i)$. Therefore,
   $$p_i \;\le\; D_\tau(\alpha_{i0}\otimes\beta_{i0}, \alpha_{i0}\otimes\beta_{i1}, \alpha_{i1}\otimes\beta_{i0}, \alpha_{i1}\otimes\beta_{i1}) = D_{\varepsilon^2}(\alpha_{i0}\otimes\beta_{i0}, \alpha_{i0}\otimes\beta_{i1}, \alpha_{i1}\otimes\beta_{i0}, \alpha_{i1}\otimes\beta_{i1}).$$
   Applying Theorem 2 gives $p_i \le C_\varepsilon\, a_i b_i$ for every good $i \in S$, where $C_\varepsilon = 1$ if $\varepsilon = 0$ and $C_\varepsilon = 4$ if $\varepsilon \in (0, 1/2)$.

4. **Summing over good indices:** Using $b_i \le M = \frac{2q_B}{n(1-H(\varepsilon))}$ for all $i \in S$ together with (5.1) and (5.2):
   $$\gamma_0 \;\le\; \sum_{\text{good } i} p_i \;\le\; C_\varepsilon \sum_{i \in S} a_i b_i \;\le\; C_\varepsilon \cdot \frac{2 q_B}{n(1 - H(\varepsilon))} \sum_{i=1}^n a_i \;\le\; \frac{2 C_\varepsilon\, q_A q_B}{n\big(1 - H(\varepsilon)\big)^2},$$
   where $\gamma_0 = 1$ if $\varepsilon_0 = 0$ and $\gamma_0 = 1 - \frac{\varepsilon_0}{\tau}$ if $\varepsilon_0 > 0$. Rearranging gives:
   - for $\varepsilon_0 = 0$ ($C_0 = 1$, $H(0) = 0$, $\gamma_0 = 1$): $q_A q_B \ge n/2$, so $\sqrt{q_A q_B} \ge \sqrt{n/2}$ and $q_A + q_B \ge 2\sqrt{q_A q_B} \ge \sqrt{2n}$;
   - for $\varepsilon_0 \in (0, 1/4)$ ($C_\varepsilon = 4$, $\gamma_0 = 1 - \varepsilon_0/\tau$):
     $$\sqrt{q_A q_B} \;\ge\; \frac{1 - H(\sqrt{\tau})}{2\sqrt{2}}\sqrt{1 - \frac{\varepsilon_0}{\tau}}\,\sqrt{n};$$
   - specializing to $\varepsilon_0 \in (0, 1/8)$ with $\tau = 2\varepsilon_0$ ($\gamma_0 = 1/2$) gives $\sqrt{q_A q_B} \ge \frac{1 - H(\sqrt{2\varepsilon_0})}{4}\sqrt{n}$ and $q_A + q_B \ge \frac{1 - H(\sqrt{2\varepsilon_0})}{2}\sqrt{n}$. $\square$

---

## 6. Scope Boundaries and What Is Not Established

1. **Exact constant in Theorem 2:** Theorem 2 proves $D_{\varepsilon^2}(\alpha\otimes\beta) \le 4 D_\varepsilon(\alpha) D_\varepsilon(\beta)$ for all $\varepsilon \in (0, 1/2)$ and $D_0(\alpha\otimes\beta) \le D_0(\alpha) D_0(\beta)$ at $\varepsilon = 0$. Determining the sharp optimal constant $C^*(\varepsilon) \in [1, 4]$ at $\varepsilon' = \varepsilon^2$ is not established here.
2. **Boundary $\varepsilon' = \varepsilon^2$ vs. higher $P_1$ error regimes:** Corollary 3 establishes $Q_{\varepsilon_0}^{\parallel}(P_1) = \Omega_{\varepsilon_0}(\sqrt{n})$ directly for every $\varepsilon_0 \in [0, 1/4)$ (covering GKRW's regime $\varepsilon_0 < 1/8$ without invalid majority amplification on relations); protocols with error $\varepsilon_0 \in [1/4, 1/2)$ are not addressed by this proof.
3. **Other open problems in GKRW:** GKRW's second relational problem $P_2$ already has a tight $\tilde{\Theta}(n^{1/3})$ bound (`main.tex` §5.3, L1058–1072), and GKRW's second open problem (`main.tex` L1098–1100, exponential SMP separations for Boolean decision problems) remains open.

---

## 7. Exact Verification

The accompanying pure-standard-library script [`verify.py`](./verify.py) (strictly exact `int`/`Fraction` arithmetic, zero floating-point, zero complex literals, zero `/` division operators, zero `random`) independently certifies:
1. **Suite 1 (Part I exact rational counterexamples):** Exact $3 \times 3$ Pythagorean-triple mixed states across six $(\varepsilon, \varepsilon')$ regimes (including $\varepsilon' = \varepsilon/2$ at $\varepsilon = \frac{1}{4}, \frac{1}{10}, \frac{49}{100}, \frac{1}{100}$ and near-threshold $\varepsilon' = 1.01\varepsilon^2, 1.025\varepsilon^2$): exact PSD/rank-2/trace-1 checks, exact $3 \times 3$ dual Eq. (D1) LMI checks via rational LDL$^\top$, exact $9 \times 9$ entangled POVM checks computing all four overlaps $q_{00}, q_{01}, q_{10}, q_{11}$ directly from tensor products, conditional error strictly $< \varepsilon'$, and explicit blowup $p/(ab) > 10^4$ scaling as $\Theta(m^2)$.
2. **Suite 2 (Part II exact operator lemmas and dual witness):** Exact verification of Lemma 4.1 (Moore–Penrose axioms + range inclusion + splitting inequalities), Lemma 4.2 (sum-of-squares Cauchy–Schwarz identity), Lemma 4.3 (exact entry-by-entry 4-term identity (4.1) and domination), and all four Eq. (D2) LMIs + $\operatorname{Tr}[X] < 4\operatorname{Tr}[X_a]\operatorname{Tr}[X_b]$ on real symmetric, complex Hermitian over $\mathbb{Q}(i)$ (via $2d \times 2d$ real-block embedding), singular/rank-deficient $S$, $\varepsilon = 0$ (including $a \ge 1/2$ constant-1 verification), and directly on the Part I $3 \times 3$ counterexample family at the exact boundary $\varepsilon' = \varepsilon^2$.
3. **Suite 3 (Part II scalar inequalities & Lemma 2.2 marginal monotonicity):** Exact rational grid verification of $(u+v-uv)^2 > uv$ and the dual trace coefficient $< 4$, plus explicit partial-trace POVM verification of Lemma 2.2 on entangled two-register measurements.
4. **Suite 4 (Part III $P_1$ SMP lower bound):** Exact rational lower bounds on $q/\sqrt{n}$ via Pinsker's inequality $1 - H(p) \ge 2(1/2 - p)^2$ across $\varepsilon_0 \in \{0, \frac{1}{100}, \frac{1}{32}, \frac{1}{16}, \frac{1}{9}, \frac{1}{5}\}$, plus exact verification of the Markov subset selection ($|S| = n/2$) and good-index mass bound (5.2).

---

## References

- D. Gavinsky, J. Kempe, O. Regev, and R. de Wolf, *"Bounded-Error Quantum State Identification and Exponential Separations in Communication Complexity"*, `arXiv:quant-ph/0511013` (2005); *Proc. 38th Annual ACM Symposium on Theory of Computing (STOC 2006)*, pp. 594–603 (`DOI:10.1145/1132516.1132602`); *SIAM Journal on Computing*, **39**(1):1–24, 2009 (`DOI:10.1137/060665798`).
- A. Nayak, *"Optimal lower bounds for quantum automata and random access codes"*, *Proc. 40th Annual IEEE Symposium on Foundations of Computer Science (FOCS 1999)*, pp. 369–376.
- A. S. Holevo, *"Bounds for the quantity of information transmitted by a quantum communication channel"*, *Problemy Peredachi Informatsii*, **9**(3):3–11, 1973.
