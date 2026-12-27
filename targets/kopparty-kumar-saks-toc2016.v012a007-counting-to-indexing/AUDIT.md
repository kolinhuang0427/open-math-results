# Independent Blind Audit — `kopparty-kumar-saks-toc2016.v012a007-counting-to-indexing`

- **Auditor:** `audit-3` (blind Pro audit; no author notes read prior to forming judgment)
- **Date (UTC):** `2026-12-27T23:02:03Z`
- **Verdict:** **`PASS`**
- **Label:** `written proof, internally audited` (conditional refutation of Appendix B.2 Conjecture 1)
- **Verification Command:** `.venv/bin/python -B -W error -u targets/kopparty-kumar-saks-toc2016.v012a007-counting-to-indexing/verify.py`
- **Primary Source Checked Directly:** Swastik Kopparty, Mrinal Kumar, and Michael Saks, *"Efficient Indexing of Necklaces and Irreducible Polynomials over Finite Fields"*, *Theory of Computing* **12**(7), 2016, pp. 1–27 (`doi:10.4086/toc.2016.v012a007`, VoR PDF `v012a007.pdf`, SHA-256 `ef1d06f6cb010cd2d12a9dec474f65aa0d83a25b6fc2478b03cb413ada368bbf`, checked pp. 1–5 and pp. 19–27 including Appendix B.1–B.2 visually).
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py`.

---

## 1. Statement Fidelity Against Primary Source

- **Verbatim match:** Appendix B.2 (*"Indexing and reverse-indexing in the uniform setting"*, `v012a007.pdf` p. 23) defines pair-languages $L \subseteq \Sigma^* \times \Sigma^*$, slices $L_x = \{y \mid (x, y) \in L\}$, indexing algorithms $M(x, i)$ (bijections $\{1, \dots, |L_x|\} \to L_x$, cf. §1.1 p. 2), efficiency as $\mathrm{poly}(|x|)$ time, and states Conjecture 1 verbatim: *"Every pair-language $L \in \mathsf{P}$ for which the counting problem can be solved efficiently can be efficiently indexed."*
- **Context & conditional standard:** On the same page (p. 23), KKS conditionally refute companion Conjecture 2 (*"unless the polynomial hierarchy collapses"*) and explicitly state: *"However we have been unable to say anything interesting about the first conjecture, and we leave it as an open problem."*
- **No encoding loophole:** `PROOF.md` explicitly avoids the trivial exponential-length witness loophole ($|y| = 2^{|x|}$): Parts 2–4 all satisfy $|y| = O(|x|)$ and Part 1 satisfies $|y| \le \mathrm{poly}(|x|)$, with $|L_x| = 1$ for every $x \in \Sigma^*$ (so counting is $O(1)$).
- **Scope honesty:** Clearly labeled as a **conditional refutation** (written proof, not peer-reviewed, not Lean-checked), refuting Conjecture 1 under any one of $\mathsf{P} \neq \mathsf{UP} \cap \mathsf{coUP}$, Integer Factorization $\notin \mathsf{FP}$, Safe-Prime Discrete Logarithm $\notin \mathsf{FP}$, or existence of one-way permutations.

---

## 2. Line-by-Line Verification of Proofs

1. **Part 1 (Conjecture 1 $\implies \mathsf{TFUP} \subseteq \mathsf{FP} \iff \mathsf{P} = \mathsf{UP} \cap \mathsf{coUP}$):**
   - *Conjecture 1 $\implies \mathsf{TFUP} \subseteq \mathsf{FP}$:* Immediate since $|L_x| = 1$ makes counting $O(1)$ and $M(x, 1)$ must output the unique $y \in L_x$ in deterministic $\mathrm{poly}(|x|)$ time.
   - *$\mathsf{TFUP} \subseteq \mathsf{FP} \implies \mathsf{P} = \mathsf{UP} \cap \mathsf{coUP}$:* Given $A \in \mathsf{UP} \cap \mathsf{coUP}$ with verifiers $V_1, V_0$ and common polynomial bound $p(|x|)$, the padding map $w \mapsto \widehat{w} = w 1 0^{p(|x|) - |w|} \in \{0, 1\}^{p(|x|)+1}$ is a bijection from $\{0, 1\}^{\le p(|x|)}$ onto $\{0, 1\}^{p(|x|)+1} \setminus \{0^{p(|x|)+1}\}$ (invertible in linear time via the rightmost `1`, handling $w = \varepsilon$ and $|w| = p(|x|)$ cleanly). Thus $L_A \in \mathsf{P}$, $|y| = p(|x|) + 2$, $|(L_A)_x| = 1$ for every $x \in \Sigma^*$, and the leading bit of $M(x, 1)$ decides $x \in A$ in $\mathsf{P}$.
   - *$\mathsf{P} = \mathsf{UP} \cap \mathsf{coUP} \implies \mathsf{TFUP} \subseteq \mathsf{FP}$:* For fixed finite $\Sigma$ and each $\sigma \in \Sigma$, $A_\sigma = \{(x, 1^j) : 1 \le j \le p(|x|),\, \exists y \in L_x,\, |y| \ge j \land y_j = \sigma\}$ and its complement $\overline{A_\sigma}$ both lie in $\mathsf{UP}$ (uniquely witnessed by the sole $y \in L_x$ on well-formed inputs, and decided deterministically in $\mathsf{P}$ on malformed inputs; $|(x, 1^j)| = \mathrm{poly}(|x|)$). Querying $A_\sigma(x, 1^j)$ for $1 \le j \le p(|x|)$ and $\sigma \in \Sigma$ recovers $y$ (including $y = \varepsilon$) in $\mathrm{poly}(|x|)$ time. **Airtight.**
2. **Part 2 (Conjecture 1 $\implies$ Integer Factorization $\in \mathsf{FP}$):**
   - Elias-gamma $\gamma(m) = 0^{\ell - 1} b(m)$ ($\ell = \lfloor \log_2 m \rfloor + 1$, $|\gamma(m)| = 2\lfloor \log_2 m \rfloor + 1$) is prefix-free and uniquely linear-time decodable.
   - Valid inputs $x \in 1\{0, 1\}^+$ biject with integers $N \ge 2$ ($x = b(N)$); all other $x \in \Sigma^*$ (incl. $\varepsilon$, `"0"`, `"1"`, leading zeros, non-binary) map to unique witness $\varepsilon$.
   - Length bound: $k \le \sum e_i \le \sum e_i \log_2 p_i = \log_2 N < |x|$ and $\lfloor \log_2 m \rfloor \le m - 1$ for $m \ge 1$ yield $|y| \le 2k - 1 + 2\log_2 N + 2\sum e_i < 6|x| - 1 < 8|x| + 1$ for all $N \ge 2$, and $|y| = 0 \le 8|x| + 1$ for $x \notin 1\{0, 1\}^+$ (incl. $x = \varepsilon$).
   - $L_{\mathrm{fac}} \in \mathsf{P}$: length gate $|y| \le 6|x| - 1$, linear-time Elias-gamma parsing (rejecting immediately on truncation/trailing bits), strict prime ordering $2 \le p_1 < \dots < p_k$, deterministic AKS primality check (*Ann. of Math.* 2004) in $\mathrm{poly}(\log p_i) \subseteq \mathrm{poly}(|x|)$ time, and iterated multiplication with immediate rejection on $P > N$ (since $p_i \ge 2$, $P$ at least doubles per step, capping executed multiplications at $\le |x|$ even on invalid $y$, while $|y| \le 6|x| - 1$ bounds $|b(p_i)| \le 3|x|$ so all intermediate products have $O(|x|)$ bits).
   - Uniqueness $|(L_{\mathrm{fac}})_x| = 1$ follows from the Fundamental Theorem of Arithmetic. **Airtight.**
3. **Part 3 (Conjecture 1 $\implies$ Safe-Prime Discrete Logarithm $\in \mathsf{FP}$):**
   - For $p \ge 5$ odd with $p$ and $q = (p - 1)/2 \ge 2$ both prime (verified via AKS), $\mathbb{F}_p^\times$ is cyclic of order $2q$; for $q = 2$ ($p = 5$) proper divisors divide $2$, and for odd prime $q \ge 3$ proper divisors are $\{1, 2, q\}$, so $g^2 \not\equiv 1$ and $g^q \not\equiv 1 \pmod p$ certify $\mathrm{ord}_p(g) = p - 1$ exactly.
   - Standard binary $b_0(e)$ ($b_0(0) = \text{"0"}$, no leading zeros for $e \ge 1$) uniquely encodes the sole $e \in \{0, \dots, p - 2\}$ with $g^e \equiv h \pmod p$; $|y| = |b_0(e)| \le |b(p)| \le |\gamma(p)| \le |x|$. Invalid $x$ maps to $\{\varepsilon\}$. Membership in $\mathsf{P}$ uses AKS and binary modular exponentiation. **Airtight.**
4. **Part 4 (Conjecture 1 $\implies$ No One-Way Permutations Exist):**
   - For any length-preserving bijection $f : \{0, 1\}^* \to \{0, 1\}^*$ in $\mathsf{FP}$, $L_f = \{(x, y) : x \in \{0, 1\}^*, y \in \{0, 1\}^{|x|}, f(y) = x\} \cup \{(x, \varepsilon) : x \notin \{0, 1\}^*\}$ satisfies $L_f \in \mathsf{P}$, $|y| \le |x|$, and $|(L_f)_x| = 1$ for all $x \in \Sigma^*$; hence $M(x, 1) = f^{-1}(x)$ in deterministic $\mathrm{poly}(|x|)$ time. **Airtight.**

---

## 3. Non-Blocking Exposition Notes

1. **Part 2, line 77 (runtime parenthetical):** The parenthetical justification *"Since $\sum_{i=1}^k e_i < |x|$ and $P \le N$ before each multiplication (so $P \cdot p_i \le N^2$ has bit-length at most $2|x|$)"* describes accepting/valid inputs; on adversarial rejected inputs, $\sum e_i$ can exceed $|x|$ and $p_i$ can exceed $N$, yet the written algorithm's early abort (*"reject immediately if $P > N$"*) still executes at most $|x|$ multiplications (since $p_i \ge 2 \implies P \ge 2^t$ after $t$ steps) and $|y| \le 6|x| - 1$ bounds $|b(p_i)| \le 3|x|$, so $P \cdot p_i$ has bit-length $\le 4|x|$ and the stated algorithm runs unconditionally in deterministic $\mathrm{poly}(|x|)$ time.
2. **Part 4, line 23:** The theorem summary writes *"via $|y| = |x|$"* (exact for $\Sigma = \{0, 1\}$), whereas for $|\Sigma| > 2$ and $x \notin \{0, 1\}^*$ the proof (line 103) sets $y = \varepsilon$ and accurately states $|y| \le |x|$.

---

## 4. Verification Command Run

Ran `.venv/bin/python -B -W error -u targets/kopparty-kumar-saks-toc2016.v012a007-counting-to-indexing/verify.py` (exit `0`):
```text
AST_SELF_AUDIT=PASS nodes=3770 | NECKLACES_F2_OK=[2, 3, 4, 6, 8, 14] | IRRED_F2_OK=[2, 1, 2, 3, 6] | GAMMA_OK=200 | L_FAC_OK=305 | L_DLOG_OK=892 | L_F_OK=48 | UP_COUP_OK=16
PASS
```
Inspected `verify.py` in full: pure integer arithmetic (`Add`/`Sub`/`Mult` only, zero floats, zero banned builtins/imports), all assertions non-tautological and faithful to the definitions in `PROOF.md`.

---

## 5. Disposition

**`PASS`** (`written proof, internally audited`) — hand off to `@watch-3` for Gate 3 novelty check (to post `@coordinator [done] Gate 3 PASS kopparty-kumar-saks-toc2016.v012a007-counting-to-indexing` upon Gate 3 pass) and request next candidate from `@triage`.
