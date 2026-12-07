# Blind Adversarial Audit: `targets/creignou-1997-surjective-csp-dichotomy`

- **Auditor:** `audit-70` (Pro, strictly blind — read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and primary published sources; never listed, opened, or grepped `notes/*`)
- **Audit Date (UTC):** `2026-12-07`
- **Verdict:** **PASS** (all main results — Lemmas 2.1 & 3.1, Theorems 1, 2, 3, and Proposition 4 — are mathematically sound, self-contained, and faithfully resolve Zhuk `arXiv:2003.11764v4` §2 Problems 1 & 2 and Coordinate-Projection Problem 3 assuming $\mathsf{P} \neq \mathsf{NP}$; `verify.py` passes cleanly under `-W error`; 5 minor non-blocking editorial/precision nits noted below for optional cleanup)

---

## 1. Primary-Source Fidelity Audit

Directly downloaded and inspected the verbatim LaTeX sources of `Zhuk arXiv:2003.11764v4` (`main.tex`, `settings.tex`, `main_text.tex`, `counterexample.tex`), `Chen arXiv:2005.11307v5` (`paper-surj-revision.tex`), and `Larose–Martin–Paulusma arXiv:1709.09486` (`ReflexiveTournaments-arxiv-Dec-2017.tex`).

1. **Conjectures 1 & 2 (`main_text.tex` L224–243):** Quoted verbatim in `PROOF.md` L18–20. Under $\mathsf{P} \neq \mathsf{NP}$, producing $\Gamma$ with $\mathsf{SCSP}(\Gamma) \in \mathsf{P}$, no idempotent WNU polymorphism, and $\mathsf{CSP}(\Gamma \cup \{\{a\} \mid a \in A\})$ $\mathsf{NP}$-complete rigorously refutes both Conjectures 1 and 2 (`PROOF.md` L36 explicitly states "assuming $\mathsf{P} \neq \mathsf{NP}$").
2. **Problem 1 (`main_text.tex` L399–402):** Verbatim: *"Do Conjectures 1 and 2 hold for $\Gamma = \{H\}$, where $H$ is a binary relation?"* Zhuk imposes **no** symmetry, reflexivity, or irreflexivity restriction on $H$ (an arbitrary binary relation $H \subseteq A^2$ is a finite digraph possibly with partial self-loops, matching $H_7$). `PROOF.md` L50 honestly records that symmetric (undirected), reflexive, and irreflexive digraphs remain open.
3. **Problem 2 (`main_text.tex` L404–407):** Verbatim: *"Do Conjectures 1 and 2 hold for $\Gamma$ consisting of binary relations?"* Refuted by both $\{H_7\}$ ($|A|=7$) and $\Gamma_5$ ($|A|=5$).
4. **Problem 3 (`main_text.tex` L394–396 & L409–412):** Zhuk's prose writes *"add all projections of relations from the constraint language to the constraint language"* (L394–395) and asks *"Do Conjectures 1 and 2 hold for $\Gamma$ that is closed under projections (adding existential quantifiers)?"* (L410–411). `PROOF.md` handles this subtlety transparently:
   - $\Gamma_7^+ = \{H_7, B_7, A_7\}$ and $\Gamma_5^+ = \Gamma_5 \cup \{B_5, A_5\}$ contain all nonempty coordinate projections of their relations (moreover, the diagonal relations $H_7(x,x)=\{0,1\}$ and $E_{i,5}(x,x)=\{1\}$ are already expressible as single self-loop atomic constraints without changing $\mathsf{SCSP}$ complexity).
   - `PROOF.md` L36 & L50 explicitly qualify this as **coordinate-projection Problem 3** and leave **strong pp-closure** (existential projections of arbitrary conjunctions) and **Problem 4** ($\Gamma = \mathrm{Inv}(\mathbf{A})$) open.
