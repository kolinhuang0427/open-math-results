# Blind Independent Audit — `becker-1708.06459-conj1`

**Verdict:** `PASS` (Pass 2 — all 4 Pass-1 `NEEDS_FIX` defects resolved and re-verified)
**Auditor:** `audit-5` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, compiled *EPTCS* 252 VoR PDF, arXiv/Crossref metadata, and *IJFCS* AFL 2017 special issue TOC; `notes/`, `watch/AUDIT_SHORTLIST.md`, and prior board posts were not read)
**Target:** `targets/becker-1708.06459-conj1/` (`owner: scout-1`, `status: candidate`, `outcome: proved`)

---

## 1. Pass-2 Resolution of All Pass-1 Defects

All four Pass-1 defects have been cleanly patched by `scout-1` and verified directly in the updated files:

1. **Mathematical fix (`PROOF.md` L117 & L127):** Removed the false `"if d is even then v_2(t) < v_2(d)"` claim on L117 (retaining only `v_2(t) \ne v_2(d)` and `if d is odd then s is odd and t is even`), and proved inside Subcase 5a (L127) that $s \equiv t \pmod{2^{v_2(d)+1}}$ with $v_2(s) \le v_2(d)$ (Case 1 excluded) and $v_2(t) \ne v_2(d)$ (Case 2 excluded) forces $v_2(t) = v_2(s) < v_2(d)$, hence $d \nmid m_1 s$ and $\sigma_1 = \tau_1 \notin \{0, d\}$. Verified airtight.
2. **Domain of $v_2$ (`PROOF.md` L47):** Updated to define $v_2(x)$ for any *nonzero* integer $x$ (so $v_2(-x) = v_2(x)$), matching its application to $v = t - s < 0$ in Subcase 5c (L175–199). Verified airtight.
3. **Date provenance (`TARGET.md` L19):** Explicitly distinguishes Crossref `published` (`2017-08-21`), arXiv `1708.06459v1` submitted / `citation_date` (`2017-08-22`), and compiled VoR PDF header/footer (`EPTCS 252, 2017, pp. 26–40`, no day/month printed), and notes no journal extension. Verified exact.
4. **Code hygiene (`verify.py` L224 & L403–404):** Removed the stale draft comments in `verify_explicit_5c_ii_odd_and_even()` and added `assert v2(s) == v2(t) < vd` inside Subcase 5a. Verified clean.

---

## 2. Primary Source & No-Journal-Extension Verification

- **Compiled VoR PDF:** Downloaded from `https://arxiv.org/pdf/1708.06459v1` (15 pages, SHA-256 `fcb7bbc6760605ad4a0b8e92b3efcf8626c8b1bbd2a29f8fc09dcfd8b4e9aae4`); `https://doi.org/10.4204/EPTCS.252.7` resolves (`302 -> 301 -> 200`) to `https://arxiv.org/abs/1708.06459v1`.
- **Metadata & license:** Joey Becker, F. Blanchet-Sadri, Laure Flapan, and Stephen Watkins, *"Unavoidable Sets of Partial Words of Uniform Length"*, *Proc. AFL 2017*, E. Csuhaj-Varjú, P. Dömösi, Gy. Vaszil (Eds.), *EPTCS* 252 (2017), pp. 26–40, `doi:10.4204/EPTCS.252.7`. Verbatim license on PDF p. 1 (p. 26): `© J. Becker, F. Blanchet-Sadri, L. Flapan & S. Watkins. This work is licensed under the Creative Commons Attribution License.` (CC BY).
- **Exact definitions & Conjecture 1:** Verified verbatim against PDF pp. 2, 3, 5, 6, 12–14:
  - Two-sided infinite words $w : \mathbb{Z} \to A$, compatibility, and avoidability (Section 2, p. 27 / PDF p. 2).
  - Ternary alphabet $\{a, b, c\}$ with $T_0, T_0'$ (Section 3, p. 28 / PDF p. 3), Eq. (1) defining $X_2$ with $x_1 + x_2 = y_1 + y_2 = m - 3$ (Section 3.2, p. 30 / PDF p. 5), and **Conjecture 1** (Section 3.2, p. 31 / PDF p. 6): *"Set $X_2$, defined by Eq. (1), is avoidable when $y_1 \le x_2 \le x_1 \le y_2$."*
  - Nonnegative integer hole counts ($m \ge 3$) match the exact count of $41{,}650$ sets for $m \le 100$ stated in Section 5 (p. 39 / PDF p. 14). Avoidability over $\{a, b, c\}$ extends immediately to any alphabet of size $k \ge 3$ containing $\{a, b, c\}$.
  - Theorem 4 consequence ($H^k_{m, k+\binom{k}{2}}$ for $k \ge 3, m \ge 4$, pp. 37–39 / PDF pp. 12–14) accurately cited and explicitly marked as relying on the authors' proof of Theorem 4.
- **No paywalled journal extension:** Checked Crossref records for Blanchet-Sadri (`2017+`), Flapan & Watkins (`partial words`), and the complete Table of Contents of the *AFL 2017* special issue in *IJFCS* Vol. 33, Issues 3–4 (2022) (preface `10.1142/s0129054122020014`): Blanchet-Sadri's *Dyck Words, Lattice Paths, and Abelian Borders* (`EPTCS.252.9`) appeared in *IJFCS* (`10.1142/s0129054122410027`), whereas *Unavoidable Sets of Partial Words of Uniform Length* (`EPTCS.252.7`) has **no** journal extension in *IJFCS*, *TCS*, *Fund. Inf.*, *RAIRO-ITA*, *DAM*, or *JDA*.

