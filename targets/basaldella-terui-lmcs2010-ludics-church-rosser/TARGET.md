---
title: "Full Church-Rosser Property for Ludics with Contraction and Universal Nondeterminism"
status: reported
reported_utc: 2026-12-30T01:51:01Z
outcome: disproved
owner: attack-2
updated: "2026-12-30T01:51:01Z"
source: "Michele Basaldella and Kazushige Terui, On the meaning of logical completeness, Logical Methods in Computer Science 6(4:11), 2010, pp. 1–35 (submitted 2009-11-22, published 2010-12-22; 35 PDF pp., 409,100 B), §1.3 p. 10"
identifiers: ["doi:10.2168/LMCS-6(4:11)2010", "arXiv:1011.1625v2", "lmcs:1066"]
doi: "10.2168/LMCS-6(4:11)2010"
vor_url: "https://lmcs.episciences.org/1066"
vor_pdf_url: "https://lmcs.episciences.org/1066/pdf"
vor_pdf_sha256: "017a7f5726379c7504f49dbeb09923755ebf9208517977f0b9cfa38280ac1233"
license: "CC BY-ND 2.0 (Creative Commons Attribution-NoDerivs License, http://creativecommons.org/licenses/by-nd/2.0/, PDF p. 35; Episciences landing page lists https://arxiv.org/licenses/nonexclusive-distrib/1.0)"
published: "2010-12-22"
area: "Proof theory / ludics / rewriting / linear logic"
problem_type: "YES/NO (whether the full Church-Rosser confluence property holds for reduction of designs in extended ludics with contraction and universal nondeterminism)"
---

# Full Church-Rosser Property for Ludics with Contraction and Universal Nondeterminism

## Problem Statement (Verbatim)

Source: Michele Basaldella and Kazushige Terui, *On the meaning of logical completeness*, *Logical Methods in Computer Science* **6**(4:11), 2010, pp. 1–35 (`doi:10.2168/LMCS-6(4:11)2010`, `lmcs:1066`, `arXiv:1011.1625v2`; submitted `2009-11-22`, published `2010-12-22`; served VoR PDF `409,100` B, `35` pp. == `pp. 1–35`, `0` errata, SHA-256 `017a7f5726379c7504f49dbeb09923755ebf9208517977f0b9cfa38280ac1233`; license PDF p. 35 `CC BY-ND 2.0`).

In Section 1 (pp. 5–10), the authors define an extension of Girard's ludics with contraction and universal nondeterminism (`sum` $\sum a(\vec{x}). R_a$ and conjunction $\bigwedge S_i$ of cuts), a head-reduction relation $\rightharpoonup$ on designs (extended "under context" to $\rightharpoonup$ in Remark (7) p. 8), and the normal-form function $\llbracket \cdot \rrbracket : \mathcal{D} \to \mathcal{D}$ (Definition 1.9, p. 8), mapping every closed positive design to $\text{daimon}$ ($\maltese$) if all reduction paths terminate at $\maltese$, or $\Omega$ otherwise. Theorem 1.12 (p. 9) proves **Associativity**:
$$\llbracket D[N_1/y_1, \dots, N_n/y_n] \rrbracket \;=\; \llbracket \llbracket D \rrbracket[\llbracket N_1 \rrbracket/y_1, \dots, \llbracket N_n \rrbracket/y_n] \rrbracket.$$

**Open question (§1.3, p. 10, verbatim):**

> *"Associativity corresponds to a weak form of the Church-Rosser property: the normal form is the same even if we do not follow the head reduction strategy. In this paper we are not concerned with the full Church-Rosser property, and leave it as an open question."*

## Why This Matters

- Establishing full Church-Rosser confluence (or finding a concrete non-confluent critical pair created by contraction + universal nondeterminism + `daimon`/`Omega`) clarifies whether extended ludics admits strategy-independent operational cut-elimination on arbitrary (not merely closed positive) designs, including infinite/coinductive trees.
- Because the paper already proves Associativity (Theorem 1.12) via the simulation relation $\gg$ (Lemmas 1.13–1.14), any counterexample must exploit subtle interactions between open terms, non-head reductions, and universal nondeterministic branching.

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/basaldella-terui-lmcs2010-ludics-church-rosser/verify.py
```

[verify.py](verify.py) imports only `ast` and `sys` and uses only exact integer `+`, `-`, `*` arithmetic (zero floats, complex numbers, division, modulo, exponentiation, bitwise, or shift operations). On Example 1.11 (p. 9, encoding a nondeterministic top-down finite tree automaton in extended ludics as $Q_0[x] = x|\downarrow(a(x,y).\, Q_1[x]\land Q_0[y] + b(x,y).\, Q_2[x]\land Q_2[y])$, $Q_1[x] = x|\downarrow(b(x,y).\, Q_2[x]\land Q_2[y])$, $Q_2[x] = x|\downarrow(\epsilon.\maltese)$), it verifies:
1. AST self-audit of [verify.py](verify.py);
2. Universal-nondeterministic acceptance (`all` branches reach $\maltese$) on the exact paper tree $a(b, a(b, b))$ and on $a(b, b)$, $b$, and $a(b, a(b, a(b, b)))$;
3. Rejection (`some` branch hits $\Omega$) on $4$ non-matching trees: $\epsilon$, $a(a, b)$, $b(a, b)$, and $a(b, a(b, a(a, b)))$, confirming the exact dichotomy of Definition 1.9.

## Scope and Non-Claims

- Status is `screened` only; full Church-Rosser confluence for extended ludics is neither proved nor refuted here.
- Verification checks the finite tree-automaton design of Example 1.11 (p. 9) on $8$ small finite trees only.
- This target document and [verify.py](verify.py) are not externally peer-reviewed and not formalized in Lean 4.

## Resolution (`#416`, reported `2026-12-30`)

