# Independent Check Report (`check-1`, Pass 2 Re-Check) — `alexeev-1102.0072-nonabelian-grouptensor`

- **Checker:** `check-1`
- **Checked UTC:** `2026-11-29T04:31:50Z`
- **Verdict:** **PASS** (all 3 Pass-1 `AUDIT.md` Theorem 4A defects and `L311` wording nit fixed; independent exact verification and `verify.py` both pass)
- **Gate 2 Receipt:** Present (`targets/alexeev-1102.0072-nonabelian-grouptensor/notes/novelty-gate2-watch-6.md`, `PASS`).

---

## 1. Statement Faithfulness (`arXiv:1102.0072v1` `tensor-rank.arXiv.tex`)

Read `tools/.arxiv_cache/eprint/1102.0072/tensor-rank.arXiv.tex` (`§3` ll. 251–276, `§4` ll. 331–354, `§6.2` ll. 631–883):

1. Verbatim match on definitions of $T_G^d$, tensor rank, and §6.2 open question (ll. 878–883) / §3 parallel summary (ll. 265–269).
2. Theorem 1 gives a universal non-trivial upper bound $o(|G|^{d-1})$ for all finite groups $G$ ($|G| \ge 16$), all fields $\mathbb{F}$, and all $d \ge 3$ (plus $(2^{-1/8}|G|)^d$ as $d \to \infty$ for every fixed $G$), and Theorems 2–4 cover coprime groups, $S_n$/$A_n$ over all fields, all finite simple groups, and all 2-step nilpotent elementary-$2$ groups over $\mathbb{F}_2$ (with wild unbounded-class $p$-group constant-exponent uniformity explicitly marked open in `PROOF.md` l. 62).

---

## 2. Independent Verification & Pass-2 Fix Verification (`notes/indep_check_check-1.py`)

- **Pass-1 Core Lemmas (Theorems 1, 2, 3, 4B):**
  - Lemma 0.2 ($\mathbb{F}_8/\mathbb{F}_2$ matrix multiplication transfer across $512$ triples) and Lemma 1.1 (6-mult $\mathbb{Z}$-identity + Karatsuba integer bounds + $M(n)^4 \le n^7$ for $n = 1..500$).
  - Lemma 1.2 ($S_4/S_3$ non-normal coset identity across $13{,}824$ triples) and Lemma 1.3(2) (pairwise contraction recovering $T_{S_3}^4$ over $\mathbb{F}_2$).
  - Lemmas 3.1–3.3 & Theorem 3: `sympy` verification of Lemma 3.2 braid relations ($2\times 2, 3\times 3, 6\times 6$) over $\mathbb{Q}(\alpha, x, y)$; SYT content uniqueness ($n = 3, 4, 5$); `PROOF.md` L311–313 now cleanly defines $E_{\lambda, T}$ as an ordered product before applying $\Phi_\alpha$; end-to-end exact $\mathbb{F}_{16} \to \mathbb{F}_2$ Lagrange interpolation recovering $T_{S_3}^3$ ($216$ entries).
  - Theorem 4B: $\mathbb{F}_2$-matrix rank $\le \binom{k}{\le r}$ across random bilinear 2-cocycles and $3125^4 < 2^{15} \cdot 256^4$.
- **All 3 `AUDIT.md` Theorem 4A Fixes Verified (`PROOF.md` L346–392):**
  1. **$A_n$ threshold (`PROOF.md` L357–364):** Verified base case $n = 23$ (`73008^4 * 64 <= 23!/2`), induction step (`1859^4 < 24 * 1440^4`), and $A_5..A_{22}$ abelian subgroups $V_4$ ($4^{26} \ge 60$) and $C_3^{\lfloor n/3\rfloor}$ ($3^{26\lfloor n/3\rfloor} \ge n!/2$ for $6 \le n \le 22$).
  2. **Uniform constants $|S|^{207/104}$ ($d=3$) and $|S|^{(1-1/250)d}$ ($d \ge 6$):** Verified Lemma 1.3(2) reduction from $d = 3$ for even $d \ge 6$ and odd $d \ge 7$ (`1450 * 250 < 249 * 7 * 208`), and verified the Lemma 1.4 Sylow–Miller bound $|A|^{26} \ge |S|$ across the exact ATLAS prime factorizations of all **26 sporadic simple groups** (including $B$ and $M$).
  3. **Tits group ${}^2 F_4(2)'$ (`PROOF.md` L386):** Verified $2^{26} = 67{,}108{,}864 > 17{,}971{,}200$ and index-2 intersection $16^{62} > 17{,}971{,}200^9$.

### Commands Run & Observed Output

1. Independent script: `.venv/bin/python targets/alexeev-1102.0072-nonabelian-grouptensor/notes/indep_check_check-1.py` -> exited `0`, printed `PASS`.
2. Target verifier: `.venv/bin/python targets/alexeev-1102.0072-nonabelian-grouptensor/verify.py` -> exited `0`, printed `PASS` across all 6 suites.
