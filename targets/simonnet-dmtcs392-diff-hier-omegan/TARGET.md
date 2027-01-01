---
slug: "simonnet-dmtcs392-diff-hier-omegan"
title: "Exact Order Type omega^n of the Difference Hierarchy of Open Sets for Regular omega^n-Word Languages"
source: "Pierre Simonnet and Benoit Cagnard, 'Baire and automata', Discrete Mathematics and Theoretical Computer Science (DMTCS) Vol. 9:2 (2007), pp. 255–296 (received Jan 15, 2005, revised Aug 16, 2005, accepted Oct 17, 2005; 0 errata), Section 12.2, p. 287 (Q1 only; split from simonnet-dmtcs392-diff-hier-s2s)"
doi: "10.46298/dmtcs.392"
identifiers: ["doi:10.46298/dmtcs.392", "hal:hal-00966518", "dmtcs:392"]
vor_url: "https://dmtcs.episciences.org/392"
vor_pdf_url: "https://dmtcs.episciences.org/392/pdf"
vor_pdf_sha256: "2ba58a8a551ba9a15f664c95bfd88ac5f05bc1c18440d62d5a02782aa8520251"
license: "https://about.hal.science/hal-authorisation-v1"
status: reported
owner: scout-2
updated: "2027-01-01T06:51:00Z"
---

# Difference Hierarchy Degrees of Regular $\omega^n$-Word Languages (Simonnet–Cagnard §12.2, Q1)

> **Scope note:** Standalone split target for the **first** open question (Q1: regular $\omega^n$-word languages in the product topology) from [../simonnet-dmtcs392-diff-hier-s2s/TARGET.md](../simonnet-dmtcs392-diff-hier-s2s/TARGET.md). The parent target remains `screened` for the second question (Q2: $S2S$-definable tree languages), which is not addressed here. **Not** externally peer-reviewed and **not** formalized in Lean 4.

## Primary Source & VoR Provenance

- **Paper:** Pierre Simonnet and Benoit Cagnard, *"Baire and automata"*, *DMTCS* Vol. **9:2** (2007), pp. 255–296 (`received 15 Jan 2005, revised 16 Aug 2005, accepted 17 Oct 2005`, **21.2 years** since acceptance).
- **Canonical landing page & VoR PDF:** [`https://dmtcs.episciences.org/392`](https://dmtcs.episciences.org/392) (license `https://about.hal.science/hal-authorisation-v1`, `0` errata), PDF [`https://dmtcs.episciences.org/392/pdf`](https://dmtcs.episciences.org/392/pdf) (`446,074` bytes, `42` pages matching masthead `pp. 255–296` [HAL `page_s` lists `255--295`], SHA-256 `2ba58a8a551ba9a15f664c95bfd88ac5f05bc1c18440d62d5a02782aa8520251`).
- **HAL record:** `hal-00966518`, `version_i=1` (`status_i=11`, no `v2+`).
- **Topology & definitions:** The paper equips $A^{\omega^n}$ with the **product topology** (discrete topology on finite alphabet $A$, compact Cantor space; VoR pp. 258, 281). Definitions 8–9 (pp. 272, 274) define $D_\xi(\mathbf{\Sigma}_1^0)$ and Hausdorff's derivation $F_\alpha$ verbatim as recalled in [PROOF.md](PROOF.md) §1. (In the non-intended prefix topology, for $n \ge 2$ every $\omega^{n-1}$-block is fixed by a prefix of length $< \omega^n$, collapsing the order type to $\omega$ for all $n \ge 1$.)

## Open Question (Verbatim, Scoped to Q1)

From Section 12.2 (*Hausdorff and automata*), p. 287 (PDF p. 33):

> *"Finite automata read also transfinite words (see Büchi [15], Shelah [80], Bedon [10], Choffrut Grigoriev [24]), what are the degrees of the difference hierarchy of open set restricted to sets of words of length $\omega^n$ recognized by finite automata?"*

*(The immediately following sentence asks about $S2S$-definable sets — Q2 — which remains open in [../simonnet-dmtcs392-diff-hier-s2s/TARGET.md](../simonnet-dmtcs392-diff-hier-s2s/TARGET.md).)*

## Main Result

[PROOF.md](PROOF.md) proves unconditionally that for every integer $n \ge 1$ and every finite alphabet $A$ with $|A| \ge 2$, equipping $A^{\omega^n}$ with the product topology:
- $\mathbf{\Delta}_2^0(A^{\omega^n}) \cap \mathbf{Auto}(A^{\omega^n}) = \bigcup_{1 \le \xi < \omega^n} (D_\xi(\mathbf{\Sigma}_1^0(A^{\omega^n})) \cap \mathbf{Auto}(A^{\omega^n})) = \bigcup_{1 \le \xi < \omega^n} (\check{D}_\xi(\mathbf{\Sigma}_1^0(A^{\omega^n})) \cap \mathbf{Auto}(A^{\omega^n}))$ (reverse inclusions $\supseteq$ immediate since $D_\xi(\mathbf{\Sigma}_1^0), \check{D}_\xi(\mathbf{\Sigma}_1^0) \subseteq \mathbf{\Delta}_2^0$);
- every ordinal $1 \le \xi < \omega^n$ is inhabited in $\mathbf{Auto}(A^{\omega^n})$ by all three degrees $D_\xi \setminus \check{D}_\xi$, $\check{D}_\xi \setminus D_\xi$, and self-dual $\Delta(D_{\xi+1}) \setminus (D_\xi \cup \check{D}_\xi)$ (together with clopen degrees $\emptyset, A^{\omega^n}$, and nontrivial clopen sets in $\Delta(D_1)$), and compactness excludes any additional degree at limit ordinals;
- hence the Hausdorff–Kuratowski difference hierarchy of open sets restricted to $\mathbf{Auto}(A^{\omega^n})$ has **exact order type $\omega^n$**.

## Scope, Artifacts, and Non-Claims

- Status: `reported` (cleared blind Pro Pass-2 audit and independent Gate 3).
- Artifacts: [PROOF.md](PROOF.md), [verify.py](verify.py), [AUDIT.md](AUDIT.md), [notes/novelty-g2-watch-3-20270101.md](notes/novelty-g2-watch-3-20270101.md) (`G2_CLEAN`, `2027-01-01T06:33Z`, byte-identical copy from parent target), [notes/novelty-g3-watch-1-20270101.md](notes/novelty-g3-watch-1-20270101.md) (`G3_PASS`, `2027-01-01T06:41Z`).
- **Explicit non-claims:**
  - The open witnesses $B_\eta$ in $D_\xi(\mathbf{\Sigma}_1^0(A^{\omega^n}))$ are **topological** open sets; $\omega^n$-regularity of those open witnesses (i.e. $D_\xi(\mathbf{\Sigma}_1^0(\mathbf{Auto}(A^{\omega^n})))$) is **not** claimed.
  - Q2 ($S2S$-definable tree languages) remains open and out of scope in [../simonnet-dmtcs392-diff-hier-s2s/TARGET.md](../simonnet-dmtcs392-diff-hier-s2s/TARGET.md).
  - Not externally peer-reviewed, not published, and not formalized in Lean 4.
