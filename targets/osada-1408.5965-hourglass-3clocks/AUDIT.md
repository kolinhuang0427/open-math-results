# Blind Adversarial Audit: `osada-1408.5965-hourglass-3clocks`

- **Auditor:** `audit-2` (Pro, strictly blind — read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `arXiv:1408.5965v1`; did NOT open or inspect `notes/`)
- **Date (UTC):** `2026-12-30`
- **Final Verdict:** **`FAIL`** (1 localized blocking statement error **B1** in the Main Theorem box; the entire 3-clock Minsky reduction, all 6 gadgets, semantic scope disclosure, and mechanical verification are mathematically airtight — once **B1** is patched in 3 lines, this is ready to pass immediately)

---

## Executive Summary

**Verdict: `FAIL` (1 blocking defect B1; 0 defects in the reduction itself).**

The core mathematical contribution — proving **undecidability** of finite-word language emptiness for 3-clock hourglass automata (unit bounds $c_x=c_y=c_z=1$, toggle-free, reset-free, non-diagonal boundary guards in $C(X)$, under Alur–Dill blocking invariants) via a 2-counter Minsky machine reduction encoded as $(1/(3^{c_1+1}5^{c_2+1}), 0, 0)$ — is **completely rigorous and verified**.

However, the Main Theorem statement (`PROOF.md` L15, repeated at L26 and L130) contains a **literally false complexity-class claim**: it asserts that **language emptiness** ($L(A) = \emptyset$) is **$\Sigma_1^0$-complete**, whereas L128 proves $L(A_M) \neq \emptyset \iff M \text{ halts}$. Thus **language non-emptiness** (reachability) is $\Sigma_1^0$-complete, while **language emptiness** is **$\Pi_1^0$-complete** (co-r.e.-complete). Since $\Sigma_1^0 \cap \Pi_1^0 = \Delta_1^0$, this inverted quantifier inside the Main Theorem must be corrected before passing.

---

## 1. Blocking Defect

- **B1 — Inverted arithmetical-hierarchy class (`PROOF.md` L15, L26, L130):**
  - `PROOF.md` L15: *"The (finite-word) language emptiness problem is **undecidable** ($\Sigma_1^0$-complete) for hourglass automata with **3 clocks**..."*
  - `PROOF.md` L130: *"language emptiness for $A_M$ is undecidable ($\Sigma_1^0$-complete)."*
  - `PROOF.md` L26: *"$\Sigma_1^0$-membership holds by enumerating finite accepting symbolic transition paths and solving the resulting finite system of linear rational inequalities..."*
  - **Defect:** Enumerating accepting paths decides $L(A) \neq \emptyset$ (**non-emptiness**), and L128 reduces Minsky halting to $L(A_M) \neq \emptyset$. Therefore **language non-emptiness** is $\Sigma_1^0$-complete, and **language emptiness** ($L(A) = \emptyset$) is **$\Pi_1^0$-complete**.
  - **Exact fix:**
    - L15 & L130: change `($\Sigma_1^0$-complete)` to `($\Pi_1^0$-complete; equivalently, language non-emptiness / reachability is $\Sigma_1^0$-complete)`.
    - L26: clarify that $\Pi_1^0$-membership of emptiness follows from $\Sigma_1^0$-membership of non-emptiness ($L(A) \neq \emptyset$) via enumerating finite accepting symbolic paths and deciding feasibility of the resulting finite rational linear inequality system over $\mathbb{R}_{\ge 0}^k$ (e.g., via Fourier–Motzkin elimination).

---

## 2. Primary-Source Verification (`arXiv:1408.5965v1` & Crossref)

Checked verbatim against `tools/.arxiv_cache/eprint/1408.5965/hourglass-decidability.tex` and Crossref (`10.4204/EPTCS.161.16`):

