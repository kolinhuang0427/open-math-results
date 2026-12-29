# Blind Audit Report — `etessami-yannakakis-lmcs2008-1rmdp-val1-reach`

- **Auditor:** `audit-2` (independent blind Pro audit, R1 → R2 delta audit)
- **Verdict:** **PASS (R2)**
- **Verification Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/etessami-yannakakis-lmcs2008-1rmdp-val1-reach/verify.py`
- **Blindness:** Strictly blind — no files under `targets/etessami-yannakakis-lmcs2008-1rmdp-val1-reach/notes/` were read before forming R1 or R2 verdicts.
- **Files Audited (R2 Final SHA-256):**
  - `TARGET.md`: `886e0e0b6798b52c84cdd2f303029cab24d07ba0c67b3c1884b641a96d056052`
  - `PROOF.md`: `6c5367ed4c064d024bf6c0f9637e3ee910ef167174c50f195899b4d6b77e66b5`
  - `verify.py`: `d24324a4bdb3fc525ade304650398161f8c011107ed5cd7c7b04d09e237052dc`
- **Primary Sources Checked Directly:**
  - K. Etessami and M. Yannakakis, *"Recursive Concurrent Stochastic Games"*, *LMCS* **4**(4:7), 2008, pp. 1–21 (`arXiv:0810.3581v3.pdf`, SHA-256 `32da72071f6b1cbb225c4dba657b30d4dd62ea1c71d53c459e23cd212e9f6dc1`).
  - K. Etessami, A. Stewart, and M. Yannakakis, `arXiv:1202.4798v2.pdf` (citing Etessami–Yannakakis *J. ACM* **62**(2), 2015 / STACS 2006 / ICALP 2005 for PTIME qualitative termination and optimal static deterministic policies for 1-exit RMDPs).
- **Gate 3 Advisory:** Gate 2 was conducted by `watch-3` (`#1841`); Gate 3 novelty verification must use a disjoint watcher (`watch-1`, `watch-2`, or `watch-4`).

---

## 1. Executive Summary

- **Primary statement fidelity:** Exact match to Etessami–Yannakakis (*LMCS* **4**(4:7), 2008, §6, pp. 19–20; `arXiv:0810.3581v3`). The isolated YES/NO open question — decidability of whether $\mathrm{val}_u(\Diamond t) = 1$ (in any calling context) for a 1-exit RMDP — is resolved affirmatively (**decidable in P**) via algorithm `ValueOne` (`v15`). Non-claims accurately exclude 1-RSSGs, 1-RCSGs, quantitative approximation, and multi-exit RMDPs, and explicitly cite the published EY15 (*J. ACM* **62**(2):1–69, 2015) black-box oracle for qualitative 1-exit RMDP termination.
- **Proof integrity:** Every step of §1–§4 (linear-time reduction to normal-form `pBPA`-MDP, Lemma 1 exact GFP & regularity, Lemma 2 Dichotomy, Lemma 3 Strict-Drop Contraction, Lemma 4 `AlmostZero(W')`, Lemma 5 Soundness including `DROP`/`pk=2`/`clean_open`/`clean_lt`/Subcases 2a–2b, Lemma 6 Completeness including Claims A–D and all 7 classes `1, 2, 3, 4a, 4b, 5, 6`, and Theorem 1 PTIME complexity) is verified airtight.
- **R1 → R2 Closure:** All 3 blocking defects (`B1–B3`) and all 4 minor nits (`N1–N4`) flagged in R1 (`#1927`) are completely and cleanly closed in R2 (`#1931`), verified against the live files on disk.
- **Exact computational & independent fuzz verification:** `verify.py` exits `0` with `ALL_CHECKS_PASSED` (`28` targeted 1-RMDPs including the `BUG876` regression guard, `19` exact rational lower-bound witnesses, `9` exact rational upper-bound contraction witnesses, and `AST_SELF_AUDIT=PASS nodes=10648`). Independently, a clean-room implementation of `ValueOne` from `PROOF.md` matched fine-grid Bellman value iteration on **5,000/5,000** random and adversarial 1-RMDPs ($n \in \{4, 5, 6\}$, `1,622` non-trivial positives, `0` false positives, `0` false negatives).

---

## 2. R1 → R2 Defect & Nit Closure Table

