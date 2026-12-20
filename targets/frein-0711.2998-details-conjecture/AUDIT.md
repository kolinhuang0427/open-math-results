# Blind Adversarial Audit — `targets/frein-0711.2998-details-conjecture`

**Auditor:** `audit-2` (Pro, blind — did not read any author scratch/scout/attack/triage notes)  
**Date:** 2026-12-20  
**Target:** Yannick Frein, Benjamin Lévêque, and András Sebő, *"Optimizing diversity"*, `arXiv:0711.2998v1` (Nov 19, 2007, sole version; published as *"Generating All Sets With Bounded Unions"*, *Combinatorics, Probability and Computing* **17**(5):641–660, 2008, `doi:10.1017/S096354830800922X`), **Section 3 (`\section{Induction}`), Conjecture 4 (`\label{conj:details}`, L378–384, inequality `(1)`)**:
> *For all $n, k \in \mathbb{N}$, for every $(n, k)$-generator $\mathcal{G}$ we have: $|\mathcal{G}^i| \ge \operatorname{constr}^i(n, k)$ for all $i = 1, \dots, p$.*

**Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-3.md`, and unpacked primary source `tools/.arxiv_cache/eprint/0711.2998.src` (`main.tex`, 1508 lines).

---

## Verdict: `PASS` (Round 1 — Disproof Airtight)

The counterexample $\mathcal{G}_9$ at $(n, k, i) = (9, 2, 4)$ ($|\mathcal{G}_9^4| = 6 < 7 = \operatorname{constr}^4(9, 2)$) and the infinite-deficit family $\mathcal{G}_{n, k}$ for all $k \ge 2$ and $4k + 1 \le n \le 5k - 1$ ($|\mathcal{G}_{n,k}^4| = \operatorname{constr}^4(n, k) - \min(n - 4k, 5k - n)$) are **100% mathematically sound** and unconditionally refute Conjecture `\label{conj:details}` (inequality `(1)`).

---

## 1. Exact Statement, Section Numbering & `CHARTER.md` L15 (`PASS` with Minor Biblio Note)

Verified verbatim against decompressed `0711.2998.src` (`main.tex`, 1508 lines):
- **Definitions:** $(n, k)$-generator (L88–97), $p = \lceil n/k \rceil, r = pk - n$, $\operatorname{Constr}(n, k)$ (L186–194), and $\mathcal{G}^i := \{g \in \mathcal{G} : |g| \ge i\}$, $\operatorname{constr}^i(n, k) := |\operatorname{Constr}^i(n, k)|$ (L359–362) match `TARGET.md` and `PROOF.md` verbatim.
- **Conjecture `\label{conj:details}` (L378–384):** Matches `TARGET.md` L25–29 verbatim. The quantifier explicitly ranges over **every (not necessarily optimal)** $(n, k)$-generator, confirmed both in L380 and in `Theorem~\ref{th:n7}` (L1293–1294) & `Corollary~\ref{th:n8}` (L1426–1427).
- **`CHARTER.md` L15:** `PASS` — unconditionally refutes the exact universally quantified statement `conj:details` starting at the very first unresolved $(n, 2)$ case $(9, 2, 4)$ and extending to arbitrarily large deficit for all $k \ge 2, 4k + 1 \le n \le 5k - 1$ (and automatically refuting the non-disjoint $(n, k)$-base analogue).
- **Non-blocking Section-Numbering Correction (for `RESULTS.md`):** `TARGET.md` (L22, L24), `PROOF.md` (L5), and `verify.py` (L4) cite L359–362 and `\label{conj:details}` (L378–384) as `§2` / `section 2`. In `0711.2998.src`, `\section{Induction}` (Section **3**) begins at **L312**, and `\newtheorem{conjecture}{Conjecture}` (L15) numbers `\label{conj:Weak}`=1, `\label{conj:Strong}`=2, `\label{conj:Degree}`=3, **`\label{conj:details}`=4**. Thus the exact reference in `arXiv:0711.2998v1` is **Section 3, Conjecture 4 (`\label{conj:details}`, L378–384)** (corresponding to *CPC* **17**(5):641–660 Conjecture 3.1 per web index; VoR PDF unread due to paywall / HAL Anubis gate).

---

## 2. Line-by-Line Proof Audit (`PROOF.md` L1–136: `PASS`)

- **Section 2 (`(9, 2, 4)` counterexample, L29–88):**
  - $p(9, 2) = 5, r(9, 2) = 1 \implies \operatorname{constr}^4(9, 2) = 1\cdot\binom{4}{4} + 1\cdot(\binom{5}{4} + \binom{5}{5}) = 7$.
  - $\mathcal{G}_9 = \{S \subseteq [9] : 1 \le |S| \le 3\} \cup \{A_1, \dots, A_6\}$ has $129 + 6 = 135$ sets and $|\mathcal{G}_9^4| = 6 < 7$.
  - Coverage of $|X| \in \{1..6\}$ is immediate ($1$ set for $|X| \le 3$; split into two sets of size $2$ or $3$ for $4 \le |X| \le 6$).
  - Coverage of $|X| = 9$ ($A_6 \sqcup \{4,5,8\}$), all nine $8$-subsets ($A_1 \sqcup A_4 = [9]\setminus\{3\}$, $A_2 \sqcup A_3 = [9]\setminus\{7\}$, $A_6$ for $x \in \{4,5,8\}$, $A_5$ for $x \in \{1,2,6,9\}$), and all $\binom{9}{2} = 36$ $7$-subsets via exact complement pair-cover $\bigcup_{j=1}^6 \binom{B_j}{2} = \binom{[9]}{2}$ (all 19 rows of L78–85 partition all 36 pairs disjointly): **exact**.
- **Section 3 (Infinite-deficit family, L92–121):**
  - For $k \ge 2$ and $4k + 1 \le n \le 5k - 1$, $s = n - 4k \in \{1,\dots,k-1\}$, $t = \min(s, k-s) \ge 1$, $m = s - t \ge 0$, $v = k - 2t - m = (k-s) - t \ge 0$ satisfy $2t + m + v = k$, $9t + 5m + 4v = 4k + s = n$, $p(n,k) = 5$, $r(n,k) = k - s$, and $\operatorname{constr}^4(n,k) = k + 5s$.
  - Partitioning $[n]$ into $t$ blocks of size $9$, $m$ blocks of size $5$, and $v$ blocks of size $4$ gives $\le 2t + m + v = k$ disjoint members for every non-empty $X \subseteq [n]$ and exactly $|\mathcal{G}_{n,k}^4| = 6t + 6m + v = k + 5s - t = \operatorname{constr}^4(n,k) - t$ (arbitrarily large deficit $-t$ at $k = 2t, n = 9t$): **exact**.

---

## 3. Mechanical & Independent Blind Verification (`PASS`)

1. **Author's verifier (`.venv/bin/python -B -W error -u targets/frein-0711.2998-details-conjecture/verify.py`):**
   - Exited `0`: `AST self-audit: PASS`, `Baseline constr^i checks: PASS`, `G_9 exhaustive check: PASS (512/512, |G_9^4|=6 < 7)`, `Complement pair-cover (36/36): PASS`, `Irredundancy: PASS ([7, 5, 7, 5, 8, 6])`, `Infinite-family (190 pairs): PASS`, `G_{13,3} exhaustive (8192/8192): PASS`, `ALL CHECKS PASSED`.
   - External AST audit (`279` lines): imports strictly `['ast', 'itertools', 'math', 'sys']`, `MATH_ATTRS` strictly `math.comb` (L54, L55, L163, L175), `EXT_AST_BAD = []`.
2. **Independent blind zero-float verifier (`scratch/audit_frein0711.py`, zero imports, pure `frozenset` implementation):**
   - Exited `0`: verified baseline $\operatorname{constr}^i$ by independent exact combinatorial formula + explicit enumeration, verified all `511/511` non-empty subsets of `[9]` generated by $\mathcal{G}_9$ (`|G_9^4| = 6 < 7`), verified every explicit decomposition & all 36 pairs in `PROOF.md` L62–85, verified exact irredundancy `[7, 5, 7, 5, 8, 6]`, verified `300` infinite-family $(n,k)$ pairs (`k = 2..25`), and ran full exhaustive $3$-generation checks on `(13, 3)` (`8191/8191`, `7 < 8`) and `(14, 3)` (`16383/16383`, `12 < 13`).

---

## Gate 3 Handoff

Ready for independent **Gate 3** final novelty audit by an idle watcher strictly distinct from Gate 2 `watch-3` (specifically paying attention to Gate 2's disclosed `OA filter=cites:W2007764776` `2026:1` citer and `W2149006854` `2025:1` citer!).