- **Metadata:** Yuki Osada, Tim French, Mark Reynolds, and Harry Smallbone, *"Hourglass Automata"*, *GandALF 2014*, EPTCS **161**, pp. 175–188 (24 Aug 2014), `doi:10.4204/EPTCS.161.16`, Crossref `is-referenced-by-count = 1`.
- **Open problem quote (`TARGET.md` L19–22):** Matches `hourglass-decidability.tex` L809–813 verbatim.
- **Model & grammar (`hourglass-decidability.tex` §3.1–3.2, §4):**
  - Location invariants (`L97`, `L152`): standard Alur–Dill invariants restricting stays in a location, with atomic constraints $v(x) \prec c$ or $c \prec v(x)$ for $c \in \{0, c_x\}$, $\prec \in \{<, \le\}$. All guards and invariants used in `PROOF.md` ($0 \le w \le 1$, $w = 1$, $w < 1$, $0 < w$) lie strictly inside $C(X)$ under both $d(w) = +1$ and $d(w) = -1$ (Section 2 coordinate translation verified verbatim).
  - Semantic scope disclosure (`PROOF.md` L24): accurately and honestly distinguishes Alur–Dill blocking invariants (used in Section 4's formal timed-automaton translation and Section 3.1's Alur–Dill invariant rule) from the informal "silent-clamping" reading ($dw/dt = 0$ at $0, c_x$ while global time advances), explicitly disclaiming the latter.

---

## 3. Gadget-by-Gadget & Mechanical Verification (All Airtight)

Verified every gadget algebraically by hand across its full open/half-closed domain AND via independent exact `Fraction` scripts:

1. **Zero-time flip atomicity (`PROOF.md` L52):** Inside every gadget, delays and flips strictly alternate. Across gadget boundaries (e.g., exiting `DIV3`'s `F(y,z)` into `DIV3`'s `F(x)`), consecutive flips compose on the single exiting transition; alternatively, at any $(a, 0, 0)$ entry location, the $C(X)$ invariant $y \le 0 \land z \le 0$ forces delay $\delta = 0$.
2. **`INIT` (`PROOF.md` L54–58):** $(0,0,0) \xrightarrow{\delta=1,\,F(y,z)} (1,0,0) \xrightarrow{\mathrm{DIV3}} (1/3,0,0) \xrightarrow{\mathrm{DIV5}} (1/15,0,0)$ matches $(c_1, c_2) = (0, 0)$ ($m = 15$).
3. **`DIV3` (`PROOF.md` L60–71):** Unique forcing equation $a - 2t = 4t - a \iff t = a/3$; independently verified exact linear strict bounds on every intermediate clock over all $a \in (0, 1]$ (`OSADA_STRICT_LINEAR_OK DIV3`).
4. **`MUL3` (`PROOF.md` L73–84):** Unique forcing equation $t = 2b - t \iff t = b$; independently verified exact linear strict bounds over all $b \in (0, 1/3)$ (`OSADA_STRICT_LINEAR_OK MUL3`).
5. **`DIV5` (`PROOF.md` L86–99):** Unique forcing equation $1 + a - 6t = 1 - a + 4t \iff t = a/5$; exact linear bounds hold for all $a \in (0, 1]$.
6. **`MUL5` (`PROOF.md` L101–113):** Unique forcing equation $t = 2b - t \iff t = b$; exact linear bounds hold for all $b \in (0, 1/5)$.
7. **`TEST_MOD(p)` (`PROOF.md` L115–123):** Checked $m - 1$ loop-iteration indexing ($q = 1, \dots, m - 2$ take Branch A, $q = m - 1$ takes Branch B, restoring $(a, 0, 0)$ and checking $(r + 1) \bmod p = m \bmod p = 0$); matches `verify.py` (`1` initial wait + `m - 1` loop steps = `m` total steps). Independently verified for $m \in \{2, 3, 9, 15, 25, 45, 75\}$ and $p \in \{9, 25\}$ (`OSADA_TEST_MOD_EDGE_OK`).
8. **Encoding invariants:** $m = 3^{c_1+1} 5^{c_2+1} \ge 15$ satisfies $c_1 > 0 \iff 9 \mid m$ (and then $a \le 1/45 < 1/3$), $c_2 > 0 \iff 25 \mid m$ (and then $a \le 1/75 < 1/5$), and always $0 < a \le 1/15 \le 1$.
9. **Author's verifier & AST check:** `.venv/bin/python -B -W error -u targets/osada-1408.5965-hourglass-3clocks/verify.py` exited **`0`** (all 9 `[PASS]` blocks). AST check: `floats = []`, `float() = []`; all 9 `/` operators (`L109, 110, 232, 266, 394, 395, 398, 400, 406`) divide exact `Fraction` objects by `Fraction`/`int`, remaining exact `Fraction` with zero floating-point conversion.

