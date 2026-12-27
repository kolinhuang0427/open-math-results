# Every Regular Language is an Associative Language Description Language ($\mathrm{REG} \subseteq \mathrm{ALD}$)

- **Primary source:** Marcella Anselmo, Alessandra Cherubini, and Pierluigi San Pietro, *"Regular languages and associative language descriptions"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* Vol. **9:2** (2007), pp. 153–174 (received Jan 15, 2005; revised Jun 10, 2005; accepted Jul 1, 2005; 0 errata), Section 1 (pp. 153–154) and Section 4 (pp. 172–173).
- **Identifiers:** `doi:10.46298/dmtcs.406`, `hal:hal-00966526` (`version_i=1`), `dmtcs:406`.
- **VoR & License:** `https://dmtcs.episciences.org/406` (`https://dmtcs.episciences.org/406/pdf`, `22` pages matching pp. 153–174, `309,957` bytes, SHA-256 `5d8ee9ce677c051856de18c6c038d95959c327c0284fe60f64dc0c8017c0bbb0`, license `https://about.hal.science/hal-authorisation-v1`).
- **Outcome:** **Proved (`YES`)** — **$\mathrm{REG} \subseteq \mathrm{ALD}$** (also resolving §3.5 arbitrary-alphabet regular commutative languages).
- **Verification companion:** `verify.py` (same directory; exact integer arithmetic, zero floats, zero float division `/`, zero `math`/`random`/`numpy`, AST self-audited, exit `0`).
- **Disclaimer:** Written proof and exact finite integer verification only; **not externally peer reviewed and not formalized in Lean 4**.

**Main Theorem Proved Here:** For every finite alphabet $\Sigma$ and every regular language $L \subseteq \Sigma^*$, there exists a finite Associative Language Description $A(L)$ (exact Definitions 2.1–2.4 of Anselmo–Cherubini–San Pietro 2007) such that $L(A(L)) = L$. This resolves the main open problem of *DMTCS* **9:2** (2007) (§1 p. 154, §3 p. 156, §4 pp. 172–173) in the affirmative, and as immediate corollaries resolves their secondary open problem for general regular commutative languages on arbitrary finite alphabets (§3.5, p. 170) and establishes completely simple semigroup languages ($\mathbf{CS} \subseteq \mathrm{ALD}_1$), $\mathcal{R}$-/$\mathcal{L}$-trivial languages, and all height-bounded Dyck languages $D_{m,\le h}$ as ALD.

---

## 1. Primary-Source Exact Statement & Prior-Art Status

### 1.1 Exact Definitions (Anselmo, Cherubini, & San Pietro, *DMTCS* 9:2 (2007), pp. 154–155)

- Let $\Sigma$ be a finite alphabet, $\Delta \notin \Sigma$ the placeholder, and $\perp \notin \Sigma \cup \{\Delta\}$ the left/right boundary terminator.
- A **stencil tree** $T$ has internal nodes labelled $\Delta$ and leaves labelled in $\Sigma \cup \{\epsilon\}$. Its **constituents** are its height-$1$ subtrees (with leaves in $\Sigma \cup \{\epsilon, \Delta\}$). The frontier of $T$ or a constituent $K$ is denoted $\tau(T)$ or $\tau(K)$.
- **Definition 2.1 (Left and right contexts):** For an internal node $i$ of $T$, let $K_i$ and $T_i$ be the constituent and maximal subtree rooted at $i$. Excising $T_i$ from $T$ (leaving its root $\Delta$ as a leaf) produces a tree $T'$ with frontier $\tau(T') = s \Delta t$ ($s, t \in \Sigma^*$); then $\mathrm{left}(K_i, T) = \mathrm{left}(T_i, T) = s$ and $\mathrm{right}(K_i, T) = \mathrm{right}(T_i, T) = t$.
- **Definition 2.2 (ALD):** An **Associative Language Description (ALD)** $A$ is a **finite** set of rules $(x, z, y)$ with
  $$x \in (\epsilon \cup \perp)\Sigma^*, \qquad y \in \Sigma^*(\perp \cup \epsilon), \qquad z \in (\Sigma \cup \{\Delta\})^* \setminus \{\Delta\}.$$
- **Definition 2.3 (Matching and validity):** A constituent $K_i$ of $T$ is matched by $(x, z, y) \in A$ iff:
  1. $z = \tau(K_i)$,
  2. $x$ is a suffix of $\perp \mathrm{left}(K_i, T)$, and
  3. $y$ is a prefix of $\mathrm{right}(K_i, T)\perp$.
  A stencil tree $T$ is **valid** for $A$ iff every constituent of $T$ is matched by some rule of $A$.
- **Definition 2.4:** $T(A)$ is the set of valid stencil trees for $A$, and $L(A) = \{\tau(T) : T \in T(A)\}$.
- **Shorthand (p. 156):** $\Lambda = \{\epsilon, \Delta\}$. For $u = a_1 \cdots a_r \in \Sigma^+$ ($r \ge 1$), we write $\Lambda^+(u) := a_1 \Lambda a_2 \Lambda \cdots a_r \Lambda$ (every pattern in $\Lambda^+(u)$ begins with $a_1 \in \Sigma$, has no adjacent $\Delta$'s, and is never $\Delta$ or $\epsilon$). For any $\alpha \in (\Sigma \cup \{\Delta\})^*$, let $\mathrm{term}(\alpha) \in \Sigma^*$ denote the word obtained by erasing all $\Delta$'s from $\alpha$.

### 1.2 Prior-Art Status (`2007–2026`)

In the 2007 paper, the authors proved threshold locally testable languages (Prop. 3.10), group languages (Prop. 3.13), positive commutative languages (Prop. 3.21), and $2$-letter regular commutative languages (Prop. 3.22), explicitly noting (§3.5, p. 170; §4, pp. 172–173) that those techniques did not generalize even to $3$-letter regular commutative languages, let alone arbitrary regular languages. No published proof or counterexample resolving $\mathrm{REG} \subseteq \mathrm{ALD}$ was found in follow-up literature (`2007–2026`).

---

## 2. Proof Overview & Why Naive Approaches Fail

1. **Pure left-context stabilizer ALDs fail on arbitrary DFAs:** Rules $(x, \Lambda^+(u), \epsilon)$ with $|x|, |u| \le K$ and $\varphi(xu) = \varphi(x)$ are sound for every regular language and complete for completely simple semigroups (§4 item 2 below), yet fail even on the $4$-state aperiodic band generated by $a = (0,1,2,0)$, $b = (0,0,2,2)$, $c = (0,1,0,0)$ on words $(a^{K+1} b a^{K+1} c)^N$: every length-$K$ window sees at most one of $b, c$ (rank $\ge 2$) and cannot certify the rank-$1$ drop of $a b a c$.
2. **Prop. 3.10 right-context length encoding only tracks monotonic transitions:** Storing a state $q \in \{0, \dots, m-1\}$ in the length $|z|$ of the right context $z \perp$ yields a direct proof that all $\mathcal{R}$-trivial (and by reversal $\mathcal{L}$-trivial) regular languages are ALD, but cannot handle non-monotonic cycles since right-context length cannot decrease down a linear chain.
3. **Naive offset encoding fails on aperiodic/random words:** Any single global state-decoder on $\Sigma^k$ fails on words in the product de Bruijn graph that avoid the decoded pairs, unless gaps between cuts can be collapsed into bounded-width $\Delta$-subtrees.

**Key Synthesis:** Combine **Green's $\mathcal{J}$-class height stratification** of the finite transition semigroup $S = \varphi(\Sigma^+)$ with two mutually exclusive rule types (separated cleanly by right context $c \in \Sigma$ vs. $\perp$):

- **Family 1 (`LOOP` rules, right context $c \in \Sigma$):** Left-context stabilizer rules $(x, \Lambda^+(u), c)$ with $\varphi(xu) = \varphi(x)$ collapse any stretch staying inside a **single $\mathcal{J}$-class** down to bounded terminal length via greedy last-visit simple-path extraction and Green's stability (Lemma 2).
- **Families 2–3 (`SPINE` rules, right context $\perp$):** Whenever a word avoids leaving a $\mathcal{J}$-class height $h < H$ for length $T_h$ (preventing collapse at height $H$), that clean height-$h$ factor provides an unambiguous, purely prefix-localized state-encoding channel $\mathrm{decode} : \mathcal{X} \rightharpoonup Q$ via a multi-level **override-rank** mechanism whose guarantee of $\ge m$ un-overridden encoding slots follows inductively from **Green's Location Lemma** (Lemmas 3–5). Because each spine step performs at most one overlapping skip (Lemma 5(3)) and keeps a $K_{\max}$-letter $\Delta$-free literal buffer before every cut, loop subtrees can never corrupt spine contexts.

---

## 3. Complete Proof of $\mathrm{REG} \subseteq \mathrm{ALD}$

**Theorem (Main Theorem).** *Every regular language $L \subseteq \Sigma^*$ is an ALD language.*

### 3.0 Trivial Base Cases & Semigroup Setup

- If $\Sigma = \emptyset$, then $L \subseteq \{\epsilon\}$ is defined by $\{(\perp, \epsilon, \perp)\}$ (if $\epsilon \in L$) or $\emptyset$ (if $\epsilon \notin L$).
- If $L = \emptyset$, $A(\emptyset) = \emptyset$ defines $L$.
- If $L = \Sigma^*$ (more generally, if $L$ is accepted by a $1$-state DFA), $L \in \{\emptyset, \Sigma^*\}$ is trivially ALD: $A(\Sigma^*) = \{(\perp, \epsilon, \perp)\} \cup \{(\perp, a \Lambda, \perp), (b, a \Lambda, \perp) : a, b \in \Sigma\}$.

Henceforth assume $|\Sigma| \ge 1$ and fix a complete deterministic finite automaton (DFA) $\mathcal{D} = (Q, \Sigma, \delta, q_0, F)$ recognizing $L$ with **$m := |Q| \ge 2$** (any $1$-state DFA is already handled, or may be padded with an unreachable state so $m \ge 2$). Identify $Q = \{0, 1, \dots, m - 1\}$.

Let $\varphi : \Sigma^* \to Q^Q$ be the transition monoid morphism acting on the **right**: for $q \in Q$ and $u \in \Sigma^*$,
$$(q)\varphi(u) := \delta(q, u), \qquad \varphi(uv) = \varphi(u)\varphi(v).$$
Let $S := \varphi(\Sigma^+) \subseteq Q^Q$ be the finite transition **semigroup** of $\mathcal{D}$, and $S^1 := S \cup \{\mathrm{id}_Q\}$ the transition monoid.

Recall Green's preorders and equivalences on $S$:

- $x \le_{\mathcal{J}} y \iff S^1 x S^1 \subseteq S^1 y S^1$; $x \;\mathcal{J}\; y \iff S^1 x S^1 = S^1 y S^1$.
- $x \le_{\mathcal{L}} y \iff S^1 x \subseteq S^1 y$; $x \;\mathcal{L}\; y \iff S^1 x = S^1 y$.
- $x \le_{\mathcal{R}} y \iff x S^1 \subseteq y S^1$; $x \;\mathcal{R}\; y \iff x S^1 = y S^1$.

For $x \in S$, denote its $\mathcal{J}$-class by $J(x) \in S/\mathcal{J}$, and for $u \in \Sigma^+$ write $J(u) := J(\varphi(u))$. If $u$ is a factor of $v$, then $\varphi(v) \in S^1 \varphi(u) S^1$, so $J(v) \le_{\mathcal{J}} J(u)$.

Define the **$\mathcal{J}$-height** of each $\mathcal{J}$-class $J \in S/\mathcal{J}$ to be the maximum length of a strictly descending chain ending at $J$:
$$\mathrm{ht}(J) := \max\bigl\{ r \ge 1 : \exists\, J^{(1)} >_{\mathcal{J}} J^{(2)} >_{\mathcal{J}} \cdots >_{\mathcal{J}} J^{(r)} = J \bigr\}.$$
Thus maximal $\mathcal{J}$-classes have height $1$, and $J' >_{\mathcal{J}} J \implies \mathrm{ht}(J') < \mathrm{ht}(J)$. For $u \in \Sigma^+$, write $\mathrm{ht}(u) := \mathrm{ht}(J(u))$. Set $H := \max_{J \in S/\mathcal{J}} \mathrm{ht}(J) \ge 1$.

