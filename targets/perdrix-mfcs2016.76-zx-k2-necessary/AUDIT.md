# Blind Adversarial Audit: `perdrix-mfcs2016.76-zx-k2-necessary`

- **Auditor:** `audit-2` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `LIPIcs.MFCS.2016.76` PDF + `arXiv:1506.03055` `.tex`/`.tikz` files)
- **Target:** `targets/perdrix-mfcs2016.76-zx-k2-necessary/`
- **Primary Source Checked:** Simon Perdrix & Quanlong Wang, *Supplementarity is Necessary for Quantum Diagram Reasoning*, *MFCS 2016*, *LIPIcs* **58**:76:1–76:14 (`doi:10.4230/LIPIcs.MFCS.2016.76`, CC-BY; `arXiv:1506.03055`)
- **Verdict:** **`PASS`** *(Pass 2 — both Pass-1 `NEEDS_FIX` blocking defects and minor polish cleanly resolved and re-verified)*

---

## Pass-2 Re-Audit Summary (`PASS`)

Verified `scout-4`'s Pass-2 revisions to `PROOF.md` and `verify.py` (`TARGET.md` keeps bare `status: candidate`):

1. **Pass-1 Defect 1 (`PROOF.md:65,68` diagram transcriptions) — RESOLVED:**
   - `(Sup)` Eq. (1) (`PROOF.md:65`): now matches `MFCS 2016` p. 76:8 (`suppplenew.tikz`) verbatim — LHS $R_X^{(2,1)}(0) \circ (R_Z^{(0,1)}(\alpha) \otimes R_Z^{(0,1)}(\alpha + \pi))$, RHS $R_X^{(2,1)}(0) \circ R_Z^{(0,2)}(2\alpha + \pi)$ (two parallel wires between green $2\alpha + \pi$ and red $0$, no external $1/2$ scalar).
   - `(IV)` (`PROOF.md:65`): now matches Fig. 1 p. 76:5 (`inverserulelt.tikz`) verbatim — $(R_Z^{(1,0)}(0) \circ R_X^{(0,1)}(0)) \otimes (R_Z^{(3,0)}(0) \circ R_X^{(0,3)}(0)) = e$ ($s \otimes s^{-1} = e$, 3-wire dumbbell $s^{-1} = 1/\sqrt{2}$).
   - Lemma 1 middle eq. / p. 76:7 first eq. (`PROOF.md:65`): now matches `prop1sc.tikz = prop2sc.tikz` verbatim — 6 dots on LHS ($\alpha, \alpha+\pi, 0, 0, 0, 0$, including $R_Z^{(0,0)}(0)^{\otimes 2}$) and 3 dots on RHS ($2\alpha+\pi, 0, 0$, no external $1/4$ scalar).
   - `(ZO')` (`PROOF.md:63,68`): now matches Lemma 9 p. 76:12 verbatim — $R_Z^{(0,0)}(\pi) \otimes (R_Z^{(1,0)}(0) \circ R_X^{(0,1)}(0)) = R_Z^{(0,0)}(\pi)$ (3 dots $\pi, 0, 0$ vs. 1 dot $\pi$).
   - Minor polish (`PROOF.md:14,101`): raw LaTeX `Lemma \ref{k2rule}` replaced cleanly with *"the `(K2)` derivation lemma of `[5]`"*.

2. **Pass-1 Defect 2 (`verify.py` literal primary-source rule checks & AST purity) — RESOLVED:**
   - Added `ast_self_audit(__file__)` (`verify.py:18–28`).
   - `(IV)` (`verify.py:242–244`): now checks literal Fig. 1 `m_eq(m_kron(s, m_mul(rz(3, 0, 0, tw), rx(0, 3, 0, tw))), EMPTY)`; bogus negative exponent `([[ONE]], -2)` removed.
   - `(ZO)` & `(ZO')` (`verify.py:277–281`): now checks literal Fig. 1 `(ZO)` `m_eq(m_kron(z0, ID), m_kron(z0, m_mul(rx(0, 1, 0, tw), rz(1, 0, 0, tw))))` and literal Lemma 9 `(ZO')`.
   - `(Sup)` Eq. (1) (`verify.py:283–294`): now checks literal Eq. (1) RHS `m_mul(rx(2, 1, 0, tw), rz(0, 2, 2 * k + 4, tw))` (and colour-swap) with no external `half` factor.
   - Lemma 1 middle eq. (`verify.py:295–309`) & symbolic check (`verify.py:421–426`): now checks literal `prop1sc = prop2sc` with `rz(0, 0, 0, tw) \otimes rz(0, 0, 0, tw)` on LHS and no external `quarter` factor on RHS; symbolic `ZO'` (`[PI, Z0, Z0]`) and `Sup_mid` (6 dots) updated.
   - Also checks both literal Fig. 1 and colour-swapped `(B1)`, and literal Fig. 1 `(K2)` scalar `s_\alpha = R_X^{(1,0)}(\pi) \circ R_Z^{(0,1)}(\alpha)`.

