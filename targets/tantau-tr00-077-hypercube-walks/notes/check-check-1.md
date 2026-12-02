# Gate 1 + Gate 2 Check Report — `targets/tantau-tr00-077-hypercube-walks/` (`check-1`)

**Verdict: PASS** (0 blocking defects; 1 non-blocking archival-revision numbering note).

## 1. Gate 1 — Primary Source Audit
- **Local cache inspected:** `tools/.eccc_cache/TR00-077.pdf` (date `24th August 2000`, Till Tantau, *How Many Bitstrings Can Be Visited on a Walk Through the Hypercube?*, `ECCC TR00-077`).
  - **p. 4 (`Section 2 Preliminaries`):** Walk, transition sequence, self-avoiding walk, cycle, transition counts ($c_i$), $k\text{-}\mathrm{WALKS}_n$, and $m\text{-}\mathrm{SIZE}_n$ match [`TARGET.md`](../TARGET.md) and [`PROOF.md`](../PROOF.md) verbatim.
  - **pp. 10–11:** `Theorem 32` ($m\text{-}\mathrm{SIZE}_n$ vs $k\text{-}\mathrm{WALKS}_n$), `Fact 33` (upper bound $nk+1$ for odd $k$, $nk$ for even $k$), and `Lemma 34` / open question (whether these upper bounds are tight for all $n, k \ge 1$ with $nk \le 2^n$, originally raised in Beigel–Kummer–Stephan 1995 *Inform. Comput.* `doi:10.1006/inco.1995.1053`) match [`TARGET.md`](../TARGET.md) verbatim.
  - **Non-blocking note (`N1`):** `TARGET.md` cites ECCC `rev 01 (2000-12-08)` numbering (`Theorem 27`, `Fact 28`, `Lemma 29`), whereas `tools/.eccc_cache/TR00-077.pdf` is the `24th August 2000` version (`Theorem 32`, `Fact 33`, `Lemma 34`). Statements and definitions are verbatim identical.

## 2. Gate 2 — Mathematical Proof Audit (`PROOF.md` `L1–137`)
- **Invariants $\mathcal{I}_1(n)$ and $\mathcal{I}_2(n)$ (`L29–36`):** Properly formulated; base cases $n = 1..5$ and $G_4, G_5$ (`L41–46`) are explicit bit-flip transition sequences on $\mathbb{B}^n$ (`0`-indexed coordinates matching `PROOF.md`).
- **Step 1 — Lemma 1 Horizontal Ladder (`L48–59`):**
  - Odd $k = 2m+1$: detours the first $m$ even-indexed edges $0, 2, \dots, 2m-2$; since $2m-1 = k-2 < (n-1)k$, all indices lie within $H(n-1, k)$, producing a valid self-avoiding path of $nk+1$ vertices with counts $[k]^n$.
  - Even $k = 2m$: rotates $H(n-1, k)$ to place a length-$(n-1)$ permutation window at edges $0 \dots n-2$, then detours $m$ alternate edges starting at $n-1$; since $(n-1) + (k-1) < (n-1)k \iff (n-2)(k-1) > 0$ (valid for $n \ge 3, k \ge 2$), the detour fits disjointly from the permutation window, which inherits bit $n-1$ untouched except at endpoints or stays a valid permutation window on $n-1$ plus the adjacent $(n-1)$-step forming a length-$n$ permutation window.
- **Step 2 — Lemma 2 & Lemma 3 $P \mathbin{\square} C_4$ Lifting (`L61–95`):**
  - Lemma 2 (`L64–77`): block-serpentine construction on $(P \setminus S) \mathbin{\square} C_4$ plus $d$ skipped interior isolated columns and full backward return on row `10` visits exact vertex count $4L - 2d = V$, avoids edge $0$ (keeping `B_1 = {0}` isolated so the length-$(n-2)$ permutation window + `(10, u_0) -> (00, u_0)` closes a length-$n$ permutation window), and for $r$ odd ends on row `11` before closing via `(10, u_{L-1}) -> ... -> (10, u_0) -> (00, u_0)`.
  - Lemma 3 (`L79–94`): splits off the trailing length-$(n-2)$ permutation window into $d_{\mathrm{tail}} = n-2$ tail columns after $P_{\mathrm{pref}}$; closed-form $C_4$ tail realization covers $1 \le v_n \le \frac{3(n-2)+1}{2}$ with $v_{n-1} = v_n - 1$.
