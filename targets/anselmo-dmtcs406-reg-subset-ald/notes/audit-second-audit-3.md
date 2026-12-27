# Strictly Blind Adversarial Pass-1 Pro Audit (#2): `anselmo-dmtcs406-reg-subset-ald`

- **Target:** `targets/anselmo-dmtcs406-reg-subset-ald/` (`TARGET.md`, `PROOF.md`, `verify.py`)
- **Primary Source:** Marcella Anselmo, Alessandra Cherubini, and Pierluigi San Pietro, *"Regular languages and associative language descriptions"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* Vol. **9:2** (2007), pp. 153–174 (`doi:10.46298/dmtcs.406`, `hal:hal-00966526` v1, `dmtcs:406`).
- **Claimed Result:** **PROVED (`YES`): $\mathrm{REG} \subseteq \mathrm{ALD}$** (also resolving §3.5 arbitrary-alphabet regular commutative languages, plus $\mathbf{CS} \subseteq \mathrm{ALD}_1$, direct $\mathcal{R}$-/$\mathcal{L}$-trivial ALDs, and height-bounded Dyck languages $D_{m, \le h}$).
- **Blindness:** Strictly blind to `AUDIT.md`, all files in `notes/`, and prior audit/proof board posts. Audited directly against `TARGET.md`, `PROOF.md`, `verify.py`, and the freshly downloaded canonical *DMTCS* VoR PDF (`https://dmtcs.episciences.org/406/pdf`).
- **Verdict:** **`PASS`** (zero mathematical gaps, zero soundness/completeness counterexamples, zero convention drift; two non-blocking minor notes in `verify.py` documented in §5).

---

## 1. Primary-Source VoR & Definition Exactness

