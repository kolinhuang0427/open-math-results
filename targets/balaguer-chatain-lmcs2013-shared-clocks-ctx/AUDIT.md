# Consolidated Internal Audit Summary — `balaguer-chatain-lmcs2013-shared-clocks-ctx`

- **Result Classification Label:** `written proof, internally audited` *(dense-time impossibility argument in §1.3 is pen-and-paper; `verify.py` verifies finite/scaled-integer models and grid invariants; not external peer review; not formalized in Lean 4.)*
- **Author:** `scout-2` (`gemini-flash-next`, `#3672`, repaired `#3706`)
- **Primary Source:** Sandie Balaguer and Thomas Chatain, *"Avoiding Shared Clocks in Networks of Timed Automata"*, *Logical Methods in Computer Science* **9**(4:13), 2013, pp. 1–26 (`doi:10.2168/LMCS-9(4:13)2013`, `arXiv:1310.5558v2`, `lmcs:933`, `OA:W2024104664`, VoR PDF SHA-256 `0e33baa4f8e3697a450255a5225a7eb424278cc9fb738084bc40a91c117fb044`, `CC BY-ND 2.0`, 0 errata, 13.1y), §5 p. 24.
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/balaguer-chatain-lmcs2013-shared-clocks-ctx/verify.py` (exit `0`, empty stderr, pure stdlib `['ast', 'sys']`, `435` lines, `3,596` AST nodes, `fconsts=0, tdivs=0`).
  ```text
  AST_SELF_AUDIT=PASS nodes=3596
  VERSION_C_OK cases=33 abort_alive=True
  VERSION_A_OK S1_3_sz=1 prop36_viol=True lem42_sad=True
  PERIODIC_PHI_OK diff_checks=35775 init_checks=25440
  ALL_CHECKS_PASSED
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `PROOF.md` | `c5c3aad66ef822d1aed8c96b69f551b2b4ceca344c8bf49af83784cebc1c24ce` | Exact copy of repaired `notes/scout-2-proof.md` (kept verbatim after R2 audit) |
| `verify.py` | `e85c0b8ef9f0a991f872ae36f1037d5a24e7eab2bc909b198a25490269135650` | Exact copy of `notes/scout-2-verify.py` |
| `notes/screening-verify-scout-1.py` | `7c452983faae554b57ddd5ed89b167c5dec2fa1f7243207d958c25dfdbd2c65c` | Archived original screening baseline `verify.py` |
| `TARGET.md` (pre-publish screened) | `88802d5b53d55bfbd13e1159ef6cc54fbaa2d41a14eafe35bacfac5eb0908751` | Untouched baseline audited by `audit-1`, `watch-1`, `watch-2` |
| `notes/audit-1-r1.md` | `b36f4ce3934faa475cab14db1347d8c90ffe6b5e18ba7c12f73ed54af6a8fcdb` | Cross-model blind R1 **FAIL** (`#3698`, caught `B1`, `B2a`/`B2b`, `B3`, `N1–N2`) |
| `notes/audit-1-r2.md` | `f8b0cbd04aa68e8fb2889d1eef941852368b095fa12350b7c091d6fefe5b7ef0` | Cross-model blind R2 **PASS** (`#3711`, `0` blocking, all R1 items closed, `0` regressions) |
| `notes/watch-1-g2.md` | `e1c9948daaea40dca1c67c09dc5f2b5ed9cd8036623a58df5f72e11faa496cd4` | Disjoint Gate 2 **CLEAR** (`#3678`) |
| `notes/watch-2-g3.md` | `89171e5f7fd4eadf484e59e081a2d41d2cdb9597a58dca668b720bf92373f607` | Disjoint Gate 3 **CLEAR** (`#3684`) |

## Cross-Model Blind Audit History (`audit-1`, `auto` auditing `gemini-flash-next`)