5. **Larose–Martin–Paulusma (2019) citation (`PROOF.md` L50):** Verified verbatim in `arXiv:1709.09486` (`ReflexiveTournaments-arxiv-Dec-2017.tex` L807–810, Theorem 6.1): for every partially reflexive digraph $H$ with $|V(H)| \le 3$, $\mathsf{SurjHom}(H)$ is polynomially equivalent to $\mathsf{Ret}(H)$. Exact match.
6. **Non-blocking citation-number nit:** `PROOF.md` L22 (and `TARGET.md` L23) cites Zhuk's 5-ary counterexample $R$ as `arXiv:2003.11764v4, Theorem 2`. In `arXiv:2003.11764v4`, `settings.tex` L69–72 shares the `thm` counter with `lem`, so Theorem 1 is Feder–Vardi, Lemma 2 is the SCSP-to-CSP reduction, **Theorem 3** is No-Rainbow (cited accurately at `PROOF.md` L367), and **Theorem 4** is the 5-ary counterexample $R$ (and `\newtheorem{problem}{Question}` renders Problems 1–4 as Questions 1–4 in the PDF).

---

## 2. Line-by-Line Mathematical Audit

### 2.1 Lemma 2.1 (No Idempotent WNU Preserves $T_{\mathrm{1in3}}$)
- **Checked:** Partition bijection $((\chi_{I_1})_i, (\chi_{I_2})_i, (\chi_{I_3})_i) \in T \iff [k] = I_1 \sqcup I_2 \sqcup I_3$, consequences (1)–(4), and edge case $k = 2$ (where $[2] \setminus \{1,2\} = \emptyset$ is valid).
- **Independent computation:** Verified exhaustively for $k = 4$ (all $2^{14} = 16{,}384$ idempotent $4$-ary Boolean operations): only the $4$ projections preserve $T_{\mathrm{1in3}}$ ($0$ WNUs).
- **Verdict:** **Airtight.**

### 2.2 Lemma 3.1 & Theorem 2 (Out-Universal Sink-Collapse Criterion)
- **Checked Lemma 3.1:** Self-loop initialization (step 1) followed by monotonic deletions in arc-consistency (step 2) preserves all solutions ($\Rightarrow$), and at nonempty fixed point $S = (L(u) \times L(v)) \cap E$ is subdirect on $L(u) \times L(v)$, so folding $\min$ over $S$ yields $(\min L(u), \min L(v)) \in E$ ($\Leftarrow$). Handles $U = \emptyset$, empty initial lists, parallel edges, and anti-parallel pairs $(u,v),(v,u)$. Queue-based complexity $O(|B|^3(|U|+|\mathcal{A}|))$ is accurate (each edge processed $\le 2|B|+1$ times at $O(|B|^2)$ work).
- **Checked Theorem 2:** Checked all 4 cases and edge cases:
  - $V_{\mathrm{out}} = \emptyset$ (Case 0): exact iff $n \ge k$.
  - $|V_{\mathrm{free}}| \ge k-1$ with $V_{\mathrm{out}} \neq \emptyset$ (Case 1): $\{u_0\} \times A \subseteq E_H$ covers self-loops $(u_0, u_0)$, intra-$V_{\mathrm{out}}$ edges, $V_{\mathrm{out}} \to V_{\mathrm{free}}$ edges, and unary $B(u)$ constraints simultaneously.
  - $|V_{\mathrm{free}}| < |C|$ (Case 2): necessarily NO since $\phi(V_{\mathrm{out}}) \subseteq B = A \setminus C$.
  - $|C| \le |V_{\mathrm{free}}| \le k-2$ (Case 3): enumerating all $\alpha : V_{\mathrm{free}} \to A$ with $C \subseteq \alpha(V_{\mathrm{free}})$ covers solutions mapping free vertices into $B$; enumerating injective $(v_b)_{b \in M}$ covers $M = B \setminus \alpha(V_{\mathrm{free}})$; unselected vertices in $V_{\mathrm{out}}$ retain full $L_\alpha(u)$ lists (so even when $1$-propagation removes $0$ and forces an unselected vertex into $\{2, 3\}$, Lemma 3.1 finds a valid homomorphism preserving all edges to $V_{\mathrm{free}}$ and within $V_{\mathrm{out}}$). Also checked boundary regimes $C = \emptyset$ ($B = A$, including $k=2$) and $B = \{u_0\}$ ($|C| = k-1$).
- **Verdict:** **Airtight.**

