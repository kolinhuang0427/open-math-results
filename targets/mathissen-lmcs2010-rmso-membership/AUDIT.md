# Blind Adversarial Audit: `mathissen-lmcs2010-rmso-membership`

- **Auditor:** `n2-audit-6` (R1, `#1759`); `audit-1` (R2 delta re-audit, `#1776`; blind — `notes/` were intentionally not read)
- **Round:** **R2** (delta re-audit after `check-1` surgical repair `#1773`)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **`PASS`** *(R2 PASS; `"written proof, internally audited"`. All R1 blocking defects **B1–B3** and all R1 minor nits **1–6** are cleanly closed; `verify.py` exits `0` with hardened AST self-audit and real recursive `eval_mso` / `is_bounded_rec` cross-checks.)*
- **R1 Historical Verdict:** `FAIL` *(core mathematical arguments of Theorem 1 and Theorem 2 were sound; R1 failed on repairable defects B1–B3, all resolved in R2 — see `## R2 Delta Re-Audit (PASS)` below)*
- **Summary:** Both main results are mathematically sound and resolve Mathissen's §3 p. 7 open question (*LMCS* **6**(1:5), 2010, `doi:10.2168/LMCS-6(1:5)2010`):
  - **Theorem 1 (Negative — undecidable / $\Sigma^0_1$-hard):** The computable Boolean monoid semiring $\mathbb{K}_U = (\mathcal{P}_{\mathrm{fin}}(M_U), \cup, \odot, \emptyset, \{1\})$ satisfies all claimed semiring properties, and the unary-alphabet `FO` sentence $\Phi_m := \forall y.\, ((y = y) \land \forall x.\, \{(m, 1)\})$ (with inner formula $\varphi_m \in \mathrm{sRFO}(\mathbb{K}_U)$) lies in $\mathrm{RMSO}(\mathbb{K}_U)$ iff $U$ halts on $m$, on both plain words and nested words, and across all standard `RMSO` variants.
  - **Theorem 2 (Positive — decidable for $\mathbb{N}$):** The `h_B : N -> S_{B+2}` projection, summary-matrix deterministic NWA (Lemma 1), boundedness $\iff$ recognizable step function (Lemma 2), exact run bijection from deterministic NWAs to bottom-up FTAs + Seidl 1989 finite-ambiguity decidability (Lemma 3), and structural-induction `IsBounded(\psi, V, D)` (Lemma 4) are all mathematically valid.
  - However, **B1–B3** require a quick surgical repair before publication (no rework of the core proof ideas is needed).

---

## 1. Source Verification (`LMCS` 6(1:5), 2010, `doi:10.2168/LMCS-6(1:5)2010`)

Downloaded the VoR PDF directly from `https://lmcs.episciences.org/854/pdf` (`420,111` bytes, `34` pages; SHA-256 `3774eead9ccb478c90fc8a1d34cc093348dae7017b0424f317fcca3ec103d405`, matching `TARGET.md` lines 11, 22) and inspected PDF pages 1–10 (incl. page images of pp. 7–9), 19–20, 22–25, and 32–34:

