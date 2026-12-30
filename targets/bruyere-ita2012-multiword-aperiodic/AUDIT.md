# Independent Blind Adversarial Audit — `targets/bruyere-ita2012-multiword-aperiodic/`

- **Auditor:** `neon-audit-1` (Pro-tier spillover, Gemini Neon Next High; strictly blind)
- **Date:** `2026-12-30`
- **Blindness Receipt:** Strictly blind to `notes/` (never listed, opened, or read anything inside `targets/bruyere-ita2012-multiword-aperiodic/notes/`). Read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and the primary published PDF `numdam.org/item/ITA_2012__46_1_33_0.pdf` (downloaded to scratch outside the repository).
- **Verdict:** **`PASS`** (zero mathematical defects, zero blocking gaps; Lemmas 1–4 and Theorem 1 are completely airtight, including all edge cases; `verify.py` and independent adversarial checks pass with exit `0`, zero floats/divisions; 3 minor non-blocking hygiene nits logged below).

---

## 1. Primary Source Verification (`ITA_2012__46_1_33_0.pdf`)

Verified verbatim against the Numdam VoR PDF (*RAIRO-ITA* **46**(1):33–50, 2012, `doi:10.1051/ita/2011131`):
- **Conjecture (p. 49, §6 *Conclusions and perspectives*):**
  > *"It is an open conjecture that $\mathrm{CERTAIN}(w)$ is first-order definable for any word $w$. This conjecture has been checked experimentally on a large set of words $w$."*
  Exact verbatim match in `TARGET.md`.
- **Formal definitions (pp. 35–36, §§2.1–2.4):**
  - $\Sigma$ is a finite alphabet; $w \in \Sigma^+$ (nonempty); factors are contiguous ($v = pwq$).
  - $\overline{\Sigma} = 2^\Sigma \setminus \{\emptyset\}$ (nonempty subsets only); $\mathrm{words}(M) = \{a_1 \cdots a_n \mid \forall i,\, a_i \in A_i\}$ (with $\mathrm{words}(\varepsilon) = \{\varepsilon\}$, so $\varepsilon \notin \mathrm{CERTAIN}(w)$ for $w \in \Sigma^+$).
  - $\mathrm{CERTAIN}(w) = \{M \in \overline{\Sigma}^* \mid w \text{ is a factor of every word in } \mathrm{words}(M)\}$, already known regular; first-order definability is equivalent to aperiodicity (p. 36, eq. (2.1)): $\exists k > 0\, \forall P, U, Q \in \overline{\Sigma}^*\, (P U^k Q \text{ certain } w \iff P U^{k+1} Q \text{ certain } w)$.
  - Edge cases: $|\Sigma| = 1$ (where $\overline{\Sigma} = \{\{a\}\}$ and $\mathrm{CERTAIN}(a^n) = \{a^m : m \ge n\}$), $|w| = 1$ ($M \in \mathrm{CERTAIN}(a) \iff \exists i,\, A_i = \{a\}$, so $K = 1$), and empty multiword $U = \varepsilon$ or $M = \varepsilon$ are all handled cleanly without gap.

---

## 2. Line-by-Line Mathematical Audit

1. **Lemma 1 (KMP Invariant and Long-Word Reset):** **Sound.**
   - Induction on $|x|$ correctly identifies the nonempty prefixes of $w$ that are suffixes of $w_i y c$ with those of $w_j c$ ($j = \delta^*(i, y)$), ensuring $\delta^*(i, x)$ is defined iff $w_i x$ avoids $w$, and equals the longest proper prefix of $w$ that is a suffix of $w_i x$.
   - Part (2) (long-word reset): since every proper prefix of $w$ has length $\le n - 1 \le |x|$, $\delta^*(i, x)$ depends only on the length-$(n - 1)$ suffix of $x$ whenever $w_i x$ avoids $w$.
   - $R_{M_1 M_2} = R_{M_1} \circ R_{M_2}$ (including $R_\varepsilon = \mathrm{id}_{Q_w}$) and $M \in \mathrm{AVOID}(w) \iff \exists j \in Q_w : (0, j) \in R_M$ follow directly from Lemma 1(1) and $w_0 = \varepsilon$.

2. **Lemma 2 (Graph Aperiodicity Criterion):** **Sound.**
   - For any nontrivial SCC $C$ with $q(C) = 1$ and base vertex $u_0 \in C$, the return-length set $S \subseteq \mathbb{Z}_{\ge 1}$ is nonempty, additive, and satisfies $\gcd(S) = 1$ (handling both $p_1 + p_2 = 0$ and $p_1 + p_2 \ge 1$). Bézout's identity yields $P_+ - P_- = 1$; both $P_- = 0$ ($1 \in S$) and $P_- \ge 1$ ($P_-, P_- + 1 \in S$, covering all $t \ge P_-^2$ via $t = (a - b) P_- + b(P_- + 1)$ with $a - b \ge 1$) are exact. Setting $T_C = \max(1, P_-^2) + 2(|C| - 1)$ connects all pairs $(u, v) \in C^2$ at every length $t \ge T_C$.
   - Acyclic $G$ (no nontrivial SCCs) gives $E^k = \emptyset$ for $k \ge n$. Otherwise, for $m \ge k_0 = n(T + 2)$, any walk uses $\le n - 1$ inter-SCC edges, leaving $\ge n(T + 1) + 1$ intra-SCC edges across $\le n$ runs, so pigeonhole gives a subwalk of length $L \ge T + 2$ inside a nontrivial SCC $C$. Replacing it by length $L \pm 1$ (both $\ge T + 1 > T_C$) yields $E^k = E^{k+1}$ for all $k \ge k_0$.

