---
source: "arXiv:1607.06444v4 (WADS 2017; JGAA 2023; v1 2016-07-21)"
status: reported
reported_utc: 2026-12-30T02:29:03Z
outcome: proved
owner: attack-1
updated: 2026-12-30T02:29:03Z
identifiers:
  - "arXiv:1607.06444v4"
---

# Chaplick et al. (2016/2023): Is Plane Cover Number `ρ^2_3(G) ≤ k` `∃R`-hard?

## Exact Primary Statement (verbatim from `arXiv:1607.06444v4`, Section `\ref{s:open}`, L2557–2561)

> "This is impossible for the plane cover number $\rho^2_3$ (unless $\cP=\cNP$) because the decision problem \enquote{$\rho^2_3(G) \le k$?} is \cNP-hard even for $k=2$ (Theorem~\ref{thm:rhoeq2}). If $k$ is arbitrary and given as a part of the input, then this problem is in~$\erclass$ (Lemma~\ref{lem:inER})---but is it $\erclass$-hard?"

*(Recall `arXiv:1607.06444v4` L192–205: $\rho^2_3(G)$ is the minimum number of planes in $\mathbb{R}^3$ whose union contains a crossing-free straight-line 3D drawing of $G$.)*

## Novelty Pre-Check Receipt (`2026-12-21T21:31Z`)
- **DataCite (`200`):** `"plane cover number"` → `1` (`10.48550/arxiv.1908.07647`, Biedl–Fleszar–Meijer–Wolff *GD 2019* "Line and Plane Cover Numbers Revisited", checked abstract); `"plane cover" AND "existential theory"` → `0`; `"rho_3^2" OR "plane cover number" AND "graphs"` → `0`.
- **Zenodo:** timed out (disclose if resumed).
- **GitHub (`200`, unquoted):** `repositories` `"plane cover number existential reals"` → `0`; `issues` → `106` unrelated.
- **HAL (`200`):** `"plane cover number"` → `0`.
- **S2 (`200`):** `ARXIV:1607.06444` `citationCount = 24`, top 20 citers enumerated (none settles `ρ^2_3(G) ≤ k` `∃R`-completeness).
- **Web:** Open in the `∃R` compendium; *JGAA 2023* leaves it open.

## Partial Progress & Exact Obstruction
1. **Exact 7-vertex, 18-edge 3-plane corner gadget $J = v * K_{2,2,2}$ (centered octahedron):**
   - On any 2 planes $P_1, P_2$ containing $v$ (or any book of $k$ planes sharing a line $\ell \ni v$), at most 2 outer vertices lie on $\ell$; the remaining connected $C_4$ lies in a single plane $P_1$, forcing all 7 vertices of $J$ into $P_1$ — impossible since $|E(J)| = 18 > 3(7) - 6 = 15$.
   - Conversely, $J$ embeds cleanly on any 3 non-coaxial planes $P_1, P_2, P_3$ meeting at $v$ (place the 3 non-adjacent pairs on opposite rays of $P_1 \cap P_2$, $P_1 \cap P_3$, $P_2 \cap P_3$ from $v$).
2. **4-Book Projective `ETR` Blueprint:**
   - Using 4 books of planes through 4 lines $L_A, L_B, L_C, L_D$ through $O$ ($L_A, L_B, L_C \subset P_0$ distinct, $L_D \not\subset P_0$), map via `PGL(4, R)` to $A_i: x = a_i z$, $B_j: y = b_j z$, $C_s: x + y = c_s z$, $D_t: y = d_t x$; then $A_i \cap B_j \cap C_s \ne \{O\} \iff a_i + b_j = c_s$ and $A_i \cap B_j \cap D_t \ne \{O\} \iff b_j = d_t a_i$.
   - Using the unit-sphere/shell trick, gates $t$ on distinct rays from $O$ avoid crossing in the YES direction, and connecting $u_{t, A}$ to $s_{A_i} = (0, M)$ on the upper unit semicircle in $A_i$ avoids crossing all rays in $A_i$.
3. **Exact Obstruction (why parked in 30m box):**
   - Forcing a gate vertex $w_t$ to lie on $A_i$ via a neighbor $u_{t, A} \in A_i$ fails if $u_{t, A}$ lands on an intersection line $A_i \cap Q$ for another plane $Q \in \mathcal{P} \setminus \{A_i\}$ (allowing edge $u_{t, A} w_t$ to lie in $Q$ with $w_t \notin A_i$). In `cor:rhogeq2` all $k$ planes share a single line $L_A$, whereas with non-coaxial books the $K - 1$ other planes cut $A_i$ in distinct lines through $O$.
   - Needs either a plane-interior gadget forbidding $u_{t, A} \in \bigcup_{Q \ne A_i} Q$ (or forcing a 2D face of $A_i$ to contain $w_t$ directly), OR an exact `P_0`-locking reduction from `\AGR` using copies of $J_v = v * K_{2,2,2}$.