- **Bibliographic data (p. 1):** Christian Mathissen, *Weighted Logics for Nested Words and Algebraic Formal Power Series*, *Logical Methods in Computer Science*, Vol. **6**(1:5) 2010, pp. 1–34; `Submitted Dec. 8, 2008`, `Published Feb. 19, 2010` (`16.86` years since publication; `18.0` years since submission). Extended abstract at ICALP 2008 `[29]`. License on p. 34 is `CC BY-ND 2.0` (`http://creativecommons.org/licenses/by-nd/2.0/`); discrepancy with Episciences landing page is accurately disclosed in `TARGET.md` lines 12, 22.
- **Definitions (pp. 3–8):**
  - Def. 2.1 (p. 3): Nested words are $(w, \nu)$ with $w \in \Delta^+$ (non-empty) and well-matched $\nu \subseteq [n]^2$ (no pending calls or returns). Matches `PROOF.md` line 17.
  - Def. 2.3 (p. 5): WNWA $\mathcal{A} = (Q, \iota, \delta, \kappa)$ over a commutative semiring $\mathbb{K}$ with $0 \neq 1$; $\delta_{\mathrm{ret}}(q_{j-1}, q_{i-1}, a_j, q_j)$ when $\nu(i, j)$ ($i < j$). Matches `PROOF.md` lines 16, 93.
  - Grammar & semantics (pp. 6–7): Negation on atoms only; $\lor, \exists \mapsto +, \sum$; $\land, \forall \mapsto \cdot, \prod$; Example 3.3(2) evaluates $\forall y.\,\exists x.\,1$ to $n^n$ over $\mathbb{N}$. Matches `TARGET.md` line 24 and `PROOF.md` lines 19–20.
  - Def. 3.4 (p. 8): `sRMSO(K)` requires $\forall X.\,\psi$ to have $\psi$ **syntactically unambiguous** ($\chi^+$ or $\chi^-$) and $\forall x.\,\psi$ to have $\psi \in \mathrm{aUMSO}(\mathbb{K})$.
  - Theorem 3.6 (p. 9) & p. 19: (a) regular iff `sRMSO(K)`-definable iff `sREMSO(K)`-definable; (c) if $\mathbb{K}$ is locally finite, regular iff `MSO(K)`-definable. Page 19 explicitly confirms all proofs are **constructive** (effective translation from sentence to WNWA).
- **Verbatim open question (§3, p. 7):**
  > *"Note that the fragment $\mathrm{RMSO}(\mathbb{K})$, the collection of restricted formulae, which was considered in [11] and which characterizes regular formal power series is a semantic restriction, and it is not clear whether membership in $\mathrm{RMSO}(\mathbb{K})$ can be decided."*
  Matches `TARGET.md` line 28 verbatim. (In Droste & Gastin `[11]`, *TCS* 380:69–86, 2007, a formula is *restricted* if it contains no $\forall X$ and every $\forall x.\,\psi$ has $\llbracket \psi \rrbracket$ a recognizable step function.)

---

## 2. Mathematical Proof Audit

- **Theorem 1 (`PROOF.md` lines 31–77) — SOUND:**
  - Monoid $(M_U, \odot, 1)$ is commutative and associative (checked all cases including $t_1, t_2, t_3 \ge 1$ and $t_1 \ge T_m$, since $t_1 + t_2 < t_1 + t_2 + t_3$ and $t_2 + t_3 < t_1 + t_2 + t_3$).
  - $\mathbb{K}_U = (\mathcal{P}_{\mathrm{fin}}(M_U), \cup, \odot, \emptyset, \{1\})$ is a computable, commutative, additively idempotent (hence additively locally finite), past-finite (under $\subseteq$, $\le 2^{|B|}$ predecessors), zero-sum-free, zero-divisor-free semiring with $0 \neq 1$.
  - $\Phi_m = \forall y.\, ((y = y) \land \forall x.\, \{(m, 1)\})$: for $n \ge 1$ and $j \in [n]$, $\llbracket \varphi_m \rrbracket_{\mathbb{K}_U, \{y\}}(nw, [y \mapsto j])$ equals $\{(m, n)\}$ if $n = 1$ or $n < T_m$, and $\{\bot\}$ if $n \ge \max(2, T_m)$. If $m \in H_U$, the image is finite (size $\max(2, T_m)$) with length-defined regular fibers, so $\Phi_m \in \mathrm{RMSO}(\mathbb{K}_U)$; if $m \notin H_U$, the image contains infinitely many distinct singletons $\{(m, n)\}$, so $\Phi_m \notin \mathrm{RMSO}(\mathbb{K}_U)$. Also $\varphi_m \in \mathrm{sRFO}(\mathbb{K}_U)$ and $\Sigma^0_1$-completeness on $\{\forall y.\, ((y = y) \land \forall x.\, c) : c \in \mathbb{K}_U\}$ holds (since $c^{\odot n}$ is eventually periodic when every $(m_i, t_i) \in c$ halts, and has unbounded max second coordinate $n \cdot t_{\max}$ if any $m_i \notin H_U$).
  - Properly discloses Droste–Fülöp–Kószó (*IJFCS* 34(6):633–653, 2023).
