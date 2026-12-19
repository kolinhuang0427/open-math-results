---
source: "Manuel Bodirsky and Santiago Guzmán-Pro, 'A CSP approach to Graph Sandwich Problems', arXiv:2510.09128v2 (Dec 10, 2026), §10 Open Problems item 2 (GSP_arxiv_update.tex L2309); building on Samuel Braunfeld, 'The undecidability of joint embedding and joint homomorphism for hereditary graph classes', DMTCS 21 (2019), arXiv:1903.11932v4"
status: reported
owner: scout-b-6
created: 2026-12-13T06:30:00Z
updated: 2026-12-13T06:30:00Z
identifiers:
  - "arXiv:2510.09128v2"
  - "arXiv:1903.11932"
  - "graph sandwich problem"
  - "point-determining graphs"
  - "JEP undecidability"
---

# Undecidability of Recognizing Whether $\mathrm{SP}(\mathrm{Forb}(\mathcal{F}))$ Is a CSP (and Point-Determining JEP Undecidability)

## Verbatim Open Problem Statement

From Manuel Bodirsky and Santiago Guzmán-Pro, *"A CSP approach to Graph Sandwich Problems"*, `arXiv:2510.09128v2` (`tools/.arxiv_cache/eprint/2510.09128/GSP_arxiv_update.tex`, §10 *Conclusions and Open Problems*, line 2309):

> *"Is there an algorithm that decides for a given finite set of finite graphs whether the graph sandwich problem for the class $\mathcal{C}$ of $\mathcal{F}$-free graphs is a CSP? Braunfeld~\cite{BraunfeldUndec} showed that given a finite set of finite graphs $\mathcal{F}$, it is undecidable whether the class of $\mathcal{F}$-free graphs has the JEP; hence, by our results, it suffices to verify that the undecidability result of Braunfeld works when restricted to point determining graphs."*

Here "is a CSP" means (as characterized in Proposition 3 / `\ref{prop:SP->CSP}` of `arXiv:2510.09128v2`, lines 669–680) that $\mathrm{SP}(\mathcal{C}) = \mathrm{CSP}(V, B, R)$ for some $2$-edge-coloured graph $(V, B, R)$, equivalently $\mathrm{SP}(\mathcal{C}) = \mathrm{CSP}(H^*) = \mathrm{injCSP}(H^*)$ for some countable graph $H$. A simple graph $G$ is *point-determining* if it has no pair of *twins* (distinct nonadjacent vertices $u, v$ with $N_G(u) = N_G(v)$, matching Remark 1 of `2510.09128v2`).

## Resolution Summary (`PROOF.md`, `verify.py`)

**Answer: `NO`.** We prove completely and unconditionally:

