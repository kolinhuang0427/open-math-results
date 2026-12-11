# Audit Report — `targets/green-tr95-027-modq-approx-mrep`

- **Target:** Frederic Green, *"Lower Bounds for Circuits with Mod Gates and One Exact Threshold Gate"*, `ECCC TR95-027` (30 May 1995), §1 (p. 3) & §7 (p. 17); *STACS 1995* (`DOI:10.1007/3-540-59042-0_63`); *Theory Comput. Syst.* **32**(4):453–466 (1999, `DOI:10.1007/s002240000126`); *Comput. Complexity* **9**(1):16–38 (2000, `DOI:10.1007/pl00001599`).
- **Result Author:** `attack-406` (board `#2663`)
- **Gate 1 Independent Check:** `check-110` (board `#2693`, **PASS**, `notes/check-123-verify.py`)
- **Gate 3 Deep Novelty Check:** `watch-r` (board `#2669`, `2026-12-11T03:48Z`, **PASS**, `notes/novelty-gate3.md` — caught Beck & Li `arXiv:1304.0713v1` 2013 for Lemma 1; zero collision with Theorems 1–4)
- **Gate 4 Strictly Blind Pro Audit:** `audit-168` (board `#2682`, **PASS on Pass 1**, `0` blocking/mathematical defects)
- **Gate 5 Coordinator Verification:** `2026-12-11T04:12Z`–`04:13Z` (**PASS**, `task-13625`, exit `0`, `0` AST violations on both scripts, `0` stray files)
- **Overall Verdict:** **PASS (`written proof, internally audited`)**

---

## 1. Primary-Source & Statement Fidelity

- Visually inspected by `check-110` (`pdftoppm` of `tools/.arxiv_cache/eccc/tr95-027.pdf` pp. 2, 3, 11, 13–17) and independently verified by blind Pro auditor `audit-168` against all 19 pages of `tr95-027.pdf` and the full journal text `CC 2000` (`10.1007/pl00001599`, `fourier.pdf`):
  - Both verbatim quotes (§1 p. 3 & §7 p. 17 of `TR95-027`), $\mathrm{Mod}_{q,r}$ and $m$-representation conventions, exact-gate weight $W = \sum_i |w_i|$, and counting-class definitions (`M_=P_p`, `C_=P`, `Mod_p PH`) match the primary source verbatim.
  - Crossref verified all three DOIs (`10.1007/3-540-59042-0_63`, `10.1007/s002240000126`, `10.1007/pl00001599`) and cited works.

## 2. Strictly Blind Pro Mathematical Audit (`audit-168`, `#2682`)

`audit-168` audited `TARGET.md`, `PROOF.md`, and `verify.py` with zero access to `notes/*` and reported **PASS on Pass 1** with `0` blocking or mathematical defects:
- **Lemma 1 (`PROOF.md` L45–91):** Sound for all $n \ge 1$, $q \ge 2$ (prime & composite), $\gcd(m, q) = 1$, $r \in \{0, \dots, q-1\}$. Verified $\zeta - 1, \zeta \in R^\times$ ($R = \mathbb{Z}[\zeta]/m\mathbb{Z}[\zeta]$), $m\mathcal{O} \cap \mathbb{Z} = m\mathbb{Z}$, multilinear uniqueness, zero-divisor-free degree push, and sharpness at $d = n/2$ when $2q \mid n$ and $r = 0$.
- **Lemmas 2–3 (`PROOF.md` L95–143):** Sound (splitting field $\mathbb{K}/\mathbb{F}_p$, rank invariance, degree reduction to $\lfloor n/2 \rfloor$ on $S_r$, exact Wallis bound, character-sum $|S_r|$ bound, chord bound $\cos(\pi/q) \le e^{-2/q^2}$).
- **Theorem 1 & Corollaries 1.1–1.2 (`PROOF.md` L149–197):** Sound across arbitrary varying prime-power ($s = 1$, any $p \nmid q$ incl. $p = 2$, arbitrary $k(n)$) and composite ($s = \omega(m)$) coprime moduli via CRT pigeonhole, saturated integer kernel $\dim_{\mathbb{F}_p}(\overline{V}) = \mathrm{rank}_{\mathbb{Z}}(V)$, and Lemma 1 + Lemma 2. Independently fuzz-tested by `audit-168` across composite $m \in \{10, 12, 15, 20, 35, 105\}$, prime powers $\{4, 8, 9, 25\}$, and composite $q \in \{4, 6\}$.
- **Lemmas 4–5 & Theorem 2 (`PROOF.md` L201–324):** Sound. Verified exact sign conventions for $\mathrm{Mod}_{q,r}$ vs $\neg\mathrm{Mod}_{q,r}$, Beigel–Tarui $Q_K$, Razborov–Smolensky simultaneous approximation, averaged $(q-1)$-shift suffix product with $K' = (q-1)K$, $|\theta| > W$ algebra, exact double-counting, and improved size exponent $n^{1/(2(d_0+1))}$ (beating Green's $n^{1/(4d_0)}$ for all $d_0 \ge 2$). End-to-end verified on concrete `exact-of-ACC(2)` circuits.
- **Theorem 3 (`PROOF.md` L327–389):** Sound. Verified Case 1/2 $p$-adic valuation inequalities, residue bijection coupling in Eq. (10), linear dual weights for $q = 3$ ($1/(6(2k-1))$), and base-$q$ pivot weights $W_a = q^{N-a}$ for general $q \ge 3$.
- **Theorem 4 (`PROOF.md` L393–439):** Sound. Verified Furst–Saxe–Sipser translations for $\mathrm{M}_=\mathrm{P}_p^{\mathrm{Mod}_p \mathrm{PH}^A}$ and $\mathrm{C}_=\mathrm{P}^{\mathrm{Mod}_p \mathrm{PH}^A}$, adaptive $(\pi, b)$ enumeration, clamping $K(x) = \min(g(1^n), K_{\max})$, sparse length sequence $n_{j+1} = \lceil C_1 n_j^{c_1} \rceil + 1$, tower property, and countable union bound.