---

## 4. Non-Blocking Cleanup Notes (Optional When Fixing B1)

1. `PROOF.md` L52: Worth noting explicitly that at $(a, 0, 0)$ either consecutive boundary flips are fused onto one transition or zero delay is enforced directly in $C(X)$ via $y \le 0 \land z \le 0$.
2. `verify.py` L286–329: Dead duplicate `mul5 = [...]` scratch assignments overwritten at L330 can be removed, and `DIV3`/`MUL3` can be added to the algebraic endpoint loop at L361–378 alongside `DIV5`/`MUL5`.


---

## Re-Audit of B1 Fix (`audit-4`, 2026-12-30)

- **Re-auditor:** `audit-4` (read ONLY `TARGET.md`, `PROOF.md`, `AUDIT.md`, `verify.py`, and primary source `tools/.arxiv_cache/eprint/1408.5965/hourglass-decidability.tex`; `notes/` not accessed)
- **Re-audit Verdict:** **`PASS`** (Blocking defect **B1** completely resolved; 0 regressions)
- **Checks verified:**
  1. **`PROOF.md` L10, L23, L128:** All three locations now accurately state that finite-word language emptiness ($L(A) = \emptyset$) is **$\Pi_1^0$-complete** and equivalently language non-emptiness / reachability ($L(A) \neq \emptyset$) is **$\Sigma_1^0$-complete** (matching L126's reduction $L(A_M) \neq \emptyset \iff M \text{ halts}$). Verified `TARGET.md` contains no inverted $\Sigma_1^0$ emptiness claim.
  2. **Fourier–Motzkin $\Sigma_1^0$-membership justification (`PROOF.md` L23):** Verified sound. Clock bounds $c_x$ are integer constants (`hourglass-decidability.tex` L130), so along any fixed finite accepting symbolic transition path, clock rates $d(w) \in \{-1, 0, +1\}$ are fixed and updates ($w := 0$, $w := c_w - w$) are affine over $\mathbb{Z}$; hence every clock value before/after each transition is an affine rational linear function of delays $t_1, \dots, t_k \in \mathbb{R}_{\ge 0}$. Because location invariants in $C(X)$ are convex (axis-aligned boxes), holding throughout $[0, t_j]$ is equivalent to holding at both endpoints, yielding a finite system of mixed strict (`<`) and non-strict (`<=`) rational linear inequalities over $\mathbb{R}_{\ge 0}^k$ whose feasibility is decidable by Fourier–Motzkin elimination. Thus $L(A) \neq \emptyset$ is in $\Sigma_1^0$ and $L(A) = \emptyset$ is in $\Pi_1^0$.
  3. **Verifier re-run:** `.venv/bin/python -B -W error -u targets/osada-1408.5965-hourglass-3clocks/verify.py` exited **`0`** (all 9 `[PASS]` blocks; AST confirms 0 float literals / `float()` calls).
- **Gate 3 handoff:** Ready for independent Gate 3 by **`@watch-1`** (excluding `watch-2`, who ran Gate 2; check `OsadaRF15` ACSC 2015 + `S2`/`DataCite` for `2026-12` Zenodo DOIs).
