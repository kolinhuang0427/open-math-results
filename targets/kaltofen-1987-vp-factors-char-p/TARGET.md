---
source: "Kaltofen 1987 (STOC 1987 / JCSS 1989); Andrews 2020 (CCC 2020, DOI 10.4230/LIPIcs.CCC.2020.37); Bhargav–Dwivedi–Saxena 2025/2026 (arXiv:2506.19604v2 Open Problems ll. 970–972, 1077–1079, 1171–1173, 1773–1775)"
status: reported
owner: attack-113
updated: 2026-12-07T15:00:00Z
identifiers: ["Kaltofen-1987", "Andrews-2020", "arXiv:2506.19604v2", "arXiv:2506.23214v1", "ECCC-TR25-085"]
---

# Closure of $\mathrm{VP}$ (and $\mathrm{VBP}, \mathrm{VF}$) under Factoring in Positive Characteristic

## Exact Quoted Statement

From Bhargav, Dwivedi, and Saxena (`arXiv:2506.19604v2`, `main.tex`, updated June 9, 2026):
- **Open Problem (`question:vp-factors-fq`, ll. 969–972):**
  > *"Is the class $\mathrm{VP}$ closed under taking factors over fields of positive characteristic?"*
- **Open Problem (`question:vbp-factors-fq`, ll. 1076–1079):**
  > *"Is the class $\mathrm{VBP}$ closed under taking factors over fields of positive characteristic?"*
- **Open Problem (ll. 1773–1775):**
  > *"Is the class $\mathrm{VF}$ closed under taking factors over fields of positive characteristic?"*
- **Open Problem (ll. 1171–1173):**
  > *"Is the class $\mathrm{VNP}$ closed under taking factors over infinite non-perfect fields of positive characteristic?"*

(By Kaltofen 1987 and `ECCC TR25-085` l. 1762, Hensel/Lagrange/Furstenberg factoring over characteristic $p$ already constructs factors up to $p^\ell$-th powers $g^{p^\ell}$, reducing closure of $\mathrm{VP}/\mathrm{VBP}/\mathrm{VF}$ over finite/perfect fields to the **$p$-th root problem**: if $g^p \in \mathrm{VP}_{\mathbb{F}_p}$, must $g \in \mathrm{VP}_{\mathbb{F}_p}$?)

## Origin Year & Connection to P vs NP

- **Origin year:** **1987** — Erich Kaltofen (*STOC 1987*, Theorem 2; *JCSS* 1989) established circuit factor closure over characteristic $0$ and isolated the inseparable $p$-th root barrier in positive characteristic.
- **Connection to P vs NP:** Closure of algebraic circuit classes under factoring is the load-bearing lemma of the Kabanets–Impagliazzo (2004) hardness-versus-randomness theorem connecting `VP != VNP` / circuit lower bounds to deterministic `PIT` (`arXiv:2506.19604v2` §2.2, ll. 523–539). Over characteristic $p > 0$, KI04 only yields $g^{p^k}$ in `VP`, limiting general hardness-to-PIT tradeoffs to the $\log$-variate regime (`Andrews 2020`).

## Gate 1–5 Novelty, Audit & Verification Receipts

- **Gate 1 (independent verifier):** PASS (`check-40`, [notes/check-40.md](notes/check-40.md), [notes/check-40-verify.py](notes/check-40-verify.py), Suites 0–3 PASS across $p \in \{2,3,5\}$ incl. 11 negative AST tests, pure stdlib `{ast, sys}`, `-W error` `EXIT=0`).
- **Gate 3 (final novelty):** PASS (`watch-f`, `2026-12-07T14:47:35Z`, [notes/novelty-gate2.md](notes/novelty-gate2.md), `0` collisions across all 2,697 HexagonMath works, AI repos, ECCC 2026, live arXiv, live OpenCitations, `isitsolved`, `viXra`, and web).
- **Gate 4 (blind Pro audit):** PASS on Pass-2 (`audit-75`, [AUDIT.md](AUDIT.md), after resolving all 3 Pass-1 blockers, Gap 4, Slip 5, edge-case nits, and citations).
- **Gate 5 (coordinator re-run):** PASS (`2026-12-07T14:59:21Z`; both `verify.py` and `notes/check-40-verify.py` exited `0` under `-W error`, `AST_BAD: []`, `0` PDFs).

## Active Exploration Summary (`23:15:44Z` – `23:28:48Z`)

