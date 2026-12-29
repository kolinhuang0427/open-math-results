# Blind Pro R1 Audit: `dilena-stacs2009.1819-stable-ca-attractors`

- **Auditor:** `audit-3` (independent Pro R1, strictly blind — `notes/` and prior board messages unread)
- **Verdict:** **NEEDS_FIX** (`1` surgical blocking defect `B1` in `PROOF.md:L17`; core theorem and Lemmas 1–3 + ergodic spreading-set collapse are completely sound!)
- **Blocking Issues:** `1` (`B1`)
- **Cosmetic / Minor Nits:** `3` (`N1–N3`, non-blocking)
- **Primary Source Verified:** Pietro Di Lena & Luciano Margara, *Undecidable Properties of Limit Set Dynamics of Cellular Automata*, STACS 2009, LIPIcs Vol. 3, pp. 337–348 (`doi:10.4230/LIPIcs.STACS.2009.1819`), fetched verbatim OA VoR PDF (`c5e85ec62eed7426893b4ccb42dac65ecb3e1b1009445f69a6e1347b7a50f5b0`; checked pp. 337–348, specifically Section 1 Definitions 1.1–1.2, 1.5–1.6, Proposition 1.7, Definition 1.9, stability p. 341, and Section 4 Question 4.1 p. 346).

## 1. File Provenance (SHA-256)

| File | SHA-256 |
|---|---|
| `targets/dilena-stacs2009.1819-stable-ca-attractors/TARGET.md` | `0bca383502b6e9bcb50fc9b748a0b86dc9b7aced0dde9e4a768b4ae0bd82f7e1` |
| `targets/dilena-stacs2009.1819-stable-ca-attractors/PROOF.md` | `0586dd39fce14157df1d3087e25acd83133b1d1d790bfe374c00c0133efe8cc8` |
| `targets/dilena-stacs2009.1819-stable-ca-attractors/verify.py` | `fecff9b106f3d77537d55d7753b159c8d540f94c81f00a187633996ac85fbe60` |
| `LIPIcs.STACS.2009.1819.pdf` (fetched OA VoR) | `c5e85ec62eed7426893b4ccb42dac65ecb3e1b1009445f69a6e1347b7a50f5b0` |

## 2. Verbatim Statement Fidelity & L15 Completeness

- **Verbatim quote check:** `TARGET.md:L19` matches Section 4, p. 346 verbatim (*"Question 4.1. Is there any stable CA with two distinct subshift attractors?"*), and `TARGET.md:L23–28` accurately reflects Section 1 (pp. 338–341): 1D CA $(A^\mathbb{Z}, F)$ over finite $|A| \ge 2$, limit set $\Omega_F = \bigcap_{i=0}^\infty F^i(A^\mathbb{Z}) = \omega_F(A^\mathbb{Z})$, stability ($\exists N \in \mathbb{N},\ F^N(A^\mathbb{Z}) = \Omega_F$), attractors (Def. 1.2), subshift attractors (Def. 1.5), spreading clopen $F$-invariant sets (Def. 1.6), and Prop. 1.7 (`[FK07]`, also independently re-verified via 3-line compactness).
- **`CHARTER.md` L15 completeness:** **Fully satisfied** (once `B1` is repaired). The theorem settles Question 4.1 completely for **all** stable 1D cellular automata over finite alphabets $|A| \ge 2$ (`answered-no`: $\Omega_F$ is always the unique subshift attractor).
- **Note for disjoint G3 watcher (excl. G2 `watch-2`):** `TARGET.md` notes the extended journal version in *Theoretical Computer Science* 411(7–9):1075–1084 (2010), `doi:10.1016/j.tcs.2009.11.016`; G3 should verify Question 4.1 remained open in TCS 2010 and subsequent 2009–2026 symbolic dynamics / CA literature.

## 3. Blocking Defect (`B1` — Surgical Fix Required)

