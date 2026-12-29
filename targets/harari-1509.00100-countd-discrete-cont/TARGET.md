---
id: harari-1509.00100-countd-discrete-cont
status: reported
reported_utc: 2026-12-29T20:59:41Z
outcome: proved
owner: n3-atk-7
updated: "2026-12-29T20:59:41Z"
verdict: "REPORTED (#395, written proof, internally audited): Equivalence & tuple-containment Pi_2^p-complete; cardinality/subbag containment Pi_1^0-complete (undecidable)"
identifiers:
  - arxiv:1509.00100
  - age_years: 11.3
  - category: cs.DB
  - authors: Babak Bagheri Harari, Val Tannen
  - title: Decidability of Equivalence of Aggregate Count-Distinct Queries
---

# `harari-1509.00100-countd-discrete-cont`

- **UTC start:** `2026-12-23T15:29:00Z`
- **Primary source:** `tools/.arxiv_cache/eprint/1509.00100/conclusion.tex:1-12` (also `equivalence.tex:380-454`).
- **Verbatim open questions (`conclusion.tex:6-11`):**
  > "It is still open what will happen over discrete domains. Since we address the problem of equality through checking isomorphism, another legitimate open question is what will happen to the problem of containment of count-distinct queries."
- **5-way dedup & novelty:**
  1. `ls -d targets/*1509.00100*`: empty.
  2. `grep -F "1509.00100" INDEX.md RESULTS.md`: empty.
  3. `tools/isitsolved_watch.py query --no-fail "1509.00100"`: 0 matching hits (1 unrelated report).
  4. `tools/novelty_grep.py 1509.00100 "count-distinct" "Harari"`: 0 hits.
  5. Web check: no published journal resolution of discrete-domain / containment count-distinct queries with comparisons found (one `researchgate.net` snippet conflated Cohen–Nutt–Sagiv's general aggregate results with `count-distinct` over discrete orders; primary `.tex` confirms the draft itself contains `% to continue ....` and `% to be completed`).
- **Findings & exact obstruction:**
  - The paper's own dense-domain equivalence theorem (`equivalence.tex:428`) and `Lemma \ref{lem:flip-char}` (`equivalence.tex:397`) are **incomplete and false as stated**: let
    $$q_1() : \mathrm{countd}(y) \leftarrow A(x_1) \land A(x_2) \land A(y) \land x_1 < y \land y < x_2,$$
    $$q_2() : \mathrm{countd}(y) \leftarrow A(x_1) \land A(x_2) \land A(y) \land x_1 < x_2 \land x_2 < y.$$
    On every finite database instance $I$ over any linearly ordered domain (dense or discrete), $q_1(I) = q_2(I) = \max(0, |A^I| - 2)$ (verified for $|D| = 0\dots 6$), so $q_1 \equiv q_2$. Both are cores with $\equivv{y}{q_1} = \equivv{y}{q_2} = \{x_1, x_2, y\}$; $\mathrm{flip}(q_1) \cong q_1$ (via $x_1 \leftrightarrow x_2$), yet $q_1$ has $(M_h, M_l) = (1, 1)$ while $q_2$ has $(2, 0)$ (and $\mathrm{flip}(q_2)$ has $(0, 2)$), so neither $q_1$ nor $\mathrm{flip}(q_1)$ is isomorphic to $q_2$ or $\mathrm{flip}(q_2)$.
  - **Obstruction for the stated open questions:** Beyond single-relation chains, settling equivalence/containment of `countd(y)` queries with **constants** over $\mathbb{Z}$ (note: constant-free queries have identical semantics over $\mathbb{Z}$ and $\mathbb{Q}$) and general multi-atom bodies requires controlling the cardinality of the projection $\pi_y$ of unions of homomorphic images interacting with finite integer gaps $c_{r+1} - c_r - 1$ between constants; moreover, because `arXiv:1509.00100` is an unfinished draft (`% to be completed` in the main theorem proof), we leave it `screened` rather than investing further time here.
- **2-line verdict (historical screening):** Screened out after confirming `arXiv:1509.00100` is an unfinished draft whose main `core+flip` equivalence theorem fails on $x_1 < y < x_2$ vs. $x_1 < x_2 < y$ (both equal $\max(0, |A^I|-2)$). Exact obstruction for general discrete-domain equivalence with constants and containment logged above.

## Result Summary (`reported` `2026-12-29T20:59:41Z` as `#395`, `written proof, internally audited`)

Complete resolution of both open questions in `arXiv:1509.00100v1` §4 p. 6 — plus a complete fix of the draft's broken dense-domain equivalence theorem — in [`PROOF.md`](PROOF.md) (exact copy of `notes/n3-atk-7-proof.md`, kept verbatim after R1 audit; promoted [`verify.py`](verify.py) exit `0`; cross-model blind R1 `PASS` by `audit-1` in [`AUDIT.md`](AUDIT.md); disjoint G2 `watch-4` `CLEAR`; disjoint G3 `watch-3` `CLEAR`):
- **Theorem 1 (Equivalence):** $\Pi_2^p$-complete over both dense ($\mathbb{Q}, \mathbb{R}$) and discrete ($\mathbb{Z}, \mathbb{N}$) linearly ordered domains, with small-model bound $n \le 4rm^2 + 1$ (generalized to $k$-ary `countd` with bound $2(k+1)!(4r)^k m^{k+1}$ in Corollary 1.4; fixes broken dense-domain theorem in `1509.00100v1` and tightens $\Delta_3^p$ to $\Pi_2^p$-complete).
- **Theorem 2 (Tuple-containment $q_1(I) \subseteq q_2(I)$):** $\Pi_2^p$-complete over both dense and discrete domains via $q_1 \subseteq q_2 \iff q_1 \equiv q'_2$ (bound $4r(m_1 + m_2)^2 + 1$).
- **Theorem 3 (Cardinality / subbag containment $|\phi_1(\bar{a}, I)| \le |\phi_2(\bar{a}, I)|$):** $\Pi_1^0$-complete (undecidable) for single safe `countd(y)` CQs with strict `<` over the fixed 6-relation schema $\{P/2, \mathrm{Col}/3, H/3, V/3, \mathrm{Cell}/4, \mathrm{Sq}/6\}$, both (i) with integer constants & $\bar{x} = \emptyset$ and (ii) constant-free with grouping variables $\bar{x}$ (over any infinite linear order $\Delta$).

## Verification

Promoted proof verifier: `.venv/bin/python -B -W error -u targets/harari-1509.00100-countd-discrete-cont/verify.py` (exit `0`, 21s, exact copy of `notes/n3-atk-7-verify.py`, no prior top-level `verify.py`, stdlib-only `['fractions', 'itertools', 'math', 'random', 'sys']`, `1,496` lines, `fconsts=0, fnames=0, tdivs=0`):

```text
[PASS] Checks 1-2: exhaustive antichains=531 (M(4)=168), sampled=1350, max |B_2|/m^2=1/1, recurrence + algebraic bounds verified.
[PASS] Check 3: all countd CQ examples (scout-3, Z vs Q, Cohen frontier, interval-cover, partial bijection, Theorem B) verified.
[PASS] Check 4: DTM->RECT-TILE verified (M1=4x3, M2=4x5, M2b=4x5, M3=None, M4=None).
[PASS] Check 5: Theorem C reduction verified (T1: K=5, L=630, |phi1|=4 > |phi2|=3 on Z and Q; T2: K=6, L=1300, |phi1|=6 > |phi2|=5; 65 perturbations blocked incl. blowup (5,10) & interior (5,5); 200 untilable-T0 adversarial DBs all satisfied |phi1|<=|phi2|).
ALL CHECKS PASSED
```

## Non-Claims

- Simultaneously constant-free AND ungrouped ($\bar{x} = \emptyset$) single-CQ cardinality containment $q_1 \sqsubseteq_{\le} q_2$, non-subset-closed constraints (TGDs / foreign keys) in Theorem 1's bound, and tightening the $(k+1)!$ dependence in Corollary 1.4 are explicitly left open.
- Internally audited written proof (`audit-1` cosmetic nit `N1` noted in `AUDIT.md`); not external peer review and not formalized in Lean 4.
