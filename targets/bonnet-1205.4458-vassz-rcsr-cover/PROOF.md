# Reducing Repeated Control-State Reachability for $\mathrm{VASS}_z$ to Cover Computation

## Problem Statement and Main Result

We resolve the open problem posed by Rémi Bonnet, Alain Finkel, Jérôme Leroux, and Marc Zeitoun, *"Model Checking Vector Addition Systems with one zero-test"*, *Logical Methods in Computer Science* **8**(2:11):1–25 (published June 19, 2012; `doi:10.2168/LMCS-8(2:11)2012`, `arXiv:1205.4458`):

- **Section 1, p. 3:** *"Finally, we show that the repeated control state reachability for vector addition systems with states and one zero-test is decidable, as well as LTL model-checking, by reducing these problems to the reachability problem. Note that, for VASS (with no zero-test), both problems can be reduced to the computation of the cover set. We do not know whether there is such a reduction between the corresponding problems for VASS with one zero test, and we leave it as an open problem."*
- **Section 7, p. 20:** *"We leave as an open question whether the repeated control state reachability for $\mathrm{VASS}_z$ can be reduced to the computation of the cover."*
- **Section 8, p. 23:** *"Observe that, more precisely, we have used the decidability of the reachability problem for VAS in Section 4, and this cannot be avoided to get Theorem 4.1. However, to decide the repeated control state reachability problem in Section 7, we have also used a reduction to the decidability of the reachability problem, this time for $\mathrm{VAS}_z$. It is not clear whether one can avoid it: we leave it as an open problem."*

### Main Theorem

**Theorem 1.** *The repeated control-state reachability problem (`RCSR`) for Vector Addition Systems with States and one zero-test ($\mathrm{VASS}_z$) effectively reduces to computing the minimal basis of the cover set of $\mathrm{VASS}_z$ instances (specifically, $|Q| + 1$ cover computations for the normalized $\mathrm{VASS}_z$, where $|Q| = |Q_{\mathrm{orig}}| + |T_z|$), followed by post-processing that uses only zero-test-free (ordinary) $\mathrm{VASS}$ algorithms — namely ordinary $\mathrm{VASS}$ coverability-based `RCSR`, ordinary $\mathrm{VASS}$ reachability and basic linear asymptotic overapproximation, polyhedral facet enumeration, and integer linear programming. In particular, `RCSR` (and hence $\omega$-regular / `LTL` model-checking) for $\mathrm{VASS}_z$ is decidable without invoking $\mathrm{VAS}_z$ or $\mathrm{VASS}_z$ reachability.*

**Remark (Complexity context).** Subsequent complexity breakthroughs established that plain $\mathrm{VASS}$ reachability is Ackermann-complete (Czerwiński–Orlikowski, *FOCS 2021*; Leroux, *FOCS 2021*) and that reachability for $\mathrm{VASS}$ with nested zero-tests is also Ackermann-complete (Guttenberg–Czerwiński–Lasota, *LICS 2025*). Since plain $\mathrm{VASS}$ zero-reachability reduces in logspace to $\mathrm{VASS}_z$ coverability (by tracking $x_0 = \sum_{i=1}^d x_i$ in the zero-tested counter), $\mathrm{VASS}_z$ coverability, $\mathrm{VASS}_z$ reachability, and $\mathrm{VASS}_z$ `RCSR` all belong to the same Ackermann-complete complexity class. Theorem 1 provides a **direct structural reduction** from `RCSR` for $\mathrm{VASS}_z$ to computing $\mathrm{VASS}_z$ covers that completely avoids invoking $\mathrm{VASS}_z$ reachability (Reinhardt 2008; Bonnet 2011) or universal Ackermann-machine simulations, and directly answers both the Section 7 and Section 8 formulations of Bonnet–Finkel–Leroux–Zeitoun (2012).

---

## 1. Preliminaries and Definitions

We follow the exact notation of Bonnet, Finkel, Leroux, and Zeitoun (2012, §§2–3, §5, §7).

- Let $\mathbb{N}_\omega := \mathbb{N} \cup \{\omega\}$ ordered by $n \le \omega$ for all $n \in \mathbb{N}_\omega$, with pointwise ordering $\le$ on $\mathbb{N}_\omega^d$, and $\omega + z = \omega$ for all $z \in \mathbb{Z}$. For $M \subseteq \mathbb{N}_\omega^d$, $\mathrm{Lim}\,M$ denotes the set of componentwise limits of sequences in $M$, and $\downarrow M := \{x \in \mathbb{N}_\omega^d : \exists y \in M,\; x \le y\}$. Every downward-closed set $D \subseteq \mathbb{N}^d$ admits a unique finite **minimal basis** $B \subseteq \mathbb{N}_\omega^d$ (the $\le$-maximal elements of $\mathrm{Lim}\,D$) such that $\mathrm{Lim}\,D = \downarrow B$ and $D = \mathbb{N}^d \cap \downarrow B$.
- For $x, y \in \mathbb{N}^d$, write $x \le_1 y$ if $x(1) = y(1)$ and $x(i) \le y(i)$ for all $i \in \{2, \dots, d\}$.
- A **$\mathrm{VASS}_z$** of dimension $d \ge 1$ is a tuple $V = \langle A, a_z, \delta, x_{\mathrm{in}}, Q, T, q_{\mathrm{in}} \rangle$, where $A$ is a finite alphabet of actions, $a_z \notin A$ is the zero-test action, $\delta : A \cup \{a_z\} \to \mathbb{Z}^d$, $x_{\mathrm{in}} \in \mathbb{N}^d$, $Q$ is a finite nonempty set of control states, $T \subseteq Q \times (A \cup \{a_z\}) \times Q$, and $q_{\mathrm{in}} \in Q$. Semantics on $Q \times \mathbb{N}^d$:
  - $(p, x) \xrightarrow{a} (q, y)$ for $a \in A$ iff $(p, a, q) \in T$ and $y = x + \delta(a) \in \mathbb{N}^d$;
  - $(p, x) \xrightarrow{a_z} (q, y)$ iff $(p, a_z, q) \in T$, $x(1) = 0$, and $y = x + \delta(a_z) \in \mathbb{N}^d$.
  Notice that all transitions of $V$ are monotonic with respect to $\le_1$: if $(p, x) \xrightarrow{w} (q, x')$ and $x \le_1 y$, then $(p, y) \xrightarrow{w} (q, x' + (y - x))$.
- Write $V_{\text{no-}z} := \langle A, \delta|_A, x_{\mathrm{in}}, Q, T \cap (Q \times A \times Q), q_{\mathrm{in}} \rangle$ for the underlying ordinary (zero-test-free) $\mathrm{VASS}$.
- For each $q \in Q$, let $\mathrm{Reach}(V, q) := \{x \in \mathbb{N}^d : (q_{\mathrm{in}}, x_{\mathrm{in}}) \xrightarrow{*}_V (q, x)\}$, let $\mathrm{Cover}(V, q) := \downarrow \mathrm{Reach}(V, q) \cap \mathbb{N}^d$, and for the filter $f := (0, \omega, \dots, \omega) \in \mathbb{N}_\omega^d$, let
  $$\Downarrow_f \mathrm{Reach}(V, q) := \downarrow\bigl\{x \in \mathrm{Reach}(V, q) : x(1) = 0\bigr\} \cap \mathbb{N}^d.$$
- **Repeated Control-State Reachability (`RCSR`):** Given $(V, q_f)$ with $q_f \in Q$, decide whether there exists an infinite sequence $(x_j)_{j \ge 1}$ in $\mathbb{N}^d$ such that $(q_{\mathrm{in}}, x_{\mathrm{in}}) \xrightarrow{*}_V (q_f, x_1)$ and $(q_f, x_j) \xrightarrow{+}_V (q_f, x_{j+1})$ for all $j \ge 1$.

### Preprocessing and Cover Extraction

**Lemma 1 (Normalization and Cover Extraction).** *Given a $\mathrm{VASS}_z$ $V$ and $q_f \in Q$:*

