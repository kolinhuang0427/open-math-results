# Undecidability ($\Pi^0_1$-Completeness) of Subset Inclusion for Finite Flat and Circular Splicing Systems in Regular Languages

**Target:** Jean Berstel, Luc Boasson, and Isabelle Fagnot, *"Splicing systems and the Chomsky hierarchy"*, `arXiv:1102.0947v1` (`cs.FL`, 2011-02-04; *Theoretical Computer Science* **436**:2–22, 2012, `doi:10.1016/j.tcs.2012.03.008`), §3 *A decision problem*, Remark (`splicing.tex`, L718–723; also §1, L334–337).

**Explicit scope statement (`CHARTER.md` L15):** We completely and unconditionally settle the two **subset-inclusion** decision problems
$$\mathcal{L}_F(\mathcal{S}) \subseteq K \qquad \text{and} \qquad \mathcal{L}_C(\mathcal{S}) \subseteq K$$
for finite (and therefore also regular) flat and circular splicing systems $\mathcal{S}$ and regular (linear, resp. circular) languages $K$. The two **reverse-inclusion** problems $K \subseteq \mathcal{L}_F(\mathcal{S})$ and $K \subseteq \mathcal{L}_C(\mathcal{S})$ mentioned in the same remark are **not** settled here.

---

## Main Theorem

**Theorem 1.** *Both of the following decision problems are $\Pi^0_1$-complete (and in particular undecidable):*
1. *Given a finite flat splicing system $\mathcal{S} = (A, I, R)$ and a regular language $K \subseteq A^*$, decide whether $\mathcal{L}_F(\mathcal{S}) \subseteq K$.*
2. *Given a finite circular splicing system $\mathcal{S} = (A, I, R)$ and a regular circular language $K \subseteq \sim\! A^*$, decide whether $\mathcal{L}_C(\mathcal{S}) \subseteq K$.*

*Moreover, $\Pi^0_1$-hardness holds even when the alphabet $A$, the rule set $R$, and the regular language $K$ are all **fixed**, and only a single non-donor word in the finite initial set $I = I_0 \cup D$ varies (with $I_0 = \{[A^n a_0]\}$ parameterized by $n \in \mathbb{N}$, taking $\mathsf{main}(q_0) = 0$). Since every finite splicing system is regular, the same $\Pi^0_1$-hardness holds for regular flat and circular splicing systems.*

---

## 1. Definitions and $\Pi^0_1$-Membership

We follow `arXiv:1102.0947v1` (§2.1–2.2, `splicing.tex` L428–555) verbatim.
- For words $u, v \in A^*$, $u \sim v$ iff $u = xy, v = yx$ for some $x, y \in A^*$. A *circular word* is an equivalence class $\sim\! u$; $\mathrm{Lin}(C) = \{u \in A^* \mid \sim\! u \in C\}$; $\sim\! L = \{\sim\! u \mid u \in L\}$. A circular language $C$ is *regular* iff $\mathrm{Lin}(C)$ is regular.
- A splicing rule is a quadruple $r = (\alpha, \beta; \gamma, \delta) \in (A^*)^4$ (`\rul{\alpha}{\beta}{\gamma}{\delta}`).
  - **Flat splicing:** From $u = x\alpha\beta y$ and $v = \gamma z \delta$, $r$ produces $w = x\alpha\gamma z\delta\beta y$.
  - **Circular splicing:** From $\sim\! u = \sim\!(\beta x \alpha)$ and $\sim\! v = \sim\!(\gamma y \delta)$, $r$ produces $\sim\! w = \sim\!(\beta x \alpha \gamma y \delta)$.
- $\mathcal{L}_F(\mathcal{S})$ (resp. $\mathcal{L}_C(\mathcal{S})$) is the smallest linear (resp. circular) language containing $I$ and closed under all rules in $R$.

**$\Pi^0_1$-membership.** For any finite (even context-sensitive) flat or circular splicing system $\mathcal{S}$, Theorem `\ref{theo-contextsensitive}` of `arXiv:1102.0947v1` shows that $\mathcal{L}_F(\mathcal{S})$ and $\mathrm{Lin}(\mathcal{L}_C(\mathcal{S}))$ are context-sensitive, hence decidable (uniformly in $\mathcal{S}$). Since membership in a given regular language $K$ is decidable,
$$\mathcal{L}_F(\mathcal{S}) \subseteq K \iff \forall w \in A^*\,\bigl(w \notin \mathcal{L}_F(\mathcal{S}) \lor w \in K\bigr)$$
and identically for $\mathrm{Lin}(\mathcal{L}_C(\mathcal{S})) \subseteq \mathrm{Lin}(K)$, placing both problems in $\Pi^0_1$. *(For completeness, membership is actually $\Pi^0_1$ directly without quoting Theorem `\ref{theo-contextsensitive}`: $\mathcal{L}(\mathcal{S}) \subseteq K \iff$ for every finite splicing derivation tree $T$ from $I$ using $R$, the root word lies in $K$, which is a single universal quantifier over a decidable predicate.)*

---

## 2. Construction of $\mathcal{S}_{M,n}$ and $K_F, K_C$