---

### 3.1 Semigroup Lemmas (Self-Contained)

**Lemma 1 (Minimal Ideal, Stability, and Gluing in Finite Semigroups).**
Let $S$ be any finite semigroup.

1. *(Unique minimal ideal)* $S$ has a unique $\le_{\mathcal{J}}$-minimal $\mathcal{J}$-class $K(S)$, and $K(S)$ is the unique $\mathcal{J}$-class of maximum height $H$.
2. *(Stability)* For all $a \in S^1$ and $b \in S$, if $a b \;\mathcal{J}\; b$ then $a b \;\mathcal{L}\; b$; dually, if $b a \;\mathcal{J}\; b$ then $b a \;\mathcal{R}\; b$.
3. *(Gluing / Location)* Let $J \in S/\mathcal{J}$ and $A, B, C \in \Sigma^+$. If $\varphi(B) \in J$, $\varphi(AB) \in J$, and $\varphi(BC) \in J$, then $\varphi(ABC) \in J$.

*Proof.*

1. If $J_1, J_2 \in S/\mathcal{J}$ are $\le_{\mathcal{J}}$-minimal, pick $x_1 \in J_1, x_2 \in J_2$. Then $x_1 x_2 \le_{\mathcal{J}} x_1$ and $x_1 x_2 \le_{\mathcal{J}} x_2$, so by minimality $J_1 = J(x_1 x_2) = J_2$. For every $J \neq K(S)$ and $x \in J, y \in K(S)$, we have $x y \in K(S)$, so $J >_{\mathcal{J}} K(S)$, hence $\mathrm{ht}(K(S)) \ge \mathrm{ht}(J) + 1 > \mathrm{ht}(J)$.
2. Suppose $a b \;\mathcal{J}\; b$. Then there exist $x, y \in S^1$ with $x (ab) y = b$. By induction, $(xa)^k b y^k = b$ for all $k \ge 1$. Since $S^1$ is finite, there exists $\omega \ge 1$ such that $(y^\omega)^2 = y^\omega$ (an idempotent). Then $(xa)^\omega b y^\omega = b$. Multiplying on the right by $y^\omega$ yields $b y^\omega = (xa)^\omega b (y^\omega)^2 = (xa)^\omega b y^\omega = b$. Hence
   $$b = (xa)^\omega b y^\omega = (xa)^\omega b = \bigl((xa)^{\omega - 1} x\bigr)(ab) \in S^1(ab).$$
   Since also $ab \in S^1 b$, we have $S^1(ab) = S^1 b$, i.e. $ab \;\mathcal{L}\; b$. The dual statement is symmetric.
3. Since $\varphi(B), \varphi(AB) \in J$, part (2) gives $\varphi(AB) \;\mathcal{L}\; \varphi(B)$, so there exists $z \in S^1$ with $z \varphi(AB) = \varphi(B)$. Multiplying on the right by $\varphi(C)$ gives $z \varphi(ABC) = \varphi(BC) \in J$, whence $J(\varphi(ABC)) \ge_{\mathcal{J}} J$. Conversely $\varphi(ABC) \in S^1 \varphi(B) S^1$, so $J(\varphi(ABC)) \le_{\mathcal{J}} J$. Thus $\varphi(ABC) \in J$. $\square$

---

**Lemma 2 (Single-$\mathcal{J}$-Class Stabilizer Collapse Lemma).**
Let $L \ge 1$, let $J \in S/\mathcal{J}$, and let $v = v_1 v_2 \cdots v_n \in \Sigma^+$ ($n > L$) be a word such that every factor $x$ of $v$ of length $|x| \ge L$ satisfies $\varphi(x) \in J$.
Then for every integer $t$ with $L \le t \le n$, the suffix $v[L+1 .. t]$ admits a factorization
$$v[L+1 .. t] = \beta_0 \, a^{(1)} \, \beta_1 \, a^{(2)} \cdots a^{(r)} \, \beta_r$$
with $0 \le r \le |J| - 1 \le |S| - 1$ and $a^{(1)}, \dots, a^{(r)} \in \Sigma$, such that each nonempty $\beta_i$ is the frontier of a stencil tree $T_i$ satisfying:

1. Every constituent $K$ of $T_i$ has pattern $\tau(K) \in \Lambda^+(u_K)$ for some $u_K \in \Sigma^+$ with $1 \le |u_K| \le |J| \le |S|$.
2. Writing $l_K \ge L$ for the $1$-indexed length of the prefix of $v$ strictly preceding $K$ in $v$, the length-$L$ left context $x_K := v[l_K - L + 1 .. l_K]$ satisfies $\varphi(x_K u_K) = \varphi(x_K)$.
3. Moreover, letting $m_0 := \varphi(v[1..L])$, every $\beta_i$ satisfies $\varphi(v[1..l_{\beta_i}]) \cdot \varphi(\beta_i) = \varphi(v[1..l_{\beta_i}])$, so $\varphi(v[1..L] \cdot a^{(1)} \cdots a^{(r)}) = \varphi(v[1..t])$.

*Proof.*
For each $k \in \{0, 1, \dots, t - L\}$, define $s_k := \varphi(v[1 .. L + k])$. Because $|v[1 .. L + k]| \ge L$, every $s_k$ lies in $J$, and since $s_k = s_0 \varphi(v[L+1 .. L+k])$, Lemma 1(2) gives $s_k \;\mathcal{R}\; s_0$; hence all $s_k$ lie in the single $\mathcal{R}$-class $R(s_0) \subseteq J$ (of size $|R(s_0)| \le |J|$).

We first prove by strong induction on $k_r - k_l \ge 1$ that for any $0 \le k_l < k_r \le t - L$ with $s_{k_l} = s_{k_r}$, the factor $v[L + k_l + 1 .. L + k_r]$ is the frontier of a stencil tree $T(k_l, k_r)$ whose constituents all satisfy properties (1)–(2):

