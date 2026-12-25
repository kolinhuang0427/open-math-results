# Proof That $L_{\mathrm{pca}}$ Is Not Recognizable by Data Automata (`arXiv:1106.1235v1`)

- **Target:** Zhilin Wu, *"A Decidable Extension of Data Automata"*, *EPTCS* `54:116–130` (GandALF 2011), `doi:10.4204/EPTCS.54.9`, `GandALF11-proceeding.tex:302–304, 327–329`.
- **Verdict:** **PROVED** — the data language $L_{\mathrm{pca}}$ of Example `exm-pca` is **not** recognizable by any data automaton (Theorem 1), nor directly by any extended data automaton (Corollary 2).

## Definitions (`GandALF11-proceeding.tex:83–98, 302–304`)

Let $\Sigma := \{a, b\}$ and let $\mathbb{D}$ be an infinite data domain. A **data word** is a pair $(w, \pi)$ with $w = w_1 \cdots w_\ell \in \Sigma^\ell$ and $\pi = \pi_1 \cdots \pi_\ell \in \mathbb{D}^\ell$. A **class** of $(w, \pi)$ is a maximal nonempty subset $X \subseteq \{1, \dots, \ell\}$ on which $\pi$ is constant. For a word $w' = w'_1 \cdots w'_\ell \in \Gamma^\ell$ and a class $X = \{i_1 < i_2 < \dots < i_t\}$, write $w'|_X := w'_{i_1} w'_{i_2} \cdots w'_{i_t} \in \Gamma^*$, and write $w' \oplus X \in (\Gamma \cup \{0\})^\ell$ for the word obtained by replacing $w'_i$ with $0$ for every $i \notin X$ (assuming $0 \notin \Gamma$).

- A **data automaton** $\mathcal{D} = (\mathcal{A}, \mathcal{B})$ consists of a nondeterministic letter-to-letter transducer $\mathcal{A}: \Sigma^* \to \Gamma^*$ (over a finite alphabet $\Gamma$) and a finite automaton $\mathcal{B}$ over $\Gamma$. It accepts $(w, \pi)$ iff $\mathcal{A}$ can output some $w' \in \Gamma^{|w|}$ from $w$ such that $w'|_X \in L(\mathcal{B})$ for every class $X$ of $(w, \pi)$.
- An **extended data automaton** (`ACW09`, `GandALF11-proceeding.tex:94–99`) replaces $\mathcal{B}$ by a finite automaton over $\Gamma \cup \{0\}$ and requires $w' \oplus X \in L(\mathcal{B})$ for every class $X$ of $(w, \pi)$.
- The language $L_{\mathrm{pca}} \subseteq (\{a, b\} \times \mathbb{D})^*$ consists of all data words $(w, \pi)$ such that for all indices $1 \le i < j \le |w|$ with $w_i = w_j = a$ and $\pi_i = \pi_j$, there exists $k$ with $i < k < j$, $w_k = b$, and $\pi_k \ne \pi_i$.

*(Note: Theorem 1 does not even require $\mathcal{A}$ to be finite-state or computable, nor $\mathcal{B}$ to be regular! It refutes any data-blind length-preserving relation $\mathcal{A} \subseteq \Sigma^* \times \Gamma^*$ paired with any class language $L(\mathcal{B}) \subseteq \Gamma^*$.)*

## Lemma 1 (Sharp Monochromatic 2-Path Lemma)

Let $C$ be a finite set of size $c := |C| \ge 1$, and let $n := 2^c + 1$. For every coloring
$$\chi : \{ (r, s) \in \mathbb{N}^2 \mid 1 \le r < s \le n \} \to C,$$
there exist indices $1 \le r_1 < r_2 < r_3 \le n$ such that $\chi(r_1, r_2) = \chi(r_2, r_3)$.

**Proof.** For each $k \in \{1, \dots, n\}$, define the subset of outgoing colors
$$S(k) := \{ \chi(k, s) \mid k < s \le n \} \subseteq C.$$
Since there are $n = 2^c + 1$ indices and only $2^c$ subsets of $C$, by the pigeonhole principle there exist $1 \le r_1 < r_2 \le n$ such that $S(r_1) = S(r_2)$. Put $\gamma := \chi(r_1, r_2)$. Because $r_1 < r_2$, we have $\gamma \in S(r_1) = S(r_2)$. By definition of $S(r_2)$, there exists $r_3$ with $r_2 < r_3 \le n$ such that $\chi(r_2, r_3) = \gamma = \chi(r_1, r_2)$. $\blacksquare$

