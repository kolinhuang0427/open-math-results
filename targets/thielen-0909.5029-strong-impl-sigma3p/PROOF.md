# Proof: Strong Implementability Lies in $\Sigma_3^P$ (Refuting the $\mathsf{PSPACE}$-Completeness Conjecture Unless $\mathsf{PH} = \Sigma_3^P = \mathsf{PSPACE}$)

**Target:** `arXiv:0909.5029v1` (*Complexity of Strong Implementability*, Clemens Thielen and Sven O. Krumke, ACAC 2009 / *EPTCS* 4, 2009, pp. 1–12, `doi:10.4204/EPTCS.4.1`, `https://arxiv.org/pdf/0909.5029v1.pdf`; VoR §1, p. 2).

## Main Theorem

**Theorem 1.** *The Strong Implementability Problem (with explicitly given $n \ge 1$, finite $X$, finite $\Theta_1,\dots,\Theta_n$, rational $V_i : X\times\Theta\to\mathbb{Q}$, rational $p : \Theta\to\mathbb{Q}_{\ge 0}$ with $\sum_\theta p(\theta)=1$ and strictly positive marginals $p_i(\theta_i) > 0$, and $f : \Theta\to X$, under pure Bayesian equilibria and unrestricted bid sets $S_i$) belongs to $\Sigma_3^P$.*

**Corollary 2.** *Strong Implementability is **not** $\mathsf{PSPACE}$-complete unless the polynomial hierarchy collapses to its third level ($\mathsf{PH} = \Sigma_3^P = \mathsf{PSPACE}$).*

*(Remark: For $n=1$, Section 3 (*The Single-Agent Scenario*, VoR pp. 11–12, Theorem 7) of *EPTCS* 4:1–12 (2009) already places the problem in $\mathsf{P}$; we include a self-contained $\mathsf{NP}$ (hence $\Sigma_3^P$) proof for $n=1$ so the entire proof requires zero external theorems beyond Farkas' lemma, Cramer's rule, and Hadamard's inequality. Also note that *EPTCS* 4:1–12 already sketches a polynomial-space algorithm `Algorithm 1` (VoR §2, p. 11) whose quantifier structure is $\exists P\;\forall\alpha\;\exists(i,h,\bar P_i,\bar\theta_i)$—our proof supplies the missing complexity conclusion, fixes two minor gaps in the paper's polyhedral proof (see §5), and proves the characterization self-containedly for all $n \ge 2$ including $n=2$.)*

---

## 1. Setup, Notation, and Encoding Length

Write $\Theta = \prod_{i=1}^n \Theta_i$ and $\Theta_{-i} = \prod_{\ell\neq i}\Theta_\ell$. For an instance $I$, let $L \ge 2$ be its binary encoding length, so in particular $n, |X|, |\Theta|, \sum_{i=1}^n |\Theta_i| \le L$ and $n |X| |\Theta| \le L$ (as in VoR §1, Definition 4, p. 3), and every rational $p(\theta)$ and $V_i(x,\theta)$ is written in lowest terms with numerator absolute value and denominator at most $2^L$. (If $L=1$, no valid instance with $n\ge 1, |X|\ge 1, |\Theta|\ge 1$ exists; pad $L\ge 2$ otherwise.)

Note that $\sum_\theta p(\theta) = 1$ implies $\Theta \neq \emptyset$ (hence every $\Theta_i \neq \emptyset$) and $X \neq \emptyset$ (since $f : \Theta \to X$). For each $i\in N$ and $\theta_i\in\Theta_i$, $p_i(\theta_i) := \sum_{\theta_{-i}\in\Theta_{-i}} p(\theta_{-i},\theta_i) > 0$, and $q_i(\theta_{-i}\mid\theta_i) := p(\theta_{-i},\theta_i)/p_i(\theta_i)$.

Define the common integer denominators:
- $D_p := \operatorname{lcm}\{\operatorname{den}(p(\theta)) : \theta \in \Theta\} \le \prod_{\theta\in\Theta} 2^L \le 2^{L^2}$, and $\tilde p(\theta) := D_p p(\theta) \in \mathbb{Z}_{\ge 0}$, so $\sum_{\theta\in\Theta} \tilde p(\theta) = D_p$ and in particular $0 \le \sum_{\theta_{-i}\in\Theta_{-i}} \tilde p(\theta_{-i},\theta_i) \le D_p$.
- $D_V := \operatorname{lcm}\{\operatorname{den}(V_i(x,\theta)) : i\in N, x\in X, \theta\in\Theta\} \le 2^{L\cdot(n|X||\Theta|)} \le 2^{L^2}$, and $\tilde V_i(x,\theta) := D_V V_i(x,\theta) \in \mathbb{Z}$, with $|\tilde V_i(x,\theta)| \le D_V \cdot 2^L$.

