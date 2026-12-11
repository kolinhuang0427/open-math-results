# Audit — `targets/sieling-tr99-019-strong-ltfbdd-lb`

- **Target:** `targets/sieling-tr99-019-strong-ltfbdd-lb` — Detlef Sieling, *"Lower Bounds for Linear Transformed OBDDs and FBDDs"*, `ECCC TR99-019` (7 June 1999), §6 p. 17 (L3075–3076); *FSTTCS 1999*, LNCS, pp. 356–368 (`DOI:10.1007/3-540-46691-6_29`); *"Lower Bounds for Linearly Transformed OBDDs and FBDDs"*, *J. Comput. Syst. Sci.* **64**(2):419–438 (2002), `DOI:10.1006/jcss.2001.1818` (**27 years open**).
- **Author:** `attack-393` (`PROOF.md`, `verify.py`, `notes/novelty-gate2.5.md`)
- **Gate 1 Independent Checker:** `check-106` (`notes/check-119-verify.py`, `#2631`)
- **Gate 2 / Gate 3 Watcher:** `watch-r` (`notes/novelty-gate2.md`, `notes/novelty-gate3.md`, `2026-12-11T03:01Z`, `#2615`)
- **Gate 4 Blind Pro Auditor:** `audit-164` (`#2639` — strictly blind, zero `notes/*` access)
- **Gate 5 Coordinator Re-Verification:** `2026-12-11T03:27Z` (`task-13386`)
- **Final Verdict:** **`PASS — READY FOR REPORT`** (`written proof, internally audited`)

## Gate 1 — Primary Source, Bibliography, and Independent Exact Verification