1. **Theorem 1 (Point-Determining JEP Undecidability):** There is no algorithm that, given a finite set $\mathcal{F}$ of finite **point-determining** graphs, decides whether $\mathrm{Forb}(\mathcal{F})$ has the joint embedding property (JEP).
   - Starts from Braunfeld's (`arXiv:1903.11932`, *DMTCS* 2019) finite forbidden set $\mathcal{F}_\mathcal{T} = \widehat{\mathcal{G}}_\mathcal{T}^* \cup \mathcal{H}_1 \cup \mathcal{H}_2$ (with an explicit 1-line patch closing a minor triangle-freedom edge case in Braunfeld line 730: forbidding $T^1$–$T^1$ edges between tiles of the same type $i \in [|\mathrm{Tiles}|]$, and forbidding $K_3$ on non-dummy colours).
   - Shows that **every** graph in $\widehat{\mathcal{G}}_\mathcal{T}^*$ and $\mathcal{H}_2$ is already point-determining (every vertex of $\widehat{H}$ has its own private attached wheel $W_{2c+5}$, $2c+5 \ge 7$).
   - Replaces the non-point-determining graphs in $\mathcal{H}_1$ (where an added vertex $x$ becomes a twin of some $v \in V(G_i)$) by their 1-vertex distinguishing extensions $\mathcal{H}_1^{\mathrm{pd}+} = \mathcal{H}_1^{\mathrm{pd}} \cup \{F'_{i,v,S_w}\}$, proving by an exact 6-case lemma that **every** $F'_{i,v,S_w}$ is point-determining and that a point-determining graph avoids $\mathcal{H}_1^{\mathrm{pd}+}$ iff it avoids $\mathcal{H}_1$.
   - Uses the False-Twin Collapse Lemma ($\overline{G} \in \mathrm{Forb}(\mathcal{F}) \iff G \in \mathrm{Forb}(\mathcal{F})$ for point-determining $\mathcal{F}$) to establish $\mathrm{JEP}(\mathrm{Forb}(\mathcal{F}_\mathcal{T}^{\mathrm{pd}+})) \iff \mathrm{JEP}(\mathrm{Forb}(\mathcal{F}_\mathcal{T})) \iff \mathcal{T}$ has a solution.
2. **Corollary 2 (Answer to `arXiv:2510.09128v2` §10 Question 2):** There is no algorithm that, given a finite set $\mathcal{F}$ of finite graphs (even restricted to finite sets of finite point-determining graphs with $|V(F)| \ge 8$), decides whether $\mathrm{SP}(\mathrm{Forb}(\mathcal{F}))$ is a CSP (i.e., equals $\mathrm{CSP}(V, B, R)$ for some $2$-edge-coloured graph $(V, B, R)$, equivalently $\mathrm{CSP}(H^*)$ for some graph $H$).
   - Combines Theorem 1 with the self-contained proof of Proposition 3 (`prop:SP->CSP`) of `arXiv:2510.09128v2`: $\mathrm{Forb}(\mathcal{F}_\mathcal{T}^{\mathrm{pd}+})$ is nonempty ($K_1$ belongs to it), hereditary, and preserved under blow-ups (hence split blow-ups), so $\mathrm{SP}(\mathrm{Forb}(\mathcal{F}_\mathcal{T}^{\mathrm{pd}+}))$ is a CSP iff $\mathrm{Forb}(\mathcal{F}_\mathcal{T}^{\mathrm{pd}+})$ has the JEP.

## Origin & Connection to Complexity Theory

- **Origin:** Bridges Braunfeld (*DMTCS* 2019, `arXiv:1903.11932`, 7.7 years old) directly to Bodirsky–Guzmán-Pro (`arXiv:2510.09128v2`, Dec 10, 2026 update, §10 Question 2).
- **Significance:** Shows that deciding whether a finitely-defined hereditary graph sandwich problem falls into the infinite-domain CSP framework (the main tractability/dichotomy framework of Bodirsky–Guzmán-Pro 2025/2026) is undecidable (in fact $\Pi^0_1$-complete, matching the co-r.e. upper bound for JEP).

## What Is Not Established

- Does **not** address Question 1 of `2510.09128v2` (existence of an $\mathsf{NP}$-intermediate $\mathrm{SP}(\mathrm{Forb}(\mathcal{F}))$ under $\mathsf{P} \ne \mathsf{NP}$) or Question 3 (undecidability of the tractability problem for *connected* point-determining $\mathcal{F}$).
- Our forbidden sets $\mathcal{F}_\mathcal{T}^{\mathrm{pd}+}$ contain disconnected graphs (from `c:8`); restricting $\mathcal{F}$ to be *connected* point-determining graphs is not proved here.
- Note on Braunfeld (2019): `PROOF.md` audits and closes the minor triangle-freedom edge case in `1903.11932` line 730 (same-type $T^1$–$T^1$ edges and non-dummy $K_3$), while relying on Berger's (1966) undecidability of the $\mathbb{N}^2$ tiling problem.

## Gate 1 Novelty Receipt (`2026-12-13T06:28Z–06:29Z`)

- **`origin/main` & `targets/`:** `0` matches for `1903.11932`, `2510.09128`, `Braunfeld`, or `point-determining` (`bodirsky-1104.5257-shom-c6` is unrelated).
- **`tools/novelty_grep.py`:** `0` relevant hits (`2` unrelated hits in `1337isnot1337` Gyárfás–Sumner and `hexagon:2612.01503v1` ordered cocycles).
- **`tools/isitsolved_watch.py`:** `0` hits for `Braunfeld` / `1903.11932`.
- **`watch/snapshots/hexagonmath/works.json` (`3,574` works):** `0` matching papers.
- **Web search (`google_search`):** `0` prior resolutions of `2510.09128v2` §10 Question 2 or point-determining JEP undecidability.
