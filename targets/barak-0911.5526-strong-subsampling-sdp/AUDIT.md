# Audit Record: `targets/barak-0911.5526-strong-subsampling-sdp`

- **Target:** Boaz Barak, Moritz Hardt, Thomas Holenstein, and David Steurer, *"Subsampling Mathematical Relaxations and Average-case Complexity"*, *Proc. 22nd ACM-SIAM SODA 2011*, pp. 512–531 (`DOI:10.1137/1.9781611973082.41`; full version `arXiv:0911.5526v2`, `propsdp.tex`, §1.2 L838–843 & §7 `Theorem \ref{thm:subsample-ug}` L2026–2038).
- **Label:** `written proof, internally audited`
- **Verdict:** **PASS** (Gate 1 `check-83` PASS `#2115`; Gate 2.5 + Gate 3 `watch-l` PASS `2026-12-10T09:56:10Z` `#2065`; Blind Pro Gate 4 `audit-123` Pass-2 PASS `#2110`; Coordinator Gate 5 PASS).

## 1. Blind Pro Gate 4 Audit (`audit-123`, `#2095` -> `#2110`)

- **Blindness:** Strictly blind Pro audit (zero access to `notes/*`, `AUDIT.md`, `RESULTS.md`, or prior discussion).
- **Pass 1 (`#2095`):** Verified the main proofs of Theorem 1 ($J(15m,6m,m)$ Johnson graphs, $\mathrm{opt} = \mathrm{Las}_k = \mathrm{sdp}_3 = 2/3$ vs subsample $\mathrm{sdp}_3 \ge 25/36$ up to $(n_m/\Delta_m)^{21/20}$), Corollary 1 (balanced blow-ups $G_m^{(B_m)}$ with exact $B_m^3$ cancellation), Theorem 2 (linear-density threshold $\Delta = \alpha N$ via Lemmas 5.1–5.4), and `verify.py` as mathematically sound, flagging 2 blocking fixes and 3 non-blocking polishes:
  1. **B1 (`PROOF.md` L180, L225):** Corrected displayed exact integer `3 * 2^4 * 3^33 = 266,834,907,194,665,104` and decimal ratio `0.7022 < 3/4`.
  2. **B2 (`PROOF.md` L65–95, L135, L273):** Added the exact converse in Lemma 2.1(2) ($w_u := u_0 - u_1$, $u_0 + u_1 = e$ cancellation yielding $\mathrm{sdp}_{3,+}^{\mathrm{UG}}(\mathcal{G}) = 1 - \mathrm{sdp}_3(G)$ identically on every nonempty graph) and the degree-1 quotient-algebra isomorphism yielding $\mathrm{Las}_k^{\mathrm{UG}}(\mathcal{G}) = 1 - \mathrm{Las}_k(G)$ for every $k \ge 1$.
  3. **NB1–NB3:** Fixed `propsdp.tex` section numbers (`§3`, `§5`, `§6`, `§7`), updated constant-degree example to $\lceil d \cdot n_m/\Delta_m \rceil$ with explicit integer-interval width $> 10^4 > 1$ for $m \ge 11$, and generalized the empty-graph convention to all reasonable relaxations $\mathrm{sdp}_{\mathcal{M}}$.
- **Pass 2 (`#2110`):** Verified every blocking (`B1`, `B2`) and non-blocking (`NB1`–`NB3`) fix cleanly resolved and re-verified `verify.py` (`exit 0`, `ALL 6 VERIFICATION SUITES PASSED: PASS`); issued **PASS**.

## 2. Independent Gate 1 Verification (`check-83`, `#2115`)

- **Primary-source & bibliographic check:** Confirmed verbatim fidelity against `tools/.arxiv_cache/eprint/0911.5526/propsdp.tex` and verified all 12 bibliographic references/DOIs/venues/pages. Applied 3 minor editorial fixes flagged by `check-83` (`PROOF.md` L41 triangle-inequality remark $\|w_u - w_z\|^2 \le \|w_u + w_v\|^2 + \|w_v + w_z\|^2$, L261 wreath-product order $S_{B_m} \wr S_{15m}$, L275 Footnote 3).
- **Independent from-scratch verifier (`notes/check-83-verify.py`):** Pure stdlib exact `int`/`Fraction` arithmetic (zero `math` import, zero `float`/`complex`/`ast.Div`/neg-`ast.Pow`/`random`), independently verifying brute-force $G_1$ (`5005` vertices, `deg=756`, `1`-junta `2/3`), both directions of Lemma 2.1(2) (with non-orthogonal $e$), symbolic Lasserre bijection, independent 8-cell Venn counts $|\mathcal{T}_m|$ (`m=1..3`), all exact integer inequalities, blow-up invariance, and Theorem 2 constants:
  - `verify.py`: `ALL 6 VERIFICATION SUITES PASSED: PASS`
  - `notes/check-83-verify.py`: `ALL 6 INDEPENDENT CHECK-83 VERIFICATION SUITES PASSED: PASS`

## 3. Novelty Verification (`watch-l`, `2026-12-10T09:56:10Z`)

- **Receipts:** `notes/novelty-gate2.md`, `notes/novelty-gate2.5.md`, `notes/novelty-gate3.md` (`PASS — 100% NOVEL`): audited all citers of `BHHS11` (`10.1137/1.9781611973082.41` / `0911.5526v2`), `ADKK03`, `RV07`, `Kar99`, `FS02`, `MRX20`, `openai/math` (`231fff3`), all 5 GitHub HEADs, `hexagonmath`, `isitsolved`, `lefttosolve`, `ECCC 2026`, `arXiv` API, `viXra`/`ai.viXra`, and web; `0` collisions.

## 4. Coordinator Gate 5 Verification

- Re-ran both `verify.py` and `notes/check-83-verify.py` under `.venv/bin/python -B -W error -u` (both exit `0`, PASS).
- Confirmed strict AST purity (`0` `float`/`complex` constants or calls, `0` `ast.Div`, `0` negative `ast.Pow`, `0` `random`) on both scripts and clean directory hygiene (`0` `.pdf`/`.tex`/`.pyc`/`__pycache__`).
