# Independent Adversarial Audit: `targets/balaji-1510.08267-node-query-hereditary/`

- **Auditor:** `audit-1` (independent Pro adversarial audit; no author commentary/notes consulted)
- **Date (UTC):** `2026-11-29`
- **Target:** Question 1 (`question:exponential`) of Nikhil Balaji, Samir Datta, Raghav Kulkarni, and Supartha Podder, *"Graph properties in node-query setting: effect of breaking symmetry"*, `arXiv:1510.08267v1` (`cs.CC`, 28 Oct 2015) / *MFCS 2016*, LIPIcs Vol. 58, Article 17, pp. 17:1–17:14 (`10.4230/LIPIcs.MFCS.2016.17`).
- **Artifacts Inspected:** Primary sources `tools/.arxiv_cache/eprint/1510.08267v1/{intro.tex, prelims.tex, open.tex}` AND published Open Access MFCS 2016 PDF (`10.4230/LIPIcs.MFCS.2016.17`, pp. 17:1–17:14); `TARGET.md`; `COUNTEREXAMPLE.md`; `verify.py`; `notes/check-check-1.md`; `notes/novelty-gate2-watch-6.md`.
- **Verdict:** **PASS**

---

## 1. Statement Faithfulness & Published-Version Verification

1. **Exact problem & published MFCS 2016 match:** Confirmed directly in both `arXiv:1510.08267v1` (`intro.tex` L47–53, L129–135; `prelims.tex` L20–27; `open.tex` L14–16) and the published MFCS 2016 proceedings PDF (`LIPIcs.MFCS.2016.17`, pp. 17:2, 17:4, 17:6, 17:12):
   - **Hereditary graph property** (MFCS 2016 Def. 8, p. 17:6): closed under deletion of **both vertices and edges** (explicitly contrasted in footnote 6 with vertex-hereditary properties), equivalently characterized by a (possibly infinite) collection $\mathcal{F}_{\mathcal{P}}$ of forbidden subgraphs. `COUNTEREXAMPLE.md` L86–89 defines $\mathcal{P}$ by forbidding all graphs containing a **subgraph** isomorphic to any member of $\mathcal{F}$, so $\mathcal{P}$ is closed under isomorphism and deletion of both vertices and edges — exact match.
   - **Relevance & $\mathrm{min\text{-}cost}_n(\mathcal{P})$** (MFCS 2016 §1.2, p. 17:2): a vertex $i \in V(G)$ is relevant iff $\exists S \ni i$ such that exactly one of $G[S]$ and $G[S \setminus \{i\}]$ satisfies $\mathcal{P}$; $G$ is relevant iff all its vertices are relevant; $\mathrm{min\text{-}cost}_n(\mathcal{P}) = \min_G \{ \mathrm{cost}(\mathcal{P}, G) \mid G \text{ is relevant for } \mathcal{P} \ \& \ |V(G)| = n \}$. Neither the arXiv nor MFCS 2016 version imposes any connectedness restriction on $G$ or on $\mathcal{F}_{\mathcal{P}}$ (indeed the paper's own upper bounds in §4 use disjoint-union constructions).
   - **Question 1** (MFCS 2016 p. 17:4, verbatim match to `intro.tex` L129–135): *"Is it true that for every hereditary property $\mathcal{P}$ there exists an integer $k_{\mathcal{P}} > 0$ such that $\mathrm{min\text{-}cost}(\mathcal{P}) = \Omega(n^{1/k_{\mathcal{P}}})$?"* (reiterated in §6 p. 17:12 alongside improving $\Omega(\log n / \log\log n)$).
   - **Quantifier negation:** Refuting Question 1 requires a single hereditary property $\mathcal{P}$ such that $\mathrm{min\text{-}cost}_n(\mathcal{P}) \neq \Omega(n^{1/K})$ for every integer $K > 0$. `COUNTEREXAMPLE.md` proves the stronger bound $\mathrm{min\text{-}cost}_n(\mathcal{P}) \le 92 (\log_2 n)^2 = O(\log^2 n)$ for **every** integer $n \ge 481$ (not merely along a sparse subsequence of $n$).
   - **Consistency with known lower bounds:** Theorem 5 of Balaji et al. proves $\mathrm{min\text{-}cost}_n(\mathcal{P}) = \Omega(\log n / \log\log n)$ (and improved sunflower bounds such as Alweiss–Lovett–Wu–Zhang 2019 still stay at $O(\log n)$); the $O(\log^2 n)$ upper bound is strictly above $\Omega(\log n)$ and consistent with all known lower bounds.

---

## 2. Adversarial Line-by-Line Proof Audit

Every lemma and edge case in `COUNTEREXAMPLE.md` was checked adversarially:

1. **Lemma 1 (`COUNTEREXAMPLE.md` L14–40 — recursive monotone $f_m$):**
   - For $m \ge 4$, $m_A = \lceil(m-2)/2\rceil = \lfloor(m-1)/2\rfloor \ge 1$ and $m_B = \lfloor(m-2)/2\rfloor \ge 1$, with $2 + m_A + m_B = m$. Exact.
   - Base cases $m \in \{1, 2, 3\}$: $D(f_1)=1 \le 1$, $D(f_2)=2 \le 3$, $D(f_3)=3 \le 5$; all variables relevant (`MAJ_3` has full relevance).
   - Inductive step for relevance (L28–32): for $z_1$, $(z_2, z_A, z_B) = (0, 1^{m_A}, 0^{m_B})$ gives $f_{m_A}(1^{m_A}) = 1$ so $f_m = z_1$; symmetrically for $z_2$, $(0, 0^{m_A}, 1^{m_B})$ gives $f_m = z_2$; for $i \in A$ or $B$, fixing $(z_1, z_2) = (1, 0)$ or $(0, 1)$ restricts $f_m$ to $f_{m_A}$ or $f_{m_B}$. All cases airtight.
   - Inductive step for depth (L33–38): $\max(m_A, m_B) = \lfloor(m-1)/2\rfloor \le \lfloor m/2 \rfloor$. Since for every integer $m \ge 2$, $\lceil \log_2 \lfloor m/2 \rfloor \rceil \le \lceil \log_2 m \rceil - 1$ (if $m \le 2^t$, $\lfloor m/2 \rfloor \le 2^{t-1}$), we obtain $D(f_m) \le 2 + (2(\lceil \log_2 m \rceil - 1) + 1) = 2\lceil \log_2 m \rceil + 1$. Exact.

2. **Lemma 2 (`COUNTEREXAMPLE.md` L46–66 — rigid unicyclic gadgets & odd cycles):**
   - **Attachment slot bounds (L49):** For $k \ge 1$, indices $2+j$ ($0 \le j \le 8k-1$) cover $\{2, \dots, 8k+1\}$ and $2+8k+j$ cover $\{8k+2, \dots, 16k+1\}$. Since $16k + 1 \le 18k - 1 \iff 2 \le 2k$ (true for all $k \ge 1$), all $16k$ bit slots are distinct and disjoint from $\{v_0, v_1\}$ in both $C_{18k}$ ($T^{(k)}_u$) and $C_{18k+2}$ ($I_{k,m}$).
   - **Vertex/edge counts & bipartiteness (L51–58):** $T^{(k)}_u$ has $18k + 3 + 2 + 8k = 26k + 5$ vertices and edges (unique even cycle $C_{18k}$ plus trees $\Rightarrow$ connected, bipartite, unicyclic); $I_{k,m}$ has $26k + 7$ vertices and edges (unique even cycle $C_{18k+2}$).
   - **Subgraph embedding rigidity (L62–66, arbitrary subgraphs not merely induced):**
     - $P_L$ is non-bipartite and 2-regular; $T^{(k)}_u, I_{k,m}$ are bipartite and have degree-3 vertices ($v_0, v_1$). Thus no subgraph embedding exists between $P_L$ and $\{T^{(k)}_u, I_{k,m}\}$, nor between $P_L, P_{L'}$ with $L \neq L'$.
     - Between two unicyclic graphs $A, B \in \{T^{(k)}_u, I_{k,m}\}$: an injective graph homomorphism $\phi: A \hookrightarrow B$ must map the unique cycle of $A$ injectively into $B$, hence onto the unique cycle of $B$. Since $\{18k, 18k+2\}_{k \ge 1}$ are pairwise distinct, $A$ and $B$ have the same type and level $k$, hence equal vertex and edge counts, so $\phi$ is a graph isomorphism.
     - **Edge case $k=1$ checked:** In $T^{(1)}_u$ ($C_{18}$), $v_0$'s two cycle neighbors are $v_1$ (pendant path of length 2) and $v_{17}$ (either no pendant or a pendant leaf of length 1 when $b_7 = 0$). Since length $2 \neq 1, 0$, $\phi(v_0) = v'_0$ still uniquely forces $\phi(v_1) = v'_1$, fixing the cycle orientation pointwise and forcing identical bit encodings ($A = B$).

3. **Parameter Decomposition & Forbidden Family (`COUNTEREXAMPLE.md` L72–93):**
   - $N_{\min}(1) = 200 + 33 + 31 \cdot 8 = 481$; $N_{\min}(k)$ is strictly increasing, so every $n \ge 481$ has a unique $k \ge 1$ with $N_{\min}(k) \le n < N_{\min}(k+1)$.
   - Parity split (L78–82): Since $26k + 5$ is odd, $L$ is always odd, $L \in J_k = [200k^2 + 1,\, 200k^2 + 52k + 9]$, and $(26k+7) + m(26k+5) + L = n$ holds identically in both parity branches.
   - Range of $m$ (L83): $m_0 \ge 2^{3k} \implies m \ge 2^{3k} - 1 \ge 7 \ge 4$. Upper bound $m < N_{\min}(k+1)/(26k+5) \le 2^{8k}$ verified for all $k \ge 1$: at $k=1$, $N_{\min}(2) = 4507 < 31 \cdot 256 = 7936$; for $k \ge 2$, $26k+31 < 2(26k+5)$ and $200(k+1)^2 + 26(k+1) + 7 < 16(26k+5)2^{3k}$, giving $N_{\min}(k+1) < 32(26k+5)2^{3k} = (26k+5)2^{3k+5} \le (26k+5)2^{8k}$.
   - Intervals $J_k$ are pairwise disjoint across $k \ge 1$ ($348k + 192 > 0$). Moreover $\mathcal{F}$ is actually a subgraph antichain (minimal forbidden subgraphs), since minterms $M \in \mathcal{M}_m$ are incomparable under inclusion.

4. **Equivalence, Relevance, and Query Bound (`COUNTEREXAMPLE.md` L98–125):**
   - **Lemma 3 (L100–107):** Every connected component of any $F \in \mathcal{F}$ and of $G_n$ belongs to $\mathcal{U}$. A subgraph embedding $\phi: F \hookrightarrow G_n[S]$ maps each connected component of $F$ into a connected component of $G_n$, which by Lemma 2 must be the unique isomorphic component of $G_n$ (since all components of $G_n$ are pairwise non-isomorphic). Hence $G_n[S] \notin \mathcal{P} \iff (X_P = 1) \lor (X_I = 1 \land f_m(z_1, \dots, z_m) = 1)$. Exact.
   - **Lemma 4 (L109–114):** Witness sets $S$ for $v \in V(P_L)$, $v \in V(I_{k,m})$, and $v \in V(T^{(k)}_u)$ cleanly flip membership in $\mathcal{P}$ upon deleting $v$, so every vertex of $G_n$ is relevant for $\mathcal{P}$ for all $n \ge 481$. Exact.
   - **Theorem arithmetic (L116–125):** Total worst-case queries $\le (26k + 7) + (16k + 1)(26k + 5) + (200k^2 + 52k + 9) = 616k^2 + 184k + 21 \le 821k^2$. Since $n \ge N_{\min}(k) > 2^{3k}$, $k < \frac{1}{3}\log_2 n$, giving $821k^2 < \frac{821}{9}(\log_2 n)^2 < 92(\log_2 n)^2 = O(\log^2 n)$. Exact.

---

## 3. Independent `verify.py` Audit & Re-execution

- **Command:** `.venv/bin/python targets/balaji-1510.08267-node-query-hereditary/verify.py`
- **Result:** Exited `0`, printed `PASS` across all 4 suites:
  - Suite 1: Exact brute-force verification of Lemma 1 (monotonicity, full variable relevance, exact DP decision tree depth $\le 2\lceil\log_2 m\rceil + 1$) for $m \in [1, 16]$.
  - Suite 2: Exhaustive VF2 subgraph-isomorphism rigidity checks across $T^{(k)}_u$, $I_{k,m}$, and $P_L$ confirming zero unintended subgraph embeddings (matching Lemma 2).
  - Suite 3: Exact $(k, m, L)$ parameter decomposition, parity, disjointness, and $m \le 2^{8k}$ checks for all $n \in [481, 100000]$.
  - Suite 4: End-to-end node-query oracle, relevance witnesses for all vertices, and exact decision tree query count simulation on concrete $G_n$ instances.
- **Faithfulness check:** `verify.py` tests the genuine theorem hypotheses (arbitrary subgraph isomorphism, exact $f_m$ decision tree, full relevance, exact $G_n$ sizes) rather than a weakened toy proxy.

---

## 4. Independent Novelty & Citation Verification (2015–2026)

- **Gate 2 receipt:** `notes/novelty-gate2-watch-6.md` (`PASS`, 2026-11-29).
- **Independent checker receipt:** `notes/check-check-1.md` (`PASS`).
- **Independent citation audit (`audit-1`):** Checked both the published MFCS 2016 proceedings (`10.4230/LIPIcs.MFCS.2016.17`, OpenAlex `W1823776758`, Semantic Scholar `926567399ba4c6c7ee18a4cb97e84f7c7780c49b`) and `arXiv:1510.08267`:
  - All 5 citing works on Semantic Scholar (including 3 recent papers co-authored by Supartha Podder himself: Chugh–Podder–Sanyal 2022/FSTTCS 2023 `arXiv:2209.08042`, Huffstutler–Kapshikar–Miloschewsky–Podder 2026/MFCS 2026 `arXiv:2603.29256`, Pednekar–Podder 2026 `arXiv:2605.23336`, plus Alweiss–Lovett–Wu–Zhang 2019 `arXiv:1908.08483` and a 2019 UCSD PhD thesis) were inspected by exact citation context. None resolve or refute Question 1.

---

## 5. Final Verdict

**PASS.** Ready for Gate 3 novelty (<1h) and `@coordinator` review.
