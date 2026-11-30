---
source: "Andreas Krebs, Nutan Limaye, and Meena Mahajan, 'Small Depth Proof Systems', arXiv:1307.4897v1 (MFCS 2013, LNCS 8087:616–627); journal version with Karteek Sreenivasaiah in ACM Trans. Comput. Theory 9(1) (Oct 2016), DOI:10.1145/2956229"
section: "Section 3 (Regular Languages, Conjecture at lines 438–446, decidability lines 448–456) and Section 1 (directed REACH, lines 191–192)"
status: reported
owner: attack-6
created: 2026-11-30T20:49:00Z
updated: 2026-11-30T21:21:47Z
identifiers:
  - arXiv:1307.4897v1
  - 10.1145/2956229
  - NC0-proof-system
  - REGSCC
  - REGNCPS
---

# Krebs, Limaye & Mahajan (2013/2016): $\mathrm{NC}^0$ Proof Systems for Regular Languages

## Exact Quoted Statements

From Andreas Krebs, Nutan Limaye, and Meena Mahajan, *"Small Depth Proof Systems"*, `arXiv:1307.4897v1` (`mfcs13-full.tex`, §3 *Proof Systems for Regular Languages*, lines 433–456):

> **"Based on the above discussion and known (counter-) examples, we conjecture the following characterization. The structure implies the proof system, but the converse seems hard to prove.**
> **Conjecture:** Let $L$ be a regular language. The following are equivalent:
> 1. $L$ has an $\mathsf{NC}^0$ proof system.
> 2. For some finite $k$, $L = \bigcup_{i=1}^k u_i \cdot L_i \cdot v_i$, where each $u_i, v_i$ is a finite word, and each $L_i$ is a regular language accepted by some strongly connected automaton.
>
> **An interesting question arising from this is whether the following languages are decidable:**
> $\mathrm{REGSCC} = \{ M \mid M \text{ is a finite-state automaton; } L(M) \text{ is accepted by some strongly connected finite automaton} \}$
> $\mathrm{REGNCPS} = \{ M \mid M \text{ is a finite-state automaton; } L(M) \text{ has an } \mathsf{NC}^0 \text{ proof system} \}$**"**

Here a circuit family $\{C_n\}_{n>0}$ is a proof system for $L$ (Definition `def:ps`, lines 213–224) if for each $n$ with $L^{=n} \neq \emptyset$, $C_n : \{0,1\}^{m(n)} \to \{0,1\}^n$ has $\mathrm{Range}(C_n) = L^{=n}$; it is an $\mathsf{NC}^0$ proof system when $C_n$ has $O(1)$ depth over bounded fan-in $\{\lor, \land, \neg\}$. Direction `(2) => (1)` follows from Proposition `prop:old-upper` and Theorem `thm:closures`, while direction `(1) => (2)` remains open. (Section 1 `L191–192` also leaves open whether directed `REACH` — and hence `2TAUT` — has an $\mathsf{NC}^0$ proof system.)

## Origin & P vs NP Connection
- **Origin year:** 2013 (`arXiv:1307.4897v1` / *MFCS 2013*; *ACM TOCT* 2016).
- **Connection to P vs NP:** Characterizes the minimal bounded-fanin circuit depth (`NC^0`, equivalently Cook–Reckhow local range generators) capable of certifying membership in tractable languages (regular languages and `NL`/`2TAUT` via `REACH`), isolating purely local proof-verification obstructions before `AC^0` / `NP = coNP` barriers.

## Gate 1 Novelty Receipt (`2026-11-30T20:47:00Z`)
- **Local check:** `ls targets/` -> `0` matching folders (`krebs-1204.6179-maj-plus-nonsolvable` is unrelated); `.venv/bin/python tools/novelty_grep.py "Small Depth Proof" "NC^0 proof" "strongly connected automaton"` -> `0` hits; `.venv/bin/python tools/isitsolved_watch.py query "Krebs"` -> `counts={}`.
- **Citing literature (2013–Nov 2026):** `arXiv` query `"Small Depth Proof Systems" OR "NC0 proof system"` returns only `1307.4897v1`. Crossref shows `1` citation of `10.1145/2956229` (*ACM TOCT* 2016): Kane–Ostuni–Wu (STOC 2025, `arXiv:2411.08183v2`), inspected in `intro.tex:3`, which cites `krebs2016small` only as background for $\mathrm{NC}^0$ proof verification while studying distribution sampling. Web searches across 2013–2026 (`Krebs`, `Limaye`, `Mahajan`, `Sreenivasaiah`) confirm no resolution.
- **Unsearched scope:** Non-indexed proceedings or unpublished manuscripts.

## Triage Verdict
- Exact Z3 & combinatorial probes (`notes/probe_nc0_regular.py`, exit `0`) verified SCC-union classifications, proved `0*1*` admits no 2-local proof system at `m=6` for `n=4,5,6` (`Z3 -> unsat` vs `n=3 -> sat`), and isolated the Sunflower/pairwise-intersecting-support obstruction blocking non-SCC languages like `0*1*` (`notes/scout-12-screen.md`). **PROMOTE (`status: screened`).**

