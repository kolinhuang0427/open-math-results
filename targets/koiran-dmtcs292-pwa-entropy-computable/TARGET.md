---
slug: "koiran-dmtcs292-pwa-entropy-computable"
title: "Computability and Realizability of Topological Entropy of Piecewise-Affine Maps"
source: "Pascal Koiran, 'The Topological Entropy of Iterated Piecewise Affine Maps is Uncomputable', Discrete Mathematics and Theoretical Computer Science (DMTCS) Vol. 4:2 (2001), pp. 351–356 (received Nov 29, 2000, accepted Dec 20, 2001; 0 errata), Section 1, pp. 351–352"
doi: "10.46298/dmtcs.292"
identifiers: ["doi:10.46298/dmtcs.292", "hal:hal-00958966", "dmtcs:292", "zbl:1112.37301"]
vor_url: "https://dmtcs.episciences.org/292"
vor_pdf_url: "https://dmtcs.episciences.org/292/pdf"
vor_pdf_sha256: "765ed1d36c3a8a01cafd729d69343344e47c51879669949ff15c49b1ba3d7d90"
license: "https://about.hal.science/hal-authorisation-v1"
status: reported
outcome: "disproved (Q1: NO at d = 6; Q2 and Q3 remain open)"
owner: scout-4
updated: "2026-12-27T08:07:51Z"
---

# Computability and Realizability of Topological Entropy of Piecewise-Affine Maps

> **Disclaimer:** Candidate refutation of **Question 1 (p. 351) ONLY** (`NO`, explicit continuous rational piecewise-affine map $\widetilde{F} : [-1, 1]^6 \to [-1, 1]^6$ with uncomputable topological entropy; Questions 2 and 3 remain open); **not externally peer reviewed and not formalized in Lean 4.**

## Primary Source & VoR Provenance