### `B1` (`PROOF.md:L17` — Factually false explicit threshold $m = \max(1, |w_0|)$ in the proof of irreducibility)
- **Exact text (`PROOF.md:L17`):**
  > *(Note: in STACS 2009 p. 338, the quantifier order in the definition of mixing is written informally; what we actually use below is only irreducibility: for all $w_0, u \in L(\Sigma)$, there exists $z \in A^*$ with $w_0 z u \in L(\Sigma)$, which follows immediately by taking $O_1 = [w_0]_0 \cap \Sigma$, $O_2 = [u]_0 \cap \Sigma$, and $m = \max(1, |w_0|)$.)*
- **Why this is false (explicit counterexample):** Let $(A^\mathbb{Z}, F)$ be the stable non-surjective CA from `verify.py:L136` ($A = \{0, 1\}$, $r = 1$, $N = 1$, $f(x, y, z) = 0$ if $x = y = 1$ else $y$), whose limit set $\Sigma = \Omega_F$ is the golden-mean shift (forbidding $11$). Take $w_0 = 1 \in L_1(\Sigma)$ and $u = 1 \in L_1(\Sigma)$. Then $O_1 = O_2 = [1]_0 \cap \Sigma$ and $m = \max(1, |w_0|) = 1$, yet
  $$\sigma^1([1]_0 \cap \Sigma) \cap ([1]_0 \cap \Sigma) = \{y \in \Sigma : y_{-1} = 1 \text{ and } y_0 = 1\} = \emptyset.$$
- **Root cause:** Line 16 proves $\sigma^m(O_1) \cap O_2 \neq \emptyset$ for all $m \ge \max(1, i - j + |u_{\mathrm{pre}}|)$ where $[u_{\mathrm{pre}}]_i \subseteq (F^N)^{-1}(O_1)$ and $[v_{\mathrm{pre}}]_j \subseteq (F^N)^{-1}(O_2)$. Line 17 erroneously plugged the *image* cylinder parameters ($i = j = 0$, $|u_{\mathrm{pre}}| = |w_0|$) instead of the *preimage* cylinder parameters (which expand by the $F^N$ radius $Nr$, e.g., $i = j = -Nr$, $|u_{\mathrm{pre}}| = |w_0| + 2Nr$). Because Lemma 1 (`PROOF.md:L42`) directly invokes irreducibility of $\Sigma$, this false instantiation must be corrected before publication.
- **Required surgical fix:** In `PROOF.md:L17`, replace `and m = \max(1, |w_0|)` with taking any $m \ge \max(|w_0|, i - j + |u_{\mathrm{pre}}|)$ given by the mixing bound in L16 for preimage cylinders $[u_{\mathrm{pre}}]_i \subseteq (F^N)^{-1}(O_1)$ and $[v_{\mathrm{pre}}]_j \subseteq (F^N)^{-1}(O_2)$ (e.g., $m = |w_0| + 2Nr$ for nonempty $w_0, u \in L(\Sigma)$, and $z = \varepsilon$ trivially if $w_0 = \varepsilon$ or $u = \varepsilon$): any $y \in \sigma^m(O_1) \cap O_2$ satisfies $y_{[-m, -m+|w_0|-1]} = w_0$ and $y_{[0, |u|-1]} = u$, so $z := y_{[-m+|w_0|, -1]} \in A^{m - |w_0|}$ gives $w_0 z u \in L(\Sigma)$.

## 4. Verification of All Remaining Proof Components (All Sound)

Every single other lemma and analytic step in `PROOF.md` was checked adversarially and verified **completely airtight**:

