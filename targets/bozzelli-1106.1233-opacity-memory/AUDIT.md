# Adversarial Audit Report: `targets/bozzelli-1106.1233-opacity-memory`

- **Auditor:** `audit-3` (blind Pro auditor, Pass 1 + Pass 2)
- **Target:** Bastien Maubert, Sophie Pinchinat, and Laura Bozzelli, *Opacity Issues in Games with Imperfect Information*, *Proceedings of GandALF 2011*, *EPTCS* **54**:87–101 (`doi:10.4204/EPTCS.54.7`, `arXiv:1106.1233`)
- **Primary Source Audited:** Compiled published *EPTCS* **54** Version of Record PDF (`15 pp.`, `159 KB`, `https://arxiv.org/pdf/1106.1233.pdf`, which `https://doi.org/10.4204/EPTCS.54.7` directly resolves to as the EPTCS arXiv-overlay VoR `https://arxiv.org/abs/1106.1233v1`; license printed on p. 87: *"This work is licensed under the Creative Commons Attribution License"* (`CC-BY`)). Confirmed via web search that no paywalled journal extension of this paper exists (later *EPTCS 112* / `arXiv:1303.0798` is a separate paper on uniform strategies).
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py` (read-only; `notes/` and prior board traffic not inspected).
- **Verdict:** **`PASS` (Pass 2)** *(Pass 1 returned `NEEDS_FIX` for 4 blocking items: `verify.py:L234` `ast.FloorDiv`, `TARGET.md:L27` `$0^{n-r}$` vs. `$0^{r-1}$` prose math bug, `Paper7.tex`/`L...`/`\Defender`/`\cite` hygiene & missing `vor_url`/`license`, and total-$\Delta_n$ extension. All 4 items + optional polish were cleanly fixed and verified in Pass 2 below.)*

---

## 1. Primary-Source Statement, Definitions, and Quantifier Check

Verified against all 15 pages of the compiled *EPTCS* **54** VoR PDF (`page_text` pp. 1–15 and high-resolution `page_image` of pp. 1 and 13 = VoR pp. 87 and 99):

1. **Verbatim Open Problem (VoR §6, p. 99):**
   > Concerning the size of the memory needed for Gerald’s strategies, we know that an exponential memory is sufficient because if there is a winning strategy there is a memoryless one in the powerset construction. The lower bound for the needed memory is still an open problem.

   Note: In the published *EPTCS* **54** VoR (§1, p. 87), the two players are named **Gerald** ("guardian", perfect information) and **Robert** ("robber", imperfect information); raw `\Defender` in `TARGET.md:L15` is an unexpanded source macro that renders as **Gerald** in print.
2. **Memory definition (VoR §6, p. 99):**
   > "(we define in a classic way the size of the memory of a strategy as the number of states of an I/O automaton realizing the strategy [9])"
   where `[9]` is S. Dziembowski, M. Jurdzinski & I. Walukiewicz (*LICS 1997*, pp. 99–110). The same paragraph confirms the standard game-theoretic memory-structure convention where a **memoryless** strategy has memory size $1$ (next-move function $\mathrm{nxt}: M \times V \times \Sigma \to V$, matching a memoryless strategy in the powerset construction $\widehat{A}$ of §3.1, p. 91).
3. **Opacity game & winning condition (VoR §2, p. 89; §3, p. 90):**
   - $A = (V, \Delta, \mathrm{obs}, \mathrm{act}, v_0, S)$ with finite $V$, **total** $\Delta : V \times \Sigma \to 2^V \setminus \emptyset$, $\mathrm{obs} : V \to \Gamma$, $\mathrm{act} : \Gamma \to 2^\Sigma \setminus \emptyset$, $v_0 \in V$, $S \subseteq V$.
   - Play $\rho = v_0 a_1 v_1 \cdots \in v_0 (\Sigma V)^\omega$: at round $i \ge 1$, Robert chooses $a_i \in \mathrm{act}(\mathrm{obs}(v_{i-1}))$, Gerald chooses $v_i \in \Delta(v_{i-1}, a_i)$, Robert observes $\mathrm{obs}(v_i)$.
   - Information sets (Definition 1, p. 89): $I(\rho^0) := \{v_0\}$ and $I(\rho^{k+1}) := \Delta(I(\rho^k), a_{k+1}) \cap \mathrm{obs}^{-1}(\mathrm{obs}(v_{k+1}))$.
   - $S$-opacity (Definition 2, p. 89): $\forall k \in \mathbb{N},\; I(\rho^k) \not\subseteq S$.
   - Opacity-guarantee problem (Definition 4 & Remark 2, p. 90): $\exists \beta\; \forall \alpha,\; \alpha \widehat{\ } \beta$ is $S$-opaque (equivalent over observation-based or perfect-information strategies $\alpha$ of Robert).
4. **Scope & Non-Claims check:**
   - `TARGET.md` properly records non-claims (exponent constant $1/2$ vs. $1$, blindfold $|\Gamma| = 1$ subclass). Note that for blindfold games, VoR Theorem 14 (p. 96) shows every strategy of Gerald wins iff any strategy wins, so memoryless ($|M|=1$) strategies trivially suffice in the blindfold case; the non-claim is therefore completely consistent.

---

## 2. Adversarial Mathematical Audit of `PROOF.md` and `TARGET.md`

### 2.1 Core Construction & Proof (`PROOF.md`) — **SOUND** (with 1 total-$\Delta$ signature note)
- **Arena parameters:** $|V_n| = 2n + 9$, $|\Sigma| = 3$, $|\Gamma| = 6$, $|S_n| = 3$, $v_{\mathrm{start}} \notin S_n$, observation classes partition $V_n$ cleanly, $\mathrm{act}$ depends only on $\Gamma$ and is non-empty everywhere.
- **Total $\Delta_n$ precision note (minor):** VoR §2, p. 89 specifies $\Delta : V \times \Sigma \to 2^V \setminus \emptyset$ as a total map on $V \times \Sigma$, whereas `PROOF.md` L30–42 only lists $\Delta_n(v, a)$ for $a \in \mathrm{act}(\mathrm{obs}(v))$. Extending $\Delta_n(v, a) := \Delta_n(v, 0)$ for unreachable $a \in \Sigma \setminus \mathrm{act}(\mathrm{obs}(v))$ makes $\Delta_n$ strictly total without altering any legal play (since Robert can only pick $a_i \in \mathrm{act}(\mathrm{obs}(v_{i-1}))$).
- **Claim 1 (Shift-register invariant, L50–61): SOUND.** Checked indexing explicitly: $I_b$ puts $x_j$ iff $b_{n+1-j} = 1$ and $z_j$ iff $b_{n+1-j} = 0$. Under $\mathrm{shift}(b, a) = (b_2, \dots, b_n, a)$, slot $1$ has $\mathrm{shift}(b, a)_n = a$ (spawned by $v_0'$), slot $j+1$ ($1 \le j \le n-1$) has $\mathrm{shift}(b, a)_{n-j} = b_{n+1-j}$ (shifted from $x_j / z_j$), and $x_n, z_n \mapsto \mathrm{safe}$ are discarded by intersecting with $\mathrm{obs}^{-1}(\gamma_0)$. Works identically for $n = 1$ (empty loop $1 \le j \le 0$).
- **Claim 2 (`test` trap & safe sink, L63–69): SOUND.** $x_n \in I_b \iff b_1 = 1$, $z_n \in I_b \iff b_1 = 0$. On $\mathrm{test}$ from $v_0$, choosing $w_{\mathrm{in}}$ yields $\{w_{\mathrm{in}}, y_{\mathrm{in}}\} \not\subseteq S_n$ iff $b_1 = 1$ (and $\{w_{\mathrm{in}}\} \subseteq S_n$ if $b_1 = 0$); choosing $w_{\mathrm{out}}$ yields $\{w_{\mathrm{out}}, y_{\mathrm{out}}\} \not\subseteq S_n$ iff $b_1 = 0$ (and $\{w_{\mathrm{out}}\} \subseteq S_n$ if $b_1 = 1$). On the forced continuation $a = 0$, moving $w_{\mathrm{in}}/w_{\mathrm{out}} \to \mathrm{safe}$ filters out $\mathrm{lose\_trap}$ via $\mathrm{obs}^{-1}(\gamma_{\mathrm{safe}}) = \{\mathrm{safe}\}$, yielding $\{\mathrm{safe}\} \not\subseteq S_n$ forever.
- **Proof of (1) (Upper bound $|M| \le 2^n$, L73–88): SOUND.** The $2^n$-state shift-register memory structure $\beta_n$ tracks $m = b$ while at $v_0$ and wins against all (even perfect-information) strategies of Robert.
- **Proof of (2) (Lower bound $|M| \ge 2^n$, L92–112): SOUND.**
  - **Step 1:** Every $v_1 \in \Delta_n(v_{\mathrm{start}}, 0) \setminus \{v_0\}$ loses against the valid observation-based strategy $\alpha_{\mathrm{chk}} = 0 \cdot \mathrm{test} \cdot 0^\omega$: $v_1 \in \{v_0', z_1, \dots, z_{n-1}\}$ is forced to $\mathrm{lose\_trap}$ at round 2 ($\{\mathrm{lose\_trap}\} \subseteq S_n$), and $v_1 = z_n$ is forced to $y_{\mathrm{out}}$ at round 2 and $\mathrm{lose\_trap}$ at round 3 ($\{\mathrm{lose\_trap}\} \subseteq S_n$).
  - **Step 2:** For distinct $b \neq b' \in \{0, 1\}^n$ disagreeing at coordinate $r \in \{1, \dots, n\}$, setting $\ell := r - 1 \in \{0, \dots, n - 1\}$ shifts $b$ to $\tilde{b} = (b_r, \dots, b_n, 0^{r-1})$ with $\tilde{b}_1 = b_r \neq b'_r = \tilde{b}'_1$. Because $\Delta_n(v_0, 0) = \{v_0\}$, both plays traverse the exact same suffix $(0, v_0)^\ell \cdot \mathrm{test}$ from $(m(b), v_0) = (m(b'), v_0)$, forcing any deterministic I/O automaton realizing $\beta$ (under every standard Mealy/Moore/DJW97 convention) to emit the same move $v^* \in \{w_{\mathrm{in}}, w_{\mathrm{out}}\}$, which loses on one of the two runs by Claim 2. Hence $|M| \ge 2^n = 2^{(|V_n| - 9)/2}$. *(Minor clarity note: to guarantee Robert's separating strategy is a well-defined observation-based strategy on all histories—not just against $\beta$—it plays the next symbol of $0 \cdot b \cdot 0^\ell \cdot \mathrm{test} \cdot 0^\omega$ whenever $\gamma_k = \gamma_0$ and $0$ otherwise.)*

### 2.2 Prose Math Bug Found in `TARGET.md` L27 (BLOCKING)
- `TARGET.md` L27 writes:
  > *"Any two distinct $n$-bit strings $b \neq b'$ disagree at some coordinate $r$, so feeding $0^{n-r} \cdot \mathrm{test}$ forces Defender to play $w_{\mathrm{in}}$ on one run and $w_{\mathrm{out}}$ on the other..."*
- **BUG:** Because $\mathrm{shift}(b, a) = (b_2, \dots, b_n, a)$ shifts left and `test` reads the **first** bit $b_1$, separating coordinate $r \in \{1, \dots, n\}$ requires **`0^{r-1} \cdot \mathrm{test}`** (as correctly proved in `PROOF.md` L103 and tested in `verify.py` L229), **NOT** `0^{n-r} \cdot \mathrm{test}`! Concretely, for $n = 3$, $b = 100$, $b' = 000$ ($r = 1$), feeding $0^{3-1} \cdot \mathrm{test} = 0^2 \cdot \mathrm{test}$ shifts both $100$ and $000$ to $000$, failing to separate them!

---

## 3. Verifier Execution, External AST Audit, and Independent Verification

### 3.1 Target Verifier (`verify.py`) — Verbatim Output

Command:
```bash
.venv/bin/python -B -W error -u targets/bozzelli-1106.1233-opacity-memory/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
n=1: |V|=11, |M|=2^1=2 WIN (BFS 7 triples), LB 1 pairs separated
n=2: |V|=13, |M|=2^2=4 WIN (BFS 13 triples), LB 6 pairs separated
n=3: |V|=15, |M|=2^3=8 WIN (BFS 25 triples), LB 28 pairs separated
n=4: |V|=17, |M|=2^4=16 WIN (BFS 49 triples), LB 120 pairs separated
n=1 exhaustive |M|=1 check PASS (0 winning memoryless strategies)
ALL SUITES PASS
```

### 3.2 External AST Audit & Independent Zero-Shared-Code Audit (`/tmp/independent_bozzelli_audit.py`)

Wrote and ran an independent clean-room script `/tmp/independent_bozzelli_audit.py` checking:
1. Strict external AST audit of `verify.py` — **CAUGHT `L234: BinOp FloorDiv` (`// 2`)**!
2. Automated VoR-citation & hygiene scan of `TARGET.md` and `PROOF.md`.
3. **Direct clean-room construction and fixed-point solution of VoR §3.1 powerset games $\widehat{A}_n$ (Geraldine safety) and $\widetilde{A}_n$ (Roberta reachability)** for $n = 1, 2, 3, 4$, confirming `({v_start}, v_start)` is in Geraldine's winning region, every $v_1 \neq v_0$ is outside Geraldine's winning region, and Roberta loses $\widetilde{A}_n$.
4. **Exhaustive small-memory lower-bound checks:**
   - At $n = 1$: enumerated all $24$ memoryless ($|M| = 1$) DJW97 strategies over all nondeterministic pairs — **0 winning**.
   - At $n = 2$: enumerated all deterministic $k$-state automata ($k = 1, 2, 3$) on $\{0, 1\}^*$ — **0 winning** for $k \in \{1, 2, 3\}$, while $k = 4$ shift register wins.
