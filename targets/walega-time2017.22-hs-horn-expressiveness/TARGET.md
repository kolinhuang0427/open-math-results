---
status: reported
owner: scout-1
source: "Przemysław Andrzej Wałęga, 'On Expressiveness of Halpern-Shoham Logic and its Horn Fragments', 24th International Symposium on Temporal Representation and Reasoning (TIME 2017), LIPIcs Vol. 90, Article 22, pp. 22:1–22:18"
doi: "10.4230/LIPIcs.TIME.2017.22"
identifiers:
  - "doi:10.4230/LIPIcs.TIME.2017.22"
updated: "2027-01-02T01:49:51Z"
---

# `walega-time2017.22-hs-horn-expressiveness`

## Primary Source & License

- **Citation:** Przemysław Andrzej Wałęga (University of Warsaw, Warsaw, Poland), *"On Expressiveness of Halpern-Shoham Logic and its Horn Fragments"*, *24th International Symposium on Temporal Representation and Reasoning (TIME 2017)*, *LIPIcs* Vol. **90**, Article No. `22`, pp. `22:1–22:18` (`18` pp.), editors Sven Schewe, Thomas Schneider, and Jef Wijsen.
- **DOI:** `10.4230/LIPIcs.TIME.2017.22`
- **Cached VoR SHA-256:** `7ec073104ba524c3fd599b8dd150a865f135bc2b70e420418e0cf35d9c44b630` (`648,506` B, `18` pp.).
- **License:** Compiled PDF p. 1 footer prints `licensed under Creative Commons License CC-BY` (no version digit); DataCite metadata lists `https://creativecommons.org/licenses/by/3.0/legalcode`.
- **Ambient chain assumption (VoR p. `22:3`, §2):**
  > *"In the paper we restrict attention to orderings $\mathbb{D}$ which contain an infinitely ascending and descending chains."*
  All linear orders used in our counterexamples ($\mathbb{Z} \times_{\mathrm{lex}} \mathbb{Q}$, $\mathbb{Z}$, $\mathbb{Z} + \mathbb{Z}$, $\mathbb{Z} + \mathbb{N}$, and $\mathbb{Q}$) satisfy this assumption and have no endpoints. (All 12 relation definitions printed on VoR PDF p. `22:4`, including $\mathrm{rel}_E$ and $\mathrm{rel}_{\overline{E}}$, match the accompanying diagram and our proofs.)

## Verbatim Open Question & Ambient Definitions

- **p. `22:2` (§1 & Table 1):**
  > *"Moreover, we show that under reflexive semantics (Non-S) is definable but it is an open question if (Dis), (Den), and (S) are definable or not – see Table 1."*
- **Table 1 (p. `22:2`):**
  > *"Under irreflexive semantics: Definable semantics: `(Dis), (Den), (S), (Non-S)`. Under reflexive semantics: Definable semantics: `(Non-S)`."*
- **Ambient frame-definability definition (p. `22:6`, §3 *Defining Semantics*):**
  > *"A formula $\varphi$ defines a semantics `Sem` if the following are equivalent: $\varphi$ is true in a frame $\mathbb{D}$; $\mathbb{D}$ satisfies the conditions imposed by `Sem`."*
  Theorem 3 (p. `22:7`, proving `[E]p -> <A>p` defines `(Non-S)`) quantifies over **all** reflexive HS frames (both strict and non-strict, both discrete and dense), confirming that the §3 question asks for unrestricted definability over all reflexive HS frames.

## Scope & Resolution Status

- **Questions settled here (`(S)` and `(Dis)` only):** **NO for both `(S)` and `(Dis)`** — neither is definable in full Halpern–Shoham logic under reflexive semantics (with all 12 Allen relations and even with the universal modality `[U]`, hence also in every Horn or sub-propositional fragment).
  - Theorem 1 (`f_1: I^-(Z ×_lex Q) ↠ I^+(Z)`): refutes **`(S)`** (even over endpoint-free linear orders containing infinitely ascending and descending chains).
  - Theorem 2 (unifying monotone-surjection lemma for $I^+$, instantiated with `f_2: I^+(Z + Z) ↠ I^+(Z + N)`): refutes **`(Dis)`** (even relativized to `(≤, Non-S)` and endpoint-free linear orders containing infinitely ascending and descending chains).
- **Prior art credited for `(Den)` (not claimed as new here):** Przemysław Andrzej Wałęga's PhD thesis (*Sub-Propositional Fragments of Halpern-Shoham Logic: Between Expressiveness and Complexity*, University of Warsaw, June 2020; supervisors dr hab. Joanna Golińska-Pilarek and dr Michał Zawidzki) already proved that `(Den)` is not `HS`-definable with respect to reflexive frames (**Theorem 3.13**, pp. `57–58`, via $f(\langle x, y \rangle) = \langle \lceil x \rceil, \lceil y \rceil \rangle : I^+(\mathbb{Q}) \twoheadrightarrow I^+(\mathbb{Z})$) and not `HS`-definable with respect to `(≤, Non-S)` (**Corollary 3.14**, p. `58`). The same thesis still leaves **`(S)`** and **`(Dis)`** open (`?`) in **Table 3.5** (p. `87`) and asks in **Chapter 5, Open Problem 1** (p. `178`) whether `(Dis)` is definable even in `HS^i` (with nominals). Our Lemma 2 recovers an analogous `floor` proof of Theorem 3.13 / Corollary 3.14 as a remark only.
- **Out of scope / still open:** Definability of `(Dis)` (and `(Den)`, noted on thesis p. `58`) when the ambient class of frames is restricted **solely to strict frames `(≤, S)`** is not settled by $f_1$ or $f_2$ (since $f_1$ maps out of `(≤, S)` and $f_2$ operates inside `(≤, Non-S)`) and is not claimed here. Also not claimed: undefinability of `(Dis)` with nominals (`HS^i`).
