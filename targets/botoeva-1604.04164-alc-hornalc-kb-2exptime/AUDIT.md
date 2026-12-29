# Blind Pro R1 Audit: `targets/botoeva-1604.04164-alc-hornalc-kb-2exptime`

- **Auditor:** `audit-3` (independent blind Pro R1; `notes/` and prior board messages about this target were NOT read).
- **Date:** `2026-12-28`
- **Target:** Elena Botoeva, Carsten Lutz, Vladislav Ryzhikov, Frank Wolter, and Michael Zakharyaschev, *Query-Based Entailment and Inseparability for $\mathcal{ALC}$ Ontologies (Full Version)*, `arXiv:1604.04164v2` (`cs.LO`, v1 `2016-04-14`, v2 `2016-08-04`; *IJCAI 2016*), Figure `\ref{table:kb}` (`\ALC to \hALC`, `CQ`/`UCQ` cell: `≤ 2\ExpTime` in extended version L35–48, `?` in short version L73–86).
- **Verdict:** **PASS** (`0` blocking issues, `4` minor strictly non-blocking editorial/coverage nits `N1`–`N4`).
- **Verification Label:** `"written proof, internally audited"`

---

## 1. Audited Artifact SHA-256 Digests

| File | SHA-256 |
|---|---|
| `targets/botoeva-1604.04164-alc-hornalc-kb-2exptime/TARGET.md` | `91ad2ac19da7fcd4b4d8f0eefb7549b7a92e9b0a0454453fe4b661257d6a3ba4` |
| `targets/botoeva-1604.04164-alc-hornalc-kb-2exptime/PROOF.md` | `01292206bf6b01c0cf9e0105ee19dd56707c07f2357fbfcac9e1802f919b8ae8` |
| `targets/botoeva-1604.04164-alc-hornalc-kb-2exptime/verify.py` | `8f539da8117341b9c59e36307dc7df9a276ca5bccfb65b492228808a8b0b67f5` |
| `tools/.arxiv_cache/eprint/1604.04164v2.src` | `71b44c7a8ba710a02a81e9b13530a0cbc366a218fcebad18540b92bd6ec88235` |
| `tools/.arxiv_cache/eprint/1902.00014.src` | `84d3a44a46310f541cf748a595607bbe0f340a7ec812f533420bcfeacf9a368e` |

---

## 2. Primary Source Fidelity (`1604.04164v2` & `1902.00014`) — PASS

Both `1604.04164v2.src` and the journal version `1902.00014.src` (*Artif. Intell.* **272**:1–51, 2019) were unpacked and inspected directly:

1. **Verbatim Table Quote (`TARGET.md` L17–32 vs `1604.04164v2/1-mainbody.tex` L35–48):** Exact character-for-character match (`True`). Confirmed extended version Figure `\ref{table:kb}` lists `≤ 2\ExpTime` for `\ALC to \hALC`, `CQ`/`UCQ`, and the IJCAI 2016 short branch (`1-mainbody.tex` L73–86) lists `?`.
2. **Journal Version Gap Confirmed (`1902.00014`):**
   - `1-introduction.tex` Table 1 drops the `Horn-ALC` columns (`ALC and EL` is listed as `in 2ExpTime`).
   - `1-introduction.tex` L290–292 asserts in prose that `(r)CQ`/`(r)UCQ` entailment of `Horn-ALC` KBs by `ALC` KBs is `2ExpTime`-complete without supplying any proof.
   - Inspected `5-ucq-kbs.tex` L750–1350, `7-horn-tboxes.tex`, and `appendix.tex` / `appendix-2.tex` of both `1604.04164v2` and `1902.00014`: the KB `2ExpTime` lower bound in `5-ucq-kbs.tex` uses heavy non-Horn disjunctions `⊔` in $\mathcal{T}_2$ (L884–1250), and `7-horn-tboxes.tex` / `appendix-2.tex` prove TBox `2ExpTime` lower bounds only (`Horn-ALC` and `ELI` TBoxes). No `ALC`-to-`Horn-ALC` KB `2EXPTIME`-hardness proof exists in either paper.
