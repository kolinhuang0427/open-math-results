# Proof: No Linear Cellular Automaton Is Universal (`arXiv:cs/0404021v4`, §10 L3231–3232)

## Statement

Let $D \ge 1$ be any integer, let $\Lambda \in \{\mathbb{Z}^D, \mathbb{N}^D\}$, and let $G$ be any finite abelian group (of exponent $e = \exp(G) \ge 1$, written additively; this includes every finite ring $\mathbb{Z}/m\mathbb{Z}$, finite field $\mathbb{F}_q$, finite vector space $\mathbb{F}_p^k$, and finite module over a finite commutative ring). A **linear (additive) cellular automaton** on $X = G^\Lambda$ is a map $F : X \to X$ specified by a finite neighborhood $N \subset \mathbb{Z}^D$ (with $N \subset \mathbb{N}^D$ when $\Lambda = \mathbb{N}^D$) and group homomorphisms $a_v \in \mathrm{End}(G)$ ($v \in N$) such that
$$F(x)_u \;=\; \sum_{v \in N} a_v(x_{u + v}) \qquad (\forall u \in \Lambda).$$
An **affine cellular automaton** on $X = G^\Lambda$ has the form $F(x)_u = \sum_{v \in N} a_v(x_{u+v}) + c$ for a constant $c \in G$.

Recall **Definition `defunivers`** of Delvenne, Kůrka, and Blondel (`arXiv:cs/0404021v4`, §6 L1802–1808; *Fund. Inform.* **74**(4):463–490, 2006): an effective symbolic dynamical system $(X, F)$ is **universal** if the **model-checking problem for finite automata** — given a finite clopen partition $\mathcal{A} = \{A_1, \dots, A_k\}$ of $X$ (each $A_i$ described as a finite union of cylinder sets) and a finite automaton $M$ over alphabet $\mathcal{A}$ accepting a regular language $R \subseteq \mathcal{A}^*$, decide whether $\mathcal{L}_{\mathcal{A}}(F) \cap R \neq \emptyset$ — is recursively enumerable complete ($\Sigma_1$-complete). Here (`cs/0404021v4`, §2.1 L429–430 & L453–457), $\mathcal{L}_{\mathcal{A}}(F)$ is the set of all finite words $a_0 a_1 \dots a_{\ell-1} \in \mathcal{A}^*$ that occur as factors of infinite itineraries $(A(F^t(x)))_{t \ge 0}$ for some $x \in X$.

**Theorem 1 (Main Theorem).** For every dimension $D \ge 1$, every $\Lambda \in \{\mathbb{Z}^D, \mathbb{N}^D\}$, every finite abelian group $G$, and every linear cellular automaton $F : G^\Lambda \to G^\Lambda$, the model-checking problem for finite automata is **decidable** (in $\Sigma_1 \cap \Pi_1 = \Delta_1$). Consequently, **no linear cellular automaton is universal** in the sense of Delvenne, Kůrka, and Blondel.

**Corollary 2 (Affine Cellular Automata).** The same decidability (and non-universality) holds for every affine cellular automaton $F(x)_u = L(x)_u + c$ on $G^\Lambda$ ($c \in G$).

*(Note on scope: this resolves `cs/0404021v4` §10 L3231–3232, "Can a linear cellular automaton be universal?", unconditionally for all standard additive/linear and affine CAs over finite abelian groups in all dimensions $D \ge 1$. It does not address **Muller-automata** decidability [`defdecidab`, §5 L1678–1684] — though our `Test (ii)` already places Muller emptiness in $\Sigma_1$, hence non-emptiness in $\Pi_1$ — nor non-symbolic real-valued linear maps or non-abelian group shifts.)*

---

## Proof of Theorem 1

Fix $D, \Lambda, G, e = \exp(G), N, (a_v)_{v \in N}$, and $F : G^\Lambda \to G^\Lambda$. Notice $F$ is a group endomorphism of $G^\Lambda$ (under pointwise addition) and is continuous in the product topology (with $G$ discrete).