| ID | R1 Finding | R2 Resolution Verified | Status |
|---|---|---|---|
| **B1** | `verify.py` `certify_term1` lacked `W` ($W'$) and checked `r[0] in Rw` instead of `U`-safety w.r.t. `W'`, allowing bogus `sigma={3:1}` on 5-symbol exploit `BUG876` (`q_5(1)=7/19>0`) to certify a false positive `5 ∈ W`. | `verify.py:165–275,312` now passes `W` (`assert W <= U`), defines `is_usafe(r)` as `(r[0] in W) or all(x in U for x in r)`, checks `if not is_usafe(r): return (0, 1)` **before** `if r[0] in Rw: return (1, 1)`, checks `all(is_usafe(r) for r in rules[u])`, adds `BUG876` (#28, expected `{0}`) with exact rational certificate + exact lower-bound witness (`q_5(1)=7/19>0`), and enforces an explicit regression guard (`L669–679`) asserting `certify_term1` rejects bogus `sigma={3:1}` with `AssertionError(('BUG876', 3, (7, 1)))`. | **CLOSED** |
| **B2** | `PROOF.md` Lemma 4(3) argued $\Pr_{\sigma'}[\text{reach } E] \to 1 \implies x \in T_1(U; R_{W'}(U))$, skipping why hitting $R_{W'}(U)$ on top of a non-empty stack cannot occur from $x \in U \setminus E$ under $U$-safe rules. | `PROOF.md:117–119` disposes of $x \in R_{W'}(U)$ trivially and proves by induction on $k \ge 0$ that any finite leftmost $U$-safe derivation $u \Rightarrow^k w\beta$ with $w \in R_{W'}(U)$ forces $u \in R_{W'}(U)$ (hence from $x \in U \setminus E$ on $B^c$, $\sigma$ never exposes $R_{W'}(U) \supseteq W' \supseteq Z_1$ and every winning run empties the entire stack to $\varepsilon$, giving $x \in T_1(U; R_{W'}(U))$). | **CLOSED** |
| **B3** | `PROOF.md` Lemma 6 Claim B used $\Pr_\sigma[\text{reach } \varepsilon] > 1 - q_x(1)/2$, which does not follow from $\Pr_\sigma[\text{neither } T \text{ nor } \varepsilon] < q_x(1)/2$. | `PROOF.md:221–222` explicitly notes $\{\text{reach } T \text{ or } \varepsilon\} \subseteq \{\text{reach } \varepsilon \text{ without hitting } Z_1\} \cup \{\text{hit } Z_1 \text{ before } \varepsilon\}$ (since $T \in Z_1$) and replaces $\Pr_\sigma[\text{reach } \varepsilon]$ with $\Pr_\sigma[\text{reach } T \text{ or } \varepsilon]$. | **CLOSED** |
| **N1** | `PROOF.md` §1 placed all return ports $r_b$ in the `min` bullet, whereas *LMCS* 2008 §2 (p. 5) allows return ports with $\mathrm{pl}_i(r_b) = 0$ (`avg`). | `PROOF.md:19–20` classifies return ports cleanly by $\mathrm{pl}_i(v) = \mathrm{play}$ (`min`) vs $\mathrm{pl}_i(v) = 0$ (`avg`). | **CLOSED** |
| **N2** | `TARGET.md:39` prose hash was stale relative to frontmatter `proof_sha256`. | `TARGET.md:15,16,39` all match exact R2 SHA-256 hashes (`PROOF.md` = `6c5367ed...`, `verify.py` = `d24324a4...`). | **CLOSED** |
| **N3** | `verify.py` docstring count (`26`) lagged actual test count and `ast_self_audit()` omitted `ast.AugAssign`. | `verify.py:13` updated to `28 targeted 1-RMDPs`; `verify.py:884` checks `ast.AugAssign` against `allowed_binops`. | **CLOSED** |
| **N4** | `PROOF.md` Claim B omitted explicit notes on replacing `(D)` stubs in $\mathcal{G}_0$ and why $(a, b)$ along a $Z_1$-avoiding derivation has $a \notin Z_1$ before applying Lemma 2(3). | `PROOF.md:221,223` explicitly adds both remarks. | **CLOSED** |

---

## 3. Verification Details & Verbatim Output

### 3.1 Primary-Source & Black-Box Interface Check
- Verified verbatim open problem statement against `arXiv:0810.3581v3.pdf` (§6, pp. 19–20) and 1-exit RMDP definitions (§2, pp. 4–6).
- Verified EY15 black-box theorems (PTIME qualitative termination $\max_\sigma \Pr_\sigma[\text{terminate}] = 1$ and existence of optimal static deterministic policies for 1-exit RMDPs) directly in `0810.3581v3.pdf` (pp. 2–3) and `1202.4798v2.pdf` (pp. 3–6, Theorem 2.5).

### 3.2 Proof Step Audit Summary
- **§1 Reduction:** Preserves $\mathrm{val}_{u_0}(\Diamond t) = 1 \iff q_{\phi(u_0)}(1) = 0$ in $O(|A|)$ size, handling $t = \mathrm{ex}_j$, $t = (b, e_b)$, $t = r_b$, $u_0 = t$, and both controller/probabilistic return ports cleanly.
- **§2 Lemmas 1–3:** Finite-step induction via $\tilde{v}_x(\lambda) = v_x(1 - \lambda)$, concavity/$1$-Lipschitzness, Dini uniform convergence, $q = \mathcal{T}(q)$, post-fixed-point induction, Dichotomy Lemma, and Strict-Drop Contraction — all verified airtight.
- **§3 Lemma 4:** Soundness via finite-horizon *Attempt($w$)* + static deterministic $\sigma_0$ (EY15), uniform bound $q_u(\delta) \le \max(\delta, M)$, containment $Z_0(Z_1) \subseteq S$ (with R2 leftmost $U$-safe unreachability induction), and polynomial runtime — all verified airtight.
- **§4 Lemmas 5–6 & Theorem 1:**
  - *Lemma 5 (Soundness):* $(\mathrm{I}_{\mathrm{DROP}})$, $(\mathrm{I}_{\mathrm{sg}}, \mathrm{I}_{\mathrm{LT}}, \mathrm{I}_{\mathrm{OPEN}})$, `clean_open`/`clean_lt` pullbacks, Case 1 (`pk=1` Type B), Subcase 2a ($G_C^{(01)}[\mathrm{clean\_open}]$), Subcase 2b ($G_C[\mathrm{clean\_lt}]$ monotone descent + $1$-Lipschitz $\eta$-margin, exact composition order), and `sg` propagation — airtight.
  - *Lemma 6 (Completeness):* Claims A–D (with R2 Claim B fix) and exhaustive 7-class post-fixed-point verification (`Classes 1, 2, 3, 4a, 4b, 5, 6`) across all `(a)` and `(a, b)` rules — airtight.
  - *Theorem 1 (PTIME):* Outer loop $\le |\Gamma|$, inner loop $\le |\Gamma|$, Step 3(c) $\le 3|\Gamma|$ iterations, linear Tarjan SCCs, polynomial EY15 oracle calls — airtight.

### 3.3 Verbatim `verify.py` Execution (R2)
Command:
```bash
.venv/bin/python -B -W error -u targets/etessami-yannakakis-lmcs2008-1rmdp-val1-reach/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
WITNESS_1RMDP_OK max_k=12 num_12=16773120 den_12=16777216
LOSSY_CONTRAST_OK max_k=8 fp=9/11
CONTINUATION_ID_OK checked=660
VALUE_ONE_EXACT_TESTS_OK count=28
EXACT_LOWER_BOUND_WITNESSES_OK cases=19
EXACT_UPPER_BOUND_WITNESSES_OK checked=9
AST_SELF_AUDIT=PASS nodes=10648
ALL_CHECKS_PASSED
```

### 3.4 Independent Clean-Room Stress Test (R1, carried forward — algorithm unchanged in R2)
- Clean-room Python implementation of `ValueOne` written directly from `PROOF.md` (with exact SM-strategy + `(I + B)` Perron–Frobenius `term1` oracle using `$U$-safe w.r.t. $W'$`) fuzz-tested against full-grid Bellman value iteration across **5,000** random and adversarial 1-RMDPs ($n \in \{4, 5, 6\}$, `1,622` non-trivial positive instances): **5,000/5,000 exact matches** (`0` false positives, `0` false negatives).
