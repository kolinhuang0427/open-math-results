# check-1 Report: `tr06-036-exact-induced-matching-partition`

**Verdict:** `PASS` (Gate 2 PASS #857; 0 blocking defects, 2 tiny editorial notes in §4 below for blind Pro auditor)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source inspected:** `tools/.eccc_cache/TR06-036.txt` (ECCC TR06-036, §3 Thm. 9 p. 5, §5.2 Table 2 p. 14, Thm. 17(4), §6 p. 18).
- **Verbatim match:**
  - Row $(\{1\}, \mathbb{N})$ of Table 2 reports `2 | 5`, Theorem 9 states `Exact-M_k-Colorability` is $\mathsf{BH}_{2k}(\mathsf{NP})$-complete for $M_k = \{3k+1, 3k+3, \dots, 5k-1\}$ (hence `Exact-4-Colorability` is $\mathsf{DP}$-complete), and §6 notes *"This value of $k$ is not yet optimal in some cases."* Exact match with `TARGET.md` and `PROOF.md`.
- **Scope check (`CHARTER.md` L15):** Clean self-contained improvement of `TR06-036` Table 2 Row 3 from `2 | 5` to `2 | 4` (Theorem 1), sharpening of its $\mathsf{BH}_{2r}(\mathsf{NP})$ lift from $\{4r+1,\dots,6r-1\}$ to $\{3r+1,\dots,5r-1\}$ (Theorem 2), and exact logspace reduction between the first two `?` cells of column $\rho = \{0, 1\}$ (Corollary 1). Explicitly disclaims $k = 3$ for $(\{1\}, \mathbb{N})$, $i \in \{3, 4\}$ for $(\{0, 1\}, \mathbb{N})$, absolute $\mathsf{DP}$-completeness of the `?` cells, re-proof of Rothe's Theorem 9, `#228`, and `arXiv:2607.09442`.

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from `TR06-036.txt` and `PROOF.md` without reading `verify.py`; strictly zero float and zero true division — pure `int`/backtracking).
- Command: `.venv/bin/python -B -W error -u targets/tr06-036-exact-induced-matching-partition/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - Proposition 1: exhaustive verification across ALL `75` labeled simple graphs on $n = 1 \dots 4$ × both $\rho \in \{\mathbb{N}, \{0, 1\}\}$ (`150` pairs) + nonempty-part convention for all $n \le 3, k \in [1, n]$ + `C5, K4, K3+iso`.
  - Length-3 bridge connectivity preservation (`K3 + K3 -> chi=3`, `K2 + K2 -> chi<=3`), $K_{k-4}$ join (`K4 + K1 -> chi=5`), and exact descending $\mathsf{BH}_{2r}(\mathsf{NP})$ chains $M_r$ for $r = 1 \dots 15$.

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/tr06-036-exact-induced-matching-partition/verify.py` → exit `0`, `PASS` (`DIVS: []`, `KW: []`).

## 4. Tiny Editorial Notes for Blind Auditor
1. **`PROOF.md` ll. 86 & 90:** Trim inline drafting remarks (`"Wait: check the edge case..."`, `"Oops — check edge..."`).
2. **`PROOF.md` l. 73 (`G_conn` logspace):** Connecting components is in deterministic logspace by Reingold (2008, `SL = L`), or even simpler without invoking Reingold: link every consecutive vertex pair $v_i - a_i - b_i - v_{i+1}$ ($i = 1, \dots, n-1$) by a length-3 bridge (always connected, trivially logspace, still $\chi = \chi(G)$ for $\chi(G) \ge 3$ and $\le 3$ for $\chi(G) \le 2$).