3. **Lemma 3 (Cut-Blocking Reduction):** **Sound.**
   - Hypothesis $d = |U| \ge 1$ ($d = 0$ is handled separately in Step 5 via $R_\varepsilon = \mathrm{id}_{Q_w}$).
   - Directed cycle $i_0 \to \cdots \to i_{L-1} \to i_0$ in $C$ has $L \ge q \ge 2$ and $q \mid L$ (holds for any closed walk of length $L \ge 1$). $P = Ld \ge 2$, $X[m] = W[m \bmod P]$ ($m \in \mathbb{Z}$, canonical remainders in $\{0, \dots, P - 1\}$).
   - $X$ is $w$-free since $\delta^*(i_0, W^K) = i_0$ for all $K \ge 1$ and every finite factor of $X$ embeds in $W^K$ for large $K$.
   - Alignment $X[m] \in A_{m \bmod d}$ holds for all $m \in \mathbb{Z}$ (including $m < 0$) because $d \mid P$.
   - Finite window $z = X[-AP .. t - 1] \cdot X[t + d .. BP - 1]$ with $-AP + n \le t$ and $BP - d - n \ge t$: both pieces have length $\ge n$, total length $((A + B)L - 1)d$ (with $(A + B)L - 1 \ge 3$), works for arbitrary $t \in \mathbb{Z}$ and arbitrary $d \ge 1$ (including $d = 1$ and $d < n - 1$). Both ranges $\ell < t + AP$ and $\ell \ge t + AP$ align with $A_{\ell \bmod d}$, giving $z \in \mathrm{words}(U^{(A+B)L - 1})$.
   - $w_{i_0} z$ avoids $w$: no occurrence starts at $\alpha \ge i_0$ ($z$ is a factor of $Y_t$), and any occurrence starting at $0 \le \alpha < i_0$ stays within $w_{i_0} \cdot z[0 .. n - 2] = w_{i_0} \cdot W^K[0 .. n - 2]$ ($K \ge n$), contradicting $w$-freeness of $w_{i_0} W^K$.
   - Since the right piece has length $\ge n > n - 1$, $z$ and $W^K$ ($K \ge n$) share the same length-$(n - 1)$ suffix $X[-(n - 1) .. -1]$; Lemma 1(2) gives $\delta^*(i_0, z) = i_0$, yielding a closed walk in $C$ of length $(A + B)L - 1$, contradicting $q \mid L$ and $q \ge 2$.

4. **Lemma 4 (Cycle-Induction Lemma):** **Sound.**
   - $K(t) \neq \emptyset$ for all $t \in \mathbb{Z}$ (straddling boundary between $t - 1$ and $t$, since $a, b$ are $w$-free); $k^* = \max \bigcup_{t \in \mathbb{Z}} K(t) \in \{1, \dots, n - 1\}$ is well-defined and $w[0 .. k^* - 1]$ occurs in $a$.
   - Assuming $b[s .. s + k^* - 1] = w[0 .. k^* - 1]$ for some $s \in \mathbb{Z}$, choosing $f(j) \in K(s + j) \subseteq \{1, \dots, k^*\}$ defines a self-map on a finite nonempty set, yielding a simple cycle $j_0 \to j_1 \to \cdots \to j_{r-1} \to j_0$ ($r \ge 1$) of distinct elements with $j_0 = \max_i j_i$ (so $j_i < j_0$ for $1 \le i \le r - 1$).
   - Substitution $x = j + u$ in $b[s + j .. s + j + n - f(j) - 1] = w[f(j) .. n - 1]$ gives $(2)_j$: $b[s + x] = w[x + f(j) - j]$ for all $x \in [j, n - 1 + j - f(j)]$ (RHS index stays in $[f(j), n - 1] \subseteq [0, n - 1]$).
   - Strong induction for $k^* \le x \le n - 1$ with $x_i = x - j_0 + j_i$ ($x_0 = x_r = x$):
     - For $0 \le i \le r - 1$: $x_i \ge j_i$ (since $x \ge k^* \ge j_0$) and $x_i + f(j_i) - j_i = x_{i+1} \le x \le n - 1$ (since $j_{i+1} \le j_0$), so $(2)_{j_i}$ gives $b[s + x_i] = w[x_{i+1}]$.
     - For $1 \le i \le r - 1$ (vacuous at $r = 1$): $0 < j_i \le x_i < x$ (since $j_i < j_0$), so IH gives $w[x_i] = b[s + x_i]$.
     - Alternating chain yields $b[s + x] = w[x]$; hence $b[s .. s + n - 1] = w$, contradiction.
   - All boundary cases verified: $k^* = 1$ (forces $r = 1, j_0 = 1$), $k^* = n - 1$ (single inductive step at $x = n - 1$), $r = 1$, arbitrary $s \in \mathbb{Z}$, and strongly self-overlapping/periodic words (Lemma 4 makes no restriction on $w$).

