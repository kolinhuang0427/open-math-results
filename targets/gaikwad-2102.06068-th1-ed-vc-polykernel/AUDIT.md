# Independent Audit Report — `gaikwad-2102.06068-th1-ed-vc-polykernel`

- **Audit date (UTC):** `2026-12-31T11:18Z`
- **Target directory:** `targets/gaikwad-2102.06068-th1-ed-vc-polykernel/`
- **Files audited:** [PROOF.md](PROOF.md), [verify.py](verify.py), [TARGET.md](TARGET.md), and primary source `tools/.arxiv_cache/eprint/2102.06068/main.tex`
- **Blindness attestation:** Strictly blind audit. No file inside `notes/` was listed, opened, or inspected at any point. No target files other than this `AUDIT.md` were created or modified.
- **Verdict:** **`PASS`**

---

## 1. Executive Summary

[PROOF.md](PROOF.md) establishes **Theorem 1**: unless $\mathrm{NP} \subseteq \mathrm{coNP}/\mathrm{poly}$ (collapsing the polynomial hierarchy to its third level), $\mathcal{T}_{h+1}$-Free Edge Deletion parameterized by the vertex cover number $\mathrm{vc}(G)$ admits no polynomial kernel (and no polynomial compression), even restricted to simple bipartite graphs, under both the exact-budget formulation $|E'| = k$ and the at-most formulation $|E'| \le k$.

Every step of the OR-cross-composition from $\mathrm{Clique}$—the polynomial equivalence relation $\mathcal{R}$, power-of-$2$ padding (including $t = 1$), exact bipartite two-hub construction, matching proof of $\mathrm{vc}(G) = 8\ell + n + 20$, forward YES construction, and backward Steps A, B, and C—was independently checked line by line and is **mathematically complete and airtight**. Prior-art inspection through 2026 confirms the question remained open (`NOT RESOLVED_ELSEWHERE`). Machine verification (`verify.py` across 6 seeds plus an independent adversarial `QF_LIA` & AST script) passes cleanly with exit code `0`.

---

## 2. Primary-Source Conformance

Verified directly against `tools/.arxiv_cache/eprint/2102.06068/main.tex` (`arXiv:2102.06068v1`, Ajinkya Gaikwad and Soumen Maity, *Edge Deletion to Restrict the Size of an Epidemic*):

- **Problem definition (`main.tex` lines 158–167):** Input is a graph $G = (V, E)$ and two positive integers $k$ and $h$ (both part of the input); question is whether there exists $E' \subseteq E(G)$ of size $k$ such that every connected component in $G \setminus E'$ has at most $h$ vertices. Matches [PROOF.md](PROOF.md) §1 verbatim.
- **Exact vs. at-most equivalence:** Verified that every constructed output instance (malformed/trivial fallback gadgets $(P_3, 1, 1)$ and $(P_3, 1, 2)$, and nontrivial instances $(G, k, h)$) satisfies $k, h \ge 1$ and $0 < k < |E(G)|$, so $|E'| = k$ and $|E'| \le k$ are strictly equivalent because deleting additional edges can only split components further.
- **Verbatim open question (`main.tex` line 793):** `"does {\sc $\mathcal{T}_{h+1}$-Free Edge Deletion} admit a polynomial kernel in vertex cover?"` Matches [PROOF.md](PROOF.md) line 7 verbatim.
- **Non-blocking editorial citation nits (not mathematical errors):**
  1. [PROOF.md](PROOF.md) lines 5 & 274 (and [verify.py](verify.py) line 5) refer to `\section{Conclusions and Open Problems}` as **"Section 5"**; in `main.tex` it is **Section 6** (line 788), preceded by Sections 1–5 at lines 126, 213, 588, 665, and 756.
  2. [PROOF.md](PROOF.md) line 276 cites `lines 639–750` for the vertex-cover FPT section, which begins at line 665 (`\section{FPT algorithm parameterized by vertex cover number}`).
  3. [TARGET.md](TARGET.md) currently retains `status: screened` (left untouched under read-only audit rules).

---

## 3. Prior-Art Clearance & Literature Verification

### Follow-Up Literature Audit