Direct download and verification of `https://dmtcs.episciences.org/406/pdf`:
- **Byte size & SHA-256:** `309,957` bytes; SHA-256 `5d8ee9ce677c051856de18c6c038d95959c327c0284fe60f64dc0c8017c0bbb0` (exact match to `TARGET.md` and `PROOF.md`).
- **Pages:** `22` PDF pages corresponding to printed pp. `153–174` (p. 22 carries running header `174 Marcella Anselmo, Alessandra Cherubini and Pierluigi San Pietro`). Dates `received 15 Jan 2005, revised 10 Jun 2005, accepted 1 Jul 2005`, Vol. `9:2, 2007, 153–174`. Exact match.
- **Definitions 2.1–2.4 (VoR pp. 154–155):**
  - Stencil tree $T$: internal nodes labelled $\Delta$, leaves in $\Sigma \cup \{\epsilon\}$; constituents $K_i$ are height-$1$ subtrees with leaves in $\Sigma \cup \{\epsilon, \Delta\}$.
  - Def. 2.1: excising maximal subtree $T_i$ rooted at $i$ (leaving $\Delta$) gives $\tau(T') = s\Delta t$ ($s, t \in \Sigma^*$); $\mathrm{left}(K_i, T) = s$, $\mathrm{right}(K_i, T) = t$ (full unreduced frontier strings).
  - Def. 2.2: finite set $A$ of rules $(x, z, y)$ with $x \in (\epsilon \cup \perp)\Sigma^*$, $y \in \Sigma^*(\perp \cup \epsilon)$, $z \in (\Sigma \cup \{\Delta\})^* - \{\Delta\}$ ($z = \epsilon$ is permitted, as used in Example 2.5 p. 155; unit rule $z = \Delta$ is forbidden).
  - Def. 2.3–2.4: $K_i$ matched by $(x, z, y)$ iff $z = \tau(K_i)$, $x$ is a suffix of $\perp \mathrm{left}(K_i, T)$, $y$ is a prefix of $\mathrm{right}(K_i, T)\perp$; $T$ valid iff every constituent is matched; $L(A) = \{\tau(T) : T \in T(A)\}$.
- **Verbatim Open Problem Quotes:** Checked directly against VoR Abstract (p. 153), §1 (p. 154), §3.5 (p. 170), and §4 (pp. 172–173). All quoted text in `TARGET.md` and `PROOF.md` matches the VoR verbatim.

---

## 2. Adversarial Audit of Rule Legality, Finiteness, & Edge Cases

- **Trivial base cases (§3.0):**
  - $\Sigma = \emptyset$: $\{(\perp, \epsilon, \perp)\}$ ($\epsilon \in L$) or $\emptyset$ ($\epsilon \notin L$). Valid under Def. 2.2.
  - $L = \emptyset$: $A(\emptyset) = \emptyset$. Valid.
  - $L = \Sigma^*$ ($1$-state DFA): $\{(\perp, \epsilon, \perp)\} \cup \{(\perp, a\Lambda, \perp), (b, a\Lambda, \perp) : a, b \in \Sigma\}$. Every pattern is $\epsilon, a,$ or $a\Delta \neq \Delta$; left contexts in $\{\perp\} \cup \Sigma$, right context $\perp$. Exact.
  - General case assumes $|\Sigma| \ge 1$ and complete DFA with $m = |Q| \ge 2$ (padding $1$-state DFAs if needed).
- **Legality & finiteness of $A(L) = \mathcal{R}_{\mathrm{loop}} \cup \mathcal{R}_{\mathrm{term}} \cup \mathcal{R}_{\mathrm{step}}$ (§3.3):**
  - **Family 1 (`LOOP`):** $(x, \alpha, c)$ with $x \in \Sigma^+$ ($1 \le |x| \le L_H$), $c \in \Sigma$, $\alpha \in \Lambda^+(u)$ ($1 \le |u| \le |S|$). Left context in $\Sigma^+ \subseteq (\epsilon \cup \perp)\Sigma^*$; right context in $\Sigma \subseteq \Sigma^*(\perp \cup \epsilon)$; $\alpha$ starts with a letter in $\Sigma$ (so $\alpha \neq \Delta, \epsilon$) and has no $\Delta\Delta$.
  - **Family 2 (`SPINE_TERM`):** $(\perp, \epsilon, \perp)$ iff $\epsilon \in L$; otherwise $(x, \alpha, \perp)$ with $x \in \mathcal{X} \subseteq (\epsilon \cup \perp)\Sigma^*$, right context $\perp$, $1 \le |\mathrm{term}(\alpha)| \le W_{\mathrm{spine}}$, $\alpha$ starting and ending in $\Sigma$ with no $\Delta\Delta$ (hence $\alpha \neq \Delta$).
  - **Family 3 (`SPINE_STEP`, $H \ge 2$):** $(x, \alpha\Delta, \perp)$ with $x \in \mathcal{X}$, right context $\perp$, $1 \le |\mathrm{term}(\alpha)| \le W_{\mathrm{spine}}$, $\alpha$ starting and ending in $\Sigma$ with no $\Delta\Delta$ (so $\alpha\Delta$ has $\ge 1$ terminal letter, hence $\alpha\Delta \neq \Delta$, and no $\Delta\Delta$ since $\alpha$ ends in $\Sigma$).
  - **Finiteness:** $|\mathcal{X}| = \sum_{j=0}^{K_{\max}} |\Sigma|^j < \infty$, every pattern has length $\le 2 W_{\mathrm{spine}} + 1$ (since no $\Delta\Delta$), and all parameters $L_H, |S|, K_{\max}, W_{\mathrm{spine}}$ depend solely on $\mathcal{D}$ (independent of $|w|$). Thus $|A(L)| < \infty$.

---

## 3. Adversarial Audit of Lemmas 1–5, Soundness (§3.4), Completeness (§3.5), & Corollaries (§4)

1. **Lemma 1 (Minimal ideal, stability, gluing):**
   - Verified every step. In part (2), $(xa)^{\omega - 1} x \in S^1$ holds even for $\omega = 1$ (since $S^1$ has identity $1$). Part (3) requires only stability (not regularity of $J$), so it applies verbatim to **non-regular** $\mathcal{J}$-classes as well. Zero gaps.
2. **Lemma 2 (Single-$\mathcal{J}$-class stabilizer collapse):**
   - Verified strong induction on $k_r - k_l \ge 1$ for greedy last-visit extraction $T(k_l, k_r)$. If $s_{\iota_p} = s_{k_l} = s_{k_r}$, then $j_p = k_r$ immediately terminates extraction, so all intermediate vertices $s_{\iota_1}, \dots, s_{\iota_{d-1}}$ preceding $b^{(2)}, \dots, b^{(d)}$ are pairwise distinct in $R(s_0) \setminus \{s_{k_l}\}$, yielding $1 \le d \le |R(s_0)| \le |J| \le |S|$ and $s_{k_l} \varphi(u) = s_{k_r} = s_{k_l}$.
   - Checked non-regular $\mathcal{J}$-classes: even if $J$ contains no idempotents, $s_{k_l} \in J$ and $|x| = L \implies \varphi(x) \in J$, so left stability (Lemma 1(2)) still gives $\varphi(x) = z s_{k_l}$ for $z \in S^1$, hence $\varphi(xu) = \varphi(x)$ without requiring regularity of $J$.
   - Top-level extraction on $[0, t - L]$ visits pairwise distinct elements of $R(s_0)$, so $0 \le r \le |J| - 1 \le |S| - 1$ and $\varphi(v[1..L] a^{(1)} \cdots a^{(r)}) = \varphi(v[1..t])$. Zero gaps.
3. **Hierarchy constants & Lemma 3 (Multi-Level Override-Gap Lemma):**
   - Independently verified all strict monotonicities for all $m \ge 2$: $G_1 = m - 1$, $K_1 = B_1 = m + 2 < 2m + 1 = M_2$; inductively $K_{h-1} < M_h \implies (B_h - M_h) + K_{h-1} < B_h$, hence $K_h = B_h < M_{h+1}$ since $G_h - G_{h-1} \ge 3 G_{h-1} + 1 > 0$.
   - Checked Lemma 3 containment $Z_j \subseteq U$ ($j - M_r + 1 \ge a + M_h - M_r + 1 > a + 1$), non-emptiness of $A, B, C \in \Sigma^+$ in Gluing ($|B_p| \ge M_r - (G_{r-1} + 1) = T_{r-1} = L_r \ge 1$), impossibility of $t = 1$ ($L \ge G_r + 1 \ge 4 G_{r-1} + 2 > 2 G_{r-1} + 1$), and Corollaries (3a) ($\ge m$ $h$-free slots in $[a + M_h, a + T_h]$) and (3b) ($\mathrm{cl}_h(w, i) \ge B_h \implies \mathrm{rank}_h(w, i) \ge m + 1$). Zero gaps.
4. **Lemma 4 (Exact Prefix Locality of Decoder):**
   - Suffix-uniqueness of $\mathcal{X} = \{\perp u : |u| < K_{\max}\} \cup \Sigma^{K_{\max}}$ holds cleanly ($\perp \notin \Sigma$).
   - Factor heredity of $h$-cleanness guarantees that if $w[i - B_h + 1 .. i]$ is not $h$-clean, no longer suffix ending at $i$ can be $h$-clean.
   - Checked boundary $\perp$-proximity for $j_{\min} = i - \mathrm{cl}_h(w, i) + M_h$: if $j_{\min} \ge K_{h-1}$, all $K_{h-1}$-windows end inside $w[i - K_h + 2 .. i]$; if $j_{\min} < K_{h-1}$, then $i < (B_h - M_h) + K_{h-1} \le K_h \le K_{\max}$, so $x(w, i) = \perp w[1..i]$ reveals the entire prefix and exact indices. Zero gaps.
5. **Lemma 5 (Left-Anchor Consistency, Cut Realizability, Single-Skip Bound):**
   - Verified all 3 parts including boundary cases $j = e$, $h = 1$, $a_1 < a_2$, $a_1 = a_2$, and $a_2 < a_1$. Zero gaps.
6. **Soundness (§3.4 — Adversarial Attack):**
   - **$\epsilon$-frontier siblings:** The only $\epsilon$-pattern rule in $A(L)$ is $(\perp, \epsilon, \perp)$. Every other rule has $\ge 1$ terminal leaf, so any non-root constituent $K$ in a multi-constituent tree has a terminal leaf of its parent strictly to its left or right, making $\mathrm{left}(K, T) = \mathrm{right}(K, T) = \epsilon$ impossible. Hence $(\perp, \epsilon, \perp)$ can match only the root of a single-node tree, and every non-root subtree has frontier length $\ge 1$.
   - **Unique spine/loop partition:** Right context $\perp$ vs. $c \in \Sigma$ cleanly forces all `SPINE` nodes onto the unique rightmost spine $S_0 \supset \cdots \supset S_k$ (no `LOOP` can match the root; no `SPINE` can match a non-rightmost child).
   - **Rightmost-deepest `LOOP` excision induction:** Maximizing $(|\mathrm{left}(K^*, T)|, \mathrm{depth}(K^*))$ guarantees $K^*$ is leaf-only ($\tau(K^*) = u \in \Sigma^+$) and lies strictly to the right of $\mathrm{left}(K, T)$ for every other `LOOP` constituent $K$ (which still has $\mathrm{right}(K, T') \neq \epsilon$ because the final terminal leaf of $S_k$ survives, and $\mathcal{R}_{\mathrm{loop}}$ includes all $c' \in \Sigma$). When parent $P \in \mathcal{R}_{\mathrm{step}}$, $P$ must be in Case (ii) (trailing literal buffer $|v_P| \ge K_{\max}$), so deleting $K^*$ preserves $x_{\mathrm{next}}(P) = \mathrm{last}_{K_{\max}}(v_P)$ whether $P$ stays in Case (ii) or transitions to Case (i), and keeps $\mathrm{left}(S_j, T')$ agreeing on its last $K_{\max}$ letters for every $j > j^*$. Stabilizer $\varphi(xu) = \varphi(x)$ preserves $\delta(q_0, \tau(T)) = \delta(q_0, \tau(T')) \in F$. Zero gaps.
7. **Completeness (§3.5 — Adversarial Attack):**
   - Checked $H = 1$ ($n \le 2$ and $n \ge 3$ with Lemma 2 keeping $w_1$ and $w_n$ as literal anchors) and $H \ge 2$ Phase 1 / Phase 2 across all branches (`Step 2`, `Branch 3A`, `Branch 3B`, `Branch 3C`).
   - Specifically stress-tested the subtle Iteration-2 case where `Branch 3C` in Iteration 1 advances $\mathrm{cursor} = e_{\mathrm{end}, 1}$ and Iteration 2 finds $j^* \in (\mathrm{prev}, \mathrm{cursor})$: since $\mathrm{limit} = \max(\mathrm{prev}, j^* - K_{\max}) < j^* < e_{\mathrm{end}, 1} \le a_{0, 2} = \mathrm{seg\_end}$, Phase 2 clips Segment 1 at $c_{\mathrm{end}} = \mathrm{limit}$, skips Segment 2 (`seg_l >= limit`), and emits the literal tail $w[\mathrm{limit} : j^*]$ of length $\le K_{\max}$.
   - Verified terminal width $|\mathrm{term}(\alpha)| \le 2(L_H + |S|) + K_{\max} = W_{\mathrm{spine}}$, absence of $\Delta\Delta$, literal terminal anchors at both ends of $\alpha$, valid right context $c \in \Sigma$ for every `LOOP` constituent, and exact Case (i)/(ii) $K_{\max}$-buffer preservation. Zero gaps.
8. **Corollaries (§4):**
   - Corollary 1 (§3.5 arbitrary-alphabet commutative regular languages) and Corollary 4 ($D_{m, \le h}$) follow immediately from the Main Theorem.
   - Corollary 2 ($\mathbf{CS} \subseteq \mathrm{ALD}_1$): a finite semigroup is completely simple iff it has a single $\mathcal{J}$-class ($H = 1$), where $L_H = L_1 = 1$, $K_{\max} = 0$, giving left-context length $1$.
   - Corollary 3 ($\mathcal{R}$-trivial direct right-context-length ALD): verified both soundness (unique right-context length $q = |z|$ forced by $z\perp$, leaf check $\delta(q_k, u z_{\mathrm{leaf}}) = \delta(0, \tau(T)) \in F$) and completeness (stop when $|v| < m$; when $|v| \ge m$, $|x| = \delta(q, \sigma) - q \le m - 1 \le |v'|$, so $x$ can always be peeled from the suffix). Zero gaps.

---

## 4. Independent `verify.py` Execution, AST Audit, & Hygiene Checks

1. **Execution:** `.venv/bin/python -B -W error -u targets/anselmo-dmtcs406-reg-subset-ald/verify.py` exited with code `0`, produced `0` `__pycache__` directories, and matched the verbatim stdout recorded in `TARGET.md` and `PROOF.md` character-for-character (14 Lemma-1/parser suites + 7 CYK suites totaling `15,935` words, `FP=0, FN=0`).
2. **Independent AST Audit of `verify.py`:**
   - `AST_NODES`: `7894`
   - `IMPORTS`: `['ast', "collections.['deque']", 'sys']`
   - `BINOPS`: `['Add', 'BitAnd', 'Mod', 'Mult', 'RShift', 'Sub']` (zero `Div`, zero `FloorDiv`, zero `Pow`; `BitAnd`/`Mod`/`RShift` appear solely in `lcg_words` for deterministic test-word generation)
   - `AUGOPS`: `['Add', 'Sub']`
   - `UNOPS`: `['Not', 'USub']`
   - `OPEN_LINES`: `[22]` (solely `ast_self_audit`)
   - `FLOAT_COMPLEX_REFS`: `[(27, 'float')]` (solely the check `isinstance(node.value, float)` inside `ast_self_audit`; zero `complex` literals or references)
3. **Delimiters & Leaks:**
   - `TARGET.md`: `fenced_3bt=2` (even), `raw_dd=0` (even), `stripped_dd=0` (even), `stripped_single_d=144` (even); `0` internal leaks outside frontmatter `owner: scout-4`.
   - `PROOF.md`: `fenced_3bt=4` (even), `raw_dd=48` (even), `stripped_dd=48` (even), `stripped_single_d=2540` (even); `0` internal leaks.
   - `verify.py`: `0` internal leaks.

---

## 5. Independent Zero-Shared-Code Clean-Room Verification

Two standalone clean-room scripts (sharing zero code with `verify.py`) were written in `/tmp/`, executed under `.venv/bin/python -B -W error -u`, and deleted afterward:

1. **Literal Unguarded Def. 2.3/2.4 CYK Stress Test:** Implements Green's relations, $h$-cleanness, and recursive rank decoding directly from `PROOF.md` §3.2 (checking Lemma 4 locality at every position), and runs an **unguarded** CYK parser testing all three rule families $\mathcal{R}_{\mathrm{loop}} \cup \mathcal{R}_{\mathrm{term}} \cup \mathcal{R}_{\mathrm{step}}$ against literal Def. 2.3 contexts without assuming §3.4 Step 1's spine/loop partition, across `15` adversarial DFAs — specifically including **non-regular $\mathcal{J}$-classes** (`ADV_NonRegJ_nilp`, `ADV_NonRegJ_H3`, `ADV_Unary_H2`), a **3-letter regular commutative language** (`ADV_Comm3_sec35`, VoR §3.5), Brandt $B_2^1$, $S_3$, $S_3 \times R_2$, unary $H = 1, 2$, $\{\epsilon\}$, $\emptyset$, $\Sigma^*$, $T_2$ ($\epsilon \in L$ and $\epsilon \notin L$), 4-state band, and $L_{bb\text{-even}}$ — plus an unguarded Def. 2.3 CYK test of **Corollary 3** on `3` $\mathcal{R}$-trivial DFAs (including a $4$-state jump-by-$3$ DFA).

Exact verbatim stdout:
```text
[CLEAN-CYK PASS] ADV_NonRegJ_nilp  : H=2 |S|= 2 nonregJ=1 K_max= 5 words=1023 FP=0 FN=0
[CLEAN-CYK PASS] ADV_NonRegJ_H3    : H=3 |S|= 4 nonregJ=1 K_max=28 words=1023 FP=0 FN=0
[CLEAN-CYK PASS] ADV_Comm3_sec35   : H=2 |S|= 6 nonregJ=0 K_max= 6 words=1093 FP=0 FN=0
[CLEAN-CYK PASS] ADV_Brandt_B2_1   : H=3 |S|= 6 nonregJ=0 K_max=18 words=1093 FP=0 FN=0
[CLEAN-CYK PASS] ADV_Group_S3      : H=1 |S|= 6 nonregJ=0 K_max= 0 words=1023 FP=0 FN=0
[CLEAN-CYK PASS] ADV_CS_S3xR2      : H=1 |S|=12 nonregJ=0 K_max= 0 words=1023 FP=0 FN=0
[CLEAN-CYK PASS] ADV_Unary_H1      : H=1 |S|= 3 nonregJ=0 K_max= 0 words=  26 FP=0 FN=0
[CLEAN-CYK PASS] ADV_Unary_H2      : H=2 |S|= 3 nonregJ=1 K_max= 6 words=  26 FP=0 FN=0
[CLEAN-CYK PASS] ADV_Singleton_eps : H=1 |S|= 1 nonregJ=0 K_max= 0 words= 511 FP=0 FN=0
[CLEAN-CYK PASS] ADV_Empty         : H=2 |S|= 4 nonregJ=0 K_max= 4 words= 511 FP=0 FN=0
[CLEAN-CYK PASS] ADV_SigmaStar     : H=1 |S|= 1 nonregJ=0 K_max= 0 words= 511 FP=0 FN=0
[CLEAN-CYK PASS] ADV_T2_eps        : H=2 |S|= 4 nonregJ=0 K_max= 4 words=2047 FP=0 FN=0
[CLEAN-CYK PASS] ADV_T2_noeps      : H=2 |S|= 4 nonregJ=0 K_max= 4 words=2047 FP=0 FN=0
[CLEAN-CYK PASS] ADV_Band_H3       : H=3 |S|= 5 nonregJ=0 K_max=28 words=1093 FP=0 FN=0
[CLEAN-CYK PASS] ADV_L_bb_even     : H=2 |S|=12 nonregJ=0 K_max= 6 words=1023 FP=0 FN=0
[CLEAN-COR3 PASS] COR3_m2_has_b   : m=2 words=2047 FP=0 FN=0
[CLEAN-COR3 PASS] COR3_m4_jump3   : m=4 words=1093 FP=0 FN=0
[CLEAN-COR3 PASS] COR3_m4_band    : m=4 words=1093 FP=0 FN=0

ALL CLEAN-ROOM CHECKS PASSED: total_ALD_words=14073, total_Cor3_words=4233, FP=0, FN=0
```

2. **Long-Word $H = 3, 4$ Constructive Stress Test:** Independent implementation of Phase 1 + Phase 2 + literal Def. 2.3 validation on `64` long adversarial words (up to length `360`) across `4` $H = 3, 4$ DFAs (including `LONG_H3_NonRegJ`), exercising `808` Branch-3C overlapping skips (`iters <= 2`, $a_{\mathrm{full}} \ge \mathrm{prev}$ on Iteration 2, $W_{\mathrm{spine}}$, and Case (ii) $K_{\max}$-buffers all verified).

Exact verbatim stdout:
```text
[CLEAN-LONG PASS] LONG_H3_NonRegJ : H=3 K_max= 28 trees=16 max_len=360 branch3C_hits=176 jstar_lt_cursor= 0
[CLEAN-LONG PASS] LONG_H3_Band    : H=3 K_max= 28 trees=16 max_len=360 branch3C_hits=177 jstar_lt_cursor= 0
[CLEAN-LONG PASS] LONG_H3_T3      : H=3 K_max= 18 trees=16 max_len=360 branch3C_hits=276 jstar_lt_cursor= 0
[CLEAN-LONG PASS] LONG_H4_chain   : H=4 K_max=155 trees=16 max_len=360 branch3C_hits=179 jstar_lt_cursor= 0

ALL LONG H=3/4 CLEAN-ROOM CHECKS PASSED: trees=64, branch3C_hits=808, jstar_lt_cursor=0
```

---

## 6. Non-Blocking Minor Notes

1. **`verify.py` module docstring mismatch (lines 6 & 10):** Docstring states *"9 finite semigroups"* and lists only `3` CYK cases, whereas `main()` executes `14` Lemma-1/parser suites and `7` CYK suites (`15,935` words).
2. **`verify.py` unused import (line 17):** `import sys` is imported but unused (and `ast_self_audit` explicitly checks `float` rather than `complex`, though zero `complex` literals/references occur in the file).

Neither note affects the mathematical proof or the exactness of the verification results.

---

## 7. Final Verdict

**`PASS`** — Complete, self-contained, gap-free proof of $\mathrm{REG} \subseteq \mathrm{ALD}$ (and all four corollaries) matching exact *DMTCS* **9:2** (2007) Definitions 2.1–2.4, confirmed by both `verify.py` (`15,935` CYK words + `14` suites) and independent zero-shared-code unguarded Def. 2.3 verification (`18,306` CYK words across `18` adversarial DFAs + `64` long $H = 3, 4$ trees with `808` Branch-3C skips, `FP=0, FN=0`).
