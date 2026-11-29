# Unconditional Collapse of $\mathsf{CF} = \mathsf{Ker}$ to $\mathsf{P} = \mathsf{NP}$ (Relativized to Every Oracle) and Logspace Analog

**Target:** `fortnow-2009-cf-ker-peq-oracle`  
**Primary Source:** Lance Fortnow and Joshua A. Grochow, *"Complexity Classes of Equivalence Problems Revisited"*, `arXiv:0907.4775v2` (*Information and Computation* 209(4):748–763, April 2011, `DOI:10.1016/j.ic.2011.01.006`), Section 5.2 (*Oracles for $\mathsf{PEq}$, $\mathsf{Ker}$, and $\mathsf{CF}$*, `kernels.tex` L636–765) and Section 6.1 (*Logarithmic Space*, `kernels.tex` L770–787).

**Verbatim Primary-Source Open Questions (`0907.4775v2/kernels.tex`):**
- **Open Question 5.10 (`open:CFvsKer`, Section 5.2, L763):**
  > *"Does $\mathsf{CF} = \mathsf{Ker}$ imply $\mathsf{P} = \mathsf{NP}$? Or is there an oracle relative to which $\mathsf{CF} = \mathsf{Ker}$ but nonetheless $\mathsf{P} \neq \mathsf{NP}$? Further, is there an oracle relative to which $\mathsf{P} \neq \mathsf{NP}$ but $\mathsf{CF} = \mathsf{Ker} = \mathsf{PEq}$?"*
- **Section 6.1 Logspace Question (`kernels.tex`, L784):**
  > *"Does $\mathsf{CF}(\mathsf{FL}) = \mathsf{Ker}(\mathsf{FL})$ imply $\mathsf{NL} = \mathsf{UL}$?"*
- *(Companion Open Question 5.11, `open:CF!=Ker=PEq`, Section 5.2, L765: "Is there an oracle relative to which $\mathsf{CF} \neq \mathsf{Ker} = \mathsf{PEq}$?")*

**Definitions (`kernels.tex` Definition 1.1 L169–176, §2.1 L285–287, §2.2 L303–308):**
Over a finite alphabet $\Sigma$ containing $\{0, 1\}$, for an equivalence relation $R \subseteq \Sigma^* \times \Sigma^*$:
- $\mathsf{PEq}$ consists of equivalence relations $R$ decidable in $\mathsf{P}$.
- $\mathsf{Ker} = \mathsf{Ker}(\mathsf{FP})$ consists of equivalence relations $R = \operatorname{Ker}(f) := \{(y, z) : f(y) = f(z)\}$ for a total polynomial-time computable function $f \in \mathsf{FP}$ (a *complete invariant* for $R$).
- $\mathsf{CF} = \mathsf{CF}(\mathsf{FP})$ consists of equivalence relations $R$ possessing a *canonical form* $g \in \mathsf{FP}$, i.e., a total function $g \in \mathsf{FP}$ satisfying $y \sim_R g(y)$ for all $y \in \Sigma^*$ and $y \sim_R z \implies g(y) = g(z)$.
- $\mathsf{FL}$ is the class of all total functions computable by deterministic logarithmic-space transducers (equivalently, output length and each output bit are computable in $O(\log |z|)$ space, with polynomial output length $|g(z)| \le |z|^{O(1)}$); $\mathsf{Ker}(\mathsf{FL})$ and $\mathsf{CF}(\mathsf{FL})$ are defined analogously with $f, g \in \mathsf{FL}$.
- An equivalence relation $R$ is *polynomially bounded* if there exists a polynomial $p$ such that $y \sim_R z \implies |y| \le p(|z|)$; for any class $\mathcal{C}$ of equivalence relations, $\mathcal{C}_p$ denotes its polynomially bounded subclass. Crucially, the unrestricted classes $\mathsf{CF}, \mathsf{Ker}, \mathsf{PEq}, \mathsf{CF}(\mathsf{FL}), \mathsf{Ker}(\mathsf{FL})$ impose **no** polynomial-boundedness restriction. All classes relativize to an arbitrary oracle $A \subseteq \{0, 1\}^*$ via $\mathsf{FP}^A$, $\mathsf{P}^A$, $\mathsf{NP}^A$ (written $\mathsf{CF}^A := \mathsf{CF}(\mathsf{FP}^A)$, $\mathsf{Ker}^A := \mathsf{Ker}(\mathsf{FP}^A)$, $\mathsf{PEq}^A := \mathsf{P}^A\mathsf{Eq}$).

**Summary of Results:**
1. **Complete Resolution of Open Question 5.10 (`open:CFvsKer` — all three parts):** Using Ladner delayed diagonalization, we prove (**Theorem 1**) that relative to **every** oracle $A$ (including $A = \emptyset$), $\mathsf{CF}^A = \mathsf{Ker}^A \implies \mathsf{P}^A = \mathsf{NP}^A$. Thus the answers to the three questions of Open Question 5.10 are **YES**, **NO**, and **NO**, respectively (**Corollary 1**).
2. **Exact Sharp Super-Polynomial Phase Transition:** Theorem 1 holds even when restricted to equivalence relations with **finite** equivalence classes whose cross-element length growth is bounded by $n^{\beta(n)}$ for *any* unbounded nondecreasing polynomial-time computable $\beta(n) = \omega(1)$. Combined with Fortnow–Grochow's Theorem 5.5(2) / Lemma 5.9 (which gives an oracle $B$ with $\mathsf{P}^B \neq \mathsf{NP}^B$ and $\mathsf{CF}_p^B = \mathsf{Ker}_p^B$), this pins down polynomial boundedness ($\beta(n) = O(1)$ vs. $\beta(n) = \omega(1)$) as the exact threshold and shows $\mathsf{CF}_p^B = \mathsf{Ker}_p^B \land \mathsf{CF}^B \neq \mathsf{Ker}^B$ (**Corollary 2(1)**).
3. **Logarithmic-Space Analog (Section 6.1, L784):** Using a space-and-step-bounded Ladner delayed diagonalization on directed $s$-$t$ connectivity ($\mathrm{STCON}$), we prove (**Theorem 2**) the strictly stronger unconditional implication $\mathsf{CF}(\mathsf{FL}) = \mathsf{Ker}(\mathsf{FL}) \implies \mathsf{L} = \mathsf{NL}$ (hence $\mathsf{NL} = \mathsf{UL}$, non-vacuously even alongside Hoza's Nov 2026 ECCC TR26-323 claim of $\mathsf{NL} = \mathsf{UL}$), again at the sharp finite-class $n^{\beta(n)}$ boundary for any $\mathsf{FL}$-computable $\beta(n) = \omega(1)$.
4. **Scope Note on Open Question 5.11 (`open:CF!=Ker=PEq`, L765):** As an immediate corollary of Theorem 1 (**Corollary 2(2)**), an oracle $O$ satisfies $\mathsf{CF}^O \neq \mathsf{Ker}^O = \mathsf{PEq}^O$ if and only if $\mathsf{P}^O \neq \mathsf{NP}^O$ and $\mathsf{Ker}^O = \mathsf{PEq}^O$. Open Question 5.11 itself remains open.

---

## 1. Main Theorems and Corollaries

For any function $\beta : \mathbb{N} \to \mathbb{N}$ and any class $\mathcal{C}$ of equivalence relations over $\Sigma^*$, define the subclass $\mathcal{C}_{n^{\beta(n)}}^{\mathrm{fin}}$ to consist of all equivalence relations $R \in \mathcal{C}$ such that:
1. every $R$-equivalence class $[y]_R$ is **finite**, and
2. for all distinct $y, z \in \Sigma^*$ with $y \sim_R z$, letting $\ell := \min(|y|, |z|)$, we have $\ell \ge 2$ and $\max(|y|, |z|) \le \ell^{\beta(\ell)}$.

**Theorem 1 (Sharp Super-Polynomial Collapse for $\mathsf{CF} = \mathsf{Ker}$ Relative to Every Oracle).**
*Let $A \subseteq \{0, 1\}^*$ be an arbitrary oracle, and let $\beta : \mathbb{N} \to \mathbb{N}$ be any unbounded, nondecreasing function computable in deterministic polynomial time (given $n$ in binary, or $1^n$ in unary, $\beta(n)$ is computable in time $\mathrm{poly}(n)$). Then:*
$$\mathsf{CF}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FP}^A) = \mathsf{Ker}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FP}^A) \implies \mathsf{P}^A = \mathsf{NP}^A.$$

