# Proof of Yakaryılmaz's Conjecture on $L_{\mathrm{neq}(t)}$ and One-Way Nondeterministic $k$-Head Finite Automata

## Problem Statement and Source

From Abuzer Yakaryılmaz, *"Superiority of one-way and realtime quantum machines and new directions"*, `arXiv:1102.3093` (`NCMA_2011_-_Yakaryilmaz.tex`, §3.3, ll. 971–988; *NCMA 2011*, pp. 209–224; journal version *RAIRO – Theoretical Informatics and Applications* **46**(4):615–641, 2012):

For each integer $t \ge 1$, define the language over the alphabet $\Sigma_t = \{a_1, \dots, a_t, b_1, \dots, b_t\}$ by
$$L_{\mathrm{neq}(t)} := \bigl\{ w \in \Sigma_t^* \;\big|\; \forall i \in \{1, \dots, t\},\; |w|_{a_i} \neq |w|_{b_i} \bigr\},$$
where $|w|_\sigma$ denotes the number of occurrences of symbol $\sigma$ in $w$.

> **Conjecture (Yakaryılmaz, `arXiv:1102.3093` §3.3, l. 985).** *For any $k > 1$, there exists a $t > 0$ such that $L_{\mathrm{neq}(t)}$ cannot be recognized by any `1NkFA`.*

**Model (`arXiv:1102.3093` §2, ll. 148–166).** A *one-way nondeterministic $k$-head finite automaton* (`1NkFA`) is a tuple $\mathcal{A} = (Q, \Sigma, \delta, q_0, Q_a)$ with finite state set $Q$, initial state $q_0 \in Q$, accepting states $Q_a \subseteq Q$, and $k$ non-sensing read-only input heads. An input $w \in \Sigma^*$ is placed on the tape with left and right endmarkers as $\tilde{w} = \text{¢}\, w\, \$$ on squares indexed $1, 2, \dots, |w| + 2$. All $k$ heads begin on square $1$ (`¢`) in state $q_0$. At each step, given the current state $q \in Q$ and the tuple of $k$ symbols $(\gamma_1, \dots, \gamma_k) \in (\Sigma \cup \{\text{¢}, \$\})^k$ currently scanned by the $k$ heads, the transition relation $\delta(q, \gamma_1, \dots, \gamma_k)$ specifies finitely many choices $(q', d_1, \dots, d_k) \in Q \times \{0, 1\}^k$ (with $d_h = 0$ whenever $\gamma_h = \$$, so heads never move left and never move past `$`). An input $w$ is accepted if there exists a finite run reaching a state in $Q_a$.

---

## Main Theorem

**Theorem 1.** *For every integer $k \ge 1$ and every integer*
$$t \;\ge\; t(k) \;:=\; \left(\binom{k}{2} + 1\right) k(2k + 1) \;=\; \frac{k(2k + 1)(k^2 - k + 2)}{2},$$
*no `1NkFA` recognizes $L_{\mathrm{neq}(t)}$. Indeed, even the letter-bounded nested restriction $L_{\mathrm{neq}(t)} \cap a_1^+ \cdots a_t^+ b_t^+ \cdots b_1^+$ is not recognized by any `1NkFA`.*

In particular, Yakaryılmaz's Conjecture holds for every $k > 1$ with explicit witness $t = t(k)$ (e.g., $t(2) = 20$, $t(3) = 84$, $t(4) = 252$).

*Remark.* The proof is completely self-contained (requiring no external multihead hierarchy theorem) and combines: (i) an exact phase-skeleton, cycle-decomposition, and Dickson/Hilbert-basis semilinear reduction on the nested bounded language $R_t^+ = a_1^+ \cdots a_t^+ b_t^+ \cdots b_1^+$; (ii) a $g$-spacing sign-invariance and finite-pigeonhole cone extraction yielding a single skeleton whose balanced cycle subspace has full dimension $t$; (iii) linear duality ($\ker(B)^\perp = \operatorname{row}(B)$) producing $k$ pairs of $t \times t$ matrices $A_h, B_h$ summing to $I_t$ whose monotone phase-prefix combinations $V(r)$ have rank at most $k$ at every phase $r$; and (iv) a Yao–Rivest interval selection ($m = \binom{k}{2} + 1$ intervals of size $s = k(2k+1)$) followed by an alternating Red/Blue boundary-rank telescoping bound yielding $s \le (2k - 1)(k + 1) = s - 1$, a contradiction. The same argument (skipping Lemma 4) also gives a self-contained proof that $L_{\mathrm{eq}(t)} \cap R_t^+ \notin \mathrm{1N}k\mathrm{FA}$ for $t \ge t(k)$.

---

## Proof of Theorem 1

Fix $k \ge 1$ and $t \ge t(k)$. Suppose for the sake of contradiction that some `1NkFA` $\mathcal{A} = (Q, \Sigma_t, \delta, q_0, Q_a)$ recognizes $L_{\mathrm{neq}(t)}$.

### Step 1: Sweep-to-`$` Normalization

**Lemma 1 (Sweep-to-`$` Normalization).** *There exists a `1NkFA` $\mathcal{A}' = (Q', \Sigma_t, \delta', q_0, \{q_{\mathrm{acc}}\})$ with the same number $k$ of heads such that $L(\mathcal{A}') = L(\mathcal{A})$, no transition leaves $q_{\mathrm{acc}}$, and every accepting run of $\mathcal{A}'$ terminates in $q_{\mathrm{acc}}$ with all $k$ heads simultaneously on the right endmarker `$`.*

