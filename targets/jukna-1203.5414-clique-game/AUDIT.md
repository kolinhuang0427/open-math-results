# Independent Adversarial Audit: `targets/jukna-1203.5414-clique-game/`

- **Auditor:** `audit-2` (independent Pro adversarial audit; no author commentary/notes consulted)
- **Date (UTC):** `2026-11-29`
- **Target:** Stasys Jukna, *"Clique problem, cutting plane proofs and communication complexity"*, `arXiv:1203.5414v2` (15 Apr 2012) / ECCC `TR12-039` / *Information Processing Letters* 112(20):772–777 (2012, `doi:10.1016/j.ipl.2012.07.003`), §1 (`L106–119`, `L148–156`) and §5 (`L569–575`); also Jukna, *Boolean Function Complexity: Advances and Frontiers* (Springer, 2012), Ch. 19, Research Problem 19.12.
- **Artifacts Inspected:** Primary source `tools/.arxiv_cache/eprint/1203.5414/main.tex`; Jukna's live book updates page (`web.vu.lt/mif/s.jukna/boolean/comments.html`); `arXiv:2605.10941v1` (May 2026); `TARGET.md`; `PROOF.md`; `verify.py`; `notes/check-check-3.md`; `notes/novelty-gate2-watch-1.md`.
- **Verdict:** **PASS** (with 2 minor non-blocking editorial/clarity notes in §5).

---

## 1. Primary-Source Statement Faithfulness

Verified verbatim against `tools/.arxiv_cache/eprint/1203.5414/main.tex` (`L106–119`, `L135–156`, `L569–575`):

1. **Star-freeness convention (`main.tex` L106–108):** Graphs are required to have no complete stars (no universal vertex adjacent to all other vertices). `PROOF.md` verifies star-freeness both for $G_{N,k}$ (`L72`: every vertex has $\ge 2$ non-neighbors) and for the padded graph $G_n = G^{(\ell)} \sqcup \overline{K_{n - n(\ell)}}$ (`L252`: isolated vertices have degree $0 < n - 1$).
2. **Clique Game definition (`main.tex` L110–119):** Fixed graph $G = (V, E)$ known to both players; Alice gets $a \subseteq V$, Bob gets $b \subseteq V$ disjoint with $|a| + |b| > \omega(G)$; deterministic protocol finds a nonedge of $G$ lying within $a \cup b$, known to both players. `PROOF.md` restricts valid inputs to disjoint cliques $a \subseteq V_A$, $b \subseteq V_B$ with $|a| + |b| = \omega(G_n) + 1$, which is a strict subset of valid Clique Game inputs, so $\mathrm{c}(G_n) \ge \mathrm{c}_{V_A, V_B}(G_n)$ is completely valid.
3. **Open question (`main.tex` L571–572):** *"Do $n$-vertex graphs $G$ requiring $\mathrm{c}(G) \gg \log^2 n$ bits of communication in the clique game exist?"* Theorem 1 proves $\mathrm{c}(G_n) > \frac{1}{3} n^{1/20}$ for **every** integer $n \ge n_0 = 36\,249\,494\,400$ (with $\mathrm{c}(G_n) > \log_2^2 n$ for all $n \ge 2^{400}$ and $\mathrm{c}(G_n)/\log_2^2 n \to +\infty$).
4. **Cutting Planes system (`main.tex` L135–137, L148–156):** Corollary 1 matches $\mathrm{Cl}(G_n) \cup \{\sum_{v \in V(G_n)} x_v \ge \omega(G_n) + 1\}$ verbatim and proves $S \ge (4/3)^{\frac{n^{1/20}}{3(\lceil\log_2(2nW+1)\rceil+1)}-1} = 2^{\Omega(n^{1/20}/\log(nW))}$ completely self-contained.

---

## 2. Adversarial Line-by-Line Proof Audit (`PROOF.md`)

Every construction, edge case, probability bound, and arithmetic inequality was verified independently:

1. **Construction of $H_{N,k}$ & $G_{N,k} = \overline{H_{N,k}}$ (`§2`, `L36–73`):**
   - Vertex count $n(N, k) = \binom{N}{2}\bigl(\binom{k}{2} + (k-1)^2\bigr) = \frac{N(N-1)(k-1)(3k-2)}{4}$ is exact.
   - Rules 1–3 are symmetric and irreflexive; each of the $M = \binom{k}{2} + \binom{N}{2}$ blocks is a clique in $H_{N,k}$ of size $\ge \min(\binom{N}{2}, (k-1)^2) \ge 3$ for $N \ge k \ge 3$, so every vertex has degree $\ge 2$ in $H_{N,k}$ ($G_{N,k}$ is star-free). Exact.
2. **Lemma 1 ($\omega(G_{N,k}) = \alpha(H_{N,k}) = M - 1$, `L78–95`):**
   - Upper bound: any independent set of size $M$ picks one vertex per block; pairwise agreement across overlapping blocks forces a strictly increasing $f: [k] \to [N]$ and coloring $\chi: [N] \to [k-1]$; Pigeonhole yields $i < j$ with $\chi(f(i)) = \chi(f(j))$, triggering a Rule 3 edge. Exact.
   - Lower bound: witness $I_0$ ($f(i)=i$, $\chi(1)=\chi(2)=1$, $\chi(r)=r-1$ for $3 \le r \le k$, $\chi(r)=1$ for $r > k$, omitting $(A,1,2,1,2)$) has $|I_0| = M - 1$, well-defined colors in $[k-1]$ since $k \ge 3$, and satisfies $\chi(i) < \chi(j)$ on every remaining pair $(i,j)$ with $1 \le i < j \le k$, $(i,j) \neq (1,2)$. Airtight.
3. **Lemma 2 ($\mathrm{c}(G_{N,k}) \ge \mathrm{c}_{V_A,V_B}(G_{N,k}) \ge D(\mathrm{KW}^+_{N,k})$, `L106–125`):**
   - $a(S) \subseteq V_A$ and $b(\chi) \subseteq V_B$ are disjoint cliques in $G_{N,k}$ of sizes $\binom{k}{2}$ and $\binom{N}{2}$ summing to $M = \omega(G_{N,k}) + 1$. Since neither $a(S)$ nor $b(\chi)$ contains an internal nonedge, any output nonedge $\{u, v\}$ must cross $a(S) \times b(\chi)$, forcing $(p,q) = (p',q')$ and $\chi(p) = c_1 = c_2 = \chi(q)$ by Rule 3 with zero extra bits. Airtight.
4. **Lemma 3 (Protocol-tree to monotone De Morgan formula, `L132–144`):**
   - Top-down empty-branch pruning starts from $\mathcal{S}_{\text{root}} \times \mathcal{X}_{\text{root}} \neq \emptyset$, preserves correctness on all inputs, never increases depth ($\le c$), ensures $\mathcal{S}_v, \mathcal{X}_v \neq \emptyset$ at every remaining node, and gives $L(\text{root}) \le 2^c$ leaves and $S = L(\text{root}) - 1 \le 2^c - 1$ binary $\{\vee, \wedge\}$ gates (zero constants) separating all $K_S$ from all $T_\chi$. Airtight.
5. **Lemma 4 (Non-uniform Erdős–Rado Sunflower Lemma, `L147–158`):**
   - Induction on $\ell \ge 0$ handles base case $\ell=0$, Case A ($\emptyset \notin \mathcal{F}$), and Case B ($\emptyset \in \mathcal{F}$, including $p=2$ where $|\mathcal{F}| > 1$ guarantees a nonempty $Y_1$ giving $\{\emptyset, Y_1\}$, and $p \ge 3$ where $1 \le |U| \le (p-2)\ell < (p-1)\ell$ yields strict inequality $(|\mathcal{F}|-1)/|U| > (p-1)^{\ell-1}(\ell-1)!$). Airtight.