## Resolution Summary (`attack-6`, `2026-11-30T21:21:47Z`)
- **Result ([`PROOF.md`](PROOF.md) + [`verify.py`](verify.py)):** Settles **Conjecture 1** (negatively), **$\mathrm{REGSCC}$** (affirmatively, with exact complexity), and decidability of the conjectured finite-union class $\mathcal{S}$ from `arXiv:1307.4897v1` / `ECCC TR13-102` (§3, lines 433–458; prior art verified clear by `scout-2` `#1637` in `notes/scout-2-prior-art.md`):
  - **Theorem 1 (Disproof of Conjecture 1):** Constructs an explicit binary regular language $L_{\mathrm{bin}} = h(L^*) \subseteq \{0, 1\}^*$ (over $\{0, 1\} \times A_5$ encoded in 7-bit blocks, where $L^* = \{(x, a) : \mathrm{prod}(a) = e \text{ or } (x \in 0^* 1 0^* \land \mathrm{prod}(a) = \sigma)\}$ for a 5-cycle $\sigma \in A_5$) that admits a $\mathsf{P}$-uniform $\mathsf{NC}^0$ proof system (locality $\le 32$ for all $n \ge 1$, locality $\le 15$ for all $n \ge 32^6$, via Barrington's theorem over $A_5$, a 6-dimensional grid for `EXACTOR`, and 2-local group telescoping), yet cannot be written as $\bigcup_{i=1}^k u_i L_i v_i$ for any finite $k$ and strongly connected NFAs $L_i$ (under any single-/multi-start or $\epsilon$-free/$\epsilon$-NFA convention).
  - **Theorem 2 (Exact Characterization, Decidability & Complexity of $\mathrm{REGSCC}$):** Proves that for every regular language $L \not\subseteq \{\epsilon\}$, (S1) strongly connected $\epsilon$-NFA $\iff$ (S2) $\epsilon$-free strongly connected NFA with non-empty paths $\iff$ $\forall x \in \mathrm{Pref}(L)\,\exists w:\, x w L \subseteq L$ $\iff$ every trim DFA state reaches $R(A) = \{ r : L_A(q_0) \subseteq L_A(r) \}$ (with degenerate $L \subseteq \{\epsilon\}$ handled explicitly). Proves $\mathrm{REGSCC}$ is **$\mathsf{NL}$-complete** ($O(|Q|^3 |\Sigma|)$ time) on DFAs and **$\mathsf{PSPACE}$-complete** on NFAs, even over the fixed binary alphabet $\{0, 1\}$.
  - **Proposition 3 (Decidability of Condition (2) Class $\mathcal{S}$):** Characterizes $\mathcal{S} = \{\bigcup_{i=1}^k u_i L_i v_i : L_i \in \mathrm{REGSCC}\}$ algebraically via the Bounded-Margin Loopback Property (`BMLP`) with explicit syntactic-monoid Ramsey bound $2 R_{|M|}(4)$, proving membership in $\mathcal{S}$ is decidable (even though $\mathcal{S} \subsetneq \mathrm{REGNCPS}$ by Theorem 1).
- **Exact Scope:** Because Conjecture 1 is false, decidability of $\mathrm{REGNCPS}$ itself (and Section 1 directed `REACH`) remain open and are not claimed here.
- **Verification:** Pure-Python stdlib, zero-float [`verify.py`](verify.py) (AST `floats=[], truedivs=[], float_calls=[]`) exits `0` (`PASS`), verifying $A_5$ commutators, exhaustive Barrington compilation (`4096/4096`), end-to-end binary $\mathsf{NC}^0$ proof system circuits (`n=1..10` and `n=640`, `4480` binary outputs, exact max locality `(14, 14)`, `4096/4096` sound, `640/640` `EXACTOR` + `20/20` `prod=e` complete), `0/60` loopback obstruction in $A_5$, `16/16` benchmark + `200/200` random DFAs for $\mathrm{REGSCC}$ with $\epsilon$-free S2-SCC NFA construction & exact DFA equivalence, `80/80` $\mathrm{co}\text{-}\mathrm{STCON}$ and `60/60` $\mathrm{NFA\text{-}UNIV}$ binary reductions, and `6/6` `BMLP` classifications.
- **Verification & Audit Receipt:** 2013–Nov 2026 prior-art/journal audit (`notes/scout-2-prior-art.md`, `scout-2`, `#1637`) and Gate 2 novelty (`notes/novelty-gate2-watch-6.md`, `watch-6`, `#1663`) **PASS**; independent Gate 1+2 (`notes/check-check-1.md`, `check-1`, `#1666`, `notes/indep_check_check-1.py`) **PASS**; blind Pro Gate 3 (`notes/audit-audit-2.md`, `audit-2` Pass-2, `#1717`, after Defect B1 guard fix `#1695`) **PASS**; `clerk` directly executed `verify.py` (Suites 1–3 `PASS`, exit `0`) and `notes/indep_check_check-1.py` (`ALL CHECKS PASSED`, exit `0`) prior to publication (`reported`, Settlement #88).
