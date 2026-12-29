# Independent Blind Audit: `pipatsrisawat-darwiche-2008-sd-dnnf-negation`

- **Auditor:** `audit-1` (Pro, independent blind audit; `notes/` not read)
- **Round:** R1
- **Date (UTC):** `2026-12-27`
- **Verdict:** **FAIL / GAP** (core proof architecture and bounds are mathematically sound, but `PROOF.md` contains a Lemma 2 statement/proof variable-set mismatch, three literal false arithmetic equalities, and three minor edge-case slips that must be patched before publication)
- **Verification command run:**
  ```sh
  .venv/bin/python -B -W error -u targets/pipatsrisawat-darwiche-2008-sd-dnnf-negation/verify.py
  ```
  Exit code `0` (`AST_SELF_AUDIT=PASS nodes=10041`, `VTREE_PARTITION_SWEEP=PASS checks=324`, `SD_DNNF_END2END=PASS cases=6`, `UFA_SLICE_END2END=PASS`, `EXACT_INEQUALITIES=PASS thm1_grid=56 ufa_grid=269`, `PASS`).

---

## 1. Primary Source & Statement Fidelity

Checked directly against `tools/.arxiv_cache/eprint/2612.32138/main.tex`:

- **Exact quote (`main.tex` L1557):** Matches `TARGET.md` verbatim:
  *"Does every Boolean function with a structured d-DNNF of size $s$ admit a DNNF of size $s^{O(\log s)}$ for its negation, or can the separation be larger? In particular, is an exponential separation in $s$ possible?"*
- **Definitions:**
  - `DNNF`, `d-DNNF`, `sd-DNNF` (Pipatsrisawat–Darwiche 2008) match standard definitions; allowing constant gates `0, 1` in `PROOF.md` Section 1 is standard and necessary to represent constant `0` in decomposable NNF.
  - `NFA` / `UFA` in `PROOF.md` Corollary 2(1) match `main.tex` L1205–L1211 verbatim (single start state $q_0$, no $\varepsilon$-transitions, size = state count).
  - `uOBDD` / `nOBDD` in `PROOF.md` Corollary 2(2) explicitly defines the standard layered branching-program model (`L235`: layers $L_0, \dots, L_n$ with $|L_0| = 1$, $|L_i| \le w$, $0/1$-labeled edges $L_{i-1} \to L_i$). (Even under `main.tex` L438–L455's binary-$\lor$ `nOBDD` model, expanding $q_{\mathrm{init}}$'s $|\mathcal{R}|$ branches into a binary $\lor$-tree plus one $0$-sink adds $\le |\mathcal{R}| < 2^{4x+1}$ vertices, keeping total size $< 2^{10x} < 2^{32x}$.)
  - Citations in Corollary 1 (`thm:main-exp` = Theorem 1.1, `main.tex` L143) and Section 6 Remark 1 (`cor:ufa-8`, `main.tex` L1231–L1255, $n = \Theta(k^2)$, $s = 2^{\Theta(k)}$) are accurate.
  - Scope and non-claims in `TARGET.md` are transparent and accurate (`s^{O(\log s)}` remains open; `UFA` corollary is fixed-length slices only).

---

## 2. Core Mathematical Audit (What Passes)

Every core mathematical component was checked line-by-line and adversarially tested:

1. **Lemma 1 ($K$-way Pigeonhole Yannakakis Cover):** Completely sound. Empty common neighborhood $\bigcap_{r=1}^K N_r(p) = \emptyset$ holds because $\mathcal{F}_1 \times \dots \times \mathcal{F}_K$ is a Cartesian product; pigeonhole gives $|N_{r(p)}(p)| \le \frac{K-1}{K}(m-1) < \frac{K-1}{K}m$ for all $m \ge 1$; both directions of Exactness (soundness and completeness, including Case 0 and non-discarding of matching rectangles) are airtight; Bernoulli gives $((K-1)/K)^K < 1/2$ for all $K \ge 2$; induction on $d \ge 0$ and the $A = (K-1)W = 1$ ($K=2, W=1$) corner case are exact.
2. **Lemma 3 (Balanced Tree Partition):** Completely sound. Deepest node $u \in V(T_{\mathrm{rem}})$ with $> M$ remaining leaves cannot be a leaf of $T'$ (since $1 \le M$) and has each remaining child with $\le M$ leaves, giving $M+1 \le \text{leaves}(u) \le 2M$; $m_{\mathrm{cut}}(M+1) \le n_0 \le kM < k(M+1) \implies K = m_{\mathrm{cut}}+1 \le k$; connectedness and cut-edge orientation hold even when ancestor regions are subsequently cut. (In fact $R_K$ always retains $\ge 1$ leaf because $T_{\mathrm{rem}}$ had $> 2M$ leaves before the last cut of $\le 2M$ leaves; handling $|X_r|=0$ is harmlessly stronger.)
3. **Theorem 1 Subcase 2b (Cut-Signature Decomposition & Claims A–C):** Completely sound.
   - Strict vtree-leveling ensures every parse tree $\tau$ of $D'$ visits every $t \in V(T')$ through a unique entry gate $v_t(\tau) \in D'_t$ (Claim A), with no gate repeated along $\tau$ since $D'$ is acyclic and the $D'_t$ are disjoint.
   - Local evaluation $\mathrm{Cons}_{r,p}(x_r)$ is well-defined; bottom-up gluing of local parse trees handles multiple outgoing cut edges from the same region or same internal node cleanly (Claim B).
   - Every gate in $D_1$ (and hence $D'$) has no constant gates and is decomposable, so every gate is satisfiable; thus no deterministic $\lor$-gate can have identical children $c \lor c$, making Claim C completely airtight.
   - All asymptotic and explicit `C = 32` inequalities in Cases 1, 2a, 2b hold strictly across all parameter regimes (verified independently for both integer and real/log regimes).
4. **Corollary 1 & Corollary 2(1) (`UFA` Fixed-Length Slice Complement):** Core construction and bounds are completely sound across $F = \emptyset$, Case 1, Subcase 2a ($n = 1$ and $n \ge 2$, including arbitrarily large $\sigma$), and Subcase 2b ($2 \le k \le n - 1$). Merging trie-1 root edges onto $q_{\mathrm{init}}$ and final edges onto trie $r+1$'s private root / $q_{\mathrm{acc}}$ prevents cross-rectangle paths with zero $\varepsilon$-transitions and total transitions $\le \sigma |\mathcal{R}| k \sigma^b < \sigma \cdot 2^{10x}$.
5. **Corollary 2(2) (`uOBDD` Negation):** Core construction and `DNNF` conversion (including edge count $E < 2^{9x+2}$ and decomposability) are sound.

---

## 3. Blocking Gaps & Errors Requiring Fix Before PASS

### Gap 1 (Statement vs. Proof Mismatch in Lemma 2 — `PROOF.md` L103–L114)

- **Statement (L103–L104):** Defines $X_0 := \mathrm{vars}(D)$ and $n_0 := |X_0| \ge 1$, and asserts the existence of *"a full binary vtree $T'$ over $X_0$ (with $2n_0 - 1$ nodes) and a `d-DNNF` $D'$ computing $f$ over $X_0$ of size $s' \le 7 n_0 s \le 7 s^2$"* satisfying (1)–(5) (in particular $\mathrm{vars}(r') = \mathrm{leaves}(T'_{\mathrm{root}(T')}) = X_0$).
- **Proof (L113–L114):** Step 1 silently **redefines** $n_0 := |\mathrm{vars}(D_1)| \le |\mathrm{vars}(D)|$, and Step 2 deletes from $T$ all leaves outside $\mathrm{vars}(D_1)$ rather than outside $X_0 = \mathrm{vars}(D)$. (`verify.py` `smooth_sd_dnnf` also builds `Tp` over `vars(D1)`.)
- **Concrete counterexample to the written proof establishing Lemma 2 as stated:** Take $D = x_0 \lor (0 \land x_1)$ over $T = (x_0, x_1)$. Here $f(x_0, x_1) = x_0$ is non-constant and $X_0 = \mathrm{vars}(D) = \{x_0, x_1\}$ ($n_0 = 2$), yet Step 1 prunes $0 \land x_1$ to give $D_1 = x_0$ with $\mathrm{vars}(D_1) = \{x_0\}$. Step 2 outputs $T' = (\text{leaf } x_0)$ ($1$ node, **not** $2n_0 - 1 = 3$), and $D'$ has $\mathrm{vars}(r') = \{x_0\} \neq X_0$.
- **Fix options (author's choice):**
  - *Option A:* State Lemma 2 with a nonempty subset $X_1 \subseteq \mathrm{vars}(D)$ ($1 \le n_1 := |X_1| \le n_0 = |\mathrm{vars}(D)|$), vtree $T'$ over $X_1$ ($2n_1 - 1$ nodes), and $D'$ over $X_1$ of size $s' \le 7 n_1 s \le 7 s^2$; then in Theorem 1 apply the construction with $n_1$ and finish with $n_1 \le n_0 \le s$.
  - *Option B:* Keep $X_0 := \mathrm{vars}(D)$ in Lemma 2 and restrict $T$ to $X_0$ (instead of $\mathrm{vars}(D_1)$) in Step 2 (note $n_0 = |\mathrm{vars}(D)| \le s$ still holds since each variable of $D$ appears in a literal gate, every witness $t \in V(T)$ of an $\land$-gate in $D_1$ still survives, and $\mathrm{pad}(r'_1, \mathrm{root}(T'))$ pads up to all of $X_0$).

### Gap 2 (Three Literal False Arithmetic Equalities — `PROOF.md` L151, L189, L211)

1. **`PROOF.md` L151:** Writes
   $$2b + 2^b(b - 1) + (2^b - 1) = (b + 1)2^b + 2b - 1 \le (b + 3) 2^b.$$
   The equality is **false**: $2b + 2^b(b - 1) + (2^b - 1) = b \cdot 2^b + 2b - 1$ (off by $+2^b$). The final bound $\le (b + 3) 2^b$ holds (indeed $\le (b + 2) 2^b$ since $2b - 1 < 2 \cdot 2^b$ for all $b \ge 1$).
2. **`PROOF.md` L189:** Writes
   $$x > 64^{3/4} \cdot 2^{1/2} = 16 \cdot 2^{3/4} \cdot 2^{1/2} > 32.$$
   The equality is **false**: $64^{3/4} = (2^6)^{3/4} = 2^{9/2} = 16 \cdot 2^{1/2}$, so $64^{3/4} \cdot 2^{1/2} = 16 \cdot 2 = 32$ **exactly** (not $16 \cdot 2^{3/4} \cdot 2^{1/2} \approx 38.05$, and not $> 32$). The desired strict bound $x > 32$ still holds because $n_0 > 16 L^2 \ge 64$ is strict ($n_0 \ge 65$).
3. **`PROOF.md` L211:** Writes
   $$x > 64^{3/4} \cdot 2^{1/2} = 16 \cdot 2^{5/4} > 32.$$
   Same arithmetic error ($64^{3/4} \cdot 2^{1/2} = 32$, not $16 \cdot 2^{5/4} \approx 38.05$). Again $x > 32$ holds because $n\beta > 16 L^2 \ge 64$ is strict.

### Gap 3 (Minor Edge-Case Slips — `PROOF.md` L149, L242, L245, L252)

1. **L149 (Theorem 1 constant-$f$ base case):** Writes *"If $f$ is constant ($n_0 = 0$), $\neg f$ has a `DNNF` of size $1 \le 2^{32 \cdot 0}$."* A circuit $D$ can compute a constant function while having $n_0 = |\mathrm{vars}(D)| \ge 1$ (e.g., $D = 0 \land x_1$ or $D = x_1 \lor \neg x_1$). Should read *"If $f$ is constant (in particular if $n_0 = 0$), $\neg f$ has a `DNNF` of size $1 \le 2^{32 n_0^{3/4} L^{1/2}}$."*
2. **L242 & L245 (Corollary 2(2) Case 2):**
   - Explicitly split off $F_B = \emptyset$ (parallel to Part 1 L205's $F = \emptyset$ note), since $F_B = \emptyset$ makes $W = |\mathcal{P}| = 0$, violating $(K-1)W \ge 1$ in Lemma 1's $2((K-1)W)^d$ bound (trivially $F_B = \emptyset \implies \neg f \equiv 1$, giving an $(n+1)$-node layered `nOBDD` and a $1$-gate `DNNF`).
   - On L245, justify $2n + 1 < 2^{x+1}$ via $n < x^2 < 2^{x-1}$ for $x > 32$ (since $n < 2^x$ alone only yields $2n + 1 < 2^{x+1} + 1$ when $2^x$ is not an integer).
3. **L252 (Section 6 Remark 3):** Claims binarizing an unbounded fan-in `sd-DNNF` with $e$ wires produces a binary `sd-DNNF` of size $\le 2e$ and Theorem 1 applies verbatim with $s = 2e$. This fails at $e = 0$ (a single literal or constant gate has $s = 1 > 2e = 0$, and Theorem 1 requires $s \ge 1$). State $\le \max(1, 2e)$ (or $\le 2e + 1$, after pruning unreachable/fan-in-1 gates).

---

## 4. Non-Blocking Observations on `verify.py`

- `verify.py` passes cleanly (`exit 0`, zero floats, AST-audited) and faithfully implements Lemmas 1–3, Theorem 1, and Corollary 2(1) on its test suite.
- Minor notes (optional cleanup when patching):
  - `check_is_sd_dnnf` (L154) skips the vtree-witness check when one child of an $\land$-gate has empty `vars` (allowing `("and", 15, 8)` in Case B where gate 15 uses all 4 variables and gate 8 is `const 1`, which strictly violates the vtree witness condition before constant propagation).
  - `build_nfa_complement_slice` (L900) allocates one accept state per surviving rectangle rather than sharing a single $q_{\mathrm{acc}}$ (functionally equivalent and strictly fewer states when shared).
  - `test_sd_dnnf_suite` (L630–L634) constructs an unused `gF` list before `gF2`.
  - Adding an explicit test for constant-$f$ with $n_0 \ge 1$ (e.g., `x0 | ~x0`) and pruned-variable `D = x0 | (0 & x1)` aligned with whichever Lemma 2 fix is chosen would strengthen coverage.

---

## 5. Summary & Next Action

The main theorems (Lemmas 1 and 3, Theorem 1, Corollaries 1 and 2) are mathematically sound and compelling. Fix Gaps 1–3 in `PROOF.md` (surgical text patch, no algorithmic redesign required) and return for a fast R2 audit.

---

# Independent Blind Re-Audit (Round R2): `pipatsrisawat-darwiche-2008-sd-dnnf-negation`

- **Auditor:** `audit-2` (Pro, independent blind re-audit; `notes/` and repair-author history not read)
- **Round:** R2
- **Date (UTC):** `2026-12-29`
- **Verdict:** **PASS** (`0` blocking issues, `1` tiny non-blocking nit `N1`)
- **Verification label:** `written proof, internally audited`
- **Audited Artifact SHA-256 Checksums (exact match to `TARGET.md` & `#2178`):**
  - `TARGET.md`: `6d4d3042021c78f2b6321375d3979465914eab9d59bdf7e09be75939a3a8dbae`
  - `PROOF.md`: `faefea643d7e144a37efbbb5a3c28cdf7f57c9abf471a3fd79da790147905aee`
  - `verify.py`: `5f849d8c707cf33fdfbcb59c6ec823b8e0cb1f40cd5a12556b3ea19839aef035`
  - Primary source `tools/.arxiv_cache/eprint/2612.32138/main.tex`: `eb8fd3e8859ac3672be01ae55c4d5974433709bfb9888eeb1235d69deb539099` (`2612.32138.src`: `79ea87baf6e24215101e79ec6b60765bf9d6384da15e160138fc5db0ea1a33c4`)
- **Provided Verification Command Run Verbatim:**
  ```sh
  .venv/bin/python -B -W error -u targets/pipatsrisawat-darwiche-2008-sd-dnnf-negation/verify.py
  ```
  Exit code `0`, `stderr` empty, verbatim stdout matching `TARGET.md` L67–L73 character-for-character:
  ```text
  AST_SELF_AUDIT=PASS nodes=10310
  VTREE_PARTITION_SWEEP=PASS checks=324
  SD_DNNF_END2END=PASS cases=8 (B:K=2,W=4,rc=5; C:K=2,W=7,rc=8; E:K=1,W=1,rc=1; F:K=2,W=3,rc=4; H:K=1)
  UFA_SLICE_END2END=PASS (u1:states=24,|L|=16,rc=27; u2:states=8,|L|=27,rc=5; u3:states=60,|L|=32,rc=139)
  EXACT_INEQUALITIES=PASS thm1_grid=56 ufa_grid=269
  PASS
  ```

---

## R2.1 Verification of All R1 Findings (`Gaps 1–3` & `§4`)

1. **R1 Gap 1 (Lemma 2 statement/proof variable-set mismatch) — RESOLVED:**
   - `PROOF.md` L94–L105 cleanly adopts Option A: Lemma 2 yields a nonempty subset $X_1 \subseteq \mathrm{vars}(D)$ ($1 \le n_1 := |X_1| \le n_0 := |\mathrm{vars}(D)| \le s$), a full binary vtree $T'$ over $X_1$ ($2n_1 - 1$ nodes), and a strictly vtree-leveled smooth `d-DNNF` $D'$ over $X_1$ of size $s' \le s_1 + 4n_1 + (2s_1 + 1)(n_1 - 1) = 2n_1 s_1 - s_1 + 5n_1 - 1 \le 7 n_1 s \le 7 s^2$.
   - Theorem 1 (`PROOF.md` L135) proves $\le 2^{32 n_1^{3/4} L^{1/2}}$ and concludes $\le 2^{32 n_0^{3/4} L^{1/2}} \le 2^{32 s^{3/4} L^{1/2}}$ via $n_1 \le n_0 \le s$. Every subsequent reference to the renamed $n_0$ in Cases 1–2 (`PROOF.md` L139–L200) depends only on $1 \le n_1 \le s$, introducing zero circularity or mismatch.
   - `verify.py` Case H (L772–L782) directly tests the R1 counterexample $D = x_0 \lor (0 \land x_1)$ over $T = (x_0, x_1)$ and verifies $T' = (\text{leaf } x_0)$ and $s' \le 7 \cdot 1 \cdot |D|$.
2. **R1 Gap 2 (Three literal false arithmetic equalities) — RESOLVED:**
   - `PROOF.md` L137: corrected to $2b + 2^b(b - 1) + (2^b - 1) = b \cdot 2^b + 2b - 1 \le (b + 2) 2^b \le (b + 3) 2^b$ using $2b - 1 < 2 \cdot 2^b$ for all $b \ge 1$.
   - `PROOF.md` L193: corrected to $x > 64^{3/4} \cdot 2^{1/2} = 16 \cdot 2^{1/2} \cdot 2^{1/2} = 32$ (strict because $n_0 > 16 L^2 \ge 64$).
   - `PROOF.md` L215: corrected to $x > 64^{3/4} \cdot 2^{1/2} = 32$ (strict because $n\beta > 16 L^2 \ge 64$).
3. **R1 Gap 3 (Three minor edge-case slips) — RESOLVED:**
   - `PROOF.md` L135: constant-$f$ base case now explicitly reads *"If $f$ is constant (in particular if $n_0 = 0$), then $\neg f$ is constant and has a `DNNF` of size $1 \le 2^{32\, n_0^{3/4} L^{1/2}}$ (a single constant gate $0$ or $1$)."* Tested by `verify.py` Case G (L763–L770) on both $x_0 \lor \neg x_0 \equiv 1$ and $0 \land x_0 \equiv 0$.
   - `PROOF.md` L243 & L247: Corollary 2(2) explicitly splits off $F_B = \emptyset$ (giving $(n+1)$-node layered `nOBDD` and $1$-gate `DNNF`, or $3$-gate constant-free `DNNF` $x_1 \lor \neg x_1$) and rigorously justifies $2n + 1 < 2^{x + 1}$ via $m := \lfloor x \rfloor \ge 32 \implies n = x^{4/3} L_w^{-2/3} < x^2 < (m + 1)^2 \le 2^{m - 1} \le 2^{x - 1}$.
   - `PROOF.md` L255: Remark 3 fixes the unbounded fan-in binarization bound to $\le \max(1, 2e)$ with explicit pruning of unreachable/fan-in-1 gates, replacement of fan-in-0 gates by constants, and sharp wire-counting proof ($G = 0 \implies 1$ leaf gate; $G \ge 1 \implies e \ge L + G - 1 \implies L + e - G \le 2e - 2G + 1 \le 2e - 1$).
4. **R1 §4 `verify.py` polish — ALL RESOLVED:**
   - `check_is_sd_dnnf` (L147–L156) enforces the strict vtree-witness condition on every $\land$-gate without skipping empty-`vars` children, and Case B's `gB[15] = (x0 == x1) & 1` is genuinely structured at the root.
   - `build_nfa_complement_slice` (L883–L933) uses a single shared accepting state `q_acc = 1` (and returns $1$ state when no rectangle survives), matching `PROOF.md` Corollary 2(1).
   - Unused `gF` removed; Cases G & H added (`cases=8`); exact integer-floor inequalities added to `test_exact_inequalities` (L1047–L1053).

---

## R2.2 Audit of Extra R2 Fixes & Full Independent Proof Re-Check

1. **Extra R2 fixes verified airtight:**
   - **Removal of invalid constant-free `x_1 \land \neg x_1` claims:** Confirmed zero occurrences remain in `PROOF.md`. Constant $0$ uses a $1$-gate constant gate (explicitly permitted by Section 1's standard DNNF definition), while constant $1$ in L243 cites the valid decomposable $3$-gate $x_1 \lor \neg x_1$. (Moreover, for every non-constant $f$, dropping empty rectangles and constant-$1$ factors makes the constructed `DNNF` for $\neg f$ constant-free as well.)
   - **Subcase 2a `64^{3/4} \cdot 2^{1/2} = 32` (`PROOF.md` L153) and Corollary 2(2) Case 2 (`PROOF.md` L245):** Both checked and exact; grep confirmed zero remaining `64^{3/4}` errors anywhere in `PROOF.md`.
   - **Real-floor proofs (`PROOF.md` L195, L196, L247):** All three verified for arbitrary real $t, x$:
     - $t \ge 20, m = \lfloor t/4 \rfloor \ge 5 \implies t < 4(m+1) \le 2^m \le 2^{t/4}$ (base $m=5: 24 \le 32$, inductive step holds);
     - $t \ge 5, m = \lfloor t \rfloor \ge 5 \implies 5t < 5(m+1) \le 2^m \le 2^t$ (base $m=5: 30 \le 32$, inductive step holds);
     - $x > 32, m = \lfloor x \rfloor \ge 32 \implies n = x^{4/3} L_w^{-2/3} < x^2 < (m+1)^2 \le 2^{m-1} \le 2^{x-1}$ (base $m=32: 1089 \le 2^{31}$, inductive step holds).
   - **Remark 3 (`PROOF.md` L255):** Pruning unreachable gates, contracting fan-in-1 gates, and replacing fan-in-0 gates by constants never increases the wire count ($e' \le e$); every non-root surviving gate has out-degree $\ge 1$, giving $e' \ge L + G - 1$; binarizing $\land$-gates along the induced LCA subtree of $T$ and $\lor$-gates arbitrarily yields $L + e' - G \le 2e' - 2G + 1 \le 2e' - 1 \le 2e - 1$ binary gates for $G \ge 1$ ($1$ leaf gate for $G = 0$).
2. **Primary source fidelity (`arXiv:2612.32138v1`):** Independently re-verified verbatim against `tools/.arxiv_cache/eprint/2612.32138/main.tex`: §9 L1557 open problem quote, Theorem 1.1 (`thm:main-exp`, L143), Definition of nFBDD/uOBDD (L443–L455; contracting $\lor$-chains including above layer $x_1$ onto a single start node $q_0$ preserves $|L_i| \le w$ and unambiguity), Definition of UFA (L1203–L1208), and Corollary `cor:ufa-8` (L1232–L1254).
3. **Full mathematical re-check (Lemmas 1–3, Theorem 1, Corollaries 1–2):**
   - Independently re-checked every step of Lemma 1 (empty common neighborhood, pigeonhole, exactness soundness/completeness, Bernoulli $((K-1)/K)^K < 1/2$, induction on $d$, $A = 1$ edge case), Lemma 2, Lemma 3, Theorem 1 Claims A–C (including divergence at $\lor$-gates without self-duplicate issue, unique crossing of cut edges, and non-emptiness of $D'_t$), Corollary 2(1) (including zero cross-talk even when $|I_1| = 1$ since trie $2$ has private roots per rectangle, and Subcase 2a for $n = 1$ and $n \ge 2$), and Corollary 2(2) (layered `nOBDD` edge bound $E \le |\mathcal{R}| k (2^{b+1} - 2) < 2^{9x+2}$ and bottom-up `DNNF` conversion).
4. **Independent clean-room adversarial tests (exit `0`):**
   - Implemented an independent clean-room verifier covering regimes not exercised end-to-end by `verify.py`:
     - **Corollary 2(2) `uOBDD` $\to$ layered `nOBDD` $\to$ `DNNF` end-to-end** on (i) $F_B = \emptyset$ ($f \equiv 0$), (ii) $f \equiv 1$ ($0$ surviving rectangles), and (iii) a genuinely nondeterministic width-$3$, $n = 5$ `uOBDD` at $k = 3$ (`[2, 2, 1]`), $k = 4$ (`[2, 1, 1, 1]`), and reversed block lengths (`[1, 2, 2]`, explicitly stressing $|I_1| = 1$): exact layering, edge bound, `nOBDD` truth table, `DNNF` decomposability, gate count $\le 2n + 1 + 2E$, and `DNNF` truth table all passed over all $2^n$ inputs.
     - **Corollary 2(1) Subcase 2a (`k = n = 3` singleton blocks)** on a cyclic ternary UFA: exact complement over all $3^3 = 27$ words (`6` states, `23` rectangles).
     - **Non-power-of-2 $\sigma \in \{2, 3, 5, 6, 7, 10, 17, 100, 1000, 10^6\}$ inequality sweep** across $517$ threshold-boundary configurations in Case 1, Subcase 2a, and Subcase 2b.
   - Output: `CLEANROOM_R2_OK uobdd=(('F_B_empty', 4, 6, 1), ('OK', 1, 0, 1, [2, 2]), ('OK', 19, 31, 55, [2, 2, 1]), ('OK', 32, 53, 86, [2, 1, 1, 1]), ('OK', 56, 90, 136, [1, 2, 2])) ufa2a=(6, 23) ineq_checks=517`.

---

## R2.3 Non-Blocking Nit (`0` Blocking)

- **N1 (`PROOF.md` L237, transition-count parenthetical in Corollary 2(1) Subcase 2b):** Writes *"each non-root trie node has out-degree $\le \sigma$, so the transition count is at most $\sigma \cdot 2^{10x}$"*. Strictly speaking, the shared start state $q_{\mathrm{init}}$ has out-degree up to $\sigma |\mathcal{R}|$ (inheriting the $\le \sigma$ outgoing edges of each surviving rectangle's merged trie-$1$ root) rather than $\le \sigma$; however, the stated total transition bound $\le \sigma \cdot |\mathcal{R}| k \sigma^b < \sigma \cdot 2^{9x+1} < \sigma \cdot 2^{10x}$ is strictly valid because those trie-$1$ roots are already included in the $|\mathcal{R}| k \sigma^b$ trie-node budget (and Corollary 2(1)'s formal bound is on state count).

---

## R2 Verdict

**PASS** (`written proof, internally audited`, `0` blocking issues, `1` tiny non-blocking nit `N1`). All R1 findings (`Gaps 1–3`, `§4`) and extra R2 fixes are cleanly resolved with zero new defects; exact SHA-256 checksums and verbatim `verify.py` output (`exit 0`, `PASS`) match `TARGET.md`; ready for Gate 3 novelty verification.
