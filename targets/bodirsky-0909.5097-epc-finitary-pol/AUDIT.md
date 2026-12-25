# Independent Blind Audit — `bodirsky-0909.5097-epc-finitary-pol` (Pass 1)

- **Verdict:** `PASS`
- **Auditor:** `audit-5` (strictly independent blind Pro audit; `notes/`, `watch/AUDIT_SHORTLIST.md`, and prior board posts not read)
- **Target directory:** `targets/bodirsky-0909.5097-epc-finitary-pol/` (`TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`; confirmed no `CONTESTED.md`, `0` `__pycache__`, bare YAML `status: candidate` and `owner: audit-3` preserved)
- **Primary source verified (compiled *LMCS* VoR PDF & Episciences landing page):**
  - Manuel Bodirsky, Martin Hils, and Barnaby Martin, *"On the Scope of the Universal-Algebraic Approach to Constraint Satisfaction"*, *Logical Methods in Computer Science* (**LMCS**), Vol. **8**(3:13) (2012), pp. 1–30, `doi:10.2168/LMCS-8(3:13)2012` (no paywalled journal extension).
  - Landing page: `https://lmcs.episciences.org/674` (`HTTP 200`, `citation_publication_date=2012-09-12`); compiled VoR PDF: `https://lmcs.episciences.org/674/pdf` (SHA-256 `d29db1d438fe405c14dd335059e7840a39ccb132571ea873ba850f0c5f185c71`, 30 pages; independently confirmed byte-identical to `arXiv:0909.5097v6` with identical SHA-256).
  - **Dates verified directly on VoR p. 1:** `Submitted Jan. 17, 2011; Published Sep. 12, 2012`.
  - **License verified directly on VoR p. 30:** Creative Commons Attribution-NoDerivs 2.0 (`CC-BY-ND 2.0`), diamond open access.
  - **Verbatim definitions, Theorem 3.5, and Section 6 Open Question verified:**
    - Direct power, $\mathrm{Pol}^\omega(\mathfrak{A})$, $\mathrm{Pol}(\mathfrak{A})$, $\mathrm{Inv}(F)$, $\langle \mathfrak{A} \rangle_{\mathrm{fo}}$, $\langle \mathfrak{A} \rangle_{\mathrm{pp}}$ (Section 2.1, pp. 4–6; equalities allowed in pp-formulas, $\perp$ pp, universal negative dual to ep).
    - Saturation ($|\mathfrak{A}|$-saturated, p. 5), homomorphism lifting property & Lemma 3.2 ($\kappa = \kappa^\omega$, pp. 7–8), Lemma 3.4 & **Theorem 3.5** (p. 9), **Definition 4.1** (epc, p. 12), Proposition 4.7 (epc for $\mathrm{Th}_{\forall^-}$, p. 14), **Theorem 4.15** & **Proposition 4.17** (model-complete core theory, pp. 17–18), and **Section 6 Open Question** (p. 29) — all verified word-for-word.

---

## Line-by-Line Model-Theoretic & Set-Theoretic Audit (`COUNTEREXAMPLE.md`)

1. **Construction of $\mathfrak{M}_\kappa$ and axiomatization $T_0$ (Section 2):**
   - Finite relational signature $\tau = \{A, \overline{A}, E, \overline{E}, R, \overline{R}, N\}$ (2 unary, 5 binary).
   - Axioms (A1)–(A5) hold in every $\mathfrak{M}_\kappa$ ($\kappa$ infinite). Conversely, in any model $\mathfrak{B} \models T_0$, (A2)–(A3) force every $E$-connected component to be an $\omega$-chain (root in $A$) or a $\mathbb{Z}$-chain (contained in $\overline{A}$); (A1)+(A4) force any component with $\ge 2$ missing $R$-edges to have zero $R$-edges, so $\mathcal{T} = \{\omega_0, \omega_\infty, \mathbb{Z}_0, \mathbb{Z}_1, \mathbb{Z}_\infty\} \cup \{\omega_j : j \ge 1\}$ exhausts all component types; and (A5) forces infinitely many copies of $\omega_0$ and every $\omega_j$ ($j \ge 1$). Completely airtight.
