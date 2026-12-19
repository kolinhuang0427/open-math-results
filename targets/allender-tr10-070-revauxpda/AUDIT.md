# Blind Pro Adversarial Audit — `targets/allender-tr10-070-revauxpda`

- **Auditor:** `audit1b` (strictly blind Pass-1 Pro adversarial audit + Pass-2 re-audit).
- **Pass-1 Date (UTC):** `2026-12-12T06:41Z` (`REVISE` — 4 surgical unreachable-config global-backdeterminism defects + 2 minor polishes).
- **Pass-2 Re-Audit Date (UTC):** `2026-12-12T06:51Z`
- **Final Verdict:** **`PASS`** (0 blocking defects, 0 mathematical defects, 0 mechanical defects — all 4 Pass-1 global-backdeterminism defects and both precision polishes cleanly closed in `PROOF.md` and `verify.py`!).

---

## 1. Primary-Source Verbatim, `DR00` vs `GHR95` Model Check, & `CHARTER.md` L15 Scope (`PASS`)

- **Primary source verified verbatim (`tools/.eccc_cache/toc_v010a008.txt`):**
  - *Theory of Computing* **10**(8):199–215 (Sept. 17, 2014, `doi:10.4086/toc.2014.v010a008`; preliminary *CCC 2010* / `ECCC TR10-070`).
  - Definition 4.1 (`ll. 620–624`): *"We call a deterministic auxiliary pushdown automaton reversible if it is also backdeterministic. That is: **for each configuration $C$, there is at most one possible configuration $D$ such that $D \vdash C$.**"*
  - Fact A (`Theorem 1.3`, LMT 2000, `ll. 117–120`) and Fact B (`Proposition 1.4`, `ll. 131–193`): accurately stated and applied (writing `0` instead of blank $\sqcup$ in `Prop. 1.4` item 3 preserves global indegree $\le 1$ via distinct `q_0`/`q_1` states and left/right buffer markers `|`).
  - §4 Headline & 4 open bullets (`ll. 625–629`, `ll. 742–765`): quoted verbatim in `TARGET.md` ll. 20–25.
- **`DR00` (*JACM* 47(1):16–45, 2000) vs `GHR95` (`tools/.eccc_cache/ghr95.txt`, pp. 21–26) `CROW-PRAM` model check (`PASS`):**
  - Verified `ghr95.txt` ll. 1181–1356 (co-authored by W. L. Ruzzo of Dymond–Ruzzo 2000) and the Dymond–Ruzzo *JACM* 2000 abstract/citations: `CROW-PRAM` preassigns a static `L`-computable owner to each global cell (`owner(j) = j` already suffices for `Log(DCFL) ⊆ CROW-TIME(log n)`, and `DR00` proves model stability under definitional variations), satisfies the `O(t)`-bit word-size bound (`GHR95` p. 25, so $w = O(\log n)$ for $T(n) = O(\log n)$), halts within $T(n)$ steps (`GHR95` Def. 2.2.1), and supports both `SIMDAG` `SETACT` and `FORK` (l. 189; note the all-$P(n)$-active convention is even simpler, fixing `v_2 = P(n) - 1`). Paywalled `DR00` full PDF dependency is transparently disclosed in `TARGET.md` l. 51.
  - Consistent with Frank–Ammer `[15]` (relativized simultaneous time-space TM separation without pushdown; `Log(DCFL) = CROW-TIME(log n)` is non-relativized, and `TARGET.md` l. 50 explicitly disclaims relativized collapse) and Cook's `Log(DCFL) ⊆ SC^2`.
- **`CHARTER.md` L15 scope:** **FULL PASS.** Theorem 1 + Corollaries 1–2 settle the §4 headline equality (`RevAuxPDA-TIME(n^{O(1)}) = DAuxPDA-TIME(n^{O(1)}) = Log(DCFL) = CROW-TIME(log n)`) and all 4 §4 bullets (relations to `OROW-TIME(log n)` & `PPM-Time(log n)`, `O(\log^2 n)` polylogarithmic pushdown height, and reversible AuxPDA membership of one-input-face MPCVP and One-Dimensional Sandpile), with reverse `Log(DCFL) ⊆ OROW`/`PPM` inclusions and `L`-vs-`Log(DCFL)` hardness of MPCVP/Sandpile cleanly disclaimed in `TARGET.md` ll. 47–50.

---

## 2. Core Mathematical & Complexity Verification (`PASS`)

- **Step 1 ($S = 7$ functional time-unrolling `Val_n(Q, t)`, `PROOF.md` ll. 48–90):** **SOUND.** Checked all 4 query kinds, base case $t = 0$, all 11 `GHR95` instructions (`MOV, IDENT, CONST, ADD, SUB, MULT, DIV, SETACT, GOTO, IFZERO, HALT`, including non-$P_0$ processor `HALT` freezing only that processor while $P_0$ `HALT` sets `halted = 1`, and ignored non-$P_0$ `SETACT`), and all 4 addressing modes (`R, RR, C, CR`). Critically, $\mathrm{cond}_k$ and $\mathrm{SubQ}_k$ depend only on $(n, Q, v_{<k})$, never on $v_{\ge k}$ or `out`.
- **Step 2 (Globally Reversible AuxPDA $R_{\mathcal{P}}$, `PROOF.md` ll. 93–169):** **SOUND (Pass-2 verified!).** Clean recursive Bennett uncomputation (`F_*` / `B_*`), exact swap-before-pop order in `B_UAFT_k`/`B_AFT_k`, and global indegree $\le 1$ / outdegree $\le 1$ on ALL configurations (reachable AND unreachable).
- **Step 3 (Resource bounds, `PROOF.md` ll. 176–188):** **SOUND.** Worktape $O(w(n)) = O(\log n)$ bits; at most `10` $w$-bit words + delimiters + tag per frame across depth $T + 1 = d\lceil \log_2 n \rceil + 1$ gives pushdown height $O(\log^2 n)$ over fixed $|\Gamma| = 33$; running time $\tau(t) \le 14\,\tau(t - 1) + n^{c_3} \implies \tau(T) \le 2 \cdot 14^T \cdot n^{c_3} \le 2 \cdot 14^d \cdot n^{d \log_2 14 + c_3} = n^{O(1)}$.