For a direct revelation mechanism $\Gamma_{(f,P)}$ with $P : \Theta \to \mathbb{Q}^n$, a strategy profile $\alpha = (\alpha_1,\dots,\alpha_n)$ ($\alpha_i : \Theta_i \to \Theta_i$) is a **(Bayesian) equilibrium** iff for all $i\in N$ and $\theta_i,\tilde\theta_i\in\Theta_i$,
$$U_i^{\Gamma_{(f,P)}}(\alpha_{-i},\alpha_i(\theta_i)\mid\theta_i) \ge U_i^{\Gamma_{(f,P)}}(\alpha_{-i},\tilde\theta_i\mid\theta_i).$$
Equivalently (multiplying by $p_i(\theta_i) D_p D_V > 0$):
$$\sum_{\theta_{-i}\in\Theta_{-i}} \tilde p(\theta_{-i},\theta_i)\,D_V\bigl(P_i(\alpha_{-i}(\theta_{-i}),\tilde\theta_i) - P_i(\alpha_{-i}(\theta_{-i}),\alpha_i(\theta_i))\bigr) \le \sum_{\theta_{-i}\in\Theta_{-i}} \tilde p(\theta_{-i},\theta_i)\bigl(\tilde V_i(f(\alpha_{-i}(\theta_{-i}),\alpha_i(\theta_i)),\theta) - \tilde V_i(f(\alpha_{-i}(\theta_{-i}),\tilde\theta_i),\theta)\bigr). \tag{E}$$
$\Gamma_{(f,P)}$ is **incentive compatible (IC)** iff the identity profile $\mathrm{id}$ ($\mathrm{id}_i(\theta_i)=\theta_i$) is an equilibrium. An equilibrium $\alpha$ is **bad** iff $f\circ\alpha \neq f$. A bad equilibrium $\alpha$ can be **selectively eliminated** iff there exist $i\in N$, $\bar\theta_i\in\Theta_i$, $h:\Theta_{-i}\to X$, and $\bar P_i:\Theta_{-i}\to\mathbb{Q}$ satisfying (after scaling by $p_i(\bar\theta_i)D_pD_V > 0$ and $p_i(\theta_i)D_pD_V > 0$ respectively):
$$\sum_{\theta_{-i}\in\Theta_{-i}} \tilde p(\theta_{-i},\bar\theta_i)\,D_V\bigl(P_i(\alpha_{-i}(\theta_{-i}),\alpha_i(\bar\theta_i)) - \bar P_i(\alpha_{-i}(\theta_{-i}))\bigr) < \sum_{\theta_{-i}\in\Theta_{-i}} \tilde p(\theta_{-i},\bar\theta_i)\bigl(\tilde V_i(h(\alpha_{-i}(\theta_{-i})),\theta_{-i},\bar\theta_i) - \tilde V_i(f(\alpha_{-i}(\theta_{-i}),\alpha_i(\bar\theta_i)),\theta_{-i},\bar\theta_i)\bigr), \tag{S1}$$
and for every $\theta_i\in\Theta_i$:
$$\sum_{\theta_{-i}\in\Theta_{-i}} \tilde p(\theta_{-i},\theta_i)\,D_V\bigl(\bar P_i(\theta_{-i}) - P_i(\theta_{-i},\theta_i)\bigr) \le \sum_{\theta_{-i}\in\Theta_{-i}} \tilde p(\theta_{-i},\theta_i)\bigl(\tilde V_i(f(\theta),\theta) - \tilde V_i(h(\theta_{-i}),\theta)\bigr). \tag{S2}$$
(Each inequality (E), (S1), (S2) is equivalent to the corresponding definition in VoR §1 Definition 2, p. 3, and §2 Definition 6, p. 5, because $p_i(\theta_i)D_pD_V > 0$.)

---

## 2. Self-Contained Characterization (All $n \ge 1$)

**Lemma 1 (Exact Characterization).**
*(a) For $n = 1$, $f$ is strongly implementable iff there exists $P : \Theta_1 \to \mathbb{Q}$ satisfying:*
$$D_V\bigl(P(\bar\theta) - P(\theta)\bigr) \le \tilde V_1(f(\theta),\theta) - \tilde V_1(f(\bar\theta),\theta) \quad \forall \theta,\bar\theta\in\Theta_1, \tag{1A}$$
$$D_V\bigl(P(\theta') - P(\theta)\bigr) < \tilde V_1(f(\theta),\theta) - \tilde V_1(f(\theta'),\theta) \quad \forall \theta,\theta'\in\Theta_1 \text{ with } f(\theta)\neq f(\theta'). \tag{1B}$$
*(b) For $n \ge 2$, $f$ is strongly implementable iff there exists $P : \Theta \to \mathbb{Q}^n$ such that $\Gamma_{(f,P)}$ is IC and every bad equilibrium $\alpha$ of $\Gamma_{(f,P)}$ can be selectively eliminated.*

