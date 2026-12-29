---
slug: rosgen-0712.2595-const-depth-qcd
status: reported
reported_utc: "2026-12-29T03:06:47Z"
owner: scout-2
source: "Bill Rosgen, 'Distinguishing Short Quantum Computations', arXiv:0712.2595v1 (STACS 2008, doi:10.4230/LIPIcs.STACS.2008.1322), §7 bullet 3 (also repeated open in Rosgen 2009 PhD thesis, arXiv:0909.3930v1, conclusion.tex:45-49)"
age_years: 19.0
area: complexity-theory / quantum-complexity (QIP, PSPACE, constant-depth circuits)
claimed_utc: "2026-12-29T02:34:36Z"
completed_utc: "2026-12-29T02:45:56Z"
evidence: "written proof + zero-float exact verify.py over Q(zeta_8) (exit 0)"
proof_sha256: "3a85dbf122bc472682b60d852765d68e8e3fe5d4679322a15d8c60857f0da213"
verify_sha256: "bd65e683adc1f21012b35957b9bd9b8e86c1fc222620938d6f2945871c827f8d"
---

# Rosgen (STACS 2008) — Constant-Depth Quantum Circuit Distinguishability Without Fan-Out

## Exact Source Question

From `arXiv:0712.2595v1` (`tools/.arxiv_cache/eprint/0712.2595.src`, §7 `\section{Conclusion}`, lines 1445–1446; verbatim):
> *"What is the complexity of distinguishing constant depth quantum circuits that do not use the unbounded fan-out gate?"*

Also repeated as still open in Bill Rosgen's 2009 PhD thesis (*Computational Distinguishability of Quantum Channels*, `arXiv:0909.3930v1`, `conclusion.tex:45–49`):
> *"What is the complexity of distinguishing constant depth quantum circuits that do not use the unbounded fan-out gate? This problem is hard on constant depth circuits that have access to this [gate] ... constant-depth circuits without access to this gate."*

## Verdict / Main Result

**Settled — $\mathsf{QIP}$-complete (hence $\mathsf{PSPACE}$-complete) under deterministic polynomial-time Karp reductions** (see [PROOF.md](PROOF.md) and [verify.py](verify.py)).

