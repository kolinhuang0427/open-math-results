# Blind Independent Audit (R1): `savicky-kucera-jair4989-maxdef-model-enum`

- **Auditor:** `@audit-1` (independent blind Pro audit; `notes/` not read prior to forming verdict)
- **Date:** 2026-12-28
- **Target:** Petr Savický and Petr Kučera, *Generating Models of a Matched Formula With a Polynomial Delay*, *Journal of Artificial Intelligence Research* **56** (2016), pp. 379–402 (`doi:10.1613/jair.4989`), §8 (*Conclusion and Directions for Further Research*, p. 400 / PDF p. 22).
- **Verdict:** **PASS (R1 — zero blocking defects; clean, complete, textbook-grade proof)**
- **Verification label:** `"written proof, internally audited"`

---

## 1. Audited Artifacts & Primary Source Verification

- **Verified target files (exact SHA-256):**
  - `targets/savicky-kucera-jair4989-maxdef-model-enum/TARGET.md`: `1ae4d0f86fea1bfcf7050fa7feb6dc34a23f5ca3990be7ae160160cc4f9cbc4e`
  - `targets/savicky-kucera-jair4989-maxdef-model-enum/PROOF.md`: `4ca50b80ff483e959429da3ca1415e97fbd8c06090d2708109edd688c9ac9665`
  - `targets/savicky-kucera-jair4989-maxdef-model-enum/verify.py`: `a9a8b88e7b3367290caff5bac833843d341c8e0f6ddd5c9365d626f28feac6ee`
