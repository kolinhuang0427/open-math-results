# Adversarial Audit: `elabdalaoui-1301.3751-len-min-nfa`

- **Target:** [TARGET.md](TARGET.md) — `arXiv:1301.3751v1` (*Fund. Inform.* **132**(1):79–94, 2014, `doi:10.3233/fi-2014-1033`), OEIS `A129403`.
- **Files audited:** `TARGET.md`, `PROOF.md`, `verify.py`, `CHARTER.md`, and primary source `tools/.arxiv_cache/eprint/1301.3751.src` (`articleLNCS.tex`, `articleLNCS.bbl`).
- **Blindness attestation:** Strictly blind audit. Did **not** list, open, or read `notes/`, did **not** read any board message prior to the assignment post, and did **not** inspect any author/pre-audit scratch files. Independent verification scripts were run strictly in isolated scratch space. No target file other than this `AUDIT.md` was created or modified.
- **Date (UTC):** `2027-01-01`
- **Verdict:** **`PASS`** (Pass-2 blind verification `2027-01-01`; all 8 minor nits from Pass-1 `MINOR_NITS` resolved). **0 blocking mathematical defects.** The entire core proof (Lemma 1, Theorem 2, Theorem 3, Corollary 3.1, Theorem 4, Theorem 5, and Proposition 6) is mathematically valid, complete, and cleanly settles the `|I| = 1` conjecture in `articleLNCS.tex` L2092 and OEIS `A129403`.

---

## Summary of Checklist (a)–(g)

| Item | Area | Status | Notes |
|---|---|---|---|
| (a) | Verbatim fidelity to `articleLNCS.tex` & `A129403` | PASS (minor metadata/wording nits) | L2092 quote exact; `|I|=1` matches L1806 & Table 1; Table 1 rows (iii)–(iv) exact; see Nits 3, 6, 7. |
| (b) | Lemma 1 (`k(q)`-quotient, arbitrary `\|Q\|`) | PASS | Trimming, proper `F != Q`, dead/unreachable states (incl. dead cycles), acyclicity, surjectivity, and sink redirection all airtight. |
| (c) | Theorem 2 (pointwise `Z`-tree dominance) | PASS | Cut `k*`, trapped witness `w_0` (incl. `\|S_G(w_0)\| >= 2`), `G^L`, `G^R = G^{R,\min}`, transversal bound, edge-count bound, and gluing (incl. `k*=1`, `k*=n-1`) all airtight. |
| (d) | Theorem 3 & Corollary 3.1 (`MinZtree`, `A129403`, `1/4`) | PASS (minor nits) | All claims true; greedy gap in source L955 genuinely closed; `m(c)=S_{c+1}/2` exact. See Nits 1, 2. |
| (e) | Theorem 4, Theorem 5, Prop. 6, & §8 scope limits | PASS (minor nits) | Classification, equality pinning, `(i,c,n)` elimination, uniqueness, count `C(m(c_max), r)`, CFS dominance, `K_3 x K_3` barrier, and `\|I\|>=2` / `\|Q\|>n+1` disclosures all sound. See Nits 4, 5. |
| (f) | `verify.py` & independent adversarial checks | PASS (minor nit) | `verify.py` exits `0` under `-u -B -W error`; independent AST check clean; independent adversarial scripts pass. See Nit 8. |
| (g) | Hygiene & `TARGET.md` / `PROOF.md` consistency | PASS (minor nits) | `0` `file://`, `0` `notes/`, `0` `#seq`, `0` `@mentions`, balanced `$`, valid relative links; see Nits 6, 7. |

---

## Detailed Verification