### Step 1: Reduction to a Finite Observation Window $B$

Given an instance $(\mathcal{A}, M)$ with $\mathcal{A} = \{A_1, \dots, A_k\}$ and $R = L(M) \subseteq \mathcal{A}^*$:
- If $\varepsilon \in R$, output **`YES`** immediately (since $G^\Lambda \neq \emptyset$, e.g., $0^\Lambda \in G^\Lambda$, so $\varepsilon \in \mathcal{L}_{\mathcal{A}}(F)$). Assume henceforth that $R \subseteq \mathcal{A}^+$.
- Each clopen set $A_i$ depends only on a finite set of coordinates $C_i \subset \Lambda$ (discard any empty $A_i$, which contributes no symbols to any itinerary). Let $B := \bigcup_{i=1}^k C_i \subset \Lambda$ (a finite nonempty subset; if $B = \emptyset$, take $B = \{0^D\}$). Then $\mathcal{A}$ induces a partition of the finite abelian group $\Sigma := G^B$ into nonempty pairwise-disjoint subsets $\pi_1, \dots, \pi_k \subseteq \Sigma$ such that $x \in A_i \iff x|_B \in \pi_i$.
- Let $R_B := \{w_0 \dots w_{\ell-1} \in \Sigma^+ : \exists a_0 \dots a_{\ell-1} \in R \text{ with } w_t \in \pi_{a_t}\ \forall t < \ell\}$. A finite automaton accepting $R_B$ is explicitly computable from $M$ and $(\pi_i)$ (replace each transition labeled $a_i$ by transitions labeled by each $w \in \pi_{a_i}$).

Define the **column trace set**
$$W_B \;:=\; \bigl\{\bigl(F^t(x)|_B\bigr)_{t \ge 0} : x \in G^\Lambda\bigr\} \;\subseteq\; \Sigma^{\mathbb{N}},$$
where $\sigma : \Sigma^{\mathbb{N}} \to \Sigma^{\mathbb{N}}$ is the one-sided shift $\sigma(y)_t = y_{t+1}$.

**Lemma 1 (Prefix equivalence).** $\mathcal{L}_{\mathcal{A}}(F) \cap R \neq \emptyset$ if and only if some finite word $w \in R_B$ is a prefix of some $y \in W_B$.

*Proof.* A word $a_0 \dots a_{\ell-1} \in \mathcal{A}^+$ is a factor of $(A(F^t(x)))_{t \ge 0}$ starting at time $\tau \ge 0$ iff $F^{\tau + t}(x) \in A_{a_t}$ for all $0 \le t < \ell$. Setting $x' := F^\tau(x) \in G^\Lambda$, this holds iff $(F^t(x')|_B)_{t=0}^{\ell-1}$ lies in $\pi_{a_0} \times \dots \times \pi_{a_{\ell-1}}$, i.e., iff $w = (F^t(x')|_B)_{t=0}^{\ell-1}$ is a prefix of $y = (F^t(x')|_B)_{t \ge 0} \in W_B$ with $w \in R_B$. $\square$

For each integer $d \ge 0$, define the finite dependency window $B_d \subset \Lambda$ inductively by $B_0 := B$ and $B_{d+1} := B_d \cup \{u + v : u \in B_d,\ v \in N\}$. Clearly $(F^t(x)|_B)_{t=0}^d$ depends only on $x|_{B_d}$ for all $x \in G^\Lambda$ (and every $x_0 \in G^{B_d}$ extends by $0$ outside $B_d$ to a point of $G^\Lambda$).

### Step 2: The `YES` Semi-Decision Procedure ($\Sigma_1$)

Iterate $\ell = 1, 2, 3, \dots$. For each $\ell$, enumerate all (finitely many) $x_0 \in G^{B_{\ell-1}}$, compute $w = (F^t(\tilde{x}_0)|_B)_{t=0}^{\ell-1} \in \Sigma^\ell$ (where $\tilde{x}_0$ extends $x_0$ by $0$), and test whether $w \in R_B$. If so, halt and output **`YES`**.

