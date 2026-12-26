---
slug: bonatti-jair3426-circfix-dllite-r
status: reported
outcome: proved
owner: scout-5
updated: "2026-12-26T11:02:00Z"
source: "Piero A. Bonatti, Marco Faella, and Luigi Sauro, Defeasible Inclusions in Low-Complexity DLs, Journal of Artificial Intelligence Research 42 (2011), 719-764, Section 6.2 (p. 736) and Section 9 (pp. 755-756)"
doi: "10.1613/jair.3360"
vor_url: "https://www.jair.org/index.php/jair/article/view/10738"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10738/25647"
vor_pdf_sha256: "3391081bff9ef0839f2473df8e4f79529d5754f28d3ec145f6d2772e25fa4f63"
license: "JAIR open-access (PDF p. 1 copyright notice: 2011 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.3360", "zbl:1247.68265", "arxiv:1401.3901v1"]
tags: ["jair", "complexity-theory", "description-logic", "dl-lite", "circumscription", "nexp-complete", "conexp-complete", "candidate"]
---

# Upper-Bound Complexity of Unrestricted $\mathrm{Circ}_{\mathrm{fix}}(\mathrm{DL}\text{-lite}_R)$

## Problem Statement

Piero A. Bonatti, Marco Faella, and Luigi Sauro (*Journal of Artificial Intelligence Research* **42**, 2011, 719–764; submitted 03/11, published 12/11) study defeasible knowledge bases $\mathcal{KB} = \langle \mathcal{K}_S \cup \mathcal{K}_D, \prec \rangle$ in $\mathrm{DL}\text{-lite}_R$ (pp. 721–725):
- Strong concept inclusions $C_L \sqsubseteq C_R$ with $C_L ::= A \mid \exists R$, $R ::= P \mid P^-$, $C_R ::= C_L \mid \neg C_L$; concept assertions $A(a)$; role assertions $P(a, b)$; and positive role inclusions $R \sqsubseteq R'$.
- General defeasible inclusions (GDIs) $\delta : C_L \sqsubseteq_n C_R$ with a strict partial priority order $\prec$ over $\mathcal{K}_D$.
- Under $\mathrm{Circ}_{\mathrm{fix}}(\mathcal{KB})$ (Definitions 3.3–3.4, pp. 723–724), all concept names $A \in N_C$ are **fixed** ($A^{\mathcal{J}} = A^{\mathcal{I}}$), all role names $P \in N_R$ **vary**, $\Delta^{\mathcal{J}} = \Delta^{\mathcal{I}}$, $a^{\mathcal{J}} = a^{\mathcal{I}}$, and $\mathcal{J} <_{\mathrm{fix}} \mathcal{I}$ maximizes $\mathrm{sat}^{\mathcal{I}}(\delta) = \{x \in \Delta^{\mathcal{I}} : x \notin C_L^{\mathcal{I}} \text{ or } x \in C_R^{\mathcal{I}}\}$ w.r.t. $\prec$.

Theorem 6.6 (p. 736) establishes $\mathbf{\Pi}_2^p$-hardness of subsumption, co-sat, and instance checking for $\mathrm{Circ}_{\mathrm{fix}}(\mathrm{DL}\text{-lite}_R)$ with general priorities. Lemmas 6.7 and 6.8 (pp. 737–738) prove a linear-size submodel property ($\Delta^{\mathcal{J}} \subseteq \Delta^{\mathcal{I}}$, $|\Delta^{\mathcal{J}}| = O(|\mathcal{KB}|)$) — yielding matching $\mathbf{\Sigma}_2^p$ / $\mathbf{\Pi}_2^p$ upper bounds — whenever either all DIs are *left-fixed* (LHS is a concept name) or the priority relation $\prec$ is empty.

**Open question (§6.2, p. 736, verbatim; echoed in §9, pp. 755–756):**
> *"We develop the same argument used for $\mathrm{Circ}_{\mathrm{var}}(\mathrm{DL}\text{-lite}_R)$ to prove similar upper bounds for $\mathrm{Circ}_{\mathrm{fix}}(\mathrm{DL}\text{-lite}_R)$ DKBs with left-fixed DIs (i.e., their left-hand side is fixed or—equivalently—a concept name) or empty priority relations. Whether the same upper bounds apply to $\mathrm{Circ}_{\mathrm{fix}}(\mathrm{DL}\text{-lite}_R)$ without any restriction is left as an open question."*

## Resolution Summary

The exact combined complexity of unrestricted $\mathrm{Circ}_{\mathrm{fix}}(\mathrm{DL}\text{-lite}_R)$ with general strict partial priority orders $\prec$ is resolved in [PROOF.md](PROOF.md):
- **Concept consistency** is **$\mathbf{NEXP}$-complete**.
- **Subsumption** and **instance checking** are **$\mathbf{coNEXP}$-complete**.
- **Knowledge base consistency** is in **$\mathbf{P}$** (equivalent to classical consistency of $\mathcal{K}_S$).

