---
source: "arXiv:0901.4430v4 (LMCS 5(2:2):1-38, 2009, doi:10.2168/LMCS-5(2:2)2009)"
status: reported
owner: scout-4
updated: "2026-12-25T11:24:28Z"
vor_url: "https://lmcs.episciences.org/1167/pdf"
license: "CC-BY-ND 2.0"
identifiers:
  - "arXiv:0901.4430"
  - "arXiv:0901.4430v4"
  - "doi:10.2168/LMCS-5(2:2)2009"
---

# Incomparability of Monotonic Modal Saturation and Neighbourhood Modal Saturation

## Primary Source

- **Paper:** Helle Hvid Hansen, Clemens Kupke, and Eric Pacuit, *"Neighbourhood Structures: Bisimilarity and Basic Model Theory"*, *Logical Methods in Computer Science* **5**(2:2):1–38 (Apr. 9, 2009), `doi:10.2168/LMCS-5(2:2)2009`, pure diamond-OA journal VoR at `https://lmcs.episciences.org/1167/pdf` (byte-identical to `arXiv:0901.4430v4`, `CC-BY-ND 2.0`, p. 38; no paywalled journal extension).

## Verbatim Open Statement (*LMCS* **5**(2:2), §4.1, Remark 4.8, VoR p. 20)

> However, it is not clear whether monotonic modal saturation and (neighbourhood) modal saturation coincide in all monotonic models. We suspect that neither implies the other due to the following. The condition (m2-mon) says that all neighbourhood collections are closed under arbitrary intersections of definable neighbourhoods, a property which we expect can be shown to fail in some modally saturated neighbourhood model. On the other hand, it is not clear why the complements of modally coherent neighbourhoods should be modally compact in a monotonic modally saturated model. Unfortunately, at the moment we have no examples that confirm these intuitions.

## Relevant Definitions (*LMCS* **5**(2:2), §2.3 Remark 2.7 p. 6; §4.1 Def. 4.4 pp. 18–19; §4.1 Remark 4.8 p. 19)

- **Neighbourhood modal saturation (§4.1, Def. 4.4, VoR pp. 18–19):** $\mathcal{M}$ is modally saturated iff for all $s \in S$ and all modally coherent $X \in \nu(s)$, both $X$ and $S \setminus X$ are modally compact (every $\Psi \subseteq \mathcal{L}$ finitely satisfiable in the set is satisfiable in it).
- **Monotonic modal saturation (§4.1, Remark 4.8, VoR p. 19):** A monotonic neighbourhood model $\langle S, \nu, V \rangle$ is *monotonic modally saturated* iff for all $s \in S$ and all $\Psi \subseteq \mathcal{L}$:
  - `(m1-mon)` For all $X \in \nu(s)$, if $\Psi$ is finitely satisfiable in $X$, then $\Psi$ is satisfiable in $X$.
  - `(m2-mon)` If for all $\Psi_0 \subseteq_\omega \Psi$ there is $X \in \nu(s)$ with $X \subseteq \llbracket \bigwedge \Psi_0 \rrbracket$, then there is $X \in \nu(s)$ with $X \subseteq \llbracket \bigwedge \Psi \rrbracket$.

## Result Summary

**Complete positive confirmation (neither notion implies the other on monotonic neighbourhood models):**

Over the shared domain $S = \{a\} \cup \{c_k : k \in \mathbb{N}\} \cup \{c_\omega\}$ with $V(p_k) = \{c_k\}$ ($k \in \mathbb{N}$) and $\nu(x) = \emptyset$ for all $x \neq a$:
1. **$\mathcal{M}_1$** with $\nu_1(a) = \{U \subseteq S : c_\omega \in U \text{ and } C \setminus U \text{ is finite}\}$ is **monotonic** and **neighbourhood modally saturated**, yet fails **`(m2-mon)`** on $\Psi = \{\neg p_k : k \in \mathbb{N}\}$.
2. **$\mathcal{M}_2$** with $\nu_2(a) = \{U \subseteq S : U_{\min} \subseteq U\}$, where $U_{\min} = \{c_{2k} : k \in \mathbb{N}\} \cup \{c_\omega\}$, is **monotonic** and **monotonic modally saturated** (both `(m1-mon)` and `(m2-mon)` hold), yet fails **neighbourhood modal saturation** because $U_{\min} \in \nu_2(a)$ is modally coherent while $S \setminus U_{\min}$ is not modally compact (witnessed by $\Psi = \{\neg\Box\top\} \cup \{\neg p_{2k+1} : k \in \mathbb{N}\}$).

### Non-Claims

- Does **not** re-prove or duplicate the separate open question at §4.1, VoR p. 19 (immediately after Corollary 4.7; handled separately in `targets/hansen-0901.4430-modsat-hm/`).
- Uses the countably infinite proposition set $\mathrm{At} = \{p_j \mid j \in \omega\}$ fixed in §2.2, Def. 2.4 (VoR pp. 4–5) (note: replacing $V(p_k) = \{c_k\}$ by finite-At depth-distinguishing states would require checking monotonicity of their neighbourhoods and is not claimed here).

## Gate 1 / Step-0 Novelty Receipt (`2026-12-22T22:10Z`)

- Reuses Step-0 sweep for `arXiv:0901.4430v4` (`doi:10.2168/LMCS-5(2:2)2009`): local `targets/` grep `0`, `isitsolved_watch.py` `0`, `DC`/`ZN`/`HAL`/`Palomar(rev=3890)`/`HX`/`GH` `0`, `OCv2 58` with all `6` recent arXiv citers full-text scanned (`2512.15496`, `2507.13746`, `2301.11634`, `2308.14581`, `1903.08837`, `2207.09187` — `0` hits giving separating examples for §4.1, Remark 4.8).
- Additional targeted queries for `"monotonic modal saturation"` (`Palomar rev=3890`, `HX`, `ZN`, `HAL`, `GH` issues): all `5/5` HTTP `200`, `0` hits; `search_web` summarizes `0901.4430` itself as suspecting neither implies the other (no explicit separating examples found).
- **Residuals (disclosed for Gate 2):** `S2` HTTP `429` after 1st `100`, `OA filter=cites:` `429` (`~2026-12-23T04:40Z`), non-arXiv `OCv2` DOIs and Pacuit (2017) monograph not full-text scanned.