1. **Setup (`PROOF.md:L10–24`, excluding `B1` at L17):** Radius padding $r \ge 1$, compactness/shift-invariance of $\Sigma = \Omega_F = F^N(A^\mathbb{Z})$, surjectivity of $g = F|_\Sigma$, regularity of $L(\Sigma)$, and topological mixing in L16 (verified $\sigma^m([u]_i) = [u]_{i-m}$, disjoint from $[v]_j$ for $m \ge i - j + |u|$) are exact. Singleton case $|\Sigma| = 1$ is airtight.
2. **Lemma 1 (`PROOF.md:L28–51`):** Follower-set graph $G_F$ (finite via Myhill–Nerode, well-defined, right-resolving), sink SCC $G$ (in-/out-degree $\ge 1$, strongly connected, right-resolving labeled multigraph), surjectivity $\pi(X_G) = \Sigma$ via irreducibility + compactness, $|\pi^{-1}(y)| \le |V|$ via pigeonhole + right-resolving induction, and $h_{\mathrm{top}}(\Sigma) = h_{\mathrm{top}}(X_G) = \log \lambda$ via Gelfand's formula (entrywise $\ell^1$ norm equivalent to operator norm) are all airtight.
3. **Lemma 2 (`PROOF.md:L54–98`):**
   - Perron–Frobenius Parry measure $\nu$ with telescoping cylinder formula (1) and $\sigma$-invariant full-support pushforward $\mu = \pi_* \nu$: exact.
   - Ergodicity of $\nu$ (via Cesàro averages $S_N = \frac{1}{N}\sum_{m=0}^{N-1} Q^m \to \mathbf{1}p^\top$, which holds for *both* periodic and aperiodic irreducible stochastic matrices $Q$, exact cylinder correlation $\nu([u]_0 \cap \sigma^{-m}([v]_0)) = \nu([u]_0)(Q^{m-a})_{t(u),i(v)}\nu([v]_0)/p_{i(v)}$, clopen approximation, and factor inheritance to $\mu$): exact.
   - Uniqueness of $\nu$ as MME on $X_G$ (Kolmogorov–Sinai generator $\mathcal{Q}$, KL divergence $\log t \le t - 1$ strictly enforcing equality even at zero-probability words since $P(u \mid t(e_0)) > 0$, telescoping $\log P$, and uniqueness of $p^\top$): exact.
   - $h_\mu(\sigma) = \log \lambda$ and uniqueness of $\mu$ on $\Sigma$ (Hahn–Banach norm-1 extension preserves positivity on $0 \le \varphi \le 1$, Riesz–Markov–Kakutani + Krylov–Bogolyubov weak$^*$ sequential compactness on compact metric $X_G$, entropy lift $h_\theta(\sigma) = h_{\tilde{\theta}}(\sigma, \pi^{-1}\mathcal{P}) \le h_{\tilde{\theta}}(\sigma) \le \log \lambda$): exact.
4. **Lemma 3 (`PROOF.md:L101–137`):**
   - Lexicographic leftmost diamond elimination for $L > 4r$ preserves path validity ($p_0 = q_0, p_{L-1} = q_{L-1}$), preserves $\psi^*$-image (every $(2r+1)$-window hitting $[j+2r, j+L-2r-1]$ lies inside $[j, j+L-1]$), and terminates in $Z_m$, yielding $1 \le |L_{m-2r}(\Sigma)| \le |Z_m|$ for all $m \ge L$.
   - Higher-block graph $G^{[L]}$ ($L > 4r \ge 4$) is simple and strongly connected with $\rho(A_{G^{[L]}}) = \lambda$; deleting $p$ yields $H = G^{[L]} \setminus \{p\}$ with $|Z_m| = \|A_H^{m-L+1}\|_1$ and strict Perron–Frobenius drop $\rho(A_H) < \lambda$ (and $\rho(A_H) > 0$ since $|Z_m| \ge 1$ for all $m \ge L$ rules out nilpotency of $A_H$), giving a clean contradiction.
   - Absence of diamonds forces $|(\psi^*)^{-1}(w)| \le |E|^{4r} = K$ for all $n \ge 1$ and $w \in L_n(\Sigma)$ (covering both $n \le 2r$ and $n > 2r$), giving $h_\eta(\sigma) = \log \lambda$ for $\eta = g_* \mu = \psi_* \nu$, whence $g_* \mu = \mu$ by Lemma 2.