- **Journal version of primary source:** While `arXiv:2102.06068v1` lists no journal reference on arXiv (accurately noted in [PROOF.md](PROOF.md) line 276), CrossRef confirms it was published as Ajinkya Gaikwad and Soumen Maity, *Further parameterized algorithms for the F-free edge deletion problem*, *Theoretical Computer Science* **933**:125–137 (2022), `doi:10.1016/j.tcs.2022.08.025`.
- **Subsequent follow-ups checked:**
  - Gaikwad and Maity, *Parameterized Complexity of the $\mathcal{T}_{h+1}$-Free Edge Deletion Problem*, *FCT 2023*, LNCS **14292**, pp. 221–233 (`doi:10.1007/978-3-031-43587-4_16`).
  - Bazgan, Nichterlein, and Vazquez Alferez, *Destroying densest subgraphs is hard*, `arXiv:2404.08599v1` / *J. Comput. Syst. Sci.* **151**:103635 (2025), `doi:10.1016/j.jcss.2025.103635`: full LaTeX source (`cleandensest.tex`) extracted via `tools/arxiv_fetch.py` and grepped — studies W[1]-hardness in $k$ / feedback edge set and FPT algorithms in $\mathrm{vc}(G)$, with **no** polynomial kernel or kernelization lower bound in $\mathrm{vc}(G)$.
  - Gaikwad, Maity, and Leeja R, *Hardness and Tractability of $\mathcal{T}_{h+1}$-Free Edge Deletion*, `arXiv:2602.00644v2` / *Theoretical Computer Science* **1090**:116312 (2026): full LaTeX source (`sn-article.tex`) extracted and inspected. Section 1 summarizes all prior parameterized results on $\mathcal{T}_{h+1}$-Free Edge Deletion (citing the $O(hk)$-vertex kernel for $(h,k)$ and FPT in $\mathrm{vc}(G)$ from the 2022/2025 papers), and the conclusions (line 1399) leave polynomial kernels on restricted classes open; **no** polynomial kernel or no-polynomial-kernel result in $\mathrm{vc}(G)$ is proved or cited.
  - Distinct problem checked: Gaikwad (`arXiv:2510.07065v5`, *s-Club Cluster Edge Deletion*) proves no polynomial kernel in $\mathrm{vc}$ for diameter-bounded $s$-clubs ($s \ge 2$), which is a different problem from component-order-bounded $\mathcal{T}_{h+1}$-Free Edge Deletion.
- **Clearance conclusion:** The open question was not resolved in prior literature.

### Live CrossRef DOI Verification (All 3 Citations in `PROOF.md`)

All three DOIs cited in [PROOF.md](PROOF.md) were queried live against `api.crossref.org` and match title, venue, volume/issue, pages, and year verbatim:
- `10.1137/120880240`: Bodlaender, Jansen, and Kratsch, *Kernelization Lower Bounds by Cross-Composition*, *SIAM J. Discrete Math.* **28**(1):277–305 (2014).
- `10.1007/978-1-4684-2001-2_9`: Karp, *Reducibility among Combinatorial Problems* (1972), pp. 85–103.
- `10.1007/s00453-017-0311-7`: Enright and Meeks, *Deleting Edges to Restrict the Size of an Epidemic in Temporal Networks*, *Algorithmica* **80**(6):1857–1889 (2018).

---

## 4. Line-by-Line Mathematical Audit

### Section 2 — Polynomial Equivalence Relation & Padding (lines 37–60)
- **Equivalence relation $\mathcal{R}$:** Partitions $\Sigma^*$ into malformed strings, trivial valid $\mathrm{Clique}$ instances ($r \le 2$ or $r \ge |V(H)|$), and nontrivial valid instances indexed by $(|V(H)|, r)$ with $3 \le r \le |V(H)| - 1$ (forcing $n \ge 4$). Reflexive, symmetric, transitive, and poly-time decidable.
  - *Minor non-blocking precision note (line 46):* Under binary encoding of $r$, a trivial valid instance can have $r > |V(H)|$ and even $r > N$, but all such instances collapse into the single trivial class; every *nontrivial* valid instance satisfies $3 \le r < |V(H)| \le N$, so $\mathcal{R}$ still partitions $\Sigma^{\le N}$ into at most $\binom{N-2}{2} + 2 \le N^2 + 2 = O(N^2)$ classes.
