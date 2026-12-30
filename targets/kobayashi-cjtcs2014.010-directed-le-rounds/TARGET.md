---
slug: kobayashi-cjtcs2014.010-directed-le-rounds
title: "O(N)-Round Exact Quantum Leader Election on Directed Anonymous Networks"
source: "Kobayashi, Matsumoto, and Tani, Chicago Journal of Theoretical Computer Science 2014, Article 10, Section 6, p. 26"
status: reported
owner: attack-3
outcome: proved
reported_utc: "2026-12-30T05:14:09Z"
updated: 2026-12-30T05:14:09Z
doi: "10.4086/cjtcs.2014.010"
vor_url: "https://cjtcs.cs.uchicago.edu/articles/2014/10/contents.html"
vor_pdf_url: "https://cjtcs.cs.uchicago.edu/articles/2014/10/cjtcs.2014.010.pdf"
vor_pdf_sha256: "794f7c0b415a9fdeb8e523ccbdcd474c4598dabd91b1f061f3d2703e3b8229c0"
license: CC-BY
identifiers: ["doi:10.4086/cjtcs.2014.010"]
---

# O(N)-Round Exact Quantum Leader Election on Directed Anonymous Networks

## Problem Statement

Consider a synchronous, fault-free anonymous quantum network of $n$ parties whose underlying communication graph is an unknown strongly connected *directed* graph (each party knows its incoming and outgoing port numbers, but has no unique identifier and no reverse link need exist for an outgoing edge). Every party is given a common upper bound $N \ge n$ on the number of parties. The leader election problem $\mathrm{LE}_n$ requires the parties to output a status so that exactly one party is elected leader, with certainty and in a bounded number of rounds.

**Open Question (Kobayashi, Matsumoto, and Tani, *CJTCS* 2014, Article 10, Section 6, p. 26, verbatim):**

> "Another open question is whether $\mathrm{LE}_n$ can exactly be solved in $O(N)$ rounds for a given upper bound $N$ of $n$, when the underlying graph is directed."

## Context and Open Question

- **Undirected case (settled by the paper):** Kobayashi, Matsumoto, and Tani give quantum reductions via exact amplitude amplification showing that on any unknown *undirected* anonymous quantum network, $\mathrm{LE}_n$ reduces to computing the symmetric functions $H_0$ (agreement verification) and $H_1$ (solitude verification) (Theorem 1.1, p. 4), and $H_1$ in turn reduces to $H_0$ (Theorem 1.2, p. 5). Instantiating with an $O(\Delta)$-round, $O(\Delta m)$-bit $H_0$-algorithm (Claim 5.1, p. 25) yields exact $\mathrm{LE}_n$ in $O(N)$ rounds and $O(m N^3)$ bits given only $N$ (Corollary 1.5, p. 7 / p. 25).
- **Directed obstruction (Section 6, p. 26):** Both the adjoint $A^\dagger$ in amplitude amplification and garbage erasure after computing $H_0$ and $\mathrm{CS}$ require inverting communication. In an unknown undirected graph, a message sent along a path can be returned along the exact reverse sequence of port numbers in $1$ round per hop. In a directed graph, no reverse edge need exist: returning across a single arc of a directed $n$-cycle requires $n - 1$ forward rounds, and reversing an $(n-1)$-hop broadcast naively hop-by-hop takes $(n-1)^2$ rounds.
- **Prior directed-graph algorithm:** The earlier exact quantum algorithm of Tani, Kobayashi, and Matsumoto (*STACS* 2005 / *ACM TOCT* 4(1), Art. 1, 2012, cited as `[35, Sec. 4]`) handles directed graphs in polynomial rounds ($O(n^2)$ rounds when $n$ is known) by using a classical subroutine computing the parity function over distributed bits, which increases the round complexity.
- **What remains open:** Does there exist an exact quantum algorithm solving $\mathrm{LE}_n$ in $O(N)$ rounds on arbitrary unknown strongly connected directed anonymous quantum networks when parties know only an upper bound $N \ge n$? (Section 6 also asks the closely related question of whether computing parity is necessary to solve $\mathrm{LE}_n$ in the directed setting.)

## Verification

