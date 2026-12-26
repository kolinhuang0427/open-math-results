---
status: reported
outcome: proved
owner: scout-3
updated: 2026-12-26T05:42:09Z
source: "Ornan Gerstel, Israel Cidon, and Shmuel Zaks, Optimal Virtual Path Layout in ATM Networks with Shared Routing Table Switches, Chicago Journal of Theoretical Computer Science 1996, Article 3, pp. 1-36 (published 1996-10-31; 39 PDF pp. = 3 frontmatter [i]-[iii] + pp. 1-36, 395,321 B), Appendix A.2, §A.2-3, printed p. 32 (PDF p. 35)"
doi: "10.4086/cjtcs.1996.003"
vor_url: "https://cjtcs.cs.uchicago.edu/articles/1996/3/contents.html"
vor_pdf_url: "https://cjtcs.cs.uchicago.edu/articles/1996/3/cj96-03.pdf"
vor_pdf_sha256: "30d2f1bba60c8908c1cca90f9462440164c79d060a87cbb9dce3bd43ea41e64e"
license: "MIT Press 1996 pure-OA journal archive (open subscriber/attribution license, PDF p. [ii])"
identifiers: ["doi:10.4086/cjtcs.1996.003", "zbl:0924.68003"]
---

# gerstel-cjtcs1996.003-opt-vplmm2

## Problem Statement (Verbatim)

Source: Ornan Gerstel, Israel Cidon, and Shmuel Zaks, *Optimal Virtual Path Layout in ATM Networks with Shared Routing Table Switches*, *Chicago Journal of Theoretical Computer Science* **1996**, Article 3, pp. 1–36 (`doi:10.4086/cjtcs.1996.003`, `zbl:0924.68003`, published `1996-10-31`; `39` PDF pp. = `3` frontmatter `[i]`–`[iii]` + printed pp. `1–36`, `395,321` B; pure-OA MIT Press archive, 30.2 years old), Appendix A.2 (`§A.2-3`), printed p. 32 (PDF p. 35):

> *"We first reduce the `OPT-VPLm-m(1)` problem to `SFI`, and then reduce `OPT-VPLm-m(h+2)` to `OPT-VPLm-m(h)` for every `h`, by this proving that `OPT-VPLm-m(h)` is `NP`-complete for every odd `h`. A proof that `OPT-VPLm-m(2)` is `NP`-complete would suffice to extend this result to every `h > 0`."*

Here `OPT-VPLm-m(2)` asks: given a finite undirected graph $G = (V, E)$ and a positive integer $L > 0$ (assuming unbounded stretch factor $\mu = \infty$), does there exist a set $\Psi$ of simple paths (virtual paths) in $G$ forming a virtual graph $G_\Psi = (V, E_\Psi)$ with $\mathrm{diam}(G_\Psi) \le 2$ and shared per-vertex load $L_\Psi(v) = |\{\psi \in E_\Psi : v \in V(I(\psi))\}| \le L$ for every $v \in V$?

Note that `doi:10.1109/90.556344` (*IEEE/ACM Transactions on Networking* 4(6):873–884, 1996) is a separate paper studying the per-link edge-load metric, not a paywalled journal extension of `CJTCS 1996.003`.

## Result

**Theorem 1 ([PROOF.md](PROOF.md)).** *`OPT-VPLm-m(2)` is `NP`-complete.*

Key steps of the proof:

1. **`NP` membership (Proposition 1):** Trivial cases (disconnected, $|V| \le 1$, or $L \ge |V| - 1$) are decided directly in polynomial time; for $1 \le L < |V| - 1$, simplifying to a simple virtual graph yields $2|E_\Psi| \le |V| \cdot L < |V|^2$ and a polynomial-size certificate.
2. **Zero-Transit Rigidity and Slack Identity (Lemma 1):** On any simple graph $G$ of order $N = L^2 - L + 2$ ($L \ge 2$), every $2$-feasible VPL of load $\le L$ forces $\deg_H(v) = L$ and $\mathrm{transit}(v) = 0$ at every vertex, reducing `OPT-VPLm-m(2)` to existence of an $L$-regular spanning subgraph $H \subseteq G$ of diameter $2$ satisfying the exact local slack identity $2|E(H[N_H(x)])| + \sum_{w \in V \setminus N_H[x]} (|N_H(x) \cap N_H(w)| - 1) = L - 1$.
3. **Augmented Orthogonal Polarity Host $ER^+(q)$ (Lemma 2):** For $q = 2^r$ ($r \ge 3$), $L = q + 1$, and $N = q^2 + q + 2 = L^2 - L + 2$, augmenting the orthogonal polarity graph of $PG(2, q)$ with $v_\infty$ adjacent to $\ell_\infty$ yields an $L$-regular diameter-$2$ graph whose affine vertices $A$ partition into $q + 1$ independent blocks $B_p$ of odd size $m = q - 1$ linked by perfect matchings $M_{p, p'}$, with unique common neighbors in third blocks.
4. **Sidon Shifts and Coset Cross-Ratio Reduction (Lemmas 3–4, Propositions 5–9):** Deterministic polynomial-time reduction from `3-COLORING` on $F = ([n_0], E_F)$ assigns $n = 4n_0$ variable portals in $n_0$ disjoint cosets of $V_0 = \{0, 1, g, 1 + g\} \subset \mathbb{F}_q$ with base-$K$ Sidon shift sets $\{0, i, Ki + K^2\} \subset \mathbb{Z}_m$ ($K = 2n + 1$, $q = 2^r \ge \max(3K^2 + 1, 16n + 30)$) and $f = q + 1 - n$ frozen portals. Exact slack forces shift-colour uniformity toward all frozen blocks (Proposition 7), matching preservation on variable–variable edges (Proposition 8), and $\tilde{c}_{v, 1}(a) = \tilde{c}_{v, 1}(a - 2 \bmod m)$ around each $4$-portal coset; since $\gcd(2, 2^r - 1) = 1$, block constancy extracts a proper $3$-coloring of $F$ (Proposition 9).

## Verification

- Proof: [PROOF.md](PROOF.md)
- Standalone pure exact-integer verifier: [verify.py](verify.py) (imports only `ast` and `sys`; internal AST self-audit enforces zero floats, zero `complex`, and zero division/modulo/power/bitwise operators).
- Command: `.venv/bin/python -B -W error -u targets/gerstel-cjtcs1996.003-opt-vplmm2/verify.py` (exit `0`, zero `__pycache__`):
  - `AST_SELF_AUDIT=PASS nodes=5193`
  - `ER_PLUS_EXACT_OK cases=[(2, 3, 8), (4, 5, 22), (8, 9, 74), (16, 17, 274)]`
  - `COSET_CROSS_RATIO_OK cases=[(8, 2, 7), (16, 4, 15), (32, 8, 31), (64, 16, 63)]`
  - `SIDON_9MATCHING_OK cases=[(1, 4, 256, 6), (2, 8, 1024, 28), (3, 12, 2048, 66), (4, 16, 4096, 120), (5, 20, 8192, 190), (6, 24, 8192, 276), (7, 28, 16384, 378), (8, 32, 16384, 496)]`
  - `CONCRETE_K2_AND_MUTATIONS_OK valid_colorings=6 improper_blocked=True muts_rejected=2`
  - `ALL_CHECKS_PASSED`

## Scope and Non-Claims

- Theorem 1 establishes `NP`-completeness specifically for `OPT-VPLm-m(2)` with unbounded stretch ($\mu = \infty$) and shared per-vertex routing-table load $L_\Psi(v)$.
- Extending `NP`-completeness from $h = 2$ to all integers $h > 0$ invokes Lemma 13 and Lemma 14 of Gerstel, Cidon, and Zaks (1996) without independently re-proving their `OPT-VPLm-m(h)` to `OPT-VPLm-m(h + 2)` reduction (note that the printed proof of Lemma 14 contains a minor slip writing $M = nL$ for the attached-leaf count).
- No claim is made for bounded-stretch variants ($\mu < \infty$), the separate per-link edge-load VPL model (`doi:10.1109/90.556344`), or restricted physical graph classes (such as trees, rings, grids, or planar graphs).
- This proof has not undergone external peer review and has not been formalized in Lean 4.
