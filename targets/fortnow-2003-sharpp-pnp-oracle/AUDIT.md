# Adversarial Audit Report: `targets/fortnow-2003-sharpp-pnp-oracle`

- **Auditor:** `audit-46` (strictly blind Pro audit; `notes/` never accessed)
- **Date (UTC):** `2026-12-06`
- **Audited Files:** `CHARTER.md`, `targets/fortnow-2003-sharpp-pnp-oracle/TARGET.md`, `targets/fortnow-2003-sharpp-pnp-oracle/PROOF.md`, `targets/fortnow-2003-sharpp-pnp-oracle/verify.py`
- **Primary Source Verified:** Lance Fortnow, *"Worlds to Die Harder For: Open Oracle Questions for the 21st Century"* (`https://lance.fortnow.com/papers/files/open-oracle-survey.pdf`, August 11, 2021, Section 6, Problem 6.5 & Conjecture 6.3, p. 5)
- **Verdict:** **PASS** (0 blocking defects; 3 minor non-blocking expository/cosmetic notes)

---

## 1. Statement Fidelity & Scope Check

- **Primary source match:** Confirmed directly against Fortnow's `open-oracle-survey.pdf` (p. 5):
  > **6.5 Build an oracle where for all $f \in \#\mathrm{P}$, $\mathrm{P}^f \neq \mathrm{P}^{\mathrm{NP}}$**
  > **Conjecture 6.3** Is there a function $f \in \#\mathrm{P}$ such that $\mathrm{P}^f = \mathrm{P}^{\mathrm{NP}}$? Even an $f$ such that $\mathrm{NP} \subseteq \mathrm{P}^f \subseteq \mathrm{PH}$ remains open.