*Proof.*
**(a) ($n=1$):** $(\Leftarrow)$ If (1A)–(1B) hold, then $\mathrm{id}$ is an equilibrium of $\Gamma_{(f,P)}$ by (1A), and any equilibrium $\alpha : \Theta_1\to\Theta_1$ satisfies $V_1(f(\alpha(\theta)),\theta) + P(\alpha(\theta)) \ge V_1(f(\theta),\theta) + P(\theta)$, forcing $f(\alpha(\theta)) = f(\theta)$ by (1B). Thus $\Gamma_{(f,P)}$ strongly implements $f$.
$(\Rightarrow)$ If $\Gamma = (S_1, g, P')$ strongly implements $f$, fix an equilibrium $\alpha^*$ (so $g\circ\alpha^* = f$) and set $P(\theta) := P'(\alpha^*(\theta))$. Inequality (1A) holds because $\alpha^*(\theta)$ maximizes utility for type $\theta$. If (1B) failed for some $\theta_0, \theta'_0$ with $f(\theta_0)\neq f(\theta'_0)$, then setting $\beta(\theta_0) := \alpha^*(\theta'_0)$ and $\beta(\theta) := \alpha^*(\theta)$ for $\theta\neq\theta_0$ would define an equilibrium of $\Gamma$ (the single agent's types optimize independently) with $g(\beta(\theta_0)) = f(\theta'_0) \neq f(\theta_0)$, contradiction.

**(b) ($n \ge 2$):**
$(\Rightarrow)$ Suppose $\Gamma = (S_1,\dots,S_n,g,P')$ strongly implements $f$. Fix an equilibrium $\alpha^*$ of $\Gamma$ (exists by definition; satisfies $g\circ\alpha^* = f$). Define $P : \Theta \to \mathbb{Q}^n$ by $P(\theta) := P'(\alpha^*(\theta))$. Construct the augmented mechanism $\bar\Gamma = (\bar S_1,\dots,\bar S_n, \bar g, \bar P)$ with disjoint unions $\bar S_i := \Theta_i \sqcup T_i$ where $T_i := S_i \setminus \operatorname{image}(\alpha_i^*)$, surjections $\phi_i : \bar S_i \to S_i$ given by $\phi_i(\theta_i) = \alpha_i^*(\theta_i)$ and $\phi_i(s_i) = s_i$ ($s_i \in T_i$), $\bar g := g\circ\phi$, and $\bar P := P'\circ\phi$.
- Since $\bar g|_\Theta = g\circ\alpha^* = f$, $\bar P|_\Theta = P$, and each $\phi_i$ is surjective, $\mathrm{id}$ is an equilibrium of $\bar\Gamma$ (deviating to $\bar s_i \in \bar S_i$ gives the same utility as deviating to $\phi_i(\bar s_i) \in S_i$ in $\Gamma$). Hence $\Gamma_{(f,P)}$ is IC.
- Let $\alpha$ be any bad equilibrium of $\Gamma_{(f,P)}$ ($f\circ\alpha \neq f$). Viewing $\alpha$ as a strategy profile in $\bar\Gamma$, $\phi\circ\alpha$ cannot be an equilibrium of $\Gamma$, because $g\circ(\phi\circ\alpha) = \bar g\circ\alpha = f\circ\alpha \neq f$. Since each $\phi_i$ is surjective, $\alpha$ is not an equilibrium of $\bar\Gamma$, so some agent $i\in N$, type $\bar\theta_i\in\Theta_i$, and bid $\bar s_i \in \bar S_i$ strictly improve $i$'s expected utility over $\alpha_i(\bar\theta_i)$ against $\alpha_{-i}$. Because $\alpha$ is an equilibrium of $\Gamma_{(f,P)}$, we cannot have $\bar s_i \in \Theta_i$; thus $\bar s_i \in T_i$. Setting $h(\theta_{-i}) := \bar g(\theta_{-i},\bar s_i)$ and $\bar P_i(\theta_{-i}) := \bar P_i(\theta_{-i},\bar s_i)$ gives (S1) (strict gain against $\alpha_{-i}$ at $\bar\theta_i$) and (S2) (no strict gain against $\mathrm{id}_{-i}$ at any $\theta_i\in\Theta_i$, since $\mathrm{id}$ is an equilibrium of $\bar\Gamma$).

$(\Leftarrow)$ Suppose $P : \Theta \to \mathbb{Q}^n$ makes $\Gamma_{(f,P)}$ IC and let $\mathcal{B}$ be the (finite) set of bad equilibria of $\Gamma_{(f,P)}$, each with a witnessing tuple $(i_\alpha, \bar\theta^\alpha, h^\alpha, \bar P^\alpha_{i_\alpha})$ satisfying (S1)–(S2). Fix any $x_0 \in X$. Define finite constants
$$B_0 := 1 + \max_{i,x,\theta} |V_i(x,\theta)| + \max_{i,\theta} |P_i(\theta)| + \max_{\alpha\in\mathcal{B},\, t_{-i_\alpha}\in\Theta_{-i_\alpha}} |\bar P^\alpha_{i_\alpha}(t_{-i_\alpha})|$$
(with the last maximum taken as $0$ if $\mathcal{B} = \emptyset$),
$$q_{\min} := \min\{q_i(\theta_{-i}\mid\theta_i) : i\in N,\, \theta\in\Theta,\, p(\theta) > 0\} > 0, \qquad M := \lceil 2B_0 / q_{\min} \rceil + 1 \in \mathbb{Z}_{>0}.$$
Define a mechanism $\bar\Gamma = (\bar S_1,\dots,\bar S_n, \bar g, \bar P)$ using an integer-game counterflag augmentation: for each $i\in N$, let
$$\bar S_i := \Theta_i \;\sqcup\; \{t_\alpha : \alpha\in\mathcal{B},\, i_\alpha = i\} \;\sqcup\; \bigl(\{c\}\times \Theta_i \times \mathbb{Z}_{\ge 1}\bigr)$$
be a disjoint union of types, **flags** $t_\alpha$, and **counterflags** $(c,\hat\theta_i,m)$. Assign rank $k(s_i) := -1$ for $s_i\in\Theta_i$, $k(t_\alpha) := 0$ for flags, and $k(c,\hat\theta_i,m) := m \ge 1$ for counterflags. For each $s = (s_1,\dots,s_n) \in \bar S$, define $(\bar g(s), \bar P(s))$ by the five mutually exclusive cases:
1. All $s_\ell \in \Theta_\ell$: $\bar g(s) := f(s)$, $\bar P(s) := P(s)$.
2. Exactly one player $i$ bids a flag $s_i = t_\alpha$ ($i_\alpha = i$) and all $\ell\neq i$ bid $s_\ell\in\Theta_\ell$: $\bar g(s) := h^\alpha(s_{-i})$, $\bar P_i(s) := \bar P^\alpha_i(s_{-i})$, and $\bar P_\ell(s) := 0$ for $\ell\neq i$.
3. Exactly one player $j$ bids a counterflag $s_j = (c,\hat\theta_j,m)$ and all $\ell\neq j$ bid $s_\ell\in\Theta_\ell$: $\bar g(s) := f(\hat\theta_j, s_{-j})$, $\bar P_j(s) := P_j(\hat\theta_j, s_{-j}) - 1$, and $\bar P_\ell(s) := 0$ for $\ell\neq j$.
4. At least two players bid outside $\Theta$, and a unique player $j$ satisfies $k(s_j) > \max_{\ell\neq j} k(s_\ell)$ (so necessarily $k(s_j) \ge 1$, i.e. $s_j$ is a counterflag): $\bar g(s) := x_0$, $\bar P_j(s) := M$, and $\bar P_\ell(s) := 0$ for $\ell\neq j$.
5. At least two players bid outside $\Theta$, and no unique player achieves $\max_\ell k(s_\ell)$: $\bar g(s) := x_0$, $\bar P_\ell(s) := 0$ for all $\ell\in N$.

We verify that $\bar\Gamma$ strongly implements $f$:
- **$\mathrm{id}$ is an equilibrium of $\bar\Gamma$ (with $\bar g\circ\mathrm{id} = f$):** Any unilateral deviation from $\mathrm{id}$ falls into Case 1 (no gain by IC), Case 2 (no gain by (S2)), or Case 3 (yields $U_j^{\Gamma_{(f,P)}}(\mathrm{id}_{-j},\hat\theta_j\mid\theta_j) - 1 < U_j^{\Gamma_{(f,P)}}(\mathrm{id}_{-j},\theta_j\mid\theta_j)$ by IC).
- **No pure-type profile $\beta$ ($\beta_i(\theta_i)\in\Theta_i$ for all $i,\theta_i$) with $f\circ\beta\neq f$ is an equilibrium:** If $\beta$ is not an equilibrium of $\Gamma_{(f,P)}$, some player has a strict deviation within $\Theta_i$ (Case 1). Otherwise $\beta\in\mathcal{B}$, and by (S1) player $i_\beta$ of type $\bar\theta^\beta$ strictly improves by deviating to $t_\beta$ (Case 2).
- **No profile $\beta$ using any bid outside $\Theta$ is an equilibrium:** Let $K := \max_{\ell\in N,\, \theta_\ell\in\Theta_\ell} k(\beta_\ell(\theta_\ell)) \ge 0$ (finite since $N$ and $\Theta$ are finite), attained at some player $\ell^*\in N$ and type $t^* \in \Theta_{\ell^*}$. Since $p_{\ell^*}(t^*) > 0$, choose $\theta^*\in\Theta$ with $\theta^*_{\ell^*} = t^*$ and $p(\theta^*) > 0$. Since $n \ge 2$, choose any $j \in N\setminus\{\ell^*\}$ and let $\theta_j^* := \theta^*_j$. Note $q_j(\theta^*_{-j}\mid\theta_j^*) \ge q_{\min}$. Consider player $j$ of type $\theta_j^*$ deviating from $s_j := \beta_j(\theta_j^*)$ to $s'_j := (c, \theta_j^*, K+1)$. For every $\theta_{-j}\in\Theta_{-j}$ with $p(\theta_{-j},\theta_j^*) > 0$, write $s_{-j} := \beta_{-j}(\theta_{-j})$:
  - If all $\ell\neq j$ have $s_\ell\in\Theta_\ell$: $(s_j, s_{-j})$ is in Case 1, 2, or 3, so old utility $\le \max|V| + \max|P| + \max|\bar P| + 1 = B_0$; $(s'_j, s_{-j})$ is in Case 3, so new utility $\ge -\max|V| - \max|P| - 1 \ge -B_0$. Utility change $\ge -2B_0$.
  - If some $\ell\neq j$ has $s_\ell\notin\Theta_\ell$ and $j$ is the unique strict maximum in Case 4 at $(s_j, s_{-j})$: since $K+1 > K \ge \max_{\ell\neq j} k(s_\ell)$, $(s'_j, s_{-j})$ is also in Case 4 with winner $j$, giving utility $V_j(x_0,\theta) + M$ both before and after. Utility change $= 0$.
  - If some $\ell\neq j$ has $s_\ell\notin\Theta_\ell$ and $j$ is *not* the unique strict maximum in Case 4 at $(s_j, s_{-j})$: then $\bar P_j(s_j, s_{-j}) = 0$ (Cases 2 or 3 with bidder $\ell \neq j$, Case 4 with winner $\neq j$, or Case 5), so old utility $\le \max|V| \le B_0$; meanwhile $(s'_j, s_{-j})$ is in Case 4 with winner $j$ (at least two players outside $\Theta$, and $K+1 > K$), giving new utility $V_j(x_0,\theta) + M \ge M - B_0$. Utility change $\ge M - 2B_0 > 0$ (as $M > 2B_0/q_{\min} \ge 2B_0$).

  Since $\theta^*_{-j}$ falls in the third subcase (as $\ell^*\neq j$ has $k(s_{\ell^*}) = K \ge 0$ and $k(s_j) \le K$), the expected utility change for type $\theta_j^*$ of player $j$ is at least
  $$q_{\min}(M - 2B_0) - (1 - q_{\min})(2B_0) = q_{\min} M - 2B_0 > 0,$$
  so $\beta$ is not an equilibrium. (Note: adding $B_0$ uniformly to all payments also keeps $\bar P \ge 0$ if nonnegative payments were ever desired.) $\square$

---

## 3. Uniform Polynomial Bit-Length Bounds

For any rational $q = a/b$ in lowest terms ($b \ge 1$), write $\mathrm{sz}(q) := \max(|a|, b)$.

**Lemma 3 (Bounded-Bit-Length Interior Point Lemma).** *Let $C \in \mathbb{Z}^{m \times d}$ and $d' \in \mathbb{Z}^m$ (with $m$ possibly exponential in $d$) have every entry bounded in absolute value by an integer $H \ge 1$. Let $\Pi := \{x \in \mathbb{R}^d : C x \le d'\}$, let $E := \{r \in [m] : C_r x = d'_r \;\forall x \in \Pi\}$, and let $I := [m] \setminus E$. If $\Pi \neq \emptyset$, then there exists $\bar x \in \mathbb{Q}^d$ such that $C_r \bar x = d'_r$ for all $r\in E$, $C_r \bar x < d'_r$ for all $r\in I$, and every entry of $\bar x$ satisfies $\mathrm{sz}(\bar x_k) \le M_1(d, H)$, where*
$$M_0(d, H) := \Bigl\lceil \bigl(\sqrt{d+2}\cdot H\bigr)^{d+1} \Bigr\rceil, \qquad M_1(d, H) := \Bigl\lceil \bigl(\sqrt{d+2}\cdot M_0(d, H)\bigr)^{d+1} \Bigr\rceil.$$
*(Note $M_0(d, H) \ge H$ and $M_1(d, H) \ge M_0(d, H) \ge 1$, independent of $m$.)*

*Proof.* Let $J \subseteq [d]$ be a maximal subset of linearly independent columns of $C$, and restrict to $\Pi_J := \{x_J \in \mathbb{R}^{|J|} : C_J x_J \le d'\}$, setting $\bar x_k := 0$ for $k\notin J$. Because every column outside $J$ is a linear combination of columns in $J$, $C_J$ achieves the exact same set of vectors $Cx$, so $\Pi_J \neq \emptyset$, $C_{r,J} x_J = d'_r$ on $\Pi_J$ for all $r\in E$, and each $r\in I$ admits some $x_J \in \Pi_J$ with $C_{r,J} x_J < d'_r$. Moreover, $\Pi_J$ is **pointed** (contains no line): if $C_J w = 0$, column independence gives $w = 0$.

- If $|J| = 0$: $C = 0$, so $\Pi \neq \emptyset$ forces $d' \ge 0$, with $d'_r > 0$ for $r\in I$. Then $\bar x = 0$ satisfies $\mathrm{sz}(0) = 1 \le M_1(d, H)$.
- If $|J| \ge 1$ and $I = \emptyset$: pick a basis $E' \subseteq E$ of size $|J|$ of the rows of $C_J$. The unique solution $\bar x_J$ to $C_{E',J} \bar x_J = d'_{E'}$ solves a $|J|\times|J|$ invertible integer system with entries $\le H$. By Cramer's rule and Hadamard's inequality, each numerator and denominator has magnitude $\le (\sqrt{|J|}\cdot H)^{|J|} \le M_0(d, H) \le M_1(d, H)$.
- If $|J| \ge 1$ and $I \neq \emptyset$: let $M_0 := M_0(d, H)$. For each $r\in I$, consider the LP
  $$\max \{u : C_J x_J \le d',\; C_{r,J} x_J + u \le d'_r,\; u \le 1\}.$$
  Its feasible region is nonempty with some $u > 0$, pointed (if $(w, \delta)$ lies in its lineality space, then $C_J w = 0$ forces $w = 0$ by column independence, and $u \le 1$ with its negation forces $\delta = 0$), and has objective bounded above by $1$. Hence its maximum $u_r^* \in (0, 1]$ is attained at a vertex $(x_J^{(r)}, u_r^*)$ solving a $(|J|+1)\times(|J|+1)$ invertible integer system whose entries have magnitude $\le H$ (the $u$-column entries lie in $\{0, 1\} \subseteq [-H, H]$). By Cramer's rule and Hadamard's inequality (each row of the augmented matrix has at most $|J|+2 \le d+2$ entries of magnitude $\le H$, so Euclidean norm $\le \sqrt{d+2}\cdot H$; and the integer determinant has absolute value $\ge 1$):
  $$\|x_J^{(r)}\|_\infty \le M_0 \qquad\text{and}\qquad u_r^* \ge 1/M_0.$$
  (Note $u_r^* = \det(M_u)/\det(M) > 0$ with nonzero integer $\det(M_u)$, so $|\det(M_u)| \ge 1$ and $|\det(M)| \le M_0$; moreover, $C_{r,J} x_J^{(r)} + u_r^* \le d'_r$ gives $d'_r - C_{r,J} x_J^{(r)} \ge u_r^* \ge 1/M_0$.)

  Now take a maximal linearly independent subset $E' \subseteq E$ of rows of $C_J$ (spanning $\{C_{r,J} : r\in E\}$), and consider the polytope in $\mathbb{R}^{|J|+1}$:
  $$\Pi^* := \bigl\{(x_J, s) : C_{r,J} x_J = d'_r \;\forall r\in E',\; C_{r,J} x_J + s \le d'_r \;\forall r\in I,\; 0 \le s \le 1,\; -M_0 \le x_k \le M_0 \;\forall k\in J\bigr\}.$$
  The average $\tilde x_J := \frac{1}{|I|}\sum_{r\in I} x_J^{(r)}$ satisfies $C_{r,J}\tilde x_J = d'_r$ for all $r\in E'$, $\|\tilde x_J\|_\infty \le M_0$, and for every $r\in I$, $d'_r - C_{r,J}\tilde x_J \ge \frac{1}{|I|} u_r^* \ge \frac{1}{|I| M_0} > 0$. Thus $(\tilde x_J, \min(1, \frac{1}{|I| M_0})) \in \Pi^*$, so $\Pi^*$ is nonempty and compact (and hence pointed). Maximizing $s$ on $\Pi^*$ attains a maximum $s^* > 0$ at some vertex $(\bar x_J, s^*)$. Every defining inequality of $\Pi^*$ has integer coefficients of magnitude $\le \max(H, M_0) = M_0$ (the $s$-column entries are in $\{0,1\}$). By Cramer's rule and Hadamard's inequality on the defining $(|J|+1)\times(|J|+1)$ integer system, every entry of $\bar x_J$ satisfies $\mathrm{sz}(\bar x_k) \le (\sqrt{|J|+2}\cdot M_0)^{|J|+1} \le M_1(d, H)$. Since $s^* > 0$, we have $C_r \bar x = d'_r$ for all $r\in E$ and $C_r \bar x \le d'_r - s^* < d'_r$ for all $r\in I$. $\square$

*(Remark: This completely avoids any dependence on the exponential number of rows $m$ and directly repairs the unsupported claim in VoR §2, p. 8, that summing $2^{\mathrm{poly}(n)}$ arbitrary rationals keeps polynomial encoding length.)*

**Lemma 4 (Polynomial-Size Witness Theorem).** *Define explicit integers depending only on $L \ge 2$:*
$$M_B := \bigl\lceil \bigl(\sqrt{L+1}\cdot 2^{L^2}\bigr)^L \bigr\rceil, \qquad H_1 := 2(L+1) M_B \cdot 2^{2L^2 + L}, \qquad B_1 := M_1(L, H_1),$$
$$H_3 := (L+2)\, B_1^{L+1} \cdot 2^{2L^2 + L}, \qquad B_3 := M_1(L, H_3).$$
*Notice $\log_2 M_B = O(L^3)$, $\log_2 H_1 = O(L^3)$, $\log_2 B_1 = O(L^5)$, $\log_2 H_3 = O(L^6)$, and $\log_2 B_3 = O(L^8)$—all polynomial in $L$.*
*(a) For $n = 1$, $f$ is strongly implementable iff (1A)–(1B) has a solution $P$ with $\mathrm{sz}(P(\theta)) \le B_1$ for all $\theta$.*
*(b) For $n \ge 2$, $f$ is strongly implementable iff there exists $P : \Theta\to\mathbb{Q}^n$ with $\mathrm{sz}(P_i(\theta)) \le B_1$ for all $i,\theta$ such that $\Gamma_{(f,P)}$ is IC and every bad equilibrium $\alpha$ of $\Gamma_{(f,P)}$ admits $(i,\bar\theta_i,h,\bar P_i)$ satisfying (S1)–(S2) with $\mathrm{sz}(\bar P_i(t_{-i})) \le B_3$ for all $t_{-i}\in\Theta_{-i}$.*

*Proof.*
**(a) ($n=1$):** Inequalities (1A)–(1B) (weakened to $\le$) form an integer system in $d = |\Theta_1| \le L$ variables with every entry bounded in absolute value by $2 D_V 2^L \le 2^{L^2 + L + 1} \le H_1$ (since $D_V \le 2^{L^2}$ and $|\tilde V_1(x,\theta)| \le D_V 2^L$). If a solution $P^*$ exists, then every strict inequality (1B) lies in $I$ (not in $E$), so Lemma 3 returns $\bar P$ satisfying (1A)–(1B) with $\mathrm{sz}(\bar P(\theta)) \le M_1(L, H_1) = B_1$.

**(b) ($n \ge 2$):** $(\Leftarrow)$ is immediate from Lemma 1(b). For $(\Rightarrow)$, let $(P^*, \{i_\alpha, \bar\theta^\alpha, h^\alpha, \bar P^{\alpha,*}\}_{\alpha\in\mathcal{B}})$ be a solution given by Lemma 1(b), where $\mathcal{E}$ is the set of equilibria of $\Gamma_{(f,P^*)}$, $\mathcal{B} = \{\alpha\in\mathcal{E} : f\circ\alpha \neq f\}$, and $\mathcal{N}$ is the set of non-equilibrium profiles. For each $\alpha\in\mathcal{N}$, fix a triple $(i_\alpha, \theta^\alpha_{i_\alpha}, \tilde\theta^\alpha_{i_\alpha})$ violating (E) strictly.

Let $x \in \mathbb{R}^d$ ($d = n|\Theta| \le L$) denote the vector $(P_i(\theta))_{i\in N,\theta\in\Theta}$, and for each $\alpha\in\mathcal{B}$ let $y^\alpha \in \mathbb{R}^{|\Theta_{-i_\alpha}|}$ denote $(\bar P^\alpha_{i_\alpha}(t_{-i_\alpha}))_{t_{-i_\alpha}\in\Theta_{-i_\alpha}}$. Write the scaled constraints (E), (S1), (S2) as:
- **Block 0** ($A^0 x \le b^0$): for each $\alpha\in\mathcal{N}$, the strict violation of (E) at $(i_\alpha, \theta^\alpha_{i_\alpha}, \tilde\theta^\alpha_{i_\alpha})$ (weakened to $\le$); and for each $\alpha\in\mathcal{E}$, all inequalities (E) for all $i,\theta_i,\tilde\theta_i$. Every coefficient in $A^0$ is an integer with magnitude $\le D_p D_V \le 2^{2L^2}$ (for $\alpha_i(\theta_i)\neq\tilde\theta_i$, the two sums hit disjoint coordinates of $P_i$, and $\sum_{\theta_{-i}}\tilde p(\theta_{-i},\theta_i) \le D_p$; for $\alpha_i(\theta_i)=\tilde\theta_i$, the row is $0\le 0$). Every entry of $b^0$ is an integer with magnitude $\le 2 D_p D_V \cdot 2^L \le 2^{2L^2 + L + 1} \le H_1$.
- **Block $\alpha$** ($\alpha\in\mathcal{B}$, $A^\alpha x + B_\alpha y^\alpha \le b^\alpha$): consists of $r_\alpha := 1 + |\Theta_{i_\alpha}| \le L + 1$ rows: row $0$ is (S1) (weakened to $\le$), and rows $\theta_i\in\Theta_{i_\alpha}$ are (S2). Every entry of $A^\alpha$ is an integer with magnitude $\le D_p D_V$; every entry of $b^\alpha$ is an integer with magnitude $\le 2 D_p D_V \cdot 2^L$; and $B_\alpha = D_V \hat B_\alpha$ where $\hat B_\alpha \in \mathbb{Z}^{r_\alpha \times |\Theta_{-i_\alpha}|}$ has entries in $[-D_p, D_p]$ (row $0$ entry at $t_{-i}$ is $-\sum_{\alpha_{-i}(\theta_{-i})=t_{-i}} \tilde p(\theta_{-i},\bar\theta^\alpha) \in [-D_p, 0]$, and row $\theta_i$ entry at $t_{-i}$ is $\tilde p(t_{-i},\theta_i) \in [0, D_p]$).

For each $\alpha\in\mathcal{B}$, define the pointed polyhedral cone
$$Q_\alpha := \{v \in \mathbb{R}_{\ge 0}^{r_\alpha} : v^T B_\alpha = 0\} = \{v \in \mathbb{R}_{\ge 0}^{r_\alpha} : \hat B_\alpha^T v = 0\}$$
(since $D_V \ge 1$). Let $\mathcal{R}_\alpha$ be a finite set of nonzero integer extreme-ray generators of $Q_\alpha$ with entries bounded by $M_B$.
- *Existence of $\mathcal{R}_\alpha$ with $\|v\|_\infty \le M_B$:* Let $v \neq 0$ generate an extreme ray of $Q_\alpha$, and let $S = \{j_0 < j_1 < \dots < j_{s-1}\} := \{k : v_k > 0\}$ ($s := |S| \ge 1$). Then $\ker((\hat B_\alpha^T)_{:,S})$ has dimension $1$ (otherwise there is a nonzero $w$ supported on $S$ not proportional to $v$, and $v \pm \varepsilon w \in Q_\alpha$ for small $\varepsilon > 0$, contradicting extremality). If $s = 1$, take $v = e_{j_0}$, $\|v\|_\infty = 1 \le M_B$. If $s \ge 2$, choose $s-1$ linearly independent rows of $(\hat B_\alpha^T)_{:,S}$ forming an $(s-1)\times s$ integer matrix $H$ with entries in $[-D_p, D_p]$, and define $v'_{j_t} := (-1)^t \det(H_{-t})$ for $t = 0,\dots,s-1$ (and $v'_k := 0$ for $k\notin S$), where $H_{-t}$ deletes the $t$-th column (0-indexed) of $H$. By cofactor expansion along a repeated row, $H v' = 0$; since $\operatorname{rank}(H) = s-1$, $v' \neq 0$, so $v'$ is a nonzero scalar multiple of $v$. Taking $\pm v' \in Q_\alpha$ gives a nonnegative integer generator whose entries satisfy (by Hadamard's inequality, $s - 1 \le r_\alpha - 1 \le L$, $D_p \le 2^{L^2}$):
  $$|v'_{j_t}| = |\det(H_{-t})| \le \bigl(\sqrt{s-1}\cdot D_p\bigr)^{s-1} \le \bigl(\sqrt{L+1}\cdot 2^{L^2}\bigr)^L \le M_B.$$

By Farkas' lemma (applied independently to each block $\alpha$, since the variables $y^\alpha$ do not couple across $\alpha$), the projection $\Pi := \{x \in \mathbb{R}^d : A^0 x \le b^0 \text{ and } \forall\alpha\in\mathcal{B}\;\exists y^\alpha : B_\alpha y^\alpha \le b^\alpha - A^\alpha x\}$ equals the integer linear system
$$\Pi = \{x \in \mathbb{R}^d : A^0 x \le b^0 \;\text{ and }\; (v^T A^\alpha) x \le v^T b^\alpha \;\;\forall\alpha\in\mathcal{B},\;\forall v\in\mathcal{R}_\alpha\}.$$
Every entry of $v^T A^\alpha$ and $v^T b^\alpha$ is an integer with magnitude at most
$$r_\alpha \cdot M_B \cdot 2 D_p D_V \cdot 2^L \le 2(L+1) M_B \cdot 2^{2L^2 + L} = H_1.$$
Thus $\Pi$ satisfies the hypotheses of Lemma 3 with $d \le L$ and $H = H_1$, and $\Pi \neq \emptyset$ since $x^* = P^* \in \Pi$. Let $\bar x = \bar P \in \mathbb{Q}^d$ be the point returned by Lemma 3: every entry satisfies $\mathrm{sz}(\bar P_i(\theta)) \le M_1(L, H_1) = B_1$, all implicit equalities $E$ hold with equality, and all non-equalities $I$ hold strictly.

We check that $\bar P$ satisfies the exact equilibrium partition and selective elimination:
1. **Same equilibrium set and IC:** Every inequality of $\mathcal{E}$ in Block 0 holds weakly at $\bar x$, so every $\alpha\in\mathcal{E}$ (including $\mathrm{id}$) remains an equilibrium of $\Gamma_{(f,\bar P)}$. Every strict violation inequality of $\mathcal{N}$ in Block 0 holds strictly at $x^*$, hence belongs to $I$, hence holds strictly at $\bar x$; thus no $\alpha\in\mathcal{N}$ is an equilibrium of $\Gamma_{(f,\bar P)}$. Therefore $\Gamma_{(f,\bar P)}$ is IC and its set of bad equilibria is **still exactly $\mathcal{B}$**.
2. **Selective elimination with $\mathrm{sz}(\bar P_i) \le B_3$:** Fix any $\alpha\in\mathcal{B}$. Because $\bar x \in \Pi$, there exists $y^\alpha$ with $B_\alpha y^\alpha \le b^\alpha - A^\alpha \bar x$. We claim there exists $y^\alpha$ making row $0$ (i.e. (S1)) **strict**. Suppose for contradiction that no such $y^\alpha$ exists; then the system
   $$(b^{\alpha,0})^T y^\alpha + s \le \beta^{\alpha,0} - a^{\alpha,0}\cdot \bar x, \qquad (b^{\alpha,\theta_i})^T y^\alpha \le \beta^{\alpha,\theta_i} - a^{\alpha,\theta_i}\cdot \bar x \;(\forall \theta_i\in\Theta_{i_\alpha}), \qquad -s \le -1$$
   is infeasible. To avoid sign ambiguity in the infeasible form, apply strong LP duality directly to the linear program
   $$\max\bigl\{s : B_\alpha y^\alpha + s e_0 \le b^\alpha - A^\alpha \bar x\bigr\},$$
   which is feasible at $s = 0$ (since $\bar x\in\Pi$) and has optimal value $s^* = 0$ (since no $s > 0$ is feasible). Strong LP duality yields $w \in \mathbb{R}_{\ge 0}^{r_\alpha}$ with $w^T B_\alpha = 0$, $w_0 = 1$, and $w^T(b^\alpha - A^\alpha \bar x) = 0$. Writing $w = \sum_t \lambda_t v^{(t)}$ with $\lambda_t > 0$ and $v^{(t)} \in \mathcal{R}_\alpha$, since $w_0 = 1 > 0$, some $v^{(t_0)}$ satisfies $v^{(t_0)}_0 > 0$. Since each $(v^{(t)})^T(b^\alpha - A^\alpha \bar x) \ge 0$ and their positive-weighted sum is $0$, we get $(v^{(t_0)})^T(b^\alpha - A^\alpha \bar x) = 0$. Thus the row $(v^{(t_0)}, \alpha)$ holds with equality at $\bar x$, so it lies in $E$ (not $I$), and must hold with equality at $x^*\in\Pi$ as well. Yet at $(x^*, y^{\alpha,*})$, row $0$ is strict and rows $\theta_i$ are weak, so since $v^{(t_0)} \ge 0$ and $v^{(t_0)}_0 > 0$,
   $$(v^{(t_0)})^T(b^\alpha - A^\alpha x^*) > (v^{(t_0)})^T B_\alpha y^{\alpha,*} = 0,$$
   a contradiction!

   Thus $B_\alpha y^\alpha \le b^\alpha - A^\alpha \bar x$ admits a solution with row $0$ strict (so row $0$ is not in the equality set of this system). Let $Q_{\bar x} := \prod_{k=1}^d \operatorname{den}(\bar x_k) \le B_1^d \le B_1^L$. Each row of $A^\alpha$ has $\ell_1$-norm at most $D_p D_V$ (since $\sum_{\theta_{-i}}\tilde p(\theta_{-i},\theta_i) \le D_p$), and $|\bar x_k| \le B_1$, so $|a^{\alpha,r}\cdot \bar x| \le D_p D_V B_1$. Multiplying the system $B_\alpha y^\alpha \le b^\alpha - A^\alpha \bar x$ by $Q_{\bar x}$ produces an integer system in $|\Theta_{-i_\alpha}| \le L$ variables whose every entry has absolute value at most
   $$Q_{\bar x} \cdot (2 D_p D_V \cdot 2^L + D_p D_V \cdot B_1) \le B_1^L \cdot (2\cdot 2^L + B_1)\cdot 2^{2L^2} \le 3\, B_1^{L+1}\cdot 2^{2L^2 + L} \le (L+2)\, B_1^{L+1}\cdot 2^{2L^2 + L} = H_3$$
   (since $L \ge 2$ and $B_1 \ge 1$). Applying Lemma 3 to this integer system yields $\bar y^\alpha \in \mathbb{Q}^{|\Theta_{-i_\alpha}|}$ satisfying row $0$ strictly, rows $\theta_i$ weakly, and $\mathrm{sz}(\bar y^\alpha_{t_{-i}}) \le M_1(L, H_3) = B_3$. $\square$

*(Remark: The LP-duality step above proves strict feasibility of row $0$ directly from $\bar x\in\operatorname{relint}(\Pi)$ without appealing to the relative-interior-of-projection lemma.)*

---

## 4. $\Sigma_3^P$ Membership Algorithm and Verifier

By Lemma 4, define polynomial-length bit-bound functions (for input length $L \ge 2$):
- $u$ encodes $P : \Theta \to \mathbb{Q}^n$ with each $P_i(\theta)$ stored as a signed numerator and positive denominator, both of magnitude $\le B_1$ (bit-length $p_1(L) = \mathrm{poly}(L)$).
- $v$ encodes a strategy profile $\alpha = (\alpha_1,\dots,\alpha_n)$ with $\alpha_i : \Theta_i \to \Theta_i$ (bit-length $p_2(L) = \mathrm{poly}(L)$).
- $w$ encodes $(i, \bar\theta_i, h, \bar P_i)$ with $i\in N$, $\bar\theta_i\in\Theta_i$, $h : \Theta_{-i}\to X$, and each $\bar P_i(t_{-i})$ stored as a signed numerator and positive denominator of magnitude $\le B_3$ (bit-length $p_3(L) = \mathrm{poly}(L)$).

Define the deterministic polynomial-time predicate $V(I, u, v, w)$:
1. Parse $I = (n, X, (\Theta_i)_{i=1}^n, (V_i)_{i=1}^n, p, f)$ and check validity ($n \ge 1$, $|X|\ge 1$, $|\Theta_i|\ge 1$, $p(\theta)\ge 0$, $\sum_\theta p(\theta)=1$, $p_i(\theta_i) > 0$ for all $i,\theta_i$). If invalid, return `0`.
2. If $n = 1$: parse $u$ as $P : \Theta_1\to\mathbb{Q}$ (with $\mathrm{sz}(P(\theta))\le B_1$); return `1` iff (1A)–(1B) hold (checked in exact integer/rational arithmetic, ignoring $v, w$).
3. ($n \ge 2$): Parse $u$ as $P : \Theta\to\mathbb{Q}^n$ (with $\mathrm{sz}(P_i(\theta))\le B_1$). Check that $\Gamma_{(f,P)}$ is IC (check (E) for $\alpha = \mathrm{id}$ for all $i\in N$, $\theta_i,\tilde\theta_i\in\Theta_i$). If parsing fails or IC fails, return `0`.
4. If $v$ does not encode a valid strategy profile $\alpha$ ($\alpha_i:\Theta_i\to\Theta_i$), return `1`.
5. Check whether $\alpha$ is an equilibrium of $\Gamma_{(f,P)}$ (test (E) for all $i\in N$, $\theta_i,\tilde\theta_i\in\Theta_i$). If not, return `1`.
6. Check whether $f\circ\alpha = f$ (test all $\theta\in\Theta$). If so, return `1`.
7. Parse $w$ as $(i, \bar\theta_i, h, \bar P_i)$ with $i\in N$, $\bar\theta_i\in\Theta_i$, $h:\Theta_{-i}\to X$, and $\mathrm{sz}(\bar P_i(t_{-i}))\le B_3$. Return `1` iff (S1) holds strictly at $\bar\theta_i$ and (S2) holds weakly for all $\theta_i\in\Theta_i$; otherwise return `0`.

**Running time:** Every step checks at most $O(n|\Theta|^2)$ rational inequalities, each summing at most $|\Theta|\le L$ terms involving entries of $P$ and $\bar P_i$ with numerator/denominator bounded by $B_1$ or $B_3$ ($\log_2 B_3 = O(L^8)$). Multiplying each inequality by the product of the at most $2L$ denominators of $P$ and $\bar P_i$ appearing in that inequality (bit-length $O(L^9)$) reduces every check to exact integer arithmetic on integers of bit-length $O(L^9)$, so every step runs in deterministic time $\mathrm{poly}(L)$.

**Correctness:**
$$I \in \mathrm{Strong Implementability} \iff \exists u\in\{0,1\}^{\le p_1(L)}\;\forall v\in\{0,1\}^{\le p_2(L)}\;\exists w\in\{0,1\}^{\le p_3(L)}\; V(I,u,v,w) = 1.$$
- For $n = 1$, $V$ ignores $v, w$ and implements Lemma 4(a).
- For $n \ge 2$:
  - $(\Rightarrow)$ By Lemma 4(b), take $u = \bar P$. Step 3 passes; for every valid $v = \alpha$ that is a bad equilibrium, Lemma 4(b) provides $w = (i,\bar\theta_i,h,\bar P_i)$ within size $p_3(L)$ passing Step 7.
  - $(\Leftarrow)$ Fix $u = P$ such that $\forall v\,\exists w\, V(I,u,v,w)=1$. Since $\Theta_i \neq \emptyset$, at least one valid $v$ exists (e.g., $\mathrm{id}$), so Step 3 must pass and $\Gamma_{(f,P)}$ is IC. For every bad equilibrium $\alpha$ of $\Gamma_{(f,P)}$, choosing $v = \alpha$ passes Steps 4–6 and forces Step 7 to return `1` for some $w = (i,\bar\theta_i,h,\bar P_i)$, so $\alpha$ can be selectively eliminated. By Lemma 1(b), $f$ is strongly implementable.

Hence $\mathrm{Strong Implementability} \in \Sigma_3^P$. If it were $\mathsf{PSPACE}$-complete, then $\mathsf{PSPACE} \subseteq \Sigma_3^P \subseteq \mathsf{PH} \subseteq \mathsf{PSPACE}$, collapsing $\mathsf{PH} = \Sigma_3^P = \mathsf{PSPACE}$. $\square$

---

## 5. Minor Technical Notes on *EPTCS* 4:1–12 (`arXiv:0909.5029v1`)

For transparency, our self-contained proof does not rely on the following minor slips noticed in the compiled VoR (`https://arxiv.org/pdf/0909.5029v1.pdf`):
1. VoR §2, p. 8 (before Def. 8, used in Proposition 3 p. 9) asserts that the sum of $2^{\mathrm{poly}(n)}$ rationals of polynomial encoding length has polynomial encoding length (false if denominators share distinct primes). For the actual extreme rays of $Q_\alpha$, each ray has at most $1+|\Theta_{i_\alpha}|\le L+1$ nonzero entries (not exponentially many), so the sum is over at most $L+1$ terms.
2. VoR §2, pp. 8–9 (Lemma 1 & Proposition 2) writes extreme rays of a direct product of cones $Q_0 \times Q_1 \times \dots \times Q_p$ as $(e_i, r_1,\dots,r_p)$ instead of single-factor rays $(e_i, 0,\dots,0)$ or $(0,\dots,r_j,\dots,0)$. Projecting block-by-block eliminates the global cone $Q$ completely.
3. VoR §2, p. 11 (`Algorithm 1`) checks all strategy profiles $\alpha$ without separately highlighting the case $\alpha = \mathrm{id}$ (IC) and concludes membership only in $\mathsf{NPSPACE} = \mathsf{PSPACE}$, missing that the nested quantifier structure is $\Sigma_3^P$.
