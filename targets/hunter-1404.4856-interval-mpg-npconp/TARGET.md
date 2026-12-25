---
title: "Interval mean-payoff games are in NP intersect coNP"
source: "Paul Hunter & Jean-François Raskin, \"Quantitative games with interval objectives\", FSTTCS 2014, LIPIcs 29:365-377 (doi:10.4230/LIPIcs.FSTTCS.2014.365), Conjecture 1 (p. 371)"
status: reported
owner: scout-4
updated: 2026-12-25T12:37:05Z
vor_url: "https://drops.dagstuhl.de/storage/00lipics/lipics-vol029-fsttcs2014/LIPIcs.FSTTCS.2014.365/LIPIcs.FSTTCS.2014.365.pdf"
license: "CC-BY 3.0"
identifiers:
  - "arXiv:1404.4856v1"
  - "doi:10.4230/LIPIcs.FSTTCS.2014.365"
---

# `hunter-1404.4856-interval-mpg-npconp`

- **Source:** Paul Hunter & Jean-François Raskin, *"Quantitative games with interval objectives"*, *Proceedings of FSTTCS 2014*, *LIPIcs* **29**:365–377 (Dec. 2014; **12.0 years** since VoR; `doi:10.4230/LIPIcs.FSTTCS.2014.365`, `https://drops.dagstuhl.de/storage/00lipics/lipics-vol029-fsttcs2014/LIPIcs.FSTTCS.2014.365/LIPIcs.FSTTCS.2014.365.pdf`, pure OA under `CC-BY 3.0`, `https://creativecommons.org/licenses/by/3.0/legalcode`; `arXiv:1404.4856v1`, Apr. 2014; no paywalled journal extension).

## Verbatim Open Problem Statement

From *FSTTCS 2014* VoR, Section 4 (*Mean-payoff games*, *Upper bounds*), p. 371:
> We observe that although the players may require infinite memory for a winning strategy, Algorithm 1 shows that a winning strategy can be succinctly represented by $2r$ positional sub-strategies. It is not clear that given such a certificate whether there exists an efficient algorithm for computing the winning region, however we believe that this is the case. By the symmetry of the roles of the players, such an algorithm would show that the interval mean-payoff game is both in $\mathsf{NP}$ and $\mathsf{coNP}$.
>
> **Conjecture 1.** *Determining if Eve wins an interval mean-payoff game is in $\mathsf{NP} \cap \mathsf{coNP}$.*

Relevant definitions (VoR Section 1, p. 366; Section 2, pp. 367–368; Section 4, pp. 369–372):
- Game graph $G = (V, V_\exists, E, w, q_0)$ with integer weights $w : E \to \mathbb{Z}$ (binary encoded, max absolute value $W$), every vertex having out-degree $\ge 1$.
- Payoff $\underline{MP}(\pi) = \liminf_{k \to \infty} \frac{1}{k} w(\pi[..k])$ (and $\overline{MP}$ reduces to $\underline{MP}$ by negating weights and endpoints, Section 2, p. 368).
- Objective $I = I_1 \cup \dots \cup I_r$, a finite union of real intervals with rational endpoints encoded in binary (cf. Section 4, p. 370); includes open, closed, half-open, unbounded, singleton, and punctured intervals (singleton gaps).
- Eve wins from $q_0$ iff she has a (possibly infinite-memory) strategy ensuring $\underline{MP}(\pi) \in I$ for all consistent plays $\pi$.

## Settlement

We **prove** the conjecture: **deciding if Eve wins an interval mean-payoff game $(G, I)$ (for arbitrary integer weights and arbitrary finite unions of $r$ intervals with rational endpoints, all encoded in binary) is in $\mathsf{NP} \cap \mathsf{coNP}$**. The self-contained proof is in [PROOF.md](PROOF.md) and verified by [verify.py](verify.py).