*(Remark: The bound $n = 2^c + 1$ is tight for $c = 1$ ($n = 2$) and $c = 2$ ($n = 4$, with $\chi(1,2)=2$, $\chi(1,3)=\chi(1,4)=\chi(2,3)=\chi(2,4)=1$, $\chi(3,4)=2$, which has outgoing sets $\{1,2\}, \{1\}, \{2\}, \emptyset$ and zero monochromatic 2-paths).)*

## Theorem 1 ($L_{\mathrm{pca}}$ Is Not Recognizable by Any Data Automaton)

No data automaton $\mathcal{D} = (\mathcal{A}, \mathcal{B})$ recognizes $L_{\mathrm{pca}}$.

**Proof.** Suppose for contradiction that $\mathcal{D} = (\mathcal{A}, \mathcal{B})$ with finite output alphabet $\Gamma$ recognizes $L_{\mathrm{pca}}$. Notice $\Gamma$ must be nonempty because $L_{\mathrm{pca}}$ contains nonempty words; set $g := |\Gamma| \ge 1$ and $n := 2^{g^2} + 1$.

Pick $\binom{n}{2} + 1$ pairwise distinct data values from the infinite domain $\mathbb{D}$:
- one separator value $d_0 \in \mathbb{D}$, and
- one distinct value $d_{r, s} \in \mathbb{D}$ for each pair of integers $1 \le r < s \le n$.

For each $k \in \{1, \dots, n\}$, define the $a$-only block $B_k$ of length $n - 1$ as the concatenation
$$B_k := \Bigl(\prod_{s = k + 1}^{n} (a, d_{k, s})\Bigr) \cdot \Bigl(\prod_{r = 1}^{k - 1} (a, d_{r, k})\Bigr),$$
where products concatenate in increasing order of the index. Thus, within $B_k$, every position carrying a pair $(k, s)$ with $s > k$ precedes every position carrying a pair $(r, k)$ with $r < k$. Define the data word
$$(w, \pi) := B_1\,(b, d_0)\,B_2\,(b, d_0)\,\cdots\,(b, d_0)\,B_n$$
(of total length $n(n - 1) + (n - 1) = n^2 - 1$).

1. **$(w, \pi) \in L_{\mathrm{pca}}$:**
   The data value $d_0$ appears only at $b$-positions (no $a$-positions). Each data value $d_{r, s}$ ($1 \le r < s \le n$) appears at **exactly two** positions in $(w, \pi)$: once inside $B_r$ (call this position $i_{r, s}$) and once inside $B_s$ (call this position $j_{r, s}$), both labeled $a$. Because $r < s$, the separator $(b, d_0)$ immediately following $B_r$ lies strictly between $i_{r, s}$ and $j_{r, s}$, and $d_0 \ne d_{r, s}$. Therefore $(w, \pi) \in L_{\mathrm{pca}}$.

2. **Finding a swappable pair of classes:**
   Since $\mathcal{D}$ accepts $(w, \pi)$, there exists an output word $w' \in \Gamma^{|w|}$ produced by $\mathcal{A}$ on $w$ such that $w'|_X \in L(\mathcal{B})$ for every class $X$ of $(w, \pi)$. Define a coloring $\chi$ of $\{(r, s) : 1 \le r < s \le n\}$ with color set $C := \Gamma \times \Gamma$ ($|C| = g^2$) by
   $$\chi(r, s) := \bigl(w'_{i_{r, s}},\; w'_{j_{r, s}}\bigr) \in \Gamma \times \Gamma.$$
   By Lemma 1 (with $c = g^2$ and $n = 2^{g^2} + 1$), there exist $1 \le r_1 < r_2 < r_3 \le n$ and a single pair $(\alpha, \beta) \in \Gamma \times \Gamma$ such that
   $$\chi(r_1, r_2) = \chi(r_2, r_3) = (\alpha, \beta).$$
   Set $d_1 := d_{r_1, r_2}$ and $d_2 := d_{r_2, r_3}$, and name the four distinct positions
   $$p_1 := i_{r_1, r_2} \in B_{r_1}, \qquad p_3 := i_{r_2, r_3} \in B_{r_2}, \qquad p_2 := j_{r_1, r_2} \in B_{r_2}, \qquad p_4 := j_{r_2, r_3} \in B_{r_3}.$$
   Then:
   - $p_1 < p_3$ (since $B_{r_1}$ precedes $B_{r_2}$),
   - $p_3 < p_2$ (since inside $B_{r_2}$, $i_{r_2, r_3}$ with $r_3 > r_2$ precedes $j_{r_1, r_2}$ with $r_1 < r_2$),
   - $p_2 < p_4$ (since $B_{r_2}$ precedes $B_{r_3}$),
   so $p_1 < p_3 < p_2 < p_4$. Moreover, $w'_{p_1} = w'_{p_3} = \alpha$ and $w'_{p_2} = w'_{p_4} = \beta$, and the classes of $d_1$ and $d_2$ in $(w, \pi)$ are $\{p_1, p_2\}$ and $\{p_3, p_4\}$ respectively, so $\alpha\beta = w'|_{\{p_1, p_2\}} \in L(\mathcal{B})$.

