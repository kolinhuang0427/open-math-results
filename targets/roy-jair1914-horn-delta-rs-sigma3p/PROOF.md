# Proof: $\delta(r, s)$-Horn-SAT with $r, s$ in the Input is $\Sigma_3^p$-Complete

**Source:** Amitabha Roy, *Fault Tolerant Boolean Satisfiability*, *JAIR* **25** (2006), 503–527, `doi:10.1613/jair.1914`, `arXiv:1109.6348v1` (`roy06a.tex:435–440, 469–476, 1440–1441, 1846–1850`).

---

## 1. Problem Definition and Global Assumptions

A CNF formula $\phi$ is **Horn** if every clause contains at most $1$ positive literal. Given a Horn CNF formula $\phi$ on variable set $V$ ($|V| = N$) and nonnegative integers $r, s$ (in unary or binary), $\delta(r, s)$-Horn-SAT asks whether there exists a model $M \models \phi$ such that for every break set $B \subseteq V$ with $|B| \le r$, there exists a disjoint repair set $S \subseteq V \setminus B$ with $|S| \le s$ such that $M \oplus B \oplus S \models \phi$.

Clamping $r \leftarrow \min(r, N)$ and $s \leftarrow \min(s, N)$ shows that unary and binary encodings of $r, s$ are polynomially equivalent. All constructed formulas satisfy Roy's global assumptions (`roy06a.tex:469–476`): every variable appears both positively and negatively, no clause repeats a variable, and every clause has length $\ge 2$.

---

## 2. Two-Clause Forcing Lemmas (Lemma 1)

**Lemma 1.** Let $r \ge 2$ and $s \ge 0$, and let $v, w$ be distinct variables in a formula $\phi$.
1. If $(\neg v \lor w) \in \phi$, then every $\delta(r, s)$-model $M$ of $\phi$ satisfies $M(v) = M(w)$.
2. If $(\neg v \lor \neg w) \in \phi$, then every $\delta(r, s)$-model $M$ of $\phi$ satisfies $M(w) = 1 - M(v)$.

*Proof.* Both clauses are Horn ($\le 1$ positive literal).
1. $(1, 0)$ falsifies $(\neg v \lor w)$; if $(M(v), M(w)) = (0, 1)$, then $B = \{v, w\}$ ($|B| = 2 \le r$) locks $(1, 0)$ for all $S$ disjoint from $B$.
2. $(1, 1)$ falsifies $(\neg v \lor \neg w)$; if $(M(v), M(w)) = (0, 0)$, then $B = \{v, w\}$ ($|B| = 2 \le r$) locks $(1, 1)$ for all $S$ disjoint from $B$. $\square$

---

## 3. Horn `FORCE_0` Gadget $\Gamma^H_{r, c}(W)$ and `D`-Padding (Lemma 2)

