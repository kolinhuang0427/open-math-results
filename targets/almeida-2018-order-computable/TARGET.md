---
id: almeida-2018-order-computable
title: Existence of a Decidable Locally Finite Pseudovariety of Finite Algebras That Is Not Order Computable
source: "Jorge Almeida and Alfredo Costa (2018), 'Profinite topologies', arXiv:1804.08004v1 §2.6 L1846–1854 (Handbook of Automata Theory, Vol. I, EMS 2021), extending Almeida and Steinberg (2000), Proc. Lond. Math. Soc. 80(1):50–74"
domain: cs.FL / Universal Algebra & Profinite Algebras
status: reported
owner: scout-5
created: 2026-11-30
updated: 2026-12-01T13:26:00Z
---

# Target: Are All Decidable Locally Finite Pseudovarieties Order Computable?

## Exact Open Problem Statement

From Jorge Almeida and Alfredo Costa (2018), *"Profinite topologies"*, [`arXiv:1804.08004v1`](https://arxiv.org/abs/1804.08004) Section 2.6 (`Decidability and tameness`, `L1846–1854`), extending Almeida and Steinberg (*Proc. Lond. Math. Soc.* **80**(1):50–74, 2000):

> *"A decidable locally finite pseudovariety $\mathbf{V}$ is said to be **order computable** if the function that associates with each positive integer $n$ the cardinality of the algebra $\overline{\Omega}_n \mathbf{V}$ is computable. It seems to be an open problem whether every locally finite pseudovariety is order computable."* (`arXiv:1804.08004v1` `L1846–1851`)

## Settlement Summary (Disproof for General Finite Algebras)

We construct an explicit **decidable, locally finite pseudovariety $\mathbf{V}$ of finite algebras** of finite signature $\Sigma = (*, m, 0)$ (one binary operation $*$, one ternary majority operation $m$, one constant $0$) that is **not order computable** (`PROOF.md`, verified cleanly on finite instances by `verify.py`):

- For every Turing machine index $e \ge 2$ that halts on the blank tape in $T(e) \ge 2$ steps, we define a finite $\Sigma$-algebra $A_{e, T(e)}$ of cardinality $\ge e \cdot T(e)$ whose binary operation requires all $e$ irreducible generators $a_1, \dots, a_e$ to advance around a strongly connected computation cycle of length $e \cdot T(e)$, and whose ternary majority operation $m(x, y, z)$ equals $0$ on pairwise distinct arguments.
- Letting $\mathbf{V} = \mathsf{HSP}_{\mathrm{fin}}(\{A_{e, T(e)} : e \in K\} \cup \{A^{\mathrm{acyc}}_e : e \ge 2\})$, congruence distributivity via $m$ and Jónsson's Lemma force every subdirectly irreducible member of $\mathbf{V}$ into $\mathsf{HS}(\mathcal{K})$, making $B \in \mathbf{V}$ decidable (any cyclic SI factor exposes $e$ and $T(e) \le |B|$ directly, while every acyclic SI factor of size $q$ lies in $\bigcup_{2 \le e' \le 2q} \mathsf{HS}(A^{\mathrm{acyc}}_{e'})$), keeping $\mathbf{V}$ locally finite, and ensuring $|\overline{\Omega}_e \mathbf{V}| \ge e \cdot T(e)$ grows faster than every computable function (resolving the Halting Problem if $e \mapsto |\overline{\Omega}_e \mathbf{V}|$ were computable).

## Scope Disclosure

- **Refutes verbatim general-algebra statement (`arXiv:1804.08004v1` `L1846–1854`):** Settles the general-algebra question explicitly posed in Section 2 (*"Profinite topologies for general algebras"*) of Almeida–Costa (`2018`).
- **Associative semigroups open:** The specialization restricted exclusively to pseudovarieties of **finite semigroups** (from Almeida & Steinberg, *Proc. Lond. Math. Soc.* **80**, 2000; paywalled OUP VoR not directly verified) remains open.
- **VoR gap:** `arXiv:1804.08004v1` (`2018`) is the open-access preprint of the *Handbook of Automata Theory* Vol. I (EMS Press, 2021) chapter; the published EMS volume was not accessed directly.
- **Verification & audit receipts (`status: reported`):** Pure-Python zero-float `verify.py` (Suites 0–3 `ALL VERIFICATION SUITES PASS`) and independent `notes/indep_check_check-3.py` (Suites 0–3 `ALL INDEP_CHECK_3 SUITES PASS`) exit `0` with clean ASTs; Gate 1+2 (`notes/check-check-3.md`), 2000–Nov 2026 prior-art & scope (`notes/watch-2-prior-art.md`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), and blind Pro Gate 3 Pass-2 audit (`notes/audit-audit-1.md`, `0` blocking defects) all PASS.