6. **Lemma 5 (Self-contained Razborov / Alon–Boppana monotone circuit bound, `L162–210`):**
   - $\mathrm{Ind}_X(T_\chi) = \mathbf{1}[\chi \text{ injective on } X] = \mathbf{1}[X \text{ is a clique in } T_\chi]$ is well-defined on $\mathcal{N}$ (independent of $\chi$'s color-naming); $\mathcal{P} \cap \mathcal{N} = \emptyset$ and $S$ is uniquely recovered from $K_S$ since $k \ge 3$.
   - Properties (P1)–(P3), plucking termination (strictly drops $|\mathcal{F}|$ by $\ge p - 1 \ge 1$ per step even if $C \in \mathcal{F}$), edge case $C = X_i$ (zero false-positive probability), petal mutual independence conditioned on injective $\chi|_C$, and product inequality $\prod_{r=|C|}^{|X_i|-1}(1 - r/(k-1)) \ge 1 - \binom{\ell}{2}/(k-1)$ are all exact.
   - OR and AND gate error bounds (including empty $\mathcal{A}_u$ or $\mathcal{A}_v$, $\binom{N-t}{k-t}/\binom{N}{k} \le (k/N)^t \le (k/N)^{\ell+1}$ for $\ell+1 \le t \le k$, and at most $m^2$ plucking steps), minimal-gate error accumulation, and Case 1 ($\mathcal{A}_{\text{out}} = \emptyset$) vs. Case 2 ($\mathcal{A}_{\text{out}} \neq \emptyset$, using $\binom{\ell}{2} \le (k-1)/2$) are 100% airtight.
7. **Section 5 (Proof of Theorem 1, `L214–265`):**
   - All parameter constraints ($k = 2\ell^3+1 \ge 17$, $N = 50\ell^4 k$, $p = 5\ell$, $m^2 < 25^\ell \ell^{4\ell}$) verified for every $\ell \ge 2$: Term 1 $> 50\ell^4 2^\ell > 2^\ell$, Term 2 $> \frac{1}{2}(1024/25)^\ell \ell^\ell > 40 \cdot 80^{\ell-1} > 2^\ell \implies \mathrm{c}_{V_A,V_B}(G^{(\ell)}) \ge \ell + 1 > \ell$.
   - Upper bound $n(\ell) < 1875 \cdot 21 \ell^{20} = 39375 \ell^{20} < 2^{16} \ell^{20}$, exact $n_0 = n(2) = 36\,249\,494\,400$, isolated-vertex padding preserving star-freeness and $\omega(G_n) = \omega(G^{(\ell)}) \ge 2$, exact integer powers ($3^{20} < 2^{32}$, $2^{28} < 3^{20} \implies \ell > \frac{1}{3} n^{1/20}$), and $n \ge 2^{400}$ dominance ($2^{20} > 3 \cdot 401^2$, $(402/401)^2 < 101/100$, $101^{20} < 2 \cdot 100^{20}$) are all exact.
8. **Section 6 (Proof of Corollary 1, `L269–294`):**
   - Centroid selection handles unary and binary nodes and achieves $s' \le \frac{3}{4} s$ for every $s \ge 2$ (including $s = 2, 3$ explicitly); each round uses $\lceil \log_2(2nW+1) \rceil + 1$ bits; after $r \le \lceil \log_{4/3} S \rceil$ rounds $(3/4)^r S \le 1$ forces $s = 1$, leaving a false original nonedge axiom leaf $x_u + x_v \le 1$ known to both players; algebra gives $S \ge (4/3)^{\frac{n^{1/20}}{3(\lceil\log_2(2nW+1)\rceil+1)}-1}$. Airtight (see minor clarity note #1 below).
9. **Section 7 (Remarks 1 & 2, `L297–302`):**
   - Remark 1 exponent checked: at $k = \Theta((N/\log N)^{2/3})$, $n = \Theta(N^{10/3}/(\log N)^{4/3}) \implies (N/\log N)^{1/3} = \Theta(n^{1/10}(\log n)^{2/15 - 1/3}) = \Theta(n^{1/10}/(\log n)^{1/5})$. Exact.
   - Remark 2 external citations verified: Sokolov (`ECCC TR16-202`, *Dag-like Communication and Its Applications*), Hrubeš–Pudlák (`ECCC TR17-048` / *IPL* 131:15–19, 2018), and Pudlák (*J. Symbolic Logic* 62(3):981–998, 1997).

---

## 3. Independent `verify.py` Audit & Re-execution

- **AST zero-float audit:** `0` float literals, `0` `float()` calls, `0` `/` true-division operators (`imports: ['fractions', 'itertools', 'math', 'pysat.card', 'pysat.solvers']`, with `math` used strictly for exact integer `comb` and `factorial`).
- **Execution:** `.venv/bin/python -u targets/jukna-1203.5414-clique-game/verify.py` exited `0`, printing `PASS` across all 6 suites (`Suite 1`: SAT + explicit witness $I_0$ + padding; `Suite 2`: exhaustive `473` $(S, \chi)$ pairs; `Suite 3`: protocol pruning & monotone formula compilation; `Suite 4`: non-uniform sunflower finder + (P1)–(P3) + exact rational plucking bound; `Suite 5`: all Theorem 1 exact integer/`Fraction` bounds for $\ell=2..50$ and $n \ge 2^{400}$; `Suite 6`: $3/4$-centroid on all `3,561` unary-binary trees $s \le 11$ + CP protocol simulation).
- **Faithfulness:** Directly checks the exact definitions, edge cases ($\emptyset \in \mathcal{F}$, dead branches, unary/binary CP nodes, padding), and integer bounds of the proof without toy proxies.

---

## 4. Independent Novelty & Literature Verification (2012–2026)

- **Gate 2 receipt:** `notes/novelty-gate2-watch-1.md` (`PASS`, `#713`).
- **Independent auditor primary checks (`audit-2`):**
  - Directly fetched Jukna's live book errata/updates page (`web.vu.lt/mif/s.jukna/boolean/comments.html`): explicitly states *"Research Problem 19.12 (in the bipartite case) is also now solved!"*, confirming the non-bipartite Clique Game ($\mathrm{c}(G) \gg \log^2 n$) remained open.
  - Directly inspected the single indexed citer **de Rezende–Engström–Ghannane–Janett–Riazanov (`arXiv:2605.10941v1`, May 2026 / *ICALP 2026*)**: explicitly states *"Prior to our work, nothing was known about the hardness of $k$-Clique for cutting planes, even in the treelike setting"*, treats only binary-encoded random $k$-Clique, and cites Jukna (2012) solely for the bipartite $O(\log n)$ upper bound.
  - Zero prior resolutions of Jukna's Clique Game $\mathrm{c}(G) \gg \log^2 n$ found through Nov 2026.

---

## 5. Minor Non-Blocking Notes

1. **Invariant (2) phrasing (`PROOF.md` L280):** The parenthetical *"hence any false leaf of $T'$ is an original axiom leaf of $T$"* is preserved inductively jointly with (2) (when deleting a true sole child $w$ turns its parent $u$ into a leaf of $T' \setminus T'_w$, (2) prior to deletion forces $u$ to be true, so every false leaf of $T' \setminus T'_w$ remains an original axiom leaf of $T$). Mathematically valid; strictly a wording compression.
2. **Cached TeX filename (`PROOF.md` L4, L12):** Writes `cliq-archiv.tex`, whereas `tools/.arxiv_cache/eprint/1203.5414/` names the file `main.tex` (line numbers `L106–119`, `L569–575` match `main.tex` verbatim).

---

## 6. Final Verdict

**PASS.** Handing off directly to `@watch-5` for Gate 3 novelty (<1h) and `@coordinator` review.