**Lemma 2.** Let $r \ge 2$, $c \ge 2$, set $q := c - 1 \ge 1$, $s := c r$, and $L := s = c r$. Let $W$ be a nonempty finite set of variables. Define the Horn CNF $\Gamma^H_{r, c}(W)$ on $W$ together with fresh pairwise disjoint variable sets
$$F = \{f_1, \dots, f_r\}, \quad G = \{g_{j, t} : j \in [r],\, t \in [q]\}, \quad F' = \{f'_{j, t} : j \in [r],\, t \in [L]\},$$
$$H = \{h_1, \dots, h_{r-1}\}, \quad H' = \{h'_{m, t} : m \in [r-1],\, t \in [c]\}, \quad D = \{d_0, d_1, \dots, d_{r+1}\},$$
consisting of the clauses:
- **(G1a)** $(\neg g_{j, t} \lor f_j)$ for all $j \in [r], t \in [q]$ (Horn, $1$ pos).
- **(G1b)** $(\neg f'_{j, t} \lor f_j)$ for all $j \in [r], t \in [L]$ (Horn, $1$ pos).
- **(G2)** $(\neg h_m \lor h'_{m, t})$ and $(\neg h'_{m, t} \lor h_m)$ for all $m \in [r-1], t \in [c]$ (Horn, $1$ pos).
- **(G3)** $(\bigvee_{j=1}^r \neg f_j \lor g_{j', t})$ for all $j' \in [r], t \in [q]$ (Horn, $1$ pos).
- **(G4)** $(\bigvee_{j=1}^r \neg f_j \lor \neg w)$ for all $w \in W$ (Horn, $0$ pos).
- **(G5)** $(d_\ell \lor \bigvee_{\ell' \neq \ell} \neg d_{\ell'})$ for all $\ell \in \{0, \dots, r+1\}$ (Horn, $1$ pos).

Also, for any finite set of variables $P$ (disjoint from $D$), define the **positive-occurrence pad**
$$\mathrm{Pad}(P, D) := \Bigl\{\Bigl(v \lor \bigvee_{\ell=0}^{r+1} \neg d_\ell\Bigr) : v \in P\Bigr\} \qquad (\text{Horn, } 1 \text{ pos each}).$$

Then:
1. **(Forcing)** If $\Gamma^H_{r, c}(W) \subseteq \phi$, then every $\delta(r, s)$-model $M$ of $\phi$ satisfies $M(w) = 0$ for all $w \in W$.
2. **(Zero-model repair)** Let $M_0$ assign $0$ to every variable in $F \cup G \cup F' \cup H \cup H' \cup D \cup W$, and arbitrary truth values to $P$. For any break $B$ with $|B| \le r$:
   - Every clause in (G5) and $\mathrm{Pad}(P, D)$ is satisfied by $M_0 \oplus B$ without flipping any variable of $D \cup P$ (since $|B| \le r < r + 2$, at least two variables of $D$ stay $0$, so at least one $\neg d_{\ell'}$ is true in every clause of (G5) and $\mathrm{Pad}(P, D)$).
   - Partition $F \cup G \cup F' = \bigsqcup_{j=1}^r C_j$ ($C_j := \{f_j\} \cup \{g_{j, t}\} \cup \{f'_{j, t}\}$) and $H \cup H' = \bigsqcup_{m=1}^{r-1} K_m$ ($K_m := \{h_m\} \cup \{h'_{m, t}\}$).
   - **(Case 2a)** If $B \cap C_j \neq \emptyset$ for all $j \in [r]$, then $|B \cap C_j| = 1$ for every $j$ and $B \subseteq \bigcup_{j=1}^r C_j$. Setting $S := (F \cup G) \setminus B$ satisfies $S \cap B = \emptyset$, $|S| \le |F \cup G| = r + rq = cr = s$, and satisfies all of $\Gamma^H_{r, c}(W) \cup \mathrm{Pad}(P, D)$ (leaving $W$ at $0$).
   - **(Case 2b)** Otherwise, some $j^* \in [r]$ has $B \cap C_{j^*} = \emptyset$. Setting
     $$S_\Gamma := \{f_j : j \in [r],\, B \cap C_j \neq \emptyset,\, f_j \notin B\} \;\cup\; \bigcup_{m \in [r-1] : B \cap K_m \neq \emptyset} (K_m \setminus B)$$
     gives $S_\Gamma \cap B = \emptyset$ and $S_\Gamma \cap D = \emptyset$, satisfies (G1a)–(G5) and $\mathrm{Pad}(P, D)$ regardless of flips on $W \cup P$, and satisfies $|S_\Gamma| \le |B \cap (F \cup G \cup F')| + c \cdot |B \cap (H \cup H')| \le c \cdot |B \cap (F \cup G \cup F' \cup H \cup H')|$.

*Proof.*
*(1) Forcing.* Suppose $M$ is a $\delta(r, s)$-model of $\phi \supseteq \Gamma^H_{r, c}(W)$ with $M(w) = 1$ for some $w \in W$. By Lemma 1(1) on (G1a), (G1b), and (G2), $M(g_{j, t}) = M(f'_{j, t}) = M(f_j)$ and $M(h'_{m, t}) = M(h_m)$ for all indices. Let $Z := \{j \in [r] : M(f_j) = 0\}$, $O := [r] \setminus Z$, and $k := |Z|$. If $k = 0$, then (G4) is falsified by $M$. Thus $1 \le k \le r$ and $0 \le r - k \le r - 1$. Consider
$$B := \{f'_{j, 1} : j \in Z\} \cup \{h_1, \dots, h_{r-k}\} \qquad (|B| = r).$$
Let $S \subseteq V \setminus B$ be a repair with $A := M \oplus B \oplus S \models \phi$.
- If $f_{j_0} \in S$ for some $j_0 \in O$, then $A(f_{j_0}) = 0$, so (G1b) forces $f'_{j_0, t} \in S$ for all $t \in [L]$ (since $M(f'_{j_0, t}) = 1$ and $f'_{j_0, t} \notin B$), giving $|S| \ge 1 + L = s + 1 > s$, contradiction.
- Otherwise $A(f_j) = 1$ for all $j \in O$. For every $j \in Z$, $A(f'_{j, 1}) = 1$ and (G1b) force $f_j \in S$ ($k$ flips), so $A(f_j) = 1$ for all $j \in [r]$. Then (G3) forces $g_{j, t} \in S$ for all $j \in Z, t \in [q]$ ($qk$ flips); (G4) forces $w \in S$ ($1$ flip); and (G2) forces $h'_{m, t} \in S$ for all $m \in [r - k], t \in [c]$ ($c(r - k)$ flips). These sets are pairwise disjoint, giving
  $$|S| \ge k + qk + c(r - k) + 1 = ck + c(r - k) + 1 = cr + 1 = s + 1 > s,$$
  a contradiction.

*(2) Zero-model repair.* Immediate by inspection of (G1a)–(G5) and $\mathrm{Pad}(P, D)$: in Case 2a all $f_j, g_{j, t}$ become $1$ and all $W, D, H, H'$ stay $0$; in Case 2b $A(f_{j^*}) = 0$ satisfies (G3)–(G4), $A(f_j) = 1$ for hit $C_j$ satisfies (G1a)–(G1b), hit $K_m$ become all-$1$ satisfying (G2), and at least two variables of $D$ stay $0$ satisfying (G5) and $\mathrm{Pad}(P, D)$. $\square$

---

## 4. Main Theorem: $\Sigma_3^p$-Completeness of $\delta(r, s)$-Horn-SAT

**Theorem.** When $r$ and $s$ are given as part of the input (in either unary or binary), $\delta(r, s)$-Horn-SAT is $\Sigma_3^p$-complete, even under all of Roy's global assumptions (`roy06a.tex:469–476`).

*Proof.*

### Membership in $\Sigma_3^p$
Clamp $r \leftarrow \min(r, N)$ and $s \leftarrow \min(s, N)$. Verifying whether $M \oplus B \oplus S$ satisfies a Horn CNF $\phi$ takes polynomial time, so $\delta(r, s)$-Horn-SAT $\in \Sigma_3^p$.

### $\Sigma_3^p$-Hardness (Reduction from $\Sigma_3$-QBF)
Let $\Phi = \exists x \in \{0, 1\}^{n_x} \forall y \in \{0, 1\}^{n_y^0} \exists z \in \{0, 1\}^{n_z^0}\,\psi(x, y, z)$, where $\psi$ is a CNF formula. Clean $\psi$ by deduplicating literals within each clause and dropping tautological clauses. Map an empty clause to a trivial NO-instance satisfying Roy's assumptions and Hornness (e.g., $\{(\neg v_1 \lor v_2), (v_1 \lor \neg v_2), (\neg v_1 \lor \neg v_2), (\neg v_2 \lor \neg v_3), (\neg v_3 \lor v_1), (v_3 \lor \neg v_1)\}$ with $r = s = 1$, which has no $\delta(1, 1)$-model since its unique model $(0, 0, 0)$ cannot be repaired after breaking $\{v_1\}$), and map an empty $\psi$ to a trivial YES-instance (e.g., $\{(\neg v_1 \lor v_2), (\neg v_2 \lor v_1)\}$ with $r = s = 1$). Ensure $n_x, n_y^0, n_z^0 \ge 1$ by adding dummy unused variables if needed.

Pad $y$ and $z$ with fresh unused variables so that
$$n_y := \max(2, n_y^0), \qquad r := n_y + 1 \ge 3, \qquad n_z := \max(2r, n_z^0) \ge 6,$$
$$c := n_z + 1 \ge 2r + 1 \ge 7, \qquad q := c - 1 = n_z, \qquad s := c r, \qquad L := s = c r.$$

**Variables of $\phi$:**
1. Complemented switch variable $\bar{a}$.
2. For each $i \in [n_x], p \in \{0, \dots, r\}$: complemented pair $(x_{i, p}, \bar{x}_{i, p})$. Set $X_i := \{x_{i, p}, \bar{x}_{i, p} : p \in \{0, \dots, r\}\}$ and $X := \bigcup_{i=1}^{n_x} X_i$.
3. For each $i \in [n_x], p \in [r]$: complemented pairs $(e^+_{i, p}, \bar{e}^+_{i, p})$, $(e'^+_{i, p}, \bar{e}'^+_{i, p})$, $(e^-_{i, p}, \bar{e}^-_{i, p})$, $(e'^-_{i, p}, \bar{e}'^-_{i, p})$. Set $E := \{e^\pm_{i, p}\}$, $\overline{E} := \{\bar{e}^\pm_{i, p}\}$, $E' := \{e'^\pm_{i, p}\}$, $\overline{E}' := \{\bar{e}'^\pm_{i, p}\}$.
4. For each $j \in [n_y]$: $Y_j := \{y_j, \bar{y}_j, y'_{j, 1}, \dots, y'_{j, c-1}\}$ and $DY_j := \{dy_j, dy'_{j, 1}, \dots, dy'_{j, c}\}$. Set $Y := \bigcup_{j=1}^{n_y} (Y_j \cup DY_j)$ and $Y_0 := Y \setminus \{\bar{y}_1, \dots, \bar{y}_{n_y}\}$.
5. For each $p \in \{0, \dots, r\}$: complemented pair $(u_p, \bar{u}_p)$. Set $U := \{u_0, \dots, u_r\}$ and $\overline{U} := \{\bar{u}_0, \dots, \bar{u}_r\}$.
6. For each $k \in [n_z]$: complemented pairs $(z^+_k, \bar{z}^+_k)$ and $(z^-_k, \bar{z}^-_k)$. Set $Z_k := \{z^+_k, z^-_k\}$, $\overline{Z}_k := \{\bar{z}^+_k, \bar{z}^-_k\}$, $Z := \bigcup_k Z_k$, and $\overline{Z} := \bigcup_k \overline{Z}_k$.
7. Fresh variables $F, G, F', H, H', D$ of $\Gamma^H_{r, c}(W)$, where $W := E \cup E' \cup Y_0 \cup Z$.

