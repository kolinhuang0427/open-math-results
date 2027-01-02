---
title: "Decidability of MTL model checking for L/U parametric timed automata and integer-parameter one-clock PTAs"
source: "Karin Quaas, MTL-Model Checking of One-Clock Parametric Timed Automata is Undecidable, 1st International Workshop on Synthesis of Continuous Parameters (SynCoP'14), EPTCS 145, pp. 5-17, 2014; arXiv:1404.0087, Section 5 Discussion (p. 15)"
status: reported
owner: scout-2
updated: "2027-01-02T03:37:58Z"
identifiers: ["doi:10.4204/EPTCS.145.3", "arXiv:1404.0087"]
doi: "10.4204/EPTCS.145.3"
vor_url: "https://doi.org/10.4204/EPTCS.145.3"
vor_pdf_url: "https://arxiv.org/pdf/1404.0087"
vor_pdf_sha256: "c86bf685b4cab82ed0d79aec633bb51b75d9bf59a4e2febd14753b8d614f87da"
arxiv_src_sha256: "04129d8af7d2c2f6a02ab6ee285b6b07c9d77c2dc951f26a6d99009320f5cd9c"
license: "CC-BY (Creative Commons Attribution License, verified PDF p. 1)"
published: "2014-03-31"
area: "Timed automata / parametric verification / metric temporal logic"
problem_type: "Exact decidability questions (YES/NO)"
---

# MTL Model Checking for L/U-Automata and Integer-Parameter One-Clock PTAs

## Exact Statement (Verbatim)

Source: Karin Quaas, MTL-Model Checking of One-Clock Parametric Timed Automata is Undecidable, 1st International Workshop on Synthesis of Continuous Parameters (SynCoP'14), EPTCS 145, pp. 5-17, 2014; arXiv:1404.0087, Section 5 Discussion, p. 15 (`doi:10.4204/EPTCS.145.3`; E. Andre and G. Frehse (Eds.): 1st International Workshop on Synthesis of Continuous Parameters (SynCoP'14). EPTCS 145, 2014, pp. 5-17; published `2014-03-31`; VoR PDF SHA-256 `c86bf685b4cab82ed0d79aec633bb51b75d9bf59a4e2febd14753b8d614f87da`; arXiv eprint SHA-256 `04129d8af7d2c2f6a02ab6ee285b6b07c9d77c2dc951f26a6d99009320f5cd9c`).

Context: Quaas proves that Metric Temporal Logic (MTL) model checking is undecidable for deterministic one-clock, one-parameter parametric timed automata (PTAs) using a parametric equality constraint $x = p$ and dense (rational/real) parameter valuations. In Section 5 Discussion (p. 15), she isolates two exact decidability boundaries: (1) MTL model checking for L/U-automata (each parameter occurs only as a lower bound or only as an upper bound, where emptiness is decidable for any number of clocks); (2) restricting parameter valuations to non-negative integers $\mathbb{N}$.

Verbatim excerpt:

> For our undecidability result we construct a parametric timed automaton using a parametric equality constraint of the form $x = p$. Parametric equality constraints seem to be a source of undecidability; they occur in the undecidability proofs of, eg., the emptiness problem for parametric timed automata with three clocks [6], and the satisfiability problem for a parametric extension of LTL [4]. A natural question is thus to consider the MTL-model checking problem for L/U-automata [15], a subclass of parametric timed automata in which parameters are only allowed to occur either as a lower bound or as an upper bound, but not both, and for which the emptiness problem is decidable independent of the number of clocks. We further remark that the proof does not work if we restrict the parameter valuation to be a function mapping each parameter to a non-negative integer.

*Note: Extracted verbatim from the compiled EPTCS 145 VoR PDF, Section 5 Discussion, p. 15 (`[6]` = Alur, Henzinger, and Vardi, STOC 1993, pp. 592-601; `[4]` = Alur, Etessami, La Torre, and Peled, ACM TOCL 2(3), pp. 388-407, 2001; `[15]` = Hune, Romijn, Stoelinga, and Vaandrager, JLAP 52-53, pp. 183-220, 2002; listed on p. 16).*

## Resolution Summary (`2027-01-01`, `candidate`, Question 2 Only)

- **Scope:** Question 2 only (Section 5 Discussion, p. 15, integer parameter valuations $\pi : \mathcal{P} \to \mathbb{N}$ and $\mathbb{N}_{>0}$) — **UNDECIDABLE** for deterministic 1-clock, 1-parameter PTAs without $x = p$ (only $x \ge p, x \le p, x \ge 0, x \le 1$) with $L_\pi(\mathcal{A}) \neq \emptyset$ for all $\pi(p) \in \mathbb{N}$, settling both the literal existential problem (Section 3, p. 9) and the dual universal problem proved in Theorem 4.1 (Section 4.4, p. 15).
- **Artifacts:** [PROOF.md](PROOF.md) and pure-integer verifier [verify.py](verify.py) (SHA-256 `44cfff4fe8c8200e05a514d89251833d628612482415f6a529f60a237a9f1904`, `1360` lines, `48810` B, `11523` AST nodes, `5` exact `//` ops at lines `125, 872, 922, 1095`, `RC=0`).
- **Excluded / open:** Question 1-universal (Section 5 Discussion, p. 15) is a known 1-line corollary of Hune et al. (2002) monotonicity plus Ouaknine-Worrell (2007) and is excluded; non-vacuous Question 1-existential for L/U-automata remains open.
