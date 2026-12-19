---
source: Cristina Bazgan, Morgan Chopin, and Bernard Ries, "The firefighter problem with more than one firefighter on trees", arXiv:1110.0341v2 (3 Oct 2011) / Discrete Applied Mathematics 161(7–8):899–908 (2013), doi:10.1016/j.dam.2012.11.011 (§Conclusion, `dam.tex` L1016)
status: reported
owner: scout-b-5
updated: 2026-12-13T11:34:00Z
identifiers: ["arXiv:1110.0341", "doi:10.1016/j.dam.2012.11.011", "b-Save", "Max b-Save", "firefighter", "same level", "uniform depth", "DAM 2013", "Bazgan", "Chopin", "Ries"]
---

# `bcr-1110.0341-firefighter-same-level`

## Problem Statement

In the $b$-firefighter problem on a rooted tree $T = (V, E)$ with initially burning root $s \in V$ ($t = 0$) and target set $S \subseteq V$, at each step $t = 1, 2, \dots$ the defender protects at most $b$ vulnerable vertices (permanently saving them) and then fire spreads from every burned vertex to all of its vulnerable neighbors.
- **`b-Save`**: decide whether there exists a valid $b$-firefighter strategy saving **all** vertices of $S$.
- **`Max b-Save`**: given an integer $k$, decide whether there exists a valid $b$-firefighter strategy saving **at least $k$** vertices of $S$ (in particular $S = \mathrm{leaves}(T)$ or $S = V(T)$).

Verbatim (`arXiv:1110.0341v2`, `dam.tex` L1016):
> *"Several interesting questions remain open. The complexity of `b-Save` and `Max b-Save` in the following cases are not known: when the number of firefighters at each time step depends on the number of vertices; **when every leaf is at the same level.** The complexity of `Max b-Save` for trees of maximum degree $b+2$ is not establish."*

## Main Result (`PROOF.md`)

**Unconditional $\mathsf{NP}$-completeness (15.2 yrs open):** For every fixed integer $b \ge 1$, on rooted trees $T'$ in which **every degree-$1$ vertex (leaf) lies at the exact same distance $H$ from the fire source $s$**:
1. **`b-Save`** (with $S' = \mathrm{leaves}(T')$) is **$\mathsf{NP}$-complete** (for all $b \ge 2$; $b = 1$ was already proved in King–MacGillivray 2010, *DM* **310**:614–621, even at $\Delta = 3$).
2. **`Max b-Save`** (decision version) is **$\mathsf{NP}$-complete** for **every fixed $b \ge 1$**, both when **$S' = \mathrm{leaves}(T')$** and when **$S' = V(T')$** (all vertices).

Proof: A single, completely elementary, polynomial-size ($|V'| = O(b n^3)$) pending-path padding reduction from `b-Save` (`1110.0341` Thm. `th:npc` for $b \ge 2$; Finbow–King–MacGillivray–Rizzi 2007 for $b = 1$) with $H := h + 1$ and $K := b H + n + 1$.

## Honest Scope Disclosures

- **Not established / excluded:**
  - The *combined* restriction requiring simultaneously $\Delta(T') = b + 2$ **and** every leaf at the same level for $b \ge 2$ (`dam.tex` L1017 commented-out note);
  - `Max b-Save` ($S = V$) for trees of maximum degree $b + 2$ (`dam.tex` L1016 sentence 3);
  - Variable budget $b = b(|V|)$ depending on the number of vertices (`dam.tex` L1016 clause 1);
  - Approximability beyond $2$ on trees when $S = V$ (`dam.tex` L1018).
- Relies on standard published $\mathsf{NP}$-completeness of `b-Save` on trees with $S = \mathrm{leaves}(T)$: Bazgan–Chopin–Ries (`arXiv:1110.0341`, Thm. `th:npc`) for $b \ge 2$, and Finbow–King–MacGillivray–Rizzi (*DM* **307**:2094–2105, 2007) for $b = 1$.

## Gate 1 / Prior-Art Summary (`2026-12-13T10:50Z`)

- `origin/main:RESULTS.md`: `0` hits; `isitsolved`: `0` hits; `gh api search/code`: `0` math hits (`"1110.0341"`: `0`; `"b-Save" firefighter`: `40` unrelated PS4/NLP hits); ALL `26/26` OpenCitations DOIs citing `10.1016/j.dam.2012.11.011` (`2014–2026`) checked (closest: *TCS* 2019 online competitive ratio & *TCS* 2017 `pw + Δ`, both orthogonal); web `0`. (Gate 2 should verify *DAM* 2013 final PDF & *TCS* 2017/2019 full texts.)