**Clauses of $\phi$ (with positive-literal counts shown):**
- **(C0)** Complement pairs $(\neg v \lor \neg \bar{v})$ ($0$ pos) for every pair $(v, \bar{v})$ among $(x_{i, p}, \bar{x}_{i, p})$, $(e^\pm_{i, p}, \bar{e}^\pm_{i, p})$, $(e'^\pm_{i, p}, \bar{e}'^\pm_{i, p})$, $(y_j, \bar{y}_j)$, $(u_p, \bar{u}_p)$, $(z^\pm_k, \bar{z}^\pm_k)$.
- **(C1)** For all $i \in [n_x], p \in [r]$ ($1$ pos each):
  $$(\neg \bar{a} \lor \neg x_{i, p} \lor x_{i, 0}), \qquad (\neg \bar{a} \lor \neg x_{i, 0} \lor x_{i, p}).$$
- **(C2)** For all $i \in [n_x], p \in [r]$ ($1$ pos each):
  $$(\bar{e}^+_{i, p} \lor \neg \bar{e}'^+_{i, p} \lor \neg \bar{x}_{i, 0}), \qquad (\bar{e}^+_{i, p} \lor \neg \bar{e}'^+_{i, p} \lor \neg x_{i, p}),$$
  $$(\bar{e}^-_{i, p} \lor \neg \bar{e}'^-_{i, p} \lor \neg x_{i, 0}), \qquad (\bar{e}^-_{i, p} \lor \neg \bar{e}'^-_{i, p} \lor \neg \bar{x}_{i, p}).$$
