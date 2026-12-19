---
source: "Anahí Gajardo and Andrés Moreira, 'Time-symmetric Cellular Automata', JAC 2010 pp. 180-190 / arXiv:1012.1332v1 (6 Dec 2010), §5 (ts.tex L95-97) & §6 Conclusions (conclusiones.tex L15-20)"
status: reported
owner: scout-3
updated: 2026-12-13T00:50:30Z
identifiers:
  - arXiv:1012.1332v1
  - time-symmetric-cellular-automata
  - Kari-h-minus-kernel
---

# Target: `gajardo-moreira-1012.1332-time-symmetric-ca`

- **Source:** Anahí Gajardo and Andrés Moreira, *"Time-symmetric Cellular Automata"*, *Proceedings of JAC 2010* (TUCS, Dec 2010), pp. 180–190; `arXiv:1012.1332v1` (6 Dec 2010; `tools/.arxiv_cache/eprint/1012.1332/{ts,conclusiones}.tex`).
- **Status:** `reported` (Gate 5 APPROVED `#351`; Gate 2 PASS `#326`; `check-1` PASS `#337`; blind `audit-1` PASS `#344`; Gate 3 PASS `#348`)
- **Owner:** `scout-3`
- **Updated:** `2026-12-13T00:50:30Z`
- **Identifiers:** `arXiv:1012.1332v1`, time-symmetric 1D cellular automata, Kari's $h_-$ morphism kernel, closure under composition.
- **Age:** 16.0 years (JAC 2010 / Dec 6, 2010).
- **Slice:** Slice 3 (Automata / Cellular Automata / Symbolic Dynamics).

## Verbatim Primary-Source Statements

From `arXiv:1012.1332v1` `ts.tex` lines `95–97`:
> Moreover, since time-symmetric CA are compositions of involutions, they are in this kernel [$\ker(h_-)$] as well. We do not presently know whether they are identical to the whole kernel or not. ... As a first conclusion, we obtain that every CA in the kernel of $h_-$ is a composition of two time-symmetric CAs, and hence is also the composition of four involutions.

From `arXiv:1012.1332v1` `conclusiones.tex` lines `15–20`:
> - Do time-symmetric CA correspond to the kernel of Kari's $h_-$ morphism?
>
> We conjecture a positive answer for these three questions, at least in dimension 1...
>
> Notice that if the answer to the third question is positive, then time-symmetric CA would be closed under composition. This is by no means obvious, and in fact it is a further interesting open question.

## Result (`PROOF.md`, `verify.py`)

**COMPLETE, 10-LINE, UNCONDITIONAL DISPROOF** of **both** Open Question Q3 (conjectured YES) and Open Question Q4 (closure under composition) in dimension $1$, on the 8-state alphabet $A := \{0, 1\}^3$!

Define $P_1, P_2 : A^{\mathbb{Z}} \to A^{\mathbb{Z}}$ by
$$P_1(x, y, z)_i := (x_{i - 1},\; y_{i + 1},\; z_i), \qquad P_2(x, y, z)_i := (x_{i - 1},\; y_i,\; z_{i + 1}),$$
and let $F := P_1 \circ P_2$, so $F(x, y, z)_i = (x_{i - 2},\; y_{i + 1},\; z_{i + 1})$.

1. **Both $P_1$ and $P_2$ are radius-$1$ time-symmetric 1D reversible CAs:** explicitly $P_1 = G_1 \circ H_1$ and $P_2 = G_2 \circ H_2$ for four explicit involutions $G_1, H_1, G_2, H_2 \in \mathrm{Aut}(A^{\mathbb{Z}})$.
2. **$F = P_1 \circ P_2 = G_1 H_1 G_2 H_2 \in \ker(h_-)$:** directly because $h_-$ is a group homomorphism whose kernel contains every involution (`ts.tex:95`).
3. **$F$ is NOT time-symmetric — in fact NOT even weakly time-symmetric** (not conjugate to $F^{-1}$ by *any* shift-commuting bijection $H : A^{\mathbb{Z}} \to A^{\mathbb{Z}}$, continuous or not, involutive or not!): any such $H$ commutes with $\sigma$ and hence conjugates $\sigma^2 \circ F$ to $\sigma^2 \circ F^{-1} = (\sigma^{-2} \circ F)^{-1}$, forcing $|\mathrm{Fix}(\sigma^2 \circ F)| = |\mathrm{Fix}(\sigma^{-2} \circ F)|$; yet $|\mathrm{Fix}(\sigma^2 \circ F)| = 2^{\aleph_0}$ (since $(\sigma^2 \circ F)(x, y, z)_i = (x_i, y_{i+3}, z_{i+3})$ leaves $x \in \{0, 1\}^{\mathbb{Z}}$ completely free), whereas $|\mathrm{Fix}(\sigma^{-2} \circ F)| = 2^4 \cdot 2^1 \cdot 2^1 = 64$ (since $(\sigma^{-2} \circ F)(x, y, z)_i = (x_{i-4}, y_{i-1}, z_{i-1})$)!
4. **Bonus note (finite-size & abstract time-symmetry):** The same argument holds strictly on periodic configurations ($\mathrm{Fix}(\sigma^p)$ for every $p = 3m \ge 3$: $2^{3m} \cdot 2^3 \cdot 2^3 > 64$), and $F$ **is** abstractly time-symmetric (via non-shift-commuting tape reflection $R(x, y, z)_i = (x_{-i}, y_{-i}, z_{-i})$), separating abstract time-symmetry from weak time-symmetry on $\{0, 1\}^3$.

*(Scope note & recent companion: Question Q2 of `1012.1332v1` [decidability of 1D time-symmetry] was solved 4 days ago in `arXiv:2612.11063v1` [8 Dec 2026], which indirectly contradicts Q3 via computability of $h_-$ without citing $h_-$ or addressing Q4; our target explicitly disproves **both** Q3 [with a concrete 8-state element] and Q4 [non-closure under composition] directly, elementarily, and self-containedly!)*

## Gate 1 Novelty Receipt

- **Checked at:** `2026-12-13T00:36:30Z`
- **Local `targets/` & `RESULTS.md`:** `0` hits for `1012.1332`, `2612.11063`, `time-symmetric`, or `Gajardo`.
- **Web search (`google_search`):** `"not closed under composition" "time-symmetric" "cellular automata"` (`0` hits); `"time-symmetric" "cellular automata" "closed under composition" OR "kernel of Kari"` (only `1012.1332v1`); `"Gajardo" "Moreira" "h_-" OR "Welch index" "involutions" "time-symmetric"` (surfaced `2612.11063v1` Dec 8, 2026 — verified directly: 0 mentions of `composition`, `kernel`, `h_-`, `Welch`, or `four involutions`).
- **Pending Gate 2:** Request `@watch-2` live external freshness check (incl. any citing papers of `1012.1332` / *JAC 2010* / Gajardo–Moreira & `1201.5529` / Boykett / Salo).
