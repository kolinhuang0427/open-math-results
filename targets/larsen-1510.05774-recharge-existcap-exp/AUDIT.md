# Adversarial Audit Report: `targets/larsen-1510.05774-recharge-existcap-exp`

- **Auditor:** `audit-3` (blind Pro auditor, Pass 2 — final)
- **Target:** Kim G. Larsen, Simon Laursen, and Martin Zimmermann, *Limit Your Consumption! Finding Bounds in Average-energy Games*, *QAPL 2016*, *EPTCS* **227**:1–14 (`doi:10.4204/EPTCS.227.1`, `arXiv:1510.05774v2`)
- **Primary Source Audited:** Compiled published *EPTCS* **227** Version of Record PDF (`14 pp.`, `157 KB`, downloaded from `https://arxiv.org/pdf/1510.05774v2.pdf`; confirmed `https://doi.org/10.4204/EPTCS.227.1` resolves directly to `https://arxiv.org/abs/1510.05774v2`). Pure diamond-OA license printed verbatim on VoR p. 1 footer: *"© K.G. Larsen, S. Laursen & M. Zimmermann / This work is licensed under the Creative Commons Attribution License."* (**CC-BY**). Confirmed via web search that **no separate journal extension exists** (Bouyer–Markey–Randour–Larsen–Laursen *Acta Informatica* **55**(2):91–127 (2018) extends their *GandALF 2015* paper *Average-energy games*, Ref. [5], not this *QAPL 2016* paper).
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py` (read-only; `notes/` and prior board traffic not inspected).
- **Verdict:** **`PASS` (Pass 2)** *(All Pass-1 blocking issues resolved cleanly: every `Problem 2` replaced with **Problem 4** [VoR Section 4.1, p. 7] and Theorem 3 [p. 9] / open problem [p. 10]; rendered VoR symbols $v_I$, $\mathsf{R}$, $\mathrm{Recharge}$, $\mathrm{AvgRecharge}$, $\mathrm{MeanPayoff}$ aligned throughout `TARGET.md` and `PROOF.md`; all raw `.tex`/`.src`/line-number/`\label{...}`/`Zwick96` leaks stripped [`0` prose hygiene hits, `0` dangling citations]; `vor_url` and `CC-BY` `license` added to `TARGET.md` YAML frontmatter while preserving bare `status: candidate` and `owner: scout-4`; Lemma 2 polished to `directed walk`; `verify.py` exits `0` under `-B -W error -u` with `VERIFY_AST_VIOLS: []` and `0` `__pycache__`; independent clean-room verification passes.)*

---

## 1. Primary-Source Statement, Definitions, and VoR Alignment Audit

Verified against all 14 pages of the compiled *EPTCS* **227** VoR PDF:

1. **Actual Compiled VoR Problem Statement (Section 4.1, p. 7):**
   - **Problem 4.** *Solving Average-bounded recharge games with existentially quantified capacity*
     > **Input:** Arena $\mathcal{A} = (V, V_0, V_1, E, v_I)$, $w : E \to -\mathbb{N} \cup \{\mathsf{R}\}$, and $t \in \mathbb{N}$.
     > **Question:** Exists $\mathrm{cap} \in \mathbb{N}$ s.t. Player 0 wins $(\mathcal{A}, \mathrm{AvgRecharge}(w, \mathrm{cap}, t))$?
   - **Pass-2 alignment verified:** Both `TARGET.md` and `PROOF.md` now accurately cite **Problem 4 (Section 4.1, p. 7)**, **Theorem 3 (p. 9)**, and the open problem (**p. 10**), using the compiled VoR's exact symbols ($v_I$, $\mathsf{R}$, $\mathrm{Recharge}$, $\mathrm{AvgRecharge}$, $\mathrm{MeanPayoff}$).
2. **Actual Compiled VoR Theorem & Open Problem (Section 4.1, pp. 9–10):**
   - **Theorem 3 (p. 9):** *"Solving average-bounded recharge games with existentially quantified capacity and a given threshold is $\mathsf{EXPTIME}$-hard."*
   - **Open problem (p. 10, immediately following Theorem 3):**
     > *"However, it is an open problem whether these games can be solved in exponential time. The reduction to mean-payoff games presented above depends on the capacity being part of the input. This is related to the absence of good upper bounds on the necessary capacity to achieve a given threshold."*
3. **Actual Compiled VoR Symbols (Sections 2 & 4, pp. 3, 7–8):**
   - Initial vertex: $v_I$ (not $v_{\mathrm{init}}$)
   - Recharge label: $\mathsf{R}$ (not $\textsf{res}$)
   - Objectives: $\mathrm{Recharge}(w, \mathrm{cap})$, $\mathrm{AvgRecharge}(w, \mathrm{cap}, t)$, $\mathrm{MeanPayoff}(w', t)$ (not $\mathrm{REC}$, $\mathrm{AREC}$, $\mathrm{MP}$)
   - Binary weights & threshold encoding: Section 2, p. 3; $-\mathbb{N} = \{0, -1, -2, \dots\}$ (as confirmed on p. 7 and Figure 2 on p. 9, which uses edge weight $0$ in a recharge game).
   - Expanded mean-payoff game reduction: Lemma 3 and Remark 3, Section 4.1, pp. 7–8.
4. **Scope & Non-Claims Check:**
   - Honest and exact: proves Problem 4 is $\mathsf{EXPSPACE}$-complete with tight double-exponential capacity bounds ($2^n \cdot 2^{2^n - 2}$ vs. $C_{\mathrm{cycle}} + 2^{n^2 W}$), explicitly noting that unconditional $\mathsf{EXPTIME} \neq \mathsf{EXPSPACE}$ is open and that the separate open questions in Section 6 (p. 12) and Section 4.1 (p. 9, polynomial-time decidability of recharge games without average bound) are not targeted.

---

## 2. Adversarial Mathematical Audit of `PROOF.md` — **100% SOUND**

Every lemma, theorem, boundary condition, and complexity claim was verified line-by-line:

- **Theorem 1 ($\mathsf{EXPSPACE}$ membership & $C_{\mathrm{cycle}} + 2^{n^2 W}$ capacity upper bound): SOUND.**
  - **Case 0 ($W = 0$):** Every play maintains constant energy $C$, so $C = 0 \le t$ always wins. Exact.
  - **Lemma 1 (No-Large-$\mathsf{R}$-Cycle Lemma):** For $W \ge 1$ and $C > C_{\mathrm{cycle}} = t + W(nt(t+1)+1)$, in the reachable subgraph $H_\sigma$ of a positional winning strategy $\sigma$ in $\mathcal{G}_C$: (1) no $(v, \bot)$ is reachable (since $\mathcal{A}$ has no terminal vertices, hitting $\bot$ yields average $t+1 > t$); (2) on any simple cycle $\gamma$ containing an $\mathsf{R}$-edge, $|L_{\mathrm{low}}| \le n(t+1)$ gives $\sum_{L_{\mathrm{low}}} (\mathrm{en}(u_j) - t) \ge -nt(t+1)$, while any arc $\gamma_a$ starting at energy $C$ and hitting $L_{\mathrm{low}}$ must remain strictly above $t$ for at least $k = \lfloor (C - t)/W \rfloor \ge nt(t+1) + 1$ steps, contributing $\ge \sum_{j=0}^{k-1} (k-j)W = W k(k+1)/2 \ge k \ge nt(t+1)+1$, contradicting $\sum_\gamma (\mathrm{en}(u_j) - t) \le 0$. Zero off-by-one errors!
  - **Case 1 ($0 \le C \le C_{\mathrm{cycle}}$):** $C_{\mathrm{cycle}} = \mathrm{poly}(n, W, t) = 2^{O(N)}$; solving $\mathcal{G}_C$ via Zwick & Paterson (1996) for each $C \le C_{\mathrm{cycle}}$ takes $2^{O(N)}$ time ($\mathsf{EXPTIME} \subseteq \mathsf{EXPSPACE}$).
  - **Lemma 2 (Exact chain characterization for $C > C_{\mathrm{cycle}}$):**
    - ($\Leftarrow$) Phase-memory strategy $\sigma$ decrements phase $k$ on each $\mathsf{R}$-edge (entering $R_{k-1}$; impossible at $k = 0$), so at most $n - 1$ $\mathsf{R}$-edges occur and the infinite suffix follows $\sigma_k$ in $\mathcal{A}^{\mathrm{nr}}_{R_{k-1}}$ with $\limsup \le t$. Exact.
    - ($\Rightarrow$) By Lemma 1 and pigeonhole on $V \setminus \{v_I\}$ (size $n - 1$), no directed walk in $H_\sigma$ traverses $n$ $\mathsf{R}$-edges (otherwise either $v_I$ is re-entered or some $(u'_a, C)$ is re-entered, yielding a closed walk and hence a simple directed cycle containing an $\mathsf{R}$-edge). Thus $\mathrm{rk}(u) \le n - 1$, and $R_k = \{v : (v, C) \in U,\, \mathrm{rk}(v, C) \le k\}$ satisfies $v_I \in R_{n-1}$ and $R_k \subseteq W_{R_{k-1}}(C)$. *(Pass 2 confirmed $\mathrm{rk}(u)$ is defined over directed walks.)*
  - **Lemma 3 (Window recurrence):** Base block $0 \le e \le t$ is exactly a safety game avoiding $v_{\mathrm{lose}}$; inductive step $e > t$ is exactly $\mathrm{Attr}_0(\{s_{\mathrm{win}}\})$ in the $(n+2)$-vertex arena $G_e$ depending only on $(W_R(e-W), \dots, W_R(e-1))$. Exact.
  - **Algorithm & capacity bound:** Sliding window $\mathcal{S}(e)$ uses $n^2 W = 2^{O(N)}$ bits; since $C_{\mathrm{cycle}} \ge t + 1 > t$, advancing deterministically through $e = C_{\mathrm{cycle}} + 1, \dots, C_{\mathrm{cycle}} + 2^{n^2 W}$ visits every state $\mathcal{S}(e)$ achievable for $e > C_{\mathrm{cycle}}$ (by pigeonhole on the $2^{n^2 W} + 1$ indices up to $C_{\mathrm{cycle}} + 2^{n^2 W} + 1$). Runs in deterministic $\mathsf{EXPSPACE}$ and certifies $C \le C_{\mathrm{cycle}} + 2^{n^2 W}$.
- **Theorem 2 ($\mathsf{EXPSPACE}$-hardness at $t = 0$, 1 recharge edge) & Corollary (Double-exponential capacity lower bound): SOUND.**
  - Checked all 18 gadget families: every vertex has out-degree $\ge 1$, every backward edge (`chk -> cell`) has weight in $\{-S-1, -S, -S+1\} \subseteq (-\infty, -3]$ (since $S = 2^n \ge 4$), so $(v_\bot, v_\bot)$ is the unique $0$-weight cycle, making $W(e)$ well-founded by induction on $(e, \text{topo-rank})$.
  - Checked every arithmetic predicate (`v_bot`, `v_false`, `true_all`, `ge_S`, `ge_n`, `lt_{2^j}`, `range_j`, `bit_{j,b}`, `eq_r`, `mod_0`, `mod_last`, `mod_{\neq 0}`, `lt_{S-1}`, `mod_{\neq \mathrm{last}}`, `mod_mid`, `blank_init`, `init_c` handling both $B \in \{0, 1\}$ and $B \notin \{0, 1\}$), all boundary energy offsets ($\ge 0$ in all three cases $\beta \in \{\mathrm{L}, \mathrm{M}, \mathrm{R}\}$), log-space constructibility, and acceptance equivalence (including $C = 0$, which cannot accept since $q_0 \neq q_{\mathrm{acc}}$).
  - Checked $M_{\mathrm{cnt}}$: fixed constant-size TM (3 states, 4 symbols), never leaves $\{0, \dots, S-1\}$, increments $(S-2)$-bit little-endian counter once per return to cell $0$, enters $q_{\mathrm{acc}}$ only after $> 2^{S-2}$ steps, giving $C_{\min} \ge S \cdot 2^{S-2} = 2^n \cdot 2^{2^n - 2}$ on an $O(n)$-vertex arena with $(n+2)$-bit binary weights.

---

## 3. Verifier Execution, AST Audit, and Independent Verification

### 3.1 Target Verifier (`verify.py`) — Verbatim Output & AST Check

Command:
```bash
.venv/bin/python -B -W error -u targets/larsen-1510.05774-recharge-existcap-exp/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
SUITE 1 PASS: 115 exact (cap,game) checks, 101 high-cap (C>C_cycle) checks, 26 chain-enum checks, 15 direct W_R(e) checks
SUITE 2 PASS: accepting arena |V|=2068 (first accept C=13), rejecting arena |V|=684 (all C<=27 lose, row repeats), all helpers & tableau exact
SUITE 3 PASS: M_cnt (n=2, S=4, |V|=4669) first accepts at step k=12, i=2, C_min=50 >= S*2^(S-2)=16
ALL SUITES PASS
```

Strict external AST audit of `verify.py`: **`AST_VIOLS: []` (`0` violations across `float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`eval`/`exec`/`compile`/`__import__` and forbidden imports)**, and `0` `__pycache__` or `.pyc` files. *(Non-blocking observation: `verify.py` L98–140 contains unused dead code `solve_mpg_exact_p0` raising `RuntimeError("unused")`; optional to clean up or leave untouched.)*

