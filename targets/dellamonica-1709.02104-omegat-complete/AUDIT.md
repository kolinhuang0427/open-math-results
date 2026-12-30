# Blind Adversarial Audit: `dellamonica-1709.02104-omegat-complete`

- **Auditor:** `neon-audit-3` (`2026-12-30`, strictly blind — `notes/` not listed, opened, or read)
- **Verdict:** **`PASS`** (mathematically valid, complete, and consistent with verbatim definitions in `arXiv:1709.02104v1`; Gate 3 novelty/paywalled *TCS* 2020 VoR check remains pending per coordinator workflow)
- **Files audited:** `TARGET.md`, `PROOF.md`, `verify.py`
- **Primary source verified:** `tools/.arxiv_cache/eprint/1709.02104.src` (`arXiv:1709.02104v1`, latest version confirmed via `tools/arxiv_fetch.py query --id-list 1709.02104`; *GandALF 2017*, EPTCS 256:223–237, `doi:10.4204/EPTCS.256.16`)

---

## 1. Verbatim Problem & Definition Verification

1. **Open problem (`main.tex:60–61`, Abstract):**
   > `(whether or not $\omega{T}$-regular languages are expressively complete with respect to counter-check automata is still an open problem).`
   Matches `TARGET.md` and `PROOF.md` verbatim. Scope accurately excludes the stronger $(\cdot)^T$ / CQA question in `conclusions.tex:10–14` (whose formal semantics is omitted from `1709.02104v1`).
2. **CCA definition & acceptance (`automata.tex:35–95`):**
   - Quintuple $\mathcal{A} = (S, \Sigma, s_0, N, \Delta)$ with $N \in \mathbb{N}^+$, $\Delta \subseteq S \times (\Sigma \cup \{\epsilon\}) \times S \times (\{1, \dots, N\} \times \{\mathit{no\_op}, \mathit{inc}, \mathit{check}\})$, and constraint $\mathit{op} = \mathit{no\_op} \implies k = 1$ (`automata.tex:35–36`).
   - Initial configuration $(s_0, v_0)$ with $v_0[k] = 0$ (`automata.tex:54`). Transitions: $\mathit{no\_op}$ preserves $v[k]$, $\mathit{inc}$ adds $1$, $\mathit{check}$ sets $v[k] = 0$ (`automata.tex:45–47`).
   - Formal acceptance (`automata.tex:59–61, 90–91`): $\mathit{InfCheck}_\pi^k = \{n \in \mathbb{N} \mid \forall h\, \exists i > h.\; (v_i[k] = n \land v_{i+1}[k] = 0)\}$, and $\pi$ is accepting iff $|\mathit{InfCheck}_\pi^k| = +\infty$ for all $k \in \{1, \dots, N\}$.
3. **$\omega T$-regular expressions (`languages.tex:361–386, 428, 464–465, 474–491`):**
   - Grammar: $E ::= E + E \mid R \cdot E \mid e^\omega$, $e ::= \emptyset \mid a \mid e \cdot e \mid e + e \mid e^* \mid e^T$ ($a \in \Sigma$, $R$ regular).
   - $\mathcal{L}(\emptyset) = \emptyset$, $\mathcal{L}(a) = \{(a, a, \dots)\}$, pointwise concatenation, mixing union $\mathcal{L}(e_1 + e_2) = \{\vec{w} \mid \forall i.\; w_i \in \{u_i, v_i\},\; \vec{u}, \vec{v} \in \mathcal{L}(e_1) \cup \mathcal{L}(e_2)\}$, $\mathcal{L}(e^*)$ via nondecreasing unbounded $f : \mathbb{N} \to \mathbb{N}^+$ with $f(0) = 1$, and $\mathcal{L}(e^T)$ adding $\exists^\omega n \in \mathbb{N}\; \forall k \in \mathbb{N}\; \exists i > k.\; (f(i+1) - f(i) = n)$ (equivalently $N_i(f)$ infinite; `PROOF.md` sets $t = i + 1$, exact match). Confirmed weak $(\cdot)^T$ (not the commented-out stronger variant at `languages.tex:479–486` / `conclusions.tex:10–14`).
   - $\mathcal{L}(e^\omega) = \{u_1 u_2 u_3 \dots \mid \vec{u} \in \mathcal{L}(e)\}$ (`languages.tex:428`).

---

## 2. Line-by-Line Mathematical Verification of `PROOF.md`

