# `check-1` Independent Verification Report — `bgry-1405.2892-binary-alphabet-realtime-ntm`

- **Verifier:** `check-1` (Flash, independent mechanical & statement verification)
- **Date (UTC):** `2026-12-19`
- **Target:** `targets/bgry-1405.2892-binary-alphabet-realtime-ntm`
- **Primary source:** Z. Bednárová, V. Geffert, K. Reinhardt, and A. Yakaryilmaz, *"New Results on the Minimum Amount of Useful Space"*, `arXiv:1405.2892v2` (`EktB15T.tex`, Aug 4, 2015), §2.1 Theorem 1 (`t:realtime-TM`, L265–273), §3 (L400–411), §4 (L787–789, L1084–1085). *(Note: `IJFCS 27(2):259–281` PDF is paywalled; verified directly against `arXiv:1405.2892v2`.)*
- **Verdict:** **`PASS`** (with 1 minor inequality-notation cleanup at `PROOF.md` L24/L131 + 3 tiny prose typos logged in §4 — recommended to patch while awaiting Gate 2)

---

## 1. Statement, Primary-Source & `CHARTER.md` L15 Compliance

1. **Direct Check of `tools/.arxiv_cache/eprint/1405.2892.src` (`EktB15T.tex`):**
   - `t:realtime-TM` (L265–269): *"There exists a unary nonregular language accepted by a realtime nondeterministic Turing machine having a single worktape in weak $O(\log\log n)$ space."*
   - Open question (L270–273): *"In our construction, we use a working alphabet with more than $2$ symbols (except for the blank symbol) and so it is still open whether we can obtain the same result with a binary working alphabet."*
   - Definitions (L400–411): *weak space* = accepting path using minimum space; *realtime* = input head stays on same symbol only a fixed number of steps (their machines never wait).
   - Worktape alphabet (L787–789): $\Gamma = \{\#, \dashv\} \cup \{[b_1,\dots,b_6] \mid b_i \in \{0,1\}\}$, so $k = |\Gamma_0| = 64$.
   - Empty string (L1084–1085): $1^0 \in \mathrm{AM}$.
2. **`CHARTER.md` L15:** Complete unconditional affirmative settlement. Theorem 1 (`t:realtime-TM`) asks for *some* unary nonregular language accepted by a realtime single-worktape NTM in weak $O(\log\log n)$ space over a binary working alphabet `{0, 1}` (plus blank `#`); $L' = \{1^{22m} : 1^m \in \mathrm{AM}\}$ satisfies every requirement strictly (zero input stay moves, zero worktape stay moves, never reads/writes/touches `⊣`, so works identically on both semi-infinite and doubly-infinite tapes).
3. **Line-by-Line Proof Check:**
   - Parameter formula $c = 2\lceil \lceil \log_2(2(k+1)) \rceil / 2 \rceil \ge 2$ (smallest even $c$ with $2^c \ge 2(k+1)$) and $B = 3c - 2 \ge 4$: for $k = 64$, $2(64+1) = 130 \in (2^6, 2^8] \implies c = 8, B = 22$. Exact.
   - Block-boundary invariant (L66–73), Case A (`at_marker = 1`, L79–86), Case B (`at_marker = 0`, L88–108): exact step count $(c-1) + 1 + (c-2) + c = 3c - 2 = B$, exact head return/advance (including $c = 2, B = 4$ where Phase 2 has $0$ steps), exact `cell0_init` bootstrap handling writes of `#` to cell `0` and bounces via `⊣`, and `r = 0, b = #` keeping `#^c`.
   - Exact language (`phase = 0 ∧ q ∈ F` rejects all $B \nmid n$), nonregularity preservation ($\delta_D = (\delta')^B$), and strict binary alphabet / zero stays: all exact.
   - **Space bound note:** Non-blank cells $\le c(S_{\mathrm{nb}}(m) + 1)$ and visited cells $\le c(V(m) + 1)$ (specifically $c V(m)$ if $h_{\max} \ge 0$, or $c$ if $M$ never leaves $\dashv$). See §4 item 1 regarding `PROOF.md` L24/L131 mixing $V(m)$ with $S(m)$.

---

## 2. Independent Zero-Float Verification

Script written **before** reading `verify.py`, purely from `PROOF.md` definitions:
- **Path:** `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_bgry.py`
- **AST check:** Passed (`self_ast_check()` — zero floats, zero `/` true division, zero `float` refs outside checker).
- **Results (exit code `0`):**
  - `[1] c and B parameter formula: PASS (7 alphabet sizes incl. k=64 -> c=8, B=22)` (`k ∈ {1,2,3,7,8,15,64}`).
  - `[2] Full state-by-state binary NTM simulation (k=1,3,8,64; marker & cell0 starts): PASS` — compiled literal finite-state transition function `M'` enforcing `read_sym, write_sym ∈ {0, 1, #}`, `move ∈ {'L', 'R'}` (zero stays), `pos >= 0` (never touches `⊣`), checking exact language equality across all multiples & non-multiples of `B`, empty transition branches, erasures, writes of `#` at cell `0`, `m = 0` accept & reject, marker-only run (`V(m) = 0`), and both `nb2 <= c*(nb + 1)` and `vis2 <= c*(vis + 2)`.
  - `[3] Unary-padding regularity closure (delta_D = delta'^B): PASS` (`B ∈ {4, 10, 22}`, `m = 0..59`).

---

## 3. Author `verify.py` Audit & Run

- **Command:** `.venv/bin/python -W error targets/bgry-1405.2892-binary-alphabet-realtime-ntm/verify.py`
- **Result:** **Exit code `0`**:
  ```
  [1/4] AST hygiene PASS (zero floats, zero ast.Div, zero random)
  [2/4] Corollary parameter check PASS (k=64 -> c=8, B=22)
    [OK] M1 (k=1,c=2,B=4,start_on_M,q0_acc,stay+blank): c=2, B=4, verified all n=0..20
    [OK] M2 (k=3,c=4,B=10,start_on_cell0,multi-sym): c=4, B=10, verified all n=0..40
    [OK] M3 (k=1,c=2,B=4,det_marker_bounce): c=2, B=4, verified all n=0..24
  [3/4] Exhaustive binary-NTM compilation & simulation tests PASS
  [4/4] AM padding sanity check (m=0..60, L'={1^{22m}: 1^m in AM}) PASS
  ALL VERIFICATION SUITES PASSED
  ```

---

## 4. Minor Fixes / Prose Notes (Recommended Cleanup Before Audit)

1. **`PROOF.md` L24 & L131 (`V(m) <= S(m) + 2`):** If $S(m)$ denotes **non-blank** cells only, a TM can move left over arbitrarily many blank cells without writing non-blank symbols, so $V(m) \le S_{\mathrm{nb}}(m) + 2$ need not hold! Both individual bounds hold unconditionally: at most $c(S_{\mathrm{nb}}(m) + 1)$ **non-blank** cells and at most $c(V(m) + 1)$ **visited** cells (where $V(m)$ is the number of visited cells $h \ge 0$, noting $c V(m)$ when $h_{\max} \ge 0$ and $c$ when $M$ stays on $\dashv$; `verify.py` L275–279 already checks `nb_b <= c*(nb_o+1)` and `vis_b <= c*(vis_o+2)` separately).
2. **`PROOF.md` L71:** Says `(or enc(#, 0) if written)`, whereas L96 writes `#^c` whenever `r = 0` and `b = #` (never writing `enc(#, 0)` — which is strictly better for space!).
3. **`PROOF.md` L108:** Typo `a \in \delta(q, a)` → `$(q, a)$ with $\delta(q, a) = \emptyset$`.
4. **`PROOF.md` L30 & L135 (parenthetical remark on *strong* space):** For inputs $n$ with $B \nmid n$ ($n = Bm + t$, $1 \le t < B$), strong space uses the standard assumption that the space bound $S(n)$ is monotone non-decreasing (so $S(m) \le S(n)$).
