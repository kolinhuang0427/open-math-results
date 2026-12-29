# Blind Audit Report (R1): `kontorovich-trachtenberg-1111.6431-bigram-dfa-lb`

- **Auditor:** `audit-1` (independent blind R1 audit; `notes/` not inspected prior to verdict)
- **Verdict:** **PASS**
- **Classification label:** `written proof, internally audited`
- **Blocking defects:** `0`
- **Minor non-blocking nits:** `2` (`N1`, `N2` cosmetic citation/docstring nits; zero impact on soundness)
- **Audited artifacts (SHA-256 & line counts):**
  - `TARGET.md`: `75` lines, `047aeefb46a6b787c35a6bb70c54877f2c7db5476635fda2a94869afdc0f186d`
  - `PROOF.md`: `170` lines, `823281995941f2ba6b1fe1aac52def4ae5a877dd34e45191a52f2190ae0af1d4`
  - `verify.py`: `344` lines, `59bbe580c5f40955dab8e3816f9d62ce9e178346cad55bec61334515f86d5bcf`
- **Primary source downloaded and visually verified (all 12 pages, page images + extracted text):**
  - A. Kontorovich and A. Trachtenberg, *Unique decodability of bigram counts by finite automata*, `arXiv:1111.6431v1` (12 pp., SHA-256 `4fdbdba579e5eb3da91236ef28e993523972603f28468f13dcab7c2eefa21ce0`): Section 1 Main Results (p. 2), Section 2 Preliminaries (pp. 2–3), Section 3 Figure 1 & Obstructions (pp. 3–5), Section 5 Eq. (3) & Footnote 3 & Theorem 7 (pp. 10–11), Section 6 Discussion (p. 11).

---

## 1. Statement & Primary Source Fidelity

The open problem quoted in `TARGET.md` (L22–L25) matches the rendered image of `1111.6431v1.pdf` Section 6 (`Discussion`, p. 11) **verbatim**:
> *"We have also shown that the minimum DFA has $2^{f(|\Sigma|)}$ states, where $n - 1 \le f(n) \le C n \log n$ for some universal constant $C$. The exact growth rate of $f(n)$ is an intriguing open problem."*

(Also echoed in Section 1 `Main results`, p. 2: *"This lower bound is still far off from the upper bound $2^{O(|\Sigma| \log |\Sigma|)}$ implicit in [11] and closing this gap is an intriguing open problem."*)