**Corollary 1 (Complete Resolution of Fortnow–Grochow Open Question 5.10, `open:CFvsKer`).**
*For every oracle $A \subseteq \{0, 1\}^*$, $\mathsf{CF}^A = \mathsf{Ker}^A \implies \mathsf{P}^A = \mathsf{NP}^A$. In particular:*
1. $\mathsf{CF} = \mathsf{Ker} \implies \mathsf{P} = \mathsf{NP}$ *(answering the first question **YES**);*
2. *there exists **no** oracle $A$ relative to which $\mathsf{CF}^A = \mathsf{Ker}^A$ and $\mathsf{P}^A \neq \mathsf{NP}^A$ (answering the second question **NO**);*
3. *there exists **no** oracle $A$ relative to which $\mathsf{P}^A \neq \mathsf{NP}^A$ and $\mathsf{CF}^A = \mathsf{Ker}^A = \mathsf{PEq}^A$ (answering the third question **NO**).*

*Proof of Corollary 1 from Theorem 1.* Take $\beta(n) := n$. If $\mathsf{CF}^A = \mathsf{Ker}^A$, then every $R \in \mathsf{Ker}_{n^n}^{\mathrm{fin}}(\mathsf{FP}^A) \subseteq \mathsf{Ker}^A$ belongs to $\mathsf{CF}^A$, hence to $\mathsf{CF}_{n^n}^{\mathrm{fin}}(\mathsf{FP}^A)$, so $\mathsf{CF}_{n^n}^{\mathrm{fin}}(\mathsf{FP}^A) = \mathsf{Ker}_{n^n}^{\mathrm{fin}}(\mathsf{FP}^A)$, and Theorem 1 gives $\mathsf{P}^A = \mathsf{NP}^A$. Setting $A = \emptyset$ yields (1); quantifying over all $A$ yields (2); and since $\mathsf{CF}^A = \mathsf{Ker}^A = \mathsf{PEq}^A$ entails $\mathsf{CF}^A = \mathsf{Ker}^A$, (2) implies (3). $\square$

**Corollary 2 (Sharpness Against Theorem 5.5(2) and Reduction of Open Question 5.11).**
1. *Let $B = O \oplus G$ be the oracle of Fortnow–Grochow Theorem 5.5(2) (`kernels.tex` L658–660), where $O$ is $\mathsf{PSPACE}$-complete and $G$ is $\mathsf{UP}$-transitive generic relative to $O$. Then $\mathsf{CF}_p^B = \mathsf{Ker}_p^B$ while $\mathsf{CF}^B \neq \mathsf{Ker}^B$. Thus polynomial boundedness ($\beta(n) = O(1)$ vs. $\beta(n) = \omega(1)$) is the exact sharp boundary between relativized consistency with $\mathsf{P} \neq \mathsf{NP}$ and unconditional collapse to $\mathsf{P} = \mathsf{NP}$.*
2. *For every oracle $O \subseteq \{0, 1\}^*$,*
   $$\bigl(\mathsf{CF}^O \neq \mathsf{Ker}^O = \mathsf{PEq}^O\bigr) \;\Longleftrightarrow\; \bigl(\mathsf{P}^O \neq \mathsf{NP}^O \;\land\; \mathsf{Ker}^O = \mathsf{PEq}^O\bigr).$$

*Proof of Corollary 2.*
(1) Theorem 5.5(2) gives $\mathsf{P}^B \neq \mathsf{NP}^B$ and $\mathsf{CF}_p^B = \mathsf{Ker}_p^B$. By Corollary 1(2), $\mathsf{P}^B \neq \mathsf{NP}^B$ forces $\mathsf{CF}^B \neq \mathsf{Ker}^B$.
(2) ($\Rightarrow$) By Fortnow–Grochow §3 (`kernels.tex` L315–319), $\mathsf{PEq}^O \subseteq \mathsf{LexEq}(\mathsf{FP}^{\mathsf{NP}^O})$, so $\mathsf{P}^O = \mathsf{NP}^O$ implies $\mathsf{CF}^O = \mathsf{Ker}^O = \mathsf{PEq}^O$. Hence $\mathsf{CF}^O \neq \mathsf{Ker}^O$ implies $\mathsf{P}^O \neq \mathsf{NP}^O$.
($\Leftarrow$) If $\mathsf{P}^O \neq \mathsf{NP}^O$ and $\mathsf{Ker}^O = \mathsf{PEq}^O$, then Corollary 1(2) immediately forces $\mathsf{CF}^O \neq \mathsf{Ker}^O$. $\square$

**Theorem 2 (Logarithmic-Space Analog — Resolving Section 6.1, L784).**
*Let $\beta : \mathbb{N} \to \mathbb{N}$ be any unbounded, nondecreasing function such that given $n$ in binary (or $1^n$ in unary), $\beta(n)$ is computable in deterministic space $O(\log(n + 2))$. Then:*
$$\mathsf{CF}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FL}) = \mathsf{Ker}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FL}) \implies \mathsf{L} = \mathsf{NL}.$$
*In particular, taking $\beta(n) := n$, $\mathsf{CF}(\mathsf{FL}) = \mathsf{Ker}(\mathsf{FL}) \implies \mathsf{L} = \mathsf{NL}$ (and hence $\mathsf{NL} = \mathsf{UL}$).*