By Lemma 1 and the dependency-window property, this procedure halts and outputs **`YES`** if and only if $\mathcal{L}_{\mathcal{A}}(F) \cap R \neq \emptyset$.

### Step 3: Finite-Type Structure of $W_B$

**Lemma 2 (Closed forward-invariant subgroup).** $W_B$ is a closed subgroup of $\Sigma^{\mathbb{N}}$ (in the product topology, $\Sigma$ discrete) satisfying $\sigma(W_B) \subseteq W_B$.

*Proof.* Clearly $0 \in W_B$ (from $x = 0$), and $(F^t(x_1)|_B) - (F^t(x_2)|_B) = (F^t(x_1 - x_2)|_B) \in W_B$ by linearity of $F$. If $y = (F^t(x)|_B)_{t \ge 0} \in W_B$, then $\sigma(y) = (F^t(F(x))|_B)_{t \ge 0} \in W_B$. To see $W_B$ is closed, let $y \in \Sigma^{\mathbb{N}}$ satisfy $y|_{<\ell} \in W_B|_{<\ell}$ for every $\ell \ge 1$, witnessed by $x^{(\ell)} \in G^\Lambda$ with $F^t(x^{(\ell)})|_B = y_t$ for all $t < \ell$. Since $\Lambda$ is countable and $G$ is finite, diagonalization yields a subsequence $(x^{(\ell_r)})_{r \ge 1}$ converging pointwise to some $x \in G^\Lambda$. For each fixed $t \ge 0$, the window $B_t$ is finite, so $x^{(\ell_r)}|_{B_t} = x|_{B_t}$ for all sufficiently large $r$ (with $\ell_r > t$), giving $F^t(x)|_B = F^t(x^{(\ell_r)})|_B = y_t$. Hence $y \in W_B$. $\square$

Let $R_0 := (\mathbb{Z}/e\mathbb{Z})[t]$ and let $\widehat{\Sigma} := \mathrm{Hom}(\Sigma, \mathbb{Z}/e\mathbb{Z})$, a finite abelian group annihilated by $e$. Consider the $R_0$-module
$$\mathcal{M} \;:=\; \widehat{\Sigma}[t] \;=\; \left\{\sum_{j=0}^d \chi_j t^j : d \ge 0,\ \chi_j \in \widehat{\Sigma}\right\},$$
with the natural $R_0$-action $(p(t) \cdot g)(t) = p(t) g(t)$ (well-defined because $e \cdot \chi = 0$ for all $\chi \in \widehat{\Sigma}$). For $g = \sum_{j=0}^d \chi_j t^j \in \mathcal{M}$ and $y = (y_t)_{t \ge 0} \in \Sigma^{\mathbb{N}}$, define the pairing
$$\langle g, y \rangle \;:=\; \sum_{j=0}^d \chi_j(y_j) \;\in\; \mathbb{Z}/e\mathbb{Z}.$$
For every $\tau \ge 0$, $g \in \mathcal{M}$, and $y \in \Sigma^{\mathbb{N}}$, this satisfies the shift-adjoint identity
$$\langle t^\tau g, y \rangle \;=\; \sum_{j=0}^d \chi_j(y_{j+\tau}) \;=\; \langle g, \sigma^\tau(y) \rangle.$$
Define the annihilator
$$W_B^\perp \;:=\; \{g \in \mathcal{M} : \langle g, y \rangle = 0\ \forall y \in W_B\}.$$
For any subset $S \subseteq \mathcal{M}$, define the shift of finite type
$$\mathrm{SFT}(S) \;:=\; \{y \in \Sigma^{\mathbb{N}} : \forall \tau \ge 0,\ \forall g \in S,\ \langle g, \sigma^\tau(y) \rangle = 0\}.$$

**Lemma 3 (Finite-type exactness; cf. Kitchens 1987).**
1. For every subset $S \subseteq W_B^\perp$, we have $W_B \subseteq \mathrm{SFT}(S)$.
2. There exists a **finite** subset $S^* \subseteq W_B^\perp$ such that $\mathrm{SFT}(S^*) = W_B$.

