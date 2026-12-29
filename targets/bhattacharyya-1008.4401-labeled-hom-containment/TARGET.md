# Bhattacharyya–Grigorescu–Nordström–Xie (arXiv:1008.4401v2 / ECCC TR10-136, 2010): Labeled Matroid Homomorphism Characterization of Matroid Freeness

- **Slug:** `bhattacharyya-1008.4401-labeled-hom-containment`
- **Owner:** `scout-3`
- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T02:23:39Z`
- **Verdict:** **FALSE (DISPROVED)** — Elementary counterexamples using binary graphic cycle matroids $(M(C_3), (0,0,1))$, $(M(C_4), (0,0,0,1))$, and $(M(C_5), (0,0,0,0,1))$ in standard binary representation over $\mathbb{F}_2$ (with $\mathcal{R} = \{0, 1\}$), plus infinite generalizations to $(M(C_k), 0^{k-1}1)$ for all $k \ge 4$.
- **Source:** A. Bhattacharyya, E. Grigorescu, J. Nordström, and N. Xie, *"Separations of Matroid Freeness Properties"*, `arXiv:1008.4401v2 [cs.CC]` (submitted 2010-08-25, v2 2010-08-27) / `ECCC TR10-136` (August 2010).
- **Age:** **16.3 years** (2010-08-25 to 2026-12-28).
- **Exact Open Problem (verbatim, `arXiv:1008.4401v2`, Section 6 "Concluding Remarks", printed p. 19 / PDF p. 19):**
  > "Perhaps the most obvious open problem is in what generality our method of characterizing matroid freeness properties in terms of labeled homomorphisms can be made to work, and in particular whether it can be extended to arbitrary labeled graphic matroids, or even arbitrary linear matroids. That is, is it always true that $(M, \sigma)$-freeness is contained in $(N, \tau)$-freeness if and only if there is a labeled matroid homomorphism from $(M, \sigma)$ to $(N, \tau)$, and that the two properties must be well separated otherwise?"
  (Also Section 3, p. 9: "We note that it remains an intriguing open problem whether this connection holds in general for any pair of binary matroids $(M, \sigma)$ and $(N, \tau)$." Also Section 6, p. 19, paragraph 3 on identical properties.)

## Gate 1 Novelty Receipt (UTC `2026-12-28T23:20Z–23:22Z`)
- `ls targets/ | grep -iE "bhattacharyya|grigorescu|nordstrom|1008\.4401|matroid.*free|homomorph"`: no matching target (only `bhattacharyya-1201.0330-affine-hereditary-testable` and unrelated `nordstrom-*` targets).
- `tools/novelty_grep.py "matroid freeness" "labeled matroid homomorphism" "Bhattacharyya" "Grigorescu"`: 16 lines across 11/1160 files; none touch `1008.4401` or cycle-matroid homomorphism counterexamples.
- `tools/isitsolved_watch.py query "matroid freeness"` and `"1008.4401"`: `counts={}` on both.
- `tools/arxiv_fetch.py query 'all:"matroid freeness" OR all:"labeled matroid homomorphism"'`: 2 hits (`1008.4401v2` itself and unrelated `2608.01331v2` *Freeness of Arrangements with Regular Underlying Matroids*).
- Crossref `query=Separations+of+Matroid+Freeness+Properties+Bhattacharyya`: no follow-up resolving `1008.4401`'s Section 6 question (returned 2010/2012/2014 triangle/odd-cycle testing papers and unrelated 1987/1996/2022 works).
- GitHub API (`1008.4401 OR "matroid freeness"`): `gh_total=0`.
- Zenodo API (`"matroid freeness" OR "1008.4401"`): `zen_total=0`.
- `search_web` (`"1008.4401"`, `"TR10-136"`, `"labeled matroid homomorphism"`, `"Testing Odd-Cycle-Freeness in Boolean Functions"`): confirmed `TR10-136` / `1008.4401` metadata; zero hits claiming this counterexample or disproof of Section 6.
- Note: Semantic Scholar returned HTTP 429 and OpenAlex free quota was exhausted (`04:40 UTC` reset); ECCC site returned temporarily unavailable; Gate 2 watcher should double-check `1008.4401` / `TR10-136` citers.

## Artifacts
- Proof: `PROOF.md`
- Verifier: `verify.py` (pure stdlib, zero floats, zero banned ops, AST-self-audited)

## Outcome Summary
1. **Strict containment without homomorphism (holds under both Definition 1.1 and injective-$L$ variants):** For the simple cycle graphic matroids $(M(C_3), (0,0,1))$ and $(M(C_4), (0,0,0,1))$ over $\mathbb{F}_2$, every $(M(C_3), (0,0,1))$-free function $f : \mathbb{F}_2^n \to \{0,1\}$ is $(M(C_4), (0,0,0,1))$-free (for all $n \ge 1$), and $(M(C_4), (0,0,0,1))$-freeness is strictly larger (the parity function $f_n(x) = 1 - \sum x_i \bmod 2$ is $(M(C_4), (0,0,0,1))$-free and at Hamming distance $\ge 1/2$ from every $(M(C_3), (0,0,1))$-free function; $\ge 1/2 - 2^{-n}$ for injective $L$). Yet no labeled matroid homomorphism exists in either direction: $(M(C_3), (0,0,1)) \not\to (M(C_4), (0,0,0,1))$ and $(M(C_4), (0,0,0,1)) \not\to (M(C_3), (0,0,1))$.
2. **Exact equality without bidirectional homomorphism (under Definition 1.1):** For $(M(C_3), (0,0,1))$ and $(M(C_5), (0,0,0,0,1))$ over $\mathbb{F}_2$, $(M(C_3), (0,0,1))$-freeness and $(M(C_5), (0,0,0,0,1))$-freeness are the exact same property for all $n \ge 1$ (functions whose $0$-set is $\emptyset$ or a linear subspace of $\mathbb{F}_2^n$), yet $(M(C_3), (0,0,1)) \not\to (M(C_5), (0,0,0,0,1))$.
3. **Infinite families:** For all $k \ge 4$, $(M(C_3), 0^2 1)$-freeness $\subseteq$ $(M(C_k), 0^{k-1} 1)$-freeness (with equality for odd $k$, and equality of $(M(C_4), 0^3 1)$-freeness with $(M(C_{2m}), 0^{2m-1} 1)$-freeness for all $m \ge 2$), while $(M(C_3), 0^2 1) \not\to (M(C_k), 0^{k-1} 1)$ for all $k \ge 4$ and $(M(C_4), 0^3 1) \not\to (M(C_{2m}), 0^{2m-1} 1)$ for all $m \ge 3$.
4. **Scope caveat:** Complete-graph matroid constraints $(M(K_d), \sigma)$ are not refuted by these cycle examples; Section 6's question explicitly asks about "arbitrary labeled graphic matroids, or even arbitrary linear matroids", which are directly refuted.
