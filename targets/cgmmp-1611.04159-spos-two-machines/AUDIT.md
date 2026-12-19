# Blind Audit: `targets/cgmmp-1611.04159-spos-two-machines`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **Verdict:** **PASS** (explicit finite counterexample, internally audited; independently verified by unmemoized exact zero-float computation)

## 1. Primary Source Verification (`arXiv:1611.04159v4`, `main.tex`)

Checked directly against the arXiv TeX source `1611.04159v4` (`main.tex`, Cong Chen, Paul Giessler, Akaki Mamageishvili, Matúš Mihalák, and Paolo Penna, *"Sequential Solutions in Machine Scheduling Games"*, published in *Journal of Scheduling* 27(4):363–373, Aug 2024):
- **Model (`main.tex` L421–484):** $n$ jobs, $m = 2$ unrelated machines with nonnegative processing times $P = (p_{ij}) \in \mathbb{R}_{\ge 0}^{2 \times n}$, full-information sequential arrival along a permutation $\sigma \in S_n$, backward induction minimizing each job's own final machine load, makespan social cost, and $\mathrm{SPoS} = \sup_P \min_{\sigma \in S_n} \mathrm{SPE}(P, \sigma) / \mathrm{OPT}(P)$ (L480). Exact match with `TARGET.md` and `PROOF.md`.
- **Conjecture (`main.tex` §4 L902–906):** Verbatim match: *"For two machines, we conjecture that actually there is always an order which leads to the optimum: Conjecture. For two machines, the SPoS is $1$."*
- **Scope exclusions:** Honestly notes that exact $\mathrm{SPoS}$ value ($[257/238, n/2 + 1]$) and the *identical*-machines $\mathrm{SPoS} = 1$ question (`main.tex` §6 L1002) are not addressed.

## 2. Independent Zero-Float Verification & Line-by-Line Audit

Written and executed from scratch (pure `int`/`fractions.Fraction`, zero floats, zero memoization, BEFORE inspecting `verify.py`) on $P = [(78, 65), (117, 107), (98, 86), (81, 66), (140, 128)]$:
1. **Positivity & monotonicity:** All $10$ entries are strictly positive integers with $p_{1,j} > p_{2,j} > 0$ for all $j \in \{0, 1, 2, 3, 4\}$; $\sum p_{1,j} = 514$, $\sum p_{2,j} = 452$.
2. **Exact OPT verification (all $2^5 = 32$ schedules):**
   - Unique optimum $\mathrm{OPT}(P) = 238$ attained at $M_1 = \{2, 4\}, M_2 = \{0, 1, 3\}$ with balanced loads $(238, 238)$.
   - Every other schedule has makespan $\ge 257$; all $20$ partition load pairs in `PROOF.md` §2 (L38–59) verified exact.
3. **Unmemoized exact backward induction over all $5! = 120$ permutations:**
   - Visited all $120 \times 31 = 3{,}720$ internal decision nodes (both on-path and off-path).
   - Confirmed **`ties = 0`** and **`min_margin = 1`** across all $3{,}720$ nodes, proving uniqueness of the SPE for every $\sigma \in S_5$ simultaneously under **every** tie-breaking convention (favorable, adversarial, fixed-machine, per-job, arbitrary history-dependent, or strict no-ties).
   - Confirmed exact match on all $9$ rows of the outcome distribution table (`PROOF.md` L73–84: $40 + 30 + 6 + 14 + 6 + 14 + 4 + 4 + 2 = 120$, $\min = 257$, $\max = 299$).
   - Confirmed all $3$ explicit OPT-path deviation examples in `PROOF.md` L88 (`(0,1,4,3,2)` pos 1: $257 < 258$; `(2,0,3,1,4)` pos 3: $215 < 238$; `(0,3,4,2,1)` pos 3: $217 < 238$).
   - Hence $\mathrm{SPoS} \ge \mathrm{SPoS}(P) = \frac{257}{238} > 1$, unconditionally refuting the Conjecture.
4. **Target `verify.py` (inspected post-audit):** Pure `int`/`Fraction` unmemoized zero-float script; ran `.venv/bin/python -B -W error -u targets/cgmmp-1611.04159-spos-two-machines/verify.py` -> `ALL CHECKS PASSED`. Verified `notes/certificate-120-perms.md` is present on disk (`127` lines).

## 3. Minor Non-Blocking Notes

- `verify.py` docstring item 4 (L21–22) mentions checking the first deviating player along the OPT path per permutation; `verify.py` instead checks full equilibrium path $\neq \mathrm{OPT}$ across all $3{,}720$ nodes (which is strictly stronger) while the per-permutation first deviations are tabulated in `notes/certificate-120-perms.md`.
- Note for Gate 3: confirm the Conjecture remained open in the published *Journal of Scheduling* 27(4):363–373 (Aug 2024) PDF (ResearchGate preview confirms §4 is present).