*Proof.*
(1) If $g \in S \subseteq W_B^\perp$, $y \in W_B$, and $\tau \ge 0$, then $\sigma^\tau(y) \in W_B$ by Lemma 2, so $\langle g, \sigma^\tau(y) \rangle = 0$.

(2) First, $W_B^\perp$ is an $R_0$-submodule of $\mathcal{M}$: it clearly contains $0$ and is closed under subtraction and multiplication by $\mathbb{Z}/e\mathbb{Z}$; and if $g \in W_B^\perp$ and $y \in W_B$, then $\langle t g, y \rangle = \langle g, \sigma(y) \rangle = 0$ since $\sigma(y) \in W_B$, so $t g \in W_B^\perp$. Since $\mathbb{Z}/e\mathbb{Z}$ is finite (hence Noetherian), $R_0 = (\mathbb{Z}/e\mathbb{Z})[t]$ is Noetherian by Hilbert's Basis Theorem. Because $\widehat{\Sigma}$ is finite, $\mathcal{M} \cong \widehat{\Sigma} \otimes_{\mathbb{Z}/e\mathbb{Z}} R_0$ is a finitely generated $R_0$-module, hence Noetherian. Therefore its submodule $W_B^\perp$ is generated over $R_0$ by some finite subset $S^* = \{g_1, \dots, g_s\} \subseteq W_B^\perp$.

By (1), $W_B \subseteq \mathrm{SFT}(S^*)$. For the reverse inclusion, take any $y \in \mathrm{SFT}(S^*)$. By Lemma 2 ($W_B$ closed), it suffices to show that for every $\ell \ge 1$, the prefix $y|_{<\ell} = (y_0, \dots, y_{\ell-1})$ belongs to the subgroup $H_\ell := W_B|_{<\ell} \le \Sigma^\ell$. Suppose for contradiction that $y|_{<\ell} \notin H_\ell$. The quotient $Q := \Sigma^\ell / H_\ell$ is a finite abelian group of exponent dividing $e$, and the coset $\bar{y} = y|_{<\ell} + H_\ell$ is nonzero. By the structure theorem for finite abelian groups, $Q \cong \bigoplus_{i=1}^r \mathbb{Z}/d_i\mathbb{Z}$ with each $d_i \mid e$, and some component $\bar{y}_i \in \mathbb{Z}/d_i\mathbb{Z}$ is nonzero. Composing the quotient map $\Sigma^\ell \to Q$, projection onto the $i$-th summand, and the injective homomorphism $\mathbb{Z}/d_i\mathbb{Z} \hookrightarrow \mathbb{Z}/e\mathbb{Z}$ ($1 \mapsto e/d_i$) yields a homomorphism $\chi : \Sigma^\ell \to \mathbb{Z}/e\mathbb{Z}$ with $\chi|_{H_\ell} = 0$ and $\chi(y|_{<\ell}) \neq 0$. Writing $\chi(z_0, \dots, z_{\ell-1}) = \sum_{j=0}^{\ell-1} \chi_j(z_j)$ with $\chi_j \in \widehat{\Sigma}$ and setting $h(t) := \sum_{j=0}^{\ell-1} \chi_j t^j \in \mathcal{M}$, we obtain $\langle h, z \rangle = \chi(z|_{<\ell}) = 0$ for all $z \in W_B$, so $h \in W_B^\perp$, while $\langle h, y \rangle = \chi(y|_{<\ell}) \neq 0$. Yet since $S^*$ generates $W_B^\perp$, we can write $h(t) = \sum_{k=1}^s q_k(t) g_k(t)$ with $q_k(t) = \sum_\tau q_{k,\tau} t^\tau \in R_0$, yielding
$$\langle h, y \rangle \;=\; \sum_{k=1}^s \sum_\tau q_{k,\tau} \langle t^\tau g_k, y \rangle \;=\; \sum_{k=1}^s \sum_\tau q_{k,\tau} \langle g_k, \sigma^\tau(y) \rangle \;=\; 0,$$
a contradiction. Thus $y \in W_B$, so $\mathrm{SFT}(S^*) = W_B$. $\square$

