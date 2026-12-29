# Proof: Logic L Admits a Canonical Model

**Theorem (Open Problem in `arXiv:1306.2068v2`, `L351–355`, answered YES).** *There exists an interpretation $(\mathcal{M}, \gamma)$ of logic $L$ (in the sense of Definition `\ref{140}` and Definition `\ref{160}`) such that for all formulas $\varphi, \psi \in Fm$,*
$$(\mathcal{M}, \gamma) \vDash \varphi \equiv \psi \iff \vdash_L \varphi \equiv \psi.$$

---

## Proof

We work with the exact syntax, axiom schemes (i)–(iv), rules MP and AN, additional theorems $\varphi \vee \neg\varphi$ and SP, and algebraic semantics of `arXiv:1306.2068v2` (noting the transposed typo on `L206`, where the standard Heyting-algebra equivalence is $m \le m' \iff f_\rightarrow(m, m') = f_\top$). Write $\mathbf{2} = (\{0, 1\}, 1, 0, \rightarrow_{\mathbf{2}}, \vee_{\mathbf{2}}, \wedge_{\mathbf{2}})$ for the two-element Boolean/Heyting algebra with $0 <_{\mathbf{2}} 1$.

### Step 1: Gluing Lemma for Two Models

**Lemma 1.** *Let $\mathcal{M}_1, \mathcal{M}_2$ be models of $L$ (Definition `\ref{140}`), with carriers $M_i$, ultrafilters $\mathit{TRUE}_i$, operations $f_{\top,i}, f_{\bot,i}, f_{\rightarrow,i}, f_{\vee,i}, f_{\wedge,i}, f_{\square,i}$, and lattice orders $\le_i$. Then there exist a model $\mathcal{H}_0$ of $L$ with top element $\mathbf{1}^+$ and maps $\pi_i \colon H_0 \to M_i$ ($i \in \{1, 2\}$) such that:*
1. *$\pi_i(\mathbf{1}^+) = f_{\top,i}$ (in particular, if $\pi_i(u) \neq f_{\top,i}$ then $u \neq \mathbf{1}^+$);*
2. *Each $\pi_i$ preserves $f_\bot, f_\top, f_\vee, f_\wedge, f_\rightarrow, f_\square$ (i.e., $\pi_i$ is a homomorphism of $(\bot, \top, \vee, \wedge, \rightarrow, \square)$-algebras);*
3. *For every $(m_1, m_2) \in M_1 \times M_2$, there exists $u \in H_0$ with $\pi_1(u) = m_1$ and $\pi_2(u) = m_2$.*

*Proof.* Set $P := \{0, 1\} \times M_1 \times M_2$, let $\mathbf{1}^+$ be a fresh element not in $P$, and define $H_0 := P \cup \{\mathbf{1}^+\}$. Equip $H_0$ with the relation $\le$ defined by:
- $u \le \mathbf{1}^+$ for all $u \in H_0$, and $\mathbf{1}^+ \not\le p$ for all $p \in P$;
- $(b, m_1, m_2) \le (b', m_1', m_2') \iff (b \le_{\mathbf{2}} b') \land (m_1 \le_1 m_1') \land (m_2 \le_2 m_2')$.