- **Exact quoted statement:** `TARGET.md` (lines 15–20) and `PROOF.md` (lines 7–10) quote Problem 6.5 and Conjectures 6.2–6.3 accurately.
- **Honest scope:** `PROOF.md` (line 24) cleanly states that the proof resolves Fortnow Problem 6.5 (strengthened from $\#\mathrm{P}^A$ to $\mathrm{GapP}^A$, with computable $A$, all 1-generic / Cohen generic $G$, and the $\mathrm{TQBF} \oplus G$ collapse), and explicitly disclaims settling unrelativized Conjectures 6.2–6.3 or the relativized $\mathrm{NP}^A \subseteq \mathrm{P}^{A,f} \subseteq \mathrm{PH}^A$ question.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### 2.1 Section 1 — Models, Propositions 1–2, and Clocked Enumerations (`PROOF.md` lines 28–77)

- **$\#\mathrm{P}^A \subseteq \mathrm{GapP}^A$ (line 34):** Replacing each rejecting leaf with (1 acc, 1 rej) gives net gap $0$ and each accepting leaf with (2 acc, 1 rej) gives net gap $+1$ in $O(1)$ extra steps. Checked.
- **Function-oracle vs. bit-graph equivalence (lines 35–38):** For an NTM running in time $p(|z|)$ with branching factor $\le b \ge 2$, $|f(z)| \le b^{p(|z|)} < 2^{\lceil \log_2 b \rceil p(|z|) + 1} = 2^{B(|z|)}$. The pairing $\langle z, 1^i \rangle = \mathrm{double}(z)\|\texttt{01}\|1^i$ is injective, linear-time decodable, and satisfies $|z|, i \le |\langle z, 1^i \rangle|$. Hence $S_f, G_f \in \mathrm{P}^f$ and $\mathrm{P}^{A,f} = \mathrm{P}^{A,G_f,S_f}$ (and $\mathrm{P}^f = \mathrm{P}^{G_f,S_f}$). Within $T$ steps from a blank query tape, every query string $u$ (to $A$) or $z$ (to $f$) has length $\le T$, and the class $\mathrm{P}^{A,f}$ is invariant across all standard function-oracle timing conventions because $B(|z|) = O(p(|z|))$. Checked.
- **Proposition 1 (lines 42–47):**
  - ($\Rightarrow$) If $f \in \#\mathrm{P}^A$ (or $\mathrm{GapP}^A$) satisfies $\mathrm{P}^f = \mathrm{P}^{\mathrm{NP}^A}$, then $A \in \mathrm{P}^A \subseteq \mathrm{P}^{\mathrm{NP}^A} = \mathrm{P}^f$, so every query to $A$ is simulated in $\mathrm{P}^f$, yielding $\mathrm{P}^{A,f} = \mathrm{P}^f = \mathrm{P}^{\mathrm{NP}^A}$. Airtight; this is the exact direction invoked by Theorem 2 and Corollary 1.
  - ($\Leftarrow$) For $\#\mathrm{P}^A$, $f'(0x) = A(x)$, $f'(1x) = f(x)$, $f'(\varepsilon) = 0$ lies in $\#\mathrm{P}^A$ and satisfies $\mathrm{P}^{f'} = \mathrm{P}^{A,f}$. *(Minor non-blocking note 1 below for the $\mathrm{GapP}^A$ wording on line 47.)*
- **Universal $K^A$ and Proposition 2 (lines 49–68):** $\langle e, u, 1^t \rangle = \mathrm{double}(e)\|\texttt{01}\|\mathrm{double}(u)\|\texttt{01}\|1^t$ is injective, linear-time decodable, and has length $2|e| + 2|u| + 4 + t \ge t$. $K^A \in \mathrm{NP}^A$ is $\le_m^p$-complete for $\mathrm{NP}^A$, so $\mathrm{P}^{\mathrm{NP}^A} = \mathrm{P}^{K^A}$ and $\mathrm{FP}^{\mathrm{NP}^A} = \mathrm{FP}^{K^A}$ (noting $A \in \mathrm{NP}^A$ also reduces to $K^A$). Proposition 2 correctly deduces $f \in \mathrm{FP}^{K^A}$ (via $S_f, G_f \in \mathrm{P}^{K^A}$ and $B(|z|)$ bit queries) and $L^A \in \mathrm{P}^{A,f}$ from $\mathrm{P}^{A,f} = \mathrm{P}^{\mathrm{NP}^A}$. Checked.
- **Explicitly clocked enumerations (lines 69–77):** Verified $m^a + a \ge c m^d + c$ for all $m \ge 0$ when $a = \max(d, 2c, d + \lceil \log_2 c \rceil)$ (checked $m=0$, $m=1$, $m \ge 2$). Explicit neutral-timeout clocking of $(N_i, p_i)$ and explicit clocks on $(Q_j, q_j), (M_k, r_k)$ properly handle machines that are polynomial-time only on the final oracle $A$ while enforcing uniform polynomial bounds on all other oracles. Verified $p_i(m) \ge 1, q_j(m) \ge 1, r_k(m) \ge m + 1$ and monotonicity for all $m \ge 0$. Checked.

### 2.2 Section 2 — Core Combinatorial Collapse: Lemmas 1–3 & Theorem 1 (`PROOF.md` lines 80–137)

- **Lemma 1 (Greedy Witness-Freezing, lines 88–97):** Verified all edge cases:
  - $q = 0$ (root is a leaf: halts at $t=0$, $K=\emptyset$, $|K|=0 \le 0 \cdot w$).
  - $w = 0$ (every term is empty conjunction $\equiv 1$; Case A adds $0$ vars when $J \neq \emptyset$, Case B adds $0$ vars when $J = \emptyset$).
  - Empty DNF ($J = \emptyset \implies$ Case B, $\Phi \equiv 0$).
  - Tautological empty term (consistent with every $\rho_t \implies$ Case A adds $0$ vars if picked, or $\le w$ vars if another consistent term is picked).
  - Contradictory terms $x_v \land \neg x_v$ (explicitly excluded by condition (i) of consistency) and duplicate literals $x_v \land x_v$ (unique satisfying bit on each $v \in \mathrm{vars}(C_j) \setminus K_t$, $|\mathrm{vars}(C_j)| \le w$).
  - Adaptive queries along the tree: by induction on $t$, every total $x \in \{0,1\}^V$ extending $\rho_t$ reaches $u_t$; since $\rho_t$ is a partial function on $K_t \subseteq V$, extensions exist, and height $\le q$ guarantees termination at a leaf $u_{t^*}$ ($t^* \le q$) with $|K| \le q w$. Airtight.
- **Lemma 2 (Multilinear Degree Drop, lines 99–115):**
  - Uniqueness of multilinear representation on $\{0,1\}^{V'}$ (including $V' = \emptyset$) via minimal-cardinality subset $S_0$ and indicator $\mathbf{1}_{S_0}$ is completely rigorous.
  - Decomposition $W = R \sqcup S$ ($R \subseteq K$, $S \subseteq V' = V \setminus K$) gives $p_S(x_K) = \sum_{R \subseteq K, |R| \le d - |S|} \hat{f}_{R \cup S} \prod_{u \in R} x_u$. For $|S| = d$, $|R| \le 0$ forces $R = \emptyset$, so $p_S(x_K) = \hat{f}_S$ is independent of $x_K$.
  - Since $d \ge 1$, every $|S| = d$ is nonempty; constancy $f(\rho^*, y) \equiv c$ forces $p_S(\rho^*) = 0$ for all nonempty $S$, hence $\hat{f}_S = 0$ for all $|S| = d$. Therefore $f_\alpha(y) = f(\alpha, y)$ has multilinear degree $\le d - 1$ for **every** $\alpha \in \{0,1\}^K$.
  - Checked edge cases $d = 1$, $K = \emptyset$, $|V'| < d$, $V' = \emptyset$. Also stress-tested adversarially in memory with exact rational (`Fraction`) multilinear polynomials for $m \in [0, 6]$, $d \in [1, 4]$, random $K, \rho^*$: 0 counterexamples. Airtight.
- **Lemma 3 (Restriction Closure, lines 117–121):** Dropping terms falsified by $\alpha$ (including terms containing both $x_v$ and $\neg x_v$ for $v \in K$) and deleting satisfied $K$-literals from remaining terms preserves tree topology (height $\le q$) and width $\le w$ (producing empty conjunction $\equiv 1$ or empty DNF $\equiv 0$ where appropriate) while computing $f_\alpha(y) = f(\alpha, y)$ identically. Airtight.
- **Theorem 1 ($D(f) \le d q w$, lines 123–135):** Induction on $d \ge 0$ uniformly over all finite sets $V$:
  - Base case $d = 0$: constant leaf, depth $0 = 0 \cdot q \cdot w$.
  - Step $d \ge 1$: Lemma 1 gives $K$ ($|K| \le q w$), $\rho^*$, $c$. If $K = \emptyset$, $f \equiv c$ (depth $0 \le d q w$, also handling $q=0$ or $w=0$). Otherwise complete binary tree of depth $k = |K| \le q w$ querying $K$, with depth-$\le (d-1) q w$ subtrees $D_\alpha$ over $V \setminus K$ from Lemmas 2–3 and the induction hypothesis. Total depth $\le k + (d-1) q w \le d q w$.
  - Tightness remark (line 136) for $w = 1$ verified. Also stress-tested on 200 random signed/corner-case DNF trees ($m \in [0, 7], q \in [0, 4], w \in [0, 3]$): 100% pass. Airtight.

### 2.3 Section 3 — Trace Representations: Lemmas 4 & 5 (`PROOF.md` lines 140–173)

- **Lemma 4 (Multilinear Trace Polynomial for Clocked $\mathrm{GapP}^A$, lines 144–156):**
  - Every accepting/rejecting path of $(N_i, p_i)$ on $z$ has length $k \le T := p_i(|z|) \le L$; neutral timeout paths contribute to neither $\Pi_{\mathrm{acc}}$ nor $\Pi_{\mathrm{rej}}$. Every queried string $q_t$ on a path of length $\le T$ from a blank query tape satisfies $|q_t| \le T \le L$, hence $q_t \in \{0,1\}^{\le L} = D \sqcup V$.
  - Self-consistency + deduplication of $Q(\pi)$ ensures each variable $X_q$ appears at most once in $I_\pi(A) = \prod_{(q,a) \in Q(\pi)} (a X_q + (1-a)(1-X_q))$ (eliminating $X_q^2$ and conflicting $X_q(1-X_q)$ factors), so $I_\pi$ is multilinear of degree $|Q(\pi)| \le T$. Exact bijection between accepting/rejecting paths of $N_i^A(z)$ and self-consistent traces agreeing with $A$ holds even with arbitrary finite branching or simultaneous branching at query steps. Substituting $\tau$ on $D$ preserves multilinearity and degree $\le T$. Airtight.
- **Lemma 5 (Width-Bounded DNF Tree for Clocked $\mathrm{FP}^{K^A}$, lines 158–172):**
  - Unrolling deterministic clocked $(Q_j, q_j)$ on $z$ over binary oracle answers gives a finite rooted binary tree of height $\le q := q_j(|z|)$ with fixed integer output labels at every leaf and fixed query strings $y$ ($|y| \le q \le L$) at every internal node, uniformly across all adaptive branches.
  - Non-encoding $y$ yields the empty DNF (width $0 \le q$). Valid $y = \langle e, u, 1^t \rangle$ satisfies $t \le |y| \le q \le L$, so Lemma 4's self-consistent accepting traces $\Pi_{\mathrm{acc}}(U_e, u, t)$ give $[y \in K^A] = \bigvee_{\pi} \bigwedge_{(v,b) \in Q(\pi)} [X_v = b]$, a finite DNF of width $\le t \le q$ over $\{0,1\}^{\le L}$. Substituting $\tau$ on $D$ via Lemma 3 gives height $\le q$ and width $\le q$ over $V$. Airtight.

### 2.4 Section 4 — Theorem 2 & Corollary 1 (`PROOF.md` lines 176–246)

- **Theorem 2 (Stage-by-stage diagonalization, lines 178–235):**
  - At stage $s$ handling $(i, j, k)$: $n_s > L_s$ with $r_k(n) p_i(r_k(n)) q_j(r_k(n))^2 < 2^n$ exists (polynomial vs. $2^n$) and is effectively computable.
  - $L_{s+1} = \max(n, r_k(n), p_i(r_k(n)), q_j(r_k(n))) \ge n > L_s$ ensures $D_s \sqcup V = \{0,1\}^{\le L_{s+1}}$, $B_n = \{0,1\}^n \subseteq V$, and $L_{s+1} \ge \max(p_i(|z|), q_j(|z|))$ for all $z \in \{0,1\}^{\le r_k(n)}$.
  - **Case 1 (lines 200–203):** Effectively decidable over finite $\{0,1\}^V \times \{0,1\}^{\le r_k(n)}$. Setting $\tau_{s+1} = \tau_s \cup a$ freezes ALL bits of $\{0,1\}^{\le L_{s+1}}$, so by Lemmas 4–5 every total oracle $A \supseteq \tau_{s+1}$ permanently preserves $Q_j^{K^A}(z) \neq \mathrm{gap}(N_i^A(z))$.
  - **Case 2 (lines 205–225):** Agreement holds on $\{0,1\}^V$ for all $z \in \{0,1\}^{\le r_k(n)}$. Theorem 1 constructs a deterministic decision tree $D_z$ over $V$ of depth $\le p_i(r_k(n)) q_j(r_k(n))^2$ for every such $z$. Simulating $M_k(1^n)$ with $\rho : R \to \{0\}$ ($R \subseteq V$) is consistent across interleaved direct $A$-queries, $D_s$-queries, and $f$-queries (since $D_z$ only queries $V$, disjoint from $D_s$, and every variable added to $R$ is fixed to $0$). Using $p_i(r_k(n)) q_j(r_k(n))^2 \ge 1$, $|R| \le n_A \cdot 1 + n_f \cdot d q w \le r_k(n) p_i(r_k(n)) q_j(r_k(n))^2 < 2^n = |B_n|$.
  - **Invariance Claim (lines 220–221):** Verified carefully — for **every** total oracle $A \supseteq \tau_s \cup \rho$ (regardless of bits in $V \setminus R$ or strings of length $> L_{s+1}$), every direct query and every $f$-query $z$ of $M_k(1^n)$ evaluates identically to the simulation because Lemma 4 restricts $\mathrm{gap}(N_i^A(z))$ to $A|_V$ and $D_z(A|_V)$ only inspects coordinates in $R$.
  - **Subcases 2a & 2b (lines 224–225):** Both extend $\tau_s \cup \rho$ to all of $\{0,1\}^{\le L_{s+1}}$ without conflict ($y^* \in B_n \setminus R \subseteq V \setminus R$ in Subcase 2b), forcing $L^A(1^n) \neq b = M_k^{A, \mathrm{gap}(N_i^A)}(1^n)$ for all $A \supseteq \tau_{s+1}$.
  - **Computability and contradiction (lines 229–235):** $L_0 < L_1 < \dots$ implies $L_s \ge s$, so $A$ is well-defined and computable, and every triple $(i,j,k)$ is defeated. By Propositions 1–2, $\mathrm{P}^{A,f} \neq \mathrm{P}^{\mathrm{NP}^A}$ and $\mathrm{P}^f \neq \mathrm{P}^{\mathrm{NP}^A}$ for all $f \in \mathrm{GapP}^A$. Airtight.
- **Corollary 1 (1-generic / Cohen generic oracles, lines 237–246):**
  - Checked both defining clauses of $\mathcal{D}_{i,j,k}$: since $p_i(|z|) > |z|$, clause (1) checks only finitely many $z$ ($|z| < L$) and clause (2) checks only $n \le L$; all oracle queries of $N_i, Q_j, M_k, L^\sigma$ lie inside $\{0,1\}^{\le L} = \mathrm{dom}(\sigma)$. Thus $\mathcal{D}_{i,j,k}$ is decidable (hence $\Sigma_1^0$), every extension $G \supset \sigma \in \mathcal{D}_{i,j,k}$ inherits the witnessed disagreement, and Theorem 2's stage proves $\mathcal{D}_{i,j,k}$ is dense in $\{0,1\}^{<\omega}$. Every 1-generic (hence every Blum–Impagliazzo Cohen generic) oracle meets every $\mathcal{D}_{i,j,k}$. *(Minor non-blocking note 2 below on the upward-closure phrasing.)* Airtight.

### 2.5 Section 5 — Corollary 2 ($\mathrm{TQBF} \oplus G$ Collapse, `PROOF.md` lines 249–284)

Audited with extreme care:
- **Implication (1) & (2) $\implies \mathrm{P}^{B,f} \neq \mathrm{P}^{\mathrm{NP}^B}$ (line 257):** If $f \in \mathrm{GapP}^B$ had $\mathrm{P}^{B,f} = \mathrm{P}^{\mathrm{NP}^B}$, Proposition 2 gives $f \in \mathrm{FP}^{\mathrm{NP}^B}$, so (1) gives $f \in \mathrm{FP}^B$, yielding $\mathrm{P}^B = \mathrm{P}^{B,f} = \mathrm{P}^{\mathrm{NP}^B} \supseteq \mathrm{NP}^B$, contradicting (2). Checked.
- **Reverse inclusions $\mathrm{FP}^B \subseteq \mathrm{GapP}^B \cap \mathrm{FP}^{\mathrm{NP}^B}$ and $\mathrm{FP}_{\ge 0}^B \subseteq \#\mathrm{P}^B \cap \mathrm{FP}^{\mathrm{NP}^B}$ (line 259):** Deterministic computation of sign $s$ and binary expansion $\sum_{m=0}^{k-1} b_m 2^m$ ($k \ge 1$ so $0$ is handled cleanly), sequential $k$-way branch over $m$ without spurious rejecting paths, and $2^m$ accepting (resp. rejecting) leaves for $b_m=1$ or $(1\text{ acc}, 1\text{ rej})$ for $b_m=0$ achieves exact gap $f(z)$ in polynomial time. Checked.
- **Even & odd stages (lines 261–269):**
  - Even stages correctly diagonalize $M_k^{\mathrm{TQBF} \oplus G}(1^n)$ against $L^G \in \mathrm{NP}^B$ (handling $0v$, $1v$, and $\varepsilon$ queries, with $|1v| \le r_k(n) \implies |v| < r_k(n) \le L_{s+1}$), and strictly increase $L_{s+1} \ge n > L_s$ so $\lim_s L_s = \infty$.
  - Odd stages: in Case 1, every $G$-query $1v$ of $N_i(z)$ or $U_e(u)$ inside $Q_j(z)$ satisfies $|v| < \max(p_i(|z|), q_j(|z|)) \le L_{s+1}$, so fixing $\tau_{s+1} = G'|_{\{0,1\}^{\le L_{s+1}}}$ permanently locks in $Q_j^{K^B}(z) \neq \mathrm{gap}(N_i^B(z))$. Hence any $(N_i, Q_j)$ witnessing $f \in \mathrm{GapP}^B \cap \mathrm{FP}^{K^B}$ must take Case 2 at its odd stage $s$.
- **$\mathrm{FP}^{\mathrm{TQBF} \oplus G}$ collapse algorithm (lines 271–284):**
  - Hardcoded $\tau_s : \{0,1\}^{\le L_s} \to \{0,1\}$ has constant size independent of $|z|$. On input $z$, $d = p_i(|z|)$, $q = q_j(|z|)$, $V = \{0,1\}^{\le \max(L_s, d, q)} \setminus \{0,1\}^{\le L_s}$. Fixing $\mathrm{TQBF}$ and $\tau_s$ makes $g_z$ both a degree-$\le d$ multilinear polynomial (Lemma 4) and a height-$\le q$ width-$\le q$ DNF tree (Lemma 5) over $V$.
  - **Trace encoding & $S_{\mathrm{exist}} \in \mathrm{NPSPACE} = \mathrm{PSPACE}$ (lines 276–277):** For any valid query $y = \langle e, u, 1^t \rangle$ with $|y| \le q$, we have $|e| < q/2$ and $t \le q$, so $M = t(|e|+2) \le q(q+2) = \mathrm{poly}(|z|)$. In a standard NTM encoding, $|e|$ bits suffice to index transitions ($2^{|e|} \ge |e|+1$ for all $|e| \ge 0$), leaving $2$ extra bits per step for a guessed $G$-oracle bit and flags. At round $r \le d$, $|\mathrm{dom}(\rho)| \le |\{0,1\}^{\le L_s}| + r q^2$ with all strings of length $\le \max(L_s, q)$, so the input tuple $\langle e, u, 1^t, \rho, \mathrm{pref} \rangle$ has length $\mathrm{poly}(|z|)$. Simulating $U_e(u)$ for $\le t$ steps, checking self-consistency and $\rho$-agreement of $\le t$ $G$-queries, and evaluating each $\mathrm{TQBF}$-query $0v$ ($|0v| \le t \implies |v| < t$) directly in deterministic space $O(t) \subseteq O(t^2)$ places $S_{\mathrm{exist}} \in \mathrm{NPSPACE} = \mathrm{PSPACE}$ (Savitch), hence $S_{\mathrm{exist}} \le_m^p \mathrm{TQBF}$ via a fixed polynomial-time reduction.
  - **Bit-by-bit recovery & replay (line 278):** $1 + M$ adaptive $\mathrm{TQBF}$ queries recover the lexicographically first consistent accepting trace $\pi$ (if any), and deterministic replay of $\pi$ (using $\le t$ direct $\mathrm{TQBF}$ queries via $0v \in B$) extracts its $\le t \le q$ $G$-query pairs. This faithfully executes Lemma 1's greedy witness-freezing on the restricted DNF tree $T|_\alpha$.
  - **Real $G$ queries & degree drop (lines 279–281):** Querying $G$ via $1v \in B$ on $K_r = \mathrm{dom}(\rho) \setminus \mathrm{dom}(\alpha)$ ($|K_r| \le q^2$) and updating $\alpha$ drops $\deg((g_z)|_\alpha)$ by at least $1$ per round (Lemma 2) whenever $\deg \ge 1$ (and keeps $\deg \le 0$ if already constant, including when $K_r = \emptyset$ or $V = \emptyset$). After $d$ rounds, $(g_z)|_\alpha$ is constant on all extensions of $\alpha$, so $f(z) = g_z(G) = g_z(\alpha_0) = \mathrm{gap}(N_i^{\mathrm{TQBF} \oplus \alpha_0}(z))$ (note $\alpha \supseteq \tau_s$ guarantees $\alpha_0 \supseteq \tau_s$).
  - **Step 3 evaluation via $\mathrm{TQBF}$ (line 283):** For fixed $N_i$, DFS over all paths of length $\le p_i(|z|)$ reusing $O(p_i(|z|)^2)$ space for $\mathrm{TQBF}$ queries, looking up $G$-queries in $\alpha$ (default $0$), and maintaining two $O(p_i(|z|))$-bit counters decides the sign bit and each of the $B(|z|) = O(p_i(|z|))$ magnitude bits in $\mathrm{PSPACE}$, hence reduces in polynomial time to $\mathrm{TQBF}$. Total runtime across all $d$ rounds + Step 3 is $\mathrm{poly}(|z|)$.
  - Verified independently via an in-memory adversarial simulation implementing explicit fixed `T_fixed`, non-empty `tau_s`, duplicate $G$-queries, dead branches, bit-by-bit `S_exist` search, replay, and constancy checking across all $2^8 = 256$ oracles (for both exact $d$ and inflated $d+3$). Airtight.

---

## 3. Mechanical Verification & Independent Adversarial Testing

1. **Official verifier execution:**
   - Command: `.venv/bin/python -W error -u targets/fortnow-2003-sharpp-pnp-oracle/verify.py`
   - Result: Exit code `0`, final line `PASS` (all 6 test suites passed).
2. **Independent AST audit of `verify.py`:**
   - `ast.Div`: `0` occurrences (`[]`)
   - `float`/`complex` constants: `0` occurrences (`[]`)
   - `float`/`complex`/`Decimal` names: `0` occurrences (`[]`)
   - Imports: `['__future__', 'itertools']` (100% pure Python stdlib, exact `int` arithmetic only).
3. **Additional in-memory adversarial stress tests run by `audit-46` (no stray files written):**
   - **Lemma 2 exact rational (`Fraction`) stress test:** Verified across $m \in \{0,\dots,6\}$, $d \in \{1,\dots,\min(m,4)\}$, random subsets $K$ (including $K=\emptyset$ and $K=V$) and $\rho^*$ — 100% passed.
   - **Theorem 1 random corner-case DNF tree stress test:** 200 random signed DNF trees with $m \in [0,7], q \in [0,4], w \in [0,3]$, including $q=0, w=0$, empty DNFs, tautological empty terms, and contradictory literal pairs — 100% exact synthesis with depth $\le d q w$.
   - **Theorem 2 interleaved adaptive-query stage test:** Tested $M^{A,f}$ making interleaved direct $D_s$-queries, direct $V$-queries (both before and after $D_z$ queries the same variable), duplicate $f$-queries, overlapping DNF trees, and a constant contradictory DNF tree — 100% passed on all sparse extensions for both Case 2a and Case 2b.
   - **Corollary 2 end-to-end trace-search/replay simulation:** Tested explicit fixed `T_fixed` oracle + non-empty `tau_s` + bit-by-bit `S_exist` recovery + trace replay + Step 3 zero-padding across all $2^8 = 256$ total oracles for both exact $d$ and inflated $d+3$ — 100% exact and verified constant on all extensions of final $\alpha$.

---

## 4. Minor Non-Blocking Notes (Informational Only)

None of the following affects mathematical validity or requires blocking revision:

1. **`PROOF.md` line 47 (Proposition 1, $\Leftarrow$ direction for $\mathrm{GapP}^A$):** The parenthetical construction `on 0x, deterministically query x in A and accept iff x in A` yields `#acc(0x) = A(x)` for `#P^A`, whereas for `GapP^A` a single accepting/rejecting leaf gives `gap = 2A(x) - 1` rather than `A(x)` (and `-1` on $\varepsilon$). Applying the Section 1.1 (line 34) leaf gadget (1 acc + 1 rej for gap $0$; 2 acc + 1 rej for gap $+1$) immediately produces $f' \in \mathrm{GapP}^A$ with exact values $f'(0x) = A(x)$ and $f'(\varepsilon) = 0$. Moreover, Theorem 2 and Corollary 1 use only the ($\Rightarrow$) direction of Proposition 1.
2. **`PROOF.md` lines 241–245 (Corollary 1 upward-closure phrasing):** $\mathcal{D}_{i,j,k}$ is defined as strings of full level length $2^{L+1}-1$ (domain $\{0,1\}^{\le L}$), so it is upward-closed among full length-level prefixes (or its upward closure in $\{0,1\}^{<\omega}$ is upward-closed among all finite binary prefixes). This does not affect the proof, because 1-genericity and Cohen genericity only require $\mathcal{D}_{i,j,k}$ to be $\Sigma_1^0$ and dense in $\{0,1\}^{<\omega}$, both of which hold as written.
3. **`verify.py` lines 25, 184, 504 (stale comment numbering):** Docstrings/comments refer to `Lemma 1c` and `Lemmas 3 & 4`, which correspond to `Lemma 3` and `Lemmas 4 & 5` in `PROOF.md`. Purely cosmetic.

---

## 5. Final Verdict

**PASS.** Every definition, quantifier, complexity-class equivalence, combinatorial lemma, trace polynomial/DNF representation, finite-extension diagonalization stage, 1-genericity argument, and $\mathrm{TQBF} \oplus G$ collapse step in `PROOF.md` is mathematically sound and complete, and `verify.py` passes cleanly under strict zero-float exact integer arithmetic.
