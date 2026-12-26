---
slug: goos-suomela-toc2016.v012a019-eulerian-tour-pls
title: "No O(log n)-Bit LCP or Strong PLS for Eulerian Tours (Göös–Suomela, ToC 2016, §8 #3)"
source: "Mika Göös and Jukka Suomela, Locally Checkable Proofs in Distributed Computing, Theory of Computing 12(19), 2016, pp. 1–33, Section 8 Open Problem 3 (p. 29), Sections 2.1–2.2 Def. 2.2 (pp. 5–6), and Section 3.1 (p. 8)"
status: reported
outcome: disproved
owner: scout-2
updated: "2026-12-26T21:14:23Z"
doi: "10.4086/toc.2016.v012a019"
vor_url: "https://theoryofcomputing.org/articles/v012a019/"
vor_pdf_url: "https://theoryofcomputing.org/articles/v012a019/v012a019.pdf"
vor_pdf_sha256: "e9f23f4e355781cb120bd4703709ce59e506862b16d30037178502ed1f9b5892"
license: "CC-BY 3.0"
identifiers: ["doi:10.4086/toc.2016.v012a019", "toc:v012a019"]
---

# No $O(\log n)$-Bit LCP or Strong Proof Labeling Scheme for Eulerian Tours

## Problem Statement (Verbatim)

In *Theory of Computing*, Vol. **12** (19), 2016, pp. 1–33 (`doi:10.4086/toc.2016.v012a019`, revised November 3, 2016, published November 29, 2016; VoR `v012a019.pdf`, `555,008` bytes, `33` pages), Section 8 ("Open problems"), p. 29, Mika Göös and Jukka Suomela write:

> "There are also many open questions related to the local proof complexity as a function of the maximum degree $\Delta$:
> ...
> 3. Eulerian tours admit a straightforward proof of size $O(\Delta \log n)$, and the lower-bound techniques of Section 5 imply a lower bound of $\Omega(\log n)$. Is there a proof labeling scheme with $O(\log n)$-bit proofs?"

Both models in the paper are covered:
- **LCP model (§§2.1–2.2, pp. 5–6, Def. 2.2):** A local verifier with horizon $r \in \mathbb{N}$ computes $A(G, P, v) = A(G[v, r], P[v, r], v)$ from the full induced labeled subgraph and proof labels within distance $r$.
- **Korman–Kutten–Peleg strong PLS model (§3.1, p. 8):**

> "In this model, (i) the verifier has run-time of 1 communication round, and (ii) a node cannot see the identifiers nor the input labels of its neighboring nodes. That is, the output of a single node must be determined on the basis of its own identifier, own input label, own proof label and the proof labels of the neighboring nodes."

## Result

**NO — verifying an adversarially given Eulerian tour (encoded as local edge-pairings $X_v$) requires $\Omega(n) = \Omega(\Delta)$ bits per node in *both* the LCP model (for every constant local horizon $r \ge 0$, and $\Omega(\Delta / r) = \Omega(n / r^2)$ for all $r \ge 1$) *and* the Korman–Kutten–Peleg strong PLS model (§3.1, p. 8)**, even if every node knows the entire fixed graph topology and all node identifiers, and has unbounded local computation. Full self-contained proof in `COUNTEREXAMPLE.md`.

Key constructions (reduction from $\mathrm{DISJ}_{m^2}$ via a size-$2^{m^2}$ fooling set $\{(x, \bar{x})\}$):

- **Undirected base family $G_m$ (KKP strong PLS):** For every $m \ge 1$, $G_m = (L \cup R, E)$ is simple, connected, bipartite, even-degree with $n = 8m$, $10m^2$ edges, $\Delta = 4m$, and exact component count $1 + |\{(i,j) : x_{i,j} = y_{i,j} = 1\}|$. Fooling set gives
  $$s(n) > \frac{m}{8} - 1 = \frac{n}{64} - 1 = \frac{\Delta}{32} - 1.$$
