# check-1 Report: `gy-1405.6671-evenodd-2pfa`

**Verdict:** `PASS` (Gate 2 PASS #542; ready for blind Pro audit — note 3 minor polish/clarity items in §4 below for the auditor to verify carefully!)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source inspected:** `tools/.arxiv_cache/eprint/1405.6671/paper.txt` (`arXiv:1405.6671v2`, §4 pp. 5–6; published `DMTCS 2138` verified in Gate 2 #542).
- **Verbatim match:**
  - Definition of `EvenOdd(k)` and open problem (*"Similarly, we do not know whether bounded-error `2pfa`s can work with fewer than $2^{k+1}$ states."*): exact match with `TARGET.md` and `PROOF.md`.
- **Scope check (`CHARTER.md` L15):** Complete self-contained lower bound proving $s \ge 2^{k+1}$ for every bounded-error `2pfa` (arbitrary real transition probabilities, stationary/$\varepsilon$-moves, interior or endmarker halting, arbitrary cut-point $\lambda \in (0, 1)$, constant margin $\delta > 0$, even looping paths allowed) solving `EvenOdd(k)`, for every $k \ge 1$ (and $k = 0$), matching the $2^{k+1}$-state `1dfa` upper bound identically. Preceding `2afa` open problem explicitly disclaimed. Not partial progress.

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from `paper.txt` and `PROOF.md` without reading `verify.py`; strictly zero float — pure `int` and `fractions.Fraction`).
- Command: `.venv/bin/python -B -W error -u targets/gy-1405.6671-evenodd-2pfa/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - Theorem 1 2-adic contradiction verified for all $k = 0 \dots 7$ and all $1 \le s < 2^{k+1}$ ($v_2(P) = a \le k$, exact parities of $P t_1(m)$ and $P t_2(m)$).
  - Lemma 2(4b) eq. (3) $\gamma_K(u)$ verified on the 2-state irreducible positive-drift SCC $K = \{0, 1\}$ ($0 \to 0$ R $1/2$, $0 \to 1$ R $1/2$, $1 \to 0$ L $1$): exact agreement between `PROOF.md` l. 90 formula ($g_K \sum_{w \in D_K} \pi_{D_K}(w) \widetilde{G}_{\mathbb{Z}}(w, u; 0)$), $\widetilde{w}_K / \widetilde{\Delta}_K = (2, 1)$, and exact finite-strip Green's function $G_K(0, u; 1, 10; 20)$.
  - All-minors Matrix-Tree exact equality verified against $(I - E)^{-1}$ on a 3-transient + 3-sink Markov chain.

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/gy-1405.6671-evenodd-2pfa/verify.py` → exit `0`, `PASS` (zero float keywords; all `/` ops are exact `Fraction` divisions).

## 4. Minor Notes & Careful-Check Spots for Blind Auditor
1. **`PROOF.md` l. 184 (tiny typo):** `s_sub := b + sum_{r in R_sub} (Delta_r + d_r)` double-counts `d_r`, because `b := 1 + sum_{r=1}^{l-1} d_r` already includes all `d_r` (should be `s_sub := b + sum_{r in R_sub} Delta_r`).
2. **`PROOF.md` l. 174:** eq. (7) sum should explicitly include the strip constraint `1 <= x_r <= N` (absorbed into the non-bulk slice `x_r < M_N` or `N - y_r < M_N`).
3. **`PROOF.md` ll. 130–131:** clean up inline draft phrase `"Wait: more directly,"` (use eq. `x + beta_p = (N+1) p_hit(x; N) + E_{x,p}[beta_{S_tau}]` directly).
4. **High-value deep-check spots:** Lemma 2(4b) eqs. (3)–(4) (verify `gamma_K(u)` positivity/reachability when `K` has no `-`-cycle but has `0`-displacement cycles, and exact `c_right(u, m)` convergence) and Lemma 3 Case III `M_N = floor((ln N)^2)` non-bulk/bulk decomposition.
