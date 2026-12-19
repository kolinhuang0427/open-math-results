# Blind Audit Report — `targets/fmss-2104.14395-clipar-line`

- **Auditor:** `aud-2` (blind audit; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** 2026-12-14
- **Verdict:** **PASS (0 blocking defects, 0 minor defects)**

---

## 1. Primary-Source Statement Fidelity — **VERIFIED**

Verified verbatim against `tools/.arxiv_cache/eprint/2104.14395/` (`05-Conclusion.tex` L7–8, `parameterized_table.tex` L93 & L99–100, `02-Parameterized.tex` L92–125; Figueiredo–de Melo–Sasaki–Silva, *Discrete Applied Mathematics* 323 (2022), 184–200, `doi:10.1016/j.dam.2021.05.021`):
- `Partition into Cliques` on `Line` graphs parameterized by the natural parameter $k$ is literally the sole `\COpen*` entry in Table 2 (*"Our proposed Table 2 leaves as open the parameterized complexity classification of Partition into Cliques for Line graphs."*).
- Clearly distinguishes `Partition into Cliques` on line graphs (partitioning $V(L(G)) = E(G)$ into cliques of $L(G)$, i.e., stars and triangles of $G$) from `Clique Edge-Partition` (partitioning $E(G)$ into cliques of $G$, explicitly noted as different in `02-Parameterized.tex` L123–125).
- Simultaneously resolves both the "at most $k$" and "exactly $k$ nonempty" formulations (Remark 1) and extends verbatim to line graphs of finite loopless multigraphs (Part 3).

---

## 2. Independent Novelty Verification — **CLEAR**

- Checked `arXiv:2104.14395v1`, `arXiv:2003.08255v2` (*JGT* 2021, structural ST-partition bounds & greedy 2-approx — no FPT/kernelization), ISGCI (`graphclasses.org`), `watch/snapshots/`, and targeted web searches for `"Partition into Cliques"` / `"co-line"` / `"stars and triangles"` + FPT/kernel (alongside Gate 2's full 10/10 OC + 11/11 S2 sweep): **0 prior resolutions found**.

---

## 3. Mathematical & Computational Audit — **PASS**

Every lemma and algorithmic step in `PROOF.md` was verified line by line:

- **Remark 1 ("at most $k$" vs. "exactly $k$ nonempty"):** Exact equivalence for $k \le |V(H)|$ via splitting cliques of size $\ge 2$; trivial for $k > |V(H)|$. **Airtight.**
- **Lemma 1 (Cliques in $L(G)$):** Self-contained case split ($|C| = 1, 2, \ge 3$) showing every nonempty clique in $L(G)$ (for simple $G$) is star-type or triangle-type ($K_3$). **Airtight.**
- **Lemma 2 (Star–Triangle Normalization):** Self-contained extremality proof minimizing $|\mathcal{T}|$ among valid $(S, \sigma, \mathcal{T})$ with $|S| + |\mathcal{T}| \le k$; eliminating any triangle $T = \{u, v, w\}$ intersecting $S$ at $u$ strictly lowers $|\mathcal{T}|$ without exceeding $k$ (keeping all $\sigma'(x)$ nonempty and pairwise disjoint). **Airtight.**
- **Lemma 3 (High-Degree Reduction Rule $\deg_G(v) > 2k$):** Any normalized solution $(S, \mathcal{T})$ with $v \notin S$ satisfies $\deg_G(v) \le |S| + 2|\mathcal{T}| \le 2k$, contradiction; hence $v \in S$ is forced and $\theta(L(G)) \le k \iff \theta(L(G - v)) \le k - 1$. **Airtight.**
- **Lemma 4 (Size Bounds After Reduction):** For isolate-free simple $G$ with $\Delta(G) \le 2k$ and $\theta(L(G)) \le k$, verified $|E(G)| \le 2ks + 3(k-s) = (2k-3)s + 3k$ gives $0$ ($k=0$), $3$ ($k=1$), and $2k^2$ ($k \ge 2$), and $|V(G)| \le s + 3(k-s) + 2ks = (2k-2)s + 3k \le 2k^2 + k$ for all $k \ge 0$, with exact tightness ($k K_{1,2k}$ for $k \ge 2$, $K_3$ for $k = 1$). **Airtight.**
- **Main Theorem Parts 1 & 2 (Kernelization + FPT Algorithm):**
  - Linear-time root-graph reconstruction (Roussopoulos 1973 / Lehot 1974), degree-bucketed (R1)+(R2) deletion in $O(n + m)$ time, trivial-instance handling for $k' \in \{0, 1\}$ and size cutoffs, and line-graph construction of $H' = L(G')$ in $O(|V(H')| + |E(H')|) \subseteq O(n + m)$ time yield a proper line-graph kernel with $|V(H')| \le 2(k')^2$ ($k' \ge 2$).
  - Exact branching algorithm `TriPart(F)` on each $S \subseteq V(G')$ ($|S| \le k'$): branching factor $|N(u) \cap N(v)| \le 2k' - 1$, recursion depth $r \le k' - s$, total calls $\le (2k')^{k'-s}$, and binomial inequality $\binom{N}{s} \le \frac{N^s}{s!} \le \binom{k'}{s} N^s$ yield deterministic $O(n + m + k^2 (2k^2 + 3k)^k) = O(n + m) + 2^{O(k \log k)}$ total time. **Airtight.**
- **Part 3 (Loopless Multigraph Extension):** Verified $\theta(L(G)) = \theta(L(G_{\mathrm{simp}}))$ (pigeonhole on 2-subsets of 3-sets makes $\widehat{T}$ a clique in $L(G)$) and $O(n + m)$ true-twin deduplication directly on $H = L(G)$ via radix sort of $N_H[v]$, producing an induced subgraph $H_{\mathrm{dedup}}$ of $L(G_{\mathrm{simp}})$ (hence line graph of a simple subgraph of $G_{\mathrm{simp}}$) with $\theta(H_{\mathrm{dedup}}) = \theta(H)$. **Airtight.**
- **Independent mechanical verification:** Ran `notes/chk-2-verify.py` (`.venv/bin/python -B -W error -u`, exit `0`, AST clean: `0 float`, `0 ast.Div`): 17,346 cliques across all 1,024 graphs on $n=5$, Lemma 2 transitions, 3,742 exact solver checks + tightness + `deg=2k/2k+1` boundary tests, complexity inequalities, and 46 multigraph true-twin tests all PASS.

---

## 4. Recommendation

**PASS** — ready for independent Gate 3 novelty check (`@wch-3b`, distinct from Gate 2 watcher `wch-2b`) and Gate 5 coordinator approval (`@coordinator`), resolving the sole `\COpen*` entry in Table 2 of Figueiredo–de Melo–Sasaki–Silva (`arXiv:2104.14395v1` / *DAM* 2022), labeled *"written proof, internally audited"* (caveats for `RESULTS.md`: relies on linear-time line-graph root reconstruction [Roussopoulos 1973 / Lehot 1974]; `Partition into Cliques` on `Circle` graphs and remaining `Chromatic Index` entries not claimed; not peer-reviewed or Lean-formalized).
