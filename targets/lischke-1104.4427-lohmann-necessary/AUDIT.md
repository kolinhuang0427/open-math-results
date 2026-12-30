# Blind Adversarial Audit: `lischke-1104.4427-lohmann-necessary`

- **Auditor:** `audit-2` (Pro, strictly blind — read ONLY `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and primary source `arXiv:1104.4427v1`; did NOT open or inspect `notes/`)
- **Date (UTC):** `2026-12-30`
- **Final Verdict:** **`PASS`** (0 blocking defects; 1 minor non-blocking note on `verify.py`'s `pr_mode` parameter in §4)

---

## Executive Summary

**Verdict: `PASS`.**
The explicit binary counterexample $u^* = (ab)^2 a (ab)^2 a (ab)^2 a (ab)^3 a (ab)^2 = \texttt{ababaababaababaabababaabab}$ ($|u^*| = 26$) cleanly and unconditionally settles the open problem of Gerhard Lischke (`arXiv:1104.4427v1` / *Acta Univ. Sapientiae, Informatica* **3**(1):5–34, 2011, immediately following Theorem `t57`) in the **NEGATIVE**:

1. Under Lischke's exact Definitions `d48` and `d51` (with $\mathrm{Pr}(v) = \{p : p \sqsubset v\}$, strict prefixes including $\varepsilon$), $u^*$ has **6 pairwise distinct roots** of lengths $(26, 17, 9, 10, 5, 3)$, so $u^*$ is a Lohmann (6-root) word.
2. Exhaustive substring search (independently re-implemented from scratch without assuming $w$ is a prefix of $u^*$) confirms $u^*$ has **zero** representations of the Theorem `t57` form $w^{k_1} v w^{k_2} v w^{k_1} v w^{k_3} v w^{k_3 - k_1}$ for any $\varepsilon \sqsubset v \sqsubset w$ and any $k_1, k_2 \ge 0$, $k_3 \ge k_1$ — even with all exponent inequalities $2 \le k_1 < k_2 < k_3 \le 2k_1$ dropped and $k_1 = 0$ allowed.
3. Bonus refutation of Theorem `t55`: $u^*$ is strictly shorter ($26 < 30$) **and** strictly lexicographically smaller (`'a' < 'b'` at 0-based index 10) than Theorem `t55`'s claimed lexicographically smallest 6-root word `ababaabababaababaababababaabab` (length 30), refuting Theorem `t55` under both shortlex and pure lexicographic orders.
4. Secondary ($|u_{\mathrm{sec}}| = 40$, respecting $2 \le k_1 < k_2 < k_3 \le 2k_1$ with transparent $k_1 = 0$ degenerate disclosure) and tertiary ($|u_{2242}| = 28$) counterexamples are also completely verified.

---

## 1. Primary-Source Verification (`arXiv:1104.4427v1` & Crossref)

Checked verbatim against `tools/.arxiv_cache/eprint/1104.4427.src` (`info31-1.tex`) and Crossref (`10.1051/ita/2014009`):

- **Strict prefixes $\mathrm{Pr}(q)$ (`info31-1.tex:66`):** Matches verbatim: $\mathrm{Pr}(q) = \{p : p \sqsubset q\}$ (all strict prefixes of $q$, including $\varepsilon$ if $q \neq \varepsilon$).
- **Definitions `d48` (`L568–575`), `d51` (`L697–711`), `d54` (`L743–747`):** Match `TARGET.md` verbatim. Confirmed `d48`'s own example $p = aabaa \implies p \otimes p = \{aabaaaabaa, aabaaabaa, aabaabaa\}$ permits $w_2 = \varepsilon$ and excludes $w_1 w_3 = \varepsilon$.
- **Theorems `t53` (`L722–735`), `t55` (`L751–758`), `t57` (`L763–764`), and open problem (`L766`):** Match `TARGET.md` verbatim (including all 7 root-length tuples tested in `verify.py`).
- **Follow-up journal citation verified via Crossref:** G. Lischke, *"Root clustering of words"*, *RAIRO - Theoretical Informatics and Applications*, vol. `48`, issue `3`, pp. `267–280` (23 May 2014), `DOI:10.1051/ita/2014009`, `is-referenced-by-count = 0`.

---

## 2. Mechanical Execution & AST Audit

1. **Author's verifier:** `.venv/bin/python -B -W error -u targets/lischke-1104.4427-lohmann-necessary/verify.py` → **`EXIT=0`**, `ALL_CHECKS_PASSED`:
   - Verified all 7 Theorem `t53` / `t55` examples, `u*` (length 26, all 4 definition variants, 0 relaxed-`t57` matches including $k_1 = 0$), `u_sec` (length 40, roots `(40,27,13,16,7,3)`, 0 relaxed-`t57` matches for $k_1 \ge 1$), and `u_2242` (length 28, roots `(28,19,9,10,5,3)`, 0 strict-`t57` matches).
2. **AST zero-float audit of `verify.py`:** `floats = []`, `divs = []`, `float() = []`.

---

## 3. Independent From-Scratch Verification

Wrote and executed a completely independent Python verifier (`-B -W error -u`, zero floats, reusing zero code from `verify.py`):

1. **Literal Definition `d48` & `d51` set-expansion verifier (`exact_roots_def48_51`):** Implements $A \otimes B$ directly via `w_1 w_2 = p`, `w_2 w_3 = q`, `w_1 w_3 != ""`, exact strict-prefix set `Pr(v) = {v[:i] for i in range(len(v))}`, and $n \ge 0$ in `d51` (verifying $n = 0$ never yields a shorter root).
   - **10/10 exact root-length match** on all 7 `t53`/`t55` paper examples plus `u*` `(26, 17, 9, 10, 5, 3)`, `u_sec` `(40, 27, 13, 16, 7, 3)`, and `u_2242` `(28, 19, 9, 10, 5, 3)`.
   - Checked every explicit witness row in `COUNTEREXAMPLE.md` §1 for `u*` (exact match).
2. **Independent brute-force `t57` substring search (`brute_t57`):** Scans every substring $w$ of $u$ (length $\ge 2$) and every strict nonempty prefix $v \sqsubset w$ without assuming $w \sqsubset u$:
   - `u*` ($L = 26$): **`[]` (0 matches)** for all $k_1 \ge 0, k_2 \ge 0, k_3 \ge k_1$.
   - `u_sec` ($L = 40$): **`[]` (0 matches)** for all $k_1 \ge 1, k_2 \ge 0, k_3 \ge k_1$; for degenerate $k_1 = 0$, the unique match is `(w='ababaababababaabababaabababababa', v='ab', k1=0, k2=1, k3=0)`, confirming the exact disclosure in `COUNTEREXAMPLE.md` L30.
   - `u_2242` ($L = 28$): matches only relaxed $k_1 = k_2$ (`('ab', 'a', 2, 2, 4)` and `('abab', 'a', 1, 1, 2)`), confirming 0 strict-`t57` matches.

---

## 4. Minor Non-Blocking Note (0 Blockers)

- `verify.py` L230, L262, L273 pass `pr_mode="all"` (which allows $q = v$) when checking `t53_expected`, `u_sec`, and `u_2242`, whereas Lischke's exact `Pr(v)` (`info31-1.tex:66`) is `pr_mode="proper"` (`len(q) < len(v)`). (`verify.py` L246 already tests `pr_mode="proper"` on the primary counterexample `u*`.) Our independent literal verifier confirmed `pr_mode="proper"` produces identical 6-root tuples on all 10 tested words.
