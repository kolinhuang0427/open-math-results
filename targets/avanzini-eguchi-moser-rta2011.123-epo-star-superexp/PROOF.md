# Complete Characterization of $\mathrm{FDTIME}(2_K(\mathrm{poly}(n)))$ via the $K$-Tiered Exponential Path Order $\mathrm{EPO}^\star_K$ (All $K \ge 1$)

**Target:** `avanzini-eguchi-moser-rta2011.123-epo-star-superexp` (Avanzini, Eguchi, and Moser, *RTA 2011*, *LIPIcs* Vol. 10, pp. 123–138, Section 7, p. 137; `doi:10.4230/LIPIcs.RTA.2011.123`).

**Result:** **AFFIRMATIVE** for every integer $K \ge 1$ (including $K = 2$, double-exponential time $\mathrm{FDTIME}(2_2(\mathrm{poly}(n)))$), in the exact setting of the source paper (**finite constructor TRSs under innermost rewriting**, matching Theorems 3.4, 6.2, and 6.9 of *RTA 2011*). We define the syntactic $K$-tiered recursive path order $\mathrm{EPO}^\star_K$—which reduces identically to $\mathrm{EPO}^\star$ at $K = 1$—and prove:

1. **Theorem 1 (Soundness & Innermost Runtime Bound):** For every finite constructor TRS $\mathcal{R}$ compatible with $\mathrm{EPO}^\star_K$, its innermost runtime complexity satisfies $\mathrm{rc}^{\mathrm{i}}_{\mathcal{R}}(n) \le 2_K(O(n^\ell))$ where $\ell = \max(\{2\} \cup \{\mathrm{ar}(f) : f \in \mathcal{F}\} \cup \{|r| : l \to r \in \mathcal{R}\})$. Consequently, every relation computed by $\mathcal{R}$ (in the sense of *RTA 2011* Definition 6.1) lies in $\mathrm{NTIME}(2_K(\mathrm{poly}(n)))$, and every function computed by a confluent compatible $\mathcal{R}$ lies in $\mathrm{FDTIME}(2_K(\mathrm{poly}(n)))$.
2. **Theorem 2 (Completeness):** For every $K \ge 1$ and every function $f \in \mathrm{FDTIME}(2_K(\mathrm{poly}(n)))$, there exists a finite, orthogonal (hence confluent) constructor TRS $\mathcal{R}(f)$ compatible with $\mathrm{EPO}^\star_K$ that computes $f$ (in the sense of *RTA 2011* Definition 6.1).

> **Scope note (matching *RTA 2011* Example 3.6):** As noted in *RTA 2011* Example 3.6, *full* (non-innermost) rewriting breaks even the $K = 1$ exponential bound of $\mathrm{EPO}^\star$. Thus Theorems 1–2 apply specifically to constructor TRSs under innermost rewriting, exactly matching *RTA 2011* Theorems 3.4, 6.2, and 6.9.

Here $2_0(x) := x$ and $2_{k+1}(x) := 2^{2_k(x)}$.

---

## 1. Definition of $\mathrm{EPO}^\star_K$

Fix an integer $K \ge 1$ and a finite signature $\mathcal{F} = \mathcal{D} \uplus \mathcal{C}$ partitioned into defined symbols $\mathcal{D}$ and constructors $\mathcal{C}$. Let $\mathrm{Val} := T(\mathcal{C}, \mathcal{V})$ and let $\mathcal{B} := \{f(\vec{s}) : f \in \mathcal{D},\, \vec{s} \subseteq T(\mathcal{C}, \mathcal{V})\}$ be the set of basic terms.

An instance of $\mathrm{EPO}^\star_K$ is specified by:
1. A **level map** $\mathrm{lev} : \mathcal{D} \to \{1, \dots, K\}$.
2. An **admissible quasi-precedence** $\succsim = {\succ} \uplus {\sim}$ on $\mathcal{F}$ (with $\succ$ well-founded) satisfying:
   - $f \succ c$ for all $f \in \mathcal{D}$ and $c \in \mathcal{C}$;
   - $\mathrm{lev}(f) > \mathrm{lev}(g) \implies f \succ g$ (equivalently, $f \sim g \implies \mathrm{lev}(f) = \mathrm{lev}(g)$).
   Define $\mathrm{rk}(f) := \max(\{0\} \cup \{1 + \mathrm{rk}(g) : g \in \mathcal{D},\, f \succ g\})$ for $f \in \mathcal{D}$, and $R_{\max} := \max(\{0\} \cup \{\mathrm{rk}(f) : f \in \mathcal{D}\})$.
3. A **tier partition** for every $f \in \mathcal{D}$ of level $p = \mathrm{lev}(f)$: its arguments are partitioned into $p + 1$ (possibly empty) ordered lists
   $$f(\vec{s}_0;\, \vec{s}_1;\, \dots;\, \vec{s}_{p-1};\, \vec{s}_p).$$
   Tiers $0, \dots, p - 1$ are *non-safe* (driving) and tier $p$ is *safe*. (For constructors $c \in \mathcal{C}$, all arguments are unconstrained/safe.)

Lift $\sim$ to constructor terms by: $s \sim t$ iff $s = t$, or $s = c(s_1,\dots,s_m)$, $t = c'(t_1,\dots,t_m)$ with $c \sim c'$ and $s_i \sim t_i$ for all $i$. Define the strict superterm relation modulo $\sim$ on constructor terms by $f(s_1,\dots,s_m) \triangleright_{/\sim} t$ iff $s_i \triangleright_{/\sim} t$ or $s_i \sim t$ for some $i$, and write $s \unrhd_{/\sim} t$ iff $s \triangleright_{/\sim} t$ or $s \sim t$. Note immediately that for any constructor terms $s, t$ and any substitution $\sigma$:
- $s \sim t \implies \mathrm{Var}(t) = \mathrm{Var}(s)$ and $\mathrm{dp}(t\sigma) = \mathrm{dp}(s\sigma)$;
- $s \triangleright_{/\sim} t \implies \mathrm{Var}(t) \subseteq \mathrm{Var}(s)$ and $\mathrm{dp}(t\sigma) < \mathrm{dp}(s\sigma)$;
- $s \unrhd_{/\sim} t \implies \mathrm{Var}(t) \subseteq \mathrm{Var}(s)$ and $\mathrm{dp}(t\sigma) \le \mathrm{dp}(s\sigma)$.

Here $\mathrm{dp}(x) = 0$ for $x \in \mathcal{V}$, $\mathrm{dp}(c) = 0$ for $0$-ary symbols, and $\mathrm{dp}(f(t_1,\dots,t_m)) = 1 + \max_i \mathrm{dp}(t_i)$ for $m \ge 1$.

### Auxiliary Tier and Sharp Relations

Fix a basic term $l = f(\vec{s}_0; \dots; \vec{s}_p) \in \mathcal{B}$ (where $p = \mathrm{lev}(f)$).
- **Variable tier** $\tau_l(x) := \min\{a \in \{0, \dots, p\} : x \text{ occurs in some } s \in \vec{s}_a\}$ for $x \in \mathrm{Var}(l)$.
- **Effective tier** $\mathrm{etier}_{\tau_l}(u) \in \{0, \dots, K\}$ for $u \in T(\mathcal{F}, \mathrm{Var}(l))$:
  - $\mathrm{etier}_{\tau_l}(x) := \tau_l(x)$ for $x \in \mathcal{V}$;
  - $\mathrm{etier}_{\tau_l}(c(u_1,\dots,u_m)) := \max(\{0\} \cup \{\mathrm{etier}_{\tau_l}(u_i) : 1 \le i \le m\})$ for $c \in \mathcal{C}$;
  - $\mathrm{etier}_{\tau_l}(g(\vec{u}_0;\dots;\vec{u}_q)) := \max(\{q\} \cup \{\mathrm{etier}_{\tau_l}(u) : u \in \vec{u}_q\})$ for $g \in \mathcal{D}$ with $q = \mathrm{lev}(g)$.
- **Tier-bounded sharp relation** $l \succ^\#_a t$ (for $a \in \{0, \dots, p - 1\}$): holds iff $t \in T(\mathcal{C}, \mathcal{V})$ and there exist $b \in \{0, \dots, a\}$ and $s \in \vec{s}_b$ such that $s \unrhd_{/\sim} t$.

### Tier Condition (TC) and Order Condition (OC)

A constructor rule $l \to r$ with $l = f(\vec{s}_0; \dots; \vec{s}_p) \in \mathcal{B}$ and $\mathrm{Var}(r) \subseteq \mathrm{Var}(l)$ is oriented by $\mathrm{EPO}^\star_K$ (written $l \succ_{\mathrm{epo}^\star_K} r$) iff both hold:

- **(TC) Tier condition:** For every defined subterm $g(\vec{u}_0;\dots;\vec{u}_q)$ of $r$, every $a \in \{0, \dots, q - 1\}$, and every $u \in \vec{u}_a$, we have $\mathrm{etier}_{\tau_l}(u) \le a$.
- **(OC) Order condition:** $l \succ^{\mathrm{oc}} r$ holds by the smallest inductive relation satisfying:
  1. *(Subterm)* $s \unrhd_{/\sim} t$ for some argument $s$ of $l$ (in any tier $0, \dots, p$).
  2. *(Constructor)* $t = c(t_1,\dots,t_m)$ with $c \in \mathcal{C}$ and $l \succ^{\mathrm{oc}} t_i$ for all $i \in \{1,\dots,m\}$.
  3. *(Precedence drop)* $t = g(\vec{t}_0;\dots;\vec{t}_q)$ with $g \in \mathcal{D}$, $f \succ g$, and:
     - for every $a \in \{0,\dots,q-1\}$ and $t' \in \vec{t}_a$: if $t' \in T(\mathcal{C}, \mathcal{V})$ then $l \succ^\#_a t'$, else $l \succ^{\mathrm{oc}} t'$;
     - for every $t' \in \vec{t}_q$: $l \succ^{\mathrm{oc}} t'$.
  4. *(Equivalence / lexicographic tier drop)* $t = g(\vec{t}_0;\dots;\vec{t}_q)$ with $g \in \mathcal{D}$, $f \sim g$ (hence $q = p$), and there exists $d \in \{0,\dots,p-1\}$ such that:
     - for every $a \in \{0,\dots,d-1\}$: $|\vec{s}_a| = |\vec{t}_a|$ and $s_{a,i} \sim t_{a,i}$ for all $i$;
     - at tier $d$: there exists $i < \min(|\vec{s}_d|, |\vec{t}_d|)$ such that $s_{d,i'} \sim t_{d,i'}$ for all $i' < i$, $s_{d,i} \triangleright_{/\sim} t_{d,i}$, and $l \succ^\#_d t_{d,i'}$ for all $i' \in \{i+1, \dots, |\vec{t}_d|-1\}$ (in particular, no defined symbols occur in $\vec{t}_d$);
     - for every $a \in \{d+1,\dots,p-1\}$ and $t' \in \vec{t}_a$: if $t' \in T(\mathcal{C}, \mathcal{V})$ then $l \succ^\#_a t'$, else $l \succ^{\mathrm{oc}} t'$;
     - for every $t' \in \vec{t}_p$: $l \succ^{\mathrm{oc}} t'$.

A finite constructor TRS $\mathcal{R}$ is *compatible with $\mathrm{EPO}^\star_K$* if $l \succ_{\mathrm{epo}^\star_K} r$ for every $l \to r \in \mathcal{R}$.

**Exact check at $K = 1$:** When $K = 1$, every $f \in \mathcal{D}$ has $\mathrm{lev}(f) = 1$, giving exactly two tiers ($0$ = normal, $1$ = safe). Then $\mathrm{etier}_{\tau_l}(u) = 0$ iff $u \in T(\mathcal{C}, \mathcal{V})$ and all variables of $u$ occur in tier $0$ of $l$, so (TC) holds automatically from $l \succ^\#_0 t'$, and (OC) coincides identically with $\mathrm{EPO}^\star$ (*RTA 2011* Definitions 3.1–3.2, with rule (1) using $s_i \unrhd_{/\sim} t$, matching *RTA 2011* Lemma 3.3 $\triangleright_{/\sim} \subseteq {\succ_{\mathrm{epo}^\star}}$ and Theorem 6.9).

**Decidability:** Given $(\mathrm{lev}, \text{tiers}, \succsim)$, verifying $l \succ_{\mathrm{epo}^\star_K} r$ takes polynomial time in $|l| + |r|$.

---

## 2. Structural Properties of $\mathrm{EPO}^\star_K$

**Lemma 2.1 (Defined-subterm invariant).** Suppose $l \succ_{\mathrm{epo}^\star_K} r$. Then for every defined subterm $g(\vec{u}_0;\dots;\vec{u}_q)$ of $r$, every $a \in \{0,\dots,q-1\}$, and every $u \in \vec{u}_a$:
1. $\mathrm{etier}_{\tau_l}(u) \le a$.
2. If $u \in T(\mathcal{C}, \mathcal{V})$, then $l \succ^\#_a u$.
3. In particular, for $a = 0$, $u \in T(\mathcal{C}, \mathcal{V})$ and $l \succ^\#_0 u$.

*Proof.* (1) is (TC). For (2), induct on the derivation of $l \succ^{\mathrm{oc}} r$. Case (1) is vacuous because every argument of $l$ is in $T(\mathcal{C}, \mathcal{V})$, so $r$ has no defined subterms. Case (2) follows directly by IH. In cases (3) and (4), every non-safe argument $u \in \vec{u}_a$ of the root $g$ either contains a defined symbol (handled by IH), satisfies $l \succ^\#_a u$ explicitly, or (in case (4)) satisfies $u \sim s_{a,i'}$ for $a < d$ or $u \sim s_{d,i'}$ / $s_{d,i} \triangleright_{/\sim} u$ for $a = d$, all of which imply $l \succ^\#_a u$; every safe argument satisfies $l \succ^{\mathrm{oc}} u$ and is handled by IH. For (3), if $u$ contained a defined symbol $h$ ($\mathrm{lev}(h) \ge 1$), then $\mathrm{etier}_{\tau_l}(u) \ge 1 > 0$, contradicting (1); thus $u \in T(\mathcal{C}, \mathcal{V})$, so (2) gives $l \succ^\#_0 u$. $\square$

**Lemma 2.2 (Subterm depth and normal-form preservation).** Let $\mathcal{R}$ be a finite constructor TRS, and let $\ell := \max(\{2\} \cup \{\mathrm{ar}(f) : f \in \mathcal{F}\} \cup \{|r| : l \to r \in \mathcal{R}\})$.
1. If $s = C[l\sigma] \to_{\mathcal{R}} C[r\sigma] = s'$ with $\mathrm{Var}(r) \subseteq \mathrm{Var}(l)$, then $\mathrm{dp}(s') \le \mathrm{dp}(s) + \ell$.
2. If $t \in T(\mathcal{C}, \mathcal{V})$ and $\sigma(x) \in \mathrm{NF}(\mathcal{R})$ for all $x \in \mathrm{Var}(t)$, then $t\sigma \in \mathrm{NF}(\mathcal{R})$.
3. If $l \succ^\#_a t$ and $\sigma(x) \in \mathrm{NF}(\mathcal{R})$ for all $x \in \mathrm{Var}(l)$, then $t\sigma \in \mathrm{NF}(\mathcal{R})$ and $\mathrm{dp}(t\sigma) \le D_{\le a}(l\sigma)$, where for $w = h(\vec{w}_0;\dots;\vec{w}_p)$ we write
   $$D_{\le a}(w) := \max\bigl(\{0\} \cup \{\mathrm{dp}(u) : b \in \{0,\dots,a\},\, u \in \vec{w}_b\}\bigr).$$

*Proof.* (1) For every $x \in \mathrm{Var}(r) \subseteq \mathrm{Var}(l)$, $\mathrm{dp}(\sigma(x)) \le \mathrm{dp}(l\sigma)$. Structural induction on $r$ yields $\mathrm{dp}(r\sigma) \le |r| + \mathrm{dp}(l\sigma) \le \ell + \mathrm{dp}(l\sigma)$ (if $r \in \mathcal{V}$, $\mathrm{dp}(r\sigma) \le \mathrm{dp}(l\sigma)$; if $r$ is ground, $\mathrm{dp}(r) \le |r| - 1 < \ell$). Structural induction on $C$ yields $\mathrm{dp}(C[r\sigma]) \le \mathrm{dp}(C[l\sigma]) + \ell$.
(2) Because $\mathcal{R}$ is a constructor TRS, every left-hand side has a defined root, so no rewrite applies at a constructor position; all variables map to $\mathrm{NF}(\mathcal{R})$.
(3) By definition of $l \succ^\#_a t$, $t \in T(\mathcal{C}, \mathcal{V})$ and $s \unrhd_{/\sim} t$ for some $s$ in tier $\le a$ of $l$, so $\mathrm{Var}(t) \subseteq \mathrm{Var}(s) \subseteq \mathrm{Var}(l)$ and $\mathrm{dp}(t\sigma) \le \mathrm{dp}(s\sigma) \le D_{\le a}(l\sigma)$. Apply (2). $\square$

---

## 3. Theorem 1: Soundness and $2_K(\mathrm{poly}(n))$ Runtime Bound

Fix a finite constructor TRS $\mathcal{R}$ compatible with $\mathrm{EPO}^\star_K$. Set $\ell := \max(\{2\} \cup \{\mathrm{ar}(f) : f \in \mathcal{F}\} \cup \{|r| : l \to r \in \mathcal{R}\})$ and $R_{\max} := \max(\{0\} \cup \{\mathrm{rk}(f) : f \in \mathcal{D}\})$.

### Mixed-Radix Ordinal and Tuple-Parameterized Bounds