### Step 4: The `NO` Semi-Decision Procedure ($\Pi_1$)

Given any finite subset $S \subset \mathcal{M}$, we can execute two **finite, terminating** tests:

- **Test (i) (Exact verification of $S \subseteq W_B^\perp$):** For each $g = \sum_{j=0}^d \chi_j t^j \in S$, check whether $\langle g, (F^j(\tilde{x}_0)|_B)_{j=0}^d \rangle = 0$ in $\mathbb{Z}/e\mathbb{Z}$ for all $x_0$ in a finite generating set of the finite abelian group $G^{B_d}$ (e.g., all single-coordinate basis elements $a \cdot \mathbf{1}_u$, $u \in B_d$, $a \in \mathrm{gens}(G)$). By linearity of $F$ and $\chi_j$, this holds iff $g \in W_B^\perp$.

- **Test (ii) (Regular emptiness of $\mathrm{Pref}(\mathrm{SFT}(S)) \cap R_B$):** Let $H := \max(\{0\} \cup \{\deg(g) : g \in S\})$ (taking $\deg(0) = 0$). Form the finite directed de Bruijn graph $\mathcal{G}_S = (V_S, E_S)$ with:
  $$V_S \;:=\; \bigl\{u = (u_0, \dots, u_H) \in \Sigma^{H+1} : \forall g \in S,\ \forall k \in \{0, \dots, H - \deg(g)\},\ \langle t^k g, u \rangle = 0\bigr\},$$
  and directed edges $u \to v$ iff $(u_1, \dots, u_H) = (v_0, \dots, v_{H-1})$ (for $H = 0$, every pair $(u, v) \in V_S \times V_S$ is an edge). Let $V_S^{\mathrm{ext}} \subseteq V_S$ be the set of vertices from which a directed cycle is reachable in $\mathcal{G}_S$ (equivalently, vertices able to reach a nontrivial strongly connected component, computable in linear time).

  *Exact prefix characterization:* A nonempty finite word $w = w_0 \dots w_{\ell-1} \in \Sigma^+$ belongs to $\mathcal{L}_S := \mathrm{Pref}(\mathrm{SFT}(S)) \cap \Sigma^+$ if and only if:
  - for $1 \le \ell \le H$: $w$ is a prefix of some vertex $u \in V_S^{\mathrm{ext}}$;
  - for $\ell \ge H + 1$: every length-$(H+1)$ factor $(w_\tau, \dots, w_{\tau+H})$ ($0 \le \tau \le \ell - H - 1$) lies in $V_S^{\mathrm{ext}}$ (since consecutive factors automatically share their length-$H$ overlap and thus form a walk in $\mathcal{G}_S[V_S^{\mathrm{ext}}]$).

  Indeed, any $y \in \mathrm{SFT}(S)$ satisfies $\langle t^k g, (y_\tau, \dots, y_{\tau+H}) \rangle = \langle g, \sigma^{\tau+k}(y) \rangle = 0$, so every window lies in $V_S$, and since $V_S$ is finite, some window repeats infinitely often, placing every window in $V_S^{\mathrm{ext}}$. Conversely, every $u \in V_S^{\mathrm{ext}}$ begins an infinite directed walk $(u^{(0)}, u^{(1)}, \dots)$ in $\mathcal{G}_S$, defining $y_t := u^{(t)}_0$ with $(y_\tau, \dots, y_{\tau+H}) = u^{(\tau)} \in V_S$ for all $\tau \ge 0$, so $y \in \mathrm{SFT}(S)$.

  Clearly $\mathcal{L}_S$ is explicitly regular (recognized by a finite NFA over $\Sigma$: from a start state, either step through the prefix characters of some $u \in V_S^{\mathrm{ext}}$ and accept immediately at any length $1 \le \ell \le H$, or read a full $u \in V_S^{\mathrm{ext}}$, accept, and follow edges of $\mathcal{G}_S[V_S^{\mathrm{ext}}]$ reading the newly shifted symbol $v_H$, accepting at every step). Test whether $\mathcal{L}_S \cap R_B = \emptyset$ by standard product-automaton reachability.

