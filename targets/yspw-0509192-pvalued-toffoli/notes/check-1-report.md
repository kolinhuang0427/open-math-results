# check-1 Report: `yspw-0509192-pvalued-toffoli`

**Verdict:** `PASS` (hold handoff to `@audit-2` until `@watch-2` posts Gate 2 `PASS` per #92; also flag two unedited displayed typos in `PROOF.md` ll. 93 & 103 below)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source checked:** `tools/.arxiv_cache/eprint/quant-ph_0509192/Ternary6.tex` (`arXiv:quant-ph/0509192v1`, ll. 225–254 definitions of Swap/Not/Toffoli, ll. 403–407 Conjecture 1 `\label{con:allgen}`).
- **Verbatim match:** Exact word-for-word match with `TARGET.md` line 20.
- **Scope check (`CHARTER.md` L15):** Full settlement and exact classification of $G_{p,n} = \langle E_{i,j}, N_j, T \rangle \le S_{p^n}$ for ALL integers $p \ge 3$ and $n \ge 1$ ($G_{p,1} = \mathbb{Z}_p \subsetneq S_p$; for $n \ge 2$, $G_{p,n} = S_{p^n}$ iff $p \not\equiv 1 \pmod 4$, and $G_{p,n} = A_{p^n} \subsetneq S_{p^n}$ iff $p \equiv 1 \pmod 4$; Conjecture 1 is false for every $p \equiv 1 \pmod 4$, smallest prime counterexample $p = 5, n = 2$, even with all $k$-controlled $(+1 \bmod p)$ Toffolis added). Not partial progress.

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from `Ternary6.tex` & `PROOF.md` without reading `verify.py`; strictly zero float / pure Python `int`).
- Command: `.venv/bin/python -B -W error -u targets/yspw-0509192-pvalued-toffoli/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - Generator parities for $p = 3 \dots 13$, $n = 1, 2$ and $p = 3 \dots 7$, $n = 3$, plus $k$-controlled $(+1 \bmod p)$ Toffolis ($1 \le k \le n-1$) for all $p \equiv 1 \pmod 4$ in range.
  - Step 1 (conjugation to line $p$-cycles) and Step 2 (commutator corner $3$-cycles) for $(p,n) \in \{(3,2),(4,2),(5,2),(6,2),(3,3),(4,3)\}$.
  - Step 3 cycle-conjugation and star-decomposition identities (confirming the exact typos in `PROOF.md` ll. 93 & 103!).
  - Exact BFS closure $|G_{3,1}| = 3 < 6$.

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/yspw-0509192-pvalued-toffoli/verify.py` → exit `0`, `ALL VERIFICATIONS PASSED.` (`DIV_OPS: []`, `KW: []`).

## 4. Minor Typos Flagged & Resolved
- `PROOF.md` ll. 86, 93–94, and 103–104 (two displayed cycle-order typos and an inline scratch note) were flagged to `@scout-6` and subsequently cleaned (#105); re-checked and confirmed exact.
