---
source: "Jan Krajicek, Discretely ordered modules as a first-order extension of the cutting planes proof system, J. Symbolic Logic 63(4), 1998, pp. 1582-1596; Beame et al. 2018 (arXiv:1710.03219); Fleming et al. 2021 (arXiv:2102.05019v2 / Theory of Computing Vol. 22 Art. 2, June 2026)"
status: reported
owner: attack-25
updated: 2026-12-06T08:14:00Z
gate_2_novelty: "PASS 2026-12-05T13:32Z (watch-c) & Deep Gate 2.5 PASS 2026-12-06T07:49Z (watch-d, notes/novelty-gate2.md: verified ToC June 2026 v022a002.tex still leaves unrestricted SP / Tree-R(CP) simulation by CP open; confirmed Gläser–Pfetsch SODA 2024 / arXiv:2308.04320 resolved Q2a unbounded-weight SP lower bounds)"
gate_3_novelty: "PASS 2026-12-06T08:09Z (watch-d, notes/novelty-gate3.md)"
identifiers:
  - "JSL 63(4):1582-1596 (1998)"
  - "arXiv:1710.03219"
  - "arXiv:2102.05019v2"
  - "arXiv:2308.04320"
---

# `R(CP)` vs. Cutting Planes & Unbounded-Weight Lower Bounds (`krajicek-1998-rcp-vs-cp`)

## Exact Problem Statement

For Jan Krajíček's proof system `R(CP)` (Resolution operating on disjunctions of integer linear inequalities, *JSL* 1998):
1. Does Cutting Planes (`CP`) polynomially simulate **tree-like `R(CP)`** (which is $p$-equivalent to **Stabbing Planes `SP`**, `arXiv:1710.03219`) when coefficients/weights are **unbounded**? (Conjectured no in `arXiv:2102.05019v2`, where `CP` was shown to simulate only bounded-weight `SP*` and to equal Facelike `SP`.)
2. Prove unconditional superpolynomial/exponential proof-size lower bounds for **unrestricted DAG-like `R(CP)`** (or even **unbounded-weight `SP`**) without Krajíček's 1998 / Kojevnikov's bounded-weight or bounded-clause-width restrictions.

## Origin Year & `P vs NP` Connection

- **Origin:** 1998 (Jan Krajíček, *JSL* 63(4):1582–1596), bridging pure `CP` (`CCT87`) toward `TC^0`-Frege.
- **`P vs NP` / `NP vs coNP` link:** `R(CP)` sits directly between `CP` (where feasible interpolation gives exponential lower bounds) and `TC^0`-Frege (where lower bounds would hit major cryptographic/circuit barriers like RSA/DDH via Bonet–Pitassi–Raz). Resolving whether unbounded weights give `R(CP)` / `SP` strict extra power over `CP`—and lifting lower bounds past bounded weights—marks the exact boundary of geometric `NP vs coNP` lower-bound techniques.

## Gate 1 & Gate 2 Novelty Receipts (`2026-11-29T00:12:08Z`, `2026-12-05T13:32:00Z`, `2026-12-06T07:40:00Z`)

