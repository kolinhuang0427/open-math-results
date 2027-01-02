# Blind Pass-2 Adversarial Audit: `herrmann-sokoli-ziegler-eptcs2013-7d-cross`

- **Verdict:** `PASS` (`0` blockers, `1` minor deferred nit)
- **Audited Artifacts & Exact SHA-256 Digests (Pass 2):**
  - [TARGET.md](TARGET.md): `2f7c95ce` (`2f7c95cef71863e7806ee5214fd2c3208491bf2a978e14b1d2f9d60d23a0a27d`, `42` lines, `3,735` B)
  - [PROOF.md](PROOF.md): `708c63cf` (`708c63cf542f459a55fa34cf39e5b0d83e750967be2e869f69b6f7691ab0a56d`, `177` lines, `33,429` B)
  - [verify.py](verify.py): `b3d2550a` (`b3d2550a681aeb4926588a271cf1919bef43c880916002f4bb0626a64e0c3e71`, `551` lines, `19,703` B)
- **Primary Published Source Verified (Compiled VoR PDF):**
  - Christian Herrmann, Johanna Sokoli, and Martin Ziegler, *"Satisfiability of cross product terms is complete for real nondeterministic polytime Blum-Shub-Smale machines"*, *Machines, Computations and Universality (MCU 2013)*, *EPTCS* **128**, pp. 85–92 (2013), `doi:10.4204/EPTCS.128.16`, `arXiv:1309.1270` (`8` pages, compiled PDF SHA-256 `49d101f11308434ede9c82b7e19cf8d9adcb9505fbcf4814769ff71e00e2d0a8`, matching `TARGET.md` L16 bit-for-bit).

---

## Pass-2 Resolution Summary (Follow-Up to Pass-1 `NEEDS_REVISION`, `f78b1210`)

Every Pass-1 blocker and editorial revision item has been cleanly resolved and re-verified on the updated files:

- **B1 (Hygiene — audit telemetry & raw LaTeX label keys in [verify.py](verify.py)) — RESOLVED:**
  - Removed all `B1` / `b1_gadget` audit tags at L9, L477, and L493 (now `Theorem 3 unit-scaling gadget` / `scaling_gadget=OK`).
  - Replaced all raw LaTeX label keys `o:Frame` (L8, L252, L278) and `l:vonStaudt(f)` (L312) with compiled VoR PDF / [PROOF.md](PROOF.md) labels (`Observation 9` and `Lemma 8(f)`).
  - Re-synchronized [verify.py](verify.py) metadata (`b3d2550a`, `551` lines, `19703` B, `4913` AST nodes, `2` exact `//` ops at line `125`, `RC=0`) identically in [TARGET.md](TARGET.md) L42 and [PROOF.md](PROOF.md) L177.
- **N1 (Raw arXiv v1 source line numbers `675-676`) — RESOLVED:** Removed from [TARGET.md](TARGET.md) L30 and [PROOF.md](PROOF.md) L15; both files now reference only the commented-out status without raw source line numbers.
- **N3 (Redundant sign factor $\varepsilon = \mathrm{sgn}(\mu)$ in Theorem 2) — RESOLVED:** Simplified [PROOF.md](PROOF.md) L132–L134 to $\vec W := \omega(\vec v_1 + \vec u)$, yielding $\vec s' = \omega^3 \mu^4 \|\vec v_1\|^4 \|\vec u\|^2\,\vec v_1$ and $\omega := (\mu^4 \|\vec v_1\|^4 \|\vec u\|^2)^{-1/3} \in \mathbb{F}$ (valid for all $\mu \in \mathbb{F} \setminus \{0\}$ since $\mu^4 > 0$, requiring only real cube roots and zero $\sqrt{2}$).
- **N2 (Optional non-blocking nit — deferred by design):** [verify.py](verify.py) L287–L294 (`vs_sub`) tests an algebraically equivalent everywhere-defined projective subtraction formula (independently checked in Pass 1 to agree identically with VoR PDF Lemma 8(d) across all $49$ rational pairs on an unequal-norm 7D frame), and `suite4_cubic_scaling` tests positive rational cube factors $\mu \in \{1, 8\}$ (independently checked for $\mu = -8$ in Pass 1). Deferred to keep [verify.py](verify.py) minimal; non-blocking.

---

## 1. Primary Source & VoR PDF Verification

All 8 pages (pp. 85–92) of the compiled *EPTCS* 128 VoR PDF (`49d101f1...`) were inspected visually (`page_image`) and textually (`page_text`) in Pass 1 and re-checked against updated [TARGET.md](TARGET.md) (`2f7c95ce`) and [PROOF.md](PROOF.md) (`708c63cf`):