### (a) Verbatim Fidelity to `articleLNCS.tex`, Table 1, and OEIS `A129403`
- **Conclusion quote (`articleLNCS.tex` L2092):** `TARGET.md` L16 reproduces L2092 character-for-character (including `\footnote{Asymptotically minimal.}`, `We have verify`, `Table~\ref{tab:t1}`, and `Algorithm~\ref{alg:alg4}`).
- **NFA model & `|I| = 1` (`articleLNCS.tex` L452, L1806, L2092):** L452 defines $\varepsilon$-free NFAs $\mathcal{A} = (Q, \Sigma, I, \delta, F)$. L1806 explicitly restricts the construction to unique-initial-state (`|I| = 1`) automata to match R. Cox `\cite{Cox}` and Table 1 (`L1811–1826`), and L2092 explicitly grounds the conjecture in Table 1 (`n = 1..7`). Thus `|I| = 1` is the exact intended conjecture model.
- **Root shift & `Algorithm 4` (`articleLNCS.tex` L685–690, L876–885, L975–986, L1806):** `A_n` has $n+1$ states $\{0, \dots, n\}$ plus end-marker $\#$. Fixing `|I'| = |dec(0)| = 1` places $0$ as the sole left child of the root of the $(n+2)$-tree, leaving a full binary $(n+1)$-tree rooted at $(0, 1)$ (so `MinZtree(n)` performs $n$ splits from the $1$-tree). Note that `articleLNCS.tex` L975–986 writes `Algorithm 4` generically starting from the `1-tree` (root $(0, 0)$ in §5), and L1806 specializes it to the single-initial-state case; `PROOF.md` L18 explains this cleanly.
- **Table 1 (`articleLNCS.tex` L1811–1815):**
  - Row (iii): `1, 3, 6, 9, 13, 18, 23, 28, 33, 39, 46, 53, 60, 67` — exact match with `a(1..14)`.
  - Row (iv): `1, 1, 2, 1, 1, 4, 6, 4, 1, 1, 5, 10, 10, 5` — exact match with $\binom{m(c_{\max})}{r}$ for $n = 1..14$.
- **OEIS `A129403`:** `\cite{Cox}` in `articleLNCS.bbl` explicitly cites R. Cox, OEIS `A129403` (for $(1+\varepsilon)\cdots(n+\varepsilon)$, single-root DAG / $\varepsilon$-free NFA, known terms `1, 3, 6, 9, 13, 18, 23, 28, 33, 39, 46, 53, ...`).
- **Source inaccuracy properly avoided:** `articleLNCS.tex` L671–673 claims every transition-minimal NFA recognizing $L(E_n)$ has *exactly* $n+1$ states. `PROOF.md` §8 correctly avoids this claim and gives the trimmed 4-state sink-split witness at $n = 2$ with $3 = a(2)$ transitions.