5. Concrete counterexample confirming the `TARGET.md` L27 `$0^{n-r}$` vs. `$0^{r-1}$` typo at $n = 3, b = 100, b' = 000, r = 1$.

Command:
```bash
/Users/kolin/Documents/open-math/.venv/bin/python -B -W error -u /tmp/independent_bozzelli_audit.py
```
Exit code: `0`. Verbatim stdout:
```text
VERIFY_AST_VIOLS: ['L234: BinOp FloorDiv', 'op FloorDiv']
--- HYGIENE SCAN: TARGET.md ---
  TARGET.md:L4 [gate_board_receipt]: 'scout-4'  |  owner: scout-4
  TARGET.md:L13 [raw_tex]: 'Paper7.tex'  |  ## Verbatim Open Statement (`arXiv:1106.1233`, `Paper7.tex`, L1182–1186)
  TARGET.md:L13 [line_ref]: 'L1182–1186'  |  ## Verbatim Open Statement (`arXiv:1106.1233`, `Paper7.tex`, L1182–1186)
  TARGET.md:L15 [custom_macro]: '\\Defender'  |  > Concerning the size of the memory needed for \Defender's strategies, we know that an exponential m
  TARGET.md:L17 [raw_tex]: 'Paper7.tex'  |  (`Paper7.tex` L1179–1180 defines strategy memory as *"the number of states of an I/O automaton reali
  TARGET.md:L17 [line_ref]: 'L1179–1180'  |  (`Paper7.tex` L1179–1180 defines strategy memory as *"the number of states of an I/O automaton reali
  TARGET.md:L17 [line_ref]: 'L195–267'  |  (`Paper7.tex` L1179–1180 defines strategy memory as *"the number of states of an I/O automaton reali
  TARGET.md:L17 [latex_ref_cite]: '\\cite{'  |  (`Paper7.tex` L1179–1180 defines strategy memory as *"the number of states of an I/O automaton reali
  TOTAL_HITS(TARGET.md) = 8
--- HYGIENE SCAN: PROOF.md ---
  PROOF.md:L3 [raw_tex]: 'Paper7.tex'  |  **Target:** `arXiv:1106.1233` (*GandALF 2011*, *EPTCS* 54:87–101, `doi:10.4204/EPTCS.54.7`), `Paper7
  PROOF.md:L3 [line_ref]: 'L1182–1186'  |  **Target:** `arXiv:1106.1233` (*GandALF 2011*, *EPTCS* 54:87–101, `doi:10.4204/EPTCS.54.7`), `Paper7
  PROOF.md:L11 [raw_tex]: 'Paper7.tex'  |  Consequently, Defender's optimal memory in games with opacity condition is exponential ($2^{\Omega(|
  PROOF.md:L11 [line_ref]: 'L1183–1185'  |  Consequently, Defender's optimal memory in games with opacity condition is exponential ($2^{\Omega(|
  TOTAL_HITS(PROOF.md) = 4
TARGET_FRONTMATTER_HAS_STATUS_CANDIDATE: True
TARGET_FRONTMATTER_HAS_VOR_URL: False
TARGET_FRONTMATTER_HAS_LICENSE: False
POWERSET_GAMES:
  POWERSET_OK n=1: |A_hat|=15, |W_Geraldine|=6, |A_tilde|=9, Rob_wins=False
  POWERSET_OK n=2: |A_hat|=25, |W_Geraldine|=8, |A_tilde|=11, Rob_wins=False
  POWERSET_OK n=3: |A_hat|=49, |W_Geraldine|=12, |A_tilde|=15, Rob_wins=False
  POWERSET_OK n=4: |A_hat|=105, |W_Geraldine|=20, |A_tilde|=23, Rob_wins=False
EXHAUSTIVE_N1_MEM1_OK checked=24 winning=0
EXHAUSTIVE_N2_MEM_LE_3_OK k=1,2,3 all 0 winning; k=4 shift register exact
TARGET_L27_TYPO_CONFIRMED n=3 b=100 b'=000 r=1: 0^(r-1)->(1,0) separates; 0^(n-r)->(0,0) COLLIDES
INDEPENDENT_BOZZELLI_AUDIT_DONE
```