**The `NO` semi-decision procedure:** Enumerate all finite subsets $S \subset \mathcal{M}$ (countable, since $\Sigma, \widehat{\Sigma}$ are finite!). Whenever $S$ passes both Test (i) and Test (ii), halt and output **`NO`**.

- **Soundness:** If $S$ passes Test (i), then $S \subseteq W_B^\perp$, so $W_B \subseteq \mathrm{SFT}(S)$ by Lemma 3(1), hence $\mathrm{Pref}(W_B) \cap \Sigma^+ \subseteq \mathcal{L}_S$. If $S$ also passes Test (ii), then $\mathrm{Pref}(W_B) \cap R_B \subseteq \mathcal{L}_S \cap R_B = \emptyset$, so $\mathcal{L}_{\mathcal{A}}(F) \cap R = \emptyset$ by Lemma 1.
- **Completeness:** If $\mathcal{L}_{\mathcal{A}}(F) \cap R = \emptyset$, then $\mathrm{Pref}(W_B) \cap R_B = \emptyset$ by Lemma 1. By Lemma 3(2), there exists a finite set $S^* \subseteq W_B^\perp$ with $\mathrm{SFT}(S^*) = W_B$, so $\mathcal{L}_{S^*} = \mathrm{Pref}(W_B) \cap \Sigma^+$ and hence $\mathcal{L}_{S^*} \cap R_B = \emptyset$. The enumeration eventually tests $S^*$, passes Tests (i) and (ii), and halts outputting **`NO`**.

### Step 5: Conclusion

Running the `YES` semi-decision procedure (Step 2) and the `NO` semi-decision procedure (Step 4) in parallel (dovetailing) decides $\mathcal{L}_{\mathcal{A}}(F) \cap R \neq \emptyset$ on every input $(\mathcal{A}, M)$. Since a decidable language cannot be recursively enumerable complete, **no linear cellular automaton $F : G^\Lambda \to G^\Lambda$ is universal**. $\square$

---

## Proof of Corollary 2 (Affine Cellular Automata)

Let $F(x)_u = L(x)_u + c$ on $G^\Lambda$ ($c \in G$, $e = \exp(G)$). Define the finite abelian group $\widetilde{G} := G \times \mathbb{Z}/e\mathbb{Z}$ (still of exponent $e$) and the **linear** cellular automaton $\widetilde{F}(x, z)_u := (L(x)_u + z_u \cdot c,\ z_u)$ on $\widetilde{G}^\Lambda$. Let
$$Y \;:=\; \bigl\{(x, a^\Lambda) : x \in G^\Lambda,\ a \in \mathbb{Z}/e\mathbb{Z}\bigr\} \;\le\; \widetilde{G}^\Lambda.$$
Then $Y$ is a closed subgroup of $\widetilde{G}^\Lambda$ satisfying $\widetilde{F}(Y) \subseteq Y$ (since $z_u = a$ is unchanged by $\widetilde{F}$). On the observation window $B \subset \Lambda$, the trace set $W_B(Y) := \{(\widetilde{F}^t(x, a^\Lambda)|_B)_{t \ge 0} : x \in G^\Lambda, a \in \mathbb{Z}/e\mathbb{Z}\} \subseteq (\widetilde{G}^B)^{\mathbb{N}}$ satisfies Lemmas 2 and 3 verbatim (a closed $\sigma$-invariant subgroup of $(\widetilde{G}^B)^{\mathbb{N}}$ of exponent $e$). Moreover, Test (i) remains a finite check on the generating set $\{(a_0 \mathbf{1}_u, 0) : u \in B_d,\ a_0 \in \mathrm{gens}(G)\} \cup \{(0, 1^\Lambda)\}$, and the `YES` enumerator simply checks $x_0 \in G^{B_{\ell-1}}$ with $a = 1$ fixed. Intersecting the lifted regular language $R_B$ with the condition that the $\mathbb{Z}/e\mathbb{Z}$-coordinate at some fixed $u_0 \in B$ equals $1$ at $t = 0$ (which forces $a = 1$, hence $z \equiv 1^\Lambda$ for all $t \ge 0$, so the $G$-component executes $F$ identically) reduces $\mathcal{L}_{\mathcal{A}}(F) \cap R \neq \emptyset$ to $\mathrm{Pref}(W_B(Y)) \cap \widetilde{R}_B \neq \emptyset$. Hence Step 2 and Step 4 decide it, and $F$ is not universal. $\square$