### 3.2 Independent Clean-Room Verification (`/tmp/independent_larsen_audit.py`)

Wrote and ran an independent zero-shared-code, zero-float, zero-division script verifying:
- VoR Figure 3 (pp. 11–12) tradeoff game via pure brute-force enumeration over ALL positional Player 0 strategies (`cap = 1 -> True`, `cap = 2 -> False`, `cap = 3 -> True`, `cap = 4 -> False`).
- Exact match between pure brute-force positional-strategy enumeration and an independent implementation of Lemma 2 + Lemma 3 across 21 random arenas at $C = C_{\mathrm{cycle}} + 1$.
- Independent simulation of $M_{\mathrm{cnt}}$ for both $n = 2$ ($S = 4$: step `12`, pos `2`, $C_{\min} = 50 \ge 16$) and $n = 3$ ($S = 8$, 6-bit counter: step `248`, pos `6`, $C_{\min} = 1990 \ge 512$).

Command:
```bash
.venv/bin/python -B -W error -u /tmp/independent_larsen_audit.py
```
Exit code: `0`. Verbatim stdout:
```text
INDEP_VOR_FIG3_OK: cap=1(True), cap=2(False), cap=3(True), cap=4(False) match VoR p. 11-12!
INDEP_BRUTEFORCE_VS_CHAIN_OK: 21 random games (C = C_cycle + 1) exact match!
INDEP_MCNT_OK: n=2 (step=12, pos=2, C_min=50>=16), n=3 (step=248, pos=6, C_min=1990>=512)
INDEPENDENT_LARSEN_AUDIT_DONE
```

