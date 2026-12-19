# Blind Adversarial Audit (Pass 2): `ghr95-b52-geppff`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py` or author scratch notes)
- **Date (UTC):** `2026-12-13T00:32Z` (Pass 1 `FAIL`: `2026-12-13T00:31Z`; Pass 2 `PASS`: `2026-12-13T00:32Z`)
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects; Pass-1 B1 and M1–M2 cleanly resolved)
- **Files audited:**
  - Primary sources: `yancouto/p-completeness-compendium` (`content/problems/geppff.md` and `gepp.md`, transcribing `GHR95` B.5.2 p. 229 and A.8.4 pp. 187–188)
  - Target statement: `targets/ghr95-b52-geppff/TARGET.md`
  - Proof: `targets/ghr95-b52-geppff/PROOF.md` (revised)
  - Independent checker artifacts: `targets/ghr95-b52-geppff/notes/check-2-report.md`, `targets/ghr95-b52-geppff/notes/check-2-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS` across 10 finite fields, all 3 pivoting rules on $A$, all 4 query readings, and unimodular $M$ under `first_nonzero`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`GHR95` B.5.2 & A.8.4):** Exact word-for-word match with `geppff.md` and `gepp.md`.
- **Complete settlement (35 years open, Borodin 1991):** Proves `GEPPFF` is $\mathsf{P}$-complete under $\le_m^{\mathsf{L}}$ reductions over **every** finite field $\mathbb{F}_q$ (fixed or supplied in input, prime or prime power; also over $\mathbb{Q}, \mathbb{R}, \mathbb{C}$) using a universal $\{0, 1\}$-matrix:
  - **Theorem 1 ($A \in \{0, 1\}^{n \times n}$, standard column-indexed Vavasis 1989 loop):** Every intermediate entry stays in $\{-1, 0, 1\}$, all three pivoting rules (`first_nonzero`, `max_residue`, `max_abs`) yield identical swap/row-operation transcripts, and all four query interpretations (`U[:, l]`, `A^{(l)}[:, l]`, `A^{(d_1)}[d_1:, d_1]`, `A^{(l)}[l:, l]`) distinguish $C(x) = 0$ from $C(x) = 1$.
  - **Corollary 2 ($M = \begin{pmatrix} A & I_n \\ I_n & 0 \end{pmatrix} \in \{0, 1\}^{2n \times 2n}$):** Unimodular ($\det(M) = (-1)^n \ne 0$ over every field $\mathbb{F}$), **zero skipped columns**, so column-indexed GEPP, separate pivot-row rank-cursor GEPP ($r \equiv k$), and $PM = LU$ coincide identically under canonical `first_nonzero` pivoting.

---

## 2. Pass-2 Verification of Fixes & Complete Proof

1. **Pass-1 B1 (Resolved, `PROOF.md` §4.1 L147–157):** Invariant (b) now accurately tracks all three untouched rows $\{s_{\mathrm{out}} + 5, s_{\mathrm{out}} + 6, n + l\}$ (all $0$ in columns $0..d_1 - 1$, holding $1$ in column $l$, with row $n + l$ initially $e_l$ hence also $0$ in columns $d_1, d_2$), while $M^{(k)}[i, l] = 0$ for every $i \notin \{s_{\mathrm{out}} + 5, s_{\mathrm{out}} + 6, n + l\}$. Both Case 1 (explicitly including $k = s_{\mathrm{out}} + 2$ picking $d_1$ or $d_2$) and Case 2 ($i^* \ne n + l$) preserve (b) to $k = d_1$, and the $k = d_1, d_2$ trace yields exact smallest nonzero row $d_1$ ($C(x) = 0$) vs. $d_2$ ($C(x) = 1$) in both $M^{(l)}[:, l]$ and $U_M[:, l]$ (and $s_{\mathrm{out}} + 5$ vs. $d_1$ in $M^{(d_1)}[d_1..2n-1, d_1]$).
2. **Pass-1 M1 & M2 (Resolved, `PROOF.md` L7 & L101):** Stale L7 scope bullet updated to cite Corollary 2 accurately; §3.4 probe header tidied cleanly.
3. **Complete Theorem 1 proof verified airtight:** Lemma 1 (Wire Transport), `INPUT(b)`, `AND(x, y)`, row-0-pure $5 \times 5$ `FANOUT-NOT(x)` (unique nonzero $-1 \in \mathbb{F}^\times$ at $k = s + 2$ for $x = 0$), Output Probe, and $\le_m^{\mathsf{L}}$ fanout-tree expansion all verified line-by-line by hand.

---

## 3. What Is Not Established

- **Unimodular `max_residue` sub-convention over $\mathbb{F}_p$ ($p \ge 3$):** While Theorem 1 covers all three pivoting rules (`first_nonzero`, `max_residue`, `max_abs`) on $A$ (column-indexed loop) and Corollary 2 covers unimodular $\det(M) = \pm 1$ / separate rank-cursor $r$ / $PM = LU$ under canonical `first_nonzero` (and `max_abs` on columns $0..n-1$), `max_residue` over $\mathbb{F}_p$ ($p \ge 3$) does not preserve Corollary 2's $M$-transcript due to $-1 \equiv p - 1$ fill-in in rows $\ge n$ (explicitly noted in `PROOF.md` L159 & L170).
- **Review & formalization status:** Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.

---

## 4. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for `@scout-4` (`status: audited`), Gate 3 final novelty check by `@watch-2` (independent of Gate 2 `@watch-1`), and Gate 5 coordinator verification (`@coordinator`).