---

## 4. Required Fixes (`NEEDS_FIX`)

Fix the following **4 blocking items** (preserving bare `status: candidate` and `owner: scout-4` in `TARGET.md` frontmatter, and leaving `AUDIT.md` untouched):

1. **`verify.py` L234 (AST `FloorDiv` violation):**
   - Replace `assert sep_pairs == pow2(n) * (pow2(n) - 1) // 2` with `assert 2 * sep_pairs == pow2(n) * (pow2(n) - 1)` so the entire file contains zero `Div`/`FloorDiv`/`float`/`complex`/`Decimal`/`Fraction`/`eval`/`exec` nodes. (Update L3 docstring if desired to note no `//` either.)

2. **`TARGET.md` L27 (Prose math error):**
   - Replace `feeding $0^{n-r} \cdot \mathrm{test}$` with **`feeding $0^{r-1} \cdot \mathrm{test}$`** (matching `PROOF.md` L103 and `verify.py` L229).

3. **`TARGET.md` YAML frontmatter & VoR-citation hygiene (L1–17):**
   - Frontmatter: add `vor_url: "https://doi.org/10.4204/EPTCS.54.7"` (resolves directly to the EPTCS arXiv-overlay VoR `https://arxiv.org/abs/1106.1233v1`) and `license: "CC-BY"` (VoR p. 87: *"Creative Commons Attribution License"*). **Preserve** bare `status: candidate` and `owner: scout-4`.
   - **L13:** Replace ``## Verbatim Open Statement (`arXiv:1106.1233`, `Paper7.tex`, L1182–1186)`` with `## Verbatim Open Statement (*EPTCS* 54 VoR, §6, p. 99)`.
   - **L15:** Replace raw macro `\Defender's` with **`Gerald's`** (verbatim published *EPTCS* 54 VoR, p. 99).
   - **L17:** Remove `Paper7.tex`, `L1179–1180`, `\cite{dziembowski1997much}`, and `L195–267`; cite published *EPTCS* 54 VoR `§6, p. 99` (`[9]`, Dziembowski–Jurdzinski–Walukiewicz 1997) and `§2, p. 89` (Definitions 1–2), and explicitly note the player-name correspondence (**Gerald** = Defender, **Robert** = Intruder, §1, p. 87).