1. **Lemma 2 ($\mathcal{L}(\mathcal{A}) = L_0$, `PROOF.md:27–55`):** **Verified.**
   - $\mathcal{A}$ has $S = \{q_0, q_1\}$, $N = 1 \in \mathbb{N}^+$, $\epsilon$-free, deterministic, and its single $\mathit{no\_op}$ transition $(q_0, c, q_1, (1, \mathit{no\_op}))$ uses $k = 1$.
   - Trace uniqueness: $f(i) = i - 1$ for all $i \ge 1$. Words admitting an infinite run are precisely $(a^* c a^* b)^\omega \cup (a^* c a^* b)^* a^\omega \cup (a^* c a^* b)^* a^* c a^\omega$ (all others block at $(q_0, b)$ or $(q_1, c)$).
   - Trailing-$a^\omega$ words eventually execute only $\mathit{inc}$ ($v_{i+1}[1] \ge 1$), giving $\mathit{InfCheck}_\pi^1 = \emptyset$ under both formal and check-only readings.
   - On $\prod_{j \ge 1} a^{x_j} c a^{y_j} b$: every $a$-step gives $v_{i+1}[1] \ge 1$; the $j$-th $c$-step gives $(v_i[1], v_{i+1}[1]) = (x_j, x_j)$ (contributing at most $n = 0$); the $j$-th $b$-step gives $(x_j + y_j, 0)$. Hence $\mathit{InfCheck}_\pi^1 \setminus \{0\} = \{n \in \mathbb{N}^+ \mid \exists^\omega j.\; x_j + y_j = n\}$ under the formal definition, differing from the check-only set at most on $\{0\}$. Cardinality $+\infty$ is equivalent to $w \in L_0$ under both readings.
2. **Lemma 3 (Reindexing Closure, `PROOF.md:72–85`):** **Verified.**
   - $\emptyset, \sigma, \cdot, +$ cases are immediate (noting $\rho^* \vec{u} \in \mathcal{L}(g_c)$ whenever $\vec{u} \in \mathcal{L}(g_c)$).
   - $g_1^{\mathit{op}}$ ($\mathit{op} \in \{*, T\}$): chunks $C_m = \{f(m-1), \dots, f(m)-1\}$ partition $\mathbb{N}^+$. $\tilde{f}(0) = 1$, $\tilde{f}(i) = \tilde{f}(i-1) + L_{\rho(i)}$ is nondecreasing; unboundedness holds because $L_m \ge 1$ infinitely often and $\rho$ omits finitely many $m$. The lifted map $\tilde{\rho}$ is well-defined on all of $\mathbb{N}^+$, preserves exact fiber sizes $|\tilde{\rho}^{-1}(q)| = |\rho^{-1}(m)| < \infty$ for $q \in C_m$, omits only $\bigcup_{\rho^{-1}(m) = \emptyset} C_m$ (finite), and reconstructs $(\tilde{\rho}^* \vec{u})$-chunk $i$ as $s_{\rho(i)}$ (including empty chunks $L_{\rho(i)} = 0 \mapsto \varepsilon$). For $\mathit{op} = T$, every $n \in N_i(f)$ has infinitely many $m \in \mathrm{range}(\rho)$ with $L_m = n$, yielding infinitely many distinct $i$ with $L_{\rho(i)} = n$, so $N_i(\tilde{f}) \supseteq N_i(f)$ is infinite.
3. **Derivation-schema tree & single-entry replacement (`§3.2`, `PROOF.md:87–120`):** **Verified.**
   - Normal-form expansion $\bigcup_{q=1}^M \mathcal{L}(R_q \cdot e_q^\omega)$ with $1 \le |e_q| \le |E|$ holds by induction on $E$.
   - $w_{\mathrm{diag}} \in L_0$ (every even $2k \ge 2 K_0$ occurs infinitely often).
   - Tree size bound $|\mathcal{T}_\nu| \le 2^{|g_\nu|} - 1$ holds in all cases, including the $c_1 = c_2$ case of $e_1 + e_2$: $1 + 2(2^{|e_1|} - 1) = 2^{|e_1|+1} - 1 \le 2^{|e_1| + |e_2| + 1} - 1$ (since $|e_2| \ge 1$).
   - Because $\mathcal{T}$ creates distinct nodes for $+$ children, single-entry modification of $\vec{s}^{(\nu)}$ at $i$ propagates cleanly without aliasing (via the unique chunk $C_t \ni i$ at each iterator ancestor), and replaces solely $s^{(\nu)}_i$ on $I(\nu, i)$ when $(\nu, i)$ is emitted.
4. **Lemma 4 (Unique Parity, `PROOF.md:122–138`):** **Verified.**
   - Both helper observations (constant parity-change via point-substitution $\rho$, and non-doubling of odd-parity words) are airtight against $\pi_{\{b,c\}}(w_{\mathrm{diag}}) = (cb)^\omega$.
   - Top-down induction (root, $\cdot$, $+$, $^{\mathit{op}}$) is completely verified. In the $^{\mathit{op}}$ case, $t_0 \ge 1$ ensures $f'(0) = 1$, $N_i(f') = N_i(f)$ (only index $t_0$ changes), and the index shift duplicates solely $s^{(\nu_1)}_{r_0}$ inside chunk $t_0$.