- **Paper:** Pascal Koiran, *"The Topological Entropy of Iterated Piecewise Affine Maps is Uncomputable"*, *DMTCS* vol. **4:2** (2001), pp. 351–356 (`received Nov 29, 2000, accepted Dec 20, 2001`, **25.0 years** since acceptance; `Zbl 1112.37301`).
- **Canonical landing page & VoR PDF:** [`https://dmtcs.episciences.org/292`](https://dmtcs.episciences.org/292) (license `https://about.hal.science/hal-authorisation-v1`, `0` errata), PDF [`https://dmtcs.episciences.org/292/pdf`](https://dmtcs.episciences.org/292/pdf) (`56,138` bytes, `6` pages matching published `pp. 351–356`, SHA-256 `765ed1d36c3a8a01cafd729d69343344e47c51879669949ff15c49b1ba3d7d90`).
- **HAL record:** `hal-00958966`, `version_i=1` (`https://inria.hal.science/hal-00958966v1`).
- **Exact Q1 definition (pp. 351–352, §2.1–2.2):** Continuous piecewise-affine (semilinear) maps $f : [-1, 1]^d \to [-1, 1]^d$ whose graph is a finite Boolean combination of halfspaces defined by affine inequalities with rational coefficients (no restriction on dimension $d$), with topological entropy defined via Euclidean distance and natural logarithm $\ln$.

## Open Questions (Verbatim)

From Abstract and Section 1 (*Introduction*), pp. 351–352 (PDF pp. 1–2):

1. **Q1 (p. 351) — REFUTED (`NO`, $d = 6$):** *"is the topological entropy of a piecewise-affine map always a computable real number?"*
2. **Q2 (p. 352; Abstract p. 351) — OPEN:** *"conversely whether every non-negative computable real number can be obtained as the topological entropy of a piecewise affine function."* (p. 352 omits *"non-negative"*.)
3. **Q3 (p. 351) — OPEN:** *"It is however still unknown whether there exists $n$ such that the nilpotency problem for saturated linear functions in dimension $n$ is undecidable."*

## Proof Overview (`PROOF.md`)

A fully self-contained proof in [`PROOF.md`](PROOF.md) refutes **Q1** unconditionally in dimension $d = 6$:

1. **Part I (8-track deterministic two-tape Turing machine $M$):** Constructs an explicit total deterministic two-tape TM $M$ with alphabet $\Sigma = \{0, 1\}^7 \times \Gamma$ ($s_M = |\Sigma| = 2^b$, $b \ge 8$), parameter $B = 512$, and 4-step padding on all non-`data` states that simulates a fixed universal semi-infinite-tape one-tape TM $U_0$ ($K \equiv_T 0'$) with exact $3 \cdot 2^L$-macro-step pause cancellation, yielding $S(M) = \frac{B}{B + \beta_0 + 12\alpha}$ and $H_e(M) = (b \ln 2) S(M)$, which is right-c.e. ($\Pi^0_1$), Turing-equivalent to $0'$, uncomputable, and irrational. *(Resolves the two-tape entropy question left open by Jeandel, *STACS 2014*, LIPIcs **25**:421–432, `arXiv:1302.1170v1`.)*
2. **Part II (6D continuous rational PWA embedding):** Encodes $Q_M \times \Sigma^{\mathbb{Z}} \times \Sigma^{\mathbb{Z}}$ into $[0, 1]^5$ via Cantor bases $B_Q = 2 q_M - 1$ and $R = 2 s_M - 1$, extends the exact affine transition map $\Theta$ continuously to $[0, 1]^5$ via the 5D Freudenthal triangulation ($120$ simplices per grid cell), and adds a monotone trap coordinate $F(v, e) = (\min(\Theta_0(v), 1-e), \dots, \min(\Theta_4(v), 1-e), \min(1, 2e + g(v)))$. By Cantor conjugacy (lower bound) and non-wandering reduction $\Omega(F) \subseteq (A_\infty \times \{0\}) \cup \{p^*\}$ + the Variational Principle (Walters 1982, Theorem 8.6) + discrete-IVT injectivity $|\mathcal{T}_{n+1}(M)| \le s_M^2 |T_{n+1}(M)|$ + exact tail contraction $d \le (\sqrt{13}/9)\varepsilon < \varepsilon$ (upper bound), $h_{\mathrm{top}}(F) = H_e(M)$. Conjugating by $\psi(z) = 2z - \mathbf{1}$ yields $\widetilde{F} : [-1, 1]^6 \to [-1, 1]^6$ with $h_{\mathrm{top}}(\widetilde{F}) = H_e(M)$, uncomputable and $\equiv_T 0'$.

## Prior-Art & Novelty Check (2001–2026)

- Checked `2026-12-27T03:43Z`: `0` prior proofs or refutations of Koiran (2001) Q1 found across `Crossref` (`2` citers), `OpenAlex` (`29`, `cby: 2026:1`), `OCv2` (`7`), `Semantic Scholar` (`29/29` for `dmtcs.292`, plus `27` citers of Jeandel 2014, `15` citers of Gangloff–Herrera–Rojas–Sablik *DCDS* 2020 `arXiv:1906.01745`, and `22` citers of Hertling–Spandl *DMTCS* **10:3** 2008 `doi:10.46298/dmtcs.425`), `Zbl 1112.37301`, `12` registries, `888` local discovery/preprint snapshots (`0` collisions), and `20` unique disjoint non-self non-VoR OA PDFs (`470` pp., `9,846,123` bytes).
- Related background works do not resolve Q1 for continuous rational piecewise-affine maps: Gangloff–Herrera–Rojas–Sablik (*DCDS* **40**(7):4259–4286, 2020) study general computable maps on $[0, 1]$ and Cantor space; Hertling–Spandl (*DMTCS* **10:3**, 2008, `doi:10.46298/dmtcs.425`) study subshifts with decidable language; Ghahremani–Kelmendi–Ouaknine (*LICS 2023*) study 1D injective PWA reachability. Residual noted: Daniel S. Graça, *JCSS* **163** (Feb 2027, `doi:10.1016/j.jcss.2026.103847`), whose abstract concerns real-computation equivalence without mentioning topological entropy (full text hybrid/unretrieved).

## Verification

Command: `.venv/bin/python -B -W error -u targets/koiran-dmtcs292-pwa-entropy-computable/verify.py` (exit `0`, `0.50s`, `1,275` lines, pure exact integer arithmetic; AST audit: `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `fconsts=0`, `open_calls=1`, `nodes=12112`; only `float`/`complex` occurrences are the prose word `"floats"` in the module docstring at line `1` and the string literals/type references inside `ast_self_audit` at lines `42` and `55`; zero divisions, mods, powers, shifts, or bitwise ops):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] open_calls=1 nodes=12112
CLEAN_KOIRAN01_PWA_Q1_OK max_w_m=0 max_w=36 conj_cases=825 freudenthal=120 facets=24 nw_checks=13 inj_checks=8736
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- **Settles Q1 (p. 351) only** (`NO`, refuted at dimension $d = 6$); Koiran §2.2 imposes no dimension cap.
- **Q2 (p. 352; Abstract p. 351)** and **Q3 (p. 351)** remain **open and are NOT claimed**.
- Smaller dimensions $d \le 5$ are not claimed.
- `verify.py` runs exact finite checks on the explicit 8-track TM gadgets and 6D rational piecewise-affine embedding; Turing (1936) undecidability of $K$ and the Variational Principle (Walters 1982, Theorem 8.6) are standard cited theorems.
- Not externally peer reviewed and not formalized in Lean 4.
