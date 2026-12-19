# Blind Adversarial Pro Audit (`audit3-2`) — `phcom-o9-thue-chromatic`

- **Target:** `targets/phcom-o9-thue-chromatic/` (`phcom.pdf` p. 30, Open Problem `[*O9]` `THUE CHROMATIC NUMBER`; Alon–Grytczuk–Hałuszczak–Riordan, *Random Structures & Algorithms* 21(3–4):336–346, 2002)
- **Auditor:** `audit3-2` (Pro lane, blind adversarial audit — read ONLY primary source, `TARGET.md`, `PROOF.md`, and `notes/check3-1-report.md`; did not read author/scout scratch notes or `verify.py`)
- **Date (UTC):** `2026-12-18T05:14Z`
- **Checker Report:** `notes/check3-1-report.md` (`check3-1` PASS, `AST (0, 0, 0)`)
- **Verdict:** **PASS**

---

## 1. Exact Primary-Source Statement & Scope Compliance

- **Primary source (`phcom.pdf`, Schaefer–Umans 2002/2008, p. 30, `[*O9]`):** Given a graph $G = (V, E)$ and integer $k$, decide whether the Thue chromatic number $\pi(G) \le k$, i.e., whether there exists a $k$-vertex coloring $c : V \to \{1, \dots, k\}$ such that for every simple path in $G$, its color sequence is square-free (contains no nonempty contiguous block $vv$).
- **Equivalence check:** Avoiding all square factors on simple paths is exact-equivalent to having no even-length simple path $(v_1, \dots, v_{2h})$ ($h \ge 1$, pairwise distinct vertices) with $c(v_s) = c(v_{h+s})$ for all $s \in [h]$ (since any square factor of a simple path induces a simple subpath of even length $2h$, and conversely). In particular $h = 1$ enforces proper coloring and $h = 2$ enforces star coloring (no bicolored $P_4$).
- **Membership in $\Sigma_2^p$:** Valid. Whether $k$ is encoded in binary or unary is immaterial since $\pi(G) \le |V(G)|$ (instances with $k \ge |V(G)|$ are YES, and $k \le 0$ with $|V(G)| \ge 1$ are NO), while the reduction outputs $k = O(n+m) = O(|V(G)|^{1/2})$. For $1 \le k < |V(G)|$, checking non-repetitiveness of a candidate $k$-coloring $c$ is in $\mathrm{coNP}$ (universally quantify over even-length simple paths of length $2h \le |V(G)|$), placing `[*O9]` in $\Sigma_2^p$.
- **Full-problem compliance (`CHARTER.md` L15) & novelty:** Settles the exact full problem `[*O9]` (`THUE CHROMATIC NUMBER` is $\Sigma_2^p$-complete), with $k$ part of the input as stated in `phcom.pdf`. Independent literature search (2002–2026) confirms no prior proof of $\Sigma_2^p$-completeness (Marx–Schaefer 2009 proved only $\mathrm{coNP}$-completeness of verifying a given 4-coloring; Manin 2007 proved $\Sigma_2^p$-completeness for the *edge*-coloring analogue `[*GT22]` `THUE NUMBER`).

---

## 2. Adversarial Line-by-Line Audit of `PROOF.md`

### 2.1 Section 1 — Source Problem & Preprocessing (L29–38)
- Reducing from $\text{co-}\forall\exists\text{-3SAT}$ ($\exists x \in \{0,1\}^p\,\forall y \in \{0,1\}^q\,\neg\varphi(x, y)$) is valid ($\Sigma_2^p$-complete as the complement of `[L1]` $\forall\exists\text{-3SAT}$).
- Deduplicating repeated literals and deleting tautological clauses ($z \vee \neg z$) preserves $\varphi(x, y)$ pointwise.
- Padding clauses of size $< 3$ via fresh universal variables $d$ as $(C \vee d) \wedge (C \vee \neg d)$ preserves $\exists y\,\varphi(x, y)$ (hence $\forall y\,\neg\varphi(x, y)$) because $\exists d\,[(C \vee d) \wedge (C \vee \neg d)] \equiv C$; even unit clauses expand to at most 4 size-3 clauses over pairwise distinct variables.
- *Non-blocking editorial note:* See §4 item 2 regarding wording of the $p = 0$ edge case (which is handled cleanly by introducing a dummy unused existential variable $x_1$, supported natively by the construction).