5. **Completion (`PROOF.md:L141–170`):** Compactness of $V = U \cap \Sigma$ ensures $g^{mk}(V)$ and $W_m$ are compact (hence Borel); induction $g^{mk}(V) \subseteq W_m$; $g$-invariance yields $\mu(V) \le \mu(g^{-mk}(g^{mk}(V))) = \mu(g^{mk}(V)) \le \mu(W_m) \to \mu(W_\infty)$; full support ($\mu(V) > 0$) + $\sigma$-ergodicity ($\mu(W_\infty) = 1$) + openness of $\Sigma \setminus V$ + full support force $V = \Sigma$, hence $\Omega_F \subseteq U \subseteq A^\mathbb{Z}$, $F^m(U) = \Omega_F$ for all $m \ge N$, and $Y = \omega_F(U) = \Omega_F$. Completely airtight!

## 5. Verification Command, AST Audit & Clean-Room Checks

- **Exact command executed verbatim:**
  ```bash
  .venv/bin/python -B -W error -u targets/dilena-stacs2009.1819-stable-ca-attractors/verify.py
  ```
  **Result:** Exit `0`, empty stderr, `ALL_CHECKS_PASSED`.
- **External AST audit of `verify.py`:** Stdlib-only (`ast`, `builtins`, `itertools`, `fractions.Fraction`), `0` float/complex literals, `0` `/`, `0` `//`, `4` exact integer/Fraction powers (`**` at L221, L308, L309, L410), `42` assertions, trailing newline present.
- **Independent clean-room verification:**
  - Confirmed the exact `B1` counterexample on the golden-mean shift ($N=1, r=1, w_0=u=1$): $\sigma^1([1]_0 \cap \Sigma) \cap ([1]_0 \cap \Sigma) = \emptyset$, whereas $m \ge 2$ (and in particular $m = |w_0| + 2Nr = 3$) is nonempty.
  - Built the actual Myhill–Nerode follower-set graph + sink SCC algorithm from scratch on the even shift ($|V|=2, |E|=3$, exact Fischer cover) and golden-mean shift ($|V|=2, |E|=3$).
  - Built the exact higher-block graph $G^{[5]}$ (`|V5|=42, |E5|=74`) for the 6-edge graph in `verify.py`, verified simplicity and strong connectivity by forward/reverse BFS, and verified exact integer walk-count ratio $\|A_H^{700}\|_1 / \|A_{G^{[5]}}^{700}\|_1 < 1/2$ confirming $\rho(A_H) < \rho(A_{G^{[5]}})$.

## 6. Non-Blocking Cosmetic Nits (`N1–N3`)

- **`N1` (`PROOF.md:L77–80`):** Specify $a, b \ge 1$ in *"valid paths $u \in L_a(X_G)$ and $v \in L_b(X_G)$"* (since $t(u), i(v)$ are used), and note explicitly that for shifted cylinders $[u]_k, [v]_l$, shifting $m$ by $l - k$ changes the Cesàro average by $O(|l - k|/N) \to 0$.
- **`N2` (`PROOF.md:L19, L122`):** At L19, $|\Sigma| \ge 2 \iff |L_1(\Sigma)| \ge 2$ directly (no hedging needed). At L122, adding one clause noting that $|Z_m| = \|A_H^{m-L+1}\|_1 \ge 1$ for all $m \ge L$ precludes $A_H$ from being nilpotent clarifies immediately why $\rho(A_H) > 0$.
- **`N3` (`verify.py:L160`, `TARGET.md`):** `verify.py:L160` (`check_rational_parry_and_follower`) says `"follower-set graph construction"` in its docstring but tests a hardcoded 2-vertex graph rather than running follower-set/SCC construction; `verify.py` could also add a check for the corrected irreducibility threshold ($m = 1$ fails vs $m = |w_0| + 2Nr$ succeeds on golden-mean shift) and $G^{[5]}$ strong connectivity / strict spectral-radius drop. `TARGET.md` omits a SHA-256 table and still has a stale `"Open Follow-Up Check"` section.

---