3. **Definitions & Theorems Verified:**
   - **$\mathrm{Horn}\text{-}\mathcal{ALC}$ syntax** (`1902.00014/2-preliminaries.tex` L89–91; normal form `7-horn-tboxes.tex` L15–16): no positive `C ⊔ D`, no negative `¬C` or `∀ R. C`. Our $\mathcal{T}_2$ uses only `A_1 ⊓ ... ⊓ A_r ⊑ B`, `... ⊑ ∃ R. B`, `... ⊑ ∀ R. B` (zero `¬`, `⊔`, `⊥`, or negative `∀`) — pure positive $\mathrm{Horn}\text{-}\mathcal{ALC}$.
   - **Boolean / disconnected CQs** (`1604.04164v2/1-mainbody.tex` L330–340 & Example `\ref{ex:ex1}` L380): $\Sigma$-CQs explicitly include Boolean CQs ($\vec{x} = \emptyset$) and queries disconnected from $\mathrm{ind}(\mathcal{K})$ via non-$\Sigma$ roles (`S ∉ Σ`).
   - **Theorems `\ref{UCQtoCQ}` (L457), `\ref{crit:KB}` (L510), `\ref{thm:ucq}` (L814):** all citations match `1604.04164v2/1-mainbody.tex` verbatim.
4. **Completeness & Honest Scope (`CHARTER.md` L15):** Completely settles the `\ALC to \hALC`, `CQ`/`UCQ` KB query entailment cell (`2EXPTIME`-complete, matching the `2EXPTIME` upper bound, for both unrestricted and finite-model entailment, with consistent KBs and shared single-assertion ABox $\mathcal{A}_1 = \mathcal{A}_2 = \{\mathrm{Init}(a)\}$). Honestly discloses that the separate `rCQ`/`rUCQ` row (`\ALC to \hALC`) and the `ALC and EL` column of `1902.00014` Table 1 are not addressed.

---

## 3. Adversarial Mathematical Audit of `PROOF.md` — PASS

1. **Section 1 (Upper bound, `CQ`/`UCQ` coincidence, finite-$\mathcal{I}_{\mathcal{K}_2}$ homomorphism criterion):** Sound. Both the citation of Theorems `\ref{thm:ucq}`, `\ref{UCQtoCQ}`, `\ref{crit:KB}`(1) and the direct self-contained proof for finite $\mathcal{I}_{\mathcal{K}_2}$ hold verbatim (for our $\mathcal{I}_{\mathcal{K}_2}$, `a` carries no $\Sigma$-assertions and no $\Sigma$-edges, so the canonical query of $\mathcal{D}$ is literally a Boolean $\Sigma$-CQ).
2. **Section 2.1 & Lemma 1 (Clock bound):** Verified $m = \max(p(n), \lceil \log_2(\max(n+1, |Q|)) \rceil, 1)$ gives $2^m \ge n + 1, |Q|$ and $2^m \ge 2$, and $B = 4|\Gamma| \ge 4$. Since $m < 2^m$ for all $m \ge 1$, $|Q| \cdot 2^m \cdot |\Gamma|^{2^m} \le (2^m)^2 |\Gamma|^{2^m} < (2^{2^m})^2 |\Gamma|^{2^m} = (4|\Gamma|)^{2^m} = B^{2^m}$. A minimal-height accepting computation tree repeats no configuration on any root-to-leaf path, so every path has at most $B^{2^m} - 1$ configurations (at most $B^{2^m} - 2 < B^{2^m} - 1$ transitions).
3. **Section 2.3 ($\mathcal{T}_2$ and $\mathcal{I}_{\mathcal{K}_2}$):** Verified the $(m+1)$-bit counter $D^\ell$ starts at $0$ (`Dbar^ℓ_0 .. Dbar^ℓ_m`), increments deterministically along `R`, halts at the first state with $D^\ell_m = 1 \land D^\ell_0 = 1$ (value $2^m + 1$, distinct bits since $m \ge 1$), and asserts $B_{\alpha_\ell}$ solely at $s = 2^m + 1$. Canonical model $\mathcal{I}_{\mathcal{K}_2}$ is finite of exact size $2 + k(2^m + 2)$ with $S \notin \Sigma$, reducing $\Sigma$-homomorphism $\mathcal{I}_{\mathcal{K}_2} \to \mathcal{I}_1$ fixing $a$ to $\Sigma$-homomorphism $\mathcal{D} \to \mathcal{I}_1$.
4. **Section 2.4–2.5 ($\mathcal{T}_1$ groups `(A)`–`(G)` & polynomial size):**
   - Checked every axiom group `(A)`–`(G)` adversarially for missing disjointness axioms, multiple `Cell` successors, extra label injections, and cyclic/infinite models:
     - Even though `CurNoHead`, `CurHead_{q,\sigma}`, and `EndHead_{q,\sigma}` are not explicitly listed in `(B)`'s pairwise disjointness rules, group `(F)` unconditionally kills 0-head configs (`Cell ⊓ LastPos ⊓ NoHead ⊓ CurNoHead ⊑ ⊥`), 2-head configs (`Cell ⊓ SawHead_{q,\sigma} ⊓ CurHead_{q',\sigma'} ⊑ ⊥`), and rejecting states (`CurHead_{q_r,\sigma}` / `EndHead_{q_r,\sigma}`), and forces `EndHead_{q,\sigma}` at `LastPos` for the unique true head regardless of any extra `CurNoHead`/`CurHead`/`EndHead` labels added.
     - Group `(C)` guarantees every `y_j` ($0 \le j \le 2^m - 1$) has a `Gen` `R`-predecessor (`a`, `m`, or `y_{j-1}`) with $k-1$ complement chains $V_\ell$ ($\ell \ne i$).
     - Group `(D)` enforces exact `P = 0 .. 2^m - 1` binary increment and `InitCfg` propagation/initialization.
     - Group `(E)` enforces exact base-$B$ clock increment `clk(y') = clk(y) + 1 <= B^{2^m} - 1` with overflow forbidden (`Carry_1 ⊓ PrevClk_{B-1} ⊓ LastPos ⊑ ⊥`), guaranteeing finite unfolding depth even in arbitrary infinite or cyclic models $\mathcal{I}_1$.
     - Group `(G)` enforces exact 3-cell local transition fidelity with `Left`/`Right`/`wall` propagation and boundary-overflow bans (`d = L ∧ x = wall`, `d = R ∧ z = wall`).
   - Size analysis (`PROOF.md` L189): confirmed that **both** axiom count and total symbol occurrences satisfy $|\mathcal{T}_2| = O(m^2)$ and $|\mathcal{T}_1| = O(m^2 + n m) = \mathrm{poly}(n)$ (since the $m+1$ carry-flip CIs have lengths $O(i)$ summing to $O(m^2)$, while the $\binom{m+1}{2}$ keep CIs each have $O(1)$ length).
