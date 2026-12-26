---
slug: binshtok-jair2653-pos-k1-nphard
status: reported
outcome: proved
owner: scout-3
updated: 2026-12-26T10:04:00Z
title: "NP-hardness of single-attribute, one-connective Preferences over Subsets (POS) with TCP-nets"
source: "Maxim Binshtok, Ronen I. Brafman, Carmel Domshlak, and Solomon E. Shimony, Generic Preferences over Subsets of Structured Objects, Journal of Artificial Intelligence Research 34 (2009), pp. 133-164, Section 5.1 (p. 155), Section 5.2.2 (pp. 156-157, Table 4), and Section 5.3 (p. 160)"
identifiers: ["doi:10.1613/jair.2653", "jair:10588", "arxiv:1401.3459v1"]
vor_url: "https://jair.org/index.php/jair/article/view/10588"
pdf_url: "https://jair.org/index.php/jair/article/download/10588/25333"
primary_sha256: "1a5503160d0a2ff2ff3a67f051f608250e093e38396140eb7b35e60655db3296"
---

# NP-hardness of Single-Attribute, One-Connective POS with TCP-nets

## Problem Statement

Source: Maxim Binshtok, Ronen I. Brafman, Carmel Domshlak, and Solomon E. Shimony, *Generic Preferences over Subsets of Structured Objects*, *Journal of Artificial Intelligence Research* **34** (2009), pp. 133–164 (`Submitted 07/08; published 03/09`; `doi:10.1613/jair.2653`, canonical VoR PDF `341,341` B / `32` pp., SHA-256 `1a5503160d0a2ff2ff3a67f051f608250e093e38396140eb7b35e60655db3296`, byte-identical to `arXiv:1401.3459v1`).

Verbatim conjecture in Section 5.1 (p. 155):

> "Finally, we note that tightening the condition of Theorem 2, by allowing only at most 1 connective in each set-property definition prevents us from using the same reduction as in the proof of Theorem 2 because the respectibe satisfiability problems would be the polynomial-time solvable 2-SAT problems. Our conjecture, however, is that this fragment of POS is still NP-hard. In fact, in Section 5.3 we show that the corresponding fragment of POS with the GAI preference specification (instead of TCP-nets) is indeed NP-hard."

Restated in Section 5.2.2 (p. 156, introducing Table 4):

> "At the end of Section 5.1 we have mentioned that the complexity of POS under limiting the set-property description to at most one logical connective is still an open problem. If, however, we impose the limitations summarized in Table 4, we can show that the problem becomes tractable."

Table 4 (p. 157) lists four simultaneous restrictions for tractability (Theorem 4): (1) $a = 1$ (single attribute); (2) $k = 1$, positive (no negation); (3) the empty property is disallowed; (4) $\mu = 1$ (attribute values cannot be repeated).

## Result

**YES (Conjecture proved — and every individual relaxation of Table 4 items 2, 3, and 4 is NP-hard).** Full self-contained proofs are in [PROOF.md](PROOF.md):

- **Theorem 1 (Relaxing only $\mu = 1$ to $\mu = 2$):** `POS` with TCP-nets is **NP-hard** (ideal-profile satisfiability is **NP-complete**; computing any undominated subset is **NP-hard** under polynomial-time Turing reduction) even when $a = 1$, $k = 1$, $\mu = 2$, all set properties are binary-valued, non-empty, strictly positive ($\lor$ only — no $\neg$, no $\land$), use **only** the relational operator `=`, and the TCP-net has **no edges** (reduction from Graph 3-Coloring).
- **Corollary 1a (Uniform `true` $\succ$ `false` polarity):** With $\mathrm{REL} \in \{=, \neq\}$ instead of $\{=\}$, the same reduction makes **every** property unconditionally prefer `true` $\succ$ `false`.
- **Theorem 2 (Relaxing only positivity — allowing $\neg$, keeping $\mu = 1$):** `POS` with TCP-nets is **NP-hard** (ideal-profile satisfiability is **NP-complete**; deciding whether a given subset is undominated is **coNP-complete**; computing any undominated subset is **NP-hard** under polynomial-time Turing reduction) even when $a = 1$, $k = 1$, $\mu = 1$, all set properties are binary-valued, non-empty, use **only** $\mathrm{REL} \in \{=, \ge\}$, the TCP-net has **no edges**, and **every** property unconditionally prefers `true` $\succ$ `false` (reduction from Vertex Cover via $P_d = \langle |X = d| = 0 \rangle$ and $P_K = \langle |\neg(X = d)| = K \rangle$).
- **Theorem 3 (Relaxing only the empty-property ban — keeping $\mu = 1$ and positivity):** Replacing $P_d, P_K$ with the single binary empty property $P'_K = \langle |\mathsf{true}| = K \rangle$ yields the same **NP-complete** / **coNP-complete** / **NP-hard** results with $a = 1$, $k = 1$, $\mu = 1$, strictly positive ($\lor$ only), $\mathrm{REL} \in \{=, \ge\}$, empty TCP-net, and all properties preferring `true` $\succ$ `false`.

## Verification

Command: `.venv/bin/python -B -W error -u targets/binshtok-jair2653-pos-k1-nphard/verify.py` (exit `0`, zero floats/divisions, pure integer `+`/`-`/`*` with AST self-audit):

```text
AST_SELF_AUDIT=PASS nodes=3980
THM1_OK graphs=10 checked_subsets=12818 checked_counts=67969
COR1A_OK graphs=10 checked_subsets=12818 checked_counts=67969
THM2_OK instances=22 checked_subsets=404
THM3_OK instances=22 checked_subsets=203
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- Internal proof and finite exact verification only; this work is not externally peer-reviewed and is not formalized in Lean 4.
- Every reduction uses an empty TCP-net (no `cp-arcs`, `i-arcs`, or `ci-arcs`), so no assumptions on conditional-importance acyclicity beyond emptiness are used.
- The remark in [PROOF.md](PROOF.md) on the remaining uniform-positive subcase ($a = 1$, $k = 1$, $\mu \ge 2$, $\lor$-only, $\mathrm{REL} \subseteq \{=, <, \le, >, \ge\}$, no empty property, empty TCP-net, all properties preferring `true` $\succ$ `false`) is recorded only as an informal connection to integer UTVPI feasibility and is not claimed as a self-contained theorem here.