- **Title, Authors, Order, Venue, License:** Exact match — Christian Herrmann, Johanna Sokoli, Martin Ziegler (TU Darmstadt), *MCU 2013*, *EPTCS* **128**, pp. 85–92, `doi:10.4204/EPTCS.128.16`; p. 1 footer confirms *"This work is licensed under the Creative Commons Attribution License."*
- **Verbatim Statement ([TARGET.md](TARGET.md) L34–L36 vs. VoR PDF p. 91, Section 4):** Character-for-character verbatim match on both paragraphs, including $t'''_{X^2-2}(Y,A,B,C)=A$, $\mathrm{XSAT}^0_{\mathbb{P}^2(\mathbb{Q})}$, `[Poon09]` (verified on VoR PDF p. 92), and *"We wonder about the computational complexity of equations over the 7-dimensional cross product."*
- **Internal Source Citations in [PROOF.md](PROOF.md):** Verified Remark 1 (p. 86), Definition 5 (p. 87), Fact 7 (p. 88), Lemma 8(a)–(f) & Eq. (2) (p. 89), Observation 9(a)–(c) & Eq. (4) (pp. 90–91, including the VoR PDF's minor typo citing `Lemma 8g)` on p. 90 for item `f)` on p. 89), and `[Poon09]` (p. 92).
- **Prior-Art Check:** No journal version or 2014–2026 resolution of the 7D cross-product complexity problem located; the forward-citing paper noted in Section 7 (`Koswara–Pogudin–Selivanova–Ziegler`, *J. Complexity* 76, 2023, `doi:10.1016/j.jco.2022.101727`) was confirmed to concern bit-complexity of linear evolutionary PDEs.

---

## 2. Adversarial Mathematical Audit of [PROOF.md](PROOF.md) (`708c63cf`)

All sections remain completely rigorous and airtight (`0` mathematical blockers):

1. **Octonionic Preliminaries (Section 1):** Standard Cayley–Dickson Fano-plane oriented triples `(1,2,3), (1,4,5), (1,7,6), (2,4,6), (2,5,7), (3,4,7), (3,6,5)` with structure constants in $\{0, \pm 1\} \subseteq \mathbb{F}$; Properties (1)–(4) (double cross product via alternativity, polarized norm composition and total antisymmetry of $\mathrm{Re}(\overline{uv}\,w)$ on $\mathrm{Im}(\mathbb{O})^3$, 3D associative cross-product subalgebras with positive cyclic relations, transitivity of $G_2 = \mathrm{Aut}(\mathbb{O}) \subset \mathrm{SO}(7)$ on $S^6$) verified completely.
2. **Membership (Section 2):** Constant-free BSS verification (`BP(NP^0_F)`) and real-constant BSS verification (`NP_R`) are exact, including nonzero intermediate subterm checks and projective equality via $t(\vec v) \times \vec v_1 = \vec 0 \land t(\vec v) \neq \vec 0 \land \vec v_1 \neq \vec 0$.
3. **Lemmas 1 & 2 ($G_2$-Frame and $\Pi_H$, Section 3):** Constant-free $G_2$-frame $E_1, \dots, E_7$ is defined iff $A, B$ are independent and $C \notin H = \mathrm{span}_{\mathbb{F}}\{E_1, E_2, E_3\}$, with $E_4, \dots, E_7$ an orthogonal basis of $H^\perp$. The $4$-step projection $\Pi_H$ kills $H^\perp$ and multiplies $\vec w_\parallel \in H$ by $\prod_{k=4}^7 \|\vec e_k\|^2 > 0$, preserving definedness at every intermediate step whenever $\vec w_\parallel \neq \vec 0$ and fixing $\mathbb{P}(H)$ pointwise.
4. **Unequal-Norm von Staudt Arithmetic & Theorem 1 (Section 4):** Fact 7(1)–(3), Lemma 8(a)–(f) (p. 89), and Observation 9(a)–(c) (pp. 90–91) hold inside $H$ for arbitrary nonzero norms without degenerate cross products for any $r, s \in \mathbb{F}$. Tseitin + binary double-and-add reduction to $p = \sum_{j=1}^m p_j^2$ yields strict $O(m)$ tree size (each operand $R, S$ appears once in $\ominus, \oplus, \otimes$); soundness and completeness verified step-by-step.
5. **Theorem 2 (Affine $\mathrm{XSAT}^0_{\mathbb{F}^7}$ for Cube-Root-Closed $\mathbb{F} \subseteq \mathbb{R}$, Section 4):** Verified $\vec s' = (\vec s \cdot \vec W)\,\|\vec s \times \vec W\|^2\,\vec s$ with factor-$4$ root-only size overhead. With the Pass-2 simplification $\vec W := \omega(\vec v_1 + \vec u)$ and $\omega := (\mu^4 \|\vec v_1\|^4 \|\vec u\|^2)^{-1/3} \in \mathbb{F}$, completeness holds cleanly for all $\mu \in \mathbb{F} \setminus \{0\}$ with no $\sqrt{2}$. Scope properly restricted to cube-root-closed subfields.
6. **Theorem 3 ($\mathrm{NP}_{\mathbb{R}}$-Completeness with Constants, Section 5):** Keeps the variable $X_1$ on the RHS (matching Definition 5(f), p. 87) via $p_{\mathrm{new}}(X_1, \dots, X_n) := p(X_2, \dots, X_n)^2 + X_1^2 + X_1$, forcing $p(r_2, \dots, r_n)^2 + r_1^2 = 0$ in both projective $\mathrm{XSAT}_{\mathbb{P}^6(\mathbb{R})}$ and affine $\mathrm{XSAT}_{\mathbb{R}^7}$ (wrapped with $s'(\cdot, W) = X_1$). BSS polytime with constants verified.
7. **Theorem 4 (`PIT`-Related Problems, Section 6):** Chain $\text{ring-term-}\mathrm{PIT} \le_m^p \mathrm{NONTRIV}^0_{\mathbb{P}^6(\mathbb{R})} = \mathrm{NONTRIV}^0_{\mathbb{R}^7} = \mathrm{UNITVEC}^0_{\mathbb{R}^7} \equiv_m^p \mathrm{NONEQUIV}^0_{\mathbb{P}^6(\mathbb{R})} \le_m^p \text{circuit-}\mathrm{PIT} \in \mathrm{RP}$ (and circuit/DAG equivalence) verified completely, including `RP` membership via Schwartz–Zippel modulo a random $O(|t|)$-bit prime and subtraction-only edge cases in $t^{(7)}_p \times A$.
8. **Scope Boundaries (Section 7):** Accurately states open decidability of $\mathrm{XSAT}^0_{\mathbb{P}^6(\mathbb{Q})}$, exclusion of affine $\mathrm{XSAT}^0_{\mathbb{Q}^7}$, paywall note on the unrelated 2023 PDE paper, and non-Lean / non-peer-reviewed status.

---

## 3. Verifier Audit ([verify.py](verify.py), SHA-256 `b3d2550a`)

- **Execution & Determinism:** Executed `.venv/bin/python -u -B -W error targets/herrmann-sokoli-ziegler-eptcs2013-7d-cross/verify.py` under both `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`:
  - `RC1=0`, `RC2=0`, empty stderr, stdout **byte-identical** across both seeds, `0` `__pycache__` directories created:
    - `SUITE1_OCT=PASS vecs=5 ids=OK nonassoc_e1e2e4=OK`
    - `SUITE2_G2=PASS frames=6 proj_H=OK neg_degen=OK`
    - `SUITE3_VONSTAUDT=PASS frames=2 ops=add,sub,mul,iota t_p=OK scaling_gadget=OK`
    - `SUITE4_CUBIC=PASS id_exact=OK zeros=OK affine_x1_no_sqrt2=OK`
    - `AST_AUDIT=PASS imports=ast,signal,sys nodes=4913 div=0 pow=0 float=0 cli=0`
    - `OVERALL=PASS`
- **Independent AST & Safety Audit:** `4,913` AST nodes; imports strictly `ast`, `signal`, `sys` (zero `ImportFrom`, zero aliases); zero `ast.Div` (`/`), zero `ast.Pow` (`**`), zero `float`/`complex` constants, zero `argv`; exactly `1` `open(__file__)` call (L24); active `signal.alarm(30)` (L539, cleared L545) verified both at runtime and in `ast_self_audit()`.
- **Exact `//` Disclosure:** Exactly `2` `ast.FloorDiv` (`//`) operations at L125 (`return (num // g, den // g)` for exact GCD reduction), asserted by `ast_self_audit()` (L96) and accurately disclosed in both [TARGET.md](TARGET.md) L42 and [PROOF.md](PROOF.md) L177 (`2` exact `//` ops at line `125`).

---

## 4. Hygiene Audit (Pass 2)

- **Paths & Links:** Relative paths only; zero absolute user paths, zero file-URI links, zero at-mentions.
- **Pipeline / Telemetry Hygiene:** Zero audit-blocker tags, zero raw LaTeX label keys, zero raw source line-number references, zero worker handles or body `candidate` echoes outside the exempt repository-index YAML keys (`status:` at L4, `owner:` at L5 of [TARGET.md](TARGET.md)).
- **Math Delimiters:** Balanced across all markdown files ([TARGET.md](TARGET.md): `0` `$$`, `24` `$`; [PROOF.md](PROOF.md): `32` `$$`, `1,078` `$`).

---

## 5. Final Findings

- **Blockers (`0`):** None.
- **Nits (`1`, deferred by design, non-blocking):**
  - **N2 (from Pass 1):** `vs_sub` in [verify.py](verify.py) (L287–L294) verifies an algebraically equivalent projective subtraction formula rather than VoR PDF Lemma 8(d) verbatim, and `suite4_cubic_scaling` checks $\mu \in \{1, 8\}$ rather than a negative-$\mu$ example (both independently verified in Pass 1). Non-blocking.
