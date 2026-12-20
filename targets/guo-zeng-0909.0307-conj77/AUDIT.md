# Blind Adversarial Pro Audit (`audit-2`) — `guo-zeng-0909.0307-conj77`

- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Auditor:** `audit-2` (`auto` / blind Pro; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-3-report.md`, `notes/novelty-gate2-watch-3.md`, and extracted primary `.tex` source `0909.0307.src`; zero scout/triage commentary read)
- **Target:** Victor J. W. Guo and Jiang Zeng, *"Factors of binomial sums from the Catalan triangle"*, `arXiv:0909.0307v2` (`v1` 2009-09-02, **17.3 yrs**; `v2` 2009-09-30, **17.2 yrs**) / *J. Number Theory* **130**(1):172–186 (2010), `doi:10.1016/j.jnt.2009.07.005`, Section 7 **`Conjecture 7.7`** (L671–682)
- **Claimed Resolution:** **DISPROVED (`FALSE`)** unconditionally via minimal counterexample $(n, r, s) = (6, 3, 4)$ ($S(6,3,4) \equiv 0 \not\equiv 3696 \pmod{7392}$) and an infinite family at $n = 6$ for every odd $r \ge 3$ and every even $s > r$.

---

## 1. Exact Primary-Statement & Numbering Verification (`CHARTER.md` L15)

Independently extracted `tools/.arxiv_cache/eprint/0909.0307.src` (`paper.tex`, 849 lines, 33,080 bytes) and parsed all active `\section`s and `\newtheorem` environments:

- **Section numbering:** Active `\section`s at L81 (`1`), L187 (`2`), L269 (`3`), L345 (`4`), L424 (`5`), L474 (`6`, since L473 `\section` is commented out), and L577 (**Section 7**, *"Concluding remarks and open problems"*).
- **Shared `[thm]` counter (`paper.tex` L19–27):** `\newtheorem{thm}{Theorem}[section]` shared by `conj` (L25); Section 7 items are `Conjecture 7.1` (L598), `7.2` (L610), `7.3` (L624), `7.4` (L637), `7.5` (L651), `7.6` (L659), **`Conjecture 7.7`** (L671–682), `7.8` (L687), `7.9` (L694), `Lemma 7.10` (L842). Matches `TARGET.md` and `PROOF.md` exactly.
- **Definition of $B_{n,k}$ (`paper.tex` L83–84):** $B_{n,k} := \frac{k}{n}\binom{2n}{n-k}$ ($1 \le k \le n$), equal to $\binom{2n-1}{n-k} - \binom{2n-1}{n-k-1}$ (`PROOF.md` L12, verified algebraically and against L619–620 numerical sums).
- **Verbatim Conjecture 7.7 (`paper.tex` L671–682):** Quantifies over all $n, r, s \ge 1$ with $r \not\equiv s \pmod 2$, predicting $\sum_{k=1}^n B_{n,k}^r B_{n+1,k}^s \equiv \binom{2n}{n} 2^{\min\{r,s\}-1} \pmod{\binom{2n}{n} 2^{\min\{r,s\}}}$ when ($r < s$ and $n = 2^a - 2^b$ with $b \ge 1$) or ($r > s$ and $n = 2^a - 1$), and $0$ otherwise. Matches `TARGET.md` L17–18 and `PROOF.md` L16–17 word-for-word.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **§2 Table (L21–35):** All six values of $B_{6,k}$ (`132, 165, 110, 44, 10, 1`), $B_{7,k}$ (`429, 572, 429, 208, 65, 12`), their $2$-adic factorizations, and $\binom{12}{6} = 924 = 2^2 \cdot 231$ are exact.
- **§3 Theorem (Infinite family at $n = 6$, odd $r \ge 3$, even $s > r$, L39–62):**
  - Hypotheses: $n = 6 = 2^3 - 2^1$ ($a = 3 > b = 1 \ge 1$), $r < s$, $r \not\equiv s \pmod 2$, $\min\{r, s\} = r$.
  - $v_2(T_1) = 2r \ge r + 3$, $v_2(T_2) = 2s \ge 2r + 2 \ge r + 5$, $v_2(T_4) = 2r + 4s > r + 2$, $v_2(T_6) = 2s \ge 2r + 2 \ge r + 5$, so $2^{r+2} \mid (T_1 + T_2 + T_4 + T_6)$.
  - $T_3 + T_5 = 2^r(55^r \cdot 429^s + 5^r \cdot 65^s)$; modulo $4$, $55 \equiv -1$ and $429 \equiv 5 \equiv 65 \equiv 1$, so odd $r$ gives $(-1)^r + 1 = 0 \pmod 4$, hence $2^{r+2} \mid (T_3 + T_5)$ and $S(6, r, s) \equiv 0 \pmod{2^{r+2}}$.
  - Modulus $\binom{12}{6} 2^r = 2^{r+2} \cdot 231$ is divisible by $2^{r+2}$, while predicted residue $\binom{12}{6} 2^{r-1} = 2^{r+1} \cdot 231 \equiv 2^{r+1} \pmod{2^{r+2}}$, yielding a direct contradiction.
  - **Result:** Elementary, complete, and 100% airtight.
- **§4 Minimal Concrete Witness `(6, 3, 4)` (L66–80):** All 6 summands, sum `604,023,456,342,391,008 = 81,713,129,916,449 * 7392`, congruence `0 != 3696 (mod 7392)`, plus additional witnesses `(12, 3, 4)` and `(14, 3, 4)` verified exact. Exhaustive clean-room search over all $1 \le n \le 14$, $1 \le r, s \le 8$ ($r \not\equiv s \pmod 2$) confirms `(6, 3, 4)` is genuinely the minimal counterexample in this grid.
- **§5 Non-Claims (L84–88):** Accurately excludes complete characterization, $r > s$ branch, $r = 1$ cases (with accurate note $v_2(T_1) = 2 = r+1 < r+2$), and Conjectures `7.1`–`7.6`, `7.8`, `7.9`.

---

## 3. Verification & Clean-Room Adversarial Execution

1. **Author `verify.py`:** `.venv/bin/python -B -W error -u targets/guo-zeng-0909.0307-conj77/verify.py` → **exit `0`**, `ALL 3 SUITES PASSED` (`Suite 1`: L617–622 examples & §2 table; `Suite 2`: `(6,3,4)` exact summands/total/quotient + `(12,3,4)`, `(14,3,4)`; `Suite 3`: `18` infinite-family triples).
2. **External AST audit of `verify.py`:** `EXT_AST_BAD: []`, `POW_CALLS: []` (zero `ast.Div`, `ast.Pow`, `float`, `complex`, or `pow`).
3. **Independent clean-room zero-float adversarial verifier** (`scratch/audit_guozeng0909.py`, pure integer arithmetic, zero `Div`/`Pow`/`pow`/`float`/`complex`; `.venv/bin/python -B -W error -u`): **exit `0`**:
   - `[AST] self_ast_audit PASSED (zero Div/Pow/float/complex/pow)`
   - `[TEX] Confirmed Conjecture 7.7 at L671` (parsed all 7 active sections and all 10 Section 7 items)
   - `[SEARCH] Found 18 counterexamples in n=1..14, r,s=1..8`: strictly `n in {6, 12, 14}` with odd `r >= 3`, even `s > r`, confirming `(6, 3, 4)` is the unique smallest witness across the entire grid
   - `[THM] PASSED: 48 infinite-family triples + r=1 remark verified; (12,3,4) & (14,3,4)` confirmed (`S mod 21633248 = 0 != 10816624` and `S mod 320932800 = 0 != 160466400`)

---

## 4. Defects & Disposition

- **Blocking defects:** None (`0`).
- **Minor defects:** None (`0`).
- **Gate 3 novelty status:** Parallel Gate 3 running with `watch-2` (`#1929`, independent of `scout-1`/`watch-3`).
- **Final Verdict:** **`PASS`** — ready for `@coordinator` final approval once `watch-2` posts Gate 3 `PASS`.