We reduce from the complement of the halting problem for deterministic **two-counter Minsky machines** (Minsky 1961/1967), which is $\Pi^0_1$-complete. Let $M = (Q, q_0, q_h, \delta)$ have finite state set $Q$, initial state $q_0 \in Q$, halting state $q_h \in Q$ (no outgoing instruction), and two nonnegative integer counters $(c_1, c_2) \in \mathbb{N}^2$. Each $q \in Q \setminus \{q_h\}$ has a unique deterministic instruction of one of four forms:
- `INC1(q')`: $(q, c_1, c_2) \mapsto (q', c_1 + 1, c_2)$;
- `INC2(q')`: $(q, c_1, c_2) \mapsto (q', c_1, c_2 + 1)$;
- `DEC1(q^+, q^0)`: $(q, c_1, c_2) \mapsto (q^+, c_1 - 1, c_2)$ if $c_1 > 0$, else $(q^0, 0, c_2)$;
- `DEC2(q^+, q^0)`: $(q, c_1, c_2) \mapsto (q^+, c_1, c_2 - 1)$ if $c_2 > 0$, else $(q^0, c_1, 0)$.

We write $\mathrm{Halt}(M, n)$ if $M$ reaches $q_h$ starting from $(q_0, n, 0)$. (Fixing a universal two-counter machine $U$ whose halting problem from $(q_0, n, 0)$ is $\Sigma^0_1$-complete gives fixed $A, R, K$ with only $n$ varying.)

### 2.1. Expanded States, Alphabet, and Padding Words

Expand $Q$ to the finite state set $S$ indexed by $\{0, 1, \dots, M_s - 1\}$:
- $\mathsf{main}(q)$ for every $q \in Q$;
- $\mathsf{inc}(q)$ for every `INC1` or `INC2` state $q \in Q$;
- $\mathsf{probe}(q)$ for every `DEC1` or `DEC2` state $q \in Q$.

Introduce a sentinel index $M_s$ (not a valid state). Define the **donor alphabet**
$$D = \{a_0, \dots, a_{M_s}\} \cup \{b_0, \dots, b_{M_s}\} \cup \{A, B, p_a, q_a, p_b, q_b, H\} \cup \{x_a, y_a, z_a, w_a, v_a, t_a\} \cup \{x_b, y_b, z_b, w_b, v_b, t_b\},$$
and set $A = D \cup \{[, ]\}$ with $[, ] \notin D$. Define the two fixed **padding words** of length $L = M_s + 11$:
$$s_a := A x_a y_a z_a w_a v_a t_a, \qquad s_b := A x_b y_b z_b w_b v_b t_b,$$
$$u_a := p_a \, s_a \, a_0 a_1 \cdots a_{M_s} \, B \, q_a, \qquad u_b := p_b \, s_b \, b_0 b_1 \cdots b_{M_s} \, B \, q_b,$$
and their **closing predecessors** (missing the trailing $q_\tau$ on the right for Counter 1, or the leading $p_\tau$ on the left for Counter 2):
$$\hat{u}^{(1)}_\tau := u_\tau[:-1] \;\text{(missing } q_\tau\text{)}, \qquad \hat{u}^{(2)}_\tau := u_\tau[1:] \;\text{(missing } p_\tau\text{)} \qquad (\tau \in \{a, b\}).$$

*(Here Python-style slice notation denotes deleting the last or first letter; every symbol of $u_\tau$ except $A, B$ belongs uniquely to $\tau \in \{a, b\}$, so $p_\tau, q_\tau, x_\tau, y_\tau, z_\tau, w_\tau, v_\tau, t_\tau, a_i, b_i$ carry no ambiguity.)*

For $s \in \{0, \dots, M_s - 1\}$, write the unary-prefix state encodings
$$\mathbf{a}_s := a_0 a_1 \cdots a_s, \qquad \mathbf{b}_s := b_0 b_1 \cdots b_s.$$
Notice that we distinguish states strictly by checking both left and right contexts (never trusting a bare prefix $\mathbf{a}_s$ without its right boundary).

### 2.2. Initial Set, Target Regular Languages, and Macro Notation

Define the finite initial sets
$$I_F := \{[\, A^n \, \mathbf{a}_{\mathsf{main}(q_0)} \, ]\} \cup D, \qquad I_C := \{\sim\!([\, A^n \, \mathbf{a}_{\mathsf{main}(q_0)} \, ])\} \cup \{\sim\! c \mid c \in D\}.$$
Define the regular linear language
$$K_F := \{w \in A^* \mid \#_[(w) \neq 1 \;\lor\; \#_H(w) = 0\}$$
(recognized by a $4$-state DFA tracking $(\min(\#_[(w), 2),\, \min(\#_H(w), 1))$). Since $\#[(\cdot)$ and $\#_H(\cdot)$ are conjugacy-invariant, $K_F$ is closed under conjugacy, so $K_C := \sim\! K_F$ is a regular circular language with $\mathrm{Lin}(K_C) = K_F$.

Every rule in $R$ is a **single-donor insertion** $(\alpha, \beta; c, \varepsilon)$ with $c \in D$ and $|\alpha| + |\beta| \ge 2$, written concisely as
$$\alpha \# \beta \stackrel{c}{\longleftarrow}.$$
We also use two finite-sequence macros (for fixed non-empty words $\lambda, \rho$ and sequence $c_1 \cdots c_k \in D^+$):
- $\mathrm{insBefore}(\lambda, \rho;\, c_1 \cdots c_k)$ adds the $k$ rules $\lambda \# (c_{i+1} \cdots c_k \rho) \stackrel{c_i}{\longleftarrow}$ for $i = k, k-1, \dots, 1$ (inserting right-to-left).
- $\mathrm{insAfter}(\lambda, \rho;\, c_1 \cdots c_k)$ adds the $k$ rules $(\lambda c_1 \cdots c_{i-1}) \# \rho \stackrel{c_i}{\longleftarrow}$ for $i = 1, 2, \dots, k$ (inserting left-to-right).

### 2.3. Context Sets

Define the finite boundary context sets:
$$\mathcal{L}_{C_1} := \{[, u_a, u_b\} \cup \{xA \mid x \in \{[, A, q_a, q_b\}\},$$
$$\mathcal{R}_{C_2} := \{], u_a, u_b\} \cup \{By \mid y \in \{], B, u_a, u_b\}\}.$$
Note that inside $u_\tau$ ($\tau \in \{a, b\}$), the letter $A$ is always preceded by $p_\tau \notin \{[, A, q_a, q_b\}$ and the letter $B$ is always followed by $q_\tau \notin \{], B, p_a, p_b\}$ (and $u_a, u_b$ begin with $p_a, p_b$, respectively). Hence $\mathcal{L}_{C_1}$ (resp. $\mathcal{R}_{C_2}$) matches only genuine Counter-1 left contexts (resp. genuine Counter-2 right contexts) adjacent to a live $A$, a live $B$, a wall $[$ / $]$, or a **complete** $u_a / u_b$.

For the sweep rules we also define:
$$\mathcal{L}^{\mathrm{pr}}_1 := \{[\} \cup \{xA \mid x \in \{[, A, q_a, q_b\}\} \cup \{\ell u \mid \ell \in \{[, A, q_a, q_b\},\, u \in \{u_a, u_b\}\},$$
$$\mathcal{R}^{\mathrm{pr}}_2 := \{]\} \cup \{By \mid y \in \{], B, p_a, p_b\}\} \cup \{u r \mid r \in \{], B, p_a, p_b\},\, u \in \{u_a, u_b\}\},$$
$$\mathcal{L}^{\mathrm{cl}}_1 := \{[, q_a, q_b, x_a, x_b, y_a, y_b, z_a, z_b\} \cup \{xA \mid x \in \{[, A, q_a, q_b\}\},$$
$$\mathcal{R}^{\mathrm{cl}}_2 := \{], p_a, p_b, w_a, w_b, v_a, v_b, t_a, t_b\} \cup \{By \mid y \in \{], B, p_a, p_b\}\}.$$

*(Design key: $\mathcal{L}^{\mathrm{pr}}_1$ excludes every $\hat{u}^{(1)}_\tau$, $x_\tau u_\tau$, $x_\tau y_\tau u_\tau$, $x_\tau z_\tau u_\tau$, and every intermediate `CLEAN` / `D1` cell, so a Counter-1 `PROBE` wavefront can never overtake an uncleaned cell or skip a live $A$. Symmetrically, $\mathcal{R}^{\mathrm{pr}}_2$ excludes every $\hat{u}^{(2)}_\tau$, $u_\tau t_\tau$, $u_\tau v_\tau t_\tau$, $u_\tau w_\tau t_\tau$, and every intermediate `CLEAN` / `D2` cell.)*

### 2.4. The Seven Rule Families in $R$

We implement $\mathcal{S}_{M,n} = (A, I, R)$ using the exact rules emitted by `build_splicing_system` in [`verify.py`](verify.py). All rules satisfy $|\alpha| + |\beta| \ge 2$, $] \notin \alpha$, $[ \notin \beta$, $[ \notin \alpha[1:]$, and $] \notin \beta[:-1]$.

**Macro (J) — State transition $\mathbf{a}_s \Rightarrow u_a \mathbf{b}_t$ (only called with $s \neq t$).**
For a specified left context $\lambda$ and each $\rho$ in a right-context set $\mathcal{R}$ (default $\mathcal{R}_{C_2}$):
- **(J1)** $\mathrm{insAfter}(\lambda \mathbf{a}_s, \rho;\, \mathbf{b}_t)$ — writes $\mathbf{b}_t$ on the right of $\mathbf{a}_s$.
- **(J2)** $\lambda \# (\mathbf{a}_s \mathbf{b}_t \rho) \stackrel{p_a}{\longleftarrow}$, then $\mathrm{insBefore}(p_a, \mathbf{a}_s \mathbf{b}_t \rho;\, s_a)$ — inserts $p_a$ **first** (so $\lambda$ cannot double-fire on $A$), then fills $s_a$ right-to-left (as soon as $t_a$ appears before $a_0$, no active $\mathbf{a}_s$-rule can match $\mathbf{a}_s$).
- **(J3)** $\mathrm{insBefore}(p_a s_a \mathbf{a}_s, \mathbf{b}_t \rho;\, a_{s+1} \cdots a_{M_s} B q_a)$ — completes $u_a$ on the left of $\mathbf{b}_t$. *(Because $q_a, B, a_{M_s}, \dots, a_{s+1}$ are inserted right-to-left, $u_a$ is completed in the final step and never passes through $\hat{u}^{(1)}_a$.)*

**Family (B) — Return hop $\mathbf{b}_t \Rightarrow \mathbf{a}_{t'} (B?) u_b$.**
For every $t \in S$ and every $\rho \in \mathcal{R}_{C_2}$:
- If $t = \mathsf{inc}(q)$ for `INC1(q')` (let $t' = \mathsf{main}(q')$): first add $u_a \# \mathbf{b}_t \rho \stackrel{A}{\longleftarrow}$ (inserting one live $A$ into $C_1$ once; after insertion $u_a$ is followed by $A$, not $b_0$), and set $\lambda = u_a A$ and $\mathrm{inc2} = \mathrm{false}$.
- If $t = \mathsf{inc}(q)$ for `INC2(q')` (let $t' = \mathsf{main}(q')$): set $\lambda = u_a$ and $\mathrm{inc2} = \mathrm{true}$.
- Otherwise: set $t' = t$, $\lambda = u_a$, and $\mathrm{inc2} = \mathrm{false}$.

Then add:
- **(B1)** $\lambda \# (\mathbf{b}_t \rho) \stackrel{p_b}{\longleftarrow}$, then $\mathrm{insBefore}(\lambda p_b, \mathbf{b}_t \rho;\, s_b)$ — inserts $p_b$ first, then $s_b$ right-to-left (separating $\lambda$ from $\mathbf{b}_t$ before $\mathbf{a}_{t'}$ is built, preventing any collision with (J)).
- **(B2)** $\mathrm{insAfter}(\lambda, p_b s_b \mathbf{b}_t \rho;\, \mathbf{a}_{t'})$.
- **(B2b, if $\mathrm{inc2}$)** $\lambda \mathbf{a}_{t'} \# (p_b s_b \mathbf{b}_t \rho) \stackrel{B}{\longleftarrow}$ (inserts one live $B$ into $C_2$ once; set $\lambda_{\mathrm{eff}} = \lambda \mathbf{a}_{t'} B p_b s_b$; else $\lambda_{\mathrm{eff}} = \lambda \mathbf{a}_{t'} p_b s_b$).
- **(B3)** $\mathrm{insBefore}(\lambda_{\mathrm{eff}} \mathbf{b}_t, \rho;\, b_{t+1} \cdots b_{M_s} B q_b)$ — completes $u_b$ in one final step (never passing through $\hat{u}^{(2)}_b$).

**Family (S1) — Counter-1 sweep rules (markers $x_\tau, y_\tau, z_\tau$ on the left of $u_\tau$).**
Write $\mathcal{P}_1 = \{x_a u_a, x_b u_b\}$, $\mathcal{F}_1 = \{x_a y_a u_a, x_b y_b u_b\}$, $\mathcal{E}_1 = \{x_a z_a u_a, x_b z_b u_b\}$, and $\mathcal{C}_1 = \{\hat{u}^{(1)}_a, \hat{u}^{(1)}_b, u_a, u_b\}$. For each $(u, \hat{u}^{(1)}, x, y, z, p, q) \in \{(u_a, \hat{u}^{(1)}_a, x_a, y_a, z_a, p_a, q_a),\, (u_b, \hat{u}^{(1)}_b, x_b, y_b, z_b, p_b, q_b)\}$:
- **(S1-probe, R$\to$L):** $\ell \# u \pi \stackrel{x}{\longleftarrow}$ for all $\ell \in \mathcal{L}^{\mathrm{pr}}_1, \pi \in \mathcal{P}_1$.
- **(S1-found, L$\to$R):** $\phi x \# u \stackrel{y}{\longleftarrow}$ for all $\phi \in \mathcal{F}_1$.
- **(S1-empty, L$\to$R):** $[ x \# u \stackrel{z}{\longleftarrow}$ and $\eta x \# u \stackrel{z}{\longleftarrow}$ for all $\eta \in \mathcal{E}_1$.
- **(S1-clean, R$\to$L):** for every $\gamma \in \mathcal{C}_1$:
  - $xy \# u\gamma \stackrel{z}{\longleftarrow}$ and $x \# zu\gamma \stackrel{y}{\longleftarrow}$ (both `FOUND` $xyu$ and `EMPTY` $xzu$ converge to $xyzu$);
  - $\mathrm{insBefore}(xyz, u\gamma;\, u[5:-1])$ (fills $w_\tau v_\tau t_\tau a_0 \cdots a_{M_s} B$ or $b_0 \cdots b_{M_s} B$, stopping before $q$);
  - $\ell \# (xyz\, u[5:-1]\, u\gamma) \stackrel{p}{\longleftarrow}$ for all $\ell \in \mathcal{L}^{\mathrm{cl}}_1$, then $p \# (xyz\, u[5:-1]\, u\gamma) \stackrel{A}{\longleftarrow}$ (inserting $p$ first avoids double-firing on $A$ and yields $\hat{u}^{(1)} u\gamma$).
- **(S1-close):** $\hat{u}^{(1)} \# \gamma \stackrel{q}{\longleftarrow}$ for all $\gamma \in \mathcal{C}_1 \cup \mathcal{P}_1$ (closes $\hat{u}^{(1)} \to u$).

**Family (D1) — Decrementing a live $A$ into $x_a y_a u_a$.**
For any trigger string $\theta$, macro $\mathrm{dec1Hit}(\theta)$ adds:
- $\mathrm{insBefore}(\lambda, A\theta;\, x_a y_a)$ for all $\lambda \in \mathcal{L}_{C_1}$;
- $x_a y_a \# A\theta \stackrel{p_a}{\longleftarrow}$;
- $\mathrm{insBefore}(x_a y_a p_a A, \theta;\, u_a[2:])$.

Family (D1) applies $\mathrm{dec1Hit}(\pi)$ for all $\pi \in \mathcal{P}_1$.

**Family (S2) and (D2) — Exact mirror for Counter 2 (markers $w_\tau, v_\tau, t_\tau$ on the right of $u_\tau$).**
Write $\mathcal{P}_2 = \{u_a t_a, u_b t_b\}$, $\mathcal{F}_2 = \{u_a v_a t_a, u_b v_b t_b\}$, $\mathcal{E}_2 = \{u_a w_a t_a, u_b w_b t_b\}$, and $\mathcal{C}_2 = \{\hat{u}^{(2)}_a, \hat{u}^{(2)}_b, u_a, u_b\}$. For each $(u, \hat{u}^{(2)}, w, v, t, p, q)$:
- **(S2-probe, L$\to$R):** $\pi u \# r \stackrel{t}{\longleftarrow}$ for all $\pi \in \mathcal{P}_2, r \in \mathcal{R}^{\mathrm{pr}}_2$.
- **(S2-found, R$\to$L):** $u \# t\phi \stackrel{v}{\longleftarrow}$ for all $\phi \in \mathcal{F}_2$.
- **(S2-empty, R$\to$L):** $u \# t] \stackrel{w}{\longleftarrow}$ and $u \# t\eta \stackrel{w}{\longleftarrow}$ for all $\eta \in \mathcal{E}_2$.
- **(S2-clean, L$\to$R):** for every $\gamma \in \mathcal{C}_2$:
  - $\gamma u \# vt \stackrel{w}{\longleftarrow}$ and $\gamma u w \# t \stackrel{v}{\longleftarrow}$ (both converge to $uwvt$);
  - $\mathrm{insAfter}(\gamma u, wvt;\, u[1:5])$ (fills $Axyz$);
  - $\gamma u\, u[1:8] \# r \stackrel{q}{\longleftarrow}$ for all $r \in \mathcal{R}^{\mathrm{cl}}_2$, then $\mathrm{insBefore}(\gamma u\, u[1:8], q;\, u[8:-1])$ (inserting $q$ first avoids double-firing on $B$ and yields $\gamma \hat{u}^{(2)}$).
- **(S2-close):** $\gamma \# \hat{u}^{(2)} \stackrel{p}{\longleftarrow}$ for all $\gamma \in \mathcal{C}_2 \cup \mathcal{P}_2$ (closes $\hat{u}^{(2)} \to u$).

Macro $\mathrm{dec2Hit}(\theta)$ adds $\mathrm{insAfter}(\theta B, \rho;\, v_a t_a)$ for all $\rho \in \mathcal{R}_{C_2}$, $\theta B \# v_a t_a \stackrel{q_a}{\longleftarrow}$, and $\mathrm{insAfter}(\theta, B q_a v_a t_a;\, u_a[:-2])$. Family (D2) applies $\mathrm{dec2Hit}(\pi)$ for all $\pi \in \mathcal{P}_2$.

**Family (I) — Machine instructions.**
For each $q \in Q$, let $s = \mathsf{main}(q)$:
- **`HALT`:** $\lambda \mathbf{a}_s \# \rho \stackrel{H}{\longleftarrow}$ for all $\lambda \in \mathcal{L}_{C_1}, \rho \in \mathcal{R}_{C_2}$.
- **`INC1(q')` or `INC2(q')`:** **(J)**$(\lambda, s, \mathsf{inc}(q))$ for all $\lambda \in \mathcal{L}_{C_1}$.
- **`DEC1(q^+, q^0)`:** let $s_p = \mathsf{probe}(q)$, $t^+ = \mathsf{main}(q^+)$, $t^0 = \mathsf{main}(q^0)$. Add:
  - **(J)**$(\lambda, s, s_p)$ for all $\lambda \in \mathcal{L}_{C_1}$;
  - $\ell \# u \mathbf{a}_{s_p} \rho \stackrel{x}{\longleftarrow}$ for all $\ell \in \mathcal{L}^{\mathrm{pr}}_1, \rho \in \mathcal{R}_{C_2}$, and $(u, x) \in \{(u_a, x_a), (u_b, x_b)\}$ (starts `PROBE` R$\to$L; note $\rho$ prevents prefix collision with any $\mathbf{a}_{s'}$ having $s' > s_p$);
  - $\mathrm{dec1Hit}(\mathbf{a}_{s_p} \rho)$ for all $\rho \in \mathcal{R}_{C_2}$ (also prevents prefix collision inside $u_a[2:]$);
  - **(J)**$([, s_p, t^0)$, **(J)**$(\phi, s_p, t^+)$ for all $\phi \in \mathcal{F}_1$, and **(J)**$(\eta, s_p, t^0)$ for all $\eta \in \mathcal{E}_1$.
- **`DEC2(q^+, q^0)`:** let $s_p = \mathsf{probe}(q)$, $t^+ = \mathsf{main}(q^+)$, $t^0 = \mathsf{main}(q^0)$. Add:
  - **(J)**$(\lambda, s, s_p)$ for all $\lambda \in \mathcal{L}_{C_1}$;
  - $\mathbf{a}_{s_p} u \# r \stackrel{t}{\longleftarrow}$ for all $r \in \mathcal{R}^{\mathrm{pr}}_2$ and $(u, t) \in \{(u_a, t_a), (u_b, t_b)\}$ (here $u$ starts with $p_\tau \neq a_{s_p+1}$, so no prefix collision is possible);
  - $\mathrm{dec2Hit}(\lambda \mathbf{a}_{s_p})$ for all $\lambda \in \mathcal{L}_{C_1}$;
  - For all $\lambda \in \mathcal{L}_{C_1}$: **(J)**$(\lambda, s_p, t^0; \{]\})$, **(J)**$(\lambda, s_p, t^+; \{\phi\})$ for all $\phi \in \mathcal{F}_2$, and **(J)**$(\lambda, s_p, t^0; \{\eta\})$ for all $\eta \in \mathcal{E}_2$.

*(Note: in every call to (J), $s \neq t$ holds automatically because $\mathsf{main}, \mathsf{inc}, \mathsf{probe}$ are pairwise disjoint types, even if $M$ has self-loops.)*

---

## 3. Lemma 1: Zero-Bracket Isolation and Flat/Circular Equivalence

**Lemma 1.** *Let $\mathcal{S}_{M,n}^F = (A, I_F, R)$ and $\mathcal{S}_{M,n}^C = (A, I_C, R)$. Then:*
1. *For every $w \in \mathcal{L}_F(\mathcal{S}_{M,n}^F)$ (resp. $\sim\! w \in \mathcal{L}_C(\mathcal{S}_{M,n}^C)$), $\#_[(w) \ge 0$, and $\#_[(w) = 0 \iff w \in D$ (length $1$).*
2. *Every rule application producing a word with $\#[ = 1$ inserts a single letter $c \in D$ into a word with $\#[ = 1$.*
3. *Every word $w \in \mathcal{L}_F(\mathcal{S}_{M,n}^F)$ with $\#_[(w) = 1$ has the form $w = [s]$ with $s \in D^*$, and*
   $$\{\sim\! w \in \mathcal{L}_C(\mathcal{S}_{M,n}^C) \mid \#_[(w) = 1\} = \{\sim\! w \mid w \in \mathcal{L}_F(\mathcal{S}_{M,n}^F),\, \#_[(w) = 1\}.$$
4. *Consequently, $\mathcal{L}_F(\mathcal{S}_{M,n}^F) \subseteq K_F \iff \mathcal{L}_C(\mathcal{S}_{M,n}^C) \subseteq K_C \iff$ no word $w \in \mathcal{L}_F(\mathcal{S}_{M,n}^F)$ has both $\#_[(w) = 1$ and $\#_H(w) \ge 1$.*

**Proof.** Every splicing rule preserves letter multiplicities additively: $\#_\sigma(w) = \#_\sigma(u) + \#_\sigma(v)$ for all $\sigma \in A$ (in both flat and circular modes). Every initial word has $\#[ \in \{0, 1\}$, and every rule satisfies $|\alpha| + |\beta| \ge 2$ and $\gamma = c \in D, \delta = \varepsilon$.

1. By induction on derivation depth, if $\#_[(w) = 0$ then both parents satisfy $\#[ = 0$ and thus (by induction) belong to $D$ and have length $1$. Since $|u| = 1 < 2 \le |\alpha| + |\beta|$, no rule applies with first parent in $D$. Hence the $\#[ = 0$ subset is precisely $D$ (resp. $\sim\! D$).
2. If $\#_[(w) = 1$, then one parent has $\#[ = 1$ and the other has $\#[ = 0$, hence lies in $D$ and has length $1$. Again, the length-$1$ word cannot serve as the first parent $u$ since $|\alpha| + |\beta| \ge 2$; therefore $v = c \in D$ (so $z = \varepsilon$ in flat mode and $y = \varepsilon$ in circular mode), reducing the step to $u = x\alpha\beta y \mapsto x\alpha c\beta y$ (flat) and $\sim\!(\beta x\alpha) \mapsto \sim\!(\beta x\alpha c) = \sim\!(\alpha c\beta x)$ (circular).
3. Every rule has $[, ] \notin D$, $] \notin \alpha$, $[ \notin \beta$, $[ \notin \alpha[1:]$, and $] \notin \beta[:-1]$. (Checked across every rule emitted by `verify.py`.) The base word $[A^n \mathbf{a}_{\mathsf{main}(q_0)}]$ has the form $[s]$ with $s \in D^*$, and inserting $c \in D$ between $\alpha$ and $\beta$ cannot insert to the left of $[$ (as $[ \notin \beta$) or to the right of $]$ (as $] \notin \alpha$), preserving $[s]$ with $s \in D^*$. Moreover, in a circular word $\sim\!([s])$ with $s \in D^*$, no occurrence of $\alpha\beta$ can wrap across the $][$ seam (since that would require either $] \in \alpha$ or $[ \in \beta$). Thus the circular rule applications on $\sim\!([s])$ correspond bijectively to the flat rule applications on $[s]$ via $\sim\!([s]) \leftrightarrow [s]$.
4. Immediate from (3) and conjugacy-invariance of $K_F$: $\mathcal{L}_C(\mathcal{S}_{M,n}^C) \subseteq K_C \iff \mathrm{Lin}(\mathcal{L}_C(\mathcal{S}_{M,n}^C)) \subseteq K_F \iff$ no $\#[ = 1$ word in $\mathcal{L}_F(\mathcal{S}_{M,n}^F)$ contains $H$. $\square$

---

## 4. Lemma 2: Inductive Invariant and Soundness ($\neg\mathrm{Halt}(M, n) \implies \mathcal{L}_F(\mathcal{S}_{M,n}^F) \subseteq K_F$)

By Lemma 1(2)–(3), we only need to analyze the rewrite system on words $w = [s]$ ($s \in D^*$) starting from $w_0 = [A^n \mathbf{a}_{\mathsf{main}(q_0)}]$, where each step applies a single rule $\alpha \# \beta \stackrel{c}{\longleftarrow}$ to rewrite $x\alpha\beta y \to x\alpha c\beta y$.

### 4.1. Typed-Cell Grammar $\mathcal{I}$

Define the cell languages for $C_1$ (left of the active control block $\mathsf{CTRL}$) and $C_2$ (right of $\mathsf{CTRL}$):

- **Counter-1 cells** ($\tau \in \{a, b\}$, writing $(u, \hat{u}^{(1)}, x, y, z, p, q)$ for the $\tau$-tuple):
  - **Type $\mathsf{A}$** (weight $1$): $A$, or $y_a A$ (from `dec1Hit` step 1, live $A$ not yet consumed).
  - **Type $\mathsf{U}$** (weight $0$): $u_a$ or $u_b$.
  - **Type $\mathsf{H}$** (weight $0$, cleaning-in-progress): $\hat{u}^{(1)}_\tau$, or $xyz\,\mathrm{suf}(u_\tau[5:-1])\, u_\tau$, or $p\,xyz\, u_\tau[5:-1]\, u_\tau$, or $pA\,xyz\, u_\tau[5:-1]\, u_\tau$.
  - **Type $\mathsf{P}$** (weight $0$, active probe): $x_\tau u_\tau$.
  - **Type $\mathsf{F}$** (weight $0$, found): $x_\tau y_\tau u_\tau$, or `dec1Hit` stages $x_a y_a A$ or $x_a y_a p_a A\,\mathrm{suf}(u_a[2:])$. *(Note: the moment $x_a$ is inserted in `dec1Hit`, the cell flips from weight $1$ to weight $0$ — recording the decrement of $c_1$ by $1$!)*
  - **Type $\mathsf{E}$** (weight $0$, empty): $x_\tau z_\tau u_\tau$.

- **Counter-2 cells** (exact mirror):
  - **Type $\mathsf{B}$** (weight $1$): $B$, or $Bv_a$, or $Bv_a t_a$.
  - **Type $\mathsf{U}$** (weight $0$): $u_a$ or $u_b$.
  - **Type $\mathsf{H}$** (weight $0$): $\hat{u}^{(2)}_\tau$, or $u_\tau\, u_\tau[1:k]\, w_\tau v_\tau t_\tau$ ($1 \le k \le 5$), or $u_\tau\, u_\tau[1:8]\, \mathrm{suf}(u_\tau[8:-1])\, q_\tau$.
  - **Type $\mathsf{P}$** (weight $0$): $u_\tau t_\tau$.
  - **Type $\mathsf{F}$** (weight $0$): $u_\tau v_\tau t_\tau$, or `dec2Hit` stages $\mathrm{pref}(u_a[:-2])\, B q_a v_a t_a$. *(The moment $q_a$ is inserted in `dec2Hit`, the cell flips from weight $1$ to weight $0$!)*
  - **Type $\mathsf{E}$** (weight $0$): $u_\tau w_\tau t_\tau$.

Define the nine mutually exclusive **control block** shapes $\mathsf{CTRL}$:
1. **`a_main`$(s)$:** $\mathbf{a}_s$ ($s \in S$).
2. **`halt`$(s)$:** $\mathbf{a}_s H^+$ (only allowed if $s = \mathsf{main}(q_h)$).
3. **`J1`$(s, t, k)$:** $\mathbf{a}_s \mathbf{b}_k$ ($0 \le k \le t$, valid transition $(s \to t)$).
4. **`J2`$(s, t)$:** $p_a\,\mathrm{suf}(s_a)\,\mathbf{a}_s \mathbf{b}_t$ (valid transition $(s \to t)$).
5. **`J3`$(s, t)$:** $p_a s_a \mathbf{a}_s\,\mathrm{suf}(a_{s+1}\cdots a_{M_s} B q_a)\,\mathbf{b}_t$ (valid transition $(s \to t)$).
6. **`b_wait`$(t)$:** $\mathbf{b}_t$ (or $A\mathbf{b}_t$ if $t = \mathsf{inc}(q)$ for `INC1`).
7. **`B1`$(t)$:** $(A?)\, p_b\,\mathrm{suf}(s_b)\,\mathbf{b}_t$ (with $A$ iff $t = \mathsf{inc}(q)$ for `INC1`).
8. **`B2`$(t, t', k)$:** $(A?)\, \mathbf{a}_k\, p_b s_b \mathbf{b}_t$ ($0 \le k \le t'$, target $t'$ determined by $t$).
9. **`B2b/B3`$(t, t')$:** $(A?)\, \mathbf{a}_{t'}\, (B?)\, p_b s_b \mathbf{b}_t\, \mathrm{suf}(b_{t+1}\cdots b_{M_s} B q_b)$ (with $B$ allowed iff $t = \mathsf{inc}(q)$ for `INC2`).

We assign each word $w = [C_1\,\mathsf{CTRL}\,C_2]$ a **logical configuration** $\pi(w) = (q_{\mathrm{eff}}, c_1, c_2)$:
- Counter weights: $c_1(w) = \#_{\mathsf{A}}(C_1) + \mathbf{1}[\text{`INC1` in `b\_wait`/`B1–B3`}]$ (note that once `INC1` inserts $A$ inside $\mathsf{CTRL}$, that $A$ stays counted by the pending indicator until `(B3)` completes $u_b$ and shifts $A$ into $C_1$); symmetrically $c_2(w) = \#_{\mathsf{B}}(C_2) + \mathbf{1}[\text{`INC2` in `b\_wait`/`B1–B3`}]$.
- Control state: $q_{\mathrm{eff}} = q$ when $\mathsf{CTRL}$ is `a_main`/`halt` at $\mathsf{main}(q)$, `J1–J3` leaving $\mathsf{main}(q)$ or $\mathsf{probe}(q)$, or `b_wait`/`B1–B3` at $\mathsf{inc}(q)$ (already carrying target $q'$); for `b_wait`/`B1–B3` at $\mathsf{main}(q)$ or $\mathsf{probe}(q)$, $q_{\mathrm{eff}} = q$.

### 4.2. Inductive Invariant $\mathcal{I}$

A word $w = [s]$ satisfies $\mathcal{I}$ if it parses as $w = [C_1\,\mathsf{CTRL}\,C_2]$ such that:
- **(I1) Reachability:** $\pi(w)$ is reachable in $M$ from $(q_0, n, 0)$ (where for $\mathsf{CTRL}$ at $\mathsf{probe}(q)$ of `DEC1(q^+, q^0)`, either $c_1 > 0$ and $(q, c_1, c_2)$ is reachable, or a fresh `F` suffix exists with $(q^+, c_1, c_2) = \delta(q, c_1+1, c_2)$ reachable, or a fresh `E` suffix exists with $c_1 = 0$ and $(q^0, 0, c_2) = \delta(q, 0, c_2)$ reachable; symmetrically for `DEC2`).
- **(I2) No stray `P` cells:**
  - If $\mathsf{CTRL}$ is **not** at $\mathsf{probe}(q)$ for a `DEC1` instruction, then $C_1$ contains **no** $\mathsf{P}$ cell.
  - If $\mathsf{CTRL}$ is **not** at $\mathsf{probe}(q)$ for a `DEC2` instruction, then $C_2$ contains **no** $\mathsf{P}$ cell.
- **(I3) Active probe wavefront separation (for `DEC1` $\mathsf{probe}(q)$):** Either:
  - *(Phase P)* $C_1 = W \, \mathsf{P}^r$ ($r \ge 0$) with $W \in \{\mathsf{A}, \mathsf{U}, \mathsf{H}, \mathsf{F}, \mathsf{E}\}^*$, and **no** cell of type $\mathsf{H}, \mathsf{F}, \mathsf{E}$ (nor an unclosed `D1` stage) sits at the right end of $W$ immediately left of $\mathsf{P}$ when $r > 0$;
  - *(Phase F)* $C_1 = W \, \mathsf{F}^m \, \mathsf{P}^r$ ($m \ge 1, r \ge 0$), where the leftmost fresh $\mathsf{F}$ replaced a live $\mathsf{A}$ cell (so $c_1$ was decremented by $1$ from a reachable state with $c_1 + 1 > 0$);
  - *(Phase E)* $C_1 = \mathsf{E}^m \, \mathsf{P}^r$ ($m \ge 1, r \ge 0$) — i.e., **zero** $\mathsf{A}$ cells exist anywhere in $C_1$ ($c_1 = 0$).
  (And the exact mirror holds for `DEC2` $\mathsf{probe}(q)$ on $C_2$.)
- **(I4) Cleaning-queue integrity:** Every $\mathsf{H}$ cell in $C_1$ (resp. $C_2$) is immediately followed on its right (resp. left) by a cell in $\{\mathsf{U}, \mathsf{H}, \mathsf{P}\}$ — in particular, never by $\mathsf{A}$ or $\mathsf{CTRL}$ (resp. $\mathsf{B}$ or $\mathsf{CTRL}$).
- **(I5) No premature `H`:** $H$ appears in $w$ only in `halt`$(\mathsf{main}(q_h))$.

### 4.3. Proof of Preservation (Case Analysis over All Seven Rule Families)

**Base case:** $w_0 = [A^n \mathbf{a}_{\mathsf{main}(q_0)}]$ has $C_1 = \mathsf{A}^n$, $\mathsf{CTRL} = \mathsf{a\_main}(\mathsf{main}(q_0))$, $C_2 = \varepsilon$, $\pi(w_0) = (q_0, n, 0)$, no `P`/`H`/`F`/`E` cells, and no $H$. Hence $w_0$ satisfies $\mathcal{I}$.

**Inductive step:** Assume $w = [C_1\,\mathsf{CTRL}\,C_2]$ satisfies $\mathcal{I}$ and some rule $r \in R$ applies to $w$ yielding $w'$.

1. **No cross-boundary misparsing / no double-firing:**
   - Every cell in $C_1, C_2$ starts with $A, B, p_\tau, x_\tau, y_\tau$ and ends with $A, B, q_\tau, u_\tau, t_\tau, v_\tau, w_\tau$ (and intermediate `CLEAN` / `D1` / `D2` cells never contain $a_0$ or $b_0$ adjacent to $\mathcal{L}_{C_1}$ on the left and $\mathcal{R}_{C_2}$ on the right). Specifically:
     - Inside $u_\tau$, $a_0$ is preceded by $t_a \notin \mathcal{L}_{C_1}$, and $b_0$ is preceded by $t_b \notin \{u_a, u_a A\}$.
     - Inside $\mathsf{CTRL}$, no `J1–J3` intermediate has $p_a$ absent with $s_a$ complete, no `J2–J3` intermediate has $\lambda$ adjacent to $a_0$ (since $p_a$ is inserted first), no `B1–B3` intermediate has $\lambda$ adjacent to $b_0$ (since $p_b$ is inserted first), and every `a_main`/`DEC1`/`DEC2`/`HALT` rule checks a full right context in $\mathcal{R}_{C_2}$ (or $u_\tau$), excluding every `B1–B3` intermediate (which ends in $p_b s_b \mathbf{b}_t \cdots$, not $u_b$).
   - Because every rule inserting $A$ checks $\mathcal{L}_{C_1}$ (or $p_a$ in `S1-clean`) which never ends in $p_\tau$, and inserts $p_\tau$ first before $A$, no $A$-insertion fires twice. Symmetrically, every rule inserting $B$ inserts $q_\tau$ first before $B$ (or inserts $B$ only before $b_{M_s}$ / $p_b s_b$, never before $\mathcal{R}_{C_2}$), so no $B$-insertion fires twice.
   - Because every `DEC1` rule matching $\mathbf{a}_{s_p}$ checks $\rho \in \mathcal{R}_{C_2}$ on the right, no prefix $\mathbf{a}_{s_p}$ of a larger state $\mathbf{a}_{s'}$ ($s' > s_p$) or of $u_a$ can ever trigger `DEC1`. Symmetrically, every `DEC2` rule matching $\mathbf{a}_{s_p}$ requires $u_a$ or $u_b$ (starting with $p_\tau \neq a_{s_p+1}$) immediately on its right, so no prefix collision is possible.

2. **Family (J) and Instruction (I) jumps:**
   - A `HALT` rule requires $\lambda \mathbf{a}_s \rho$ with $\lambda \in \mathcal{L}_{C_1}, \rho \in \mathcal{R}_{C_2}$ and $s = \mathsf{main}(q_h)$, which can only match `a_main`/`halt` at $\mathsf{main}(q_h)$. By (I1), $q_h$ is reachable from $(q_0, n, 0)$, preserving (I5) (and contradicting $\neg\mathrm{Halt}(M, n)$).
   - An `INC1`/`INC2` jump only fires in `a_main` at $\mathsf{main}(q)$, leaving $C_1, C_2$ unchanged and advancing `CTRL` monotonically through `J1` $\to$ `J2` $\to$ `J3` $\to$ `b_wait`$(\mathsf{inc}(q))$, with $u_a$ (type $\mathsf{U}$) appended to $C_1$. Note that (I2)–(I4) are preserved because $u_a$ has type $\mathsf{U}$.
   - A `DEC1`/`DEC2` initiation jump only fires in `a_main` at $\mathsf{main}(q)$, leaving $C_1, C_2$ unchanged and advancing to `b_wait`$(\mathsf{probe}(q))$, appending $u_a$ (type $\mathsf{U}$) to $C_1$.
   - A `DEC1` exit jump only fires in `a_main` at $\mathsf{probe}(q)$:
     - On $\lambda = [$: $C_1$ is empty, so $c_1 = 0$ identically; jumps to `b_wait`$(t^0)$, preserving (I1)–(I4) (zero $\mathsf{P}$ cells in $C_1$).
     - On $\lambda = \phi \in \mathcal{F}_1$: by (I3), we must be in Phase F (since in Phase P, $\mathsf{F}$ cannot sit adjacent to $\mathsf{CTRL}$ when $r=0$, and when $r>0$ a $\mathsf{P}$ cell separates it from $\mathsf{CTRL}$; in Phase E no $\mathsf{F}$ sits at the right end). Thus $c_1$ was already decremented by $1$ from a reachable state with $c_1 + 1 > 0$. Jumping to `b_wait`$(t^+)$ appends $u_a$ (type $\mathsf{U}$) directly to the right of $\phi$ (so $\phi$ joins the cleaning queue, zero $\mathsf{P}$ cells remain!), preserving (I1)–(I4)!
     - On $\lambda = \eta \in \mathcal{E}_1$: by (I3), we must be in Phase E, so $c_1 = 0$. Jumping to `b_wait`$(t^0)$ appends $u_a$ (type $\mathsf{U}$) directly to the right of $\eta$ (zero $\mathsf{P}$ cells remain!), preserving (I1)–(I4)!
   - A `DEC2` exit jump is the exact mirror image (using $\rho = ]$, $\rho \in \mathcal{F}_2$, $\rho \in \mathcal{E}_2$, and noting that (B3) inserts $u_b$ of type $\mathsf{U}$ directly to the left of $\rho$, immediately enabling `S2-clean` with zero $\mathsf{P}$ cells remaining in $C_2$).

3. **Family (B):**
   - For `INC1`: $u_a \# \mathbf{b}_{\mathsf{inc}(q)} \rho \stackrel{A}{\longleftarrow}$ inserts one live $A$ (type $\mathsf{A}$) at the right end of $C_1$, shifting the pending $+1$ into $\#_{\mathsf{A}}(C_1)$ (exact preservation of $c_1$!), and advances `b_wait` through `B1` $\to$ `B2` $\to$ `B3` $\to$ `a_main`$(t')$ while prepending $u_b$ (type $\mathsf{U}$) to $C_2$.
   - For `INC2`: `B2b` inserts one live $B$ (type $\mathsf{B}$) at the left end of $C_2$ (exact preservation of $c_2$!), and `B3` completes $u_b$ (type $\mathsf{U}$) to the right of $B$, yielding `a_main`$(t')$.
   - For all other $t$: preserves $(C_1, C_2)$ weights and prepends $u_b$ (type $\mathsf{U}$) to $C_2$.
   - All of (I1)–(I5) are preserved (no `P` cell is created, and `U` satisfies (I4)).

4. **Family (S1) and (D1) (and exact mirror (S2) and (D2)):**
   - **(S1-probe):** Converts a $\mathsf{U}$ cell into $\mathsf{P}$ only when its immediate right neighbor is $\mathbf{a}_{s_p}\rho$ (`DEC1` `probe(q)`) or $\pi \in \mathcal{P}_1$ (Phase P), AND its immediate left neighbor lies in $\mathcal{L}^{\mathrm{pr}}_1$. By inspection of every cell definition in §4.1:
     - $\mathsf{H}$ cells end in $B$ (`uh1`) or have $B$ (from $u[5:-1]$) immediately before $u$ — **rejected** by $\mathcal{L}^{\mathrm{pr}}_1$;
     - $\mathsf{F}$ cells have $y_\tau$ immediately before $u$ (or $A$ preceded by $p_a$ in `dec1Hit`) — **rejected** by $\mathcal{L}^{\mathrm{pr}}_1$;
     - $\mathsf{E}$ cells have $z_\tau$ immediately before $u$ — **rejected** by $\mathcal{L}^{\mathrm{pr}}_1$;
     - $\mathsf{P}$ cells have $x_\tau$ immediately before $u$ — **rejected** by $\mathcal{L}^{\mathrm{pr}}_1$.
     Thus `S1-probe` only applies in Phase P, never overtakes any $\mathsf{H}, \mathsf{F}, \mathsf{E}$ cell, and never skips a live $\mathsf{A}$ cell! Preserves (I1)–(I5).
   - **(D1):** Fires only when a live $A$ (type $\mathsf{A}$) is immediately left of $\pi \in \mathcal{P}_1$ or $\mathbf{a}_{s_p}\rho$ (so we are in Phase P, with $c_1 \ge 1$). Inserting $y_a$ keeps type $\mathsf{A}$ (weight $1$); inserting $x_a$ transitions the cell to fresh type $\mathsf{F}$ (weight $0$, decrementing $c_1$ by $1$!) and enters Phase F, turning $A$ into $x_a y_a u_a$. Note that `dec1Hit` completes its $p_a, u_a[2:]$ steps without ever matching $\mathcal{L}^{\mathrm{pr}}_1$, $\mathcal{C}_1$, or $\mathbf{a}_{s_p}\rho$ (since $a_0 \cdots a_{s_p}$ is followed by $a_{s_p+1}$, not $\rho$). Preserves (I1)–(I5).
   - **(S1-found):** Requires $\phi x u$ with $\phi \in \mathcal{F}_1$ and $xu \in \mathcal{P}_1$. By (I3), no stale $\mathsf{F}$ cell can be immediately left of a $\mathsf{P}$ cell, so $\phi$ must be in the fresh $\mathsf{F}$ run of Phase F. Converts one $\mathsf{P}$ to $\mathsf{F}$, advancing the Phase F frontier rightward. Preserves (I1)–(I5).
   - **(S1-empty):** Fires on $[xu$ (proving the **entire** prefix of $C_1$ is empty, i.e. $C_1 = \mathsf{P}^r$, hence **zero** $\mathsf{A}$ cells exist in $C_1$ and $c_1 = 0$!), entering Phase E, or on $\eta xu$ with $\eta \in \mathcal{E}_1$ (again necessarily fresh Phase E since no stale $\mathsf{E}$ can sit left of $\mathsf{P}$), advancing Phase E rightward. Preserves (I1)–(I5).
   - **(S1-clean) & (S1-close):** `S1-clean` requires a right neighbor $\gamma \in \mathcal{C}_1$ (type $\mathsf{U}$ or $\mathsf{H}$, never $\mathsf{P}$!), and `S1-close` requires $\gamma \in \mathcal{C}_1 \cup \mathcal{P}_1$ (closing an already-formed $\hat{u}^{(1)}$ to $u$). Hence `S1-clean` can only rewrite stale $\mathsf{F}/\mathsf{E}$ cells sitting left of a $\mathsf{U}/\mathsf{H}$ cell, and each step of `S1-clean`/`S1-close` advances $\mathsf{F}/\mathsf{E} \to \mathsf{H} \to \mathsf{U}$ while preserving weight $0$ and (I4) (because $\gamma$ is type $\mathsf{U}$ or $\mathsf{H}$ for `S1-clean`, and closing $\mathsf{H} \to \mathsf{U}$ leaves all neighbors satisfied). Preserves (I1)–(I5).

By induction, every $\#[ = 1$ word $w \in \mathcal{L}_F(\mathcal{S}_{M,n}^F)$ satisfies $\mathcal{I}$. If $\neg\mathrm{Halt}(M, n)$, then $\mathsf{main}(q_h)$ is unreachable, so by (I1) and (I5) no $\#[ = 1$ word contains $H$, i.e., $\mathcal{L}_F(\mathcal{S}_{M,n}^F) \subseteq K_F$. $\square$

---

## 5. Lemma 3: Completeness ($\mathrm{Halt}(M, n) \implies \mathcal{L}_F(\mathcal{S}_{M,n}^F) \not\subseteq K_F$)

**Lemma 3.** *If $M$ reaches $(q_h, c_1, c_2)$ from $(q_0, n, 0)$ in $T$ steps, then $\mathcal{L}_F(\mathcal{S}_{M,n}^F)$ contains a word of the form $[s_1 H s_2]$ with $s_1, s_2 \in D^*$ (hence $\#[ = 1$ and $\#_H \ge 1$, so $[s_1 H s_2] \notin K_F$).*

**Proof.** We prove by induction on $t \in \{0, 1, \dots, T\}$ that if $(q_t, c_1^{(t)}, c_2^{(t)})$ is the configuration of $M$ after $t$ steps, then $\mathcal{L}_F(\mathcal{S}_{M,n}^F)$ contains a **clean** word
$$w_t = [\, C_1^{(t)} \, \mathbf{a}_{\mathsf{main}(q_t)} \, C_2^{(t)} \,]$$
with $C_1^{(t)} \in \{A, u_a, u_b\}^*$, $\#_A(C_1^{(t)}) = c_1^{(t)}$, $C_2^{(t)} \in \{B, u_a, u_b\}^*$, and $\#_B(C_2^{(t)}) = c_2^{(t)}$.

- **Base ($t = 0$):** $w_0 = [A^n \mathbf{a}_{\mathsf{main}(q_0)}] \in I_F$ is clean with $(q_0, n, 0)$.
- **Step ($t \to t+1$):** Note that the immediate left context of $\mathbf{a}_{\mathsf{main}(q_t)}$ lies in $\mathcal{L}_{C_1}$ (since $C_1^{(t)} \in \{A, u_a, u_b\}^*$) and the immediate right context lies in $\mathcal{R}_{C_2}$ (since $C_2^{(t)} \in \{B, u_a, u_b\}^*$).
  - **`INC1(q')`:** Apply (J) to reach $[C_1^{(t)} u_a \mathbf{b}_{\mathsf{inc}(q_t)} C_2^{(t)}]$, then the `INC1` rule of (B) to insert $A$, then (B1)–(B3) to reach $[C_1^{(t)} u_a A \mathbf{a}_{\mathsf{main}(q')} u_b C_2^{(t)}]$, which is clean with $(q', c_1^{(t)} + 1, c_2^{(t)})$.
  - **`INC2(q')`:** Apply (J) to reach $[C_1^{(t)} u_a \mathbf{b}_{\mathsf{inc}(q_t)} C_2^{(t)}]$, then (B1)–(B2b)–(B3) to reach $[C_1^{(t)} u_a \mathbf{a}_{\mathsf{main}(q')} B u_b C_2^{(t)}]$, which is clean with $(q', c_1^{(t)}, c_2^{(t)} + 1)$.
  - **`DEC1(q^+, q^0)`:** Apply (J) to reach $[C_1^{(t)} u_a \mathbf{b}_{\mathsf{probe}(q_t)} C_2^{(t)}]$ and then (B) to reach $[C_1^{(t)} u_a \mathbf{a}_{\mathsf{probe}(q_t)} u_b C_2^{(t)}]$ (let $C_1' := C_1^{(t)} u_a \in \{A, u_a, u_b\}^+$). Repeatedly apply `S1-probe` right-to-left across the maximal trailing run of $u_a, u_b$ cells in $C_1'$ (possible because every prefix of $C_1'$ ends in $[, A, u_a, u_b$, so $\mathcal{L}^{\mathrm{pr}}_1$ holds at every step!).
    - *Case $c_1^{(t)} > 0$:* Write $C_1' = P \, A \, u_1 \cdots u_r$ ($r \ge 1$, $P \in \{A, u_a, u_b\}^*$, $u_i \in \{u_a, u_b\}$). After $r$ probe steps we reach $[P A (x_1 u_1) \cdots (x_r u_r) \mathbf{a}_{\mathsf{probe}(q_t)} u_b C_2^{(t)}]$. Apply (D1) to turn $A$ into $x_a y_a u_a$, then $r$ steps of `S1-found` left-to-right to reach $[P (x_a y_a u_a) (x_1 y_1 u_1) \cdots (x_r y_r u_r) \mathbf{a}_{\mathsf{probe}(q_t)} u_b C_2^{(t)}]$. Apply (J) to jump to $\mathsf{main}(q^+)$ (appending $u_a$ to the right of $x_r y_r u_r$) and (B) to return to $\mathbf{a}_{\mathsf{main}(q^+)}$, yielding a word with $u_a \in \mathcal{C}_1$ immediately right of $x_r y_r u_r$. Now run `S1-clean` + `S1-close` right-to-left across all $r+1$ cells $(x_a y_a u_a), (x_1 y_1 u_1), \dots, (x_r y_r u_r)$, turning each $x_\tau y_\tau u_\tau$ into $u_\tau u_\tau$. The result is clean with state $q^+$, $c_1 = \#_A(P) = c_1^{(t)} - 1$, and $c_2 = c_2^{(t)}$.
    - *Case $c_1^{(t)} = 0$:* Write $C_1' = u_1 \cdots u_r$ ($r \ge 1$). After $r$ probe steps we reach $[(x_1 u_1) \cdots (x_r u_r) \mathbf{a}_{\mathsf{probe}(q_t)} u_b C_2^{(t)}]$. Apply `S1-empty` at $[x_1 u_1$ and then $r-1$ times left-to-right to reach $[(x_1 z_1 u_1) \cdots (x_r z_r u_r) \mathbf{a}_{\mathsf{probe}(q_t)} u_b C_2^{(t)}]$. Apply (J) to jump to $\mathsf{main}(q^0)$ (appending $u_a$) and (B) to return to $\mathbf{a}_{\mathsf{main}(q^0)}$, then run `S1-clean` + `S1-close` right-to-left across all $r$ cells to turn each $x_\tau z_\tau u_\tau$ into $u_\tau u_\tau$. The result is clean with state $q^0$, $c_1 = 0$, and $c_2 = c_2^{(t)}$.
  - **`DEC2(q^+, q^0)`:** Exact mirror image using `S2-probe`, (D2), `S2-found`/`S2-empty`, (J), (B), and `S2-clean` + `S2-close`.
- **Halting:** At $t = T$, $w_T = [C_1^{(T)} \mathbf{a}_{\mathsf{main}(q_h)} C_2^{(T)}]$ admits the `HALT` rule of Family (I), producing $[C_1^{(T)} \mathbf{a}_{\mathsf{main}(q_h)} H C_2^{(T)}] \in \mathcal{L}_F(\mathcal{S}_{M,n}^F) \setminus K_F$. (Note that $C_1^{(T)}, C_2^{(T)} \in D^*$.) $\square$

---

## 6. Proof of Theorem 1

By Section 1, both subset-inclusion problems lie in $\Pi^0_1$. Given a deterministic two-counter Minsky machine $M$ and $n \in \mathbb{N}$ (or fixing a universal machine $U$ and taking $n \in \mathbb{N}$ as input), the construction of $(\mathcal{S}_{M,n}^F, K_F)$ and $(\mathcal{S}_{M,n}^C, K_C)$ in Section 2 is effective (and leaves $A, R, K_F, K_C$ fixed when $M = U$). Combining Lemmas 1, 2, and 3:
$$\mathcal{L}_F(\mathcal{S}_{M,n}^F) \subseteq K_F \iff \mathcal{L}_C(\mathcal{S}_{M,n}^C) \subseteq K_C \iff \neg\mathrm{Halt}(M, n).$$
Since $\neg\mathrm{Halt}(U, n)$ is $\Pi^0_1$-complete (Minsky 1961/1967), both subset-inclusion problems are $\Pi^0_1$-complete and hence undecidable. $\square$

---

## 7. Verification Summary

[`verify.py`](verify.py) (pure stdlib, zero floats, zero `ast.Div`) builds $\mathcal{S}_{M,n}$ directly from the specification above and checks:
1. Rule syntax audit ($c \in D$, $|\alpha\beta| \ge 2$, zero `][`-wrap conditions, single-letter $0$-`[` closure, conjugacy invariance of $K_F$).
2. Exhaustive BFS with invariant $\mathcal{I}$ verification and direct circular-vs-flat splicing bijection on `M8` (`3000` words, `80` direct circular bijection checks) and `M1` (`1094` words — entire reachable $1$-`[` graph, `80` direct circular bijection checks).
3. Multi-mode traces (`right`, `left`, and LCG random interleavings) with periodic invariant $\mathcal{I}$ verification on `M2` (all 4 `DEC1`/`DEC2` branches $\to$ `HALT`), `M3` (non-halting loop exercising all 4 branches, `0` false halts across $4 \times 12{,}000$ steps), `M5` (`init_c1 = 3`, self-loops on `DEC1` and `DEC2` $\to$ `HALT`), and the fixed-$(A, R, K)$ family `M_even(n)` for $n \in \{0, 1, 2, 3, 4\}$ (`n = 0, 2, 4` halt; `n = 1, 3` do not halt).
