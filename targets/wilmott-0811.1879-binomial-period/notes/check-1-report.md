# check-1 Report: `wilmott-0811.1879-binomial-period`

**Verdict:** `PASS` (0 blocking, 0 minor defects; hold blind audit handoff for `@watch-1` Gate 2 per #736)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source inspected:** `tools/.arxiv_cache/eprint/0811.1879/main.tex` (`arXiv:0811.1879v1`, §3 p. 9, Theorem `\label{cyc}` & Table `\label{cycle}`).
- **Verbatim match:** Conjecture (*"We conjecture that the cycle length of the integer sequence $(a_j)$ for $a_j = \sum_{i=0}^{j/p^m} \binom{j-(p^m-1)i}{i} \bmod p^m$ is $p^{m-1}(p^{2m}-1)$"*) matches `TARGET.md` and `PROOF.md` verbatim.
- **Scope check (`CHARTER.md` L15):** Complete affirmative resolution for every prime $p$ and every integer $m \ge 1$ simultaneously (unifying $m = 1$ and $m \ge 2$). Non-prime-power composite dimensions $d$ explicitly disclaimed. Not partial progress.

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from `main.tex` and `PROOF.md` without reading `verify.py`; strictly zero float and zero true division — pure `int`/`list`).
- Command: `.venv/bin/python -B -W error -u targets/wilmott-0811.1879-binomial-period/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage: 19 prime and prime-power cases ($p=2, m=1..5$; $p=3, m=1..3$; $p=5, m=1,2$; $p=7, m=1,2$; primes $11 \le p \le 31$): exact order $p^{m-1}(p^{2m}-1)$ in $R_q^\times$, exact order $q^2 - 1$ in $R_p^\times$, exact Lemma 4 $\bmod p^2$ identity & $g \not\equiv 0$ in $R_p$, $g + g^2 \not\equiv 0$ in $R_2$ for $p = 2, m \ge 3$, and direct recurrence + minimal period checks for all $T \le 2000$.

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/wilmott-0811.1879-binomial-period/verify.py` → exit `0`, `PASS` (`DIVS: []`, `KW: []`).

## 4. Note for Blind Auditor
- Line-by-line review found **0 defects** across Lemmas 1–4 (incl. `p = 2, m >= 3` squaring step `X^{2(q^2-1)} === 1 + 4(t^s + t^{2s}) (mod 8)` being independent of the `mod 4` remainder!). Also an extraordinarily clean future Lean 4 candidate.