In particular, the $\mathbf{\Sigma}_2^p / \mathbf{\Pi}_2^p$ upper bounds of Theorem 6.9 (p. 738) do **not** extend to unrestricted $\mathrm{Circ}_{\mathrm{fix}}(\mathrm{DL}\text{-lite}_R)$ unless $\mathbf{NEXP} = \mathbf{coNEXP} = \mathbf{EXP} = \mathbf{PSPACE} = \mathbf{PH} = \mathbf{\Sigma}_2^p$. The hardness reduction uses no role inclusions, no $\bot$, a strictly bipartite (depth-$1$) strict partial order $\prec$, and (for concept consistency and subsumption) works even with an empty ABox.

### Proof Overview
- **Membership ($\mathbf{NEXP}$ / $\mathbf{coNEXP}$ / $\mathbf{P}$):** Any classical model (finite or infinite) deduplicates by type $(\tau(x), \rho(x)) \in 2^{N_C^{\mathcal{KB}}} \times 2^{N_R^\pm}$ to a model of size $\le |N_I^{\mathcal{KB}}| + 2^{|N_C^{\mathcal{KB}}| + 2|N_R^{\mathcal{KB}}|}$ while preserving $<_{\mathrm{fix}}$-minimality (using transitivity of $<_{\mathrm{fix}}$ and $\sqsubseteq^*$-closure). Checking $<_{\mathrm{fix}}$-minimality runs deterministically in $2^{O(|\mathcal{KB}|)}$ time by iterating over all nonempty $\prec$-antichains $G \subseteq \mathcal{K}_D$ and symmetric $\sqsubseteq^*$-closed active role sets $S \subseteq N_R^\pm$, using a subset-DP table over $G \cup S$ across the elements of $\Delta$.
- **Hardness ($\mathbf{NEXP}$ / $\mathbf{coNEXP}$):** Polynomial-time reduction from $2^m \times 2^m$ domino tiling $(m, D, H, V, d_0)$ to a pure $\mathrm{DL}\text{-lite}_R$ DKB of size $O(m + d^2)$ ($|N_C| = 4m + d + 4$, $|N_R| = 44m + 10d + 17$). Anonymous individuals in $Z$ encode triples $(x, y, t) \in \{0, 1\}^m \times \{0, 1\}^m \times D$; a singleton host $B = \{c\}$ selects mode $p \in \{0, H, V\}$ and a binary-increment selector string in $0^* 1 \{2, 3\}^*$ (or two distinct tiles in mode $0$); enabler roles $W_w$ force a matching $(x, y, t)$ witness in $Z$; and blocker chains $Ch^p_0 \dots Ch^p_{2m+1}$ force a compatible successor $(x+1, y, t')$ (mode $H$) or $(x, y+1, t')$ (mode $V$) to block dropping $R$ at the singleton host $A_R = \{y_R\}$, while mode $0$ forbids duplicate tiles at any $(x, y)$.

## Verification

Exact command:
```bash
.venv/bin/python -B -W error -u targets/bonatti-jair3426-circfix-dllite-r/verify.py
```

Exit code: `0`. Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=10409
INC_AUTOMATON_OK m_pairs=[(1, 1), (2, 3), (3, 7)]
TILING_REDUCTION_OK cb=18 coinc=14 undef=20 d3=18 m2=74 m1_d2=(NC=10,NR=81,CI=147,GDI=68,prec=48) invalid_cases=8_ALL_IMPROVED
NEXP_DP_XCHECK_OK pairs=34 minimal=5
SIZE_GROWTH_OK rows=[(1, 10, 81, 147, 68, 48), (2, 14, 125, 235, 108, 80), (3, 18, 169, 323, 148, 112), (4, 22, 213, 411, 188, 144), (5, 26, 257, 499, 228, 176), (6, 30, 301, 587, 268, 208)]
ALL_CHECKS_PASSED
```

[verify.py](verify.py) uses strictly pure-integer `+`, `-`, `*` arithmetic (zero floats, divisions, remainders, powers, shifts, bitwise ops, or math imports, enforced by `ast_self_audit()`).

## Scope and Non-Claims

- Resolves the exact combined complexity of unrestricted $\mathrm{Circ}_{\mathrm{fix}}(\mathrm{DL}\text{-lite}_R)$ with general strict partial priority orders $\prec$ ($\mathbf{NEXP}$-complete for concept consistency; $\mathbf{coNEXP}$-complete for subsumption and instance checking; $\mathbf{P}$ for KB consistency).
- Refuting the $\mathbf{\Sigma}_2^p / \mathbf{\Pi}_2^p$ upper bounds of Theorem 6.9 is conditional on $\mathbf{\Sigma}_2^p \neq \mathbf{NEXP}$ (otherwise $\mathbf{NEXP} = \mathbf{coNEXP} = \mathbf{EXP} = \mathbf{PSPACE} = \mathbf{PH} = \mathbf{\Sigma}_2^p$).
- The separate question of *specificity-based* priorities (p. 756) is **not** addressed.
- `verify.py` verifies finite instances ($m = 1, 2, 3$ for the automaton, $m = 1, 2$ for the tiling reduction, $34$ interpretations for the DP cross-check, and size growth $m = 1..6$); all claims are **not externally peer-reviewed** and **not formalized in Lean 4**.