---

## Remark on Effectiveness, Prior Art & Muller Automata

Notice the proof establishes decidability via Post's theorem ($\Sigma_1 \cap \Pi_1 = \Delta_1$) **without** needing an explicit a priori degree bound on $S^*$ (e.g., no Gröbner-basis computation in $\mathbb{Z}/e\mathbb{Z}[x_1^{\pm 1}, \dots, x_D^{\pm 1}, t]$ is required, and the proof works uniformly in every dimension $D \ge 1$). For the stronger **Muller-automata decidability** question (`defdecidab`, `cs/0404021v4` §5 L1678–1684), enumerating finite $S \subset \widehat{\Sigma}[t]$ with Test (i) + Test (ii) (replacing NFA emptiness by Muller emptiness $\mathrm{SFT}(S) \cap L(M_\omega) = \emptyset$) places Muller **emptiness** in $\Sigma_1$ (hence **non-emptiness** in $\Pi_1$); deciding non-emptiness requires placing non-emptiness in $\Sigma_1$ (e.g., computing a certificate that $S$ generates *all* of $W_B^\perp$), which is not addressed here.

**Relation to prior art:**
- **Kitchens (1987) and Kitchens–Schmidt (1989)** (*ETDS* **9**(4):691–735) establish the descending chain condition (hence SFT property) for compact zero-dimensional group shifts. Here, for abelian finite groups of exponent $e$, Lemma 3 gives a self-contained proof directly from Hilbert's Basis Theorem over $(\mathbb{Z}/e\mathbb{Z})[t]$ and finite-abelian duality.
- **Béaur & Kari** (*MFCS 2020*, LIPIcs **170**:12:1–12:13; extended version `arXiv:2301.11133v1`) prove that for any $d$-dimensional group shift $\mathcal{X} \subseteq G^{\mathbb{Z}^d}$ (including **non-abelian** finite groups $G$) and any group CA $F : \mathcal{X} \to \mathcal{X}$, the **bi-infinite** trace subshift $\mathrm{Tr}_D(F) \subseteq (G^D)^{\mathbb{Z}}$ (`lem:trace`) and stabilization time $k$ with $F^k(\mathcal{X}) = \Omega_F$ (`lem:stable`) are effectively computable. They do not formulate or address DKB `defunivers` finite-automata model checking or non-universality of linear CAs; moreover, $\mathrm{Tr}_D(F)$ alone only captures limit-set ($\Omega_F$) orbits and omits transient prefixes starting in $X \setminus \Omega_F$ for non-surjective $F$ (though combining `lem:stable` with finite-horizon checks $t < k$ could provide an alternative proof on $\Lambda = \mathbb{Z}^D$). Our $\Sigma_1 \cap \Pi_1 = \Delta_1$ proof handles non-surjective linear/affine CAs and $\Lambda = \mathbb{N}^D$ directly and self-containedly without computing projections of $(d+1)$-dimensional group shifts or $k$.
- **Le Bruyn & Van den Bergh (1991)** (*Linear Algebra Appl.* **157**:217–234, Theorem 4.12) establish non-universality of certain linear automata over $\mathbb{F}_p^r$ in the classical Turing-universality sense (13 years before `cs/0404021`), which is distinct from DKB's finite-automata model-checking notion (`defunivers`).