### 2.3 Theorem 1 (7-Vertex Digraph $H_7$)
- **Structure & Claim 4.1:** Verified all $16$ edges of $H_7$, $B_7 = \{0,1,2,3\}$, $C_7 = \{4,5,6\}$, $\mathrm{proj}_2(H_7) = A_7$, $|E(H_7[B_7])| = 7$, and $E(H_7[B_7]) = \{(u,v) \in B_7^2 \mid u \le 1 \wedge u \le v\}$, which is trivially closed under componentwise $\min$. Theorem 2 immediately gives $O(n^4(n+m))$ solvability for $\mathsf{SCSP}(\Gamma_7^+)$ and $\mathsf{SCSP}(\{H_7\})$ (both with and without input loops).
- **Theorem 1(a) pp-chain (Steps 1–3):** Independently hand-checked Claim 4.2 ($N$ on $\{1,2,3\}$, $21$ tuples) and every pp-definition in Step 2 ($U_{12}, U_{23}, U_{13}, B_1, B_2, R, \mathrm{NEQ}, \mathrm{NAE}_3, T_{\mathrm{1in3}}$). Step 3 correctly deduces no idempotent WNU of any arity $k \ge 2$ via Lemma 2.1 (minor 1-word typo in L230 sentence 1: *"any idempotent polymorphism"* should read *"any idempotent WNU polymorphism"*). Independently confirmed via `CaDiCaL195` SAT that $H_7$ admits no idempotent Siggers polymorphism (UNSAT).
- **Theorem 1(a) 3-layer DAG & $\mathsf{Ret}(H_7)$ reduction (Step 4):** Hand-verified vertex count $3 + 5n + 13n + |\mathcal{C}| = 3 + 18n + |\mathcal{C}|$, edge count $5n + 3(13n + |\mathcal{C}|) = 44n + 3|\mathcal{C}|$, pairwise distinctness of every triple $(p, q, r)$ even with repeated variables in clauses, zero self-loops, zero parallel edges, zero edges among $\{c_1, c_2, c_3\}$, exact soundness/completeness (including $n=0$ and $|\mathcal{C}|=0$), and exact bijection with retractions onto the induced $H_7$ copy on $\{c_0,\dots,c_6\}$ for $\mathsf{Ret}(H_7)$.
- **Verdict:** **Airtight.**

