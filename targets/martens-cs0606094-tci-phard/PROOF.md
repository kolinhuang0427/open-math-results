# $\mathsf{NL}$-Completeness of $TC^i[\mathcal{T}_{nd,uc}, \mathrm{DTD}(\mathrm{SL})]$ and $TC^i[\mathcal{T}_{nd,bc}, \mathrm{DTD}(\mathrm{SL})]$

We settle the open problem in §Conclusion (`conclusion.tex`, `L24–25`) of W. Martens, F. Neven, and M. Gyssens, *On Typechecking Top-Down XML Transformations: Fixed Input or Output Schemas* (`arXiv:cs/0606094v1`; *Information and Computation* 206(7):806–827, July 2008):

> **Main Theorem.**
> 1. For every fixed input schema $d_{\mathrm{in}} \in \mathrm{DTD}(\mathrm{SL})$, the typechecking problem $TC^i[\mathcal{T}_{nd,uc}, \mathrm{DTD}(\mathrm{SL})]$ belongs to $\mathsf{NL}$ (and hence so does its restriction $TC^i[\mathcal{T}_{nd,bc}, \mathrm{DTD}(\mathrm{SL})]$).
> 2. There exists a fixed input schema $d_{\mathrm{in}} \in \mathrm{DTD}(\mathrm{SL})$ (over the 2-letter alphabet $\Sigma = \{r, a\}$) for which $TC^i[\mathcal{T}_{nd,bc}, \mathrm{DTD}(\mathrm{SL})]$ and $TC^i[\mathcal{T}_{nd,uc}, \mathrm{DTD}(\mathrm{SL})]$ are both $\mathsf{NL}$-complete.
>
> In particular, neither $TC^i[\mathcal{T}_{nd,uc}, \mathrm{DTD}(\mathrm{SL})]$ nor $TC^i[\mathcal{T}_{nd,bc}, \mathrm{DTD}(\mathrm{SL})]$ is $\mathsf{P}$-hard unless $\mathsf{NL} = \mathsf{P}$.

**Core insight.** In the proof of Theorem `theo:nd,c,sl` (`fixed-schema.tex`, `L358–496`), the authors reduce non-typechecking to integer feasibility of a Boolean combination $\Phi = \Phi_1 \wedge \neg \Phi_2$ of linear (in)equalities in a constant number of variables $s$, and invoke Lenstra's algorithm for integer programming in fixed dimension to obtain $\mathsf{P}$. Although the thresholds $i$ in $d_{\mathrm{out}}(b)$ are encoded in **binary** (so solutions $z^* \in \mathbb{N}^s$ may require $\Theta(n)$ bits), the linear **constraint coefficients** $k_j^c$ and $k^c$ are bounded by $|T|^2$ (i.e., $O(\log |T|)$ bits!). A self-contained proximity lemma shows that any feasible sign-cell polyhedron $P_C$ has an integer point $z^*$ within $\ell_\infty$-distance $< s(s-1)!M^{s-1} = \mathrm{poly}(|T|)$ of a rational vertex $v = A_B^{-1} b_B$ of $P_C$. This lets an $\mathsf{NL}$ machine guess only the $s$ defining hyperplanes $B$ and an $O(\log |T|)$-bit integer offset $d$, evaluate $\Phi_1(z^*) \wedge \neg \Phi_2(z^*)$ in deterministic logspace $\mathsf{L}$, and conclude via $\mathsf{coNL} = \mathsf{NL}$.

---

## 1. Self-Contained Pointed Cone Integer Proximity Lemma

**Lemma 1 (Pointed Cone Integer Proximity).**
Let $s \ge 1$ and $M \ge 1$ be integers, let $A \in \mathbb{Z}^{m \times s}$ with $|A_{i,j}| \le M$ for all $i, j$, and let $b \in \mathbb{Z}^m$. Suppose the rows of $Ax \le b$ include the $s$ non-negativity inequalities $-x_j \le 0$ for $j = 1, \dots, s$ (so $P := \{x \in \mathbb{R}^s : Ax \le b\} \subseteq \mathbb{R}_{\ge 0}^s$). Set
$$\Delta_0 := (s-1)! \cdot M^{s-1}$$
(with $0! \cdot M^0 = 1$). If $P \cap \mathbb{Z}^s \neq \emptyset$, then $P$ possesses a vertex $v \in P$ (the unique solution of $s$ linearly independent rows $A_B v = b_B$ of $Ax \le b$), and there exists $z^* \in P \cap \mathbb{Z}^s$ such that
$$\|z^* - v\|_\infty < s \cdot \Delta_0.$$