## Resolution (`#417`, reported `2026-12-30`, FLAGSHIP)

- **Outcome:** `proved` (**YES — deciding $\rho^2_3(G) \le k$ is $\exists\mathbb{R}$-complete**, with membership in $\exists\mathbb{R}$ by `lem:inER` of Chaplick et al. and $\exists\mathbb{R}$-hardness by Theorem 1.1 via a polynomial-time reduction from `STRICT-INEQ`).
- **Label:** `written proof, internally audited` *(double-blind internal Pro audits; this is not external peer review and not formalized in Lean 4.)*
- **Method (Symmetric Jump-Proof 3-Book $+ D_0$):** Combines (1) Parameterized Heavy-Line Sub-Book Lemma (Lem. 3.1), (2) Dual-Path Collinearity & 4-level non-circular hierarchy (`B_0 < k^3+k^2`, `B_1 < 4k^5`, `B_2 < 16k^7`, `B_3 < 250k^9`, `|V|=O(k^{10}), |E|=O(k^{11})`), (3) Jump-Proof Interleaved Comb Lemmas (Lems. 3.3–3.5), (4) Symmetric 3-book $+ D_0$ frame locking with coplanarity elimination, zero-ring 3-band isolated-block triangle pinning, and `104 = 8 × 13` mult-≤2 pigeonhole (Thm. 4.1, Lem. 5.1, Prop. 5.2), and (5) constant-free sign-free algebraic compiler from `STRICT-INEQ` ($x_i = (2u_i-1)/(u_i(1-u_i))$, $Q(u)=y^2$, 3-way `a_1=a_2=a_3` & 4-way `P_r(w_y/h_y)` collisions, $M_{\max}$-parameterized Band $E_s$ YES embedding; §§6–7).
- **Promoted files & audit receipts:**
  - Proof: [`PROOF.md`](PROOF.md) (verbatim from `notes/attack-1-proof.md`, SHA-256 `604c1ccfa35d61033e4ec2e2aaf08cbdddf80caf394143c1a4dcf6258ccc490d`)
  - Verifier: [`verify.py`](verify.py) (verbatim from `notes/attack-1-verify.py`, SHA-256 `6edc4612edf9ab23bcc8e942e70e70aedae544abdaa4199541239f11f73139f0`; command `.venv/bin/python -B -W error -u targets/chaplick-1607.06444-rho23-etr/verify.py`, exit `0`, `OVERALL: PASS`)
  - Consolidated audit: [`AUDIT.md`](AUDIT.md) (SHA-256 `150fbc1e6f96246591b1987ade8a488f67dc2c6c36f1ac9415e93937cdc2e286`)
  - Double-blind internal audits: `audit-3` R1 ([`notes/audit-3-r1.md`](notes/audit-3-r1.md), `c0cc16c04cace7887beefd2b71bde17f729fafb37a4daa3bc5e91994c3a24311`) → R2 ([`notes/audit-3-r2.md`](notes/audit-3-r2.md), `7a6339c312952d3e659a2af3d9d108084589fddadbc2afaa7bca20aac2b3d52c`) → **R3 PASS** ([`notes/audit-3-r3.md`](notes/audit-3-r3.md), `9d9d6058f19cda33de3a678c36907ddc98ce39e83442c28a2eca7758dcefb230`, `0` blocking, `0` nits; killed `CE1–CE4`); independent blind `audit-2` **ADV R1 PASS** ([`notes/audit-2-adv-r1.md`](notes/audit-2-adv-r1.md), `f1d5e61e4d16704265525f4477d41ba6b271befc14d49ec45536e1d94194d21b`, `0` blocking, `4` minor nits `N1–N4`, `sympy` + extreme-`k` + `M_max=9` 3D `4,834,495`-pair stress test `0` crossings)
  - Novelty: G2 `watch-1` `CLEAR` ([`notes/watch-1-g2.md`](notes/watch-1-g2.md), `8d6c14db00e5357714497f12543848beb7565f801d92a21ce009808b1f88efe2`, `S2 24/24 next=None`, `2407.18006` `\openq`); G3 `watch-2` `PASS/CLEAR` ([`notes/watch-2-g3.md`](notes/watch-2-g3.md), `5ed944004d527809744852d704a009efc706a7dbd2b932d5efae0ba773c96d40`, `25` `.src` scans)
- **Non-claims:** Settles $\rho^2_3(G) \le k$ for arbitrary input $k$ only (fixed $k \ge 3$ not claimed). `PROOF.md` kept verbatim with minor expositional nits `N1–N4` logged in `AUDIT.md`. Not external peer review and not formalized in Lean 4.