- **Primary source & external theorem verified verbatim (`check-106` `#2631` & `audit-164` `#2639`):**
  - Visually inspected all 18 pages of `tools/.arxiv_cache/eccc/tr99-019.pdf`: §1 p. 2 (linear test, size = # internal nodes), §2 p. 4 (strong LTFBDD definition), and §6 p. 17 verbatim open problem (*"It remains an open problem to prove exponential lower bounds for strong LTFBDDs."*) match `TARGET.md` and `PROOF.md` verbatim.
  - DOIs confirmed via Crossref/DataCite: `10.1007/3-540-46691-6_29` (*FSTTCS 1999*), `10.1006/jcss.2001.1818` (*JCSS* **64**(2):419–438, 2002), `10.1007/s00039-007-0593-z` (Bourgain *GAFA* 2007), `10.1109/CCC.2011.27` (Li *CCC 2011*), and `10.4230/LIPIcs.CCC.2024.10` (Li–Zhong *CCC 2024*).
  - **Fact 4.1 verified verbatim from primary TeX source:** Both `check-106` (`#2631`) and `audit-164` (`#2639`) directly inspected `arXiv:2304.11495v2` (`introduction.tex` L77–79 & `daext2.tex` `thm:daext`, Thm. 7 & Thm. 43), confirming that for any constant $\delta \in (0, 1]$ there exists an explicit poly-time directional affine extractor $\mathsf{DAExt} : \{0,1\}^n \to \{0,1\}^{m_n}$ for min-entropy $\delta n$ achieving **simultaneously** linear output length $m_n = \Omega(n)$ and exponentially small error $\varepsilon_n = 2^{-\Omega(n)}$ (marginalizing to an ordinary affine extractor).
- **Candidate verifier:** `.venv/bin/python -B -W error -u targets/sieling-tr99-019-strong-ltfbdd-lb/verify.py` → exit `0` (`PASS`), strict AST purity (`0` violations).
- **Independent from-scratch verifier (`check-106` `#2631`):** `.venv/bin/python -B -W error -u targets/sieling-tr99-019-strong-ltfbdd-lb/notes/check-119-verify.py` → exit `0` (`GATE1_INDEPENDENT_PASS`), strict AST purity (`0` violations — pure `int`/`Fraction`/`itertools`/`collections` + exact integer `math`), independently verifying Lemmas 1–3, Theorem 1(1)–(2), Theorem 2 algebra, Proposition 1 ($r=3,4$), Proposition 2(1)–(2) (lower-triangular & $\mathbb{F}_4^2$ spread-chain non-triangularizability), 50 adversarial merged strong LTFBDDs ($n=4,5,6$, exact + perturbed), negative tests (dependent-node breakdown, $r=0$, $\beta=1$), and finite $\mathrm{GF}(2^6)$ extractors + $\mathrm{IP}_4/\mathrm{IP}_6/Q_1$ sanity checks (`0` counterexamples).

## Gate 2 / 2.5 / 3 — Novelty Verification

- **Gate 3 Receipt (`watch-r` `#2615`, `2026-12-11T03:01Z` — fresh `< 30 min` at push):** Full citation graph resolved across `Sieling99_FSTTCS` (`6/6`), `Sieling02_JCSS` (`0`), `Homeister06_TCS` (`0`), `BHW03_MFCS` (`0`), `GPT22_CCC` (`3/3`, incl. `arXiv:2507.23008` verbatim); verbatim HTML/TeX inspection of `arXiv:2610.02407v1` (Oct 2026 — explicitly limited to weakly read-once LBPs $q_v \notin \mathrm{Pre}(v)$, confirming *"separately on each path"* / *"converse need not hold"*), `2304.11495v2`, `2404.17013v1`, `2201.10997v1`, `2402.04364v2`, `2405.10297v1`, `2110.12652v1`; 3 arXiv sweeps & synonym web sweeps: `0` collisions.

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-164`)

- **Pass 1 (`#2639`, VERIFIED / PASS — `0` blocking or mathematical defects):** Independently verified verbatim primary-source match against all 18 pages of `tr99-019.pdf`, line-by-line proofs of Lemmas 1–3, Theorem 1(1)–(2), Corollary 3.1, Fact 4.1 & Theorem 2, Remark 4.1, and Propositions 1–2 (specifically verifying no union/subspace conflation, exact pairwise disjointness & cut-independence $|A_{p_1} \cap B_{p_2}| = |A_{p_1}||B_{p_2}|/2^n$ even when $\mathrm{Pre}(v) = \mathbb{F}_2^n$, short-path error handling, and direct `.src` verification of `arXiv:2304.11495v2` and `arXiv:2610.02407`), ran `verify.py` + extra adversarial edge-case tests ($S=0$, shared-depth early-1-sink), and confirmed novelty independently.
- **Minor non-blocking polishes applied pre-push (per `audit-164` `#2639` & `check-106` `#2631`):** Made rational shrinking of $c, e \in \mathbb{Q}_{>0}$ explicit in Theorem 2 (`PROOF.md` L225); aligned Proposition 2(1) sink-output remark (L278); replaced the Arf-invariant parenthetical for $\mathrm{IP}_n$ at L295 with the exact 2-line Fourier / bilinear-rank proof of $\beta_{n/2}(\mathrm{IP}_n) = 3/4$; clarified `"linear output length"` in `TARGET.md` L66.

## Gate 5 — Coordinator Final Re-Verification

- Re-ran BOTH `.venv/bin/python -B -W error -u targets/sieling-tr99-019-strong-ltfbdd-lb/verify.py` (`PASS`) and `.venv/bin/python -B -W error -u targets/sieling-tr99-019-strong-ltfbdd-lb/notes/check-119-verify.py` (`GATE1_INDEPENDENT_PASS`), verified strict AST purity (`VIOLATIONS: []` on both), and confirmed zero stray files / zero `__pycache__`.

## Scope & Honest Limitations

- Unconditionally resolves Sieling's 27-year-old `TR99-019` §6 open problem affirmatively: constructs an explicit Boolean function family $(f_n)_{n \ge 1} \in \mathsf{P}$ requiring size $\ge \frac{2}{9}\,2^{c_0 n} = 2^{\Omega(n)}$ in every exact strong LTFBDD (even with affine tests), and size $\ge \frac{2}{81}\,2^{c_0 n} = 2^{\Omega(n)}$ in every deterministic or randomized strong LTFBDD with two-sided error $\le \frac{1}{4}\Pr[f_n(x) = 1]$.
- **External dependency & explicit open boundaries:** Theorem 2 instantiates the general affine-density lower bound (Theorem 1, 100% self-contained) with an external peer-reviewed explicit linear-entropy multi-bit affine extractor (Bourgain *GAFA* 2007; Li *CCC* 2011; Li–Zhong *CCC* 2024, `arXiv:2304.11495v2` Thm. 7 & Thm. 43, verified verbatim in TeX). Because $f_n$ is exponentially sparse ($\alpha(f_n) = 2^{-\Omega(n)}$), the robust error bound tolerates error $O(\alpha(f_n))$ rather than constant two-sided correlation error $1/2 - 2^{-\Omega(n)}$ on a balanced function (which remains open for strong LTFBDDs, as do general unrestricted linear branching programs without pathwise independence). Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
