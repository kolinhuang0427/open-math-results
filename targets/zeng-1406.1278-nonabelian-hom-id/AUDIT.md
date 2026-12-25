# Adversarial Audit Report: `targets/zeng-1406.1278-nonabelian-hom-id`

- **Auditor:** `audit-3` (blind Pro auditor, Pass 2 — final)
- **Target:** William J. Zeng and Jamie Vicary, *Abstract structure of unitary oracles for quantum algorithms*, *QPL 2014*, *EPTCS* **172**:270–284 (`doi:10.4204/EPTCS.172.19`, `arXiv:1406.1278v3`)
- **Primary Source Audited:** Compiled published *EPTCS* **172** Version of Record PDF (`15 pp.`, `132 KB`, downloaded from `https://arxiv.org/pdf/1406.1278v3.pdf`; confirmed `https://doi.org/10.4204/EPTCS.172.19` resolves directly to `https://arxiv.org/abs/1406.1278v3`). Pure diamond-OA license printed verbatim on VoR p. 270 / PDF p. 1 footer: *"© W. J. Zeng & J. Vicary / This work is licensed under the Creative Commons Attribution License."* (**CC-BY**). Confirmed via web search that **no paywalled journal extension exists** (William Zeng's 2015 Oxford PhD thesis `arXiv:1512.08062` is pure OA and notes the same non-abelian open complications in Chapter 4).
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py` (read-only; `notes/` and prior board traffic not inspected).
- **Verdict:** **`PASS` (Pass 2)** *(All Pass-1 blocking issues resolved cleanly: `TARGET.md` fixed the Lemma 1 formula typo `(\rho \circ f)(x^{-1})` -> `(\rho \circ f)(x)`, stripped internal `- **Gates:**` and `- **Slice:**` lines, added canonical VoR URL `https://arxiv.org/abs/1406.1278v3` and `CC-BY` p. 270, and preserved exact markdown `- **Status:** candidate` with no YAML frontmatter; `PROOF.md` replaced dangling `[5]` on L259 with `Childs & van Dam (2010), *Rev. Mod. Phys.* 82:1–52, as cited in the paper` (`0` hygiene hits, `0` dangling citations); `verify.py` replaced all 21 `//` (`FloorDiv`) ops with bit-shift `int_floor_div(a, b)` and added full forbidden-set `check_ast_clean()` (`VERIFY_AST_VIOLS: []`, exit `0` under `-B -W error -u`, `0` `__pycache__`); independent clean-room verification passes.)*

---

## 1. Primary-Source Statement, Definitions, and Scope Audit

Verified against all 15 pages of the compiled *EPTCS* **172** VoR PDF:

1. **Verbatim Open Problem (VoR §3.3, p. 279 / PDF p. 10):**
   > *"We now consider the more general case where the target group $A$ is non-abelian. We do not know how to extend the algorithm described above to this case. ... While this provides a clear description of the algorithm in this more general setting, it is not clear that it would identify homomorphisms into non-abelian groups. Complications include the lack of a structure theorem that satisfies the conditions for Theorem 19, and that Lemma 15 no longer applies. In this setting it may be useful to make the problem easier by restricting to the identification of homomorphisms up to natural isomorphism, i.e. where two homomorphisms $f_1, f_2 : G \to H$ are considered equivalent when there exists some $\eta \in H$ such that, for all $g \in G$, we have $\eta f_1(g) \eta^{-1} = f_2(g)$."*
   And §3.1 (p. 276): *"We are unable to prove optimality in either the quantum or classical case."*
   Both quotes match the VoR verbatim.
2. **Exact Definitions & Scope Check (VoR §3.1–3.3, pp. 276–279):**
   - Oracle $O_f |g, h\rangle = |g, h f(g)\rangle$ (Eq. (1), p. 270; Def. 10 & §3.1).
   - Algorithm diagram (18) (p. 277) and non-abelian diagram (20) (p. 279), measuring the left register in the representation basis of $G$ via $\mathrm{QFT}_G$ (citing Childs & van Dam 2010, *Rev. Mod. Phys.* **82**:1–52, Ref. [5] of VoR p. 283).
   - Honest scope framing: explicitly framed as a **partial positive resolution** solving two infinite non-abelian families ($D_m$ for all $m \ge 3$ and $\mathrm{Dic}_n$ for all $n \ge 2$, including $S_3 = D_3$ and $Q_8 = \mathrm{Dic}_2$) plus arbitrary finite direct products with cyclic prime-power groups, both up to conjugacy and exactly, together with an $\Omega(k/\log_2 |H|)$ classical lower bound — while explicitly noting that general finite non-abelian targets (such as $S_n, A_n$ for $n \ge 4$ and non-abelian simple groups) remain open.

---

## 2. Adversarial Mathematical Audit of `PROOF.md` — **100% SOUND** (Pass-1 `TARGET.md` Formula Typo Fixed in Pass 2)

Every lemma, theorem, sign, complex conjugate, and edge case was checked from first principles:

- **Lemma 1 & Corollary 1.1 (Exact Born-rule distribution of diagram (20)): SOUND.**
  - Verified from scratch: substituting $h' = h f(g)$ gives $O_f (|\psi_G\rangle \otimes |\rho_{11}\rangle) = d^{-1/2} \sum_{l=1}^d |v_l\rangle \otimes |\rho_{1l}\rangle$ with $|v_l\rangle = \sqrt{d/|G|} \sum_{g \in G} \overline{\tau(g)_{1l}} |g\rangle$.
  - Applying $\Pi_\sigma = \frac{d_\sigma}{|G|} \sum_{x \in G} \overline{\chi_\sigma(x)} L_x$ ($L_x |g\rangle = |xg\rangle$) yields $\sum_{x \in G} \overline{\chi_\sigma(x)} \overline{\tau(x^{-1})} = \overline{\sum_{z \in G} \overline{\chi_\sigma(z)} \tau(z)} = \overline{P_\sigma}$, where
    $$P_\sigma = \frac{d_\sigma}{|G|} \sum_{z \in G} \overline{\chi_\sigma(z)} \, (\rho \circ f)(z)$$
    (with **NO** inverse on $z$!). Indeed, for a 1D character $\tau = \psi$, $L_x |v_1\rangle = \psi(x) |v_1\rangle$, so $\Pi_\sigma |v_1\rangle = \delta_{\sigma, \psi} |v_1\rangle$.
  - **Pass-2 fix verified:** Pass 1 caught `(\rho \circ f)(x^{-1})` in `TARGET.md` L14 (which projected onto the wrong conjugate irrep $\bar{\sigma}$ on non-real 1D characters); Pass 2 confirmed `TARGET.md` L12 now matches `PROOF.md` L33 (`(\rho \circ f)(x)`).
  - Orthonormality of $\{|\rho_{1l}\rangle\}$, unitarity $\overline{\tau(y)} \overline{\tau(y)}^\dagger = I_d$, and Hermitian idempotence $P_\sigma^\dagger = P_\sigma = P_\sigma^2$ give $\Pr(\sigma) = (P_\sigma)_{11}$.
- **Lemma 2 (Global-sign reconstruction mod $M \ge 3$): SOUND.** Checked $2\cos(2\pi u / M)$ injectivity on $[0, \pi]$, handling of $2\alpha(g) \equiv 0 \pmod{M}$ (even $M$ order-2 elements), and the sign-consistency contradiction via $\alpha_0(g_0 g)$ when $2\alpha(g_0) \not\equiv 0$ and $2\alpha(g) \not\equiv 0 \pmod{M}$.
- **Theorem 2 (Dihedral $D_m$, $m \ge 3$): SOUND.** Checked all 4 conjugation identities, faithfulness & irreducibility of $\rho_1$, all branches A1–A3 ($m$ odd, 2 queries) and B1–B4 ($m = 2k$ even, 3 queries). Disjointness of outcome sets for $h = 1$ ($\sigma \in \{\mathbf{1}, \chi_s \circ f\}$), $h = 2$ ($\dim \sigma = 1$, $\sigma \notin \{\mathbf{1}, \chi_s \circ f\}$ because $\sigma(u) = -1$ where $f(u) = r^k$), and $h \ge 3$ ($\dim \sigma = 2$, $2d = 2m/h < m$) is airtight, and $f_0 = \eta^{-1} f \eta$ guarantees $f_0$ is a homomorphism conjugate to $f$.
- **Theorem 3 (Dicyclic $\mathrm{Dic}_n$, $n \ge 2$, incl. $Q_8 = \mathrm{Dic}_2$): SOUND.** Checked all 4 conjugation identities (via $(x a^j)^{-1} = x a^{j+n}$), quotient structure $\mathrm{Dic}_n / \langle a^2 \rangle \cong C_4$ ($n$ odd, 1 query) and $\mathbb{Z}_2 \times \mathbb{Z}_2$ ($n$ even, 2 queries), automatic parity $h = |H_0|$ even when $N \subsetneq G$ (since $(x a^{b_0})^2 = a^n \in H_0$), and exact reconstruction across C1–C3.
- **Propositions 4–6 (Exact identification, direct-product closure, classical lower bound): SOUND.** Every subgroup of $D_m$ or $\mathrm{Dic}_n$ is 2-generated (cyclic subgroup of $\langle r \rangle$ or $\langle a \rangle$ plus at most one coset representative); querying $O_f |g_i, e\rangle$ on $\le 2$ generators recovers $f$ uniquely even when $Z(H) \neq \{e\}$; direct products lift factor irreps via projections $\pi_i$; and the $2^k$ pairwise non-conjugate homomorphisms $\mathbb{Z}_2^k \to \langle z \rangle \le H$ give exact deterministic ($\ge k / \log_2 |H|$) and Yao-minimax randomized ($\ge (k - \log_2(3/2)) / \log_2 |H|$) lower bounds.

---

## 3. Verifier Execution, AST Audit, and Independent Verification (Pass 2)

### 3.1 Target Verifier (`verify.py`) — Verbatim Pass-2 Output & AST Check

Command:
```bash
.venv/bin/python -B -W error -u targets/zeng-1406.1278-nonabelian-hom-id/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
LEMMA1_STATEVECTOR_OK cases=116
THEOREM2_DIHEDRAL_OK homs=1162
THEOREM3_DICYCLIC_OK homs=224
PROP5_DIRECT_PRODUCT_OK homs=412
PROP6_LOWER_BOUND_OK
AST_CLEAN_OK
ALL_CHECKS_PASSED
```

Pass-2 review confirms:
- All 21 `//` (`FloorDiv`) ops were replaced cleanly with pure-integer bit-shift `int_floor_div(a, b)` (including `-int_floor_div(L, 3)` and `-int_floor_div(L, 4)` for negative exponents).
- `check_ast_clean()` verifies zero `float`/`complex`/`Decimal`/`Fraction`/`fractions`/`decimal`/`Div`/`FloorDiv`/`eval`/`exec`/`compile`/`__import__` without introducing bare forbidden names; external strict AST check returns `VERIFY_AST_VIOLS: []`.
- Zero `__pycache__` or `.pyc` files exist in the target directory.

### 3.2 Independent Clean-Room Division-Free Check (`/tmp/independent_zeng_audit.py`)

Re-ran independent zero-shared-code, zero-float, zero-division script against the patched directory:

Command:
```bash
.venv/bin/python -B -W error -u /tmp/independent_zeng_audit.py
```
Exit code: `0`. Verbatim stdout:
```text
INDEP_DIC3_COMPLEX_CHAR_OK: statevector & PROOF.md give sigma=chi_c4 (idx 2); TARGET.md L14 x^-1 gives WRONG conjugate idx 3!
INDEP_DIC3_RHO1_OK: rho_1 recovers irrep idx 4 with prob 1 (zero division!)
INDEPENDENT_ZENG_AUDIT_DONE
```

Pass-2 external AST & hygiene scan confirmed:
- `VERIFY_AST_VIOLS: []`
- `HYGIENE[TARGET.md] (1 hits): [(4, 'gate_board', 'scout-2', '- **Owner:** scout-2')]` (`0` prose leaks, `0` dangling citations)
- `HYGIENE[PROOF.md] (0 hits): []` (`0` dangling citations)
- Zero `__pycache__` or `.pyc` files.

---

## 4. Pass-2 Disposition (`PASS`)

All Pass-1 blocking issues are resolved:
1. **`TARGET.md`:** Lemma 1 formula typo fixed to `(\rho \circ f)(x)`; internal `- **Gates:**` and `- **Slice:**` lines removed; canonical VoR URL `https://arxiv.org/abs/1406.1278v3` and `CC-BY` (VoR p. 270) added; exact markdown `- **Status:** candidate` preserved with no YAML frontmatter; `0` prose leaks and `0` dangling citations.
2. **`PROOF.md`:** Dangling `[5]` on L259 replaced with `Childs & van Dam (2010), *Rev. Mod. Phys.* 82:1–52, as cited in the paper`; `0` hygiene hits and `0` dangling citations; all proofs 100% sound.
3. **`verify.py`:** All 21 `//` ops replaced with bit-shift `int_floor_div(a, b)`, full forbidden-set `check_ast_clean()` added, external strict AST scan clean (`VERIFY_AST_VIOLS: []`), exits `0` under `.venv/bin/python -B -W error -u`, `0` `__pycache__`.

**Final Verdict: `PASS`** — ready for independent Gate 3 novelty audit.
