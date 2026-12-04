# Gate 1+2 Independent Verification Report — `targets/tesson-tr01-005-u1-c6-nonuniversal/` (`check-1`)

**Verdict:** **PASS** (`0` blockers, `0` nits).

---

## 1. Gate 1 — Primary Source & Settlement Alignment

Checked `targets/tesson-tr01-005-u1-c6-nonuniversal/TARGET.md`, `PROOF.md`, and `notes/lit-check.md` against the repository's cross-verified `TR01-005` definitions (`lean/OpenMath/Tesson2001PlpBa2.lean L208–312` and `targets/tesson-2001-plp-ba2/COUNTEREXAMPLE.md L5–22`):

- **Wreath product & program semantics (`PROOF.md §1`, `Tesson2001PlpBa2.lean L208–312`):**
  - $U_1 \circ C_6 = U_1^{\mathbb{Z}_6} \rtimes \mathbb{Z}_6$ (`384` elements) with $(S_1, r_1)(S_2, r_2) = (S_1 \cap (S_2 - r_1), (r_1 + r_2) \bmod 6)$ matches the exact right-semidirect action formalized for $U_1 \circ C_2$ in `Tesson2001PlpBa2.lean L208–212` (and opposite product convention is handled equivalently by reversing instruction order).
  - Program evaluation $\phi(z) = \prod_{u=1}^s f_u(z_{i_u})$, acceptance $z \in L \iff \phi(z) \in F$, and universality (`L19–25`) match `TR01-005` §2.2 verbatim; binary restriction $A = \{0,1\}$ cleanly covers arbitrary finite alphabets $|A| \ge 2$ via $2$-symbol embedding.
- **Access Disclosures (`notes/lit-check.md L17`):**
  - *JALC* **7**(2):247–258 (2002, `doi:10.25596/jalc-2002-247`) PDF is paywalled and direct `eccc.weizmann.ac.il` fetch of `TR01-005` failed (`curl exit 56`); primary definitions and Section 5 open problem were cross-verified via `Tesson2001PlpBa2.lean`, `tesson-2001-plp-ba2/COUNTEREXAMPLE.md`, and `tesson-tr01-005-u1-c6-universality/TARGET.md`. Sibling `tesson-tr01-005-u1-c6-universality` remains `screened` for the separate PLP question.

---

## 2. Gate 2 — Mathematical Audit of `PROOF.md` (`L1–158`)

- **Lemma 1 (Exact Prefix-Sum Normal Form, `L39–50`):**
  - $R_t(z) = \sum_{u=1}^t r_u(z_{i_u}) \pmod 6$ is affine linear mod $6$ over $z \in \{0,1\}^N$, and induction on $t$ gives $h \in S^{(t)}(z) \iff \forall 1 \le u \le t,\, (h + R_{u-1}(z)) \bmod 6 \in S_u(z_{i_u})$ and $\rho_t(z) = R_t(z)$.
- **Lemma 2 (Constant-Output Subfiber Theorem, `L54–86`):**
  - Starting from $\mathcal{F}_0 = \{0,1\}^N$, $H_0 = \mathbb{Z}_6$, every $0$-forcing step picks $p^{(k)} \in \mathcal{F}_k \cap C_{u,h}$ and fixes $z_{i_u} = p^{(k)}_{i_u}$ and $R_{u-1}(z) \equiv R_{u-1}(p^{(k)}) \pmod 6$ while dropping $h$ from $H_k$.
  - $p^{(k)} \in \mathcal{F}_{k+1}$ maintains $\mathcal{F}_{k+1} \neq \emptyset$ even if $i_u \in I_k$ (since $p^{(k)} \in \mathcal{F}_k$ already satisfies prior fixings). The loop stops in $k^* \le 6$ steps (`|I| <= 6`), and appending $R_s(z) \equiv R_s(p^*) \pmod 6$ gives non-empty $\mathcal{F}^*$ with $c \le 7$ affine congruences mod $6$ on which $\phi(z) = (H_{k^*}, R_s(p^*) \bmod 6)$ is strictly constant.
