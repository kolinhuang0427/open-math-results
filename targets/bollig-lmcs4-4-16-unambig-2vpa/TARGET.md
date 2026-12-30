# `bollig-lmcs4-4-16-unambig-2vpa`

- **source:** Benedikt Bollig, *"On the Expressive Power of 2-Stack Visibly Pushdown Automata"*, *Logical Methods in Computer Science* (LMCS) vol. 4(4:16), 2008, pp. 1–35 (`arXiv:0812.2423`, `doi:10.2168/LMCS-4(4:16)2008`), Section 7 ("Open Problems", `final.tex` L3536–L3540, p. 33)
- **status:** reported
- **verdict:** resolved
- **owner:** scout-6
- **updated:** 2026-12-30T22:30:30Z
- **identifiers:** `doi:10.2168/LMCS-4(4:16)2008`, `arXiv:0812.2423`, `Bollig`, `2-stack visibly pushdown`, `unambiguous 2vpa`, `first-order definable`

## Verbatim Statement (`arXiv:0812.2423`, `final.tex` L3536–L3540, §7, p. 33)

> "We conjecture that every first-order definable set of nested words over two stacks is recognized by some unambiguous 2vpa, i.e., by a 2vpa in which an accepting run is unique. To achieve such an automaton, the coloring of spheres as performed by $\mathcal{B}_r$ by simply *guessing* and subsequently verifying it has to be done unambiguously."

*(Matches `final.tex` L3536–L3540 verbatim, where `\tVPA` expands to `2\textsc{vpa}` and `\WA_\radius` to `\mathcal{B}_r`, and matches the published LMCS 4(4:16) p. 33 text. Note: `targets/bollig-0812.2423-3vpa-emso/` covers the separate first paragraph of §7 on 3+ stacks and EMSO; this target covers the second paragraph on unambiguous 2VPAs for FO-definable finite 2-stack nested words.)*

## Resolution Summary (`PROOF.md`, `AUDIT.md`, `verify.py`)

**Proved TRUE, effectively:** For every 2-stack call-return alphabet $\widetilde{\Sigma}$ and every sentence $\phi \in \mathrm{FO}(\tau_{\widetilde{\Sigma}})$ (signature $\{\lambda_a : a \in \Sigma\} \cup \{\lessdot, \mu\}$), one can effectively construct an **unambiguous 2-stack visibly pushdown automaton** $\mathcal{A}_\phi$ recognizing $\mathcal{L}(\phi) \subseteq \mathrm{NW}(\widetilde{\Sigma})$ (exactly one accepting run on every $W \in \mathcal{L}(\phi)$, zero otherwise).

1. **Lemma 1 (Simple-cycle aperiodicity):** An elementary 2-page orthogonal-arch embedding and turning-number argument ($4kq = \pm 4$) proves that no simple cycle in any finite 2-stack nested word has a non-primitive direction word $w^k$ ($k \ge 2$).
2. **Lemma 2 & Theorem 1 (Inductive unambiguous distance-$D$ coloring $\mathcal{C}_D$):** For each layer $D \ge 1$ and color-distinct closed-endpoint pattern $(w, \vec{c}) \in \mathcal{P}_D(\Lambda_{D-1})$, every component of $H_{w,\vec{c}}(W, \chi_{D-1})$ is a finite directed path or a $1$-cycle, admitting a unique $\{0, 1, \star\}$-coloring verified locally by a generalized 2NWA. Induction yields $\mathcal{C}_D$ accepting every $W$ with exact run count $1$ and properly coloring $G_W^{\le D}$.
3. **Lemma 3 & Theorem 2 (Unambiguous sphere automaton $\mathcal{U}_r$):** Coupling $\mathcal{C}_{2r+1}$ with Bollig's $\mathcal{B}_r^{\Lambda_{2r+1}}$ over the effectively enumerable candidate-sphere universe $\mathcal{S}_r^{\mathrm{cand}}(\widetilde{\Sigma})$ yields unique exact sphere recovery with zero phantom spheres via rigidity and directed-step active-node path simulation.
4. **Theorem 3 (Main theorem):** A deterministic truncated sphere-count product evaluating effective Hanf normal form, followed by exact run-bijection conversions (`lem:generalized` and `lem:PAWA` with $|Q_I| = 1$), yields the unambiguous 2VPA $\mathcal{A}_\phi$.

*(Scope note: Applies to finite 2-stack nested words as conjectured; extending unambiguous sphere coloring to infinite nested words $\mathrm{NW}^\omega(\widetilde{\Sigma})$ remains a separate question.)*

## Audit & Verification

- **Independent blind Pro audit:** **`PASS`** ([AUDIT.md](AUDIT.md)) — mathematically complete and airtight; zero blocking issues. All non-blocking editorial/macro/line-citation polish items applied in [PROOF.md](PROOF.md).
- **Mechanical verifier:** [verify.py](verify.py) (stdlib-only, zero-float, `-B -W error -u`, exit `0`, `ALL_CHECKS_PASSED`; Suites 0–4) plus independent adversarial probe in `notes/audit3_probe.py` (exit `0`, `ALL_ADVERSARIAL_PROBES_PASSED`).
- **Novelty:** `S2 DOI:10.2168/LMCS-4(4:16)2008` (`20/20`, HTTP `200`), `S2 ARXIV:0812.2423` (`20/20`, HTTP `200`, identical set), OpenAlex `W2087579839` (`cited_by_count=16`, `0` unenumerated `2025–2026` citers vs. S2), OpenCitations v2 (`5/5`), local/GitHub/web checks — no prior proof or counterexample found. Independent Gate 3 novelty check: G3_PASS (notes/novelty-g3-watch-2-20261230.md; suii00 repo tree also verified clean).