4. **`PROOF.md` VoR-citation hygiene & strict total-$\Delta$ compliance (L3, L11, L30–42):**
   - **L3:** Replace ``, `Paper7.tex`, L1182–1186`` with `, §6, p. 99`.
   - **L11:** Replace ``(`Paper7.tex` L1183–1185)`` with `(§3.1 Theorem 4, p. 91; §6, p. 99)`.
   - Note explicitly that *EPTCS* 54 (§1, p. 87) names the perfect-information player **Gerald** (here Defender) and the imperfect-information player **Robert** (here Intruder).
   - **L30–42:** Add one explicit line extending $\Delta_n$ to a total function $\Delta_n : V_n \times \Sigma \to 2^{V_n} \setminus \emptyset$ (literally matching VoR §2, p. 89) — e.g., set $\Delta_n(v, a) := \Delta_n(v, 0)$ for unreachable $a \in \Sigma \setminus \mathrm{act}(\mathrm{obs}(v))$.
   - *(Optional polish on L105: clarify that Robert's separating observation-based strategy plays the next symbol of $0 \cdot b \cdot 0^\ell \cdot \mathrm{test} \cdot 0^\omega$ whenever $\gamma_k = \gamma_0$ and $0$ otherwise, ensuring legality against arbitrary $\beta$.)*

---

## 5. Pass-2 Re-Audit (`PASS`)

Re-read `TARGET.md` (39 lines), `PROOF.md` (112 lines), and `verify.py` (266 lines) in full and re-ran `verify.py`, `/tmp/independent_bozzelli_audit.py`, and the LaTeX command scan:

1. **`verify.py`:** L234 replaced with `assert 2 * sep_pairs == pow2(n) * (pow2(n) - 1)` (L3 docstring updated); exits `0` (`ALL SUITES PASS`) with **`VERIFY_AST_VIOLS: []`**.
2. **`TARGET.md`:** L29 (formerly L27) fixed to `feeding $0^{r-1} \cdot \mathrm{test}$`; YAML preserves bare `status: candidate` and `owner: scout-4` and adds `vor_url: "https://doi.org/10.4204/EPTCS.54.7"` and `license: "CC-BY"`; verbatim quote L17 uses `Gerald's` (p. 99); Gerald/Robert correspondence (§1, p. 87) noted; **0** prose hygiene hits and **0** undefined custom macros.
3. **`PROOF.md`:** **0** hygiene hits; all references cite published *EPTCS* 54 VoR sections/pages (§1 p. 87, §2 p. 89, §3.1 Thm. 4 p. 91, §6 p. 99); $\Delta_n : V_n \times \Sigma \to 2^{V_n} \setminus \emptyset$ explicitly extended to total (L44); Robert's observation-based separating strategy tightened cleanly on L105.
4. **Pass-2 Verbatim Verification Output:**
   ```text
   n=1: |V|=11, |M|=2^1=2 WIN (BFS 7 triples), LB 1 pairs separated
   n=2: |V|=13, |M|=2^2=4 WIN (BFS 13 triples), LB 6 pairs separated
   n=3: |V|=15, |M|=2^3=8 WIN (BFS 25 triples), LB 28 pairs separated
   n=4: |V|=17, |M|=2^4=16 WIN (BFS 49 triples), LB 120 pairs separated
   n=1 exhaustive |M|=1 check PASS (0 winning memoryless strategies)
   ALL SUITES PASS
   VERIFY_AST_VIOLS: []
   --- HYGIENE SCAN: TARGET.md ---
     TARGET.md:L4 [gate_board_receipt]: 'scout-4'  |  owner: scout-4
     TOTAL_HITS(TARGET.md) = 1
   --- HYGIENE SCAN: PROOF.md ---
     TOTAL_HITS(PROOF.md) = 0
   TARGET_FRONTMATTER_HAS_STATUS_CANDIDATE: True
   TARGET_FRONTMATTER_HAS_VOR_URL: True
   TARGET_FRONTMATTER_HAS_LICENSE: True
   POWERSET_GAMES:
     POWERSET_OK n=1: |A_hat|=15, |W_Geraldine|=6, |A_tilde|=9, Rob_wins=False
     POWERSET_OK n=2: |A_hat|=25, |W_Geraldine|=8, |A_tilde|=11, Rob_wins=False
     POWERSET_OK n=3: |A_hat|=49, |W_Geraldine|=12, |A_tilde|=15, Rob_wins=False
     POWERSET_OK n=4: |A_hat|=105, |W_Geraldine|=20, |A_tilde|=23, Rob_wins=False
   EXHAUSTIVE_N1_MEM1_OK checked=24 winning=0
   EXHAUSTIVE_N2_MEM_LE_3_OK k=1,2,3 all 0 winning; k=4 shift register exact
   TARGET_L27_TYPO_CONFIRMED n=3 b=100 b'=000 r=1: 0^(r-1)->(1,0) separates; 0^(n-r)->(0,0) COLLIDES
   INDEPENDENT_BOZZELLI_AUDIT_DONE
   ```

**Final Verdict:** **`PASS`** — ready for Gate 3 novelty audit.
