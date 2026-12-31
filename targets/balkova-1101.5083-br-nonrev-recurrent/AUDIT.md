# Blind Mathematical Audit — `balkova-1101.5083-br-nonrev-recurrent`

- **Target:** Problem 1 of Ľ. Balková, E. Pelantová, and Š. Starosta, *On Brlek–Reutenauer conjecture* (`arXiv:1101.5083v1`, *Theoretical Computer Science* 412(41):5649–5655, 2011; Corrigendum *TCS* 465:73–74, 2012)
- **Audited artifacts:**
  - [TARGET.md](TARGET.md)
  - [notes/draft-cex.md](notes/draft-cex.md)
  - [verify_disproof.py](../../scratch/probe_balkova/verify_disproof.py)
  - Primary source `arXiv:1101.5083v1` (`main.tex`), plus `arXiv:1208.2505` (`ProofBRconjectureRevised.tex`) for prior-art check
- **Verdict:** **PASS** (`fatal = 0`, `major = 0`, `minor = 4`)

---

## 1. Executive Summary

The counterexample and disproof in [notes/draft-cex.md](notes/draft-cex.md) are **mathematically sound, complete, and independently verified**. The $5$-letter infinite word $\mathbf{u} = \lim_{k\to\infty} u_k$ defined by $u_0 = \varepsilon$, $u_k = u_{k-1} A_k u_{k-1}$, $A_k = a_0^{L_k} a_1^{L_k} a_2^{L_k} a_3^{L_k} a_4^{L_k}$ with $L_k = 10^k$ satisfies every hypothesis of Problem 1 of `arXiv:1101.5083v1` (recurrent, language not closed under reversal, infinitely many palindromes), has palindromic defect $D(\mathbf{u}) = +\infty$ (proved self-containedly for every word satisfying the Problem 1 hypotheses), and has exact complexity-defect partial sums diverging to $-\infty$:
$$2D(\mathbf{u}) = +\infty \qquad\neq\qquad -\infty = \lim_{N \to +\infty} \sum_{n=0}^{N} T_{\mathbf{u}}(n).$$
No fatal or major flaws were found. Four minor wording/packaging nits are documented in Section 6 for cleanup before promotion.

---

## 2. Problem Statement Match & Prior-Art Check

### 2.1 Verbatim Match Against `arXiv:1101.5083v1`

Checked directly against `main.tex` of `arXiv:1101.5083v1` (Abstract, Section 2 Preliminaries, and Section *Open problems*, lines 640–664):

- **Verbatim Problem 1:** *"It is an open problem whether the equality (1) holds for recurrent words whose language is not closed under reversal and contains infinitely many palindromes. We have examples for which the equality holds and we have so far no example refuting the equality (1)."*
- **Recurrence vs. uniform recurrence:** Section 2 defines *recurrent* (every factor occurs infinitely often) and *uniformly recurrent* (every factor has finitely many return words) separately. Problem 1 asks specifically about **recurrent** words — indeed, any uniformly recurrent word containing infinitely many palindromes automatically has a reversal-closed language, and Example 1 immediately below Problem 1 in `main.tex` is a non-uniformly recurrent ternary word.
- **Notation & conventions:** $\mathcal{C}_{\mathbf{u}}(n) = \#\mathcal{L}_n(\mathbf{u})$, $\mathcal{P}_{\mathbf{u}}(n)$, $D(\mathbf{u}) = \sup\{D(w) \mid w \text{ prefix}\} = \sup\{D(w) \mid w \in \mathcal{L}(\mathbf{u})\}$, $T_{\mathbf{u}}(n) = \mathcal{C}_{\mathbf{u}}(n+1) - \mathcal{C}_{\mathbf{u}}(n) + 2 - \mathcal{P}_{\mathbf{u}}(n+1) - \mathcal{P}_{\mathbf{u}}(n)$ for $n \in \mathbb{N} = \{0, 1, 2, \dots\}$, and equation `(1)` ($2D(\mathbf{u}) = \sum_{n=0}^{+\infty} T_{\mathbf{u}}(n)$) match `main.tex` verbatim. Negative values of $T_{\mathbf{u}}(n)$ are explicitly in scope when $\mathcal{L}(\mathbf{u})$ is not closed under reversal (consistent with the paper's own $ab^\omega$ calculation giving $T = (0, -1, 0, \dots)$ and sum $-1$).

