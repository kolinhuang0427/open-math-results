# Blind Adversarial Audit — `targets/dutour-0805.2493-even-n-plus-2/`

**Auditor:** `audit-1` (`auto` / Gemini Pro Next)  
**Verdict:** **`PASS`** (zero blocking defects, zero minor defects)  
**Target:** Mathieu Dutour Sikirić and Yoshiaki Itoh, *"Combinatorial cube packings in cube and torus"*, `arXiv:0805.2493v2` (`v1 2008-05-16`, `v2 2008-09-24`, **18.6 yrs / 18.2 yrs**; *Eur. J. Combin.* **31**(2):517–534, 2010, `doi:10.1016/j.ejc.2009.03.029`), §5 unnumbered Conjecture `[5.6]` (`PackingProbability.tex` L1342–1345); restated open in `arXiv:1410.0839v1` (*Proc. Steklov Inst. Math.* **288**, 2015, `SmallReview.tex` L206). (**DISPROVED `FALSE`** unconditionally for all even $n \ge 8$, and vacuous at $n = 2$ since $n + 2 = 4 = 2^2$.)  
**Blindness scope:** Read only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-3.md`, and the cached primary `.src` archives (`tools/.arxiv_cache/eprint/0805.2493.src`, `tools/.arxiv_cache/eprint/1410.0839.src`). Did **not** read any author scratch notes.

---

## 1. Exact Primary Statement & Scope Match (`CHARTER.md` L15)

Verified verbatim against extracted `PackingProbability.tex` (1584 lines) and `flte8_6.tex` (`0805.2493.src`), and `SmallReview.tex` (305 lines, `1410.0839.src`):
- `PackingProbability.tex` L94–99 (non-extensible = maximal by inclusion with $< 2^n$ cubes), L217–247 & L270–276 (combinatorial torus cube packing, disjoint parameter sets per coordinate so $N(\mathcal{CP}) = \sum_{j=1}^n N_j(\mathcal{CP})$, non-overlapping condition, extensibility equivalence with discrete packings), and L1342–1345 (`\begin{conjecture}`: *"If $n$ is even then there exist non-extensible combinatorial torus cube packings with $n+2$ cubes and $\frac{n(n+1)}{2}$ parameters."*) match `TARGET.md` and `PROOF.md` verbatim.
- `SmallReview.tex` L206 restatement matches `TARGET.md` L32 verbatim.
- Complete unconditional settlement: disproves the conjecture for every even $n \ge 8$ (and handles $n = 2$ via $2 + 2 = 4 = 2^2$), showing the asserted packings exist only for $n \in \{4, 6\}$.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Setup (L11–20):** Disjoint parameter sets $P_j$ per coordinate and $N(\mathcal{CP}) = \sum_{j=1}^n r_j$ match `PackingProbability.tex` L227–228 and L270–276. Option partition $\{A_{j, t}, B_{j, t} : t \in P_j\}$ and realization Observations 1–2 are exact. **SOUND.**
- **Lemma 1 (L23–36 — Universal Union-Size Bound):** If $|\bigcup_{j \in S} O_j| \ge m - n + q$, then $|R| = m - |\bigcup_{j \in S} O_j| \le n - q = |\{1, \dots, n\} \setminus S|$. Assigning $w_j$ to realize $O_j$ ($j \in S$), $w_{j_k}$ to realize an option containing $i_k$ ($1 \le k \le \ell$), and any $t \in P_j$ ($P_j \ne \emptyset$ since $m \ge 1$) on remaining coordinates constructs $w + [0, 1]^n$ using only existing parameters (hence valid in every real or discrete realization of $\mathcal{CP}$), non-overlapping with (and distinct from) every cube of $\mathcal{CP}$, contradicting non-extensibility. Works across boundary cases $R = \emptyset$ and $O_j = \emptyset$. **SOUND.**
- **Lemma 2 (L39–67 — Column Parity Bound):** For even $n \ge 4$ and $m = n + 2$, Lemma 1 ($q = 1$) bounds every option size by $2$, exhausting all $6$ unordered types $\{\{2,2\},\{2,1\},\{2,0\},\{1,1\},\{1,0\},\{0,0\}\}$ (even permitting unused parameters $z_j \ge 0$). The identities $n + 2 - 2r_j = s_j - w_j - u_j - 2z_j$ and $b_j \equiv u_j \pmod 2$ (from $n + 2$ even) yield $n + 2 - 2r_j \le 0$ for $s_j \in \{0, 1\}$ (both $(b_j, w_j) = (0, 1)$ and $(1, 0) \implies u_j \ge 1$) and $\le s_j$ for $s_j \ge 2$. Summing gives $n(n+2) - 2N(\mathcal{CP}) \le \sum_{j \in T} s_j$. **SOUND.**
- **Lemma 3 (L70–88 — Cross-Intersecting Matchings Bound):** For $j_1 \ne j_2$ and $P \in \mathcal{F}_{j_1}, Q \in \mathcal{F}_{j_2}$, Lemma 1 ($q = 2$) gives $|P \cup Q| \le 3 \implies |P \cap Q| \ge 1$.
  - Case 1 ($|T| = 0$): sum $0$.
  - Case 2 ($|T| = 1$): disjoint $2$-sets in $\{1, \dots, n+2\}$ give $s_{j_1} \le \lfloor (n+2)/2 \rfloor$.
  - Case 3 ($|T| \ge 2$): $s_{j_1} \ge 3$ forces any $Q \in \mathcal{F}_{j_2}$ to hit $3$ disjoint sets ($|Q| \ge 3$, impossible), so $s_j = 2$ for all $j \in T$; every $\mathcal{F}_j$ ($j \in T$) must be one of the $3$ one-factors $\{M_1, M_2, M_3\}$ on the $4$-element support of $\mathcal{F}_{j_1}$; injectivity holds because $\mathcal{F}_j = \mathcal{F}_{j'} = \{P, P'\}$ would give disjoint $P \in \mathcal{F}_j, P' \in \mathcal{F}_{j'}$. Thus $|T| \le 3$ and $\sum_{j \in T} s_j = 2|T| \le 6$. **SOUND.**
- **Proof of Theorem (L91–97):** $n = 2$ has $n + 2 = 4 = 2^2$ (vacuous by definition); for every even $n \ge 8$, both $n > 6$ and $n > (n+2)/2$, giving $N(\mathcal{CP}) \ge \frac{n(n+2) - \max(6, (n+2)/2)}{2} > \frac{n(n+1)}{2}$ strictly ($N \ge 37 > 36$ at $n=8$, $N \ge 57 > 55$ at $n=10$, $N \ge 81 > 78$ at $n=12$). **SOUND.**

---

## 3. Computational Verification

1. **Author's `verify.py`:** Re-executed `.venv/bin/python -B -W error -u targets/dutour-0805.2493-even-n-plus-2/verify.py` → exit `0` (`ALL CHECKS PASSED`). External AST audit: `IMPORTS: []`, `SUSP: []`, `LINES: 262`.
2. **Independent clean-room audit script (exit `0`):**
   - Parsed and verified **all `9/9` $n = 6, m = 8$ packings directly from `flte8_6.tex`** in `0805.2493.src`: all 9 are pairwise non-overlapping, exhaustively non-extensible, satisfy Lemma 1 for all $q \in \{1, 2, 3\}$, and hit our bounds tightly (`#1`: $N=21, s=[0,0,0,2,2,2], \sum_T s_j = 6$; `#2..#9`: $N=22, s=[0,0,0,0,0,4], \sum_T s_j = 4$).
   - Exhaustively checked all `210` $2$-matchings on $K_8$, confirming the unique $2$ matchings cross-intersecting $\{\{0,1\},\{2,3\}\}$ are $M_2 = \{\{0,2\},\{1,3\}\}$ and $M_3 = \{\{0,3\},\{1,2\}\}$.
