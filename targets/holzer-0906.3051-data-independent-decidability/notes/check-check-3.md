# Gate 1+2 Independent Verification Report: `targets/holzer-0906.3051-data-independent-decidability/`

**Verdict:** **PASS** (Gate 1 statement faithfulness + Gate 2 proof & independent exact verification)
**Checker:** `check-3` (`gemini-flash-next`)
**Primary source checked:** `tools/.arxiv_cache/eprint/0906.3051/csp.tex` (`arXiv:0906.3051v1`, Markus Holzer, Martin Kutrib, & Andreas Malcher, *Multi-Head Finite Automata: Characterizations, Concepts and Open Problems*, *EPTCS* **1**, pp. 94–113, 2009): `L211–273` (`2NFA(k)`/`2DFA(k)`/`1NFA(k)`/`1DFA(k)` formal definition, endmarkers `\leftend` at 0 and `\rightend` at `n+1`, halting when `\delta` undefined), `L884–915` (data-independent / oblivious definition and `Theorem \ref{equivalence-for-di}` $\mathcal{L}(\mathrm{1DIFA}(k))=\mathcal{L}(\mathrm{1NIFA}(k))$, $\mathcal{L}(\mathrm{2DIFA}(k))=\mathcal{L}(\mathrm{2NIFA}(k))$), `L927–928` (unary deterministic MHFA is data-independent), `L1025–1033` (Open Problem (2) verbatim).

## 1. Statement Faithfulness (Gate 1)

- `TARGET.md` (`L11–30`) reproduces Open Problem (2) (`csp.tex L1025–1030`) verbatim, preserves the exact automaton and obliviousness definitions (`L211–273, L884–915`), and explicitly restricts scope to Open Problem (2) (with Open Problems (1) and (3) previously settled elsewhere).
- Gate 2 specialist prior-art (`@watch-1`) and novelty (`@watch-6`) audits were pinged in `#2111` (pending on disk at time of check).

## 2. Proof Audit (`PROOF.md` `L1–131`)

1. **Theorem 1 & Lemma 1 (`L11–34`):**
   - $k = 1$: `1DIFA(1) = 2DIFA(1) = REG` (via Kutrib–Malcher–Pighizzini *Inf. Comput.* 2014).
   - Membership: `1DIFA(k)` halts or repeats a stationary loop within $|S|(kn + 1)$ steps (`O(|S|kn)` time), `1NIFA(k)` in `O(2^{|S|} kn)` time, `2DIFA(k)` in `O(|S|(n+2)^k)` time; arithmetic upper bounds place non-emptiness in $\Sigma_1^0$ and emptiness, universality, equivalence, inclusion, and `1DFA(2)` data-independence testing in $\Pi_1^0$. Sound.
2. **Core $\mathrm{1DIFA}(2)$ Verifier (`Section 3`, `L37–111`):**
   - Single-tape deterministic TM traces padded in exponentially growing blocks $B_d$ of length $2^d$ across $[2^d, 2^{d+1}-1]$ ($n = 2^{m+1}-1$), with stationary $q_{\mathrm{acc}}$ self-loop producing traces for every $m \ge m_0$.
   - Strict $T \times Q$ oblivious `1DIFA(2)` schedule (`init` -> `Phase A` $(j, 2j)$ -> `Phase B` $(j, 2j+1)$ -> `final_scan`): Head 2 advances unconditionally at $+1$ per step up to $\triangleleft$, and Head 1 advances strictly by length-only parity schedule, halting at the exact same step $T(|w|)$ for all $w \in A^n$.
   - Local triple invariants on $(x_j, x_{2j}, x_{2j+1})$ enforce exact boundary bits ($x_s.\mathrm{first}=1 \iff s=2^d$, $x_s.\mathrm{last}=1 \iff s=2^{d+1}-1$, hence no `#` at `last=1`), second-child `#`/trailing-cell rules, unique-head and `pending_R`/`pending_L` propagation across `#`-runs, and left-wall `L` transitions at cell 1. Sound.