- **Primary VoR PDF verified independently:** Downloaded from `https://www.jair.org/index.php/jair/article/download/11011/26171` (24 pp., printed pp. 379–402, exact SHA-256 `8d07872f09305ea86f7d1c629cc49989ad00829f33ec2e383f2c063265b11fc3`).
  - Checked verbatim: p. 379 copyright notice (`©2016 AI Access Foundation. All rights reserved.`), §1 (pp. 380–381, including Szeider 2003 $O(2^k n^3)$ SAT citation on p. 381), §2 (pp. 382–383, clause-as-set / no tautological literals, Theorem 2.1 Hall's Theorem), §3 (Definition 3.1, Theorem 3.3, p. 384), §4 (Corollary 4.4, Lemma 4.5, p. 387), §5 (Definition 5.2, Lemmas 5.5–5.6, Theorem 5.9, pp. 389–391), §6 (Lemma 6.1, Lemma 6.3, Corollary 6.4, pp. 393–395), and §8 (p. 400 verbatim open question matches `TARGET.md` L22 and `PROOF.md` L5 character for character).
- **External dependency transparency:** Szeider (2003, *COCOON*, LNCS 2697, pp. 548–558; 2004, *JCSS* **69**(4):656–674) $O(2^k n^3)$ SAT oracle is verified via Savický & Kučera (2016, p. 381) and scholarly summaries; `PROOF.md` §5 and `TARGET.md` honestly disclose that Szeider's full journal PDF was behind a paywall/interstitial and explicitly state Theorem 2's modularity in any $T_{\mathrm{SAT}}(k, n, L)$ oracle.

---

## 2. Section-by-Section Mathematical Audit

1. **§1 Preliminaries & Canonical Representation (`PROOF.md` L15–27):**
   - Exact alignment with Savický & Kučera (2016, §2): clauses have pairwise distinct variables (no tautologies), CNF is a set of clauses (deduplicated upon restriction), `FindPLS` runs in $O(\|\phi\|)$ time (Lemma 6.1) with unique reduced formula (Corollary 4.4), and AHU variable-length radix sort deduplicates sorted clauses in deterministic RAM time $O(n_0 + \|\psi\|)$ (and $O(n + \|\psi\|)$ after local variable re-indexing) without hashing.
2. **§2 Structural Theory of $k$-Critical Blocks (`PROOF.md` L31–101):**
   - **Lemma A (Hall characterization & pure-literal / unit-clause monotonicity):** All three parts verified airtight, including the $F = \emptyset$ boundary in Hall's theorem with $d$ dummy variables and the $\{\{l\}, \{\neg l\}\} \to \square$ empty-clause edge case in Lemma A(3).
   - **Lemma B (Submodularity & matching lock-in):** Closure of $k$-critical blocks under $\cap, \cup$ and complete lock-in of all $k$ unmatched clauses, all $B$-variables, and all external clauses in every maximum matching $M$ verified completely sound for all $k \ge 0$.
   - **Lemma C (Deficiency jump bound $\le k + 1$ & witness block):** Injective preimage accounting (handling both deduplication and empty-clause formation) gives $\delta^*(\psi[x = a]) \le k + 1$, with equality forcing a $k$-critical block $B \ni x$ whose limited clauses $C_\psi(B)$ omit the satisfied literal $p$. Verified completely sound.
   - **Theorem 1 ($k$-critical block dichotomy):** Minimal $k$-critical blocks $B_x$, uniqueness of $p_x$ (via $\delta_\psi(B_x \setminus \{x\}) = k + 1$), strict partial order $x \prec y \iff B_x \subsetneq B_y$ (sound even when $B_x = B_y$ for distinct $x \neq y$, since clauses containing $p_x$ lie outside $C_\psi(B_x)$ and hence match strictly outside $B_x$), downward induction showing $(l_n, \dots, l_1)$ is a pure literal sequence, and satisfaction of **all** clauses including all $k$ unmatched clauses (via Lemma B(2), every unmatched clause lies in $C_\psi(B_{x_r})$ for any $x_r \in \mathrm{var}(C)$) — verified completely airtight.
3. **§3 Class $\mathcal{U}_k$, Lemma D, and Theorem 2 (`PROOF.md` L103–138):**
   - **Lemma D:**
     - Case 1 ($\psi = \emptyset$): invokes Savický & Kučera Lemma 4.5 directly ($O(\|\phi\|)$).
     - Case 2 (unit clause $\{l\} \in \psi$): because pure-literal elimination only deletes clauses and never strips literals, $\{l\} \in \psi \subseteq \phi$, so $\square \in \phi[l = 0]$ (UNSAT), $\phi[l = 1]$ is SAT, $L$ commutes with $l = 1$ (deleting any irrelevant entries of $L$ gives a strict PLS extendable via `FindPLS` to the unique reduced formula of $\phi[l = 1]$ by Corollary 4.4), and Lemma A(2)–(3) keeps $\delta^* \le k$ ($O(\|\phi\|)$).
     - Case 3 (no pure literals, no unit clauses, no empty clause): Hopcroft–Karp runs in $O(\|\psi\| \sqrt{n})$ (at most $O(\sqrt{n})$ phases since $|M_{\max}| \le n$, each phase $O(\|\psi\|)$ since $|\psi|, n \le \|\psi\|$). For $k' < k$, Lemma C(1) permits any $x \in \mathrm{var}(\psi)$. For $k' = k$, Theorem 1 guarantees a splitting variable, and single-BFS augmenting-path testing from restricted matching $M'$ satisfies $|\psi[v = a]| - |M'| \le k + 1$ even under arbitrary deduplication order (dropping a satisfied/duplicate clause removes $1$ clause and $\le 1$ matched edge; deleting $v$ removes $\le 1$ matched edge), finding $x$ in $O(n \|\phi\|)$ time. For $k = 0$, both children are matched (zero SAT calls); for general $k$, two Szeider oracle calls take $O(2^k n^3)$ time. Verified completely sound.
   - **Theorem 2:** Preprocessing + DFS splitting tree over $\mathcal{U}_k$ maintains the invariant that every popped/descended node is satisfiable and in $\mathcal{U}_k$, reaches a 1-leaf in $\le n_0$ steps, partitions $T(\phi_0)$ across pairwise disjoint leaves (duplicate-free, complete), and achieves delay $O(n_0^2 \|\phi_0\| + 2^k n_0^4) \le O(2^{k_0} n_0^4)$ (verified: for any set-CNF with $k_0 = \delta^*(\phi_0)$, $|\phi_0| \le n_0 + k_0$ and $\|\phi_0\| \le n_0(n_0 + k_0) \le 2 \cdot 2^{k_0} n_0^2$ for all $n_0 \ge 1, k_0 \ge 0$), recovering $O(n_0^2 \|\phi_0\|)$ at $k = 0$. Space is $O(n_0^2 + \|\phi_0\|)$ for the enumeration wrapper (plus polynomial working space of the Szeider oracle, likewise $O(n_0^2 + \|\phi_0\|)$ under partial-assignment DFS). Verified completely sound.

---

## 3. Exact Verification Command & Independent Stress Tests

1. **Author's `verify.py`:**
   - Command: `.venv/bin/python -B -W error -u targets/savicky-kucera-jair4989-maxdef-model-enum/verify.py`
   - Exit status: `0`
   - Raw stdout:
     ```text
     AST_SELF_AUDIT=PASS nodes=5813 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] | GADGETS=14/14 RAND=400 CORE=100 BLOCK_CHECKED=289 MAX_K=4 CASES=(c1:411,c2:132,c3lt:19,c3eq:34,bfs:34) | ALL_CHECKS_PASSED
     ```
2. **Independent adversarial verification executed by `@audit-1`:**
   - Verified Lemma A(3) empty-clause boundary (`{l}` and `{\neg l}` simultaneously present), high-deficiency satisfiable set-CNF ($n = 3, |\phi| = 19, k = 16 > n$), and `1,500` random CNFs ($n \in [2, 6]$) testing Theorem 1's contrapositive and adversarial-order duplicate-clause matching restriction (`926` matched-copy-dropped duplicate collisions, forcing unmatched copies to be kept before matched copies): **0 failures** (`bfs_ok == exact_ok` on `100%` of cases).
