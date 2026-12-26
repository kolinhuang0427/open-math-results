---
status: reported
outcome: disproved
owner: scout-1
updated: 2026-12-26T12:23:51Z
source: "Kord Eickmeyer and Martin Grohe, Randomisation and Derandomisation in Descriptive Complexity Theory, Logical Methods in Computer Science 7(3:14) 2011, pp. 1-24 (published 2011-09-21; 24 PDF pp., 339,057 B), §7 Summary and Open Problems, p. 23"
doi: "10.2168/lmcs-7(3:14)2011"
vor_url: "https://lmcs.episciences.org/714"
vor_pdf_url: "https://lmcs.episciences.org/714/pdf"
vor_pdf_sha256: "fb1e5bc12f2fc9ff0cabe58b5cf85a9b7f72011a66469ace6c4bbbcdbfada7cb"
license: "CC BY-ND 2.0 (Creative Commons Attribution-NoDerivs, PDF p. 24); arXiv non-exclusive distribution license (landing page)"
identifiers: ["doi:10.2168/lmcs-7(3:14)2011", "arxiv:1107.3430"]
---

# eickmeyer-lmcs2011-bpfo-words

## Problem Statement (Verbatim)

Source: Kord Eickmeyer and Martin Grohe, *Randomisation and Derandomisation in Descriptive Complexity Theory*, *Logical Methods in Computer Science* **7**(3:14), 2011, pp. 1–24 (`doi:10.2168/lmcs-7(3:14)2011`, `arXiv:1107.3430v2`, published `2011-09-21`; `24` PDF pp., `339,057` B; `CC BY-ND 2.0`, 15.3 years old), §7 (*Summary and Open Problems*), p. 23:

> *"In [10], the first author proves some non-definability results for BPFO, namely that, on vocabularies with only unary relations, BPFO can be derandomised, and that the ordering relation $\le$ can not be defined in BPFO from its corresponding successor relation. A natural next step would be to prove whether BPFO can be derandomised on word models or not."*

Here `[10]` is K. Eickmeyer, *Non-definability results for random first-order logic* (CSL 2011). For a finite alphabet $\Sigma$, a (finite, nonempty) word model is the ordered structure $w = (\{0, \dots, n-1\}, \le, (P_a)_{a \in \Sigma})$, and $\mathrm{BPFO} = \mathrm{P}_{(1/3, 2/3]}\mathrm{FO}$ consists of formulas $\phi \in \mathrm{FO}[\tau \cup \rho]$ (with disjoint random relational vocabulary $\rho$ of arbitrary finite arities, each tuple included independently with probability $1/2$) satisfying $\Pr_{X \in \mathcal{X}(w, \rho)}[X \models \phi] \le 1/3$ or $> 2/3$ on every word model $w \in \Sigma^+$. The question asks whether every $\mathrm{BPFO}$-definable class of finite word models is definable in $\mathrm{FO}[\le, (P_a)_{a \in \Sigma}]$ (i.e., is star-free), or whether $\mathrm{BPFO}$ strictly exceeds $\mathrm{FO}$ on word models. (The paper also notes the weaker successor-only vocabulary $\{S, (P_a)_{a \in \Sigma}\}$, on which $\le$ is not definable in $\mathrm{BPFO}$.)

## Result Summary

**Answer: NO — $\mathrm{BPFO}$ cannot be derandomised on ordered word models.** Full proof in [PROOF.md](PROOF.md).

Using only a **single ternary random relation** $R$, even the one-sided error fragments $\mathrm{RFO} = \mathrm{P}_{(0, 2/3]}\mathrm{FO}$ and $\mathrm{co\text{-}RFO} = \mathrm{P}_{[1/3, 1)}\mathrm{FO}$ separate from $\mathrm{MSO}$ (all regular languages) and indeed from all context-free languages on ordered word models over every finite alphabet $\Sigma$ with $|\Sigma| \ge 2$ (and on single-predicate ordered binary word structures $\tau_{\mathrm{bin}} = \{\le, P\}$):

