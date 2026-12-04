# Refutation of Beyersdorff–Kullmann Conjecture `con:relwidwhd` ($\mathrm{wid}(F) \le \mathrm{whd}(F) + q - 1$) and Tightness of the $2\,\mathrm{whd}(F) - 1$ Upper Bound

**Verdict:** **FALSE (DISPROVED).** We construct an explicit unsatisfiable 3-CNF formula $F_{16} \in 3\text{-}\mathcal{CLS} \cap \mathcal{USAT}$ on $420$ variables and $432$ clauses of exact width $3$, and give a completely self-contained, purely analytic proof that
$$\mathrm{whd}(F_{16}) = 4 \qquad \text{and} \qquad \mathrm{wid}(F_{16}) = 7 > 6 = \mathrm{whd}(F_{16}) + 3 - 1.$$
This refutes Beyersdorff and Kullmann's Conjecture `con:relwidwhd` at its minimal open parameter pair $(q, \mathrm{whd}) = (3, 4)$ and simultaneously proves that the upper bound $\mathrm{wid}(F) \le \mathrm{whd}(F) + \max(\mathrm{whd}(F), q) - 1$ of Krebs, Mahajan, and Shukla (`ECCC TR16-164`, 2016, Theorem 2) is **exact (tight)** at $\mathrm{whd}(F) = 4$ ($2 \cdot 4 - 1 = 7$).

---

## 1. Primary Source, Verbatim Statements, Definitions, and Prior Art