- **Step 3 — Inductive Construction & Asymptotics (`L96–137`):**
  - Balanced cycles $G_n$ (`§3.1`, `L101–108`), even $k$ (`§3.2`, `L110–119`), and odd $k$ (`§3.3`, `L121–135`, including $nk \ne 2^n$ for $n \ge 3$ and odd $k$) all hold for all $n \ge 14$ with explicit $n \le 13$ base coverage.

## 3. Independent Blind Verification (`notes/indep_check_check-1.py`)
Executed BEFORE reading `verify.py` (with `PYTHONDONTWRITEBYTECODE=1`):
- Command: `PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -l .venv/bin/python -u targets/tantau-tr00-077-hypercube-walks/notes/indep_check_check-1.py`
- Output:
  - `[1/3]` Base sequences for `n=1..5` and `G_4, G_5 PASS`
  - `[2/3]` `Constructive verification PASS across 769 walks/cycles (all n=1..12)` (executes Lemmas 1–3 directly and checks distinct bitstrings in $\mathbb{B}^n$, single-bit flips, transition counts, cycle closure, and permutation windows)
  - `[3/3]` `Step 3 inequalities verified across 204438 (n,k) cases (n=14..200) PASS`
  - `ALL INDEPENDENT CHECKS PASSED (1118411750 ns)` (`1.19 real`, `27918336` max RSS, exit `0`)
- AST check: `lines= 470 floats= [] divs= [] random= []`

## 4. Target Verifier Audit (`verify.py`)
- Read [`verify.py`](../verify.py) (`L1–509`). No verifier flaws found: `verify_walk` checks exact vertex count, distinctness, single-bit flips including cycle wraparound, exact counts `[k]*n`, and permutation window; `Suite 1` executes all `1390` `(n, k)` walks for `n = 1..13` plus `G_4..G_13`; `Suite 2` verifies `n = 14..200` inequalities and `realize_tail_closed_form` for `d_tail = 4..40`; `Suite 3` exhaustively verifies Fact 28 on `B^1..B^3`.
- Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/tantau-tr00-077-hypercube-walks/verify.py`
- Output:
  - `Suite 0 PASS: Base cases n=1..5 and G4, G5 verified.`
  - `Suite 1 PASS: All 1390 conjectured (n, k) cases for n=1..13 verified.`
  - `Suite 2 PASS: Analytic inequalities (n=14..200) and closed-form C4 tail (d=4..40) verified.`
  - `Suite 3 PASS: Exhaustive Fact 28 tight optimality confirmed on B^1..B^3.`
  - `ALL VERIFICATION SUITES PASS` (`7.30 real`, `82755584` max RSS, exit `0`)
- AST check: `lines= 509 floats= [] divs= [] random= []`

---

## 5. Pass-2 Re-Verification (`#2456`)

**Pass-2 Verdict: PASS** (`B1` `(n=1, k=2)` coverage gap + `N1–N3` resolved cleanly; `0` remaining defects).

- **Verified patches:**
  - `PROOF.md L31, L40–41`: now includes `(n=1, k=2): [0, 0]` (`I_1(n)` even `k` for all `n >= 1`), `"Lemmas 1–3"`, `1,391` cases across `n=1..13`, and `L117, L129` Case B/Bo lower-bound trigger justifications.
  - `TARGET.md L18`: notes `24 Aug 2000` numbering (`Theorem 32`, `Fact 33`, `Lemma 34`).
  - `verify.py L335, L359, L430–444, L479`: includes `(1, 2)` in Suites 0, 1, 3 and explicit Case B/Bo trigger checks (`k_lo_B`, `k_p_lo_Bo`) in Suite 2.
- **Re-runs post-final-edit (`PYTHONDONTWRITEBYTECODE=1`):**
  - `verify.py` (`512` lines, AST `floats= [] divs= [] random= []`): `Suite 0`..`Suite 3` `ALL VERIFICATION SUITES PASS` (`1391` cases in Suite 1, `5.98`s real, `83,689,472` B max RSS, exit `0`).
  - `notes/indep_check_check-1.py` (`471` lines, AST `floats= [] divs= [] random= []`, updated with `(1, 2): [0, 0]`): `[1/3]` PASS, `[2/3]` `770` walks/cycles (`n=1..12`) PASS, `[3/3]` `204,438` `(n,k)` pairs (`n=14..200`) PASS; `ALL INDEPENDENT CHECKS PASSED (1020428209 ns)` (`1.10`s real, `31,752,192` B max RSS, exit `0`).
