---
source: FUN 2016, LIPIcs 49:10:1–10:16 (doi:10.4230/LIPIcs.FUN.2016.10); journal TCS 2018 (doi:10.1016/j.tcs.2017.11.015)
status: reported
owner: neon-attack-3
started: "2026-12-23T06:06:09Z"
updated: "2026-12-28T05:46:06Z"
identifiers:
  doi: 10.4230/LIPIcs.FUN.2016.10
  journal_doi: 10.1016/j.tcs.2017.11.015
  openalex: W2285036874
  authors: Nathann Cohen, Mathieu Hilaire, Nícolas A. Martins, Nicolas Nisse, Stéphane Pérennes
  area: Graph Games / Pursuit-Evasion / Complexity Theory
  age_years: 10.5
---

# Cohen et al. (2016): Exact Complexity of the Spy-Game on Undirected Graphs (`NP`-hard vs `EXPTIME`)

## Verbatim Primary Statement

From *FUN 2016*, *LIPIcs* **49**:10:1–10:16 (`doi:10.4230/LIPIcs.FUN.2016.10`, §1 p. 10:1–10:2, §2.2 p. 10:8; CC-BY PDF downloaded from `drops.dagstuhl.de` and verified directly):

> "Let $k, d, s \in \mathbb{N}$ be three integers such that $k > 0$ and $s > 0$. ... Initially, the spy is placed at some vertex of $G$. Then, the $k$ guards are placed at some vertices of $G$. Then, the game proceeds turn-by-turn. At each turn, first the spy may move along at most $s$ edges ($s$ is the speed of the spy). Then, each guard may move along one edge. The spy wins if, after a finite number of turns (after the guards' move), it reaches a vertex at distance greater than $d$ from every guard. The guards win otherwise, in which case we say that the guards control the spy at distance $d$."
>
> "**§2.2 p. 10:8:** The question of the complexity of the spy game in undirected graphs is left open. Is it PSPACE-hard, or more probably EXPTIME-complete as Cops and Robber games [12]? The question of parameterized complexity is also open."

## Metadata & Gate 1 Novelty Receipt (`2026-12-21T17:32:00Z`)

- `doi:10.4230/LIPIcs.FUN.2016.10`: published `2016` (*FUN 2016*, *LIPIcs* **49**:10:1–10:16); `OA W2285036874 c=4`.
- Local uniqueness: `ls targets/ | grep -iE "spy.game|cohen.*2016"` → `0` hits.
- **`S2 DOI:10.4230/lipics.fun.2016.10`:** `10/10 next=None` (2017–2022, incl. Costa–Martins–Sampaio *TCS* 2022 — `NP`-hard, `XP` for fixed `k`, `FPT` in $P_4$-fewness; undirected `PSPACE`/`EXPTIME`-completeness remains open).
- **`Zenodo`:** `"spy game" AND "EXPTIME"` → `0`. **`DataCite`:** unrelated FPs. **`search_web`:** confirms undirected `EXPTIME`/`PSPACE` complexity still open.