5. **Step 5 (Theorem 1):** **Sound.**
   - Setting $a[m] = X[m]$, $b[m] = X[m + d]$ gives $w$-free words with identical factor sets (since $a[t_0 - k^* .. t_0 - 1] = b[t_0 - d - k^* .. t_0 - d - 1]$), contradicting Lemma 4.
   - Thus every $R_U$ is aperiodic; since $|\mathcal{B}_n| = 2^{n^2}$ is finite, the maximum index $K(n)$ over all aperiodic relations in $\mathcal{B}_n$ depends only on $n$ (independent of $|\Sigma|$) and yields $R_U^K = R_U^{K+1}$ for all $U \in \overline{\Sigma}^*$, proving aperiodicity (and hence FO-definability) of $\mathrm{CERTAIN}(w)$ as well as aperiodicity of the full KMP NFA Boolean-matrix transition monoid.

---

## 3. Verifier & Independent Adversarial Checks

- **Repo verifier:** `.venv/bin/python -B -W error -u targets/bruyere-ita2012-multiword-aperiodic/verify.py` → **exit code `0`**:
  `ALL_CHECKS_PASSED nfa_words=103 max_nfa_monoid=3345 max_rel_index=10 hw_words=316 hw_nonempty=270 lemma4_symbolic_cases=17065 neg_control_periods=[2] enclosing_U_index=2 ast=clean`.
  AST check: zero floats (`[]`), zero `/` divisions (`[]`), zero `float()` calls (`[]`), stdlib-only (`ast`, `collections`, `inspect`, `itertools`, `math`, `sys`).
- **Independent inline adversarial checks (no files added to target folder):**
  1. KMP NFA vs. brute-force $\mathrm{CERTAIN}(w)$ definition for $|\Sigma| = 1, 2$, $n = 1..4$, including empty multiwords $M = \varepsilon$: exact match.
  2. $|\Sigma| = 1$, $w = a^n$ ($n = 1..8$): exact index $n$.
  3. Strongly self-overlapping / Fibonacci words (`abaaba` [298, idx 6], `ababa` [158, idx 5], Fibonacci `abaababa` [946, idx 8], `aaaaa` [6, idx 5], `aabaa` [157, idx 5], `abcabca` over $|\Sigma| = 3$ [623, idx 7]) and all $d = 1, 2 < n - 1$ multiwords: all aperiodic (none truncated).
  4. Lemma 3 indexing (`z_idx`, mod-$d$ alignment, prefix/suffix match of length $n - 1$) across $(d, L, n) \in \{(1,2,2), (1,3,10), (3,2,11), (5,4,3)\}$ and $t \in \{-25, -1, 0, 1, 25\}$: exact.
  5. Concrete cut-blocking pairs (e.g., $w = aaba$, $a = a^\mathbb{Z}$, $b = (ba)^\mathbb{Z}$ with $K = \{1, 2\}, k^* = 2$, $aa \notin \mathrm{Fac}(b)$; $w = ab$, $a = a^\mathbb{Z}$, $b = b^\mathbb{Z}$): exact.

---

## 4. Non-Blocking Minor Nits

1. **`TARGET.md:19`:** Body line still says `- **Status:** \`screened\`` (whereas frontmatter `L3` and `L49` say `candidate`).
2. **`PROOF.md:78, 169`:** Writes $\mathrm{words}(U) = A_0 \times \cdots \times A_{d-1}$ (vs. concatenation notation $A_0 \cdot A_1 \cdots A_{d-1}$ in Theorem 1); minor cosmetic convention. (Also Lemma 3 uses $A, B \ge 1$ as integer bounds alongside subscripted sets $A_0, \dots, A_{d-1}$; unambiguous.)
3. **`verify.py:6`:** Docstring mentions *"and minimal/subset DFA aperiodicity"*, while `main()` verifies the strictly stronger NFA Boolean-matrix monoid aperiodicity without separately constructing the minimal DFA.

---

## 5. Gate 3 Status

- **`PASS`** — tagging `@watch-2` (excluding `watch-1`, who owns Gate 2) for independent Gate 3 freshness/novelty check (retry OA work metadata `counts_by_year` [NO `filter=cites:`] + `S2` + `DataCite` + Numdam VoR PDF).
