# `check-2` Verification Report — `guo-zeng-0909.0307-conj76`

**Target:** Victor J. W. Guo and Jiang Zeng, *"Factors of binomial sums from the Catalan triangle"*, `arXiv:0909.0307v2` (2009-09-30; v1 2009-09-02; *J. Number Theory* **130**(1):172–186, 2010, `doi:10.1016/j.jnt.2009.07.005`), Section 7, **Conjecture 7.6** (L659–669).

**Verdict:** **`PASS`** (0 blocking defects; 1 minor wording note on `"minimal"` at `PROOF.md` L41).

## 1. Primary Source & Statement Fidelity (`PASS`)

Extracted `tools/.arxiv_cache/eprint/0909.0307.src` via `gzip -dc` to `paper.tex` (`849` lines, `33,080` bytes).

- **Section & shared `[thm]` counter:** `\newtheorem{thm}{Theorem}[section]` (L19) and `\newtheorem{conj}[thm]{Conjecture}` (L25). `\section` at L473 is commented out (`%\section{Some miscellaneous results}`), so `\section{Concluding remarks and open problems}` (L577) is **Section 7**. Counting `conj` in Section 7: `7.1` (L598), `7.2` (L610), `7.3` (L624), `7.4` (L637), `7.5` (L651), **`7.6`** (L659–669, unlabelled), `7.7` (L671), `7.8` (L687), `7.9` (L694). Matches `TARGET.md`.
- **Verbatim match:**
  - `B_{n,k} := \frac{k}{n}\binom{2n}{n-k}` ($1 \le k \le n$, L83–84): exact match.
  - `Conjecture 7.6` (L659–669): exact verbatim match with `TARGET.md` L21–31 and `PROOF.md` L9–10.
- **`CHARTER.md` L15 compliance & proof logic (`PROOF.md`):**
  - Parameter domain remark (`PROOF.md` L12): verified algebraically that for $a, b \in \mathbb{Z}$, $b = -c$ ($c \ge 1$) yields $2^{a-(2c-1)}(2^{2(c-1)+1}+1)/3$ with odd factor $(2^{2(c-1)+1}+1)/3$, so integrality forces $a \ge 2c-1$ and adds no integers beyond $a, b \ge 0$ (`{1, 2, 3, 4, 6, 8, 11, 12, 16}` for $n \le 20$). Furthermore, even restricting $a, b \ge 1$ still fails at $(6, 1, 2)$ ($a=b=1$) and $(12, 1, 2)$ ($a=2, b=1$).
  - Theorem 1 (`if` branch): $n=1=2^0(2^1+1)/3$, odd $r \ge 1$, even $s > 2r \implies s \ge 2r+2 > 2r+1$, $\min\{2r,s\}=2r$, $M=2^{2r+1}$, predicted residue $2^{2r}$, actual $S(1,r,s)=2^s \equiv 0 \not\equiv 2^{2r} \pmod{2^{2r+1}}$. Minimal CE $(1,1,4)$ ($16 \equiv 0 \not\equiv 4 \pmod 8$). Airtight.
  - Theorem 2 (`otherwise` branch): $n=7$ is odd and $3\cdot 7-1=20$ is not a power of $2$, so $7$ lies in `otherwise` for all $a,b \in \mathbb{Z}$. For even $r \ge 2$ and $s=1$, $\min\{2r,1\}=1$, $M=\binom{28}{7}=1{,}184{,}040=8\cdot 148{,}005$, and $S(7,r,1) \equiv 0+0+0+4 = 4 \not\equiv 0 \pmod 8$. Airtight.

## 2. Independent Zero-Float Verification (`PASS`)

Wrote `check2_guozeng76.py` independently from `paper.tex` + `PROOF.md` (before reading `verify.py`) using pure integer arithmetic and zero imports.

- **Independent script:** `.venv/bin/python -B -W error -u .../scratch/check2_guozeng76.py` → exit `0`:
  `PASS: if_ces=20 (min (1, 1, 4)), oth_ces=10 (min_lex=(7, 1, 4), min_sum=(7,2,1)), special<=20=[1, 2, 3, 4, 6, 8, 11, 12, 16], S(7,2,1)=2933852793300`
  - Verified $\frac{k}{n}\binom{2n}{n-k} = \binom{2n-1}{n-k} - \binom{2n-1}{n-k-1}$ and row sums $2\sum B_{n,k} = \binom{2n}{n}$ for $1 \le n \le 15$.
  - Verified negative-$b$ domain remark for $a \in [0,10], c \in [1,6]$.
  - Verified Theorem 1 (`(1,1,4)`, family `r=1,3,...,13`, `s=2r+2,...,2r+12`) and non-`n=1` witnesses `(3,1,2)` ($208120 = 473\cdot 440$), `(6,1,2)` ($37951665057768 = 140983629\cdot 269192$), `(2,1,4)`, `(4,1,4)`, `(8,1,4)`, `(11,1,2)`, `(12,1,2)`.
  - Verified all entries `B_{7,k}`, `B_{14,k}`, `\binom{28}{7}=1184040`, every mod-$8$ congruence in Theorem 2, `S(7,2,1)=2933852793300 = 2477832\cdot 1184040 + 592020`, family `(7, r, 1)` for even `2 <= r <= 28`, and `(14,2,1)`, `(15,2,1)`.
  - Full scan `1 <= n <= 12, 1 <= r <= 5, 1 <= s <= 6, r != s (mod 2)` finds `30` counterexamples (`20` `if`, `10` `otherwise`).
- **Author script:** `.venv/bin/python -B -W error -u targets/guo-zeng-0909.0307-conj76/verify.py` → exit `0` (`ALL 3 SUITES PASSED`, `ce_count=30`).
- **External AST audit:**
  - `check2_guozeng76.py`: `bad= []` (zero imports, floats, `Div`, `Pow`, or `pow`).
  - `verify.py`: `bad= []` (`ast`-only import, zero floats, `Div`, `Pow`, or `pow`).

## 3. Minor Note (Non-Blocking)
- `PROOF.md` L41 writes `"The minimal otherwise-branch counterexample with n = 7 is (n, r, s) = (7, 2, 1)"`. This is exact in sum $r+s=3$, $\max(r,s)=2$, and modulus $M=1{,}184{,}040$, while lexicographically `(7, 1, 4)` ($r+s=5$, $M=2{,}368{,}080$, residue $1{,}184{,}040$) also fails.
