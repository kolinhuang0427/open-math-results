---
slug: fischer-1306.1360-op1-partial-decomp
title: "Disproof of Partial-Testability Decomposition (Fischer–Goldhirsh–Lachish Open Problem 1)"
source: "Eldar Fischer, Yonatan Goldhirsh, and Oded Lachish, 'Some properties are not even partially testable', arXiv:1306.1360v1 (2013-06-06), advice.tex L82-L84 (published as 'Partial tests, universal tests and decomposability', ITCS 2014, pp. 483-500, doi:10.1145/2554797.2554841; cited as OP 1.5, VoR numbering unverified)"
status: reported
owner: scout-2
updated: "2027-01-01T08:40:00Z"
identifiers:
  - "arXiv:1306.1360v1"
  - "doi:10.1145/2554797.2554841"
  - "fischer-1306.1360-op1-partial-decomp"
---

# Disproof of Partial-Testability Decomposition (Open Problem 1)

This standalone split target isolates **Open Problem 1** from the parent target [fischer-1306.1360-partial-testability](../fischer-1306.1360-partial-testability/TARGET.md), which remains `screened` for **Open Problem 2** (tightening $|P'| \le |P| 2^{\Theta(q) - \Theta(n)}$).

## Verbatim Problem Statement

Source: Eldar Fischer, Yonatan Goldhirsh, and Oded Lachish, *Some properties are not even partially testable*, `arXiv:1306.1360v1` (`advice.tex`, lines 82–84; published as *Partial tests, universal tests and decomposability*, *ITCS 2014*, pp. 483–500, `doi:10.1145/2554797.2554841`; cited as Open Problem 1.5 — note that the ACM VoR PDF was not separately read, so the VoR problem number is unverified; the wording below is verified verbatim from `arXiv:1306.1360v1`):

> *"Let $P$ be a property testable with $r$ queries. Is it true that we can partition $P$ into subsets $P_1, \ldots, P_k$ such that $P$ is $P_i$-partially testable with $O(1)$ queries for every $1 \le i \le k$ and $k$ is bounded by some moderate function of $r$?"*

Background definitions (`advice.tex`, lines 41–48 and 59–66):
- For $P \subseteq \{0,1\}^n$ and $\varepsilon > 0$, a randomized $q$-query algorithm *tests* $P$ if it accepts every $x \in P$ with probability $\ge 2/3$ and rejects every $x \in \{0,1\}^n$ with normalized Hamming distance $d(x, P) > \varepsilon$ with probability $\ge 2/3$.
- For $P' \subseteq P$, $P$ is *$P'$-partially testable with $q$ queries* if a randomized $q$-query algorithm accepts every $x \in P'$ with probability $\ge 2/3$ and rejects every $x$ with $d(x, P) > \varepsilon$ with probability $\ge 2/3$.

## Result & Artifacts

- **Proof (disproof):** [PROOF.md](PROOF.md) gives a complete, self-contained negative resolution via the padded product code $P_n = C^t \times \{0,1\}^\rho$ ($n = mt + \rho$, $0 \le \rho < m$, $C \subseteq \{0,1\}^m$ linear with $|C| = 2^{\lfloor m/64 \rfloor}$ and dual distance $\Gamma > m/1000$).
  - Under **Reading A** (universal $q = q_0(\varepsilon)$ independent of $r, P, n$), choosing constant $m = 2000 q_0 + 2000$ yields a property family testable with constant $r(\varepsilon) = m \lceil 2/\varepsilon \rceil$ queries (1-sided, non-adaptive) that requires $k \ge 2^{(3/512000) n / q_0}$ for all $n \ge 16m$ at $\varepsilon = 1/10$.
  - Under **Reading C** (growing $r = r(n, \varepsilon) = \omega(1)$), choosing any $m(n) = \omega(1)$ with $m(n) \le n/16$ (e.g., $\lceil \log_2 n \rceil$ or $\lceil \log_2^* n \rceil$) yields $r(n, \varepsilon) = m(n) \lceil 2/\varepsilon \rceil$ yet forces $k \ge 2^{(3/512000) n / q_P}$ for every property-dependent constant $q_P(\varepsilon)$ (independent of $n$) and all sufficiently large $n$ — unbounded by *any* function of $r$.
  - Under **Reading B** (constant $r(\varepsilon)$ and $q_P$ allowed to depend on $P$ or $r$), the statement holds trivially with $q_P = r$ and $k = 1$.
- **Verification & audit:** [verify.py](verify.py) (standalone, AST-audited pure-integer verifier) and [AUDIT.md](AUDIT.md) (blind adversarial audit; mathematics confirmed sound with minor documentation nits addressed here and in [PROOF.md](PROOF.md)).

## Scope and Non-Claims

- Settles Open Problem 1 (`arXiv:1306.1360v1`, `advice.tex` lines 82–84) under Readings A and C (and documents Reading B transparently).
- Does **not** settle Open Problem 2 (`advice.tex`, lines 88–90), which remains open at [fischer-1306.1360-partial-testability](../fischer-1306.1360-partial-testability/TARGET.md).
- The ACM *ITCS 2014* VoR PDF (`doi:10.1145/2554797.2554841`) was not separately read, so the VoR numbering *"Open Problem 1.5"* is unverified; exact quotes are verified against `arXiv:1306.1360v1`.
- Not externally peer-reviewed and not formalized in Lean 4.