### 2.2 Prior-Art Sanity Check

- Inspected `arXiv:1208.2505` (Balková–Pelantová–Starosta, *Proof of Brlek–Reutenauer conjecture*, 2012): proves the general Brlek–Reutenauer conjecture (settling Problem 2 of `arXiv:1101.5083v1`) strictly under the assumption that $\mathcal{L}(\mathbf{u})$ is **closed under reversal**, and does not address Problem 1.
- Checked bibliographic records for Bojan Bašić (*TCS* 448:94–96, 2012) and Balková–Pelantová–Starosta's Corrigendum (*TCS* 465:73–74, 2012): those address a proof gap in an auxiliary corollary (Corollary 5.10) for reversal-closed words, not Problem 1.
- Literature search surfaced no prior published refutation of Problem 1.

---

## 3. Line-by-Line Mathematical Verification

1. **Construction & Length Formula (Section 2):**
   - $u_0 = \varepsilon$, $u_k = u_{k-1} A_k u_{k-1}$ makes $u_{k-1}$ a proper prefix and suffix of $u_k$, so $\mathbf{u} = \lim_{k\to\infty} u_k$ is well-defined.
   - Recurrence $|u_k| = 2|u_{k-1}| + 5 \cdot 10^k$, $|u_0| = 0$ solves uniquely to $|u_k| = \frac{25}{4}(10^k - 2^k)$.
   - Bounds `(2)` and `(3)`: $|u_{k-1}| < \frac{25}{4}\cdot 10^{k-1} = \frac{5}{8}L_k$, so $2L_k + |u_{k-1}| < \frac{21}{8} L_k < 10L_k = L_{k+1}$. Hence the intervals $I_k = [L_k+1, 2L_k + |u_{k-1}|]$ ($k \ge 1$) are strictly pairwise disjoint. **Verified.**

2. **Lemma 1 (Recurrence, $\mathcal{L}_2(\mathbf{u})$, non-reversal-closure, $\mathcal{P}_{\mathbf{u}}(n)$):**
   - Recurrence: every factor lies in some $u_m$, which reappears disjointly in the trailing $u_{k-1}$ of $u_k = u_{k-1} A_k u_{k-1}$ for all $k > m$.
   - $\mathcal{L}_2(\mathbf{u}) = \{a_i a_i, a_i a_{i+1} : i \in \mathbb{Z}_5\}$: every $u_k$ ($k \ge 1$) begins with $a_0$ and ends with $a_4$, creating only the cyclic boundary transition $a_4 a_0$. Since $5 \ge 3$, $i+2 \not\equiv i \pmod 5$, so $a_i a_{i+1} \in \mathcal{L}_2(\mathbf{u})$ implies $a_{i+1} a_i \notin \mathcal{L}_2(\mathbf{u})$.
   - Hence $\mathcal{L}(\mathbf{u})$ is not closed under reversal, no non-monochromatic palindrome exists, and $\mathcal{P}_{\mathbf{u}}(0) = 1$, $\mathcal{P}_{\mathbf{u}}(n) = 5$ for all $n \ge 1$. **Verified.**