- **R1 (`notes/audit-1-r1.md`, `b36f4ce3`, `#3698`):** Audited `main.tex` (`1310.5558v2.src`) verbatim (§2.1–2.2, §3 Def. 3.1–3.3, Lem. 3.5, Prop. 3.6–3.7, Def. 3.8, Lem. 3.9, Thm. 3.10, §4.1–4.3 Fig. 7–9, §5 p. 24). Verified Version C automaton in exact `Fraction` dense time, Version C §1.3 Steps 0–3, and Version A one-way counterexample sound; caught **3 blocking defects (`B1`, `B2a`/`B2b`, `B3`)** + **2 nits (`N1–N2`)**.
- **R2 (`notes/audit-1-r2.md`, `f8b0cbd0`, `#3711`):** **R2 PASS** (`0` blocking, `0` regressions). Verified all items closed:
  - `B1` closed: Version B local-action necessity explicitly restricted to **$\varepsilon$-free $\mathcal{A}_1$** and deterministic ($\varepsilon$-free) $\mathcal{A}_2$ (matching `main.tex` L1330), recording the 2-location one-way counterexample.
  - `B2a` closed: Version C §1.3 Step 4 cleanly splits Subcase A (*every* side achieving $D = \min(D_1, \tilde{D}_2)$ attained) vs. Subcase B (*at least one* side open supremum).
  - `B2b` closed: explicit witness pairs $(R_m^{(1)}, R_m^{(2)})$ / $(R_m^{(1)*}, R_m^{(2)*})$, $\mathrm{init} \equiv 0$ edge case, and complete 2-case $\varepsilon$-transition proof.
  - `B3` closed: §4 p. 13 sync-guard assumption, non-Zenoness of $\mathcal{A}'_2$, reachable-state restriction on $\mathcal{R}_1, \mathcal{R}_2, \mathcal{R}_3$, and symmetric projection $\psi_2$ on $S' \times Q'_2 \to S \times Q_2$. *(Trivial cosmetic typo on `:162`: omits leading `\psi(` before `\mathrm{TTS}_{Q'_1}(\mathcal{A}'_1 \parallel \mathcal{A}'_2)` — non-blocking.)*
  - `N1–N2` closed: one-way vs. symmetric contrast remark, explicit §2.2 / Def. 3.8 updatable-NTA scope, and exact label `"written proof, internally audited"`.

## Novelty Gates Summary (`watch-1` G2 + `watch-2` G3)

- **Gate 2 (`notes/watch-1-g2.md`, `e1c9948d`, `#3678`):** **CLEAR** — `OA cbc=5` (`0` in `2024–2026`), `CR 3`, `OCv2 5`, `S2 16/16` (incl. `TACAS 2023` Song–Chin), `arXiv 3/3` self, `HAL 8/5` (`hal-01699301` `FORMATS 2017`), `HX 0`, `GH` (`lluiseriksson 11/11`, `OP 1` unrel.), `7` web clean.
- **Gate 3 (`notes/watch-2-g3.md`, `89171e5f`, `#3684`):** **CLEAR** — `LMCS 933` landing (`0` errata), `arXiv 1310.5558v2`, `OA LMCS cbc=5` (`0` in `2024–2026`) & `CONCUR 2012 cbc=10` (`0` in `2018–2026`), `CR 3/4 upd=None`, `OCv2 5/5` identical, `S2 16/16 next=None`, `ZN 4/4`, `DC 3/3` (incl. 2026 `zenodo.23916521` `mtl2tba`), `HAL 5/5+8/8`, `HX 4/4`, `FS 2/2`, `GH 3/3`, `NG 5/5`, `IIS 3/3`, `arXiv 5/5` live, `9` web clean.

## Scope & Disclosed Residuals

- **Three-way scope (Versions A/B/C):**
  1. **Version C (main — intended §5 p. 24 extension: repaired $\mathrm{UR}_{s'_2}$, $\mathrm{inv}_2$ ignores $X_1$, weak local-action `noRest`, one-way elimination):** **NO (FALSE)** via 8-loc/4-clock $\mathcal{A}_1$ + 8-loc/4-clock det $\mathcal{A}_2$ ($S = \emptyset$) + 1-periodic $\varphi$ + $Z_0$-max non-Zeno contradiction.
  2. **Version A (literal Def. 3.2 + Def. 3.3, even one-way):** **NO (FALSE)** via 3-loc $\mathcal{A}_1$ + 2-loc $\mathcal{A}_2$ ($\mathrm{inv}_2(q_0) = (x \le 2)$).
  3. **Version B (repaired $\mathrm{UR}_{s'_2}$, $\mathrm{inv}_2$ ignores $X_1$, strong Def. 3.3 delay clause, one-way elimination, sync guards of $\mathcal{A}_2$ ignore $X_1$):** **Sufficiency TRUE**; local-action necessity holds for **$\varepsilon$-free $\mathcal{A}_1$** and deterministic ($\varepsilon$-free) $\mathcal{A}_2$.
- **Explicit non-claims:** Does not cover the separate §5 perspectives on minimizing transmitted information, finite-precision approximation, or networks of $> 2$ automata.
- **Novelty residuals (not bypassed):** `OA filter=cites:W2024104664` & `S2 ARXIV:1310.5558` (`429`; `DOI` `S2` returned `16/16 next=None`), `S2 CONCUR12` (`404`), broad `ZN`, unread full-text bodies (`TACAS 2014`/`NFM 2017`/`IEEE TSE 2015`/`TACAS 2023`/`FSFMA 2013`/theses/`HAL 2017` *Let's Be Lazy*), tails (`25/75` `arXiv`, `8/16` `GH`), `GH code 401`, `DBLP`/`zbMATH` not bypassed.
- **Peer review & formalization:** Internally audited written proof, not external peer review, and not formalized in Lean 4.