**Primary source:** Olaf Beyersdorff and Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2` [cs.CC] (17 Feb 2014), `tools/.arxiv_cache/eprint/1310.7627/2013_PHP_arxiv2.tex`, §5.2 (`The relation between symmetric and asymmetric width`, lines `2592–2597`, `\label{con:relwidwhd}`). Published conference version: *"Unified Characterisations of Resolution Hardness Measures"*, *SAT 2014*, LNCS **8561**, pp. 170–187 (`DOI:10.1007/978-3-319-09284-3_13`), §5 (`Conclusion and open problems`, LNCS p. 15 / White Rose OA PDF p. 16).

### 1.1 Verbatim Statement Settled

From `2013_PHP_arxiv2.tex` §5.2 (`L2592–2597`):

> **Conjecture (`con:relwidwhd`):**
> $$\forall\, q \in \mathbb{N}\; \forall\, F \in q\text{-}\mathcal{CLS} : \mathrm{wid}(F) \le \mathrm{whd}(F) + q - 1.$$
> 1. Holds for $q \le 2$. So the first real case is $F \in 3\text{-}\mathcal{CLS} \cap \mathcal{USAT}$.

In the published *SAT 2014* version (§5, LNCS p. 15 / White Rose OA PDF p. 16; writing $\mathrm{awid}(F)$ for $\mathrm{whd}(F)$ and $p\text{-}\mathcal{CLS}$ for $q\text{-}\mathcal{CLS}$):

> *"Concerning the precise relation between symmetric and asymmetric width, it appears that Lemma 5 could be improved to $\mathrm{wid}(F) \le \mathrm{awid}(F) + p - 1$ for $F \in p\text{-}\mathcal{CLS}$, $p \ge 1$ (then Theorem 27 would precisely imply [5, Theorem 3])."*

### 1.2 Exact Preliminaries (Following `2013_PHP_arxiv2.tex` §2 & §5.3)

- A **clause** $C \in \mathcal{CL}$ is a finite non-tautological set of literals ($C \cap \overline{C} = \emptyset$); $\bot := \emptyset$ is the empty clause. A **clause-set** $F \in \mathcal{CLS}$ is a finite set of clauses; $\top := \emptyset$ is the empty clause-set. For $q \in \mathbb{N}_0$, $q\text{-}\mathcal{CLS} := \{F \in \mathcal{CLS} : \forall C \in F,\; |C| \le q\}$. We write $\mathrm{var}(C)$ and $\mathrm{var}(F)$ for the underlying variable sets, $n(F) := |\mathrm{var}(F)|$, and $c(F) := |F|$ (`L1901–1903`).
- A **partial assignment** is a map $\varphi : V \to \{0, 1\}$ on a finite variable set $V \subset \mathcal{VA}$, with $n(\varphi) := |V|$ and $\mathrm{var}(\varphi) := V$; $\varphi$ extends to negated literals by $\varphi(\bar{v}) := 1 - \varphi(v)$. The instantiation $\varphi * F$ removes every clause containing a literal $\ell$ with $\varphi(\ell) = 1$, and deletes every literal $\ell$ with $\varphi(\ell) = 0$ from the remaining clauses. We have $\bot \in \varphi * F$ iff $\varphi$ falsifies at least one clause of $F$. For a clause $C$, $\varphi_C$ sets every literal of $C$ to $0$. $\mathcal{SAT} := \{F \in \mathcal{CLS} : \exists \varphi \in \mathrm{Pass},\; \varphi * F = \top\}$ and $\mathcal{USAT} := \mathcal{CLS} \setminus \mathcal{SAT}$ (`L1907–1909`).
- **Resolution** (`def:resolution`, `L1917–1923`): Two clauses $C, D \in \mathcal{CL}$ are **resolvable** if $|C \cap \overline{D}| = 1$, say $C \cap \overline{D} = \{x\}$; their **resolvent** is $C \diamond D := (C \cup D) \setminus \{x, \bar{x}\} \in \mathcal{CL}$. A **resolution tree** $R = (T, C)$ from $F$ (`def:resproof`, `L1931–1949`) has leaves labelled by clauses in $F$, each inner node labelled by the resolvent of its two children, and root labelled by its conclusion; we write $R : F \vdash \bot$ for a resolution refutation and $\mathrm{allc}(R)$ for the set of all clauses appearing in $R$.
- **Symmetric width** (`def:swid`, `L2016–2018`): For $F \in \mathcal{USAT}$, $\mathrm{wid}(F) := \min \{k \in \mathbb{N}_0 : \exists R : F \vdash \bot \text{ with } \mathrm{allc}(R) \in k\text{-}\mathcal{CLS}\}$.
- **Asymmetric width / $k$-resolution** (`def:whd`, `L2021–2027`): For a resolution tree $T$, $\mathrm{whd}(T) := 0$ if $T$ is trivial, and otherwise
  $$\mathrm{whd}(T) := \max\bigl(\mathrm{whd}(T_1),\; \mathrm{whd}(T_2),\; \min(|C(w_1)|, |C(w_2)|)\bigr)$$
  where $w_1, w_2$ are the children of the root with subtrees $T_1, T_2$. Write $R : F \vdash^k C$ if $R : F \vdash C$ and $\mathrm{whd}(R) \le k$. For $F \in \mathcal{USAT}$, $\mathrm{whd}(F) := \min \{k \in \mathbb{N}_0 : F \vdash^k \bot\}$.
- **Atserias–Dalmau $(k+1)$-pebble characterization of symmetric width** (Atserias & Dalmau, *J. Comput. Syst. Sci.* **74**(3):323–334, 2008, Theorem 2): For $F \in \mathcal{USAT}$ and $k \in \mathbb{N}_0$, $\mathrm{wid}(F) > k$ holds **if and only if** Duplicator wins the Boolean existential **$(k+1)$-pebble game** on $F$ — i.e., there exists a non-empty family $\mathcal{P} \subseteq \mathrm{Pass}$ (with $\mathrm{var}(\varphi) \subseteq \mathrm{var}(F)$ for all $\varphi \in \mathcal{P}$) such that:
  1. for all $\varphi \in \mathcal{P}$, $n(\varphi) \le k + 1$ and $\bot \notin \varphi * F$;
  2. $\mathcal{P}$ is downward closed: $\varphi \in \mathcal{P}$ and $\psi \subseteq \varphi \implies \psi \in \mathcal{P}$;
  3. **$(k+1)$-pebble extension property:** for all $\varphi \in \mathcal{P}$ with $n(\varphi) \le k$ (i.e., $n(\varphi) < k + 1$) and all $v \in \mathrm{var}(F) \setminus \mathrm{var}(\varphi)$, there exists $\varepsilon \in \{0, 1\}$ such that $\varphi \cup \{v \mapsto \varepsilon\} \in \mathcal{P}$.

  *Self-contained proof of soundness ($\exists\,\mathcal{P} \implies \mathrm{wid}(F) > k$):* Suppose for contradiction there exists a resolution refutation $T : F \vdash \bot$ with $|C(w)| \le k$ for every node $w \in \mathrm{nds}(T)$. We show by induction on $\mathrm{height}_T(w)$ that no $\varphi \in \mathcal{P}$ falsifies $C(w)$. At a leaf ($\mathrm{height}_T(w) = 0$), $C(w) \in F$, so $\bot \notin \varphi * F$ gives the base case. For an inner node $w$ with children $w_1, w_2$ and $C(w) = C(w_1) \diamond_x C(w_2)$ ($x \in C(w_1)$, $\bar{x} \in C(w_2)$), suppose $\varphi \in \mathcal{P}$ falsifies $C(w)$. Let $\psi := \varphi|_{\mathrm{var}(C(w))}$; by downward closure, $\psi \in \mathcal{P}$ and $n(\psi) = |C(w)| \le k$, with $v := \mathrm{var}(x) \notin \mathrm{var}(C(w)) = \mathrm{var}(\psi)$. By the $(k+1)$-pebble extension property, there exists $\varepsilon \in \{0, 1\}$ such that $\psi' := \psi \cup \{v \mapsto \varepsilon\} \in \mathcal{P}$. If $\psi'(x) = 0$, then $\psi'$ falsifies $C(w_1) \subseteq C(w) \cup \{x\}$; if $\psi'(x) = 1$ (so $\psi'(\bar{x}) = 0$), then $\psi'$ falsifies $C(w_2) \subseteq C(w) \cup \{\bar{x}\}$. Either case contradicts the induction hypothesis. Finally, since $\mathcal{P}$ is non-empty and downward closed, $\emptyset \in \mathcal{P}$, yet $\emptyset$ falsifies $C(\mathrm{rt}(T)) = \bot$, contradiction. Hence $\mathrm{wid}(F) > k$. $\square$

  *(Remark on an off-by-one erratum in `arXiv:1310.7627v2` `L2605–2639`: `def:kconsissym`, `lem:kconsissym`, `thm:methodwhdlbsym`, and `lem:largsymkcons` in `2013_PHP_arxiv2.tex` drop one pebble — requiring only $n(\varphi) \le k$ and extension $n(\varphi) < k \to k$, copied from the asymmetric-width argument `lem:largkcons` `L2696`. That $k$-pebble claim is false as stated: the unsatisfiable $2$-CNF $F_0 := \{\{a,c\},\{b,\bar{c}\},\{\bar{a},d\},\{b,\bar{d}\},\{a,e\},\{\bar{b},\bar{e}\},\{\bar{a},f\},\{\bar{b},\bar{f}\}\}$ has $\mathrm{wid}(F_0) = 2$, yet $\{\varphi \in \mathrm{Pass} : \mathrm{var}(\varphi) \subseteq \mathrm{var}(F_0),\, n(\varphi) \le 2,\, \bot \notin \varphi * F_0\}$ of size $65$ satisfies `L2618–2624` for $k = 2$. In Theorem 1 below we therefore construct a **7-pebble** strategy $\mathcal{P}_7$ — extending $n(\varphi) \le 6 \to 7$ — which by the exact Atserias–Dalmau soundness theorem above rigorously proves $\mathrm{wid}(F_{16}) > 6$, i.e., $\mathrm{wid}(F_{16}) \ge 7$.)*

### 1.3 Prior Art Context (`ECCC TR16-164`) and Implications

In `2013_PHP_arxiv2.tex` Corollary `cor:inputressim` (`L2585–2590`; from Kullmann 1999/2004), Beyersdorff and Kullmann recall the baseline bound $\mathrm{wid}(F) \le \mathrm{whd}(F) + \max(\mathrm{whd}(F), q)$. Subsequently, **Andreas Krebs, Meena Mahajan, and Anil Shukla** (*Relating two width measures for resolution proofs*, `ECCC TR16-164`, Oct 2016, Theorem 2) shaved off $1$, proving
$$\mathrm{wid}(F) \le \mathrm{whd}(F) + \max(\mathrm{whd}(F), q) - 1 \qquad (\forall\, F \in q\text{-}\mathcal{CLS} \cap \mathcal{USAT},\; \mathrm{whd}(F) \ge 1),$$
while noting explicitly (`TR16-164`, p. 2) that Conjecture `con:relwidwhd` remained open in general. Krebs–Mahajan–Shukla's Theorem 2 already settles `con:relwidwhd` whenever $\mathrm{whd}(F) \le q$, leaving $\mathrm{whd}(F) \ge q + 1$ as the exact open regime, with minimal open parameters $(q, \mathrm{whd}) = (3, 4)$ (where `con:relwidwhd` predicts $\mathrm{wid}(F) \le 6$ while `TR16-164` allows $\mathrm{wid}(F) \le 7$).

Our formula $F_{16}$ settles this exact minimal open case in the negative ($\mathrm{whd}(F_{16}) = 4$, $\mathrm{wid}(F_{16}) = 7$), simultaneously demonstrating that `TR16-164` Theorem 2 is **sharp** at $\mathrm{whd}(F) = 4$. Moreover, regarding Beyersdorff and Kullmann's *SAT 2014* §5 remark linking `con:relwidwhd` to Atserias–Dalmau's clause-space bound $\mathrm{wid}(F) \le \mathrm{css}(F) + p - 1$ (`[5, Theorem 3]`) and $\mathrm{awid}(F) \le \mathrm{css}(F)$ (*SAT 2014* Theorem 27), our counterexample implies $\mathrm{css}(F_{16}) \ge \mathrm{wid}(F_{16}) - 2 = 5 > 4 = \mathrm{awid}(F_{16})$, showing that Atserias–Dalmau's bound cannot be obtained by factoring through $\mathrm{awid}(F)$ with additive slack $p - 1$.

---

## 2. Construction of the 3-CNF Formula $F_{16}$

Introduce $4$ global Boolean variables $W := \{w_0, w_1, w_2, w_3\}$. For each sign vector $\sigma = (\sigma_0, \sigma_1, \sigma_2, \sigma_3) \in \{0, 1\}^4$, define the signed $W$-literals
$$w_j^\sigma := \begin{cases} w_j & \text{if } \sigma_j = 1, \\ \bar{w}_j & \text{if } \sigma_j = 0, \end{cases} \qquad W_\sigma := \{w_0^\sigma, w_1^\sigma, w_2^\sigma, w_3^\sigma\}.$$
For each $\sigma \in \{0, 1\}^4$, introduce a disjoint set $P_\sigma$ of $26$ private variables partitioned into two symmetric blocks $r \in \{1, 2\}$, each containing $13$ variables:
$$u_r^\sigma,\quad v_1^{(r,\sigma)}, v_2^{(r,\sigma)}, v_3^{(r,\sigma)},\quad d_1^{(r,\sigma)}, d_2^{(r,\sigma)}, d_3^{(r,\sigma)},\quad a_1^{(r,\sigma)}, a_2^{(r,\sigma)}, a_3^{(r,\sigma)},\quad b_1^{(r,\sigma)}, b_2^{(r,\sigma)}, b_3^{(r,\sigma)}.$$
Define the gadget $G_\sigma \in 3\text{-}\mathcal{CLS}$ to consist of the following $27$ exact $3$-clauses (omitting the superscript $\sigma$ on private variables whenever $\sigma$ is fixed):

1. **Top coupling clause ($1$ clause):**
   $$\{\bar{u}_1, \bar{u}_2, w_0^\sigma\}.$$
2. **For each block $r \in \{1, 2\}$ ($13$ clauses per block):**
   - Source clause ($1$): $\{v_1^{(r)}, v_2^{(r)}, v_3^{(r)}\}$.
   - Fan-out clauses ($3$, for $i \in \{1, 2, 3\}$): $\{\bar{v}_i^{(r)}, u_r, d_i^{(r)}\}$.
   - Implication chain clauses ($9$, for $i \in \{1, 2, 3\}$):
     $$\{w_0^\sigma, w_1^\sigma, a_i^{(r)}\}, \qquad \{w_2^\sigma, \bar{a}_i^{(r)}, b_i^{(r)}\}, \qquad \{w_3^\sigma, \bar{b}_i^{(r)}, \bar{d}_i^{(r)}\}.$$

Finally, set
$$F_{16} := \bigcup_{\sigma \in \{0, 1\}^4} G_\sigma.$$
Every clause in $F_{16}$ contains three distinct variables (hence is non-tautological of exact length $3$), the $16$ gadgets share only the $4$ variables of $W$ and have pairwise disjoint clause sets, so
$$n(F_{16}) = 4 + 16 \cdot 26 = 420, \qquad c(F_{16}) = 16 \cdot 27 = 432, \qquad F_{16} \in 3\text{-}\mathcal{CLS}.$$
We write $G_+ := G_{(1,1,1,1)}$ (with $W_+ := \{w_0, w_1, w_2, w_3\}$) for the canonical positive gadget. For any $\sigma \in \{0, 1\}^4$, flipping each variable $w_j$ with $\sigma_j = 0$ defines an involution $\pi_\sigma$ on $\mathrm{Lit}(W)$ mapping $W_\sigma \mapsto W_+$ and inducing an isomorphism $G_\sigma \cong G_+$ as well as a symmetry of $F_{16}$ permuting $\{G_{\sigma'}\}_{\sigma' \in \{0, 1\}^4}$. For any total $W$-assignment $\tau_W \in \{0, 1\}^4$, we denote its image in $G_\sigma$'s local coordinates by $\tau_W^{(\sigma)} \in \{0, 1\}^4$, where $(\tau_W^{(\sigma)})_j := \tau_W(w_j^\sigma)$.

---

## 3. Upper Bounds: $F_{16} \in \mathcal{USAT}$, $\mathrm{whd}(F_{16}) \le 4$, and $\mathrm{wid}(F_{16}) \le 7$

### Proposition 1
$F_{16} \in \mathcal{USAT}$, with $\mathrm{whd}(F_{16}) \le 4$ and $\mathrm{wid}(F_{16}) \le 7$.

#### Proof
We exhibit an explicit $431$-step resolution refutation $R : F_{16} \vdash \bot$ in which every resolution step has $\min(|C_1|, |C_2|) \le 4$ and every clause has length $\le 7$.

**Stage 1 (Deriving $W_\sigma$ from $G_\sigma$ in $26$ steps, for each $\sigma \in \{0, 1\}^4$).** Fix $\sigma$ and suppress superscripts $\sigma$ on private variables:
1. *Derive $D_r := \{u_r, d_1^{(r)}, d_2^{(r)}, d_3^{(r)}\}$ (size $4$) for each $r \in \{1, 2\}$ ($3$ steps each, $6$ steps total):* Start from $\{v_1^{(r)}, v_2^{(r)}, v_3^{(r)}\}$ (size $3$) and resolve successively on $v_1^{(r)}, v_2^{(r)}, v_3^{(r)}$ against the three fan-out axioms $\{\bar{v}_i^{(r)}, u_r, d_i^{(r)}\}$ (each size $3$), yielding intermediate clauses of sizes $4, 4, 4$. Every step has $\min(|C_1|, |C_2|) = 3$ and max clause length $4$.
2. *Unfold block $1$ from $D_1$ to $\{u_1\} \cup W_\sigma$ ($9$ steps):* For $i = 1, 2, 3$ in order, eliminate $d_i^{(1)}$ via three resolutions against the three size-$3$ chain axioms $\{w_3^\sigma, \bar{b}_i^{(1)}, \bar{d}_i^{(1)}\}$ (on $d_i^{(1)}$), $\{w_2^\sigma, \bar{a}_i^{(1)}, b_i^{(1)}\}$ (on $b_i^{(1)}$), and $\{w_0^\sigma, w_1^\sigma, a_i^{(1)}\}$ (on $a_i^{(1)}$):
   - $i = 1$: $\{u_1, d_1, d_2, d_3\}$ (4) $\to \{u_1, d_2, d_3, \bar{b}_1, w_3^\sigma\}$ (5) $\to \{u_1, d_2, d_3, \bar{a}_1, w_2^\sigma, w_3^\sigma\}$ (6) $\to \{u_1, d_2, d_3\} \cup W_\sigma$ (**7**).
   - $i = 2$: $\to \{u_1, d_3, \bar{b}_2\} \cup W_\sigma$ (**7**) $\to \{u_1, d_3, \bar{a}_2\} \cup W_\sigma$ (**7**) $\to \{u_1, d_3\} \cup W_\sigma$ (6).
   - $i = 3$: $\to \{u_1, \bar{b}_3\} \cup W_\sigma$ (6) $\to \{u_1, \bar{a}_3\} \cup W_\sigma$ (6) $\to \{u_1\} \cup W_\sigma$ (5).
   Every step resolves with a size-$3$ axiom ($\min(|C_1|, |C_2|) = 3$), and all clauses have length $\le 7$.
3. *Cross from block $1$ to block $2$ ($2$ steps):*
   - Resolve $\{u_1\} \cup W_\sigma$ (size $5$) with $\{\bar{u}_1, \bar{u}_2, w_0^\sigma\}$ (size $3$) on $u_1$ to obtain $\{\bar{u}_2\} \cup W_\sigma$ (size $5$; $\min(5, 3) = 3$).
   - Resolve $\{\bar{u}_2\} \cup W_\sigma$ (size $5$) with $D_2 = \{u_2, d_1^{(2)}, d_2^{(2)}, d_3^{(2)}\}$ (**size $4$**) on $u_2$ to obtain $\{d_1^{(2)}, d_2^{(2)}, d_3^{(2)}\} \cup W_\sigma$ (size **7**; $\min(5, 4) = 4$).
4. *Unfold block $2$ to $W_\sigma$ ($9$ steps):* For $i = 1, 2, 3$ in order, resolve against the size-$3$ chain axioms of block $2$ on $d_i^{(2)}, b_i^{(2)}, a_i^{(2)}$; the resulting clause sizes are $7, 7, 6$ ($i = 1$), $6, 6, 5$ ($i = 2$), and $5, 5, 4$ ($i = 3$), arriving at $W_\sigma$ (size $4$). Every step has $\min(|C_1|, |C_2|) = 3$ and clause length $\le 7$.

**Stage 2 (Refuting $\{W_\sigma : \sigma \in \{0, 1\}^4\}$ in $15$ steps).** Resolve the $16$ clauses $W_\sigma$ (size $4$) by a complete binary tree on $w_3$ ($8$ steps, sizes $4 \to 3$), $w_2$ ($4$ steps, $3 \to 2$), $w_1$ ($2$ steps, $2 \to 1$), and $w_0$ ($1$ step, $1 \to 0$) to derive $\bot$. Every step has $\min(|C_1|, |C_2|) \le 4$ and clause length $\le 4$.

Unrolling the DAG into a resolution tree (which preserves both $\min(|C_1|, |C_2|)$ at every step and the set of clauses appearing) yields $R : F_{16} \vdash \bot$ with $\mathrm{whd}(R) = 4$ and $\mathrm{wid}(R) = 7$. $\square$

---

## 4. Exact Closed-Form Classification of $\mathcal{K}_6(G_+)$

Let $\mathcal{R}_6(G_+)$ denote the set of all clauses derivable from $G_+$ by symmetric width-$6$ resolution (i.e., $R : G_+ \vdash C$ with $\mathrm{allc}(R) \in 6\text{-}\mathcal{CLS}$), and let $\mathcal{K}_6(G_+) := \min_{\subseteq}(\mathcal{R}_6(G_+))$ be its subsumption-minimal elements. Observe that $\mathcal{K}_6(G_+)$ is uniquely characterized as the smallest subsumption-antichain $\mathcal{F} \subseteq 6\text{-}\mathcal{CLS}$ such that:
- every axiom of $G_+$ is subsumed by some clause in $\mathcal{F}$;
- every clause of $\mathcal{F}$ belongs to $\mathcal{R}_6(G_+)$;
- for all resolvable $C_1, C_2 \in \mathcal{F}$ with $|C_1 \diamond C_2| \le 6$, the resolvent $C_1 \diamond C_2$ is subsumed by some clause in $\mathcal{F}$.

*(Indeed, by induction on derivation depth, the first and third properties force every $C \in \mathcal{R}_6(G_+)$ to be subsumed by some $C' \in \mathcal{F}$: if $C_1' \subseteq C_1$ and $C_2' \subseteq C_2$ are in $\mathcal{F}$ and $C = C_1 \diamond_x C_2$ has $|C| \le 6$, then either $x \notin C_1'$ so $C_1' \subseteq C$, or $\bar{x} \notin C_2'$ so $C_2' \subseteq C$, or $C_1' \diamond_x C_2' \subseteq C$ has length $\le 6$ and is subsumed by $\mathcal{F}$. Combined with the second property and the antichain property, $\mathcal{F} = \min_{\subseteq}(\mathcal{R}_6(G_+))$.)*

To classify $\mathcal{K}_6(G_+)$ cleanly, define the reference truth assignment $\alpha_0$ on $\mathrm{var}(G_+)$ by
$$\alpha_0(w_j) = \alpha_0(u_r) = \alpha_0(v_i^{(r)}) = \alpha_0(d_i^{(r)}) = 0, \qquad \alpha_0(a_i^{(r)}) = \alpha_0(b_i^{(r)}) = 1$$
for all $j \in \{0, 1, 2, 3\}$, $r \in \{1, 2\}$, $i \in \{1, 2, 3\}$. For any clause $C$ over $\mathrm{var}(G_+)$, partition $C$ into its **$\alpha_0$-true literals** $\mathrm{T}(C) := \{\ell \in C : \alpha_0(\ell) = 1\}$ and its **$\alpha_0$-false literals** $\mathrm{F}(C) := \{\ell \in C : \alpha_0(\ell) = 0\}$. Notice that in **every** resolution step $C = C_1 \diamond_x C_2$, the pivot variable $x$ appears once $\alpha_0$-false (say in $\mathrm{F}(C_1)$) and once $\alpha_0$-true (in $\mathrm{T}(C_2)$), giving
$$\mathrm{T}(C) = \mathrm{T}(C_1) \cup \bigl(\mathrm{T}(C_2) \setminus \{\bar{\ell}\}\bigr), \qquad \mathrm{F}(C) = \bigl(\mathrm{F}(C_1) \setminus \{\ell\}\bigr) \cup \mathrm{F}(C_2),$$
where $\ell \in \mathrm{F}(C_1)$ and $\bar{\ell} \in \mathrm{T}(C_2)$.

For each $r \in \{1, 2\}$ and $i \in \{1, 2, 3\}$, define the four **chain-unfoldings** $U_k(i, r)$ ($k \in \{0, 1, 2, 3\}$) and the **slot options** $S_m(i, r)$ ($m \in \{-1, 0, 1, 2\}$) — all consisting exclusively of $\alpha_0$-false literals:
$$U_0(i, r) := \{d_i^{(r)}\}, \quad U_1(i, r) := \{\bar{b}_i^{(r)}, w_3\}, \quad U_2(i, r) := \{\bar{a}_i^{(r)}, w_2, w_3\}, \quad U_3(i, r) := W_+ = \{w_0, w_1, w_2, w_3\},$$
$$S_{-1}(i, r) := \{v_i^{(r)}\}, \qquad S_m(i, r) := U_m(i, r) \quad (m \in \{0, 1, 2\}).$$
Note that for $m \in \{-1, 0, 1, 2\}$, $S_m(i, r)$ contains **exactly one** private literal of index $i$ in block $r$ (from $L_i^{(r)} := \{v_i^{(r)}, d_i^{(r)}, \bar{b}_i^{(r)}, \bar{a}_i^{(r)}\}$), plus $\emptyset$ ($m \in \{-1, 0\}$), $\{w_3\}$ ($m = 1$), or $\{w_2, w_3\}$ ($m = 2$).

Now define six clause families (taking only clauses of length $\le 6$ in each; write $o := 3 - r$ for the opposite block):

- **$\mathcal{F}_{\mathrm{Chain}}$ ($36$ clauses; $|\mathrm{T}(C)| = 1$):** For each $r \in \{1, 2\}$ and $i \in \{1, 2, 3\}$, the $6$ chain clauses
  $$\{a_i^{(r)}, w_0, w_1\},\quad \{b_i^{(r)}, \bar{a}_i^{(r)}, w_2\},\quad \{b_i^{(r)}, w_0, w_1, w_2\},$$
  $$\{\bar{d}_i^{(r)}, \bar{b}_i^{(r)}, w_3\},\quad \{\bar{d}_i^{(r)}, \bar{a}_i^{(r)}, w_2, w_3\},\quad \{\bar{d}_i^{(r)}\} \cup W_+.$$
- **$\mathcal{F}_{\mathrm{I}}$ ($128$ clauses; $\mathrm{T}(C) = \emptyset$):** For each $r \in \{1, 2\}$, the source axiom $\{v_1^{(r)}, v_2^{(r)}, v_3^{(r)}\}$ ($1$ clause) plus all clauses of length $\le 6$ of the form
  $$\{u_r\} \cup S_{m_1}(1, r) \cup S_{m_2}(2, r) \cup S_{m_3}(3, r), \qquad (m_1, m_2, m_3) \in \{-1, 0, 1, 2\}^3 \setminus \{(-1, -1, -1)\}$$
  ($63$ clauses per block: $2^3 - 1 = 7$ with $C_W = \emptyset$, $3^3 - 2^3 = 19$ with $C_W = \{w_3\}$, and $4^3 - 3^3 = 37$ with $C_W = \{w_2, w_3\}$, since adding $w_2, w_3$ gives length $1 + 3 + 2 = 6$).
- **$\mathcal{F}_{\mathrm{IIa}}$ ($24$ clauses; $\mathrm{T}(C) = \{\bar{v}_i^{(r)}\}$):** For each $r \in \{1, 2\}$, $i \in \{1, 2, 3\}$, and $k \in \{0, 1, 2, 3\}$,
  $$\{\bar{v}_i^{(r)}, u_r\} \cup U_k(i, r) \qquad (\text{lengths } 3, 4, 5, 6).$$
- **$\mathcal{F}_{\mathrm{IIb}}$ ($42$ clauses; $\mathrm{T}(C) = \{\bar{v}_i^{(r)}\}$):** For each $r \in \{1, 2\}$, $i \in \{1, 2, 3\}$, and $(m_1, m_2, m_3) \in \{-1, 0\}^3 \setminus \{(-1, -1, -1)\}$,
  $$\{\bar{v}_i^{(r)}, d_i^{(r)}, w_0\} \cup S_{m_1}(1, o) \cup S_{m_2}(2, o) \cup S_{m_3}(3, o) \qquad (\text{all length } 6;\; 2 \cdot 3 \cdot 7 = 42).$$
- **$\mathcal{F}_{\mathrm{III}}$ ($52$ clauses; $\mathrm{T}(C) = \{\bar{u}_r\}$):** For each $r \in \{1, 2\}$ and $(m_1, m_2, m_3) \in \{-1, 0, 1\}^3 \setminus \{(-1, -1, -1)\}$,
  $$\{\bar{u}_r, w_0\} \cup S_{m_1}(1, o) \cup S_{m_2}(2, o) \cup S_{m_3}(3, o) \qquad (\text{lengths } 5 \text{ or } 6;\; 2 \cdot (27 - 1) = 52).$$
- **$\mathcal{F}_{\mathrm{IV}}$ ($70$ clauses; $|\mathrm{T}(C)| = 2$):**
  1. $\{\bar{u}_1, \bar{u}_2, w_0\}$ ($1$ clause);
  2. $\{\bar{u}_r, \bar{v}_i^{(o)}, w_0\} \cup U_k(i, o)$ for $r \in \{1, 2\}$, $i \in \{1, 2, 3\}$, $k \in \{0, 1, 2, 3\}$ (lengths $4, 5, 6, 6$; $2 \cdot 3 \cdot 4 = 24$ clauses);
  3. all clauses of length $\le 6$ of the form $\{\bar{v}_i^{(1)}, \bar{v}_j^{(2)}, w_0\} \cup U_{k_1}(i, 1) \cup U_{k_2}(j, 2)$ for $i, j \in \{1, 2, 3\}$, $k_1, k_2 \in \{0, 1, 2, 3\}$. Counting lengths: $k_1, k_2 \in \{0, 1\}$ gives length $\le 2 + 1 + 2 + 1 = 6$ ($4$ choices per $(i, j)$); $k_1 = k_2 = 3$ gives $\{\bar{v}_i^{(1)}, \bar{v}_j^{(2)}\} \cup W_+$ of length $6$ ($1$ choice per $(i, j)$); every other pair has length $\ge 7$ (if $\max(k_1, k_2) = 2$, $w_0, w_2, w_3$ plus $2$ negated $v$'s plus $2$ private literals gives $\ge 7$; if one is $3$ and the other is $\le 2$, $W_+$ plus $2$ negated $v$'s plus $\ge 1$ private literal gives $\ge 7$). Thus $9 \cdot 5 = 45$ clauses, and $1 + 24 + 45 = 70$.

Set $\mathcal{F}_{\mathrm{all}} := \mathcal{F}_{\mathrm{Chain}} \cup \mathcal{F}_{\mathrm{I}} \cup \mathcal{F}_{\mathrm{IIa}} \cup \mathcal{F}_{\mathrm{IIb}} \cup \mathcal{F}_{\mathrm{III}} \cup \mathcal{F}_{\mathrm{IV}}$ ($36 + 128 + 24 + 42 + 52 + 70 = 352$ pairwise distinct clauses).

### Lemma 1 (Exact Classification of $\mathcal{K}_6(G_+)$)
$\mathcal{K}_6(G_+) = \mathcal{F}_{\mathrm{all}}$.

#### Proof
**Step 1 (Axioms and Antichain).** All $27$ axioms of $G_+$ belong to $\mathcal{F}_{\mathrm{all}}$: $18$ in $\mathcal{F}_{\mathrm{Chain}}$, $2$ in $\mathcal{F}_{\mathrm{I}}$, $6$ in $\mathcal{F}_{\mathrm{IIa}}$ ($k = 0$), and $1$ in $\mathcal{F}_{\mathrm{IV}}$ ($\{\bar{u}_1, \bar{u}_2, w_0\}$). To verify $\mathcal{F}_{\mathrm{all}}$ is a subsumption-antichain, note first that $C_1 \subseteq C_2$ requires $\mathrm{T}(C_1) \subseteq \mathrm{T}(C_2)$.
- If $\mathrm{T}(C_1) = \mathrm{T}(C_2)$: within $\mathcal{F}_{\mathrm{Chain}}$, clauses with the same $\mathrm{T}$-literal differ in private literals or replace $\bar{a}_i, \bar{b}_i$ by $\{w_0, w_1\}$; within $\mathcal{F}_{\mathrm{I}}$ (same $r$), $\{v_1^{(r)}, v_2^{(r)}, v_3^{(r)}\}$ does not contain $u_r$ and no other clause in $\mathcal{F}_{\mathrm{I}}$ has $(m_1, m_2, m_3) = (-1, -1, -1)$, while any two distinct $(m_1, m_2, m_3)$ differ in some slot $L_i^{(r)}$; the same slot-disjointness rules out inclusion within $\mathcal{F}_{\mathrm{IIa}}, \mathcal{F}_{\mathrm{IIb}}, \mathcal{F}_{\mathrm{III}}, \mathcal{F}_{\mathrm{IV}}$, and between $\mathcal{F}_{\mathrm{IIa}}$ and $\mathcal{F}_{\mathrm{IIb}}$ (since $u_r \in C$ for $\mathcal{F}_{\mathrm{IIa}}$ while $u_r \notin C$ and $w_0$ + block-$o$ literals appear for $\mathcal{F}_{\mathrm{IIb}}$).
- If $\mathrm{T}(C_1) \subsetneq \mathrm{T}(C_2)$: $\mathrm{T}(C_1)$ must be empty (hence $C_1 \in \mathcal{F}_{\mathrm{I}}$) or singleton (hence $C_1 \in \mathcal{F}_{\mathrm{IIa}} \cup \mathcal{F}_{\mathrm{IIb}} \cup \mathcal{F}_{\mathrm{III}}$, since no $\mathcal{F}_{\mathrm{Chain}}$ $\mathrm{T}$-literal appears in any other family's $\mathrm{T}$). If $C_1 \in \mathcal{F}_{\mathrm{I}}$, either $C_1 = \{v_1^{(r)}, v_2^{(r)}, v_3^{(r)}\}$ (which is explicitly excluded from $\mathcal{F}_{\mathrm{IIb}}$ and $\mathcal{F}_{\mathrm{III}}$ since $(-1,-1,-1)$ is omitted, and never appears in $\mathcal{F}_{\mathrm{IIa}}, \mathcal{F}_{\mathrm{IV}}$) or $u_r \in C_1$ (whereas $u_r$ never appears in $\mathrm{F}(C_2)$ for $C_2 \in \mathcal{F}_{\mathrm{IIb}} \cup \mathcal{F}_{\mathrm{III}} \cup \mathcal{F}_{\mathrm{IV}}$, and $C_2 \in \mathcal{F}_{\mathrm{IIa}}$ has only one index $i$). If $C_1 \in \mathcal{F}_{\mathrm{IIa}} \cup \mathcal{F}_{\mathrm{IIb}} \cup \mathcal{F}_{\mathrm{III}}$ and $C_2 \in \mathcal{F}_{\mathrm{IV}}$, then $C_1 \in \mathcal{F}_{\mathrm{IIa}}$ contains $u_r \notin C_2$, while $C_1 \in \mathcal{F}_{\mathrm{IIb}} \cup \mathcal{F}_{\mathrm{III}}$ contains $3$ private literals from block $o$, whereas $C_2 \in \mathcal{F}_{\mathrm{IV}}$ contains at most $1$ positive private literal from block $o$. Thus $\mathcal{F}_{\mathrm{all}}$ is an antichain.

**Step 2 ($\mathcal{F}_{\mathrm{all}} \subseteq \mathcal{R}_6(G_+)$).** Every clause in $\mathcal{F}_{\mathrm{all}}$ is derived from $G_+$ in symmetric width $\le 6$ in six direct stages:
1. $\mathcal{F}_{\mathrm{Chain}}$: resolve $\{b_i^{(r)}, \bar{a}_i^{(r)}, w_2\}$ with $\{a_i^{(r)}, w_0, w_1\}$ (width $4$); resolve $\{\bar{d}_i^{(r)}, \bar{b}_i^{(r)}, w_3\}$ with the two $b_i^{(r)}$-clauses (widths $4, 5$).
2. $\mathcal{F}_{\mathrm{IIa}}$: resolve axiom $\{\bar{v}_i^{(r)}, u_r, d_i^{(r)}\}$ (size $3$) with the three $\bar{d}_i^{(r)}$-clauses of $\mathcal{F}_{\mathrm{Chain}}$ (widths $4, 5, 6$).
3. $\mathcal{F}_{\mathrm{I}}$: starting from $\{v_1^{(r)}, v_2^{(r)}, v_3^{(r)}\}$, resolve each $v_i^{(r)}$ with $m_i \ge 0$ against $\{\bar{v}_i^{(r)}, u_r, d_i^{(r)}\}$ (width $4$), then advance each $d_i^{(r)}$ step by step via $\{\bar{d}_i^{(r)}, \bar{b}_i^{(r)}, w_3\}$ and $\{b_i^{(r)}, \bar{a}_i^{(r)}, w_2\}$ (sizes never exceed $6$).
4. $\mathcal{F}_{\mathrm{IV}}$: start from $\{\bar{u}_1, \bar{u}_2, w_0\}$ (size $3$). Resolving on $u_o$ with $\{\bar{v}_i^{(o)}, u_o\} \cup U_k(i, o) \in \mathcal{F}_{\mathrm{IIa}}$ yields all $24$ clauses $\{\bar{u}_r, \bar{v}_i^{(o)}, w_0\} \cup U_k(i, o)$ (width $\le 6$). Resolving those ($k = 0$, size $4$) on $u_r$ with $\{\bar{v}_j^{(r)}, u_r, d_j^{(r)}\}$ yields $\{\bar{v}_i^{(1)}, \bar{v}_j^{(2)}, d_i^{(1)}, d_j^{(2)}, w_0\}$ (size $5$), and unfolding $d_i^{(1)}, d_j^{(2)}$ via $\{\bar{d}, \bar{b}, w_3\}$ yields all $k_1, k_2 \in \{0, 1\}$ clauses (size $\le 6$). Finally, resolving $\{\bar{u}_1, \bar{v}_j^{(2)}\} \cup W_+$ (size $6$) on $u_1$ with $\{\bar{v}_i^{(1)}, u_1\} \cup W_+ \in \mathcal{F}_{\mathrm{IIa}}$ (size $6$) yields $\{\bar{v}_i^{(1)}, \bar{v}_j^{(2)}\} \cup W_+$ (size $6$).
5. $\mathcal{F}_{\mathrm{III}}$: resolve any clause in $\mathcal{F}_{\mathrm{I}}$ with $m_1, m_2, m_3 \in \{-1, 0, 1\}$ (length $4$ or $5$, containing $u_r$) against $\{\bar{u}_1, \bar{u}_2, w_0\}$ on $u_r$ (length $5$ or $6$).
6. $\mathcal{F}_{\mathrm{IIb}}$: resolve any clause in $\mathcal{F}_{\mathrm{III}}$ with $m_1, m_2, m_3 \in \{-1, 0\}$ (length $5$, containing $\bar{u}_r$) against $\{\bar{v}_i^{(r)}, u_r, d_i^{(r)}\}$ on $u_r$ (length $6$).

**Step 3 (Width-$6$ Resolution Closure of $\mathcal{F}_{\mathrm{all}}$ up to Subsumption).** Let $C_1, C_2 \in \mathcal{F}_{\mathrm{all}}$ be resolvable on a variable $x$ with $\ell \in \mathrm{F}(C_1)$ and $\bar{\ell} \in \mathrm{T}(C_2)$, and suppose $C := C_1 \diamond_x C_2$ has $|C| \le 6$. We check all possible pivot variables $x$:

- **$x \in W$:** Impossible, as no clause in $\mathcal{F}_{\mathrm{all}}$ has any negative $W$-literal ($\mathrm{T}(C_2) \cap \overline{W_+} = \emptyset$).
- **$x \in \{a_i^{(r)}, b_i^{(r)}, d_i^{(r)}\}$:** The only clauses in $\mathcal{F}_{\mathrm{all}}$ with $\bar{\ell} \in \mathrm{T}(C_2)$ belong to $\mathcal{F}_{\mathrm{Chain}}$ for the same $(i, r)$, whose effect on $C_1$ is to advance one unfolding $U_k(i, r) \mapsto U_{k'}(i, r)$ ($k' > k$):
  - $C_1 \in \mathcal{F}_{\mathrm{Chain}}$: stays in $\mathcal{F}_{\mathrm{Chain}}$ (sizes $\le 5$).
  - $C_1 \in \mathcal{F}_{\mathrm{I}}$: $C_1 \setminus \{\ell\}$ contains $u_r$ and two private literals from $L_{j}^{(r)}$ ($j \neq i$), all disjoint from $W_+$. Advancing to $U_3 = W_+$ would give $|C| \ge 1 + 2 + 4 = 7 > 6$. Thus $k' \in \{1, 2\}$, keeping $C \in \mathcal{F}_{\mathrm{I}}$ (since $|C| \le 6$).
  - $C_1 \in \mathcal{F}_{\mathrm{IIa}}$: stays in $\mathcal{F}_{\mathrm{IIa}}$ (max size $6$).
  - $C_1 \in \mathcal{F}_{\mathrm{IIb}}$: $C_1$ has length $6$ with $\bar{v}_i^{(r)}, w_0$, three block-$o$ literals, and $d_i^{(r)}$. Advancing $d_i^{(r)}$ or any block-$o$ literal $d_j^{(o)}$ adds $w_3$ (or $W_+$), giving $|C| \ge 7 > 6$ (impossible).
  - $C_1 \in \mathcal{F}_{\mathrm{III}}$: $C_1 \setminus \{\ell\}$ has $\bar{u}_r, w_0$ and two other block-$o$ private literals ($4$ literals disjoint from $\{w_1, w_2, w_3\}$). Advancing to $U_2$ adds $\bar{a}, w_2, w_3$ ($|C| \ge 4 + 3 = 7$); advancing to $U_3 = W_+$ adds $w_1, w_2, w_3$ ($|C| \ge 4 + 3 = 7$). Thus $k' = 1$, keeping $C \in \mathcal{F}_{\mathrm{III}}$.
  - $C_1 \in \mathcal{F}_{\mathrm{IV}}$: by definition of $\mathcal{F}_{\mathrm{IV}}$ (which includes all length-$\le 6$ unfoldings), $C \in \mathcal{F}_{\mathrm{IV}}$.
- **$x = u_r$:** Here $u_r \in \mathrm{F}(C_1)$ forces $C_1 \in \mathcal{F}_{\mathrm{I}} \cup \mathcal{F}_{\mathrm{IIa}}$, and $\bar{u}_r \in \mathrm{T}(C_2)$ forces $C_2 \in \mathcal{F}_{\mathrm{III}} \cup \mathcal{F}_{\mathrm{IV}}$:
  - *$\mathcal{F}_{\mathrm{I}} \diamond_{u_r} \mathcal{F}_{\mathrm{III}}$:* $C_1 \setminus \{u_r\}$ has $\ge 3$ literals in block $r$, while $C_2 \setminus \{\bar{u}_r\}$ has $w_0$ and $\ge 3$ literals in block $o$ (all disjoint from block $r$), so $|C| \ge 3 + 4 = 7 > 6$ (impossible).
  - *$\mathcal{F}_{\mathrm{I}} \diamond_{u_r} \mathcal{F}_{\mathrm{IV}}$:*
    - If $C_2 = \{\bar{u}_1, \bar{u}_2, w_0\}$: $C$ has $\bar{u}_o, w_0$ and $3$ block-$r$ slots ($5$ literals plus $C_1 \cap \{w_2, w_3\}$). Length $\le 6$ forbids $w_2 \in C_1$, so $C \in \mathcal{F}_{\mathrm{III}}$.
    - If $C_2 = \{\bar{u}_r, \bar{v}_j^{(o)}, w_0\} \cup U_k(j, o)$: $C_1 \setminus \{u_r\}$ has $3$ block-$r$ literals, while $C_2 \setminus \{\bar{u}_r\}$ has $\bar{v}_j^{(o)}, w_0$ plus $U_k(j, o)$. For $k = 0$ and $C_1 \cap \{w_2, w_3\} = \emptyset$, $C \in \mathcal{F}_{\mathrm{IIb}}$ (length $6$). If $k \ge 1$ or $w_3 \in C_1$: either $k \in \{1, 2\}$ (giving $\bar{v}_j^{(o)}, w_0, w_3$, $1$ lit in block $o$, and $3$ lits in block $r$: $|C| \ge 7$), or $k = 3$ (giving $\bar{v}_j^{(o)}$, $W_+$, and $3$ lits in block $r$: $|C| \ge 8$), or $k = 0$ and $w_3 \in C_1$ (giving $\bar{v}_j^{(o)}, d_j^{(o)}, w_0, w_3$ and $3$ lits in block $r$: $|C| \ge 7$). All impossible.
  - *$\mathcal{F}_{\mathrm{IIa}} \diamond_{u_r} \mathcal{F}_{\mathrm{III}}$:* $C_1 \setminus \{u_r\} = \{\bar{v}_i^{(r)}\} \cup U_k(i, r)$ and $C_2 \setminus \{\bar{u}_r\}$ has $w_0$ plus $3$ block-$o$ literals (plus $w_3$ if present). If $k = 0$ and $w_3 \notin C_2$, $C \in \mathcal{F}_{\mathrm{IIb}}$ (length $6$). If $k \in \{1, 2\}$ or $w_3 \in C_2$, $|C| \ge 1 (\bar{v}_i^{(r)}) + 1 (w_0) + 1 (w_3) + 1 (\text{lit in block } r) + 3 (\text{lits in block } o) = 7$; if $k = 3$, $|C| \ge 1 (\bar{v}_i^{(r)}) + 4 (W_+) + 3 (\text{lits in block } o) = 8$. Impossible.
  - *$\mathcal{F}_{\mathrm{IIa}} \diamond_{u_r} \mathcal{F}_{\mathrm{IV}}$:* Replaces $\bar{u}_r$ in $\mathrm{T}(C_2)$ by $\bar{v}_i^{(r)}$ and appends $U_k(i, r)$; since $|C| \le 6$, $C \in \mathcal{F}_{\mathrm{IV}}$.
- **$x = v_i^{(r)}$:** Here $v_i^{(r)} \in \mathrm{F}(C_1)$ forces $C_1 \in \mathcal{F}_{\mathrm{I}} \cup \mathcal{F}_{\mathrm{IIb}} \cup \mathcal{F}_{\mathrm{III}}$ (with block $r$ covered in $\mathrm{F}(C_1)$), and $\bar{v}_i^{(r)} \in \mathrm{T}(C_2)$ forces $C_2 \in \mathcal{F}_{\mathrm{IIa}} \cup \mathcal{F}_{\mathrm{IIb}} \cup \mathcal{F}_{\mathrm{IV}}$:
  - *$\mathcal{F}_{\mathrm{I}} \diamond_{v_i^{(r)}} \mathcal{F}_{\mathrm{IIa}}$:* $C_1 \setminus \{v_i^{(r)}\}$ has $2$ other block-$r$ literals; $C_2 \setminus \{\bar{v}_i^{(r)}\} = \{u_r\} \cup U_k(i, r)$. For $k = 3$, $|C| \ge 2 + 1 + 4 = 7$; for $k \in \{0, 1, 2\}$, $|C| \le 6$ puts $C \in \mathcal{F}_{\mathrm{I}}$.
  - *$\mathcal{F}_{\mathrm{I}} \diamond_{v_i^{(r)}} \mathcal{F}_{\mathrm{IIb}}$:* $C_2 \setminus \{\bar{v}_i^{(r)}\}$ has $d_i^{(r)}, w_0$ and $3$ block-$o$ literals ($5$ literals disjoint from the $2$ remaining block-$r$ literals of $C_1$), so $|C| \ge 2 + 5 = 7$ (impossible).
  - *$\mathcal{F}_{\mathrm{I}} \diamond_{v_i^{(r)}} \mathcal{F}_{\mathrm{IV}}$:*
    - If $C_2 = \{\bar{v}_i^{(r)}, \bar{u}_o, w_0\} \cup U_k(i, r)$: when $C_1 = \{v_1^{(r)}, v_2^{(r)}, v_3^{(r)}\}$, $|C| \le 6$ forces $k \in \{0, 1\}$ (since $k = 2 \Rightarrow |C| = 2 + 1 + 1 + 3 = 7$ and $k = 3 \Rightarrow |C| = 2 + 1 + 4 = 7$), giving $C \in \mathcal{F}_{\mathrm{III}}$. When $u_r \in C_1$, $|C| \le 6$ forces $k = 0$ and $C_1 \cap \{w_2, w_3\} = \emptyset$ (otherwise $|C| \ge 7$), yielding $C = \{u_r, \bar{u}_o, w_0, d_i^{(r)}\} \cup S_{m_j}(j, r) \cup S_{m_{j'}}(j', r)$ with $m_j, m_{j'} \in \{-1, 0\}$, which is **subsumed** by $\{\bar{u}_o, w_0, d_i^{(r)}\} \cup S_{m_j}(j, r) \cup S_{m_{j'}}(j', r) \in \mathcal{F}_{\mathrm{III}}$ (and by $\{u_r, d_i^{(r)}\} \cup S_{m_j} \cup S_{m_{j'}} \in \mathcal{F}_{\mathrm{I}}$)!
    - If $C_2 = \{\bar{v}_i^{(r)}, \bar{v}_j^{(o)}, w_0\} \cup U_{k_1}(i, r) \cup U_{k_2}(j, o)$: when $C_1 = \{v_1^{(r)}, v_2^{(r)}, v_3^{(r)}\}$ and $k_1 = k_2 = 0$, $C = \{\bar{v}_j^{(o)}, d_j^{(o)}, w_0, d_i^{(r)}, v_{i'}^{(r)}, v_{i''}^{(r)}\} \in \mathcal{F}_{\mathrm{IIb}}$. In all other cases ($u_r \in C_1$, or $\max(k_1, k_2) \ge 1$), $|C| \ge 7$ (impossible).
  - *$\mathcal{F}_{\mathrm{IIb}} \diamond_{v_i^{(r)}} (\mathcal{F}_{\mathrm{IIa}} \cup \mathcal{F}_{\mathrm{IIb}} \cup \mathcal{F}_{\mathrm{IV}})$:* Here $C_1 \setminus \{v_i^{(r)}\}$ already has $5$ literals: $\bar{v}_j^{(o)}, d_j^{(o)}, w_0$, and $2$ other block-$r$ literals. Against $\mathcal{F}_{\mathrm{IIa}}$, we add $u_r$ and $\ge 1$ lit from $U_k(i, r)$ ($|C| \ge 7$). Against $\mathcal{F}_{\mathrm{IIb}}$, if $v_j^{(o)} \in C_2$ then $C_1$ and $C_2$ clash on two variables ($v_i^{(r)}$ and $v_j^{(o)}$) and are not resolvable; otherwise $C_2$ contains $d_i^{(r)}$ plus two block-$o$ literals for indices $k \neq j$, all absent from $C_1$, giving $|C| = 5 + 3 = 8 > 6$. Against $\mathcal{F}_{\mathrm{IV}}$: if $\bar{u}_o \in C_2$ or $\bar{v}_{j'}^{(o)} \in C_2$ ($j' \neq j$), we add $\ge 2$ new literals ($|C| \ge 7$); if $\bar{v}_j^{(o)} \in C_2$, then $|C| \le 6$ forces $k_1 = k_2 = 0$ (any $k_1 \ge 1$ or $k_2 \ge 1$ adds either $w_3$ plus a block-$r$ literal or $w_1, w_2, w_3$, giving $|C| \ge 7$), simply replacing $v_i^{(r)}$ by $d_i^{(r)}$ and keeping $C \in \mathcal{F}_{\mathrm{IIb}}$.
  - *$\mathcal{F}_{\mathrm{III}} \diamond_{v_i^{(r)}} (\mathcal{F}_{\mathrm{IIa}} \cup \mathcal{F}_{\mathrm{IIb}} \cup \mathcal{F}_{\mathrm{IV}})$:* Here $C_1 \setminus \{v_i^{(r)}\}$ has $\bar{u}_o, w_0$, two other block-$r$ literals, and optionally $w_3$ ($4$ or $5$ literals). Against $\mathcal{F}_{\mathrm{IIa}}$: if $k = 0$ and $w_3 \notin C_1$, $C = \{\bar{u}_o, u_r, w_0, d_i^{(r)}\} \cup S_{m_{i'}} \cup S_{m_{i''}}$ (length $6$), which is **subsumed** by $\{\bar{u}_o, w_0, d_i^{(r)}\} \cup S_{m_{i'}} \cup S_{m_{i''}} \in \mathcal{F}_{\mathrm{III}}$; otherwise $|C| \ge 7$. Against $\mathcal{F}_{\mathrm{IIb}}$: adds $d_i^{(r)}$ and $3$ block-$o$ literals ($|C| \ge 4 + 4 = 8$). Against $\mathcal{F}_{\mathrm{IV}}$: if $\bar{u}_o \in C_2$, replaces $v_i^{(r)}$ by $U_k(i, r)$, where $|C| \le 6$ forces $k \in \{0, 1\}$ and $C \in \mathcal{F}_{\mathrm{III}}$; if $\bar{v}_j^{(o)} \in C_2$, adds $\bar{v}_j^{(o)}$ plus $U_{k_1}(i, r)$ and $U_{k_2}(j, o)$ ($\ge 3$ new literals, $|C| \ge 7$).

This exhausts all pairs; hence $\mathcal{K}_6(G_+) = \mathcal{F}_{\mathrm{all}}$. $\square$

### Immediate Corollaries of Lemma 1

For any clause $C \in \mathcal{K}_6(G_+)$, write $C_W := C \cap (W \cup \overline{W})$ and $C_P := C \setminus C_W$. Reading directly off $\mathcal{F}_{\mathrm{all}}$:

- **(C1) Monotonicity and $w_1 \Rightarrow w_0$:** Every $C \in \mathcal{K}_6(G_+)$ has $C_W \subseteq W_+$ (only positive $W$-literals), and $w_1 \in C_W \implies w_0 \in C_W$. Consequently (**Dominance (C1')**): for any $\tau_W = (t_0, t_1, t_2, t_3)$ and $\tau'_W = (t'_0, t'_1, t'_2, t'_3)$ in $\{0, 1\}^4$, if
  $$t'_0 \ge t_0, \qquad t'_2 \ge t_2, \qquad t'_3 \ge t_3, \qquad \text{and} \qquad (t'_0 = 1 \text{ or } t'_1 \ge t_1),$$
  then every clause in $\mathcal{K}_6(G_+)$ satisfied by $\tau_W$ is also satisfied by $\tau'_W$; hence for any $\varphi_P$ on $P_+$,
  $$\bot \notin (\tau_W \cup \varphi_P) * \mathcal{K}_6(G_+) \implies \bot \notin (\tau'_W \cup \varphi_P) * \mathcal{K}_6(G_+).$$
- **(C2) Non-Triviality:** Every $C \in \mathcal{K}_6(G_+)$ satisfies $|C_P| \ge 1$ (specifically $|C_P| \ge 1$ in $\mathcal{F}_{\mathrm{Chain}}$, $\ge 3$ in $\mathcal{F}_{\mathrm{I}}$, $\ge 2$ in $\mathcal{F}_{\mathrm{IIa}}$ and $\mathcal{F}_{\mathrm{IV}}$, $5$ in $\mathcal{F}_{\mathrm{IIb}}$, $4$ in $\mathcal{F}_{\mathrm{III}}$). In particular, $\bot \notin \mathcal{K}_6(G_+)$ and $W_+ \notin \mathcal{K}_6(G_+)$.
- **(C3) Exact Classification of $|C_P| \le 2$ Clauses in $\mathcal{K}_6(G_+)$ ($58$ clauses total):**
  - *All $18$ clauses with $|C_P| = 1$* lie in $\mathcal{F}_{\mathrm{Chain}}$:
    $$\{w_0, w_1, a_i^{(r)}\}, \qquad \{w_0, w_1, w_2, b_i^{(r)}\}, \qquad \{w_0, w_1, w_2, w_3, \bar{d}_i^{(r)}\} \qquad (r \in \{1, 2\},\; i \in \{1, 2, 3\}).$$
    Every $|C_P| = 1$ clause contains **both** $w_0$ and $w_1$. Thus, for any gadget $G_\sigma$, any $1$-pebble assignment $\varphi_\sigma$ on $P_\sigma$ forbids (in $\mathcal{K}_6(G_\sigma)$) **only** a subset of $\{\tau_W \in \{0, 1\}^4 : \tau_W(w_0^\sigma) = \tau_W(w_1^\sigma) = 0\}$ — specifically, either $\emptyset$, the single point $\{\tau_W(w_j^\sigma) = 0\;\forall j\}$ (if $\varphi_\sigma = \{d_i^{(r)} \mapsto 1\}$), the $2$-point set $\{\tau_W(w_0^\sigma) = \tau_W(w_1^\sigma) = \tau_W(w_2^\sigma) = 0\}$ (if $\varphi_\sigma = \{b_i^{(r)} \mapsto 0\}$), or the $4$-point set $\{\tau_W(w_0^\sigma) = \tau_W(w_1^\sigma) = 0\}$ (if $\varphi_\sigma = \{a_i^{(r)} \mapsto 0\}$). In particular, a $1$-pebble assignment on $P_\sigma$ forbids **at most one** pair of values for $(w_0, w_1) \in \{0, 1\}^2$.
  - *All $40$ clauses with $|C_P| = 2$* are:
    1. $C_W = \{w_0\}$ ($1$ clause): $\{\bar{u}_1, \bar{u}_2, w_0\}$ ($\mathcal{F}_{\mathrm{IV}}$);
    2. $C_W = \{w_2\}$ ($6$ clauses): $\{w_2, \bar{a}_i^{(r)}, b_i^{(r)}\}$ ($\mathcal{F}_{\mathrm{Chain}}$);
    3. $C_W = \{w_3\}$ ($6$ clauses): $\{w_3, \bar{b}_i^{(r)}, \bar{d}_i^{(r)}\}$ ($\mathcal{F}_{\mathrm{Chain}}$);
    4. $C_W = \{w_2, w_3\}$ ($6$ clauses): $\{w_2, w_3, \bar{a}_i^{(r)}, \bar{d}_i^{(r)}\}$ ($\mathcal{F}_{\mathrm{Chain}}$);
    5. $C_W = W_+$ ($21$ clauses): $\{\bar{v}_i^{(r)}, u_r\} \cup W_+$ ($6$, $\mathcal{F}_{\mathrm{IIa}}$), $\{\bar{u}_r, \bar{v}_i^{(o)}\} \cup W_+$ ($6$, $\mathcal{F}_{\mathrm{IV}}$), and $\{\bar{v}_i^{(1)}, \bar{v}_j^{(2)}\} \cup W_+$ ($9$, $\mathcal{F}_{\mathrm{IV}}$).

---

## 5. Constructive Local Satisfiability Under $\mathcal{K}_6(G_+)$

### Lemma 2 (Local Satisfiability Across All 15 Nonzero $\tau_W$)
Let $\tau_W = (t_0, t_1, t_2, t_3) \in \{0, 1\}^4$ and let $\varphi_P$ be a partial assignment on $P_+$ such that $\bot \notin (\tau_W \cup \varphi_P) * \mathcal{K}_6(G_+)$. Then $(\tau_W \cup \varphi_P) * G_+$ is **satisfiable** in each of the following four regimes (covering all $15$ nonzero vectors in $\{0, 1\}^4 \setminus \{(0, 0, 0, 0)\}$):
- **(L2a)** $t_0 = 1$ (for any $n(\varphi_P)$, in particular $n(\varphi_P) \le 6$);
- **(L2b)** $t_3 = 1$ and $n(\varphi_P) \le 5$;
- **(L2c)** $t_2 = 1$ (including both $(0, 0, 1, 0)$ and $(0, 1, 1, 0)$) and $n(\varphi_P) \le 4$;
- **(L2d)** $\tau_W = (0, 1, 0, 0)$ and $n(\varphi_P) \le 3$.

#### Proof
We directly construct a satisfying extension $\alpha$ of $\varphi_P$ for $\tau_W * G_+$ in each regime, showing that any obstruction falsifies an explicit clause of $\mathcal{K}_6(G_+)$.

**Proof of (L2a) ($t_0 = 1$).** Since $t_0 = 1$, the top clause $\{\bar{u}_1, \bar{u}_2, w_0\}$ and all $6$ clauses $\{w_0, w_1, a_i^{(r)}\}$ are already satisfied, so $\tau_W * G_+$ decomposes into two disjoint blocks $B_1[\tau_W]$ and $B_2[\tau_W]$. Fix $r \in \{1, 2\}$. For each $i \in \{1, 2, 3\}$, the remaining chain clauses for $(i, r)$ are at most $\{\bar{a}_i^{(r)}, b_i^{(r)}\}$ (if $t_2 = 0$) and $\{\bar{b}_i^{(r)}, \bar{d}_i^{(r)}\}$ (if $t_3 = 0$).
- Note that $\varphi_P$ cannot already falsify any of the three $\mathcal{F}_{\mathrm{Chain}}$ clauses $\{w_2, \bar{a}_i^{(r)}, b_i^{(r)}\}$, $\{w_3, \bar{b}_i^{(r)}, \bar{d}_i^{(r)}\}$, $\{w_2, w_3, \bar{a}_i^{(r)}, \bar{d}_i^{(r)}\}$ under $\tau_W$. Therefore:
  1. Setting $d_i^{(r)} = 0$ (when $\varphi_P(d_i^{(r)}) \neq 1$) always extends to satisfy chain $(i, r)$: assign any unfixed $a_i^{(r)} \mapsto 0$ and any unfixed $b_i^{(r)} \mapsto 1$.
  2. Setting $d_i^{(r)} = 1$ extends to satisfy chain $(i, r)$ — assigning unfixed $b_i^{(r)} \mapsto 0$ if $t_3 = 0$, unfixed $a_i^{(r)} \mapsto 0$ if $t_2 = t_3 = 0$, and (when $t_3 = 1$ and $t_2 = 0$) unfixed $a_i^{(r)} \mapsto 0$ and unfixed $b_i^{(r)} \mapsto 1$ — **unless** $(i, r)$ is *blocked* by $\varphi_P$, meaning $\varphi_P(d_i^{(r)}) = 0$ (blocker $U_0(i,r)$), or ($t_3 = 0$ and $\varphi_P(b_i^{(r)}) = 1$, blocker $U_1(i,r)$), or ($t_2 = t_3 = 0$ and $\varphi_P(a_i^{(r)}) = 1$, blocker $U_2(i,r)$). Notice that if $\varphi_P(d_i^{(r)}) = 1$, then $(i, r)$ cannot be blocked (otherwise $\tau_W \cup \varphi_P$ falsifies $\{w_3, \bar{b}_i^{(r)}, \bar{d}_i^{(r)}\}$ or $\{w_2, w_3, \bar{a}_i^{(r)}, \bar{d}_i^{(r)}\}$).
- To satisfy $B_r[\tau_W]$ extending $\varphi_P$:
  - If $\varphi_P(u_r) \neq 0$: set $u_r \mapsto 1$, satisfying all $\{\bar{v}_i^{(r)}, u_r, d_i^{(r)}\}$. Since $\varphi_P$ does not falsify $\{v_1^{(r)}, v_2^{(r)}, v_3^{(r)}\} \in \mathcal{K}_6(G_+)$, pick some $i^*$ with $\varphi_P(v_{i^*}^{(r)}) \neq 0$ and set $v_{i^*}^{(r)} \mapsto 1$, setting all remaining unfixed $v_j^{(r)} \mapsto 0$, all unfixed $d_j^{(r)} \mapsto 0$, and completing every chain $(j, r)$ as above (if $\varphi_P(d_j^{(r)}) = 1$, $(j, r)$ is unblocked).
  - If $\varphi_P(u_r) = 0$: for every $i$ with $\varphi_P(v_i^{(r)}) = 1$, $(i, r)$ cannot be blocked — otherwise $\tau_W \cup \varphi_P$ would falsify the $\mathcal{F}_{\mathrm{IIa}}$ clause $\{\bar{v}_i^{(r)}, u_r\} \cup U_k(i, r) \in \mathcal{K}_6(G_+)$ ($k \in \{0, 1, 2\}$). If some $i$ already has $\varphi_P(v_i^{(r)}) = 1$, set $d_i^{(r)} \mapsto 1$ for all such $i$, set all unfixed $v_j^{(r)}, d_j^{(r)} \mapsto 0$, and complete every chain. Otherwise, there must exist at least one $i^* \in \{1, 2, 3\}$ with $\varphi_P(v_{i^*}^{(r)}) \neq 0$ AND $(i^*, r)$ unblocked — for if every $i \in \{1, 2, 3\}$ either has $\varphi_P(v_i^{(r)}) = 0$ (blocker $S_{-1}(i,r) = \{v_i^{(r)}\}$) or is blocked (blocker $S_{k_i}(i, r) = U_{k_i}(i, r)$, $k_i \in \{0, 1, 2\}$), then $\tau_W \cup \varphi_P$ falsifies $\{v_1^{(r)}, v_2^{(r)}, v_3^{(r)}\}$ (if all $m_i = -1$) or the $\mathcal{F}_{\mathrm{I}}$ clause $\{u_r\} \cup S_{m_1}(1, r) \cup S_{m_2}(2, r) \cup S_{m_3}(3, r) \in \mathcal{K}_6(G_+)$ (length $\le 1 + 3 + 2 = 6$), contradiction! Setting $v_{i^*}^{(r)} \mapsto 1, d_{i^*}^{(r)} \mapsto 1$, unfixed $v_j^{(r)}, d_j^{(r)} \mapsto 0$, and completing every chain satisfies $B_r[\tau_W]$.

**Proof of (L2b) ($t_3 = 1$, $n(\varphi_P) \le 5$).** If $t_0 = 1$, (L2a) applies; assume $t_0 = 0$. Since $t_3 = 1$, all $6$ clauses $\{w_3, \bar{b}_i^{(r)}, \bar{d}_i^{(r)}\}$ are satisfied, disconnecting the $6$ two-variable components $\{a_i^{(r)}, b_i^{(r)}\}$ from the $(u, v, d)$-core $H[\tau_W]$:
- Each $\{a_i^{(r)}, b_i^{(r)}\}$ component has at most the two clauses $\{w_0, w_1, a_i^{(r)}\}$ (if $t_1 = 0$) and $\{w_2, \bar{a}_i^{(r)}, b_i^{(r)}\}$ (if $t_2 = 0$), whose resolution closure is contained in the three $\mathcal{F}_{\mathrm{Chain}}$ clauses $\{w_0, w_1, a_i^{(r)}\}, \{w_2, \bar{a}_i^{(r)}, b_i^{(r)}\}, \{w_0, w_1, w_2, b_i^{(r)}\} \in \mathcal{K}_6(G_+)$; hence every $\{a_i^{(r)}, b_i^{(r)}\}$ component is satisfiable extending $\varphi_P$.
- The core $H[\tau_W]$ consists of $\{\bar{u}_1, \bar{u}_2\}$ together with $\{v_1^{(r)}, v_2^{(r)}, v_3^{(r)}\}$ and $\{\bar{v}_i^{(r)}, u_r, d_i^{(r)}\}$ ($r \in \{1, 2\}, i \in \{1, 2, 3\}$). For each block $r \in \{1, 2\}$:
  - Setting $u_r = 1$ (whenever $\varphi_P(u_r) \neq 0$) always extends to satisfy block $r$ (since $\varphi_P$ does not falsify $\{v_1^{(r)}, v_2^{(r)}, v_3^{(r)}\} \in \mathcal{K}_6(G_+)$).
  - Setting $u_r = 0$ extends to satisfy block $r$ unless $\varphi_P$ triggers one of three *force-$u_r$* conditions:
    - **(R1):** $\varphi_P(u_r) = 1$ (uses $1$ pebble);
    - **(R2):** $\exists i$ with $\varphi_P(v_i^{(r)}) = 1$ and $\varphi_P(d_i^{(r)}) = 0$ (uses $2$ pebbles);
    - **(R3):** $\forall i \in \{1, 2, 3\}$, $\varphi_P(v_i^{(r)}) = 0$ or $\varphi_P(d_i^{(r)}) = 0$, with not all $v_i^{(r)} = 0$ (uses $\ge 3$ pebbles).
  - Crucial observation: if $\varphi_P(u_r) = 0$, then block $r$ **cannot** trigger (R1)–(R3) — (R1) contradicts $\varphi_P(u_r) = 0$, (R2) would falsify $\{\bar{v}_i^{(r)}, u_r, d_i^{(r)}\} \in \mathcal{F}_{\mathrm{IIa}}$, and (R3) would falsify $\{u_r\} \cup S_{m_1}(1, r) \cup S_{m_2}(2, r) \cup S_{m_3}(3, r) \in \mathcal{F}_{\mathrm{I}}$ ($m_i \in \{-1, 0\}$). Hence:
    - if $\varphi_P(u_1) = \varphi_P(u_2) = 0$, setting $(u_1, u_2) = (0, 0)$ satisfies $\{\bar{u}_1, \bar{u}_2\}$ and both blocks;
    - if $\varphi_P(u_1) = 0$ and $\varphi_P(u_2) \neq 0$, setting $(u_1, u_2) = (0, 1)$ works; symmetrically, if $\varphi_P(u_2) = 0$ and $\varphi_P(u_1) \neq 0$, setting $(u_1, u_2) = (1, 0)$ works;
    - if $\varphi_P(u_1) \neq 0$ and $\varphi_P(u_2) \neq 0$, then $(u_1, u_2) = (0, 1)$ works unless block $1$ triggers (R1)–(R3), and $(u_1, u_2) = (1, 0)$ works unless block $2$ triggers (R1)–(R3).
  - Thus $H[\tau_W]$ can fail to be satisfiable under $\varphi_P$ only if **both** block $1$ and block $2$ trigger one of (R1)–(R3). Since $B_1$ and $B_2$ are variable-disjoint and $n(\varphi_P) \le 5$, the pair **(R3)+(R3)** is impossible ($3 + 3 = 6 > 5$). Every other unordered pair falsifies a clause in $\mathcal{K}_6(G_+)$ (remember $t_0 = 0$):
    - **(R1)+(R1):** $\{\bar{u}_1, \bar{u}_2, w_0\} \in \mathcal{F}_{\mathrm{IV}}$;
    - **(R1)+(R2):** $\{\bar{u}_r, \bar{v}_j^{(o)}, d_j^{(o)}, w_0\} \in \mathcal{F}_{\mathrm{IV}}$;
    - **(R1)+(R3):** $\{\bar{u}_r, w_0\} \cup S_{m_1}(1, o) \cup S_{m_2}(2, o) \cup S_{m_3}(3, o) \in \mathcal{F}_{\mathrm{III}}$ ($m_i \in \{-1, 0\}$, length $5$);
    - **(R2)+(R2):** $\{\bar{v}_i^{(1)}, \bar{v}_j^{(2)}, d_i^{(1)}, d_j^{(2)}, w_0\} \in \mathcal{F}_{\mathrm{IV}}$;
    - **(R2)+(R3):** $\{\bar{v}_i^{(r)}, d_i^{(r)}, w_0\} \cup S_{m_1}(1, o) \cup S_{m_2}(2, o) \cup S_{m_3}(3, o) \in \mathcal{F}_{\mathrm{IIb}}$ ($m_j \in \{-1, 0\}$, length $6$).
  - Contradiction in every case; hence $H[\tau_W]$ (and $\tau_W * G_+$) is satisfiable extending $\varphi_P$.

**Proof of (L2c) ($t_2 = 1$, $n(\varphi_P) \le 4$).** If $t_0 = 1$ or $t_3 = 1$, (L2a) or (L2b) applies; assume $t_0 = t_3 = 0$, so $\tau_W \in \{(0, 0, 1, 0), (0, 1, 1, 0)\}$. Since $t_2 = 1$, all $6$ clauses $\{w_2, \bar{a}_i^{(r)}, b_i^{(r)}\}$ are satisfied, disconnecting the $6$ variables $a_i^{(r)}$ from the rest of the formula:
- If $t_1 = 1$, all $\{w_0, w_1, a_i^{(r)}\}$ are satisfied as well. If $t_1 = 0$, the remaining clauses involving $a_i^{(r)}$ are the $6$ unit clauses $\{a_i^{(r)}\}$; none can be falsified by $\varphi_P$ because $\{w_0, w_1, a_i^{(r)}\} \in \mathcal{F}_{\mathrm{Chain}} \subseteq \mathcal{K}_6(G_+)$, so assigning every unfixed $a_i^{(r)} \mapsto 1$ satisfies them independently.
- The remaining $(u, v, d, b)$-core of $\tau_W * G_+$ (identical for both $(0, 0, 1, 0)$ and $(0, 1, 1, 0)$) consists of $\{\bar{u}_1, \bar{u}_2\}$ plus, for each $r \in \{1, 2\}$, $\{v_1^{(r)}, v_2^{(r)}, v_3^{(r)}\}$, $\{\bar{v}_i^{(r)}, u_r, d_i^{(r)}\}$, and $\{\bar{b}_i^{(r)}, \bar{d}_i^{(r)}\}$.
- Since $\tau_W \cup \varphi_P$ does not falsify $\{w_3, \bar{b}_i^{(r)}, \bar{d}_i^{(r)}\} \in \mathcal{F}_{\mathrm{Chain}}$, we never have $\varphi_P(b_i^{(r)}) = \varphi_P(d_i^{(r)}) = 1$. Setting $d_i^{(r)} = 0$ always satisfies $\{\bar{b}_i^{(r)}, \bar{d}_i^{(r)}\}$, whereas setting $d_i^{(r)} = 1$ (with unfixed $b_i^{(r)} \mapsto 0$) is blocked iff $\varphi_P(d_i^{(r)}) = 0$ (blocker $U_0(i, r) = \{d_i^{(r)}\}$) or $\varphi_P(b_i^{(r)}) = 1$ (blocker $U_1(i, r) = \{\bar{b}_i^{(r)}, w_3\}$).
- Repeating the exact analysis of (L2b): setting $u_r = 1$ (whenever $\varphi_P(u_r) \neq 0$) always extends to satisfy block $r$ (setting unfixed $d_i^{(r)} \mapsto 0$ and unfixed $b_i^{(r)} \mapsto 0$ whenever $\varphi_P(d_i^{(r)}) = 1$), while setting $u_r = 0$ fails iff block $r$ triggers one of:
  - **(R1'):** $\varphi_P(u_r) = 1$ ($1$ pebble);
  - **(R2'):** $\exists i$ with $\varphi_P(v_i^{(r)}) = 1$ and $(i, r)$ blocked by $U_{k}(i, r)$, $k \in \{0, 1\}$ ($2$ pebbles);
  - **(R3'):** $\forall i \in \{1, 2, 3\}$, $\varphi_P(v_i^{(r)}) = 0$ ($S_{-1}$) or $(i, r)$ blocked by $U_{k_i}(i, r)$, $k_i \in \{0, 1\}$, not all $S_{-1}$ ($\ge 3$ pebbles).
- Again, if $\varphi_P(u_r) = 0$, then block $r$ cannot trigger (R1')–(R3') (since $t_3 = 0$, (R2') would falsify $\{\bar{v}_i^{(r)}, u_r\} \cup U_k(i, r) \in \mathcal{F}_{\mathrm{IIa}}$ and (R3') would falsify $\{u_r\} \cup S_{m_1} \cup S_{m_2} \cup S_{m_3} \in \mathcal{F}_{\mathrm{I}}$ of length $\le 5$). Hence $(u_1, u_2) \in \{(0, 0), (0, 1), (1, 0)\}$ satisfies $\tau_W * G_+$ unless both block $1$ and block $2$ trigger (R1')–(R3').
- Since $n(\varphi_P) \le 4$ and $B_1 \cap B_2 = \emptyset$, the pairs **(R2')+(R3')** ($2 + 3 = 5 > 4$) and **(R3')+(R3')** ($3 + 3 = 6 > 4$) are impossible. Every remaining unordered pair falsifies a clause in $\mathcal{K}_6(G_+)$ (since $t_0 = t_3 = 0$):
  - **(R1')+(R1'):** $\{\bar{u}_1, \bar{u}_2, w_0\} \in \mathcal{F}_{\mathrm{IV}}$ (length $3$);
  - **(R1')+(R2'):** $\{\bar{u}_r, \bar{v}_j^{(o)}, w_0\} \cup U_k(j, o) \in \mathcal{F}_{\mathrm{IV}}$ ($k \in \{0, 1\}$, length $\le 5$);
  - **(R1')+(R3'):** $\{\bar{u}_r, w_0\} \cup S_{m_1}(1, o) \cup S_{m_2}(2, o) \cup S_{m_3}(3, o) \in \mathcal{F}_{\mathrm{III}}$ ($m_j \in \{-1, 0, 1\}$, length $\le 6$ because $w_3$ is shared);
  - **(R2')+(R2'):** $\{\bar{v}_i^{(1)}, \bar{v}_j^{(2)}, w_0\} \cup U_{k_1}(i, 1) \cup U_{k_2}(j, 2) \in \mathcal{F}_{\mathrm{IV}}$ ($k_1, k_2 \in \{0, 1\}$, length $\le 6$ because $w_3$ is shared).
- Contradiction in every case; hence $(\tau_W \cup \varphi_P) * G_+$ is satisfiable.

**Proof of (L2d) ($\tau_W = (0, 1, 0, 0)$, $n(\varphi_P) \le 3$).** Since $t_1 = 1$, all $6$ clauses $\{w_0, w_1, a_i^{(r)}\}$ are satisfied; the remaining formula $\tau_W * G_+$ consists of $\{\bar{u}_1, \bar{u}_2\}$ plus, for each $r \in \{1, 2\}$ and $i \in \{1, 2, 3\}$, $\{v_1^{(r)}, v_2^{(r)}, v_3^{(r)}\}$, $\{\bar{v}_i^{(r)}, u_r, d_i^{(r)}\}$, $\{\bar{a}_i^{(r)}, b_i^{(r)}\}$, and $\{\bar{b}_i^{(r)}, \bar{d}_i^{(r)}\}$.
- Exactly as in (L2a) (here $t_2 = t_3 = 0$), $\varphi_P$ falsifies none of $\{w_2, \bar{a}_i^{(r)}, b_i^{(r)}\}$, $\{w_3, \bar{b}_i^{(r)}, \bar{d}_i^{(r)}\}$, $\{w_2, w_3, \bar{a}_i^{(r)}, \bar{d}_i^{(r)}\} \in \mathcal{F}_{\mathrm{Chain}}$, so setting $d_i^{(r)} = 0$ always extends to satisfy chain $(i, r)$ (unfixed $a_i^{(r)} \mapsto 0$, $b_i^{(r)} \mapsto 1$), while setting $d_i^{(r)} = 1$ (unfixed $b_i^{(r)} \mapsto 0, a_i^{(r)} \mapsto 0$) is blocked iff $(i, r)$ triggers blocker $U_0(i, r) = \{d_i^{(r)}\}$, $U_1(i, r) = \{\bar{b}_i^{(r)}, w_3\}$, or $U_2(i, r) = \{\bar{a}_i^{(r)}, w_2, w_3\}$.
- Setting $u_r = 1$ (whenever $\varphi_P(u_r) \neq 0$) always extends to satisfy block $r$, whereas setting $u_r = 0$ fails iff block $r$ triggers:
  - **(R1''):** $\varphi_P(u_r) = 1$ ($1$ pebble);
  - **(R2''):** $\exists i$ with $\varphi_P(v_i^{(r)}) = 1$ and $(i, r)$ blocked by $U_k(i, r)$, $k \in \{0, 1, 2\}$ ($2$ pebbles);
  - **(R3''):** $\forall i \in \{1, 2, 3\}$, $\varphi_P(v_i^{(r)}) = 0$ ($S_{-1}$) or $(i, r)$ blocked by $U_{k_i}(i, r)$, $k_i \in \{0, 1, 2\}$, not all $S_{-1}$ ($\ge 3$ pebbles).
- If $\varphi_P(u_r) = 0$, block $r$ cannot trigger (R1'')–(R3''), because (R2'') falsifies $\{\bar{v}_i^{(r)}, u_r\} \cup U_k(i, r) \in \mathcal{F}_{\mathrm{IIa}}$ (length $\le 5$) and (R3'') falsifies $\{u_r\} \cup S_{m_1} \cup S_{m_2} \cup S_{m_3} \in \mathcal{F}_{\mathrm{I}}$ (length $\le 1 + 3 + 2 = 6$, since $w_2, w_3$ are shared and $t_2 = t_3 = 0$). Thus $(u_1, u_2) \in \{(0, 0), (0, 1), (1, 0)\}$ satisfies $\tau_W * G_+$ unless both block $1$ and block $2$ trigger one of (R1'')–(R3'').
- Since $n(\varphi_P) \le 3$ and $B_1 \cap B_2 = \emptyset$, every pair involving (R3'') and the pair (R2'')+(R2'') ($2 + 2 = 4 > 3$) are impossible. The only remaining unordered pairs falsify clauses of $\mathcal{F}_{\mathrm{IV}} \subseteq \mathcal{K}_6(G_+)$ (since $t_0 = t_2 = t_3 = 0$):
  - **(R1'')+(R1''):** $\{\bar{u}_1, \bar{u}_2, w_0\} \in \mathcal{F}_{\mathrm{IV}}$ (length $3$);
  - **(R1'')+(R2''):** $\{\bar{u}_r, \bar{v}_j^{(o)}, w_0\} \cup U_k(j, o) \in \mathcal{F}_{\mathrm{IV}}$ ($k \in \{0, 1, 2\}$, length $\le 6$).
- Contradiction in both cases; hence $(\tau_W \cup \varphi_P) * G_+$ is satisfiable. $\square$

---

## 6. Symmetric Width Lower Bound: $\mathrm{wid}(F_{16}) \ge 7$ via a 7-Pebble Strategy

For each $\sigma \in \{0, 1\}^4$, let $\mathcal{K}_6(G_\sigma) := \pi_\sigma^{-1}(\mathcal{K}_6(G_+))$ be the subsumption-minimal symmetric width-$6$ resolution closure of $G_\sigma$. For any partial assignment $\varphi$ on $\mathrm{var}(F_{16})$, decompose $\varphi$ into its restrictions $\varphi_W := \varphi|_{\mathrm{var}(\varphi) \cap W}$ and $\varphi_\sigma := \varphi|_{\mathrm{var}(\varphi) \cap P_\sigma}$ ($\sigma \in \{0, 1\}^4$), so $n(\varphi) = n(\varphi_W) + \sum_{\sigma} n(\varphi_\sigma)$.

Define the **7-pebble** family $\mathcal{P}_7 \subseteq \mathrm{Pass}$ on $\mathrm{var}(F_{16})$ by:
$$\mathcal{P}_7 := \Bigl\{\varphi \in \mathrm{Pass} : \mathrm{var}(\varphi) \subseteq \mathrm{var}(F_{16}),\; n(\varphi) \le 7,\; \exists\,\tau_W \in \{0, 1\}^4 \text{ extending } \varphi_W \text{ such that } \forall \sigma \in \{0, 1\}^4,\; \bot \notin (\tau_W \cup \varphi_\sigma) * \mathcal{K}_6(G_\sigma)\Bigr\}.$$

### Theorem 1
$\mathcal{P}_7$ is a winning Duplicator strategy for the Boolean existential **7-pebble** game on $F_{16}$ (extending every $n(\varphi) \le 6$ to $n(\varphi') \le 7$); consequently, $\mathrm{wid}(F_{16}) \ge 7$.

#### Proof
We verify all three conditions of the Atserias–Dalmau $(k+1)$-pebble theorem for $k = 6$ (§1.2):

1. **Non-emptiness:** $\emptyset \in \mathcal{P}_7$, witnessed by any $\tau_W \in \{0, 1\}^4$: by Corollary (C2), every clause in $\mathcal{K}_6(G_\sigma)$ contains at least one private literal in $P_\sigma$, so $\bot \notin \tau_W * \mathcal{K}_6(G_\sigma)$ for all $\sigma$.
2. **Consistency with $F_{16}$ and size bound:** Every $\varphi \in \mathcal{P}_7$ has $n(\varphi) \le 7$, and since $G_\sigma \subseteq \mathcal{K}_6(G_\sigma)$ and its witness $\tau_W$ extends $\varphi_W$, $\bot \notin (\tau_W \cup \varphi_\sigma) * G_\sigma$ for all $\sigma$, hence $\bot \notin \varphi * F_{16}$.
3. **Downward closure:** Immediate ($\psi \subseteq \varphi$ retains the same witness $\tau_W$).
4. **7-pebble extension property ($n(\varphi) \le 6 \to 7$):** Let $\varphi \in \mathcal{P}_7$ with $n(\varphi) \le 6$, witnessed by $\tau_W \in \{0, 1\}^4$, and let $v \in \mathrm{var}(F_{16}) \setminus \mathrm{var}(\varphi)$. We construct $\varepsilon \in \{0, 1\}$ and a witness $\tau'_W \in \{0, 1\}^4$ showing $\varphi' := \varphi \cup \{v \mapsto \varepsilon\} \in \mathcal{P}_7$.

   **Case 0 ($v \in W$).** Set $\varepsilon := \tau_W(v)$ and keep $\tau'_W := \tau_W$. Since $\varphi'_W \subseteq \tau_W$ and $\varphi'_\sigma = \varphi_\sigma$ for all $\sigma$, $\varphi' \in \mathcal{P}_7$.

   **Case 1 ($v \in P_{\sigma_0}$ with $m := n(\varphi_{\sigma_0}) \le 2$).** Keep $\tau'_W := \tau_W$. Suppose for contradiction that neither $\varepsilon = 0$ nor $\varepsilon = 1$ avoids falsifying $\mathcal{K}_6(G_{\sigma_0})$; then there exist $C_0, C_1 \in \mathcal{K}_6(G_{\sigma_0})$ such that $\tau_W \cup \varphi_{\sigma_0} \cup \{v \mapsto 0\}$ falsifies $C_0$ and $\tau_W \cup \varphi_{\sigma_0} \cup \{v \mapsto 1\}$ falsifies $C_1$. Then $v \in C_0$, $\bar{v} \in C_1$, and every literal of $(C_0 \setminus \{v\}) \cup (C_1 \setminus \{\bar{v}\})$ is falsified by $\tau_W \cup \varphi_{\sigma_0}$, so $C_0, C_1$ clash uniquely on $v$ and their resolvent $R := C_0 \diamond_v C_1$ is falsified by $\tau_W \cup \varphi_{\sigma_0}$. Since $\mathrm{var}(R) \subseteq W \cup \mathrm{var}(\varphi_{\sigma_0})$, $|R| \le 4 + m \le 6$ (regardless of $n(\varphi) \le 6$). By Lemma 1, $R$ is subsumed by some $C^* \in \mathcal{K}_6(G_{\sigma_0})$, which is falsified by $\tau_W \cup \varphi_{\sigma_0}$, contradicting $\varphi \in \mathcal{P}_7$. Thus some $\varepsilon \in \{0, 1\}$ preserves $\mathcal{K}_6(G_{\sigma_0})$, giving $\varphi' \in \mathcal{P}_7$.

   **Case 2 ($v \in P_{\sigma_0}$ with $m := n(\varphi_{\sigma_0}) \in \{3, 4, 5, 6\}$).** By the $W$-sign symmetry $\pi_{\sigma_0}$ of $F_{16}$, assume without loss of generality that $\sigma_0 = (1, 1, 1, 1)$, so $G_{\sigma_0} = G_+$. Write $\tau_W = (t_0, t_1, t_2, t_3) \in \{0, 1\}^4$ and $k_{\mathrm{out}} := n(\varphi) - m \le 6 - m$. We choose a new witness $\tau'_W = (t'_0, t'_1, t'_2, t'_3) \in \{0, 1\}^4$ such that:
   - **(i)** $\tau'_W$ extends $\varphi_W$;
   - **(ii)** $\tau'_W$ satisfies Dominance (C1') relative to $\tau_W$ on $G_+$ ($t'_0 \ge t_0$, $t'_2 \ge t_2$, $t'_3 \ge t_3$, and ($t'_0 = 1$ or $t'_1 \ge t_1$)), ensuring $\bot \notin (\tau'_W \cup \varphi_{\sigma_0}) * \mathcal{K}_6(G_+)$;
   - **(iii)** $(\tau'_W, m)$ satisfies one of the four regimes of Lemma 2 on $G_+$: $t'_0 = 1$ (if $m = 6$); $t'_0 = 1$ or $t'_3 = 1$ (if $m = 5$); $t'_0 = 1$, $t'_3 = 1$, or $t'_2 = 1$ (if $m = 4$); or $\tau'_W \neq (0, 0, 0, 0)$ (if $m = 3$);
   - **(iv)** for every $\sigma \neq \sigma_0$ with $\varphi_\sigma \neq \emptyset$, $\bot \notin (\tau'_W \cup \varphi_\sigma) * \mathcal{K}_6(G_\sigma)$ (equivalently $\tau'_W \notin F_\sigma$, where $F_\sigma \subseteq \{0, 1\}^4$ is the set of $W$-assignments forbidden by $\varphi_\sigma$ in $\mathcal{K}_6(G_\sigma)$; note $\tau_W \notin F_\sigma$).

   Once such $\tau'_W$ is selected, (ii)–(iii) and Lemma 2 yield a satisfying assignment $\alpha$ of $(\tau'_W \cup \varphi_{\sigma_0}) * G_+$; setting $\varepsilon := \alpha(v)$ guarantees $\bot \notin (\tau'_W \cup \varphi_{\sigma_0} \cup \{v \mapsto \varepsilon\}) * \mathcal{K}_6(G_+)$ by soundness of resolution, while (i) and (iv) preserve $W$ and all outside gadgets, giving $\varphi' \in \mathcal{P}_7$.

   - **Subcase 2A ($\tau_W$ already satisfies (iii) for $m$).** Keep $\tau'_W := \tau_W$; then (i)–(iv) hold immediately.

   - **Subcase 2B ($\tau_W$ does not satisfy (iii) for $m$).** We treat $m = 6, 5, 4, 3$ in turn (every candidate below manifestly satisfies (ii) and (iii)):

     - **Subcase 2B.0 ($m = 6$, $k_{\mathrm{out}} = 0$, $t_0 = 0$).** Set $\tau'_W := (1, t_1, t_2, 1)$. No outside pebbles exist, so (i) and (iv) are vacuous.

     - **Subcase 2B.1 ($m = 5$, $k_{\mathrm{out}} \le 1$, $t_0 = t_3 = 0$).**
       - If the $\le 1$ outside pebble lies in $W$: at least one of $w_0, w_3$ is unpebbled; take $(1, t_1, t_2, 0)$ if $w_0 \notin \mathrm{var}(\varphi_W)$, else $(0, t_1, t_2, 1)$.
       - If the $1$ outside pebble lies in $P_{\sigma_1}$ ($\sigma_1 \neq \sigma_0$): the two candidates $(1, t_1, t_2, 0)$ and $(1, 1 - t_1, t_2, 0)$ both satisfy (ii)–(iii) ($t'_0 = 1$) and have distinct $(w_0, w_1)$-projections; by Corollary (C3), $1$ pebble in $P_{\sigma_1}$ forbids at most one $(w_0, w_1)$-pair, so at least one candidate satisfies (iv).

     - **Subcase 2B.2 ($m = 4$, $k_{\mathrm{out}} \le 2$, $t_0 = t_2 = t_3 = 0$, i.e. $\tau_W \in \{(0, 0, 0, 0), (0, 1, 0, 0)\}$).**
       - *$2$ pebbles in $W$:* take $(1, t_1, 0, 0)$ if $w_0 \notin \mathrm{var}(\varphi_W)$; else $(0, t_1, 0, 1)$ if $w_3 \notin \mathrm{var}(\varphi_W)$; else $\mathrm{var}(\varphi_W) = \{w_0, w_3\}$ (both fixed to $0$) and take $(0, 1, 1, 0)$ (satisfies (L2c) for $m = 4$).
       - *$1$ pebble in $W$ on $w_j$ and $\le 1$ in $P_{\sigma_1}$:*
         - If $j \in \{2, 3\}$: $(1, 0, 0, 0)$ and $(1, 1, 0, 0)$ have distinct $(w_0, w_1)$-projections, so at least one avoids $F_{\sigma_1}$ by (C3).
         - If $j = 1$: $(1, t_1, 0, 0)$ and $(0, t_1, 0, 1)$ have distinct $(w_0, w_1)$-projections, so at least one avoids $F_{\sigma_1}$ by (C3).
         - If $j = 0$ ($w_0 = 0$): when $t_1 = 0$, $(0, 0, 0, 1)$ and $(0, 1, 0, 1)$ have distinct $(w_0, w_1)$-projections and one avoids $F_{\sigma_1}$. When $t_1 = 1$, $\tau_W = (0, 1, 0, 0) \notin F_{\sigma_1}$, while all three candidates $(0, 1, 0, 1), (0, 1, 1, 0), (0, 1, 1, 1)$ satisfy (i)–(iii) (using (L2b)/(L2c) at $m = 4$); by (C3), $F_{\sigma_1} \cap \{(0, 1, *, *)\}$ is either $\emptyset$, a singleton, or a $2$-element line $\{w_2 = c\}$ (which must have $c = 1$ since $(0, 1, 0, 0) \notin F_{\sigma_1}$, leaving $(0, 1, 0, 1) \notin F_{\sigma_1}$).
       - *$0$ pebbles in $W$, $\le 1$ pebble in each of $P_{\sigma_1}, P_{\sigma_2}$:* the three candidates $(1, 0, 0, 0)$, $(1, 1, 0, 0)$, $(0, t_1, 0, 1)$ have three distinct $(w_0, w_1)$-projections while $P_{\sigma_1}, P_{\sigma_2}$ forbid at most two combined by (C3), so at least one survives.
       - *$0$ pebbles in $W$, $2$ pebbles in a single $P_{\sigma_1}$:* inspect all $|C_P| \le 2$ clauses of $\mathcal{K}_6(G_{\sigma_1})$ in Corollary (C3) that the $2$-variable assignment $\varphi_{\sigma_1}$ can falsify:
         1. $\varphi_{\sigma_1} = \{u_1 \mapsto 1, u_2 \mapsto 1\}$: falsifies only $\{\bar{u}_1, \bar{u}_2, w_0^{\sigma_1}\}$, so $F_{\sigma_1} = \{\tau : \tau(w_0^{\sigma_1}) = 0\}$; since $\tau_W \notin F_{\sigma_1}$, keeping $w_0$ fixed via $(0, t_1, 0, 1)$ avoids $F_{\sigma_1}$.
         2. $\varphi_{\sigma_1} = \{b_i^{(r)} \mapsto 1, d_i^{(r)} \mapsto 1\}$: falsifies only $\{w_3^{\sigma_1}, \bar{b}_i^{(r)}, \bar{d}_i^{(r)}\}$ and $\{W_{\sigma_1}, \bar{d}_i^{(r)}\}$, so $F_{\sigma_1} = \{\tau : \tau(w_3^{\sigma_1}) = 0\}$; keeping $w_3$ fixed via $(1, t_1, 0, 0)$ avoids $F_{\sigma_1}$.
         3. $\varphi_{\sigma_1} = \{a_i^{(r)} \mapsto 1, b_i^{(r)} \mapsto 0\}$: falsifies only $\{w_2^{\sigma_1}, \bar{a}_i^{(r)}, b_i^{(r)}\}$ and $\{w_0^{\sigma_1}, w_1^{\sigma_1}, w_2^{\sigma_1}, b_i^{(r)}\}$, so $F_{\sigma_1} = \{\tau : \tau(w_2^{\sigma_1}) = 0\}$; keeping $w_2$ fixed via $(1, t_1, 0, 0)$ avoids $F_{\sigma_1}$.
         4. $\varphi_{\sigma_1} = \{a_i^{(r)} \mapsto 1, d_i^{(r)} \mapsto 1\}$: falsifies only $\{w_2^{\sigma_1}, w_3^{\sigma_1}, \bar{a}_i^{(r)}, \bar{d}_i^{(r)}\}$ and $\{W_{\sigma_1}, \bar{d}_i^{(r)}\}$, so $F_{\sigma_1} = \{\tau : \tau(w_2^{\sigma_1}) = \tau(w_3^{\sigma_1}) = 0\}$; keeping $(w_2, w_3)$ fixed via $(1, t_1, 0, 0)$ avoids $F_{\sigma_1}$.
         5. Otherwise, every $|C_P| \le 2$ clause falsified by $\varphi_{\sigma_1}$ contains **both** $w_0^{\sigma_1}$ and $w_1^{\sigma_1}$, so $F_{\sigma_1}$ forbids at most one $(w_0, w_1)$-pair, and at least one of $(1, t_1, 0, 0)$ and $(1, 1 - t_1, 0, 0)$ avoids $F_{\sigma_1}$.

     - **Subcase 2B.3 ($m = 3$, $k_{\mathrm{out}} \le 3$).** By Lemma 2(L2a)–(L2d), all $15$ nonzero vectors in $S_{\mathrm{nz}} := \{0, 1\}^4 \setminus \{(0, 0, 0, 0)\}$ are already handled in Subcase 2A; hence **$\tau_W = (0, 0, 0, 0)$**! Dominance (C1') is now vacuous ($t'_j \ge 0$ for all $j$), and every $\tau'_W \in S_{\mathrm{nz}}$ satisfies (ii) and (iii). Moreover, $(0, 0, 0, 0) \notin F_\sigma$ for every outside gadget $\sigma$, and from the 1-pebble and 2-pebble analysis in Corollary (C3) and Subcase 2B.2 above:
       - any $1$-pebble assignment on $P_\sigma$ has $F_\sigma$ equal to an axis-aligned subcube of size $\le 4$ contained in a single $(w_0, w_1)$-slice (so $|F_\sigma| \in \{0, 1, 2, 4\}$);
       - any $2$-pebble assignment on $P_\sigma$ has either $|F_\sigma| \le 4$ (item 5 above) or $F_\sigma$ equal to a single axis-aligned subcube of size $4$ or $8$ (items 1–4 above), so always $|F_\sigma| \le 8$.

       Let $E(\varphi_W) := \{\tau \in \{0, 1\}^4 : \tau \text{ extends } \varphi_W\}$ (note $(0, 0, 0, 0) \in E(\varphi_W)$). We verify that $E(\varphi_W) \cap S_{\mathrm{nz}} \setminus \bigcup_{\sigma \neq \sigma_0} F_\sigma \neq \emptyset$ across all $7$ partitions of the $\le 3$ outside pebbles:
       1. **`3W` ($3$ pebbles in $W$):** $|E(\varphi_W)| = 2$, containing $(0, 0, 0, 0)$ and one nonzero point (flipping the unique unpebbled $w_j : 0 \to 1$).
       2. **`2W + 1G` ($2$ in $W$, $\le 1$ in $P_{\sigma_1}$):** $|E(\varphi_W)| = 4$ ($3$ nonzero). Both $E(\varphi_W)$ and $F_{\sigma_1}$ are axis-aligned subcubes of $\{0, 1\}^4$, so $E(\varphi_W) \cap F_{\sigma_1}$ is a subcube not containing $(0, 0, 0, 0) \in E(\varphi_W)$; hence $|E(\varphi_W) \cap F_{\sigma_1}| \le 2 < 3$, leaving a surviving nonzero point.
       3. **`1W + 2G` ($1$ in $W$, $2$ in $P_{\sigma_1}$):** $|E(\varphi_W)| = 8$ ($7$ nonzero). Either $|F_{\sigma_1}| \le 4 < 7$, or $F_{\sigma_1}$ is a subcube not containing $(0, 0, 0, 0) \in E(\varphi_W)$, in which case $E(\varphi_W) \cap F_{\sigma_1}$ is a proper subcube of $E(\varphi_W)$ of size $\le 4 < 7$.
       4. **`1W + 1G + 1G` ($1$ in $W$ on $w_j$, $\le 1$ in $P_{\sigma_1}$, $\le 1$ in $P_{\sigma_2}$):** $|E(\varphi_W)| = 8$ ($7$ nonzero). If $j \in \{2, 3\}$, the hyperplane $\{w_j = 0\}$ cuts every $(w_0, w_1)$-slice of size $4$ in half, so $|E(\varphi_W) \cap F_{\sigma_r}| \le 2$ for $r = 1, 2$ and $|E(\varphi_W) \cap (F_{\sigma_1} \cup F_{\sigma_2})| \le 2 + 2 = 4 < 7$. If $j \in \{0, 1\}$, then $E(\varphi_W) = \{w_j = 0\}$ splits into two $4$-point $(w_0, w_1)$-slices: the slice containing $(0, 0, 0, 0)$ (where any subcube $F_{\sigma_r}$ avoiding $(0, 0, 0, 0)$ has size $\le 2$) and the unique opposite $(w_0, w_1)$-slice (size $4$, which can hold at most $4$ forbidden points even if both $F_{\sigma_1}$ and $F_{\sigma_2}$ cover it). Hence $|E(\varphi_W) \cap (F_{\sigma_1} \cup F_{\sigma_2})| \le 4 + 2 = 6 < 7$.
       5. **`1G + 1G + 1G` ($\le 1$ pebble in each of $P_{\sigma_1}, P_{\sigma_2}, P_{\sigma_3}$):** $|F_{\sigma_1} \cup F_{\sigma_2} \cup F_{\sigma_3}| \le 4 + 4 + 4 = 12 < 15 = |S_{\mathrm{nz}}|$.
       6. **`2G + 1G` ($2$ in $P_{\sigma_1}$, $1$ in $P_{\sigma_2}$):** $|F_{\sigma_1} \cup F_{\sigma_2}| \le 8 + 4 = 12 < 15 = |S_{\mathrm{nz}}|$.
       7. **`3G` ($3$ pebbles in a single $P_{\sigma_1}$):** Since $(0, 0, 0, 0) \notin F_{\sigma_1}$, $\varphi_{\sigma_1}$ falsifies no clause $C \in \mathcal{K}_6(G_{\sigma_1})$ with $C_W = \emptyset$. By Corollary (C1), every clause $C \in \mathcal{K}_6(G_{\sigma_1})$ with $C_W \neq \emptyset$ satisfies $C_W \subseteq W_{\sigma_1}$ and ($w_1^{\sigma_1} \in C_W \implies w_0^{\sigma_1} \in C_W$), so $C_W$ contains at least one literal from $\{w_0^{\sigma_1}, w_2^{\sigma_1}, w_3^{\sigma_1}\}$. Therefore **both** $\tau^{(1)} := \sigma_1$ (where $\tau^{(1)}(w_j^{\sigma_1}) = 1$ for all $j$) **and** $\tau^{(2)} := \sigma_1 \oplus (0, 1, 0, 0)$ (where $\tau^{(2)}(w_j^{\sigma_1}) = 1$ for $j \in \{0, 2, 3\}$) satisfy every $C_W \neq \emptyset$ clause in $\mathcal{K}_6(G_{\sigma_1})$, so neither lies in $F_{\sigma_1}$. Since $\tau^{(1)} \neq \tau^{(2)}$, at least one of them belongs to $S_{\mathrm{nz}} \setminus F_{\sigma_1}$!

Therefore $\mathcal{P}_7$ satisfies all three conditions of the Atserias–Dalmau $(k+1)$-pebble theorem for $k = 6$ (§1.2). Since $F_{16} \in \mathcal{USAT}$ (Proposition 1), we conclude $\mathrm{wid}(F_{16}) > 6$, i.e., $\mathrm{wid}(F_{16}) \ge 7$. $\square$

---

## 7. Exact Parameters, Refutation of `con:relwidwhd`, and Tightness of `TR16-164`

To make the lower bound $\mathrm{whd}(F_{16}) \ge 4$ completely self-contained, we include a short proof of Krebs, Mahajan, and Shukla's bound (`ECCC TR16-164`, 2016, Theorem 2):

### Proposition 2 (Krebs–Mahajan–Shukla `TR16-164` Theorem 2; self-contained proof)
For every $q \in \mathbb{N}$ and every $F \in q\text{-}\mathcal{CLS} \cap \mathcal{USAT}$ with $k := \mathrm{whd}(F) \ge 1$,
$$\mathrm{wid}(F) \le k + \max(k, q) - 1.$$

#### Proof
Set $p := \max(k, q)$. If $p = 1$, then $F \in 1\text{-}\mathcal{CLS} \cap \mathcal{USAT}$ contains complementary unit clauses, so $\mathrm{wid}(F) = 1 = 1 + 1 - 1$. Assume $p \ge 2$. By `Lemma \ref{lem:charackres}` (`2013_PHP_arxiv2.tex` `L2526–2545`), since $F \vdash^k \bot$, $\bot$ lies in the closure $F'$ obtained from $F_0 := \{C \in F : |C| \le k\}$ by repeatedly adding clauses $C$ of length $|C| \le k$ for which $(F' \cup F) \vdash_1 C'$ for some $C' \subseteq C$. Note that every clause in $H := F' \cup F$ has length $\le p$.

We show that whenever $H \in p\text{-}\mathcal{CLS}$ ($p \ge 2$) and $H \vdash_1 C$ with $|C| \le k$, there is a resolution proof $T : H \vdash C''$ ($C'' \subseteq C$) of symmetric width $\le p + k - 1$:
- If $C = \bot$: unit propagation on $\varphi_\bot * H = H$ derives $\bot$ without ever increasing clause length, giving symmetric width $\le p \le p + k - 1$ (since $k \ge 1$).
- If $1 \le |C| \le k$: by `Lemma \ref{lem:inpresdec}` (`L2521–2523`), unit propagation on $\varphi_C * H$ produces a sequence $E_1, \dots, E_m$ ($E_m = \bot$) where each $E_j$ is either a unit clause (or $\bot$) in $\varphi_C * H$, or obtained from some $D_j \in \varphi_C * H$ by resolving away $r_j \ge 1$ literals against earlier unit clauses $E_{i_1}, \dots, E_{i_{r_j}}$. Lift each $E_j$ inductively to a clause $\widehat{E}_j$ derived from $H$ with $\widehat{E}_j \subseteq E_j \cup C$:
  - If $E_j \in \varphi_C * H$, take its preimage $\widehat{E}_j \in H$: then $|\widehat{E}_j| \le p \le p + |C| - 1$ (since $|C| \ge 1$).
  - Otherwise, start from the preimage $\widehat{D}_j \in H$ ($|\widehat{D}_j| \le p$) and resolve sequentially against $\widehat{E}_{i_1}, \dots, \widehat{E}_{i_{r_j}}$. If some $\widehat{E}_{i_s}$ omits $x_s$, then $\widehat{E}_{i_s} \subseteq C$ already achieves $T : H \vdash C''$ ($C'' \subseteq C$) and we terminate immediately; otherwise skip any step whose target literal $\bar{x}_s$ is already absent. Each $\widehat{E}_{i_s} \subseteq \{x_s\} \cup C$ has length $\le 1 + |C| \le p + |C| - 1$ (since $p \ge 2$). After the $s$-th executed resolution ($s \ge 1$), at least $s \ge 1$ literals of $\widehat{D}_j$ have been eliminated and only literals of $C$ added, so every intermediate clause is a subset of $(\widehat{D}_j \setminus \{\bar{x}_1, \dots, \bar{x}_s\}) \cup C$, which has length $\le (p - s) + |C| \le p + |C| - 1$.

Composing these width-$\le (p + k - 1)$ derivations along the construction of $F'$ until $\bot \in F'$ yields a refutation of $F$ of symmetric width $\le p + k - 1 = k + \max(k, q) - 1$. $\square$

### Corollary 1 (Refutation of `con:relwidwhd` and Tightness of `TR16-164`)
The formula $F_{16} \in 3\text{-}\mathcal{CLS} \cap \mathcal{USAT}$ satisfies
$$\mathrm{whd}(F_{16}) = 4, \qquad \mathrm{wid}(F_{16}) = 7.$$
Consequently:
1. Conjecture `con:relwidwhd` (`arXiv:1310.7627v2` §5.2; *SAT 2014* §5) is **FALSE**:
   $$\mathrm{wid}(F_{16}) = 7 > 6 = \mathrm{whd}(F_{16}) + 3 - 1.$$
2. The upper bound $\mathrm{wid}(F) \le \mathrm{whd}(F) + \max(\mathrm{whd}(F), q) - 1$ of Krebs, Mahajan, and Shukla (`ECCC TR16-164`, Theorem 2) is **tight** at $(q, \mathrm{whd}) = (3, 4)$ ($4 + \max(4, 3) - 1 = 7 = \mathrm{wid}(F_{16})$).

#### Proof
By Proposition 1 and Theorem 1, $\mathrm{wid}(F_{16}) = 7$ and $\mathrm{whd}(F_{16}) \le 4$. Since every clause of $F_{16}$ has length $3$, $\bot \notin F_{16}$, so $\mathrm{whd}(F_{16}) \ge 1$. If $\mathrm{whd}(F_{16}) \le 3$, Proposition 2 with $q = 3$ would give $\mathrm{wid}(F_{16}) \le \mathrm{whd}(F_{16}) + 3 - 1 \le 5 < 7$, a contradiction. Therefore $\mathrm{whd}(F_{16}) = 4$. $\square$

---

## 8. Independent Machine Verification

The pure-stdlib, Python 3.9+ compatible exact verifier [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/beyersdorff-1310.7627-relwidwhd/verify.py) (`1,371` lines; zero floats, zero division, zero randomness) independently checks every component of this proof:
- **Suite 0:** Constructs $F_{16}$ ($420$ variables, $432$ distinct $3$-clauses) and verifies every resolution step of the explicit $431$-step refutation DAG ($\mathrm{whd} \le 4$, $\mathrm{wid} \le 7$, root $\bot$).
- **Suite 1:** Computes $\mathcal{K}_6(G_+)$ from scratch by fixed-point width-$6$ resolution and confirms exact set equality $\mathcal{K}_6(G_+) = \mathcal{F}_{\mathrm{all}}$ ($352 = 36 + 128 + 24 + 42 + 52 + 70$ clauses), pairwise width-$\le 6$ closure up to subsumption ($1{,}228$ pairs), and Corollaries (C1)–(C3).
- **Suite 2:** Computes exact prime implicates of $\tau_W * G_+$ for all $16$ $\tau_W \in \{0, 1\}^4$, confirming $100\%$ prime-implicate capture in Extended Lemma 2 across all $15$ nonzero $\tau_W$ (all lengths for $t_0 = 1$, length $\le 5$ for $t_3 = 1$, length $\le 4$ for $t_2 = 1$ including both $(0, 0, 1, 0)$ and $(0, 1, 1, 0)$, and length $\le 3$ for $(0, 1, 0, 0)$) and testing the constructive satisfying extension builder across all four regimes.
- **Suite 3:** Exhaustively verifies the explicit analytic **7-pebble** Atserias–Dalmau witness-update rule of Theorem 1 Subcase 2B ($\mathcal{P}_7$, extending $n(\varphi) \le 6 \to 7$) across all $38{,}701$ outside-pebble configurations ($m = 6, 5, 4$ and all $7$ partitions at $m = 3$; $0$ failures), exercises the full $420$-variable 7-pebble Duplicator engine across $4{,}140$ queries from $10$ boundary $6$-pebble states, and independently verifies the $2$-CNF witness $F_0$ for the `arXiv:1310.7627v2 L2605–2639` pebble off-by-one erratum.
- **Suite 4:** Independently verifies $F_{16} \in \mathcal{USAT}$ semantically across all $16$ $\tau_W \in \{0, 1\}^4$ and checks Corollary 1's parameter inequalities.

Run command: `OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python3 -u targets/beyersdorff-1310.7627-relwidwhd/verify.py` (observed: `PASS`, exit `0`, `9.70s` real, `15.9 MiB` / `16,662,528 B` peak RSS, AST `bad = []`, `0` `__pycache__`).
