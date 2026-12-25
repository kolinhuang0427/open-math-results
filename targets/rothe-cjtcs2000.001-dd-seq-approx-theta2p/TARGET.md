---
source: "doi:10.4086/cjtcs.2000.001 (CJTCS 2000, Art. 1, pp. 1–16)"
status: reported
owner: scout-4
updated: "2026-12-25T09:30:01Z"
identifiers:
  - "doi:10.4086/cjtcs.2000.001"
---

# $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-Completeness of Constant-Factor Approximation Recognition for Decreasing-Degree Sequential Coloring (Rothe 2000 Open Question, All Rational $r > 1$)

- **Paper:** Jörg Rothe, *"Heuristics versus Completeness for Graph Coloring"* (`contents.html` title: *"in Graph Coloring"*), *Chicago Journal of Theoretical Computer Science* **2000**, Art. 1, pp. 1–16 (18 PDF pp. incl. `i–ii` front matter; published Feb. 29, 2000; **26.8 years old**; pure OA, copyright 1999 MIT Press / CJTCS, zero paywalled journal extension; `doi:10.4086/cjtcs.2000.001`).

## Verbatim Open Question (`cj00-01.pdf` numbered p. 14 / PDF p. 16; `cj00-01.tex` L1203–1220)

> *What about the recognition problem for **approximating** $\chi(G)$ within a fixed factor $r \geq 1$ ($r$ rational) of optimal? As mentioned in the introduction, these questions were successfully resolved [HR98] for the case of approximating the independence number with respect to the minimum-degree greedy heuristic. However, lower bounds for graph coloring problems in general tend to be harder to achieve than those for independent set problems. (But note that $\mathrm{P}^{\mathrm{NP}}_{\parallel}$ also is an upper bound for these chromatic number problems—just like $\mathrm{P}^{\mathrm{NP}}_{\parallel}$ is an upper bound for the independence number problems.)*

For any fixed rational $r = p/q > 1$ (with integers $p > q \ge 1$, $\gcd(p, q) = 1$) and Rothe's flagship heuristic `DD-SEQ` (decreasing-degree sequential coloring with existential nondeterministic tie-breaking, §3, numbered pp. 4–5 = PDF pp. 6–7), define:
$$\mathrm{DD\text{-}SEQ\text{-}}r\mathrm{\text{-}APPROX} = \{ G : G \text{ is a finite simple undirected graph and } \mathrm{dd}(G) \le r \cdot \chi(G) \},$$
where $\mathrm{dd}(G) = \min_{\pi \in \mathrm{DD}(G)} |\mathrm{SEQ}(G, \pi)|$ (with $\chi(\emptyset) = \mathrm{dd}(\emptyset) = 0$).

## Answer: **$\mathrm{P}^{\mathrm{NP}}_{\parallel}$-Complete ($\Theta_2^p$-Complete) for Every Fixed Rational $r > 1$**

Together with the companion exact case $r = 1$ (`targets/rothe-cjtcs2000.001-dd-seq-exact-color/`), this completely resolves Rothe's open question for `DD-SEQ` across **all** fixed rational $r \ge 1$ under existential tie-breaking.

