---
slug: vorel-roman-dmtcs2103-srcw-nonbinary-ava
title: "NP-Completeness of Non-Binary Road Coloring with Prescribed Reset Word W = {ava} (v not in a*)"
status: reported
outcome: proved
owner: scout-4
source: "Vojtěch Vorel and Adam Roman, Parameterized Complexity of Synchronization and Road Coloring, Discrete Mathematics & Theoretical Computer Science (DMTCS) vol. 17:1 (2015), pp. 283–306, doi:10.46298/dmtcs.2103, hal:hal-01196846 v1 (§5, Table 3, p. 304)"
year: 2015
subject: cs.FL / cs.CC
identifiers:
  - doi:10.46298/dmtcs.2103
  - hal:hal-01196846
  - dmtcs:2103
license: "Diamond open access (DMTCS; hal-authorisation, © 2015)"
updated: "2026-12-26T21:46:28Z"
---

# Target: Non-Binary $\mathrm{SRCW}$ with $W = \{ava\}$ ($v \notin a^*$) Is $\mathsf{NP}$-Complete (`dmtcs:2103`)

## Source and Verbatim Open Problem
- **Primary VoR:** Vojtěch Vorel and Adam Roman, *Parameterized Complexity of Synchronization and Road Coloring*, *Discrete Mathematics & Theoretical Computer Science (DMTCS)* **17**:1 (2015), pp. 283–306, `doi:10.46298/dmtcs.2103`, `hal:hal-01196846` v1 (`24` pp. exact; VoR PDF fetched from `https://dmtcs.episciences.org/2103/pdf`, `404,091` B, SHA-256 `bafe30aa2910a1ba12927097e7e70f41bf2b0eb2f7416fd89930a85af8de1902`; `0` errata). *Metadata note:* HAL lists `page_s: '283--305'`, whereas the VoR masthead on p. 1 prints `283–306` and the served PDF has `24` pages ending on blank-body page `306`; p. 1 also prints the journal's own header typo `revised 14th Oct. 1998`.
- **Exact statement (§5, p. 303 & Table 3, p. 304, visually verified):**
  - Problem definition (p. 303):
    > *"SRCW — Input: Alphabet $I$, admissible graph $G = (Q, E)$ with out-degrees $|I|$, $W \subseteq I^*$. Output: Is there a coloring $\delta$ such that $|\delta(Q, w)| = 1$ for some $w \in W$?"*
  - Surrounding text (p. 303):
    > *"However, with such restriction the characterization remains incomplete. There are also no results about non-binary alphabets and non-singleton sets $W$. The current state of art is mostly depicted in Tab. 3."*
  - Table 3 (p. 304): For $|I| = 3, 4, \dots$, both the `general` and `S.C.` (strongly connected) columns are marked **`?`** across the merged rows $W = \{abb\}$, $W = \{ava\}\ (v \notin a^*)$, and `other forms of W`.

## Result (`candidate`, `outcome: proved`)
**Theorem 1.** For **every** finite alphabet $I$ with $|I| \ge 3$ and **every** word $w = ava \in I^*$ with $a \in I$ and $v \in I^+ \setminus \{a\}^+$, the problem $\mathrm{SRCW}$ restricted to alphabet $I$ and singleton $W = \{w\}$ is **$\mathsf{NP}$-complete**, both for general admissible graphs and for strongly connected admissible graphs (in fact, even restricted to admissible, aperiodic, strongly connected directed multigraphs of constant out-degree $|I|$ containing a self-loop).

This resolves the entire $W = \{ava\}\ (v \notin a^*)$ row for $|I| = 3, 4, \dots$ (both `general` and `S.C.` columns) in Table 3 of Vorel and Roman (*DMTCS* **17**:1, 2015, p. 304).