*Proof.*
1. **Existence of a vertex $v$.** Since $P$ is non-empty and $P \subseteq \mathbb{R}_{\ge 0}^s$, $P$ contains no line: if $x + t d \in P$ for all $t \in \mathbb{R}$, then $x_j + t d_j \ge 0$ for all $t \in \mathbb{R}$, forcing $d_j = 0$ for all $j$. Thus $P$ is a non-empty pointed polyhedron, so it has at least one vertex $v \in P$, which is the unique solution $A_B v = b_B$ of some $s$ linearly independent inequalities $B$ of $Ax \le b$ (with $\det(A_B) \neq 0$).

2. **Sign-partition cone $K$.** Fix any $z_0 \in P \cap \mathbb{Z}^s$. If $z_0 = v$, take $z^* := z_0$ ($\|z^* - v\|_\infty = 0 < s \Delta_0$). Otherwise write $a_i$ for the $i$-th row of $A$, partition $\{1, \dots, m\} = I^+ \sqcup I^-$ via
   $$I^+ := \{i : a_i (z_0 - v) > 0\}, \qquad I^- := \{i : a_i (z_0 - v) \le 0\},$$
   and define the polyhedral cone
   $$K := \{y \in \mathbb{R}^s : a_i y \ge 0 \text{ for all } i \in I^+, \quad a_i y \le 0 \text{ for all } i \in I^-\}.$$
   Then $z_0 - v \in K$. Moreover, $K$ is pointed: for each $j \in \{1, \dots, s\}$, the row $-e_j$ appears in $A$, so $K$ enforces either $-y_j \ge 0$ or $-y_j \le 0$; hence $y \in K$ and $-y \in K$ imply $y_j = 0$ for all $j$, i.e., $y = 0$.

3. **Bounded integer extreme-ray generators.** By the Minkowski–Weyl theorem for pointed polyhedral cones and Carathéodory's theorem, there exist $1 \le q \le s$, scalars $\lambda_1, \dots, \lambda_q > 0$, and extreme-ray vectors $u_1, \dots, u_q \in K \setminus \{0\}$ such that $z_0 - v = \sum_{r=1}^q \lambda_r u_r$.

   For each extreme ray $\mathbb{R}_{\ge 0} u_r$ of $K \subseteq \mathbb{R}^s$, the active constraints $\{a_i : a_i u_r = 0\}$ have rank $s - 1$. Choose $s - 1$ linearly independent rows $a_{i_1}, \dots, a_{i_{s-1}}$ among them, form the $(s-1) \times s$ integer matrix $H$, and define $w_r \in \mathbb{Z}^s$ by
   $$(w_r)_j := (-1)^j \det(H_{-j}) \qquad (j = 1, \dots, s),$$
   where $H_{-j}$ is obtained from $H$ by deleting column $j$ (for $s = 1$, set $w_r := 1$). Then:
   - $w_r \in \mathbb{Z}^s \setminus \{0\}$ (since $\operatorname{rank}(H) = s - 1$, some $(s-1) \times (s-1)$ minor is nonzero);
   - for each row $a$ of $H$, cofactor expansion along the first row of the singular $s \times s$ matrix $\binom{a}{H}$ gives $0 = \sum_{j=1}^s (-1)^{1+j} a_j \det(H_{-j}) = -a \cdot w_r$, so $w_r \in \ker(H)$;
   - since $\dim(\ker H) = 1$, $w_r$ is a nonzero scalar multiple of $u_r$; replacing $w_r$ by $-w_r$ if necessary, we have $w_r = \gamma_r u_r$ with $\gamma_r > 0$, so $w_r \in K \cap \mathbb{Z}^s$;
   - by the Leibniz expansion of $\det(H_{-j})$, $|(w_r)_j| \le (s-1)! \cdot M^{s-1} = \Delta_0$ for all $j$, so $\|w_r\|_\infty \le \Delta_0$.

