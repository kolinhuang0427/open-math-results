# Audit Record: `targets/soltys-1102.1208-median-syncbit`

- **Target:** Karolina Sołtys, *"The hardness of Median in the synchronized bit communication model"*, *TAMC 2011* (LNCS 6648, pp. 409–415, `DOI:10.1007/978-3-642-20877-5_40`) / `arXiv:1102.1208` (`median3.tex` §Conclusions L168–171), extending Russell Impagliazzo and Ryan Williams (*CCC 2010*, pp. 259–269, `DOI:10.1109/ccc.2010.32`).
- **Label:** `written proof, internally audited`
- **Verdict:** **PASS** (Gate 1 `check-84` PASS `#2114`; Gate 2.5 + Gate 3 `watch-l` PASS `2026-12-10T09:58:34Z` `#2067`; Blind Pro Gate 4 `audit-124` Pass-2 PASS `#2109`; Coordinator Gate 5 PASS).

## 1. Blind Pro Gate 4 Audit (`audit-124`, `#2093` -> `#2109`)

- **Blindness:** Strictly blind Pro audit (zero access to `notes/*`, `AUDIT.md`, `RESULTS.md`, or prior discussion).
- **Pass 1 (`#2093`):** Verified all core proofs of Theorems 1–3, KL-potential round elimination (Lemmas 2.1, 2.2, 3.1), matching exact-constant-$1/2$ upper bound, Pinsker randomized elimination (Lemma 4.1), exact `Strategy -> Median` parity-preserving and equal-sized `[4m]` reduction (Proposition 5.1), simultaneous-capable sync-bit simulation (Lemma 5.2), and `verify.py` as mathematically sound, flagging 2 surgical blocking hygiene defects and 4 non-blocking polishes:
  1. **Blocking 1 (`PROOF.md` L196–197):** Fixed off-support completion $\widetilde{x}(x') := \widetilde{x}(x'_0)$ ($x'_0 \in \operatorname{supp}(P')$) so $\Pi_1(\widetilde{x}(x')) = m_1^*$ holds everywhere, guaranteeing worst-case communication $\le C - \ell^*$ across all of $\mathcal{Y}^{(v^*)} \times \mathcal{X}^{(v^*)}$.
  2. **Blocking 2 (`PROOF.md` L22–24, L312–322):** Explicitly stated the fixed alternating speaker schedule hypothesis in Theorem 2's $1/3$-error clause (noting coin-varying starting speaker costs $+1$ empty round, replacing $R$ by $R+1$) and replaced the extra-round parenthetical with the $R$-preserving Round-$R$ output-bit append ($B'_r \le B' = 7(B+1) \ge 7 > 0$, keeping $2^s \ge 512 R^2(B+1) > 483 R^2(B+1) = 69 R^2 B' > \frac{\ln 2}{2\Delta^2} R^2 B'$ strictly for all $R \ge 1, B \ge 0$, also resolving NB2).
  3. **Non-blocking 1 & 3 (`PROOF.md` L16–17, L23, L28, L253, L405–408):** Tightened asymptotic qualifiers, fixed §6 $m = 2(N^2/2)^k - 1 = \Theta((N^2/2)^k) \le 2 N^{2k}$, and accounted for right-player-first padding via $r(m) \le k - 2$.
- **Pass 2 (`#2109`):** Verified every blocking and non-blocking fix cleanly resolved with zero remaining gaps; issued **PASS**.

## 2. Independent Gate 1 Verification (`check-84`, `#2114`)

- **Primary-source & bibliographic check:** Confirmed verbatim fidelity against `tools/.arxiv_cache/eprint/1102.1208/median3.tex` (L75, L107, L124–134, L137–162, L168–171) and verified all external citations; flagged 2 bibliographic page-range typos (`[Soł11]` *TAMC 2011* `pp. 409–415` instead of `432–441`, and `[MYZ25]` *ITCS 2025* `75:1–75:14` instead of `75:1–75:16`), both fixed in `PROOF.md` and `TARGET.md` before Gate 5.
- **Independent from-scratch verifier (`notes/check-84-verify.py`):** Pure stdlib exact `int`/`Fraction` arithmetic (zero `float`/`complex`/`ast.Div`/neg-`ast.Pow`/`random`/`math`), independently testing full separated-state receiver reconstruction of $v_{r-1}$ from `prev_path_bits` in the deterministic upper bound, exhaustive $k = 1..4$ `Strategy -> Median` reductions (both lower and upper medians), and an explicit injective fixed-width codec for Lemma 5.2:
  - `verify.py`: `ALL CHECKS PASSED.`
  - `notes/check-84-verify.py`: `ALL INDEPENDENT GATE 1 CHECKS PASSED.`

## 3. Novelty Verification (`watch-l`, `2026-12-10T09:58:34Z`)

- **Receipts:** `notes/novelty-gate2.md`, `notes/novelty-gate2.5.md`, `notes/novelty-gate3.md` (`PASS — 100% NOVEL`): audited all 25 OpenCitations citers of `IW10` (`10.1109/ccc.2010.32`), *TAMC* 2011 (`10.1007/978-3-642-20877-5_40`), `BLP15`, `Yeh20`, `MYZ25`, `2508.19158v1`, `openai/math` (`231fff3`), all 5 GitHub HEADs, `hexagonmath`, `isitsolved`, `lefttosolve`, `ECCC 2026`, `arXiv` API, `viXra`/`ai.viXra`, and web; `0` collisions.

## 4. Coordinator Gate 5 Verification

- Re-ran both `verify.py` and `notes/check-84-verify.py` under `.venv/bin/python -B -W error -u` (both exit `0`, PASS).
- Confirmed strict AST purity (`0` `float`/`complex` constants or calls, `0` `ast.Div`, `0` negative `ast.Pow`, `0` `random`) on both scripts and clean directory hygiene (`0` `.pdf`/`.tex`/`.pyc`/`__pycache__`).