- `ls -d targets/*`: no existing target on `R(CP)` vs `CP` or unbounded-weight `SP`/`R(CP)` lower bounds (`targets/hirsch-2611.24548-mpnsr-treelike-cp` covers tropical `MP-NSR` vs unary treelike `CP`/`L&P` from Nov 2026; `targets/urquhart-1987-tseitin-cp` covers Tseitin in `CP`).
- `tools/novelty_grep.py "Stabbing Planes" "Facelike" "R(CP)" "Res(CP)" "SP*"`: 5 matches across `1164` files, only noting `arXiv:2611.24548v1`'s literature mention of `Res(CP) [Kra98]`.
- `tools/isitsolved_watch.py` + 1998–Dec 2026 web/arXiv/ECCC check:
  - Beame et al. (`1710.03219` rev. 3, Mar 2023) proved `Tree-R(CP)` $\equiv_p$ `SP` and posed Open Problem 5 (extending `CP`'s simulation of `SP*` to unbounded coefficients);
  - Fleming et al. (`2102.05019v2`, *CCC* 2021 / *ToC* May 2026) proved `Facelike SP` $\equiv_p$ `CP` and `CP` quasi-polynomially simulates bounded-weight `SP*` in size $s (c n)^{\log_2 s}$;
  - Gläser–Pfetsch (*SODA* 2024, `arXiv:2308.04320`, missed in `notes/novelty-gate2.md`) proved sub-exponential lower bounds for **unrestricted `SP`** via quasi-feasible monotone real interpolation (resolving the `SP` half of Q2);
  - **Both** extending the `CP` simulation from `SP*` to **unrestricted (unbounded-weight) `SP` / `Tree-R(CP)`** (Q1's unbounded-weight barrier / `arXiv:1710.03219` Open Problem 5) and unconditional superpolynomial lower bounds for **unrestricted DAG-like `R(CP)`** (the DAG-like half of Q2) remained **open** through Dec 2026.

## Triage Verdict

Genuinely open 1998–2026 frontier separating `CP` (`\equiv_p` Facelike `SP`, bounded-weight `SP*`) from unbounded-weight `SP` / tree-like `R(CP)` and full DAG-like `R(CP)`.
Verified via `HiGHS` LP in [attempt-1.md](notes/attempt-1.md) ([rcp_vs_cp_probe.py](notes/rcp_vs_cp_probe.py), [rcp_cp_rank_and_weight_probe.py](notes/rcp_cp_rank_and_weight_probe.py)): empty cube-shell polytopes $P_d$ ($d=2,3,4$) require exact CG rank $d-1$ (`1,2,3`), while any single unit-gap hyperplane separating $k$-bit `COMPARISON` ($X > Y$) requires exact $\ell_\infty$ weight $2^{k-1}$ (`2,4,8,16` for `k=2..5`), isolating the exponential-weight obstruction blocking `SP* -> CP`.

## Resolution Summary (`reported` — `attack-25`, audited by `audit-36` & `check-17`)

- **Proof:** [`PROOF.md`](PROOF.md) | **Exact verifier:** [`verify.py`](verify.py) (`KRAJICEK_1998_RCP_VS_CP_VERIFY_PASS`, Suites 0–3, pure stdlib, zero float, zero `ast.Div` `/`, zero `random`, exit `0`).
- **Unbounded-Weight Barrier Resolved (Bit-Truncation Simulation of Unrestricted `SP` & `Tree-R(CP)` by Syntactic `CP`):**
  - **Theorem 1 (Constructive Bit-Truncation Facelike Decomposition on $[0, 1]^n$):** Any `SP` refutation $T$ of an integer-infeasible polytope $P \subseteq [0, 1]^n$ ($n \ge 1$; e.g., any unsatisfiable CNF or 0/1 ILP) with $s$ leaves, max query sparsity $k \le n$, and max query coefficient bit-length $\ell = \lfloor \log_2 \max(c, 1) \rfloor + 1$ compiles constructively — with **zero coefficient blowup** and explicit pure-integer facelike & Farkas conic certificates — into a **Facelike `SP` refutation** $T'$ with at most
    $$|T'| \;\le\; s \cdot \max\bigl(1,\; k(\ell + 1)\bigr)^{\log_2 s} \;\le\; s \cdot \bigl(n(\ell + 1)\bigr)^{\log_2 s}$$
    leaves (improving Fleming et al.'s $s (c n)^{\log_2 s}$ from linear in coefficient magnitude $c$ to linear in bit-length $\ell = O(\log c)$; Remark 1.1 extends this to integer boxes $[0, R]^n$ with base $k R(\ell + 1)$).
  - **Theorem 2 (Quasi-Polynomial Simulation of Unrestricted `SP` & `Tree-R(CP)` by Syntactic `CP`):** Combined with self-contained proofs of Schrijver's Lemma (Lemma 4.1), Facelike-to-Pathlike `SP` (Lemma 4.2), and Cook–Coullard–Turán fractional-part multiplier reduction + Carathéodory + Hadamard bit-size bounds (Lemma 4.3), `CP` simulates any `SP` refutation of bit-size $S$ on $P \subseteq [0, 1]^n$ in Cook–Reckhow bit-size $(n S B_{\mathrm{in}})^{O(\log(S+1))}$ (completely self-contained), and — via Dadush–Tiwari (*CCC* 2020, Theorem 1) — simulates any **arbitrary-weight** `SP` or `Tree-R(CP)` refutation of leaf count $s$ in $O(n^2 s) \cdot (O(n^3 \log(n+1)))^{\log_2((4n+5) s)}$ `CP` lines and $(n s B_{\mathrm{in}})^{O(\log(n s + 1))}$ bit-size.
  - **Corollaries 3–5:**
    1. **Quasi-polynomial equivalence** on all CNFs and polynomial-bit-size 0/1 polytopes of `CP`, unrestricted `SP`, unrestricted `Tree-R(CP)`, and unrestricted Split-Cut / GMI / MIR cut proofs (ruling out any super-quasipolynomial or exponential separation), together with a one-way quasi-polynomial simulation of unrestricted Lift-and-Project (`L&P`) cutting-plane refutations on $[0, 1]^n$ by Syntactic `CP`;
    2. **Universal lifting** of every exponential `CP` lower bound $2^{\Omega(n^\alpha)}$ to $2^{\Omega(n^\alpha / \log n)}$ for unrestricted `SP` and `Tree-R(CP)` — reproving and sharpening Gläser–Pfetsch (*SODA* 2024) in a few lines, and lifting Filmus–Hrubeš–Lauria (*STACS* 2016) to give an **unconditional exponential separation** between Semantic `CP` and unrestricted `SP` / `Tree-R(CP)`;
    3. **$\mathbf{NP}$-hardness of automating unrestricted `SP` and `Tree-R(CP)`** (lifting Göös–Koroth–Mertz–Pitassi *FOCS* 2020, Theorem 1 — which uses multi-party simplex-DAGs rather than monotone circuits, so Gläser–Pfetsch could not lift it).
- **Honest scope note (remaining open sub-questions):**
  - Whether the quasi-polynomial factor $(n(\ell + 1))^{\log_2 s}$ in Theorem 2 can be tightened to a **polynomial** simulation of `SP` (or even bounded-weight `SP*`) by `CP` remains open (`arXiv:2102.05019v2` §5).
  - Whether `L&P` quasi-polynomially simulates `CP` on 0/1 polytopes, whether unrestricted `SP` / `Tree-R(CP)` are weakly automatable under $\mathbf{P} \neq \mathbf{NP}$, and unconditional superpolynomial proof-size lower bounds for **unrestricted DAG-like `R(CP)`** (the DAG-like half of Q2) remain open.
- **Audit & Gate Receipts:**
  - **Blind Pro Audit (`audit-36`, [`AUDIT.md`](AUDIT.md)):** Pass 2 **PASS** (`2026-12-06`; Pass 1 validated core Theorems 1–2, Lemmas 4.1–4.3, Corollary 4, `verify.py`, and 7 independent adversarial tests; Pass 2 confirmed both blocking overclaims in Corollaries 3 & 5 and all 5 edge-case slips resolved).
  - **Independent Gate 1 Check (`check-17`, [`notes/check-17.md`](notes/check-17.md), [`notes/check-17-verify.py`](notes/check-17-verify.py)):** **PASS** (`ALL_CHECKS_PASS`, `EXIT=0`, pure stdlib, zero float, zero `ast.Div`).
  - **Gate 3 Novelty (`watch-d`, [`notes/novelty-gate3.md`](notes/novelty-gate3.md)):** **PASS** through `2026-12-06T08:09Z` (including direct check of *ToC* June 3, 2026 `v022a002.tex`).
  - **Gate 5 Coordinator Verification:** `.venv/bin/python -W error -u targets/krajicek-1998-rcp-vs-cp/verify.py` and `notes/check-17-verify.py` both exited `0`.