4. **Fractional rounding.** Set $\mu_r := \lambda_r / \gamma_r > 0$, so $z_0 - v = \sum_{r=1}^q \mu_r w_r$, and define
   $$z^* := z_0 - \sum_{r=1}^q \lfloor \mu_r \rfloor w_r = v + \sum_{r=1}^q (\mu_r - \lfloor \mu_r \rfloor) w_r.$$
   - **Integrality:** $z^* \in \mathbb{Z}^s$ because $z_0, w_r \in \mathbb{Z}^s$ and $\lfloor \mu_r \rfloor \in \mathbb{Z}$.
   - **Feasibility:** For every $i \in I^+$, since $w_r \in K$ gives $a_i w_r \ge 0$ and $\lfloor \mu_r \rfloor \ge 0$,
     $$a_i z^* = a_i z_0 - \sum_{r=1}^q \lfloor \mu_r \rfloor (a_i w_r) \le a_i z_0 \le b_i.$$
     For every $i \in I^-$, since $w_r \in K$ gives $a_i w_r \le 0$ and $\mu_r - \lfloor \mu_r \rfloor \ge 0$,
     $$a_i z^* = a_i v + \sum_{r=1}^q (\mu_r - \lfloor \mu_r \rfloor) (a_i w_r) \le a_i v \le b_i.$$
     Hence $z^* \in P \cap \mathbb{Z}^s$.
   - **Proximity:** Since $0 \le \mu_r - \lfloor \mu_r \rfloor < 1$ and $q \le s$,
     $$\|z^* - v\|_\infty \le \sum_{r=1}^q (\mu_r - \lfloor \mu_r \rfloor) \|w_r\|_\infty < q \cdot \Delta_0 \le s \cdot \Delta_0. \qquad \square$$

**Corollary 1.1 (Integer offset around $\lfloor v \rfloor$).**
Writing $\lfloor v \rfloor := (\lfloor v_1 \rfloor, \dots, \lfloor v_s \rfloor) \in \mathbb{Z}^s$ and $d := z^* - \lfloor v \rfloor \in \mathbb{Z}^s$, we have $d_j \in \{-s\Delta_0 + 1, \dots, s\Delta_0\}$ for every $j = 1, \dots, s$ (since $0 \le v_j - \lfloor v_j \rfloor < 1$ and $-s\Delta_0 < z^*_j - v_j < s\Delta_0$ give $-s\Delta_0 < d_j < s\Delta_0 + 1$).

*(Note: Lemma 1 is completely self-contained and requires no LP optimality assumption—any vertex $v$ of $P$ suffices.)*

---

## 2. Membership: $TC^i[\mathcal{T}_{nd,uc}, \mathrm{DTD}(\mathrm{SL})] \in \mathsf{NL}$

Fix an input schema $(d_{\mathrm{in}}, s_{\mathrm{in}}) \in \mathrm{DTD}(\mathrm{SL})$ over its fixed input alphabet $\Sigma_{\mathrm{in}}$. Because $d_{\mathrm{in}}$ is fixed (`fixed-schema.tex`, `L48–50`), the constant $s := |\Sigma_{\mathrm{in}}|$, the reduced version of $d_{\mathrm{in}}$, and the maximum integer constant $k$ appearing in any SL-formula of $d_{\mathrm{in}}$ are all hardcoded constants independent of the input $(T, d_{\mathrm{out}})$. Write $\Sigma_{\mathrm{in}} = \{a_1, \dots, a_s\}$. If $L(d_{\mathrm{in}}) = \emptyset$, accept immediately. (Note: `fixed-schema.tex:450–454` lists only symbols syntactically occurring in $d_{\mathrm{in}}(a)$; taking $\{a_1, \dots, a_s\} = \Sigma_{\mathrm{in}}$ ensures symbols unconstrained by $d_{\mathrm{in}}(a)$ are also included, with no constraint in $\Phi_1$ beyond $x_{a_j} \ge 0$, while symbols in $\Sigma_{\mathrm{out}} \setminus \Sigma_{\mathrm{in}}$ cannot appear in any tree in $L(d_{\mathrm{in}})$.)