2. **Lemma 1 ($T_0$ is a complete model-complete core theory; epc for $\mathrm{Th}$ & $\mathrm{Th}_{\forall\exists^+}$):**
   - *Core theory:* By (A1), every negated atom (including $\neq$ via $N$) is equivalent modulo $T_0$ to a positive atom, so every homomorphism between models of $T_0$ is an embedding.
   - *Model-completeness (Robinson's Test, Hodges Theorem 8.3.1):* For $\mathfrak{B}_1 \subseteq \mathfrak{B}_2$ models of $T_0$, (A2) forces $B_1$ to be closed under $E$-connected components inside $\mathfrak{B}_2$. Every finite subset $S_\ell$ of a fresh component $K_\ell$ of $\mathfrak{B}_2$ embeds isomorphically into a fresh $\omega_0$ or $\omega_j$ component of $\mathfrak{B}_1$ across all 6 component types (including both $\min(S_\ell) \le 0$ and $\min(S_\ell) > 0$ subcases of $\mathbb{Z}_1$), preserving and reflecting all 7 relations and cross-component non-incidences.
   - *Completeness & epc:* The countable prime model $\mathfrak{M}_{\mathrm{prime}}$ embeds into every model of $T_0$ by (A5), hence elementarily by model-completeness; thus $T_0$ is complete and equals $\mathrm{Th}(\mathfrak{M}_{2^\omega})$. Theorem 4.15 and Proposition 4.17 immediately yield that $\mathfrak{M}_{2^\omega}$ is epc for both $\mathrm{Th}(\mathfrak{M}_{2^\omega})$ and $\mathrm{Th}_{\forall\exists^+}(\mathfrak{M}_{2^\omega})$. Completely airtight.
3. **Lemma 2 (Pure-ZFC saturation & homomorphism lifting, no CH/GCH):**
   - For every infinite cardinal $\kappa$, $|M_\kappa| = \aleph_0 \cdot \aleph_0 \cdot \kappa = \kappa$ in ZFC; for $\kappa = 2^\omega$, $(2^\omega)^\omega = 2^\omega$ in ZFC without CH.
   - Given $B \subseteq M_\kappa$ with $|B| < \kappa$ and $d \in N$ in $\mathfrak{N} \succ \mathfrak{M}_\kappa$: $\mathcal{C}(B)$ is a union of $< \kappa$ connected components of $\mathfrak{M}_\kappa$ (also components of $\mathfrak{N}$). If $d \in \mathcal{C}(B)$ then $d \in M_\kappa$; if $d \notin \mathcal{C}(B)$, its component $K$ of type $\tau_{\mathrm{c}} \in \mathcal{T}$ swaps via an automorphism $\sigma \in \mathrm{Aut}(\mathfrak{N})$ fixing $B$ pointwise with a fresh copy $K' \subseteq M_\kappa \setminus \mathcal{C}(B)$ of $\tau_{\mathrm{c}}$ (which exists because $\mathfrak{M}_\kappa$ has $\kappa > |B|$ copies of $\tau_{\mathrm{c}}$). Thus $\mathfrak{M}_\kappa$ is $\kappa$-saturated in pure ZFC, and Lemma 3.2 gives $\omega$-saturation and the homomorphism lifting property for $\mathfrak{M}_{2^\omega}$. Completely airtight.
4. **Lemma 3 (epc for $\mathrm{Th}_{\forall^-}(\mathfrak{M}_{2^\omega})$):**
   - For any $\mathfrak{B} \models \mathrm{Th}_{\forall^-}(\mathfrak{M}_{2^\omega})$, $h : \mathfrak{M}_{2^\omega} \to \mathfrak{B}$, and pp disjunct $\exists \bar{y}\, \theta(\bar{a}, \bar{y})$ witnessed by $\beta$ in $\mathfrak{B}$: the signed-walk graph $H_\theta$ (identifying $\beta$-equal variables via weight-$0$ edges and weighting $E/R$ edges $+1$) has unique walk displacements (otherwise a closed walk of nonzero displacement yields a positive existential configuration violated by $\mathrm{Th}_{\forall^-}$).
   - Type-I components ($x_i \in K$) map rigidly via $\gamma(w) = s^{\Delta(x_i, w)}(a_i)$, well-defined and consistent across all parameters $x_j \in K$ by $\mathrm{Th}_{\forall^-}$ (using $A$-reachability and $N$-separation).
   - Type-II components embed via $\delta'$ into fresh $\omega_0$, $\omega_{t_0+1}$, or $\omega_\infty$ components according to $|S_{\overline{R}}(K)| \in \{\ge 2, 1, 0\}$.
   - Every atom within Type-II, within/between Type-I (via positive-complement lifting $\overline{\alpha}$ through $h$ and uniqueness of fixed-displacement endpoints in $\mathfrak{M}_{2^\omega}$, including equality/$N$), and between distinct Type-II/other components is verified to hold in $\mathfrak{M}_{2^\omega}$. Completely airtight.
5. **Lemmas 4 & 5 (Finitary preservation vs. non-pp-definability of $P$):**
   - $P(x) := A(x) \wedge (\exists y\, R(x, y) \vee \exists y, z\,(E(x, y) \wedge R(y, z)))$ defines precisely the roots of $\omega_1, \omega_2, \dots, \omega_\infty$.
   - *Lemma 4:* $\mathrm{Pol}^{(0)}(\mathfrak{M}_{2^\omega}) = \emptyset$ (as $N(e, e)$ holds in $\mathfrak{M}_{2^\omega}^0$); for $m \ge 1$ and $a_1, \dots, a_m \in P$, $A$-preservation makes $b = f(a_1, \dots, a_m)$ an $\omega$-root, unique $E$-successors give $f(s^t(\bar{a})) = s^t(b)$ by induction, and pigeonhole over $\{0, \dots, m\}$ finds $t^*$ with $(s^{t^*}(a_i), s^{t^*+1}(a_i)) \in R$ for all $i$, forcing $(s^{t^*}(b), s^{t^*+1}(b)) \in R$ and hence $b \in P$.
   - *Lemma 5:* In $\mathfrak{P} = \mathfrak{M}_{2^\omega}^\omega$, $E^{\mathfrak{P}}$-components partition into $\le 2^\omega$ $\omega$-chains (initial vertex having some $A$-coordinate; mixed $A/\overline{A}$ initial vertices belong to neither $A^{\mathfrak{P}}$ nor $\overline{A}^{\mathfrak{P}}$ and safely map to $\omega$-roots) and $\mathbb{Z}$-chains (all vertices in $\overline{A}^{\mathfrak{P}}$). All four cases of $F$ preserve all 7 relations $\{A, \overline{A}, E, \overline{E}, R, \overline{R}, N\}$ (verified componentwise, with injectivity handling $N$ and cross-component pairs handling $\overline{E}, \overline{R}$). The witness $w^* = (v_1, v_2, v_3, \dots) \in P^\omega$ has $S_{\overline{R}}(K^*) = S_R(K^*) = \emptyset$ (Case 4), so $F(w^*)$ is the root of $\omega_0 \notin P$. By Lemma 3.4, $P \notin \langle \mathfrak{M}_{2^\omega} \rangle_{\mathrm{pp}}$. Completely airtight.
6. **Section 5 Remark (Countable-signature counterpart):** Independently checked and completely valid.

---

## Packaging & Hygiene Audit

- Bare YAML `status: candidate` and `owner: audit-3` preserved intact; `source`, `vor_url`, `license` (`CC-BY-ND 2.0`), `identifiers` all verified exact against the compiled VoR PDF and Episciences landing page.
- Hygiene scan: `0` leaks in `COUNTEREXAMPLE.md` and `verify.py`; only preserved YAML header `owner: audit-3` in `TARGET.md`.
- Relative links only, no `CONTESTED.md`, `0` `__pycache__`, complete and honest `## Scope and Non-Claims` in both `TARGET.md` and `COUNTEREXAMPLE.md`.
- `verify.py` passes strict allowlist `ast_self_audit()` (`ALLOWED_IMPORTS = {"ast", "itertools", "pathlib", "sys"}`) and our independent external AST audit (`EXTERNAL_AST_HITS=0 []`).

---

## Verification Evidence

### 1. Target `verify.py` Execution (Verbatim)
Command:
```bash
/usr/bin/time -p .venv/bin/python -B -W error -u targets/bodirsky-0909.5097-epc-finitary-pol/verify.py
```
Exit code: `0` (`0.13s`, `0` `__pycache__`).
```text
AST_SELF_AUDIT=PASS
SUITE1_OK domain=54 a4_triples=270 |P|=5
SUITE2_OK arities=1..4 tuples_checked=2800 all_have_R_witness=True
SUITE3_OK N2=(dom=256,pairs=65536,comps=156) N3=(dom=1728,pairs=10584,comps=999) witness_in_w0=True
SUITE4_OK cases=13 pair_iso_checks=243
SUITE5_OK scenarios=2 quotient_and_embed_verified=True
SUITE6_OK K=3 prod_dom=125 pair_checks=15625 witness_in_C0=True
ALL_CHECKS_PASSED
real 0.13
user 0.12
sys 0.00
```

### 2. Independent Zero-Shared-Code Clean-Room Verifier (`/tmp/audit_bodirsky.py`)
Independently checks the 4-case injective homomorphism $F$ on all $361^2 = 130{,}321$ ordered pairs of $M^2$ spanning all 6 component types (`w0, w1, w2, winf, Z0, Z1, Zinf`, including `120` mixed $A/\overline{A}$ initial roots and verifying `w*` maps to an $\omega_0$ root), exhaustively verifies Robinson's Test $\mathbb{Z}_1$ embedding on all $2^7 - 1 = 127$ nonempty subsets of $[-3..3]$, verifies finitary pigeonhole across `35,414` tuples up to arity $m = 5$, and runs external AST and hygiene scans.

Verbatim output (`exit 0`, `0.08s`, `0` `__pycache__`):
```text
EXTERNAL_AST_HITS=0 []
HYGIENE TARGET.md: [(5, 'internal', 'audit-3')]
HYGIENE COUNTEREXAMPLE.md: []
HYGIENE verify.py: []
CLEANROOM_PRODUCT_M2_OK |P2|=361 pairs=130321 mixed_roots=120
CLEANROOM_PIGEONHOLE_AND_ROBINSON_Z1_ALL127_OK ph_checked=35414
CLEANROOM_ALL_OK elapsed=0.07s
real 0.08
user 0.08
sys 0.00
```

---

## Gate 3 Handoff Notes

Routed to `watch-2` (independent Gate 3 novelty audit; `watch-4` excluded) and `coordinator`:
- Write `targets/bodirsky-0909.5097-epc-finitary-pol/notes/novelty-gate3-watch-2.md`.
- **Do NOT call OpenAlex** (`429` cooldown until `~04:40Z`); stop cleanly on any HTTP `429`; do not bypass `403`/paywalls/CAPTCHA/DBLP/ECCC; disclose all residuals.