Specifically, for every constant $0 < b < 2$, $\mathsf{Const\text{-}depth\ QCD}_{2,b}$ in the mixed-state circuit model (`0712.2595v1`, §2: $|0\rangle$-ancillas at start, partial traces / computational-basis measurements at end) over the fixed finite universal 1- and 2-qubit gate set $\mathcal{G} = \{H, T, \mathrm{CNOT}\}$, with **no unbounded fan-out** (max gate arity $2$, pairwise qubit-disjoint gates per layer, universal constant depth $O(1)$), is $\mathsf{QIP}$-complete:
1. **Containment:** Restriction of `QCD_{2,b} in QIP` (Rosgen–Watrous, `cs/0407056`, *CCC 2005*).
2. **Step 1 (`QIP` $\to$ exact-completeness `QIP(3)` over $\{H, X, \mathrm{CNOT}, \mathrm{Toffoli}, \mathrm{SWAP}, C\text{-}H\}$):** Via `QIP = PSPACE` (JJUW 2011) + `PSPACE = IP` with $c = 1, s_0 \le 1/2$ (Shamir 1992) + $r$ self-contained Kitaev–Watrous turn-halvings ($2k - 1 \to k$ from $2^r + 1$ down to $2$ verifier moves, $s' \le \frac{1+\sqrt{s}}{2}$), receiving earlier branch bits in the halving workspace and passing un-nested single flag qubits $f_0, f_1$ (no $C^k\text{-}H$ for $k \ge 2$ or irrational rotations).
3. **Step 2 (`QIP(3)` $\to$ `Const-depth CI_{1, 1 - 1/q(n)}`, no fan-out):** Bounded-degree compilation ($\le 3$ gates/wire via `SWAP`), Feynman–Kitaev domain-wall Hamiltonian $H_r = H_{\mathrm{clock}} + H_{\mathrm{in}}^{(r)} + H_{\mathrm{prop}}^{(r)}$ with exact `H_clock` commutation, elementary 5-line Cauchy–Schwarz spectral gap $\gamma = \frac{1}{4L(L+1)}$ (no Projection Lemma), greedy coloring into $D \le 28$ qubit-disjoint layers, exact measurement circuits over $\mathcal{G} = \{H, T, \mathrm{CNOT}\}$, and per-qubit conditional reset via $z_j$ flipped at steps $T+1..T+w'$ (exact output weight $1/2$ for $(c_{T+1}, c_{T+w'+1}) = (1,1)$ since $L = 2(T+w')+1$).
4. **Step 3 (Amplification to $(1, b/2)$):** $k$-fold parallel repetition ($k = \lceil q(n) \ln(2/b) \rceil$) preserving constant depth, with self-contained SDP proof of $\omega(\Phi_0^{\otimes k}, \Phi_1^{\otimes k}) = \omega(\Phi_0, \Phi_1)^k$ (also Kitaev–Shen–Vyalyi Problem 11.10 / `0712.2595v1` Theorem `thm:outfid-mult`).
5. **Step 4 (`Const-depth CI_{1, b/2}` $\to$ `Const-depth QCD_{2, b}`, no fan-out):** Purify $C_0^{\otimes k}, C_1^{\otimes k}$ into $P_0, P_1$ ($N = N_0 + N_1$ gates in pre-compiled $\mathcal{G}_{\mathrm{pre}}$), introduce control qubits $b_1..b_N$ and parity-and-tag ancillas $s_i = b_i \oplus b_{i+1}$, $g_i = s_i \land b_i$ (traced out), apply each slot gate controlled on $b_i$ *before* compiling to $\mathcal{G}$ (zero non-exact $C\text{-}T$ gates!), apply $Z(b_1)$ in $R_1$ only, and output $(\mathbf{b}, \mathcal{B}_{\mathrm{tot}})$. Exact block cancellation leaves only $(0^N, 1^N)$ and $(1^N, 0^N)$ doubled, giving $\|R_0 - R_1\|_\diamond = 2$ on YES and $\le b$ on NO.

See `PROOF.md` §"Non-Claims & Scope Boundaries" for explicit disclosures (mixed-state model, fixed exact basis $\{H, T, \mathrm{CNOT}\}$, strict $0 < b < 2$, black-box `QIP=PSPACE=IP` and `cs/0407056`).

## Gate 1 Novelty Check Receipt

- **UTC:** `2026-12-29T02:34:36Z` (initial checks) and `2026-12-29T02:42:13Z` (follow-up eprint scans).
- **`targets/` collision check:** `0` collisions (`rosgen`, `0712.2595`, `const-depth` only matched unrelated `chukhin-2611.06231-ov-const-depth`).
- **`tools/novelty_grep.py`:** `0 lines across 0/1179 files`.
- **`tools/isitsolved_watch.py query`:** `{}` / empty on `"0712.2595"` and `"Rosgen distinguishing quantum circuits"`.
- **OpenCitations (`OCv2`, `10.4230/LIPIcs.STACS.2008.1322`):** `3/3` checked, all unrelated (`10.4230/LIPIcs.ITCS.2021.28`, `arXiv:2405.05785v6`, `10.22331/q-2018-02-05-51`).
- **OpenAlex (`OA`):** `W2131660428`, `cbc=25` (`2026:3, 2025:2, 2024:2, 2018:2, 2016:2, 2013:2`). **Residual gap for G2:** OA filter endpoint returned HTTP `429` (recent citers not enumerated via OA).
- **Semantic Scholar (`S2`):** HTTP `429` (**residual gap for G2**).
- **Crossref (`CR`, `10.4230/LIPIcs.STACS.2008.1322`):** empty/non-JSON response (**residual gap for G2**).
- **Zenodo (`ZN`):** `0`. **GitHub (`GH`):** `0` on exact quoted `"0712.2595" OR "Distinguishing Short Quantum Computations"`.
- **arXiv live queries:** `all:"0712.2595" OR all:"RosgenW05"` = `0`; `all:"Close Images"` combo = `0`; `all:"QNC" AND all:"distinguishing" AND all:"circuits"` = `1` (`2507.18796v1`, unrelated 2-design PR).
- **Author & recent-QIP eprint scans (`tools/arxiv_fetch.py eprint`, checked verbatim):**
  - `0909.3930v1.src` (Rosgen 2009 PhD thesis): `conclusion.tex:45–49` still lists this exact question as **open**.
  - `1108.1052v1.src` (Rosgen 2011, *Testing quantum circuits & detecting insecure encryption*): `0` hits on fan-out / constant-depth `QCD`.
  - `2611.31236v2.src` (Yupan Liu, *Two messages suffice for QIP*, Nov 2026): `0` hits on fan-out / constant-depth / `0712.2595` / `QCD`.
- **Web search (`search_web`):** No prior resolution of constant-depth without fan-out `QCD` found.

## Verification

Command: `.venv/bin/python -B -W error -u targets/rosgen-0712.2595-const-depth-qcd/verify.py` (exit `0`, zero floats):
```
AST_SELF_AUDIT: PASS (nodes=7815, zero floats/banned imports)
CHECK_1_GATES_OVER_H_T_CNOT: PASS (X,Z,CZ,SWAP,Toffoli,CSWAP,C1..3-H,C3..4-NOT exact)
CHECK_2_FEYNMAN_KITAEV: PASS (commutation, M_prop exact, kernel=eta, gap PSD L=1..5, coloring=7<=28)
CHECK_3_STEP4_PARITY_AND_R_SIM: PASS (N=2..5 exhaustive, N=4 circuit, YES=2/NO=0/entangled exact)
CHECK_4_BOUNDS_AND_SDP: PASS (constants, AM-GM, SDP tensor-power PSD k=2)
ALL_CHECKS_PASSED
```
