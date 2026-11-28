# Blind Adversarial Pro Audit — `targets/grune-2611.11375-lop-converse/`

- **Auditor:** `audit-1` (Pro `auto`, strict blind audit — read only `TARGET.md`, `PROOF.md`, `notes/check-check-1.md`, `notes/check-check-1.py`, and primary arXiv TeX/HTML cache `tools/.arxiv_cache/{abs/2611.11375.html,eprint/2611.11375/{main.tex,src/{conclusion.tex,framework.tex,regret-max.tex}}}`; never read author `verify.py` or other scratch notes).
- **Date:** 2026-11-28 UTC
- **Verdict (Pass 2 — Blind Delta Re-Audit):** **PASS** (`written proof, internally audited`) — All 3 Pass-1 defects cleanly resolved with zero regressions; exact zero-float verification passes (`ALL CHECKS PASSED.`, `EXIT: 0`, `621` lines, zero floats; `DIV_LINES` strictly `Path /` and `Fraction / Fraction`).

---

## Pass 2 — Blind Delta Re-Audit (PASS)

- **Date:** 2026-11-28 UTC
- **Strict blindness:** Read only `TARGET.md`, `PROOF.md`, `AUDIT.md`, `notes/check-check-1.md`, `notes/check-check-1.py`, and primary arXiv TeX/HTML cache (`tools/.arxiv_cache/{abs/2611.11375.html,eprint/2611.11375/}`); `verify.py` was **hashed only** and never read.

### Audited Artifact Fingerprints (Pass 2)

```text
3a9f0b2702a76fe544b694db1747bb6b  targets/grune-2611.11375-lop-converse/TARGET.md
fcd488c274c199c2dfe98693f1ff5664  targets/grune-2611.11375-lop-converse/PROOF.md
3f872ca0ab95773ea7e3ee35f3ce32eb  targets/grune-2611.11375-lop-converse/verify.py  # hashed only (unread)
43cf356058df27eb469a8025932eed25  targets/grune-2611.11375-lop-converse/notes/check-check-1.md
d32af8c436fe08340ac95ea2b8c7474d  targets/grune-2611.11375-lop-converse/notes/check-check-1.py
```

### Verification of All 3 Pass-1 Fixes & Regression Check