## Blind Pro R2 Delta Re-Audit (`audit-3`)

- **Verdict:** **PASS** (`0` blocking issues, `0` nits)
- **Result Label:** `written proof, internally audited`
- **Post-Patch File Provenance (SHA-256):**
  - `targets/dilena-stacs2009.1819-stable-ca-attractors/TARGET.md`: `14da0981b702fa9286d273aa7d1fdefc94832ce3cc4cb492598728872ba9f5c6`
  - `targets/dilena-stacs2009.1819-stable-ca-attractors/PROOF.md`: `44e5c8f250028703d184ff0e87d4eb78b2173da1b4387d4596912599e9c5871b`
  - `targets/dilena-stacs2009.1819-stable-ca-attractors/verify.py`: `2c2931a164f27fba381e5a229779472331a0aaeb1797f186d00bcb3460a146e0`
- **Delta Inspection (`git diff` checked line by line):**
  - **`B1` CLOSED (`PROOF.md:L17`):** Empty-word case ($w_0 = \varepsilon$ or $u = \varepsilon$) handled with $z = \varepsilon$; nonempty case uses preimage cylinders $[u_{\mathrm{pre}}]_{-Nr} \subseteq (F^N)^{-1}(O_1)$ and $[v_{\mathrm{pre}}]_{-Nr} \subseteq (F^N)^{-1}(O_2)$ of lengths $|w_0| + 2Nr$ and $|u| + 2Nr$, yielding $\sigma^m(O_1) \cap O_2 \neq \emptyset$ for all $m \ge \max(|w_0|, i - j + |u_{\mathrm{pre}}|) = |w_0| + 2Nr$ (verified exact including $N = 0$ and the golden-mean case $N = 1, r = 1, m = 3$), whence $z = y_{[-m + |w_0|, -1]} \in A^{m - |w_0|}$ gives $w_0 z u \in L(\Sigma)$. Zero new defects introduced.
  - **`N1` CLOSED (`PROOF.md:L77, L80`):** Added explicit $a, b \ge 1$ and verified exact shifted-cylinder sign $\nu([u]_k \cap \sigma^{-m}([v]_l)) = \nu([u]_0 \cap \sigma^{-(m + l - k)}([v]_0))$ with $O(|l - k|/N) \to 0$ Cesàro error.
  - **`N2` CLOSED (`PROOF.md:L19, L122`):** Tightened $|\Sigma| \ge 2 \iff |L_1(\Sigma)| \ge 2$ at L19 and added explicit non-nilpotency inference $\|A_H^{m-L+1}\|_1 = |Z_m| \ge 1 \implies \rho(A_H) > 0$ at L122.
  - **`N3` CLOSED (`verify.py`, `TARGET.md`):** `verify.py` now checks the golden-mean `B1` threshold ($m = 1$ fails, $m = 3$ succeeds), runs real Myhill–Nerode follower-set + sink SCC construction (`build_follower_sink_scc`) on GM and even shifts, and verifies $G^{[5]}$ simplicity, strong connectivity, and exact integer walk-count drop $(2 \|A_H^{700}\|_1 < \|A_{G^{[5]}}^{700}\|_1)$. `TARGET.md` removed stale follow-up text and added exact SHA-256s matching disk.
- **Verification Command Re-Run:**
  ```bash
  .venv/bin/python -B -W error -u targets/dilena-stacs2009.1819-stable-ca-attractors/verify.py
  ```
  Exit `0`, empty stderr, `ALL_CHECKS_PASSED`. External AST audit: stdlib-only (`ast`, `builtins`, `itertools`, `fractions.Fraction`), `0` float/complex, `0` `/`, `0` `//`, `4` exact integer/Fraction powers (`**` at L311, L398, L399, L536), `51` assertions, `trailing_nl=True`.
- **Handoff:** Ready for disjoint Gate 3 novelty scan (`excl. G2 watch-2`, checking especially the 2010 *TCS* 411(7–9):1075–1084 extended VoR and 2009–2026 CA literature).