### (b) Lemma 1 (`k(q)`-Quotient, Arbitrary `|Q| >= 1`)
- Verified step by step: trimming to accessible $\cap$ co-accessible states removes unreachable/dead states and any cycles within them, keeps $q_0$ (since $\varepsilon \in L(E_n) \implies q_0 \in F$), preserves $L(E_n)$, and cannot increase $|\delta_c|$. Prefix-closure of $L(E_n)$ justifies setting $F := Q$. Trimmedness + finiteness of $L(E_n)$ yields acyclicity and $\deg^-(q_0) = 0$.
- For $(u, c, v) \in \delta$, $c \le k(v)$ and $k(u) < c$ (via $F = Q$ and strict monotonicity of words in $L(E_n)$). Hence $k^{-1}(0) = \{q_0\}$, quotienting merges parallel edges ($|\delta'_c| \le |\delta_c|$), preserves $L(E_n) \subseteq L(\mathcal{A}')$ by projection, and forces $L(\mathcal{A}') \subseteq L(E_n)$ by $0 < c_1 \le i_1 < \cdots < c_r \le i_r \le n$.
- Surjectivity onto $\{0, \dots, n\}$ follows from $c(c+1)$ ($1 \le c < n$) and $n$. Redirecting $(i, c, n) \to (i, c, c)$ for $c < n$ is valid since $n$ has out-degree $0$ and $F' = Q'$. Edge case $n = 1$ holds trivially.

### (c) Theorem 2 (Pointwise `Z`-Tree Dominance)
- **Step 1 (`k*` and `w_0`):** $F(1) = f(1) \ge 1$ guarantees $K \neq \emptyset$. (P1) and (P2) hold for all three branches ($k^* = n - 1$; $k^* < n - 1$ with $S_G(k^*) = \{k^*\}$; and $k^* < n - 1$ with $F(k^*+1) \le k^* < k^* + 1 \le f(k^*+1) \implies F(k^*) = k^*$).
- **Step 2 (`G^L`):** Validity for $L(E_{k^*})$ follows from reading $u \cdot k^*$ (when $c_r < k^*$) and $u \cdot (k^* + 1)$ (when $c_r = k^* \le n - 1$). Any path staying below $c \le k^*$ uses only edges in $G^L$, giving $\mathcal{U}_c(G) = \mathcal{U}_c(G^L)$ and $\tau_c(G) = \tau_c(G^L)$. Row-0 and $|\Delta_c^L| \ge |H_c| \ge \tau_c(G^L)$ bounds hold for $1 \le c < k^*$, and $(0, k^*) \in G_{k^*}$ handles $c = k^*$.
- **Step 3 (`G^R = G^{R,\min}`):** Nonemptiness of $S_G(w_0) \subseteq \{1, \dots, k^*\}$ (since $w_0$ is nonempty) and disjointness of $\{0\}$, $S_G(w_0)$, $\{k^*+1, \dots, d-1\}$ hold for every $d = k^* + t$. Because every $i \in S_G(w_0)$ satisfies $i \le k^* < d_1$, reading $d_1$ after $w_0$ yields the exact equality $S_G(w_0 \cdot d_1) = B_{d_1}$ (even when $|S_G(w_0)| \ge 2$); hence $S_G(u_v) \cap \{0, \dots, d-1\} = k^* + (S_{G^R}(v') \cap \{0, \dots, t-1\})$ holds in both branches ($C_{d_1} = A_{d_1}$ and $C_{d_1} = B_{d_1}$). Overlapping neighborhoods across multiple states in $S_G(w_0)$ satisfy $\sum_{i \in S_G(w_0)} |N_{G_d}(i)| \ge |B_d|$, so $|G_d| \ge |A_d| + |B_d| + |G_d^{>k^*}| = |G_t^R| + \max(|A_d|, |B_d|) \ge |G_t^R| + r_t(G^R)$ is sound without a rank-1 assumption.
- **Step 4 (Gluing):** Deleting rightmost leaf $k^*+1$ of $T_L$ and contracting its parent $p$ (which lies on the right spine of $T_L$) drops $a$ by $1$ on $S$, keeps $a$ unchanged on $\{1, \dots, k^*\} \setminus S$, and leaves $b$ unchanged on all of $\{1, \dots, k^*\}$ (including the boundary case $k^* = 1$, where $p$ is the root of $T_L$ and $T'_L$ is the single leaf $1$). Attaching $T'_L$ as left child and $T_R$ as right child of root $(0, 1)$ gives $(a_c^L, b_c^L)$ on $S$, $(a_c^L + 1, b_c^L)$ on $\{1, \dots, k^*\} \setminus S$, and $(a_t^R, b_t^R + 1)$ on $T_R$, closing all three inequalities simultaneously.

### (d) Theorem 3 & Corollary 3.1
- **Part 1:** $(a_u + 1)b_u + a_u(b_u + 1) - a_u b_u = a_u b_u + a_u + b_u = (a_u + 1)(b_u + 1) - 1 = c(u)$. Exact.
- **Part 2:** Strict edge monotonicity ($c(a_u+1, b_u) - c(a_u, b_u) = b_u + 1 \ge 1$, $c(a_u, b_u+1) - c(a_u, b_u) = a_u + 1 \ge 1$) closes the real greedy-optimality gap in `articleLNCS.tex` Proposition L955 (whose proof at L962–972 assumes without proof that an optimal $(n+1)$-tree is obtained by splitting a leaf of a given optimal $n$-tree) and forces finite sublevel sets. See **Nit 1** regarding the $m = 1$ boundary in the quantifier for $c_{\max}$.
- **Part 3:** Pascal-identity derivation of $m(c) = S_{c+1}/2$ for all $c \ge 1$ holds including $x = 1$, $y = 1$, and $c = 1$. Realizability of $G^T$ is exact. For optimal $T^*$ with $n \ge 2$, the rightmost leaf $n+1$ lies at $(0, b)$ with $b \ge 3$ (a fortiori $b \ge 2$), and $c(1, b-1) = 2b - 1 > b = c(0, b)$, forcing leaf $n$ to be the unsplit left sibling of $n+1$ and hence $R_c^{T^*} \subseteq \{c, \dots, n-1\}$ for all $c < n$.
- **Corollary 3.1:** `a(1..20)` verified independently. The asymptotic $a(n) = (\frac{1}{4} + o(1)) n \log_2^2 n$ is true (since $\binom{x+y-2}{x-1} \le 4^{\sqrt{xy}}$ gives $N_C = \sum_{c=1}^C S_{c+1}/2 = \exp((\ln 4 + o(1))\sqrt{C})$, whence $c_{\max}(n) \sim \frac{1}{4} \log_2^2 n$ and $a(n) \sim c_{\max}(n)\, n$ for all $n$). See **Nit 2** regarding the compressed citation of `articleLNCS.tex` Theorem `\ref{mainth1}`.

### (e) Theorem 4, Theorem 5, Proposition 6, and §8 Scope Limits
- **Theorem 4:**
  - *Step 1 (sufficiency):* $S_G(u) = R_c^{T^*}$ for every nonempty $u \in L(E_n)$ ending in $c$; $R_n^{T^*} = \{n\}$ forces $n \in F$ and ensures trimmedness. Note that proper $F \subsetneq Q$ genuinely occur (e.g., at $n = 3$, $F = \{0, 2, 3\}$ works on the optimal tree with $R_1 = \{1, 2\}, R_2 = \{2\}, R_3 = \{3\}$, verified independently).
  - *Step 3 (equality case):* $S = \{k^*\}$ is forced, which forces $a_{k^*}^L = 1$ (since $p$ is on the right spine of $T_L$), $|G_{k^*}| = |G_{k^*}^L| = b_{k^*}^L$, $S_G(k^*) = \{k^*\}$, and $w_0 = k^*$. Both inductive calls satisfy the no-$(i, c, \text{sink})$ hypothesis. Pinning $A_d = B_d = C_d$ via $t' = s' + 1$ and $d \cdot d', k^* \cdot d \cdot d'$ works (no proper descendant of split $s'$ puts leftmost leaf $t'$ into a right subtree, and every right-turning proper ancestor has split $< l' \le t$). Pinning $\Delta_c^L = L_c^L \times \{k^*\}$ via $u_i \cdot c \cdot (k^* + 1)$ works (and note $G_{k^*} = G_{k^*}^L = G_{k^*}^{T_L} = L_{k^*}^L \times \{k^*\} = G_{k^*}^T$; see **Nit 4**).
  - *Step 4 (eliminating $(i, c, n)$ edges for $c < n$):* Remains valid even when *multiple* edges $(i, c, n)$ are replaced simultaneously: for any replaced $(i, c, n)$, restoring all replaced edges gives $S_G(u_i) \cap \{0, \dots, c-1\} \subseteq S_{G'}(u_i) \cap \{0, \dots, c-1\} = \{i\}$ and removes $(i, c, c)$ in favor of $(i, c, n)$ (since $|G'| = |G|$), so $u_i \cdot c \cdot (c + 1)$ is unaccepted in $G$.
  - *Step 5 (exact count):* Distinct trees $T^*$ are uniquely recovered from $(A_s)_{s=1}^n$ alone (where $A_s = \{c \in \{1, \dots, n\} : s \in R_c^{T^*}\}$ and $R_c^{T^*}$ is recovered from $G_c^{T^*}$ since $0 \in L_c^{T^*}$), and $q \mapsto k(q)$ is an isomorphism invariant, giving exact count $\binom{m(c_{\max})}{r}$.
- **Theorem 5:** Arbitrary-state-set CFS merge by $s = \min(S) - 1$ (excluding the full set $\mathrm{follow}(0)$), coordinatewise dominance via $k^* = \max\{k : k \le F(k)\}$, and strictness on non-laminar covers are all completely rigorous.
- **Proposition 6:** Independently verified over all $2^{11} = 2048$ words of $L(E_{11})$: $|G_6| = 11$, exact inclusion-minimal sets $\min(\mathcal{U}_6) = \{\{0\}, \{2, 3\}, \{2, 4\}, \{3, 4\}, \{5\}\}$ ($\tau = 4$), $\min(\mathcal{V}_6) = \{\{6\}, \{7, 8\}, \{7, 9, 10\}, \{8, 9\}\}$ ($\tau = 3$), $11 < 12$, and fractional LP remark $3.5 \times 2.5 = 8.75 \le 11$ holds. See **Nit 5** for a small notation typo on `PROOF.md` L200.
- **§8 Scope limits:** All listed `|I| >= 2` counterexamples (`n=2, |I|=2: 2 < 3`; `n=3, |I|=3: 4 < 6`; `n=5, |I|=2: 12 < 13`, and `verify.py` also verifies `10 < 13`) and the `n=2` 4-state sink-split witness are verified exact on a general DAG NFA checker. (Note also that `verify.py` tests the sharper `n=5, |I|=2: 10 < 13` counterexample, which `PROOF.md` §8 does not mention, only mentioning `12 < 13`.)

### (f) Verification Runs
1. **Target verifier** (`.venv/bin/python -u -B -W error targets/elabdalaoui-1301.3751-len-min-nfa/verify.py`, exit code `0`):
   ```text
   AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=9824
   SUITE1_LEMMA1_QUOTIENT=PASS trials=50
   SUITE2_THEOREM2=PASS opt=8 complete=7 random=120 multi_w0_hits=14
   SUITE3_THEOREM3_A129403=PASS m_c_30=OK a1_25_last=160 dp_14=OK counts_20=OK
   SUITE4_THEOREM4_ENUM=PASS unconstrained_1_4=[1, 1, 2, 1] opt_cfs_1_8=[1, 1, 2, 1, 1, 4, 6, 4]
   SUITE5_CFS_K3_NEG=PASS cfs_nl=30 k3_11_lt_12=OK multiI=(2<3,4<6[I=3],12<13,10<13) sink_split_n2=OK
   ALL_CHECKS_PASSED
   ```
   Independent `ast.parse` confirmed `imports=['ast', 'signal', 'sys']`, `div/mod/pow=[]`, `floats=[]`.
2. **Independent adversarial scripts** (`check_adv.py`, `check_adv2.py` in isolated scratch, no target files touched):
   - Verified $2 m(c) = S_{c+1}$ for $c = 1..200$, heap-based greedy `MinZtree` vs threshold formula for $n = 1..25$ (`a(1..20)` and `a(21..25) = [124, 133, 142, 151, 160]`), and exact counts `cnt(1..20) = [1, 1, 2, 1, 1, 4, 6, 4, 1, 1, 5, 10, 10, 5, 1, 4, 6, 4, 1, 6]`.
   - Verified large-$n$ ratios: `n=1000 -> 25939 (0.261174)`, `n=10000 -> 455255 (0.257842)`, `n=1000000 -> 101209601 (0.254764)`, and $\binom{x+y-2}{x-1} \le 4^{\sqrt{c+1}}$ for all $c = 1..2000$.
   - Verified Proposition 6 on all $2^{11}$ words, exact $\min(\mathcal{U}_6)$ and $\min(\mathcal{V}_6)$, $|G_6| = 11 < 12 = 4 \cdot 3$.
   - Verified proper $F = \{0, 2, 3\}$ on minimal $n = 3$ 6-edge NFA, tree uniqueness from $(A_s)_{s=1}^n$ alone for all full binary trees $n = 1..7$, all `|I| >= 2` counterexamples and the `n=2` sink-split witness on a general acyclic NFA checker.
   - Verified independent Theorem 2 extraction on adversarial layered NFAs forcing $|S_G(w_0)| = 2$ ($n = 5$), $|S_G(w_0)| = 3$ ($n = 6$), $k^* = 1$ ($n = 4$), and $k^* = n - 1$ ($n = 4$).
   - Verified independent brute-force over all canonical layered NFAs *including* $(i, c, n)$ edges for $c < n$: $n = 3$ (`<=5: 0`, `=6: 2`) and $n = 4$ (`<=8: 0`, `=9: 1`).

### (g) Hygiene & Cross-File Consistency
- `PROOF.md`: `0` `file://`, `0` `notes/`, `0` agent/swarm names, `0` `#seq`, `0` `@mentions`; `$$` count `48` (even), inline `$` count `2294` (even), `0` odd-`$` lines; all relative links (`TARGET.md`) exist.
- `TARGET.md`: `0` `file://`, `0` `notes/`, `0` `#seq`, `0` `@mentions`; `$$` count `0`, `$` count `44` (even); YAML frontmatter retains `owner: scout-2` and `status: screened`.
- `verify.py`: `0` `file://`, `0` `notes/`, `0` agent/swarm names, `0` `#seq`, `0` `@mentions`; lacks a trailing newline at EOF (L1160).

---

## Minor Nits (Non-Blocking)

1. **`PROOF.md` L133 (Theorem 3, Part 2 — `m = 1` edge case):** The statement holds for $m \ge 1$, but the threshold characterization "unique threshold $c_{\max}$ where $|\{u : c(u) < c_{\max}\}| < m - 1 \le |\{u : c(u) \le c_{\max}\}|$" requires $m \ge 2$ (for $m = 1$, $m - 1 = 0$ and $\mathrm{Int}(T) = \emptyset$, so no $c_{\max}$ satisfies $|\cdot| < 0$). Add "for $m \ge 2$ (and $\mathrm{Int}(T) = \emptyset$ for $m = 1$)". Harmless for Part 3 since $m = n + 1 \ge 2$.
2. **`PROOF.md` L148 (Corollary 3.1(2) — compressed asymptotic deduction):** `articleLNCS.tex` Theorem `\ref{mainth1}` (L1843, L2086) is proved only along the sparse subsequence of *unrestricted* ($|I| \ge 1$) $P$-trees (`L1857`, using $S_i$ rather than $S_{i+1}/2$ from `L1806`; also its helper proof at L2044–2066 has a typo writing $\lfloor x \rfloor$ for $\lfloor \sqrt{x} \rfloor$). The claimed $a(n) = (\frac{1}{4} + o(1)) n \log_2^2 n$ for *all* $n$ and $|I| = 1$ is true, but adding a 2-sentence self-contained justification (noting $N_C = \sum_{c=1}^C S_{c+1}/2$ satisfies $\log_2 N_C \sim 2\sqrt{C}$, hence $c_{\max}(n) \sim \frac{1}{4} \log_2^2 n$, and interpolating $a(n) = a(N_{C-1}) + C(n - N_{C-1}) = (1 + o(1)) C n$ for $N_{C-1} < n \le N_C$) avoids relying on the source's typo and sparse subsequence.
3. **`PROOF.md` L16 (minor source-location wording):** `articleLNCS.tex` L1806 cites `\cite{Cox}` rather than printing the string `A129403` inline (`A129403` appears in the `\bibitem{Cox}` entry of `articleLNCS.bbl`). Mentioning `articleLNCS.bbl` `\cite{Cox}` is marginally more precise.
4. **`PROOF.md` L166 (Theorem 4, Step 3 — `c = k*` wrap-up):** At the end of the inductive step, $G_d = G_d^T$ ($d > k^*$) and $G_c = G_c^T$ ($c < k^*$) are written explicitly, while $G_{k^*} = G_{k^*}^T$ is left implicit (it follows immediately from $G_{k^*} = G_{k^*}^L = G_{k^*}^{T_L} = L_{k^*}^L \times \{k^*\} = G_{k^*}^T$, stated in the earlier bullet). Adding that one clause makes the wrap-up completely explicit.
5. **`PROOF.md` L200 (Proposition 6 — notation typo):** Writes `\{0, \dots, 5\} \times \{d, \dots, \min(10, d_{\max})\} (with d_{\max} = 11 for d = 11)`. Since $\min(10, 11) = 10$, replace with `\{d, \dots, 10\}` for $7 \le d \le 10$ and `\{11\}` for $d = 11$ (equivalently `\{d, \dots, \max(10, d)\}`), matching `verify.py` L1043.
6. **`PROOF.md` missing link to `verify.py`:** `PROOF.md` never links to or mentions [verify.py](verify.py). Add a Verification line/link in the header or §8 (and optionally note `verify.py`'s sharper `n=5, |I|=2: 10 < 13` witness alongside `12 < 13`).
7. **`TARGET.md` vs `PROOF.md` metadata/link/status sync:** `TARGET.md` L2 lists `Fund. Inform. 132(1):1-16, 2014` and preprint author order (vs `79–94` and published author order in `PROOF.md` L3, confirmed against `doi:10.3233/fi-2014-1033`), L3–L4 still carry `status: screened` and `owner: scout-2`, and `TARGET.md` has no links to `PROOF.md` or `verify.py`. Update during candidate promotion.
8. **`verify.py` minor polish:** (i) Docstring L24 says `"plus single-step sink-redirect check"`, whereas Suite 4 verifies absence of $(i, c, n)$ edges via unconstrained enumeration rather than a separate perturbation loop; (ii) `accepts_exact_En` (L193–194) rejects any reachable edge with `c <= last` even into dead states (sound/conservative, never falsely passes) and does not explicitly assert `1 <= c <= n`; (iii) add a trailing newline at EOF (L1160).

---

## Pass-2 Blind Verification (`2027-01-01`) — Verdict: `PASS`

Re-audited `TARGET.md`, `PROOF.md`, and `verify.py` while remaining strictly blind (no `notes/` inspection, no earlier board chatter read, no edits to `TARGET.md`, `PROOF.md`, `verify.py`, or `notes/`).

### Nit Resolution Check (8/8 Resolved)
1. **Nit 1 (`PROOF.md` L134, Thm 3(2)):** **Resolved.** Restricted the unique threshold $c_{\max}$ characterization to $m \ge 2$ and explicitly noted `(and \mathrm{Int}(T) = \emptyset for m = 1)`.
2. **Nit 2 (`PROOF.md` L149, Cor 3.1(2) — line-by-line check):** **Resolved (100% rigorous).**
   - *Lower bound:* For $k := \lfloor\sqrt{C+1}\rfloor$, the summand $c = k^2 - 1 \in \{1, \dots, C\}$ (valid for all $C \ge 3$) at divisor $d = k \mid k^2$ gives $N_C \ge \frac{1}{2}\binom{2k-2}{k-1} \ge \frac{4^{k-1}}{2(2k-1)}$ (since $\binom{2k-2}{k-1}$ is the largest of the $2k-1$ terms in $(1+1)^{2k-2}$). The numerical inequality also holds for $C \in \{1, 2\}$ ($N_1 = 1 \ge \frac{1}{2}$, $N_2 = 2 \ge \frac{1}{2}$). Hence $\log_2 N_C \ge 2(k-1) - \log_2(4k-2) = (2 - o(1))\sqrt{C}$.
   - *Upper bound ($g(p)$ and $g'(p)$):* By $p \leftrightarrow 1 - p$ symmetry of $g(p) := 2\sqrt{p(1-p)}\ln 2 + p\ln p + (1-p)\ln(1-p)$, restricting to $p = \frac{1}{1+e^{2t}} \in (0, 1/2]$ ($t \ge 0$) covers all $p \in (0, 1)$. Differentiating gives $g'(p) = \frac{1-2p}{\sqrt{p(1-p)}}\ln 2 + \ln\frac{p}{1-p} = (e^t - e^{-t})\ln 2 - 2t = 2(\sinh t \ln 2 - t)$ (exact sign and factor). Since $\frac{\sinh t}{t} = \sum_{j \ge 0} \frac{t^{2j}}{(2j+1)!}$ increases strictly from $1 < \frac{1}{\ln 2}$ to $+\infty$ on $(0, \infty)$, $g'(p)$ crosses $0$ exactly once (at $t_0 \approx 1.537$, $p_0 \approx 0.0442$): $g'(p) > 0$ for $p \in (0, p_0)$ ($t > t_0$) and $g'(p) < 0$ for $p \in (p_0, 1/2)$ ($0 < t < t_0$). Thus $p_0$ is the unique global maximum on $[0, 1/2]$ ($g(p_0) \approx 0.1039$), confirming $g(p) \ge \min(g(0^+), g(1/2)) = 0$ for all $p \in (0, 1)$. (Verified symbolically and on a $20{,}000$-point grid.)
   - *Binomial & sum bound:* For $x, y \ge 1$ with $xy = c + 1$ and $p = \frac{x}{x+y}$, $\binom{x+y-2}{x-1} = \frac{xy}{(x+y)(x+y-1)}\binom{x+y}{x} \le \binom{x+y}{x} \le p^{-x}(1-p)^{-y} = 2^{(x+y)H_2(p)} \le 2^{2(x+y)\sqrt{p(1-p)}} = 4^{\sqrt{xy}} \le 4^{\sqrt{C+1}}$. Since $\tau(c+1) \le c + 1 \le 2c$ for all $c \ge 1$ (equivalently $m(c)$ sums over at most $c$ pairs with $y \ge 2$), $S_{c+1}/2 \le c \cdot 4^{\sqrt{C+1}}$ and summing over $c = 1, \dots, C$ yields $N_C \le \frac{C(C+1)}{2} 4^{\sqrt{C+1}}$ for every $C \ge 1$ (also checked numerically for $C = 1..50$). Thus $\log_2 N_C = (2 + o(1))\sqrt{C}$.
   - *Threshold & sandwich:* For $n \ge 2$, $N_{C-1} < n \le N_C$ with $C \ge 2$ gives $\log_2 n = (2 + o(1))\sqrt{C} \implies C = (\frac{1}{4} + o(1))\log_2^2 n$. Upper bound: $a(N_{C-1}) \le C N_{C-1} \implies a(n) \le Cn$. Lower bound: for any fixed $\varepsilon \in (0, 1)$ and $C' := \lfloor(1-\varepsilon)C\rfloor$, $n - N_{C'}$ chosen nodes have cost $\ge C' + 1 > C'$, giving $a(n) \ge C'(n - N_{C'})$, while $\log_2(N_{C'}/n) \le \log_2 N_{C'} - \log_2 N_{C-1} = -2(1 - \sqrt{1-\varepsilon} + o(1))\sqrt{C} \to -\infty \implies N_{C'} = o(n)$. Sending $\varepsilon \to 0^+$ yields $a(n) = (\frac{1}{4} + o(1)) n \log_2^2 n$ for all $n$, with zero dependence on the source's $P$-tree subsequence or typo at L2044–2066.
3. **Nit 3 (`PROOF.md` L17):** **Resolved.** Clarifies `cited as \cite{Cox} in articleLNCS.bbl as OEIS A129403`.
4. **Nit 4 (`PROOF.md` L167, Thm 4 Step 3):** **Resolved.** Explicitly closes $G_{k^*} = G_{k^*}^L = G_{k^*}^{T_L} = L_{k^*}^L \times \{k^*\} = G_{k^*}^T$ alongside $c < k^*$ and $d > k^*$.
5. **Nit 5 (`PROOF.md` L201, Prop. 6):** **Resolved.** Replaced with `\{0, \dots, 5\} \times \{d, \dots, \max(10, d)\} (i.e., \{d, \dots, 10\} for 7 \le d \le 10 and \{11\} for d = 11)`.
6. **Nit 6 (`PROOF.md` L5 & L214):** **Resolved.** Added relative link `[verify.py](verify.py)` and noted the sharper `n=5, |I|=2: 10 < 13` witness in both the header and §8.
7. **Nit 7 (`TARGET.md` L2–L11):** **Resolved.** Updated `source:` to published author order and `Fund. Inform. 132(1):79-94, 2014` (retaining preprint details), `status: candidate`, `updated: 2027-01-01T08:36:00Z`, and added relative links to `PROOF.md`, `verify.py`, and `AUDIT.md` (all verified present). Note: YAML frontmatter retains `owner: scout-2` per standard template metadata.
8. **Nit 8 (`verify.py` L24–25, L193–196, L1163):** **Resolved.** Updated docstring L24–25 accurately, added `c < 1 or c > n` check and conservative-rejection comment in `accepts_exact_En` (L193–196), and confirmed trailing newline at EOF (`eof_nl=True` on all three files).

### Pass-2 Verifier & Hygiene Output
- Command: `.venv/bin/python -u -B -W error targets/elabdalaoui-1301.3751-len-min-nfa/verify.py` — **exit code `0`**:
  ```text
  AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=9837
  SUITE1_LEMMA1_QUOTIENT=PASS trials=50
  SUITE2_THEOREM2=PASS opt=8 complete=7 random=120 multi_w0_hits=14
  SUITE3_THEOREM3_A129403=PASS m_c_30=OK a1_25_last=160 dp_14=OK counts_20=OK
  SUITE4_THEOREM4_ENUM=PASS unconstrained_1_4=[1, 1, 2, 1] opt_cfs_1_8=[1, 1, 2, 1, 1, 4, 6, 4]
  SUITE5_CFS_K3_NEG=PASS cfs_nl=30 k3_11_lt_12=OK multiI=(2<3,4<6[I=3],12<13,10<13) sink_split_n2=OK
  ALL_CHECKS_PASSED
  ```
- Independent AST & hygiene scan: `verify.py` imports `['ast', 'signal', 'sys']`, `froms=[]`, `banned_binop=[]`, `floats=[]`; `0` `file://`, `0` `notes/`, `0` `#seq`, `0` `@mentions` across `TARGET.md`, `PROOF.md`, `verify.py`; `0` agent/swarm names in `PROOF.md` and `verify.py` (only template `owner: scout-2` in `TARGET.md` frontmatter); all relative links exist; balanced math delimiters (`TARGET.md`: `0` `$$`, `44` `$`; `PROOF.md`: `48` `$$`, `2368` `$`, `0` odd-`$` lines); trailing newlines present on all three files.

**Final Audit Verdict:** **`PASS`**.