For any $j \in \{1, \dots, K\}$ and any integer tuple $\vec{B} = (B_0, \dots, B_{j-1})$ with $2 \le B_0 \le \dots \le B_{j-1}$, define:
$$\Omega_j(\vec{B}) := (R_{\max} + 1)\prod_{a=0}^{j-1} B_a^\ell.$$
For any term $t = f(\vec{u}_0; \dots; \vec{u}_p)$ with $f \in \mathcal{D}$, $p = \mathrm{lev}(f) \ge j$, and $D_{\le a}(t) < B_a$ for all $a \in \{0, \dots, j-1\}$, define the mixed-radix ordinal:
$$\rho_{\vec{B}}(t) := \left(\prod_{a=0}^{j-1} B_a^\ell\right)\mathrm{rk}(f) + \sum_{a=0}^{j-1}\left(\prod_{b=a+1}^{j-1} B_b^\ell\right)\sum_{i=0}^{|\vec{u}_a|-1} B_a^{\ell-1-i}\,\mathrm{dp}(u_{a,i}).$$
Because $|\vec{u}_a| \le \ell$ and every digit $\mathrm{dp}(u_{a,i}) \in \{0,\dots,B_a-1\}$, each tier sum lies in $\{0, \dots, B_a^\ell - 1\}$, so $0 \le \rho_{\vec{B}}(t) < \Omega_j(\vec{B})$ (including when tiers are empty).

Define $M_j(B_0, \dots, B_{j-1}) \in \mathbb{N}$ recursively on $j \in \{1, \dots, K\}$ for all $2 \le B_0 \le \dots \le B_{j-1}$:
- For $j = 1$: $M_1(B_0) := (\ell + 1)^{\Omega_1(B_0)}$.
- For $j \ge 2$: set $B_0^* := B_0^+ := B_0$ and $\Delta_0 := 0$. For $a = 1, \dots, j - 1$ sequentially, set:
  $$M_a := M_a(B_0^+, \dots, B_{a-1}^+), \qquad \Delta_a := \ell(\ell M_a + 1),$$
  $$B_a^* := \max(B_a, B_{a-1}^+) + \Delta_a\,\Omega_a(B_0^+, \dots, B_{a-1}^+), \qquad B_a^+ := B_a^* + \Delta_a.$$
  Finally set $S_j := \ell M_{j-1} + 1$ and $M_j(B_0, \dots, B_{j-1}) := S_j \cdot (\ell + 1)^{\Omega_j(B_0^+, \dots, B_{j-1}^+)}$.

Notice immediately by induction on $a$ that $2 \le B_0^+ \le B_1^+ \le \dots \le B_{j-1}^+$ and $B_a \le B_a^* \le B_a^+$, so every recursive call $M_a(B_0^+, \dots, B_{a-1}^+)$ is well-defined.

**Lemma 3.1 (Monotonicity of $M_j$).**
1. Each $M_j$ is coordinate-wise non-decreasing: if $B_a \le B'_a$ for all $a < j$, then $M_j(\vec{B}) \le M_j(\vec{B}')$.
2. For all $1 \le a \le c \le K$ and $2 \le B_0 \le \dots \le B_{c-1}$, $M_a(B_0, \dots, B_{a-1}) \le M_c(B_0, \dots, B_{c-1})$.

*Proof.* (1) Immediate induction on $j$ and inner induction on $a = 0,\dots,j-1$. (2) For $c \ge 2$, inside the definition of $M_c(\vec{B})$ we have $B_i^+ \ge B_i$ for all $i < c - 1$, so by (1), $M_c(\vec{B}) \ge S_c = \ell M_{c-1}(B_0^+,\dots,B_{c-2}^+) + 1 > M_{c-1}(B_0,\dots,B_{c-2})$. Iterate from $c$ down to $a$. $\square$

### Main Derivation-Height Theorem

Notice we prove Theorem 3.2 directly on $\to_{\mathrm{i}}^{\mathcal{R}}$ **without** introducing any fresh symbol $\bot$ or completion $\mathcal{R} \cup \mathcal{S}$, avoiding any non-linear pattern-merging issues with stuck terms.

**Theorem 3.2 (Level-$j$ derivation bound).** For every $j \in \{1, \dots, K\}$, every tuple $2 \le B_0 \le \dots \le B_{j-1}$, and every term $t = f(\vec{u}_0;\dots;\vec{u}_j) \in T(\mathcal{F}, \mathcal{V})$ with $f \in \mathcal{D}$, $\mathrm{lev}(f) = j$, all arguments $u \in \mathrm{NF}(\mathcal{R})$, and $D_{\le a}(t) < B_a$ for all $a \in \{0,\dots,j-1\}$, we have:
$$\mathrm{dh}(t, \to_{\mathrm{i}}^{\mathcal{R}}) \le M_j(B_0, \dots, B_{j-1}).$$

*Proof.* Outer induction on $j \in \{1, \dots, K\}$ (simultaneously over all tuples $2 \le B_0 \le \dots \le B_{j-1}$). Fix $j$ and $\vec{B}$, and let $B_a^*, B_a^+, \Delta_a, M_a, S_j$ be as above (with convention $M_0 := 0$, $S_1 := 1$ when $j = 1$). For any term $w = g(\vec{w}_0;\dots;\vec{w}_q)$ with $q = \mathrm{lev}(g) \ge j$ and $D_{\le c}(w) < B_c^+$ for all $c < j$, define for each $a \in \{1, \dots, j-1\}$ the potential
$$I_a(w) := D_{\le a}(w) + \Delta_a\,\rho_{B_0^+,\dots,B_{a-1}^+}(w).$$
(When $j = 1$, there are no $I_a$ constraints.)

**Claim (Inner induction on $r_0 := \rho_{\vec{B}^+}(t)$).** For every term $t = f(\vec{u}_0;\dots;\vec{u}_j)$ with $\mathrm{lev}(f) = j$, all arguments in $\mathrm{NF}(\mathcal{R})$, $D_{\le 0}(t) < B_0^+$, and $I_a(t) < B_a^*$ for all $a \in \{1,\dots,j-1\}$, we have
$$\mathrm{dh}(t, \to_{\mathrm{i}}^{\mathcal{R}}) \le S_j \cdot (\ell + 1)^{\rho_{\vec{B}^+}(t)}.$$