*Proof.* Let $Q' := Q \sqcup \{q_{\mathrm{sweep}}, q_{\mathrm{acc}}\}$. Retain all transitions of $\mathcal{A}$ (filtering out any that would advance a head already reading `$`). Whenever $(q', \mathbf{d}) \in \delta(q, \vec{\gamma})$ with $q' \in Q_a$, also include $(q_{\mathrm{sweep}}, \mathbf{d}) \in \delta'(q, \vec{\gamma})$; if $q_0 \in Q_a$, also include $(q_{\mathrm{sweep}}, \mathbf{0}) \in \delta'(q_0, (\text{¢}, \dots, \text{¢}))$. From $q_{\mathrm{sweep}}$ on any symbol tuple $\vec{\gamma} \neq (\$, \dots, \$)$, add the unique transition $(q_{\mathrm{sweep}}, \mathbf{d}(\vec{\gamma}))$ where $d_h(\vec{\gamma}) = 0$ if $\gamma_h = \$$ and $d_h(\vec{\gamma}) = 1$ otherwise. From $q_{\mathrm{sweep}}$ on $(\$, \dots, \$)$, add $(q_{\mathrm{acc}}, \mathbf{0})$. Every accepting run of $\mathcal{A}$ can be extended via $q_{\mathrm{sweep}}$ to reach $q_{\mathrm{acc}}$ with all heads on `$`, and conversely any run of $\mathcal{A}'$ reaching $q_{\mathrm{acc}}$ must enter $q_{\mathrm{sweep}}$ immediately upon $\mathcal{A}$ reaching a state in $Q_a$. Thus $L(\mathcal{A}') = L(\mathcal{A})$. $\square$

Replace $\mathcal{A}$ by $\mathcal{A}'$ (still denoted $\mathcal{A} = (Q, \Sigma_t, \delta, q_0, \{q_{\mathrm{acc}}\})$).

---

### Step 2: Phase Skeletons and Exact Cycle Decomposition on $R_t^+$

Restrict inputs to the nested letter-bounded language with strictly positive block lengths:
$$R_t^+ := \bigl\{ w(\mathbf{x}, \mathbf{y}) := a_1^{x_1} \cdots a_t^{x_t}\, b_t^{y_t} \cdots b_1^{y_1} \;\big|\; \mathbf{x} = (x_1, \dots, x_t) \in \mathbb{Z}_{>0}^t,\; \mathbf{y} = (y_1, \dots, y_t) \in \mathbb{Z}_{>0}^t \bigr\}.$$
Let $S := \{ (\mathbf{x}, \mathbf{y}) \in \mathbb{Z}_{>0}^{2t} \mid \forall i \in \{1, \dots, t\},\; x_i \neq y_i \}$, so that $w(\mathbf{x}, \mathbf{y}) \in L(\mathcal{A}) \iff (\mathbf{x}, \mathbf{y}) \in S$.

On the tape $\tilde{w}(\mathbf{x}, \mathbf{y}) = \text{¢}\, w(\mathbf{x}, \mathbf{y})\, \$$, index the $2t + 2$ contiguous maximal monochromatic blocks by $b \in \{0, 1, \dots, 2t + 1\}$:
- block $0$ is `¢` (length $L_0 = 1$);
- block $i$ ($1 \le i \le t$) is $a_i^{x_i}$ (length $L_i = x_i \ge 1$);
- block $2t + 1 - i$ ($1 \le i \le t$) is $b_i^{y_i}$ (length $L_{2t + 1 - i} = y_i \ge 1$);
- block $2t + 1$ is `$` (length $L_{2t + 1} = 1$).

Let $\mathrm{letter}(b) \in \Sigma_t \cup \{\text{¢}, \$\}$ denote the unique symbol of block $b$, and for $\sigma = (\sigma_1, \dots, \sigma_k) \in \{0, \dots, 2t + 1\}^k$ let $\mathrm{sym}(\sigma) := (\mathrm{letter}(\sigma_1), \dots, \mathrm{letter}(\sigma_k))$. For each $\sigma$, define the fixed finite directed multigraph $G(\sigma) = (Q, E(\sigma))$ whose edges are all transitions $e = (q \to q',\, \mathbf{d}_e)$ with $(q', \mathbf{d}_e) \in \delta(q, \mathrm{sym}(\sigma))$.

Consider any accepting run $\rho = \big((q_0, \mathbf{p}_0), \dots, (q_T, \mathbf{p}_T)\big)$ of $\mathcal{A}$ on $\tilde{w}(\mathbf{x}, \mathbf{y})$ ($x_i, y_i \ge 1$). At each step $\tau \in \{0, \dots, T\}$, let $\mathbf{b}(\tau) = (b_1(\tau), \dots, b_k(\tau)) \in \{0, \dots, 2t+1\}^k$ record the block containing each head's tape square $p_{\tau, h}$. Since every block has length $L_b \ge 1$ and each transition moves each head by $0$ or $+1$ square, we have
$$b_h(\tau + 1) - b_h(\tau) \in \{0, 1\} \qquad \forall \tau \in \{0, \dots, T - 1\},\; \forall h \in \{1, \dots, k\}.$$
Let $0 = \tau_0 < \tau_1 < \dots < \tau_R \le T$ be the exact times at which $\mathbf{b}(\tau)$ changes ($\tau_{r+1} := \min\{\tau > \tau_r : \mathbf{b}(\tau) \neq \mathbf{b}(\tau_r)\}$, terminating when $\mathbf{b}(\tau_R) = (2t + 1, \dots, 2t + 1)$), and set $\tau_{R+1} := T + 1$ and $\sigma^{(r)} := \mathbf{b}(\tau_r)$ for $0 \le r \le R$. Then:
- $\sigma^{(0)} = (0, \dots, 0)$, $\sigma^{(R)} = (2t + 1, \dots, 2t + 1)$, and $\sigma^{(r+1)} - \sigma^{(r)} \in \{0, 1\}^k \setminus \{\mathbf{0}\}$ for every $0 \le r \le R - 1$ (hence $1 \le R \le k(2t + 1)$).
- For each phase $r \in \{0, \dots, R\}$, the transitions during steps $\tau_r, \dots, \tau_{r+1} - 2$ form a walk $W_r$ in $G_r := G(\sigma^{(r)})$ from $q^{\mathrm{in}}_r := q_{\tau_r}$ to $q^{\mathrm{out}}_r := q_{\tau_{r+1} - 1}$ (empty if $\tau_r = \tau_{r+1} - 1$), visiting some state subset $U_r \subseteq Q$.
- For each $r \in \{0, \dots, R - 1\}$, the transition at step $\tau_{r+1} - 1 \to \tau_{r+1}$ is a single *boundary transition* $e^{\mathrm{trans}}_r = (q^{\mathrm{out}}_r \to q^{\mathrm{in}}_{r+1},\, \mathbf{d}^{\mathrm{trans}}_r) \in E(\sigma^{(r)})$ satisfying $d^{\mathrm{trans}}_{r, h} = 1$ whenever $\sigma^{(r+1)}_h = \sigma^{(r)}_h + 1$.

**Lemma 2 (Bounded-Length Base-Walk Decomposition and Exact Head Balance).**
*For every phase $r$ and walk $W_r$ in $G_r$ from $q^{\mathrm{in}}_r$ to $q^{\mathrm{out}}_r$ with exact visited state set $U_r \subseteq Q$, let $\mathcal{C}_r(U_r)$ be the finite set of simple directed cycles in the induced subgraph $G_r[U_r]$. Then:*
1. *(Decomposition)* *$W_r$ has the same edge multiset (hence the same total head-displacement vector) as the sum of a base walk $W^{(0)}_r$ in $G_r[U_r]$ from $q^{\mathrm{in}}_r$ to $q^{\mathrm{out}}_r$ visiting every vertex of $U_r$ of length at most $|Q|^2$, together with a nonnegative integer combination $\sum_{e \in \mathcal{C}_r(U_r)} n_e\, e$ ($n_e \in \mathbb{N}$).*
2. *(Recombination)* *Conversely, given any base walk $W^{(0)}_r$ in $G_r[U_r]$ from $q^{\mathrm{in}}_r$ to $q^{\mathrm{out}}_r$ visiting all of $U_r$ and any $(n_e)_{e \in \mathcal{C}_r(U_r)} \in \mathbb{N}^{\mathcal{C}_r(U_r)}$, there exists a walk $W_r$ in $G_r[U_r]$ from $q^{\mathrm{in}}_r$ to $q^{\mathrm{out}}_r$ with exact edge multiset $W^{(0)}_r + \sum_e n_e\, e$.*
3. *(Exact Acceptance Criterion)* *Define an extended skeleton to be a tuple*
$$\tau = \Bigl(\sigma^{(0)}, \dots, \sigma^{(R)};\; \bigl(q^{\mathrm{in}}_r, q^{\mathrm{out}}_r, U_r, W^{(0)}_r\bigr)_{r=0}^R;\; \bigl(e^{\mathrm{trans}}_r\bigr)_{r=0}^{R-1}\Bigr)$$
*with $q^{\mathrm{in}}_0 = q_0$, $q^{\mathrm{out}}_R = q_{\mathrm{acc}}$, $\sigma^{(0)} = \mathbf{0}$, $\sigma^{(R)} = (2t+1)\mathbf{1}$, $\sigma^{(r+1)} - \sigma^{(r)} \in \{0, 1\}^k \setminus \{\mathbf{0}\}$, $d^{\mathrm{trans}}_{r, h} = 1$ whenever $\sigma^{(r+1)}_h = \sigma^{(r)}_h + 1$, and each $W^{(0)}_r$ a walk in $G_r[U_r]$ from $q^{\mathrm{in}}_r$ to $q^{\mathrm{out}}_r$ visiting all of $U_r$ of length $\le |Q|^2$. The set $\mathcal{T}$ of all extended skeletons is finite. For each $\tau \in \mathcal{T}$, let $\mathcal{E}_\tau := \bigsqcup_{r=0}^R \mathcal{C}_r(U_r)$, let $r(e) \in \{0, \dots, R\}$ be the phase of cycle $e \in \mathcal{E}_\tau$, let $\mathbf{a}_e = (a_{e, 1}, \dots, a_{e, k}) \in \mathbb{N}^k$ be the total head displacement around $e$, and for each $h \in \{1, \dots, k\}$ and $b \in \{0, 1, \dots, 2t\}$ set*
$$u_{\tau, h, b} := \sum_{r :\, \sigma^{(r)}_h = b} \bigl( d_h(W^{(0)}_r) + d^{\mathrm{trans}}_{r, h} \bigr), \qquad D_{\tau, h, b}(\mathbf{n}) := u_{\tau, h, b} + \sum_{e \in \mathcal{E}_\tau :\, \sigma^{(r(e))}_h = b} n_e\, a_{e, h}$$
*(with $d^{\mathrm{trans}}_{R, h} := 0$). Then $(\mathbf{x}, \mathbf{y}) \in \mathbb{Z}_{>0}^{2t}$ belongs to $S$ if and only if there exist $\tau \in \mathcal{T}$ and $\mathbf{n} \in \mathbb{N}^{\mathcal{E}_\tau}$ such that*
$$D_{\tau, h, 0}(\mathbf{n}) = 1 \quad \text{and} \quad D_{\tau, h, b}(\mathbf{n}) = L_b \qquad \forall h \in \{1, \dots, k\},\; \forall b \in \{1, \dots, 2t\}. \tag{$\star$}$$

*Proof.*
(1) Write $W_r = (v_0, \varepsilon_1, v_1, \dots, \varepsilon_\ell, v_\ell)$ with $v_0 = q^{\mathrm{in}}_r$, $v_\ell = q^{\mathrm{out}}_r$, and $\{v_0, \dots, v_\ell\} = U_r$. For each $u \in U_r$, mark its first index $i(u) := \min\{i : v_i = u\}$. Sorting $\{0, \ell\} \cup \{i(u) : u \in U_r\}$ gives $0 = j_0 < j_1 < \dots < j_d = \ell$ with $d \le |U_r| \le |Q|$. On each subwalk $(v_{j_s}, \dots, v_{j_{s+1}})$, repeatedly locate a shortest repeated-vertex subwalk (which is a simple cycle $e \in \mathcal{C}_r(U_r)$), record $e$, and excise it. Each reduced segment has length $\le |U_r| - 1$, so concatenating them gives a walk $W^{(0)}_r$ from $q^{\mathrm{in}}_r$ to $q^{\mathrm{out}}_r$ visiting all of $U_r$ of length $\le d(|U_r| - 1) \le |Q|(|Q| - 1) \le |Q|^2$, with edge multiset differing from $W_r$ by the excised simple cycles.

(2) Every cycle $e \in \mathcal{C}_r(U_r)$ contains some vertex $v_e \in U_r$, which occurs on $W^{(0)}_r$. Splicing $n_e$ copies of $e$ (rooted at $v_e$) into $W^{(0)}_r$ at an occurrence of $v_e$ produces a valid walk $W_r$ in $G_r[U_r]$ from $q^{\mathrm{in}}_r$ to $q^{\mathrm{out}}_r$ with the exact summed edge multiset.

(3) Since $R \le k(2t + 1)$ and each $W^{(0)}_r$ has length $\le |Q|^2$, $\mathcal{T}$ is finite. For necessity, if $\rho$ accepts $w(\mathbf{x}, \mathbf{y}) \in R_t^+$, let $r_{\mathrm{enter}}(h, b) := \min\{r : \sigma^{(r)}_h = b\}$ and $r_{\mathrm{exit}}(h, b) := \max\{r : \sigma^{(r)}_h = b\}$ for $0 \le b \le 2t$. Head $h$ enters block $b$ on its first square at time $\tau_{r_{\mathrm{enter}}(h, b)}$ and leaves block $b$ into the first square of block $b + 1$ on $e^{\mathrm{trans}}_{r_{\mathrm{exit}}(h, b)}$, so the sum of its $+1$ moves over all phases $r$ with $\sigma^{(r)}_h = b$ (walks $W_r$ plus boundary transitions $e^{\mathrm{trans}}_r$) is exactly $L_b$; applying (1) to each $W_r$ yields $\tau \in \mathcal{T}$ and $\mathbf{n} \in \mathbb{N}^{\mathcal{E}_\tau}$ satisfying ($\star$).

For sufficiency, given $\tau \in \mathcal{T}$ and $\mathbf{n} \in \mathbb{N}^{\mathcal{E}_\tau}$ satisfying ($\star$), apply (2) to reconstruct walks $W_0, \dots, W_R$ and concatenate $W_0, e^{\mathrm{trans}}_0, W_1, \dots, e^{\mathrm{trans}}_{R-1}, W_R$. We verify by induction on $b = 0, 1, \dots, 2t$ that for every head $h \in \{1, \dots, k\}$, at the start of phase $r_{\mathrm{enter}}(h, b)$ head $h$ lies on the first square $p_b$ of block $b$, remains in $[p_b, p_b + L_b - 1]$ before $e^{\mathrm{trans}}_{r_{\mathrm{exit}}(h, b)}$, and lands on $p_{b+1} = p_b + L_b$ immediately after $e^{\mathrm{trans}}_{r_{\mathrm{exit}}(h, b)}$. For $b = 0$, all heads start on $p_0 = 1$. Given the claim at entry to block $b$, every step in $\{W_r, e^{\mathrm{trans}}_r : r_{\mathrm{enter}}(h, b) \le r \le r_{\mathrm{exit}}(h, b)\}$ advances head $h$ by $0$ or $1$, the sum of these advances is $L_b$ by ($\star$), and the final step $e^{\mathrm{trans}}_{r_{\mathrm{exit}}(h, b)}$ has $d^{\mathrm{trans}}_{r_{\mathrm{exit}}(h, b), h} = 1$. Hence the cumulative advance of head $h$ inside block $b$ prior to $e^{\mathrm{trans}}_{r_{\mathrm{exit}}(h, b)}$ is non-decreasing from $0$ to $L_b - 1$ (keeping head $h$ strictly inside block $b$, reading $\mathrm{letter}(b)$ on every step), and $e^{\mathrm{trans}}_{r_{\mathrm{exit}}(h, b)}$ moves head $h$ from $p_b + L_b - 1$ to $p_b + L_b = p_{b+1}$. Once head $h$ reaches block $2t + 1$ (`$`), every edge in $G_r$ with $\sigma^{(r)}_h = 2t + 1$ has $d_h = 0$, so head $h$ stays on `$`. Thus every step of the concatenated transition sequence matches the scanned tape symbols of $\tilde{w}(\mathbf{x}, \mathbf{y})$ and ends in $q^{\mathrm{out}}_R = q_{\mathrm{acc}}$, so $w(\mathbf{x}, \mathbf{y}) \in L(\mathcal{A})$ and hence $(\mathbf{x}, \mathbf{y}) \in S$. $\square$

---

### Step 3: Dickson's Lemma and Semilinear Representation

**Lemma 3 (Dickson's Lemma and Exact Semilinear Decomposition).**
1. *(Dickson's Lemma)* *Every subset $X \subseteq \mathbb{N}^d$ has only finitely many coordinatewise-minimal elements.*
2. *For each $\tau \in \mathcal{T}$, define the inhomogeneous solution set $Z_\tau \subseteq \mathbb{N}^{\mathcal{E}_\tau}$ and homogeneous balanced monoid $H_\tau \subseteq \mathbb{N}^{\mathcal{E}_\tau}$ by*
$$Z_\tau := \Bigl\{ \mathbf{n} \in \mathbb{N}^{\mathcal{E}_\tau} \;\Big|\; \forall h \in [k],\; D_{\tau, h, 0}(\mathbf{n}) = 1,\ \text{and}\ \forall b \in [2t],\; D_{\tau, h, b}(\mathbf{n}) = D_{\tau, 1, b}(\mathbf{n}) \ge 1 \Bigr\},$$
$$H_\tau := \Bigl\{ \mathbf{m} \in \mathbb{N}^{\mathcal{E}_\tau} \;\Big|\; \forall h \in [k],\; \sum_{e :\, \sigma^{(r(e))}_h = 0} m_e a_{e, h} = 0,\ \text{and}\ \forall b \in [2t],\; \sum_{e :\, \sigma^{(r(e))}_h = b} m_e a_{e, h} = \sum_{e :\, \sigma^{(r(e))}_1 = b} m_e a_{e, 1} \Bigr\}.$$
*Then there exist finite sets $\{\mathbf{n}^{(1)}, \dots, \mathbf{n}^{(s_\tau)}\} \subseteq Z_\tau$ and $\{\mathbf{m}^{(1)}, \dots, \mathbf{m}^{(p_\tau)}\} \subseteq H_\tau \setminus \{\mathbf{0}\}$ such that*
$$Z_\tau \;=\; \bigcup_{a=1}^{s_\tau} \Bigl(\mathbf{n}^{(a)} + \operatorname{cone}_{\mathbb{N}}\bigl\{\mathbf{m}^{(1)}, \dots, \mathbf{m}^{(p_\tau)}\bigr\}\Bigr),$$
*where $\operatorname{cone}_{\mathbb{N}}(Y) := \bigl\{\sum_{\mathbf{y} \in Y} \lambda_{\mathbf{y}} \mathbf{y} \mid \lambda_{\mathbf{y}} \in \mathbb{N}\bigr\}$.*

*Proof.*
(1) Induction on $d$: trivial for $d = 0$. For $d \ge 1$, suppose $X$ contains an infinite sequence $\mathbf{v}^{(1)}, \mathbf{v}^{(2)}, \dots$ of pairwise coordinatewise-incomparable elements. Extracting a subsequence along which the first coordinate is non-decreasing, the induction hypothesis on the remaining $d - 1$ coordinates yields $i < j$ with $v^{(i)}_c \le v^{(j)}_c$ for all $c \in \{2, \dots, d\}$, hence $\mathbf{v}^{(i)} \le \mathbf{v}^{(j)}$, a contradiction.

(2) Let $\{\mathbf{n}^{(1)}, \dots, \mathbf{n}^{(s_\tau)}\}$ be the finite set of minimal elements of $Z_\tau$, and let $\{\mathbf{m}^{(1)}, \dots, \mathbf{m}^{(p_\tau)}\}$ be the finite set of minimal elements of $H_\tau \setminus \{\mathbf{0}\}$. For any $\mathbf{n} \in Z_\tau$, there is a minimal $\mathbf{n}^{(a)} \le \mathbf{n}$ in $Z_\tau$; then $\mathbf{m} := \mathbf{n} - \mathbf{n}^{(a)} \in \mathbb{N}^{\mathcal{E}_\tau}$ satisfies the homogeneous difference equations of $H_\tau$, so $\mathbf{m} \in H_\tau$. By induction on $\|\mathbf{m}\|_1 = \sum_e m_e$, every $\mathbf{m} \in H_\tau$ lies in $\operatorname{cone}_{\mathbb{N}}\{\mathbf{m}^{(1)}, \dots, \mathbf{m}^{(p_\tau)}\}$ (if $\mathbf{m} \neq \mathbf{0}$ is not minimal, pick minimal $\mathbf{m}^{(c)} \le \mathbf{m}$; then $\mathbf{m} - \mathbf{m}^{(c)} \in H_\tau$ has strictly smaller $\ell_1$-norm). Conversely, adding any $\mathbf{m} \in H_\tau$ to $\mathbf{n}^{(a)} \in Z_\tau$ preserves $D_{\tau, h, 0} = 1$, preserves head equality $D_{\tau, h, b} = D_{\tau, 1, b}$, and can only increase $D_{\tau, 1, b} \ge 1$, so $\mathbf{n}^{(a)} + \mathbf{m} \in Z_\tau$. $\square$

For each $\tau \in \mathcal{T}$, define the homogeneous linear block-length map $\pi_\tau : \mathbb{R}^{\mathcal{E}_\tau} \to \mathbb{R}^{2t}$ by
$$\pi_\tau(\mathbf{m}) := \bigl(L_1(\mathbf{m}), \dots, L_t(\mathbf{m}),\; L_{2t}(\mathbf{m}), \dots, L_{t+1}(\mathbf{m})\bigr), \qquad L_b(\mathbf{m}) := \sum_{e \in \mathcal{E}_\tau :\, \sigma^{(r(e))}_1 = b} m_e a_{e, 1},$$
so that for $\mathbf{m} \in H_\tau$, $L_b(\mathbf{m}) = \sum_{e :\, \sigma^{(r(e))}_h = b} m_e a_{e, h}$ is independent of $h \in [k]$ (with the first $t$ coordinates of $\pi_\tau(\mathbf{m})$ giving the $a_i$-lengths $p_{x_i} = L_i(\mathbf{m})$ and the last $t$ coordinates giving the $b_i$-lengths $p_{y_i} = L_{2t+1-i}(\mathbf{m})$). Likewise, let $\Phi_\tau(\mathbf{n}) := \bigl(D_{\tau, 1, 1}(\mathbf{n}), \dots, D_{\tau, 1, t}(\mathbf{n}),\; D_{\tau, 1, 2t}(\mathbf{n}), \dots, D_{\tau, 1, t+1}(\mathbf{n})\bigr)$ for $\mathbf{n} \in Z_\tau$.

By Lemmas 2 and 3, indexing all pairs $\alpha = (\tau, a)$ ($1 \le a \le s_\tau$) over $\tau \in \mathcal{T}$ by $\alpha \in \{1, \dots, M\}$, and setting $\mathbf{u}_\alpha := \Phi_\tau(\mathbf{n}^{(a)}) \in \mathbb{Z}_{>0}^{2t}$ and $P_\alpha := \{\pi_\tau(\mathbf{m}^{(c)}) : 1 \le c \le p_\tau\} \subset \mathbb{N}^{2t}$, we obtain the finite semilinear identity
$$S \;=\; \bigcup_{\alpha = 1}^M L_\alpha, \qquad L_\alpha := \mathbf{u}_\alpha + \operatorname{cone}_{\mathbb{N}}(P_\alpha).$$

---

### Step 4: $g$-Spacing Sign-Invariance and Full-Dimensional Balanced Cone

Define the positive integer spacing constant
$$g \;:=\; \operatorname{lcm}\Bigl(\{1\} \cup \bigl\{1, 2, \dots, \max_{\alpha \in [M],\, \mathbf{p} \in P_\alpha} \|\mathbf{p}\|_\infty\bigr\}\Bigr) \in \mathbb{Z}_{>0}$$
(with $\max \emptyset := 0$), and define the positive $g$-spaced wedge of YES-instances
$$S_+^{(g)} := \bigl\{ (\mathbf{x}, \mathbf{y}) \in (g\,\mathbb{Z}_{>0})^{2t} \;\big|\; \forall i \in \{1, \dots, t\},\; x_i > y_i \bigr\} \;\subseteq\; S.$$
Let $\mathcal{I}_+ := \{\alpha \in \{1, \dots, M\} \mid L_\alpha \cap S_+^{(g)} \neq \emptyset\}$, let $K_t := \{(\mathbf{x}, \mathbf{y}) \in \mathbb{R}_{\ge 0}^{2t} \mid \forall i \in [t],\; x_i \ge y_i\}$, and let $F := \{(\mathbf{x}, \mathbf{x}) \mid \mathbf{x} \in \mathbb{R}^t\} \subseteq \mathbb{R}^{2t}$.

**Lemma 4 (Sign-Invariance and Full-Dimensional Balanced Slice).**
1. *For every $\alpha \in \mathcal{I}_+$ and every period $\mathbf{p} \in P_\alpha$, we have $p_{x_i} \ge p_{y_i}$ for all $i \in \{1, \dots, t\}$ (i.e., $P_\alpha \subseteq K_t$).*
2. *There exists $\alpha^* = (\tau^*, a^*) \in \mathcal{I}_+$ such that the balanced period subset $P_{\alpha^*}^{(0)} := P_{\alpha^*} \cap F$ spans all of $F$: $\dim\bigl(\operatorname{span}_{\mathbb{R}}(P_{\alpha^*}^{(0)})\bigr) = t$.*

*Proof.*
(1) Pick any $\mathbf{z} \in L_\alpha \cap S_+^{(g)}$. Suppose for contradiction that $p_{y_i} > p_{x_i}$ for some $\mathbf{p} \in P_\alpha$ and $i \in \{1, \dots, t\}$, and set $\Delta := p_{y_i} - p_{x_i}$. Since $1 \le \Delta \le p_{y_i} \le \|\mathbf{p}\|_\infty$, $\Delta$ divides $g$. Because $\mathbf{z} \in S_+^{(g)}$, $z_{x_i} - z_{y_i}$ is a positive multiple of $g$, hence a positive multiple of $\Delta$. Setting $\ell := (z_{x_i} - z_{y_i}) / \Delta \in \mathbb{Z}_{>0}$, the point $\mathbf{z}' := \mathbf{z} + \ell \mathbf{p}$ lies in $L_\alpha \subseteq S$, yet $z'_{x_i} - z'_{y_i} = (z_{x_i} - z_{y_i}) - \ell \Delta = 0$, contradicting $\mathbf{z}' \in S$.

(2) For any integer $N \ge 1$, consider the $t$-dimensional grid of $N^t$ points
$$G_N := \bigl\{ (\mathbf{x} + g\mathbf{1},\; \mathbf{x}) \;\big|\; \mathbf{x} \in \{g, 2g, \dots, Ng\}^t \bigr\} \;\subseteq\; S_+^{(g)} \;\subseteq\; \bigcup_{\alpha \in \mathcal{I}_+} L_\alpha.$$
For each $\alpha \in \mathcal{I}_+$, partition $P_\alpha = P_\alpha^{(0)} \sqcup P_\alpha^{(>)}$, where $P_\alpha^{(0)} = P_\alpha \cap F$ and every $\mathbf{p} \in P_\alpha^{(>)}$ satisfies $\sum_{i=1}^t (p_{x_i} - p_{y_i}) \ge 1$ by part (1). Let $U := \max_{\alpha \in \mathcal{I}_+} \|\mathbf{u}_\alpha\|_\infty$. Whenever a point $\mathbf{z} = (\mathbf{x} + g\mathbf{1}, \mathbf{x}) \in G_N$ lies in $L_\alpha$, writing $\mathbf{z} = \mathbf{u}_\alpha + \sum_{\mathbf{p} \in P_\alpha^{(0)}} \lambda_{\mathbf{p}} \mathbf{p} + \sum_{\mathbf{p} \in P_\alpha^{(>)}} \lambda_{\mathbf{p}} \mathbf{p}$ ($\lambda_{\mathbf{p}} \in \mathbb{N}$) and summing $z_{x_i} - z_{y_i}$ over $i = 1, \dots, t$ gives
$$tg \;=\; \sum_{i=1}^t (u_{\alpha, x_i} - u_{\alpha, y_i}) + \sum_{\mathbf{p} \in P_\alpha^{(>)}} \lambda_{\mathbf{p}} \sum_{i=1}^t (p_{x_i} - p_{y_i}) \;\ge\; -t U + \sum_{\mathbf{p} \in P_\alpha^{(>)}} \lambda_{\mathbf{p}},$$
so $\sum_{\mathbf{p} \in P_\alpha^{(>)}} \lambda_{\mathbf{p}} \le t(g + U) =: C_0$ (independent of $N$). Thus there are at most $M' := \sum_{\alpha \in \mathcal{I}_+} (C_0 + 1)^{|P_\alpha^{(>)}|}$ possible shift vectors $\mathbf{v} = \mathbf{u}_\alpha + \sum_{\mathbf{p} \in P_\alpha^{(>)}} \lambda_{\mathbf{p}} \mathbf{p}$ across all $\alpha \in \mathcal{I}_+$ and all $\mathbf{z} \in G_N$.

If every $\alpha \in \mathcal{I}_+$ had $\dim\bigl(\operatorname{span}_{\mathbb{R}}(P_\alpha^{(0)})\bigr) \le t - 1$, then for each of the at most $M'$ shifted affine subspaces $W_\beta = \mathbf{v}_\beta + \operatorname{span}_{\mathbb{R}}(P_{\alpha(\beta)}^{(0)})$, the projection of $W_\beta$ onto the last $t$ coordinates ($\mathbf{y} = \mathbf{x}$) has dimension at most $t - 1$, so at least one coordinate $x_j$ is uniquely determined by the remaining $t - 1$ coordinates; hence $|W_\beta \cap G_N| \le N^{t-1}$. Summing over all $\beta$ yields $N^t = |G_N| \le M' N^{t-1}$, which is false for $N := M' + 1$. Thus some $\alpha^* \in \mathcal{I}_+$ satisfies $\dim\bigl(\operatorname{span}_{\mathbb{R}}(P_{\alpha^*}^{(0)})\bigr) = t$. $\square$

---

### Step 5: Active-Cycle Linear Duality

Fix $\alpha^* = (\tau^*, a^*) \in \mathcal{I}_+$ from Lemma 4, with phase chain $\sigma^{(0)} < \sigma^{(1)} < \dots < \sigma^{(R)}$ in $\{0, \dots, 2t + 1\}^k$ and homogeneous monoid $H_{\tau^*} \subseteq \mathbb{N}^{\mathcal{E}_{\tau^*}}$. Let
$$H_{\tau^*}^{(0)} := \bigl\{ \mathbf{m} \in H_{\tau^*} \;\big|\; \pi_{\tau^*}(\mathbf{m}) \in F \bigr\} = \bigl\{ \mathbf{m} \in H_{\tau^*} \;\big|\; \forall i \in [t],\; L_i(\mathbf{m}) = L_{2t+1-i}(\mathbf{m}) \bigr\},$$
and define the *active cycle subset*
$$\mathcal{E} := \bigl\{ e \in \mathcal{E}_{\tau^*} \;\big|\; \exists \mathbf{m} \in H_{\tau^*}^{(0)} \text{ with } m_e > 0 \bigr\}.$$
Note $\mathcal{E} \neq \emptyset$ since $t \ge 1$ and $\pi_{\tau^*}(H_{\tau^*}^{(0)}) \supseteq P_{\alpha^*}^{(0)}$ spans $F$. Summing one witness $\mathbf{m} \in H_{\tau^*}^{(0)}$ with $m_e > 0$ for each $e \in \mathcal{E}$ yields a strictly positive integer balanced vector $\mathbf{w}^* \in \mathbb{Z}_{>0}^{\mathcal{E}} \cap H_{\tau^*}^{(0)}$ (extended by $0$ outside $\mathcal{E}$). Because $\mathbf{w}^* \in H_{\tau^*}$ has $w^*_e \ge 1$ for every $e \in \mathcal{E}$, we have $\sum_{e \in \mathcal{E} :\, \sigma^{(r(e))}_h = 0} w^*_e a_{e, h} = 0$, whence
$$a_{e, h} = 0 \qquad \text{whenever } e \in \mathcal{E} \text{ and } \sigma^{(r(e))}_h \in \{0, 2t + 1\}$$
(the `$` case holds already by definition of $\mathcal{A}$).

For every $h \in \{1, \dots, k\}$ and $b \in \{1, \dots, 2t\}$, define the linear functional $D_h^{(b)} : \mathbb{R}^{\mathcal{E}} \to \mathbb{R}$ by
$$D_h^{(b)}(\mathbf{z}) := \sum_{e \in \mathcal{E} :\, \sigma^{(r(e))}_h = b} z_e\, a_{e, h},$$
and let $B : \mathbb{R}^{\mathcal{E}} \to \mathbb{R}^{(k-1) \cdot 2t}$ be the integer-matrix head-balance map
$$(B\mathbf{z})_{h, b} := D_1^{(b)}(\mathbf{z}) - D_h^{(b)}(\mathbf{z}) \qquad (h \in \{2, \dots, k\},\; b \in \{1, \dots, 2t\}).$$

**Lemma 5 (Linear Duality and Dual Head Matrices).**
1. *For every $\mathbf{z} \in \ker(B)$ and every $i \in \{1, \dots, t\}$, $D_1^{(i)}(\mathbf{z}) = D_1^{(2t + 1 - i)}(\mathbf{z})$.*
2. *There exist real vectors $\mathbf{c}_{h, b} \in \mathbb{R}^t$ ($h \in \{1, \dots, k\},\; b \in \{0, 1, \dots, 2t + 1\}$), with $\mathbf{c}_{h, 0} = \mathbf{c}_{h, 2t+1} = \mathbf{0}$, such that:*
   - *(Row-sum identity)* $\sum_{h=1}^k \mathbf{c}_{h, i} = \mathbf{e}_i$ *and* $\sum_{h=1}^k \mathbf{c}_{h, 2t+1-i} = -\mathbf{e}_i$ *for all $i \in \{1, \dots, t\}$;*
   - *(Active-cycle orthogonality)* $\sum_{h=1}^k a_{e, h}\, \mathbf{c}_{h, \sigma^{(r(e))}_h} = \mathbf{0}$ *for every $e \in \mathcal{E}$.*
3. *(Full-dimensional balanced flows)* *For every $j \in \{1, \dots, t\}$, there exists $\mathbf{z}^{(j)} \in \ker(B)$ such that*
$$D_h^{(b)}(\mathbf{z}^{(j)}) = \mathbf{1}[b = j] + \mathbf{1}[b = 2t + 1 - j] \qquad \forall h \in \{1, \dots, k\},\; \forall b \in \{1, \dots, 2t\}.$$

*Proof.*
(1) Since $B$ has integer entries, $\ker(B)$ has a rational basis, so it suffices to check rational $\mathbf{z} \in \ker(B)$. Pick $M_1 \in \mathbb{Z}_{>0}$ so that $\mathbf{z}' := M_1 \mathbf{z} \in \mathbb{Z}^{\mathcal{E}}$, and pick $M \in \mathbb{Z}_{>0}$ with $M > \|\mathbf{z}'\|_\infty$. Since $w^*_e \ge 1$ for all $e \in \mathcal{E}$, both $\mathbf{m}_+ := M \mathbf{w}^* + \mathbf{z}'$ and $\mathbf{m}_- := M \mathbf{w}^* - \mathbf{z}'$ lie in $\mathbb{Z}_{>0}^{\mathcal{E}}$ (extended by $0$ outside $\mathcal{E}$). Because $a_{e, h} = 0$ whenever $e \in \mathcal{E}$ and $\sigma^{(r(e))}_h = 0$, and $B \mathbf{m}_\pm = M B \mathbf{w}^* \pm M_1 B \mathbf{z} = \mathbf{0}$, both $\mathbf{m}_+$ and $\mathbf{m}_-$ belong to $H_{\tau^*}$. By Lemma 3 and Lemma 4(1), $\pi_{\tau^*}(\mathbf{m}_\pm) \in \operatorname{cone}_{\mathbb{N}}(P_{\alpha^*}) \subseteq K_t$, so for every $i \in \{1, \dots, t\}$,
$$0 \;\le\; \bigl(D_1^{(i)} - D_1^{(2t+1-i)}\bigr)(\mathbf{m}_\pm) \;=\; M \underbrace{\bigl(D_1^{(i)} - D_1^{(2t+1-i)}\bigr)(\mathbf{w}^*)}_{=\,0} \pm M_1 \bigl(D_1^{(i)} - D_1^{(2t+1-i)}\bigr)(\mathbf{z}),$$
forcing $D_1^{(i)}(\mathbf{z}) = D_1^{(2t+1-i)}(\mathbf{z})$.

(2) For each $i \in \{1, \dots, t\}$, part (1) states that the linear functional $\ell_i := D_1^{(i)} - D_1^{(2t+1-i)}$ on $\mathbb{R}^{\mathcal{E}}$ vanishes on $\ker(B)$. Since $\ker(B)^\perp = \operatorname{row}(B)$, there exist scalars $\lambda^{(i)}_{h, b} \in \mathbb{R}$ ($h \in \{2, \dots, k\},\; b \in \{1, \dots, 2t\}$) such that identically on $\mathbb{R}^{\mathcal{E}}$,
$$D_1^{(i)}(\mathbf{z}) - D_1^{(2t+1-i)}(\mathbf{z}) \;=\; \sum_{b=1}^{2t} \sum_{h=2}^k \lambda^{(i)}_{h, b}\bigl(D_1^{(b)}(\mathbf{z}) - D_h^{(b)}(\mathbf{z})\bigr).$$
Define $c^{(i)}_{h, b} := \lambda^{(i)}_{h, b}$ for $h \in \{2, \dots, k\}$, and $c^{(i)}_{1, b} := \delta_{b, i} - \delta_{b, 2t+1-i} - \sum_{h=2}^k \lambda^{(i)}_{h, b}$ for $h = 1$ ($b \in \{1, \dots, 2t\}$), with $c^{(i)}_{h, 0} = c^{(i)}_{h, 2t+1} := 0$. Setting $\mathbf{c}_{h, b} := (c^{(1)}_{h, b}, \dots, c^{(t)}_{h, b})^T \in \mathbb{R}^t$:
- For every $b \in \{1, \dots, 2t\}$, $\sum_{h=1}^k c^{(i)}_{h, b} = \delta_{b, i} - \delta_{b, 2t+1-i}$, which is the row-sum identity.
- By construction, $\sum_{b=1}^{2t} \sum_{h=1}^k c^{(i)}_{h, b} D_h^{(b)}(\mathbf{z}) = \ell_i(\mathbf{z}) - \sum_{b=1}^{2t} \sum_{h=2}^k \lambda^{(i)}_{h, b}(D_1^{(b)}(\mathbf{z}) - D_h^{(b)}(\mathbf{z})) \equiv 0$ on $\mathbb{R}^{\mathcal{E}}$. Evaluating at the standard basis vector $\mathbf{z} = \mathbf{e}_e$ for any $e \in \mathcal{E}$ (recalling $c^{(i)}_{h, 0} = c^{(i)}_{h, 2t+1} = 0$) gives $\sum_{h=1}^k a_{e, h} c^{(i)}_{h, \sigma^{(r(e))}_h} = 0$ for all $i \in [t]$, i.e., $\sum_{h=1}^k a_{e, h} \mathbf{c}_{h, \sigma^{(r(e))}_h} = \mathbf{0}$.

(3) Every Hilbert-basis generator $\mathbf{m}^{(c)} \in H_{\tau^*}$ with $\pi_{\tau^*}(\mathbf{m}^{(c)}) \in P_{\alpha^*}^{(0)}$ belongs to $H_{\tau^*}^{(0)}$, hence is supported inside $\mathcal{E}$ and lies in $\ker(B)$. By Lemma 4(2), $P_{\alpha^*}^{(0)}$ spans $F$, so each basis vector $(\mathbf{e}_j, \mathbf{e}_j) \in F$ ($j \in \{1, \dots, t\}$) is a real linear combination of $\{\pi_{\tau^*}(\mathbf{m}) : \mathbf{m} \in H_{\tau^*}^{(0)}\}$, giving $\mathbf{z}^{(j)} \in \ker(B)$ with $D_h^{(b)}(\mathbf{z}^{(j)}) = D_1^{(b)}(\mathbf{z}^{(j)}) = \mathbf{1}[b = j] + \mathbf{1}[b = 2t + 1 - j]$. $\square$

---

### Step 6: The Prefix-Sum Rank Bound

For each head $h \in \{1, \dots, k\}$, assemble two $t \times t$ real matrices $A_h, B_h \in \mathbb{R}^{t \times t}$ whose $j$-th columns ($1 \le j \le t$) are
$$(A_h)_{*, j} := \mathbf{c}_{h, j}, \qquad (B_h)_{*, j} := -\mathbf{c}_{h, 2t + 1 - j}.$$
By Lemma 5(2),
$$\sum_{h=1}^k A_h \;=\; I_t, \qquad \sum_{h=1}^k B_h \;=\; I_t.$$

For each phase $r \in \{0, 1, \dots, R\}$ and head $h \in \{1, \dots, k\}$, define the monotone $A$-cut and $B$-cut indices:
$$x_{r, h} := \min\bigl(\sigma^{(r)}_h,\; t + 1\bigr) \in \{0, 1, \dots, t + 1\}, \qquad y_{r, h} := \min\bigl(t,\; \max(0,\; 2t + 1 - \sigma^{(r)}_h)\bigr) \in \{0, 1, \dots, t\}.$$
Directly from $\sigma^{(0)}_h = 0$, $\sigma^{(R)}_h = 2t + 1$, and $\sigma^{(r+1)}_h - \sigma^{(r)}_h \in \{0, 1\}$, we record:
1. $x_{0, h} = 0$, $x_{R, h} = t + 1$, and $x_{r+1, h} - x_{r, h} \in \{0, 1\}$ for all $0 \le r \le R - 1$.
2. $y_{0, h} = t$, $y_{R, h} = 0$, and $y_{r, h} - y_{r+1, h} \in \{0, 1\}$ for all $0 \le r \le R - 1$.
3. *(Single-head mutual exclusion)* If $y_{r, h} < t$, then $\sigma^{(r)}_h \ge t + 2$, so $x_{r, h} = t + 1$; contrapositively, if $x_{r, h} \le t$, then $y_{r, h} = t$.
4. For every $j \in \{1, \dots, t\}$: $j < \sigma^{(r)}_h \iff j < x_{r, h}$, and $2t + 1 - j < \sigma^{(r)}_h \iff j > y_{r, h}$.

For any subset $S \subseteq \{1, \dots, t\}$, let $P_S \in \mathbb{R}^{t \times t}$ denote the diagonal projection matrix with $(P_S)_{j, j} = 1$ if $j \in S$ and $0$ otherwise.

**Lemma 6 (Prefix-Sum Rank Bound).** *For every phase $r^* \in \{0, 1, \dots, R\}$, the $t \times t$ matrix*
$$V(r^*) \;:=\; \sum_{h=1}^k \Bigl( A_h\, P_{\{j \in [t] :\, j < x_{r^*, h}\}} \;-\; B_h\, P_{\{j \in [t] :\, j > y_{r^*, h}\}} \Bigr)$$
*satisfies $\operatorname{rank}\bigl(V(r^*)\bigr) \le k$.*

*Proof.* Fix $r^* \in \{0, \dots, R\}$ and $j \in \{1, \dots, t\}$. For each phase $r \in \{0, \dots, R\}$ and head $h \in \{1, \dots, k\}$, set $\Delta^{(j)}_{r, h} := \sum_{e \in \mathcal{E} :\, r(e) = r} z^{(j)}_e a_{e, h} \in \mathbb{R}$ (with empty sum $0$). Multiplying Lemma 5(2) ($\sum_{h=1}^k a_{e, h} \mathbf{c}_{h, \sigma^{(r(e))}_h} = \mathbf{0}$) by $z^{(j)}_e$ and summing over all $e \in \mathcal{E}$ with $r(e) \le r^*$ yields
$$\sum_{h=1}^k \sum_{r = 0}^{r^*} \Delta^{(j)}_{r, h}\, \mathbf{c}_{h, \sigma^{(r)}_h} \;=\; \mathbf{0}.$$
Fix $h \in \{1, \dots, k\}$ and set $b_h := \sigma^{(r^*)}_h$. Since $\sigma^{(0)}_h \le \dots \le \sigma^{(R)}_h$:
- for every $b \in \{1, \dots, 2t\}$ with $b < b_h$, every phase $r$ with $\sigma^{(r)}_h = b$ satisfies $r < r^*$, so $\sum_{r \le r^* :\, \sigma^{(r)}_h = b} \Delta^{(j)}_{r, h} = D_h^{(b)}(\mathbf{z}^{(j)}) = \mathbf{1}[b = j] + \mathbf{1}[b = 2t + 1 - j]$ by Lemma 5(3);
- for every $b > b_h$, no phase $r \le r^*$ has $\sigma^{(r)}_h = b$;
- for $b = b_h$, set $\alpha^{(j)}_{r^*, h} := \sum_{r \le r^* :\, \sigma^{(r)}_h = b_h} \Delta^{(j)}_{r, h} \in \mathbb{R}$ (and note $\mathbf{c}_{h, 0} = \mathbf{c}_{h, 2t+1} = \mathbf{0}$).

Substituting this decomposition into the prefix sum and using property (4) above gives, for every $j \in \{1, \dots, t\}$,
$$V(r^*)_{*, j} \;=\; \sum_{h=1}^k \Bigl( \mathbf{1}[j < b_h]\, \mathbf{c}_{h, j} + \mathbf{1}[2t + 1 - j < b_h]\, \mathbf{c}_{h, 2t+1-j} \Bigr) \;=\; -\sum_{h=1}^k \alpha^{(j)}_{r^*, h}\, \mathbf{c}_{h, b_h}.$$
Hence all $t$ columns of $V(r^*)$ lie in $\operatorname{span}_{\mathbb{R}}\{\mathbf{c}_{1, b_1}, \dots, \mathbf{c}_{k, b_k}\}$, which has dimension at most $k$. Therefore $\operatorname{rank}(V(r^*)) \le k$. $\square$

---

### Step 7: Overlap-Free Interval Selection and Alternating Boundary-Rank Telescoping

Set $m := \binom{k}{2} + 1$ and $s := k(2k + 1) = (2k - 1)(k + 1) + 1 \ge 3$. Since $t \ge t(k) = m s$, we may pick $m$ pairwise disjoint contiguous intervals of size $s$ inside $\{1, \dots, t\}$:
$$J_q := [L_q, U_q] = \{(q - 1) s + 1, \dots, q s\} \qquad (q = 1, \dots, m),$$
with $L_q = (q - 1) s + 1 < q s = U_q$. For each $h \in \{1, \dots, k\}$ and $q \in \{1, \dots, m\}$, define the phase sets where head $h$ is strictly partial on $J_q$ in the $A$-half or $B$-half:
$$T^{(A)}_{h, q} := \bigl\{ r \in \{0, \dots, R\} \;\big|\; L_q < x_{r, h} \le U_q \bigr\}, \qquad T^{(B)}_{h, q} := \bigl\{ r \in \{0, \dots, R\} \;\big|\; L_q \le y_{r, h} < U_q \bigr\}.$$

**Lemma 7 (Overlap-Free Interval).** *There exists $q^* \in \{1, \dots, m\}$ such that*
$$\left(\bigcup_{h=1}^k T^{(A)}_{h, q^*}\right) \;\cap\; \left(\bigcup_{h=1}^k T^{(B)}_{h, q^*}\right) \;=\; \emptyset.$$

*Proof.* First, for any fixed $h$ and $q < q'$, every $r \in T^{(A)}_{h, q}$ and $r' \in T^{(A)}_{h, q'}$ satisfy $x_{r, h} \le U_q < L_{q'} < x_{r', h}$, whence $r < r'$ since $x_{\cdot, h}$ is non-decreasing. Symmetrically, every $r \in T^{(B)}_{h, q}$ and $r' \in T^{(B)}_{h, q'}$ satisfy $y_{r, h} < U_q < L_{q'} \le y_{r', h}$, whence $r > r'$ since $y_{\cdot, h}$ is non-increasing.

Second, for a single head $h$, if $r \in T^{(B)}_{h, q}$ then $y_{r, h} < U_q \le t$, so $x_{r, h} = t + 1 > U_q$ by single-head mutual exclusion, hence $r \notin T^{(A)}_{h, q}$. Thus $T^{(A)}_{h, q} \cap T^{(B)}_{h, q} = \emptyset$ for all $h, q$.

Third, call an unordered pair $\{h_1, h_2\}$ ($1 \le h_1 < h_2 \le k$) *active on $q$* if $(T^{(A)}_{h_1, q} \cap T^{(B)}_{h_2, q}) \cup (T^{(A)}_{h_2, q} \cap T^{(B)}_{h_1, q}) \neq \emptyset$. We claim each unordered pair $\{h_1, h_2\}$ is active on **at most one** $q \in \{1, \dots, m\}$. Suppose for contradiction it is active on both $q$ and $q'$ with $q < q'$. Four cases arise:
- $r \in T^{(A)}_{h_1, q} \cap T^{(B)}_{h_2, q}$ and $r' \in T^{(A)}_{h_1, q'} \cap T^{(B)}_{h_2, q'}$: monotonicity gives $r < r'$ (from $h_1$) and $r > r'$ (from $h_2$), impossible.
- $r \in T^{(A)}_{h_2, q} \cap T^{(B)}_{h_1, q}$ and $r' \in T^{(A)}_{h_2, q'} \cap T^{(B)}_{h_1, q'}$: symmetric, impossible.
- $r \in T^{(A)}_{h_1, q} \cap T^{(B)}_{h_2, q}$ and $r' \in T^{(A)}_{h_2, q'} \cap T^{(B)}_{h_1, q'}$: then $y_{r, h_2} < U_q \le t \implies x_{r, h_2} = t + 1 > U_{q'} \ge x_{r', h_2} \implies r' < r$, while simultaneously $y_{r', h_1} < U_{q'} \le t \implies x_{r', h_1} = t + 1 > U_q \ge x_{r, h_1} \implies r < r'$, impossible.
- $r \in T^{(A)}_{h_2, q} \cap T^{(B)}_{h_1, q}$ and $r' \in T^{(A)}_{h_1, q'} \cap T^{(B)}_{h_2, q'}$: symmetric, impossible.

Since there are only $\binom{k}{2}$ unordered pairs $\{h_1, h_2\}$ and $m = \binom{k}{2} + 1$ intervals, some $q^* \in \{1, \dots, m\}$ has no active pair, giving the desired disjointness. $\square$

Fix $J := J_{q^*} = [L, U]$ from Lemma 7 ($L < U$, $|J| = s$). For each phase $r \in \{0, \dots, R\}$, define the predicates
$$\mathrm{Red}(r) \iff \exists h \in [k],\; L < x_{r, h} \le U, \qquad \mathrm{Blue}(r) \iff \exists h \in [k],\; L \le y_{r, h} < U,$$
and the completed-head sets
$$S_A(r) := \{h \in [k] \mid x_{r, h} > U\}, \qquad S_B(r) := \{h \in [k] \mid y_{r, h} < L\}.$$
By Lemma 7, no $r$ satisfies both $\mathrm{Red}(r)$ and $\mathrm{Blue}(r)$. Moreover, at $r = 0$ we have $x_{0, h} = 0 \le L$ and $y_{0, h} = t \ge U$ (so $\neg\mathrm{Red}(0)$, $\neg\mathrm{Blue}(0)$, $S_A(0) = S_B(0) = \emptyset$), and at $r = R$ we have $x_{R, h} = t + 1 > U$ and $y_{R, h} = 0 < L$ (so $\neg\mathrm{Red}(R)$, $\neg\mathrm{Blue}(R)$, $S_A(R) = S_B(R) = [k]$).

**Lemma 8 (Boundary Rank Identities and Telescoping Contradiction).** *Let $[a_1, b_1], \dots, [a_p, b_p]$ ($1 \le a_1 \le b_1 < a_2 \le b_2 < \dots < a_p \le b_p \le R - 1$) be the maximal contiguous runs of phases satisfying $\mathrm{Red}(r)$ in $\{0, \dots, R\}$. Define $M(r) := \sum_{h \in S_A(r)} A_h P_J - \sum_{h \in S_B(r)} B_h P_J$. Then:*
1. *(Run structure)* *$S_A(a_1) = S_B(a_1) = \emptyset$, $S_A(b_p + 1) = [k]$, $S_A(a_{i+1}) = S_A(b_i + 1)$ for all $1 \le i \le p - 1$, $S_B(b_i + 1) = S_B(a_i)$ for all $1 \le i \le p$, and $S_A(a_i) \subsetneq S_A(b_i + 1)$ for all $1 \le i \le p$; in particular, $1 \le p \le k$.*
2. *(End-of-run boundary rank)* *$\operatorname{rank}\bigl(M(b_i + 1)\bigr) \le k + 1$ for every $i \in \{1, \dots, p\}$.*
3. *(Start-of-run boundary rank)* *$\operatorname{rank}\bigl(M(a_i)\bigr) \le k + 1$ for every $i \in \{1, \dots, p\}$.*
4. *(Contradiction)* *$s \le (2p - 1)(k + 1) \le (2k - 1)(k + 1) = s - 1$.*

*Proof.*
(1) First observe that whenever $\neg\mathrm{Red}(r)$ holds ($0 \le r \le R - 1$), no head $h$ can have $x_{r, h} = U$ (since $L < U$ would imply $\mathrm{Red}(r)$); because $x_{r+1, h} - x_{r, h} \in \{0, 1\}$, no head can cross from $\le U$ to $> U$, so $S_A(r + 1) = S_A(r)$. Applying this inductively over all non-Red gaps gives $S_A(a_1) = S_A(0) = \emptyset$, $S_A(a_{i+1}) = S_A(b_i + 1)$ for $1 \le i \le p - 1$, and $S_A(b_p + 1) = S_A(R) = [k]$ (forcing $p \ge 1$ since $S_A(0) \neq S_A(R)$).

Symmetrically, whenever $\neg\mathrm{Blue}(r)$ holds ($0 \le r \le R - 1$), no head $h$ can have $y_{r, h} = L$ (since $L < U$ would imply $\mathrm{Blue}(r)$); because $y_{r, h} - y_{r+1, h} \in \{0, 1\}$, no head can cross from $\ge L$ to $< L$, so $S_B(r + 1) = S_B(r)$. In particular, for every $r \in [a_i, b_i]$, $\mathrm{Red}(r) \implies \neg\mathrm{Blue}(r)$, whence $S_B(b_i + 1) = S_B(a_i)$. Also, if $h \in S_B(a_1)$, then $y_{a_1, h} < L \le t \implies x_{a_1, h} = t + 1 > U \implies h \in S_A(a_1) = \emptyset$, so $S_B(a_1) = \emptyset$.

Finally, for each run $[a_i, b_i]$, since $\mathrm{Red}(a_i)$ holds, pick $h_0$ with $L < x_{a_i, h_0} \le U$ (so $h_0 \notin S_A(a_i)$). By monotonicity $x_{b_i + 1, h_0} \ge x_{a_i, h_0} > L$; since $\neg\mathrm{Red}(b_i + 1)$ holds, we cannot have $x_{b_i + 1, h_0} \le U$, so $x_{b_i + 1, h_0} > U$, i.e., $h_0 \in S_A(b_i + 1)$. Thus $S_A(a_i) \subsetneq S_A(b_i + 1)$ for all $1 \le i \le p$. Since $S_A(a_1) \subsetneq S_A(a_2) \subsetneq \dots \subsetneq S_A(a_p) \subsetneq S_A(b_p + 1) = [k]$, we have $p \le k$.

(2) Set $r := b_i$, so $\mathrm{Red}(r)$ (hence $\neg\mathrm{Blue}(r)$) and $\neg\mathrm{Red}(r + 1)$ hold, and $S_B(r + 1) = S_B(r)$.
- Since $\neg\mathrm{Blue}(r)$, every $h \in [k]$ satisfies either $y_{r, h} \ge U$ ($\{j \in J : j > y_{r, h}\} = \emptyset$) or $y_{r, h} < L$ ($h \in S_B(r)$, $\{j \in J : j > y_{r, h}\} = J$).
- Since $\neg\mathrm{Red}(r + 1)$, every $h \in [k]$ satisfies either $x_{r+1, h} \le L$ or $x_{r+1, h} > U$ ($h \in S_A(r + 1)$). Using $x_{r+1, h} - x_{r, h} \in \{0, 1\}$:
  - if $h \notin S_A(r + 1)$, then $x_{r, h} \le x_{r+1, h} \le L$, so $\{j \in J : j < x_{r, h}\} = \emptyset$;
  - if $h \in S_A(r)$, then $x_{r, h} > U$, so $\{j \in J : j < x_{r, h}\} = J$;
  - if $h \in S_A(r + 1) \setminus S_A(r)$, then $x_{r, h} \le U < x_{r+1, h} \le x_{r, h} + 1$, forcing $x_{r, h} = U$ and $\{j \in J : j < x_{r, h}\} = J \setminus \{U\}$.

Evaluating $V(r) P_J$ therefore gives
$$V(b_i) P_J \;=\; \sum_{h \in S_A(b_i + 1)} A_h P_J - \sum_{h \in S_B(b_i + 1)} B_h P_J - \Bigl(\sum_{h \in S_A(b_i + 1) \setminus S_A(b_i)} A_h\Bigr) P_{\{U\}} \;=\; M(b_i + 1) - \Bigl(\sum_{h \in S_A(b_i + 1) \setminus S_A(b_i)} A_h\Bigr) P_{\{U\}}.$$
The last term is supported on the single column $U$ and hence has rank at most $1$. By Lemma 6 and rank subadditivity, $\operatorname{rank}(M(b_i + 1)) \le \operatorname{rank}(V(b_i) P_J) + 1 \le k + 1$.

(3) Set $r := a_i - 1$, so $\neg\mathrm{Red}(r)$ and $\mathrm{Red}(r + 1)$ (hence $\neg\mathrm{Blue}(r + 1)$) hold, and $S_A(r + 1) = S_A(r)$.
- Since $\neg\mathrm{Red}(r)$, every $h \in [k]$ satisfies either $x_{r, h} \le L$ ($\{j \in J : j < x_{r, h}\} = \emptyset$) or $x_{r, h} > U$ ($h \in S_A(r)$, $\{j \in J : j < x_{r, h}\} = J$).
- Since $\neg\mathrm{Blue}(r + 1)$, every $h \in [k]$ satisfies either $y_{r+1, h} \ge U$ or $y_{r+1, h} < L$ ($h \in S_B(r + 1)$). Using $y_{r, h} - y_{r+1, h} \in \{0, 1\}$:
  - if $h \notin S_B(r + 1)$, then $y_{r, h} \ge y_{r+1, h} \ge U$, so $\{j \in J : j > y_{r, h}\} = \emptyset$;
  - if $h \in S_B(r)$, then $y_{r, h} < L$, so $\{j \in J : j > y_{r, h}\} = J$;
  - if $h \in S_B(r + 1) \setminus S_B(r)$, then $y_{r+1, h} < L \le y_{r, h} \le y_{r+1, h} + 1$, forcing $y_{r, h} = L$ and $\{j \in J : j > y_{r, h}\} = J \setminus \{L\}$.

Evaluating $V(r) P_J$ therefore gives
$$V(a_i - 1) P_J \;=\; \sum_{h \in S_A(a_i)} A_h P_J - \sum_{h \in S_B(a_i)} B_h P_J + \Bigl(\sum_{h \in S_B(a_i) \setminus S_B(a_i - 1)} B_h\Bigr) P_{\{L\}} \;=\; M(a_i) + \Bigl(\sum_{h \in S_B(a_i) \setminus S_B(a_i - 1)} B_h\Bigr) P_{\{L\}}.$$
The last term is supported on the single column $L$ and hence has rank at most $1$. By Lemma 6 and rank subadditivity, $\operatorname{rank}(M(a_i)) \le \operatorname{rank}(V(a_i - 1) P_J) + 1 \le k + 1$.

(4) For $i = 1$, since $S_B(b_1 + 1) = S_B(a_1) = \emptyset$, part (2) directly gives
$$\operatorname{rank}\!\left(\sum_{h \in S_A(b_1 + 1)} A_h P_J\right) \;=\; \operatorname{rank}\bigl(M(b_1 + 1)\bigr) \;\le\; k + 1.$$
For each $i \in \{2, \dots, p\}$, since $S_B(b_i + 1) = S_B(a_i)$, subtracting $M(a_i)$ from $M(b_i + 1)$ cancels the $B_h$ terms:
$$\sum_{h \in S_A(b_i + 1) \setminus S_A(a_i)} A_h P_J \;=\; M(b_i + 1) - M(a_i),$$
so parts (2)–(3) and subadditivity of rank yield
$$\operatorname{rank}\!\left(\sum_{h \in S_A(b_i + 1) \setminus S_A(a_i)} A_h P_J\right) \;\le\; \operatorname{rank}\bigl(M(b_i + 1)\bigr) + \operatorname{rank}\bigl(M(a_i)\bigr) \;\le\; 2(k + 1).$$
By part (1), the sets $S_A(b_i + 1) \setminus S_A(a_i)$ ($i = 1, \dots, p$) form a pairwise disjoint partition of $[k]$ with $1 \le p \le k$. Since $\sum_{h=1}^k A_h = I_t$, summing over $i = 1, \dots, p$ yields
$$s \;=\; |J| \;=\; \operatorname{rank}(I_t P_J) \;=\; \operatorname{rank}\!\left(\sum_{i=1}^p \sum_{h \in S_A(b_i + 1) \setminus S_A(a_i)} A_h P_J\right) \;\le\; (k + 1) + 2(p - 1)(k + 1) \;=\; (2p - 1)(k + 1) \;\le\; (2k - 1)(k + 1) \;=\; s - 1,$$
a contradiction. $\square$

This completes the proof of Theorem 1 and resolves Yakaryılmaz's Conjecture affirmatively. $\blacksquare$

---

## Verification

The companion script [`verify.py`](verify.py) (zero floating-point or complex arithmetic; exact `int` and `fractions.Fraction` only) passes under `.venv/bin/python -B -W error -u targets/yakaryilmaz-1102.3093-lneq-1nkfa/verify.py` (`PASS`), checking:
1. The closed-form threshold $t(k) = \bigl(\binom{k}{2} + 1\bigr)k(2k+1)$ and strict contradiction margin $s = (2k-1)(k+1) + 1 \ge 3$ for $1 \le k \le 50$.
2. End-to-end simulation of a concrete normalized `1N2FA` recognizing $L_{\mathrm{neq}(1)} \cap R_1^+$ (verified by configuration-space BFS on all $1 \le x, y \le 8$), its accepting skeleton, Hilbert basis, $g$-spacing, active cycles, dual matrices $M_1, M_2$, and $\operatorname{rank}(V(r)) \le 2$ for every phase $r$.
3. Concrete dual-matrix and prefix-rank verification for a `1D3FA` at $(k, t) = (3, 3)$ (confirming why $t = 3 \le \binom{3}{2}$ permits full pair-overlap with $\operatorname{rank}(V(r)) \le 3$ at every phase).
4. Stress tests of Lemmas 7 and 8 (Yao–Rivest overlap-free interval, Red-run partition properties, and exact `Fraction`-matrix column-error identities for both boundary lemmas) across adversarial simultaneous-crossing and randomized phase chains for $k = 1, 2, 3, 4$.

## Scope and Caveats

- The proof settles the conjecture for the standard one-way non-sensing $k$-head nondeterministic finite automaton model (`1NkFA`) defined in `arXiv:1102.3093` §2 and §3.3 (in particular, §3.3 Lemma 10 / `lem:rtP1BCA-by-1P3FA` explicitly tests head coincidence by walking heads to `$` at equal speed, confirming non-sensing heads). Sensing `1NkFA`s (which can directly test tape-square coincidence of heads) are outside the model of `arXiv:1102.3093` and are not treated here.
- Our threshold $t(k) = O(k^4)$ is explicit and constructive; determining the sharpest exact minimum $t_{\min}(k)$ (e.g., whether $t_{\min}(k) = \Theta(k^2)$ as for $L_{\mathrm{twin}(t)}$) remains open.
- This proof has not been externally peer-reviewed or machine-checked in Lean 4.