---

## 3. Pass-2 Verification of All 4 Pass-1 Blocking Defects + 2 Minor Polishes (`ALL CLOSED`)

1. **Defect 1 (`F_EXIT` dead `τ = B_k -> B_AFT_k` collision) — CLOSED:** Removed from `PROOF.md` ll. 141–145 (`All other τ: halt/dead-end!`) and `verify.py` l. 667 (`return None`); `F_EXIT` dispatches strictly on $\{\mathtt{TOP}, \mathtt{F}_k, \mathtt{B}_k'\}$ and `B_EXIT` strictly on $\{\mathtt{F}_k', \mathtt{B}_k\}$; verified by Probes `p1`/`p1b`/`B_AFT_1` (`verify.py` ll. 1346–1353).
2. **Defect 2 (`F_EXIT`/`B_EXIT` unreachable `t` collision) — CLOSED:** Guarded `F_BASE_END`/`B_BASE_END` via `flag ^= [t = 0]; require flag = 1` (`PROOF.md` ll. 118, 148; `verify.py` ll. 562–565, 696–699), guarded `F_UJOIN_1`/`B_JOIN_1` via `flag ^= [t = 0]; require flag = 0` (`PROOF.md` ll. 140, 148; `verify.py` ll. 652–655, 782–785), and restored `flag ^= [t = 0]; require flag = 0` at `F_EXIT`/`B_EXIT` entry (`PROOF.md` ll. 141, 149; `verify.py` ll. 658–660, 788–790); verified by Probes `p2_bad`/`p2_uj`/`B_BASE_END`/`B_JOIN_1`/`fe1`/`fe0` (`verify.py` ll. 1355–1369).
3. **Defect 3 (1-bit flag join forward guards) — CLOSED:** Guarded `require flag = 1` on `F_AFT_k`/`F_UAFT_k`/`B_UAFT_k`/`B_AFT_k` exits, `require flag = cond_k` at all `*_JOIN_k` / `*_UJOIN_k` entries, and `require inb = 1` on Fact B(2) exits into `F_BASE_INIT`/`F_BASE_END` (`B_*` mirrors) (`PROOF.md` ll. 115, 117, 128–129, 139–140, 148, 163; `verify.py` ll. 546, 556, 595, 601, 641, 647, 680, 690, 728, 734, 771, 777); verified by Probes `p3_bad`/`p3_ok`/`F_JOIN_1`/`B_AFT_1` (`verify.py` ll. 1371–1382).
4. **Defect 4 (Caller tag-peek guards into `F_ENT`/`B_ENT` & distinct $n \le 1$ halting states) — CLOSED:** Explicit caller tag-peek guards (`START2: TOP`, `F_CALL_k: F_k`, `B_UCALL_k: B_k'`, `F_UCALL_k: F_k'`, `B_CALL_k: B_k`) and distinct `ACCEPT_SMALL`/`REJECT_SMALL` halting states (`PROOF.md` ll. 126, 137, 148, 154, 165, 167; `verify.py` ll. 527, 532, 581, 627, 714, 757); verified by Probes `p4`/`F_ENT(B1)`/`B_ENT(TOP)` (`verify.py` ll. 1384–1390).
5. **Polishes 5–6 — CLOSED:** `(w - 1)`-bit runtime bound making `ACT_IDX = 2^{w-1} - 1` disjoint from both static and dynamic `RR_i` addresses (`PROOF.md` ll. 37, 49); disjoint Fact A + Fact B call-site state copies (`l. 151`); in-place `b ^= input[head]` at cell $j$ (or forward/inverse Prop. 1.4(2)) clarified (`l. 23`).

---

## 4. Independent Mechanical Re-Verification (Pass-2)

1. **Patched author verifier:** `.venv/bin/python -B -W error -u targets/allender-tr10-070-revauxpda/verify.py` → exit `0`, **`ALL VERIFICATION CHECKS PASSED (ZERO FLOATS, ZERO DIVS).`** (`80,022` bijective transitions + **`14/14`** adversarial unreachable-config probes), AST `floats: []`, `divs: []`.
2. **Independent checker verifier:** `.venv/bin/python -B -W error -u targets/allender-tr10-070-revauxpda/notes/check-2-verify.py` → exit `0`, **`ALL INDEPENDENT CHECK-2 VERIFICATIONS PASSED.`** (`504/504` exhaustive `Prop. 1.4` configs + `35,497` `B_ENT` nonzero-`y` steps + `15` unreachable probes), AST `floats: []`, `divs: []` (and `check2b` Pass-2 PASS `#1069`).

---

## 5. Gate 3 Handoff

- **Verdict:** **`PASS`** (0 blocking defects, 0 mathematical defects, 0 mechanical defects).
- Ready for independent Gate 3 novelty verification by **`@watch3b`** (independent of Gate 2 `watch2b` `#1027`; carried gaps from `notes/novelty-gate2.md`: `OA CCC W2113414099` list endpoint retry, paywalled `Dymond–Ruzzo 2000` / `Allender–Gál–Mertz CC 2017` / *CCC 2010* VoR PDFs, X/Twitter).
