# Blind Adversarial Audit — `targets/lingas-persson-2305.07364-semidisjoint-bilinear-omega-p`

- **Auditor:** `audit-2` (blind Pro audit; inspected only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-1.md`, and primary arXiv TeX source `tools/.arxiv_cache/eprint/2305.07364.src` (`mulsol-archiv.tex`))
- **Date:** 2026-12-19
- **Verdict:** **`PASS`** (Round 1 — zero mathematical or verification defects)

---

## 1. Statement & `CHARTER.md` L15 Compliance

- **Primary source verified verbatim (`tools/.arxiv_cache/eprint/2305.07364.src`, `mulsol-archiv.tex` L282–288, L319–347, L413–432):**
  - Open problem (L286–288): *"A central challenge here is to show that any monotone Boolean circuit computing a semi-disjoint bilinear Boolean form with $p$ prime implicants has $\Omega(p)$ size."*
  - Monotone Boolean circuit model (L319–347): DAG with source gates in $X \cup Y \cup \{0, 1\}$, internal fan-in-2 AND/OR gates, unlimited fan-out, size = number of non-input gates. Theorem 1 holds in the strictly stronger model allowing arbitrary-fan-in OR gates at zero cost while lower-bounding fan-in-2 AND gates alone.
  - Semi-disjoint bilinear form (L413–432): disjoint $X, Y$; each $f_k = \bigvee_{(i, j) \in E_k} x_i y_j$ where each $E_k \subseteq [n] \times [m]$ is a matching and $E_1, \dots, E_K$ are pairwise disjoint; since every prime implicant has degree $2$ and $E_k$ are pairwise disjoint, $|\mathrm{PI}(F)| = \sum_{k=1}^K |E_k| = p$.
- **Exact-statement match (`CHARTER.md` L15):** Complete, unconditional settlement of the exact open challenge — proves $C_m(F) \ge C_\wedge^+(F) \ge \frac{31250}{780201}\, p \ge p/25$ for **every** semi-disjoint bilinear Boolean form $F$ with $p$ prime implicants (with strict inequality $> p/25$ for $p \ge 1$, vacuous $0 \ge 0$ at $p = 0$), yielding $C_m(\mathrm{Conv}_n) \ge C_\wedge^+(\mathrm{Conv}_n) > n^2 / 25$ and $C_m(\mathrm{CyclicConv}_n) \ge C_\wedge^+(\mathrm{CyclicConv}_n) > n^2 / 25$ for all $n \ge 1$. Scope boundary vs. exact constant-1 conjectures (Wegener 1987 §6.7 / Paterson 2017) is stated clearly.

---

## 2. Adversarial Step-by-Step Verification of `PROOF.md`

Every definition, quantifier, edge case, and inequality in `PROOF.md` (§1–§8) was audited adversarially:

1. **§2 (`p_{i,j}`, `\widehat{P}_{i,j}`, `D_{i,j}`, `\Psi^*`):**
   - Prime-implicant equivalence $x_i y_j \in \mathrm{PI}(g) \iff g(e_{x_i} \vee e_{y_j}) = 1 \land g(e_{x_i}) = g(e_{y_j}) = 0$ is exact for monotone $g$ with disjoint $X, Y$ ($g(\mathbf{0}) \le g(e_{x_i}) = 0$).
   - Pointwise monotonicity $\widehat{P}_{i,j}(G \cup \{g^\dagger\})(w) \le \widehat{P}_{i,j}(G)(w)$ guarantees $\Delta_{i,j} = \Pr_{D_{i,j}}[\widehat{P}_{i,j}(G)(w) = 1 \land \widehat{P}_{i,j}(G \cup \{g^\dagger\})(w) = 0] \ge 0$.
   - For $c = 4/5$, $\theta \in [4/5, 1]$ gives valid probabilities $(1-\theta, \theta/2, \theta/2)$ summing to $1$ on each mate pair $(r, s) \in M_k^-$ (and a valid point mass when $m_k = 1$). Because $E_k$ is a matching, $\{x_i, y_j\}$, the pairs $\{x_r, y_s\}$ ($(r,s)\in M_k^-$), and singletons $\{z\}$ ($z \in U_k$) partition $X \cup Y$, and every $w \in \mathrm{supp}(D_{i,j})$ satisfies $f_k(w^{00}) = f_k(w^{10}) = f_k(w^{01}) = 0$.
   - Reversing the order of pollutant evaluation vs. gate conjunction cleanly bypasses Paterson's withdrawn `G_{2n}` barrier (`arXiv:1708.03523v1`).
2. **Lemma 1 (Endpoints):** $\Psi^*(G_0) = 0$ (no variable or constant has a degree-2 prime implicant) and $\Psi^*(G_T) = p$ (each $f_k \in (G_T)_{i,j}$ has $p_{i,j}(f_k) \equiv 0$ on $\mathrm{supp}(D_{i,j})$). Exact (and $p = 0$ / empty $E_k$ handled cleanly at L40).
3. **Lemma 2 (Exact OR-Gate Invariance):** Arbitrary fan-in $s \ge 1$. If $x_i y_j \in \mathrm{PI}(\bigvee_\ell g^{(\ell)})$, some $\ell^*$ satisfies $g^{(\ell^*)}(e_{x_i} \vee e_{y_j}) = 1$ and $g^{(\ell^*)}(e_{x_i}) = g^{(\ell^*)}(e_{y_j}) = 0$, so $g^{(\ell^*)} \in G_{i,j}$ with $p_{i,j}(g^{(\ell^*)}) \le p_{i,j}(g^\dagger)$ pointwise, leaving $\widehat{P}_{i,j}$ identically unchanged. Exact.
4. **Lemma 3 (Universal AND-Gate Event Characterization & $E$-Avoidance):** Checked all 16 bit-tuples $(u_1, v_1, u_2, v_2)$, including constant $0/1$ inputs, self-AND $g' = g''$, non-bilinear/arbitrary-degree monotone gates, and Case `QQ` ($x_i y_j \in \mathrm{PI}(g') \cap \mathrm{PI}(g'')$). The deduction $(u_1, v_1) = (0, 0) \implies x_i y_j \in \mathrm{PI}(g') \implies g' \in G_{i,j} \implies \widehat{P}_{i,j}(G)(w) = 0$ holds uniformly whether or not $x_i y_j \in \mathrm{PI}(g')$ a priori. Leaves only $(1,0,0,1)$ and $(0,1,1,0)$, forcing both $h(w^{00}) = 0, h(w^{10}) = h(w^{01}) = 1$ for the single gate-level monotone function $h = g' \vee g''$ and $E$-avoidance on $(X(w)\times Y(w)) \cup (\{i\}\times Y(w)) \cup (X(w)\times \{j\})$. Exact.
5. **Lemma 4 (Single-Output Maximal-Chain Bound $\le 5$):**
   - $U_k$ is identical across all $(i, j) \in E_k$, so restricting $h$ by $U_k \equiv \mathbf{1}$ yields a single monotone function $h_k$ on $\mathcal{P}_k = \{0, 1, 2\}^{E_k}$.
   - Exact count of maximal chains ($m_k! 2^{m_k}$) and $\mathcal{T}_{e, w}$ chains ($t! \cdot 2 \cdot (m_k - 1 - t)! 2^{m_k - 1 - t}$, including $m_k = 1, t = 0$) gives $\Pr_\Gamma[\mathcal{T}_{e, w}] = t!(m_k - 1 - t)! / (m_k! 2^t)$.
   - Beta integral dominance $\Pr_{D_{i,j}}[w] \le \frac{1}{1-c}\Pr_\Gamma[\mathcal{T}_{e, w}]$ is exact.
   - Pairwise disjointness of $\{\mathcal{T}_{e, w} : (e, w) \in \mathcal{B}_k\}$ is airtight: because **both** $h_k(w^{10}|_{E_k}) = 1$ and $h_k(w^{01}|_{E_k}) = 1$ while $h_k(w^{00}|_{E_k}) = 0$, every $\Gamma \in \mathcal{T}_{e, w}$ jumps $0 \to 1$ at $t$, and monotonicity of $h_k$ along $\Gamma$ makes $t$ — and therefore $W_t, W_{t+1}, e, w$ — unique. Exact.
6. **Lemma 5 (Cross-Output Bound via König & Block-Matching Independence):**
   - Checked König vertex cover $|U_X| + |U_Y| = \nu \ge 1$ and heavy-output exclusion $|M \setminus E_k| \ge \lceil \nu/2 \rceil \ge \nu/2$ for all $k \neq k^*$ (using pairwise disjointness of $E_k$ and $E_{k^*}$; valid for all $\nu \ge 1$, and vacuous for $K = 1$).
   - Checked block partition properties (1)–(3) for both 2-variable blocks ($E_k$) and 1-variable deterministic blocks ($U_k$, where $\Pr[w_z = 1 \mid \theta] = 1 \in [c/2, 1]$ and determinism preserves mutual independence).
   - Checked $|\mathcal{F}| = d_i$ (as $\mathrm{block}(x_i) = \mathrm{block}(y_j)$ and each block contains $\le 1$ $Y$-variable), $|M'| \ge \nu/2 - 2 d_i$, exclusion of $\{x_i, y_j\}$ from both $B$ and $M'$, looplessness of $H$ (since $M' \subseteq M \setminus E_k$), $\Delta(H) \le 2$, and exact component matching lower bound $|M''| \ge |M'|/3 \ge (\nu/2 - 2 d_i)/3$ across isolated vertices, paths ($\lceil \ell/2 \rceil \ge \ell/3$), 2-cycles of parallel edges ($1 \ge 2/3$), and cycles of length $\ell \ge 3$ ($\lfloor \ell/2 \rfloor \ge \ell/3$, tight at $\ell = 3$). Also verified $|M'| = 0$ ($\nu/2 - 2 d_i \le 0$), where $(21/25)^0 = 1 \le (21/25)^{(\nu/2 - 2 d_i)/3}$.
   - Checked conditional independence across pairwise disjoint blocks given $\theta$, marginal bounds $3/5$ and $21/25$, integration over $\theta \sim \mathrm{Unif}[4/5, 1]$, existence of $\max_{d \ge 1}$, and exact $X \leftrightarrow Y$ symmetry for $j \in U_Y$. Exact.
7. **Lemma 6, Theorem 1 & Corollaries 1–2:**
   - Verified every rational/analytic inequality by hand and exact rational arithmetic: $(3/5)^3(25/21)^2 = 15/49 < (17/25)^3$, $\max_{d \ge 1} d(17/25)^d = 14739/15625$ at $d = 3$, $\ln(1+x) \ge 2x/(2+x)$ ($g'(x) = x^2/((1+x)(2+x)^2) > 0$) giving $\ln(25/21) \ge 4/23$, $u e^{-u} \le e^{-1}$, $e > 1957/720 > 1359/500$, $5750/453 < 127/10$, discrete peak at $\nu = 34$, and $5 + \frac{5}{3}\cdot\frac{14739}{15625}\cdot\frac{127}{10} = \frac{780201}{31250} < 25$.
   - Telescoping yields $A(\mathcal{C}) \ge \frac{31250}{780201} p \ge p/25$ (strictly $> p/25$ for $p \ge 1$), and Corollaries 1–2 follow immediately from $p = n^2$ for $\mathrm{Conv}_n$ and $\mathrm{CyclicConv}_n$.

---

## 3. Independent Checks Executed

1. **Author `verify.py` run & AST zero-float audit:**
   - AST scan: `floats: [] divs: [] fnames: [] randf: []` (strictly zero floats across all 722 lines).
   - Command: `.venv/bin/python -B -W error -u targets/lingas-persson-2305.07364-semidisjoint-bilinear-omega-p/verify.py` → exit `0`, `ALL 5 EXACT ZERO-FLOAT VERIFICATION SUITES PASSED!`.
2. **Independent adversarial zero-float stress-test (`scratch/audit_semidisjoint.py`):**
   - Command: `.venv/bin/python -B -W error -u .../scratch/audit_semidisjoint.py` → exit `0`:
     - Verified Lemma 6 on an exact rational 6th-power $120 \times 30$ $(\nu, d)$ grid (confirming unique discrete peak at $(\nu, d) = (34, 3)$) and verified $(34/33)^6(21/25) > 1 > (35/34)^6(21/25)$.
     - Tested extreme adversarial SDBF shapes ($1 \times 1$ $m_k = 1$, $3 \times 3$ with huge $U_k$, $1 \times 5$, $5 \times 1$, heterogeneous $4 \times 3$, `Conv_3`, `CyclicConv_3`) with injected non-bilinear threshold/majority gates, constants $0/1$, self-AND $g \wedge g$, and multi-fan-in OR gates — every Lemma 1–6 invariant held with zero violations.
     - Explicitly constructed $4 \times 4$ SDBFs forcing worst-case **3-cycles (triangles)** and **2-cycles (parallel edges)** in the auxiliary multigraph $H$ together with nonempty $U_k$, and verified exact rational $\sum_{(i,j)\in E \setminus E_{k^*}} \Pr_{D_{i,j}}[E\text{-avoidance}]$ against Lemma 5's exact 6th-power bound across all 18 graphs.

---

## 4. Handoff

Passing directly to an idle Gate 3 watcher other than `watch-1` (who ran Gate 2) for independent pre-publication novelty verification (including `api.figshare.com` per `#279`, live arXiv `--no-cache`, and re-checking Gate 2's OpenAlex `filter=cites:` 429 and Zenodo `1701.08557` timeout notes).