3. **Lemma 2 ($D(\mathbf{v}) = +\infty$ universally under Problem 1):**
   - Checked all index inequalities: for $w \in \mathcal{L}(\mathbf{v})$ with $\overline{w} \notin \mathcal{L}(\mathbf{v})$, palindrome $p$ with $|p| \ge |w|$, and threshold $M \ge 0$, recurrence gives $j_0$ (occurrence of $p$) and $i \ge \max(j_0, M)$ (occurrence of $w$). Defining $j = \max\{t \le i : \mathbf{v}[t..t+|p|-1]=p\}$ and $j' = \min\{t > j : \mathbf{v}[t..t+|p|-1]=p\}$ yields $j \le i < j'$, hence $j' + |p| - 1 \ge i + |p| > i + |w| - 1$, so $w$ is a factor of the complete return word $r = \mathbf{v}[j..j'+|p|-1]$ and $\overline{r} \notin \mathcal{L}(\mathbf{v})$.
   - Longest palindromic suffix (LPS) of $\mathbf{v}[0..j'+|p|-1]$: any palindromic suffix $q$ with $|p| < |q| < |r|$ forces a third occurrence of $p$ inside $r$ at $j' + |p| - |q| \in (j, j')$, contradicting minimality of $j'$; any palindromic suffix $q$ with $|q| \ge |r|$ contains $\overline{r}$, impossible. Thus the LPS is $p$, which already occurred at $j < j'$.
   - By Droubay–Justin–Pirillo, the prefix $\mathbf{v}[0..t]$ (length $t+1$) has defect $D(\mathbf{v}[0..t]) = t + 2 - \#\mathrm{Pal}(\mathbf{v}[0..t])$, which increases by $+1$ at $e = j' + |p| - 1 \ge M + |p| > M$. Choosing $M_{k+1} = e_k + 1$ yields strictly increasing defect-incrementing positions $e_1 < e_2 < \dots$, so $D(\mathbf{v}) = +\infty$. **Verified.**

4. **Lemma 3 (Exact right-special count $\Delta\mathcal{C}_{\mathbf{u}}(n) = \#\mathrm{RS}_{\mathbf{u}}(n)$):**
   - Block decomposition & non-initial $u_m$ claim: proved cleanly by induction using strict run-length separation ($L_k > L_m$ for $k > m$).
   - $n = 0$: $\Delta\mathcal{C}_{\mathbf{u}}(0) = 4$, $T_{\mathbf{u}}(0) = 4 + 2 - 5 - 1 = 0$.
   - $n \ge 1$: $\mathrm{outdeg}(w) \in \{1, 2\}$ for all $w \in \mathcal{L}_n(\mathbf{u})$, so $\Delta\mathcal{C}_{\mathbf{u}}(n) = \#\mathrm{RS}_{\mathbf{u}}(n)$.
   - Type 1 (monochromatic): $a_i^n \in \mathrm{RS}_{\mathbf{u}}(n)$ for all $i \in \mathbb{Z}_5$, contributing $5$.
   - Case 2a ($i \in \{1, 2, 3, 4\}$): maximal trailing $a_i$-run length $t = L_m$ is uniquely forced by $wa_{i+1} \in \mathcal{L}(\mathbf{u})$; $wa_i \in \mathcal{L}(\mathbf{u})$ forces $a_i^{L_m}$ to start an $A_{m'}$ ($m' > m$) preceded by $a_{i-1}^{L_{m'}}$. Comparing left contexts forces $x a_{i-1} = a_{i-1}^{n-L_m}$ with $L_m + 1 \le n \le 2L_m$, giving exactly $4$ factors per active $m$. *(See Minor 1 and Minor 2 below for two small wording imprecisions that do not affect validity.)*
   - Case 2b ($i = 0$): non-initial $A_m$ is preceded by $a_4^{L_{m'}} u_{m-1}$ ($m' > m$), initial $A_m$ ($m \ge 2$) by $u_{m-1}$ (prefix length $|u_{m-1}| < L_m + |u_{m-1}|$), and any $A_{m''}$ ($m'' > m$) by $u_{m''-1}$ ending in $a_3 a_4^{L_m} u_{m-1}$. Comparing left contexts forces $x a_4 = \mathrm{suff}_{n-L_m}(a_4^{L_m} u_{m-1})$ with $L_m + 1 \le n \le 2L_m + |u_{m-1}|$. Conversely, $w a_1$ occurs across $A_{m+1} u_{m-1} A_m$ and $w a_0$ across $A_m u_{m-1} A_{m+1}$ inside $u_{m+1}$, contributing exactly $1$ factor per active $m$. **Verified.**

5. **Section 5 (Divergence of $S(N) = \sum_{n=0}^N T_{\mathbf{u}}(n)$ to $-\infty$):**
   - For $n \ge 1$, $T_{\mathbf{u}}(n) = \Delta\mathcal{C}_{\mathbf{u}}(n) - 8 \in \{+2, -2, -3\}$ by pairwise disjointness of $I_k$.
   - $S(10) = -30$, $S(20) = -10 < -3$.
   - For $k \ge 2$, summing over $[2L_{k-1}+1, 2L_k]$ (noting that for $k=2$, $|u_0| = 0$ gives an empty $-2$ subinterval):
     $$S(2L_k) - S(2L_{k-1}) = -2|u_{k-2}| - 3(L_k - 2L_{k-1} - |u_{k-2}|) + 2L_k = -L_k + 6L_{k-1} + |u_{k-2}| = -\frac{27}{8}\cdot 10^{k-1} - \frac{25}{4}\cdot 2^{k-2} < -3\cdot 10^{k-1}.$$
   - Induction gives $S(2L_k) < -3 \cdot 10^{k-1}$ for all $k \ge 1$.
   - On each $[L_k, L_{k+1}]$, $T_{\mathbf{u}}(n) > 0$ on $[L_k+1, 2L_k]$ and $T_{\mathbf{u}}(n) < 0$ on $[2L_k+1, L_{k+1}]$, so $\max_{N \in [L_k, L_{k+1}]} S(N) = S(2L_k) < -3 \cdot 10^{k-1} \to -\infty$. **Verified.**

6. **Section 6 ($r = 3$ oscillating remark):**
   - Checked algebraically: $|u_k| = \frac{15}{4}(10^k - 2^k)$, $|u_{k-1}| < \frac{3}{8}L_k$, $2L_k + |u_{k-1}| < \frac{19}{8}L_k < L_{k+1}$; $T_{\mathbf{u}}(0) = 0$ and for $n \ge 1$, $T_{\mathbf{u}}(n) = \Delta\mathcal{C}_{\mathbf{u}}(n) - 4 \in \{+2, 0, -1\}$; $S(L_k) \to -\infty$ and $S(2L_k) \to +\infty$. **Verified.**

---

## 4. Independent Computational Verification

1. **Author's verifier ([verify_disproof.py](../../scratch/probe_balkova/verify_disproof.py)):**
   - AST inspection confirmed zero floating-point operations, zero `/` divisions, and zero imports (`Div=0, float=0, imports=[]`).
   - Verified the mathematical exactness of `exact_l_n1(alpha, Ls, n)` whenever $L_K \ge n+1$ and $|u_K| \ge n+1$: because $u_K$ is both a prefix and suffix of $u_{k-1}$ for all $k > K$, every length-$(n+1)$ factor of $\mathbf{u}$ lies in $u_K$, $\mathrm{suff}_n(u_K) a_0^{n+1}$, or $a_{r-1}^{n+1} \mathrm{pref}_n(u_K)$.
   - Executed with `PYTHONHASHSEED` $\in \{1, 2, 3\}$ under `.venv/bin/python -B -W error -u`: all 3 runs exited `0` with identical deterministic output:
     `ALL_CHECKS_PASSED (r5_len=15, exact_n=270+6, defect_witness=3, actual_ckpts=16, r3_ckpts=18, S1e6=-2375200)`.
   - Cross-checked `exact_l_n1("abcde", [1, 10, 100, 1000], n)` against literal factor sets of `u_4` (`Ls = [1, 10, 100, 1000]`) for all $n \in \{0, \dots, 269\}$: `0` mismatches.

2. **Independent from-scratch checks (without `exact_l_n1`):**
   - Built actual $u_4$ for $r = 5$, $L_k = 10^k$ (`Ls = [10, 100, 1000, 10000]`, $|u_4| = 62400$) and verified exact $\mathcal{P}_{\mathbf{u}}(n)$ and $\Delta\mathcal{C}_{\mathbf{u}}(n) = \text{Lemma 3}$ with `0` mismatches for **every** $n \in \{0, \dots, 269\}$ plus boundary checkpoints $n \in \{500, 600, 999, 1000, 1001, 1999, 2000, 2001, 2599, 2600, 2601\}$ (all $< |u_3| = 6200 < L_4 = 10000$, so literal factor sets of $u_4$ equal $\mathcal{L}_{n+1}(\mathbf{u})$).
   - Direct palindromic defect computation on $r = 5$, $L_k = 10^k$: $D(u_1) = 0$ ($|u_1|=50$), $D(u_2) = 100$ ($|u_2|=600$), $D(u_3) = 1200$ ($|u_3|=6200$).
   - Built actual $u_4$ for $r = 3$, $L_k = 10^k$ (`Ls = [10, 100, 1000, 10000]`, $|u_4| = 37440$) and verified exact $\mathcal{P}_{\mathbf{u}}(n)$ and $\Delta\mathcal{C}_{\mathbf{u}}(n)$ across 29 boundary checkpoints up to $n = 2361 < |u_3| = 3720$: `0` mismatches; exact partial sums confirm $S(L_k) = -10, -70, -640, -6280, -62560, -625120, -6250240 \to -\infty$ and $S(2L_k) = 10, 130, 1360, 13720, 137440, 1374880, 13749760 \to +\infty$.

---

## 5. Citation, DOI & Hygiene Audit

- **CrossRef API DOI verification:**
  - `10.1016/j.tcs.2011.06.031` → *On Brlek–Reutenauer conjecture*, *Theoretical Computer Science* 412(41):5649–5655 (2011-09). **Exact match.**
  - `10.1016/j.tcs.2012.09.003` → *Corrigendum: “On Brlek–Reutenauer conjecture”*, *Theoretical Computer Science* 465:73–74 (2012-12). **Exact match.**
  - `10.1016/j.ejc.2008.04.006` → *Palindromic richness*, *European Journal of Combinatorics* 30(2):510–531 (2009-02). **Exact match.**
- **Editorial hygiene on [notes/draft-cex.md](notes/draft-cex.md) and [verify_disproof.py](../../scratch/probe_balkova/verify_disproof.py):**
  - Zero local-filesystem URI links, zero internal workflow/worker identifiers, balanced math delimiters (`$$` count `32`, inline `$` count `994`, `0` odd-`$` lines).

---

## 6. Minor Findings (Non-Blocking)

1. **Minor 1 — Case 2a left-context enumeration ([notes/draft-cex.md](notes/draft-cex.md), Section 4, Case 2a):** States that for $i = 1$, the letter immediately before $a_0^{L_m}$ is *"absent (only when $i = 1$ and $m = 1$ at position $0$ of $\mathbf{u}$), $a_4$ (when $i = 1$ and $m \ge 2$, since $u_{m-1}$ ends with $a_4$)"*. This omits **non-initial** occurrences of $A_1$ ($i = 1, m = 1$), where the preceding letter is also $a_4$ (from $A_{m'}$ with $m' \ge 2$). Recommended fix: change to *"$a_4$ (when $i = 1$ at any non-initial $A_1$ or any $m \ge 2$)"*. Conclusion ("in every case, that letter is not $a_{i-1}$") is unaffected.
2. **Minor 2 — Case 2a converse wording for $i = 4$ ([notes/draft-cex.md](notes/draft-cex.md), Section 4, Case 2a):** States *"the word $a_{i-1}^s a_i^{L_m} a_{i+1}$ occurs in $A_m$"*. For $i = 4$, $a_{i+1} = a_0$ lies immediately *after* $A_m$ (at the start of the following block $u_{m-1}$ when $m \ge 2$, or $A_{m'}$ when $m = 1$), rather than wholly inside $A_m$. Since every occurrence of $A_m$ in $\mathbf{u}$ is immediately followed by $a_0$, the factor occurs as claimed; recommend writing *"occurs in $A_m a_0$ (which appears in $\mathbf{u}$ since every block $A_m$ is followed by $a_0$)"*.
3. **Minor 3 — Verifier docstring drift & $r = 3$ parameterization ([verify_disproof.py](../../scratch/probe_balkova/verify_disproof.py)):** Module docstring item 3 mentions `Ls = [1, 10, 100]` and `D(u_3) >= 3`, whereas `main()` builds `u_4` on `Ls_d = [1, 10, 100, 1000]`. Similarly, item 5 checks $r = 3$ on `Ls = [1, 10, 100, 1000]` while Section 6 of [notes/draft-cex.md](notes/draft-cex.md) specifies $L_k = 10^k$. Recommend syncing the docstring and adding an explicit $r = 3$, $L_k = 10^k$ checkpoint block when promoting.
4. **Minor 4 — Promotion packaging & VoR disclosure ([notes/draft-cex.md](notes/draft-cex.md), Sections 1 & 7):** When promoting `notes/draft-cex.md` to `COUNTEREXAMPLE.md`, move/copy `scratch/probe_balkova/verify_disproof.py` to target-local `verify.py` and update the relative link, and note explicitly that Problem 1 was verified verbatim against `arXiv:1101.5083v1` (the paywalled *TCS* 2011/2012 publisher PDFs were not inspected).
