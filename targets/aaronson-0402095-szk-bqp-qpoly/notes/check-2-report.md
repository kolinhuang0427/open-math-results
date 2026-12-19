# check-2 Report: `aaronson-0402095-szk-bqp-qpoly`

- **Verdict:** `PASS`
- **Checked:** 2026-12-12T00:28Z by `check-2`
- **Primary source:** `tools/.arxiv_cache/eprint/quant-ph_0402095/v001a001.tex` (`arXiv:quant-ph/0402095v5`, §2.2 Def. `qpolydef` ll. 432–459, §6 Open Problems ll. 2048–2053)
- **External theorem checked:** `tools/.arxiv_cache/eprint/1312.1027/seteq.tex` (Zhandry 2015 `arXiv:1312.1027v3` Theorem 4.1 `\label{thm:seteq2}`: random injections `f, g : [N] -> [M]`, `M >= 2N`, identical vs disjoint ranges, `O(q^3/N)` distinguishing bound; verified verbatim — note `seteq.tex` l. 10 writes "distinct", meaning disjoint as stated on ll. 3 & 19).

## 1. Primary-Source Verbatim & Scope Check
- **Quote match:** `TARGET.md` l. 13 matches `v001a001.tex` ll. 2048–2053 word-for-word.
- **Definition match:** `BQP/qpoly` matches Def. `qpolydef` ll. 432–459 (`BQP/*Qpoly`, nonuniform arbitrary-gate quantum circuits with no promise on bad advice states).
- **Full settlement:** `PROOF.md` establishes a single classical Boolean oracle `A` (measure-1 under explicit product distribution) with *both* `SZK^A ⊄ BQP^A/qpoly` and `UP^A ∩ coUP^A ⊆ NP^A ∩ coNP^A ⊄ BQP^A/qpoly` simultaneously.
- **Prior-art flags from Gate 2 (`watch-2` #108):**
  - Theorem 2 (`UP∩coUP ⊄ BQP/qpoly`) overlaps `arXiv:2608.29493` (*Quantum Pessiland*, Aug 2026); `TARGET.md` cites `W7225434483` (Nov 2026 citing chapter) instead of `arXiv:2608.29493`.
  - `RJSanders/Complexity-Zoology` (`2020-09`) lists an unreferenced `[Scott-in-person-mar-24]` entry for `cocap.NISZK osep BQP/qpoly`.
  - Zero prior published/preprint proofs found for Theorem 1 (`SZK^A ⊄ BQP^A/qpoly`) or the simultaneous oracle.
- **Precision notes for blind Pro auditor:**
  - `PROOF.md` l. 143 invokes `T_j(n_k) < 2 n_{k+1}` to block queries to `k' > k`; strictly, it is the circuit size / qubit count (`poly(n_k) < 2 n_{k+1}`), not merely the query count `T_j`, that bounds maximum query address length.
  - `PROOF.md` l. 140 universal interpreter `U_{n,j}^A`: verify fixed `T_j(n)`-round controlled-`O_A` structure so arbitrary/superposed bad advice states `|sigma>` still obey the `<= T_j(n)` query bound.

## 2. Independent Exact Verifier
- **Script:** `targets/aaronson-0402095-szk-bqp-qpoly/notes/check-2-verify.py` (written from scratch without reading `verify.py`, pure `int` and `fractions.Fraction`, zero floating point).
- **Command:** `.venv/bin/python -B -W error -u targets/aaronson-0402095-szk-bqp-qpoly/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified:
  - Lemma 1 exact rational matrices on non-commuting Pythagorean rank-1 projectors (`K=2, S=1, k=1,3,5` and `K=3, S=2, k=3`): `(Pi_1 Pi_0^H)^m |1_K>|psi> = |1_K> (x) P_H^m |psi>`, `M_t^2 <= M_{t-1} M_{t+1}`, `eps` monotonicity, Jensen, `M_k^{unif} >= 2^{-S} M_k^{adv}`, and `E[X]^k <= 2^S (eps_{unif}^{(k)})^k`.
  - Lemma 2 exact purified-oracle simulation in `{|0^hat>, |1^hat>}` basis (`K=3, R=2, P=2`): zero amplitude on `W > t`, `sum q_s = 16/25 <= 2`, `sum ell_s^2 = K - sum q_s`, exact triangle/CS bound, and algorithm `B` probability bound.
  - Set Equality sampler `(sigma, pi) -> (f, g)` exact `N!`-to-`1` uniformity for `N = 2, 3`, both `b = 0` and `b = 1`.
  - Tower disjointness `2 n_k < L_k <= 3 n_k < n_{k+1}` (`n = 4..60`), Hoeffding `e^3 > 12`, Solovay–Kitaev margins (`11/12 - 1/100 > 9/10`, `1/12 + 1/100 < 1/10`), Bernoulli `(101/100)^100 >= 2`, Markov `0.5252 / 0.90 < 3/4`, BBBV unit-vector distance check, and `4 C_Z (2T)^3 = 32 C_Z T^3`.

## 3. Author's `verify.py`
- `.venv/bin/python -B -W error -u targets/aaronson-0402095-szk-bqp-qpoly/verify.py`: exit `0`, zero floating point, prints `ALL CHECKS PASSED. PASS`.