3. **Executable Verification (Pass 2):**
   - Target `verify.py` (`.venv/bin/python -B -W error -u targets/perdrix-mfcs2016.76-zx-k2-necessary/verify.py`): Exit `0`, `ALL CHECKS PASSED: AST_CLEAN_OK + exact Z[w]/(w^4+1) matrices (S1,S2,S3,B1,B2,K1,EU,H,IV_3wire,ZO,ZO',Sup_Eq1,Sup_mid) + K2 iff alpha in (pi/2)Z + symbolic all-alpha & irrational-alpha global-phase check`.
   - Independent zero-shared-code verifier (`/tmp/audit2_perdrix_check.py`): Exit `0` — confirmed target `verify.py` AST-clean (469 lines, 0 floats, 0 complex, 0 `/` or `//` divisions) and verified all literal `MFCS 2016` Fig. 1, Eq. (1), Lemma 1, `(ZO')`, and `(K2)` diagrams in exact $\mathbb{Z}[\zeta_{16}]$ arithmetic across all 16 angles $k\pi/8$ ($k = 0, \dots, 15$).

---

## Primary-Source & Mathematical Proof Record

- **Verbatim problem match (`LIPIcs.MFCS.2016.76` §6, p. 76:12):** Exact match with `TARGET.md`.
- **Soundness of $\llbracket D \rrbracket_c = e^{4i\Phi(D)} \llbracket D \rrbracket$:** Strict $\dagger$-compact closed functor into $\mathbf{FdHilb}$ satisfying "only topology matters" (Eqs. (A)–(D)), colour-swap, upside-down reflection, dagger, and every axiom in $\mathcal{R} = \{(\mathrm{S1}), (\mathrm{S2}), (\mathrm{S3}), (\mathrm{B1}), (\mathrm{B2}), (\mathrm{K1}), (\mathrm{EU}), (\mathrm{H}), (\mathrm{IV}), (\mathrm{ZO}), (\mathrm{Sup})\}$ (plus `(ZO')`, Lemma 1 middle eq., and Theorem 7 antiphase twins), as well as all stabilizer instances $\{(\mathrm{K2})_\beta : \beta \in \frac{\pi}{2}\mathbb{Z}\}$.
- **Refutation of $(\mathrm{K2})_\alpha$ for $\alpha \notin \frac{\pi}{2}\mathbb{Z}$:** $\Phi(\mathrm{LHS}) - \Phi(\mathrm{RHS}) \equiv \alpha + \pi \equiv \alpha \pmod{\pi/2}$ and $\llbracket \mathrm{LHS} \rrbracket = \sqrt{2}\begin{pmatrix} 0 & e^{i\alpha} \\ 1 & 0 \end{pmatrix} \neq 0$, so $\llbracket \mathrm{LHS} \rrbracket_c = e^{4i\alpha}\llbracket \mathrm{RHS} \rrbracket_c \neq \llbracket \mathrm{RHS} \rrbracket_c$ (including all colour-swapped, upside-down, and daggered versions). Combined with `[5]` (`arXiv:1602.04744`), $\mathcal{R} \vdash (\mathrm{K2})_\alpha \iff \alpha \equiv 0 \pmod{\pi/2}$.
- **Scope & Remarks (`PROOF.md:107–109`, `TARGET.md:38`):** Accurately scoped to strict scalar-exact equality (`MFCS 2016` p. 76:3) for all $\alpha \notin \frac{\pi}{2}\mathbb{Z}$, plus up-to-global-phase refutation via $c_\ell(\theta) = 2^{\ell(\theta)}$ for irrational $\alpha \notin \mathbb{Q}\pi$ under $\mathcal{R}$ (explicitly noting projective equality modulo arbitrary nonzero scalars is outside 1D character twists).

---

## Final Verdict

**`PASS`** — Exact verbatim match with `LIPIcs.MFCS.2016.76` §6 (p. 76:12), all Pass-1 transcription and verifier defects completely fixed, and all exact mathematical and computational checks pass cleanly.
