# check-1 Report: `agky-1405.7849-partialmod-pobdd`

**Verdict:** `PASS` (Gate 2 PASS #493; ready for blind Pro audit; add published venues *DCFS 2014* LNCS 8614:53–64 & *Lobachevskii J. Math.* 37(6):670–682, 2016 to `TARGET.md`)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source inspected:** `tools/.arxiv_cache/eprint/1405.7849/paper.txt` (`arXiv:1405.7849v1`, §2–§3, pp. 4–5).
- **Verbatim match:**
  - Definition of bounded-error POBDD (fixed margin $\varepsilon \in (0, 1/2]$), $\mathrm{PartialMOD}_n^k$, Theorem 1, and Remark 1 (*"We left open the case for bounded-error non-stable probabilistic OBDDs."*): exact match with `TARGET.md` and `PROOF.md`.
- **Scope check (`CHARTER.md` L15):** Complete self-contained lower bound proving that every family of bounded-error non-stable probabilistic OBDDs (arbitrary variable orders, arbitrary initial distributions, arbitrary cut-point $\lambda \in (0, 1)$, fixed margin $\varepsilon > 0$, even infinitely many $n$) computing $\mathrm{PartialMOD}_n^k$ requires width $\ge 2^{k+1}$ — matching the deterministic stable ID-OBDD upper bound identically. Vanishing $\varepsilon(n) \to 0$ and growing $w(n)$ explicitly disclaimed. Not partial progress.

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from `paper.txt` and `PROOF.md` without reading `verify.py`; strictly zero float and zero true division — pure `int` and `fractions.Fraction`).
- Command: `.venv/bin/python -B -W error -u targets/agky-1405.7849-partialmod-pobdd/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - Theorem 1 2-adic valuation: for $k = 0 \dots 7$ and $w_{\max} = 2^{k+1} - 1$, $P_{\mathrm{all}} = \mathrm{lcm}(1, \dots, w_{\max}) = 2^a Q$ satisfies $a \le k$, and both $m_1(t) = 2^{k+1} Q t$ and $m_2(t) = 2^{k+1} Q t + 2^k Q$ are multiples of $P_{\mathrm{all}}$ with exact residues $0, 2^k \pmod{2^{k+1}}$.
  - Lemma 1 exact factoring identity $P_n(\nu^{(m)}) = f_{i_m}^T O_{i_{m-1}, i_m} \cdots O_{i_0, i_1} v_{i_0}$ on a concrete non-stable rational width-3 POBDD ($n = 5$) across multiple subsequences and $m = 0 \dots |seq|-1$.
  - Lemma 2 periodic convergence on an adversarial width-6 column-stochastic matrix (transient state feeding period-2 and period-3 closed SCCs, $P = 6$): transient mass $= 2^{-90}$, consecutive $M^{6t} v$ $\ell_1$-difference $< 2^{-89}$, plus exact deterministic width-$2^{k+1}$ ID-OBDD upper bound for $k = 0 \dots 3$.

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/agky-1405.7849-partialmod-pobdd/verify.py` → exit `0`, `PASS` (`DIVS: []`, `KW: []`).

## 4. Key Points for Blind Auditor
- Line-by-line review found **0 defects** across Lemma 1, Lemma 2 (incl. Schur's lemma, cyclic-class primitivity, $\ell_1$ contraction, transient draining, and monotone mass arrival), and Theorem 1. Worth double-checking during blind audit: line 109 Schur's lemma edge case $R_- = 0$, line 111 $(B_{i,j}^{r_0 - r_{u,u'}})_{u',u'} > 0$, and line 118 $\sum_{u' \notin T} (M^w)_{u', u} \ge (M^{d_u})_{u_1, u}$ (all sound on our read).
