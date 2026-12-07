# Independent Audit Report: `glasser-tr04-011-leaf-u-sf-half`

**Auditor:** `audit-72` (blind Pro audit; did not read `notes/` or author board posts)  
**Target:** [TARGET.md](file:///home/antigravity/kolinhuang0427/open-math/targets/glasser-tr04-011-leaf-u-sf-half/TARGET.md)  
**Proof:** [PROOF.md](file:///home/antigravity/kolinhuang0427/open-math/targets/glasser-tr04-011-leaf-u-sf-half/PROOF.md)  
**Verifier:** [verify.py](file:///home/antigravity/kolinhuang0427/open-math/targets/glasser-tr04-011-leaf-u-sf-half/verify.py)  

## Verdict: **FAIL**

### Executive Summary

Every main theorem statement (Theorems 1–6, Corollary 2.1, Lemma 7.1) holds up mathematically under line-by-line checking and independent out-of-tree testing — notably, **Theorem 3** (composite-modulus collapse for $\mathrm{LTT}$), **Theorem 4** (simultaneous oracle separation $\mathsf{coNP}^O \not\subseteq \bigcup_{p \text{ prime}} (\exists \cdot \mathsf{coMod}_p\mathsf{P})^O$, where the outer $\exists$ collapses cleanly to a single witness $y^*$ at $x = 0^N$), **Theorem 5** (prime-locked $\mathcal{M}_p$ and $L_{p_1, p_2}$ obstruction), **Lemma 7.1**, and **Theorem 6(2), 6(4)** (the $G^+(T)$ gadget for $\exists \cdot \mathsf{AUPH}_d$ and the Minsky–Papert + Markov separation $\mathsf{co1NP}^O \not\subseteq (\exists \cdot \mathsf{SPP})^O$) are genuinely strong and mathematically sound. In addition, an independent C++ enumeration of all $160{,}675$ canonical $5$-state binary DFAs matched every number claimed in §8 to the exact digit.

However, the submission **fails Gate 4** due to **six concrete blocking defects** (three provably false mathematical assertions inside proofs/preliminaries with explicit counterexamples, one primary-source theorem misquotation in both `TARGET.md` and `PROOF.md`, one false inclusion/strictness overclaim in §9, and two concrete proof omissions/case gaps in Theorem 6). None of these appear to invalidate the main theorem statements, so all six are cleanly repairable by `attack-106`.

---

## 1. Primary-Source Verification (ECCC TR04-011)

Verified directly against Glaßer's ECCC TR04-011 PDF (`https://eccc.weizmann.ac.il/report/2004/011/download/`):

- **Problem statement (§5, p. 16):** Matches verbatim:
  1. *"Does $R_{\mathrm{plt}}(\mathcal{B}_{1/2}) \cap \mathrm{SF}$ fall into some level of the dot-depth hierarchy?"*
  2. *"Can we characterize the complexity of $\mathrm{Leaf}_u^p(L)$ for $L \in R_{\mathrm{plt}}(\mathcal{B}_{1/2}) \cap \mathrm{SF}$?"*
- **Theorem 2.2, Theorem 3.1, Theorem 3.2, Figure 1, Example 3.7, Figure 7, Theorem 5.1:** All verified accurately against TR04-011.
- **Misquotation found (Blocking Defect B4 below):** Both `TARGET.md` (line 25) and `PROOF.md` (lines 13, 46, 346) cite **Theorem 5.10** of TR04-011 for *"$\mathrm{Leaf}_u^p(L(A_p))$ contains level $p - 2$ of the unambiguous alternation hierarchy."* In TR04-011, **Claim 5.10** is $\mathrm{SPP}_k = \mathrm{coSPP}_k$; the actual lower bound is **Theorem 5.9**, which proves $\mathrm{AU}\Sigma_k^P \subseteq \mathrm{Leaf}_u^p(L(A_p))$ for **$p \ge 4k + 2$** (i.e., level $\lfloor(p - 2)/4\rfloor$, via Claims 5.12–5.13), **not** level $p - 2$.
- **Scope / honesty check:** Question 2 is an open-ended characterization question; `PROOF.md` honestly frames its results as structural upper/lower bounds and relativized separations, explicitly flagging composite-modulus non-$\mathrm{LTT}$ languages (such as $L_{3,5}$) as the remaining open relativized frontier.

---

## 2. Blocking Defects (Must Fix Before Re-Audit)

### B1. False Transitivity Argument, Broken $A^+ U$ Restriction, and Off-by-One Pigeonhole Bound in Theorem 1(3) & Theorem 2(2)
- **Locations:** [PROOF.md](file:///home/antigravity/kolinhuang0427/open-math/targets/glasser-tr04-011-leaf-u-sf-half/PROOF.md#L139-L149) (Theorem 1(3), Claim 2) and [PROOF.md](file:///home/antigravity/kolinhuang0427/open-math/targets/glasser-tr04-011-leaf-u-sf-half/PROOF.md#L193-L200) (Theorem 2(2)).
- **Defect 1 (False transitivity of $E(\cdot)$):** In Theorem 1(3) Claim 2 (lines 145–149), the proof associates a greedy factorization and language $E(w)$ to each word $w \in L$, defines the shortened word $\tilde{w}$, shows $w \in E(\tilde{w})$, applies the induction hypothesis to get $\tilde{w} \in E(w^*)$, and claims:
  > *"Because each $B_d(u_r)$ is closed under concatenation and every $u_r v_r$ ($v_r \in B_d(u_r)$) ends in $u_r$ with $|v_r| \equiv 0 \pmod d$, membership in $E(\cdot)$ is transitive: $w \in E(\tilde{w})$ and $\tilde{w} \in E(w^*)$ imply $w \in E(w^*)$."*
  
  **This is false.** Explicit verified counterexample: let $A = \{x, y, z\}$ and $L = A^2 A^* \in \mathcal{B}_0 \subseteq \mathcal{B}_{1/2} \subseteq R_{\mathrm{plt}}(\mathcal{B}_{1/2})$ ($d_{\min}(L) = 1$, $3$-state minimal DFA $0 \to 1 \to 2$ with $F = \{2\}$). No single letter is idempotent, while every $2$-letter word is idempotent. Under greedy left-to-right factorization:
  - $w^* = xyz$ factors as $u_0^* = xy$, $w_1^* = z$, so $E(w^*) = xy(A^* xy \cup \{\varepsilon\})z$; every word in $E(w^*)$ of length $> 3$ must end in $xyz$.
  - $\tilde{w} = xyzxyz = (xy)(zxy)(z) \in E(w^*)$ (since $zxy \in B_1(xy)$).
  - Greedy factorization of $\tilde{w}$ is $(xy)(zx)(yz)$, so $E(\tilde{w}) = xy B_1(xy) zx B_1(zx) yz B_1(yz)$.
  - $w = xyzxyz \cdot zyz \in E(\tilde{w})$ (since $zyz \in B_1(yz)$), **yet $w \notin E(w^*)$** because $w$ ends in $zyz \neq xyz$.

  Furthermore, even without re-factorizing $\tilde{w}$, an induction hypothesis stated for word membership gives $\tilde{w} \in E(w^*)$, not language inclusion $E(\tilde{w}) \subseteq E(w^*)$. To make the proof valid (as in Glaßer TR04-011 Theorem 3.1), induct on **expressions / valid factorizations** $F = (w_0, u_0, \dots, w_n)$ and prove **language inclusion** $E(F) \subseteq E(\tilde{F}) \subseteq E(F^*) \subseteq L$ using the inherited factorization $\tilde{F}$ (since $B_d(u_{i_j}) w_{i_j+1} u_{i_j+1} \cdots B_d(u_{i_k}) \subseteq B_d(u)$). The exact same gap occurs in Theorem 2(2) line 198.
- **Defect 2 (Broken $A^+ U$ vs $A^* U$ in Theorem 2(2)):** Line 193 defines $B_\ell(U) := \{v \in A^+ U : \phi_U(v) = 0\} \cup \{\varepsilon\}$, and line 198 claims the excised factor $z = w_{i_j+1} U_{i_j+1} \cdots w_{i_k} U_{i_k}$ lies in $A^+ U$ and hence in $B_\ell(U)$. When $i_k = i_j + 1$ and $w_{i_j+1} = \varepsilon$, we have $z = U \in A^* U \setminus A^+ U$. Line 200 similarly guesses $v_i \in A^+ U_i$ rather than $A^* U_i$. Replacing $A^+ U$ by $A^* U$ in $B_\ell(U)$ (and noting that $v_m = U_m$ fixes $s_1$ by idempotence, while $v_m \in A^* U_m \setminus \{U_m\} = A^+ U_m$ triggers $(\ell, p)$-Figure 1) repairs this. (Note also the minor typo "$v_m \in A^+ u_m$" on line 143, which should be $A^* u_m$ with $v_m = u_m$ handled trivially.)
- **Defect 3 (Off-by-one pigeonhole counts):** In Theorem 1(3) line 146, the number of idempotents $u$ with $1 \le |u| \le c$ is $\le \sum_{j=1}^c |A|^j = \frac{|A|^{c+1} - |A|}{|A| - 1} > |A|^c$ (not $\le |A|^c$, because $|u| = c$ is included; Glaßer used $|u| < c$). Likewise in Theorem 2(2) line 198, idempotents of length $k \le |U| \le c_k$ number up to $\sum_{j=k}^{c_k} |A|^j > |A|^{c_k}$. Use $< |A|^{c+1}$ (resp. $< |A|^{c_k+1}$).

### B2. False Proof of $L(\mathcal{M}_3) \in \mathcal{B}_{3/2}$ in Theorem 5(1)(a)
- **Location:** [PROOF.md](file:///home/antigravity/kolinhuang0427/open-math/targets/glasser-tr04-011-leaf-u-sf-half/PROOF.md#L318).
- **Defect:** The proof claims:
  > *"For $p = 3$, a word with no broken $a_0 a_1 a_2$ lies in $\overline{L(\mathcal{M}_3)}$ iff its $\{x, y\}$-projection starts with $x$, avoids the three consecutive triples $xxx, yyy, xyx$, and ends in $xx, yxy$, or (at length $2$) $xy$, which writes $L(\mathcal{M}_3)$ as a finite union of $\mathcal{B}_1$-concatenations ($\Sigma^* x u^* x u^* x \Sigma^*$, $\Sigma^* x u^* y u^* x \Sigma^*$, etc.), placing $L(\mathcal{M}_3) \in \mathcal{B}_{3/2} \setminus \mathcal{B}_1$."*

  **Both directions of this characterization are false**, and the displayed $\mathcal{B}_1$-concatenation term $\Sigma^* x u^* y u^* x \Sigma^* \subseteq L(\mathcal{M}_3)$ is **false**:
  - **False necessity (8 counterexamples of length $\le 8$):** $w = xxyxy$ (and $xxyxx$) runs $0 \xrightarrow{x} 1 \xrightarrow{x} 2 \xrightarrow{y} 0 \xrightarrow{x} 1 \xrightarrow{y} 2 \notin F_3$, so $w \in \overline{L(\mathcal{M}_3)}$, **yet $w$ contains the forbidden triple `xyx`** (and belongs to $\Sigma^* x u^* y u^* x \Sigma^*$).
  - **False sufficiency (2 counterexamples of length $\le 8$):** $w = xxyyxx$ (and $xxyyxy$) runs $0 \xrightarrow{x} 1 \xrightarrow{x} 2 \xrightarrow{y} 0 \xrightarrow{y} s_+ \in F_3$, so $w \in L(\mathcal{M}_3)$, **yet $w$ starts with `x`, avoids all three of `xxx`, `yyy`, `xyx`, and ends in `xx`**.
- **Repair note:** The theorem claim $L(\mathcal{M}_3) \in \mathcal{B}_{3/2} \setminus \mathcal{B}_1$ is **true**! The exact $\{x, y\}$-projection of $\overline{L(\mathcal{M}_3)}$ is $(x(x \mid y)y)^* x(x \mid y)$, which is **4-locally testable** (verified exhaustively up to length 13): a word over $\{x, y\}$ lies in it iff either it is in $\{xx, xy\}$, or it has length $\ge 4$, starts with $xxy$ or $xyy$, ends with $yxx$ or $yxy$, and every $4$-factor belongs to $\{xxyx, xyyx, xyxx, xyxy, yyxx, yyxy, yxxy, yxyy\}$. Complementing this exact $4$-LT description yields a valid finite union of $\mathcal{B}_1$-concatenations using $u^* \in \mathcal{B}_1$.

### B3. False Statement of Pin–Weil's $\mathcal{B}_{1/2}$ Characterization in §1.1
- **Location:** [PROOF.md](file:///home/antigravity/kolinhuang0427/open-math/targets/glasser-tr04-011-leaf-u-sf-half/PROOF.md#L67).
- **Defect:** Line 67 states:
  > *"By Pin–Weil [PW97], $L \in \mathcal{B}_{1/2}$ iff $\mathcal{A}$ has no Pin–Weil pair, equivalently iff $e \le_L e m e$ for all idempotents $e \in M(L)$ and all $m \in M(L)$."*

  **Literally false for Brzozowski's dot-depth $\mathcal{B}_{1/2}$.** Counterexample: $L = \{a\}$ over $A = \{a, b\}$ belongs to $\mathcal{B}_0 \subseteq \mathcal{B}_{1/2}$, yet the monoid identity $e = 1 = \eta(\varepsilon) \in M(L)$ is an idempotent failing $1 \le_L 1 \cdot \eta(b) \cdot 1$ (since $\eta(a) \cdot 1 \in \eta(L)$ while $\eta(a) \eta(b) = \eta(ab) \notin \eta(L)$). Quantifying over $e \in M(L)$ characterizes Straubing–Thérien $\mathcal{V}_{1/2}$ (shuffle ideals), not $\mathcal{B}_{1/2}$; Pin–Weil's characterization of $\mathcal{B}_{1/2}$ quantifies over idempotents **$e \in S(L) = \eta(A^+)$** (the syntactic semigroup). (Note: Theorem 1(1) uses $S_{d_0} = \eta(A^{d_0}) \subseteq S(L)$, so Theorem 1(1) itself is unaffected.)

### B4. Primary-Source Misnumbering and Misstatement of Glaßer's Lower Bound
- **Locations:** [TARGET.md](file:///home/antigravity/kolinhuang0427/open-math/targets/glasser-tr04-011-leaf-u-sf-half/TARGET.md#L25), [PROOF.md](file:///home/antigravity/kolinhuang0427/open-math/targets/glasser-tr04-011-leaf-u-sf-half/PROOF.md#L13), [PROOF.md](file:///home/antigravity/kolinhuang0427/open-math/targets/glasser-tr04-011-leaf-u-sf-half/PROOF.md#L46), [PROOF.md](file:///home/antigravity/kolinhuang0427/open-math/targets/glasser-tr04-011-leaf-u-sf-half/PROOF.md#L346).
- **Defect:** All four locations cite Glaßer [Gla04, **Theorem 5.10**] as proving that $\mathrm{Leaf}_u^p(L(A_p))$ contains **level $p - 2$** of $\mathsf{AUPH}$. In TR04-011, Claim 5.10 is $\mathrm{SPP}_k = \mathrm{coSPP}_k$; the actual result is **Theorem 5.9**, which states: *"For every $k \ge 1$ and every $p \ge 4k + 2$, $\mathrm{AU}\Sigma_k^P \subseteq \mathrm{Leaf}_u^p(L(A_p))$."* (In fact, Theorem 6(2) here improves Glaßer's $4d + 2$ bound to $d + 4$, in addition to adding the outer $\exists$.)

### B5. Overclaim in §9 ("strictly exceeds" $\mathsf{UPH}, \mathsf{UAP}, \mathsf{SPP}, \exists \cdot \mathsf{SPP}$)
- **Location:** [PROOF.md](file:///home/antigravity/kolinhuang0427/open-math/targets/glasser-tr04-011-leaf-u-sf-half/PROOF.md#L457).
- **Defect:** Line 457 states:
  > *"$\mathcal{U}_{\mathrm{SF}}$ strictly exceeds $\mathsf{AUPH}$, $\mathsf{UPH}$, $\mathsf{UAP}$, $\mathsf{SPP}$, and $\exists \cdot \mathsf{SPP}$ (Theorem 6(4));"*

  Theorem 6(4) only proves relativized **non-containment** ($\exists O,\, \mathcal{U}_{\mathrm{SF}}^O \not\subseteq (\exists \cdot \mathsf{SPP})^O$). Containment $\mathcal{C} \subseteq \mathcal{U}_{\mathrm{SF}}$ is proved only for $\mathsf{AUPH}$ (Theorem 6(2)), **not** for $\mathsf{UPH}, \mathsf{UAP}, \mathsf{SPP}$, or $\exists \cdot \mathsf{SPP}$ (and indeed $\mathsf{SPP}^O \not\subseteq \mathsf{PH}^O$ for standard parity-like oracles, so $\mathsf{SPP} \subseteq \mathcal{U}_{\mathrm{SF}} \subseteq \mathsf{PH}$ cannot relativize). Rephrase as: strictly exceeds $\mathsf{AUPH}$ (relative to $O$) and is not contained in $\mathsf{UPH}^O, \mathsf{UAP}^O, \mathsf{SPP}^O$, or $(\exists \cdot \mathsf{SPP})^O$.

### B6. Missing Proof of $\exists \cdot \mathsf{co1NP}^O \subseteq \mathrm{Leaf}_u^p(L(D_2))^O$ & Missing $\alpha = \beta = 0$ Case in Theorem 6
- **Locations:** [PROOF.md](file:///home/antigravity/kolinhuang0427/open-math/targets/glasser-tr04-011-leaf-u-sf-half/PROOF.md#L48), [PROOF.md](file:///home/antigravity/kolinhuang0427/open-math/targets/glasser-tr04-011-leaf-u-sf-half/PROOF.md#L380), [PROOF.md](file:///home/antigravity/kolinhuang0427/open-math/targets/glasser-tr04-011-leaf-u-sf-half/PROOF.md#L388), [PROOF.md](file:///home/antigravity/kolinhuang0427/open-math/targets/glasser-tr04-011-leaf-u-sf-half/PROOF.md#L419-L423).
- **Defect 1 (Unproved $D_2$ inclusion):** Abstract (line 48) and Theorem 6(3) (line 380) assert $\exists \cdot \mathsf{co1NP}^O \subseteq \mathrm{Leaf}_u^p(L(D_2))^O \cap \mathrm{Leaf}_u^p(L(L_1^\#))^O$, but the proof of Part 3 (lines 419–423) only proves the inclusion for $L(L_k^\#)$ and omits any proof for $L(D_2)$. (The claim is true: prefix `a`, encode accepting paths as `a` and rejecting paths as `ba`, and separate consecutive $y$-blocks by `bba`, which resets $r_2 \xrightarrow{b} r_1 \xrightarrow{b} r_0 \xrightarrow{a} r_1$ and sends $r_1 \xrightarrow{b} r_0 \xrightarrow{b} s_+ \xrightarrow{a} s_+$; verified on 500 random instances.)
- **Defect 2 (Missing $\alpha = \beta = 0$ case in $A_m^\#$ aperiodicity):** Line 388 writes $w = \#^\alpha u \#^\beta$ ($u$ starting and ending in $\{a, b\}$) and claims that in $w^2 = \#^\alpha u \#^{\beta+\alpha} u \#^\beta$, *"the contiguous block $\#^{\beta+\alpha}$ must have length $m - 2$ and exit into $s_0$."* When $\alpha = \beta = 0$ (`#` occurs strictly inside $u$), $\#^{\beta+\alpha} = \varepsilon$ has length $0$. Fix by picking any maximal `#`-block in $w^2$ bordered on both sides by $\{a, b\}$-letters (which exists in $w$ if $\alpha = \beta = 0$, or is $\#^{\beta+\alpha}$ if $\alpha + \beta > 0$). Also fix the minor slip *"hit $s_+$ in $\le m - 2$ steps"* $\to$ *"in $\le m - 1$ steps"* (from $s_{(n-1)n}$, $\#^{m-2}$ reaches $s_0$ and $\#^{m-1}$ hits $s_+$).

---

## 3. Minor Gaps and Hygiene Notes (Address During Revision)

1. **Oracle freezing threshold $\ell_i$ (Theorem 4 line 284 & Theorem 6(4) line 436):** Both set $\ell_i := q_i(n_i)$ instead of $\ell_i := \max(n_i, q_i(n_i))$. If the enumeration includes constant polynomials $q_i(n) < n_i$, length $n_i$ would fail to be frozen. Also in Theorem 6(4) line 425, explicitly note (as in Theorem 4 line 274) that undecided queries of length $\neq n_i$ are temporarily answered `0`.
2. **Definition range of $A_m^\#$:** §7.2 (line 364) and Theorem 6(1) (line 373) define $A_m^\#$ only for $m \ge 4$, whereas lines 30, 268, and 447 cite $L(A_m^\#)$ for $m \ge 3$ (including $A_3^\#$ with $0$ intermediate states and $s_2 \xrightarrow{\#} s_0$). Align the range consistently.
3. **Explicit minimality proofs:** Theorem 5(1)(a) and Theorem 6(1) invoke Figure 1 avoidance and $d_{\min}$ on minimal DFAs without writing out the short general minimality proofs for $\mathcal{M}_p$, $A_m^\#$, $\mathcal{C}_S$, and $L_k^\#$ (all four are indeed reachable and minimal for all parameters; e.g., in $\mathcal{C}_S$, $i_1 < i_2 \le k$ are separated by $1^{k - i_1}$ since $k = \max S \in S$).
4. **Terminology / attribution slips:**
   - §1.2 line 89 describes $\mathsf{AUPH}_d$ as *"at most $d$ quantifier alternations"* rather than *$d$ alternating quantifier layers* ($d - 1$ alternations, matching line 392 and $A_{d+4}^\#$).
   - Theorem 2(1) line 190 attributes $\mathrm{Leaf}_u^p(\mathcal{B}_m) = \mathrm{BC}(\Sigma_m^p)$ and $\mathrm{Leaf}_u^p(\mathcal{B}_{m+1/2}) = \Sigma_{m+1}^p$ solely to `[HLS+93]`; Glaßer TR04-011 Theorem 2.2 cites `[HLS+93, BV98, BKS98]`.
5. **Reproducibility of the $n = 5$ census:** `PROOF.md` §8 (line 446) reports the $n = 5$ census via an unbundled standalone C++ checker not included in `verify.py`. Our independent C++ check verified every single count (`160,675` canonical DFAs, `887` minimal hits across `87` graphs, period multisets `[1,2]:317, [1,1,2]:228, [1,2,2]:42, [1,3]:240, [1,4]:60`, all $d_{\min} \in \{2, 3, 4\}$). Note also a 3-line pure mathematical proof for Theorem 4(1) that needs no census at all: every sink SCC of a starfree DFA must have period $1$ (otherwise every letter cyclically permutes its $g \ge 2$ cyclic classes, forcing a nontrivial cycle), leaving at most $5 - 1 = 4$ states for SCCs of period $\ge 2$, whose periods can only partition into subsets of $\{2\}, \{2,2\}, \{3\}, \{4\}$, all giving prime-power $d_{\min} \in \{1, 2, 3, 4\}$.

---

## 4. Summary of Independently Verified Results

| Result | Mathematical Status | Independent Verification |
|---|---|---|
| `verify.py` (7 suites) | Passes cleanly (`-W error`, exit 0, AST-clean) | Re-run directly via `.venv/bin/python -W error` |
| **Theorem 1(1), 1(2)** | **Valid** | Hand proof verified; 447 random minimal DFAs (100% match) |
| **Theorem 1(3)** | Statement **Valid**; **Proof broken (B1)** | Explicit counterexample $L = A^2 A^*$ refutes transitivity of $E(\cdot)$ |
| **Theorem 2(1)** | **Valid** | Hand verification of unbalanced `FirstLeaf`/`NextLeaf`/`PrevLeaf`, Lucas's Thm, Fermat combining |
| **Theorem 2(2)** | Statement **Valid**; **Proof broken (B1)** | Inherits transitivity & $|A|^{c_k}$ bugs + $A^+ U$ fails for $z = U$ |
| **Corollary 2.1** | **Valid** | Hand check + computational verification for composite $m \in \{4, 6, 8, 9\}$ and primes $p \ge m$ |
| **Theorem 3** | **Valid** | Hand verification of de Bruijn splicing + stress-tested on $L_4 = \{\#_{11}\neq 1 \land \#_{00}\neq 2\}$ ($t=3$, non-$R_{\mathrm{plt}}$) for $p=2,3,5$ |
| **Theorem 4** | **Valid** (minor freeze fix $\ell_i := \max(n_i, q_i(n_i))$) | Hand verification: outer $\exists$ collapses cleanly to fixed $y^*$ at $x = 0^N$; $\mathbb{F}_p$-multilinear degree bound airtight; $n=5$ C++ census matched exact counts |
| **Theorem 5** | Statement **Valid**; **$\mathcal{B}_{3/2}$ proof broken (B2)** | Knast identity verified against literature; `xxyxy`/`xxyyxx` refute 3-factor proof; exact 4-LT verified; exact $36$-state minimal DFA of $L_{3,5}$ verified ($d_{\min}=15$, no Fig 1) |
| **Lemma 7.1** | **Valid** | Hand proof verified |
| **Theorem 6(1)–(4)** | Statements **Valid**; **gaps in 6(1), 6(3) (B6)** | $G^+(T)$ stress-tested on 550 random trees across 11 signatures; $D_2$ `bba`-separator verified on 500 instances; Minsky–Papert + Markov bound $d \ge \sqrt{N/2}$ verified exact |

---

## Pass-2 Re-Audit Report (`audit-72`)

### Pass-2 Verdict: **PASS**

Re-audited the revised [TARGET.md](file:///home/antigravity/kolinhuang0427/open-math/targets/glasser-tr04-011-leaf-u-sf-half/TARGET.md), [PROOF.md](file:///home/antigravity/kolinhuang0427/open-math/targets/glasser-tr04-011-leaf-u-sf-half/PROOF.md), and [verify.py](file:///home/antigravity/kolinhuang0427/open-math/targets/glasser-tr04-011-leaf-u-sf-half/verify.py) line by line against every Pass-1 blocking defect (`B1`–`B6`) and minor gap (§3), checking both mathematical soundness and absence of regressions.

### Verification of All Pass-1 Fixes

| Item | Pass-2 Status | Verification Summary |
|---|---|---|
| **B1** (`PROOF.md` L135–154, L194–217) | **Resolved** | Both Theorem 1(3) and Theorem 2(2) now induct cleanly on valid factorizations / valid $k$-factorizations $F$, proving set inclusion $E(F) \subseteq E(\widetilde{F}) \subseteq E(F^*)$ via the inherited shortened tuple $\widetilde{F}$ (all $w$- and $u$-entries remain subsequences of $F$). Theorem 2(2) uses $B_\ell(U) := \{v \in A^* U : \phi_U(v) = 0\} \cup \{\varepsilon\}$, handles $v_m = U_m$ via idempotence, verifies $z = U \in A^* U$, proves exact left-context $k$-window additivity $\phi_U(x) = \phi_U(z) + \sum \phi_{U_s}(v_s) = 0$, updates the `PrevLeaf` check to $A^* U_i$, and corrects the pigeonhole bounds to $|A|^{c+1}$ and $|A|^{c_k + 1}$. |
| **B2** (`PROOF.md` L338–348) | **Resolved** | Replaces the false 3-factor proof with a complete, airtight 4-LT proof of $R_3 = (x(x \cup y)y)^* x(x \cup y)$ via the disjoint 3-prefix / 3-suffix partition $F_4 = F^{(0)} \sqcup F^{(1)} \sqcup F^{(2)}$, proves $u^* \in \mathcal{B}_1$, and exhibits the exact $\mathrm{Pol}(\mathcal{B}_1) = \mathcal{B}_{3/2}$ union decomposition ($L_{\mathrm{bad}\text{-}a}$, $K_{\mathrm{short}}$, $K_{\mathrm{pre}}$, $K_{\mathrm{suf}}$, $K_{\mathrm{fac}}$), checked both analytically and exhaustively in Suite 7. |
| **B3** (`PROOF.md` L67) | **Resolved** | Pin–Weil $\mathcal{B}_{1/2}$ algebraic identity now properly quantifies over idempotents $e \in S(L)$ and $m \in S(L)$. |
| **B4** (`TARGET.md` L25; `PROOF.md` L13, L46, L376) | **Resolved** | All four locations accurately cite Glaßer TR04-011 Theorem 5.9 ($p \ge 4k + 2 \implies \mathrm{AU}\Sigma_k^p \subseteq \mathrm{Leaf}_u^p(L(A_p))$, level $\lfloor(p - 2)/4\rfloor$). Confirmed via `rg` that zero stale `5.10` or `level p-2` references remain. |
| **B5** (`TARGET.md` L50; `PROOF.md` L50, L503) | **Resolved** | Scope statements accurately report that relative to $O$, $\mathcal{U}_{\mathrm{SF}}^O$ strictly contains $\mathsf{AUPH}^O$ (and $\exists \cdot \mathsf{AUPH}^O$) and is not contained in $\mathsf{UPH}^O$, $\mathsf{UAP}^O$, $\mathsf{SPP}^O$, or $(\exists \cdot \mathsf{SPP})^O$, explicitly disclaiming containment of those larger classes. |
| **B6** (`PROOF.md` L423, L464–469) | **Resolved** | Complete proof of $\exists \cdot \mathsf{co1NP}^O \subseteq \mathrm{Leaf}_u^p(L(D_2))^O$ via prefix `a`, block encoding `a`/`ba`, and separator `bba` (plus $\mathsf{NP}^{\mathsf{UP}[1],O} = \exists \cdot \mathsf{coUP}^O$); $A_m^\#$ aperiodicity proof handles both $\alpha + \beta > 0$ and $\alpha = \beta = 0$ via maximal internal/boundary $\#$-blocks and corrects the `#`-run sink bound to $\le m - 1$ steps. |
| **Minor §3 items (1–5)** | **Resolved** | Oracle freezing updated to $\ell_i := \max(n_i, q_i(n_i))$ in Theorem 4 (L301) and Theorem 6(4) (L471, L482, with explicit temporary `0` answers); $A_m^\#$ uniformly defined for $m \ge 3$ (L394–396, L403–405, L424); full general reachability and minimality separating-word proofs added for $\mathcal{M}_p$ (L333), $A_m^\#$ (L418–422), $\mathcal{C}_S$, and $L_k^\#$ (L425–429), all checked case-by-case; $\mathsf{AUPH}_d$ wording fixed (L89); `[BV98]` and `[BKS98]` cited and added to References (L133, L192, L513–514); clean 4-line analytical $\le 5$-state sink-SCC proof added to Theorem 4 (L303). |
| **`verify.py` (8 suites)** | **Passed** | Re-run cleanly under `.venv/bin/python -W error -u targets/glasser-tr04-011-leaf-u-sf-half/verify.py` (exit code 0; `ALL 8 VERIFICATION SUITES PASSED SUCCESSFULLY`). Hardened `verify_ast_hygiene()` has zero exemptions; Suite 7 independently checks B1, B2, B6, and all general minimality witness formulas. |

### Final Audit Sign-off

All six main theorems (Theorems 1–6), Corollary 2.1, and Lemma 7.1 are rigorously proved, accurately referenced to the primary source `ECCC TR04-011`, honestly scoped with respect to the open composite-modulus frontier ($L_{3,5}$ / BBR barrier), and verified by pure-stdlib exact arithmetic checks. **Gate 4 Audit: PASS.**
