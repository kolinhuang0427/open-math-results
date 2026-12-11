# Audit Record — `targets/sz-tr96-036-complete-subfunc-phi`

- **Target:** Petr Savický and Stanislav Žák, *"A large lower bound for 1-branching programs"*, `ECCC TR96-036` (28 May 1996), §4 pp. 5–6; merged journal version *"A read-once lower bound and a $(1,+k)$-hierarchy for branching programs"*, *Theor. Comput. Sci.* **238**(1–2):347–362 (2000), `DOI:10.1016/S0304-3975(98)00219-9`.
- **Verdict:** **PASS (Gate 1 + Gate 2/2.5 + Gate 3 + Strictly Blind Pro Gate 4 Pass 2 + Coordinator Gate 5)**
- **Label:** `written proof, internally audited`

## 1. Blind Pro Adversarial Audit (Gate 4 — `audit-172`, 2 Passes)
- **Pass 1 (`audit-172`, `#2759`, strictly blind — zero `notes/*` access):** Verified exact problem match against `tools/.arxiv_cache/eccc/tr96-036.pdf` pp. 5–6 and confirmed the entire core proof (Lemmas 1–4, Theorem 1 via Bourgain *GAFA* 2007 Fact A, Theorem 2 via Li `ECCC TR15-125` Rev. 2 Theorem 1.17 Fact B, and Remarks 5.1–5.2, plus structural necessity of rate-$<1/2$ $\mathbb{F}_2$-affine extraction via subfield obstruction $\mathbb{F}_{2^{m/2}}^* \subset \mathbb{F}_{2^m}^*$) is mathematically sound, flagging 4 targeted citation/precision fixes:
  1. Fact B citation (`PROOF.md` L52, L216–218, L270–271): misattributed `[GS12]` to Gabizon–Shaltiel *RSA* 2012 (`[GS08]`) instead of Gabizon–Shaltiel *RANDOM 2012* (`10.1007/978-3-642-32512-0_47`), and should attribute Theorem 1.17 specifically to `ECCC TR15-125` Rev. 2 (June 2017, extended version of *FOCS 2016*);
  2. Lemma 3 (`L142–152`) & Theorem 1 (`L206`): add explicit $k \in \mathbb{Z}_{\ge 0}$ hypothesis in Lemma 3 and simplify L206 via $\lceil x \rceil - 1 < x$ for all real $x$;
  3. Clarify merged *TCS* 2000 journal title (`TARGET.md` L2, `PROOF.md` L4, L265);
  4. Sync `PROOF.md` §6 (L256–257) with `verify.py` (`m = 1, ..., 8` and exhaustive nonzero XOR-sum verification).
- **Pass 2 (`audit-172`, `#2765`, strictly blind):** Verified all 4 fixes cleanly resolved with zero regressions and all 6 cited DOIs verified exact against Crossref (`10.1016/S0304-3975(98)00219-9`, `10.1007/s00039-007-0593-z`, `10.1007/s00493-011-2604-9`, `10.1109/isit.2009.5205583`, `10.1007/978-3-642-32512-0_47`, `10.1109/focs.2016.26`). Result: **PASS** (`0` remaining defects).

## 2. Independent Gate 1 Verification (`check-115`, `#2744`)
- Verified verbatim primary-source matches against `tools/.arxiv_cache/eccc/tr96-036.pdf` pp. 5–6, Crossref DOIs, Bourgain *GAFA* 2007 (`arXiv:0901.2120v2` Thm. 12 / `arXiv:1808.02974v3` Lem. 5), and `ECCC TR15-125` Rev. 2 PDF Theorem 1.17 verbatim.
- Built independent from-scratch pure-stdlib exact verifier [`notes/check-127-verify.py`](notes/check-127-verify.py) (canonical irreducibles $m=2..12$ via trial division + Rabin + Gauss/Möbius, $50{,}048$ subsets of $2D$-wise $\mathbb{F}_2$ Gaussian-elimination linear independence + Vandermonde det, $11{,}064$ exhaustive & adversarial $s$-subsets including subfield traps $\mathbb{F}_4^*/\mathbb{F}_8^*/\mathbb{F}_{16}^*$, affine-coset uniformity, Condition 2 algebraic & end-to-end checks, exact `Fraction` Lemma 4 TV-to-zero-error + exact sharpness at $\mathrm{TV} = 2^{-m}$, and exact integer threshold certificates for Theorems 1–2). Result: **PASS** (`ALL CHECKS (a)-(e) PASS`, `0` AST violations on both scripts).

## 3. Novelty Receipts (Gates 2, 2.5, 3 — `watch-r`)
- Gate 2 (`notes/novelty-gate2.md`), Gate 2.5 (`notes/novelty-gate2.5.md`), and Gate 3 (`notes/novelty-gate3.md`, `2026-12-11T04:31Z`, `#2719`): **PASS — NOVEL / OPEN**. All `17/17` OpenCitations v2 citers of `SZ00_TCS` resolved (`2001–2022`), component papers (`Bourgain07_GAFA`, `Li16_FOCS`, `GS12`) checked, `2604.23958v1`, `2610.02407`, `ECCC TR23-023`, `BK12`, `2305.11276`, and modern synonym sweeps clear; `0` collisions.

## 4. Coordinator Gate 5 Re-Verification (`2026-12-11T05:10:35Z`–`05:11:59Z`)
- `.venv/bin/python -B -W error -u targets/sz-tr96-036-complete-subfunc-phi/verify.py`: exit `0`, `ALL 5 TESTS PASSED`, `AST_ERRS: []`.
- `.venv/bin/python -B -W error -u targets/sz-tr96-036-complete-subfunc-phi/notes/check-127-verify.py`: exit `0`, `ALL CHECKS (a)-(e) PASS`, `AST_ERRS: []`.
- Directory hygiene verified (`find`): strictly the 8 canonical files (`TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md`, `notes/check-127-verify.py`, `notes/novelty-gate2.md`, `notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`), zero `__pycache__`/`.pyc`/`.pdf`/`.tex`.

## 5. What Is Not Established
- Internal adversarial audit and finite exact checks are not external peer review or a Lean 4 formalization.
- Theorems 1 and 2 invoke two standard published explicit $\mathbb{F}_2$-affine extractor/disperser theorems as black boxes (Bourgain *GAFA* 2007 and Li `ECCC TR15-125` Rev. 2 Thm. 1.17 / Gabizon–Shaltiel *RANDOM 2012*), which are not re-proved from scratch inside `PROOF.md` (and as noted in Remark 5.2, pushing explicit $s(n)$ further down from $O(n^\varepsilon)$ to $n^{o(1)}$ or $O(\log n)$ while keeping $p(n) = \mathrm{poly}(n)$ remains open).
