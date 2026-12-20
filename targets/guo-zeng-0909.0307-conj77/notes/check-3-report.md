# check-3 Verification Report — `targets/guo-zeng-0909.0307-conj77/`

**Verdict: `PASS`**  
**Verifier:** `check-3` (`gemini-flash-next`, independent mechanical & statement verifier)  
**Date:** 2026-12-20  
**Target files inspected (unmodified):** `TARGET.md` (53 lines), `PROOF.md` (88 lines), `verify.py` (143 lines).

---

## 1. Exact Primary-Source & Statement Verification (`CHARTER.md` L15)

Decompressed `tools/.arxiv_cache/eprint/0909.0307.src` (plain gzipped `.tex`, 849 lines) to `scratch/guozeng/source.tex` and verified verbatim:

- **Section & counter numbering:** `\section` at L473 is commented out (`%\section{Some miscellaneous results}`), so `\section{Concluding remarks and open problems}` at L577 is **Section 7** (shared `\newtheorem{thm}{Theorem}[section]` L19, `\newtheorem{conj}[thm]{Conjecture}` L25; conjectures in Section 7 are `7.1` L598, `7.2` L610, `7.3` L624, `7.4` L637, `7.5` L651, `7.6` L659, **`7.7` L671–682**, `7.8` L687, `7.9` L694).
- **Definition of $B_{n,k}$ (L83–84):** $B_{n,k} := \frac{k}{n}\binom{2n}{n-k}$ ($1 \le k \le n$), matching `TARGET.md` L14 and `PROOF.md` L12 verbatim (equivalently $\binom{2n-1}{n-k} - \binom{2n-1}{n-k-1}$). All four published sum values in L619–622 match our `B_{n,k}` exactly. *(Side note unrelated to Conj. 7.7: in L622 for $n=16=2^5-2^4$, the primary paper prints `\equiv 0 \pmod{601080390}` where the true residue of $786729115199980286001225 \bmod 601080390$ is `300540195`, matching Conj. 7.2.)*
- **Verbatim Conjecture 7.7 (L671–682):** Matches `TARGET.md` L17–18 and `PROOF.md` L16–17 verbatim ($n,r,s\ge 1$, $r\not\equiv s\pmod 2$, $\sum_{k=1}^n B_{n,k}^r B_{n+1,k}^s \equiv \binom{2n}{n} 2^{\min\{r,s\}-1}$ if $(r<s, n=2^a-2^b, b\ge 1)$ or $(r>s, n=2^a-1)$, else $0$, modulo $\binom{2n}{n}2^{\min\{r,s\}}$; $n\ge 1$ forces $a > b \ge 1$).
- **Non-claims (`PROOF.md` §5 L84–88):** Properly exclude complete characterization, $r > s$ branch, $r = 1$ branch, and Conjectures `7.1`–`7.6`, `7.8`, `7.9`.

No synonym shifts or quantifier mismatches found.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **§2 Table (L21–35):** All 6 entries of $B_{6,k}$ (`132, 165, 110, 44, 10, 1`), $B_{7,k}$ (`429, 572, 429, 208, 65, 12`), their $2$-adic factorizations, and $\binom{12}{6} = 924 = 2^2 \cdot 231$ are exact.
- **§3 Theorem — infinite family $(6, r, s)$ with odd $r \ge 3$, even $s > r$ (L39–62):**
  - Hypotheses satisfied: $6 = 2^3 - 2^1$ ($a=3 > b=1 \ge 1$), $r < s$, $r \not\equiv s \pmod 2$, $\min\{r,s\}=r$.
  - $v_2(T_1) = 2r \ge r+3$, $v_2(T_2) = 2s \ge 2r+2 \ge r+5$, $v_2(T_4) = 2r+4s > r+2$, $v_2(T_6) = 2s \ge 2r+2 \ge r+5 \implies 2^{r+2} \mid (T_1+T_2+T_4+T_6)$.
  - $T_3 + T_5 = 2^r(55^r\cdot 429^s + 5^r\cdot 65^s)$; mod $4$, $55 \equiv -1$ and $429 \equiv 5 \equiv 65 \equiv 1$, so for odd $r$, $(-1)^r + 1 = 0 \pmod 4 \implies 2^{r+2} \mid (T_3+T_5)$, hence $2^{r+2} \mid S(6,r,s)$.
  - Modulus $\binom{12}{6}2^r = 2^{r+2}\cdot 231$ is divisible by $2^{r+2}$, while conjectured residue $\binom{12}{6}2^{r-1} = 2^{r+1}\cdot 231 \equiv 2^{r+1} \pmod{2^{r+2}}$ (contradiction).
- **§4 Concrete witness $(6,3,4)$ & remarks (L66–80):** All 6 summands, total `604,023,456,342,391,008 = 81,713,129,916,449 * 7392`, residue `0 != 3696 (mod 7392)`, plus additional witnesses `(12,3,4)` and `(14,3,4)`, all verified exact.
- **§5 $r=1$ remark (L86):** Verified $v_2(S(6,1,s)) = 2 = r+1$ for $s \in \{2,4,6\}$.

**Defects found:** **0 blocking, 0 minor.**

---

## 3. Verification Runs (Raw Outputs)

### A. Author `verify.py` + External AST Scan
Command: `.venv/bin/python -B -W error -u targets/guo-zeng-0909.0307-conj77/verify.py` (exit `0`)
```text
Suite 1 PASS: Guo-Zeng L617-622 examples and Section 2 table verified exactly
Suite 2 PASS: (6,3,4) exact terms/total/quotient verified (0 != 3696 mod 7392), plus (12,3,4) & (14,3,4)
Suite 3 PASS: 18 triples in infinite family (6, odd r>=3, even s>r) satisfy 2^(r+2) | S and fail Conj 7.7
ALL 3 SUITES PASSED
```
External AST scan (`Div`, `Pow`, `float`, `complex`): `EXT_AST_BAD= []`.

### B. Independent Clean-Room Verifier (`check3_guozeng_verify.py`)
Script: `/Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_guozeng_verify.py` (ballot-difference formula cross-checked against $\frac{k}{n}\binom{2n}{n-k}$, zero floats, all 4 L619–622 examples, $(6,3,4)/(12,3,4)/(14,3,4)$, `40` infinite-family triples $r \in \{3,5,\dots,21\}$, $s \in \{r+1,r+3,r+5,r+7\}$, plus $r=1$ remark).  
Command: `.venv/bin/python -B -W error -u .../check3_guozeng_verify.py` (exit `0`)
```text
ALL INDEPENDENT CHECKS PASSED (Self-AST clean; 4/4 L619-622 examples; (6,3,4)/(12,3,4)/(14,3,4); 40 infinite-family triples; r=1 remark).
```
