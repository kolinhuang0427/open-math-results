# Independent Check Report (`check-3`) — `targets/jukna-1203.5414-clique-game/`

**Verdict:** **PASS**

---

## 1. Statement Faithfulness vs. Primary Source

Checked against the cached primary source `tools/.arxiv_cache/eprint/1203.5414/main.tex` (`arXiv:1203.5414v2`, Stasys Jukna, *"Clique problem, cutting plane proofs and communication complexity"*, ECCC `TR12-039` / *Inf. Process. Lett.* 112(20):772–777, 2012):
- **Clique Game & star-freeness (`main.tex` L106–119):** `TARGET.md` and `PROOF.md` §1 quote the universal-vertex exclusion (no complete stars), the Clique Game inputs ($a, b \subseteq V$ disjoint with $|a| + |b| > \omega(G)$), the objective (finding a nonedge of $G$ in $a \cup b$ known to both players), and the notation $\mathrm{c}(G)$ (`\cc{G}` in `main.tex`, $\operatorname{cc}(G)$ in `TARGET.md`) verbatim.
- **Open Question & Cutting Planes link (`main.tex` L148–156, L570–575):** Quotes *"Do $n$-vertex graphs $G$ requiring $\mathrm{c}(G) \gg \log^2 n$ bits of communication in the clique game exist?"* and the tree-like Cutting Planes connection for $\mathrm{Cl}(G) \cup \{\sum_{v \in V} x_v \ge \omega(G) + 1\}$ verbatim.
- **Scope & self-containment:** Theorem 1 ($\mathrm{c}(G_n) > \frac{1}{3} n^{1/20}$ for all $n \ge n_0 = 36\,249\,494\,400$, $\mathrm{c}(G_n) > \log_2^2 n$ for all $n \ge 2^{400}$) and Corollary 1 ($2^{\Omega(n^{1/20}/\log(nW))}$ tree-like Cutting Planes lower bound) are proved 100% self-contained without external black boxes; sharper Alon–Boppana ($\Omega(n^{1/10}/(\log n)^{1/5})$) and Sokolov/Hrubeš–Pudlák/Pudlák DAG-like semantic CP consequences are clearly separated as §7 Remarks 1–2.

---

## 2. Line-by-Line Proof Audit

- **§2–3 (Construction $G_{N, k}$ & Lemmas 1–2):**
  - Vertex count $n(N, k) = \frac{N(N-1)(k-1)(3k-2)}{4}$ and star-freeness ($\deg_H \ge \min(\binom{N}{2}-1, (k-1)^2-1) \ge 2$ for $N \ge k \ge 3$) are exact.
  - *Lemma 1:* Block-partition upper bound $\alpha(H_{N,k}) \le M$ and consistency forcing injective $f: [k] \to [N]$ and $\chi: [N] \to [k-1]$ ($k \ge 3$ ensures every index appears in $k - 1 \ge 2$ blocks) trigger Pigeonhole + Rule 3 contradiction at size $M$. Explicit witness $I_0$ (omitting $(A, 1, 2, 1, 2)$) has $|I_0| = M - 1$ and avoids all Rule 3 conflicts ($\chi(j) = j - 1 \ge 2 > \chi(i)$ whenever $i < j$, $(i, j) \neq (1, 2)$).
  - *Lemma 2:* Encodings $a(S) \subseteq V_A$, $b(\chi) \subseteq V_B$ are disjoint cliques in $G_{N,k}$ with $|a(S)| + |b(\chi)| = M = \omega(G_{N,k}) + 1$, forcing every output nonedge $\{u, v\}$ to cross between $a(S)$ and $b(\chi)$ and directly yield $\{p, q\} \subseteq S$ with $\chi(p) = \chi(q)$ with zero extra bits.

- **§4 (Lemmas 3–5):**
  - *Lemma 3:* Top-down empty-rectangle bypass pruning preserves correctness and depth $\le c$, giving $\le 2^c$ leaves and $S \le 2^c - 1$ binary fan-in-2 $\{\vee, \wedge\}$ monotone formula gates separating $K_S$ from $T_\chi$.
  - *Lemma 4:* Non-uniform Erdős–Rado Sunflower Lemma handles both $\emptyset \notin \mathcal{F}$ and $\emptyset \in \mathcal{F}$ (including $p = 2$, where $|\mathcal{F}| > 1$ guarantees at least one nonempty set $Y_1$ giving $\{\emptyset, Y_1\}$).
  - *Lemma 5:* $\mathrm{Ind}_X$ properties (P1)–(P3), plucking termination (each step strictly drops $|\mathcal{F}|$ by $\ge p - 1 \ge 1$ even if $C \in \mathcal{F}$), zero false negatives on $K_S$, conditional petal-disjointness bound $(\binom{\ell}{2}/(k-1))^p$ on $T_\chi$, gate union bounds, and $\mathcal{A}_{\mathrm{out}} = \emptyset$ vs. $\mathcal{A}_{\mathrm{out}} \neq \emptyset$ dichotomy (using $\binom{\ell}{2} \le (k-1)/2$) are 100% rigorous.