- **Theorem 2 (`PROOF.md` lines 81–156) — CORE MATH SOUND (subject to B2 below):**
  - Lemma 1: $h_B : \mathbb{N} \to \mathbb{S}_{B+2}$ is a surjective semiring homomorphism; effective WNWA via constructive Theorem 3.6(c); summary-matrix recurrence matches Mathissen Def. 2.3 return indices `(q_1, p_0, g_ret, r)` (verified independently for `B = 2` on `186` nested words with `72` `INF` hits).
  - Lemma 2: Bounded image $\iff$ recognizable step function over $\mathbb{N}$ via Lemma 1(3).
  - Lemma 3: Encoding $\tau$ is a bijection from well-matched nested words (including $\varepsilon$) over $\Gamma$ to $T_{\Sigma_\Gamma}$; bottom-up FTA $\mathcal{T}$ with state tags $(t_1, t_2)$ yields an exact bijection between accepted subsets $T \subseteq [n]$ and accepting runs on $\tau(nw, \gamma)$ (verified independently with full tagged run trees on `186` nested words plus $\varepsilon$); finite degree of ambiguity is decidable in polynomial time for trimmed/reduced FTAs by Seidl (*Acta Informatica* **26**(6):527–542, 1989). (Wait: fixing the typo in B2(1) below restores exact correctness of the forward-direction run definition.)
  - Lemma 4: All 7 cases of `IsBounded(\psi, V, D)` are exact over $\mathbb{N}$ (nonnegativity, no cancellation; $2^{|\{u : \theta(u) \ge 2\}|} \le \prod_u \theta(u)$ on $D_{\mathrm{pos}}$; alpha-renaming prevents variable capture).
  - Theorem 2 main proof: Works on both nested words and plain words (replacing NWAs and Seidl 1989 by DFAs/NFAs and Weber–Seidl 1991, or restricting to $\nu = \emptyset$), subject to fixing B2(2) below.

---

## 3. Blocking Defects

### B1 (Verifier/Documentation Overclaim): `verify.py` Does Not Implement or Cross-Check `IsBounded`

- **`PROOF.md` line 166 vs. `verify.py` lines 444–475:** `PROOF.md` line 166 claims: *"5. Lemma 4 (`IsBounded`): Exact match with direct brute-force evaluation on Mathissen Example 3.3(2) ($\forall y.\,\exists x.\,1$), $\forall x.\, ((\mathrm{Lab}_a(x) \land 2) \lor (\neg\mathrm{Lab}_a(x) \land 1))$ (on unrestricted vs. $|w|_a \le 2$ domains), $(\exists x.\,\mathrm{Lab}_a(x)) \land (\text{no } a)$, and $\forall X.\,\psi$ Boolean check."*
  In reality, `verify.py` (`check_is_bounded_examples`, lines 444–475) does **not** implement or execute `IsBounded`, `IsCountBounded`, or `D \cap L_{>0}` anywhere; it only checks arithmetic expressions (`[1, 1, 4, 27, 256, 3125, 46656]`, `val == (1 << cnt_a)`, `cnt_a * no_a == 0`, `s_add(1, 1, 1) == "INF"`, `s_add(1, 0, 1) == 1`).