Let $(T, (d_{\mathrm{out}}, s_{\mathrm{out}}))$ be the input, of total encoding size $n := |T| + |d_{\mathrm{out}}| + |d_{\mathrm{in}}|$. Note that:
- $T = (Q_T, \Sigma, q_T^0, R_T)$ is deterministic and non-deleting (`definitions.tex`, `L480–482, L663–666`).
- Every integer threshold $i$ in any SL-formula $d_{\mathrm{out}}(b)$ is written in binary (`definitions.tex`, `L306–307`), so $0 \le i < 2^n$; likewise $k + 1 \le 2^n$ (since $k \le 2^{|d_{\mathrm{in}}|}$).
- By the proof of Theorem `theo:nd,c,sl` (`fixed-schema.tex`, `L371–496`), $T$ does **not** typecheck with respect to $(d_{\mathrm{in}}, d_{\mathrm{out}})$ iff either:
  - **(Root check)** `rhs(q_T^0, s_in)` is empty or its root label differs from $s_{\mathrm{out}}$ (checkable in $\mathsf{L}$); or
  - **(Counterexample)** there exist a reachable pair $(q, a) \in RP$, a $\Sigma$-labeled node $u \in \mathrm{Dom}(\mathrm{rhs}(q, a))$ labeled $b$ with children $z_0 q_1 z_1 \cdots q_r z_r$ ($z_\ell \in \Sigma^*$, $q_\ell \in Q_T$), and a representative $w = a_1^{m_1} \cdots a_s^{m_s}$ ($0 \le m_j \le k + 1$) with $w \models d_{\mathrm{in}}(a)$, such that the formula $\Phi = \Phi_1 \wedge \neg \Phi_2$ has an integer solution $z \in \mathbb{N}^s$, where:
    - $\Phi_1(x) := \bigwedge_{m_j = k+1} (x_j \ge k+1) \wedge \bigwedge_{m_j \le k} (x_j = m_j)$ (enforcing $w' \equiv_{d_{\mathrm{in}}(a)} w$, hence $w' \models d_{\mathrm{in}}(a)$ by Lemma `lem:SL-equiv` for $w' = a_1^{x_1} \cdots a_s^{x_s}$);
    - $\Phi_2(x)$ is obtained from $d_{\mathrm{out}}(b)$ by replacing each atom $c^{=i}$ (resp. $c^{\ge i}$) with $\sum_{j=1}^s k_j^c x_j + k^c = i$ (resp. $\ge i$), where
      $$k^c := \#_c(z_0 \cdots z_r) \le |T|, \qquad k_j^c := \#_c(q_1[a_j] \cdots q_r[a_j]) \le |T|^2,$$
      and $q_\ell[a_j] = \mathrm{top}(\mathrm{rhs}(q_\ell, a_j))$ (or $\varepsilon$ if $(q_\ell, a_j)$ has no rule in $R_T$).

Set $M := \max(1, |T|^2)$ and $\Delta_0 := (s - 1)! \cdot M^{s-1}$ (for $s \ge 1$). Since $s$ is a constant, $M$, $\Delta_0$, $s \Delta_0$, and $s! M^s$ are all polynomial in $|T|$, hence fit in $O(\log n)$ bits.

### $\mathsf{NL}$ Algorithm for Non-Typechecking

By Immerman–Szelepcsényi ($\mathsf{coNL} = \mathsf{NL}$), it suffices to decide **non-typechecking** in $\mathsf{NL}$:

1. **Root check:** If `rhs(q_T^0, s_in)` is empty or its root label $\neq s_{\mathrm{out}}$, accept.
2. **Guess $(q, a) \in RP$:** Maintain only the current pair $(q', a') \in Q_T \times \Sigma_{\mathrm{in}}$ and a step counter $0 \le \text{cnt} < |Q_T| \cdot s$ ($O(\log n)$ bits). Start at $(q_T^0, s_{\mathrm{in}})$. At each step, nondeterministically either stop at $(q, a) := (q', a')$, or pick a state $q''$ occurring as a leaf of `rhs(q', a')` and a symbol $a'' \in \Sigma_{\mathrm{in}}$ occurring in some string of $L(d_{\mathrm{in}}(a'))$ (a hardcoded $O(1)$ check since $d_{\mathrm{in}}$ is fixed and reduced), and advance to $(q'', a'')$.
3. **Guess node $u$ and representative $w$:** Nondeterministically pick a $\Sigma$-labeled node $u \in \mathrm{Dom}(\mathrm{rhs}(q, a))$ (pointer of $O(\log n)$ bits), let $b := \mathrm{lab}(u)$, and guess $(m_1, \dots, m_s) \in \{0, \dots, k+1\}^s$ ($O(1)$ bits) such that $a_1^{m_1} \cdots a_s^{m_s} \models d_{\mathrm{in}}(a)$. If $b$ has no rule in $d_{\mathrm{out}}$ or $s = 0$, check directly in $\mathsf{L}$ whether $b$ fails (for $s = 0$, evaluate $\neg \Phi_2()$ in $\mathsf{L}$ using $k^c$ alone).
4. **Guess candidate vertex basis $B$ and offset $d$:** Define the finite set $\mathcal{H}$ of candidate hyperplanes $h \cdot x = \beta$ consisting of:
   - $-x_j = 0$ for each $j \in \{1, \dots, s\}$;
   - $-x_j = -(k + 1)$ for each $j$ with $m_j = k + 1$, and $x_j = m_j$ for each $j$ with $m_j \le k$;
   - for each atomic subformula $\alpha$ of $d_{\mathrm{out}}(b)$ (other than `true`), with normal vector $k_\alpha := (k_1^c, \dots, k_s^c)$ and shifted integer right-hand side $r_\alpha := i - k^c$:
     - $k_\alpha \cdot x = r_\alpha + \delta$ for each $\delta \in \{-1, 0, +1\}$.

   Clearly $|\mathcal{H}| \le 2s + 3|d_{\mathrm{out}}(b)| = O(n)$, so guessing an $s$-tuple of hyperplanes $B = (h_1, \dots, h_s) \in \mathcal{H}^s$ takes $O(s \log n) = O(\log n)$ bits. Also guess an integer offset vector $d = (d_1, \dots, d_s) \in \{-s\Delta_0 + 1, \dots, s\Delta_0\}^s$, which takes $O(s^2 \log |T|) = O(\log n)$ bits.
5. **Deterministic logspace verification of $z := \lfloor A_B^{-1} b_B \rfloor + d$:**
   - Compute the $s \times s$ integer matrix $A_B$ (computing each $k_j^c$ and $k^c$ on the fly in $\mathsf{L}$ by scanning `rhs(q, a)` and `rhs(q_\ell, a_j)` with an $O(\log |T|)$-bit counter; note $|(A_B)_{t,j}| \le M$).
   - Compute $D := \det(A_B)$ and every $(s-1) \times (s-1)$ cofactor $C_{j,\ell}$ of $A_B$ (using Leibniz / cofactor expansion; since $s$ is constant, $|D| \le s! M^s = O(|T|^{2s})$ and $|C_{j,\ell}| \le (s-1)! M^{s-1} = \Delta_0$ fit in $O(\log n)$ bits). If $D = 0$, reject. If $D < 0$, negate $D$ and all $C_{j,\ell}$ so $D > 0$.
   - Writing $N_j := \sum_{\ell=1}^s C_{j,\ell} b_{B,\ell}$, we have $v_j = (A_B^{-1} b_B)_j = N_j / D$ and $q_j := \lfloor v_j \rfloor = \lfloor N_j / D \rfloor$, so $z_j = q_j + d_j$.
   - Using the deterministic logspace bit-extraction subroutines of §2.1 below:
     1. verify $z_j \ge 0$ for every $j = 1, \dots, s$ (equivalently, $N_j + D \cdot d_j \ge 0$);
     2. verify $\Phi_1(z)$ holds;
     3. evaluate $\neg \Phi_2(z)$ and accept iff it evaluates to `true`.

### 2.1 Deterministic Logspace Arithmetic & Formula Evaluation

Set the bit-length bound $L := n + 2s \lceil \log_2(M + 2) \rceil + 2\lceil \log_2(s! + 1) \rceil + 4 = n + O(\log n)$, and $L_{\max} := L + \lceil \log_2(sM + 2) \rceil + 4 = n + O(\log n)$. Every bit index $p \in [0, L_{\max}]$ fits in $O(\log n)$ bits. (Uniformly for all $s, M, n \ge 1$, $P_j + Q_j + D |d_j| \le s! M^{s-1} 2^{n+1} + (s!)^2 M^{2s-1} < 2^{L-2}$ and $\max(U, i) < 2^{L_{\max}}$.)

1. **Bit of $|b_{B,\ell}|$ and its sign ($\mathsf{L}$):** Each $b_{B,\ell}$ is either $0$, $-(k+1)$, $m_j$, or $i - k^c + \delta$ with $0 \le i < 2^n$, $0 \le k^c \le |T|$, and $\delta \in \{-1, 0, +1\}$. Comparing binary $i$ with $k^c - \delta$ from MSB to LSB determines the sign of $b_{B,\ell}$ in $\mathsf{L}$, and subtracting the smaller from the larger via an LSB-to-MSB scan up to bit $p$ (storing a 1-bit borrow) outputs bit $p$ of $|b_{B,\ell}|$ in $\mathsf{L}$.
2. **Sign and bit of $|N_j|$ ($\mathsf{L}$):** Split $N_j = \sum_{\ell=1}^s C_{j,\ell} b_{B,\ell} = P_j - Q_j$ into the sum $P_j$ of positive terms $|C_{j,\ell}| \cdot |b_{B,\ell}|$ and the sum $Q_j$ of negative terms. To compute bit $p$ of $P_j$ (or $Q_j$) in $\mathsf{L}$, scan $r = 0, \dots, p$ maintaining a non-negative carry $c$; at step $r$, form $S_r := c + \sum_{\ell : \text{pos}} |C_{j,\ell}| \cdot \mathrm{bit}_r(|b_{B,\ell}|)$, emit $S_r \bmod 2$, and set $c \leftarrow \lfloor S_r / 2 \rfloor$. Inductively $0 \le c \le \sum_\ell |C_{j,\ell}| \le s \Delta_0 = O(|T|^{2s-2})$, which fits in $O(\log n)$ bits. Scanning $r = L, \dots, 0$ determines whether $P_j \ge Q_j$ (the sign of $N_j$), and an LSB-to-MSB scan up to bit $p$ computes $\mathrm{bit}_p(|N_j|)$ with a 1-bit borrow.
3. **Bit of $q_j = \lfloor N_j / D \rfloor$ and check $z_j \ge 0$ ($\mathsf{L}$):** Because $0 < D \le s! M^s = O(|T|^{2s})$ fits in $O(\log n)$ bits, standard MSB-to-LSB long division of $|N_j|$ by $D$ maintains only a remainder $\mathrm{rem} \in \{0, \dots, D - 1\}$ ($O(\log n)$ bits) and step index $t \in [0, L]$, computing both $\mathrm{bit}_p(\lfloor |N_j| / D \rfloor)$ and $(|N_j| \bmod D)$ in $\mathsf{L}$. If $N_j \ge 0$, then $q_j = \lfloor |N_j| / D \rfloor$; if $N_j < 0$, then $q_j = -(\lfloor |N_j| / D \rfloor + \mathbf{1}_{D \nmid |N_j|})$. Similarly, adding the single $O(\log n)$-bit term $D \cdot d_j$ to $N_j$ checks $N_j + D \cdot d_j \ge 0$ (i.e., $z_j \ge 0$) in $\mathsf{L}$. Once $z_j \ge 0$, adding/subtracting the $O(\log n)$-bit integer $d_j$ to $q_j$ (LSB-to-MSB carry bounded by $|d_j| + 1$) yields $\mathrm{bit}_p(z_j)$ in $\mathsf{L}$.
4. **Evaluating $\Phi_1(z)$ and every atom of $\Phi_2(z)$ ($\mathsf{L}$):** For $\Phi_1(z)$, compare $z_j$ against the $O(1)$-bit constants $m_j$ and $k + 1$ bit-by-bit. For an atom $c^{=i}$ or $c^{\ge i}$ of $d_{\mathrm{out}}(b)$, compute $U := \sum_{j=1}^s k_j^c z_j + k^c \ge 0$ bit-by-bit via an LSB-to-MSB scan (carry bounded by $sM + |T| = O(|T|^2)$, i.e., $O(\log n)$ bits), and compare $U$ against binary $i$ from bit $L_{\max}$ down to $0$ (recording equality and first differing bit).
5. **Evaluating $\neg \Phi_2(z)$ ($\mathsf{L}$):** Because $d_{\mathrm{out}}(b)$ is a parenthesized Boolean formula (tree, `definitions.tex`, `L286–307`), the Boolean Formula Value Problem is in $\mathsf{ALOGTIME} \subseteq \mathsf{L}$ (Buss 1987: an $O(\log n)$-time alternating TM is simulated by deterministic DFS storing $O(1)$ bits per level in $O(\log n)$ space). Composing this with our constant-depth $\mathsf{L}$ atom evaluator (standard $\mathsf{L}$ composition, recomputing bits on demand) decides $\neg \Phi_2(z)$ in deterministic space $O(\log n)$.

### 2.2 Correctness of the $\mathsf{NL}$ Algorithm

- **Soundness ($\Leftarrow$):** If the algorithm accepts via Step 1, `T(t) \notin L(d_out)` for any $t \in L(d_{\mathrm{in}})$ (non-empty since $L(d_{\mathrm{in}}) \neq \emptyset$). If it accepts via Steps 2–5, then $(q, a) \in RP$, $w \models d_{\mathrm{in}}(a)$, and the explicitly verified integer vector $z \in \mathbb{N}^s$ satisfies $\Phi_1(z) \wedge \neg \Phi_2(z)$, so $w' := a_1^{z_1} \cdots a_s^{z_s}$ satisfies $w' \models d_{\mathrm{in}}(a)$ and causes node $u$ in $T^q(a(w'))$ to violate $d_{\mathrm{out}}(b)$. By Theorem `theo:nd,c,sl`, $T$ does not typecheck.
- **Completeness ($\Rightarrow$):** If $T$ does not typecheck, either the root check accepts or there exist $(q, a) \in RP$, $u \in \mathrm{Dom}(\mathrm{rhs}(q, a))$ labeled $b$, $w \in \{0, \dots, k+1\}^s$ with $w \models d_{\mathrm{in}}(a)$, and $z_0 \in \mathbb{N}^s$ satisfying $\Phi_1(z_0) \wedge \neg \Phi_2(z_0)$. (If $s = 0$, Step 3 accepts directly.) For $s \ge 1$, form the closed convex polyhedron $P_C \subseteq \mathbb{R}_{\ge 0}^s$ consisting of:
  1. $-x_j \le 0$ for all $j = 1, \dots, s$;
  2. from $\Phi_1$: $-x_j \le -(k + 1)$ for $m_j = k + 1$, and $x_j \le m_j, -x_j \le -m_j$ for $m_j \le k$;
  3. for every non-`true` atomic subformula $\alpha$ of $d_{\mathrm{out}}(b)$ (with $k_\alpha \cdot x \lessgtr r_\alpha$ where $r_\alpha = i - k^c$):
     - if $\alpha = c^{=i}$ is true at $z_0$: $k_\alpha \cdot x \le r_\alpha$ and $-k_\alpha \cdot x \le -r_\alpha$;
     - if $\alpha = c^{=i}$ is false at $z_0$: since $k_\alpha \cdot z_0 \in \mathbb{Z} \setminus \{r_\alpha\}$, either $k_\alpha \cdot x \le r_\alpha - 1$ (if $k_\alpha \cdot z_0 < r_\alpha$) or $-k_\alpha \cdot x \le -(r_\alpha + 1)$ (if $k_\alpha \cdot z_0 > r_\alpha$);
     - if $\alpha = c^{\ge i}$ is true at $z_0$: $-k_\alpha \cdot x \le -r_\alpha$;
     - if $\alpha = c^{\ge i}$ is false at $z_0$: since $k_\alpha \cdot z_0 \in \mathbb{Z}$, $k_\alpha \cdot x \le r_\alpha - 1$.

  Every constraint in $P_C$ has integer coefficients in $\{-M, \dots, M\}$, integer RHS, and its boundary hyperplane belongs to $\mathcal{H}$ (up to multiplying both sides by $-1$, which preserves the solution $v$). Moreover, $z_0 \in P_C \cap \mathbb{Z}^s$. By Lemma 1 and Corollary 1.1, $P_C$ has a vertex $v = A_B^{-1} b_B$ determined by some $s$ linearly independent hyperplanes $B \in \mathcal{H}^s$, and there exists $z^* \in P_C \cap \mathbb{Z}^s$ such that $d := z^* - \lfloor v \rfloor \in \{-s\Delta_0 + 1, \dots, s\Delta_0\}^s$. Because every integer point of $P_C$ gives every atomic subformula of $\Phi_1$ and $\Phi_2$ the exact same truth value as at $z_0$, we have $z^* \in \mathbb{N}^s$ and $\Phi_1(z^*) \wedge \neg \Phi_2(z^*) = \mathrm{true}$. Hence the $\mathsf{NL}$ machine accepts on guess $((q, a), u, w, B, d)$.

Since $\mathsf{coNL} = \mathsf{NL}$, both $TC^i[\mathcal{T}_{nd,uc}, \mathrm{DTD}(\mathrm{SL})]$ and its subclass $TC^i[\mathcal{T}_{nd,bc}, \mathrm{DTD}(\mathrm{SL})]$ lie in $\mathsf{NL}$. $\square$

---

## 3. Hardness: $\mathsf{NL}$-Completeness Even for $\mathcal{T}_{nd,bc}$ and $|\Sigma| = 2$

*(Note: Theorem `theo:fix-io-nd-bc-nl-hard`(1) of `fixed-schema.tex` (`L821–894`) already proves $\mathsf{NL}$-hardness of $TC^{io}[\mathcal{T}_{nd,bc}, \mathrm{DTD}(\mathrm{SL})]$ — and hence of $TC^i[\mathcal{T}_{nd,bc}, \mathrm{DTD}(\mathrm{SL})]$ and $TC^i[\mathcal{T}_{nd,uc}, \mathrm{DTD}(\mathrm{SL})]$ — over the 6-letter alphabet $\{r, \#, 0, 1, \text{error}, \text{accept}\}$, so §1–§2 already settle the open problem. Below we include a direct, self-contained $\mathsf{NL}$-hardness reduction over the minimal 2-letter alphabet $\Sigma = \{r, a\}$.)*

We give a deterministic logspace reduction from directed $s$-$t$ reachability on graphs of out-degree $\le 2$ (standard $\mathsf{NL}$-complete problem) to $TC^i[\mathcal{T}_{nd,bc}, \mathrm{DTD}(\mathrm{SL})]$ (hence also to $TC^i[\mathcal{T}_{nd,uc}, \mathrm{DTD}(\mathrm{SL})]$) with a fixed input DTD over the 2-letter alphabet $\Sigma = \{r, a\}$.

- **Fixed input DTD $(d_{\mathrm{in}}, r)$:**
  $$d_{\mathrm{in}}(r) := a^{=1} \wedge r^{=0}, \qquad d_{\mathrm{in}}(a) := (a^{=0} \vee a^{=1}) \wedge r^{=0}.$$
  Then $L(d_{\mathrm{in}}) = \{r(a^m) : m \ge 1\}$ is the set of all non-trivial unary trees with root $r$ and internal/leaf nodes $a$. (It is reduced.)
- **Input instance:** Directed graph $G = (V, E)$ with out-degree $\le 2$ and vertices $s, t \in V$.
- **Output DTD $(d_{\mathrm{out}}, r)$:**
  $$d_{\mathrm{out}}(r) := a^{=1} \wedge r^{=0}, \qquad d_{\mathrm{out}}(a) := \neg a^{\ge 3} \wedge r^{=0}.$$
  (Every tree in $L(d_{\mathrm{out}})$ has root $r$ with one $a$-child, and every $a$-node has at most $2$ children, all labeled $a$.)
- **Transducer $T_G = (Q, \{r, a\}, q_s, R)$:** Let $Q := \{q_v : v \in V\}$.
  - If $s = t$, set $(q_s, r) \to r(a, a)$ (immediately violates $d_{\mathrm{out}}(r) = a^{=1} \wedge r^{=0}$).
  - If $s \neq t$, set $(q_s, r) \to r(q_s)$, and for each $v \in V$:
    - if $v = t$: $(q_t, a) \to a(a, a, a)$;
    - if $v \neq t$ and $v$ has outgoing edges to $u_1, u_2$ (possibly $u_1 = u_2$): $(q_v, a) \to a(q_{u_1}, q_{u_2})$;
    - if $v \neq t$ and $v$ has a single outgoing edge to $u_1$: $(q_v, a) \to a(q_{u_1})$;
    - if $v \neq t$ and $v$ has out-degree $0$: $(q_v, a) \to a$.

Check: $T_G$ is deterministic, non-deleting (no state occurs at the top level of any rhs), has copying width $\le 2$ (hence $T_G \in \mathcal{T}_{nd,bc} \subseteq \mathcal{T}_{nd,uc}$), and is constructible from $(G, s, t)$ in deterministic logspace.

**Correctness:**
- If $s = t$: $T_G(r(a)) = r(a, a) \notin L(d_{\mathrm{out}})$ (root has $2$ $a$-children).
- If $s \neq t$ and $t$ is reachable from $s$ by a path $s = v_0 \to v_1 \to \dots \to v_\ell = t$ ($\ell \ge 1$): on input $r(a^{\ell+1}) \in L(d_{\mathrm{in}})$, $T_G$ visits the $(\ell+1)$-th $a$-node in state $q_t$ and outputs $a(a, a, a)$, which has $3$ $a$-children and violates $d_{\mathrm{out}}(a) = \neg a^{\ge 3} \wedge r^{=0}$. Hence $T_G(r(a^{\ell+1})) \notin L(d_{\mathrm{out}})$.
- If $s \neq t$ and $t$ is **not** reachable from $s$: on any input $r(a^m) \in L(d_{\mathrm{in}})$ ($m \ge 1$), $T_G$ never enters state $q_t$. The root of $T_G(r(a^m))$ is $r$ with exactly one $a$-child and zero $r$-children (since $(q_s, r) \to r(q_s)$ and every $(q_v, a)$ outputs a single tree rooted at $a$). Every $a$-node produced by $(q_v, a)$ has either $0$ children (if $v$ has out-degree $0$ or the input node is a leaf), $1$ child (if $v$ has out-degree $1$), or $2$ children (if $v$ has out-degree $2$), all labeled $a$ (and zero labeled $r$). Thus the root satisfies $a^{=1} \wedge r^{=0}$ and every $a$-node satisfies $\neg a^{\ge 3} \wedge r^{=0}$, so $T_G(r(a^m)) \in L(d_{\mathrm{out}})$.

Hence $t$ is **not** reachable from $s$ iff $T_G$ typechecks with respect to $(d_{\mathrm{in}}, d_{\mathrm{out}})$. Since $\mathsf{NL} = \mathsf{coNL}$, both $TC^i[\mathcal{T}_{nd,bc}, \mathrm{DTD}(\mathrm{SL})]$ and $TC^i[\mathcal{T}_{nd,uc}, \mathrm{DTD}(\mathrm{SL})]$ are $\mathsf{NL}$-hard, and combining with §2 they are **$\mathsf{NL}$-complete** (and therefore not $\mathsf{P}$-hard unless $\mathsf{NL} = \mathsf{P}$). $\blacksquare$
