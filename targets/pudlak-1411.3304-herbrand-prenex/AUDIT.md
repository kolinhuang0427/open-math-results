# Adversarial Blind Audit — `targets/pudlak-1411.3304-herbrand-prenex/`

- **Auditor:** `audit-2` (independent blind Gate 2 audit per `#1265`)
- **Pass:** Pass-1
- **Timestamp (UTC):** `2026-11-30T08:51:00Z`
- **Primary Source Verified Directly:**
  - Pavel Pudlák, *"On the complexity of finding falsifying assignments for Herbrand disjunctions"*, `arXiv:1411.3304v1` / *Archive for Mathematical Logic* **54**(7–8):769–783 (2015, `DOI:10.1007/s00153-015-0439-6`), inspected directly at `tools/.arxiv_cache/eprint/1411.3304/hcon.tex`: §2 Preliminaries (`L141–252`, FOL without equality, Skolemization $Sk(\Phi)$, Definition 1 $\mathrm{HCS}(\Phi)$, polynomial and many-one reducibility $\le_p, \le_m^p$), §3 Theorem 1 (`L260–280`), §4 Proposition 4.1 (`L552–601`) and Lemma 4.2 / Proposition (`L641–728`), and §6 Conclusions (`problem1`, `L920–931`).
- **Artifacts Audited:** `TARGET.md`, `PROOF.md`, `verify.py`. (Strictly blind: author notes and peer checker/watcher reports were not read.)
- **Verdict:** **PASS** — Both **Theorem 1** (with **Corollary 1.1**, proving `Problem 1 YES <=> TFNP = FP` already for logically equivalent $\Pi_1 \dashv\vdash \Pi_2$ sentences under both tree and DAG term encodings, both without and with built-in equality) and **Theorem 2** (full $\Sigma_2$ positive theorem $\mathrm{HCS}(\Psi) \le_m^p \mathrm{HCS}(\Phi)$ under both tree and DAG term encodings in FOL without equality) are **completely sound, verified line-by-line, and faithful to `hcon.tex`**.

---

## 1. Statement Faithfulness Check (`hcon.tex` vs. `TARGET.md` & `PROOF.md`)