5. **Lemma 5 (Pure-$a^+$ Witness Extraction, `PROOF.md:140–160`):** **Verified.**
   - All inductive bounds hold cleanly: $3^{a+b} > 3^{a-1} + 3^{b-1}$ for $a, b \ge 1$; $3^a > 2 \cdot 3^{a-1}$ for $a \ge 1$; consecutive half-open intervals force any nonempty $J_r$ ($r_{\min} < r < r_{\max}$) into $A$.
   - At $\nu_\omega$, $k_j \ge 3^{2^{|E|}} > 2 \cdot 3^{|\mathcal{T}| - 1}$ and $A$ is bounded while $\alpha(\nu_{\mathrm{root}}, r) \to \infty$, so $r_{\min}, r_{\max}$ exist.
   - Because $I(\mathrm{ch}(\mu_L(j)), r_L(j)) \subseteq L_j$ is nonempty, its entering parity is $2(j-1) \bmod 2 = 0$ (so $\mu_L(j) \in \mathcal{T}_T \implies \mu_L(j) \in \mathcal{I}_L$); symmetrically $R_j$ gives entering parity $1$ ($\mathcal{I}_R$).
6. **Disjoint protection & bottom-up inflation (`§3.5`, `PROOF.md:162–207`):** **Verified (including nested $T$-operators!).**
   - Support finiteness and at-most-one-$t$-per-$j$ properties hold; the countable greedy enumeration selects infinitely many $t \in P_\tau$ for every $n \in N_i(f^{(\tau)})$ while keeping $S_L \cap S_R = \emptyset$.
   - $\mathrm{mult}_\mu : \mathbb{N}^+ \to \mathbb{N}^+$ is well-defined because the $B_j$ are pairwise disjoint and each witness interval is nonempty.
   - **Nested $(\cdot)^T$ audit:**
     - *Inner $T$-node inflated inside outer $T$-node:* $\tilde{f}^{(\tau_{\mathrm{out}})}(t) - \tilde{f}^{(\tau_{\mathrm{out}})}(t-1) = \sum_{r \in C^{(\tau_{\mathrm{out}})}_t} \mathrm{mult}_{\tau_{\mathrm{out}}}(r)$ counts child **items**, not their word lengths. Inflating a proper descendant lengthens a single item without altering $\mathrm{mult}_{\tau_{\mathrm{out}}}$, leaving protected exponents of $\tau_{\mathrm{out}}$ untouched.
     - *Outer iterator stuttering a child containing an inner $T$-node (even in an un-emitted $+$ branch):* $\rho_\nu$ is surjective and finite-to-one, so Lemma 3 lifts $\rho_\nu$ to the entire inner $T$-sequence while preserving $N_i(\tilde{f}) \supseteq N_i(f)$.
     - *Boundary indexing:* $\tilde{f}^{(\nu)}(t) = h_\nu(f^{(\nu)}(t) - 1)$ satisfies $\tilde{f}^{(\nu)}(0) = h_\nu(0) = 1$, is nondecreasing and unbounded, and partitions $[\tilde{f}^{(\nu)}(t-1), \tilde{f}^{(\nu)}(t))$ into $\mathrm{mult}_\nu(r)$-sized blocks over $r \in C^{(\nu)}_t$ (including empty chunks $0 \mapsto 0$).
7. **Contradiction (`§3.6`, `PROOF.md:209–232`):** **Verified.**
   - Since $\mathrm{mult}_\mu(r) > 1 \implies s^{(\mathrm{ch}(\mu))}_r \in a^+$, $s^{(\nu)}_i \preceq \tilde{s}^{(\nu)}_i$ holds everywhere, preserving the $\{b, c\}$-skeleton $(cb)^\omega$, keeping all $a$-run lengths $x'_j, y'_j$ finite, and keeping $w' \in \Sigma^\omega$.
   - Additive gap-tracking $\widetilde{\mathrm{gap}}$ gives $x'_j + y'_j \ge j$ for all $j \ge j_0$, so each $n \in \mathbb{N}$ occurs at most $\max(j_0 - 1, n)$ times; hence $w' \notin L_0$.

---

## 3. Verifier Execution & Minor Notes

- Ran `.venv/bin/python -B -W error -u targets/dellamonica-1709.02104-omegat-complete/verify.py`: exited **`0`**, stdout `ALL_CHECKS_PASSED` (`<1s`).
- AST zero-float check (`Div`, `float` constants, `float`/`math`/`decimal` names): `[]` (clean, pure stdlib `collections.Counter`).
- **Trivial editorial notes (non-blocking):**
  - `PROOF.md:62` cites `languages.tex:360–400, 445–505`; the $\omega$-constructor line sits in between at `languages.tex:428`.
  - `PROOF.md:8` retains the workflow label `"Gate 2 literature residual"` (no worker/board/`notes/`/scratch references).