Command: `.venv/bin/python -B -W error -u targets/kobayashi-cjtcs2014.010-directed-le-rounds/verify.py` (exit `0`, `ALL_CHECKS_PASSED`). Promoted verbatim from `notes/attack-3-verify.py` (SHA-256 `12e14fa544ecc4e67d820e6125e732b4efdd8507e9d204202d7c1c940268356c`; pre-existing screening baseline preserved at [`notes/screening-verify-baseline.py`](notes/screening-verify-baseline.py), SHA-256 `879ae966a94c0c36befdc0e40377a1d08ad4221b3f2c674e679accaf1a12e969`). Zero floats / zero `ast.Div` (`imports=['ast', 'collections', 'itertools', 'math', 'pathlib']`). Verifies exact $\mathbb{Z}[\zeta_L]$ unitarity & state-vector evolution, 13 digraph families (all branches A/B/C), `1454/1454` exhaustive nonzero-amplitude shifted-QFT outcomes, and end-to-end `GenDirLE(N=8)` across 11 digraphs (`50` rounds, `1` quantum round).

## Resolution (`#422`, reported `2026-12-30`)

- **Outcome:** `proved` (**YES** — exact zero-error quantum $\mathrm{LE}_n$ on unknown strongly connected directed anonymous port-numbered networks with common upper bound $N \ge n$ is solvable in **`7N - 6 = O(N)` rounds** with **only `1` quantum round**, $O(|E| N \log N)$ qubits, $O(D |E| N^4 \log(D N))$ classical bits, and $\mathrm{poly}(N)$ local time per party).
- **Label:** `written proof, internally audited` *(this is not external peer review and not formalized in Lean 4).*
- **Method:** `Subroutine Q'_{\hat{n}}` shares a $\mathbb{Z}_{\hat{n}}$-qudit cat state in `1` forward quantum round; by the Subgroup Lemma (`Lemma 2`), shifts on any view class $S_1$ form a subgroup $H = m\mathbb{Z}_{\hat{n}}$ computable via depth-$3(\hat{n}-1)$ DP; measuring $\lfloor a_u / m \rfloor$ collapses $S_1$ onto a size-$s_2$ subset $S_2$ holding a constant-offset $\mathbb{Z}_m$-GHZ state; local $\mathrm{QFT}^\dagger$ disentanglement + Pass 2 phase-sum $\widetilde{W}$ + local shifted-QFT $V \in U(m)$ enforces $\sum_{u \in S_2} z_u \equiv -1 \pmod m$, forcing final view class size $k' = 1$ in one shot (`Prop. 1`). Running $\hat{n} \in \{2,\dots,N\}$ in parallel rejects all $\hat{n} > n$ as `"error"` with probability `1` (`Prop. 2`).
- **Promoted files & audit receipts:**
  - Proof: [`PROOF.md`](PROOF.md) (verbatim from `notes/attack-3-proof.md`, SHA-256 `ccca97515cb0cffcc388a468285dbc8b487cb5be750a045daffa661d20176a4e`)
  - Verifier: [`verify.py`](verify.py) (verbatim from `notes/attack-3-verify.py`, SHA-256 `12e14fa544ecc4e67d820e6125e732b4efdd8507e9d204202d7c1c940268356c`)
  - Consolidated audit: [`AUDIT.md`](AUDIT.md) (SHA-256 `667ead9a4867eccab539c65fce2010f76a835d152d008a1750462b78726b85a7`; records `N1–N2` & 5 independent stress tests)
  - Internal audit: blind Pro `audit-2` **R1 PASS** ([`notes/audit-2-r1.md`](notes/audit-2-r1.md), `08296eb009a4d9f11a8c448583d6149bdf92ed9e4a5dd35478df2b02cfe42179`, `0` blocking, `2` minor nits `N1–N2`)
  - Novelty: G2 `watch-1` `CLEAR` ([`notes/watch-1-g2.md`](notes/watch-1-g2.md), `a1395c52222177ddf7d7cbd6bf65e4c15ae151cfb7fb7e99c4c6c227cc9af10b`); G3 `watch-2` `PASS/CLEAR` ([`notes/watch-2-g3.md`](notes/watch-2-g3.md), `22d15acbe715dffc8a27c900674ca07e453df51b2923416431b901438da5d234`, `S2 85/85 next=None`, `OCv2 60/60`)

## Scope and Non-Claims

- Companion Section 6 question (whether computing parity is necessary for $\mathrm{LE}_n$ on directed graphs) is not part of this target.
- This proof and [verify.py](verify.py) are **not external peer review** and **not formalized in Lean 4**.