1. **Exact Open Problem (`hcon.tex` §6, `problem1`, L920–931):** Verified verbatim match asking whether $\Phi \vdash \Psi$ implies $\mathrm{HCS}(\Psi) \le_p \mathrm{HCS}(\Phi)$ for consistent prenex sentences $\Phi, \Psi$.
2. **Exact Model & Definitions (`hcon.tex` §2, L141–252):**
   - First-order logic without equality with constants and function symbols (`L141`); `PROOF.md` L15 accurately notes that Theorem 1 and Corollary 1.1 also hold *with* built-in equality (since every model $\mathcal{M}_b$ interprets `=` as true set-theoretic identity on $U$), while Theorem 2 (`L402`) is stated in `hcon.tex`'s FOL-without-equality framework.
   - Skolemization $Sk(\Phi)$ (`L160–172`), $\mathrm{HCS}(\Phi)$ (`L178–191`), and polynomial / many-one reducibilities $\le_p, \le_m^p$ (`L242–252`, including Pudlák's remark that non-reducibility requires complexity assumptions such as $\mathrm{TFNP} \neq \mathrm{FP}$) match verbatim.
   - Theorem 2 strictly generalizes Pudlák's §4 Proposition (`L698–728`, which covered only non-interacting $\exists\bar{y}\forall\bar{x}(\phi(\bar{x}) \land \alpha(\bar{y}))$).

---

## 2. Adversarial Line-by-Line Audit of Theorem 1 & Corollary 1.1

1. **Lemma 2.1 (Linear-Witness Padding & Normalized Single-Tape Verifier, `PROOF.md` L59–82) — SOUND:**
   - Checked padding map $w_0 \mapsto w_0 1 0^{p_R(|w_0|)}$ (rightmost `1` uniquely recovers $w_0$, length $|w| > p_R(|w_0|)$, totality of $R_{\mathrm{pad}}$ with $|y| \le |w|$).
   - Checked 1-tape $d$-register local transitions ($\rho_k$ on $(i, 0), (i, 1)$; $\psi_k$ on $(i, j), (i, j+1), (i, j+2)$), arbitrary initial $(Q_3, Q_4)$ handling via smallest $m \le n$ with $Q_4(0, m) = 1$, halting within $q(n)$ steps on cells $0 \le j \le q(n)$, and permanent freezing after halt.
2. **Sentences $\Phi \in \Pi_1$, $\Psi \in \Pi_2$, & Lemma 3.1 ($\Phi \dashv\vdash \Psi$, `L90–160`) — SOUND:**
   - Verified $\phi(x, r, u, v, s, t)$ has exact free variables $\{x, r, u, v, s, t\}$, $\Phi$ is $\Pi_1$ ($\forall^6$), $\Psi$ is $\Pi_2$ ($\forall^6\exists$), and $Sk(\Psi)$ introduces a single 6-ary Skolem function $g(x, r, u, v, s, t)$ in $\mathrm{Step}(u, g(\dots))$.
   - Verified $\Phi \vdash \Psi$ via excluded middle on $A(u)$ with (B1)/(B2) witnesses $c_0(u), c_1(u)$, and $\Psi \vdash \Phi$ since $y$ does not appear free in $\phi$.
3. **Lemma 3.2 (Parameterized Models $\mathcal{M}_b$ & Consistency, `L161–223`) — SOUND:**
   - Checked all axioms (1a)–(10) and (B1)–(B5) on **arbitrary mixed-sort tuples** across $\{\mathrm{NUM}, \mathrm{STR}, \mathrm{NODE}, \mathrm{TAB}\}$.
   - Specifically verified the critical domain guards preventing mixed-sort failures: $\mathrm{Num}(s) \land \mathrm{Num}(t)$ in (2b) (blocks $S(a) = S(b) = (\mathrm{NUM}, 1)$ for distinct non-`NUM` elements), $\mathrm{Num}(s)$ / $\mathrm{Num}(t)$ in (9a)–(9b) (blocks non-`NUM` $s$ having empty row while $S(s) = (\mathrm{NUM}, 1)$ is active), and $\sigma(a) = \varepsilon$ for non-`STR` elements in (4c)/(5c)/(6a) (forces $j < |w| \implies |w| > 0 \implies x = (\mathrm{STR}, w)$).
   - Verified $=^{\mathcal{M}_b}$ is true identity on $U$ and $g^{\mathcal{M}_b}(\dots) := \mathrm{succ}_b(u)$ yields $\mathcal{M}_b \models Sk(\Psi)$ for every $b : \{0, 1\}^* \to \{0, 1\}$.
4. **Lemmas 3.3 & 3.4 (Binary-Tree Halving & $\mathrm{HCS}_{\mathrm{DAG}}(\Phi) \in \mathrm{FP}$, `L224–296`) — SOUND:**
   - **Tried actively to break on compressed DAGs and mixed-sort terms:**
     - Every function symbol in $\mathcal{L}$ increasing $\max(\nu, |\sigma|, |\pi|)$ (`S, f_0, f_1, \ell, c_0, c_1`) is unary and increases $\max(\nu, |\sigma|, |\pi|)$ by at most $+1$ per DAG node, while the sole multi-ary symbol `F` resets $(\nu, |\sigma|, |\pi|) = (0, 0, 0)$ regardless of its `TAB` payload. Hence Pass 1 has zero circularity and unconditionally satisfies $\nu(\tau), |\sigma(\tau)|, |\pi(\tau)| \le L'$ even on exponentially compressed DAGs with $3^k$ tree unfolding.
     - Verified Lemma 3.3 halving inequality $N_S(\alpha \cdot b_S(\alpha)) \le N_S(\alpha) / 2$ for arbitrary start $\alpha_0 \in \{0, 1\}^*$, yielding $2^m \le |S_{G'}| \le L'$ whenever $\alpha_m = \pi(\tau_u) \in S_{G'}$.
     - Verified Pass 3 exact equivalence of `Reach` check at $m = 0$ (comparing already-computed bottom-up values $\tau_u^{\mathcal{M}_b} = \tau_r^{\mathcal{M}_b}$, even for nested $F$-terms!) and $m \ge 1$ ($\mathrm{succ}_b^m(a_1) = (\mathrm{NODE}, \alpha_m)$ even when $a_1$ is non-`NODE`), bounding brute-force search for $y^*(w) \in \{0, 1\}^{\le |w|}$ by $< 2^{|w|+1} \le 2 L'$ candidates of length $|w| \le \log_2 L'$.
     - Verified Pass 4 evaluation of all atoms (including `Q_k` for cells $j > q(|w|)$, where all registers stay $0$, and free variables mapped to $(\mathrm{NUM}, 0)$) in $\mathrm{poly}(L') = \mathrm{poly}(L)$ time.
   - Independently ran an adversarial mixed-sort compressed-DAG stress test (depth-6 binary tree + nested $F$-DAGs + non-`NUM` $s, t$ + free variables, $L' = 564$, $|S| = 255$, $6$ firings up to $|w| = 6$ with $2^6 \le 255$) — every instantiated axiom of $\Phi$ evaluated to `True`.
5. **Lemma 3.5 ($R \le_m^p \mathrm{HCS}(\Psi)$, `L297–349`) — SOUND:**
   - Checked **every single deduction** in Claims A, B, C, and D against the **exact 6-tuples** listed in Groups 1–6 (`L312–320`), confirming zero omitted tuples:
     - Claim A: Group 3 supplies `(1e)`, `(1f)`, `(1a)`, `(2a)`, `(1b)` at $(r, s) = (\bar{i}, \bar{0})$, and `(2b)` at all $(s, t) = (\overline{i-1}, \overline{j-1})$.
     - Claim B: Group 4 supplies `(3a)`, `(3b)` at $t = \bar{j}$, `(1b)` at $(\ell(\tau_l), \bar{l})$ (including $n = 0$), `(1c)`/`(1b)` for $\neg(\bar{j} = \ell(\tau_l))$ and $\neg(\ell(\tau_l) = \bar{j})$, `(1d)` at $(s, t) = (\ell(\tau_l), \bar{l})$ via $(\tau_{l+1}, 0, 0, 0, \ell(\tau_l), \bar{l})$, `(4a)/(5a)/(1c)` via $(\tau_l, \ell(\tau_{l+1}), 0, 0, S(\ell(\tau_l)), \overline{l+1})$, `(5d)` congruence at $j = l$ (both $w_l = 1$ and $w_l = 0$), and `(4c)/(5c)` at $j \neq l$.
     - Claim C: Group 1 gives $\mathrm{Step}(\gamma_k, \gamma_{k+1})$, Group 2 gives `(B3)` and `(B4)` inductively up to $\mathrm{Reach}(\gamma_0, \gamma_n, \bar{n})$ (including $n = 0$), and Group 5 gives `(B5)` transfer to $\mathrm{Reach}(\gamma_0, \gamma_n, \ell(\tau_w))$.
     - Claim D: Group 6 (`0 <= i <= T`, `0 <= j <= 2T`) pins step $0$ and inductively all cells $(i, j)$ in the causal light cone $0 \le j \le 2T - i$ (including $j = 0$ via `(9a)` and $1 \le j \le 2T - i - 1$ via `(9b)` with $j' + 2 = j + 1 \le 2T - i$); any invalid witness forces $Q_6(i^*, j^*) = 1$ at $i^*, j^* \le T \le 2T - i^*$, contradicting Axiom (10).
   - Verified polynomial size $O(T^3) = \mathrm{poly}(n)$ (explicit trees, no DAG needed) and $O(n)$ witness extraction.
6. **Corollary 1.1 (`L350–357`) — SOUND:** Clean cycle $(1) \Rightarrow (2) \Rightarrow (3) \Rightarrow (1)$ for both $\mathrm{HCS}$ and $\mathrm{HCS}_{\mathrm{DAG}}$.

---

## 3. Adversarial Line-by-Line Audit of Theorem 2 (Full $\Sigma_2$ Positive Theorem)

Checked `PROOF.md` §4 (`L361–430`) against every failure mode:
1. **Reduction & Edge Cases (`L365`):** Fresh Skolem symbols disjoint from $\mathcal{L}(\Psi)$, $q = 0$ (Pudlák Prop 4.1, also $O(L)$ on DAGs), $p = 0$ (finite $\Sigma_1$ problem), $n = 0$ (empty assignment).
2. **Herbrandization & Key Ordering Property (`L367–384`):** Verified prenex equivalence $\forall\bar{u}\phi(\bar{u}) \to \exists\bar{y}\forall\bar{x}\psi(\bar{y},\bar{x}) \equiv \exists\bar{y}\forall\bar{x}\exists\bar{u}(\phi(\bar{u}) \to \psi(\bar{y},\bar{x}))$, Herbrandization with fresh $q$-ary $\bar{h}$, propositional tautology ($\star$) in FOL without equality, deduplication of $\bar{t}_1, \dots, \bar{t}_m$, and strict size ordering $|\bar{t}_{r'}| < |\bar{t}_r| \implies r' < r$ whenever $h_a(\bar{t}_{r'})$ occurs anywhere inside any component of $\bar{t}_r$.
3. **Substitution Maps $\theta_{\vec{i}}$ (`L385–408`):**
   - Verified unique well-definedness, triangular dependence $\theta_{\vec{i}}(\bar{t}_r) = \bar{t}_r^*(i_1, \dots, i_{r-1})$ (including unmatched $h_c(\bar{s})$ subterms), and zero occurrences of fresh Skolem constants $\bar{c}$ inside $\bar{t}_r^*$ (so $\bar{\sigma}_i[\bar{\tau}^*/\bar{c}]$ matches literally even when input terms contain free variables!).
   - Verified tautology preservation ($\star_{\vec{i}}$): $\theta_{\vec{i}}$ is a function on syntactic terms, mapping identical atoms of ($\star$) to identical atoms of ($\star_{\vec{i}}$).
   - Verified exact size bounds: tree size $O(L^{r-1})$ for $\theta_{\vec{i}}(\bar{t}_r)$ and $O(L^m)$ for $\theta_{\vec{i}}(\bar{u}_j)$ (total query tree size $O(L^{2m}) = \mathrm{poly}(L)$); DAG size $O(r \cdot L)$ for $\theta_{\vec{i}}(\bar{t}_r)$ and $O(m \cdot L)$ for $\theta_{\vec{i}}(\bar{u}_j)$ (total query DAG size $O(L^{m+1}) = \mathrm{poly}(L)$ via bottom-up canonical DAG sharing).
4. **Oracle Renaming $\rho$ & $m$-Step Extraction (`L410–429`):**
   - Verified $\rho$ (replacing maximal subterms with outermost symbol outside $\mathcal{L}(\Phi)$ by fresh variables, canonicalized bottom-up for DAGs) is injective on terms and atomic formulas of $\mathcal{F}$ and eliminates all symbols outside $\mathcal{L}(\Phi)$ (including unmatched $h_a$).
   - Verified deterministic $m$-step extraction walk terminates at some $r \in \{1, \dots, m\}$ (else falsifying RHS of tautology ($\star_{\vec{i}}$) while satisfying LHS $\subseteq \mathcal{F}$), and verified $A'(\gamma(\bar{c})) := A(\gamma[\bar{\tau}^*/\bar{c}])$ is well-defined and satisfies $\bigwedge_{i=1}^n \psi(\bar{c}, \bar{\sigma}_i(\bar{c}))$ using a single oracle query.

---

## 4. Re-Executed Verification (`verify.py`)

- Executed `.venv/bin/python -u targets/pudlak-1411.3304-herbrand-prenex/verify.py`: exited `0`, Suites 1–6 `PASS`.
- Independent AST check confirmed `{'floats': [], 'float_calls': [], 'truedivs': []}`.
- Directly inspected all 1,542 lines of `verify.py`: genuinely tests the concrete 8-register TM for `DIVT`, exact syntax/Herbrand equivalence of $\Phi \dashv\vdash \Psi$, `HalvingModel` on 4 adversarial DAGs + 2,880 mixed-sort tuples, exact Tseitin-CNF unit-propagation refutation of all 106 invalid witness patterns on $w \in \{0, 1\}^{\le 3}$ (leaving $Q_3$ and cells $> |w|$ unconstrained), and exhaustive adversarial oracle verification of Theorem 2 on $m = 2$ (monotone & non-monotone XOR) and $m = 3$ instances.