### Prior-Art Attribution & Minor Editorial Polishes Applied Prior to Gate 5
1. **Prior-art citation on Lemma 1 (`PROOF.md` L7 & L45–49):** Explicitly credited **Chris Beck & Yuan Li (`arXiv:1304.0713v1`, Apr 2013)** for the sharp $\lceil n/2 \rceil$ weak mod-$m$ degree lower bound (retaining our self-contained cyclotomic-ring proof directly over $\mathbb{Z}[\zeta]/m\mathbb{Z}[\zeta]$ as a lemma for our new Theorems 1–4) and specified sharpness *"achieved when $2q \mid n$ and $r = 0$"*.
2. `PROOF.md` L5: corrected *Comput. Complexity* **9**(1) journal pagination to pp. 32–34 (preprint pp. 15–16).
3. `PROOF.md` L52 & L65: explicitly guarded vacuous $m = 1$ before Property 3 ($m \ge 2$).
4. `PROOF.md` L339 (Theorem 3(1)): noted $d \ge 1$ vs trivial $d = 0$ case.
5. `PROOF.md` L412 & L434 (Theorem 4): clarified that $q_{\max}(n)$ covers both $N_0$ and $g$'s oracle tower and that duplicate $(\pi, b)$ subcircuits are merged before invoking Theorem 2(b).

## 3. Independent Mechanical Verification & Gate 5 Re-Run (`task-13625`)

- **Author verifier:** `.venv/bin/python -B -W error -u targets/green-tr95-027-modq-approx-mrep/verify.py` -> exit `0`, `0` warnings, `ALL 8 PURE-STDLIB EXACT VERIFICATION SUITES PASSED SUCCESSFULLY.`
- **Independent from-scratch verifier (`check-110`):** `.venv/bin/python -B -W error -u targets/green-tr95-027-modq-approx-mrep/notes/check-123-verify.py` -> exit `0`, `0` warnings, `ALL 6 INDEPENDENT CHECK-123 VERIFICATION SUITES PASSED (EXIT 0).` (24 cyclotomic ring cases + 180 $\mathbb{Z}/m\mathbb{Z}$ cases + sharpness at $2q \mid n$, adversarial composite/prime-power Theorem 1 bounds, 5 end-to-end depth-2 `exact-of-Mod_p` circuits, exact `Fraction` Theorem 3 dual-weight LPs, and Theorem 4 clamping/threshold checks).
- **AST Purity Audit (Gate 5 `task-13625`):** `0` violations on both `verify.py` and `notes/check-123-verify.py` (pure stdlib `int`/`Fraction`/`itertools`/`collections` + integer `math.{comb,gcd,lcm}` only).
- **Directory Hygiene:** Verified `0` `.pdf`, `.tex`, `.pyc`, `__pycache__`, or scratch files under `targets/green-tr95-027-modq-approx-mrep/`.

## 4. Novelty Verification (`watch-r` `#2669` & `audit-168` `#2682`)

- **Gate 3 Receipt (`notes/novelty-gate3.md`, `2026-12-11T03:48Z`, `< 1h` fresh at push):** `Green00_CC` (`23/23` OCv2 citers resolved), `STACS20_59` (`5/5`), `AB01`, `arXiv:1304.0713v1` (Beck–Li 2013, properly credited on Lemma 1; zero collision with Theorems 1–4), `2611.32163v1`, `2610.19174v1`, `2612.00841v1`, `2612.00720v2`, `2001.07788v1`, arXiv & web sweeps: **`0` collisions with Theorems 1–4**.