See [PROOF.md](PROOF.md) for the complete, self-contained proof:
1. **Membership ($\in \mathrm{P}^{\mathrm{NP}}_{\parallel}$):** $2|V(G)|$ parallel $\mathrm{NP}$ queries recover $\chi(G)$ and $\mathrm{dd}(G)$; accept iff $q \cdot \mathrm{dd}(G) \le p \cdot \chi(G)$.
2. **Exact $3/2$-Amplification Gadget $D_3(G)$ (Lemma 3):** On $V(G) \times \{1, 2, 3\} \times \{a, b\}$ with induced copies of $G$ on each slice $G_{i, c}$ and all edges between $G_{i, c}$ and $G_{j, c'}$ whenever $i \neq j$ and $c \neq c'$, padded by pendant degree-$1$ leaves to enforce $\deg(G_{1, *}) > \deg(G_{2, *}) > \deg(G_{3, *}) > 1$ while preserving internal degree order in each copy:
   $$\chi(D_3(G)) = 2\chi(G) \qquad \text{and} \qquad \mathrm{dd}(D_3(G)) = 3\,\mathrm{dd}(G)$$
   (exact equality, with **no** slack, proved via a 4-line gap-free interval counting argument on $V_1 \cup V_2$ and the order-isomorphism $(\mathbb{Z}_{\ge 1} \setminus F, <) \cong (\mathbb{Z}_{\ge 1}, <)$). Iterating $k$ times yields $\chi(D_3^{\circ k}(G)) = 2^k \chi(G)$ and $\mathrm{dd}(D_3^{\circ k}(G)) = 3^k \mathrm{dd}(G)$ in polynomial time for any fixed constant $k \ge 1$.
3. **Degree-Separated Join $G_1 \triangleright G_2$ (Lemma 2):** Adding pendant leaves to every vertex of $G_1$ in $G_1 \oplus G_2$ forces all of $G_1$ before $G_2$, giving exact additivity $\chi(G_1 \triangleright G_2) = \chi(G_1) + \chi(G_2)$ and $\mathrm{dd}(G_1 \triangleright G_2) = \mathrm{dd}(G_1) + \mathrm{dd}(G_2)$.
4. **Rational Ratio Matching & Reduction:** Given fixed $r = p/q > 1$, pick minimal $k \ge 1$ with $q \cdot 3^k \ge p \cdot 2^k$, and set $M = 3^k - 2^k \ge 1$, $a = p - q \ge 1$, $b = q \cdot 3^k - p \cdot 2^k \ge 0$, and $s = \lfloor 2p/q \rfloor + 1 \ge 3$. From monotone 3-CNF formulas $(\varphi_1, \dots, \varphi_{2d})$ (Wagner's Lemma), form $B_0 = \bigoplus F_{2j-1}$ ($X = \chi(B_0) \ge 3$), $A_0 = \bigoplus F_{2j}$ ($Y = \chi(A_0) \in \{X, X+1\}$, $Y - X = t \bmod 2$), equalize $B_0$ to $B_0^{\mathrm{eq}}$ ($\chi = \mathrm{dd} = X$), set
   $$B_0^{\mathrm{bad}} = C_s^{\mathrm{forc}} \triangleright (D_3^{\circ k}(B_0^{\mathrm{eq}}))^{\triangleright a} \triangleright (B_0^{\mathrm{eq}})^{\triangleright b}$$
   ($\chi = qMX + 2$, $\mathrm{dd} = pMX + s$, where $C_s = K_{s, s} - M_s$ is the $2s$-vertex crown graph with strict leaf-enforced degree tiers), set $A_0^{\mathrm{good}} = (A_0^{\oplus qM} \oplus K_2)^{\mathrm{eq}}$ ($\chi = \mathrm{dd} = qMY + 2$), and output $H = B_0^{\mathrm{bad}} \sqcup A_0^{\mathrm{good}}$. Then $q \cdot \mathrm{dd}(H) \le p \cdot \chi(H) \iff t$ is odd.

*(Scope note: Covers all fixed rational $r > 1$ for `DD-SEQ` under existential tie-breaking; companion folder `rothe-cjtcs2000.001-dd-seq-exact-color` covers $r = 1$. Does not claim `SL-SEQ`, `DD-SEQINT_i`, `WOOD`, or universal/fixed tie-breaking.)*

## Pre-`mkdir` Dedup & Novelty Note (`2026-12-24T10:49Z`)

- Local dedup: distinct open problem (rational $r > 1$) from sibling `rothe-cjtcs2000.001-dd-seq-exact-color` ($r = 1$); zero collisions elsewhere in `targets/`, `INDEX.md`, `RESULTS.md`.
- Same source paper `doi:10.4086/cjtcs.2000.001` already Gate-2 audited by `watch-3` (`#1056`) for sibling `r = 1`.
- **Gate 2 PASS (`watch-1`, `#1083`, `2026-12-24T10:49:12Z`; `watch-1` excl. from G3):** VoR `cj00-01.pdf` (`18` PDF pp., numbered p. 14) verified verbatim; `OCv2 = 1/1` (GRRW'10 Ch. 7, paywalled residual), `CR = 200` (blank title), `S2 404/429` stopped, `OA` (`$0` until `2026-12-25T04:40Z`); `arXiv au:rothe` 4 entries cleared distinct; 7 registries + 10 web queries clean (`HRS'06` *RAIRO-TIA* is Vertex Cover, not coloring). Residuals: variant-title OA/S2 re-check + GRRW'10 Ch. 7. Receipt: `notes/novelty-gate2-watch-1.md`.
- **Gate 1 PASS (`check-1`, `#1086`, `2026-12-24`):** Zero blocking defects; clean-room verifier `check_rothe00_approx.py` exit `0` (`CLEANROOM_ROTHE00_APPROX_ALL_OK`); `verify.py` AST-clean exit `0`. Both minor nits (`Δ(G) >= 2` in `PROOF.md:128` & unused `pi_bad`/`pi_worse` in `verify.py`) patched. Receipt: `notes/check-check-1.md`.

## Verification

- Script: [verify.py](verify.py) (pure exact integer/set arithmetic, AST-clean, zero floats/divs).
- Command: `.venv/bin/python -B -W error -u targets/rothe-cjtcs2000.001-dd-seq-approx-theta2p/verify.py` (exit `0`).
- Output:
  - `AST_CLEAN_OK`
  - `LEMMA1_FORB_ISOMORPHISM_OK`
  - `LEMMA2_ORDERED_JOIN_OK`
  - `LEMMA3_D3_AMPLIFIER_OK bases=4 asym_p6=64 intervals=d2..5`
  - `LEMMA5_CROWN_AND_D3_ITER2_OK s=3..5 d3_iter2_dd=18`
  - `RATIONAL_RATIOS_OK count=9 e2e_3_2_t=0..2`
  - `ALL_CHECKS_PASSED`
