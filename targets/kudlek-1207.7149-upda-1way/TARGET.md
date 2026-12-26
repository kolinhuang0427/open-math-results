---
slug: kudlek-1207.7149-upda-1way
status: reported
owner: scout-3
updated: 2026-12-26T06:50:57Z
outcome: proved
source: "Manfred Kudlek, On the Existence of Universal Finite or Pushdown Automata, DCM 2011, EPTCS 88, pp. 79-86 (2012)"
doi: "10.4204/EPTCS.88.7"
vor_url: "https://arxiv.org/abs/1207.7149v1"
vor_pdf_url: "https://arxiv.org/pdf/1207.7149"
vor_pdf_sha256: "3835f3317a426730038615c6d6bd26c3047e277aa82eebdd7f74665cc37a0eba"
license: "arXiv non-exclusive distribution license (EPTCS 88 proceedings)"
identifiers: ["doi:10.4204/EPTCS.88.7", "arxiv:1207.7149"]
tags: [formal-languages, pushdown-automata, pushdown-transducers, universal-automata, context-free-languages]
---

# Impossibility of a 1-Way DPDT-Encoded Universal Pushdown Automaton (Kudlek 2012, Section 6)

## Source & Verbatim Statement

From Manfred Kudlek, *"On the Existence of Universal Finite or Pushdown Automata"*, *DCM 2011*, *Electronic Proceedings in Theoretical Computer Science* (**EPTCS**) **88**, pp. 79–86 (issued July 30, 2012; `arXiv:1207.7149v1` submitted July 31, 2012; `doi:10.4204/EPTCS.88.7`, resolving to `https://arxiv.org/abs/1207.7149v1`; PDF `84,546` bytes, `8` pages, SHA-256 `3835f3317a426730038615c6d6bd26c3047e277aa82eebdd7f74665cc37a0eba`; p. 79 footnote notes Manfred Kudlek passed away June 18, 2012, prior to publication):

- **Section 6 (*Outlook*), p. 85 (verbatim):**
  > "Further research has to be done on encoding and decoding device. Our conjecture is that 1-way deterministic are not sufficient for the existence of a universal pushdown automaton."

*(The printed text omits the noun phrase "pushdown transducers" directly after "1-way deterministic", referring back to "2-way deterministic pushdown transducers" in the preceding sentence.)*

## Result Proved

**Kudlek's conjecture is proved unconditionally (full proof in [PROOF.md](PROOF.md)):**

- **Theorem 1:** For any finite alphabets $\Gamma, \Sigma_U$, any representation function $R$ mapping DFAs over $\{0, 1\}$ to strings $R(M) \in \Gamma^*$, any 1-way deterministic pushdown transducer (`1-DPDT`) $T$ (with or without an explicit input endmarker, accepting by final state or empty stack, with arbitrary bounded-length pushes and outputs) computing a partial function $\tau : \Gamma^* \# \{0, 1\}^* \rightharpoonup \Sigma_U^*$, and any 1-way nondeterministic pushdown automaton (`1-NPDA`) $U$ over $\Sigma_U$, there exist a unary cyclic DFA $M_N$ recognizing $\{0^N\}^*$ ($N \ge 1$) and $m \ge 0$ such that either $\tau(R(M_N) \# 0^m)$ is undefined or $\tau(R(M_N) \# 0^m) \in L(U) \not\!\!\iff N \mid m$.
  - **Lemma 1 (Uniform Unary Periodicity of `1-DPDT`s):** By valley-time pigeonhole on $Q_T \times \Delta_T$ and the deterministic $\alpha$-popping orbit $\pi_\alpha$, there is a finite set $\mathcal{F}_T$ ($|\mathcal{F}_T| \le |Q_T||\Delta_T|$, depending only on $T$) such that for every prefix $z$, $\tau(z 0^{m_1 + rP'}) = A V^r B W^r C$ for some $(P', V, W) \in \mathcal{F}_T$.
  - **Lemma 2 (Uniform Step-Size Lemma):** For any fixed context-free language $L$ and strings $V, W$ not both empty, there exists $M(L, V, W) \le g^2 4^g$ (independent of $A, B, C$; $g$ the nonterminal count of a CNF grammar for $h^{-1}(L) \setminus \{\lambda\}$) such that whenever $S = \{r \in \mathbb{N} : A V^r B W^r C \in L\}$ is infinite, there exist $r \in S$ and $d \in \{1, \dots, M(L, V, W)\}$ with $r + d \in S$ (via marked-leaf skeleton shrinking, re-insertion, and sign-balancing $d = a_{j_1} b_{j_2} - a_{j_2} b_{j_1}$, plus the single-variable case).
  - Picking any prime $N > M^* = \max(\{P'\} \cup \{M(L(U), V, W)\})$ yields $\gcd(P', N) = 1$, forcing $S_N = r^* + N\mathbb{N}$ (minimum gap $N > M^*$), a contradiction.
- **Corollary 2 (Reversed Input Order):** The identical impossibility holds for reversed representations $w \# R(M)$.
- **Positive note on $L_K$:** Notably, `1-DPDT` $\to$ `1-NPDA` *does* accept $L_K = \{u_1 \# \dots \# u_K \% u_1^R \# \dots \# u_K^R\}$ for all $K \ge 1$ (checked in [verify.py](verify.py)), which is why the unconditional unary cyclic DFA family $\{0^N\}^*$ is used instead.

## Verification

- Exact-integer verifier [verify.py](verify.py), executed via `.venv/bin/python -B -W error -u targets/kudlek-1207.7149-upda-1way/verify.py`, exit `0`:
  - `AST_SELF_AUDIT=PASS nodes=7092`
  - `LEMMA_1_AND_COR_2_OK dpdts=3`
  - `LEMMA_2_CNF_OK balanced_steps=(3, 1, 1)`
  - `LK_POSITIVE_OK tested=9`
  - `THEOREM_1_PRIME_OK cases=765`
  - `ALL_CHECKS_PASSED`

## Scope and Non-Claims

- **Scope:** Unconditional impossibility for all `1-DPDT`s (general or quasi-lettering, with or without explicit input endmarker, final-state or empty-stack acceptance) paired with any `1-NPDA` $U$, covering both $R(M)\#w$ (Theorem 1) and $w\#R(M)$ (Corollary 2), with no inverse-decoder, $\tau(\mathbf{CF}) \subseteq \mathbf{CF}$, or representation-length assumptions.
- **Not claimed:**
  - **2-way** deterministic pushdown transducers are not ruled out (Kudlek, Section 4, pp. 83–84, already builds a universal PDA using a 2-way PDT emitting a length-dependent repetition of $R(M)$).
  - Arbitrary shuffle representations $R(M) \shuffle \# \shuffle w$ repeating or interleaving $R(M)$ depending on $|w|$ are not addressed.
  - **Not externally peer-reviewed and not formalized in Lean 4.**