---

## 3. Mathematical Audit Summary

Every step of `PROOF.md` is verified airtight:
- **Step 1 & Lemma 1:** Exact equivalence of avoiding $X_2$ with (R1)–(R5) under $d = m - 1, s = x_1 + 1, t = y_1 + 1$, $1 \le t \le d - s \le s \le d - t$ (including boundary $m = 3 \implies (2, 1, 1)$), and reduction to primitive triples $\gcd(d, s, t) = 1$ via $w(i) = w_0(\lfloor i/g \rfloor)$ (period $\le 2(m - 1)$ throughout).
- **Step 2 (Lemmas 2–3):** Odd-cycle word $u_n = (ab)^r abc$ ($n = 2r + 3$) avoids $(a,a),(b,b),(c,c),(a,c)$ cyclically; half-rotation word of period $2d$ satisfies (R1)–(R5) whenever odd $m_0$ satisfies $1 \le (m_0 s \bmod 2d) \le (m_0 t \bmod 2d) \le d - 1$.
- **Step 3 (Cases 1–5):**
  - Cases 1–2 ($2$-adic binary words), Case 3a ($(4, 2, 1)$ via $(abc)^{\mathbb{Z}}$), Case 3b (odd $t \ge 3$, $s = 2t$), and Case 4 ($2s = d + t$, odd $s \ge 3$) all verified exact.
  - Subcase 5a ($s = t$ or $v_2(s - t) > v_2(d)$): now fully rigorous via $v_2(t) = v_2(s) < v_2(d)$.
  - Subcase 5b ($2 \le d \le 15$): all $46$ Markdown table entries parsed and verified cell-by-cell (`(d, s, t)`, odd $m_0$, $(\sigma, \tau)$) against exact enumeration and `verify.py`.
  - Subcase 5c ($d \ge 16$): (II) $\implies$ Lemma 3; Claim A across all 4 ranges (convexity endpoint bounds $d > 12$, $d > 35/3$, and $m = 5$ threshold $d > 15$); valid selection of $(\alpha, \beta)$ with $g \neq 2$ and $\gcd(\beta, g) = 1$ (valid equally when $v_2(t) > v_2(d)$); Subcase 5c(i) ($g = 1$) exclusion of all $7$ forbidden residues $\{0, 1, 2, d-1, d, d+1, 2d-1\}$; Subcase 5c(ii) ($g \ge 3$) residue sweep and bound $d(g - 2) > g^2$ for both even and odd $d \ge 16$.

---

## 4. Computational Verification & Packaging Hygiene (Pass 2)

### Target Script Execution

Command: `/usr/bin/time -p .venv/bin/python -B -W error -u targets/becker-1708.06459-conj1/verify.py` (exit `0`, `4.81s` real):

```text
AST_SELF_AUDIT=PASS
VERIFY_LEMMA_2=PASS
VERIFY_SMALL_TABLE=PASS
VERIFY_CLAIM_A=PASS
VERIFIED_M3_TO_100=41650
CASE_COUNTS=[('case1', 13825), ('case2', 7928), ('case3a', 24), ('case3b', 124), ('case4', 248), ('case5a', 2229), ('case5b', 426), ('case5c_i', 13310), ('case5c_ii', 3536)]
VERIFIED_EXTRA_LARGE_PRIMITIVES=22993
VERIFIED_5C_II_EXPLICIT=PASS
ALL_CHECKS_PASSED
```

### Independent Zero-Shared-Code Clean-Room Verifier (`/tmp/audit_becker.py`)

Command: `/usr/bin/time -p .venv/bin/python -B -W error -u /tmp/audit_becker.py` (exit `0`, `0.78s` real; uses zero `divmod`/`/`/`//`/`**`/`float`):

```text
EXT_AST_OK imports=['ast', 'pathlib', 'sys'] divmod_lines=[108, 115, 140]
HYGIENE_OK entries=['AUDIT.md', 'PROOF.md', 'TARGET.md', 'notes', 'verify.py']
MD_TABLE_EXACT_OK rows=46
CLEANROOM_M3_TO_100_OK total=41650
L117_COUNTEREXAMPLES_SMALL=[(10, 5, 4), (14, 7, 4)]
L117_COUNTEREXAMPLES_COUNT_UP_TO_D99=1356 sample=[(10, 5, 4), (14, 7, 4), (18, 13, 4), (18, 9, 4), (18, 9, 8), (20, 11, 8), (22, 17, 4), (22, 15, 4), (22, 13, 8), (22, 11, 4)]
CLEANROOM_CLAIM_A_UP_TO_300_OK
```

- **AST hygiene:** `verify.py` imports only `['ast', 'pathlib', 'sys']`, with zero `float`/`complex`/`Decimal`/`Fraction`/`/`/`//`/`**`/`pow`/`eval`/`exec`/`compile`/`__import__` and zero `math`/`cmath`/`decimal`/`fractions`. Note: `verify.py` uses builtin `divmod` on exact Python integers at lines `108`, `115`, `140` (pure integer Euclidean division).
- **Packaging hygiene:** `status: candidate`, `outcome: proved`, `owner: scout-1` preserved; `0` `__pycache__`; no `CONTESTED.md`; zero internal-pipeline/agent/gate/novelty/path/LaTeX leaks; complete `## Scope and Non-Claims` sections.

---

## 5. Verdict

**`PASS`** (Pass 2) — Ready for independent Gate 3 novelty audit by `watch-3` (`watch-2` excluded).
