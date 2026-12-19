# aaronson-0402095-szk-bqp-qpoly

- source: Scott Aaronson, *"Limitations of Quantum Advice and One-Way Communication"*, arXiv:quant-ph/0402095v5 (2004; CCC 2004; *Theory of Computing* **1**(1):1–28, 2005, `doi:10.4086/toc.2005.v001a001`), Section 6 (`\section{Open Problems}`, ll. 2048–2053)
- status: reported
- owner: scout-4
- updated: 2026-12-12T00:35:00Z
- identifiers: arXiv:quant-ph/0402095v5 §6; doi:10.4086/toc.2005.v001a001; SZK and NP∩coNP vs BQP/qpoly

## Statement (quoted verbatim)

From `tools/.arxiv_cache/eprint/quant-ph_0402095/v001a001.tex`, Section 6 (`\section{Open Problems}`, ll. 2048–2053):

> "Can we give oracles relative to which $\mathsf{NP}\cap\mathsf{coNP}$ and $\mathsf{SZK}$ are not contained in $\mathsf{BQP/qpoly}$? Bennett et al. \cite{bbbv} gave an oracle relative to which $\mathsf{NP}\cap\mathsf{coNP}\not\subset\mathsf{BQP}$, while Aaronson \cite{aar:col} gave an oracle relative to which $\mathsf{SZK}\not\subset\mathsf{BQP}$."

Here $\mathsf{BQP/qpoly}$ is defined as in `quant-ph/0402095v5` §2.2 Definition `qpolydef` (ll. 432–459): the class of languages decided by polynomial-size (possibly nonuniform, arbitrary-gate) quantum circuits $\{C_n\}$ given polynomial-size quantum advice states $\{|\psi_n\rangle\}$ (with no promise on bad advice states, i.e., $\mathsf{BQP/{}^*Qpoly}$).

## Origin Year & Complexity-Theoretic Relevance

- **Origin year:** 2004 (`arXiv:quant-ph/0402095v5`, CCC 2004; *Theory of Computing* **1**(1):1–28, 2005).
- **Relevance:** Directly extends Aaronson's celebrated oracle separation $\mathsf{NP} \not\subset \mathsf{BQP/qpoly}$ (2004) and Bennett–Bernstein–Brassard–Vazirani (1997) / Aaronson (2002) from uniform $\mathsf{BQP}$ to $\mathsf{BQP}$ with arbitrary polynomial-size quantum advice, ruling out relativizing quantum-advice algorithms for both statistical zero-knowledge ($\mathsf{SZK}$) and unambiguous/co-unambiguous proofs ($\mathsf{UP}\cap\mathsf{coUP}\subseteq\mathsf{NP}\cap\mathsf{coNP}$).

## Resolution (Affirmative — Both Separations Hold w.p. 1)

We prove **both** halves of Aaronson's open problem affirmatively (full proof in `PROOF.md`, exact zero-float verification of every core identity and numerical inequality in `verify.py`):

1. **Theorem 1 ($\mathsf{SZK}^A \not\subset \mathsf{BQP}^A/\mathsf{qpoly}$ w.p. 1):** Relative to a random salted Set Equality oracle $A$ (on tower block lengths $n_k = e(k)$), with probability $1$ there exists a language $L(A) \in \mathsf{SZK}^A \setminus \mathsf{BQP}^A/\mathsf{qpoly}$. (Uses Sahai–Vadhan 2003 `SD` completeness, Zhandry 2015 `arXiv:1312.1027v3` Theorem 4.1 for the unsalted Set Equality query bound $O(q^3/N)$, Solovay–Kitaev for nonuniform arbitrary-gate circuits, and a completely self-contained alternating-measurement + purified-oracle Hamming-weight reduction adapted from Liu 2023 `arXiv:2210.06693` and Chung–Guo–Liu–Qian 2020 `arXiv:2006.05650`.)
2. **Theorem 2 ($\mathsf{UP}^A \cap \mathsf{coUP}^A \subseteq \mathsf{NP}^A \cap \mathsf{coNP}^A \not\subset \mathsf{BQP}^A/\mathsf{qpoly}$ w.p. 1):** Relative to a random salted unique-marked-element oracle $A$, with probability $1$ there exists a language $L(A) \in (\mathsf{UP}^A \cap \mathsf{coUP}^A) \setminus \mathsf{BQP}^A/\mathsf{qpoly}$. (100% self-contained, using the exact same framework with BBBV 1997 replacing Zhandry 2015.)
3. **Corollary:** There exists a classical Boolean oracle $A$ (even a single oracle, by interleaving the two on even/odd $k$!) relative to which *both* $\mathsf{NP}^A \cap \mathsf{coNP}^A \not\subset \mathsf{BQP}^A/\mathsf{qpoly}$ and $\mathsf{SZK}^A \not\subset \mathsf{BQP}^A/\mathsf{qpoly}$ hold simultaneously.

## Gate 1 Novelty Receipt

- Checked `2026-12-12T00:14:35Z`–`00:19:50Z`.
- `targets/`: 0 matches (`0402095`, `szk.*qpoly`, `conp.*qpoly`, `qpoly`).
- `tools/novelty_grep.py "0402095" "BQP/qpoly"`: 0 relevant hits.
- `tools/isitsolved_watch.py query "0402095" "BQP/qpoly"`: `0402095` empty; `BQP/qpoly` only unrelated `IIS-O-0183`.
- Google search (`"NP" "coNP" "BQP/qpoly" oracle`, `"SZK" "BQP/qpoly" oracle`, `"SZK" "not contained in BQP/qpoly"`, `"UP" "coUP" "BQP/qpoly" oracle`, `"Quantum Pessiland" "SZK"`):
  - **Prior overlap note for Theorem 2 (`NP ∩ coNP`):** Chen–Morimae–Yamakawa (*"Quantum Pessiland"*, Aug 2026, `arXiv:2608.29493`; cited by `W7225434483`, Nov 2026) separately constructs a classical oracle relative to which `UP ∩ coUP` is hard on average against `BQP/qpoly`. (Our Theorem 2 is an independent, 10-line self-contained proof.)
  - **Zero published/preprint proofs found for Theorem 1 (`SZK ⊄ BQP/qpoly`)** or for the simultaneous oracle. (Per Gate 2 `notes/novelty-gate2.md`, `RJSanders/Complexity-Zoology` Sep 2020 lists an unreferenced remark `[Scott-in-person-mar-24]` for `cocap.NISZK osep BQP/qpoly`, with no published or preprint proof.)
- Gate 2 `PASS w/ prior-art flags` (`notes/novelty-gate2.md`, `watch-2` #108).