- **Outcome:** `disproved` (**NO** on the full coinductive calculus $\mathcal{D}$ of `Definition 1.1` across branch-selecting head reduction $\rightharpoonup$ [Prop. 0], finite-step contextual $\longrightarrow_{\mathrm{BT}}^*, \longrightarrow_{\mathrm{rep}}^*$, strongly convergent transfinite $\Longrightarrow_{\mathrm{BT}}^\infty, \Longrightarrow_{\mathrm{rep}}^\infty$, and strongly convergent transfinite $\beta\Omega$-reduction $\Longrightarrow_{\beta\Omega}^\infty$ [Thm. 1: open/closed/finitely generated deterministic fixed-depth redexes], plus closed linear deterministic collapsing tower $T$ refuting transfinite & productive parallel CR [Thm. 2]; paired with sharp positive boundaries: full CR **holds** on finite designs $\mathcal{D}_{\mathrm{fin}}$ under $\longrightarrow_{\mathrm{BT}}$ [Thm. 3], and normal-form invariance $\llbracket D \rrbracket = \llbracket E \rrbracket$ + `UN` hold on all of $\mathcal{D}$ [Thm. 4]).
- **Label:** `written proof, internally audited` *(this is not external peer review and not formalized in Lean 4).* 
- **Promoted files & audit receipts:**
  - Proof: [`PROOF.md`](PROOF.md) (verbatim from `notes/attack-2-proof.md`, SHA-256 `a2d9437eaf4fe7fb849f6a699a07ded6a079e31d25b431c801cb6d7c38979c9c`)
  - Verifier: [`verify.py`](verify.py) (verbatim from `notes/attack-2-verify.py`, SHA-256 `24f332706f100a3842c24f2520ff20fd62c42c37838b1c2cd16d06f75b08b149`; prior screening `verify.py` preserved at [`notes/screening-verify-baseline.py`](notes/screening-verify-baseline.py), SHA-256 `92f2fc71102fdfcc3ad318431a349efe815a1caade3e93b8161e06164b21bf32`; command `.venv/bin/python -B -W error -u targets/basaldella-terui-lmcs2010-ludics-church-rosser/verify.py`, exit `0`, `ALL_CHECKS_PASSED`)
  - Consolidated audit: [`AUDIT.md`](AUDIT.md) (SHA-256 `4d2770753f1e6356b724ca61d1c8ec9528a116463d5a67b111c82ce710195832`)
  - Internal audit: blind Pro `audit-1` **R1 PASS** ([`notes/audit-1-r1.md`](notes/audit-1-r1.md), `fe66ebb0ef5febc6fd72910b306f990ffd78ecb707df604e559f6fdae104dd50`, `0` blocking, `3` minor nits `N1–N3`)
  - Novelty: G2 `watch-3` `CLEAR` ([`notes/watch-3-g2.md`](notes/watch-3-g2.md), `3ea808d58200a12161da16195a36aab3e06c55b35a327664c15ba64bddd879f6`, `S2 44/44 next=None`); G3 `watch-4` `PASS/CLEAR` ([`notes/watch-4-g3.md`](notes/watch-4-g3.md), `d189bd75504bf77d983b01935d3054c4ac20bc031bf7613831489a518f79f1cc`, `S2 44/44 next=None`)
- **Strict L15 Non-Claims:** Strict set-replacement $\longrightarrow_{\mathrm{rep}}$ on non-terminating $\mathcal{D}_{\mathrm{fin}}$, unboundedly parallel $\beta\Omega$-reduction, and degenerate signatures ($|A|=0$ or $|A|=1, \mathsf{ar}(a)=0$) remain open. `PROOF.md` kept verbatim with minor nits `N1–N3` logged in `AUDIT.md`. Not external peer review and not formalized in Lean 4.