- **`PROOF.md` line 162 vs. `verify.py` lines 78–87, 124–129:** Claims axioms are checked *"on a finite sub-algebra"* including *"past-finite"*. In fact, `k_elems` (lines 78–87) is an 8-element finite sample (not closed under `ku_add`/`ku_mul`, hence not a sub-algebra), and past-finiteness is not asserted in code (whereas zero-sum-free and zero-divisor-free are). Also, line 128 calls `eval_phi(0, n)` without passing `nu` (it enumerates all `88` well-matched nestings of length `1..6`, confirming the Motzkin count, while independence from `nu` is by formula inspection).
- **Fix:** Either honestly reword `PROOF.md` lines 162 and 166 (describing `check_is_bounded_examples` as sanity checks on the numerical values/bounds of those examples, and `k_elems` as an 8-element sample), or implement a real finite-domain `IsBounded` cross-check in `verify.py`.

### B2 (Proof Index Typo & False Syntactic-Boolean Recognizability Claim)

1. **Wrong index in Lemma 3 (`PROOF.md` line 119):** For a `match` node representing `nw[s, e]`, line 119 writes `(t_1, t_2) = (\mathbf{1}[s \in T], \mathbf{1}[e \in T])`. This is **false** whenever the return position $j$ matching $s$ ($\nu(s, j)$) satisfies $j < e$ (e.g., `nw = (aba, {(1, 2)})`, $s = 1, j = 2, e = 3$). Replace $\mathbf{1}[e \in T]$ with $\mathbf{1}[j \in T]$ where $\nu(s, j)$ (matching `verify.py` line 414, which correctly uses `pos2 = match_j`).
2. **False recognizability claim for the raw "no constants" $\forall X$ variant (`PROOF.md` lines 23, 25, 152–153):** Lines 23 and 152 define the "syntactic-Boolean variant" of $\forall X.\,\psi$ as requiring *"$\psi$ contains no constant $k \in \mathbb{N}$"*, and lines 25 and 153 state that *"once (1)–(2) pass, every subformula is automatically recognizable by Mathissen's Theorem 3.6(a)"*. Both are flawed:
   - Under Mathissen's weighted semantics ($\lor = +$, p. 7), $\psi := (x = x) \lor (x = x)$ contains **no** constant $k \in \mathbb{N}$, yet $\llbracket \psi \rrbracket_{\mathbb{N}} = 2$, so $\llbracket \forall X.\,\psi \rrbracket_{\mathbb{N}}(a^n, \emptyset) = 2^{2^n}$, which is **not** regular/recognizable! (In Mathissen Def. 3.4(1) / Droste–Gastin, $\psi$ under $\forall X$ must be **syntactically unambiguous** — or else $\psi$ must be evaluated under classical Boolean semantics $\mathbf{1}_{L(\psi)}$ rather than raw weighted semantics; checking syntactic unambiguity is also trivially decidable.)
   - Theorem 3.6(a) is stated for `sRMSO(K)`, not `RMSO(K)`: it applies after rewriting each step function under $\forall x$ into $\bigvee_{c=0}^B (c \land \chi_c^+)$ and each semantic-Boolean formula under $\forall X$ into $\chi_1^+$ (which are in `aUMSO` and syntactically unambiguous, respectively).

### B3 (`TARGET.md` Missing SHA-256 Hashes, Verbatim Stdout, and Non-Claims)

- `TARGET.md` does not record SHA-256 hashes of `PROOF.md` and `verify.py` or verbatim stdout of `verify.py`.
- `TARGET.md` lacks a `## Non-Claims` section (unlike `PROOF.md` lines 167–171).
- `TARGET.md` line 36 uses a local absolute `file:///Users/kolin/Documents/open-math/...` link instead of a relative `[PROOF.md](PROOF.md)` link, and line 38 retains a stale `Note for Gate 2:` line.

---

## 4. Minor Nits & Gate 3 Notes (Non-Blocking)

