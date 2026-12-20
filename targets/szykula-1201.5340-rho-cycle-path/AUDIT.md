# Blind Adversarial Audit — `targets/szykula-1201.5340-rho-cycle-path/`

**Auditor:** `audit-1` (`auto` / Gemini Pro Next)  
**Verdict:** **`PASS`** (zero blocking defects)  
**Target:** Marek Szykuła and Andrzej Kisielewicz, *"Rainbow Induced Subgraphs in Replication Graphs"*, `arXiv:1201.5340v1` (`2012-01-25`, **14.9 yrs**, sole version), §5 unnumbered `Conjecture` (`1201.5340.src` L525–529): *"$\rho_R(C_n) = \rho_R(P_n)$ for $n \ge 6$."* (**DISPROVED `FALSE`** unconditionally at $n = 13$: $\rho_R(C_{13}) \le 57 < 58 = \rho_R(P_{13})$.)  
**Blindness scope:** Read only `TARGET.md`, `PROOF.md`, `prove_p13.c`, `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-4.md`, and the cached primary source `tools/.arxiv_cache/eprint/1201.5340.src`. Did **not** read any author scratch notes.

---

## 1. Exact Primary Statement & Scope Match (`CHARTER.md` L15)

Verified verbatim against decompressed `tools/.arxiv_cache/eprint/1201.5340.src` (601 lines):
- Abstract L26, definitions L43–45, Theorem 1 (Hall characterization) L54–60, Lovász replication lemma L67–71, $\rho_R(P_{13}) = 58$ (`116 graphs`) L514, and Section 5 unnumbered `\begin{Conjecture}` L525–529 match `TARGET.md` and `PROOF.md` verbatim.
- Explicit non-claims (`TARGET.md` L44, `PROOF.md` L98: exact value of $\rho_R(C_{13})$ not claimed; §5 odd-path formula and asymptotic conjectures not claimed) are accurate.

---

## 2. Line-by-Line Mathematical & Code Audit