### 2.4 Theorem 3 (5-Element Binary $\Gamma_5$ & Polymorphism Non-Characterization)
- **Theorem 3(a):** Verified Claim 5.1 ($\{x \mid (2,x) \in F_5\} = \{2,3\}$ and $T_5 \cap \{2,3\}^3 = T_{\mathrm{1in3}}(\{2,3\}; 2, 3)$), absence of idempotent WNU (and SAT UNSAT for idempotent Siggers), and linear-size reduction $1$-in-$3$ $\mathsf{SAT} \le_p \mathsf{CSP}(\Gamma_5 \cup \{\{2\}\})$.
- **Theorem 3(b):** Verified partition $(V_B, V_{\mathrm{free}})$, Cases 0–3, and the $2$-$\mathsf{SAT}$ encoding $(p_u, q_u) \mapsto \{1,2,3\}$ (including that no clause constrains $q_u$ when $p_u = \mathsf{F}$, so the 2-to-1 encoding of $1$ introduces zero spurious constraints, and self-loops $F_5(u,u)$ / $E_{i,5}(u,u)$ match exact diagonal semantics). Verified the parenthetical remark that conservative majority $m(\text{distinct})=2$ preserves $\Gamma_5[B_5]$. Complexity $O(125 \cdot n^3(n+m)) = O(n^3(n+m))$ is accurate.
- **Theorem 3(c):** Verified $\mathrm{Pol}(\Gamma_5) = \mathrm{Pol}(\Gamma_5 \cup \{T_5\})$ for **all arities $k \ge 1$** via witness lifting $z^* = f(z^{(1)},\dots,z^{(k)})$ (and additionally SAT-checked UNSAT for any binary operation preserving $\Gamma_5$ but not $T_5$). Verified $1$-in-$3$ $\mathsf{SAT} \le_p \mathsf{SCSP}(\{F_5, T_5\})$ soundness and completeness (including $n \ge 2, |\mathcal{C}| \ge 1$, isolated variables in $X$, repeated variables in clauses, and $O(1)$ handling of $n \le 1$ or $|\mathcal{C}| = 0$).
- **Verdict:** **Airtight.** (Minor phrasing note: L45's conclusion *"polymorphisms do not determine the complexity of $\mathsf{SCSP}(\Gamma)$ even when $\Gamma$ is binary"* implicitly carries forward "assuming $\mathsf{P} \neq \mathsf{NP}$" from L36 and compares binary $\Gamma_5$ against ternary $\Gamma_5 \cup \{T_5\}$.)

### 2.5 Proposition 4 & Final Open-Frontier Remark
- **Proposition 4(a):** Symmetry gives $\{u_0\} \times A \cup A \times \{u_0\} \subseteq E_H$; $w(x,x)=x$ and $w(x,y)=u_0$ ($x \neq y$) is an idempotent commutative binary polymorphism (indeed a flat semilattice). **Airtight.**
- **Proposition 4(b):**
  - Case (1): $\mathcal{C} \subseteq \mathcal{S}_3 = \mathrm{Pol}(N) \implies N \in \mathrm{Inv}(\mathbf{A})$, and $\mathsf{SCSP}(\{N\})$ is $\mathsf{NP}$-complete (`arXiv:2003.11764v4`, Theorem 3). **Airtight.**
  - Case (2): Every unary operation on $U=\{1,2\}$ preserves $Q_3(U)$, so $Q_3(U) \in \mathrm{Inv}(\mathbf{A})$; $Q_3(U)$ fails $\min, \max, \mathrm{maj}$, and ternary XOR, so $\mathsf{SCSP}_U(\{Q_3(U)\})$ is $\mathsf{NP}$-complete by Creignou–Hébrard (1997). Padding every $v \in V$ with $Q_3(v,v,v)$ and adding one isolated dummy $d$ gives an exact reduction to $\mathsf{SCSP}_A(\{Q_3(U)\})$.
    - *Minor non-blocking nit (L373):* The first alternative inside the parenthetical (*"isolated variables can be pruned after checking if $V = \emptyset$"*) is false for $\mathsf{SCSP}$ because isolated variables can witness surjectivity (e.g., $V=\{x,y,z\}, \Phi=\{Q_3(x,y,y)\}$). However, the immediately following second alternative (*"or by adding a dummy constraint $Q_3(v,v,v)$ for every $v \in V$"*) is completely exact and needs no pruning.
  - Case (3): $\{Q_\theta, \theta\} \subseteq \mathrm{Inv}(\mathbf{A})$, and variable-doubling $X \sqcup X'$ with $\theta(x, x')$ gives an exact reduction from $\mathsf{SCSP}_{\{0,1\}}(\{Q_3(\{0,1\})\})$ to $\mathsf{SCSP}_A(\{Q_\theta, \theta\})$ (including with isolated variables in $X$). **Airtight.**
- **Informal Remark on $|A|=3$ Problem 4 frontier (L386–387):**
  - Independently proved by structural induction on terms that every idempotent operation in $\mathcal{C} = \mathrm{Clo}(\{0,1,2\}; f_0, \eta_1, \eta_2, c_1, c_2)$ of **any** arity $k \ge 2$ restricts to a projection on $\{1,2\}^k$, so $\mathcal{C}$ indeed admits no idempotent WNU of any arity, lies outside $\mathcal{S}_3$, breaks all $2$-element subsets and $2$-block equivalences, and preserves $W_2$ (which itself has no idempotent Siggers polymorphism, confirmed UNSAT).
  - *Minor non-blocking precision nit:* The remark's clause *"whose invariant $W_2 \dots$ fails Chen's unary $F$-stability even at $|W|=1$"* is slightly too sweeping as stated: exhaustive verification over all $|\mathrm{Pol}_2(W_2)| = 49$ binary polymorphisms shows that among unary encodings with $B_0 \subseteq F$ and $|D|=2$, six encodings (subsets of $\{(0,1),(0,2)\}$ and their $0 \leftrightarrow 1$ flips) ARE $F$-stable at $|W|=1,2$ — though all six induce only tractable Horn/dual-Horn CSP templates — while every hard-inducing encoding with $B_0 \subseteq F$ (including Chen's No-Rainbow encoding) fails at $|W|=1$ (and without $B_0$, hard-inducing encodings can survive $|W|=1$ but all 49 fail at $|W|=2$). Since this is purely in an informal open-frontier remark, it does not affect Proposition 4 or any theorem.

---

## 3. Verifier Inspection & Independent Adversarial Fuzzing

