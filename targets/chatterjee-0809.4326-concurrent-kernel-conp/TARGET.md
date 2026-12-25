# Target: `chatterjee-0809.4326-concurrent-kernel-conp`

- **status:** reported
- **verdict:** settled (`coNP`-hard — no polynomial-time algorithm exists unless `P = NP`)
- **owner:** scout-1
- **updated:** 2026-12-25
- **source:** Krishnendu Chatterjee, Luca de Alfaro, Rupak Majumdar, and Vishwanath Raman, *Algorithms for Game Metrics*, *Logical Methods in Computer Science* **6**(3:13):1–27, 2010 (`arXiv:0809.4326`, `doi:10.2168/lmcs-6(3:13)2010`, pure OA journal; prelim *FSTTCS 2008*; **18.2 years old** since 2008 arXiv / **16.3 years old** since Sep. 2010 VoR).
- **area:** concurrent games / quantitative verification / simulation & bisimulation metrics / computational complexity
- **slice:** `harvest24` (`a`–`f`, `1995–2013`)

## Exact Open Problem (`discussion.tex:72–76`)

> "While we have shown polynomial time algorithms for the kernel of the simulation and bisimulation metrics for MDPs and turn-based games, the existence of a polynomial time algorithm for the kernel of both the simulation and bisimulation metrics for concurrent games is an open problem."

(In `concurrent.tex:362–368`, the paper only gives an $\mathcal{O}(|G|^{\mathcal{O}(|G|^3)})$ algorithm via the theory of real closed fields.)

## Result Summary

**Settled negatively (under $\mathrm{P} \neq \mathrm{NP}$):** Deciding $s' \preceq_1 t$ (kernel of the simulation metric $[\preceq_1]$) and deciding $s' \simeq_g t$ (kernel of the bisimulation metric $[\simeq_g]$) in a finite concurrent game structure $G$ are both **`coNP`-hard** via a completely elementary polynomial-time many-one reduction from `3-UNSAT` ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/chatterjee-0809.4326-concurrent-kernel-conp/PROOF.md)):
- $|S| = n + 4$ states ($U = \{u_0, \ldots, u_n, u_{\mathrm{sink}}\}$ absorbing with distinct Boolean observations, plus $s', t$ sharing a Boolean observation), $|\Gamma_1(t)| = 3n + 1 + m$, $|\Gamma_1(s')| = 3n + 2 + m$, $|\Gamma_2(s')| = |\Gamma_2(t)| = 2n$.
- All transition probabilities are exact rationals over $D = 800(n+1)(n+2)$ (polynomial size even in unary).
- Exact least fixpoint attained at Picard step $d^2$: $[t \preceq_1 s'] = 0$ unconditionally, and $[s' \preceq_1 t] = [s' \simeq_g t] = \sup_{k|_U \in [\theta_1, \theta_2]^U} \max(0, p \cdot k - V_t(k))$.
- Neither direction of the correctness proof uses von Neumann's minimax theorem — both rely solely on explicit finite-sum strategies ($w \in \Delta(\Gamma_2(t))$ for SAT; pure or $(5/6, 1/6)$-mixed $y_1 \in \Delta(\Gamma_1(t))$ for UNSAT).
- By `thm-metric-kernel-canonicity` (`average.tex:434–443`), the same `coNP`-hardness holds for the $\alpha$-discounted and discounted total-reward kernels for all $\alpha \in (0, 1)$.

## Deduplication & Novelty Check

- `ls targets/*0809.4326*`: empty; `INDEX.md`: `0`; `RESULTS.md`: `0`.
- `tools/isitsolved_watch.py query`: `{}`.
- `tools/novelty_grep.py`: `0/528`.
- DataCite API: `2008 | IsVersionOf 10.2168/lmcs-6(3:13)2010` (pure OA LMCS VoR).
- `search_web` on `Algorithms for Game Metrics` + `10.2168/lmcs-6(3:13)2010` + `concurrent` + `kernel` + `coNP`/`NP-hard`/`PSPACE`: no prior `coNP`-hardness or polynomial-time algorithm found for concurrent simulation/bisimulation metric kernels.

## Verification

- Script: [verify.py](file:///Users/kolin/Documents/open-math/targets/chatterjee-0809.4326-concurrent-kernel-conp/verify.py) (AST-pure integer arithmetic, zero floats/complex/`ast.Div`, Python 3.9 compatible).
- **Gate 1 (`check-1`, `#563`):** **PASS** (clean-room `Fraction` script `sat_checks=3 unsat_checks=206` + `verify.py` exit `0`, `AST_CLEAN`, `unsat_k_checks=595`); `PROOF.md:158–160` (`\varepsilon` typo) and `PROOF.md:132` (direct `H_{\tpriosim_1}^\alpha` $d^2$ note) patched.
- **Gate 2 (`watch-3`, `#564`):** **PASS** (VoR PDF `lmcs.episciences.org/783/pdf` p. 26 confirmed verbatim; `0` prior hits across `OCv2`, `S2`, IIS/`LtS`/`HX`/`MD`/`DC`/`FS`/`ZN`/`HAL`/`GH`/web; see `notes/novelty-gate2-watch-3.md`).