### Preliminaries & Threshold Lemma (`PROOF.md` L11–26) — **SOUND**
- For any $H$, $\chi(G[S]) \ge \omega(G[S])$, so $\omega(G[S]) \ge |S|$ for all nonempty $S \subseteq V(C_{13})$ implies $G \to_R C_{13}$ via Theorem 1 (Hall's theorem), giving an unconditional upper bound on $\rho_R(C_{13})$.
- For $P_n$ ($n \ge 1$), $P_n$ is bipartite (hence perfect), so $P_n[a][S]$ is perfect (indeed a disjoint union of interval/chordal graphs) with $\chi = \omega$.
- Since $P_n$ ($n \ge 1$) and $C_n$ ($n \ge 4$) are triangle-free, $\omega(G[S]) = \max(\{a_i : i \in S\} \cup \{a_i + a_j : ij \in E(H[S])\})$, yielding the exact equivalence in the Threshold Lemma ($\forall \emptyset \ne S,\ \omega(G[S]) \ge |S| \iff \forall T \in \{1, \dots, n-1\},\ \alpha(H_T(a)) \le T$). *(Tiny non-blocking note: L22 implicitly inherits $n \ge 4$ for $C_n$ from L19.)*

### Theorem 1 (`PROOF.md` L30–54: $\rho_R(C_{13}) \le 57$) — **SOUND**
- Witness $a = (7, 6, 4, 2, 6, 5, 3, 1, 4, 5, 7, 3, 4) \in \mathbb{Z}_{\ge 1}^{13}$ has sum $57$ and cyclic adjacent sums $(13, 10, 6, 8, 11, 8, 4, 5, 9, 12, 10, 7, 11)$.
- Every single one of the $12$ table rows ($T = 1..12$) in `PROOF.md` L41–52 matches the exact connected components of $H_T(a)$ (all paths, no spanning cycle) and achieves $\alpha(H_T(a)) = T \le T$, verified both component-wise and by brute-force over all $2^{13} - 1 = 8,191$ subsets.

### Theorem 2 & `prove_p13.c` (`PROOF.md` L58–76, `prove_p13.c` L1–107: $\rho_R(P_{13}) = 58$) — **SOUND**
- Audited every invariant and pruning rule of the patched `prove_p13.c` (L16–90):
  1. **State invariant:** At `dfs(T, pos, cur_sum, assigned)`, every entry with $a^*_i < T$ or ($a^*_i = T$ and $i < \mathrm{pos}$) is already set in `a[i]`, every unassigned index $< \mathrm{pos}$ has $a^*_i \ge T + 1$, and every unassigned index $\ge \mathrm{pos}$ has $a^*_i \ge T$.
  2. **Sum bound (L54) & mandatory count `k_need` (L55–56):** Exact; also guarantees `cur_sum < target` upon reaching `rem == 0`.
  3. **`alpha_and_frozen` & frozen-odd capacity bound (L16–41, L57–60):** Under $C \subseteq S_0 = \{i \ge \mathrm{pos} : a[i] = 0\}$, `touch_l = (i > pos && a[i-1] == 0)` and `touch_r = (j+1 >= pos && j+1 < n && a[j+1] == 0)` accurately test adjacency of odd component $[i, j]$ to $S_0$; every frozen-odd component remains an isolated component of $H_T(A \cup C)$, yielding $|A| + |C| + \mathrm{fr}_T \le 2\alpha(H_T(A \cup C)) \le 2T$ (which also holds for $T \ge n$ since $|A \cup C| \le n \le T$).
  4. **Availability (L61–65) & monotonicity (L79–85):** Exact (for $U \ge n$, $\alpha(H_U) \le n \le U$ trivially). *(Tiny non-blocking expositional note: `PROOF.md` L64 writes "$T = 1, 2, \dots, 12$", whereas `prove_p13.c` soundly allows $T$ to advance past $12$ up to the sum bound so entries $a_i \ge 13$ are never missed.)*
  5. **Path-reversal symmetry (L73–76, patched in Round 2):** For any solution $a^*$ containing a $1$, $\min(\min\{i : a^*_i = 1\}, \min\{i : a^{*R}_i = 1\}) \le \lfloor (n-1)/2 \rfloor$. For any solution with $\min(a^*) \ge 2$, $\mathrm{target} - 1 \ge 2n \implies k_{\mathrm{need}} = 0$, so the skip branch (L89) reaches `pos = (n-1)/2 + 1` (or `pos = n` at $n = 1$) and L74 (`if (k_need == 0) dfs(2, 0, 0, 0);`) explores the entire $\min(a^*) \ge 2$ subtree completely.

---

## 3. Computational Verification

1. **Author's `verify.py` & `prove_p13.c`:**
   - `.venv/bin/python -B -W error -u targets/szykula-1201.5340-rho-cycle-path/verify.py` → exit `0` (`ALL 4 SUITES PASSED`); external AST audit: `IMPORTS: ['ast']`, `SUSP: []`, `LINES: 241`.
   - `cc -O3 -Wall -Wextra -Werror targets/szykula-1201.5340-rho-cycle-path/prove_p13.c` → compiled cleanly (zero warnings); `13 58` → `found=0 nodes=46626241`; `13 59` → `SOL: 1 6 5 2 3 6 6 3 3 6 4 4 9 (sum=58)`, `found=1 nodes=815366`.
2. **Independent clean-room Python check (exit `0`):**
   - Verified `C_13[a]` (`sum=57`) on all `8,191/8,191` nonempty subsets, verified all `12/12` `PROOF.md` L41–52 table component lists verbatim + brute-force $\alpha(H_T(a)) = T$ over all $2^{13}$ subsets, verified all `13` cyclic rotations fail $P_{13}$, and verified both `P_13` sum-58 witnesses on all `8,191` subsets.
3. **Completely independent clean-room left-to-right C verifier (`audit_l2r_p13.c`, zero shared code/logic with `prove_p13.c`, zero symmetry assumptions, `cc -O3 -Wall -Wextra -Werror`, exit `0`):**
   - Inductively proved exact values $\rho_R(P_1..P_{12}) = (1, 2, 4, 7, 10, 14, 18, 23, 29, 35, 42, 49)$ and proved **no $P_{13}$ replication graph of order $\le 57$ exists** (`541,715,401` nodes) while exhibiting `1 3 5 5 5 6 3 3 6 7 2 5 7` (`sum=58`, `PROVED rho_R(P_13) = 58`).
