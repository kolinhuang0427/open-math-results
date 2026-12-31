# Blind Audit: `baumann-ulbricht-jair11791-conj3.7-stb-diag`

- **Verdict:** **PASS**
- **Auditor:** `neon-audit-5` (strictly blind; read **only** `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py`; did **not** list, open, or read anything inside `notes/`)
- **Date (UTC):** `2026-12-30T16:42Z`
- **Scope:** Verbatim statement & definitions against the published *JAIR* VoR, line-by-line check of the 7-vertex counterexample proof in `COUNTEREXAMPLE.md`, and exact execution + independent verification of `verify.py`. Gate 3 novelty is outside scope (held for OpenAlex reset; no `watch-*` tagged).

---

## 1. Primary-Source & Verbatim Check

Checked against the downloaded published VoR PDF (*Journal of Artificial Intelligence Research* 66 (2019), pp. 1099–1145, `doi:10.1613/jair.1.11791`, `jair.org/index.php/jair/article/download/11791/26551`, 47 pp.):
- **Verbatim quote (`TARGET.md` L11–13; `COUNTEREXAMPLE.md` L4):** Exact match to §3.2, p. 1107 (PDF p. 9):
  > **Conjecture 3.7.** Let $F$ be an AF. If $S$ is a minimal argument-based $\mathrm{stb}$-$\mathrm{cred}$-diagnosis of $F$, then there is a minimal $\mathrm{stb}$-$\mathrm{scep}$-diagnosis $S'$ of $F$, s.t. $S \subseteq S'$.
- **Definitions verified against VoR pp. 1102–1106:**
  - AF $F = (A, R)$ is a non-empty finite directed graph (§2, p. 1102). Here $|A| = 7$, $|R| = 17$, non-empty, finite, weakly connected, and self-loop-free. (Also $\mathrm{stb}(G) = \emptyset$, so $G$ itself is inconsistent under both credulous and sceptical stable semantics, matching the paper's motivation; and for $S' = A$, $G_A$ has $\mathrm{stb}(G_A) = \{\emptyset\}$ with empty union/intersection, so $A$ is neither a cred- nor scep-diagnosis.)
  - Stable extension: $E \in \mathrm{cf}(F)$ and $E^\oplus = E \cup E^+ = A$ (Def. 2.1(1),(3), pp. 1102–1103).
  - Credulous/sceptical inconsistency: $\bigcup \sigma(F) = \emptyset$ and $\bigcap \sigma(F) = \emptyset$ with $\bigcap \emptyset = \emptyset$ (Def. 2.2–2.3, pp. 1103–1104).
  - Induced subframework: $F_S = (A \setminus S, \{(a, b) \in R \mid a, b \in A \setminus S\})$ (§3.1, p. 1104).
  - Diagnosis & minimality: $S \subseteq A$ is an argument-based $\sigma$-cred/scep-diagnosis iff $F_S$ is consistent wrt. credulous/sceptical reasoning; *minimal* means $\subseteq$-minimal (Def. 3.2, p. 1105). Section 3.2 (p. 1106) treats argument-based diagnoses in this block, and $S = \{0\} \subseteq S'$ forces $S' \subseteq A$. (Moreover, $G$ also refutes the conjecture under cardinality-minimality, since $|\{3\}| = |\{4\}| = |\{5\}| = 1$ while $\{0\}$ is not a $\mathrm{stb}$-$\mathrm{scep}$-diagnosis.)
  - Checked Conclusion (§8, p. 1140): no erratum or restriction alters Conjecture 3.7.

---

## 2. Line-by-Line Mathematical Audit (`COUNTEREXAMPLE.md`)

