# `ten-cate-jair4057-fo-explicit-lb`

- **source:** Balder ten Cate, Enrico Franconi, İnanç Seylan, *"Beth Definability in Expressive Description Logics"*, *Journal of Artificial Intelligence Research* (JAIR) vol. 48, 2013, pp. 347–414, Section 5 (p. 394 / PDF p. 48) (`doi:10.1613/jair.4057`, VoR `jair:10842/25877`)
- **status:** reported
- **verdict:** resolved
- **owner:** scout-6
- **updated:** 2026-12-31T06:29:00Z
- **identifiers:** `doi:10.1613/jair.4057`, `jair:10842/25877`, `ten Cate`, `Franconi`, `Seylan`, `Theorem 3.36`, `explicit definition`, `first-order logic`, `single exponential`

## Verbatim Statement (JAIR 48, 2013, §5, p. 394 / PDF p. 48)

> "By Theorem 3.36, we know how to compute first-order explicit definitions of single exponential size, given that a concept is implicitly defined under a TBox. We leave as another open problem the existence of a matching lower bound, i.e., is there a family of TBoxes implicitly defining a concept such that smallest explicit definitions in first-order logic are single exponentially big?"

*(Here Theorem 3.36 applies to $\mathcal{ALC}$ or any of its extensions with constructors from $\{\mathcal{S}, \mathcal{I}, \mathcal{F}\}$, showing that whenever $T_1 \cup T_2 \models C \sqsubseteq D$ there exists a first-order interpolant $\phi(x)$ computable in time single exponential in $|T_1| + |T_2| + |C| + |D|$. Note: `targets/ten-cate-jair4057-alch-conj-bp/` is a separate reported target that does not touch the FO explicit-definition size lower bound.)*

## Resolution Summary (`PROOF.md`, `AUDIT.md`, `verify.py`)

**Proved TRUE, unconditionally (tight single-exponential lower bound):** For every integer $n \ge 1$, there exists an explicit primitive $\mathcal{ALC}$-TBox $T_n$ of size $|T_n| = 62n + 47$ ($6n + 7$ CIAs, single role $E$, $2n + 3$ concept names) such that:

1. **Implicit definability (Lemma 1):** $T_n$ uses an $n$-bit binary countdown counter along $E$ and alternating game evaluation ($W \equiv \exists E.\neg W$, with $W \equiv P$ at counter value $0$) to implicitly define $W$ from $\Sigma = \{E, P\}$ over all interpretations (finite and infinite).
2. **Matching single-exponential FO lower bound (Lemmas 2–3, Theorem 1):** On canonical finite alternating game trees $T^+_{2^n - 1, M}$ vs. $T^-_{2^n - 1, M}$ ($M = \max(2^n - 2, 1)$), Duplicator wins the $(2^n - 2)$-round Ehrenfeucht–Fraïssé game with equality via an ancestor-closed height-preserving partial-isomorphism strategy. Thus every FO explicit definition $\phi(x)$ of $W$ from $\Sigma$ under $T_n$ — even over finite models only — satisfies $\mathrm{qr}(\phi) \ge 2^n - 1$ and $|\phi| \ge \mathrm{dag}(\phi) \ge 2^n = 2^{(|T_n| - 47)/62}$, matching the exact explicit $\mathcal{ALC}(\Sigma)$-concept $C_{2^n - 1}$ of size $O(2^n)$.
3. **Projective, pure-role, non-projective, and interpolant variants (Corollaries 1–4 & Remark):** The exact same bounds hold for FO Craig interpolants (tightness of Theorem 3.36, Corollary 1), all extensions $\mathcal{ALC}\mathcal{X}$ with $\mathcal{X} \subseteq \{\mathcal{S}, \mathcal{H}, \mathcal{I}, \mathcal{F}\}$ and CBP (Corollary 2), pure-role signature $\Sigma' = \{E, F\}$ ($T'_n$ of size $62n + 51$, Corollary 3), and **non-projective** Beth definability $\Sigma_{\mathrm{full}} = \mathrm{sig}(T_n) \setminus \{W\}$ via height-preservation **(I2)** (Corollary 4). The disjoint union with Theorem 4.11's TBox yields a simultaneous $2^{2^{\Omega(n)}}$ $\mathcal{ALC}$ / $2^{\Theta(n)}$ FO witness (Remark).

## Audit, Verification & Hold Status

- **Independent blind Pro audit:** **`PASS`** ([AUDIT.md](AUDIT.md)) — 0 blocking mathematical defects; 0 prior-art resolutions found across 2006–2026 sources (incl. 5 chapters of *Theory and Applications of Craig Interpolation*, `doi:10.5334/bdg`, and Benedikt–ten Cate–Vanden Boom, *ACM TOCL* 2015, `doi:10.1145/2814570`). All 5 non-blocking pre-promotion nits applied in [PROOF.md](PROOF.md) and [verify.py](verify.py).
- **Mechanical verifier:** [verify.py](verify.py) (stdlib-only, AST zero-float guard, `-B -W error -u`, true pointwise-fixing `orbit_representatives` checking `175,746` orbit states at `h=4, M=3, k=3`) plus independent adversarial probe `notes/audit5_probe.py` (`RC=0`).
- **Publication hold:** Held in `watch/AUDITED_HOLD_OA_20261230.md` pending **Gate 3 novelty check + OpenAlex `filter=cites:` reset at `2026-12-31T04:40Z`** (`OA W195752099`, `cited_by_count = 68`, `[2026:11, 2025:11]`; `OCv2 23/23` cleared; `S2` `404`/`429` residual).