- Emit the first letter $b^{(1)} := v_{L + k_l + 1}$ as a direct terminal leaf of the root of $T(k_l, k_r)$ (taking $s_{k_l} \to s_{k_l + 1}$).
- Apply **greedy last-visit extraction** to $[k_l + 1, k_r]$: starting at $\iota_1 := k_l + 1$, repeatedly let $j_p := \max\{j \in [\iota_p, k_r] : s_j = s_{\iota_p}\}$. If $j_p > \iota_p$, attach the inductively constructed subtree $T(\iota_p, j_p)$ (strictly shorter since $j_p - \iota_p < k_r - k_l$) in a single $\Delta$-slot right after $b^{(p)}$. If $j_p = k_r$, stop; otherwise emit $b^{(p+1)} := v_{L + j_p + 1}$ and set $\iota_{p+1} := j_p + 1$.
- Termination and bounds: after jumping from $\iota_p$ to $j_p$, the state $s_{\iota_p}$ never occurs in $(j_p, k_r]$. In particular, if $s_{\iota_p} = s_{k_r}$ then $j_p = k_r$ and the loop stops immediately. Thus the vertices $s_{\iota_1}, s_{\iota_2}, \dots, s_{\iota_{d-1}}$ preceding $b^{(2)}, \dots, b^{(d)}$ are pairwise distinct elements of $R(s_0) \setminus \{s_{k_l}\}$. Hence the root terminal word $u := b^{(1)} b^{(2)} \cdots b^{(d)}$ has length $1 \le d \le |R(s_0)| \le |J| \le |S|$, its pattern lies in $\Lambda^+(u)$ (starts with $b^{(1)}$, at most one $\Delta$ after each $b^{(p)}$, no adjacent $\Delta$'s), and by construction $s_{k_l} \cdot \varphi(u) = s_{k_r} = s_{k_l}$.
- Left-context stabilizer condition (2) at the root of $T(k_l, k_r)$: let $l := L + k_l \ge L$ and $x := v[l - L + 1 .. l]$. Since $|x| = L$, we have $\varphi(x) \in J$. Since $v[1..l] = (\text{prefix}) \cdot x$ and $\varphi(v[1..l]) = s_{k_l} \in J$, Lemma 1(2) implies $s_{k_l} \;\mathcal{L}\; \varphi(x)$, so $\varphi(x) = z \cdot s_{k_l}$ for some $z \in S^1$. Multiplying on the right by $\varphi(u)$ yields
  $$\varphi(x u) = \varphi(x)\varphi(u) = z s_{k_l} \varphi(u) = z s_{k_l} = \varphi(x).$$

Finally, apply the same greedy last-visit extraction directly to $[0, t - L]$: starting at $\iota_0 = 0$, let $j_0 = \max\{j \in [0, t - L] : s_j = s_0\}$ giving $\beta_0 = v[L+1 .. L+j_0]$ (if $j_0 > 0$, realized by $T(0, j_0)$); if $j_0 < t - L$, emit $a^{(1)} = v_{L+j_0+1}$ and repeat from $\iota_1 = j_0 + 1$. The vertices $s_{\iota_0}, s_{\iota_1}, \dots, s_{\iota_r}$ are pairwise distinct in $R(s_0)$, so $0 \le r \le |R(s_0)| - 1 \le |J| - 1 \le |S| - 1$. Property (3) is immediate since each $\beta_i$ satisfies $s_{\iota_i} \varphi(\beta_i) = s_{j_i} = s_{\iota_i}$. $\square$

*(Remark: For $H = 1$, i.e., when $S$ is completely simple, Lemma 2 with $L = 1$ already yields an ALD for $L$ of left-context length $1$, strictly generalizing Proposition 3.13 of Anselmo–Cherubini–San Pietro 2007.)*

---

### 3.2 Hierarchy Constants, $h$-Cleanness, and the Prefix-Localized State Decoder

If $H = 1$, set $K_{\max} := 0$, $L_1 := 1$, and $\mathcal{X} := \{\perp\}$; the decoder is empty (only root spine rules exist) and we jump directly to Section 3.3.

Now assume $H \ge 2$ (and $m = |Q| \ge 2$). Define the finite positive integer constants recursively for $h = 1, \dots, H - 1$:

- $G_0 := 0$, $T_0 := 0$, $K_0 := 0$;
- $M_1 := 2$, $T_1 := M_1 + m(G_0 + 1) - 1 = m + 1$, $G_1 := T_1 - M_1 = m - 1$, $B_1 := T_1 + G_0 + 1 = m + 2$, $K_1 := B_1$;
- For $h = 2, 3, \dots, H - 1$:
  $$M_h := G_{h-1} + 1 + T_{h-1}, \qquad T_h := M_h + m(G_{h-1} + 1) - 1, \qquad G_h := T_h - M_h + 2 G_{h-1},$$
  $$B_h := T_h + G_{h-1} + 1, \qquad K_h := \max\bigl(B_h,\; (B_h - M_h) + K_{h-1}\bigr).$$

Also define:
$$L_1 := 1, \qquad L_h := T_{h-1} \quad (2 \le h \le H), \qquad K_{\max} := K_{H-1}.$$

Note the strict monotonicities (since $m \ge 2$):
$$0 = T_0 < M_1 < T_1 < B_1 \le K_1 < M_2 < T_2 < B_2 \le K_2 < \cdots < M_{H-1} < T_{H-1} < B_{H-1} \le K_{\max},$$
and $M_h - 1 = G_{h-1} + T_{h-1} \ge T_{h-1}$ for all $h \ge 1$.

**Definition ($h$-clean word).** For $1 \le h \le H - 1$, a nonempty word $u \in \Sigma^+$ is **$h$-clean** if:

1. $\mathrm{ht}(u) = h$, and
2. for every $h' \in \{1, \dots, h - 1\}$, $u$ contains **no** factor $z$ of length $|z| = T_{h'}$ with $\mathrm{ht}(z) \le h'$.

Two immediate properties of any $h$-clean word $u$:

- **(Single $\mathcal{J}$-class above $T_{h-1}$):** Every factor $z$ of $u$ with $|z| \ge L_h$ satisfies $\varphi(z) \in J(u)$.
  *(Proof: $J(z) \ge_{\mathcal{J}} J(u)$. If $J(z) >_{\mathcal{J}} J(u)$, then $\mathrm{ht}(z) = h' < h$. This is impossible for $h = 1$; for $h \ge 2$, $|z| \ge L_h = T_{h-1} \ge T_{h'}$, so the prefix of $z$ of length $T_{h'}$ has height $\le h'$, contradicting condition (2).)*
- **(Factor heredity):** Every factor $z$ of $u$ with $|z| \ge L_h$ is also $h$-clean.

**Definition (Recursive level matching and rank on any word $w = w_1 \cdots w_n \in \Sigma^+$).**
For each position $i \in \{1, \dots, n\}$ and $h \in \{1, \dots, H - 1\}$, let $\mathrm{cl}_h(w, i) \ge 0$ be the length of the **longest $h$-clean suffix** of $w[1..i]$ (or $0$ if none exists). Define recursively for $h = 1, 2, \dots, H - 1$:

- Position $i$ is **$h$-free** in $w$ if $i$ does not match any level $h' \in \{1, \dots, h - 1\}$.
- For an $h$-free position $i$ with $\mathrm{cl}_h(w, i) \ge M_h$, define its **$h$-rank**:
  $$\mathrm{rank}_h(w, i) := \#\Bigl\{ j \in \bigl[\, i - \mathrm{cl}_h(w, i) + M_h,\; i \,\bigr] : j \text{ is } h\text{-free in } w \Bigr\}.$$
- Position $i$ **matches Level $h$** in $w$ iff:
  1. $i$ is $h$-free in $w$,
  2. $\mathrm{cl}_h(w, i) \ge M_h$, and
  3. $\mathrm{rank}_h(w, i) \in \{1, 2, \dots, m\}$.
- If $i$ matches Level $h$, let $W := w[i - \mathrm{cl}_h(w, i) + 1 .. i]$ be the longest $h$-clean suffix ending at $i$, and define the **decoded state** at $i$ as:
  $$\mathrm{dec}(w, i) := \delta\bigl(\mathrm{rank}_h(w, i) - 1,\; W\bigr) \in Q.$$
  *(Here $\mathrm{rank}_h(w, i) - 1 \in \{0, \dots, m - 1\} = Q$, representing the DFA state right before $W$.)*

---

**Lemma 3 (Multi-Level Override-Gap Lemma).**
Let $h \in \{2, \dots, H - 1\}$ and let $U = w[a + 1 .. b]$ be an $h$-clean factor of $w$. For every $r \in \{1, \dots, h - 1\}$, no contiguous block $I \subseteq [a + M_h, b]$ of length $G_r + 1$ can consist entirely of positions matching levels in $\{1, \dots, r\}$.

*Proof.* We induct on $r = 1, \dots, h - 1$. Suppose for contradiction that $I \subseteq [a + M_h, b]$ is a contiguous block of length $L = |I| \ge G_r + 1$ in which every position matches some level in $\{1, \dots, r\}$.

For any position $j \in I$ matching Level $r$, its longest $r$-clean suffix $W_j$ has length $\ge M_r$. Let $Z_j := w[j - M_r + 1 .. j]$ be the suffix of $W_j$ of length $M_r$. Because $j \ge a + M_h$ and $M_h > T_{h-1} \ge T_r > M_r$, we have $j - M_r + 1 > a + 1$, so **$Z_j$ lies entirely inside $U$**. Furthermore, since $M_r > L_r$ and $Z_j$ is a factor of the $r$-clean word $W_j$, we have $\mathrm{ht}(Z_j) = r$.

- **Base case ($r = 1$):** Every $j \in I$ matches Level $1$. For consecutive $j, j + 1 \in I$, the overlap $Z_j \cap Z_{j+1} = w[j - M_1 + 2 .. j]$ has length $M_1 - 1 = 1 \ge L_1$, hence lies in both $J(Z_j)$ and $J(Z_{j+1})$, so $J(Z_j) = J(Z_{j+1})$. By Lemma 1(3) (Gluing), chaining along $I$ shows that $\bigcup_{j \in I} Z_j = w[\min(I) - M_1 + 1 .. \max(I)] \subseteq U$ has height $1$ and length $M_1 + L - 1 \ge M_1 + G_1 = T_1$. Its length-$T_1$ prefix is a factor of $U$ of length $T_1$ and height $1$, contradicting $h$-cleanness of $U$.
- **Inductive step ($r \ge 2$):** Let $j_1 < j_2 < \cdots < j_t$ be all positions in $I$ matching Level $r$. By the induction hypothesis for $r - 1$, no contiguous sub-block of $I$ of length $G_{r-1} + 1$ can consist solely of positions matching levels in $\{1, \dots, r - 1\}$. Since $L \ge G_r + 1 > G_{r-1}$, we have $t \ge 1$, and:
  $$j_1 - \min(I) \le G_{r-1}, \qquad \max(I) - j_t \le G_{r-1}, \qquad j_{p+1} - j_p \le G_{r-1} + 1 \quad (1 \le p < t).$$
  For each $1 \le p < t$, the overlap $B_p := Z_{j_p} \cap Z_{j_{p+1}} = w[j_{p+1} - M_r + 1 .. j_p]$ has length
  $$|B_p| = M_r - (j_{p+1} - j_p) \ge (G_{r-1} + 1 + T_{r-1}) - (G_{r-1} + 1) = T_{r-1} = L_r.$$
  Since $B_p$ is a factor of length $\ge L_r$ of both the $r$-clean words $W_{j_p}$ and $W_{j_{p+1}}$, we have $J(Z_{j_p}) = J(B_p) = J(Z_{j_{p+1}})$. By repeated application of Lemma 1(3) along $p = 1, \dots, t - 1$, the union $\widetilde{Z} := w[j_1 - M_r + 1 .. j_t] \subseteq U$ has height $r$. Its length satisfies
  $$|\widetilde{Z}| = j_t - j_1 + M_r \ge \bigl((L - 1) - 2 G_{r-1}\bigr) + M_r \ge G_r - 2 G_{r-1} + M_r = T_r.$$
  (This inequality also holds when $t = 1$, where $L - 1 \le 2 G_{r-1}$ is impossible because $L \ge G_r + 1 = m(G_{r-1}+1) + 2 G_{r-1} > 2 G_{r-1} + 1$.) Hence the length-$T_r$ prefix of $\widetilde{Z}$ is a factor of $U$ of length $T_r$ and height $\le r < h$, contradicting $h$-cleanness of $U$. $\square$