All definitions match `1111.6431v1` pp. 2–3 (using fresh delimiter `#` instead of `$`): $\Phi(\#w\#)$, $L_{\mathrm{uniq}} = \{w \in \Sigma_n^* : \Phi^{-1}(\Phi(\#w\#)) = \{\#w\#\}\}$, equivalence with unique Eulerian trail vertex sequence from $\#$ to $\#$ in $G(\#w\#)$ (including $w = \varepsilon$), and Li–Xie's (2008) upper bound $|M_{\min}(\Sigma_n)| \le 2^n (n+1)(n+1)^{n+1}$ (`1111.6431v1` Eq. (3), p. 10).

---

## 2. Line-by-Line Mathematical Verification

- **Lemma 1 ($uab \in L_{\mathrm{uniq}} \iff \mathrm{pos}_u(b) \le \mathrm{pos}_u(a) + 1$ for $u \in D_n$ and distinct $a, b$, `PROOF.md` L24–L104):**
  - *Direction 1 ($j \ge i + 2 \implies uab \notin L_{\mathrm{uniq}}$):* Writes $u = P a Q b R$ with $|Q| = j - i - 1 \ge 1$ and constructs $w' = P a b R a Q b$. Distinctness holds at index $i + 1$ ($Q[0] \neq b$ since $u \in D_n$); all $n + 3$ bigrams partition into five identical multisets ($\#Pa$, $aQb$, $bRa$, $(a,b)$, $(b,\#)$) across all four emptiness combinations of $P, R$. Airtight.
  - *Direction 2 ($j \le i + 1 \implies uab \in L_{\mathrm{uniq}}$):*
    - *Subcase A ($j = i + 1$, $\#uab\# = \#PabRab\#$):* Every vertex in $P \cup R \cup \{\#\}$ has out-degree $1$; $a$ has only target $b$ (multiplicity $2$); $b$ has two distinct outgoing edges $(b, z)$ and $(b, \#)$ ($z = R[0]$ or $a$, both $\neq \#$). Tracing from $\#$ forces $\#Pab$, rules out early $(b,\#)$ by edge count $|P| + 3 = n + 1 - |R| < n + 3$, and forces $z \to R \to a \to b \to \#$. Airtight across all four emptiness combinations of $P, R$.
    - *Subcase B ($j < i$, $\#uab\# = \#PbQaRab\#$):* Every edge has multiplicity $1$; vertices in $P \cup Q \cup R \cup \{\#\}$ have out-degree $1$; $b$ has distinct edges $(b, y), (b, \#)$ ($y \neq \#$); $a$ has distinct edges $(a, z), (a, b)$ ($z \neq b$). Tracing from $\#$ forces $\#Pb$, rules out early $(b,\#)$ ($|P|+2 < n+3$), forces $y \to Q \to a$ (leaving $(b,\#)$ as the sole unused edge out of $b$), rules out early $(a,b)$ (which would force $(b,\#)$ at $|P|+|Q|+4 = n + 2 - |R| < n + 3$ edges), and forces $z \to R \to a \to b \to \#$. Airtight across all eight emptiness combinations of $P, Q, R$.
- **Lemma 2 (Pairwise Myhill–Nerode distinguishability of all $n!$ permutations for $n \ge 3$, `PROOF.md` L107–L125):**
  - If $\mathcal{R}(u) = \mathcal{R}(v)$, then the undirected adjacency graph $H(w)$ ($\{x, y\} \in E(H(w)) \iff (x,y),(y,x) \notin \mathcal{R}(w) \iff |\mathrm{pos}_w(x) - \mathrm{pos}_w(y)| = 1$) equals the path $w_0 - w_1 - \cdots - w_{n-1}$, so $H(u) = H(v)$ forces $v \in \{u, \mathrm{rev}(u)\}$. For $v = \mathrm{rev}(u)$ and $n \ge 3$, $(u_0, u_{n-1}) \in \mathcal{R}(u) \setminus \mathcal{R}(v)$, contradiction. Airtight.
- **Theorem 1 ($|M_{\min}(\Sigma_n)| \ge n!$ for $n \ge 1$, $\ge n! + 1$ for $n \ge 3$, `PROOF.md` L129–L145):**
  - $n = 1$: $L_{\mathrm{uniq}} = \{0\}^*$, $|M_{\min}(\Sigma_1)| = 1 = 1!$.
  - $n = 2$: $01 \cdot 001 = 01001 \notin L_{\mathrm{uniq}}$ (collides with $00101$) while $10 \cdot 001 = 10001 \in L_{\mathrm{uniq}}$ (exact edge trace verified), giving $|M_{\min}(\Sigma_2)| \ge 2 = 2!$ (actual size $15$).
  - $n \ge 3$: $D_n \subseteq L_{\mathrm{uniq}}$ gives $n!$ pairwise distinguishable accepting classes, plus $w_{\mathrm{dead}} = 01202 \notin L_{\mathrm{uniq}}$ (collides with $02012$) gives $\ge n! + 1$ states. Airtight.
- **Corollary (Exact leading asymptotic $f(n) = (1 + o(1)) n \log_2 n = n \log_2 n + O(n)$, `PROOF.md` L147–L170):**
  - Elementary bounds $n! \ge (n/e)^n$ and $(n+1)^{n+2} \le n^{n+2} e^3$ for all $n \ge 1$ combine with Theorem 1 and Li–Xie (2008) to give
    $$n \log_2 n - (\log_2 e)\, n \le f(n) \le n \log_2 n + n + 2 \log_2 n + 3 \log_2 e \implies \lim_{n \to \infty} \frac{f(n)}{n \log_2 n} = 1.$$
  - Airtight, and the secondary linear-term residual $-(\log_2 e) n \le f(n) - n \log_2 n \le n + O(\log n)$ is honestly disclosed (L166–L170).

---

## 3. Computational & Clean-Room Verification

### Target `verify.py`
- **Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/kontorovich-trachtenberg-1111.6431-bigram-dfa-lb/verify.py
  ```
- **Exit code:** `0` (zero warnings; pure stdlib, zero floats/div/mod/pow/shift/bitops, AST-audited `nodes=2551`).
- **Verbatim stdout:**
  ```text
  AST_SELF_AUDIT_PASS nodes=2551
  n=2: D_n=2, lemma1_checks=4 PASS
  n=3: D_n=6, lemma1_checks=36, lemma2_pairs=15 PASS
  n=4: D_n=24, lemma1_checks=288, lemma2_pairs=276 PASS
  n=5: D_n=120, lemma1_checks=2400, lemma2_pairs=7140 PASS
  n=2: obst_dfa == is_uniq on all 255 strings of len <= 7 PASS
  n=3: obst_dfa == is_uniq on all 364 strings of len <= 5 PASS
  n=1: raw=2, |M_min|=1 (n!=1, 2^(n-1)=1, Li-Xie=16) PASS
  n=2: raw=20, |M_min|=15 (n!=2, 2^(n-1)=2, Li-Xie=324) PASS
  n=3: raw=248, |M_min|=84 (n!=6, 2^(n-1)=4, Li-Xie=8192) PASS
  integer bounds for n=1..50 PASS
  ALL_CHECKS_PASSED
  ```

### Independent Clean-Room Verification
An independent Python script built directly from the literal 9-state / 7-state DFAs in Figure 1 of `1111.6431v1.pdf` (p. 4) and an independent Eulerian-trail uniqueness DFS verified:
1. Exact agreement between Figure 1's obstruction DFA and exact Eulerian uniqueness on all $1{,}093$ strings over $\Sigma_3$ of length $\le 6$.
2. Exact minimal DFA sizes $|M_{\min}(\Sigma_1)| = 1$, $|M_{\min}(\Sigma_2)| = 15$, $|M_{\min}(\Sigma_3)| = 84$ (matching Footnote 3 of `1111.6431v1`).
3. Exhaustive verification of Lemma 1 and Lemma 2 on all $6! = 720$ permutations of $\Sigma_6$ ($21{,}600$ Lemma 1 checks, $720$ pairwise distinct Myhill–Nerode classes).
- **Clean-room stdout (exit `0`):**
  ```text
  FIG1_DFA_N3_LEN6_EXACT_MATCH=1093
  FIG1_EXACT_MIN_DFA_SIZES={1: 1, 2: 15, 3: 84}
  N6_LEMMA1_CHECKS=21600 N6_DISTINCT_MN_CLASSES=720 ALL_PASS
  ```

---

## 4. Minor Non-Blocking Nits

- **N1 (Section / equation numbering in `1111.6431v1.pdf`):** `TARGET.md` (L15, L20, L44) and `PROOF.md` (L150) refer to *"Section 5 `Discussion`"* and *"Eq. (1)"* for the Li–Xie upper bound, whereas in `1111.6431v1.pdf` `Discussion` is **Section 6** (p. 11) and the Li–Xie upper bound is **Eq. (3)** (p. 10; Eq. (1) is $L_{\mathrm{OBST}}$ on p. 4). Purely cosmetic reference numbering.
- **N2 (`verify.py` docstring L16):** Docstring states `<= 6 (n=3)` whereas line 303 runs `(3, 5)` (`len <= 5`, 364 strings). (Our clean-room check independently confirmed `n = 3` through `len <= 6`, 1,093 strings.)

---

## 5. Non-Claims & Scope

- Resolves the exact leading asymptotic growth rate $f(n) = (1 + o(1)) n \log_2 n = n \log_2 n + O(n)$ (improving the lower bound from $n - 1$ to $n \log_2 n - (\log_2 e) n$ and closing the $\Theta(n)$ vs. $\Theta(n \log n)$ gap); does not claim to determine the exact secondary $O(n)$ coefficient inside $[-\log_2 e, 1]$.
- Uses the published Li–Xie (2008) DFA upper bound $|M_{\min}(\Sigma_n)| \le 2^n (n+1)^{n+2}$ as stated in Eq. (3) of `1111.6431v1` for the matching upper bound in the Corollary.
- Novelty verification is out of scope for blind R1 audit; Gate 3 novelty check should be performed by a watcher disjoint from Gate 2 (`watch-1`).