- **Core result:** We construct a recursive layered certificate $\mathcal{C}$ for $(U, I, T_E) := (U, I, T_E, V \setminus (U \cup T_E))$ (winning region with Eve-win sink $T_E$ and Adam-win sink $T_A = V \setminus (U \cup T_E)$) of size at most $2 c(I) |U| \le 4 r |U|$ vertex tags/edges ($O(r |V| \log |V|)$ bits), deterministically verifiable in polynomial time via Bellman–Ford negative-cycle checks (with $(U, T_E)$-closure checked at the $I = \mathbb{R}$ base case). By complete determinacy (proved self-containedly in `PROOF.md`, also fixing the minor $a \notin I$ gap in VoR Lemma 4, p. 371), Eve wins from $q_0$ iff she has a certificate for $(U, I, \emptyset)$ with $q_0 \in U$, and Adam wins from $q_0$ iff he has a certificate for $(U, \mathbb{R} \setminus I, \emptyset)$ in $\overline{G}$ with $q_0 \in U$.
- **Scope & non-claims:**
  - Assumes standard Turing-machine input encoding: finite graphs with binary-encoded integer weights and finite unions of intervals with binary-encoded rational endpoints (plus $\pm\infty$).
  - Works for both $\underline{MP}$ and $\overline{MP}$ (by negation).
  - Does **not** prove $\mathsf{P}$ or $\mathsf{UP} \cap \mathsf{coUP}$ or quasipolynomial time (consistent with the parity-game lower bound in VoR Theorem 7, pp. 371–372).
  - Does **not** address interval discounted-sum games (VoR Section 5, pp. 372–374) or interval total-sum games (VoR Section 6, pp. 375–376).

## Step-0 Novelty Receipt (`2026-12-23T00:23Z–00:28Z`)

- **Local `targets/` & `tools/novelty_grep.py`:** `0` dir-name hits, `0` `TARGET.md` content hits, `0/451` lines in `novelty_grep.py`.
- **`tools/isitsolved_watch.py query --no-fail`:** `interval mean-payoff` `{}`; `1404.4856` `{}`.
- **`arXiv` API:** `1404.4856v1` is latest (`2014-04`); `all:"interval mean-payoff"` `0`; `all:"interval objectives" AND all:"mean-payoff"` only `1404.4856v1`.
- **`CrossRef` / `OpenCitations v2`:** `10.4230/LIPIcs.FSTTCS.2014.365` confirmed via `search_web` (`LIPIcs` **29**:365–377, 2014); `OCv2` `0`, `CR` `404` (LIPIcs 2014 DOI not indexed in CR), CR bibliographic search returned only unrelated/earlier papers (`10.1007/s00236-013-0182-6`, `10.1016/j.tcs.2017.03.038`).
- **`DataCite` / `Zenodo` / `HAL` / `Figshare` / `HuggingFace` / `HX` / `GitHub`:** `DC` `0`, `ZN` `0`, `HAL` `0`, `FS POST` `0`, `HF` `0`, `HX` `404`, `Palomar/GH repos` `0`, `GH issues` `9` (all unrelated finance/ML/Lean PRs).
- **`search_web` (5 queries):** confirmed `Conjecture 1` originates in Hunter & Raskin (*FSTTCS 2014*, `doi:10.4230/LIPIcs.FSTTCS.2014.365`, `1404.4856v1`); no follow-up paper resolving general interval mean-payoff games into `NP ∩ coNP` surfaced (existing results prove `NP ∩ coNP` only for single intervals or fixed $r$ via Turing reductions to threshold games).
- **Honest residuals:** `S2` `429` (both `ARXIV:1404.4856` and `paper/search`; `DOI:10.4230/LIPIcs.FSTTCS.2014.365` `404`), `OA` `429` (daily quota), `DBLP` PoW; *LIPIcs* VoR PDF (`CC-BY 3.0`, pp. 365–377) subsequently checked for Conjecture 1 wording, Figures 1–2, and open-access status.