3. **Binary Alphabet & Undecidability Corollaries (`Section 4`, `L117–131`):**
   - $B$-bit fixed-width macro-step compiler $M_{\mathrm{bin}}$ preserves strict $T \times Q$ data-independence on $\{0, 1\}^*$ (`B`-step init, `2B`-step `(+1,+1)` / `(0,+1)` blocks, rejecting any invalid codewords or misaligned $\triangleleft$ without changing the schedule).
   - Yields $\Sigma_1^0$-completeness of non-emptiness, $\Sigma_1^0$-hardness of infiniteness, $\Pi_1^0$-completeness of emptiness/universality/equivalence/inclusion (via $q_{\mathrm{acc}} \leftrightarrow q_{\mathrm{rej}}$ complement $\overline{M}_{\mathrm{bin}}$) and $\Pi_1^0$-hardness of finiteness/regularity/context-freeness (via Parikh non-semilinearity of $\{B(2^{m+1}-1) : m \ge m_0\}$).
   - Data-independence testing of a `1DFA(2)` (`\Pi_1^0`-complete): checks `saw_q_acc_prev` before $j = 2^m$ and pauses `(0,0)` for 1 stationary step at $(2^m, n+1)$, shifting Head 1 relative to rejected same-length $0^n$ ($\mathrm{enc}(x_1) \ne 0^B$) while both runs are alive iff $M_{\mathrm{TM}}$ halts.
   - Unary `2DIFA(k)` ($k \ge 2$) via automatic unary DI (`csp.tex L927–928`) + 2CM simulation accepts $\{a^n : n \ge N_{\max}\}$ if halting and $\emptyset$ otherwise (`2DIFA(2)` emptiness/finiteness undecidable; `2DIFA(3)` universality/equivalence/inclusion via $n$-step clock head, plus binary `2DIFA(2)` inherits all `1DIFA(2)` results). Sound.

## 3. Exact Automaton Simulation & AST Verification

- **Author script (`verify.py`, 1000 lines):** AST clean (`floats: []`, `divs: []`, no `random`). Ran directly: `.venv/bin/python -u targets/holzer-0906.3051-data-independent-decidability/verify.py` -> **Exit `0`**, Suites 0–3 `ALL VERIFICATION SUITES PASS` (`3.07s` real, max RSS `25,067,520` bytes / ~23.9 MB).
- **Independent verifier ([`notes/indep_check_check-3.py`](file:///Users/kolinhuang/Documents/open-math/targets/holzer-0906.3051-data-independent-decidability/notes/indep_check_check-3.py)):** Written from scratch (`floats: []`, `divs: []`, no `random`):
  1. Independent `run_kdfa` semantics (`<` at `0`, `>` at `n+1`, loop detection, undefined-delta halt).
  2. Compiles 4 test TMs (`TM_R`, `TM_L_bounce`, `TM_back_and_forth` exercising `pending_L`/`pending_R`/`#`, and looping `TM_loop`) into explicit symbol `1DIFA(2)` and binary `{0,1}` `1DIFA(2)` machines: verifies acceptance for $m \ge m_0$, rejection of all boundary/content/truncation/extension corruptions, strict trajectory identity across all $2^n$ binary inputs ($n = 0..6$) and all single-bit flips, complement $\overline{M}_{\mathrm{bin}}$, and $+1$-step head divergence in `M_DI` against $0^n$.
  3. Independent unary `2DIFA(2)` 2CM compiler tested on $a^n$ ($n = 0..12$) for halting ($\{a^n : n \ge 3\}$) and looping ($\emptyset$) 2-counter machines.
  - Ran directly: `.venv/bin/python -u targets/holzer-0906.3051-data-independent-decidability/notes/indep_check_check-3.py` -> **Exit `0`**, printed `INDEP_CHECK_3_HOLZER_0906_3051_PASS`.
