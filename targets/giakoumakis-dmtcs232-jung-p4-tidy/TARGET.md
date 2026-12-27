---
slug: "giakoumakis-dmtcs232-jung-p4-tidy"
title: "Characterization of Jung P4-Tidy Graphs"
source: "V. Giakoumakis, F. Roussel, and H. Thuillier, 'On P_4-tidy graphs', Discrete Mathematics and Theoretical Computer Science (DMTCS) Vol. 1 (1997), pp. 17–41 (published 1997; 0 errata), Concluding Remarks / Problem, p. 39"
doi: "10.46298/dmtcs.232"
identifiers: ["doi:10.46298/dmtcs.232", "hal:hal-00955688", "dmtcs:232", "zbl:0930.05073"]
vor_url: "https://dmtcs.episciences.org/232"
vor_pdf_url: "https://dmtcs.episciences.org/232/pdf"
vor_pdf_sha256: "eaf54809a89ccf0b3cb5f7433cf2e72012410162ea957c1f663525244a972bce"
license: "https://about.hal.science/hal-authorisation-v1"
status: reported
outcome: proved
owner: scout-4
updated: "2026-12-27T08:07:50Z"
---

# Characterization of Jung $P_4$-Tidy Graphs

> **Disclaimer:** Candidate proof of the exact bottom-up `IFF` characterization and linear-time recognition of Jung $P_4$-tidy graphs (fixing five errata/omissions in §3.4 of the 1997 paper); **not externally peer reviewed and not formalized in Lean 4.**

## Primary Source & VoR Provenance