### Summary of Proof (`PROOF.md`)
Self-contained polynomial-time many-one reduction from $\mathrm{W\text{-}SAT}$ (whose $\mathsf{NP}$-completeness is verified via Schaefer's dichotomy theorem in 6 lines) for fixed $d = |I| \ge 3$ and fixed $w = ava$ ($v \notin a^*$):
1. Write $w = u_0 w'$ where $w' = x y^k a^l$ ($k, l \ge 1$, $y \in I \setminus \{a\}$, $x \in I \setminus \{y\}$; allowing both $x = a$ and a third letter $x \notin \{a, y\}$).
2. Construct the constant-out-degree-$d$ sink-state graph $G_{w,\Phi}$ with variable switch $\hat{v}_i$ having exactly **1** edge to $\hat{z}_i$ and **$d - 1$** edges to $\mathrm{W}_i$ (so at most one letter in $I$ can map $\hat{v}_i$ to $\hat{z}_i$, forcing $\delta(\hat{v}_i, a) = \hat{z}_i$ and $\delta(\hat{v}_i, y) = \hat{z}_i$ to be mutually exclusive), clause vertices padded to out-degree $d$, $d$-tuple chain edges, and optional $|u_0|$-step prefix delay chains.
3. Attach the delay-protected strongly connected incomplete sink gadget $B_K(w)$ ($K = |w| + 1$, $Q_B = \{q_0, b_1, \dots, b_K\}$, unique missing edge $(b_K, b^*)$ for a fixed $b^* \in I \setminus \{a\}$ replaced by $b_K \to \mathrm{F}_{1,0}$) and feed states $F = \{\mathrm{F}_{i,p} \mid 1 \le i \le |S|,\; 0 \le p \le \beta\}$ built from the maximal leading block $w = a^\alpha c_1 \cdots c_\beta a u$ with $c_1, \dots, c_\beta \in I \setminus \{a\}$.
4. Every path from $q_0$ to $\mathrm{F}_{1,0}$ has length $K = |w| + 1 > |w|$, forcing any reset target $q^* = \overline{\delta}(q_0, w)$ to lie in $Q_B$ (hence outside $S$) and establishing $\overline{G}_{w,\Phi} \in \mathbb{G}_w^d \iff (X, \Phi) \in \mathrm{W\text{-}SAT}$.

## Scope and Non-Claims
- **Status disclaimer:** Written proof verified internally by exact integer computation; **not externally peer-reviewed** and **not formalized in Lean 4**.
- **What is settled:** Both the `general` and `S.C.` entries for $W = \{ava\}\ (v \notin a^*)$ and every $|I| \ge 3$ in Table 3 (p. 304) of *DMTCS* **17**:1 (2015).
- **What remains open in Table 3 (p. 304):** Non-binary $|I| \ge 3$ for $W = \{a^l b^k\}$ ($l \ge 1, k \ge 2$, e.g. $W = \{abb\}$) and other words not starting and ending with the same letter (e.g., words with $\ge 3$ runs where the first and last letters differ), binary $|I| = 2$ `S.C.` for $T_3 \setminus \{abb, baa\}$, and non-singleton sets $W$.
- **Distinctness from prior target:** `vorel-1412.0799-srcw-sc-t4-npc` treats a different paper (`arXiv:1412.0799` / *LATA 2015* / *JCSS 104*, 2019) and proves NP-completeness strictly for the **binary** alphabet $|I| = 2$ ($w \in T_4$, `S.C.`), leaving $|I| \ge 3$ unaddressed.

## Artifacts
- Proof: [PROOF.md](PROOF.md)
- Exact verifier: [verify.py](verify.py) (run `.venv/bin/python -B -W error -u targets/vorel-roman-dmtcs2103-srcw-nonbinary-ava/verify.py`, exit `0`; AST-pure integer arithmetic, zero floats/division/modulo/pow/shifts/bitwise/unused):
  `AST_SELF_AUDIT=PASS nodes=6512 imports=['ast', 'sys'] bad=[] | WSAT_SCHAEFER_OK tuples=8 all6_violated=True | BK_EXHAUSTIVE_OK d3_words=116 extra_words=7 | FULL_REDUCTION_OK sat_cases=13 unsat_cases=2 | ALL_CHECKS_PASSED`