---

## 4. Pass-2 Disposition (`PASS`)

Re-ran `verify.py`, `/tmp/independent_larsen_audit.py`, strict external AST scan, and full hygiene/residual scan on the patched directory:
- `verify.py`: exit `0` (`ALL SUITES PASS`), `VERIFY_AST_VIOLS: []`, `0` `__pycache__`.
- `/tmp/independent_larsen_audit.py`: exit `0` (`INDEP_VOR_FIG3_OK`, `INDEP_BRUTEFORCE_VS_CHAIN_OK`, `INDEP_MCNT_OK`).
- Hygiene & residual scan:
  - `HYGIENE[TARGET.md] (1 hits): (6, 'gate_board', 'scout-4', 'owner: scout-4')` (`0` prose hygiene hits, `0` raw `.tex`/`.src`/line-number/`\label`/`Zwick96`/`Problem 2`/old-macro hits, `0` dangling citations).
  - `HYGIENE[PROOF.md] (0 hits):` (`0` prose hygiene hits, `0` old-macro/numbering hits, `0` dangling citations).
  - Bare YAML `status: candidate`, `owner: scout-4`, `vor_url: "https://arxiv.org/abs/1510.05774v2"`, and `license: "CC-BY (Creative Commons Attribution License, printed on VoR p. 1)"` verified in `TARGET.md`.

**Final Verdict: `PASS`** — ready for independent Gate 3 novelty audit.