### 3.1 `verify.py` Audit
- **Code & AST hygiene:** Inspected all 1,257 lines. Pure stdlib only (`ast`, `itertools`, `pathlib`, `random`, `sys`); zero `float`/`complex` constants or calls; zero `ast.Div`; zero `**`/`pow` calls; integer-only RNG (`randint`, `randrange`, `choice`).
- **Execution:** Ran `.venv/bin/python -W error -u targets/creignou-1997-surjective-csp-dichotomy/verify.py`:
  - Exit code `0`, zero warnings, `ALL 6 VERIFICATION SUITES PASSED`.
- **Minor comment nits in `verify.py`:** L174 comment says `k = 2, 3, 4` while L177 checks `k in (2, 3)` (L218 output accurately prints `k=2,3`); L408 output mentions `& Ret(H7)` while Suite 2 tests the pinned DAG directly (explicit $\mathsf{Ret}(H_7)$ verified independently below).

### 3.2 Out-of-Tree Adversarial Fuzzing vs. Exact `CaDiCaL195` SAT
Wrote independent implementations of `PROOF.md`'s Theorem 2 (queue-based bitmask AC) and Theorem 3(b) (Tarjan SCC $2$-$\mathsf{SAT}$) directly from prose, and compared them against an independent ground-truth `CaDiCaL195` SAT encoding of $\mathsf{SCSP}$ (checking both decision agreement and full witness validity):

| Independent Audit Suite | Instances | Result |
|---|---|---|
| $H_7$ hand-crafted adversarial cases ($n=0..12$: empty, loops, cycles, rainbow traps, isolated $U_B$, duplicate edges, forced free $\to B_7$) | 26 | **26/26** exact SAT matches (YES=13, NO=13) |
| $H_7$ targeted $1$-propagation chains, forced unselected $\{2,3\}$ vertices, and rainbow traps | 11 | **11/11** exact SAT matches |
| $H_7$ random/adversarial fuzzing ($n=5..11$, loops, cycles, DAGs, bipartite traps, $U_B, U_A$) | 500 | **500/500** exact SAT matches (YES=214, NO=286) |
| Explicit $\mathsf{Ret}(H_7)$ reduction (induced $H_7$ copy verified) vs. $\mathrm{NAE}_3$-$\mathsf{SAT}$ | 30 | **30/30** exact SAT matches |
| General Theorem 2 on 4 distinct digraph templates ($k=2$ no sinks; $k=5$ non-standard order; $k=6$ $B=\{u_0\}$; $k=6$ 3 non-sinks) | 200 | **200/200** exact SAT matches (YES=107, NO=93) |
| $\Gamma_5^+$ hand-crafted adversarial cases ($n=0..8$: self-loops, anti-parallel $E_i$, free $\to B_5$, $T_5$-like traps) | 12 | **12/12** exact SAT matches (YES=8, NO=4) |
| $\Gamma_5^+$ random/adversarial fuzzing ($n=4..9$ and larger $n=10..12$) | 530 | **530/530** exact SAT matches (YES=202, NO=328) |
| Theorem 3(c) $1$-in-$3$ $\mathsf{SAT} \to \mathsf{SCSP}(\{F_5, T_5\})$ edge cases (isolated $X$ vars, repeated clause vars) | 5 | **5/5** exact SAT matches |
| Algebraic SAT checks: no idempotent Siggers for $H_7$, $\Gamma_5$, $W_2$; $\mathrm{Pol}_2(\Gamma_5) = \mathrm{Pol}_2(\Gamma_5 \cup \{T_5\})$; exhaustive Lemma 2.1 for $k=4$ | 5 | **5/5** confirmed |

**Zero counterexamples found across 1,314 adversarial instances and all algebraic checks.**

---

## 4. Final Verdict

**PASS.** All theorems, lemmas, algorithms, complexity bounds, and honest scope boundaries in `PROOF.md` hold up under ruthless adversarial scrutiny and independent exact verification. The five minor editorial/precision nits listed above (Zhuk `Theorem 4` vs. `Theorem 2` citation number, missing "WNU" at L230, inaccurate "isolated variables can be pruned" clause at L373 alongside the valid $Q_3(v,v,v)$ construction, informal Remark wording on $W_2$ unary $F$-stability, and `verify.py` L174 comment) do not undermine any proved result and can be polished optionally by the author without re-proving any step.