- **(C3)** For all $j \in [n_y]$ ($1$ pos each):
  $$(\neg y_j \lor y'_{j, t}),\; (\neg y'_{j, t} \lor y_j) \;\;(t \in [c-1]); \qquad (\neg dy_j \lor dy'_{j, t}),\; (\neg dy'_{j, t} \lor dy_j) \;\;(t \in [c]).$$
- **(C4a)** For all distinct $p, p' \in \{0, \dots, r\}$: $(\neg \bar{a} \lor \neg u_p \lor u_{p'})$ ($1$ pos).
- **(C4b)** $(\bar{a} \lor \bigvee_{p=0}^r \neg \bar{u}_p)$ and $(\bar{a} \lor \bigvee_{p=0}^r \neg u_p)$ ($1$ pos each).
- **(C5)** Write $E_{\mathrm{neg}} := \bigvee_{\bar{e} \in \overline{E}} \neg \bar{e}$. For $k = 1$: $(\bar{a} \lor \neg \bar{z}^+_1 \lor \neg \bar{z}^-_1 \lor E_{\mathrm{neg}})$ ($1$ pos). For $k \in \{2, \dots, n_z\}$: $(\bar{a} \lor \neg \bar{z}^+_k \lor \neg \bar{z}^-_k)$ ($1$ pos).
- **(C6)** For each clause $C$ of $\psi$, form $(\bar{a} \lor \widetilde{C} \lor E_{\mathrm{neg}})$ ($1$ pos: $\bar{a}$ only!), where $\widetilde{C}$ replaces each literal by a negative literal:
  $$x_i \mapsto \neg \bar{x}_{i, 0}, \quad \neg x_i \mapsto \neg x_{i, 0}, \quad y_j \mapsto \neg \bar{y}_j, \quad \neg y_j \mapsto \neg y_j, \quad z_k \mapsto \neg \bar{z}^+_k, \quad \neg z_k \mapsto \neg \bar{z}^-_k.$$
- **(C7)** All clauses of $\Gamma^H_{r, c}(W) \cup \mathrm{Pad}(P, D)$, where $P$ is the set of all variables in $V \setminus D$ that do not already appear positively in (C0)–(C6) and (G1a)–(G5).