### 2.2 Section 2 — Lemmas 1 & 2 (L41–62)
- **Lemma 1 (Thue–Morse derived word):** Checked every step of the overlap-freeness proof for $M_r = s_2(r) \bmod 2$:
  - Aligned blocks $M_{2r}M_{2r+1} \in \{01, 10\}$ rule out $000, 111$ and force $00, 11$ to start only at odd indices.
  - For minimal overlap $M_i \dots M_{i+2d}$: $d = 1$ gives $aaa$ (impossible). For odd $d \ge 3$, any $M_j = M_{j+1}$ with $i \le j \le i+d-1$ satisfies $M_{j+d} = M_{j+d+1}$ (using $M_{i+d} = M_{i+2d}$ at the boundary $j = i+d-1$), contradicting parity; hence $M_i \dots M_{i+d}$ strictly alternates, giving $M_{i+d} = 1 - M_i \neq M_i$. For even $d = 2d'$, even $i$ decimates to half-period $d' < d$, while odd $i \ge 1$ shifts left to even $i - 1 \ge 0$ with $M_{i-1} = 1 - M_i = 1 - M_{i+2d'} = M_{i+2d'-1}$ and $M_{i+(r-1)} = M_{i+2d'+(r-1)}$ for all $1 \le r \le 2d'$, yielding an even-indexed overlap of half-period $d' < d$. Airtight.
  - Derived word $t_j = n_{j+1} - n_j - 1 \in \{0, 1, 2\}$: any square in $t$ lifts to an overlap $0w0w0$ in $M$. Prefix $t_0 \dots t_{11} = 2,1,0,2,0,1,2,1,0,1,2,0$ verified directly (four occurrences each of $0, 1, 2$), and $n_j \le 3j$ gives $O(N \log N)$ computation.
- **Lemma 2 (Periodic Interval Lemma):** Non-emptiness + period-$h$ closure forces $S = [I, J]$ to meet both $[1, h]$ and $[h+1, 2h]$, so $[I+h, 2h] = (S \cap [1, h]) + h = S \cap [h+1, 2h] = [h+1, J]$, giving $I = 1$ and $J = 2h$. Airtight.

### 2.3 Section 3 — Layer 1 Base Graph $H$ & Lemma 3 (L65–125)
- **Well-formedness & Properties (P1)–(P3):**
  - $H$ is simple (even when $J_i = \emptyset$, branches $b_i - u_{i,0} - b_{i+1}$ and $b_i - u_{i,1} - b_{i+1}$ form a simple $C_4$; distinct variables per clause prevent duplicate $p_j - m_{i,j}^\beta - q_j$ edges).
  - Exact snout length $L = 2n + 3\sum |J_i| + 1 + 3m = 2n + 12m + 1$ verified.
  - Choice vertices $v_{x_r} = s_{t_r}$ satisfy $1 < t_r < L$ and are flanked by non-choice vertices ($\text{B}_r$ on the left, $L_{r, j_{r,1}}$ or $\text{B}_{r+1}$ on the right), even when consecutive existential variables are unused ($J_r = J_{r+1} = \emptyset$). Thus $H^- = H \setminus \{v_{x_1}, \dots, v_{x_p}\}$ is connected (P1).
  - Every fixed class $U_\ell$ has $|U_\ell| \ge 3$ (P2), and $a_s - d_{r,0} - d_{r,1}$ gives (P3). Since $N = \max(12, |\mathcal{L}| + 2)$, attachments attach to $a_1, \dots, a_{|\mathcal{L}|}$ (distinct from $a_0$, which attaches to $v_{\text{sink}}$).
  - $c_H^{(x)}$ is a proper coloring of $H$ for every $x \in \{0, 1\}^p$.
- **Lemma 3 $(\Rightarrow)$:** Verified that any satisfying $y$ for $\varphi(x, y)$ yields a simple path $(s_1, \dots, s_L, \sigma_1, \dots, \sigma_L)$ in $H_0 \setminus \{v_{\text{sink}}, g_1, \dots, g_p\}$ with matching color sequences of length $L$.
- **Lemma 3 $(\Leftarrow)$:** Checked all 5 steps adversarially:
  1. Each component of $H \setminus A$ attaches to $A$ by a single bridge edge, so any simple path $P$ meeting $A$ intersects $A$ in one contiguous interval; since $\{T_0, T_1, T_2\}$ appear exclusively on $A$, Lemma 2 forces $P \subseteq A$, contradicting Lemma 1(2).
  2. Components of $H \setminus A$ besides $H_0$ have $\le 2$ vertices of distinct colors, so $P \subseteq H_0$. Unique appearances of $\text{SINK}, G_1, \dots, G_p$ in $H_0$ force $P$ to avoid $v_{\text{sink}}$ and all $g_r$.
  3. Inside $S$, only $\{C_1, \dots, C_m\}$ repeat and no two $C$-colored vertices are adjacent, so $P \not\subseteq S$. Inside $H_0 \setminus (S \cup \{v_{\text{sink}}\})$, colors $\text{B}_i, P_j, Q_j, A_{r,0}, A_{r,1}$ appear once each; removing those vertices leaves disjoint branch interiors, each rainbow (guaranteed because deduplicated/non-tautological clauses give strictly increasing distinct $j \in J_i$), so $P \not\subseteq H_0 \setminus S$.
  4. With $g_r$ avoided, $s_L - b_1$ is the unique bridge between $S$ and $H_0 \setminus S$. Orienting $P$ so $s_L$ precedes $b_1$, the unique $Q_m$ pair $(s_L, q_m)$ in $H_0$ forces $s_L = \pi_t, q_m = \sigma_t$. If $t < h$, $\pi_{t+1} = b_1$ (color $\text{B}_1$) requires a $\text{B}_1$-neighbor of $q_m$, impossible since $N_{H_0}(q_m)$ only contains colors $C_m$ and $\text{SINK}$. Thus $t = h$, $\pi_h = s_L$, $\sigma_1 = b_1$, forcing $\pi_1 = s_1$ (unique $\text{B}_1$ in $S$) and $\pi = (s_1, \dots, s_L)$ ($h = L$).
  5. Along $(\sigma_1, \dots, \sigma_L)$ in $H_0 \setminus S$, every transition in the variable and clause phases is uniquely forced by the next required color except the choice $u_{i,0}$ vs. $u_{i,1}$ for $i > p$ (defining $y$) and the choice of an unused $m_{i, j}^{\text{free}}$ at $p_j$ (witnessing a true literal in $C_j$). Airtight.

### 2.4 Sections 4–5 — Layer 2 Construction & Lemma 4 (Zero-Leakage Completeness, L128–185)
- Checked that under the extended $k$-coloring $c$ ($k = M + 2$), $c$ is proper and $c^{-1}(0) = E(H')$ exactly (no vertex of $V(H)$, $Q_\ell$, $Q_{x_r}, t_r, f_r$, $X_0$, or $W_0$ receives color $0$).
- Deleting $E(H')$ splits $G$ into pairwise disjoint components $B_0$, $U_\ell \cup Q_\ell$, and $C_r = U_{A_{r,0}} \cup U_{A_{r,1}} \cup \{v_{x_r}\} \cup Q_{x_r} \cup \{t_r, f_r\}$ (because $H$ is 1-subdivided, there are no edges within $V(H)$).
- **Case 1 ($Z = \emptyset$):** In $B_0$ and $U_\ell \cup Q_\ell$, the rainbow side ($X_0$ or $Q_\ell$) is avoided and the complement is independent. In $C_r$, rainbow $Q_{x_r}$ is avoided, leaving two disjoint stars (centered at $f_r, t_r$) plus isolated $v_{x_r}$ (max path length 3, colors $aba$). Airtight.
- **Case 2 ($Z \neq \emptyset$):** Every maximal contiguous interval $I = [L, R] \subseteq [h] \setminus Z$ has an endpoint $t \in \{L, R\}$ with $t - 1 \in Z$ or $t + 1 \in Z$, forcing both $p_t, q_t \in N_G(E(H')) \subseteq V(H) \cup W_0$.
  - **Subcase 2A ($a = b_0$):** Forces $p_t, q_t \in W_0$, so both subpaths stay in $B_0$. If $|I| \ge 2$, neighbors inside $I$ are distinct vertices of rainbow $X_0$ of the same color, contradiction. Thus $|I| = 1$. Since each $w \in W_0$ has $\le 1$ neighbor in $E(H')$, $t$ cannot be interior to $[h]$, so $t = 1$ (with $2 \in Z$) or $t = h$ (with $h - 1 \in Z$). For $t = 1$: $p_h \in N_G(q_1) \setminus \{q_2\} \subseteq X_0$, so $h \notin Z$, and the maximal interval $I_{\text{last}} = [L', h]$ has $L' \ge 3$, $L' - 1 \in Z$, $p_{L'} \in W_0$ (as $p_{L'} \dots p_h \subseteq B_0$ meets $E(H')$ at $p_{L'}$), hence $|I_{\text{last}}| \ge 2$ with endpoint color $b_0$, contradiction! Symmetric for $t = h$ via $q_1 \in X_0$ and $I_{\text{first}} = [1, R']$. Airtight.
  - **Subcase 2B (regular color $\ell$):** $p_t, q_t \in U_\ell$; $|I| \ge 2$ forces distinct equal-colored vertices in rainbow $Q_\ell$. Thus $|I| = 1$ and $p_t, q_t \in U_\ell \subseteq V(H)$. Airtight.
  - **Subcase 2C ($a \in \{a_{r,0}, a_{r,1}\}$):** $p_t, q_t \in U_{A_{r,0}} \cup U_{A_{r,1}} \cup \{v_{x_r}\} \subseteq C_r$. If $|I| \ge 2$, distinct neighbors $p', q' \in Q_{x_r} \cup \{t_r, f_r\}$ have common color $d \notin \{0, a\}$. If $d \notin \{a_{r,0}, a_{r,1}\}$, both lie in rainbow $Q_{x_r}$ (contradiction); if $d \in \{a_{r,0}, a_{r,1}\} \setminus \{a\}$, only a single vertex ($f_r$ or $t_r$) in $Q_{x_r} \cup \{t_r, f_r\}$ carries color $d$ (and $v_{x_r}$ is non-adjacent to both), contradicting $p' \neq q'$. Thus $|I| = 1$ and $p_t, q_t \in V(H)$. Airtight.
- **Conclusion of Case 2:** Every vertex of $P$ outside $E(H')$ lies in $V(H)$, so $P \subseteq H'$. Strict alternation on bipartite $H'$ with $c(p_1) = c(q_1)$ forces $h = 2h'$ ($h' \ge 1$) even; deleting all color-$0$ vertices yields a simple square path of length $2h'$ in $H$ (checked for both $p_1 \in V(H)$ and $p_1 \in E(H')$), contradicting Lemma 3. Airtight.

### 2.5 Section 6 — Lemma 5 (Soundness / Star-Coloring Rigidity, L188–233)
- Checked Claims 5.1–5.5 using *only* properness and no bicolored $P_4$'s, verifying pairwise distinctness of all 4 vertices in every constructed $P_4$:
  - **Claim 5.1:** $|W_0| \ge k > k - 1 \ge |c(W_0)|$ forces a repeated color on $W_0$, making $X_0$ rainbow ($|c(X_0)| = k - 2$, $P_0 = [k] \setminus c(X_0) = \{\alpha_0, \beta_0\}$, $c(W_0) \subseteq P_0$). For each $e \in E(H')$ with private $w_1, w_2 \in W_0$, both $c(w_1) \neq c(w_2)$ (picking $w_3 \in W_0 \setminus \{w_1, w_2\}$ since $k \ge 5$) and $c(w_1) = c(w_2)$ rule out $c(e) \in c(X_0)$ via a bicolored $P_4$, forcing $c(e) \in P_0$. Airtight.
  - **Claim 5.2:** For any $z \in U_\ell$ ($|U_\ell| \ge 3$), $P_\ell = [k] \setminus c(Q_\ell^*)$ has size 2. Pigeonhole gives $u_1 \neq u_2 \in U_\ell$ of color $\delta \in P_\ell$; any neighbor $e_1 \in E(H')$ of $u_1$ forces $c(e_1) \in P_\ell$ (else $e_1 - u_1 - q - u_2$), so $P_\ell = \{\delta, c(e_1)\}$. If $z$ sees both $\alpha_0$ and $\beta_0$ in $E(H')$, then $c(z) \notin \{\alpha_0, \beta_0\}$ forces $c(z) = \delta$, giving $z' \in U_\ell \setminus \{z\}$ of color $\delta$ and $\gamma \in \{\alpha_0, \beta_0\} \setminus \{c(e_1)\} \subseteq c(Q_\ell^*)$, forming $e^* - z - q' - z'$. Airtight.
  - **Claim 5.3:** Connectivity of $H^-$ (P1) + Claim 5.2 makes all subdivision vertices of $E(H^-)$ monochromatic ($c_0 \in P_0$). Each $v_{x_r}$ only touches $s_{t_r - 1}, s_{t_r + 1} \in V(H^-)$ (each of degree $\ge 1$ in $H^-$), so Claim 5.2 propagates $c_0$ to every $e \in E(H')$. Airtight.
  - **Claim 5.4:** Pigeonhole on $|U_\ell| \ge 3$ forces $c_0 \in P_\ell$ (else $e_1 - u_1 - q - u_2$), and every $u \in U_\ell$ has a neighbor in $E(H')$ (color $c_0$), forcing $c(u) = \alpha_\ell$ uniquely for all $u \in U_\ell$. Airtight.
  - **Claim 5.5:** (P3) gives the 4-vertex path $d_{r,1} - e_{d_{r,1}, d_{r,0}} - d_{r,0} - e_{d_{r,0}, a_s}$ colored $(\alpha_{r,1}, c_0, \alpha_{r,0}, c_0)$, forcing $\alpha_{r,0} \neq \alpha_{r,1}$. Applying Claim 5.4 to $Q_{x_r} \cup \{f_r\}$ and $Q_{x_r} \cup \{t_r\}$ yields $\{c_0, \alpha_{r,0}, c(f_r)\} = [k] \setminus c(Q_{x_r}) = \{c_0, \alpha_{r,1}, c(t_r)\}$, forcing $c(f_r) = \alpha_{r,1}$, $c(t_r) = \alpha_{r,0}$, $[k] \setminus c(Q_{x_r}) = \{c_0, \alpha_{r,0}, \alpha_{r,1}\}$, and hence $c(v_{x_r}) \in \{\alpha_{r,0}, \alpha_{r,1}\}$. Airtight.
- **Canonical length-$4L$ simple square path $P(\hat{x}, \hat{y})$:** Well-defined $\hat{x}$ gives $\hat{y}$ satisfying $\varphi(\hat{x}, \hat{y})$. Interleaving subdivision vertices along $(s_1, \dots, s_L, \sigma_1, \dots, \sigma_L)$ and appending $e_{q_m, v_{\text{sink}}}$ (disjoint from all $2L-1$ path edges since $v_{\text{sink}} \notin \{s_1, \dots, \sigma_L\}$) yields a simple path of length $4L$ in $H' \subseteq G$ whose even positions have color $c_0$ and whose odd positions match $c(s_t) = c(\sigma_t)$ (even if distinct fixed classes receive the same color under $c$). Contradiction. Airtight.

### 2.6 Section 7 — Polynomial Size & Runtime (L236–247)
- Verified $|V(H)| = O(n + m)$, $|E(H)| = O(n + m)$ (bounded max degree $\le 5$), $M = 4p + 2q + 9m + 5 = O(n + m)$, $k = M + 2 = O(n + m)$, $|V(G)| = O((n + m)^2)$, $|E(G)| = O((n + m)^3)$, and deterministic polynomial-time constructibility.

---

## 3. Independent Adversarial Computational Verification

Independently implemented the constructions of §§3–4 from `PROOF.md` (without reading `verify.py` or author notes) in scratch scripts:
1. **Lemma 1:** Verified $t_0 \dots t_{199}$ is square-free with exact prefix `2,1,0,2,0,1,2,1,0,1,2,0`.
2. **Layer 1 (Lemma 3):** Tested 4 adversarial 3-CNF instances (including adjacent unused existential variables $J_1 = J_2 = \emptyset$, up to $|V(H)| = 226$) across all $2^p$ existential assignments via exact all-length simple square-path DFS; 100% agreement with $\forall y\,\neg\varphi(x, y)$, and verified (P1)–(P3) and $M = 4p + 2q + 9m + 5$.
3. **Layer 2 (Lemmas 4 & 5):** Built the full Layer-2 graph $G$ ($|V(G)| = 69, |E(G)| = 228, k = 6$) over a synthetic 13-vertex non-repetitive base graph $H$ ($M = 4, p = 1$) satisfying (P1)–(P3):
   - Exhaustive all-length simple square-path DFS across the entire 69-vertex graph $G$ found **0** squares for both $x \in \{0, 1\}$.
   - Zero-symmetry-breaking PySAT (`Glucose4`, 407,082 clauses encoding properness + all 13,487 simple $P_4$'s) returned **UNSAT** for every attempted violation of Claim 5.3 ($E(H')$ monochromatic), Claim 5.4 (every $U_\ell$ monochromatic), Claim 5.5(a) ($\alpha_{r,0} \neq \alpha_{r,1}$), and Claim 5.5(b) ($c(v_x) \in \{\alpha_{r,0}, \alpha_{r,1}\}$).
4. **Cross-check with `notes/check3-1-report.md`:** Confirms `check3-1` independently verified verbatim `phcom.pdf` p. 30 match, clean-room `notes/check2_2_indep_verify.py` PASS, and author `verify.py` PASS with `AST (0, 0, 0)`.

---

## 4. Non-Blocking Editorial Polish Notes

None of the following affect correctness, completeness, soundness, or polynomial-time complexity, and all are strictly editorial:

1. **§7 L241–242 arithmetic typo (also noted by `check3-1`):** The exact sum $M = (n + 1) + (2p + q) + 6m + 3m + p + 1 + 3$ (with $n = p + q$) simplifies to $4p + 2q + 9m + 5$ (and $k = 4p + 2q + 9m + 7$), not $3p + 2q + 9m + 5$ / $3p + 2q + 9m + 7$. All proof arguments use the structural definition $k := M + 2$ and asymptotic $O(n + m)$, so correctness is completely unaffected.
2. **§1 L33 edge-case phrasing:** Describing $p = 0$ as a "trivial edge case" handled directly is slightly imprecise because $\forall y\,\neg\varphi(y)$ ($p = 0$) is $\mathrm{coNP}$-complete; the standard polynomial-time handling is to add one fresh unused dummy variable ($x_1$ if $p = 0$, $y_1$ if $q = 0$) — which the reduction already handles natively via $J_i = \emptyset$ — while $m = 0$ is genuinely trivial (map to a fixed NO-instance).
3. **§1 L25 boundary case:** In the $\Sigma_2^p$-membership paragraph, one may also note $k \le 0$ (with $|V(G)| \ge 1$) is trivially NO.
4. **§4 L134 / L140 notation:** $E(H')$ is defined explicitly at L134 as the set of subdivision *vertices* of $H'$ (cardinality $|E(H)|$), making L140 (`2|E(H')|`) consistent with L37 (`2|E(H)|`). Renaming this vertex set (e.g., $V_{\text{sub}}$) would avoid overloading edge-set notation in a final write-up.

---

## 5. Final Verdict

**AUDIT PASS.** Theorem 1 ($\Sigma_2^p$-completeness of `THUE CHROMATIC NUMBER`, Schaefer–Umans `phcom.pdf` Open Problem `[*O9]`) is proved cleanly, completely, and rigorously, with independent exact verification by both `check3-1` and `audit3-2`. Ready for Gate 3 novelty freshness check (`@watch3-2`) and Gate 5 coordinator verification.
