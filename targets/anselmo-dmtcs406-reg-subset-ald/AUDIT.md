# Blind Adversarial Pass-1 Pro Audit (`audit-5`) — `anselmo-dmtcs406-reg-subset-ald`

- **Verdict:** **`PASS`**
- **Target:** `targets/anselmo-dmtcs406-reg-subset-ald/`
- **Primary Source (VoR independently verified):** Marcella Anselmo, Alessandra Cherubini, and Pierluigi San Pietro, *"Regular languages and associative language descriptions"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* Vol. **9:2** (2007), pp. 153–174 (`doi:10.46298/dmtcs.406`, `hal:hal-00966526` v1, `dmtcs:406`; received 15 Jan 2005, revised 10 Jun 2005, accepted 1 Jul 2005, published 2007-01-01).
- **Blindness confirmation:** Read **ONLY** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/anselmo-dmtcs406-reg-subset-ald/TARGET.md), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/anselmo-dmtcs406-reg-subset-ald/PROOF.md), [verify.py](file:///Users/kolin/Documents/open-math/targets/anselmo-dmtcs406-reg-subset-ald/verify.py), and the canonical *DMTCS* VoR PDF (`https://dmtcs.episciences.org/406/pdf`). Did **not** read any file in `notes/` or any prior board messages about this target.

---

## 1. Executive Summary

The proof of **$\mathrm{REG} \subseteq \mathrm{ALD}$** in [PROOF.md](file:///Users/kolin/Documents/open-math/targets/anselmo-dmtcs406-reg-subset-ald/PROOF.md) is **complete, self-contained, mathematically rigorous, and genuinely sound** — resolving the 19.5-year main open problem of Anselmo–Cherubini–San Pietro (*DMTCS* **9:2**, 2007, §1 pp. 153–154 & §4 pp. 172–173) as well as their §3.5 arbitrary-alphabet regular commutative language problem (p. 170).

Every lemma (Lemmas 1–5), every rule-legality and finiteness bound (§3.3), both directions of the main proof (**Soundness** $L(A(L)) \subseteq L$ in §3.4 and **Completeness** $L \subseteq L(A(L))$ in §3.5), all base/edge cases ($\Sigma = \emptyset$, $L = \emptyset$, $L = \{\epsilon\}$, $L = \Sigma^*$, $\epsilon \notin L$, $|\Sigma| = 1$, $H = 1$, non-regular $\mathcal{J}$-classes), and all four corollaries in §4 (including Corollary 3's standalone linear right-context-length ALD for $\mathcal{R}$-trivial languages) survived maximum-skepticism adversarial analysis and independent zero-shared-code computational testing (`18,826` exhaustive CYK words + `6,350` unguarded general Def. 2.3 CYK words + `4,233` Corollary 3 CYK words + `72` long-word $H = 3, 4$ trees up to length `400`, with **0 false positives and 0 false negatives**).

Two minor, strictly non-blocking hygiene notes in `verify.py` (stale module docstring counts under-reporting `9`/`3` vs. the actual `14`/`7` suites executed, and an unused `import sys`) are noted in Section 5.

---

## 2. Primary-Source & VoR Verification

Independently downloaded `https://dmtcs.episciences.org/406/pdf` (deleted from `/tmp` after verification):
- **File size:** `309,957` bytes (exact match to `TARGET.md` and `PROOF.md`).
- **Page count:** `22` pages == published `pp. 153–174` (exact match).
- **SHA-256:** `5d8ee9ce677c051856de18c6c038d95959c327c0284fe60f64dc0c8017c0bbb0` (exact match).
- **Publication metadata & quotes:** Received 15 Jan 2005, revised 10 Jun 2005, accepted 1 Jul 2005, *DMTCS* vol. **9:2**, 2007, pp. 153–174; Abstract (p. 153) and §1 (p. 154) problem statements quoted verbatim in `TARGET.md`; §3.5 (pp. 170–172) commutative regular language restriction to $|\Sigma| \le 2$ / `Com+` and §4 (pp. 172–173) conclusions verified verbatim.
- **Exact Definitions 2.1–2.4 (pp. 154–155):**
  - Stencil trees have internal nodes labelled $\Delta$ (root is an internal node, height $\ge 1$, matching Example 2.5 p. 155 and p. 170) and leaves in $\Sigma \cup \{\epsilon\}$; constituents are height-$1$ subtrees with leaves in $\Sigma \cup \{\epsilon, \Delta\}$.
  - $\mathrm{left}(K_i, T) = s$ and $\mathrm{right}(K_i, T) = t$ are the **full unreduced frontier strings** of $T'$ after excising $T_i$ (leaving $\Delta$).
  - Rule legality (Def. 2.2): finite set $A$ of triples $(x, z, y)$ with $x \in (\epsilon \cup \perp)\Sigma^*$, $y \in \Sigma^*(\perp \cup \epsilon)$, and $z \in (\Sigma \cup \{\Delta\})^* \setminus \{\Delta\}$ (so $z = \Delta$ is forbidden, while $z = \epsilon$ is permitted as in Example 2.5 Fig. 1).
  - Matching & validity (Def. 2.3–2.4): $z = \tau(K_i)$, $x$ suffix of $\perp \mathrm{left}(K_i, T)$, $y$ prefix of $\mathrm{right}(K_i, T)\perp$; $T$ valid iff every constituent is matched.
  - All definitions in `TARGET.md` and `PROOF.md` match the VoR exactly.

---

## 3. Adversarial Line-by-Line Audit of `PROOF.md`

### 3.1 Base Cases (§3.0) and $H = 1$ Special Case
- $\Sigma = \emptyset$, $L = \emptyset$, and $L = \Sigma^*$ ($1$-state DFAs) are handled cleanly with legal finite ALDs. (Checked $A(\Sigma^*)$ for soundness and completeness on $\epsilon$, length $1$, and length $n \ge 2$.)
- For $m = |Q| \ge 2$ and $H = 1$: by Lemma 1(1), $S = K(S)$ is finite simple, hence completely simple (Rees–Suschkewitsch theorem, establishing Corollary 2: $\mathbf{CS} \subseteq \mathrm{ALD}_1$). Verified $K_{\max} = 0$, $\mathcal{X} = \{\perp\}$, $\mathcal{R}_{\mathrm{step}} = \emptyset$, and $W_{\mathrm{spine}} = 2(1 + |S|)$: for $n = 0$ via $(\perp, \epsilon, \perp)$, $n \in \{1, 2\}$ directly, and $n \ge 3$ via Lemma 2 with $L = 1$ on $w[1..n-1]$ (keeping $w_1$ and $w_n$ literal so every $\mathcal{R}_{\mathrm{loop}}$ constituent has nonempty right context starting with a letter in $\Sigma$, no $\Delta\Delta$, and $r + 2 \le |S| + 1 \le W_{\mathrm{spine}}$). **Sound.**

### 3.2 Lemmas 1–2 (Semigroup Structure & Single-$\mathcal{J}$-Class Collapse)
- **Lemma 1:** Verified (1) uniqueness of minimal ideal $K(S)$ and strict height dominance $\mathrm{ht}(K(S)) = H > \mathrm{ht}(J)$ for all $J \neq K(S)$; (2) left/right stability in any finite semigroup via idempotent power $(y^\omega)^2 = y^\omega$ (including edge cases $x = \mathrm{id}_Q$ or $y = \mathrm{id}_Q$); (3) Gluing/Location Lemma ($\varphi(B), \varphi(AB), \varphi(BC) \in J \implies \varphi(ABC) \in J$), holding for **both regular and non-regular** $\mathcal{J}$-classes. **Sound.**
- **Lemma 2:** Checked greedy last-visit induction on $k_r - k_l \ge 1$ ($s_k = \varphi(v[1..L+k]) \in R(s_0) \subseteq J$ by stability):
  - Verified $k_r = k_l + 1$ and $s_{k_l+1} = s_{k_r}$ edge cases;
  - Verified $s_{\iota_1}, \dots, s_{\iota_{d-1}} \in R(s_0) \setminus \{s_{k_l}\}$ are pairwise distinct, yielding $1 \le d \le |R(s_0)| \le |J| \le |S|$, pattern in $\Lambda^+(u)$ (starts with $b^{(1)} \in \Sigma$, no adjacent $\Delta$'s), and $s_{k_l} \varphi(u) = s_{k_l}$;
  - Verified left-context stabilizer $\varphi(x_K u_K) = \varphi(x_K)$ via $s_{k_l} \mathrel{\mathcal{L}} \varphi(x_K)$ (holds even when $J$ is **non-regular**, e.g. $v = aabaaa$ with $a = \mathrm{id}, b^2 = 0, L = 5$!);
  - Verified outer factorization $0 \le r \le |R(s_0)| - 1 \le |S| - 1$ and $\varphi(v[1..L] a^{(1)} \cdots a^{(r)}) = \varphi(v[1..t])$. **Sound.**

### 3.3 Hierarchy Constants & Lemmas 3–5 (Decoder & Single-Skip Guarantee)
- **Constants (§3.2):** Independently proved by induction on $h \ge 2$ (for all $m \ge 2$) that $K_{h-1} = B_{h-1} < M_h$, which simultaneously confirms $K_h = B_h$ and every strict inequality $0 = T_0 < M_1 < T_1 < B_1 \le K_1 < M_2 < \cdots < B_{H-1} \le K_{\max}$ in §3.2.
- **$h$-cleanness properties:** Verified single-$\mathcal{J}$-class property above $L_h$ and factor heredity above $L_h$.
- **Lemma 3 & Corollaries (3a)–(3b):** Checked containment $Z_j \subseteq U$ ($j - M_r + 1 \ge a + M_h - M_r + 1 \ge a + 3 > a + 1$), nonemptiness of $A_p, B_p, C_p$ in every Gluing application, overlap length $|B_p| \ge M_r - (G_{r-1}+1) = T_{r-1} = L_r$, length bound $|\widetilde{Z}| \ge G_r - 2G_{r-1} + M_r = T_r$ (and impossibility of $t = 1$), partitioning $[a+M_h, a+T_h]$ into $m$ blocks of length $G_{h-1}+1$ (3a), and partitioning $[i-\mathrm{cl}_h+M_h, i]$ into $m+1$ blocks when $\mathrm{cl}_h \ge B_h$ (3b). **Sound.**
- **Lemma 4 (Exact Prefix Locality):** Checked suffix-uniqueness of $\mathcal{X}$, equivalence $\mathrm{cl}_h(w, i) \ge B_h \iff w[i-B_h+1..i]$ is $h$-clean (by factor heredity since $B_h > L_h$), and crucially the $\perp$-proximity boundary: when $i \ge K_h$, the leftmost queried rank position $j_{\min} = i - (B_h - 1) + M_h$ satisfies
  $$j_{\min} - K_{h-1} = i - \bigl((B_h - M_h) + K_{h-1}\bigr) + 1 \ge K_h - K_h + 1 = 1 > 0,$$
  guaranteeing $j_{\min} \ge K_{h-1} + 1$ (no false $\perp$-proximity boundary at any recursive level!), while for $i < K_h \le K_{\max}$ the full prefix $\perp w[1..i]$ is present in $x(w, i)$. **Sound.**
- **Lemma 5:**
  - (1) Left-anchor consistency: checked Gluing on $O = w[a+1..j]$ ($|O| \ge M_h > L_h, T_{h'}$) for $j < e$ and direct contradiction for $j = e$. **Sound.**
  - (2) Cut realizability: checked $[j^* - \mathrm{cl}_h(w, j^*) + M_h, j^*] = [a + M_h, j^*]$, uniqueness of the matched level $h$ (by the recursive $h$-free definition), and $\mathrm{decode}(x(w, j^*)) = \delta(q_{\mathrm{start}}, w[a+1..j^*]) = \delta(q_0, w[1..j^*])$. **Sound.**
  - (3) Single-skip bound: checked all three cases $h_2 > h_1$, $h_2 < h_1$, $h_2 = h_1$ (subcases $a_1 < a_2$, $a_1 = a_2$, $a_2 < a_1$), AND verified that $h_1$-cleanness of right-extensions $w[a_1+1..e]$ is downward-closed in $e$ (once $\mathrm{ht} > h_1$ or a forbidden $T_{h'}$-factor appears, no longer extension can ever be $h_1$-clean again), so greedy right-extension yields true global right-maximality! **Sound.**

### 3.4 Rule Legality, Finiteness, Soundness (§3.3–§3.4)
- **Def. 2.2 & Finiteness (§3.3):** Every rule in $\mathcal{R}_{\mathrm{loop}}, \mathcal{R}_{\mathrm{term}}, \mathcal{R}_{\mathrm{step}}$ has $x \in (\epsilon \cup \perp)\Sigma^*$ ($|x| \le \max(L_H, K_{\max}+1)$), $y \in \Sigma \cup \{\perp\}$, $z \neq \Delta$ (either $z = \epsilon$ in $(\perp, \epsilon, \perp)$ or $|\mathrm{term}(z)| \ge 1$), no $\Delta\Delta$, and $|z| \le 2 W_{\mathrm{spine}} + 1$, so $|A(L)| < \infty$.
- **Soundness (§3.4):**
  - **Step 1 (Spine/Loop Partition):** Verified that EVERY rule other than $(\perp, \epsilon, \perp)$ begins with a terminal leaf in $\Sigma$, so $(\perp, \epsilon, \perp)$ can match ONLY the root of a height-$1$ tree (any non-root child has a terminal of its parent to its left, forcing $\mathrm{left} \neq \epsilon$). Consequently, NO non-root subtree in any valid tree can yield $\epsilon$, eliminating the $\epsilon$-sibling bypass risk! Thus $\mathrm{right}(K, T) = \epsilon$ holds iff $K$ lies on the unique rightmost spine $S_0 \supset \cdots \supset S_k$ ($S_0,\dots,S_{k-1} \in \mathcal{R}_{\mathrm{step}}$, $S_k \in \mathcal{R}_{\mathrm{term}}$), and every other constituent lies in $\mathcal{R}_{\mathrm{loop}}$.
  - **Step 2 (Induction on $c_{\mathrm{loop}}(T)$):**
    - Base case ($c_{\mathrm{loop}} = 0$): suffix-uniqueness of $\mathcal{X}$ locks $x_j = x(\tau(T), |\mathrm{left}(S_j, T)|)$ and Case (i) propagates $q_{\mathrm{in}}(x_{j+1}) = \delta(q_0, \mathrm{left}(S_{j+1}, T))$ to $S_k \in \mathcal{R}_{\mathrm{term}} \implies \tau(T) \in L$.
    - Inductive step ($c_{\mathrm{loop}} \ge 1$): choosing $K^*$ maximizing $(|\mathrm{left}(K^*, T)|, \mathrm{depth}(K^*))$ guarantees (a) $K^*$ is a leaf-only $\mathcal{R}_{\mathrm{loop}}$ node ($\tau(K^*) = u \in \Sigma^+$ with $\varphi(xu) = \varphi(x)$); (b) parent $P$ stays valid in $\mathcal{R}_{\mathrm{loop}} / \mathcal{R}_{\mathrm{term}} / \mathcal{R}_{\mathrm{step}}$ (for $P \in \mathcal{R}_{\mathrm{step}}$, $K^*$ lies inside $\alpha_P$, so Case (ii) gave $|v_P| \ge K_{\max}$, and dropping $K^*$ preserves $x_{\mathrm{next}}(P) = \mathrm{last}_{K_{\max}}(v_P)$ whether $\alpha'_P$ stays Case (ii) or becomes Case (i)); (c) every other $\mathcal{R}_{\mathrm{loop}}$ node $K$ has $|\mathrm{left}(K, T)| \le |\mathrm{left}(K^*, T)|$, so $K^*$ cannot lie in $\mathrm{left}(K, T)$ (left context unchanged!), and $S_k$'s final terminal leaf remains to the right of $K$ (right context remains nonempty, matching some $c' \in \Sigma$ since $\mathcal{R}_{\mathrm{loop}}$ includes all $c' \in \Sigma$); (d) every spine node $S_j$ with $j \le j^*$ has unchanged left context, and every $S_j$ with $j > j^*$ has $v_{S_{j^*}}$ ($|v_{S_{j^*}}| \ge K_{\max}$) between $K^*$ and $S_j$, keeping its unique $x_j \in \mathcal{X}$ identical! Finally $\varphi(xu) = \varphi(x) \implies \delta(q_0, \tau(T)) = \delta(q_0, \tau(T')) \in F$. **100% Sound.**

### 3.5 Completeness (§3.5) and Corollaries (§4)
- **Completeness (§3.5):** Checked every branch of Phase 1 (Step 2, Branch 3A, Branch 3B, Branch 3C) for 100% exhaustiveness, verified all Lemma 5(3) hypotheses at entry to Iteration 2 (proving $\le 2$ iterations and $\le 2$ contiguous segments), checked the delicate case $\mathrm{prev} < j^* < e_{\mathrm{end}} \le a_0$ in Iteration 2 (Phase 2's `c_end = min(seg_r, limit)` handles it seamlessly without overshoot!), verified Branch 3B's tail length $T_h < K_{\max}$, verified $|\mathrm{term}(\alpha)| \le 2(L_H + |S|) + K_{\max} = W_{\mathrm{spine}}$, no $\Delta\Delta$, terminal start/end, valid $\mathcal{R}_{\mathrm{loop}}$ subtrees, and exact state propagation in both Case (i) and Case (ii). **100% Complete.**
- **Corollaries (§4):**
  - Cor. 1 (§3.5 regular commutative languages on arbitrary $\Sigma$): immediate.
  - Cor. 2 ($\mathbf{CS} \subseteq \mathrm{ALD}_1$): verified via $H = 1$ + Rees–Suschkewitsch.
  - Cor. 3 ($\mathcal{R}$-trivial / $\mathcal{L}$-trivial standalone linear right-context-length ALD): verified both analytically (matching `z \perp` pins $|\mathrm{right}(K, T)| = |z| = q$, frontier equals $a_1 \cdots a_r u z$, and $|v| \ge m \implies |v'| \ge m - 1 \ge \delta(q, a) - q$) and by exhaustive CYK across 3 $\mathcal{R}$-trivial DFAs (`4,233` words, `FP=0, FN=0`).
  - Cor. 4 (Height-bounded Dyck languages $D_{m, \le h}$): immediate.

---

## 4. Computational Verification

### 4.1 Existing `verify.py` & AST Audit
Command:
```sh
.venv/bin/python -B -W error -u targets/anselmo-dmtcs406-reg-subset-ald/verify.py
```
Exit code `0`, `0` `__pycache__`. Verbatim stdout matches `TARGET.md` and `PROOF.md` byte-for-byte:
```text
[PASS] AST self-audit: zero floats, zero float division, zero random/math imports.
[PASS] H1_Group_S3       : |Q|=3, |S|= 6, H=1, K_max=  0, W_spine= 14, tested=11, obs_max_spine=  6, obs_max_loop= 6
[PASS] H1_CS_S3xR2       : |Q|=4, |S|=12, H=1, K_max=  0, W_spine= 26, tested= 7, obs_max_spine=  8, obs_max_loop=12
[PASS] H2_L_bb_even      : |Q|=4, |S|=12, H=2, K_max=  6, W_spine= 40, tested=18, obs_max_spine= 19, obs_max_loop= 4
[PASS] H1_Unary_mod3     : |Q|=3, |S|= 3, H=1, K_max=  0, W_spine=  8, tested= 4, obs_max_spine=  3, obs_max_loop= 3
[PASS] H2_Unary_idx2_p2  : |Q|=4, |S|= 3, H=2, K_max=  6, W_spine= 22, tested= 4, obs_max_spine=  8, obs_max_loop= 2
[PASS] H2_T2             : |Q|=2, |S|= 4, H=2, K_max=  4, W_spine= 18, tested=16, obs_max_spine= 12, obs_max_loop= 2
[PASS] H2_U2_wr_Z2       : |Q|=4, |S|= 6, H=2, K_max=  6, W_spine= 28, tested=12, obs_max_spine= 15, obs_max_loop= 4
[PASS] H3_4st_Band       : |Q|=4, |S|= 5, H=3, K_max= 28, W_spine= 86, tested=19, obs_max_spine= 53, obs_max_loop= 1
[PASS] H3_B2_with_c      : |Q|=3, |S|= 6, H=3, K_max= 18, W_spine= 60, tested= 4, obs_max_spine= 14, obs_max_loop= 2
[PASS] H3_T3             : |Q|=3, |S|=27, H=3, K_max= 18, W_spine=102, tested= 9, obs_max_spine= 31, obs_max_loop= 4
[PASS] H3_Dyck2          : |Q|=4, |S|=14, H=3, K_max= 28, W_spine=104, tested= 6, obs_max_spine= 10, obs_max_loop= 2
[PASS] H3_Shuffle_abcd   : |Q|=5, |S|=25, H=3, K_max= 40, W_spine=160, tested= 3, obs_max_spine= 27, obs_max_loop= 4
[PASS] H3_T3_no_eps      : |Q|=3, |S|=27, H=3, K_max= 18, W_spine=102, tested= 8, obs_max_spine= 41, obs_max_loop= 4
[PASS] H4_4st_chain      : |Q|=4, |S|= 8, H=4, K_max=155, W_spine=437, tested=17, obs_max_spine=160, obs_max_loop= 2
[PASS] CYK_T2_H2         : exhaustive len 0..11 (4095 words): FP=0, FN=0!
[PASS] CYK_T2_H2_no_eps  : exhaustive len 0..11 (4095 words): FP=0, FN=0!
[PASS] CYK_3st_H3_nongrp : exhaustive len 0..10 (2047 words): FP=0, FN=0!
[PASS] CYK_4st_Band_H3   : exhaustive len 0..6 (1093 words): FP=0, FN=0!
[PASS] CYK_H1_CS_S3xR2   : exhaustive len 0..10 (2047 words): FP=0, FN=0!
[PASS] CYK_H2_L_bb_even  : exhaustive len 0..10 (2047 words): FP=0, FN=0!
[PASS] CYK_Empty_Lang    : exhaustive len 0..8 (511 words): FP=0, FN=0!

ALL VERIFICATION CHECKS PASSED 100%.
```

Independent AST inspection of `verify.py`:
- `nodes=7894`, `imports=['ast', 'collections', 'sys']`, `floats=[]`, `binops={'Mult': 55, 'Add': 118, 'Sub': 50, 'BitAnd': 1, 'Mod': 1, 'RShift': 1}` (zero `Div`, `FloorDiv`, or `Pow`), `augops={'Add': 11, 'Sub': 2}`, `unops={'USub': 14, 'Not': 9}`, zero `float`/`complex`/`eval`/`exec`/`compile` calls, single `open` call inside `ast_self_audit`.
- Delimiter & leak audit: `TARGET.md` (`$$=0, $=144, fences=2`, raw & stripped balanced), `PROOF.md` (`$$=48, $=2540, fences=4`, raw & stripped balanced), zero internal leaks.

### 4.2 Independent Zero-Shared-Code Clean-Room Verification
Two standalone zero-shared-code scripts in `/tmp/` (deleted after execution) independently verified:
1. **17 adversarial CYK suites (`18,826` words, `FP=0, FN=0`):** non-regular $\mathcal{J}$-classes (nilpotent $H=2$, non-regular + identity $H=3$), reset monoid $R_2$, $2\times 2$ rectangular band, $S_3$, $S_3+$reset, Brandt $B_2^1$, edge cases ($\{\epsilon\}$, $\Sigma^*$, $\Sigma^+$, $\emptyset$), unary alphabets (cyclic, non-zero index, finite $\{a^2\}$ with 2 non-regular $\mathcal{J}$-classes), spoofing-attack DFA, and an 8-state 3-letter non-`Com+` regular commutative language (§3.5);
2. **Long-word constructive parsing + literal Def. 2.3 validation (`72` trees up to length `400`):** multi-height group + non-regular $H=4$ DFAs ($|Q|=4, 5$; $K_{\max}=155, 265$) and 3-letter commutative $H=3$ DFA ($|Q|=8, K_{\max}=88$);
3. **Corollary 3 ($\mathcal{R}$-trivial standalone ALD) exhaustive CYK (`4,233` words, `FP=0, FN=0`)** including multi-step jump $0 \to 2$;
4. **Unguarded general Def. 2.3 fixed-point CYK (`6,350` words, `FP=0, FN=0`)** making **zero** Step-1 structural assumptions (testing all spans $0 \le l \le r \le n$ including empty spans $l = r$ and allowing arbitrary rule mixing across `LOOP`, `SPINE_TERM`, `SPINE_STEP`, and $(\perp, \epsilon, \perp)$).

Verbatim clean-room stdout (exit `0`):
```text
CYK_OK NonReg_H2_nilp     |Q|=3 |S|= 2 H=2 nonregJ=1 K= 5 words=1023 FP=0 FN=0
CYK_OK NonReg_H3_with_id  |Q|=3 |S|= 3 H=3 nonregJ=1 K=18 words=2047 FP=0 FN=0
CYK_OK NonReg_H3_id_acc2  |Q|=3 |S|= 3 H=3 nonregJ=1 K=18 words=2047 FP=0 FN=0
CYK_OK H1_Reset_R2        |Q|=2 |S|= 2 H=1 nonregJ=0 K= 0 words=2047 FP=0 FN=0
CYK_OK H1_RectBand_2x2    |Q|=4 |S|= 8 H=2 nonregJ=0 K= 6 words=1365 FP=0 FN=0
CYK_OK H1_Group_S3        |Q|=3 |S|= 6 H=1 nonregJ=0 K= 0 words=2047 FP=0 FN=0
CYK_OK H2_S3_reset        |Q|=3 |S|= 9 H=2 nonregJ=0 K= 5 words=1093 FP=0 FN=0
CYK_OK H3_Brandt_B2_1     |Q|=3 |S|= 6 H=3 nonregJ=0 K=18 words=1093 FP=0 FN=0
CYK_OK Edge_Only_Eps      |Q|=2 |S|= 1 H=1 nonregJ=0 K= 0 words=1023 FP=0 FN=0
CYK_OK Edge_Sigma_Star    |Q|=2 |S|= 1 H=1 nonregJ=0 K= 0 words=1023 FP=0 FN=0
CYK_OK Edge_Sigma_Plus    |Q|=2 |S|= 1 H=1 nonregJ=0 K= 0 words=1023 FP=0 FN=0
CYK_OK Edge_Empty         |Q|=3 |S|=24 H=3 nonregJ=0 K=18 words= 511 FP=0 FN=0
CYK_OK Unary_mod3         |Q|=3 |S|= 3 H=1 nonregJ=0 K= 0 words=  26 FP=0 FN=0
CYK_OK Unary_idx2_p2      |Q|=4 |S|= 3 H=2 nonregJ=1 K= 6 words=  26 FP=0 FN=0
CYK_OK Unary_finite_a2    |Q|=4 |S|= 3 H=3 nonregJ=2 K=28 words=  21 FP=0 FN=0
CYK_OK Spoof_Attack_3st   |Q|=3 |S|= 6 H=1 nonregJ=0 K= 0 words=2047 FP=0 FN=0
CYK_OK Comm3_8st_NonCom+  |Q|=8 |S|= 8 H=3 nonregJ=0 K=88 words= 364 FP=0 FN=0
LONG_OK H4_MultiGroup_NonReg |Q|=4 |S|= 6 H=4 nonregJ=1 K=155 W=433 parsed=29
LONG_OK H4_5st_Rich          |Q|=5 |S|=11 H=4 nonregJ=1 K=265 W=751 parsed=28
LONG_OK H3_Comm3_Long        |Q|=8 |S|= 8 H=3 nonregJ=0 K= 88 W=264 parsed=15
COR3_OK Cor3_Rtriv_2st       |Q|=2 words=2047 FP=0 FN=0
COR3_OK Cor3_Rtriv_3st_jump  |Q|=3 words=1093 FP=0 FN=0
COR3_OK Cor3_Rtriv_4st_band  |Q|=4 words=1093 FP=0 FN=0
CLEANROOM_ALL_PASSED total_cyk_words=18826
```
Unguarded general Def. 2.3 CYK stdout (exit `0`):
```text
UNGUARDED_OK Unguarded_T2_H2        H=2 K_max=4 words=2047 FP=0 FN=0
UNGUARDED_OK Unguarded_T2_3let_H2   H=2 K_max=4 words=3280 FP=0 FN=0
UNGUARDED_OK Unguarded_NonReg_H3    H=3 K_max=18 words=1023 FP=0 FN=0
```

---

## 5. Non-Blocking Minor Notes

1. **Stale module docstring counts in `verify.py` (lines 6 & 10–12):** The docstring under-reports `9 finite semigroups` and `3` CYK cases, whereas `main()` actually executes `14` finite semigroups and `7` CYK suites (`15,935` words), matching `TARGET.md` and `PROOF.md`.
2. **Unused `import sys` in `verify.py` (line 17):** Strictly harmless; `ast_self_audit` could optionally also guard against `complex`/`pow`/`round`/`eval`/`exec` calls, though none occur in `verify.py`.