1. *By splitting each zero-test transition $t = (p, a_z, q) \in T$ into $(p, a_z^0, q_t)$ with displacement $\mathbf{0}$ (testing $x(1) = 0$) followed by a non-zero-test transition $(q_t, a_t, q)$ with displacement $\delta(a_z)$ (where $q_t \notin Q_{\mathrm{orig}}$ is fresh), we obtain an equivalent normalized $\mathrm{VASS}_z$ with state set $Q$ of size $|Q_{\mathrm{orig}}| + |T_z|$ and $\delta(a_z) = \mathbf{0}$, preserving `RCSR` of $q_f$. Assume henceforth that $V$ is normalized with $\delta(a_z) = \mathbf{0}$ and state set $Q$.*
2. *Using $|Q| + 1$ calls to a $\mathrm{VASS}_z$ cover-basis oracle (Theorem 6.6 of Bonnet–Finkel–Leroux–Zeitoun, 2012, which uses only plain $\mathrm{VAS}$ reachability), one can compute the minimal basis $B_f \subseteq \mathbb{N}_\omega^d$ of $\mathrm{Cover}(V, q_f)$ and, for every $q \in Q$ (including the fresh post-zero-test states $q_t$), the minimal basis $R(q) \subseteq \{0\} \times \mathbb{N}_\omega^{d-1}$ of $\Downarrow_f \mathrm{Reach}(V, q)$.*

*Proof.* (1) Any run in the normalized system that leaves $q_t$ (in particular, any infinite run or any run reaching a state in the original $Q_{\mathrm{orig}}$) immediately executes $a_t$ (the unique outgoing transition from $q_t$), which is enabled iff $x + \delta(a_z) \in \mathbb{N}^d$, matching $t$ exactly without adding visits to $q_f$ (a finite run that enters $q_t$ when $x + \delta(a_z) \notin \mathbb{N}^d$ simply deadlocks at $q_t$).

(2) Computing the minimal basis of $\mathrm{Cover}(V)$ (with states encoded as mutually exclusive $1$-bounded counters) directly yields $B_f$ as the basis elements whose indicator on $q_f$ is $1$. For each $q \in Q$, form $V_q$ by adding a fresh sink state $q_{\mathrm{sink}}$ (no outgoing transitions) and one zero-test transition $(q, a_z, q_{\mathrm{sink}})$ (with $\delta(a_z) = \mathbf{0}$). Then $\mathrm{Reach}(V_q, q_{\mathrm{sink}}) = \{x \in \mathrm{Reach}(V, q) : x(1) = 0\}$, so the minimal basis of $\mathrm{Cover}(V_q, q_{\mathrm{sink}})$ equals $R(q)$. $\square$

### Dichotomy for `RCSR`

By Lemma 7.1 (and its proof, p. 21) of Bonnet–Finkel–Leroux–Zeitoun (2012), $q_f$ is visited infinitely often in $V$ if and only if at least one of the following two cases holds:

- **Case (i) (Zero-test-free cycle):** There exist $x, y \in \mathbb{N}^d$ and $w \in A^+$ such that $(q_{\mathrm{in}}, x_{\mathrm{in}}) \xrightarrow{*}_V (q_f, x) \xrightarrow{w}_{V_{\text{no-}z}} (q_f, y)$ and $x \le y$.
- **Case (ii) (Cycle with zero-tests):** There exist $q^* \in Q$, $y_1, y_2 \in \{0\} \times \mathbb{N}^{d-1}$ with $y_1 \le y_2$, an integer $m \ge 1$, zero-test-free words $u_1, \dots, u_m \in A^*$, and zero-test transitions $t_1, \dots, t_m \in T_z := T \cap (Q \times \{a_z\} \times Q)$ such that
  $$(q_{\mathrm{in}}, x_{\mathrm{in}}) \xrightarrow{*}_V (q^*, y_1) \xrightarrow{u_1 t_1 u_2 t_2 \cdots u_m t_m}_V (q^*, y_2),$$
  and at least one configuration visited along some segment $u_\ell$ (including its endpoints) has control state $q_f$.