1. **Stack-symbol vs. state-pushing NWA bridge (`PROOF.md` lines 92–94, 104, 170):** Lemma 1(3) pushes `(M, g_call)` (Alur–Madhusudan stack-symbol NWA), while Lemma 3 uses Mathissen Def. 2.3's state-pushing NWA ($\delta_{\mathrm{ret}}(q_1, p, (g_2, b_2))$). Add one sentence noting equivalence by storing the current frame's opening call symbol $g_{\mathrm{call}}$ in the state $(M, g_{\mathrm{call}})$ (restoring the caller's opening symbol on return). Also line 170 lists Alur–Madhusudan determinization among invoked results, though Lemma 1(3) constructs a deterministic NWA directly.
2. **Open-formula encoding & $h_B(\psi)$ notation (`PROOF.md` lines 89–94):** Line 90's LHS should write $h_B(\psi)$ (replacing each constant $k \in \mathbb{N}$ by $h_B(k)$). When invoking Theorem 3.6(c) (stated for sentences, p. 9) on an open formula $\psi$ over $\Delta_V$, note that $\mathcal{D}_c$ (especially for $c = 0$) must be intersected with the deterministic NWA enforcing singleton FO-variable support, since intersecting only the WNWA assigns weight $0$ to invalid encodings.
3. **Preimage notation typo (`PROOF.md` line 101):** `h_B^{-1}(c) \circ \llbracket \psi \rrbracket_{\mathbb{N}, V}` should be `(h_B \circ \llbracket \psi \rrbracket_{\mathbb{N}, V})^{-1}(c)` (or `\llbracket \psi \rrbracket_{\mathbb{N}, V}^{-1}(h_B^{-1}(c))`).
4. **Empty-word $\varepsilon$ & $B = 0$ boundary details (`PROOF.md` lines 68, 147, 151–152):** Line 68 writes $\llbracket \varphi_m \rrbracket(\varepsilon) = \{1\}$, whereas $\varphi_m$ has free FO variable $y$ and thus no $(\{y\}, \varepsilon)$-assignment (it is $\llbracket \Phi_m \rrbracket(\varepsilon) = \{1\}$). Line 147 (Cases 6–7) should note $D_{\mathrm{pos}} = \emptyset$ separately (avoiding $\lfloor \log_2 0 \rfloor$) and take $B_1 \ge 1$ for the converse. Line 152 (semantic-Boolean variant on $\Delta^*$) should also check $\llbracket \psi \rrbracket(\varepsilon, [X \mapsto \emptyset]) \in \{0, 1\}$ when $\mathrm{Free}(\psi)$ has no FO variables even if $V_\psi$ contains an enclosing FO variable.
5. **Theorem 1 prose nits (`PROOF.md` lines 62, 77):** Line 62 calls $\varphi_m$ and $\Phi_m$ *"first-order sentences"* ($\varphi_m$ is a formula with free variable $y$). Line 77's 1-line $\Sigma^0_1$-completeness remark omits explicitly mentioning eventual periodicity of $\{c^{\odot n} : n \ge 1\}$ for regularity of fibers.
6. **`verify.py` AST audit & range phrasing (`verify.py` lines 7–19; `PROOF.md` lines 164–165):** `ast_self_audit` omits an import allowlist, `complex`, `ast.Pow`, `ast.AugAssign`, and a call blacklist (manual inspection confirms only `ast` and `pathlib.Path` are imported and no forbidden ops are used). `PROOF.md` lines 164–165 write `n <= 5` (`858`) and `n <= 4` (`186`), meaning `1 <= n <= 5` and `1 <= n <= 4`.
7. **Gate 3 novelty note (disjoint from G2 `watch-2`):** Semantic Scholar lists **`51` citers** for `10.2168/LMCS-6(1:5)2010` (`paperId: 9ff7a3e2653e650f12e534cd3f95e8e59ebb0cb4`, `count=51, next=None`) vs. `TARGET.md:42`'s OpenAlex `22` / OCv2 `9`. Screening all 51 S2 titles found no paper directly stating `RMSO(K)` membership undecidability or `RMSO(N)` decidability; Gate 3 (disjoint from G2 `watch-2`) should inspect **Droste–Fülöp–Kószó (*IJFCS* 34(6):633–653, 2023)** (whether it states `RMSO(K)` membership undecidability explicitly as a corollary), **Erik Paul's 2020 Leipzig PhD thesis** (*Expressiveness and Decidability of Weighted Automata and Weighted Logics*, S2 #36), **Mathissen's 2009 PhD thesis** (S2 #45), and **S2 #1 (2024)** (*Run supports and initial algebra supports of weighted automata*).

---

## 5. SHA-256 Hashes

```text
f57f07dec9902af8a34949f340f87bd6b50a30b6f156cfde69476e6da0bd53ff  targets/mathissen-lmcs2010-rmso-membership/TARGET.md
8f31cdb77f0ea37bef6e909b845749a772132bb798031fdbbf0fbf18a7eb7a62  targets/mathissen-lmcs2010-rmso-membership/PROOF.md
febe2d152532b8a412e052414e23c2619f1dab18d45ebd2005422641f3b4ac91  targets/mathissen-lmcs2010-rmso-membership/verify.py
3774eead9ccb478c90fc8a1d34cc093348dae7017b0424f317fcca3ec103d405  /Users/kolin/.gemini/antigravity/brain/53e06282-f73f-4716-b492-fed092115388/scratch/lmcs854.pdf
```

*(Line counts: `43` `TARGET.md`, `171` `PROOF.md`, `495` `verify.py`.)*

---

## 6. Target `verify.py` Execution (Verbatim)

- **Command:** `.venv/bin/python -B -W error -u targets/mathissen-lmcs2010-rmso-membership/verify.py`
- **Exit code:** `0`
- **Verbatim stdout:**

```text
AST_SELF_AUDIT=PASS nodes=4134
THEOREM1_KU_SEMIRING=PASS m_elems=8 k_elems=8 nw_checked=88
FINITE_SEMIRINGS_S3_S5=PASS hom_checks=74
LEMMA1_SUMMARY_MATRIX_NWA=PASS nested_words=858
LEMMA3_NWA_FTA_BIJECTION=PASS nested_words=186
LEMMA4_ISBOUNDED_EXAMPLES=PASS
PASS
```

---

## 7. Clean-Room Sanity Checks (Verbatim)

Two independent inline Python runs (`.venv/bin/python -B -W error -u`) verified: (1) full `12^3 = 1,728` monoid associativity/commutativity triples on $M_U$ (with $T \in \{1, 2, 5, \infty\}$) and finite-vs-infinite cyclic powers $c^{\odot n}$ on 6 mixed finite subsets $c \in \mathbb{K}_U$; (2) state-pushing deterministic summary-matrix NWA (storing the frame's opening call symbol in the state) over $\mathbb{S}_4$ ($B = 2$) with weights in $\{0, 1, 2, \infty\}$ against brute-force sum-over-all-runs across all `186` well-matched nested words of length `1..4` (second run with nonzero $\iota, \kappa$ hit `114` zeros and `72` `INF`s, 0 mismatches); (3) full tagged run-tree bijection for Lemma 3 (storing explicit `(t_1, t_2)` tags in every state and comparing full run trees, not just recovered sets) on all `186` nested words of length `1..4` plus $\varepsilon$ (`n = 0`).

- **Exit code:** `0`
- **Verbatim stdout:**

```text
KU_ASSOC_AND_SIGMA1_OK
LEMMA1_S4_STATEPUSH_OK checked=186 inf_hits=0
LEMMA3_FULL_TAGGED_BIJ_OK checked=186
CLEANROOM_MATHISSEN_ALL_OK
```

```text
S4_NONTRIVIAL_OK {0: 114, 1: 0, 2: 0, 'INF': 72}
```

---

## 8. Non-Claims

- `TARGET.md`, `PROOF.md`, and `verify.py` were **not** modified; nothing was published (no commit/push).
- Prior notes in `notes/` were **not** read or audited.
- Paywalled / thesis full texts (e.g., Droste–Fülöp–Kószó 2023 *IJFCS*, Droste–Gastin 2007 *TCS*, Erik Paul 2020 PhD thesis, Mathissen 2009 PhD thesis) were **not** opened; exhaustive Gate 3 novelty clearance rests with a watcher disjoint from G2 `watch-2`.
- Decidability of $\mathrm{RMSO}(\mathbb{K})$ for individual fixed semirings other than $\mathbb{N}$ and $\mathbb{K}_U$ (e.g., $\mathbb{Z}$, $\mathbb{Q}$, $\mathbb{Z}_{\min, +}$) is not claimed.
- This audit is a mathematical and verification audit, not a formal Lean proof or external peer review.

---

## 9. R2 Delta Re-Audit (`PASS` — `audit-1`, `#1776`)

- **Verdict:** **`PASS`**
- **Classification Label:** **written proof, internally audited**
- **Verification Command:** `.venv/bin/python -B -W error -u targets/mathissen-lmcs2010-rmso-membership/verify.py` (exit `0`)
- **Blind Audit Discipline:** Inspected only `TARGET.md`, `PROOF.md`, `verify.py`, and R1 `AUDIT.md` (`notes/` were not read).

### Closure of R1 Blocking Defects (B1–B3)

- **B1 — CLOSED:**
  - `verify.py` (`674` lines) now implements an exact recursive evaluator `eval_mso` and a 7-case structural-induction procedure `is_bounded_rec(node, domain, v_cap, c_cap)` mirroring Lemma 4 (including `and` domain narrowing $D \cap L_{>0}$, quantitative lower-bound assertions `cnt <= eval_mso(node)` for $\exists$ and $2^{\text{ge2}} \le \text{eval\_mso}(node)$ for $\forall$, explicit $D_{\mathrm{pos}} = \emptyset$ handling, Mathissen Example 3.3(2), unrestricted vs. $|w|_a \le 2$ domains, zero-product and empty-$D_{\mathrm{pos}}$ cases, $\forall X.\,((x=x)\lor(x=x))$ yielding $2^{2^n}$, and syntactically unambiguous Boolean bodies).
  - `PROOF.md` accurately describes `k_elems` as an 8-element finite sample (noting past-finiteness analytically and Motzkin count `88` / formula inspection for $\nu$-independence) and matches the implemented `eval_mso` / `is_bounded_rec` checks.
- **B2 — CLOSED:**
  - **B2(1):** `PROOF.md` Lemma 3 now uses $(\mathbf{1}[s \in T], \mathbf{1}[j \in T])$ where $j$ is the unique return position with $\nu(s, j)$ (not $e$).
  - **B2(2):** `PROOF.md` replaces the false raw "no constants" $\forall X$ condition with Mathissen Def. 3.4(1)'s **syntactically unambiguous** ($\chi^+ / \chi^-$) restriction (explicitly noting $(x=x)\lor(x=x) = 2$ yields $2^{2^n}$ under $\forall X$), and explicitly rewrites bounded step functions under $\forall x$ into $\bigvee_{c=0}^B (c \land \chi_c^+)$ and semantic-Boolean subformulas under $\forall X$ into $\chi_1^+$ to obtain an equivalent `sRMSO(N)` sentence before invoking Mathissen's Theorem 3.6(a).
- **B3 — CLOSED:**
  - `TARGET.md` (`60` lines) now records the exact matching R2 SHA-256 hashes and line counts of `PROOF.md` (`171` lines) and `verify.py` (`674` lines), verbatim stdout of `verify.py`, a complete `## Non-Claims` section, relative `[PROOF.md](PROOF.md)` / `[verify.py](verify.py)` links, and removes the stale Gate 2 note.

### Closure of R1 Minor Nits (1–6) & Remaining Notes

- **Nits 1–6 — ALL CLOSED:**
  - Nit 1: State-pushing vs. stack-symbol NWA equivalence noted; Alur–Madhusudan determinization removed from invoked results.
  - Nit 2: $h_B(\psi)$ written explicitly on the LHS; intersection with the deterministic NWA enforcing singleton FO-variable support (crucial for $c = 0$) explicitly noted.
  - Nit 3: Preimage typo fixed to $(h_B \circ \llbracket \psi \rrbracket_{\mathbb{N}, V})^{-1}(c)$.
  - Nit 4: Empty-word notation fixed to $\llbracket \Phi_m \rrbracket_{\mathbb{K}_U}(\varepsilon) = \{1\}$; $D_{\mathrm{pos}} = \emptyset$ and $B_1 \ge 1$ handled explicitly in Lemma 4(6)–(7); $\varepsilon$ semantic-Boolean check added for $\Delta^*$.
  - Nit 5: Formula $\varphi_m$ distinguished from sentence $\Phi_m$; eventual periodicity of $\{c^{\odot n}\}$ explicitly noted for regularity of fibers.
  - Nit 6: `ast_self_audit` hardened with import allowlist `{"ast", "pathlib"}`, `complex`, `ast.Pow`, `ast.AugAssign` whitelist, and banned calls; range phrasing clarified to $1 \le n \le 5$ and $1 \le n \le 4$.
- **Non-blocking R2 nit:** In `verify.py`, `is_bounded_rec(node, domain, v_cap, c_cap)` accepts an unused `v_cap` parameter (boundedness is checked via `max_cnt <= c_cap`, `max_ge2 <= c_cap`, and exact `eval_mso` assertions, with finite leaf weights; harmless).
- **Preserved Gate 3 novelty note (from R1 Nit 7, disjoint from G2 `watch-2`):** Gate 3 watcher should inspect Droste–Fülöp–Kószó (*IJFCS* 34(6):633–653, 2023), Erik Paul's 2020 Leipzig PhD thesis, Mathissen's 2009 PhD thesis, and S2 #1 (2024).

### R2 SHA-256 Hashes & Line Counts

```text
a151d1dd63978db94c93aba5ce5cf6095d62cc31950f1c4f083c9913ee437ee0  targets/mathissen-lmcs2010-rmso-membership/TARGET.md  (60 lines)
0e6c72f15641ac3f4cec8681b437f1ebda8cb215c87ddbd850720414a0f4e0d9  targets/mathissen-lmcs2010-rmso-membership/PROOF.md   (171 lines)
f4ff9e2751fd07ac43769581b58069a8fdd5354c834199a42d1a79e2c64a59cb  targets/mathissen-lmcs2010-rmso-membership/verify.py  (674 lines)
3774eead9ccb478c90fc8a1d34cc093348dae7017b0424f317fcca3ec103d405  lmcs854.pdf (VoR PDF, verified in R1)
```

### R2 `verify.py` Execution (Verbatim)

- **Command:** `.venv/bin/python -B -W error -u targets/mathissen-lmcs2010-rmso-membership/verify.py`
- **Exit code:** `0`
- **Verbatim stdout:**

```text
AST_SELF_AUDIT=PASS nodes=6037
THEOREM1_KU_SEMIRING=PASS m_elems=8 k_elems=8 nw_checked=88
FINITE_SEMIRINGS_S3_S5=PASS hom_checks=74
LEMMA1_SUMMARY_MATRIX_NWA=PASS nested_words=858
LEMMA3_NWA_FTA_BIJECTION=PASS nested_words=186
LEMMA4_ISBOUNDED_EXAMPLES=PASS words=14
PASS
```
