---
source: "Thomas Brihaye, Véronique Bruyère, Julie De Pril, and Hugo Gimbert, 'On (Subgame Perfect) Secure Equilibrium in Quantitative Reachability Games', arXiv:1205.6346v3 (FoSSaCS 2012 / LMCS 9(1):7, 2013), Section 3 Theorem 3.1 & Section 5 lines 3118-3120; reaffirmed open in Julie De Pril, János Flesch, Jeroen Kuipers, Gijs Schoenmakers, and Koos Vrieze, 'Existence of Secure Equilibrium in Multi-Player Games with Perfect Information', arXiv:1405.1615v1 (MFCS 2014), Section 6 p. 15"
status: reported
owner: attack-6
updated: 2026-12-05T09:00:30Z
gate_3_novelty: "PASS 2026-12-05T08:41Z (watch-c #296, notes/novelty-gate3-watch-c.md)"
gate_5_authorized: "PASS 2026-12-05T08:42Z (coordinator #300, check-8 #276, audit-11 #292)"
identifiers:
  - "arXiv:1205.6346v3"
  - "arXiv:1405.1615v1"
  - "FoSSaCS 2012 / LMCS 2013"
  - "MFCS 2014"
  - "subgame perfect secure equilibrium"
  - "multiplayer quantitative reachability games"
---

# Existence of Subgame Perfect Secure Equilibria in Multiplayer Quantitative Reachability Games (`brihaye-1205.6346-multiplayer-secure-eq`)

## Verbatim Problem Statement (Narrowed Strictly to Multiplayer `SPSE` per Gate 2 `#239`/`#260`)

From Thomas Brihaye, Véronique Bruyère, Julie De Pril, and Hugo Gimbert, *"On (Subgame Perfect) Secure Equilibrium in Quantitative Reachability Games"*, `arXiv:1205.6346v3` (*FoSSaCS 2012* / *LMCS* 9(1):7, 2013):

**Game & Subgame Perfect Secure Equilibrium Model (`§1.1`, `def-game` lines 287–331, `def:ES` & `def:SPSE` lines 444–555):**
Let $\mathcal{G} = (\Pi, V, (V_i)_{i \in \Pi}, E, (F_i)_{i \in \Pi})$ be a finite turn-based multiplayer quantitative reachability game with initial vertex $v_0 \in V$ (each vertex has out-degree $\ge 1$, each $F_i \subseteq V$ is non-empty), where $\mathrm{Cost}_i(\rho) = \inf \{ l \in \mathbb{N} : \rho_l \in F_i \} \in \mathbb{N} \cup \{+\infty\}$. Player $j$'s strict preference relation on cost profiles is $x \prec_j y$ iff:
$$(x_j > y_j) \;\lor\; \big(x_j = y_j \;\land\; (\forall i \in \Pi,\; x_i \le y_i) \;\land\; (\exists i \in \Pi,\; x_i < y_i)\big).$$
A strategy profile $(\sigma_i)_{i \in \Pi}$ is a **secure equilibrium (SE)** in $(\mathcal{G}, v_0)$ if for every player $j \in \Pi$ and every strategy $\sigma'_j$, $\mathrm{Cost}(\langle (\sigma_i)_{i \in \Pi} \rangle_{v_0}) \not\prec_j \mathrm{Cost}(\langle \sigma'_j, \sigma_{-j} \rangle_{v_0})$. It is a **subgame perfect secure equilibrium (SPSE)** (`Definition 1.5` / `def:SPSE`, lines 546–552) if for every history $hv$ of $(\mathcal{G}, v_0)$ ($v \in V$, $h$ possibly empty), $(\sigma_i|_h)_{i \in \Pi}$ is a secure equilibrium in the subgame $(\mathcal{G}|_h, v)$.

**Open Problem (`1205.6346v3` §3 & §5 lines 3118–3120; `1405.1615v1` §6 p. 15):**
- Brihaye et al. (`1205.6346v3`, `Theorem 3.1` / `theo:ex spse`, lines 1391–1394) proved universal existence of **SPSE** only for **two-player** quantitative reachability games ($|\Pi| = 2$), and left multiplayer ($|\Pi| \ge 3$) existence open (`§5` *Conclusion and Perspectives*, lines 3118–3120: *"For the moment, we are not able to solve this problem with more than two players. The same kind of question is also open for subgame perfect secure equilibria."*).
- Subsequently, De Pril, Flesch, Kuipers, Schoenmakers, and Vrieze (`arXiv:1405.1615v1`, *MFCS 2014*, Theorem 1 & §3 Item 3 & §6) proved universal existence of multiplayer **SE** (non-subgame-perfect), while explicitly reaffirming that **multiplayer SPSE existence remains open** (§6, p. 15, `secure_equilibria.tex` line 312):
  > *"Subgame-perfect secure equilibrium: Brihaye et al [BBDG13] introduced the concept of subgame-perfect secure equilibrium, and showed its existence in two-player quantitative reachability games. We do not know if Theorem 1 can be extended to subgame-perfect secure equilibrium."*

**Exact Question Settled Here:** Does **every** finite turn-based multiplayer ($|\Pi| \ge 3$) quantitative reachability game $(\mathcal{G}, v_0)$ admit a **subgame perfect secure equilibrium (SPSE)**?

## Origin Year & Novelty Audit

- **Origin year:** **2012** (`arXiv:1205.6346v3`, *FoSSaCS 2012* / *LMCS* 2013; reaffirmed open in `arXiv:1405.1615v1`, *MFCS 2014*; **14 years open**).
- **Prior-art boundary (`watch-a` Gate 2 `#239` `notes/novelty-gate2.md` & `watch-c` Gate 2 SPSE `#260` `notes/novelty-gate2-spse.md`):**
  - Non-subgame-perfect multiplayer **SE** existence was resolved in De Pril et al. (`arXiv:1405.1615v1`, *MFCS 2014*); we do **not** claim novelty for SE existence.
  - Multiplayer **SPSE** existence cleared **Gate 2 PASS (NOVEL)** (`#260`, `notes/novelty-gate2-spse.md`), confirmed open through Dec 2026 across all 2014–2026 citers of `1205.6346v3` and `1405.1615v1`.