3. **Data swap yields $(w, \pi') \notin L_{\mathrm{pca}}$ accepted by $\mathcal{D}$:**
   Define $\pi': \{1, \dots, |w|\} \to \mathbb{D}$ by swapping the data values at $p_1$ and $p_3$:
   $$\pi'(p_1) := d_2, \qquad \pi'(p_3) := d_1, \qquad \pi'(p) := \pi(p) \text{ for all } p \notin \{p_1, p_3\}.$$
   - **$\mathcal{D}$ accepts $(w, \pi')$:** The tag sequence $w \in \{a, b\}^*$ is unchanged, so the nondeterministic transducer $\mathcal{A}$ can still produce the exact same output word $w' \in \Gamma^{|w|}$. The classes of $(w, \pi')$ are identical to those of $(w, \pi)$ except for $d_1$ and $d_2$, which become:
     - class of $d_1$: $\{p_3, p_2\}$ with $p_3 < p_2$, giving $w'|_{\{p_3, p_2\}} = w'_{p_3} w'_{p_2} = \alpha\beta \in L(\mathcal{B})$;
     - class of $d_2$: $\{p_1, p_4\}$ with $p_1 < p_4$, giving $w'|_{\{p_1, p_4\}} = w'_{p_1} w'_{p_4} = \alpha\beta \in L(\mathcal{B})$.
     Hence $w'|_X \in L(\mathcal{B})$ for every class $X$ of $(w, \pi')$, so $\mathcal{D}$ accepts $(w, \pi')$.
   - **$(w, \pi') \notin L_{\mathrm{pca}}$:** We have $p_3 < p_2$, $w_{p_3} = w_{p_2} = a$, and $\pi'(p_3) = \pi'(p_2) = d_1$. Because both $p_3$ and $p_2$ lie inside the block $B_{r_2}$, every position $k$ with $p_3 < k < p_2$ also lies inside $B_{r_2}$ and therefore has tag $w_k = a \ne b$. Thus no occurrence of $b$ lies between $p_3$ and $p_2$, so $(w, \pi') \notin L_{\mathrm{pca}}$.

This contradicts the assumption that $\mathcal{D}$ recognizes $L_{\mathrm{pca}}$. $\blacksquare$

## Corollary 2 (Direct Proof for Extended Data Automata)

As a consistency check with `ACW09` (`GandALF11-proceeding.tex:99`, $\mathrm{EDA} \equiv \mathrm{DA}$), no extended data automaton $\mathcal{D} = (\mathcal{A}, \mathcal{B})$ (with finite output alphabet $\Gamma$, $g := |\Gamma| \ge 1$, and deterministic complete DFA $\mathcal{B} = (Q, \Gamma \cup \{0\}, \delta, q_0, F)$, $t := |Q| \ge 1$) recognizes $L_{\mathrm{pca}}$ either.

**Proof.** Observe first that for any state $q \in Q$, the sequence $q_m := \delta^*(q, 0^m)$ repeats within the first $t + 1$ entries ($q_i = q_j$ for some $0 \le i < j \le t$), entering a cycle of length $c = j - i \in \{1, \dots, t\}$ dividing $t!$. Hence for all $u, v \ge t$ with $u \equiv v \pmod{t!}$, we have $\delta^*(q, 0^u) = \delta^*(q, 0^v)$.

Set $P := 2 \cdot t!$ (so $P - 1 \ge t$ for every $t \ge 1$) and $n := 2^{g^2} + 1$. Take the word $(w_0, \pi_0)$ of length $n^2 - 1$ from Theorem 1, prepend $P$ dummy symbols $(a, f)$, and replace each symbol $(x, d)$ of $(w_0, \pi_0)$ by $(x, d)$ followed by $P - 1$ dummy symbols $(a, f)$, using pairwise distinct fresh data values $f \in \mathbb{D}$ (each appearing exactly once) for every dummy position. Let $(w, \pi)$ be the resulting data word of length $\ell = P + (n^2 - 1) P = n^2 P$.
- Still $(w, \pi) \in L_{\mathrm{pca}}$ (every dummy data value forms a singleton class; every $d_{r, s}$ still has a separator $(b, d_0)$ between its two occurrences).
- Every non-dummy position sits at an index of the form $1 + mP$ ($1 \le m \le n^2 - 1$), so:
  - $p - 1 = mP \ge P > t$ and $p - 1 \equiv 0 \pmod{t!}$, hence $\delta^*(q_0, 0^{p - 1})$ is the **same** state $q_*$ for every non-dummy position $p$;
  - for any two non-dummy positions $p < p'$, the gap $p' - p - 1 = (m' - m)P - 1 \ge P - 1 \ge t$ satisfies $p' - p - 1 \equiv -1 \pmod{t!}$, hence $\delta^*(q, 0^{p' - p - 1})$ depends **only** on $q \in Q$ (not on $p$ or $p'$)!
- Applying Lemma 1 to $\chi(r, s) = (w'_{i_{r, s}}, w'_{j_{r, s}}) \in \Gamma^2$ gives $r_1 < r_2 < r_3$ and $(\alpha, \beta) \in \Gamma^2$ with non-dummy positions $p_1 < p_3 < p_2 < p_4$ (where $p_3, p_2$ lie in the padded block $B_{r_2}$, which contains only $a$-positions — real and dummy).
- Swapping the data values $d_1, d_2$ at $p_1, p_3$ leaves $w$, $w'$, and all other classes (including all singleton dummy classes and $d_0$) unchanged, while:
  - on $d_1$: $w' \oplus \{p_3, p_2\} = 0^{p_3 - 1} \alpha 0^{p_2 - p_3 - 1} \beta 0^{\ell - p_2}$ sends $q_0$ to the **exact same state** as $w' \oplus \{p_1, p_2\} = 0^{p_1 - 1} \alpha 0^{p_2 - p_1 - 1} \beta 0^{\ell - p_2}$ (same $q_*$ before $\alpha$, same transition on $0^{\text{gap}}$ between $\alpha$ and $\beta$, identical suffix $0^{\ell - p_2}$), hence lies in $L(\mathcal{B})$;
  - on $d_2$: $w' \oplus \{p_1, p_4\} = 0^{p_1 - 1} \alpha 0^{p_4 - p_1 - 1} \beta 0^{\ell - p_4}$ sends $q_0$ to the **exact same state** as $w' \oplus \{p_3, p_4\} = 0^{p_3 - 1} \alpha 0^{p_4 - p_3 - 1} \beta 0^{\ell - p_4}$, hence lies in $L(\mathcal{B})$.
- Yet $p_3 < p_2$ carry $(a, d_1)$ inside the padded block $B_{r_2}$, with zero $b$-positions between them, so $(w, \pi') \notin L_{\mathrm{pca}}$. Contradiction! $\blacksquare$

## Computational Verification
See exact zero-float [verify.py](verify.py) (AST clean: zero floats, zero `/`, zero `float()`). It verifies:
1. Lemma 1 exhaustively on all $1$-colorings ($n = 3$) and all $2$-colorings of $K_4$ ($64$ colorings; confirms explicit sharpness counterexample with $0$ monochromatic 2-paths) and $K_5$ ($1024$ colorings; $100\%$ contain a monochromatic 2-path), plus $500$ random $3$-colorings at $n = 9$ and $200$ random $4$-colorings at $n = 17$.
2. Theorem 1 end-to-end construction and swap on $g = 1$ ($n = 3$), $g = 2$ ($n = 17$), and $g = 3$ ($n = 513$): checks $(w, \pi) \in L_{\mathrm{pca}}$, $(w, \pi') \notin L_{\mathrm{pca}}$, identical tag word $w$, identical output word $w'$, and exact bit-for-bit equality of class strings $w'|_X$ on every class (including adversarial periodic/alternating output assignments designed to avoid $\alpha = \beta$ and avoid $cc \in L(\mathcal{B})$).
3. Corollary 2 end-to-end verification: checks the $0$-cycle congruence lemma on all deterministic maps for $t = 1..3$ plus random $t = 4, 5$, and executes a full EDA fooling swap ($t = 3, g = 2, P = 12, n = 17$, length $3468$) verifying $(w, \pi) \in L_{\mathrm{pca}}$, $(w, \pi') \notin L_{\mathrm{pca}}$, and identical DFA final state on every class.
4. Direct sanity check that the 3-state 0-priority class automaton of Example `exm-pca` accepts exactly $L_{\mathrm{pca}}$ on all data words over $\{a, b\}$ of length $\le 5$ up to data-value renaming (all restricted growth string partitions, $1{,}954$ words).
