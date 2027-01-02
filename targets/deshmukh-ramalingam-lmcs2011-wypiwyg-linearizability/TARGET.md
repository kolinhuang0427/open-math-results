---
title: "Linearizability without control-flow interference avoidance and without global-variable-free interference"
source: "Jyotirmoy Deshmukh, G. Ramalingam, Venkatesh-Prasad Ranganath, and Kapil Vaswani, Logical Concurrency Control from Sequential Proofs, Logical Methods in Computer Science 7(3:10):1-29, 2011 (arXiv:1107.4422), Section 6.1 Footnote 3 (VoR PDF p. 16) & Section 6.4 (VoR PDF p. 25)"
status: reported
owner: scout-2
updated: "2027-01-02T02:03:35Z"
identifiers: ["doi:10.2168/LMCS-7(3:10)2011", "arXiv:1107.4422"]
doi: "10.2168/LMCS-7(3:10)2011"
vor_url: "https://doi.org/10.2168/LMCS-7(3:10)2011"
vor_pdf_url: "https://lmcs.episciences.org/986/pdf"
vor_pdf_sha256: "d4a9d77d63a5d4c0bacb24fecbb4c7242698095aa24129ba18ff03977815e65c"
arxiv_src_sha256: "0f20657fc52512bb270b3ef2dc922f42bced9a077259a376bf8491710eca6181"
license: "CC-BY-ND 2.0 (https://creativecommons.org/licenses/by-nd/2.0/; VoR PDF p. 29)"
published: "2011-09-02"
area: "Concurrency / formal verification / program synthesis"
problem_type: "Universal proof or counterexample (2 explicit conjectures on synthesized concurrency control)"
---

# Linearizability Conjectures in Proof-Guided Concurrency Control

## Exact Statement (Verbatim)

Source: Jyotirmoy Deshmukh, G. Ramalingam, Venkatesh-Prasad Ranganath, and Kapil Vaswani, *Logical Concurrency Control from Sequential Proofs*, *Logical Methods in Computer Science* **7**(3:10):1–29, 2011 (`doi:10.2168/LMCS-7(3:10)2011`, `arXiv:1107.4422`, published `2011-09-02`; VoR PDF pp. 16, 20–25, SHA-256 `d4a9d77d63a5d4c0bacb24fecbb4c7242698095aa24129ba18ff03977815e65c`; arXiv eprint SHA-256 `0f20657fc52512bb270b3ef2dc922f42bced9a077259a376bf8491710eca6181`).

Context: Given a sequential library with a sequential proof/closed basis, the authors synthesize lock-based concurrency control ensuring every concurrent execution is observationally equivalent, topologically consistent, and a permutation of a sequential execution (where procedure entry is the linearization point). Section 6.4 (VoR PDF p. 25) explicitly conjectures that preventing control-flow interference is unnecessary for linearizability, and Footnote 3 in Section 6.1 (VoR PDF p. 16) conjectures that cumulative-effect anomalies do not arise when specifications do not reference global variables.

Verbatim excerpt (Section 6.4, VoR PDF p. 25):

> We conjecture that the extensions presented in this section to avoid control-flow interference is not necessary to ensure linearizability. Indeed, note that if we can ensure that any concurrent execution is observationally equivalent and topologically equivalent to some sequential execution, this is sufficient. Our current technique ensures that the concurrent execution is also a permutation of the sequential execution: i.e., every procedure invocation follows the same execution path in both the concurrent and sequential execution. However, our current proof of correctness relies on this property. Relaxing this requirement is an interesting open problem.

Verbatim excerpt (Section 6.1 Footnote 3, VoR PDF p. 16):

> We conjecture that such concerns do not arise when the specification does not refer to global variables. For instance, the specification for our example in Fig. 1 does not refer to global variables, even though the implementation uses global variables.

## Resolution Status

- **Outcome:** **RESOLVED (both conjectures settled):**
  - **Theorem 1 (Section 6.4, VoR PDF p. 25):** **`TRUE`** — dropping branch-condition covering from a closed, return-covering basis preserves linearizability unconditionally under both partial correctness (`wlp`) and terminating total correctness (`wp_tot`); moreover, branch agreement (and the permutation property) in Lemma 6.2 (VoR PDF pp. 23–24) continues to hold whenever $\mathcal{P}(w_m)^* \neq \emptyset$, while in the degenerate case $\mathcal{P}(w_m)^* = \emptyset$ (where branch agreement / permutation can fail, e.g., `void` procedures with $\mathcal{P} \equiv \emptyset$) observational equivalence and linearizability hold trivially.
  - **Theorem 2 (Section 6.1 Footnote 3, VoR PDF p. 16):** **`TRUE`** under specification-level linearizability (Reading A), and **`FALSE`** under implementation-level atomicity / cumulative effects (Reading B, refuted by `Toggle()`).
- **Artifacts:** [PROOF.md](PROOF.md) and companion pure-integer [verify.py](verify.py) (SHA-256 prefix `057f3e04`, `1022` lines, `7583` AST nodes, `RC=0`, `DET=True`).