Once the Claim is proved, any initial $t$ with $D_{\le a}(t) < B_a$ satisfies $D_{\le 0}(t) < B_0 = B_0^+$ and, for each $a \in \{1,\dots,j-1\}$ sequentially, $D_{\le a'}(t) < B_{a'} \le B_{a'}^+$ for $a' < a$ so $\rho_{B_0^+,\dots,B_{a-1}^+}(t) < \Omega_a(B_0^+,\dots,B_{a-1}^+)$ and hence $I_a(t) < B_a + \Delta_a \Omega_a(B_0^+,\dots,B_{a-1}^+) \le B_a^*$. Then $\mathrm{dh}(t, \to_{\mathrm{i}}^{\mathcal{R}}) \le S_j (\ell+1)^{\rho_{\vec{B}^+}(t)} \le S_j (\ell+1)^{\Omega_j(\vec{B}^+)} = M_j(\vec{B})$.

*Proof of Claim.* If $t \in \mathrm{NF}(\mathcal{R})$, then $\mathrm{dh}(t, \to_{\mathrm{i}}^{\mathcal{R}}) = 0 \le S_j(\ell+1)^{r_0}$. Otherwise, because all arguments of $t$ lie in $\mathrm{NF}(\mathcal{R})$, every innermost reduction from $t$ begins with a root step $t = l\sigma \to_{\mathcal{R}} r\sigma$ for some rule $l \to r \in \mathcal{R}$ (and since $l \in \mathcal{B}$, every $x \in \mathrm{Var}(l)$ satisfies $\sigma(x) \in \mathrm{NF}(\mathcal{R})$).

First handle $r_0 = 0$: then $\mathrm{rk}(f) = 0$ and $\mathrm{dp}(u) = 0$ for all non-safe arguments $u$ of $t$. Since $l \succ_{\mathrm{epo}^\star_K} r$, no defined symbol $g$ can appear in $r$: $\mathrm{lev}(g) < j$ or $f \succ g$ forces $\mathrm{rk}(g) < \mathrm{rk}(f) = 0$ (impossible), and $f \sim g$ forces some non-safe argument of $l$ to satisfy $s_{d,i} \triangleright_{/\sim} t_{d,i}$, giving $\mathrm{dp}(s_{d,i}\sigma) \ge 1$ (impossible). Hence $r \in T(\mathcal{C}, \mathcal{V})$, so by Lemma 2.2(2), $r\sigma \in \mathrm{NF}(\mathcal{R})$, and $\mathrm{dh}(t, \to_{\mathrm{i}}^{\mathcal{R}}) = 1 \le S_j(\ell+1)^0$.

Now assume $r_0 \ge 1$, and fix any matching rule $l \to r \in \mathcal{R}$ with $t = l\sigma$.

**Subclaim A (Subterms of effective tier $\le c < j$).** For every $c \in \{1, \dots, j-1\}$ and every subterm $u$ of $r$ with $\mathrm{etier}_{\tau_l}(u) \le c$:
1. $\mathrm{dh}(u\sigma, \to_{\mathrm{i}}^{\mathcal{R}}) \le |u| \cdot M_c(B_0^+, \dots, B_{c-1}^+)$;
2. for every normal form $v \in \mathrm{NF}(\mathcal{R})$ with $u\sigma \to_{\mathrm{i}}^{\mathcal{R},!} v$, we have $\mathrm{dp}(v) \le D_{\le c}(l\sigma) + |u|(\ell M_c + 1) \le D_{\le c}(l\sigma) + \Delta_c$.

*Proof of Subclaim A.* Structural induction on $u$ (note $u$ is a subterm of $r$, so $|u| \le |r| \le \ell$ and every defined subterm of $u$ obeys Lemma 2.1).
- If $u = x \in \mathcal{V}$: $\tau_l(x) = \mathrm{etier}_{\tau_l}(x) \le c$, so $x$ occurs in tier $\le c$ of $l$. Since $\sigma(x) \in \mathrm{NF}(\mathcal{R})$, $\mathrm{dh}(x\sigma) = 0 \le |x| M_c$, and $\mathrm{dp}(x\sigma) \le D_{\le c}(l\sigma) \le D_{\le c}(l\sigma) + |x|(\ell M_c + 1)$.
- If $u = \mathrm{c}(u_1,\dots,u_m)$ with $\mathrm{c} \in \mathcal{C}$: each $u_i$ has $\mathrm{etier}_{\tau_l}(u_i) \le c$. By IH, $\mathrm{dh}(u\sigma) = \sum_{i=1}^m \mathrm{dh}(u_i\sigma) \le (\sum_{i=1}^m |u_i|) M_c \le |u| M_c$. For any $v$ with $u\sigma \to_{\mathrm{i}}^{\mathcal{R},!} v$, we have $v = \mathrm{c}(v_1,\dots,v_m)$ with $u_i\sigma \to_{\mathrm{i}}^{\mathcal{R},!} v_i$; if $m = 0$, $\mathrm{dp}(v) = 0 \le D_{\le c}(l\sigma)$, else $\mathrm{dp}(v) = 1 + \max_i \mathrm{dp}(v_i) \le D_{\le c}(l\sigma) + 1 + (\max_i |u_i|)(\ell M_c + 1) \le D_{\le c}(l\sigma) + |u|(\ell M_c + 1)$.
- If $u = h(\vec{u}_0;\dots;\vec{u}_q)$ with $h \in \mathcal{D}$ and $q = \mathrm{lev}(h)$: since $\mathrm{etier}_{\tau_l}(u) = \max(q, \max_{w \in \vec{u}_q} \mathrm{etier}_{\tau_l}(w)) \le c$, we have $q \le c \le j - 1$ and $\mathrm{etier}_{\tau_l}(w) \le c$ for all $w \in \vec{u}_q$; by (TC), $\mathrm{etier}_{\tau_l}(w) \le a < q \le c$ for all $a < q$ and $w \in \vec{u}_a$.
  Consider any innermost reduction of $u\sigma$ to a normal form $v$: first each argument $w\sigma$ reduces to some normal form $w' \in \mathrm{NF}(\mathcal{R})$, and then $h(\vec{w}')$ reduces to $v$ in $s_{\mathrm{root}}$ steps.
  Let us bound $D_{\le a}(h(\vec{w}')) < B_a^+$ for every $a \in \{0, \dots, q-1\}$:
  - For $a = 0$: by Lemma 2.1(3), every $w \in \vec{u}_0$ satisfies $l \succ^\#_0 w$, so by Lemma 2.2(3), $w' = w\sigma$ and $\mathrm{dp}(w') \le D_{\le 0}(l\sigma) < B_0^+$.
  - For $a \in \{1, \dots, q-1\}$: by IH on $w \in \vec{u}_a$ (since $\mathrm{etier}_{\tau_l}(w) \le a$ and $|w| < |u| \le \ell$), $\mathrm{dp}(w') \le D_{\le a}(l\sigma) + |w|(\ell M_a + 1) \le D_{\le a}(l\sigma) + \Delta_a \le I_a(l\sigma) + \Delta_a < B_a^* + \Delta_a = B_a^+$.
  (Notice $D_{\le a}(l\sigma) \le I_a(l\sigma) < B_a^*$ holds by the Claim hypothesis for all $a \in \{1,\dots,j-1\}$!)
  Thus by the **outer induction hypothesis** at level $q \le c < j$ applied to $(B_0^+, \dots, B_{q-1}^+)$, we have $s_{\mathrm{root}} \le M_q(B_0^+,\dots,B_{q-1}^+) \le M_c(B_0^+,\dots,B_{c-1}^+)$ (using Lemma 3.1(2)).
  Therefore $\mathrm{dh}(u\sigma) \le \sum_{w} |w| M_c + M_c = |u| M_c$.
  For depth: if $h(\vec{w}') \in \mathrm{NF}(\mathcal{R})$, then $v = h(\vec{w}')$ has $\mathrm{dp}(v) \le 1 + \max(\{D_{\le c}(l\sigma)\} \cup \{\mathrm{dp}(w')\}) \le D_{\le c}(l\sigma) + |u|(\ell M_c + 1)$ (using $1 \le \ell M_c + 1$); otherwise $s_{\mathrm{root}} \le M_c$ steps each add at most $\ell$ to depth (Lemma 2.2(1)), giving $\mathrm{dp}(v) \le \max(\{D_{\le c}(l\sigma)\} \cup \{\mathrm{dp}(w')\}) + \ell M_c \le D_{\le c}(l\sigma) + (\max_w |w|)(\ell M_c + 1) + \ell M_c \le D_{\le c}(l\sigma) + |u|(\ell M_c + 1)$ (with $\max \emptyset := 0$ if $\mathrm{ar}(h) = 0$). Finally $|u| \le \ell$ yields $|u|(\ell M_c + 1) \le \Delta_c$. *End of Subclaim A.*

**Subclaim B (Step bound for all subterms of $r$).** For every subterm $u$ of $r$,
$$\mathrm{dh}(u\sigma, \to_{\mathrm{i}}^{\mathcal{R}}) \le |u| \cdot S_j \cdot (\ell + 1)^{r_0 - 1}.$$

*Proof of Subclaim B.* Structural induction on $u$.
- $u \in \mathcal{V}$: $\mathrm{dh}(u\sigma) = 0$.
- $u = \mathrm{c}(u_1,\dots,u_m)$ ($\mathrm{c} \in \mathcal{C}$): $\mathrm{dh}(u\sigma) = \sum_{i=1}^m \mathrm{dh}(u_i\sigma) \le (\sum_i |u_i|) S_j (\ell+1)^{r_0 - 1} \le |u| S_j (\ell+1)^{r_0 - 1}$.
- $u = h(\vec{u}_0;\dots;\vec{u}_q)$ with $h \in \mathcal{D}$ and $q = \mathrm{lev}(h) \le j - 1$: first evaluate all arguments $w\sigma$ to normal forms $w' \in \mathrm{NF}(\mathcal{R})$. By IH, the argument evaluations take at most $(\sum_w |w|) S_j (\ell+1)^{r_0 - 1}$ steps. For each $a \in \{0,\dots,q-1\}$ and $w \in \vec{u}_a$: if $a = 0$, Lemma 2.1(3) and Lemma 2.2(3) give $\mathrm{dp}(w') \le D_{\le 0}(l\sigma) < B_0^+$; if $a \ge 1$, Lemma 2.1(1) gives $\mathrm{etier}_{\tau_l}(w) \le a$, so Subclaim A gives $\mathrm{dp}(w') \le D_{\le a}(l\sigma) + \Delta_a < B_a^* + \Delta_a = B_a^+$. By outer IH at level $q \le j - 1$, $\mathrm{dh}(h(\vec{w}')) \le M_q(B_0^+,\dots,B_{q-1}^+) \le M_{j-1}(B_0^+,\dots,B_{j-2}^+) \le S_j \le S_j (\ell+1)^{r_0 - 1}$. Summing gives $\mathrm{dh}(u\sigma) \le |u| S_j (\ell+1)^{r_0 - 1}$.
- $u = g(\vec{u}_0;\dots;\vec{u}_j)$ with $g \in \mathcal{D}$ and $\mathrm{lev}(g) = j$: first evaluate all arguments $w\sigma$ to normal forms $w' \in \mathrm{NF}(\mathcal{R})$ (taking at most $(\sum_w |w|) S_j (\ell+1)^{r_0 - 1}$ steps by IH). Since $l \succ_{\mathrm{epo}^\star_K} r$, either $f \succ g$ or $f \sim g$. We verify sequentially for $b = 0, 1, \dots, j - 1, j$ that $g(\vec{w}')$ preserves the Claim invariants and satisfies $\rho_{\vec{B}^+}(g(\vec{w}')) \le r_0 - 1$:
  - **Base $b = 0$:** By Lemma 2.1(3) and Lemma 2.2(3), every $w \in \vec{u}_0$ gives $\mathrm{dp}(w') \le D_{\le 0}(l\sigma) < B_0^+$, so $D_{\le 0}(g(\vec{w}')) \le D_{\le 0}(l\sigma) < B_0^+$.
  - **Case $f \succ g$ ($\mathrm{rk}(g) \le \mathrm{rk}(f) - 1$):** For $b = 1, \dots, j-1$ sequentially, we already know $D_{\le c}(g(\vec{w}')) < B_c^+$ for all $c < b$. Because $\mathrm{rk}(g) \le \mathrm{rk}(f) - 1$ and the tier sum for $g(\vec{w}')$ is at most $\prod_{c=0}^{b-1}(B_c^+)^\ell - 1$, we have $\rho_{B_0^+,\dots,B_{b-1}^+}(g(\vec{w}')) \le \rho_{B_0^+,\dots,B_{b-1}^+}(l\sigma) - 1$. Meanwhile, for every $c \in \{1,\dots,b\}$ and $w \in \vec{u}_c$, Lemma 2.1(1) gives $\mathrm{etier}_{\tau_l}(w) \le c$, so Subclaim A gives $\mathrm{dp}(w') \le D_{\le c}(l\sigma) + \Delta_c \le D_{\le b}(l\sigma) + \Delta_b$ (since $M_c \le M_b$ by Lemma 3.1(2)). Thus $D_{\le b}(g(\vec{w}')) \le D_{\le b}(l\sigma) + \Delta_b$, and therefore
    $$I_b(g(\vec{w}')) \le (D_{\le b}(l\sigma) + \Delta_b) + \Delta_b\bigl(\rho_{B_0^+,\dots,B_{b-1}^+}(l\sigma) - 1\bigr) = I_b(l\sigma) < B_b^*,$$
    which also yields $D_{\le b}(g(\vec{w}')) \le I_b(g(\vec{w}')) < B_b^* \le B_b^+$. At $b = j$, the exact same rank drop gives $\rho_{\vec{B}^+}(g(\vec{w}')) \le \rho_{\vec{B}^+}(l\sigma) - 1 = r_0 - 1$.
  - **Case $f \sim g$ ($\mathrm{rk}(g) = \mathrm{rk}(f)$, dropping at tier $d \in \{0,\dots,j-1\}$):** When the derivation of $l \succ^{\mathrm{oc}} r$ reaches the subterm $u = g(\vec{u}_0;\dots;\vec{u}_j)$, it still has the same basic left-hand side $l$; rule (1) is impossible because $g \in \mathcal{D}$, rule (2) because $g \notin \mathcal{C}$, and rule (3) because $f \not\succ g$, so rule (4) must apply to $l \succ^{\mathrm{oc}} u$.
    - For $c \in \{0,\dots,d-1\}$: $|\vec{u}_c| = |\vec{s}_c|$ and $u_{c,i} \sim s_{c,i}$, so $w' = u_{c,i}\sigma \in \mathrm{NF}(\mathcal{R})$ (Lemma 2.2(2)) and $\mathrm{dp}(w') = \mathrm{dp}(s_{c,i}\sigma) < B_c^+$.
    - At tier $d$: there is $i < \min(|\vec{s}_d|, |\vec{u}_d|)$ with $\mathrm{dp}(u_{d,i'}\sigma) = \mathrm{dp}(s_{d,i'}\sigma)$ for $i' < i$, $\mathrm{dp}(u_{d,i}\sigma) \le \mathrm{dp}(s_{d,i}\sigma) - 1$, and $\mathrm{dp}(u_{d,i'}\sigma) \le D_{\le d}(l\sigma) < B_d^+$ for $i' > i$ (all constructor terms, hence in $\mathrm{NF}(\mathcal{R})$ by Lemma 2.2(2)). In base $B_d^+$ of length $\ell$ (since $|\vec{u}_d| \le \ell$ and $\sum_{i'=i+1}^{\ell-1} (B_d^+)^{\ell-1-i'}(B_d^+-1) = (B_d^+)^{\ell-1-i} - 1$), tier $d$ strictly decreases by at least $1$.
    - For $b \in \{1,\dots,d-1\}$: $D_{\le b}(g(\vec{w}')) = D_{\le b}(l\sigma)$ and $\rho_{B_0^+,\dots,B_{b-1}^+}(g(\vec{w}')) = \rho_{B_0^+,\dots,B_{b-1}^+}(l\sigma)$, so $I_b(g(\vec{w}')) = I_b(l\sigma) < B_b^*$.
    - For $b = d$ (if $d \ge 1$): $D_{\le d}(g(\vec{w}')) \le D_{\le d}(l\sigma)$ (no defined symbols at tier $d$!) and $\rho_{B_0^+,\dots,B_{d-1}^+}(g(\vec{w}')) = \rho_{B_0^+,\dots,B_{d-1}^+}(l\sigma)$, so $I_d(g(\vec{w}')) \le I_d(l\sigma) < B_d^*$.
    - For $b \in \{d+1,\dots,j-1\}$ sequentially: tiers $0,\dots,d-1$ match, $\mathrm{rk}(g) = \mathrm{rk}(f)$, tier $d$ strictly dropped in base $B_d^+$, and all digits in tiers $d+1,\dots,b-1$ are $< B_c^+$ by the previous step, so $\rho_{B_0^+,\dots,B_{b-1}^+}(g(\vec{w}')) \le \rho_{B_0^+,\dots,B_{b-1}^+}(l\sigma) - 1$. Meanwhile, for every $c \in \{d+1,\dots,b\}$ and $w \in \vec{u}_c$, Lemma 2.1(1) and Subclaim A give $\mathrm{dp}(w') \le D_{\le c}(l\sigma) + \Delta_c \le D_{\le b}(l\sigma) + \Delta_b$, so $D_{\le b}(g(\vec{w}')) \le D_{\le b}(l\sigma) + \Delta_b$. Hence $I_b(g(\vec{w}')) \le (D_{\le b}(l\sigma) + \Delta_b) + \Delta_b(\rho_{B_0^+,\dots,B_{b-1}^+}(l\sigma) - 1) = I_b(l\sigma) < B_b^*$.
    - At $b = j$: tiers $0,\dots,d-1$ match, $\mathrm{rk}(g) = \mathrm{rk}(f)$, tier $d$ strictly dropped in base $B_d^+$, and all digits in tiers $0,\dots,j-1$ are $< B_c^+$, so $\rho_{\vec{B}^+}(g(\vec{w}')) \le \rho_{\vec{B}^+}(l\sigma) - 1 = r_0 - 1$.
  In both cases ($f \succ g$ and $f \sim g$), the inner IH yields $\mathrm{dh}(g(\vec{w}')) \le S_j(\ell+1)^{r_0 - 1}$. Summing with the argument evaluations gives $\mathrm{dh}(u\sigma) \le (\sum_w |w|) S_j (\ell+1)^{r_0 - 1} + S_j(\ell+1)^{r_0 - 1} = |u| S_j(\ell+1)^{r_0 - 1}$. *End of Subclaim B.*

Applying Subclaim B to $u = r$ (with $|r| \le \ell$ and $S_j(\ell+1)^{r_0-1} \ge 1$) yields:
$$\mathrm{dh}(t, \to_{\mathrm{i}}^{\mathcal{R}}) \le 1 + \max_{t \to r\sigma} \mathrm{dh}(r\sigma, \to_{\mathrm{i}}^{\mathcal{R}}) \le 1 + \ell S_j (\ell+1)^{r_0 - 1} \le (\ell+1) S_j (\ell+1)^{r_0 - 1} = S_j (\ell+1)^{r_0}.$$
This completes the inner induction, the Claim, and Theorem 3.2. $\square$

### Elementary Tower Bound on $M_K$

Define $\mathrm{lg}(x) := \min\{m \in \mathbb{N} : 2^m \ge x\}$ for $x \ge 1$, and $\mathrm{lg}^{(0)}(x) := x$, $\mathrm{lg}^{(t+1)}(x) := \mathrm{lg}(\max(1, \mathrm{lg}^{(t)}(x)))$. We record the elementary inequalities (all valid for integers):
- (T1) $2_a(\mathrm{lg}^{(a)}(x)) \ge x$ ($a \ge 0, x \ge 1$), $\mathrm{lg}^{(c)}(2_c(u)) = u$ ($c \ge 1, u \ge 0$), and $\mathrm{lg}^{(i)}(B) \le B$ ($i \ge 0, B \ge 1$).
- (T2) $2^m \cdot 2_a(u) \le 2_a(u + m)$ for all $a \ge 2, m \ge 0, u \ge 0$. *(Proof: for $a = 2$, $m + 2^u \le 2^m 2^u = 2^{u+m}$ since $2^m - 1 \ge m$ and $2^u \ge 1$; for $a \ge 3$, $m + 2_{a-1}(u) \le 2^m 2_{a-1}(u) \le 2_{a-1}(u + m)$ by IH.)*
- (T3) $2_a(u) \cdot 2_a(v) \le 2_a(u + v + 1)$ for all $a \ge 1, u \ge 0, v \ge 0$. *(Proof: for $a = 1$, $2^{u+v} \le 2^{u+v+1}$; for $a \ge 2$, $2_{a-1}(u) + 2_{a-1}(v) \le 2 \cdot 2_{a-1}(u+v) \le 2_{a-1}(u+v+1)$ using (T2) for $a \ge 3$ and $2 \cdot 2^w = 2^{w+1}$ for $a = 2$.)*
- (T4) $(2_c(x))^\ell \le 2_c(\ell x)$ for all $c \ge 1, x \ge 2, \ell \ge 2$. *(Proof: for $c = 1$, equality; for $c \ge 2$, $\ell \cdot 2_{c-1}(x) \le 2^\ell \cdot 2_{c-1}(x) \le 2_{c-1}(x + \ell) \le 2_{c-1}(\ell x)$ since $x, \ell \ge 2 \implies x + \ell \le \ell x$.)*
- (T5) $2\ell \le 2^\ell$ and $2\ell^2 \le 2^{2\ell}$ for all $\ell \ge 2$.

For $j \ge 1$ and $2 \le B_0 \le \dots \le B_{j-1}$, set
$$Q_j(B_0, \dots, B_{j-1}) := B_0^\ell + \sum_{i=1}^{j-1} \mathrm{lg}^{(i)}(B_i) \ge 2^2 = 4.$$

**Lemma 3.3 (No tower collapse).** For every $j \in \{1, \dots, K\}$, there exists a constant $C_j \ge 1$ (depending only on $j, \ell, R_{\max}$) such that for all $2 \le B_0 \le \dots \le B_{j-1}$,
$$M_j(B_0, \dots, B_{j-1}) \le 2_j\bigl(C_j \cdot Q_j(B_0, \dots, B_{j-1})\bigr).$$

*Proof.* Induction on $j$. For $j = 1$, $M_1(B_0) = (\ell+1)^{(R_{\max}+1)B_0^\ell} \le 2^{(\ell+1)(R_{\max}+1)B_0^\ell} = 2_1(C_1 Q_1)$ with $C_1 = (\ell+1)(R_{\max}+1)$.

For $j \ge 2$, assume $C_1 \le \dots \le C_{j-1}$ work for $a = 1,\dots,j-1$, and abbreviate $Q_a := Q_a(B_0,\dots,B_{a-1})$ (note $4 \le Q_1 \le \dots \le Q_j$). We prove by inner induction on $a = 0, \dots, j-1$ that there exist constants $1 = K_0 \le K_1 \le \dots \le K_{j-1}$ (depending only on $a, \ell, R_{\max}, C_1, \dots, C_a$) with $B_a^+ \le 2_a(K_a Q_{a+1})$ and (for $a \ge 1$) $M_a \le 2_a(K_a Q_a)$:
- For $a = 0$: $B_0^+ = B_0 \le B_0^\ell = Q_1 = 2_0(1 \cdot Q_1)$.
- For $a \ge 1$: by inner IH and (T1), $\mathrm{lg}^{(c)}(B_c^+) \le K_c Q_{c+1} \le K_{a-1} Q_a$ for $c \in \{1,\dots,a-1\}$, and $(B_0^+)^\ell = B_0^\ell \le Q_a$. Thus $Q_a(B_0^+,\dots,B_{a-1}^+) \le (1 + (a-1)K_{a-1}) Q_a$. By outer IH at $a$, $M_a \le 2_a(A_a Q_a)$ with $A_a := C_a(1 + (a-1)K_{a-1})$. Using (T5) and (T2) (and $Q_a \ge 4$), $\Delta_a = \ell(\ell M_a + 1) \le 2\ell^2 M_a \le 2^{2\ell} \cdot 2_a(A_a Q_a) \le 2_a((A_a + \ell)Q_a)$. By (T4) (since $K_c Q_{c+1} \ge 4$) and (T3) applied $a$ times,
  $$\Omega_a(B_0^+,\dots,B_{a-1}^+) = (R_{\max}+1)B_0^\ell \prod_{c=1}^{a-1}(B_c^+)^\ell \le 2_a(R_{\max}+1) \cdot 2_a(Q_a) \cdot \prod_{c=1}^{a-1} 2_a(\ell K_{a-1} Q_a) \le 2_a(O_a Q_a)$$
  with $O_a := R_{\max} + a + 2 + (a-1)\ell K_{a-1}$. By (T1), $B_a \le 2_a(\mathrm{lg}^{(a)}(B_a)) \le 2_a(Q_{a+1})$; also $B_{a-1}^+ \le 2_a(K_{a-1} Q_{a+1})$, and $\Delta_a \Omega_a \le 2_a((A_a + \ell + O_a + 1)Q_{a+1})$ by (T3). Letting $T_a := \max(K_{a-1}, A_a + \ell + O_a + 1)$ and $K_a := T_a + 1$ (since $3 \le 2^2$ and $Q_{a+1} \ge 4 \ge 2$), $B_a^+ = \max(B_a, B_{a-1}^+) + \Delta_a \Omega_a + \Delta_a \le 3 \cdot 2_a(T_a Q_{a+1}) \le 2_a(T_a Q_{a+1} + 2) \le 2_a(K_a Q_{a+1})$, and $A_a \le K_a$ gives $M_a \le 2_a(K_a Q_a)$.

Finally, for $M_j = S_j \cdot (\ell+1)^{\Omega_j(\vec{B}^+)}$: by (T5), (T2), and $Q_j \ge 4$, $S_j = \ell M_{j-1} + 1 \le 2^\ell \cdot 2_{j-1}(K_{j-1} Q_j) \le 2_j((K_{j-1} + \ell)Q_j)$. By (T4) and (T3) (in $2_{j-1}(\cdot)$, since $j - 1 \ge 1$), $\Omega_j(\vec{B}^+) \le 2_{j-1}(O_j Q_j)$ with $O_j := R_{\max} + j + 2 + (j-1)\ell K_{j-1}$. Therefore
$$(\ell+1)^{\Omega_j(\vec{B}^+)} \le 2^{(\ell+1)\cdot 2_{j-1}(O_j Q_j)} \le 2^{2^{\ell+1}\cdot 2_{j-1}(O_j Q_j)} \le 2^{2_{j-1}(O_j Q_j + \ell + 1)} = 2_j(O_j Q_j + \ell + 1) \le 2_j((O_j + \ell)Q_j),$$
using $(\ell+1) \cdot 2_{j-1}(u) \le 2^{\ell+1} \cdot 2_{j-1}(u) \le 2_{j-1}(u + \ell + 1)$ (equality on $2^{\ell+1} \cdot 2^u = 2^{u+\ell+1}$ for $j=2$, and (T2) for $j \ge 3$). Multiplying by $S_j$ via (T3) yields $M_j(\vec{B}) \le 2_j((K_{j-1} + O_j + 2\ell + 1)Q_j) = 2_j(C_j Q_j)$. $\square$

### Proof of Theorem 1

For any basic term $t = f(\vec{u}) \in \mathcal{B}$ with $|t| \le n$, set $B := \max(2, n)$ and $j := \mathrm{lev}(f) \le K$. Every argument $u$ of $t$ has $\mathrm{dp}(u) < |t| \le B$. By Theorem 3.2, Lemma 3.3, and (T1) ($Q_j(B,\dots,B) = B^\ell + \sum_{i=1}^{j-1}\mathrm{lg}^{(i)}(B) \le j B^\ell \le K B^\ell$),
$$\mathrm{dh}(t, \to_{\mathrm{i}}^{\mathcal{R}}) \le M_j(B,\dots,B) \le 2_j(C_j K B^\ell) \le 2_K(C^* B^\ell)$$
where $C^* := K \max_{1 \le j \le K} C_j$. Thus $\mathrm{rc}^{\mathrm{i}}_{\mathcal{R}}(n) \le 2_K(O(n^\ell))$.

For *RTA 2011* Definition 6.1 and Theorem 6.2 (term graph rewriting, Avanzini–Moser *RTA 2010*): starting from $f(v)$ of size $n = |f(v)|$, maintain a shared term graph (DAG) representation. Each innermost step increases DAG size by at most $O(1)$ (replacing one redex root with a shared copy of $r$), so after $i \le 2_K(p(n))$ steps the DAG has size $s = O(n + 2_K(p(n))) = O(2_K(p(n)))$ (for $p(n) = C^* (\max(2,n))^\ell$). Finding an innermost redex (including checking any non-linear equalities via memoized DAG equality), firing one rule, and finally checking the fixed finite set of non-accepting patterns $P$ each take time $\mathrm{poly}(s) \le (2_K(p(n)))^c$ for a fixed constant $c \ge 1$ depending only on $\mathcal{R}$ and $P$. Total time (nondeterministically choosing an innermost redex, or deterministically if $\mathcal{R}$ is confluent) is at most
$$2_K(p(n)) \cdot (2_K(p(n)))^c = (2_K(p(n)))^{c+1} \le 2_K\bigl((c+1)p(n)\bigr)$$
by (T4). Hence every relation computed by $\mathcal{R}$ lies in $\mathrm{NTIME}(2_K(\mathrm{poly}(n)))$, and every function computed by a confluent $\mathcal{R}$ lies in $\mathrm{FDTIME}(2_K(\mathrm{poly}(n)))$. $\square$

---

## 4. Theorem 2: Completeness for $\mathrm{FDTIME}(2_K(\mathrm{poly}(n)))$

Fix $K \ge 1$ and any function $f : \Sigma^* \to \Sigma^*$ in $\mathrm{FDTIME}(2_K(\mathrm{poly}(n)))$. By standard tape simulation (quadratic slowdown preserves $\mathrm{FDTIME}(2_K(\mathrm{poly}(n)))$ by (T4)), let $M = (Q, \Sigma, \Gamma, \delta, q_0, q_{\mathrm{halt}}, \sqcup)$ be a deterministic Turing machine with a single work tape (alphabet $\Gamma \supseteq \Sigma \cup \{\sqcup\}$) and a write-only output tape (alphabet $\Sigma$), halting on every input $w \in \Sigma^*$ in time $T(|w|) \le 2_K(p_0(|w|))$ for a polynomial $p_0$.

Modify $M$ to a machine $M'$ that, instead of halting, enters a fresh state $q_{\mathrm{rev}}$ which pops symbols from the output stack `O` (which holds $f(w)^R$) onto a second stack `O2` (yielding $f(w)$ in forward order), then enters `q_halt` and self-loops forever. Since $|O| \le T(|w|)$, $M'$ reaches `q_halt` with `O2 = f(w)` in at most $2T(|w|) + 2 \le 2_K(p_0(|w|) + 2)$ steps (using $4 \cdot 2_K(x) \le 2_K(x+2)$ from (T2) and $2_K(x) \ge 1$). Choose integers $a, b, d \ge 1$ such that
$$p_0(n) + 2 \le a n^d + b \le a \cdot n(n+1)^{d-1} + b \qquad \text{for all } n \ge 0$$
(note $n = 0$ gives $b \ge p_0(0) + 2$, and for $n \ge 1$, $n(n+1)^{d-1} \ge n^d$).

### Signature and Precedence

Constructors $\mathcal{C}$:
- Unary numerals: `0` (arity $0$), `S` (arity $1$).
- Tape/input strings: `e` (arity $0$), `B_c` (arity $1$) for every $c \in \Gamma$. (Input $w = w_1\cdots w_n \in \Sigma^*$ is encoded as $B_{w_1}(\cdots B_{w_n}(e)\cdots)$.)
- TM configurations: `cfg` (arity $5$), states $q \in Q \cup \{q_{\mathrm{rev}}, q_{\mathrm{halt}}\}$ (arity $0$).

Defined symbols $\mathcal{D}$ (levels, tier sizes, and precedence ranks):
- **If $K = 1$:**
  - `step` (`lev=1`, tiers `(0; 1)`, `rk=0`), `projO2` (`lev=1`, tiers `(0; 1)`, `rk=0`),
  - `sim1` (`lev=1`, tiers `(d+1; 1)`, `rk=1`),
  - `run` (`lev=1`, tiers `(d+1; 0)`, `rk=2`).
- **If $K \ge 2$:**
  - `ed` (`lev=1`, tiers `(d+1; 1)`, `rk=1`), `clock1` (`lev=1`, tiers `(1; 0)`, `rk=2`),
  - for each $p \in \{2, \dots, K-1\}$: `step_p` (`lev=p`, tiers `(0,...,0,1; 1)`, `rk=2p-1`), `clock_p` (`lev=p`, tiers `(1,0,...,0; 0)`, `rk=2p`),
  - `step` (`lev=K`, tiers `(0,...,0; 1)`, `rk=2K-1`), `projO2` (`lev=K`, tiers `(0,...,0; 1)`, `rk=2K-1`),
  - `sim` (`lev=K`, tiers `(0,...,0,1; 1)`, `rk=2K`),
  - `run` (`lev=K`, tiers `(1,0,...,0; 0)`, `rk=2K+1`).

Every defined symbol satisfies $\mathrm{lev}(g) > \mathrm{lev}(h) \implies \mathrm{rk}(g) > \mathrm{rk}(h)$ and $g \succ c$ for all $c \in \mathcal{C}$.

### Rewrite Rules

1. **Exponential clock `ed(x_0,...,x_{d-1}, n; z)`** (for $K \ge 2$):
   - Base: `ed(e,...,e, n; z) -> S^{2^b}(z)`.
   - Carry ($i \in \{0,\dots,d-2\}$, every $c \in \Gamma$):
     `ed(x_0,...,x_{i-1}, B_c(x_i), e,...,e, n; z) -> ed(x_0,...,x_{i-1}, x_i, n,...,n, n; z)`.
   - Innermost ($i = d - 1$, every $c \in \Gamma$):
     `ed(x_0,...,x_{d-2}, B_c(x_{d-1}), n; z) -> ed^{(2^a)}(x_0,...,x_{d-1}, n; z)`,
     where $h^{(m)}(u; z)$ denotes $m$-fold safe nesting $h(u; h(u; \cdots h(u; z)\cdots))$.
   - `clock1(x) -> ed(x,...,x, x; 0)`.

   **Exact value lemma:** For strings $x_0,\dots,x_{d-1}, n$ of lengths $m_0,\dots,m_{d-1}, N$, `ed(x_0,...,x_{d-1}, n; z)` normalizes to $S^E(z)$ where
   $$E = 2^{b + a \cdot L(m_0,\dots,m_{d-1}; N)}, \qquad L(m_0,\dots,m_{d-1}; N) := m_{d-1} + \sum_{i=0}^{d-2} m_i \cdot N \cdot (N+1)^{d-2-i}.$$
   *Proof.* Induct lexicographically on $(m_0,\dots,m_{d-1})$. At $(0,\dots,0)$, $L = 0$ and the base adds $2^b = 2^{b + a\cdot 0}$. At an innermost step ($m_{d-1} \ge 1$), $L$ drops by $1$, and by induction on nesting depth $k$, `ed^{(k)}(x'; z)` adds $k \cdot \Delta(x')$ to $z$ (since the recursive addition is independent of $z$); thus `ed^{(2^a)}(x'; z)` adds $2^a \cdot 2^{b + a(L-1)} = 2^{b + aL}$. At a carry step $i \le d - 2$ ($m_i \ge 1, m_{i+1} = \dots = m_{d-1} = 0$), replacing $(m_i, 0,\dots,0)$ with $(m_i-1, N,\dots,N)$ changes $L$ by
   $$-N(N+1)^{d-2-i} + N + \sum_{k=i+1}^{d-2} N^2(N+1)^{d-2-k} = -N(N+1)^r + N\bigl(1 + (N+1)^r - 1\bigr) = 0$$
   (writing $r = d - 2 - i$). At $m_0 = \dots = m_{d-1} = N$, $L(N,\dots,N; N) = N\bigl(1 + \sum_{j=0}^{d-2} N(N+1)^j\bigr) = N(N+1)^{d-1}$. Hence `clock1(w)` normalizes to $S^{2^{a n(n+1)^{d-1} + b}}(0) \ge S^{2^{p_0(n)+2}}(0)$ for all $n = |w| \ge 0$! $\square$

2. **Tower steppers `step_p`, `clock_p`** (for $p = 2, \dots, K - 1$):
   - `step_p(0; z) -> S(z)`, `step_p(S(t); z) -> step_p(t; step_p(t; z))`. (Adds $2^t$ to $z$ by induction on $t$.)
   - `clock_p(x) -> step_p(clock_{p-1}(x); 0)`. (Normalizes to $2_p(a n(n+1)^{d-1} + b)$.)

3. **Orthogonal TM transition `step` and projection `projO2`:**
   - One rule `step(cfg(q, L, R, O, O2)) -> cfg(q', L', R', O', O2')` for each transition of $M'$ (case-splitting on the top constructors of $R$—`e` for $\sqcup$ or `B_c(R)` for $c \in \Gamma$—and of $L$ for left moves, and of $O$ for `q_rev`), pushing onto `O` when $M'$ outputs a symbol in $\Sigma$.
   - `step(cfg(q_halt, L, R, O, O2)) -> cfg(q_halt, L, R, O, O2)`.
   - `projO2(cfg(q, L, R, O, O2)) -> O2`.

4. **Doubling iterator `sim` and entry point `run`:**
   - For $K \ge 2$:
     - `sim(0; c) -> step(c)`,
     - `sim(S(t); c) -> sim(t; sim(t; c))` (applies `step` exactly $2^t$ times by induction on $t$),
     - `run(x) -> projO2(sim(clock_{K-1}(x); cfg(q_0, e, x, e, e)))`.
     So `run(w)` applies `step` exactly $2_K(a n(n+1)^{d-1} + b) \ge 2_K(p_0(n) + 2) \ge 2T(n) + 2$ times to `cfg(q_0, e, w, e, e)` and projects `O2`, yielding the exact output $f(w)$!
   - For $K = 1$: `sim1` replaces `ed` directly on the safe argument `c` (base `sim1(e,...,e, n; c) -> step^{(2^b)}(c)`, same carry rules, innermost `sim1^{(2^a)}`), and `run(x_0,...,x_{d-1}, n) -> projO2(sim1(x_0,...,x_{d-1}, n; cfg(q_0, e, n, e, e)))` (or for unary input `run1(x) -> run(x,...,x, x)` at `rk=3`). It applies `step` exactly $2^{a n(n+1)^{d-1} + b} \ge 2T(n) + 2$ times and projects `O2`, yielding $f(w)$!

### Verification of $\mathrm{EPO}^\star_K$ Compatibility and Confluence

- **Compatibility:**
  - `ed` / `sim1`: Base satisfies `ed > S` (or `sim1 > step`), ending at `lhs ≻ z` (or `c`) by rule (1). Carry satisfies rule (4) at tier $0$, index $i$ (`B_c(x_i) ▷ x_i`), with earlier arguments identical and remaining tier-$0$ arguments `n` satisfying `lhs ≻^#_0 n`. Innermost satisfies rule (4) at tier $0$, index $d - 1$ (`B_c(x_{d-1}) ▷ x_{d-1}`), with `2^a`-fold nesting in safe tier $1$. (TC) holds because all tier-$0$ arguments on RHS are variables of tier $0$.
  - `clock1`: `clock1 > ed`; `x` in tier $0$ satisfies `clock1(x) ≻^#_0 x`; `0` in safe tier $1$ satisfies `clock1 > 0`.
  - `step_p` / `sim`: Base has `step_p > S` / `sim > step` and rule (1) on `z`/`c`. Step satisfies rule (4) at tier $p-1$ (resp. $K-1$), `S(t) ▷ t`, with recursive call in safe tier $p$ (resp. $K$). (TC) holds since $\tau(t) = p - 1$ (resp. $K - 1$).
  - `clock_p` ($2 \le p \le K - 1$): `clock_p > step_p` and `clock_p > clock_{p-1}`. The defined term `clock_{p-1}(x)` lies in tier $p - 1$ of `step_p`, has $\mathrm{etier}(clock_{p-1}(x)) = p - 1 \le p - 1$ (so (TC) holds!), and satisfies `clock_p(x) ≻^{oc} clock_{p-1}(x)` (since `clock_p > clock_{p-1}` and `clock_p(x) ≻^#_0 x`). Safe tier $p$ holds `0` (`clock_p > 0`).
  - `step`: RHS is a constructor term `cfg(...)` built from constructors and variables of LHS (`step > c` for all $c \in \mathcal{C}$, rule (1) on all variables). (TC) is vacuous.
  - `projO2`: rule (1) (`cfg(q,L,R,O,O2) ▷ O2`). (TC) is vacuous.
  - `run`: `run > projO2, sim, clock_{K-1}, cfg, q_0, e`; `clock_{K-1}(x)` lies in tier $K - 1$ of `sim` with $\mathrm{etier} = K - 1 \le K - 1$ ((TC) holds!), and `sim(...)` lies in safe tier $K$ of `projO2`.
- **Orthogonality / Confluence:** Every rule is a constructor rule, left-linear, and pairwise non-overlapping (base vs. carry vs. innermost of `ed`/`sim1` differ at the last non-`e` position; `B_c` rules differ by symbol $c$; `step` rules differ by state $q$ or top constructor of $L, R, O$; `step_p` and `sim` differ on `0` vs. `S`). By Rosen's theorem, $\mathcal{R}(f)$ is confluent, and by Theorem 1 it is innermost-terminating, so it computes the total function $f$ in the sense of *RTA 2011* Definition 6.1 (with empty non-accepting pattern set $P = \emptyset$ on domain $\Sigma^*$). $\square$

---

## 5. Mechanized Verification

We verified the syntactic checker, positive witness TRSs, adversarial collapse rejections, exact clock/TM executions, and invariant/ordinal checks with pure-integer, zero-float stdlib Python (AST self-audited):

Command: `.venv/bin/python -B -W error -u targets/avanzini-eguchi-moser-rta2011.123-epo-star-superexp/verify_epo_k.py` (exit `0`):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=['Add'] unops=['Not', 'USub'] fconsts=0 open_calls=1 nodes=8794
SUITE1_POSITIVE_TRS_PASS ['K=1,d=1:rules=9', 'K=1,d=2:rules=11', 'K=1,d=3:rules=13', 'K=2,d=1:rules=12', 'K=2,d=2:rules=14', 'K=2,d=3:rules=16', 'K=3,d=1:rules=15', 'K=3,d=2:rules=17', 'K=3,d=3:rules=19'] nested_lev2_lev1=OK nonlinear_lhs=OK
SUITE2_ADVERSARIAL_PASS rejected=['A1_lev2_in_tier1:TC_fail', 'A2_etier_bypass:TC_fail', 'A3_tier_inversion:TC_fail', 'A4_def_in_dec_tier:OC_fail', 'A5_ctor_in_tier0:OC_fail', 'A7_ctor_in_dec_tier1:OC_fail', 'A8_ctor_in_tier1_on_d0:OC_fail', 'A9_ctor_tier0_in_safe_h:OC_fail', 'A10_ground_ctor_in_tier1:OC_fail', 'A11_prefix_drop:OC_fail', 'A6_prec_inv:sig_err']
SUITE3_DERIVATIONS_PASS ed=['d=1,n=0:1', 'd=1,n=1:2', 'd=1,n=2:4', 'd=1,n=3:8', 'd=1,n=4:16', 'd=2,n=0:1', 'd=2,n=1:4', 'd=2,n=2:64', 'd=3,n=0:1', 'd=3,n=1:16'] tm_and_bounds=['K1,len=0:st=4', 'K1,len=1:st=7', 'K1,len=3:st=25', 'K2,len=0:clk1=1,st=9', 'K2,len=1:clk1=2,st=17', 'K2,len=1:clk1=2,st=17', 'K2,len=2:clk1=4,st=57', 'K2,len=3:clk1=8,st=785', 'K3,len=0:clk2=2,st=19', 'K3,len=1:clk2=4,st=61', 'K3,len=2:clk2=16', 'f(0)=1,st=2,lev2=2,B1*_digits=37', 'f(1)=2,st=6,lev2=5,B1*_digits=37', 'f(2)=8,st=22,lev2=18,B1*_digits=174']
ALL_SUITES_PASS
```

What `verify_epo_k.py` checks:
- **Suite 1:** Complete orthogonal `ed`/`clock`/`sim`/`step`/`projR`/`run` TRSs for all $(K, d) \in \{1,2,3\}^2$, plus nested `lev=2` calling `lev=1` inside tier $1$ while dropping tier $0$, and a non-linear LHS `f(S(u); S(u); w) -> f(u; u; w)`.
- **Suite 2:** 11 adversarial collapse/bypass attempts (`A1`–`A11`), covering `lev=2` output in tier $1$, `etier` bypass via safe slot, tier inversion, defined symbol in decreasing tier $d$, constructor growth in tier $0$ / tier $d$ / tier $1$ / inside safe `h`, ground constructor not in tier $\le 1$, proper prefix drop, and precedence inversion.
- **Suite 3:** Exact `ed` outputs $2^{n(n+1)^{d-1}}$ for $(d,n)$ up to $(1,4),(2,2),(3,1)$; exact `K=1,2,3` bit-flipping TM simulations (and `K=3` `clock2 = 2^{2^n}` for $n=0,1,2$); exact `I_1(t) < B_1^*`, exact `M_1` bounds on `h`-calls, and strict parent→child $\rho_{\vec{B}^+}$ decrease on every `lev=2` edge for `f(n0; 0; 0)` ($n_0 = 0,1,2$); exact algebraic induction step $1 + \ell S(\ell+1)^{r-1} \le S(\ell+1)^r$; exact tower multiplication $2_K(p)2_K(q) \le 2_K(p+q+1)$ and power $(2_K(p))^m \le 2_K(mp)$.

*(Note: in `verify_epo_k.py`, constructors are in singleton $\sim$-classes, so $\sim$ coincides with structural equality `==`; `TARGET.md` and `verify.py` are untouched.)*

## 6. Gate 1 Novelty Receipt

- `tools/novelty_grep.py`: 3 hits (including unrelated `avanzini-1309.2394-lmpo-ps-unsound`).
- OpenCitations v2 (`10.4230/LIPIcs.RTA.2011.123`): `2/2` citing works resolved via Crossref (Fuhs 2019; Eguchi 2015 `eptcs.183.3` — both distinct from $\mathrm{EPO}^\star_K$).
- GitHub (`lluiseriksson` 5 + `BoundlessResearch/OpenProblems` 8): unrelated.
- Zenodo: `0` hits; web search: clear (no known generalization of $\mathrm{EPO}^\star$ to arbitrary fixed $2_K$).
- Residuals: OpenAlex/Semantic Scholar returned `429`, `isitsolved.com` returned `500`, arXiv query skipped on `429`.