1. **Claim 4.1 step bound (`PROOF.md` L282):** $M_V$ now ignores bits $b_{q+1}, \dots, b_N$ completely (reads only $b_1, \dots, b_q$ and runs $V^A(I', \{u_i : 1 \le i \le q,\; b_i = 1\})$), bounding its total step count by a fixed polynomial $q_V(|I'|) \ge q$ completely independent of $N := q_V(|I'|) + 1 \ge q$ (including $q = 0$), and preserving exact SE set-equality $\{S \cap \U_{\mathrm{emb}} : S \in \sol_{\mathrm{Univ}}^A(g(I'))\} = \{f_{I'}(C) : C \in \sol'(I')\}$.
2. **Primary-source line range & L32 notation (`TARGET.md` L3, L7, L16; `PROOF.md` L7, L32; `notes/check-check-1.md` L3):** Updated `src/conclusion.tex L38-39` → **`L36-38`** / **`L36–38`** throughout (matching `conc_lines[35..37]` verbatim), bumped `TARGET.md` `updated_utc` (`2026-11-28T12:53:28Z`), and tightened `PROOF.md` L32 to $1 + |\U(I_0)|(\lfloor \log_2 \max(W, 1) \rfloor + 1)$ matching L357.
3. **Suite 4 indentation fix & Suite 0 guards (`notes/check-check-1.py` L52–60, L522):** `assert got == expected` is now properly indented inside the inner `for sense in ["min", "max"]:` loop (verifying all 18 `(case, sense)` pairs including all `min` cases and the `W = 0, t > 0` `max` edge case), and `Suite 0` directly guards `src/conclusion.tex` L36–38 plus the patched `TARGET.md`/`PROOF.md` clauses.
4. **Independent checker execution:** `.venv/bin/python -u targets/grune-2611.11375-lop-converse/notes/check-check-1.py` exited `0` (`ALL CHECKS PASSED.`, `621` lines, `AST_FLOATS: []`, `AST_FLOAT_CALLS: []`; `DIV_LINES` strictly `Path /` and `Fraction / Fraction`).

---

## Pass 1 History (Superseded by Pass 2 PASS)

- **Verdict (Pass 1):** **FAIL (3 concrete surgical defects)** — The core mathematical proofs of **Lemmas 1–5** and **Theorems 1, 2A, 2B, 3, and 4** (explicit irreducible $\mathbb{F}_{2^{B_L}}$ via LTE, Spoiler Cap Lemma, Deletion-to-Strict-Inequality Lemma, Hyperplane Sign-Pattern Count & Column-Hadamard Representative, $K$-wise Independent Tight-Capacity Lemma with $\le 4{,}608{,}000\, L^3$ projection cap, non-uniform $\NPS/\mathrm{poly}$ refutation, random-oracle and $\mathrm{TQBF}$-oracle refutations, Bit-Scaling Turing reduction for both $\min$/$\max$, and exact polyhedral/balanced-polymorphism thresholds) are **completely sound**, and the uniform unrelativized $\NPS$ boundary is honestly scoped in §7. However, 3 concrete defects (an impossible step-count construction in Claim 4.1 `PROOF.md` L282, off-by-2 primary-source line numbers `src/conclusion.tex L38-39` → `L36-38`, and a Suite 4 indentation bug in `notes/check-check-1.py` L513 that skips 17/18 assertions) must be fixed before PASS.

---

## 1. Audited Artifact Fingerprints (Pass 1)

```text
d583515ec47ff8b1f0dc68beb0238b28  targets/grune-2611.11375-lop-converse/TARGET.md
95c11b81be576244fa3214be3e92b11e  targets/grune-2611.11375-lop-converse/PROOF.md
4f0c9edbf66dcb3fb5279cc91e07d333  targets/grune-2611.11375-lop-converse/notes/check-check-1.md
bbe1e20d67a2d6f49938c2ff9bb218f8  targets/grune-2611.11375-lop-converse/notes/check-check-1.py
```

---

## 2. Primary-Source, Metadata, and Core Proof Verification

- **Primary source (`arXiv:2611.11375v1`, `cs.CC`, `cs.DM`, `math.CO`, `math.OC`, submitted `8 Nov 2026`):** Title (*Linear Objective Problems: A Complexity Framework for Bilevel Optimization*), authors (Christoph Grüne, James B. Orlin, Lasse Wulf), sole version `v1`, compiled section numbers (`Section 3.2.3`, `Section 7.2`, `Section 8`), and all environment labels (`def:NP-S`, `def:lop-opt`, `def:LOP`, `lem:lop-to-nps`, `def:tight`, `lem:tight-characterization`, `def:tight-se-reduction`, `lem:tse-optimal`, `lem:LOP-complete-derived-NPS`, `rem:converse-fails`, `thm:cook-levin-lop`, `def:dual-lop`, `lem:dual-lop`, `lem:tse-dual`, `thm:dual-lop-complete`) verified directly against `tools/.arxiv_cache/eprint/2611.11375/`.
- **Gate 1 checker execution:** `.venv/bin/python -u targets/grune-2611.11375-lop-converse/notes/check-check-1.py` exited `0` (`ALL CHECKS PASSED.`, `612` lines, `AST_FLOATS: []`, `AST_FLOAT_CALLS: []`; `DIV_LINES` strictly `Path /` and `Fraction / Fraction`), **subject to Defect 3 below**.
- **Core proof audit:** Independently verified every constant, combinatorial bound, and duality reduction in Lemmas 1–5 and Theorems 1, 2A, 2B, 3 (including the patched $\sigma = \max$ Step 3 $W = 0, t > 0$ case), and 4(a, b, c), as well as the honest open-gap boundary in §7.

---

## 3. Defects Requiring Resolution

### Defect 1 (Blocking — `PROOF.md` L282): Impossible $N$-step bound in Claim 4.1 ($\Pi_{\mathrm{Univ}}^A$ completeness)
- **Issue:** In `PROOF.md` L278, $S \in \sol_{\mathrm{Univ}}^A(\langle M, x, 1^N \rangle)$ requires $M^A(x, b(S))$ to accept within **at most $N$ computational steps**. However, Claim 4.1 (`L282`) defines $M_V$ on input $(I', b)$ ($b \in \{0, 1\}^N$) to *"verify $b_{q+1} = \dots = b_N = 0$ and run $V^A(I', \{u_i : b_i = 1\})$, taking at most $c_V p(|I'|)$ steps"* with $N := c_V p(|I'|) + 1$. This is **impossible**: merely moving the witness tape head to position $N$ to verify $b_{q+1} = \dots = b_N = 0$ already takes $\ge N$ steps, and running $V^A(I', C)$ adds further steps, so the total step count strictly exceeds $N$ (and constructing $\U'(I')$ plus simulating $V^A$ takes a polynomial $q_V(|I'|)$, not necessarily $c_V p(|I'|)$).
- **Required Fix (2 lines):** Have $M_V$ **ignore** bits $b_{q+1}, \dots, b_N$ completely! On input $(I', b)$, $M_V^A$ verifies $I' \in \I'$ (using $V^A$'s instance recognition), constructs $\U'(I') = \{u_1, \dots, u_q\}$, reads **only** the first $q$ witness bits $b_1, \dots, b_q$, and simulates $V^A(I', \{u_i : 1 \le i \le q,\; b_i = 1\})$. Its running time is bounded by a fixed polynomial $q_V(|I'|)$ depending only on $\Pi'$ (independent of $N$). Setting $N := q_V(|I'|) + 1 \ge q$ guarantees $M_V^A$ halts within $N$ steps, and because $\U_{\mathrm{emb}} = f_{I'}(\U'(I')) = \{\ell_1, \dots, \ell_q\}$ projects only onto the first $q$ coordinates (leaving $b_{q+1}, \dots, b_N$ free), the SE set-equality $\{S \cap \U_{\mathrm{emb}} : S \in \sol_{\mathrm{Univ}}^A(g(I'))\} = \{f_{I'}(C) : C \in \sol'(I')\}$ holds identically (including when $q = 0$).

### Defect 2 (Blocking — `TARGET.md` L3, L16; `PROOF.md` L7, L32; `notes/check-check-1.md` L3): Off-by-2 primary-source line range (`src/conclusion.tex L38–39` → `L36–38`) & minor L32 notation slip
- **Issue:** In `tools/.arxiv_cache/eprint/2611.11375/src/conclusion.tex`, the quoted open question occupies lines **36–38** (`L36`: *"A second question concerns the converse of `\Cref{lem:LOP-complete-derived-NPS}`:"*, `L37`: *"if a problem admits all non-negative integral weight functions..."*, `L38`: *"`\Cref{rem:converse-fails}` only rules this out for restricted weight classes."*), whereas `L39` is a *different* open question (*"Additionally, it would be desirable to have a characterization of the Type~B problems..."*).
- **Required Fix:**
  1. Update `src/conclusion.tex L38-39` / `L38–39` to **`src/conclusion.tex L36-38`** / **`L36–38`** in `TARGET.md` (L3, L16; also bump `updated_utc`), `PROOF.md` (L7), and `notes/check-check-1.md` (L3).
  2. Minor notation fix in `PROOF.md` L32: change `\lfloor \log_2 \max w \rfloor + 1` to `\lfloor \log_2 \max(W, 1) \rfloor + 1` (with $W = \max w$, or $0$ if $\U(I_0) = \emptyset$), matching Theorem 3 (`L357`) so $W = 0$ does not take $\log_2 0$.

### Defect 3 (Blocking — `notes/check-check-1.py` L513): Indentation bug skips 17 of 18 assertions in Suite 4
- **Issue:** In `targets/grune-2611.11375-lop-converse/notes/check-check-1.py` L502–513, `assert got == expected, (sense, n, w, t, got, expected)` is dedented outside both `for sol0, n, w, t in cases:` and `for sense in ["min", "max"]:`, so Suite 4 only checks `got == expected` for the final `(case, "max")` pair and never checks `got == expected` on any `min` case or the `W = 0, t > 0` `max` edge case.
- **Required Fix:** Indent line 513 by 8 spaces into the `for sense in ["min", "max"]:` loop, add a line-number guard in `Suite 0` verifying `src/conclusion.tex` lines 36–38 contain the verbatim quote and `TARGET.md`/`PROOF.md` cite `L36–38`/`L36-38`, and add a quick check of the Claim 4.1 witness-projection property (ignoring bits $q+1..N$) in `Suite 3`/`Suite 4`. Ready for a 1-turn Pass-2 blind delta re-audit immediately after sync.