Clearly $(H_0, \le)$ is a poset with greatest element $f_\top := \mathbf{1}^+$ and least element $f_\bot := \mathbf{0} := (0, f_{\bot,1}, f_{\bot,2})$. (Since each $\mathit{TRUE}_i$ is a proper filter containing $f_{\top,i}$, $M_i$ is non-empty and in fact $|M_i| \ge 2$.) Define meet and join on $H_0$ by:
- $f_\wedge(\mathbf{1}^+, u) = f_\wedge(u, \mathbf{1}^+) = u$, and $f_\wedge((b, m_1, m_2), (b', m_1', m_2')) = (b \wedge_{\mathbf{2}} b',\, f_{\wedge,1}(m_1, m_1'),\, f_{\wedge,2}(m_2, m_2'))$;
- $f_\vee(\mathbf{1}^+, u) = f_\vee(u, \mathbf{1}^+) = \mathbf{1}^+$, and $f_\vee((b, m_1, m_2), (b', m_1', m_2')) = (b \vee_{\mathbf{2}} b',\, f_{\vee,1}(m_1, m_1'),\, f_{\vee,2}(m_2, m_2'))$.

These give the greatest lower bound and least upper bound for every pair in $H_0$ (for $p, p' \in P$, their GLB in $P$ is also their GLB in $H_0$ since $\mathbf{1}^+ \not\le p$, and their LUB in $P$ is also their LUB in $H_0$ since every element of $P$ is below $\mathbf{1}^+$). Hence $(H_0, f_\top, f_\bot, f_\vee, f_\wedge)$ is a bounded lattice.

Define $f_\rightarrow \colon H_0 \times H_0 \to H_0$ by:
$$f_\rightarrow(u, v) := \begin{cases} \mathbf{1}^+ & \text{if } u \le v, \\ v & \text{if } u = \mathbf{1}^+ \text{ and } v \in P, \\ (b_u \rightarrow_{\mathbf{2}} b_v,\, f_{\rightarrow,1}(u_1, v_1),\, f_{\rightarrow,2}(u_2, v_2)) & \text{if } u = (b_u, u_1, u_2) \in P,\ v = (b_v, v_1, v_2) \in P,\ u \not\le v. \end{cases}$$

We verify that $f_\rightarrow(u, v)$ is the greatest element $w \in H_0$ satisfying $f_\wedge(u, w) \le v$:
- If $u \le v$, then for every $w \in H_0$, $f_\wedge(u, w) \le u \le v$, so the greatest such $w$ is $\mathbf{1}^+$.
- If $u = \mathbf{1}^+$ and $v \in P$, then $f_\wedge(\mathbf{1}^+, w) = w \le v$, so the greatest such $w$ is $v$.
- If $u, v \in P$ and $u \not\le v$, then $w = \mathbf{1}^+$ fails since $f_\wedge(u, \mathbf{1}^+) = u \not\le v$. For $w = (b_w, w_1, w_2) \in P$, we have $f_\wedge(u, w) \le v$ iff $b_u \wedge_{\mathbf{2}} b_w \le_{\mathbf{2}} b_v$ and $f_{\wedge,i}(u_i, w_i) \le_i v_i$ ($i = 1, 2$), which by the Heyting adjunction in $\mathbf{2}, \mathcal{M}_1, \mathcal{M}_2$ holds iff $w \le (b_u \rightarrow_{\mathbf{2}} b_v, f_{\rightarrow,1}(u_1, v_1), f_{\rightarrow,2}(u_2, v_2)) \in P$.

Thus $(H_0, f_\top, f_\bot, f_\rightarrow, f_\vee, f_\wedge)$ is a Heyting algebra. Its complement $f_\neg(u) = f_\rightarrow(u, \mathbf{0})$ satisfies $f_\neg(\mathbf{1}^+) = \mathbf{0}$, $f_\neg(\mathbf{0}) = \mathbf{1}^+$, and $f_\neg((b, m_1, m_2)) = (1 - b, f_{\neg,1}(m_1), f_{\neg,2}(m_2))$ for $(b, m_1, m_2) \in P \setminus \{\mathbf{0}\}$.

Define the subset
$$\mathit{TRUE} := \big\{(1, m_1, m_2) \mid m_1 \in M_1,\ m_2 \in M_2\big\} \cup \{\mathbf{1}^+\}.$$
Then $\mathit{TRUE}$ is non-empty ($\mathbf{1}^+ \in \mathit{TRUE}$), does not contain $\mathbf{0}$, is upward closed (if $u \in \mathit{TRUE}$ and $u \le v$, either $v = \mathbf{1}^+$ or both lie in $P$ with $1 \le_{\mathbf{2}} b_v$, so $b_v = 1$), and is closed under $f_\wedge$ (since $1 \wedge_{\mathbf{2}} 1 = 1$). Moreover, for every $u \in H_0$, $u \notin \mathit{TRUE} \iff f_\neg(u) \in \mathit{TRUE}$ (checked directly for $u = \mathbf{1}^+$, $u = \mathbf{0}$, and $u = (b, m_1, m_2) \in P \setminus \{\mathbf{0}\}$ where $b = 0 \iff 1 - b = 1$). Hence $\mathit{TRUE}$ is an ultrafilter of $\mathcal{H}_0$.

Define the projections $\pi_i \colon H_0 \to M_i$ ($i \in \{1, 2\}$) by $\pi_i(\mathbf{1}^+) := f_{\top,i}$ and $\pi_i((b, m_1, m_2)) := m_i$. Then properties (1) and (3) hold immediately (for (3), take $u = (0, m_1, m_2)$). Furthermore, $\pi_i$ preserves $f_\bot, f_\top, f_\wedge, f_\vee$ by definition, and preserves $f_\rightarrow$ in all three cases:
- If $u \le v$, then $\pi_i(u) \le_i \pi_i(v)$, so $\pi_i(f_\rightarrow(u, v)) = \pi_i(\mathbf{1}^+) = f_{\top,i} = f_{\rightarrow,i}(\pi_i(u), \pi_i(v))$.
- If $u = \mathbf{1}^+$ and $v \in P$, then $\pi_i(f_\rightarrow(\mathbf{1}^+, v)) = \pi_i(v) = f_{\rightarrow,i}(f_{\top,i}, \pi_i(v)) = f_{\rightarrow,i}(\pi_i(\mathbf{1}^+), \pi_i(v))$.
- If $u, v \in P$ and $u \not\le v$, then $\pi_i(f_\rightarrow(u, v)) = f_{\rightarrow,i}(u_i, v_i) = f_{\rightarrow,i}(\pi_i(u), \pi_i(v))$.

Finally, define $\beta \colon H_0 \to \{0, 1\}$ by $\beta(\mathbf{1}^+) := 1$ and $\beta(p) := 0$ for all $p \in P$, and define $f_\square \colon H_0 \to P \subset H_0$ by
$$f_\square(u) := \big(\beta(u),\, f_{\square,1}(\pi_1(u)),\, f_{\square,2}(\pi_2(u))\big).$$
Since $f_\square(u) \in P$ always, $\pi_i(f_\square(u)) = f_{\square,i}(\pi_i(u))$ for all $u \in H_0$ and $i \in \{1, 2\}$, completing property (2). We verify truth conditions (i)–(iv) of Definition `\ref{140}`:
- **(i) $f_\square(u) \le u$:** If $u = \mathbf{1}^+$, then $f_\square(u) \in P \le \mathbf{1}^+$. If $u = (b, m_1, m_2) \in P$, then $\beta(u) = 0 \le_{\mathbf{2}} b$ and $f_{\square,i}(m_i) \le_i m_i$ by (i) in $\mathcal{M}_i$.
- **(ii) $f_\square(f_\rightarrow(x, y)) \le f_\rightarrow(f_\square(f_\rightarrow(y, z)),\, f_\square(f_\rightarrow(x, z)))$:** Let $a = f_\square(f_\rightarrow(y, z)) \in P$ and $c = f_\square(f_\rightarrow(x, z)) \in P$. If $a \le c$, then $f_\rightarrow(a, c) = \mathbf{1}^+$, so the inequality holds trivially. Otherwise $a \not\le c$, so $f_\rightarrow(a, c)$ is computed coordinatewise in $P$. Since $f_\square(f_\rightarrow(x, y))$ also lies in $P$, it suffices to check the three coordinates:
  - Coordinate $0$ (in $\mathbf{2}$): $\beta(f_\rightarrow(x, y)) \le_{\mathbf{2}} \beta(f_\rightarrow(y, z)) \rightarrow_{\mathbf{2}} \beta(f_\rightarrow(x, z))$. Since $\beta(f_\rightarrow(u, v)) = 1 \iff u \le v$, this holds because $x \le y$ and $y \le z$ imply $x \le z$ (transitivity of $\le$).
  - Coordinate $i \in \{1, 2\}$ (in $\mathcal{M}_i$): Since $\pi_i$ preserves $f_\rightarrow$, the required inequality is $f_{\square,i}(f_{\rightarrow,i}(\pi_i(x), \pi_i(y))) \le_i f_{\rightarrow,i}(f_{\square,i}(f_{\rightarrow,i}(\pi_i(y), \pi_i(z))),\, f_{\square,i}(f_{\rightarrow,i}(\pi_i(x), \pi_i(z))))$, which is condition (ii) in $\mathcal{M}_i$ applied to $(\pi_i(x), \pi_i(y), \pi_i(z))$.
- **(iii) $f_\square(f_\vee(u, v)) \le f_\vee(f_\square(u), f_\square(v))$:** Since $f_\square(f_\vee(u, v)), f_\square(u), f_\square(v)$ all lie in $P$, the join on the right is computed coordinatewise in $P$. In coordinate $0$, $\beta(f_\vee(u, v)) = \beta(u) \vee_{\mathbf{2}} \beta(v)$ because $f_\vee(u, v) = \mathbf{1}^+ \iff u = \mathbf{1}^+ \text{ or } v = \mathbf{1}^+$. In coordinate $i \in \{1, 2\}$, since $\pi_i$ preserves $f_\vee$, we have $f_{\square,i}(\pi_i(f_\vee(u, v))) = f_{\square,i}(f_{\vee,i}(\pi_i(u), \pi_i(v))) \le_i f_{\vee,i}(f_{\square,i}(\pi_i(u)), f_{\square,i}(\pi_i(v)))$ by (iii) in $\mathcal{M}_i$.
- **(iv) $f_\square(u) \in \mathit{TRUE} \iff u = \mathbf{1}^+$:** Since $f_\square(u) \in P$, we have $f_\square(u) \in \mathit{TRUE} \iff \beta(u) = 1 \iff u = \mathbf{1}^+$.

Hence $\mathcal{H}_0 = (H_0, \mathit{TRUE}, \mathbf{1}^+, \mathbf{0}, f_\rightarrow, f_\vee, f_\wedge, f_\square)$ is a model of $L$. $\square$

*(Remark: If one restricts to the subclass of models additionally satisfying $f_\square(f_\top) = f_\top$ — a condition not imposed in `1306.2068v2` — the exact same proof goes through with $f_\square(\mathbf{1}^+) := \mathbf{1}^+$ instead of $(1, f_{\square,1}(f_{\top,1}), f_{\square,2}(f_{\top,2}))$: $\pi_i(f_\square(\mathbf{1}^+)) = f_{\top,i} = f_{\square,i}(f_{\top,i})$, (i)/(iii)/(iv) are immediate, and in (ii) the case $f_\square(f_\rightarrow(x, y)) = \mathbf{1}^+$ implies $x \le y$, where $f_\rightarrow(y, z) = \mathbf{1}^+ \implies x \le z \implies f_\square(f_\rightarrow(x, z)) = \mathbf{1}^+$, and $f_\rightarrow(y, z) \in P$ with $f_\rightarrow(x, z) \in P$ reduces coordinatewise to $f_{\square,i}(f_{\top,i}) = f_{\top,i} \le_i f_{\rightarrow,i}(f_{\square,i}(\pi_i(y)\to_i\pi_i(z)), f_{\square,i}(\pi_i(x)\to_i\pi_i(z)))$ by (ii) in $\mathcal{M}_i$.)*

---

### Step 2: $\square$-Disjunction Property of $L$

**Corollary 2.** *For every $n \ge 1$ and all formulas $\varphi_1, \dots, \varphi_n \in Fm$, if $\vdash_L \square\varphi_1 \vee \dots \vee \square\varphi_n$, then $\vdash_L \square\varphi_i$ for some $i \in \{1, \dots, n\}$.*

*Proof.* First consider $n = 2$. Suppose $\nvdash_L \square\varphi_1$ and $\nvdash_L \square\varphi_2$. By Completeness (Corollary `\ref{350}`), there exist interpretations $(\mathcal{M}_1, \gamma_1)$ and $(\mathcal{M}_2, \gamma_2)$ such that $(\mathcal{M}_i, \gamma_i) \nvDash \square\varphi_i$ for $i = 1, 2$; by Definition `\ref{140}`(iv), $\gamma_i(\varphi_i) \neq f_{\top,i}$. Let $\mathcal{H}_0$ and $\pi_1, \pi_2$ be given by Lemma 1. Define an assignment $\gamma \colon V \to H_0$ by $\gamma(x) := (0, \gamma_1(x), \gamma_2(x))$. Since each $\pi_i$ preserves $\bot, \vee, \wedge, \rightarrow, \square$ and $\pi_i(\gamma(x)) = \gamma_i(x)$ for all $x \in V$, structural induction on formulas yields $\pi_i(\gamma(\alpha)) = \gamma_i(\alpha)$ for every $\alpha \in Fm$ and $i \in \{1, 2\}$. In particular, $\pi_i(\gamma(\varphi_i)) = \gamma_i(\varphi_i) \neq f_{\top,i} = \pi_i(\mathbf{1}^+)$, so $\gamma(\varphi_i) \neq \mathbf{1}^+$ for both $i = 1, 2$. By condition (iv) of $\mathcal{H}_0$, $\gamma(\square\varphi_i) = f_\square(\gamma(\varphi_i)) \notin \mathit{TRUE}$ for $i = 1, 2$. Since $\mathit{TRUE}$ is an ultrafilter (hence prime), $\gamma(\square\varphi_1 \vee \square\varphi_2) = f_\vee(\gamma(\square\varphi_1), \gamma(\square\varphi_2)) \notin \mathit{TRUE}$, i.e., $(\mathcal{H}_0, \gamma) \nvDash \square\varphi_1 \vee \square\varphi_2$. By Soundness (Theorem `\ref{240}`), $\nvdash_L \square\varphi_1 \vee \square\varphi_2$.

Next note that for any $\alpha, \beta \in Fm$, $\vdash_L (\square\alpha \vee \square\beta) \rightarrow \square(\alpha \vee \beta)$: indeed, $\alpha \rightarrow (\alpha \vee \beta)$ and $\beta \rightarrow (\alpha \vee \beta)$ are IPC tautologies (axiom scheme (i)); applying AN, modal law $K$ (Lemma `\ref{124}`), and MP yields $\vdash_L \square\alpha \rightarrow \square(\alpha \vee \beta)$ and $\vdash_L \square\beta \rightarrow \square(\alpha \vee \beta)$, whence IPC $\vee$-elimination yields $\vdash_L (\square\alpha \vee \square\beta) \rightarrow \square(\alpha \vee \beta)$. By induction on $k \ge 1$ (associating disjunctions to the left), $\vdash_L (\square\varphi_1 \vee \dots \vee \square\varphi_k) \rightarrow \square(\varphi_1 \vee \dots \vee \varphi_k)$, and conversely applying axiom (iv) and monotonicity of $\vee$ repeatedly yields $\vdash_L \square(\varphi_1 \vee \dots \vee \varphi_k) \rightarrow (\square\varphi_1 \vee \dots \vee \square\varphi_k)$.

We now prove the corollary by induction on $n \ge 1$. For $n = 1$ the claim is trivial. For $n \ge 2$, suppose $\vdash_L (\square\varphi_1 \vee \dots \vee \square\varphi_{n-1}) \vee \square\varphi_n$. By the implication above and IPC, $\vdash_L \square(\varphi_1 \vee \dots \vee \varphi_{n-1}) \vee \square\varphi_n$. By the $n = 2$ case, either $\vdash_L \square\varphi_n$ (done), or $\vdash_L \square(\varphi_1 \vee \dots \vee \varphi_{n-1})$. In the latter case, the converse implication gives $\vdash_L \square\varphi_1 \vee \dots \vee \square\varphi_{n-1}$, so the induction hypothesis yields $\vdash_L \square\varphi_i$ for some $i \in \{1, \dots, n - 1\}$. $\square$

---

### Step 3: Consistency of $S := \{\neg\square\varphi \mid \varphi \in Fm,\ \nvdash_L \square\varphi\}$

**Lemma 3.** *The set $S := \{\neg\square\varphi \mid \varphi \in Fm,\ \nvdash_L \square\varphi\}$ is consistent in $L$.*

*Proof.* First observe that $L$ is consistent: the two-element Boolean algebra $(\{0, 1\}, \{1\}, 1, 0, \rightarrow_{\mathbf{2}}, \vee_{\mathbf{2}}, \wedge_{\mathbf{2}}, \mathrm{id}_{\mathbf{2}})$ trivially satisfies Definition `\ref{140}`(i)–(iv) and falsifies $\bot$, so $\nvdash_L \bot$ by Soundness (Theorem `\ref{240}`).

Suppose for contradiction that $S \vdash_L \bot$. Because derivations are finite, there exist $n \ge 0$ and $\varphi_1, \dots, \varphi_n \in Fm$ with $\nvdash_L \square\varphi_i$ ($1 \le i \le n$) such that $\{\neg\square\varphi_1, \dots, \neg\square\varphi_n\} \vdash_L \bot$. Since $\nvdash_L \bot$, we have $n \ge 1$. Repeated application of the Deduction Theorem gives
$$\vdash_L \neg\square\varphi_1 \rightarrow (\neg\square\varphi_2 \rightarrow \dots \rightarrow (\neg\square\varphi_n \rightarrow \bot)\dots).$$
Since $L$ contains all classical propositional tautologies (IPC together with all theorems $\alpha \vee \neg\alpha$ derives $(\neg A_1 \to \dots \to (\neg A_n \to \bot)\dots) \to (A_1 \vee \dots \vee A_n)$), Modus Ponens yields $\vdash_L \square\varphi_1 \vee \dots \vee \square\varphi_n$. By Corollary 2, $\vdash_L \square\varphi_i$ for some $i \in \{1, \dots, n\}$, contradicting the choice of $\varphi_i$. Hence $S$ is consistent. $\square$

---

### Step 4: Construction of the Canonical Model

By Lemma 3 and Zorn's Lemma (or Lindenbaum's construction on the countable set $Fm$), extend $S$ to a maximally consistent set (maximal theory) $\Phi \subseteq Fm$ of $L$.

Define the relation $\approx_0$ on $Fm$ by
$$\varphi \approx_0 \psi :\iff \vdash_L \varphi \equiv \psi.$$
By the exact same argument as Lemma `\ref{320}` (with $\emptyset$ in place of $\Phi$):
- Reflexivity follows from IPC tautology $\varphi \to \varphi$ and AN (plus $\wedge$-introduction);
- Symmetry follows from commutativity of $\wedge$ in $\varphi \equiv \psi := \square(\varphi \to \psi) \wedge \square(\psi \to \varphi)$;
- Transitivity follows from two applications of axiom (iii) and MP;
- Congruence for $*\in\{\vee, \wedge, \to\}$ and $\square$ follows from SP and MP (picking distinct fresh variables $x, y \in V$ not occurring in $\varphi_1, \psi_2$).

Write $\overline{\varphi}$ for the equivalence class of $\varphi \in Fm$ modulo $\approx_0$, and define:
- $M := \{\overline{\varphi} \mid \varphi \in Fm\}$,
- $\mathit{TRUE} := \{\overline{\varphi} \mid \varphi \in \Phi\}$,
- $f_\top := \overline{\top}$, $f_\bot := \overline{\bot}$, $f_\square(\overline{\varphi}) := \overline{\square\varphi}$, and $f_*(\overline{\varphi}, \overline{\psi}) := \overline{\varphi * \psi}$ for $* \in \{\vee, \wedge, \to\}$.

These operations are well-defined by congruence. Moreover, membership in $\mathit{TRUE}$ is well-defined: if $\varphi \approx_0 \psi$, then $\vdash_L \square(\varphi \to \psi) \wedge \square(\psi \to \varphi)$, so by axiom (ii) and MP, $\vdash_L \varphi \to \psi$ and $\vdash_L \psi \to \varphi$; since $\Phi$ is deductively closed, $\varphi \in \Phi \iff \psi \in \Phi$. Thus $\overline{\varphi} \in \mathit{TRUE} \iff \varphi \in \Phi$ for every $\varphi \in Fm$.

We verify that $\mathcal{M} = (M, \mathit{TRUE}, f_\top, f_\bot, f_\to, f_\vee, f_\wedge, f_\square)$ is a model of $L$ (Definition `\ref{140}`):
1. **Heyting algebra:** Every equational axiom $s(\vec{x}) = t(\vec{x})$ characterizing Heyting algebras corresponds to an IPC tautology $s(\vec{x}) \leftrightarrow t(\vec{x})$. For any substitution $\vec{x} := \vec{\varphi}$ ($\varphi_j \in Fm$), $s(\vec{\varphi}) \leftrightarrow t(\vec{\varphi})$ is a substitution-instance of an IPC tautology (scheme (i)), so AN gives $\vdash_L \square(s(\vec{\varphi}) \leftrightarrow t(\vec{\varphi}))$; by Lemma `\ref{126}`, $\vdash_L s(\vec{\varphi}) \equiv t(\vec{\varphi})$, i.e., $s^{\mathcal{M}}(\overline{\vec{\varphi}}) = t^{\mathcal{M}}(\overline{\vec{\varphi}})$. (Even if AN is restricted to a fixed basis of IPC axiom schemes, repeating Lemma `\ref{130}`'s induction on the IPC derivation of $s(\vec{x}) \leftrightarrow t(\vec{x})$ instantiated with $\vec{\varphi}$ yields the same result.) Hence $(M, f_\top, f_\bot, f_\to, f_\vee, f_\wedge)$ is a Heyting algebra, with lattice order characterized by
   $$\overline{\varphi} \le \overline{\psi} \iff f_\to(\overline{\varphi}, \overline{\psi}) = f_\top \iff \vdash_L (\varphi \to \psi) \equiv \top \iff \vdash_L \square(\varphi \to \psi),$$
   using Lemma `\ref{124}` for the last equivalence.
2. **Ultrafilter $\mathit{TRUE}$:** Since $\vdash_L \top$, we have $\top \in \Phi$ and hence $f_\top \in \mathit{TRUE}$ (non-empty). Since $\Phi$ is consistent, $\bot \notin \Phi$, so $f_\bot \notin \mathit{TRUE}$. If $\overline{\varphi} \in \mathit{TRUE}$ and $\overline{\varphi} \le \overline{\psi}$, then $\varphi \in \Phi$ and $\vdash_L \square(\varphi \to \psi)$, so $\vdash_L \varphi \to \psi$ (axiom (ii) + MP), giving $\psi \in \Phi$ and $\overline{\psi} \in \mathit{TRUE}$. If $\overline{\varphi}, \overline{\psi} \in \mathit{TRUE}$, then $\varphi, \psi \in \Phi$, so $\varphi \wedge \psi \in \Phi$ (IPC + MP) and $f_\wedge(\overline{\varphi}, \overline{\psi}) = \overline{\varphi \wedge \psi} \in \mathit{TRUE}$. Finally, for every $\overline{\varphi} \in M$, maximality and consistency of $\Phi$ (together with $\varphi \vee \neg\varphi$ and ex falso) yield $\overline{\varphi} \notin \mathit{TRUE} \iff \varphi \notin \Phi \iff \neg\varphi \in \Phi \iff f_\neg(\overline{\varphi}) \in \mathit{TRUE}$. Thus $\mathit{TRUE}$ is an ultrafilter.
3. **Truth conditions (i)–(iii):** For any $\varphi, \psi, \chi \in Fm$, each of
   - $\square\varphi \to \varphi$ (scheme (ii)),
   - $\square(\varphi \to \psi) \to (\square(\psi \to \chi) \to \square(\varphi \to \chi))$ (scheme (iii)),
   - $\square(\varphi \vee \psi) \to (\square\varphi \vee \square\psi)$ (scheme (iv))
   is an axiom, so AN yields $\vdash_L \square(\text{axiom})$, which by Lemma `\ref{124}` means its equivalence class equals $f_\top$. Translating via $\overline{\alpha} \le \overline{\beta} \iff \overline{\alpha \to \beta} = f_\top$ yields conditions (i), (ii), and (iii) of Definition `\ref{140}` verbatim.
4. **Truth condition (iv):** For any $\varphi \in Fm$:
   - If $\overline{\varphi} = f_\top = \overline{\top}$, then $\vdash_L \varphi \equiv \top$, so by Lemma `\ref{124}`, $\vdash_L \square\varphi$. Since $\Phi$ is deductively closed, $\square\varphi \in \Phi$, hence $f_\square(\overline{\varphi}) = \overline{\square\varphi} \in \mathit{TRUE}$.
   - If $\overline{\varphi} \neq f_\top = \overline{\top}$, then $\nvdash_L \varphi \equiv \top$, so by Lemma `\ref{124}`, $\nvdash_L \square\varphi$. Thus $\neg\square\varphi \in S \subseteq \Phi$. Since $\Phi$ is consistent, $\square\varphi \notin \Phi$, and by well-definedness of $\mathit{TRUE}$ we get $f_\square(\overline{\varphi}) = \overline{\square\varphi} \notin \mathit{TRUE}$.

Hence $\mathcal{M}$ is a model of $L$. Finally, define the assignment $\gamma \colon V \to M$ by $\gamma(x) := \overline{x}$. By straightforward structural induction on formulas, $\gamma(\varphi) = \overline{\varphi}$ for every $\varphi \in Fm$ (base cases $\bot$ and $x \in V$ hold by definition; inductive steps for $\vee, \wedge, \to, \square$ hold by definition of $f_*, f_\square$). Therefore, by Theorem `\ref{180}`, for all $\varphi, \psi \in Fm$:
$$(\mathcal{M}, \gamma) \vDash \varphi \equiv \psi \iff \gamma(\varphi) = \gamma(\psi) \iff \overline{\varphi} = \overline{\psi} \iff \vdash_L \varphi \equiv \psi.$$
Thus $(\mathcal{M}, \gamma)$ is a canonical model of logic $L$. $\blacksquare$