### Proof Idea (Why Ladner Delayed Diagonalization Is Essential)
Given a language $L' \in \mathsf{NP}^A \setminus \mathsf{P}^A$ with verifier $V^A(x, w)$ ($|w| \le |x|$), we want an invariant $f^A \in \mathsf{FP}^A$ that merges each valid witness encoding $u = \operatorname{enc}_0(x, w)$ with a padded witness-free string $v = \operatorname{enc}_1(x, |x|^{e(|x|)+1})$ of length $\approx |x|^{e(|x|)+1}$.
- Any **fixed polynomial** padding $|x|^c$ fails because a canonical form $g$ running in time $|u|^{c+1}$ can simply map $u \mapsto v$ without finding any witness $w'$.
- Any **fixed super-polynomial** padding $|x|^{\alpha(|x|)}$ ($\alpha(n) \to \infty$) forces $g(v)$ to output a witness, but only puts $L' \in \mathsf{DTIME}^A(n^{O(\alpha(n))})$, never $\mathsf{P}^A$.
- **Ladner delayed diagonalization** constructs a monotone nondecreasing function $e(n) \in \mathsf{FP}^A$ that advances from $e$ to $e + 1$ only after an explicit bounded search confirms a witness $x_e \in L'$ refuting the $e$-th clocked $\mathsf{FP}^A$ transducer $g_e^A$. If $e(n)$ ever freezes at a constant $e^*$, the padding exponent stabilizes at the constant $e^* + 1$, making $g_{e^*}^A$ yield a polynomial-time decider for $L'$ (contradicting $L' \notin \mathsf{P}^A$). Thus $e(n) \to \infty$, and for every $e \ge 1$ the refuting instance $x_e$ satisfies $e(|x_e|) = e$ and $|g_e^A(u)| \le |u|^e + e < |v|$, defeating every $g_e^A \in \mathsf{FP}^A$. The exact same mechanism works in deterministic logspace for $\mathrm{STCON}$ by capping the inner stage search simultaneously at space $s(k) = \lfloor \frac{1}{4}\log_2(k+1) \rfloor$ and time $k$.

---

## 2. Prefix-Free Encoding, Witness Normalization, and Clocked Enumerations

Throughout, fix $\Sigma = \{0, 1\}$. *(Remark on general alphabets: If $\Sigma \supseteq \{0, 1\}$ is any finite alphabet with $|\Sigma| \ge 2$, every encoding below uses only symbols from $\{0, 1\}$, and any input string $z \in \Sigma^* \setminus \{0, 1\}^*$ is sent to the singleton tag $\operatorname{enc}_2(z) = 10z$; every proof below applies verbatim.)*

### 2.1 Explicit Bit-Level Tagged Encodings
For any binary string $x = b_1 b_2 \cdots b_n \in \{0, 1\}^*$, define its bit-doubling $\overline{x} := b_1 b_1 b_2 b_2 \cdots b_n b_n \in \{00, 11\}^n$ (with $\overline{\varepsilon} = \varepsilon$, $|\overline{x}| = 2|x|$). Define four encoding maps on $\{0, 1\}^*$:
- $\operatorname{enc}_0(x, w) := 00 \, \overline{x} \, 01 \, w$ for $x, w \in \{0, 1\}^*$;
- $\operatorname{enc}_1(x, m) := 01 \, \overline{x} \, 01 \, 0^m$ for $x \in \{0, 1\}^*$ and integer $m \ge 1$;
- $\operatorname{enc}_2(z) := 10 \, z$ for $z \in \{0, 1\}^*$;
- $\operatorname{enc}_3(x) := 11 \, x$ for $x \in \{0, 1\}^*$.

### Lemma 1 (Encoding Disjointness, Invertibility, and Exact Length Bounds)
1. *The ranges of $\operatorname{enc}_0, \operatorname{enc}_1, \operatorname{enc}_2, \operatorname{enc}_3$ are pairwise disjoint. Each map is injective, and both membership in its range and exact inversion are computable in deterministic linear time $O(|z|)$ and deterministic logarithmic space $O(\log(|z| + 2))$.*
2. *For all $x, w \in \{0, 1\}^*$ and $m \ge 1$, $|\operatorname{enc}_0(x, w)| = 2|x| + |w| + 4$ and $|\operatorname{enc}_1(x, m)| = 2|x| + m + 4$.*
3. *For every integer $e \ge 1$, every integer $n \ge 4^e + 1$ (in particular $n \ge 5$), and every $x, w \in \{0, 1\}^*$ with $|x| = n$ and $|w| \le n$, letting $u := \operatorname{enc}_0(x, w)$ and $v := \operatorname{enc}_1(x, n^{e+1})$:*
   $$|u|^e + e < n^{e+1} < |v|.$$
4. *For every integer $e \ge 1$, every integer $n \ge 5$, every nondecreasing function $\beta : \mathbb{N} \to \mathbb{N}$ with $\beta(n) \ge e + 2$, and every $x \in \{0, 1\}^n$, letting $v := \operatorname{enc}_1(x, n^{e+1})$, for every pair of distinct strings $y, z \in \{\operatorname{enc}_0(x, w') : |w'| \le n\} \cup \{v\}$, letting $\ell := \min(|y|, |z|)$, we have $\ell \ge 2n + 4 \ge 14$ and*
   $$\max(|y|, |z|) \le |v| = n^{e+1} + 2n + 4 < n^{e+2} \le n^{\beta(n)} < \ell^{\beta(\ell)}.$$

*Proof.*
(1) Disjointness holds on the first two bits (`00`, `01`, `10`, `11`). For $\operatorname{enc}_0$ and $\operatorname{enc}_1$, after stripping the 2-bit tag, scanning consecutive 2-bit blocks from left to right yields blocks in $\{00, 11\}$ until the unique first occurrence of `01` (since $\overline{x} \in \{00, 11\}^*$), uniquely recovering $x$ and the remainder ($w$ for $\operatorname{enc}_0$, or verifying the remainder is $0^m$ with $m \ge 1$ for $\operatorname{enc}_1$). A single left-to-right pass with $O(\log(|z| + 2))$-bit counters verifies and inverts each map in linear time and logarithmic space.
(2) Immediate from $|\overline{x}| = 2|x|$ and the 4 fixed overhead bits (`00`/`01` and delimiter `01`).
(3) Since $n \ge 4^e + 1 \ge 5$ and $|w| \le n$, we have $|u| = 2n + |w| + 4 \le 3n + 4 < 4n$. Moreover, $n^e \ge 5^e > e$ for all $e \ge 1$ (induction: $5^1 = 5 > 1$, and $5^{e+1} = 5 \cdot 5^e > 5e \ge e + 1$). Therefore:
$$|u|^e + e < (4n)^e + e = 4^e n^e + e < 4^e n^e + n^e = (4^e + 1) n^e \le n \cdot n^e = n^{e+1} < 2n + n^{e+1} + 4 = |v|.$$
(4) Every element of $\{\operatorname{enc}_0(x, w') : |w'| \le n\} \cup \{v\}$ has length at least $2n + 4 \ge 14$ and at most $|v| = n^{e+1} + 2n + 4$ (note $3n + 4 < n^2 + 2n + 4 \le n^{e+1} + 2n + 4$ since $n \ge 5$). Because $n \ge 5$ and $e \ge 1$, we have $2n + 4 < n^2 \le n^{e+1}$, so:
$$|v| = n^{e+1} + 2n + 4 < 2 n^{e+1} < 5 n^{e+1} \le n^{e+2} \le n^{\beta(n)}.$$
Since $\ell = \min(|y|, |z|) \ge 2n + 4 > n \ge 5$ and $\beta$ is nondecreasing with $\beta(n) \ge e + 2 \ge 3$, we conclude $\max(|y|, |z|) \le |v| < n^{\beta(n)} < \ell^{\beta(n)} \le \ell^{\beta(\ell)}$. $\square$

### Lemma 2 (Linear-Length Witness Normalization for $\mathsf{NP}^A \setminus \mathsf{P}^A$)
*For any oracle $A \subseteq \{0, 1\}^*$, if $\mathsf{P}^A \neq \mathsf{NP}^A$, then there exist a language $L' \in \mathsf{NP}^A \setminus \mathsf{P}^A$ and a deterministic polynomial-time oracle machine $V^A(x, w)$ such that for every $x \in \{0, 1\}^*$:*
$$x \in L' \iff \exists w \in \{0, 1\}^{\le |x|},\; V^A(x, w) = 1.$$

*Proof.* Pick any $L \in \mathsf{NP}^A \setminus \mathsf{P}^A$, witnessed by a deterministic polynomial-time oracle verifier $V_0^A(x_0, w)$ with witness length bound $|w| \le |x_0|^c + c$ (for some integer $c \ge 1$). Set $L' := \{ x_0 \, 1 \, 0^{|x_0|^c + c} : x_0 \in L \}$. Define $V^A(x, w)$ to accept iff $x$ contains at least one `1`, splitting at the last `1` gives $x = x_0 \, 1 \, 0^r$ with $r = |x_0|^c + c$, $|w| \le r$, and $V_0^A(x_0, w) = 1$. Every valid witness satisfies $|w| \le r < |x|$, $V^A$ runs in deterministic $\mathrm{poly}(|x|)$ time with oracle $A$, and $L' \notin \mathsf{P}^A$ because $x_0 \mapsto x_0 \, 1 \, 0^{|x_0|^c + c}$ is a polynomial-time many-one reduction from $L$ to $L'$. $\square$

### Lemma 3 (Complete Clocked Enumeration of $\mathsf{FP}^A$)
*Fix a standard effective enumeration $\{M_m\}_{m \in \mathbb{N}}$ of all deterministic multi-tape oracle Turing transducers over $\{0, 1\}$ (having a dedicated write-only output tape writing at most one symbol per step), and let $\langle m, c \rangle := \frac{(m + c - 1)(m + c)}{2} + c$ be the standard bijection from $\mathbb{N} \times \mathbb{Z}_{\ge 1}$ onto $\mathbb{Z}_{\ge 1}$ (satisfying $\langle m, c \rangle \ge c$). For each $e = \langle m, c \rangle \ge 1$, define $g_e^A : \{0, 1\}^* \to \{0, 1\}^*$ to output $M_m^A(z)$ if $M_m^A(z)$ halts within $|z|^e + e$ steps, and $\varepsilon$ otherwise. Then:*
1. *For every $e \ge 1$ and every $z \in \{0, 1\}^*$, $|g_e^A(z)| \le |z|^e + e$.*
2. *For every $g \in \mathsf{FP}^A$, there exists $e \ge 1$ such that $g_e^A(z) = g(z)$ for all $z \in \{0, 1\}^*$.*

*Proof.*
(1) holds because $M_m^A$ writes at most one output symbol per step and is halted after at most $|z|^e + e$ steps.
(2) Let $M_m$ compute $g \in \mathsf{FP}^A$ in deterministic time at most $c_0 |z|^{k_0} + c_0$ on every $z \in \{0, 1\}^*$, for integers $c_0, k_0 \ge 1$. Set $c := \max(k_0 + c_0, 2 c_0) \ge 1$ and $e := \langle m, c \rangle \ge c$. We verify $c_0 N^{k_0} + c_0 \le N^e + e$ for all integers $N \ge 0$:
- $N = 0$: $c_0 \le 2 c_0 \le c \le e = 0^e + e$;
- $N = 1$: $2 c_0 \le c < 1 + c \le 1^e + e$;
- $N \ge 2$: since $2 c_0 \le 2^{c_0} \le N^{c_0}$ (an immediate induction on $c_0 \ge 1$), we have
  $$c_0 N^{k_0} + c_0 \le 2 c_0 N^{k_0} \le N^{c_0} N^{k_0} = N^{k_0 + c_0} \le N^c \le N^e < N^e + e.$$
Hence on every $z \in \{0, 1\}^*$, $M_m^A(z)$ halts within $|z|^e + e$ steps, so $g_e^A(z) = M_m^A(z) = g(z)$. $\square$

---

## 3. Proof of Theorem 1 ($\mathsf{CF}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FP}^A) = \mathsf{Ker}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FP}^A) \implies \mathsf{P}^A = \mathsf{NP}^A$)

Assume for contradiction that $\mathsf{P}^A \neq \mathsf{NP}^A$. Fix $L' \in \mathsf{NP}^A \setminus \mathsf{P}^A$ and its deterministic polynomial-time oracle verifier $V^A(x, w)$ from Lemma 2, and fix a deterministic polynomial-time machine $M_\beta$ computing the unbounded nondecreasing function $\beta : \mathbb{N} \to \mathbb{N}$.

### 3.1 The Stage-Search Machine $\mathcal{S}^A$ and Ladner Function $e(n)$
Define a **single fixed** deterministic multi-tape oracle Turing machine $\mathcal{S}^A(e, a)$ taking two integers $e \ge 1$, $a \ge 0$ in binary:
1. Compute $L_0 := \max(a, 4^e + 1)$ (note $L_0 \ge 5$).
2. Iterate over all strings $x \in \{0, 1\}^*$ with $|x| \ge L_0$ in standard length-lexicographic order:
   - Compute $\beta(|x|)$ using $M_\beta$. If $\beta(|x|) < e + 2$, continue to the next $x$.
   - Exhaustively run $V^A(x, w)$ over all $w \in \{0, 1\}^{\le |x|}$ to test whether $x \in L'$. If $x \notin L'$, continue to the next $x$.
   - Explicitly write $v := \operatorname{enc}_1(x, |x|^{e+1})$ symbol-by-symbol onto a dedicated blank worktape region (note this writes $|v| = 2|x| + |x|^{e+1} + 4 > |x|$ symbols, taking strictly more than $|x|$ steps of $\mathcal{S}^A$).
   - Using a fixed universal oracle TM simulator with step clock $|v|^e + e$, compute $y := g_e^A(v)$.
   - Test whether $y = \operatorname{enc}_0(x, w')$ for some $w' \in \{0, 1\}^{\le |x|}$ satisfying $V^A(x, w') = 1$.
   - If **NO**, $\mathcal{S}^A(e, a)$ **halts and accepts**! (We call this string $x$ the *refuting witness* of $\mathcal{S}^A(e, a)$.)
   - If **YES**, continue to the next $x$.

Now define the **Ladner stage function** $e : \mathbb{N} \to \mathbb{Z}_{\ge 1}$ iteratively as follows:
- Initialize $e(0) := 1$, $e_{\mathrm{cur}} := 1$, $a_{\mathrm{cur}} := 0$.
- For $k = 1, 2, 3, \dots$:
  - Simulate the fixed machine $\mathcal{S}^A(e_{\mathrm{cur}}, a_{\mathrm{cur}})$ for **at most $k$ steps** of $\mathcal{S}^A$.
  - If $\mathcal{S}^A(e_{\mathrm{cur}}, a_{\mathrm{cur}})$ halts and accepts within $k$ steps: set $e(k) := e_{\mathrm{cur}} + 1$, update $e_{\mathrm{cur}} \leftarrow e_{\mathrm{cur}} + 1$, and update $a_{\mathrm{cur}} \leftarrow k$.
  - Otherwise: set $e(k) := e_{\mathrm{cur}}$ (leaving $e_{\mathrm{cur}}$ and $a_{\mathrm{cur}}$ unchanged).

Whenever $e(\cdot)$ takes a value $e \ge 1$, write $a_e := \min \{m \in \mathbb{N} : e(m) = e\}$ (so $a_1 = 0$), and if $e(\cdot)$ later advances to $e + 1$, write $k_e := a_{e+1} = \min \{k > a_e : e(k) = e + 1\}$. By construction:
$$e(m) = e \quad \text{for every integer } m \text{ with } a_e \le m \le k_e - 1.$$

### 3.2 Definition of the Complete Invariant $f^A : \{0, 1\}^* \to \{0, 1\}^*$
On input $z \in \{0, 1\}^*$:
- **Case 0:** If $z = \operatorname{enc}_0(x, w)$ with $|x| \ge 5$, $|w| \le |x|$, and $V^A(x, w) = 1$, compute $e := e(|x|)$ and $\beta(|x|)$. If $\beta(|x|) \ge e + 2$, output $\operatorname{enc}_3(x) = 11 x$; otherwise output $\operatorname{enc}_2(z) = 10 z$.
- **Case 1:** If $z = \operatorname{enc}_1(x, m)$ with $|x| \ge 5$ and $m \ge 1$, compute $e := e(|x|)$ and $\beta(|x|)$. Check whether $\beta(|x|) \ge e + 2$ and $m = |x|^{e+1}$ (testing $m = |x|^{e+1}$ by initializing `prod := 1` and multiplying `prod := prod * |x|` up to $e + 1$ times, aborting early as soon as `prod > m`). If both hold, output $\operatorname{enc}_3(x) = 11 x$; otherwise output $\operatorname{enc}_2(z) = 10 z$.
- **Case 2 (all other $z \in \{0, 1\}^*$):** Output $\operatorname{enc}_2(z) = 10 z$.

Define $R := \operatorname{Ker}(f^A) = \{(y, z) \in \{0, 1\}^* \times \{0, 1\}^* : f^A(y) = f^A(z)\}$.

### Lemma 4 (Polynomial-Time Computability and Exact Equivalence Classes of $R$)
1. *The function $n \mapsto e(n)$ is monotone nondecreasing ($1 = e(0) \le e(n) \le n + 1$) and computable in deterministic time $O(n^2 \log(n + 2))$ with oracle $A$ (given $n$ in unary or binary with $|x| = n$).*
2. *$f^A \in \mathsf{FP}^A$, and $R = \operatorname{Ker}(f^A) \in \mathsf{Ker}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FP}^A)$.*
3. *For every $x \in \{0, 1\}^*$ with $|x| \ge 5$ and $\beta(|x|) \ge e(|x|) + 2$, the preimage $(f^A)^{-1}(11 x)$ is precisely:*
   $$(f^A)^{-1}(11 x) = \{ \operatorname{enc}_0(x, w') : |w'| \le |x|,\; V^A(x, w') = 1 \} \;\cup\; \{ \operatorname{enc}_1(x, |x|^{e(|x|)+1}) \}.$$
   *Every string $z$ not belonging to any such preimage maps to $\operatorname{enc}_2(z) = 10 z$ and forms a singleton $R$-equivalence class $\{z\}$.*

*Proof.*
(1) Monotonicity and $e(n) \le n + 1$ are immediate since each iteration $k \in \{1, \dots, n\}$ increases $e_{\mathrm{cur}}$ by $0$ or $1$. Because $\mathcal{S}^A$ is a **single fixed** multi-tape oracle Turing machine (with fixed state set, alphabet, and tape count), we hardcode its transition table directly into the machine computing $e(n)$ and maintain a binary step counter `cnt` from $0$ to $k$ (costing $O(\log(k + 2))$ steps per simulated step of $\mathcal{S}^A$, forwarding oracle queries directly to $A$). At the end of iteration $k$, at most $k$ cells on each simulated tape were touched and are erased in $O(k)$ time. Hence iteration $k$ takes $O(k \log(k + 2))$ time, and all $n$ iterations take $\sum_{k=1}^n O(k \log(k + 2)) = O(n^2 \log(n + 2))$ time. *(Note: the universal simulation of $g_e^A$ runs inside $\mathcal{S}^A$, so it is strictly truncated by the outer step counter `cnt <= k` and contributes nothing beyond $O(k \log(k + 2))$.)*

(2) On input $z \in \{0, 1\}^*$, decoding via Lemma 1(1) takes $O(|z|)$ time. In Case 0 and Case 1, $|x| < |z|$, so computing $e(|x|)$ takes $O(|z|^2 \log(|z| + 2))$ time, computing $\beta(|x|)$ takes $\mathrm{poly}(|x|) \le \mathrm{poly}(|z|)$ time, and in Case 0 running $V^A(x, w)$ takes $\mathrm{poly}(|z|)$ time. In Case 1, since $|x| \ge 5$ and $m < |z|$, the overflow-stopping product `prod` multiplies by $|x| \ge 5$ at most $\lfloor \log_5 m \rfloor + 1 \le \log_2(|z| + 2)$ times before either exceeding $m$ or finishing $e + 1$ steps; at every step `prod <= m * |x| < |z|^2` has $O(\log(|z| + 2))$ bits, so the test $m = |x|^{e+1}$ takes $O((\log(|z| + 2))^3)$ deterministic time. Thus $f^A \in \mathsf{FP}^A$.

(3) Since $\operatorname{enc}_2(z) = 10z$ and $\operatorname{enc}_3(x) = 11x$ have disjoint ranges and are injective (Lemma 1(1)), any string mapped to $10z$ is a singleton class $\{z\}$, and $(f^A)^{-1}(11x)$ consists solely of Case-0 and Case-1 strings for that exact $x$ (which is nonempty iff $|x| \ge 5$ and $\beta(|x|) \ge e(|x|) + 2$). Each such class has finite cardinality at most $2^{|x|+1} + 1$. Moreover, if $y, z$ are distinct elements in the same class $(f^A)^{-1}(11x)$, then $|x| \ge 5$, $\beta(|x|) \ge e(|x|) + 2$, and Lemma 1(4) gives $\ell := \min(|y|, |z|) \ge 2|x| + 4 \ge 14$ and $\max(|y|, |z|) < \ell^{\beta(\ell)}$. Hence $R \in \mathsf{Ker}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FP}^A)$. $\square$

### Lemma 5 (Unbounded Stage Progression and Refutation of Every $g_e^A$)
1. *Under the assumption $L' \notin \mathsf{P}^A$, every stage $e \ge 1$ terminates at a finite iteration $k_e > a_e$ (equivalently, $\lim_{n \to \infty} e(n) = \infty$).*
2. *For every $e \ge 1$, the refuting witness $x_e \in L'$ causing $\mathcal{S}^A(e, a_e)$ to halt and accept at iteration $k_e$ satisfies:*
   $$|x_e| \ge 4^e + 1, \qquad \beta(|x_e|) \ge e + 2, \qquad \text{and} \qquad e(|x_e|) = e.$$
3. *For every $e \ge 1$, $g_e^A$ is not a canonical form for $R$.*

*Proof.*
(1) Suppose for contradiction that $e(n)$ is bounded. Since $e(n)$ is nondecreasing and positive-integer-valued, there exists a maximum value $e^* \ge 1$ such that $e(n) = e^*$ for all $n \ge a^* := a_{e^*}$. By definition of $e(\cdot)$, for every integer $k > a^*$, the $k$-step simulation of $\mathcal{S}^A(e^*, a^*)$ fails to halt and accept; hence $\mathcal{S}^A(e^*, a^*)$ **never** halts and accepts in any finite number of steps.

Because $\beta$ is unbounded and nondecreasing, there exists a fixed constant $N^* \ge \max(a^*, 4^{e^*} + 1)$ such that $\beta(n) \ge e^* + 2$ for all $n \ge N^*$. Note that for every individual string $x \in \{0, 1\}^*$ tested inside $\mathcal{S}^A(e^*, a^*)$:
- computing $\beta(|x|)$ halts in finite time $\mathrm{poly}(|x|)$;
- testing $V^A(x, w)$ over all $w \in \{0, 1\}^{\le |x|}$ halts in finite time $2^{O(|x|)}$;
- writing $v = \operatorname{enc}_1(x, |x|^{e^*+1})$ and simulating the clocked transducer $g_{e^*}^A(v)$ for $|v|^{e^*} + e^*$ steps halts in finite time;
- checking whether $g_{e^*}^A(v) = \operatorname{enc}_0(x, w')$ with $V^A(x, w') = 1$ halts in finite time.

Hence $\mathcal{S}^A(e^*, a^*)$ eventually visits and finishes checking **every** string $x$ of length $|x| \ge N^*$. Since it never halts and accepts, for every $x \in L'$ with $|x| \ge N^*$, the output $g_{e^*}^A(\operatorname{enc}_1(x, |x|^{e^*+1}))$ must equal $\operatorname{enc}_0(x, w')$ for some $|w'| \le |x|$ with $V^A(x, w') = 1$.

Now define the deterministic oracle algorithm $D^A(x)$:
- If $|x| < N^*$, return $1$ iff $x \in L'$ using a finite lookup table for $L' \cap \{0, 1\}^{< N^*}$ (constant size depending only on $e^*, a^*, N^*$).
- If $|x| \ge N^*$, construct $v := \operatorname{enc}_1(x, |x|^{e^*+1})$ (length $2|x| + |x|^{e^*+1} + 4 = O(|x|^{e^*+1})$), compute $y := g_{e^*}^A(v)$ by directly simulating the fixed machine $M_{m^*}^A(v)$ (where $e^* = \langle m^*, c^* \rangle$) with step clock $|v|^{e^*} + e^*$ in time $O((|v|^{e^*} + e^*)\log(|v| + 2)) = \mathrm{poly}(|x|)$, and accept iff $y = \operatorname{enc}_0(x, w')$ for some $|w'| \le |x|$ with $V^A(x, w') = 1$.

Because $e^*$ and $N^*$ are fixed constants, $D^A$ runs in deterministic polynomial time in $|x|$ with oracle $A$. For $|x| \ge N^*$: if $x \in L'$ then $D^A(x)$ accepts by the property just proved; if $x \notin L'$ then no $w'$ satisfies $V^A(x, w') = 1$ by Lemma 2, so $D^A(x)$ rejects. Thus $L' = L(D^A) \in \mathsf{P}^A$, contradicting $L' \notin \mathsf{P}^A$.

(2) By (1), stage $e$ finishes at iteration $k_e > a_e$ when $\mathcal{S}^A(e, a_e)$ halts and accepts within $k_e$ steps on some $x_e \in L'$. By the filter in step 2 of $\mathcal{S}^A(e, a_e)$, we have $|x_e| \ge \max(a_e, 4^e + 1)$ (so $|x_e| \ge 4^e + 1$ and $|x_e| \ge a_e$) and $\beta(|x_e|) \ge e + 2$. Before accepting on $x_e$, $\mathcal{S}^A(e, a_e)$ explicitly wrote $v = \operatorname{enc}_1(x_e, |x_e|^{e+1})$ symbol-by-symbol onto a blank worktape region, which requires at least $|v| = 2|x_e| + |x_e|^{e+1} + 4$ steps; since $\mathcal{S}^A(e, a_e)$ accepted within $k_e$ steps,
$$|x_e| < 2|x_e| + |x_e|^{e+1} + 4 \le k_e \implies |x_e| \le k_e - 1.$$
Therefore $a_e \le |x_e| \le k_e - 1$, which implies $e(|x_e|) = e$.

(3) Suppose for contradiction that $g_e^A$ is a canonical form for $R$. Let $x_e \in L'$ be the refuting witness of stage $e$ from (2), with $n := |x_e| \ge 4^e + 1 \ge 5$, $\beta(n) \ge e + 2$, and $e(n) = e$. Because $x_e \in L'$, Lemma 2 gives a witness $w \in \{0, 1\}^{\le n}$ with $V^A(x_e, w) = 1$. Set
$$u := \operatorname{enc}_0(x_e, w), \qquad v := \operatorname{enc}_1(x_e, n^{e+1}).$$
By definition of $f^A$ (since $n \ge 5$, $\beta(n) \ge e + 2$, and $e(n) = e$), we have $f^A(u) = 11 x_e = f^A(v)$, so $u \sim_R v$. By Lemma 4(3), the equivalence class $[u]_R = (f^A)^{-1}(11 x_e)$ is precisely
$$[u]_R = \{ \operatorname{enc}_0(x_e, w') : |w'| \le n,\; V^A(x_e, w') = 1 \} \;\cup\; \{ v \}.$$
Since $g_e^A$ is a canonical form for $R$, we must have $g_e^A(u) \in [u]_R$. By Lemma 3(1) and Lemma 1(3),
$$|g_e^A(u)| \le |u|^e + e < n^{e+1} < |v|,$$
so $g_e^A(u) \neq v$. Consequently, $g_e^A(u)$ must equal $\operatorname{enc}_0(x_e, w')$ for some $|w'| \le n$ with $V^A(x_e, w') = 1$. Finally, since $u \sim_R v$ and $g_e^A$ is a canonical form for $R$,
$$g_e^A(v) = g_e^A(u) = \operatorname{enc}_0(x_e, w'),$$
contradicting the fact that $\mathcal{S}^A(e, a_e)$ halted and accepted on $x_e$ precisely because $g_e^A(v)$ does not have this form. $\square$

### Completion of Proof of Theorem 1
By Lemma 4(2), $R \in \mathsf{Ker}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FP}^A)$. By Lemma 3(2) and Lemma 5(3), no function $g \in \mathsf{FP}^A$ is a canonical form for $R$, so $R \notin \mathsf{CF}(\mathsf{FP}^A)$, hence $R \notin \mathsf{CF}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FP}^A)$. Therefore $\mathsf{P}^A \neq \mathsf{NP}^A \implies \mathsf{CF}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FP}^A) \neq \mathsf{Ker}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FP}^A)$, proving Theorem 1 by contrapositive. $\square$

---

## 4. Proof of Theorem 2 ($\mathsf{CF}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FL}) = \mathsf{Ker}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FL}) \implies \mathsf{L} = \mathsf{NL}$)

Assume for contradiction that $\mathsf{L} \neq \mathsf{NL}$, so directed $s$-$t$ connectivity $\mathrm{STCON} \notin \mathsf{L}$. Fix a deterministic logspace transducer $M_\beta$ computing the unbounded nondecreasing function $\beta : \mathbb{N} \to \mathbb{N}$ in space $O(\log(n + 2))$.

### 4.1 Logspace Witness Verifier for $\mathrm{STCON}$
Encode a directed graph $G = (\{0, \dots, m - 1\}, E)$ ($m \ge 2$) as its $m^2$-bit adjacency matrix $x \in \{0, 1\}^{m^2}$ where bit $x[r m + s] = 1 \iff (r, s) \in E$; define $\mathrm{STCON}$ to be the set of all such $x$ having a directed path from $0$ to $m - 1$. A simple path $v_0, v_1, \dots, v_q$ ($v_0 = 0$, $v_q = m - 1$, $1 \le q \le m - 1$) encodes each vertex in $b := \lceil \log_2 m \rceil$ bits, giving a binary witness $w \in \{0, 1\}^{(q+1)b}$. Note that for every integer $m \ge 2$, $\lceil \log_2 m \rceil \le m$ (since $2^{m-1} \ge m$), so:
$$|w| = (q + 1) b \le m \lceil \log_2 m \rceil \le m^2 = |x|.$$
Define the verifier $V_{\mathrm{STCON}}(x, w)$: compute $m := \lfloor \sqrt{|x|} \rfloor$ and verify $m \ge 2$ and $m^2 = |x|$; compute $b := \lceil \log_2 m \rceil$; verify $|w|$ is a multiple of $b$ with $2b \le |w| \le m b \le |x|$; check that the first $b$-bit block of $w$ is $0$, the last $b$-bit block is $m - 1$, and each adjacent pair of $b$-bit blocks $(v_j, v_{j+1})$ satisfies $v_j, v_{j+1} < m$ and $x[v_j m + v_{j+1}] = 1$. Since $V_{\mathrm{STCON}}$ only stores $O(1)$ indices bounded by $|x|$ (each $O(\log |x|)$ bits), $V_{\mathrm{STCON}}$ runs in deterministic logarithmic space $O(\log |x|)$ (with two-way read-only access to $x$ and $w$), and $x \in \mathrm{STCON} \iff \exists w \in \{0, 1\}^{\le |x|},\; V_{\mathrm{STCON}}(x, w) = 1$.

### 4.2 Complete Clocked Enumeration of $\mathsf{FL}$
Enumerate all deterministic Turing transducers $\{M_m\}_{m \in \mathbb{N}}$ (read-only input tape, binary read/write worktape, write-only output tape writing at most one bit per step) paired with $c \ge 1$ via $e = \langle m, c \rangle \ge c$. Define $g_e^{\mathrm{L}} : \{0, 1\}^* \to \{0, 1\}^*$ by running $M_m(z)$ subject to BOTH:
- worktape space limit $e \cdot \lceil \log_2(|z| + 2) \rceil + e$, and
- step limit $|z|^e + e$,
outputting $\varepsilon$ if either limit is exceeded.

**Claim 4.1 (Completeness and Logspace Computability of $\{g_e^{\mathrm{L}}\}$).**
1. *For every fixed $e \ge 1$, $g_e^{\mathrm{L}} \in \mathsf{FL}$ and $|g_e^{\mathrm{L}}(z)| \le |z|^e + e$ for all $z \in \{0, 1\}^*$.*
2. *For every $g \in \mathsf{FL}$, there exists $e \ge 1$ such that $g_e^{\mathrm{L}}(z) = g(z)$ for all $z \in \{0, 1\}^*$.*

*Proof.*
(1) For fixed $e$, we compute $g_e^{\mathrm{L}}(z)$ via a standard two-pass logspace simulation of $M_m(z)$: in Pass 1 (suppressing the write-only output tape), simulate $M_m(z)$ with space limit $e \lceil \log_2(|z|+2) \rceil + e = O(\log |z|)$ and a binary step counter up to $|z|^e + e$ (using $\lceil \log_2(|z|^e + e + 1) \rceil = O(e \log |z|) = O(\log |z|)$ bits) to test whether $M_m(z)$ halts within both bounds; in Pass 2, if Pass 1 succeeded, re-run $M_m(z)$ emitting its output bits to the write-only output tape, and otherwise halt immediately outputting $\varepsilon$. This runs in deterministic space $O(\log(|z| + 2))$ and writes at most $|z|^e + e$ output bits.
(2) By standard binary tape-alphabet compression, any total deterministic logspace transducer is equivalent to a binary-worktape transducer $M_m$ (with state set $Q$ and worktape alphabet $\Gamma = \{0, 1, \sqcup\}$) using at most $c_1 \lceil \log_2(|z| + 2) \rceil + c_1$ worktape cells and halting on every $z \in \{0, 1\}^*$. The total number of distinct configurations of $M_m$ on input $z$ is at most
$$|Q| \cdot (|z| + 2) \cdot \bigl(c_1 \lceil \log_2(|z| + 2) \rceil + c_1\bigr) \cdot |\Gamma|^{c_1 \lceil \log_2(|z| + 2) \rceil + c_1} \le c_2 |z|^{k_2} + c_2$$
for suitable integers $c_2, k_2 \ge 1$. Because $M_m$ halts on every $z$, it cannot repeat a configuration, so its runtime is at most $c_2 |z|^{k_2} + c_2$. Choosing $c := \max(c_1, k_2 + c_2, 2 c_2)$ and $e := \langle m, c \rangle \ge c$ satisfies $e \ge c_1$ and (by the exact inequality proved in Lemma 3) $c_2 |z|^{k_2} + c_2 \le |z|^e + e$ for all $z \in \{0, 1\}^*$. Hence $g_e^{\mathrm{L}}(z) = M_m(z) = g(z)$ for every $z$. $\square$

### 4.3 Space-and-Step-Bounded Ladner Function $e_{\mathrm{L}}(n)$ and Invariant $f_{\mathrm{L}} \in \mathsf{FL}$
Define a **single fixed** deterministic Turing machine $\mathcal{S}_{\mathrm{L}}(e, a)$ taking $e \ge 1, a \ge 0$ in binary:
1. Compute $L_0 := \max(a, 4^e + 1)$.
2. Enumerate $x \in \{0, 1\}^*$ with $|x| \ge L_0$ in length-lexicographic order:
   - Check $\beta(|x|) \ge e + 2$ using $M_\beta$; if not, continue.
   - Check whether $x \in \mathrm{STCON}$ (e.g., via BFS/DFS in finite space $O(|x|)$ and finite time $O(|x|^2)$); if not, continue.
   - Explicitly write $v := \operatorname{enc}_1(x, |x|^{e+1})$ on a dedicated worktape region (using $|v| = 2|x| + |x|^{e+1} + 4 > |x|$ cells and steps).
   - Universally simulate the clocked transducer $g_e^{\mathrm{L}}(v)$ to obtain $y := g_e^{\mathrm{L}}(v)$, and check whether $y = \operatorname{enc}_0(x, w')$ with $|w'| \le |x|$ and $V_{\mathrm{STCON}}(x, w') = 1$.
   - If **NO**, $\mathcal{S}_{\mathrm{L}}(e, a)$ **halts and accepts**! If **YES**, continue.

Define $e_{\mathrm{L}} : \mathbb{N} \to \mathbb{Z}_{\ge 1}$ iteratively with $e_{\mathrm{L}}(0) := 1$, $e_{\mathrm{cur}} := 1$, $a_{\mathrm{cur}} := 0$:
- For $k = 1, 2, 3, \dots$:
  - Set space limit $s(k) := \lfloor \frac{1}{4} \log_2(k + 1) \rfloor$.
  - Simulate the fixed machine $\mathcal{S}_{\mathrm{L}}(e_{\mathrm{cur}}, a_{\mathrm{cur}})$ subject to **both** worktape space $\le s(k)$ cells (aborting if $\mathcal{S}_{\mathrm{L}}$ ever leaves cell $s(k)$) **and** step limit $\le k$ steps (tracked by a binary counter of $\lceil \log_2(k + 1) \rceil$ bits).
  - If $\mathcal{S}_{\mathrm{L}}(e_{\mathrm{cur}}, a_{\mathrm{cur}})$ halts and accepts within both bounds: set $e_{\mathrm{L}}(k) := e_{\mathrm{cur}} + 1$, update $e_{\mathrm{cur}} \leftarrow e_{\mathrm{cur}} + 1$, $a_{\mathrm{cur}} \leftarrow k$.
  - Otherwise: set $e_{\mathrm{L}}(k) := e_{\mathrm{cur}}$.
  - Clear the $\le s(k)$ simulated worktape cells before iteration $k + 1$.

Define $f_{\mathrm{L}} : \{0, 1\}^* \to \{0, 1\}^*$ identically to §3.2, replacing $V^A$ by $V_{\mathrm{STCON}}$ and $e(|x|)$ by $e_{\mathrm{L}}(|x|)$, and set $R_{\mathrm{L}} := \operatorname{Ker}(f_{\mathrm{L}})$.

### Lemma 6 (Logspace Computability, Unbounded Progression, and Refutation of Every $g_e^{\mathrm{L}}$)
1. *$n \mapsto e_{\mathrm{L}}(n)$ is monotone nondecreasing and computable in deterministic space $O(\log(n + 2))$.*
2. *$f_{\mathrm{L}} \in \mathsf{FL}$, and $R_{\mathrm{L}} \in \mathsf{Ker}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FL})$.*
3. *Under $\mathrm{STCON} \notin \mathsf{L}$, every stage $e \ge 1$ terminates at a finite iteration $k_e > a_e$ with a refuting witness $x_e \in \mathrm{STCON}$ satisfying $|x_e| \ge 4^e + 1$, $\beta(|x_e|) \ge e + 2$, and $e_{\mathrm{L}}(|x_e|) = e$. Consequently, no $g_e^{\mathrm{L}}$ is a canonical form for $R_{\mathrm{L}}$.*

*Proof.*
(1) Across all $k \in \{1, \dots, n\}$, storing $k, e_{\mathrm{cur}}, a_{\mathrm{cur}}$, the binary step counter $\le k$, the bound $s(k) = \lfloor \frac{1}{4}\log_2(k+1) \rfloor$, and the $s(k)$ simulated worktape cells of the fixed machine $\mathcal{S}_{\mathrm{L}}$ requires $O(\log(n + 2))$ total bits of workspace.

(2) Given $z \in \{0, 1\}^*$ on the read-only input tape: decoding $\operatorname{enc}_0$ or $\operatorname{enc}_1$ (Lemma 1(1)), computing $e := e_{\mathrm{L}}(|x|)$ by (1), computing $\beta(|x|)$ via $M_\beta$, and running $V_{\mathrm{STCON}}(x, w)$ (§4.1) each take $O(\log(|z| + 2))$ space. In Case 1, testing $m = |x|^{e+1}$ initializes binary `prod := 1` and multiplies `prod := prod * |x|` up to $e + 1$ times, halting immediately if `prod > m`; throughout, `prod <= m * |x| < |z|^2` has $O(\log(|z| + 2))$ bits, and grade-school binary multiplication of two $O(\log(|z| + 2))$-bit integers uses $O(\log(|z| + 2))$ space. Once the branch is decided, $f_{\mathrm{L}}(z)$ is either `11` followed by the decoded substring $x$ of $z$ or `10` followed by $z$ itself, so streaming the output to the write-only output tape (and equally computing $|f_{\mathrm{L}}(z)|$ and the $j$-th bit of $f_{\mathrm{L}}(z)$) uses $O(\log(|z| + 2))$ space. Thus $f_{\mathrm{L}} \in \mathsf{FL}$. The exact class description and finite-$n^{\beta(n)}$ bound follow identically from Lemma 1(4) and Lemma 4(3), giving $R_{\mathrm{L}} \in \mathsf{Ker}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FL})$.

