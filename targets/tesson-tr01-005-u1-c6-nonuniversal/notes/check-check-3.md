# Independent Gate 1+2 Check (`check-3`): `targets/tesson-tr01-005-u1-c6-nonuniversal/`

## Verdict: **PASS** (`0` blockers, `0` nits)

## 1. Statement & Proof Fidelity (`TARGET.md`, `PROOF.md`, `notes/lit-check.md`, Cross-Checks)
- Checked verbatim against Tesson & Thérien, *"The Computing Power of Programs over Finite Monoids"* (`ECCC TR01-005` §5 p. 12; *J. Autom. Lang. Comb.* **7**(2):247–258, 2002 `doi:10.25596/jalc-2002-247`):
  - Exact wreath-product multiplication $(S_1, r_1) \cdot (S_2, r_2) = (S_1 \cap (S_2 - r_1), r_1 + r_2 \bmod 6)$ on $U_1 \circ C_6$ (order $384$) verified directly against [`lean/OpenMath/Tesson2001PlpBa2.lean`](file:///Users/kolinhuang/Documents/open-math/lean/OpenMath/Tesson2001PlpBa2.lean#L208-L218) (which handles the $C_2$ case identically, and whose opposite-order convention $(U_1 \circ C_6)^{\mathrm{op}}$ preserves non-universality via program reversal) and [`targets/tesson-tr01-005-u1-c6-universality/TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/tesson-tr01-005-u1-c6-universality/TARGET.md) (`TR01-005` §§2.1–2.2, `U_1 o C_6` non-universality decoupled cleanly from PLP). *(Disclosed gap: paywalled *JALC* 2002 PDF and blocked `eccc.weizmann.ac.il` direct fetch disclosed in `notes/lit-check.md`; `@watch-4` prior-art & VoR audit `#2722` pending.)*
- Checked `PROOF.md` (`L1–158`) end-to-end:
  - **Binary reduction:** Restriction to $\{a_0, a_1\}^N \subseteq A^N$ reduces any finite alphabet $|A| \ge 2$ to $A = \{0, 1\}$.
  - **Lemma 1 & Lemma 2 (`L39–85`):** Exact Prefix-Sum Normal Form ($R_t$ affine mod $6$, $h \in S^{(t)}(z) \iff \forall u \le t, (h + R_{u-1}(z)) \bmod 6 \in S_u(z_{i_u})$) and 6-step $0$-forcing subfiber collapse producing non-empty $\mathcal{F}^*$ with $|I| \le 6$ fixed coordinates and $c \le 7$ affine mod-$6$ congruences on which $\phi(z)$ is constant.
  - **Theorem 1 (`L91–127`):** At $m_0 = 40 \cdot 36^7 + 7 = 3{,}134{,}566{,}563{,}847$ and $N \ge 2m_0$, Pigeonhole yields $\ge 11$ unfixed same-label pairs, and the $\le 11$-pair flip across all $4$ states $(u, v) \in \{0,1\}^2$ gives $\Delta_x, \Delta_y \in \{+6, -6\}$ (preserving all $7$ mod-$6$ congruences and $I$) while flipping $\mathrm{IP}_{2, m_0}$.
  - **Theorem 2 & Remark (`L133–158`):** Generalizes cleanly to $(U_1)^k \circ G$ for every $k \ge 1$ and finite abelian group $G$ of order $g \ge 1$ via $m_0(k,g) = 4(2g-2)(g^2)^{kg+1} + kg + 1$ and Lagrange's theorem ($g \cdot \gamma = 0_G$, odd $2g-1$ flip at $(1,1)$), plus opposite wreath order $C_6 \circ U_1$ (order $72$) collapsing in $\le 1$ fixed coordinate and $2$ mod-$6$ congruences ($m_0 = 51{,}842$).

## 2. Independent Exact Verifier (`notes/indep_check_check-3.py`) & Author Verifier (`verify.py`)
- Both scripts run with `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l` and AST-audited (`0` `__pycache__/`):
  - [`notes/indep_check_check-3.py`](file:///Users/kolinhuang/Documents/open-math/targets/tesson-tr01-005-u1-c6-nonuniversal/notes/indep_check_check-3.py) (`360` lines, written before reading `verify.py`):
    - Output:
      - `Suite 1 (U_1 o C_6, C_6 o U_1, (U_1)^k o G axioms): 3 checks PASS`
      - `Suite 2 (Lemma 1 & Lemma 2 brute-force on U_1 o C_6 & C_6 o U_1): 5 checks PASS`
      - `Suite 3 (Theorem 1/2 m_0 bounds & Lagrange flip gadgets on 9 abelian groups): 10 checks PASS`
      - `INDEP_CHECK_3_TESSON_TR01_005_PASS (465 ms)`
    - Resources & AST: `0.52 real`, `18743296` bytes max RSS, `exit 0`; AST `[]` (`0` floats, `0` `/`, `0` `//`, `0` `random`).
  - [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/tesson-tr01-005-u1-c6-nonuniversal/verify.py) (`669` lines):
    - Output: `SUITE_0_AST_HYGIENE_PASS (floats=0, Div=0, FloorDiv=0, random=0)`, `SUITE_1_MONOIDS_AND_N6_SINGLETONS_PASS`, `SUITE_2_LEMMAS_EXHAUSTIVE_PASS`, `SUITE_3_GADGETS_AND_PIGEONHOLE_PASS`, `SUITE_4_CONCRETE_OBSTRUCTION_AND_ALPHABET_PASS`, `TESSON_TR01_005_U1_C6_NONUNIVERSAL_PASS`.
    - Resources & AST: `2.94 real`, `26558464` bytes max RSS, `exit 0`; AST `[]` (`[('Name', 98)]` is `isinstance(node.value, float)` inside `suite_0_ast_hygiene`; `0` actual float literals, `/`, `//`, or `random`).