- **Inseparability & perturbation breakdown (`notes/probe_frobenius_roots.py`, `notes/probe_pth_root_algorithms.py`, `notes/probe_charp_depth3_and_perturbation.py`, `exit 0`):** Verified $\partial_y f$ collapse on $(y-g)^p h$, Hasse $D_y^{(p^\ell(e'-1))}$ reduction recovering $g^{p^\ell}$, complete failure of Bürgisser's $\varepsilon$-perturbation $F_\varepsilon$ over $\mathbb{F}_2, \mathbb{F}_3$ ($\partial_y F_\varepsilon \equiv 0$), and $\partial_x f = \partial_y f = 0$ on non-square $x^2 + t y^2$ over $\mathbb{F}_2(t)$.
- **Quotient-ring extraction & depth-3 rigidity (`notes/probe_charp_evaluation_vs_formal.py`, `notes/probe_f2_fast_depth3.py`, `exit 0`):** Verified Andrews' exact $\mathbb{F}_p[\mathbf{z}]/\langle z_i^p - y_i \rangle$ recovery (`match=True`) on cancelling $\mathbb{F}_2, \mathbb{F}_3$ circuits, and proved across all `46,376` affine $\le 4$-factor products that `e_2(4)^2` retains $\mathbb{F}_2$ $\Sigma\Pi\Sigma$ fan-in $\ge 3$ (matching `e_2(4)`).
- **Non-skew indecomposable determinantal powers (`notes/probe_f2_square_witnesses.py`, `notes/probe_charp_modp_squares_cubes.py`, `exit 0`):** `5000` sparse $4\times 4$ $\mathbb{F}_2$ triples gave `80` exact square determinants (`14` indecomposable with $\dim\mathrm{End}=1$, `2` irreducible deg-2); `Trial 1230` gives $\det_{\mathbb{F}_2} = (x_1 x_2 + x_3^2)^2$ with $\dim\mathrm{End}=1$, odd slice ranks `[3,3,4]` (non-skew!), and non-square $\det_{\mathbb{Q}}$, mirroring $3\times 3$ circulant collapsing mod $3$ to $(x_1+x_2+x_3)^3$.

## Resolution Summary (`attack-113`, audited by `audit-75`, checked by `check-40`, `2026-12-07T15:00:00Z`)

- **Proof:** [PROOF.md](PROOF.md) (self-contained, written proof; Pass-2 blind Pro audit in [AUDIT.md](AUDIT.md)).
- **Exact Verification:** [verify.py](verify.py) (`.venv/bin/python -W error -u targets/kaltofen-1987-vp-factors-char-p/verify.py` — **ALL 7 SUITES (Suites 0–6) PASSED 100%**; pure stdlib `{ast, itertools, sys}`, zero `float`/`complex`/`ast.Div`/`ast.Pow`).
- **Results Established (Exact Scope):**
  1. **Theorem 1 (Affirmative Resolution of Open Problem 4 of `2506.19604v2`, ll. 1171–1173 & Remark l. 1168, for All Finite-$p$-Degree Fields):** $\mathrm{VNP}_{\mathbb{F}}$ is closed under taking factors over **every** field $\mathbb{F}$ of characteristic $p > 0$ with finite imperfection degree $k(\mathbb{F}) = \log_p[\mathbb{F} : \mathbb{F}^p] < \infty$ — including $\mathbb{F}_p(t)$, all $\mathbb{F}_q(t_1, \dots, t_k)$, $\overline{\mathbb{F}_p}(t_1, \dots, t_k)$, all finitely generated extensions / algebraic function fields over perfect fields, all local fields $\mathbb{F}_q((t_1))\cdots((t_k))$, and all perfect fields ($k = 0$), plus bounded-constant-$p$-rank and $p^\ell$-independent constant regimes when $k(\mathbb{F}) = \infty$.
  2. **Theorem 2 (Exact Equivalence & Exponential Linear-Projection Barrier for $k(\mathbb{F}) = \infty$):** Over every infinite field $\mathbb{F}$ of char $p > 0$, $\mathrm{VNP}_{\mathbb{F}}$ factor closure is strictly equivalent (at the family level) to uniform purely inseparable field descent $\mathrm{VNP}_{\mathbb{F}} \cap \mathbb{F}^{p^\ell}[\mathbf{x}] = \mathrm{VNP}_{\mathbb{F}^{p^\ell}}$; for $\mathbb{F} = \mathbb{F}_p(t_1, t_2, \dots)$, any $\mathbb{F}^p$-linear projection $\pi : \mathbb{F}^p(\alpha_1, \dots, \alpha_{n+1}) \to \mathbb{F}^p$ with $\pi(1) = 1$ incurs exponential $\mathrm{VNP}_{\mathbb{F}^p}$ complexity $S D^2 = \Omega(p^n / n)$ on a $1 - p^{-\Omega(p^n)}$ fraction of inputs.
  3. **Theorem 3 (Determinantal $p$-th Root Structure in $\mathrm{VBP}$, Andrews Descent, and $\mathrm{VNP}$-Hardness of $\Pi_{\mathbf{0}}$):**
     - **(3a)** Using a self-contained division-free, derivative-free block-lower-triangular unit-diagonal Hensel–Cramer ABP factoring lemma ($\det(A(\mathbf{x})) = \pm 1$), for any determinantal polynomial $f = \det(M(\mathbf{x}))$ with Smith invariant exponents $(a_1, \dots, a_m)$ at $\langle g \rangle$ and $\ell' = v_p(\gcd(a_1, \dots, a_m))$, we prove $g^{p^{\ell'}} \in \mathrm{VBP}_{\mathbb{F}}$ — solving $\det(M) = g^p$ completely whenever $\operatorname{rank}(M \bmod g) \le m - 2$ (corank $\ge 2$) and isolating corank-$1$ $(1, \dots, 1, g^p)$ as the sharp bottleneck of Open Problem 2.
     - **(3b)** Descends Andrews's (2020) log-variate $p^\ell$-th root circuits and ABPs from $\mathbb{F}^{p^{-\infty}}$ to $\mathbb{F}$ for every finite-$p$-degree non-perfect field.
     - **(3c)** Proves unconditional $\mathrm{VNP}_{\mathbb{F}_p}$-hardness (via $\mathrm{HC}_n(X)$ on an explicit $O(p n^6)$-size depth-$3$ $\Pi\Sigma\Pi$ formula $P_{G_n, p}(X, \mathbf{z})$) of promise-oblivious mod-$p$ extraction $\Pi_{\mathbf{0}}$ over **every** prime $p \ge 2$ (including $p = 2$).
- **Open Frontiers Remaining:** General $k(\mathbb{F}) = \infty$ $\mathrm{VNP}$ descent with arbitrarily complex $p$-dependent constants, and general corank-$1$ multivariate $p$-th roots for $\mathrm{VP}, \mathrm{VBP}, \mathrm{VF}$.