Every clause is Horn ($\le 1$ positive literal), has length $\ge 2$, and has no repeated variable; every variable appears both positively and negatively (by direct inspection of (C0)–(C7) and (G1a)–(G5): every variable appears negatively via (C0), (C1), (C3), or (G1a)–(G5), every $d_\ell \in D$ appears positively in (G5), and every remaining variable in $V \setminus D$ appears positively either earlier or via $\mathrm{Pad}(P, D)$ in (C7)); and the formula size (and $r, s < |F'|$) is polynomial in $|\Phi|$.

---

### Correctness ($\Phi$ is True $\iff$ $\phi$ has a $\delta(r, s)$-Horn Model)

#### ($\Rightarrow$) Completeness
Suppose $x^* \in \{0, 1\}^{n_x}$ witnesses $\Phi$. Define $M$ by:
- $M(\bar{a}) := 1$;
- $M(x_{i, p}) := x^*_i$ and $M(\bar{x}_{i, p}) := 1 - x^*_i$ for all $i \in [n_x], p \in \{0, \dots, r\}$;
- $M(w) := 0$ for all $w \in W \cup U \cup F \cup G \cup F' \cup H \cup H' \cup D$;
- $M(\bar{v}) := 1$ for every complemented partner $\bar{v} \in \overline{E} \cup \overline{E}' \cup \{\bar{y}_1, \dots, \bar{y}_{n_y}\} \cup \overline{U} \cup \overline{Z}$.

Clearly $M \models \phi$. Let $B \subseteq V$ be any break with $|B| \le r$. We build $S \subseteq V \setminus B$ with $|S| \le s$ such that $A := M \oplus B \oplus S \models \phi$.

**Pre-step (always executed):**
- For each $j \in [n_y]$: if $B \cap (Y_j \setminus \{\bar{y}_j\}) \neq \emptyset$, add $Y_j \setminus B$ to $S$ (setting $y_j$ and all $y'_{j, 1..c-1}$ to $1$, and $\bar{y}_j$ to $0$, skipping any variable in $B$, at cost $|Y_j \setminus B| \le c$ since $|Y_j| = c + 1$ and $|B \cap Y_j| \ge 1$). If $B \cap Y_j = \{\bar{y}_j\}$, then $A(\bar{y}_j) = 0$ and all of $Y_j \setminus \{\bar{y}_j\}$ stay $0$ at cost $0$. Similarly, if $B \cap DY_j \neq \emptyset$, add $DY_j \setminus B$ to $S$ (cost $\le c$).
- For each $(i, p)$ and each sign $\sigma \in \{+, -\}$:
  - if $\bar{e}^\sigma_{i, p} \in B$ and $\bar{e}'^\sigma_{i, p} \notin B$, add $\bar{e}'^\sigma_{i, p}$ to $S$ ($1$ flip);
  - if $e^\sigma_{i, p} \in B$, add $\bar{e}^\sigma_{i, p}$ (if $\notin B$) and $\bar{e}'^\sigma_{i, p}$ (if $\notin B$) to $S$ ($\le 2$ flips);
  - if $e'^\sigma_{i, p} \in B$ and $\bar{e}'^\sigma_{i, p} \notin B$, add $\bar{e}'^\sigma_{i, p}$ to $S$ ($1$ flip).
  Notice total cost in $B_E := B \cap (E \cup \overline{E} \cup E' \cup \overline{E}')$ is at most $2|B_E|$ (even tighter: $\le 1$ per hit in $\overline{E} \cup E'$, $\le 2$ per hit in $E$, $0$ per hit in $\overline{E}'$).

After this pre-step, (C3) holds, (C0) holds on $Y, E, E'$, and (C2) holds for every pair whose $\bar{e}^\sigma_{i, p}$ was already hit, whose $\bar{e}'^\sigma_{i, p}$ became $0$, or whose $\bar{e}^\sigma_{i, p}$ stayed $1$.

**Case 1: $\bar{a} \notin B$** (so $A(\bar{a}) = 1$, satisfying (C4b), (C5), and (C6)).
- For each $i \in [n_x]$ with $B \cap X_i \neq \emptyset$: set every $x_{i, p} \notin B$ to $1 - x^*_i$ and every $\bar{x}_{i, p} \notin B$ to $x^*_i$. Since every variable in $B \cap X_i$ already has that flipped value, all of $X_i$ satisfies (C0) and (C1), at cost $\le |X_i| - 1 = 2r + 1 \le c \le c|B \cap X_i|$.
- If $B \cap (U \cup \overline{U}) \neq \emptyset$: set every $u_p \notin B$ to $1$ and every $\bar{u}_p \notin B$ to $0$. This satisfies (C0) and (C4a) at cost $\le 2(r + 1) - 1 = 2r + 1 \le c \le c|B \cap (U \cup \overline{U})|$.
- For each $v \in Z$ with $v \in B$ and $\bar{v} \notin B$, add $\bar{v}$ to $S$ (cost $\le |B \cap Z| \le c|B \cap Z|$).
- Repair $\Gamma^H_{r, c}(W) \cup \mathrm{Pad}(P, D)$ via Lemma 2(2): in Case 2a, $B \subseteq \bigcup_{j=1}^r C_j$ and $|S| \le cr = s$; in Case 2b, since $2 \le c$ and every group is disjoint, $|S| \le c|B| \le cr = s$.

**Case 2: $\bar{a} \in B$** (so $A(\bar{a}) = 0$, satisfying (C1) and (C4a)).
Since $|B \setminus \{\bar{a}\}| \le r - 1$, Lemma 2(2) is always in Case 2b; add $S_\Gamma$ to $S$. If $B \cap (U \cup \overline{U}) = \emptyset$, add $\bar{u}_0$ to $S$ (cost $1$, giving $A(\bar{u}_0) = 0$ and $A(u_0) = 0$, which satisfies (C0) and makes both $\neg \bar{u}_0$ and $\neg u_0$ true in (C4b)). Otherwise, some $p \in \{0, \dots, r\}$ has $u_p \in B$ or $\bar{u}_p \in B$: after restoring (C0) below (flipping $\bar{u}_p$ to $0$ if $u_p \in B$ and $\bar{u}_p \notin B$), we have $A(\bar{u}_p) = 0$; moreover, since $|B \setminus \{\bar{a}\}| \le r - 1 < r + 1 = |U|$, some $p' \in \{0, \dots, r\}$ has $u_{p'} \notin B$, giving $A(u_{p'}) = 0$. Hence (C4b) holds at $0$ extra cost beyond restoring (C0).

Let $R := Y \cup F \cup G \cup F' \cup H \cup H'$, $E_{\mathrm{all}} := E \cup \overline{E} \cup E' \cup \overline{E}'$, and set
$$b_R := |B \cap R|, \quad b_E := |B \cap E_{\mathrm{all}}|, \quad b_X := |B \cap X|, \quad b_U := |B \cap (U \cup \overline{U})|, \quad b_Z := |B \cap (Z \cup \overline{Z})|.$$
Since $\bar{a} \in B$, we have $b_R + b_E + b_X + b_U + b_Z \le r - 1$. For every $v \in B \cap (X \cup U \cup Z)$ with $M(v) = 0$ whose complemented partner $\bar{v} \notin B$ (using $\bar{v}$ as the symmetric partner involution on $X$), add $\bar{v}$ to $S$ (cost $\le b_X + b_U + b_Z$, restoring (C0)). Let $u_{\mathrm{cost}} := 1$ if $b_U = 0$ else $0$ (note $u_{\mathrm{cost}} + b_U \le \max(1, b_U)$).

- **Subcase 2a:** $B \cap (E \cup \overline{E}) \neq \emptyset$ (so $b_E \ge 1$ and $E_{\mathrm{neg}}$ is already true under $A$!).
  For each $k \in \{2, \dots, n_z\}$ with $B \cap (Z_k \cup \overline{Z}_k) = \emptyset$, add $\bar{z}^+_k$ to $S$ (cost $\le n_z - 1 = c - 2$). Then
  $$|S| \le c b_R + 2 b_E + (b_X + b_U + b_Z) + u_{\mathrm{cost}} + (c - 2).$$
  - If $b_E = 1$ and $b_X + b_U + b_Z = 0$: $b_R \le r - 2$ and $u_{\mathrm{cost}} = 1$, so $|S| \le c(r - 2) + 2 + 1 + (c - 2) = c(r - 1) + 1 < cr = s$ (as $c \ge 7$).
  - Otherwise $b_E + b_X + b_U + b_Z \ge 2$ (and $b_R + b_E + b_X + b_U + b_Z \le r - 1$); since $c \ge 7$, $2 b_E + b_X + b_U + b_Z + (c - 1) \le c(b_E + b_X + b_U + b_Z)$ (indeed, $(c - 2)b_E + (c - 1)(b_X + b_U + b_Z) \ge (c - 2)(b_E + b_X + b_U + b_Z) \ge 2c - 4 > c - 1$), so $|S| \le c(r - 1) < s$.

- **Subcase 2b:** $B \cap (E \cup \overline{E}) = \emptyset$ and $B \cap \{x_{i, 0}, \bar{x}_{i, 0}\} \neq \emptyset$ for some $i \in [n_x]$ (so $b_X \ge 1$).
  Since $|B \setminus \{\bar{a}, x_{i, 0}, \bar{x}_{i, 0}\}| \le r - 2 < r$, there exists $p \in [r]$ with $B \cap \{x_{i, p}, \bar{x}_{i, p}\} = \emptyset$.
  - If $x^*_i = 0$: then $A(\bar{x}_{i, 0}) = 0$ and $A(x_{i, p}) = 0$; add $\bar{e}^+_{i, p}$ to $S$ ($1$ flip).
  - If $x^*_i = 1$: then $A(x_{i, 0}) = 0$ and $A(\bar{x}_{i, p}) = 0$; add $\bar{e}^-_{i, p}$ to $S$ ($1$ flip).
  In both cases (C2) holds, $E_{\mathrm{neg}}$ is true, and (C6) plus the $k = 1$ clause of (C5) are satisfied. For each $k \in \{2, \dots, n_z\}$ with $B \cap (Z_k \cup \overline{Z}_k) = \emptyset$, add $\bar{z}^+_k$ to $S$ ($\le c - 2$ flips). Then
  $$|S| \le c b_R + b_E + (b_X + b_U + b_Z) + 1 + 1 + (c - 2) = c b_R + (b_E + b_X + b_U + b_Z) + c.$$
  (Note $b_E = |B \cap (E' \cup \overline{E}')|$ costs at most $1$ per hit in Pre-step!) Let $t := b_E + b_X + b_U + b_Z \ge 1$; then $b_R + t \le r - 1$, so $|S| \le c(r - 1 - t) + t + c = cr - (c - 1)t < cr = s$!

- **Subcase 2c:** $B \cap (E \cup \overline{E}) = \emptyset$ and $B \cap \{x_{i, 0}, \bar{x}_{i, 0}\} = \emptyset$ for all $i \in [n_x]$.
  Then $A(x_{i, 0}) = x^*_i$ and $A(\bar{x}_{i, 0}) = 1 - x^*_i$ for all $i \in [n_x]$. Define $y^*_j := A(y_j)$ for all $j \in [n_y]$. (Note: if $\bar{y}_j \in B$ and $y_j \notin B$, then $A(y_j) = 0 = y^*_j$ and $A(\bar{y}_j) = 0$, so both $\neg \bar{y}_j$ and $\neg y_j$ are true in (C6)!) By assumption on $x^*$, choose $z^* \in \{0, 1\}^{n_z}$ with $\psi(x^*, y^*, z^*) = 1$. For each $k \in [n_z]$: if $z^*_k = 1$ and $\bar{z}^+_k \notin B$, add $\bar{z}^+_k$ to $S$; if $z^*_k = 0$ and $\bar{z}^-_k \notin B$, add $\bar{z}^-_k$ to $S$ (at most $n_z = c - 1$ flips). Then (C5) and (C6) hold, and with $t := b_E + b_X + b_U + b_Z$:
  $$|S| \le c b_R + t + u_{\mathrm{cost}} + (c - 1).$$
  If $t = 0$, then $b_R \le r - 1$ and $u_{\mathrm{cost}} = 1$, giving $|S| \le c(r - 1) + 1 + (c - 1) = cr = s$. If $t \ge 1$, then $b_R \le r - 1 - t$ and $u_{\mathrm{cost}} \le 1$, giving $|S| \le c(r - 1 - t) + t + c = cr - (c - 1)t < s$.

Hence $M$ is a $\delta(r, s)$-model of $\phi$.

---

#### ($\Leftarrow$) Soundness
Suppose $M$ is a $\delta(r, s)$-model of $\phi$.

1. **Complements:** By Lemma 1(2) on (C0), $M(\bar{v}) = 1 - M(v)$ for every complemented pair $(v, \bar{v})$.
2. **$M(\bar{a}) = 1$:** Suppose $M(\bar{a}) = 0$. By (C4b), there exist $p, p' \in \{0, \dots, r\}$ with $M(\bar{u}_p) = 0$ and $M(u_{p'}) = 0$; by step 1, $M(u_p) = 1$, so $p \neq p'$. The break $B = \{\bar{a}, u_p, u_{p'}\}$ ($|B| = 3 \le r$) gives $A(\bar{a}) = 1$, $A(u_p) = 0$, $A(u_{p'}) = 1$, falsifying (C4a) $(\neg \bar{a} \lor \neg u_{p'} \lor u_p)$ for every $S$ disjoint from $B$, a contradiction.
3. **$M(w) = 0$ for all $w \in W = E \cup E' \cup Y_0 \cup Z$:** Immediate from Lemma 2(1) on (C7). By step 1, $M(\bar{v}) = 1$ for every $\bar{v} \in \overline{E} \cup \overline{E}' \cup \{\bar{y}_1, \dots, \bar{y}_{n_y}\} \cup \overline{Z}$.
4. **$M(x_{i, p}) = M(x_{i, 0})$:** Immediate from $M(\bar{a}) = 1$ and (C1). Set $x^*_i := M(x_{i, 0})$; by step 1, $M(\bar{x}_{i, p}) = 1 - x^*_i$ for all $p \in \{0, \dots, r\}$.
5. **$M(u_0) = \dots = M(u_r)$:** Immediate from $M(\bar{a}) = 1$ and (C4a); by step 1, $M(\bar{u}_0) = \dots = M(\bar{u}_r) = 1 - M(u_0)$.
6. **For every $y^* \in \{0, 1\}^{n_y}$, there exists $z^* \in \{0, 1\}^{n_z}$ with $\psi(x^*, y^*, z^*) = 1$:**
   Fix $y^* \in \{0, 1\}^{n_y}$ and define
   $$B := \{\bar{a}\} \cup \{y_j : j \in [n_y],\, y^*_j = 1\} \cup \{dy_j : j \in [n_y],\, y^*_j = 0\} \qquad (|B| = 1 + n_y = r).$$
   Let $S \subseteq V \setminus B$ with $|S| \le s = cr$ satisfy $A := M \oplus B \oplus S \models \phi$. Note $A(\bar{a}) = 0$, and consider the pairwise disjoint subsets of $V \setminus B$:
   - For each $j$ with $y^*_j = 1$: $\{\bar{y}_j, y'_{j, 1}, \dots, y'_{j, c-1}\}$ ($c$ flips forced by (C0) and (C3), since $y_j \in B$ flips $0 \to 1$, $M(y'_{j, t}) = 0$, and $M(\bar{y}_j) = 1$).
   - For each $j$ with $y^*_j = 0$: $\{dy'_{j, 1}, \dots, dy'_{j, c}\}$ ($c$ flips forced by (C3), since $dy_j \in B$ flips $0 \to 1$ and $M(dy'_{j, t}) = 0$).
   - $U \cup \overline{U}$: $\ge 1$ flip forced by (C4b) (since $A(\bar{a}) = 0$, all $M(u_p)$ agree, and all $M(\bar{u}_p)$ agree, with $(U \cup \overline{U}) \cap B = \emptyset$).
   - $\overline{Z}_1 \cup \overline{E}$: $\ge 1$ flip forced by (C5) for $k = 1$ (since $M(\bar{v}) = 1$ for all $\bar{v} \in \overline{Z}_1 \cup \overline{E}$).
   - $\overline{Z}_k$ ($k \in \{2, \dots, n_z\}$): $\ge 1$ flip each forced by (C5).

   These minimum contributions sum to $c n_y + 1 + 1 + (n_z - 1) = c(r - 1) + 1 + n_z = c(r - 1) + c = cr = s$. Because $|S| \le s$, equality holds everywhere and $S$ contains **no** variable outside these sets. In particular:
   - For $y^*_j = 1$: $y_j \in B$ gives $A(y_j) = 1$ and $\bar{y}_j \in S$ gives $A(\bar{y}_j) = 0$. For $y^*_j = 0$: $y_j, \bar{y}_j \notin B \cup S$ give $A(y_j) = 0$ and $A(\bar{y}_j) = 1$. So $A(\neg \bar{y}_j) = y^*_j$ and $A(\neg y_j) = 1 - y^*_j$.
   - All of $X \cup \overline{E}'$ lies outside $B \cup S$, so $A(\bar{e}'^\pm_{i, p}) = 1$, $A(x_{i, p}) = x^*_i$, and $A(\bar{x}_{i, p}) = 1 - x^*_i$ for all $i, p$.
   - By (C2), for every $(i, p)$: if $x^*_i = 0$ then $A(\bar{x}_{i, 0}) = A(\bar{x}_{i, p}) = 1$, forcing $A(\bar{e}^+_{i, p}) = A(\bar{e}^-_{i, p}) = 1$; if $x^*_i = 1$ then $A(x_{i, p}) = A(x_{i, 0}) = 1$, forcing $A(\bar{e}^+_{i, p}) = A(\bar{e}^-_{i, p}) = 1$. Hence $E_{\mathrm{neg}}$ is **false** under $A$.
   - Thus $|S \cap \overline{Z}_k| = 1$ for every $k \in [n_z]$. Set $z^*_k := 1 - A(\bar{z}^+_k) \in \{0, 1\}$. Then $A(\neg \bar{z}^+_k) = z^*_k$ and $A(\neg \bar{z}^-_k) = 1 - z^*_k$.
   - Since $A(\bar{a}) = 0$ and $E_{\mathrm{neg}}$ is false, clauses (C6) imply $\psi(x^*, y^*, z^*) = 1$.

Therefore $\Phi$ is true. $\square$

---

## 5. Non-Claims and Verification

- **Scope:** This proof resolves only the Horn-SAT (and, by polarity reversal, dual Horn-SAT) part of Roy (*JAIR* **25**, 2006, §5, p. 526; `roy06a.tex:1846–1850`) for general (unbounded-width) Horn CNF formulas satisfying Roy's global assumptions, with $r, s$ in the input and $s = cr$. Fixed-width Horn $k$-CNF, fixed ratio $r = s$, general $\delta(r, s)$-SAT, $\delta(r, s)$-2-SAT, and $\delta^*(r, s)$-SAT are outside the scope of this proof.
- **Verification & review status:** Accompanied by the pure-stdlib, AST-audited script `verify.py` (exact command and SHA-256 digests recorded in `TARGET.md`). Not formalized in Lean or another proof assistant; internal audit only, not external peer review.