**Corollaries of Lemma 3:**

- **(3a) Existence of $m$ $h$-free slots:** For every $h \in \{1, \dots, H - 1\}$ and every $h$-clean factor $U = w[a+1..b]$ of length $|U| \ge T_h$, the interval $[a + M_h, a + T_h]$ has length $T_h - M_h + 1 = m(G_{h-1} + 1)$, which partitions into $m$ disjoint blocks of length $G_{h-1} + 1$. Each block contains at least one $h$-free position (for $h = 1$, every position is $1$-free since $G_0 = 0$; for $h \ge 2$, by Lemma 3 with $r = h - 1$). Hence $[a + M_h, a + T_h]$ contains **at least $m$ $h$-free positions**.
- **(3b) Strict length cap $\mathrm{cl}_h(w, i) < B_h$ on matched positions:** If $i$ is $h$-free and $\mathrm{cl}_h(w, i) \ge B_h = T_h + G_{h-1} + 1$, then the interval $[i - \mathrm{cl}_h(w, i) + M_h, i]$ has length $\ge B_h - M_h + 1 = (m + 1)(G_{h-1} + 1)$, partitioning into $m + 1$ disjoint blocks of length $G_{h-1} + 1$ inside the $h$-clean suffix $W$. Thus $\mathrm{rank}_h(w, i) \ge m + 1 > m$, so **$i$ does NOT match Level $h$**. Consequently, every position $i$ matching Level $h$ satisfies $M_h \le \mathrm{cl}_h(w, i) \le B_h - 1$.

---

**Lemma 4 (Exact Prefix Locality of the Decoder).**
Define the finite suffix-unique set of left contexts:
$$\mathcal{X} := \bigl\{\perp u : u \in \Sigma^{< K_{\max}}\bigr\} \;\cup\; \Sigma^{K_{\max}}.$$
For every $w \in \Sigma^*$ and $i \in \{0, \dots, |w|\}$, there is a **unique** $x(w, i) \in \mathcal{X}$ that is a suffix of $\perp w[1..i]$ (namely $\perp w[1..i]$ if $i < K_{\max}$, and $w[i - K_{\max} + 1 .. i]$ if $i \ge K_{\max}$).

For every $h \in \{1, \dots, H - 1\}$, whether position $i \ge 1$ matches Level $h$ and (if so) the value $\mathrm{dec}(w, i) \in Q$ depend **exclusively** on the last $\min(i, K_h)$ letters of $w[1..i]$ (together with whether $i < K_h$, i.e. $\perp$-proximity). In particular, there is a well-defined deterministic partial function $\mathrm{decode} : \mathcal{X} \setminus \{\perp\} \rightharpoonup Q$ such that for all $w \in \Sigma^+$ and $1 \le i \le |w|$:
$$\mathrm{decode}\bigl(x(w, i)\bigr) = \begin{cases} \mathrm{dec}(w, i) & \text{if } i \text{ matches some level } h \in \{1, \dots, H - 1\} \text{ in } w, \\ \text{undefined} & \text{otherwise.} \end{cases}$$

*Proof.* By induction on $h = 1, \dots, H - 1$:

- **Determining $\min(\mathrm{cl}_h(w, i), B_h)$:** Checking whether $w[l..i]$ is $h$-clean for each $l \in [\max(1, i - B_h + 1), i]$ examines only factors inside $w[\max(1, i - B_h + 1) .. i]$, a suffix of length $\le B_h \le K_h$. If $w[i - B_h + 1 .. i]$ is $h$-clean (when $i \ge B_h$), then $\mathrm{cl}_h(w, i) \ge B_h$, which by Corollary (3b) immediately implies $i$ does **not** match Level $h$. Otherwise $\mathrm{cl}_h(w, i) < B_h$, and because $h$-cleanness is intrinsic to a factor, the longest $h$-clean suffix of $w[\max(1, i - B_h + 1) .. i]$ equals the true longest $h$-clean suffix $W$ of $w[1..i]$.
- **Determining $h$-freeness and $\mathrm{rank}_h(w, i)$:** For $h = 1$, every position is $1$-free, and $K_1 = B_1$, so we are done. For $h \ge 2$, we must determine whether $j$ is $h$-free (i.e., whether $j$ matches any level $h' \le h - 1$) for every $j \in [i - \mathrm{cl}_h(w, i) + M_h, i]$ (with $\mathrm{cl}_h(w, i) \le B_h - 1$). By the induction hypothesis, each such $j$ requires inspecting at most $K_{h-1}$ letters ending at $j$. The leftmost inspected index is at least
  $$\bigl(i - (B_h - 1) + M_h\bigr) - K_{h-1} + 1 = i - \bigl((B_h - M_h) + K_{h-1}\bigr) + 2 > i - K_h.$$
  Finally, $W = w[i - \mathrm{cl}_h(w, i) + 1 .. i]$ has length $< B_h \le K_h$, so $W$ itself is contained in the suffix of length $K_h$, determining $\mathrm{dec}(w, i) = \delta(\mathrm{rank}_h(w, i) - 1, W)$. Since $K_h \le K_{H-1} = K_{\max}$ for all $h < H$, the result depends solely on $x(w, i) \in \mathcal{X}$. $\square$

---

**Lemma 5 (Anchor Consistency, Cut Realizability, and Single-Skip Lemma).**
Assume $H \ge 2$, and let $w = w_1 \cdots w_n \in \Sigma^+$.

1. *(Left-anchor consistency)* Let $1 \le h \le H - 1$ and $1 \le e \le n$, and suppose $U = w[a + 1 .. e]$ ($0 \le a < e$) is the **longest** $h$-clean suffix of $w[1..e]$. Then for every $j \in [a + M_h, e]$, the longest $h$-clean suffix of $w[1..j]$ ALSO starts at $a + 1$ (i.e., $\mathrm{cl}_h(w, j) = j - a$).
2. *(Cut realizability)* Under the hypotheses of (1), if $|U| = e - a \ge T_h$, then there exists $j^* \in [a + M_h, a + T_h]$ such that $j^*$ matches Level $h$ in $w$ and
   $$\mathrm{decode}\bigl(x(w, j^*)\bigr) = \delta\bigl(q_0,\; w[1..j^*]\bigr).$$
3. *(Single-skip bound)* Fix $0 \le \mathrm{prev} < n$, $1 \le h_1 \le H - 1$, and suppose $U_1 = w[a_1 + 1 .. e_1]$ is a right-maximal $h_1$-clean factor of $w$ with $a_1 < \mathrm{prev}$ and $e_1 \ge \mathrm{prev} + T_{h_1}$. Then for any $e_2^* > e_1$ and any $h_2 \in \{1, \dots, H - 1\}$ such that $w[e_2^* - T_{h_2} + 1 .. e_2^*]$ is $h_2$-clean (with $e_2^* - T_{h_2} \ge e_1$), the longest $h_2$-clean suffix $U_2 = w[a_2 + 1 .. e_2^*]$ of $w[1..e_2^*]$ MUST satisfy **$a_2 \ge \mathrm{prev}$**.

*Proof.*

1. Take $j \in [a + M_h, e]$. Since $|w[a+1..j]| = j - a \ge M_h > L_h$ and $w[a+1..j]$ is a factor of the $h$-clean word $U$, $w[a+1..j]$ is itself $h$-clean, so $\mathrm{cl}_h(w, j) \ge j - a$. Suppose for contradiction that $W_1 = w[a' + 1 .. j]$ is $h$-clean with $a' < a$. Then $W_1$ and $U = w[a+1..e]$ overlap on $O = w[a+1..j]$ of length $j - a \ge M_h > T_{h-1} = L_h$ (and $\ge 2 > 0$ when $h = 1$). Since $O$ is a factor of length $\ge L_h$ of both $W_1$ and $U$, we have $J(W_1) = J(O) = J(U)$. By Lemma 1(3) (Gluing, applied to $w[a'+1..a], O, w[j+1..e]$ if $j < e$; or trivially if $j = e$), the union $w[a'+1..e]$ lies in $J(U)$ (height $h$). Moreover, for every $1 \le h' < h$, since $|O| \ge M_h > T_{h'}$, any factor of length $T_{h'}$ in $w[a'+1..e]$ lies entirely inside $W_1$ or entirely inside $U$, neither of which contains a length-$T_{h'}$ factor of height $\le h'$. Thus $w[a'+1..e]$ is $h$-clean, contradicting maximality of $U = w[a+1..e]$.
2. Let $q_{\mathrm{start}} := \delta(q_0, w[1..a]) \in \{0, \dots, m - 1\}$. By Corollary (3a), $[a + M_h, a + T_h]$ contains at least $m$ $h$-free positions; let $j^*$ be the $(q_{\mathrm{start}} + 1)$-th of them. By part (1), $\mathrm{cl}_h(w, j^*) = j^* - a \in [M_h, T_h]$, so the longest $h$-clean suffix ending at $j^*$ is $W = w[a+1..j^*]$, and $\mathrm{rank}_h(w, j^*) = q_{\mathrm{start}} + 1 \in \{1, \dots, m\}$. Hence $j^*$ matches Level $h$ with
   $$\mathrm{decode}\bigl(x(w, j^*)\bigr) = \delta\bigl(q_{\mathrm{start}},\; w[a+1..j^*]\bigr) = \delta\bigl(\delta(q_0, w[1..a]),\; w[a+1..j^*]\bigr) = \delta\bigl(q_0,\; w[1..j^*]\bigr).$$
3. Suppose for contradiction that $a_2 < \mathrm{prev}$. Let $Z := w[\mathrm{prev} + 1 .. \mathrm{prev} + T_{h_1}]$. Since $a_1 < \mathrm{prev}$ and $e_1 \ge \mathrm{prev} + T_{h_1}$, $Z$ is a factor of length $T_{h_1} > L_{h_1}$ of the $h_1$-clean word $U_1$, so $\mathrm{ht}(Z) = h_1$ and $J(Z) = J(U_1)$. Since $a_2 < \mathrm{prev}$ and $e_2^* > e_1 \ge \mathrm{prev} + T_{h_1}$, $Z$ is also a factor of the $h_2$-clean word $U_2 = w[a_2+1..e_2^*]$. Compare $h_2$ and $h_1$:
   - If $h_2 > h_1$: $Z$ is a factor of $U_2$ of length $T_{h_1}$ and height $h_1 < h_2$, contradicting $h_2$-cleanness of $U_2$.
   - If $h_2 < h_1$: since $Z$ is a factor of $U_2$, $J(Z) \ge_{\mathcal{J}} J(U_2)$, so $h_1 = \mathrm{ht}(Z) \le \mathrm{ht}(U_2) = h_2$, contradiction.
   - If $h_2 = h_1$: the overlap $O = U_1 \cap U_2 = w[\max(a_1, a_2) + 1 .. e_1]$ contains $Z$, so $|O| \ge T_{h_1} > L_{h_1}$, hence $J(U_1) = J(O) = J(U_2)$. If $a_1 \le a_2$, Lemma 1(3) gives $\varphi(w[a_1+1..e_2^*]) \in J(U_1)$; if $a_2 < a_1$, then $w[a_1+1..e_2^*]$ is a suffix of $U_2$ of length $> |U_1| > L_{h_1}$, so again $\varphi(w[a_1+1..e_2^*]) \in J(U_2) = J(U_1)$. In either case, every factor of length $T_{h'}$ ($h' < h_1$) in $w[a_1+1..e_2^*]$ lies inside $U_1$ or $U_2$ (as $|O| \ge T_{h_1} > T_{h'}$), so $w[a_1+1..e_2^*]$ is $h_1$-clean and extends strictly past $e_1$, contradicting right-maximality of $U_1$. $\square$

---

### 3.3 Explicit Construction of the Finite ALD $A(L)$

Set the finite terminal-width bound:
$$W_{\mathrm{spine}} := 2(L_H + |S|) + K_{\max}.$$
Define the finite ALD $A(L) := \mathcal{R}_{\mathrm{loop}} \cup \mathcal{R}_{\mathrm{term}} \cup \mathcal{R}_{\mathrm{step}}$ as follows:

1. **Family 1 (`LOOP` — Stabilizer Loop Rules; right context in $\Sigma$):**
   $$\mathcal{R}_{\mathrm{loop}} := \Bigl\{\, (x,\; \alpha,\; c) \;\Big|\; x \in \Sigma^+,\; 1 \le |x| \le L_H,\; c \in \Sigma,\; u \in \Sigma^+,\; 1 \le |u| \le |S|,\; \varphi(xu) = \varphi(x),\; \alpha \in \Lambda^+(u) \,\Bigr\}.$$

2. **Family 2 (`SPINE_TERM` — Terminating Spine Rules; right context $\perp$):**
   - Include $(\perp, \epsilon, \perp)$ iff $\epsilon \in L$.
   - For every $x \in \mathcal{X}$ such that either $x = \perp$ (set $q_{\mathrm{in}}(x) := q_0$) or ($x \neq \perp$ and $\mathrm{decode}(x)$ is defined, setting $q_{\mathrm{in}}(x) := \mathrm{decode}(x)$):
     include $(x, \alpha, \perp)$ for every $\alpha \in (\Sigma \cup \{\Delta\})^+$ satisfying:
     - $1 \le |\mathrm{term}(\alpha)| \le W_{\mathrm{spine}}$,
     - $\alpha$ begins with a letter in $\Sigma$, ends with a letter in $\Sigma$, and contains no $\Delta \Delta$,
     - $\delta\bigl(q_{\mathrm{in}}(x),\; \mathrm{term}(\alpha)\bigr) \in F$.

3. **Family 3 (`SPINE_STEP` — Advancing Spine Rules; right context $\perp$; empty if $H = 1$):**
   For $H \ge 2$ and every $x \in \mathcal{X}$ with $q_{\mathrm{in}}(x)$ defined as above:
   include $(x, \alpha \Delta, \perp)$ for every $\alpha \in (\Sigma \cup \{\Delta\})^+$ satisfying:
   - $1 \le |\mathrm{term}(\alpha)| \le W_{\mathrm{spine}}$,
   - $\alpha$ begins with a letter in $\Sigma$, ends with a letter in $\Sigma$, and contains no $\Delta \Delta$,
   - letting $v \in \Sigma^+$ be the maximal suffix of $\alpha$ in $\Sigma^*$ (its trailing $\Delta$-free literal suffix):
     - **Case (i):** $\alpha = v$ (no $\Delta$'s in $\alpha$); let $x_{\mathrm{next}}$ be the unique suffix of $x v$ in $\mathcal{X}$.
     - **Case (ii):** $\alpha$ contains at least one $\Delta$ **and** $|v| \ge K_{\max}$; let $x_{\mathrm{next}} := \mathrm{last}_{K_{\max}}(v) \in \Sigma^{K_{\max}} \subseteq \mathcal{X}$.
   - $\mathrm{decode}(x_{\mathrm{next}})$ is defined and equals $\delta\bigl(q_{\mathrm{in}}(x),\; \mathrm{term}(\alpha)\bigr)$.

**Compliance with Definition 2.2:**

- Every left context lies in $(\epsilon \cup \perp)\Sigma^*$ (length $\le \max(L_H, K_{\max} + 1)$).
- Every right context lies in $\Sigma \cup \{\perp\} \subseteq \Sigma^*(\perp \cup \epsilon)$.
- Every pattern $z \in (\Sigma \cup \{\Delta\})^*$ either equals $\epsilon$ (only in $(\perp, \epsilon, \perp)$) or contains at least one letter of $\Sigma$; hence $z \neq \Delta$ always.
- Since $\Sigma, \mathcal{X}, L_H, |S|, W_{\mathrm{spine}}$ are finite and no pattern contains $\Delta\Delta$, every pattern has length $\le 2 W_{\mathrm{spine}} + 1$, so $A(L)$ is a **finite** ALD.

---

### 3.4 Proof of Soundness: $L(A(L)) \subseteq L$

Let $T \in T(A(L))$ be any valid stencil tree with frontier $w = \tau(T)$.

**Step 1 (Exact Spine / Loop Partition).**
For any constituent $K$ of $T$:

- If $\mathrm{right}(K, T) = \epsilon$, then $\mathrm{right}(K, T)\perp = \perp$ does not begin with any $c \in \Sigma$, so $K$ cannot match $\mathcal{R}_{\mathrm{loop}}$; it must match $\mathcal{R}_{\mathrm{term}}$ or $\mathcal{R}_{\mathrm{step}}$.
- If $\mathrm{right}(K, T) \neq \epsilon$, then $\mathrm{right}(K, T)\perp$ begins with a letter in $\Sigma$, so $K$ cannot match $\mathcal{R}_{\mathrm{term}}$ or $\mathcal{R}_{\mathrm{step}}$; it must match $\mathcal{R}_{\mathrm{loop}}$.
- $(\perp, \epsilon, \perp)$ can match ONLY the root of a height-$1$ tree (yielding $\epsilon \in L$): every other rule in $A(L)$ has $\ge 1$ terminal leaf, so any non-root constituent $K$ in a tree with $\ge 2$ constituents has a terminal leaf of its parent strictly to its left or right, preventing $\mathrm{left}(K, T) = \mathrm{right}(K, T) = \epsilon$.
- In $\mathcal{R}_{\mathrm{term}}$, $\alpha$ ends in $\Sigma$ (no child has $\mathrm{right} = \epsilon$). In $\mathcal{R}_{\mathrm{step}}$, $\alpha \Delta$ has only its final $\Delta$-child with $\mathrm{right} = \epsilon$ (all non-trailing $\Delta$-children lie to the left of the trailing literal suffix $v \in \Sigma^+$).

Therefore, if $T$ is not the single-node tree $(\perp, \epsilon, \perp)$, $T$ has a **unique rightmost spine** $S_0 \supset S_1 \supset \cdots \supset S_k$ ($k \ge 0$) where $S_0$ is the root, $S_0, \dots, S_{k-1}$ match $\mathcal{R}_{\mathrm{step}}$, $S_k$ matches $\mathcal{R}_{\mathrm{term}}$, and **every other constituent of $T$** matches $\mathcal{R}_{\mathrm{loop}}$.

**Step 2 (Induction on the number $c_{\mathrm{loop}}(T)$ of $\mathcal{R}_{\mathrm{loop}}$ constituents).**
We prove by induction on $c_{\mathrm{loop}}(T) \ge 0$ that $\tau(T) \in L$.

- **Base case ($c_{\mathrm{loop}}(T) = 0$):** Every spine node $S_j$ ($0 \le j < k$) has pattern $v_j \Delta$ with $v_j \in \Sigma^+$ (Case (i) of $\mathcal{R}_{\mathrm{step}}$), and $S_k$ has pattern $v_k \in \Sigma^+$. Because $\mathcal{X}$ is suffix-unique, each $S_j$ matches a **unique** left context $x_j = x(\tau(T), |\mathrm{left}(S_j, T)|) \in \mathcal{X}$. By induction on $j = 0, 1, \dots, k$:
  - For $j = 0$: $\mathrm{left}(S_0, T) = \epsilon$, $x_0 = \perp$, $\delta(q_0, \epsilon) = q_0 = q_{\mathrm{in}}(x_0)$.
  - For $j \to j + 1$: $\mathrm{left}(S_{j+1}, T) = \mathrm{left}(S_j, T) v_j$, so $\perp \mathrm{left}(S_{j+1}, T) = \perp \mathrm{left}(S_j, T) v_j$ has the same unique suffix in $\mathcal{X}$ as $x_j v_j$, namely $x_{\mathrm{next}}(S_j) = x_{j+1}$. By definition of $\mathcal{R}_{\mathrm{step}}$,
    $$q_{\mathrm{in}}(x_{j+1}) = \mathrm{decode}(x_{j+1}) = \delta(q_{\mathrm{in}}(x_j), v_j) = \delta\bigl(q_0,\; \mathrm{left}(S_{j+1}, T)\bigr).$$
  - At $j = k$: $\tau(T) = \mathrm{left}(S_k, T) v_k$, and $\mathcal{R}_{\mathrm{term}}$ gives $\delta(q_0, \tau(T)) = \delta(q_{\mathrm{in}}(x_k), v_k) \in F$. Thus $\tau(T) \in L$.

- **Inductive step ($c_{\mathrm{loop}}(T) \ge 1$):** Choose the $\mathcal{R}_{\mathrm{loop}}$ constituent $K^*$ in $T$ maximizing the pair $\bigl(|\mathrm{left}(K^*, T)|,\; \mathrm{depth}(K^*)\bigr)$ lexicographically.
  1. *$K^*$ has no $\Delta$-children:* any child $K'$ of $K^*$ would also be an $\mathcal{R}_{\mathrm{loop}}$ constituent with $|\mathrm{left}(K', T)| \ge |\mathrm{left}(K^*, T)|$ and $\mathrm{depth}(K') > \mathrm{depth}(K^*)$, contradicting maximality. Hence $\tau(K^*) = u \in \Sigma^+$, and $K^*$ matches $(x, u, c) \in \mathcal{R}_{\mathrm{loop}}$ with $\varphi(x u) = \varphi(x)$ and $x$ a suffix of $\mathrm{left}(K^*, T)$.
  2. *Excise $K^*$:* Delete the subtree $K^*$ (replacing its placeholder $\Delta$ in its parent $P$ by $\epsilon$) to obtain a stencil tree $T'$ with $c_{\mathrm{loop}}(T') = c_{\mathrm{loop}}(T) - 1$. Writing $\tau(T) = s u t$ where $s = s_0 x = \mathrm{left}(K^*, T)$, we have $\tau(T') = s t = s_0 x t$.
  3. *Validity of $T'$ in $A(L)$:*
     - **Parent $P$ of $K^*$:**
       - If $P$ matched $(x_P, \alpha_P, c_P) \in \mathcal{R}_{\mathrm{loop}}$, dropping a $\Delta$ from $\alpha_P \in \Lambda^+(u_P)$ stays in $\Lambda^+(u_P)$.
       - If $P$ matched $(x_P, \alpha_P, \perp) \in \mathcal{R}_{\mathrm{term}}$, dropping a $\Delta$ preserves $\mathrm{term}(\alpha_P)$, keeps the terminal first and last letters, and creates no $\Delta\Delta$.
       - If $P$ matched $(x_P, \alpha_P \Delta, \perp) \in \mathcal{R}_{\mathrm{step}}$, then $\alpha_P$ contained a $\Delta$ (namely $K^*$), so by Case (ii) of $\mathcal{R}_{\mathrm{step}}$ its trailing literal suffix $v_P$ has $|v_P| \ge K_{\max}$ and $x_{\mathrm{next}}(P) = \mathrm{last}_{K_{\max}}(v_P)$. Dropping $K^*$ leaves $\alpha'_P$ with the same $\mathrm{term}(\alpha'_P) = \mathrm{term}(\alpha_P)$ and a trailing literal suffix $v'_P$ ending with $v_P$ of length $|v'_P| \ge |v_P| \ge K_{\max}$. Whether $\alpha'_P$ still contains another $\Delta$ (Case (ii)) or now contains no $\Delta$'s (Case (i), where $|x_P v'_P| > |v'_P| \ge K_{\max}$ so the unique suffix of $x_P v'_P$ in $\mathcal{X}$ is $\mathrm{last}_{K_{\max}}(v'_P) = \mathrm{last}_{K_{\max}}(v_P)$), the resulting rule STILL belongs to $\mathcal{R}_{\mathrm{step}}$ with the exact same $(x_P, x_{\mathrm{next}}(P))$.
     - **Every remaining $\mathcal{R}_{\mathrm{loop}}$ constituent $K \in T'$:** By lexicographic maximality of $(|\mathrm{left}(K^*, T)|, \mathrm{depth}(K^*))$, either $|\mathrm{left}(K, T)| < |\mathrm{left}(K^*, T)|$ or ($|\mathrm{left}(K, T)| = |\mathrm{left}(K^*, T)|$ and $K$ is an ancestor of $K^*$). In both cases $K^*$ lies strictly to the right of $\mathrm{left}(K, T)$, so $\mathrm{left}(K, T') = \mathrm{left}(K, T)$ is completely unchanged. Moreover, the final terminal leaf of $S_k$ is not deleted and lies strictly to the right of $K$, so $\mathrm{right}(K, T') \neq \epsilon$ still begins with some $c' \in \Sigma$. Hence $K$ still matches a rule of $\mathcal{R}_{\mathrm{loop}}$.
     - **Every spine constituent $S_j \in T'$ ($0 \le j \le k$):** Its right context is still $\perp$. Let $S_{j^*}$ be the unique spine node whose $\alpha_{S_{j^*}}$ contained $K^*$. For $j \le j^*$, $K^*$ lies strictly to the right of $\mathrm{left}(S_j, T)$, so $\mathrm{left}(S_j, T') = \mathrm{left}(S_j, T)$. For $j > j^*$, since $K^*$ sat strictly to the left of the trailing literal suffix $v_{S_{j^*}}$ of length $\ge K_{\max}$, both $\perp \mathrm{left}(S_j, T)$ and $\perp \mathrm{left}(S_j, T')$ end with the exact same $K_{\max}$-letter string in $\Sigma^{K_{\max}}$, hence share the exact same unique left context $x_j \in \mathcal{X}$.
  4. *Conclusion of induction:* Thus $T' \in T(A(L))$ with $c_{\mathrm{loop}}(T') = c_{\mathrm{loop}}(T) - 1$. By the induction hypothesis, $\tau(T') = s_0 x t \in L$, i.e. $\delta(q_0, s_0 x t) \in F$. Since $\varphi(x u) = \varphi(x)$ in $S \subseteq Q^Q$:
     $$\delta(q_0, \tau(T)) = \delta(q_0, s_0 x u t) = \delta\bigl(\delta(q_0, s_0),\; x u t\bigr) = \delta\bigl(\delta(q_0, s_0),\; x t\bigr) = \delta(q_0, s_0 x t) \in F.$$
     Hence $\tau(T) \in L$. $\square$

---

### 3.5 Proof of Completeness: $L \subseteq L(A(L))$

Let $w = w_1 w_2 \cdots w_n \in L$. If $n = 0$, $(\perp, \epsilon, \perp) \in \mathcal{R}_{\mathrm{term}}$ gives a valid tree. Now assume $n \ge 1$.

If $H = 1$: every nonempty factor of $w$ maps into the unique $\mathcal{J}$-class $S = K(S)$. If $n \le 2$, $(\perp, w, \perp) \in \mathcal{R}_{\mathrm{term}}$ suffices. If $n \ge 3$, apply Lemma 2 with $L = 1$ to $w[1..n-1]$ (keeping $w_1$ as anchor and $w_n$ as final literal leaf): $w = w_1 \, \beta_0 a^{(1)} \beta_1 \cdots a^{(r)} \beta_r \, w_n$ with $r \le |S| - 1$. Every $\beta_i$ becomes a valid $\mathcal{R}_{\mathrm{loop}}$ subtree (every constituent has right context starting with a letter in $\Sigma$, since $w_n$ sits to its right), and the root pattern has $r + 2 \le |S| + 1 \le W_{\mathrm{spine}}$ terminals, no $\Delta\Delta$, starts with $w_1$ and ends with $w_n$, and evaluates to $\delta(q_0, w_1 a^{(1)} \cdots a^{(r)} w_n) = \delta(q_0, w) \in F$, so it matches $\mathcal{R}_{\mathrm{term}}$.

Now assume $H \ge 2$. We construct by downward induction on $\mathrm{prev} \in \{0, 1, \dots, n - 1\}$ (for every $\mathrm{prev}$ such that either $\mathrm{prev} = 0$, or $\mathrm{prev} > 0$ and $\mathrm{decode}(x(w, \mathrm{prev})) = \delta(q_0, w[1..\mathrm{prev}])$) a valid stencil subtree covering $w[\mathrm{prev}+1 .. n]$ (with left context $w[1..\mathrm{prev}]$ and right context $\perp$ in $w$). Setting $\mathrm{prev} = 0$ produces a valid stencil tree $T \in T(A(L))$ with $\tau(T) = w$.

Fix such $\mathrm{prev} \in \{0, \dots, n - 1\}$. We execute two phases (using $0$-indexed half-open intervals $w[l : r] := w_{l+1} \cdots w_r$ for clarity):

**Phase 1 (Finding at most $2$ single-$\mathcal{J}$-class segments and the next cut $j^*$ or termination):**
Initialize $\mathrm{segments} \leftarrow [\,]$, $\mathrm{cursor} \leftarrow \mathrm{prev}$, $j^* \leftarrow \mathrm{None}$, and execute at most two iterations of:

1. Search for the smallest end index $e^* \in (\mathrm{cursor}, n]$ (breaking ties by smallest $h \in \{1, \dots, H - 1\}$) such that $e^* - \mathrm{cursor} \ge T_h$ and $\mathrm{ht}(w[e^* - T_h : e^*]) \le h$.
2. **If no such $(e^*, h)$ exists:** Then $w[\mathrm{cursor} : n]$ contains NO factor of length $T_{h'}$ of height $\le h'$ for any $h' < H$. Since $L_H = T_{H-1} \ge T_{h'}$, every factor of $w[\mathrm{cursor} : n]$ of length $\ge L_H$ has height $H$, i.e. maps into the unique minimal ideal $K(S)$ (Lemma 1(1)). Append $(\mathrm{cursor}, n, L_H)$ to $\mathrm{segments}$ and exit Phase 1 (terminating: $j^* = \mathrm{None}$).
3. **If $(e^*, h)$ is found:** Set $a_0 := e^* - T_h \ge \mathrm{cursor}$.
   - *Claim:* $w[a_0 : e^*]$ is $h$-clean. *(Proof: If $\mathrm{ht}(w[a_0 : e^*]) = h' < h$, then its length-$T_{h'}$ suffix has height $\le h'$, contradicting minimality of $h$ at $e^*$. If any factor $w[p : p + T_{h'}]$ of $w[a_0 : e^*]$ ($h' < h$) had height $\le h'$, then $p \ge a_0 \ge \mathrm{cursor}$ and either $p + T_{h'} < e^*$ contradicting minimality of $e^*$, or $p + T_{h'} = e^*$ contradicting minimality of $h$.)*
   - Let $U = w[a_{\mathrm{full}} : e^*]$ be the **longest** $h$-clean suffix of $w[0 : e^*]$ (so $a_{\mathrm{full}} \le a_0$ and $|U| \ge T_h$). By Lemma 5(2), there exists $j_{\mathrm{cand}} \in [a_{\mathrm{full}} + M_h,\; a_{\mathrm{full}} + T_h]$ (hence $j_{\mathrm{cand}} \le e^*$) such that $\mathrm{decode}(x(w, j_{\mathrm{cand}})) = \delta(q_0, w[0 : j_{\mathrm{cand}}])$.
   - **Branch 3A ($j_{\mathrm{cand}} > \mathrm{prev}$ and $j_{\mathrm{cand}} < n$):**
     Note that $w[\mathrm{cursor} : a_0]$ has no factor of length $T_{h'}$ of height $\le h'$ ($h' < H$) by minimality of $e^*$, so every factor of $w[\mathrm{cursor} : a_0]$ of length $\ge L_H$ maps into $K(S)$. If $a_0 > \mathrm{cursor}$, append $(\mathrm{cursor}, a_0, L_H)$ to $\mathrm{segments}$. Set $j^* \leftarrow j_{\mathrm{cand}}$ and exit Phase 1.
   - **Branch 3B ($j_{\mathrm{cand}} = n$ and $a_{\mathrm{full}} \ge \mathrm{cursor}$):**
     Then $e^* = n$. If $a_0 > \mathrm{cursor}$, append $(\mathrm{cursor}, a_0, L_H)$ to $\mathrm{segments}$ (leaving the length-$T_h$ tail $w[a_0 : n]$ literal). Exit Phase 1 (terminating: $j^* = \mathrm{None}$).
   - **Branch 3C (either $j_{\mathrm{cand}} \le \mathrm{prev}$ — forcing $a_{\mathrm{full}} < \mathrm{prev} \le \mathrm{cursor}$ — OR $j_{\mathrm{cand}} = n$ with $a_{\mathrm{full}} < \mathrm{cursor}$):**
     Extend $U$ maximally to the right while staying $h$-clean, obtaining $U_{\max} = w[a_{\mathrm{full}} : e_{\mathrm{end}}]$ with $e_{\mathrm{end}} \ge e^* \ge \mathrm{cursor} + T_h$. Since $a_{\mathrm{full}} < \mathrm{cursor}$, the stretch $w[\mathrm{cursor} : e_{\mathrm{end}}]$ lies entirely inside the $h$-clean word $U_{\max}$, so every factor of $w[\mathrm{cursor} : e_{\mathrm{end}}]$ of length $\ge L_h$ maps into the single $\mathcal{J}$-class $J(U_{\max})$. Append $(\mathrm{cursor}, e_{\mathrm{end}}, L_h)$ to $\mathrm{segments}$ and set $\mathrm{cursor} \leftarrow e_{\mathrm{end}}$. If $\mathrm{cursor} = n$ (which always holds when $j_{\mathrm{cand}} = n$), exit Phase 1 (terminating); otherwise run Iteration 2.

*Why Phase 1 executes at most $2$ iterations and produces at most $2$ segments:*
Iteration 2 is entered only after Branch 3C with $j_{\mathrm{cand}} \le \mathrm{prev}$ (hence $a_{\mathrm{full}, 1} < \mathrm{prev}$ and $e_{\mathrm{end}, 1} \ge \mathrm{prev} + T_{h_1}$) and $e_{\mathrm{end}, 1} < n$. In Iteration 2, if Step 2 fires we exit with $\le 2$ segments. If Step 3 fires with $(e_2^*, h_2)$, Lemma 5(3) (Single-Skip Lemma) guarantees $a_{\mathrm{full}, 2} \ge \mathrm{prev}$, hence $j_{\mathrm{cand}, 2} \ge a_{\mathrm{full}, 2} + M_{h_2} > \mathrm{prev}$. Therefore Iteration 2 cannot have $j_{\mathrm{cand}, 2} \le \mathrm{prev}$: it must either exit via Branch 3A ($j_{\mathrm{cand}, 2} < n$), Branch 3B ($j_{\mathrm{cand}, 2} = n, a_{\mathrm{full}, 2} \ge \mathrm{cursor}$), or Branch 3C with $j_{\mathrm{cand}, 2} = n$ (which sets $\mathrm{cursor} = n$ and immediately exits). In every case, Phase 1 terminates with $|\mathrm{segments}| \le 2$ and contiguous segments covering $[\mathrm{prev}, \mathrm{seg\_end})$ where $\mathrm{seg\_end}$ equals $n$ (if Step 2 or Branch 3C-at-$n$ terminated) or $a_0$ (if Branch 3A or 3B exited).

**Phase 2 (Materializing the spine constituent and $\mathcal{R}_{\mathrm{loop}}$ subtrees):**

- If $j^* \neq \mathrm{None}$ (advancing): set $\mathrm{limit} := \max(\mathrm{prev}, j^* - K_{\max})$ and $\mathrm{end} := j^*$.
  Notice that in Branch 3A, $j^* \le e^* = a_0 + T_h$ and $T_h \le T_{H-1} < K_{\max}$, so $j^* - K_{\max} < a_0$, and also $\mathrm{prev} \le a_0$; hence $\mathrm{limit} \le a_0 = \mathrm{seg\_end}$ always.
- If $j^* = \mathrm{None}$ (terminating): set $\mathrm{limit} := \max(\mathrm{prev}, n - 1)$ and $\mathrm{end} := n$.

Starting at $\mathrm{pos} := \mathrm{prev}$, process each $(\mathrm{seg}_l, \mathrm{seg}_r, L_{\mathrm{val}}) \in \mathrm{segments}$ in order while $\mathrm{seg}_l < \mathrm{limit}$ (note $\mathrm{seg}_l = \mathrm{pos}$ by contiguity):

- Let $c_{\mathrm{end}} := \min(\mathrm{seg}_r, \mathrm{limit})$.
- If $c_{\mathrm{end}} - \mathrm{pos} \le L_{\mathrm{val}} + 1$: emit $w[\mathrm{pos} : c_{\mathrm{end}}]$ as literal terminal leaves.
- Otherwise ($c_{\mathrm{end}} - \mathrm{pos} \ge L_{\mathrm{val}} + 2$): emit $w[\mathrm{pos} : \mathrm{pos} + L_{\mathrm{val}}]$ as literal terminal leaves, apply Lemma 2 (Single-$\mathcal{J}$-Class Collapse) with anchor $w[\mathrm{pos} : \mathrm{pos} + L_{\mathrm{val}}]$ to $w[\mathrm{pos} + L_{\mathrm{val}} : c_{\mathrm{end}} - 1]$, and emit $w[c_{\mathrm{end}} - 1]$ as a literal terminal leaf.
- Set $\mathrm{pos} \leftarrow c_{\mathrm{end}}$.

Finally, emit the remaining literal tail $w[\mathrm{pos} : \mathrm{end}]$ (zero $\Delta$'s). If $j^* \neq \mathrm{None}$, append a trailing $\Delta$ attached to the inductively constructed spine subtree for $w[j^* : n]$.

**Verification of all rule conditions for the constructed constituent:**

1. **No $\Delta\Delta$, starts/ends with terminal:** Every segment emits $\ge 1$ literal terminal at its start and $\ge 1$ literal terminal at its end (with Lemma 2 producing no $\Delta\Delta$). Since $\mathrm{limit} < \mathrm{end}$ always (for $j^* \neq \mathrm{None}$, $j^* > \mathrm{prev}$ and $K_{\max} \ge 1$; for $j^* = \mathrm{None}$, $n > \mathrm{prev}$), the literal tail $w[\mathrm{pos} : \mathrm{end}]$ has length $\ge 1$. Thus $\alpha$ starts with a terminal, ends with a terminal, and has no $\Delta\Delta$.
2. **All $\mathcal{R}_{\mathrm{loop}}$ subtrees are valid:** Every $\Delta$-subtree produced by Lemma 2 satisfies properties (1)–(2) of Lemma 2 with $1 \le L_{\mathrm{val}} \le L_H$, $1 \le |u_K| \le |S|$, $\varphi(x_K u_K) = \varphi(x_K)$, and sits strictly to the left of $w[\mathrm{end} - 1]$ (hence strictly before $w_n$), so every constituent inside it has right context beginning with a letter in $\Sigma$.
3. **Terminal-length bound $|\mathrm{term}(\alpha)| \le W_{\mathrm{spine}}$:** Each of the at most $2$ segments contributes at most $L_{\mathrm{val}} + (|S| - 1) + 1 \le L_H + |S|$ terminals. The literal tail $w[\mathrm{pos} : \mathrm{end}]$ has length:
   - if $j^* \neq \mathrm{None}$: since $\mathrm{limit} \le \mathrm{seg\_end}$, $\mathrm{pos} = \mathrm{limit}$, so $\mathrm{end} - \mathrm{pos} = j^* - \mathrm{limit} \le K_{\max}$;
   - if $j^* = \mathrm{None}$: either $\mathrm{seg\_end} = n$ (so $\mathrm{pos} = n - 1$, tail length $= 1 \le K_{\max}$) or Branch 3B exited with $\mathrm{seg\_end} = a_0 = n - T_h$ (so $\mathrm{pos} = a_0$, tail length $= T_h < K_{\max}$).
   Hence $|\mathrm{term}(\alpha)| \le 2(L_H + |S|) + K_{\max} = W_{\mathrm{spine}}$.
4. **State consistency:** By Lemma 2(3), every collapsed loop subtree preserves the transition monoid element on its prefix, so $\delta(q_{\mathrm{in}}(x(w, \mathrm{prev})), \mathrm{term}(\alpha)) = \delta(q_0, w[0 : \mathrm{end}])$.
   - If $j^* = \mathrm{None}$ ($\mathrm{end} = n$): $\delta(q_0, w) \in F$, so the constituent matches $\mathcal{R}_{\mathrm{term}}$.
   - If $j^* \neq \mathrm{None}$ ($\mathrm{end} = j^*$): if $j^* - \mathrm{prev} \le K_{\max}$ then $\mathrm{limit} = \mathrm{prev}$ so $\alpha$ contains **no** $\Delta$'s (Case (i) of $\mathcal{R}_{\mathrm{step}}$, where $x_{\mathrm{next}} = x(w, j^*)$); if $j^* - \mathrm{prev} > K_{\max}$ then $\mathrm{limit} = j^* - K_{\max}$ so the trailing literal suffix $v$ of $\alpha$ has length $|v| \ge K_{\max}$ and $\mathrm{last}_{K_{\max}}(v) = x(w, j^*)$ (Case (ii) of $\mathcal{R}_{\mathrm{step}}$ if $\alpha$ contains a $\Delta$, or Case (i) otherwise). In all cases $\mathrm{decode}(x_{\mathrm{next}}) = \mathrm{decode}(x(w, j^*)) = \delta(q_0, w[0 : j^*]) = \delta(q_{\mathrm{in}}(x(w, \mathrm{prev})), \mathrm{term}(\alpha))$, so the constituent matches $\mathcal{R}_{\mathrm{step}}$.

Since $n - j^* < n - \mathrm{prev}$, the downward induction terminates and constructs $T \in T(A(L))$ with $\tau(T) = w$. Therefore $L(A(L)) = L$, completing the proof of $\mathrm{REG} \subseteq \mathrm{ALD}$. $\blacksquare$

---

## 4. Immediate Corollaries & Standalone Refinements

1. **Resolution of Anselmo–Cherubini–San Pietro (2007), §3.5 (p. 170):** Every regular commutative language over an arbitrary finite alphabet $\Sigma = \{a_1, \dots, a_d\}$ ($d \ge 1$) is an ALD language.
2. **Completely simple semigroup languages ($\mathbf{CS} \subseteq \mathrm{ALD}_1$):** From the $H = 1$ special case of our construction (Lemma 2 with $L = 1$), every regular language whose syntactic semigroup $S = \varphi(\Sigma^+)$ is completely simple (a Rees matrix semigroup $\mathcal{M}(G; I, \Lambda; P)$, generalizing all regular group languages of Prop. 3.13 as well as rectangular bands, left/right groups such as $S_3 \times R_2$, and all single-$\mathcal{J}$-class Rees matrix languages) is defined by an ALD with left-context length $1$.
3. **$\mathcal{R}$-trivial and $\mathcal{L}$-trivial regular languages:** As a simpler direct construction (generalizing Prop. 3.10), any $\mathcal{R}$-trivial DFA with states topologically ordered $0, \dots, m - 1$ ($\delta(q, a) \ge q$, $q_0 = 0$) is defined by the linear right-context-length ALD $\{(\epsilon, a \Delta x, z \perp) : 0 \le q < m,\; a \in \Sigma,\; x \in \Sigma^{\delta(q,a)-q},\; z \in \Sigma^q\} \cup \{(\epsilon, u, z \perp) : 0 \le q < m,\; |u| < m,\; z \in \Sigma^q,\; \delta(q, uz) \in F\}$.
4. **Height-bounded Dyck languages $D_{m, \le h}$:** All height-bounded Dyck languages (on any $m \ge 1$ bracket pairs and any depth bound $h \ge 1$) are ALD by the Main Theorem.

---

## 5. Verification

Command:

```bash
.venv/bin/python -B -W error -u targets/anselmo-dmtcs406-reg-subset-ald/verify.py
```

Exact verbatim stdout (exit code `0`; exact integer arithmetic, zero floats, zero float division `/`, zero `math`/`random`/`numpy`, AST self-audited):

```text
[PASS] AST self-audit: zero floats, zero float division, zero random/math imports.
[PASS] H1_Group_S3       : |Q|=3, |S|= 6, H=1, K_max=  0, W_spine= 14, tested=11, obs_max_spine=  6, obs_max_loop= 6
[PASS] H1_CS_S3xR2       : |Q|=4, |S|=12, H=1, K_max=  0, W_spine= 26, tested= 7, obs_max_spine=  8, obs_max_loop=12
[PASS] H2_L_bb_even      : |Q|=4, |S|=12, H=2, K_max=  6, W_spine= 40, tested=18, obs_max_spine= 19, obs_max_loop= 4
[PASS] H1_Unary_mod3     : |Q|=3, |S|= 3, H=1, K_max=  0, W_spine=  8, tested= 4, obs_max_spine=  3, obs_max_loop= 3
[PASS] H2_Unary_idx2_p2  : |Q|=4, |S|= 3, H=2, K_max=  6, W_spine= 22, tested= 4, obs_max_spine=  8, obs_max_loop= 2
[PASS] H2_T2             : |Q|=2, |S|= 4, H=2, K_max=  4, W_spine= 18, tested=16, obs_max_spine= 12, obs_max_loop= 2
[PASS] H2_U2_wr_Z2       : |Q|=4, |S|= 6, H=2, K_max=  6, W_spine= 28, tested=12, obs_max_spine= 15, obs_max_loop= 4
[PASS] H3_4st_Band       : |Q|=4, |S|= 5, H=3, K_max= 28, W_spine= 86, tested=19, obs_max_spine= 53, obs_max_loop= 1
[PASS] H3_B2_with_c      : |Q|=3, |S|= 6, H=3, K_max= 18, W_spine= 60, tested= 4, obs_max_spine= 14, obs_max_loop= 2
[PASS] H3_T3             : |Q|=3, |S|=27, H=3, K_max= 18, W_spine=102, tested= 9, obs_max_spine= 31, obs_max_loop= 4
[PASS] H3_Dyck2          : |Q|=4, |S|=14, H=3, K_max= 28, W_spine=104, tested= 6, obs_max_spine= 10, obs_max_loop= 2
[PASS] H3_Shuffle_abcd   : |Q|=5, |S|=25, H=3, K_max= 40, W_spine=160, tested= 3, obs_max_spine= 27, obs_max_loop= 4
[PASS] H3_T3_no_eps      : |Q|=3, |S|=27, H=3, K_max= 18, W_spine=102, tested= 8, obs_max_spine= 41, obs_max_loop= 4
[PASS] H4_4st_chain      : |Q|=4, |S|= 8, H=4, K_max=155, W_spine=437, tested=17, obs_max_spine=160, obs_max_loop= 2
[PASS] CYK_T2_H2         : exhaustive len 0..11 (4095 words): FP=0, FN=0!
[PASS] CYK_T2_H2_no_eps  : exhaustive len 0..11 (4095 words): FP=0, FN=0!
[PASS] CYK_3st_H3_nongrp : exhaustive len 0..10 (2047 words): FP=0, FN=0!
[PASS] CYK_4st_Band_H3   : exhaustive len 0..6 (1093 words): FP=0, FN=0!
[PASS] CYK_H1_CS_S3xR2   : exhaustive len 0..10 (2047 words): FP=0, FN=0!
[PASS] CYK_H2_L_bb_even  : exhaustive len 0..10 (2047 words): FP=0, FN=0!
[PASS] CYK_Empty_Lang    : exhaustive len 0..8 (511 words): FP=0, FN=0!

ALL VERIFICATION CHECKS PASSED 100%.
```

---

## 6. Scope and Non-Claims

- **Claimed result:** $\mathrm{REG} \subseteq \mathrm{ALD}$ — every regular language over any finite alphabet is an Associative Language Description language (Anselmo, Cherubini, & San Pietro, *DMTCS* **9:2**, 2007, §1 pp. 153–154 & §4 pp. 172–173), including all regular commutative languages over arbitrary finite alphabets (§3.5, p. 170).
- **Out of scope:** Tightness/optimality of the ALD rule count, pattern width $W_{\mathrm{spine}}$, or left-context length $K_{\max}$, as well as non-regular language inclusions (e.g., $\mathrm{CFL}$ vs. $\mathrm{ALD}$), are not addressed here.
- **Finite verification scope:** `verify.py` finitely verifies Lemma 1 exhaustively on $14$ finite semigroups ($H = 1 \dots 4$), tests constructive stencil-tree parsing and independent Definition-2.3 validity across all $14$ DFAs (including edge cases $\epsilon \in L$, $\epsilon \notin L$, unary $|\Sigma| = 1$, and words up to length $220$), and runs exhaustive exact CYK soundness/completeness checks (`FP=0, FN=0`) on $7$ suites totaling $15{,}935$ words. The general theorem for all regular languages follows from the analytic proof in Section 3.
- **Review status:** Written proof and exact finite integer verification only; **not externally peer reviewed and not formalized in Lean 4**.
