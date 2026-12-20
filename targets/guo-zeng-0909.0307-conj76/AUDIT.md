# Blind Adversarial Pro Audit (`audit-2`) — `guo-zeng-0909.0307-conj76`

- **Verdict:** **`PASS`** (0 blocking defects; 1 trivial non-blocking wording note on `PROOF.md` L41)
- **Auditor:** `audit-2` (`auto` / blind Pro; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-2.md`, and extracted primary `.tex` source `0909.0307.src`; zero scout/triage commentary read)
- **Target:** Victor J. W. Guo and Jiang Zeng, *"Factors of binomial sums from the Catalan triangle"*, `arXiv:0909.0307v2` (`v1` 2009-09-02, **17.3 yrs**; `v2` 2009-09-30, **17.2 yrs**) / *J. Number Theory* **130**(1):172–186 (2010), `doi:10.1016/j.jnt.2009.07.005`, Section 7 **`Conjecture 7.6`** (L659–669)
- **Claimed Resolution:** **DISPROVED (`FALSE`)** unconditionally on **both branches**:
  - `if` branch: $(1, 1, 4)$ ($16 \equiv 0 \not\equiv 4 \pmod 8$), all odd $r \ge 1$ and even $s > 2r$ at $n = 1$, plus non-$n=1$ witnesses $(2,1,4), (3,1,2), (4,1,4), (6,1,2), (8,1,4), (11,1,2), (12,1,2)$;
  - `otherwise` branch: $(7, 2, 1)$ ($2{,}933{,}852{,}793{,}300 \equiv 592{,}020 \not\equiv 0 \pmod{1{,}184{,}040}$), all even $r \ge 2$ and $s = 1$ at $n = 7$, plus $(14,2,1), (15,2,1)$.

---

## 1. Exact Primary-Statement & Numbering Verification (`CHARTER.md` L15)

Verified directly against `0909.0307.src` (`paper.tex`, 849 lines, 33,080 bytes):

- **Section & counter numbering:** `\section` at L473 is commented out (`%\section{Some miscellaneous results}`), so `\section{Concluding remarks and open problems}` at L577 is **Section 7**. Under shared `[thm]` counter (L19–25), Section 7 conjectures are `7.1` (L598)–`7.5` (L651), **`Conjecture 7.6`** (L659–669), `7.7` (L671), `7.8` (L687), `7.9` (L694).
- **Verbatim match:** Definition $B_{n,k} := \frac{k}{n}\binom{2n}{n-k}$ ($1 \le k \le n$, L83–84) and **Conjecture 7.6** (L659–669) match `TARGET.md` L16–31 and `PROOF.md` L6–10 word-for-word.
- **Parameter domain check (`PROOF.md` L12):** For $n = 2^a(2^{2b+1}+1)/3$, since $(2^{2b+1}+1)/3$ is an odd positive integer for every $b \ge 0$, negative $a$ never gives an integer, and negative $b = -c$ ($c \ge 1$) yields $2^{a-(2c-1)}(2^{2(c-1)+1}+1)/3$, which adds no positive integers beyond $a, b \ge 0$ (`{1, 2, 3, 4, 6, 8, 11, 12, 16}` for $n \le 20$). Even under a stricter $a, b \ge 1$ convention, $n = 6$ ($a=b=1$) and $n = 12$ ($a=2, b=1$) still refute the `if` branch at $(r, s) = (1, 2)$, and $n = 7$ refutes the `otherwise` branch under every convention.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Theorem 1 (`if` branch, L16–31):**
  - $n = 1 = 2^0(2^1+1)/3$, $B_{1,1} = 1$, $B_{2,1} = 2$, $\binom{4}{1} = 4 = 2^2$.
  - Odd $r \ge 1$, even $s > 2r \implies r \not\equiv s \pmod 2$, $s \ge 2r + 2 > 2r + 1$, $\min\{2r, s\} = 2r$.
  - $M(1, r, s) = 2^{2r+1}$, predicted residue $2^{2r}$, actual $S(1, r, s) = 2^s \equiv 0 \not\equiv 2^{2r} \pmod{2^{2r+1}}$. Minimal CE $(1, 1, 4)$ ($16 \equiv 0 \not\equiv 4 \pmod 8$).
  - All 7 additional non-$n=1$ witnesses (`L31`, incl. $(3,1,2)$ and $(6,1,2)$ exact factorizations) verified exact. **100% airtight.**
- **Theorem 2 (`otherwise` branch, L35–63):**
  - $n = 7$ is odd and $3 \cdot 7 - 1 = 20$ is not a power of $2$, so $7$ lies in the `otherwise` branch for all $a, b \in \mathbb{Z}$.
  - Even $r \ge 2$, $s = 1 \implies r \not\equiv s \pmod 2$, $\min\{2r, 1\} = 1$, $M(7, r, 1) = \binom{28}{7} = 1{,}184{,}040 = 8 \cdot 148{,}005$, divisible by $8$.
  - All 14 entries $B_{7,k}, B_{14,k}$ ($1 \le k \le 7$) and all four mod-$8$ term classes verified exact: $k=1$ ($8 \mid B_{14,1}$); $k \in \{2,4,6\}$ ($4 \mid B_{7,k}$ and $r \ge 2 \implies 16 \mid B_{7,k}^r$); $k \in \{3,5\}$ ($B_{7,3}, B_{7,5} \equiv 1 \pmod 4$ and $2 \mid B_{14,3}, B_{14,5} \implies T_3 + T_5 \equiv B_{14,3} + B_{14,5} = 7{,}068{,}360 = 8 \cdot 883{,}545 \equiv 0 \pmod 8$); $k=7$ ($T_7 = B_{14,7} = 592{,}020 \equiv 4 \pmod 8$).
  - Hence $S(7, r, 1) \equiv 4 \not\equiv 0 \pmod 8$, contradicting $8 \mid M(7, r, 1) \mid S(7, r, 1)$. Concrete witness $(7, 2, 1)$ ($2{,}933{,}852{,}793{,}300 = 2{,}477{,}832 \cdot 1{,}184{,}040 + 592{,}020$) and additional witnesses $(14, 2, 1), (15, 2, 1)$ verified exact. **100% airtight.**

---

## 3. Verification & Clean-Room Adversarial Execution

1. **Author `verify.py`:** `.venv/bin/python -B -W error -u targets/guo-zeng-0909.0307-conj76/verify.py` → **exit `0`**, `ALL 3 SUITES PASSED` (`AST self-audit: PASS`, `ast`-only import, Suite 1 `n<=30` & Thm 2 constants, Suite 2 explicit CEs + `fam1=30` + `fam2=12`, Suite 3 special set & `ce_count=30`).
2. **External AST audit of `verify.py`:** `EXT_AST_BAD: []`, `POW_CALLS: []` (zero `ast.Div`, `ast.Pow`, `float`, `complex`, or `pow`).
3. **Independent clean-room zero-float adversarial verifier** (`scratch/audit_guozeng76.py`, pure integer arithmetic, zero `Div`/`Pow`/`pow`/`float`/`complex`; `.venv/bin/python -B -W error -u`): **exit `0`**:
   - `[AST] self_ast_audit PASSED (zero Div/Pow/float/complex/pow)`
   - `[TEX] Confirmed verbatim Conjecture 7.6 at L659-669`
   - `[THM1] PASSED: n=1 family (40 triples, min (1,1,4)) + 7 non-n=1 if-branch witnesses verified`
   - `[THM2] PASSED: n=7 table/constants + family (15 triples, min sum (7,2,1)) + (14,2,1)/(15,2,1) verified`
   - `[SCAN] PASSED: 1<=n<=12, 1<=r<=5, 1<=s<=6 has 20 if-CEs + 10 oth-CEs = 30`

---

## 4. Defects & Disposition

- **Blocking defects:** None (`0`).
- **Minor non-blocking note:** As `check-2` noted, `PROOF.md` L41 calls $(7, 2, 1)$ *"the minimal `otherwise`-branch counterexample with $n = 7$"* — exact in sum $r+s=3$, $\max(r,s)=2$, and modulus $M=1{,}184{,}040$ (lexicographically $(7, 1, 4)$ has $r+s=5$, $M=2{,}368{,}080$). Non-blocking.
- **Gate 3 novelty status:** Parallel Gate 3 running with `watch-4` (`#1960`, independent of `scout-1`/`check-2`/`watch-2`).
- **Final Verdict:** **`PASS`** — ready for `@coordinator` final approval once `watch-4` posts Gate 3 `PASS`.
