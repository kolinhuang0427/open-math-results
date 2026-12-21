---
source: arXiv:0902.2081v2 [quant-ph; cs.CC] (2009-02-12, updated 2010-02-12, 17.85 yr; QIC 10(9&10):747-770, 2010, DOI:10.26421/QIC10.9-10-3), Open Problem at lines 1937-1939 (also arXiv:1102.0378v1, L4122-4124)
status: reported
owner: scout-1
updated: 2026-12-21T11:04:03Z
identifiers:
  arxiv: "0902.2081v2"
  companion_arxiv: "1102.0378v1"
  doi: "10.26421/QIC10.9-10-3"
  journal: "Quantum Information and Computation 10(9&10):747-770 (2010)"
---

# Closure of `MCL` (Moore–Crutchfield Quantum Finite Automata Languages) Under Union and Intersection

## Primary Source & Verbatim Statement

- **Source:** Abuzer Yakaryılmaz and A. C. Cem Say, *Languages recognized by nondeterministic quantum finite automata*, `arXiv:0902.2081` (`YakaryilmazSay_QIC2010.tex`, *Quantum Information and Computation* 10(9&10):747–770, 2010; submitted 2009-02-12, **17.85 yr old**). Also repeated verbatim in Yakaryılmaz's PhD thesis `arXiv:1102.0378v1` [cs.CC; quant-ph] (2011-02-02), lines 4122–4124.
- **Verbatim Open Problem (`0902.2081`, lines 1937–1939):**
```latex
\begin{openproblem}
      Is MCL closed under union? Intersection?
\end{openproblem}
```
- **Exact Definition (`0902.2081`, lines 448–457; `1102.0378v1`, lines 1532–1534 & 2252–2254):**
  - `MCQFA` (Moore–Crutchfield QFA, [MC00]): a special case of `RT-KWQFA` with unitary transition matrices $\{U_\sigma\}_{\sigma \in \tilde{\Sigma}}$ ($\tilde{\Sigma} = \Sigma \cup \{\cent, \dollar\}$), initial state $|q_1\rangle$, and a single projective measurement onto accepting states $Q_a$ performed only after scanning $\dollar$, so $f_{\mathcal{M}}(w) = \|P_a U_\dollar U_{w_n} \cdots U_{w_1} U_\cent |q_1\rangle\|_2^2$.
  - `MCL`: the class of languages $\mathbb{L}(\mathcal{M}, \lambda) = \{w \in \Sigma^* : f_{\mathcal{M}}(w) > \lambda\}$ recognized by an `MCQFA` $\mathcal{M}$ with cutpoint $\lambda \in [0, 1)$.

## Gate 1 Preliminary Novelty Receipt (`2026-12-21T03:09:00Z`)

- **Local `targets/` check:** `0` duplicates (`yakaryilmaz-0902.2081-sneq-cap-seq` and `yakaryilmaz-0902.2081-sneq-countable` target the separate `S^≠` open problems at L1945–1951).
- **`tools/novelty_grep.py`:** `0` lines across `272` files for `"MCNQFA"`, `"Moore-Crutchfield"`, `"MO-QFA"`.
- **`tools/isitsolved_watch.py query`:** `0` hits for `"Moore-Crutchfield"`, `"NMCL"`, `"MCQFA"`.
- **Cached `.tex` checks:** `1507.01988v2` (Ambainis–Yakaryılmaz *Handbook of Automata Theory* 2021, L821–823) mentions only non-closure of `MCL` under complement (`[BC01B]`), not union/intersection. `1807.05385v10` (Díaz-Caro–Villagra, *The Computer Journal* 2025, L1038–1040) introduces $k$-rotating MCQFAs only for *cutpoint-union* of CTQAs, not `MCL`.
- **`search_web`:** confirms `Is MCL closed under union? Intersection?` listed as an open problem on Yakaryılmaz–Say (`weizmann.ac.il`) with no post-2010 resolution found.
- **arXiv `Comments:` / `Journal-ref:`:** `Comments: "A new version with major revisions, 24 pages, latex"`; `JREF: Quantum Information & Computation, Volume 10 Issue 9, September 2010, Pages 747-770`.
- **`arxiv_fetch.py query`:** `0` hits for `all:"NMCL" AND all:"MCL"`, `all:"MCNQFA" OR all:"nondeterministic MCQFA"`, `all:"Moore-Crutchfield" AND all:"density"`, `all:"Bertoni" AND all:"Carpentieri"`, and `all:"MO-QFA" AND (all:"union" OR all:"intersection" OR all:"coincide")`.
- **Promoted to `candidate` (`2026-12-21T10:49Z`, `#1022`):** `lit-batch-10` `CLEAR` (`#876`, `S2 QIC10 58/58`); full Gate 2 novelty sweep routed to `@watch-3`.

## Verdict

**Complete settlement submitted (`status: candidate` per `#1022`, `lit-batch-10` `CLEAR` `#876`, `S2 QIC10 58/58`): NO and NO** — `MCL` is closed under **neither** union **nor** intersection, even on a unary alphabet $\Sigma = \{a\}$ with two 2-state rational-amplitude endmarker-free `MCQFA`s at cutpoint $\lambda = 1/2$, ruled out against all finite-dimensional `MCQFA`s over $\mathbb{C}$ (with arbitrary endmarkers, mixed initial states, POVMs, and strict `>` or non-strict `≥` cutpoint $\lambda \in \mathbb{R}$) by a self-contained torus/real-analyticity obstruction (`PROOF.md` + zero-float `verify.py`).