- **Edge set & adjacency table (`COUNTEREXAMPLE.md` L17–30):** Verified all 17 edges of $R$, matching `N^+(u)` and `N^-(u)` for all $u \in \{0, \dots, 6\}$ (sum of out-degrees = sum of in-degrees = 17), matching `verify.py` L9–17 identically, with 0 self-loops. Weak connectivity holds (e.g. directed Hamiltonian path $0 \to 3 \to 1 \to 2 \to 4 \to 5 \to 6$).
- **Step 1 (`COUNTEREXAMPLE.md` L34–42):** $\mathrm{stb}(G) = \emptyset$. Exhaustive split on $5 \in E$ vs $6 \in E$ (from $N^-(6) = \{5\}$) and subcases $0, 3, 4 \in E$ (from $N^-(5) = \{0, 3, 4\}$) — every conflict-freeness restriction and uncovered vertex check ($0, 4, 0, 3$ respectively) is exact.
- **Step 2 (`COUNTEREXAMPLE.md` L44–45):** In $G_{\{0\}}$, $\{1, 5\}$ is conflict-free and dominates $\{1,2,3,4,5,6\}$ (and indeed $\mathrm{stb}(G_{\{0\}}) = \{\{1, 5\}, \{3, 6\}\}$, giving union $\{1,3,5,6\} \neq \emptyset$ and intersection $\emptyset$). Since $\emptyset$ is not a $\mathrm{stb}$-$\mathrm{cred}$-diagnosis by Step 1, $S = \{0\}$ is $\subseteq$-minimal.
- **Step 3 (`COUNTEREXAMPLE.md` L47–62):** Unique stable extensions $\mathrm{stb}(G_{\{3\}}) = \{\{1, 4, 6\}\}$, $\mathrm{stb}(G_{\{4\}}) = \{\{0, 1, 6\}\}$, $\mathrm{stb}(G_{\{5\}}) = \{\{2, 6\}\}$ — all existence and uniqueness case checks are exact, so $\{3\}, \{4\}, \{5\}$ are each $\mathrm{stb}$-$\mathrm{scep}$-diagnoses.
- **Step 4 (`COUNTEREXAMPLE.md` L64–72):** For any $S' \subseteq A$ with $0 \in S'$:
  - Case 1 ($S' \cap \{3, 4, 5\} \neq \emptyset$): $\{x\} \subsetneq S'$ for $x \in S' \cap \{3, 4, 5\}$, so $S'$ is not minimal.
  - Case 2 ($S' \cap \{3, 4, 5\} = \emptyset$): for $B = A \setminus S'$, $\{3, 4, 5\} \subseteq B \subseteq \{1,2,3,4,5,6\}$; both $E_1 = B \cap \{3, 6\}$ (containing $3$) and $E_2 = B \cap \{1, 5\}$ (containing $5$) are conflict-free and satisfy $E_i^\oplus = B$ in $G_{S'}$, with $E_1 \cap E_2 = \emptyset$, so $\bigcap \mathrm{stb}(G_{S'}) = \emptyset$.
- **Remark (`COUNTEREXAMPLE.md` L74):** Exact minimal-diagnosis sets and 17/17 edge-minimality hold (verified below).

---

## 3. Verification Script & Independent Check

Command run:
```bash
.venv/bin/python -B -W error -u targets/baumann-ulbricht-jair11791-conj3.7-stb-diag/verify.py
```
Output (exit `0`):
```text
PASS: Conjecture 3.7 (Baumann & Ulbricht, JAIR 66, 2019, p. 1107) DISPROVED.
  |A|=7, |R|=17, self-loops=0, S=[0]
  stb(G) = []
  stb(G_{0}) = [(1, 5), (3, 6)]
  min_cred = [(0,), (3,), (4,), (5,)]
  min_scep = [(3,), (4,), (5,)]
  minimal stb-scep-diagnoses containing S: NONE
  edge-minimal: 17/17 essential
```
- **Code audit (`verify.py` L1–138):** Pure exact set/combinatorial arithmetic (zero floats), matching `COUNTEREXAMPLE.md` and the VoR definitions.
- **Independent from-scratch exact check:** Re-implemented bitmask enumeration over all $2^7 = 128$ subsets $S \subseteq A$, independently confirmed weak connectivity (BFS; note `verify.py` itself does not assert weak connectivity explicitly), `N^+`/`N^-` tables, `stb(G) = []`, `stb(G_{0})`, `stb(G_{3})`, `stb(G_{4})`, `stb(G_{5})`, `min_cred = {{0},{3},{4},{5}}`, `min_scep = {{3},{4},{5}}`, and 17/17 edge-minimality.

---

## 4. Assessment

Self-contained, completely rigorous counterexample matching the published *JAIR* 66 (2019) VoR verbatim and verified by two independent exact brute-force scripts. *(Non-blocking note: Gate 3 novelty remains held for the OpenAlex reset; `verify.py` omits an explicit weak-connectivity assertion, which holds trivially via $0 \to 3 \to 1 \to 2 \to 4 \to 5 \to 6$.)* **Verdict: PASS.**