- **Fallback gadgets:** $(P_3, k=1, h=1)$ is a simple bipartite NO-instance and $(P_3, k=1, h=2)$ is a simple bipartite YES-instance, both with $0 < k < |E(P_3)| = 2$ and $\mathrm{vc}(P_3) = 1$. Trivial-class decision criteria for $r_i \in \{1, 2\}$ and $r_i \ge |V(H_i)|$ are consistent at overlaps ($|V| \le 2$).
- **Padding:** $\ell = \max(1, \lceil \log_2 t \rceil)$, $t' = 2^\ell \in [\max(t, 2), \max(2t, 2)]$ handles $t = 1$ ($\ell = 1, t' = 2$) and non-power-of-$2$ $t$ cleanly without changing the $\mathrm{OR}$ truth value.

### Section 3 — Construction & Lemma 1 (lines 63–129)
- **Parameter sanity & exact identities:** Checked directly for all $\ell \ge 1, n \ge 4, 3 \le r \le n - 1$:
  - $D_{\mathrm{small}} = \ell + 3 < 3\ell + 10 = D_{\mathrm{big}}$ so $U_1^{\mathrm{sub}} \subseteq U_1$ is well-defined.
  - $s_S = 2 D_{\mathrm{big}} + 2\ell + n = 8\ell + n + 20$.
  - $E_Y^{\max} \ge 2 \cdot 6 \cdot 7 = 84$, $W_V = 10 E_Y^{\max} + 10(M + s_S) > 10(M + s_S)$ and $> 10 E_Y^{\max}$, $f = (2\ell(n+2) + n) W_V \ge 16 W_V$.
  - $W_{U_1} > 2f > s_S > D_{\mathrm{big}}$ and $W_{U_2} > 2f > s_S > D_{\mathrm{big}}$.
  - Exact identity $N_{\mathrm{fill}} + s_S = (W_{U_1} + W_{U_2} + f) + s_S = 2h - M$ verified algebraically term by term.
  - Simplicity and bipartiteness: all neighborhoods of vertices in $I = I_{U_1} \uplus I_{U_2} \uplus I_F \uplus Y$ are disjoint subsets of $S = U_1 \uplus U_2 \uplus A \uplus V$; because each $G_i$ is simple, $u \neq w$ and $|N_G(y_{i,e})| = D_{\mathrm{small}} + \ell + 2 = 2\ell + 5$ exactly. Padded copies of $G_1$ receive distinct indices $i \in [t']$ and hence distinct selector subsets $T_i$ and distinct vertices $y_{i,e} \in Y$.
  - Budget bounds: $|E(G)| = D_{\mathrm{big}} N_{\mathrm{fill}} + (D_{\mathrm{big}} + 1) f + E_Y$ and $k = D_{\mathrm{big}} f + E_Y - M(D_{\mathrm{small}} + \ell + 2)$ satisfy $0 < k < |E(G)|$.
- **Lemma 1 (size, runtime, exact $\mathrm{vc}$):** $|V(G)| = O(t' n^3 \log^2 t')$, $|E(G)| \le |V(G)| s_S = O(t' n^4 \log^3 t')$ (using $n + \log t' \le 2 n \log t'$ for $n \ge 4, \ell \ge 1$), constructible in $\mathrm{poly}(\sum_i |x_i|)$. Matching $U_1 \to I_{U_1}$, $U_2 \to I_{U_2}$, each $a \in A \to I_a$, each $v \in V \to I_v$ uses pairwise disjoint right-side sets of sizes $> D_{\mathrm{big}}$ (resp. $\ge 1$), proving $\mathrm{vc}(G) = |S| = 8\ell + n + 20 = O(n + \log t)$, satisfying the BJK (2014) parameter bound $\mathrm{poly}(\max_i |x_i| + \log t)$.

### Section 4 — Lemma 2 Forward & Backward Directions (lines 133–242)
- **Forward ($\Rightarrow$):** Partition $(C_1, C_2, \{\{y\} : y \in Y \setminus Y^*\})$ partitions $V(G)$ with $|C_1| = h$, $|C_2| = h$, $|\{y\}| = 1 \le h$. Counting kept edges over $I$ yields $|E(G) \setminus E'| = K^*$ exactly, so $|E'| = k$. Complete.
- **Backward ($\Leftarrow$):**
  - *Bilinear kept-edge decomposition (lines 163–179):* Bipartiteness on $(S, I)$ guarantees every kept edge is incident to a unique vertex of $I$. Summing $|N_G(z) \cap C_j|$ over $I_{U_1}, I_{U_2}, I_F, Y$ yields $K_{\mathrm{kept}} \le B + G_{\mathrm{match}} + E_Y^{\mathrm{kept}}$ with $G_{\mathrm{match}} \le f$. Exact.
  - *Step A (lines 180–204):* Claim A.1 ($j_1 \neq j_2$, which also rules out $q = 1$) uses $p_{j_1} + q_{j_1} \le |C_{j_1}| + |I_F| \le 5f$, giving $K^* - K_{\mathrm{kept}} \ge D_{\mathrm{big}}(3f - M - s_S) - E_Y^{\max} > 610 W_V > 0$. Relabeling $j_1=1, j_2=2$, equation (1) $L_{\mathrm{out}} := N_{\mathrm{fill}} - (p_1 + q_2) = m_1^{(2)} + m_2^{(1)} + |I_{\mathrm{fill}} \setminus (C_1 \cup C_2)| \ge 0$ holds as an exact identity because $C_1 \cap C_2 = \emptyset$. The consequent bounds $L_{\mathrm{out}} < \frac{1}{100} W_V$, $p_1, q_2 > 3.9 f$, $p_2, q_1 < 1.01 f$, and $p_j, q_j < 0.01 f$ ($j \ge 3$) give gaps $> 2f$, forcing $U_1 \subseteq C_1$ and $U_2 \subseteq C_2$ in Claim A.2 because any single displaced hub vertex costs $> 2f > f + E_Y^{\max}$. Exact.
  - *Step B (lines 206–229):* Equations (2)–(3) give $L_{\mathrm{out}} + L_{\mathrm{mis}} < E_Y^{\max} < \frac{1}{10} W_V$. Claim B.1 cleanly rules out any $x \in A \cup V$ in $C_j$ ($j \ge 3$) because every $z \in I_x$ contributes $+1$ to either $L_{\mathrm{out}}$ or $L_{\mathrm{mis}}$, yielding $L_{\mathrm{out}} + L_{\mathrm{mis}} \ge W_x \ge W_V$, contradiction. Claim B.2 uses $m_1^{(1)} \ge W_{U_1} - L_{\mathrm{out}}$, $m_1^{(F)} \ge c_A W_A + c_V W_V - L_{\mathrm{mis}}$ (and symmetric $C_2$ bounds) against $|C_1|, |C_2| \le h$ to derive (4) and (5). Both $c_A \ge \ell + 1$ (LHS of (4) $\ge 3 W_V - s_S > 2.9 W_V > \frac{1}{5} W_V$) and $c_A \le \ell - 1$ (LHS of (5) $\ge 5 W_V - s_S > 4.9 W_V > \frac{1}{10} W_V$) fail cleanly for all $n \ge 4, 3 \le r \le n - 1$, locking $c_A = \ell$ and then $c_V = r$. Exact.
  - *Step C (lines 231–242):* Equation (6) $y_1 + y_2 \le M + |I_{\mathrm{fill}} \setminus (C_1 \cup C_2)| \le M + L_{\mathrm{out}}$ follows directly from $S \subseteq C_1 \cup C_2$ and $s_S + N_{\mathrm{fill}} = 2h - M$. Partitioning $Y$ into $Y \setminus (C_1 \cup C_2)$ ($0$ kept edges), $C_2 \cap Y$ ($\le \ell + 2$ kept edges since $U_1^{\mathrm{sub}} \subseteq C_1$), and $C_1 \cap Y = Y_1^{\mathrm{full}} \uplus Y_1^{\mathrm{part}}$ gives $(\ell + 5) L_{\mathrm{out}} + L_{\mathrm{mis}} + y_1^{\mathrm{part}} + (\ell + 3) y_2 \le 0$, forcing $L_{\mathrm{out}} = L_{\mathrm{mis}} = y_1^{\mathrm{part}} = y_2 = 0$ and $y_1^{\mathrm{full}} = y_1 = M$. Since $|C_1 \cap A| = \ell = |T_{i_s}|$ and $T_1, \dots, T_{t'}$ are pairwise distinct, all $M = \binom{r}{2}$ vertices $y_{i_s, e_s} \in C_1 \cap Y$ share a single index $i^* \in [t']$ and witness $\binom{r}{2}$ distinct edges of $G_{i^*}$ inside the $r$-vertex set $K = C_1 \cap V$, yielding an $r$-clique in $G_{i^*}$. Completely airtight.

### Section 5 — Theorem 1 (lines 246–251)
Correctly applies the Cross-Composition Theorem of Bodlaender, Jansen, and Kratsch (2014) from NP-complete $\mathrm{Clique}$ (Karp 1972) to conclude no polynomial compression (hence no polynomial kernel) unless $\mathrm{NP} \subseteq \mathrm{coNP}/\mathrm{poly}$ and $\mathrm{PH}$ collapses to its third level.

---

## 5. Verification & Hygiene Receipts

1. **Target verifier (`verify.py`) across 6 runs (unseeded + `PYTHONHASHSEED=1..5`):**
   - Command: `.venv/bin/python -B -W error -u targets/gaikwad-2102.06068-th1-ed-vc-polykernel/verify.py`
   - Raw output (identical across all 6 runs, `RC=0` on all 6):
     `PASS: Two-hub OR-cross-composition for T_{h+1}-Free Edge Deletion in vc(G) verified (728 exact parameter triples, literal 152,326-vertex graph + matching vc==32 + BFS |E'|==k check, 11 adversarial YES/NO Z3 QF_LIA suites incl. Turan C_2-leakage traps + 2 exact 4-component arbitrary-hub-split QF_LIA checks; zero-float, AST-clean).`
2. **Independent adversarial audit script (executed out-of-repo, `RC=0`):**
   - Independent AST scan of [verify.py](verify.py): `0` float literals, `0` true-division `/` operators, `0` `float`/`Decimal`/`Fraction` names.
   - `t = 1` YES (`K_4 - e`, $n=4, r=3$) and `t = 1` NO (`C_4`, $n=4, r=3$) plus `(T(5,3), T(5,3))` ($n=5, r=4$) solved in an independent **`Q = 6`-component** Z3 `QF_LIA` model allowing arbitrary scattering/isolation of $A, V, I_{\mathrm{fill}}, Y$: exact `K*` `SAT`/`UNSAT` equivalence and exact `K*+1` `UNSAT` / `K*-1` `SAT` tightness confirmed.
   - Independent **`Q = 5`-component** bit-linearized hub-split Z3 `QF_LIA` model using the purely relaxed capacity $m_1 + m_2 + m_F \le h$ (ignoring hub sizes in capacity, matching Step A's proof directly): `UNSAT` on both `(C_4)` and `(T(5,3), T(5,3))`.
   - Large-parameter exact integer check up to $\ell = 20, n = 50$ across $r \in \{3, \lfloor n/2 \rfloor, n-1\}$ and $E_Y \in \{0, E_Y^{\max}\}$: all inequalities and $0 < k < |E(G)|$ verified.
3. **Hygiene checks:**
   - `PROOF.md` and `verify.py`: `0` absolute local-file URI links and `0` internal workflow/agent tags (`HYGIENE_RC=1`).
   - `TARGET.md`: `0` absolute local-file URI links (`TARGET_FILEURL_RC=1`).

---

## 6. Final Verdict

**`PASS`** — The proof of Theorem 1 in [PROOF.md](PROOF.md) is complete, self-contained, and rigorously verified against both the primary source (`arXiv:2102.06068v1`) and follow-up literature through 2026, with zero mathematical blockers and deterministic exact machine verification (`verify.py` exit code `0` across all 6 seeds). Only minor editorial nits (Section 5 vs. Section 6 numbering in `main.tex` references and `TARGET.md` status update) remain for final curation.