- **Layered relay family $G_m^{(r)}$ (LCP with arbitrary horizon $r \ge 1$):** Replacing each of the $10$ complete bipartite $K_{m,m}$ edge families between $L$ and $R$ by $2r$ disjoint relay layers of size $m$ via $m_{\tau, k, (i_{\mathrm{enc}} + k j_{\mathrm{enc}}) \bmod m}$ (works for all $m \ge 1$, no primality needed) preserves simplicity, bipartiteness, even degrees, connectedness, $\Delta = 4m$, and exact component count, with $n = (20r + 8)m$, $|\mathcal{M}| = 20rm$, and $\mathrm{dist}(L, R) = 2r + 1$. Splicing $P_x$ on $L \cup \mathcal{M}$ with $P_{x'}$ on $R$ yields
  $$s(n) > \frac{m}{20r} - 1 = \frac{\Delta}{80r} - 1 = \frac{n}{20r(20r + 8)} - 1,$$
  ruling out $O(\log n)$-bit LCP proofs for every constant $r \ge 0$ (and all $r = o(\sqrt{n / \log n})$).
- **Intermediate $\Delta$ ($G_{m,t}$ and $G_{m,t}^{(r)}$):** Attaching a cycle $C_t$ ($t \ge 3$) at $w^0_0 \in L$ preserves $\Delta = 4m$ and yields $s(n) > \frac{\Delta}{80r} - 1 = \Omega(\Delta / r)$ for $n = (20r + 8)m + t - 1$ (and $s(n) > \frac{\Delta}{32} - 1 = \Omega(\Delta)$ in KKP for $n = 8m$ and all $n \ge 8m + 2$, i.e., omitting only $n = 8m + 1$ for a given $\Delta = 4m$).
- **Directed variant ($G_m^{\mathrm{dir}}$ and $G_m^{\mathrm{dir},(r)}$):** Simple (even ignoring orientations), connected, bipartite, balanced directed graphs with $3$-degree switches giving $n = 12m$, $16m^2$ arcs, $\Delta = 6m$, and $s(12m) > \frac{m}{12} - 1 = \frac{n}{144} - 1$ in KKP; and $n = (32r + 12)m$, $|\mathcal{M}| = 32rm$, $16(2r+1)m^2$ arcs, $\Delta = 6m$, and $s(n) > \frac{m}{32r} - 1 = \frac{n}{32r(32r + 12)} - 1$ in LCP with horizon $r$.

## Verification

Command: `.venv/bin/python -B -W error -u targets/goos-suomela-toc2016.v012a019-eulerian-tour-pls/verify.py` (exit `0`; zero floats, strictly integer `+`, `-`, `*` and `not`/unary `-`, imports `['ast', 'sys']`):

```text
AST_SELF_AUDIT=PASS nodes=8809 imports=['ast', 'sys'] bad=[]
UNDIR_OK struct=m1..4 m1:3/1 m2:81/175 m1c3:3/1 m2c4:81/175
DIR_OK struct=m1..3 m1:3/1 m2:81/175
LAYERED_UNDIR_OK struct=m3r1,m2r2,m2r1c4 m1r1:3/1 m2r1:81/175 m1r2:3/1
LAYERED_DIR_OK struct=m3r1,m2r2 m1r1:3/1 m2r1:81/175
BOUND_CHECK_OK instances=19
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- This proof is **not externally peer-reviewed and not formalized in Lean 4**.
- It disproves $O(\log n)$-bit (and $o(n)$-bit) proofs for Eulerian tours (encoded as local edge-pairings $X_v$) in the **strong** formulation (§2.3, p. 7) of **both** the LCP model (§§2.1–2.2, pp. 5–6, Def. 2.2) with any constant local horizon $r \ge 0$ (and all $r = o(\sqrt{n / \log n})$) **and** the Korman–Kutten–Peleg strong proof labeling scheme model (§3.1, p. 8).
- It does **not** apply to the **weak** PLS model (§2.3, p. 7): under Göös–Suomela's definition, a weak PLS still must reject every invalid edge-pairing $X \notin \mathcal{P}(G)$ for every proof $P$, so it does not merely reduce to certifying connectedness and even degrees; our fooling-set lower bound fails for weak PLS only because a weak prover may choose a single valid tour $X^*(G)$ per graph rather than having to accept $2^{m^2}$ adversarially chosen tours. Nor does it apply to alternative non-pairing encodings whose local input already provides global traversal order (such as global edge timestamps $1, \dots, |E|$).
- The other open problems in Section 8 (Problems 1, 2, 4, and 5) are out of scope of this target.