5. **Section 3 (Consistency, Soundness Claim 1, Completeness Claim 2, Finite-Model Entailment):**
   - Consistency (`\mathcal{I}_0` via `Fail` branch): verified every CI of `(A)`–`(G)` holds in $\mathcal{I}_0$.
   - Soundness (Claim 1): verified all possible $h(u)$ images (`Gen`, `Cell ⊓ LastPos`, gadget nodes) and all `R`-paths of length $2^m + 1$ from $c_{v, j}$ (entering a gadget at $t \ge 1$ terminates at $s = 2^m + 1 - t \le 2^m$ with no $B$-concept; staying in `Cell ∪ Mid` either terminates early at a leaf or lands at $c_{v', j}$ with $\beta(v', j) = \alpha(v, j) = \alpha_i$, hence $c_{v', j} \notin B_{\alpha_i}^{\mathcal{I}_1}$).
   - Completeness (Claim 2 & tree extraction): verified Claim 2 holds in arbitrary (possibly cyclic/infinite/non-forest) models since $\Sigma$-homomorphisms need not be injective; strictly increasing bounded clock $0 \le \mathrm{clk} \le B^{2^m} - 1$ forces the unfolded accepting computation tree $T$ to be finite.
   - Finite-model entailment: holds verbatim since $\mathcal{I}_1$ in Section 3.2 is finite and every finite model is a model in Section 3.3.

### Minor Non-Blocking Nits (0 blocking)

- **N1 (`PROOF.md` L133):** Pairwise disjointness list writes `\{\mathrm{Plan}_{q',\tau,d}\}` instead of `\{\mathrm{Plan}_{q',\sigma',d}\}` (or `\{\mathrm{Plan}_\tau\}` with $\tau = (q', \sigma', d)$ as used everywhere else).
- **N2 (`PROOF.md` L206):** Soundness Step 4 describes `Left_x` / `Right_y` as "tape content of cell $j \mp 1$ in $\mathrm{parent}_T(v)$" without adding "(or $\square$ for $v = v_{\mathrm{root}}$)", though L204 already defines $\beta(v_{\mathrm{root}}, j) = (\square, 0)$ and `verify.py` L770–771 sets `p_tape = [("S", blank)] * two_m` at the root.
- **N3 (`PROOF.md` L24):** Direct finite-$\mathcal{I}_{\mathcal{K}_2}$ remark says *"Boolean $\Sigma$-CQ ... with $a$ as answer variable [or unquantified constant; equivalently, $q(x)$ with answer variable $x$ mapped to $a$]"*; in our construction `a` has no $\Sigma$-assertions/roles so the canonical CQ of $\mathcal{D}$ is literally a Boolean $\Sigma$-CQ, while the bracketed unary $q(x)$ handles the general case.
- **N4 (`verify.py` Suite 3 input length):** `verify.py` only tests `word = ["0"]` (`len(word) = 1`), leaving `for j in range(1, len(word)):` at L342 unexercised; verified below in clean-room check with `word = ["1", "0", "1"]` (`n = 3, m = 2`).

---

## 4. Verification Execution, AST Audit & Clean-Room Adversarial Tests — PASS

### 4.1 Verbatim `verify.py` Execution

Command:
```bash
.venv/bin/python -B -W error -u targets/botoeva-1604.04164-alc-hornalc-kb-2exptime/verify.py
```
Exit code: `0` (`stderr` empty, `11s`). Verbatim `stdout`:
```text
PASS suite_0_ast_audit AST_BAD: []
PASS suite_1_syntax_and_scaling sizes=[(1, 24816, 1121, 161), (2, 25381, 1681, 161), (3, 26108, 2401, 161), (4, 26997, 3281, 161)]
PASS suite_2_canonical_k2 tested=[(m=1,B=8),(m=1,B=2),(m=2,B=2)]
PASS suite_3_consistency_and_soundness nodes=(2540,1844,91)
PASS suite_4_defects_and_local_violations defects_checked=12 local_traps_rejected=7
ALL SUITES PASS
```

### 4.2 Independent External AST Audit

- `lines = 1136`, `nodes = 10682`, `imps = ['ast', 'pathlib', 'sys']`, `froms = ['__future__.annotations']`.
- `bops = ['Add', 'BitAnd', 'BitOr', 'LShift', 'Mult', 'RShift', 'Sub']`, `aops = ['Add', 'Sub']`, `uops = ['Not']`, `fconsts = []`.
- Zero float/complex constants, zero `Div`/`FloorDiv`/`Pow`/`Mod`, zero `eval`/`exec`, zero vacuities.

### 4.3 Clean-Room Adversarial Tests

Executed an independent adversarial Python harness against the constructed KBs confirming:
1. **Multi-character input (`w = "101"`, $n = 3, m = 2, B = 2$):** exercises `range(1, len(word))` in `(D)`; $\mathcal{I}_1 \models \mathcal{K}_1$ and exact search confirms no $\Sigma$-homomorphism $\mathcal{D} \to \mathcal{I}_1$.
2. **Genuine full-model $A'_\beta$ copying defect** (not merely adding $B_{\beta_{\mathrm{true}}}$, but genuinely mutating $A'$, $A$, `PrevTape`, `CurTape`, $B$-markers, neighbor `Right`, and complement gadgets at leaf `(0,0)` cell `3`): remains a valid model of $\mathcal{K}_1$ and triggers an explicitly verified $\Sigma$-homomorphism $\mathcal{D} \to \mathcal{I}_1$.
3. **Cheating label-injection attacks** on a rejecting ATM (injecting extra `CurHead_qa_0`, `CurNoHead`, or `EndHead_qa_0` at root/child cells, or dropping `Mid` with `EndHead_qa_0`): every attack is rejected by $\mathcal{T}_1$.
4. **Cyclic model clock attacks** (wiring a `Mid` successor back to root cell `0` or non-root cell `0` with full complement gadgets attached): root cycle is rejected by $\mathcal{T}_1$ (`InitCfg` vs `¬InitCfg`), and non-root cycle immediately triggers an explicitly verified $\Sigma$-homomorphism $\mathcal{D} \to \mathcal{I}_1$ via the clock mismatch!