- **§5–6 (Theorem 1 & Corollary 1):**
  - Parameter choices $p(\ell) = 5\ell$, $k(\ell) = 2\ell^3 + 1$, $N(\ell) = 50\ell^4 k(\ell)$ satisfy all hypotheses of Lemmas 1–5 for every $\ell \ge 2$ and force both terms of Lemma 5 strictly above $2^\ell$, giving $\mathrm{c}(G^{(\ell)}) \ge \ell + 1 > \ell$.
  - Upper bound $n(\ell) < 2^{16}\ell^{20}$, exact base size $n_0 = n(2) = 36\,249\,494\,400$, isolated-vertex padding $G_n = G^{(\ell)} \sqcup \overline{K_{n - n(\ell)}}$ preserving star-freeness and $\omega(G_n) = \omega(G^{(\ell)})$, and exact power inequalities ($3^{20} < 2^{32}$, $2^{28} < 3^{20}$, $101^{20} < 2 \cdot 100^{20}$) establish $\mathrm{c}(G_n) > \frac{1}{3} n^{1/20} > \log_2^2 n$ for $n \ge 2^{400}$.
  - *Corollary 1:* Fixed-bipartition $P_1 \sqcup P_2$ Cutting Planes protocol preserves the false-root / false-child subtree invariants; $3/4$-centroid walk handles all sizes $s \ge 2$ (including $s = 2, 3$ explicitly) at $\lceil \log_2(2nW + 1) \rceil + 1$ bits per round, yielding $S \ge (4/3)^{\frac{n^{1/20}}{3(\lceil \log_2(2nW+1) \rceil + 1)} - 1}$.

---

## 3. Independent Exact Arithmetic Verification

1. **Author's verifier (`targets/jukna-1203.5414-clique-game/verify.py`):**
   Ran `.venv/bin/python targets/jukna-1203.5414-clique-game/verify.py` — exited `0` (`Suites 1–6` `PASS`).
2. **Independent verifier (`targets/jukna-1203.5414-clique-game/notes/indep_check_check-3.py`):**
   Written purely from primary-source definitions and `PROOF.md` using exact `int` and `fractions.Fraction` arithmetic (zero floats):
   - **Check 1 (Lemmas 1–2):** Constructed $H_{N,k}$ directly for $(3,3), (4,3), (5,3), (5,4)$, checked exact vertex counts and star-freeness, exhaustively checked $\alpha(H_{3,3}) \le 5$ across all $1{,}728$ block selections, verified $|I_0| = M - 1$, and exhaustively verified Lemma 2 across all $(S, \chi)$ pairs for $(3,3), (4,3), (5,3)$.
   - **Check 2 (Lemmas 3–5):** Built an explicit $\mathrm{KW}^+_{4,3}$ protocol with a dead branch, executed empty-branch pruning and monotone formula compilation ($S = \text{leaves} - 1$), verified separation across all $S$ and $\chi$, tested Lemma 4 with and without $\emptyset$, and verified exact Lemma 5 plucking error over all $3^5 = 243$ colorings for $(5, 4, 2, 2)$.
   - **Check 3 (Theorem 1 & Corollary 1):** Verified $n(2) = 36\,249\,494\,400$, Lemma 5 bounds $> 2^\ell$, $n(\ell) < 2^{16}\ell^{20}$, and padding inequalities for $\ell = 2..50$, $\frac{1}{3} 2^{m/20} > m^2$ for $m = 400..1000$, and the $3/4$-centroid step on all $1{,}373$ unary-binary trees of size $s = 2..10$.
   Ran `.venv/bin/python targets/jukna-1203.5414-clique-game/notes/indep_check_check-3.py` — exited `0`, output `PASS`.

---

## 4. Gate 2 Status

Gate 2 novelty receipt already present: `targets/jukna-1203.5414-clique-game/notes/novelty-gate2-watch-1.md`.