(Indeed, in the proof of Lemma 7.1 on p. 21, when $a_z$ is fired infinitely often, Dickson's lemma yields two visits $(q^*, y_1)$ and $(q^*, y_2)$ immediately after firing $a_z$ with $y_1 \le y_2$ and $y_1(1) = y_2(1) = 0$, separated by a nonempty run visiting $q_f$ and ending with $a_z$. Conversely, since $y_1 \le_1 y_2$, $\le_1$-monotonicity allows iterating $u_1 t_1 \cdots u_m t_m$ infinitely often.)

---

## 2. Deciding Case (i) via Cover and Ordinary $\mathrm{VASS}$ `RCSR`

For each minimal basis element $b \in B_f \subseteq \mathbb{N}_\omega^d$, construct the **ordinary (zero-test-free) $\mathrm{VASS}$** $W_b$ of dimension $d$ as follows:
- Control states: $Q \cup \{q_{\mathrm{init}}\}$, where $q_{\mathrm{init}} \notin Q$ is fresh.
- Initial vector $\tilde{b} \in \mathbb{N}^d$: $\tilde{b}(i) := b(i)$ if $b(i) < \omega$, and $\tilde{b}(i) := 0$ if $b(i) = \omega$.
- Transitions:
  1. For each coordinate $i \in \{1, \dots, d\}$ with $b(i) = \omega$, a pumping self-loop $(q_{\mathrm{init}}, +e_i, q_{\mathrm{init}})$;
  2. A jump transition $(q_{\mathrm{init}}, \mathbf{0}, q_f)$;
  3. All zero-test-free transitions $T \cap (Q \times A \times Q)$ of $V$.

**Proposition 2.** *Case (i) holds for $(V, q_f)$ if and only if there exists $b \in B_f$ such that `RCSR` holds for $(W_b, q_f)$. Consequently, given $B_f$, Case (i) is decidable using only ordinary $\mathrm{VASS}$ coverability-based `RCSR` (in $\mathrm{EXPSPACE}$, without invoking $\mathrm{VASS}$ or $\mathrm{VASS}_z$ reachability).*

*Proof.* ($\Rightarrow$) Suppose $(q_{\mathrm{in}}, x_{\mathrm{in}}) \xrightarrow{*}_V (q_f, x) \xrightarrow{w}_{V_{\text{no-}z}} (q_f, y)$ with $x \le y$ and $w \in A^+$. Then $x \in \mathrm{Cover}(V, q_f) = \mathbb{N}^d \cap \downarrow B_f$, so $x \le b$ for some $b \in B_f$. In $W_b$, starting from $(q_{\mathrm{init}}, \tilde{b})$, pump each coordinate $i$ with $b(i) = \omega$ exactly $x(i)$ times to reach $(q_{\mathrm{init}}, x')$ where $x'(i) = b(i) \ge x(i)$ if $b(i) < \omega$ and $x'(i) = x(i)$ if $b(i) = \omega$. Thus $x' \ge x$. Jumping to $(q_f, x')$ and firing $w \in A^+$ yields $(q_f, x') \xrightarrow{w}_{W_b} (q_f, x' + (y - x))$ with $x' + (y - x) \ge x'$ by $\le$-monotonicity, witnessing `RCSR` for $(W_b, q_f)$.

($\Leftarrow$) Suppose $q_f$ is visited infinitely often in $W_b$ for some $b \in B_f$. Since $q_{\mathrm{init}}$ has no incoming transitions from $Q$, after leaving $q_{\mathrm{init}}$ the infinite run stays in $Q$ using only transitions in $A$. By Dickson's lemma, there exist $x_0, x, y \in \mathbb{N}^d$, $u \in A^*$, and $w \in A^+$ such that $(q_{\mathrm{init}}, \tilde{b}) \xrightarrow{*} (q_{\mathrm{init}}, x_0) \xrightarrow{\mathbf{0}} (q_f, x_0) \xrightarrow{u}_{V_{\text{no-}z}} (q_f, x) \xrightarrow{w}_{V_{\text{no-}z}} (q_f, y)$ with $x \le y$. Here $x_0(i) = b(i)$ whenever $b(i) < \omega$, and $x_0(i) \in \mathbb{N}$ is finite whenever $b(i) = \omega$. Since $b \in B_f \subseteq \mathrm{Lim}\,\mathrm{Cover}(V, q_f) = \downarrow \mathrm{Lim}\,\mathrm{Reach}(V, q_f)$, there exists a sequence $(r_n)_{n \ge 0}$ in $\mathrm{Reach}(V, q_f)$ with $\lim_{n \to \infty} r_n \ge b$. Choosing $n$ sufficiently large ensures $r_n \ge x_0$. By $\le$-monotonicity of $u, w \in A^*$,
$$(q_{\mathrm{in}}, x_{\mathrm{in}}) \xrightarrow{*}_V (q_f, r_n) \xrightarrow{u}_{V_{\text{no-}z}} \bigl(q_f,\; x + (r_n - x_0)\bigr) \xrightarrow{w}_{V_{\text{no-}z}} \bigl(q_f,\; y + (r_n - x_0)\bigr),$$
with $x + (r_n - x_0) \le y + (r_n - x_0)$ and $w \in A^+$, establishing Case (i).

Decidability of `RCSR` for ordinary $\mathrm{VASS}$ via coverability graphs (in $\mathrm{EXPSPACE}$) is classical (Esparza, 1994/1998; Habermehl, 1997; Blockelet–Schmitz, *MFCS 2011*). $\square$

---

## 3. Zero-Plane Finiteness Theorem for Case (ii)

For the remainder of the proof, fix a control state $q^* \in Q$ and a maximal basis element $b \in R(q^*) \subseteq \{0\} \times \mathbb{N}_\omega^{d-1}$ of $\Downarrow_f \mathrm{Reach}(V, q^*)$. Partition $\{2, \dots, d\} = F \sqcup \Omega$ into the finite and $\omega$-coordinates of $b$:
$$F := \bigl\{j \in \{2, \dots, d\} : b(j) < \omega\bigr\}, \qquad \Omega := \bigl\{i \in \{2, \dots, d\} : b(i) = \omega\bigr\}, \qquad k := |\Omega|.$$
For any vector $z \in \mathbb{N}_\omega^d$, write $z|_F \in \mathbb{N}_\omega^{|F|}$ and $z|_\Omega \in \mathbb{N}_\omega^k$ for its projections onto $F$ and $\Omega$. Define the **finite zero-plane vertex set** associated with $b$:
$$\mathcal{S}(b) := \Bigl\{ (q, v) \in Q \times \mathbb{N}^{|F|} \;:\; \exists c \in R(q) \text{ such that } c|_\Omega = \omega,\; c|_F \in \mathbb{N}^{|F|},\; \text{and } v \le c|_F \Bigr\}.$$
Because $Q$ and every $R(q)$ are finite, $\mathcal{S}(b)$ is finite and effectively computable from $\{R(q) : q \in Q\}$. Moreover, $s^* := (q^*, b|_F) \in \mathcal{S}(b)$ (witnessed by $c = b \in R(q^*)$).

For any ordered triple $e = ((q, v), \beta, (q', v')) \in \mathcal{S}(b) \times \{0, 1\} \times \mathcal{S}(b)$, define its **zero-test-free displacement set** $D(e) \subseteq \mathbb{Z}^k$ to be the set of all vectors $\delta(u)|_\Omega \in \mathbb{Z}^k$ such that there exist a word $u \in A^*$ and a zero-test transition $(p, a_z, q') \in T_z$ satisfying:
1. in the projected zero-test-free $\mathrm{VASS}$ $V_{\text{no-}z}|_{\{1\} \cup F}$ on coordinates $\{1\} \cup F$, there is a valid run $(q, (0, v)) \xrightarrow{u} (p, (0, v'))$;
2. $\beta = 1$ if and only if at least one configuration along $(q, (0, v)) \xrightarrow{u} (p, (0, v'))$ (including its endpoints $q$ and $p$) has control state $q_f$.

**Theorem 3 (Zero-Plane Finiteness).** *Case (ii) holds for $(V, q_f)$ if and only if there exist $q^* \in Q$, a maximal basis element $b \in R(q^*)$, and a strongly connected subset of triples $E_0 \subseteq \mathcal{S}(b) \times \{0, 1\} \times \mathcal{S}(b)$ containing the vertex $s^* = (q^*, b|_F)$ and at least one triple with $\beta = 1$, such that the following condition $\Pi(E_0)$ holds:*
$$\exists (n_e)_{e \in E_0} \in (\mathbb{N}_{>0})^{E_0} \text{ satisfying Kirchhoff's law},\quad \exists \Delta_{e, 1}, \dots, \Delta_{e, n_e} \in D(e) \quad \text{with} \quad \sum_{e \in E_0} \sum_{r = 1}^{n_e} \Delta_{e, r} \ge \mathbf{0}. \tag{$\Pi(E_0)$}$$
*(Here Kirchhoff's law requires $\sum_{e = (s, \beta, s') \in E_0} n_e = \sum_{e = (s'', \beta, s) \in E_0} n_e$ at every vertex $s \in \mathcal{S}(b)$.)*

*Proof.* ($\Rightarrow$) Assume Case (ii) holds: there exist $q^* \in Q$, $y_1, y_2 \in \{0\} \times \mathbb{N}^{d-1}$ with $y_1 \le y_2$, $m \ge 1$, words $u_1, \dots, u_m \in A^*$, and zero-test transitions $t_\ell = (p_\ell, a_z, q_\ell) \in T_z$ ($q_0 = q_m = q^*$) forming a valid run
$$(q_{\mathrm{in}}, x_{\mathrm{in}}) \xrightarrow{*}_V (q_0, z_0) \xrightarrow{u_1 t_1} (q_1, z_1) \xrightarrow{u_2 t_2} \cdots \xrightarrow{u_m t_m} (q_m, z_m),$$
with $z_0 = y_1$, $z_m = y_2$, $z_\ell(1) = 0$ for all $\ell \in \{0, \dots, m\}$, and at least one segment $u_\ell$ visiting $q_f$.

Since $y_1 \in \Downarrow_f \mathrm{Reach}(V, q^*) \subseteq \downarrow R(q^*)$, choose a maximal basis element $b \in R(q^*)$ with $y_1 \le b$, and define $F, \Omega$ as above. Let $\sigma \in \{0\} \times \mathbb{N}^{d-1}$ be the shift $\sigma(1) := 0$, $\sigma(j) := b(j) - y_1(j) \ge 0$ for $j \in F$, and $\sigma(i) := 0$ for $i \in \Omega$. By $\le_1$-monotonicity of $V$, shifting every configuration by $\sigma$ gives a valid run
$$(q_0, \hat{z}_0) \xrightarrow{u_1 t_1} (q_1, \hat{z}_1) \xrightarrow{u_2 t_2} \cdots \xrightarrow{u_m t_m} (q_m, \hat{z}_m),$$
where $\hat{z}_\ell := z_\ell + \sigma \in \{0\} \times \mathbb{N}^{d-1}$, $\hat{z}_0|_F = b|_F$, and $\hat{z}_m \ge_1 \hat{z}_0$.

Because $b \in R(q^*)$ is maximal in $\Downarrow_f \mathrm{Lim}\,\mathrm{Reach}(V, q^*) = \mathrm{Lim}\,\Downarrow_f \mathrm{Reach}(V, q^*)$, there exists a sequence of reachable vectors $r^{(M)} \in \mathrm{Reach}(V, q^*)$ with $r^{(M)}(1) = 0$ and $\lim_{M \to \infty} r^{(M)} = b$. For all sufficiently large $M$, $r^{(M)}|_F = b|_F = \hat{z}_0|_F$ and $r^{(M)}|_\Omega \ge \hat{z}_0|_\Omega + M \cdot \mathbf{1}$. Setting $\tau^{(M)} := r^{(M)} - \hat{z}_0 \in \{0\} \times \mathbb{N}^{d-1}$, we have $\tau^{(M)}(1) = 0$, $\tau^{(M)}|_F = \mathbf{0}$, and $\tau^{(M)}(i) \to \infty$ for all $i \in \Omega$.

We establish two maximality consequences:

1. **Exact return on $F$ ($\hat{z}_m|_F = b|_F$):** Suppose $\hat{z}_m(j^*) > \hat{z}_0(j^*) = b(j^*)$ for some $j^* \in F$. Let $w := u_1 t_1 \cdots u_m t_m$. For every large $M$, $r^{(M)} \ge_1 \hat{z}_0$, so $\le_1$-monotonicity allows firing $w^M$ from $(q^*, r^{(M)})$ to reach $(q^*, r^{(M)} + M(\hat{z}_m - \hat{z}_0)) \in \mathrm{Reach}(V, q^*)$. A convergent subsequence of these reachable vectors has a limit $b' \in \Downarrow_f \mathrm{Lim}\,\mathrm{Reach}(V, q^*)$ with $b' \ge b$ and $b'(j^*) = \omega > b(j^*)$, contradicting maximality of $b \in R(q^*)$. Hence $\hat{z}_m|_F = \hat{z}_0|_F = b|_F$.

2. **Membership in $\mathcal{S}(b)$ ($(q_\ell, \hat{z}_\ell|_F) \in \mathcal{S}(b)$ for every $\ell \in \{0, \dots, m\}$):** Fix $\ell \in \{0, \dots, m\}$. Firing the prefix $u_1 t_1 \cdots u_\ell t_\ell$ from $(q^*, r^{(M)})$ (valid for large $M$ by $\le_1$-monotonicity) reaches $(q_\ell, \hat{z}_\ell + \tau^{(M)}) \in \mathrm{Reach}(V, q_\ell)$. Letting $M \to \infty$ gives
   $$\bigl(0,\; \hat{z}_\ell|_F,\; \omega|_\Omega\bigr) = \lim_{M \to \infty} \bigl(\hat{z}_\ell + \tau^{(M)}\bigr) \in \Downarrow_f \mathrm{Lim}\,\mathrm{Reach}(V, q_\ell) = \downarrow R(q_\ell).$$
   Hence there exists $c_\ell \in R(q_\ell)$ with $(0, \hat{z}_\ell|_F, \omega|_\Omega) \le c_\ell$, which immediately forces $c_\ell|_\Omega = \omega$. We claim that $c_\ell(j) < \omega$ for every $j \in F$. Suppose for contradiction that $c_\ell(j^*) = \omega$ for some $j^* \in F$. Since $c_\ell \in R(q_\ell)$ is maximal in $\Downarrow_f \mathrm{Lim}\,\mathrm{Reach}(V, q_\ell)$, there exists a sequence of reachable vectors $p^{(M)} \in \mathrm{Reach}(V, q_\ell)$ with $p^{(M)}(1) = 0$ and $\lim_{M \to \infty} p^{(M)} = c_\ell$. For all sufficiently large $M$, $p^{(M)} \ge_1 \hat{z}_\ell$ (on coordinates where $c_\ell$ is finite, $p^{(M)}$ equals $c_\ell \ge \hat{z}_\ell$; on coordinates where $c_\ell$ is $\omega$, $p^{(M)} \to \infty$). Firing the suffix $u_{\ell+1} t_{\ell+1} \cdots u_m t_m$ from $(q_\ell, p^{(M)})$ yields reachable configurations $(q^*, \hat{z}_m + (p^{(M)} - \hat{z}_\ell)) \in \mathrm{Reach}(V, q^*)$. Since $\hat{z}_m|_F = b|_F$, $p^{(M)} - \hat{z}_\ell \ge \mathbf{0}$, $p^{(M)}(j^*) \to \infty$, and $p^{(M)}|_\Omega \to \infty$, any convergent subsequence has a limit $b'' \in \Downarrow_f \mathrm{Lim}\,\mathrm{Reach}(V, q^*)$ with $b'' \ge b$ and $b''(j^*) = \omega > b(j^*)$, again contradicting maximality of $b \in R(q^*)$. Thus $c_\ell|_F \in \mathbb{N}^{|F|}$ and $\hat{z}_\ell|_F \le c_\ell|_F$, so $(q_\ell, \hat{z}_\ell|_F) \in \mathcal{S}(b)$.

Now let $\beta_\ell \in \{0, 1\}$ indicate whether $u_\ell$ visits $q_f$, and form the triple $e_\ell := ((q_{\ell-1}, \hat{z}_{\ell-1}|_F), \beta_\ell, (q_\ell, \hat{z}_\ell|_F))$. Since $\hat{z}_0|_F = \hat{z}_m|_F = b|_F$, the sequence $e_1, \dots, e_m$ is a closed walk through $s^* = (q^*, b|_F)$ in $\mathcal{S}(b)$, so its support $E_0 := \{e_1, \dots, e_m\}$ is strongly connected, contains $s^*$, and contains at least one triple with $\beta = 1$. Setting $n_e := |\{\ell : e_\ell = e\}| \ge 1$ gives a positive integer Kirchhoff flow with $\delta(u_\ell)|_\Omega \in D(e_\ell)$ and $\sum_{\ell=1}^m \delta(u_\ell)|_\Omega = \hat{z}_m|_\Omega - \hat{z}_0|_\Omega \ge \mathbf{0}$, establishing $\Pi(E_0)$.

($\Leftarrow$) Conversely, assume $q^* \in Q$, $b \in R(q^*)$, and a strongly connected $E_0 \subseteq \mathcal{S}(b) \times \{0, 1\} \times \mathcal{S}(b)$ containing $s^* = (q^*, b|_F)$ and at least one $\beta = 1$ triple satisfy $\Pi(E_0)$ with Kirchhoff flow $(n_e)_{e \in E_0}$ and displacements $\Delta_{e, r} \in D(e)$ ($1 \le r \le n_e$). By Euler's theorem for directed multigraphs, because $E_0$ is strongly connected and $(n_e)$ is a positive Kirchhoff flow, there exists an Eulerian closed walk $e_1, \dots, e_m$ starting and ending at $s^* = (q^*, b|_F)$ that traverses each triple $e \in E_0$ exactly $n_e$ times. Assigning each occurrence of $e$ one of its witness runs $(u_{e, r}, t_{e, r})$ (with $\delta(u_{e, r})|_\Omega = \Delta_{e, r}$) yields a word $w := u_1 t_1 \cdots u_m t_m \in (A \cup \{a_z\})^+$ such that:
- $w$ is fireable from $(q^*, (0, b|_F))$ on coordinates $\{1\} \cup F$ (hitting $x(1) = 0$ at every $t_\ell$) and returns to $(q^*, (0, b|_F))$;
- $w$ visits $q_f$ at least once (via the $\beta = 1$ triple in $E_0$);
- $\delta(w)|_\Omega = \sum_{e \in E_0} \sum_{r=1}^{n_e} \Delta_{e, r} \ge \mathbf{0}$.

Let $M_0 := \max\{0,\; \max_{p \text{ prefix of } w,\; i \in \Omega} (-\delta(p)(i))\} \in \mathbb{N}$. Since $b \in R(q^*) \subseteq \Downarrow_f \mathrm{Lim}\,\mathrm{Reach}(V, q^*)$ is maximal, there exists a reachable configuration $(q^*, r) \in \mathrm{Reach}(V, q^*)$ with $r(1) = 0$, $r|_F = b|_F$, and $r(i) \ge M_0$ for every $i \in \Omega$. Starting from $(q^*, r)$, the word $w$ is fireable in $V$ and reaches $(q^*, r + \delta(w))$ with $r \le_1 r + \delta(w)$. Iterating $w$ infinitely often yields an infinite run visiting $q_f$ infinitely often, establishing Case (ii). $\square$

---

## 4. Deciding $\Pi(E_0)$ Using Only Plain-$\mathrm{VASS}$ Asymptotic Overapproximation

Fix $q^* \in Q$, $b \in R(q^*)$, and a strongly connected $E_0 \subseteq \mathcal{S}(b) \times \{0, 1\} \times \mathcal{S}(b)$. If $k = |\Omega| = 0$, then $D(e) \subseteq \{\mathbf{0}\}$ is nonempty iff the corresponding zero-test-free plain-$\mathrm{VASS}$ reachability query from $(q, (0, v))$ to $(p, (0, v'))$ (with flag $\beta$) succeeds (equivalently, testing nonemptiness of $\widehat{D}(e)$ via Fact 4 / Corollary V.7 at $k = 0$ of Guttenberg–Czerwiński–Lasota, *LICS 2025*), so $\Pi(E_0)$ reduces directly to $|E_0|$ plain-$\mathrm{VASS}$ reachability queries (zero zero-tests). Assume henceforth that $k \ge 1$.

### Encoding $D(e)$ as a Plain-$\mathrm{VASS}$ Section

For each triple $e = ((q, v), \beta, (q', v')) \in E_0$, construct an ordinary (zero-test-free) $\mathrm{VASS}$ $W_e$ of dimension $1 + |F| + 2k$ as follows:
- Control states: $(Q \times \{0, 1\}) \cup \{q_{\mathrm{end}}\}$.
- Counters: the $1 + |F|$ counters of $\{1\} \cup F$, plus $2k$ nonnegative counters $(p_1, n_1, \dots, p_k, n_k)$.
- For every non-zero-test transition $(r_1, a, r_2) \in T \cap (Q \times A \times Q)$ and flag $\gamma \in \{0, 1\}$, include a transition from $(r_1, \gamma)$ to $(r_2, \max(\gamma, \mathbf{1}[r_2 = q_f]))$ that updates $\{1\} \cup F$ by $\delta(a)|_{\{1\} \cup F}$, adds $\max(\delta(a)(i), 0)$ to $p_i$, and adds $\max(-\delta(a)(i), 0)$ to $n_i$ for each $i \in \Omega$.
- For every zero-test transition $(r, a_z, q') \in T_z$, add a transition from $(r, \beta)$ to $q_{\mathrm{end}}$ with displacement $\mathbf{0}$.

Define the **plain-$\mathrm{VASS}$ section** $\widehat{D}(e) \subseteq \mathbb{N}^{2k}$ by
$$\widehat{D}(e) := \Bigl\{ (p, n) \in \mathbb{N}^k \times \mathbb{N}^k \;:\; \bigl((q, \mathbf{1}[q = q_f]),\; (0, v, \mathbf{0}, \mathbf{0})\bigr) \xrightarrow{*}_{W_e} \bigl(q_{\mathrm{end}},\; (0, v', p, n)\bigr) \Bigr\},$$
and define the linear projection $\pi_{\mathrm{diff}} : \mathbb{Z}^{2k} \to \mathbb{Z}^k$ by $\pi_{\mathrm{diff}}(p, n) := p - n$. Then $D(e) = \pi_{\mathrm{diff}}(\widehat{D}(e))$, and $\Pi(E_0)$ is equivalent to deciding whether there exist $(n_e)_{e \in E_0} \in (\mathbb{N}_{>0})^{E_0}$ satisfying Kirchhoff's law and vectors $z_{e, 1}, \dots, z_{e, n_e} \in \widehat{D}(e)$ such that
$$\sum_{e \in E_0} \sum_{r = 1}^{n_e} \pi_{\mathrm{diff}}(z_{e, r}) \ge \mathbf{0}. \tag{$\Pi'$}$$

### Basic Linear Asymptotic Overapproximation for Plain $\mathrm{VASS}$

Recall (Guttenberg, Raskin, and Esparza, *CONCUR 2023*; Guttenberg, Czerwiński, and Lasota, *LICS 2025*, Def. IV.1 and Thm. V.6 at $k = 0$) that a linear set $L = b + \mathbb{N}(F) \subseteq \mathbb{N}^{2k}$ (with finite $F \subseteq \mathbb{N}^{2k} \setminus \{\mathbf{0}\}$) is a **basic asymptotic overapproximation** of $X \subseteq \mathbb{N}^{2k}$, written $X \trianglelefteq_{\mathrm{basic}} L$, if:
1. $b \in X \subseteq L$, and
2. for every $x \in L$ and every $w \in \mathbb{N}_{\ge 1}(F) := \{\sum_{f \in F} \lambda_f f : \lambda_f \in \mathbb{N}_{>0}\}$, there exists $N \in \mathbb{N}$ such that $x + \mathbb{N}_{\ge N} w \subseteq X$ (where for $F = \emptyset$, condition (2) holds vacuously and $X = L = \{b\}$).

**Fact 4 (Plain-$\mathrm{VASS}$ Basic Asymptotic Decomposition).** *There is an effective algorithm (using only plain $\mathrm{VASS}$ KLM decomposition, plain $\mathrm{VASS}$ backward coverability, and integer linear programming — with no zero-tests and no $\mathrm{VASS}_z$ reachability) that, given any plain-$\mathrm{VASS}$ section $X \subseteq \mathbb{N}^{2k}$ and any linear set $S \subseteq \mathbb{N}^{2k}$, decomposes $X \cap S = \bigcup_{j = 1}^r X_j$ into finitely many plain-$\mathrm{VASS}$ sections $X_j$ together with linear sets $L_j = b_j + \mathbb{N}(F_j)$ ($F_j \subseteq \mathbb{N}^{2k} \setminus \{\mathbf{0}\}$) satisfying $X_j \trianglelefteq_{\mathrm{basic}} L_j$.*

(This is Theorem V.6 at priority $k = 0$ combined with setup step A2 and Lemma V.3 of Guttenberg–Czerwiński–Lasota, *LICS 2025*, `arXiv:2502.07660v2`, pp. 4–6. Letting $d'$ denote the cycle-space dimension of the underlying plain $\mathrm{VASS}$ — at most its counter count $1 + |F| + 2k$, with Lemma V.3's PTIME linear-intersection gadget preserving $\max(d', 1)$ — Theorem V.6 at $k = 0$ computes hybridlinear asymptotic overapproximations in $\mathbf{F}_{2d'+4}$, and setup step A2 refines them to basic linear asymptotic overapproximations in $\mathbf{F}_{2d'+5}$ using elementary Presburger/semilinear complementation for $L_j \setminus (p_j + L_j)$, stripping $\mathbf{0}$ from $F_j$, and testing $b_j \in X_j$ via plain-$\mathrm{VASS}$ reachability / Corollary V.7 at $k = 0$ whenever $F_j = \emptyset$, using only zero-test-free plain-$\mathrm{VASS}$ primitives.)

### Interior-Facet Dichotomy for Pointed Monoids

For any finite set $F \subseteq \mathbb{N}^{2k} \setminus \{\mathbf{0}\}$, define its **monoid interior**
$$\mathrm{int}(\mathbb{N}(F)) := \bigl\{u \in \mathbb{N}(F) : \forall x \in \mathbb{N}(F),\; \exists m \in \mathbb{N}_{>0},\; m u - x \in \mathbb{N}(F)\bigr\},$$
and let $C(F) := \mathbb{R}_{\ge 0}(F) \subseteq \mathbb{R}_{\ge 0}^{2k}$ denote the pointed rational polyhedral cone generated by $F$ in $\mathbb{R}^{2k}$, with relative interior $\mathrm{relint}(C(F))$.

**Lemma 5 (Monoid Interior and Facet Separation).** *Let $F \subseteq \mathbb{N}^{2k} \setminus \{\mathbf{0}\}$ be finite and nonempty.*

1. *$\mathrm{int}(\mathbb{N}(F)) = \mathbb{N}(F) \cap \mathrm{relint}(C(F))$.*
2. *Every $u \in \mathrm{int}(\mathbb{N}(F))$ has a positive integer multiple $m u \in \mathbb{N}_{\ge 1}(F)$.*
3. *One can effectively compute finitely many nonzero integer vectors $a_1, \dots, a_s \in \mathbb{Z}^{2k}$ defining the maximal proper faces (facets) $F_\ell := \{f \in F : a_\ell \cdot f = 0\}$ ($\ell = 1, \dots, s$) of $C(F)$, such that:*
   - *$a_\ell \cdot f \ge 0$ for all $f \in F$, and $\dim(\mathbb{Q}(F_\ell)) = \dim(\mathbb{Q}(F)) - 1 < \dim(\mathbb{Q}(F))$ for every $\ell$;*
   - *whenever a sum $u = u_1 + \dots + u_n$ of vectors $u_1, \dots, u_n \in \mathbb{N}(F)$ satisfies $u \notin \mathrm{int}(\mathbb{N}(F))$, there exists $\ell \in \{1, \dots, s\}$ such that **every** summand $u_r$ ($1 \le r \le n$) lies in $\mathbb{N}(F_\ell)$.*

*Proof.* (1) Suppose $u \in \mathrm{int}(\mathbb{N}(F))$. For every $f \in F$, there exists $m_f \in \mathbb{N}_{>0}$ with $m_f u - f \in \mathbb{N}(F) \subseteq C(F)$, so $u - \frac{1}{m_f} f \in C(F)$. Averaging over $f \in F$ writes $u = \frac{1}{|F|} \sum_{f \in F} \bigl((u - \frac{1}{m_f} f) + \frac{1}{m_f} f\bigr)$ as a strictly positive real combination of all generators in $F$, placing $u \in \mathrm{relint}(C(F))$. Conversely, suppose $u \in \mathbb{N}(F) \cap \mathrm{relint}(C(F))$. For each $f_0 \in F$, choosing sufficiently small positive integers $p, q \in \mathbb{N}_{>0}$ gives $u - \frac{p}{q} f_0 \in C(F) \cap \mathbb{Q}^{2k} = \mathbb{Q}_{\ge 0}(F)$ (since $F \subseteq \mathbb{N}^{2k}$ is rational, every rational vector in $\mathbb{R}_{\ge 0}(F)$ is a nonnegative rational combination of $F$). Writing $u - \frac{p}{q} f_0 = \sum_{f \in F} \gamma_f f$ with rational $\gamma_f \ge 0$ and clearing denominators by a common multiple $D_{f_0} \in \mathbb{N}_{>0}$ of $q$ gives $D_{f_0} u - (D_{f_0} p / q) f_0 \in \mathbb{N}(F)$. Since $D_{f_0} p / q \ge 1$, adding $(D_{f_0} p / q - 1) f_0 \in \mathbb{N}(F)$ yields $D_{f_0} u - f_0 \in \mathbb{N}(F)$. Now let $x \in \mathbb{N}(F)$ be arbitrary: if $x = \mathbf{0}$, taking $m = 1 \in \mathbb{N}_{>0}$ gives $1 \cdot u - \mathbf{0} = u \in \mathbb{N}(F)$; if $x = \sum_{f \in F} \lambda_f f \neq \mathbf{0}$ ($\lambda_f \in \mathbb{N}$), summing over the generators gives $m := \sum_{f \in F} \lambda_f D_f \in \mathbb{N}_{>0}$ with $m u - x \in \mathbb{N}(F)$. Hence $u \in \mathrm{int}(\mathbb{N}(F))$.

(2) For each $f \in F$, choose $m_f \in \mathbb{N}_{>0}$ with $m_f u - f \in \mathbb{N}(F)$. Setting $m := \sum_{f \in F} m_f \in \mathbb{N}_{>0}$ yields $m u = \sum_{f \in F} f + \sum_{f \in F} (m_f u - f) \in \mathbb{N}_{\ge 1}(F)$.

(3) Since $F \subseteq \mathbb{N}^{2k} \setminus \{\mathbf{0}\}$, $C(F)$ is pointed with dimension $r := \dim(\mathbb{Q}(F)) \ge 1$. If $r = 1$, take $s = 1$ and $a_1 := (1, \dots, 1)$, so $F_1 = \emptyset$ and $\dim(\mathbb{Q}(F_1)) = 0 < 1$. If $r \ge 2$, by the Weyl–Minkowski theorem (computable via Fourier–Motzkin elimination), $C(F) = \mathrm{span}_{\mathbb{R}}(F) \cap \bigcap_{\ell=1}^s \{y : a_\ell \cdot y \ge 0\}$ for finitely many facet normals $a_1, \dots, a_s \in \mathbb{Z}^{2k}$, each satisfying $a_\ell \cdot f \ge 0$ on $F$ and $\dim(\mathbb{Q}(F_\ell)) = r - 1$. If $u = u_1 + \dots + u_n \notin \mathrm{int}(\mathbb{N}(F))$, then by (1), $u \in C(F) \setminus \mathrm{relint}(C(F))$, so $a_\ell \cdot u = 0$ for some $\ell \in \{1, \dots, s\}$. Since $a_\ell \cdot u_r \ge 0$ for every $r$, we obtain $a_\ell \cdot u_r = 0$ for every $r$. Writing each $u_r = \sum_{f \in F} \lambda_{r, f} f$ ($\lambda_{r, f} \in \mathbb{N}$) gives $\lambda_{r, f} = 0$ whenever $a_\ell \cdot f > 0$, hence $u_r \in \mathbb{N}(F_\ell)$ for all $r = 1, \dots, n$. $\square$

### Dimension-Decreasing Recursive Decision Procedure for $\Pi(E_0)$

We define a recursive decision procedure $\mathrm{Solve}(E_0, \mathcal{A})$, where $\mathcal{A} = \bigsqcup_{e \in E_0} J_e$ is a finite family of nonempty piece sets ($J_e \neq \emptyset$ for every $e \in E_0$), and each piece $\alpha \in J_e$ carries a plain-$\mathrm{VASS}$ section $X_\alpha \subseteq \widehat{D}(e)$ together with a basic asymptotic overapproximation $X_\alpha \trianglelefteq_{\mathrm{basic}} L_\alpha = b_\alpha + \mathbb{N}(F_\alpha)$ ($F_\alpha \subseteq \mathbb{N}^{2k} \setminus \{\mathbf{0}\}$). We say $(E_0, \mathcal{A})$ is **feasible** if there exist $n_\alpha \in \mathbb{N}_{>0}$ ($\alpha \in \mathcal{A}$) such that $n_e := \sum_{\alpha \in J_e} n_\alpha$ satisfies Kirchhoff's law on $E_0$, and vectors $z_{\alpha, 1}, \dots, z_{\alpha, n_\alpha} \in X_\alpha$ such that $\sum_{\alpha \in \mathcal{A}} \sum_{r = 1}^{n_\alpha} \pi_{\mathrm{diff}}(z_{\alpha, r}) \ge \mathbf{0}$.

**Procedure $\mathrm{Solve}(E_0, \mathcal{A})$:**

1. **Full-Support ILP Test:** Solve the integer linear program with variables $n_\alpha \in \mathbb{N}_{>0}$ ($\alpha \in \mathcal{A}$) and $c_{\alpha, f} \in \mathbb{N}_{>0}$ ($\alpha \in \mathcal{A}$, $f \in F_\alpha$):
   $$\text{Kirchhoff}\Bigl(\bigl(\sum_{\alpha \in J_e} n_\alpha\bigr)_{e \in E_0}\Bigr) = 0 \quad \land \quad \sum_{\alpha \in \mathcal{A}} \pi_{\mathrm{diff}}\Bigl(n_\alpha\, b_\alpha + \sum_{f \in F_\alpha} c_{\alpha, f}\, f\Bigr) \ge \mathbf{0}.$$
   If a solution exists, **return `YES`**.
2. **Facet Refinement:** Otherwise, for every $\alpha^* \in \mathcal{A}$ with $F_{\alpha^*} \neq \emptyset$ (say $\alpha^* \in J_{e^*}$) and every facet $F_{\alpha^*, \ell}$ of $C(F_{\alpha^*})$ from Lemma 5(3):
   - Apply Fact 4 to decompose $X_{\alpha^*} \cap (b_{\alpha^*} + \mathbb{N}(F_{\alpha^*, \ell})) = \bigcup_{i = 1}^t X'_i$ with $X'_i \trianglelefteq_{\mathrm{basic}} L'_i = b'_i + \mathbb{N}(F'_i)$.
   - For every nonempty subset $I \subseteq \{1, \dots, t\}$, form $\mathcal{A}'$ by replacing $\alpha^*$ in $J_{e^*}$ with the pieces $\{X'_i : i \in I\}$, and recursively call $\mathrm{Solve}(E_0, \mathcal{A}')$. If any recursive call returns `YES`, **return `YES`**.
3. If no recursive call returns `YES` (in particular, if $F_\alpha = \emptyset$ for all $\alpha \in \mathcal{A}$), **return `NO`**.

**Proposition 6.** *$\mathrm{Solve}(E_0, \mathcal{A})$ always terminates and returns `YES` if and only if $(E_0, \mathcal{A})$ is feasible.*

*Proof.* **Termination.** Associate to $\mathcal{A}$ the finite multiset of dimensions $\mu(\mathcal{A}) := \{\!\{ \dim(\mathbb{Q}(F_\alpha)) : \alpha \in \mathcal{A} \}\!\} \subset \{0, 1, \dots, 2k\}$. In Step 2, every refined piece $X'_i \trianglelefteq_{\mathrm{basic}} L'_i = b'_i + \mathbb{N}(F'_i)$ satisfies $X'_i \subseteq b_{\alpha^*} + \mathbb{N}(F_{\alpha^*, \ell})$. If $F'_i \neq \emptyset$, pick $w_0 := \sum_{g \in F'_i} g \in \mathbb{N}_{\ge 1}(F'_i)$; then for any $f \in F'_i$, both $w_0$ and $w_0 + f$ lie in $\mathbb{N}_{\ge 1}(F'_i)$. By asymptotic overapproximation, for sufficiently large $N$, $b'_i + N w_0, b'_i + (N + 1) w_0$, and $b'_i + N(w_0 + f), b'_i + (N + 1)(w_0 + f)$ all belong to $X'_i \subseteq b_{\alpha^*} + \mathbb{N}(F_{\alpha^*, \ell})$. Taking differences shows $w_0 \in \mathbb{Q}(F_{\alpha^*, \ell})$ and $w_0 + f \in \mathbb{Q}(F_{\alpha^*, \ell})$, hence $f \in \mathbb{Q}(F_{\alpha^*, \ell})$. Therefore $\mathbb{Q}(F'_i) \subseteq \mathbb{Q}(F_{\alpha^*, \ell})$, so by Lemma 5(3),
$$\dim(\mathbb{Q}(F'_i)) \le \dim(\mathbb{Q}(F_{\alpha^*, \ell})) = \dim(\mathbb{Q}(F_{\alpha^*})) - 1 < \dim(\mathbb{Q}(F_{\alpha^*})).$$
(The same inequality holds trivially if $F'_i = \emptyset$, since $\dim(\mathbb{Q}(F_{\alpha^*})) \ge 1$.) Thus Step 2 replaces one integer $d_0 \ge 1$ in $\mu(\mathcal{A})$ by finitely many integers strictly less than $d_0$, strictly decreasing $\mu(\mathcal{A})$ in the well-founded Dershowitz–Manna multiset ordering. Since the branching degree is finite, König's lemma guarantees termination.

**Soundness (`YES` $\implies$ feasible).** Proceed by induction on $\mu(\mathcal{A})$. If Step 2 returns `YES`, then $(E_0, \mathcal{A}')$ is feasible by induction; since every $X'_i \subseteq X_{\alpha^*}$ and Kirchhoff's law sums over $J_{e^*}$, merging the multiplicities of $\{X'_i : i \in I\}$ into $\alpha^*$ shows $(E_0, \mathcal{A})$ is feasible. If Step 1 returns `YES` with solution $(n_\alpha, c_{\alpha, f})$, set $w_\alpha := \sum_{f \in F_\alpha} c_{\alpha, f}\, f$. Whenever $F_\alpha \neq \emptyset$, we have $w_\alpha \in \mathbb{N}_{\ge 1}(F_\alpha)$ and $b_\alpha \in L_\alpha$, so $X_\alpha \trianglelefteq_{\mathrm{basic}} L_\alpha$ provides $N_\alpha \ge 1$ such that $b_\alpha + N w_\alpha \in X_\alpha$ for all $N \ge N_\alpha$. Put $N := \max(1, \max_{F_\alpha \neq \emptyset} N_\alpha)$. For each $\alpha \in \mathcal{A}$, choose $N n_\alpha - 1$ copies of $b_\alpha \in X_\alpha$ (using basicness $b_\alpha \in X_\alpha$) and $1$ copy of $b_\alpha + N w_\alpha \in X_\alpha$ (with $w_\alpha = \mathbf{0}$ if $F_\alpha = \emptyset$). The new multiplicities $N n_\alpha \ge 1$ still satisfy Kirchhoff's law on $E_0$, and their total projection sum is
$$\sum_{\alpha \in \mathcal{A}} \pi_{\mathrm{diff}}\bigl((N n_\alpha - 1) b_\alpha + (b_\alpha + N w_\alpha)\bigr) = N \sum_{\alpha \in \mathcal{A}} \pi_{\mathrm{diff}}(n_\alpha b_\alpha + w_\alpha) \ge \mathbf{0},$$
certifying feasibility of $(E_0, \mathcal{A})$.

**Completeness (feasible $\implies$ `YES`).** Proceed by induction on $\mu(\mathcal{A})$. Suppose $(E_0, \mathcal{A})$ is feasible with witness $(n_\alpha, \{z_{\alpha, r}\})$. For each $\alpha \in \mathcal{A}$, write $z_{\alpha, r} = b_\alpha + u_{\alpha, r}$ with $u_{\alpha, r} \in \mathbb{N}(F_\alpha)$, and let $u_\alpha := \sum_{r = 1}^{n_\alpha} u_{\alpha, r} \in \mathbb{N}(F_\alpha)$.
- *Case A:* For every $\alpha \in \mathcal{A}$ with $F_\alpha \neq \emptyset$, $u_\alpha \in \mathrm{int}(\mathbb{N}(F_\alpha))$. By Lemma 5(2), for each such $\alpha$ there exists $m_\alpha \in \mathbb{N}_{>0}$ with $m_\alpha u_\alpha \in \mathbb{N}_{\ge 1}(F_\alpha)$. Taking $M := \prod_{F_\alpha \neq \emptyset} m_\alpha \in \mathbb{N}_{>0}$ yields $M u_\alpha \in \mathbb{N}_{\ge 1}(F_\alpha)$ for every $\alpha$ with $F_\alpha \neq \emptyset$, so writing $M u_\alpha = \sum_{f \in F_\alpha} c_{\alpha, f} f$ with $c_{\alpha, f} \ge 1$ gives a solution $(M n_\alpha, c_{\alpha, f})$ to the Step 1 ILP, and Step 1 returns `YES`.
- *Case B:* There exists $\alpha^* \in \mathcal{A}$ with $F_{\alpha^*} \neq \emptyset$ and $u_{\alpha^*} \notin \mathrm{int}(\mathbb{N}(F_{\alpha^*}))$. By Lemma 5(3), there exists a facet $F_{\alpha^*, \ell}$ of $C(F_{\alpha^*})$ such that $u_{\alpha^*, r} \in \mathbb{N}(F_{\alpha^*, \ell})$ — and hence $z_{\alpha^*, r} \in X_{\alpha^*} \cap (b_{\alpha^*} + \mathbb{N}(F_{\alpha^*, \ell})) = \bigcup_{i=1}^t X'_i$ — for **every** $r \in \{1, \dots, n_{\alpha^*}\}$. Partitioning $\{1, \dots, n_{\alpha^*}\}$ according to which piece $X'_i$ contains $z_{\alpha^*, r}$ yields a nonempty subset $I \subseteq \{1, \dots, t\}$ such that the corresponding refined instance $(E_0, \mathcal{A}')$ is feasible. Since $\mu(\mathcal{A}') < \mu(\mathcal{A})$, the inductive hypothesis guarantees that Step 2 returns `YES`. $\square$

---

## 5. Proof of Theorem 1

*Proof of Theorem 1.* Given a $\mathrm{VASS}_z$ $V$ and target control state $q_f \in Q$:

1. Normalize $V$ so $\delta(a_z) = \mathbf{0}$ and compute $B_f$ (minimal basis of $\mathrm{Cover}(V, q_f)$) and $R(q)$ (minimal basis of $\Downarrow_f \mathrm{Reach}(V, q)$) for all $q \in Q$ via $|Q| + 1$ calls to a $\mathrm{VASS}_z$ cover-basis oracle (Lemma 1).
2. Decide Case (i) by testing `RCSR` on the ordinary $\mathrm{VASS}$ $W_b$ for each $b \in B_f$ (Proposition 2). If any returns `YES`, accept.
3. Decide Case (ii) by iterating over all $q^* \in Q$, all maximal $b \in R(q^*)$, and all strongly connected subsets $E_0 \subseteq \mathcal{S}(b) \times \{0, 1\} \times \mathcal{S}(b)$ containing $s^* = (q^*, b|_F)$ and at least one $\beta = 1$ triple (Theorem 3). For each $E_0$:
   - If $|\Omega| = 0$, test nonemptiness of $\widehat{D}(e)$ for all $e \in E_0$ using ordinary (plain) $\mathrm{VASS}$ reachability (equivalently, Fact 4 / Corollary V.7 at $k = 0$).
   - If $|\Omega| \ge 1$, apply Fact 4 to decompose each plain-$\mathrm{VASS}$ section $\widehat{D}(e) = \bigcup_{j = 1}^{r_e} X_{e, j}$ into basic asymptotically overapproximated pieces, and run $\mathrm{Solve}(E_0, \mathcal{A})$ over all choices of nonempty piece subsets $J_e \subseteq \{1, \dots, r_e\}$ ($e \in E_0$) (Proposition 6). If any call returns `YES`, accept; otherwise reject.

By Lemma 7.1 of Bonnet–Finkel–Leroux–Zeitoun (2012), Proposition 2, Theorem 3, and Proposition 6, this procedure always terminates and decides `RCSR` for $(V, q_f)$. Every step uses only $|Q| + 1$ calls to $\mathrm{VASS}_z$ cover computation together with plain (zero-test-free) $\mathrm{VASS}$ cover/approximation procedures and integer linear programming, completely avoiding $\mathrm{VAS}_z$ or $\mathrm{VASS}_z$ reachability. Since $\mathrm{VASS}_z$ is closed under synchronous product with finite-state Büchi automata (Bonnet–Finkel–Leroux–Zeitoun, 2012, Theorem 7.3), $\omega$-regular and `LTL` model-checking for $\mathrm{VASS}_z$ likewise reduce to cover computation without invoking $\mathrm{VASS}_z$ reachability. $\square$

---

## Scope and Non-Claims

- **Exact scope:** Theorem 1 resolves the open question of Bonnet, Finkel, Leroux, and Zeitoun (*LMCS* **8**(2:11), 2012, pp. 3, 20, 23) by giving an effective structural reduction from `RCSR` (and $\omega$-regular / `LTL` model-checking) for $\mathrm{VASS}_z$ to computing minimal bases of $\mathrm{VASS}_z$ covers, invoking only zero-test-free $\mathrm{VASS}$ algorithms (ordinary $\mathrm{VASS}$ coverability-based `RCSR`, ordinary $\mathrm{VASS}$ reachability, and ordinary $\mathrm{VASS}$ basic linear asymptotic overapproximation) and integer linear programming, with zero invocations of $\mathrm{VAS}_z$ or $\mathrm{VASS}_z$ reachability.
- **Role of plain-$\mathrm{VASS}$ primitives:** As Bonnet, Finkel, Leroux, and Zeitoun themselves proved (2012, §4 and §8 p. 23), even computing the cover of a $\mathrm{VAS}_z$ unavoidably relies on plain $\mathrm{VAS}$ reachability (and conversely, plain $\mathrm{VAS}$ zero-reachability reduces in logspace to $\mathrm{VASS}_z$ coverability). Fact 4 invokes plain-$\mathrm{VASS}$ ($k = 0$) basic linear asymptotic overapproximation (Guttenberg–Czerwiński–Lasota, *LICS 2025*, Theorem V.6 at $k = 0$; Guttenberg–Raskin–Esparza, *CONCUR 2023*), which uses only plain-$\mathrm{VASS}$ KLM/coverability primitives and no zero-tests.
- **No fine-grained complexity claim:** We do not claim an improved fast-growing-hierarchy complexity upper bound for `RCSR` of fixed-dimension $\mathrm{VASS}_z$ (beyond the general Ackermann-completeness following from Czerwiński–Orlikowski 2021, Leroux 2021, and Guttenberg–Czerwiński–Lasota 2025), nor do we extend Theorem 1 to $\mathrm{VASS}$ with multiple nested zero-tests ($\mathrm{VASS}_{nz}$, $k \ge 2$) or pushdown $\mathrm{VASS}$.
- **Verification status:** The proof is a self-contained mathematical argument supported by exact pure-integer computational checks of all finite-state, cover, zero-plane finiteness, interior-facet separation, and `Solve` recursion mechanisms on representative and adversarial instances; it has not been formally mechanized in Lean 4 or subjected to external peer review.

---

## Computational Verification

The standalone pure-integer verification script [verify.py](verify.py) (importing only `ast`, `collections`, and `sys`, with an internal AST audit enforcing zero floating-point/complex constants and zero division/modulo/power/bitwise operators) verifies the core constructions and adversarial edge cases of Theorem 1:

1. **Identical-cover separation (`V_no` vs `V_yes`):** Re-verifies the 2D $\mathrm{VASS}_z$ pair with identical cover $(\omega, \omega)$ at every state, confirming that `RCSR` is False on `V_no` (via exact inductive invariant blocking the zero-test) and True on `V_yes` (via an explicit repeating zero-plane cycle).
2. **Case (i) reduction $W_b$ (Proposition 2):** Verifies a 2D $\mathrm{VASS}_z$ requiring a zero-test prefix to reach $q_f$ followed by a zero-test-free repeating loop with nonempty transient $u \in A^+$, confirming exact match with `RCSR(W_b, q_f)`.
3. **Zero-Plane Finiteness with mid-segment unboundedness on $F$ (Theorem 3):** Verifies a 3D $\mathrm{VASS}_z$ where coordinate $x_2 \in F$ is unbounded at intermediate states (coupled to $x_1$) yet strictly bounded at $q^*$ ($b = (0, 0, \omega)$), confirming $\mathcal{S}(b)$ finiteness and exact True/False separation across $\Delta_3 \in \{0, -1\}$.
4. **Multi-edge Kirchhoff cancellation + Hopcroft–Pansiot non-closed cone trap (`Solve`, Lemma 5, Proposition 6):**
   - Runs exact facet refinement and full-support ILP on the non-closed Hopcroft–Pansiot cone $D(e) = \{(m - 2, -n) : n \ge 0,\; 0 \le m \le 2^n\}$ alone (proving `Solve` terminates via dimension drop $2 \to \{1, 0\}$ and outputs `NO` despite $(+1, 0) \in \overline{\mathrm{cone}(D(e))}$) and paired with $D(e') = \{(-1, +1)\}$ (proving `Solve` outputs `YES` and constructs the concrete witness $(2, -2) + 2(-1, +1) = (0, 0)$).
   - Verifies exact multi-edge Kirchhoff cancellation $\{(-1, +2), (+2, -1)\}$ and the monoid-interior characterization $\mathrm{int}(\mathbb{N}(F)) = \mathbb{N}(F) \cap \mathrm{relint}(C(F))$ on the non-trivial pointed cone $F = \{(2, 1), (1, 2), (1, 0)\}$.
5. **Plain-$\mathrm{VASS}$ zero-reachability to $\mathrm{VASS}_z$ coverability reduction:** Verifies the $x_0 = \sum x_i$ construction on concrete YES and NO plain-$\mathrm{VASS}$ instances.