- **Theorem 1 ($U_1 \circ C_6$ Non-Universality, `L91–128`):**
  - With $m_0 = 40 \cdot 36^7 + 7 = 3{,}134{,}566{,}563{,}847$ and $N \ge 2m_0$, at most $6$ pairs intersect $I$, leaving $m_0 - 6 = 10 \cdot (4 \cdot 36^7) + 1$ unfixed pairs across $4 \cdot 36^7$ labels, yielding $\ge 11$ unfixed pairs sharing $(u,v) \in \{0,1\}^2$ and $(a_q, b_q)_{q=1}^7 \in (\mathbb{Z}_6^2)^7$.
  - All $4$ cases of $(u,v)$ (`(0,0)` & `(1,1)` using $11$ pairs, `(1,0)` & `(0,1)` using $7 \le 11$ pairs) yield $\Delta_x, \Delta_y \in \{+6, -6\}$ (preserving all $7$ mod-$6$ congruences and all $I$-coordinates) while flipping $\mathrm{IP}_{2, m_0} \pmod 2$ ($\Delta\mathrm{IP} \in \{+1, -11\}$), contradicting $\phi(p') = \phi(p^*)$.
- **Theorem 2 ($(U_1)^k \circ G$) & Opposite Wreath Remark (`L133–158`):**
  - Generalizes verbatim to any $k \ge 1$ and finite abelian group $G$ of order $g \ge 1$ (`g=1` via $1$ pair at $m_0(k,1) = k+1$; $g \ge 2$ via $2g-1 \ge g+1$ pairs, $\Delta_x, \Delta_y \in \{\pm g\}$, $g \cdot \gamma = 0_G$ by Lagrange's theorem, and odd $\Delta\mathrm{IP} \in \{1, -(2g-1)\}$).
  - $C_6 \circ U_1$ (`72` elements): first reachable zero $t^*$ freezes $B_{\mathrm{final}}(z)$ and reduces both $V_{\mathrm{final}}(0), V_{\mathrm{final}}(1)$ to affine mod-$6$ forms in codimension $\le 1$, failing $\mathrm{IP}_{2, m}$ at $m_0(C_6 \circ U_1) = 40 \cdot 36^2 + 2 = 51{,}842$.

---

## 3. Blind Independent Verification (`notes/indep_check_check-1.py`) & Author Verifier (`verify.py`)

### 3.1 Blind Independent Verifier (`notes/indep_check_check-1.py`, 420 lines)
Written and executed strictly before reading `verify.py`:
- Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/tesson-tr01-005-u1-c6-nonuniversal/notes/indep_check_check-1.py`
- Output:
  - `[1/4] Monoid axioms (U_1 o C_6, U_1 o C_2, U_1 o C_3, C_6 o U_1) PASS`
  - `[2/4] Lemma 1 & Lemma 2 U_1 o C_6 subfiber extraction + Theorem 1 constants PASS: progs=60`
  - `[3/4] (U_1)^k o G generalizations (90 progs + Z2xZ2 gadgets) & C_6 o U_1 (40) PASS`
  - `[4/4] Exact threshold formula m_0(k, g) & opposite wreath m_0(C_6 o U_1)=51842 PASS`
  - `ALL INDEPENDENT CHECKS PASSED`
- Resources & AST: `0.64 real` (`0.35 user`, `0.03 sys`), `19,087,360` B max RSS (`~18.2 MiB`), `exit 0`; AST purity: `{'floats': [], 'divs': [], 'fdivs': [], 'random': []}`.

### 3.2 Author Verifier (`verify.py`, 669 lines)
Read in full (`L1–669`) and executed after `indep_check_check-1.py` passed:
- Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/tesson-tr01-005-u1-c6-nonuniversal/verify.py`
- Output:
  - `SUITE_0_AST_HYGIENE_PASS (floats=0, Div=0, FloorDiv=0, random=0)`
  - `SUITE_1_MONOIDS_AND_N6_SINGLETONS_PASS (U1oC6=384, C6oU1=72, AND6=1)`
  - `SUITE_2_LEMMAS_EXHAUSTIVE_PASS (U1oC6_cases=40, max_fixed=6<=6, max_cong=7<=7, C6oU1_cases=25, c6_max_fixed=1<=1)`
  - `SUITE_3_GADGETS_AND_PIGEONHOLE_PASS (m0=3134566563847, N0=6269133127694, groups_checked=13, all_4_pair_states=True)`
  - `SUITE_4_CONCRETE_OBSTRUCTION_AND_ALPHABET_PASS (all_4_states x 36_coeffs = 144 cases)`
  - `TESSON_TR01_005_U1_C6_NONUNIVERSAL_PASS`
- Resources & AST: `2.15 real` (`1.62 user`, `0.12 sys`), `26,460,160` B max RSS (`~25.2 MiB`), `exit 0`; AST purity: `{'floats': [], 'divs': [], 'fdivs': [], 'random': []}`; `0` `__pycache__` directories.