(3) Suppose for contradiction that $e_{\mathrm{L}}(n)$ stabilizes at a maximum value $e^* \ge 1$ for all $n \ge a^* := a_{e^*}$. Because both $s(k) = \lfloor \frac{1}{4}\log_2(k+1) \rfloor \to \infty$ and $k \to \infty$ as $k \to \infty$, $\mathcal{S}_{\mathrm{L}}(e^*, a^*)$ never halts and accepts in any finite space and finite time. Since checking each individual string $x$ inside $\mathcal{S}_{\mathrm{L}}(e^*, a^*)$ consumes finite space and finite time, picking $N^* \ge \max(a^*, 4^{e^*} + 1)$ with $\beta(n) \ge e^* + 2$ for all $n \ge N^*$, we deduce that for every $x \in \mathrm{STCON}$ with $|x| \ge N^*$, $g_{e^*}^{\mathrm{L}}(\operatorname{enc}_1(x, |x|^{e^*+1})) = \operatorname{enc}_0(x, w')$ for some valid path $w'$ with $V_{\mathrm{STCON}}(x, w') = 1$.

Now decide $x \in \mathrm{STCON}$ in deterministic logarithmic space $\mathsf{L}$:
- For $|x| < N^*$, answer from a finite constant-size lookup table.
- For $|x| \ge N^*$, let $v(x) := \operatorname{enc}_1(x, |x|^{e^*+1})$, whose length $|v(x)| = 2|x| + |x|^{e^*+1} + 4 = O(|x|^{e^*+1})$ fits in $O(\log |x|)$ bits (since $e^*$ is a fixed constant), and whose $p$-th bit is directly computable from $x$ and $p$ in $O(\log |x|)$ space. By standard logspace transducer composition (simulating the $\mathsf{FL}$ machine $g_{e^*}^{\mathrm{L}}$ on virtual input $v(x)$ by recomputing each requested bit of $v(x)$ on the fly in $O(\log |x|)$ space, and simulating the deterministic logspace check "$y = \operatorname{enc}_0(x, w') \land |w'| \le |x| \land V_{\mathrm{STCON}}(x, w') = 1$" by recomputing each requested bit of $y = g_{e^*}^{\mathrm{L}}(v(x))$ on the fly in $O(\log |v(x)|) = O(\log |x|)$ space), we decide $x \in \mathrm{STCON}$ in deterministic space $O(\log |x|)$.

This places $\mathrm{STCON} \in \mathsf{L}$, contradicting $\mathsf{L} \neq \mathsf{NL}$. Hence every stage $e \ge 1$ terminates at a finite iteration $k_e > a_e$ on a refuting witness $x_e \in \mathrm{STCON}$ with $|x_e| \ge \max(a_e, 4^e + 1)$ and $\beta(|x_e|) \ge e + 2$. Because $\mathcal{S}_{\mathrm{L}}(e, a_e)$ wrote $v = \operatorname{enc}_1(x_e, |x_e|^{e+1})$ on its worktape within $s(k_e)$ cells (and $k_e$ steps), we have $|x_e| < |v| \le s(k_e) < k_e$, so $a_e \le |x_e| \le k_e - 1$ and therefore $e_{\mathrm{L}}(|x_e|) = e$.

Finally, repeating the exact 4-line length argument of Lemma 5(3) (using $|g_e^{\mathrm{L}}(u)| \le |u|^e + e < |x_e|^{e+1} < |v|$ from Claim 4.1(1) and Lemma 1(3)) proves that $g_e^{\mathrm{L}}$ is not a canonical form for $R_{\mathrm{L}}$. By Claim 4.1(2), $R_{\mathrm{L}} \notin \mathsf{CF}(\mathsf{FL})$, completing the proof of Theorem 2. $\square$

---

## 5. Verification Artifacts

The accompanying exact-arithmetic, zero-floating-point script `verify.py` verifies every combinatorial, algebraic, and algorithmic component of Theorems 1 and 2 across five suites:
1. **Suite 1 (Pairing Bijection, Clock Dominance, and Prefix-Free Coding Geometry):** Exhaustively checks $\langle m, c \rangle \ge c$ is a bijection onto $1..465$, verifies Lemma 3's exact clock dominance $c_0 N^{k_0} + c_0 \le N^e + e$ across all $c_0 \in [1..12], k_0 \in [1..8], N \in [0..25]$, and verifies pairwise disjointness, exact lengths, and bijective encode/decode for $\operatorname{enc}_0, \operatorname{enc}_1, \operatorname{enc}_2, \operatorname{enc}_3$.
2. **Suite 2 (Exact Length Inequalities, Super-Polynomial Class Bounds, and `STCON` Verifier):** Verifies Lemma 1(3) ($|u|^e + e < n^{e+1} < |v|$) and Lemma 1(4) ($|v| < n^{e+2} \le n^{\beta(n)} < (2n+4)^{\beta(2n+4)}$) for $e = 1..8$ and $\beta(n) = n, \lfloor \log_2 n \rfloor, \lfloor \log_2 \log_2 n \rfloor$, checks $m \lceil \log_2 m \rceil \le m^2$ for all $m = 2..500$, and verifies $V_{\mathrm{STCON}}$ on concrete directed graphs ($m = 2..6$).
3. **Suite 3 (End-to-End Concrete Ladner Simulation — `FP` Model):** Runs the exact Ladner stage machine $e(n)$, overflow-safe exact-power test, and invariant $f$ on concrete bit-strings at the literal `PROOF.md` thresholds ($e = 1, 2$ with $n \ge 4^e + 1$ and literal `0^(n^(e+1))` padding) as well as a 6-stage symbolic-length multi-adversary run (`6` distinct adversarial transducers + a valid witness-finding transducer freezing $e(n)$ and yielding a 100% accurate poly-time decider), verifying $a_e \le |x_e| \le k_e - 1 \implies e(|x_e|) = e$ and proving every adversarial $g_e$ violates canonical-form conditions on $(u, v)$.
4. **Suite 4 (Equivalence-Class Partition & Zero-Collision Audit):** Computes $f(z)$ across a comprehensive finite universe of valid, malformed, short, and padded bit-strings, confirming exact agreement with Lemma 4(3), finiteness of all classes, and the exact $\max(|y|, |z|) < \ell^{\beta(\ell)}$ bound on every distinct equivalent pair.
5. **Suite 5 (End-to-End Concrete Logspace Ladner Simulation — `FL` / `STCON` Model):** Runs the space-and-step-bounded Ladner stage machine $e_{\mathrm{L}}(n)$ and $f_{\mathrm{L}}$ on concrete `STCON` graphs ($m = 3$, $|x| = 9 \ge 4^1 + 1$, literal padding $9^2 = 81$; and $m = 5$, $|x| = 25 \ge 4^2 + 1$, literal padding $25^3 = 15625$) against adversarial logspace transducers and a valid BFS-path transducer, confirming exact refutation of every adversarial $g_e^{\mathrm{L}}$ and exact decision when a stage stalls.