1. **Theorem 1 (Six-letter base-$4$ matrix counter language $L_{\mathrm{mat}} \subseteq \Sigma_6^+$):** For each $m \ge 1$, $w_m$ lists all $4^{m^2}$ integers $0, 1, \dots, 4^{m^2}-1$ in LSB-first base-$4$ as $m \times m$ digit matrices separated by row delimiter $r$ and block delimiter $b$, giving exact length $n_m = (m^2 + m) 4^{m^2} - 1$. An explicit sentence $\phi_{\mathrm{mat}} \in \mathrm{FO}[\tau_6 \cup \{R\}]$ uses slices $R(y, \cdot, \cdot)$ to witness order-preserving bijections ($\mathrm{OPBij}$) verifying $m \times m$ geometry and base-$4$ increment with carry. It has zero-error soundness ($\Pr = 0$ on every finite $\tau_6$-structure not isomorphic to any $w_m$), single-query failure $(1 - 2^{-m^2})^{n_m}$, and Bernoulli completeness $\Pr[(w_m, R) \models \phi_{\mathrm{mat}}] \ge 121/128 > 2/3$ for every $m \ge 1$ (with exact probability $(127/128)^4$ at $m = 1$). Since $n_{m+1} > 2 n_m$, the pumping lemma shows $L_{\mathrm{mat}}$ is neither regular nor context-free, so $\mathrm{RFO}[\tau_6] \not\subseteq \mathrm{MSO}[\tau_6]$ and $\mathrm{co\text{-}RFO}[\tau_6] \not\subseteq \mathrm{MSO}[\tau_6]$.
2. **Theorem 2 (Every alphabet $|\Sigma| \ge 2$ and $\tau_{\mathrm{bin}} = \{\le, P\}$):** The prefix-free star-free encoding $\mathrm{enc} : \Sigma_6^+ \to \{0,1\}^+$ mapping the six letters to `01`, `011`, ..., `0111111` yields an $\mathrm{FO}$-relativised sentence $\phi_{\mathrm{mat}}^{(2)} \in \mathrm{FO}[\tau_2 \cup \{R\}]$ (and $\phi_{\mathrm{mat}}^{\mathrm{bin}} \in \mathrm{FO}[\tau_{\mathrm{bin}} \cup \{R\}]$) with exact probability preservation on every codeword, zero acceptance on non-codewords, and sparse lengths $\ell_{m+1} > 2\ell_m$. Embedding $\{0,1\}$ into any two distinct letters of $\Sigma$ yields $\mathrm{RFO}[\tau_\Sigma] \not\subseteq \mathrm{MSO}[\tau_\Sigma]$ and $\mathrm{co\text{-}RFO}[\tau_\Sigma] \not\subseteq \mathrm{MSO}[\tau_\Sigma]$ for every $|\Sigma| \ge 2$.

## Verification

Command:

```bash
.venv/bin/python -B -W error -u targets/eickmeyer-lmcs2011-bpfo-words/verify.py
```

Stdout (exit code `0`):

```text
AST_SELF_AUDIT=PASS nodes=4787
M1_EXACT_OK w1_len=7 exact_prob=260144641/268435456 union_lb=121/128
OPBIJ_EXHAUSTIVE_OK m2_disj=1/16 m2_ovlp=1/16 m3_disj=1/512 m3_ovlp=1/512
SOUNDNESS_AND_M2_OK adversarial_rejected=19 w2_len=1535
ALGEBRAIC_BOUNDS_OK m=1..8 exact_bigint_gap_m1_m2=PASS
BINARY_ENCODING_OK enc_w1_len=35 enc_w2_len=6905 malformed_rejected=7 sparse_gap_m1_8=PASS
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- This proves $\mathrm{RFO} \not\subseteq \mathrm{MSO}$ and $\mathrm{co\text{-}RFO} \not\subseteq \mathrm{MSO}$ (hence $\mathrm{BPFO} \not\subseteq \mathrm{FO}$) on finite ordered word models with linear order $\le$ over every finite alphabet $\Sigma$ with $|\Sigma| \ge 2$ (and on $\tau_{\mathrm{bin}} = \{\le, P\}$), using a single ternary random relation $R$.
- **Exclusions:** This proof makes **no** claim for successor-only word models $\mathrm{BPFO}[+1, (P_a)_{a \in \Sigma}]$ without built-in $\le$, for unary alphabets ($|\Sigma| = 1$), or for whether a single binary random relation ($k = 2$) suffices in place of a ternary random relation ($k = 3$).
- This proof has not been externally peer-reviewed and has not been formalized in Lean 4.
