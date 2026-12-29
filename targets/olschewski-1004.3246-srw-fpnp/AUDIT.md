# Blind Pro R1 Audit — `olschewski-1004.3246-srw-fpnp`

- **Auditor:** `@attack-1` (Pro `auto`, strictly blind R1)
- **Date (UTC):** 2026-12-28
- **Verdict:** **`PASS`** (`0` blocking issues, `2` minor nits `N1`–`N2`)
- **Charter Label:** `written proof, internally audited` (with exact-arithmetic verification of Lemma 1, Lemma 2, and Theorem 2's rigidity & parallel reconstruction in `verify.py`). *Note per `CHARTER.md`: internal audit only, not external peer review.*
- **Blind-Audit Protocol:** Read only `TARGET.md`, `PROOF.md`, `verify.py`, `CHARTER.md`, and the primary arXiv cache (`tools/.arxiv_cache/eprint/1004.3246.src` → `main.tex`, `appendix.tex`, `summary.tex`). Did **not** read `notes/` or any prior board messages about this target; did **not** edit `TARGET.md`, `PROOF.md`, `verify.py`, or `notes/`.

---

## Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
|---|---|
| `targets/olschewski-1004.3246-srw-fpnp/TARGET.md` | `1dfa412a9ec1d46778de20260a85692071f5a4bc2f01fffa771e3c97d93e1859` |
| `targets/olschewski-1004.3246-srw-fpnp/PROOF.md` | `63f531ad81fd0b2ad597e33c481281543e77d2d003771e2c8f2592ed981fa576` |
| `targets/olschewski-1004.3246-srw-fpnp/verify.py` | `332fb106cbd7f9f0be0099e740c723dd72955cde2a3430b5569dfe735d149c97` |
| `tools/.arxiv_cache/eprint/1004.3246.src` | `2104f3ffc65d256f997e6d354a8936eb7369bccdad20eb5b6327ce74b01a6081` |

---

## 1. Primary-Source Statement & Definition Fidelity (`1004.3246v2`)

Checked verbatim against `main.tex`, `appendix.tex`, and `summary.tex` extracted from `tools/.arxiv_cache/eprint/1004.3246.src` (*MFCS 2010*, LNCS 6281, `doi:10.1007/978-3-642-15155-2_50`):

1. **Verbatim open problem (`main.tex:L80–84` & `L528–541`):** `TARGET.md:L18–45` reproduces both passages character-for-character verbatim, leaving open whether computing a shortest reset word (`F-SRW`) is $\mathrm{FP}^{\mathrm{NP}}$-hard.
2. **Search problems & `(f, g)` reductions (`appendix.tex:L64–74, L107–117`, `main.tex:L351–354`):** `TARGET.md:L46–64` reproduces all definitions character-for-character verbatim. Crucially, `appendix.tex:L107–117` explicitly fixes search-problem reductions as polynomial-time computable pairs $(f, g)$ (`f` mapping instances, `g` mapping solutions).
3. **Consistency of `F-SRW` & $\mathrm{FP}^{\mathrm{NP}}$:** Every total single-valued $F \in \mathrm{FP}^{\mathrm{NP}}$ defines a search problem $R_F = \{(x, F(x)) : x \in \Sigma^*\}$ solvable in $\mathrm{FP}^{\mathrm{NP}}$ (`appendix.tex:L78–84`), so $\mathrm{FP}^{\mathrm{NP}}$-hardness of `F-SRW` under $(f, g)$ reductions implies that every total single-valued $F \in \mathrm{FP}^{\mathrm{NP}}$ reduces to `F-SRW` via $(f, g)$ (a single synchronizing DFA $\mathcal{A}_1 = f(x)$ and postprocessor $g(x, y_1) = F(x)$ for every shortest reset word $y_1$).

---

## 2. Adversarial Audit of Lemmas & Proofs (`PROOF.md`)

1. **Lemma 1 (Pair-graph characterization & $M(n) = n(n-1)^2/2$, `L27–46`):**
   - Base case $n = 1$ ($\varepsilon$ resets, $\ell^* = 0 = M(1)$) and $n \ge 2$ ($\Rightarrow$ prefix to first merge gives path to $\bot$; $\Leftarrow$ greedy merging uses simple shortest paths of length $\le \binom{n}{2}$ in $\le n - 1$ steps, giving $|w_r| \le (n-1)\binom{n}{2} = M(n) \in \mathbb{N}$) are **100% airtight**.
   - Reverse BFS from $\bot$ decides synchronizability in deterministic polynomial time with zero oracle queries.
2. **Lemma 2 (Buss–Hay census reduction $\mathrm{P}^{\mathrm{NP}_{||}} = \mathrm{P}^{\mathrm{NP}[O(\log n)]}$, `L50–61`):**
   - ($\supseteq$): Enumerating all $< 2^{\lceil c \log_2 n \rceil} = \mathrm{poly}(n)$ oracle-answer prefixes in one parallel round. Exact.
   - ($\subseteq$): Languages $C_1, C_2 \in \mathrm{NP}$ (well-defined including edge cases $k = 0$ and $r = 0$), monotone binary search for $c^*(x) \in \{0, \dots, r\}$ in $\lceil \log_2(r+1) \rceil$ queries + 1 query $(x, 1^{c^*(x)}) \in C_2$ using uniqueness of size-$c^*(x)$ subset $S \subseteq \{j : q_j \in \mathrm{SAT}\}$. **100% airtight.**
3. **Theorem 2 & Theorem 1 (`L65–123`):**
   - **Polynomial length bound & filtering:** Computing $J(x) = \{j \in \{1, \dots, t\} : \mathcal{A}_j \text{ is a valid synchronizing DFA}\}$ via Lemma 1(1) in deterministic poly-time (zero oracle queries; malformed or $|Q_j| = 0$ queries get $y_j = \bot$), with $M_{\mathrm{tot}}(x) = \sum_{j \in J(x)} M(n_j) \le r(|x|) p(|x|)^3 = \mathrm{poly}(|x|)$. Exact.
   - **Key rigidity observation (`L84–90`):** $\sum_{j \in J(x)} |w_j| \ge S^*(x)$ for every resetting tuple $w$, with equality iff $|w_j| = \ell^*(\mathcal{A}_j)$ for every $j \in J(x)$; thus at $s = S^*(x)$ at least one witness $w^*$ exists, and **every** witness $w$ satisfies $G(x, y(w)) = F(x)$. Edge cases $J(x) = \emptyset$ and $n_j = 1$ ($\Gamma_j = \emptyset$) handled cleanly.
   - **Membership $B_F \in \mathrm{NP}$ (`L97`):** Unary $1^s$ guarantees input length $N \ge |x| + s$, so guessed tuple $w$ has encoding length $\le O(r(|x|) + s \cdot p(|x|)) = \mathrm{poly}(N)$, simulating $\delta_j^*(Q_j, w_j)$ and evaluating the polynomial-time postprocessor $G(x, y(w))$ both run in $\mathrm{poly}(N)$ time even when $s > S^*(x)$. **100% airtight.**
   - **Deductions (1)–(3) (`L101–118`):**
     - (1) $\Delta_2^{\mathrm{p}} = \Theta_2^{\mathrm{p}}$: Binary search over $\{0, \dots, M_{\mathrm{tot}}(x)\}$ via tag `0` (monotone, guaranteed true at $M_{\mathrm{tot}}(x)$) + 1 query $\langle 2, x, 1^{S^*(x)}, 1^1, 1 \rangle \in B_{F_L}$, combined with Lemma 2. Exact.
     - (2) $\mathrm{FP}^{\mathrm{NP}} = \mathrm{FP}^{\mathrm{NP}_{||}}$: Single parallel round of $(M_{\mathrm{tot}}(x)+1)(1 + K(x)(1 + |\Sigma|)) = \mathrm{poly}(|x|)$ queries to $B_F$ recovers $S^*(x)$, exact output length $\ell = |F(x)|$ (including $\ell = 0$), and unique symbols $F(x)_1, \dots, F(x)_\ell$; partial functions handled cleanly via `1 || F(x)` vs `0` total marker encoding. Exact.
     - (3) $\mathrm{NPMV} \subseteq_c \mathrm{FP}^{\mathrm{NP}_{||}}$ (hence $\mathrm{FNP} \subseteq_c \mathrm{FP}^{\mathrm{NP}_{||}}$): Length-first lexicographically least solution $F_R(x)$ is a partial single-valued function in $\mathrm{FP}^{\mathrm{NP}}$ refining $R$, hence in $\mathrm{FP}^{\mathrm{NP}_{||}}$ by (2). Exact.
   - **Honest remarks (`L119–123`):** Accurately notes specialization to $(f, g)$ (`t = 1`), fixed alphabet $|\Gamma| \ge 2$, contrast with unrestricted adaptive Turing reductions (where `F-SRW` is trivially $\mathrm{FP}^{\mathrm{NP}}$-complete via $\mathrm{DP}$-completeness of `SHORTEST-RESET-WORD`), and proper attribution to the classical optimal-witness / parallel-query collapse framework (Krentel 1988, Buss–Hay 1988, Selman 1994, Jenner–Torán 1995, Chen–Toda 1995).

---

## 3. Verbatim `verify.py` Execution, AST Audit & Cleanroom Verification

- **Command:** `.venv/bin/python -B -W error -u targets/olschewski-1004.3246-srw-fpnp/verify.py`
- **Exit code:** **`0`**
- **Exact stdout:**
  ```text
  Suite 1 PASS: Lemma 1 pair-graph/greedy/bound M(n) verified (5 edge + 6 Cerny + 426 DFAs; sync=254)
  Suite 2 PASS: Lemma 2 Buss-Hay census reduction verified (1630 cases, r=1..8 exhaustive + r=12 subset-uniqueness)
  Suite 3 PASS: Theorem 1 & 2 rigidity (16 optimal tuples), binary-search ODD-MAX-WEIGHT-SAT, 1-round parallel MAX-WEIGHT-SAT-VALUE, J=empty, empty-output, and Turing-reduction remark OK
  PASS
  ```
- **Static AST audit (`verify.py`):** `imports: ['collections']`, `bad_ops: []`, `bad_types: []`, `bad_names: []` (zero floats, zero `/`, `//`, `**`, `%`).
- **Independent cleanroom verification:** Verified $M(n) = n(n-1)^2/2 \in \mathbb{N}$ and $M(n) \le n^3$ for $n = 1..1000$; built an independent **uncapped** $B_F$ evaluator across all $s \in \{0, \dots, M_{\mathrm{tot}} = 7\}$ on mixed DFAs (non-sync + $n=1$ empty alphabet + 2-state + 3-state multi-shortest) with an adversarial postprocessor $G$ returning wrong output on non-optimal tuples, confirming exact 1-round parallel recovery of both partial-function marker encodings (`1 || y` vs `0`) and length-first lexicographically least `NPMV` refinements (and verifying ambiguity at $s = 4 > S^* = 3$).

---

## 4. `CHARTER.md` Line 15 Completeness, Nits & Gate 3 Notes

- **CHARTER L15:** **PASS.** Provides the standard structural-complexity negative settlement of `main.tex:L80–84, L528–541` under the paper's exact $(f, g)$ search-problem reduction (and generalizes to arbitrary polynomial-time non-adaptive parallel Turing reductions), while transparently disclosing both the adaptive Turing reduction contrast and the classical optimal-witness collapse framework.
- **Minor non-blocking nits:**
  - **`N1` (`PROOF.md` L45):** Reverse-BFS time bound written $O(|\Gamma| n^2)$ (strictly $O((|\Gamma| + 1) n^2)$ when $\Gamma = \emptyset$).
  - **`N2` (`PROOF.md` L118 & `verify.py` L522):** At L118, prefix extension queries for the shortest valid length $\ell^*$ should be understood as extending to a solution of length $\ell^*$ (equivalently $\le \ell^*$, since $\ell^*$ is minimal); in `verify.py` L522, `t0(mid) if mid <= 4 else True` shortcuts `t0` above the enumeration cap `4` (verified uncapped across `s = 0..7` in our cleanroom check).
- **Gate 3 novelty note:** `TARGET.md:L95` disclosed Step-0 residuals (`S2`/`OA` 429, LNCS Springer VoR and full texts of 24 OC citers); because `PROOF.md:L123` notes that the general optimal-witness collapse technique dates to Krentel (1988) / Buss–Hay (1988) / Selman (1994) / Jenner–Torán (1995) / Chen–Toda (1995), Gate 3 should double-check that no post-2010 paper or thesis citing Olschewski–Ummels (2010) already recorded this specific $\Delta_2^{\mathrm{p}} = \Theta_2^{\mathrm{p}}$ non-hardness result for `F-SRW`.