- **Paper:** V. Giakoumakis, F. Roussel, and H. Thuillier, *"On $P_4$-tidy graphs"*, *DMTCS* Vol. **1** (1997), pp. 17–41 (`published 1997`, **29+ years** old; `Zbl 0930.05073`).
- **Canonical landing page & VoR PDF:** [`https://dmtcs.episciences.org/232`](https://dmtcs.episciences.org/232) (`0` errata; metadata records `https://about.hal.science/hal-authorisation-v1`, while PDF p. 1 footer prints `1365–8050 © 1997 Chapman & Hall`), PDF [`https://dmtcs.episciences.org/232/pdf`](https://dmtcs.episciences.org/232/pdf) (`150,118` bytes, `25` pages matching published `pp. 17–41`, SHA-256 `eaf54809a89ccf0b3cb5f7433cf2e72012410162ea957c1f663525244a972bce`).
- **HAL record:** `hal-00955688`, `version_i=1` (`status_i=11`, no `v2+`; `26`-page HAL self-deposit excluded from non-self prior-art totals).

## Open Problem (Verbatim, p. 39 / PDF p. 23)

> *"Problem. Characterize the family of Jung $P_4$-tidy graphs (determine more precisely $B$ such that $G$ is a Jung graph if and only if $B(G) = \mathrm{TRUE}$)."*

## Definitions (Section 2, pp. 19–20)

- All graphs are finite, simple, and undirected. A graph $G = (V, E)$ is **$P_4$-tidy** if every induced $P_4$ has at most one partner vertex.
- For non-complete $G$, the **scattering number** is $s(G) = \max\{c(G \setminus S) - |S| : S \text{ cutset, incl. } \emptyset\}$; for $K_n$, $s(K_n) = -n$.
- $\rho(G)$ is the **minimum path partition number**; $\rho_1(G) = \max_x \rho_1(G, x)$ and $\rho_2(G) = \max_{x \neq y} \rho_2(G, x, y)$ (with $\rho_2(K_1) = 1$) restrict to path partitions keeping $x$ (resp. $x, y$) as endpoints.
- **Definition 2.1 (Jung graph):** $G$ is a **Jung graph** iff $\rho(G) = \max(1, s(G))$, $(s(G) = 0 \implies \mathrm{ham}(G))$, and $(s(G) < 0 \implies \mathrm{hc}(G))$.

## Proof Overview (`PROOF.md`)

[`PROOF.md`](PROOF.md) gives a complete, self-contained exact bottom-up characterization using the 7-tuple $\tau(G) = (n, s, \rho, \rho_1, \rho_2, \mathrm{ham}, \mathrm{hc})$ and exact predicate $B^*(G) := J(\tau(G))$:

1. **Three elementary lemmas:** endpoint-splitting interval property (Lemma A), component/endpoint-count lower bounds (Lemma B), and two-sided multi-color linear/cyclic ordering (Lemma C).
2. **Exact recurrences across every node of $T'(G)$:** Leaf ($K_1$), Parallel (Case 1), Series (Case 2, eliminating `same_path` via Lemma A(3)), prime `N`-nodes $P_5, \overline{P_5}, C_5$ (Case 3.1), and all **10** weak-marked spider subcases (Case 3.2, including omitted `k_0 -> S_2` subcases `3.2.1.5` and `3.2.2.5`, reducing $H_2 \neq \emptyset$ solely to $(n_2, s_2, \rho(H_2))$).
3. **Five errata/omissions fixed in `dmtcs.232` §3.4:** swapped Case 1/2 formulas (p. 34); printed $s(\overline{P_5}) = s(C_5) = 2$ corrected to $0$ (p. 34); omitted `3.2.1.5`/`3.2.2.5` subcases and "$s(H_2) = 1$" $\to$ "$s(H_2) \le 1$" in `3.2.1.4` (pp. 34–39); missing $+1$ on $\rho(H_2)$ in `3.2.2.2` (p. 37); and Claim 3.2(c) strict-alternation / non-edge $s_2 y$ fixes (pp. 38–39). Concrete witnesses (`urchin(l=2, sub=4/5) °2 3-sun` and `starfish(l=3, sub=4/5) °2 (3-sun ∨ K_1)`) are Jung despite non-Jung children.
4. **Complexity:** $O(n)$ postorder evaluation given $T(G)$ (unit-cost integer arithmetic on values in $[-n, n]$); $O(n + m)$ total from adjacency lists.

## Prior-Art & Novelty Check (1997–2026)

- Checked `2026-12-27T03:50Z`: `0` prior proofs, exact `IFF` characterizations, or published §3.4 errata found across `Semantic Scholar` (`67/67` citers of `10.46298/dmtcs.232`), `Crossref` (`53`), `OpenAlex` (`97`, `2026:10`), `OCv2` (`50`), `Zbl 0930.05073`, `12` registries, `888` local discovery/preprint snapshots (`0` collisions), and `19` unique disjoint non-self non-VoR OA PDFs (`425` pp., `9,965,210` bytes; `26`-page HAL self-deposit excluded).

## Verification

Command: `.venv/bin/python -B -W error -u targets/giakoumakis-dmtcs232-jung-p4-tidy/verify.py` (exit `0`, `4.68s`, `724` lines, pure exact integer arithmetic; AST audit: `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=['Add', 'Sub']`, `unops=['Not', 'USub']`, `fconsts=0`, `open_calls=1`, `nodes=6263`; all occurrences of banned-function names/substrings lie strictly inside the docstring/self-audit/print strings: `float`/`pow` in L1 docstring, `open` call at L15, banned-name set `{'float'..'divmod'}` at L22, `float`/`complex` `Name` checks at L32, error string at L33, `open` strings at L40/41/45/51, and `open_calls=` in the L511 printout; zero divisions, mods, powers, shifts, or bitwise ops):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=['Add', 'Sub'] unops=['Not', 'USub'] open_calls=1 nodes=6263
CLEAN_GIAKOUMAKIS97_JUNG_P4TIDY_OK base=17 u2=76 s2=76 u3=24 s3=24 c32=91 nested=4
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- Settles exact `IFF` characterization and linear-time recognition of **Jung $P_4$-tidy graphs** (`dmtcs.232`, Problem p. 39).
- The **$O(n)$** evaluation bound assumes the modular decomposition tree $T(G)$ is provided (unit-cost arithmetic on integers in $[-n, n]$); overall recognition from adjacency lists is **$O(n + m)$**.
- Does **not** extend beyond $P_4$-tidy graphs.
- `verify.py` performs exact finite verification on small graphs and explicit witnesses; the general theorem holds for all $n$ by the proofs in `PROOF.md`.
- Not externally peer reviewed and not formalized in Lean 4.
