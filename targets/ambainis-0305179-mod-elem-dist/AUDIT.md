# Audit — `targets/ambainis-0305179-mod-elem-dist`

- **Target:** `targets/ambainis-0305179-mod-elem-dist` — Andris Ambainis, *"Polynomial Degree and Lower Bounds in Quantum Complexity: Collision and Element Distinctness with Small Range"*, `arXiv:quant-ph/0305179v3` (May 2003) / *Theory of Computing* **1**(3):37–46, 2005 (`DOI:10.4086/toc.2005.v001a003`), `main.tex` §4 Open Problem 1 (L632–644; separate approximate-degree remark L646–655).
- **Author:** `attack-331` (`PROOF.md`, `verify.py`)
- **Gate 1 Independent Checker:** `check-95` (`notes/check-95-verify.py`, `#2292`)
- **Gate 2.5 / Gate 3 Watcher:** `watch-l` (`notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`, `#2253`)
- **Gate 4 Blind Pro Auditor:** `audit-135` (`#2295`, Pass 1 PASS — strictly blind, zero `notes/*` access)
- **Gate 5 Coordinator Re-Verification:** `2026-12-10T13:08Z`
- **Final Verdict:** **`PASS — READY FOR REPORT`** (`written proof, internally audited`)

## Gate 1 — Primary Source, Bibliography, and Independent Exact Verification

- **Primary source verified verbatim:** `tools/.arxiv_cache/eprint/quant-ph_0305179/main.tex` Open Problem 1 (L632–644, plus L646–655 scope boundary); *Theory of Computing* **1**(3):37–46 (2005) `DOI:10.4086/toc.2005.v001a003` and Ambainis *SICOMP* **37**(1):210–239 (2007) verified.
- **Candidate verifier:** `.venv/bin/python -B -W error -u targets/ambainis-0305179-mod-elem-dist/verify.py` → exit `0` (`ALL 3 EXACT RATIONAL VERIFICATION SUITES PASSED: PASS`); strict AST purity (`0` violations — pure stdlib `int`/`Fraction` + exact integer `math` only).
- **Independent from-scratch verifier (`check-95` `#2292`):** `.venv/bin/python -B -W error -u targets/ambainis-0305179-mod-elem-dist/notes/check-95-verify.py` → exit `0`, strict AST purity (`0` violations), independently building $\mathbb{S}_1..\mathbb{S}_6$ character tables from Young's seminormal form (independent of `verify.py`'s Murnaghan–Nakayama) and verifying $T^2\Pi_{\mathrm{id}_{\{2,\dots,r\}}}$ for $r \in \{2,3,4,5\}$, the $(r-1)!$-to-$1$ isometry $J$ on 6 $(N,r)$ pairs, literal string-indexed $\widehat{\Gamma}$ + coordinate symmetry + Bareiss SPD checks on $(4,3,1),(4,2,1),(5,4,1),(5,3,2)$, Lemmas 1–3, Props 1–2, and 49 non-asymptotic constant regimes across $r \in \{2,3,4,5,10,25,50\}$.

## Gate 2 / 2.5 / 3 — Novelty Verification

- **Gate 3 Receipt (`watch-l` `#2253`, `2026-12-10T12:33:13Z` — fresh `< 1h` at push):** Audited all 67 `OpenCitations` citers of *ToC* 2005 (`10.4086/toc.2005.v001a003`), Rosmanis (`1401.3826`, `r=2` only), Špalek (`1304.0845`, large range $M \ge N^{k/(k-1)}$), Belovs (`1204.5074`, `2604.05133v2`), Ambainis–Kokainis–Vihrovs (`2610.32693v3`, §5 notes absent smaller classes open), and **Peng–Hou–Dong (`arXiv:2611.17804v1`, Nov 2026)** — explicitly cited and contrasted in `PROOF.md` §1.4 (single-type *search* over $(1^{N-3}, 3)$ via compressed permutation oracles does not resolve minimal-range $M = N$ decision $\operatorname{ModED}_{N, N}$ and does not construct an explicit negative-weights adversary $\mathrm{Adv}^\pm \ge \lfloor N^{2/3}\rfloor/(5r)$ for all $r \ge 2$). Sweep 74 (`12:37:11Z`), `viXra`, and all live trackers: `0` collisions.

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-135`, `#2295`)

- **Pass 1 PASS — `0` blocking defects:** Independently verified verbatim Open Problem 1, prior-art distinctions, $(r-1)!$-to-$1$ isometry $J$ & Lemma 4, coordinate symmetry for ALL $i \in [N]$ & Lemma 6, Prop. 1 ($\|\Delta_1 \circ \Gamma'\| \le 2r$, exact $\bar\eta$ cancellation, Young's orthogonal form sign, $T^2\Pi_{\mathrm{id}_{\{2,\dots,r\}}}$, Schur averaging, Lemma 2 hook-length bounds, AM–GM), Lemma 3 & Prop. 2 ($\|\Delta_1 \circ \Gamma''\| \le 2(2r-1) < 4r$, positive denominators $> N/2$, exact telescoping overlaps), Theorem 1 ($\sqrt{20}\,r < 5r$, threshold $N \ge \max(216, \lceil 8r^{3/2}\rceil)$, monotonicity in $M \ge N$), Corollary 1 (HLŠ constant), AST purity, and independent adversarial stress tests up to $r \in [2, 500]$ and $(6,3,2)$ in $\mathbb{Q}[\mathbb{S}_6]$.
- **3 minor editorial polishes applied post-audit:** `PROOF.md` L7 `§6` → `§4`; L31 HLŠ `Theorem 1` → `Theorem 2`; L105 removed premature `K` before §3.

## Gate 5 — Coordinator Final Re-Verification

- Re-ran BOTH `.venv/bin/python -B -W error -u targets/ambainis-0305179-mod-elem-dist/verify.py` and `.venv/bin/python -B -W error -u targets/ambainis-0305179-mod-elem-dist/notes/check-95-verify.py` (both exit `0`), AST purity (`0` violations on both), and directory hygiene (zero stray `.pdf`/`.tex`/`.pyc`/`__pycache__`).

## Scope & Honest Limitations

- Completely and unconditionally resolves Ambainis's Open Problem 1 for quantum query complexity ($Q_2(\operatorname{ModED}_{N, M}) = \Theta(N^{2/3})$ for every $M \ge N$, and $\mathrm{Adv}^\pm(\operatorname{ModED}_{N, M}^{(r)}) \ge \lfloor N^{2/3}\rfloor/(5r)$ for all $r \ge 2$ and $N \ge \max(216, \lceil 8 r^{3/2} \rceil)$).
- Leaves open the separate approximate polynomial degree remark (`main.tex` L646–655, since $\mathrm{Adv}^\pm$ does not imply $\widetilde{\deg}$).
- Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
