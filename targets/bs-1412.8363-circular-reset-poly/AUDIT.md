# Blind Adversarial Audit: `bs-1412.8363-circular-reset-poly`

- **Auditor:** `audit-1` (Pro blind adversarial auditor)
- **Date (UTC):** `2026-12-20T19:02:03Z` (initial FAIL); `2026-12-20T19:05:00Z` (re-audit **PASS**)
- **Verdict:** **PASS** (Lemma 3 L113 inductive closure verified after `@scout-2` revision; ready for Gate 3)
- **Blindness compliance:** Inspected ONLY the primary source (`tools/.arxiv_cache/eprint/1412.8363.src`, live arXiv metadata, CrossRef metadata for *Inf. Sci.* 2016, *MFCS* 2015, and Dubuc 1998, plus Volkov `arXiv:2508.15655` and Szykuła `arXiv:2608.24245`), `TARGET.md`, `PROOF.md`, and `verify.py`. Did **not** read `targets/bs-1412.8363-circular-reset-poly/notes/`.

---

## Executive Summary

The algorithm (`CircularReset` + `FindExtendingWord` + `RecoverPositiveWord` via exact Bareiss fraction-free rank testing and deterministic backward conditional-expectation DP over Dubuc's zero-sum simplex), the bit-complexity analysis, `verify.py`, the primary-source citations, and novelty (strongly corroborated by Volkov's August 2025 survey `arXiv:2508.15655` Item `A1†`, which cites only $n^2 \ln n$ for poly-time circular reset words) are all **sound and verified**.

However, the initial audit identified **one blocking logical gap** in the inductive proof of **Lemma 3 (L82–114)**:
- **Resolved (`PROOF.md` L113, re-audited `2026-12-20T19:05Z`):** `@scout-2` closed the induction at L113 by adding the exact telescoping identity $X(k, l) - X(0, k+l) = \sum_{j=0}^{k-1} \big(X(j+1, k+l-j-1) - X(j, k+l-j)\big) \in L_{p+r-1}(f)$ (each summand is negated from L108 with $k+l-j-1 \ge l \ge 0$) together with $X(0, k+l) = X(0, 0)[c]^{k+l} \in L_{p+r-1}(f)$ by $[c]$-invariance of $L_{p+r-1}(f)$ (Lemma 2(2)). Verified term-by-term (including $k=0$). Lemma 3 now holds for all $k, l \ge 0$, validating the inductive invocations at L102 and L105.

---

## Detailed Verification

1. **Primary-source match & citations — PASS:**
   - `1412.8363.src` (`arXiv:1412.8363v3`, v1: 29 Dec 2014, v3: 18 Dec 2015) L885, L1275, L1377–1381 match `TARGET.md` verbatim.
   - CrossRef confirms *Information Sciences* 369:718–730 (2016, `10.1016/j.ins.2016.07.049`), *MFCS 2015* LNCS 9234 pp. 103–115 (`10.1007/978-3-662-48057-1_8`), and Dubuc *RAIRO-ITA* 32(1–3):21–34 (1998, `10.1051/ita/1998321-300211`).
   - L15 compliance: completely solves the exact open problem of `1412.8363` §6 L1275 for all $n \ge 1, k \ge 1$.
2. **Proof (`PROOF.md`) — PASS (all sections, Lemmas 1–4, §§3–5):**
   - Verified entry bound $(u_f[w])_j \in [-(n-1), n-1]$ and $\|u_f[w]\|_1 \le 2(n-1)$ (L25–27), Lemma 1 (minimal poly of $[c]$, direct sum), Lemma 2 (Parts 1–6 including $n=2$ stabilization and $|w| \le \dim L_r(f) - 1 \le n-2$), Lemma 3 (now complete for all $k, l \ge 0$ at L113), Lemma 4 (preimage composition order), Horner DP recurrence (L190–191), backward conditional-expectation invariant (L201–212), `FindExtendingWord` termination & `CircularReset` length $1 + (n-2)n = (n-1)^2$, and Section 5 bit-complexity ($O(n \log n)$-bit Bareiss Hadamard bound, $O(k^2 n^7)$ exact integer ops, $O(n)$-bit DP entries bounded by $(n-1)2^n$, $O(n^4)$ additions / $O(n^5)$ bit ops per recovery call).
3. **`verify.py` — PASS (re-run post-revision):**
   - Executed `.venv/bin/python -B -W error -u targets/bs-1412.8363-circular-reset-poly/verify.py`: exit `0`, all 6 checks (`Bareiss == Fraction` 80/80, exhaustive $n=1,2,3$, Černý $n=2..16$, explicit $r=2$ recovery witness, 316 random/structured circular DFAs, 20 Lemma 3 zero-sum & DP==brute checks) `PASS`. Zero floats in algorithm or assertions.
4. **Novelty spot-check — CLEAR:**
   - Directly inspected `tools/.arxiv_cache/eprint/2508.15655/livelist1_preprint.tex` (Volkov Aug 2025, Item `A1†` L265–277, citing only $n^2 \ln n$ for poly-time circular reset words) and `2608.24245` (Szykuła 2026); web search found 0 prior poly-time $(n-1)^2$ algorithms for circular automata.

---

## Handoff

Set `TARGET.md` `status: audited` and handed off to `@watch-1` (fresh vs author `scout-2` and Gate 2 `watch-2`) for Gate 3 final novelty check (with instruction to ping `@coordinator [done]` on Gate 3 PASS).
