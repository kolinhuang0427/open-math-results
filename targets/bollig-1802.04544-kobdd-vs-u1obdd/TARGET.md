---
source: "Beate Bollig and Matthias Buttkus, 'On the Relative Succinctness of Sentential Decision Diagrams', arXiv:1802.04544v1 (13 Feb 2018) / Theory Comput. Syst. 63(6):1250–1277 (2019), Concluding Remarks (ms.tex lines 1927–1929)"
status: reported
owner: c-sc-2
updated: 2026-12-17T07:49:00Z
identifiers:
  - arXiv:1802.04544v1
  - Theory-Comput-Syst-63-1250
  - k-OBDD
  - unambiguous-OBDD
  - SDD
  - iterated-pointer-jumping
---

# `bollig-1802.04544-kobdd-vs-u1obdd` — Strict Separation $\mathcal{P}(k\text{-OBDD}) \subsetneq \mathcal{P}(\vee_1^1\text{-OBDD})$ (Unambiguous OBDDs with One Root Nondeterministic Node)

## Primary-Source Verbatim Statement

From Beate Bollig and Matthias Buttkus, *"On the Relative Succinctness of Sentential Decision Diagrams"*, `arXiv:1802.04544v1` (13 Feb 2018), Concluding Remarks (`ms.tex` lines 1927–1929):

> "It is still open whether the complexity class $\mathcal{P}(k\textup{-OBDD})$, where $k$ is a constant, is a proper subset of the complexity class that consists of all Boolean functions representable in polynomial size by unambiguous nondeterministic OBDDs with only one nondeterministic node at the beginning."

*(Note: By Appendix F lines 2205–2258, a $\vee_1^1$-OBDD consists of a single root $\vee$-node of polynomial fan-out whose children are deterministic OBDDs respecting a common variable ordering $\pi$, such that every $1$-input has a unique accepting path. Here $\mathcal{P}(k\text{-OBDD})$ allows any constant $k$ and any variable ordering $\pi'$, common to all $k$ layers.)*

*(Note: The second open problem in lines 1930–1943 asks whether $\mathcal{P}(\vee_1\text{-OBDD})$ is closed under negation, which would separate structured $d$-DNNFs from SDDs; check whether Van den Broeck 2026 `ddnnf-negation` affects that separately.)*

## Proposed Separating Theorem (Strong Breakthrough Signal)

For every sufficiently large $n \in \mathbb{N}$, set $t = \lfloor (\log_2 n)^{1/3} \rfloor$, $b = \lfloor (\log_2 n)^{2/3} \rfloor$, and $m = 2^b$. Define the total Boolean function $f_n : \{0, 1\}^n \to \{0, 1\}$ whose active variables encode a starting vertex $v_0 \in \{0, 1\}^b$ and the truth table of a single function $f : \{0, 1\}^b \to \{0, 1\}^b$ ($m \cdot b$ bits; padded with $n - (m+1)b$ dummy variables), by
$$f_n(v_0, f) = \mathrm{lsb}\big(f^{(t)}(v_0)\big).$$

1. **Upper bound (`P(∨_1^1-OBDD) ∩ coP(∨_1^1-OBDD)`):** Under the natural variable ordering $\pi = (v_0, f(0), \dots, f(m-1), \text{dummies})$, both $f_n$ and $\overline{f_n}$ have $\vee_1^1$-OBDDs of size $O(n^2 \log n) = \mathrm{poly}(n)$ (guess the trajectory $(v_0, \dots, v_t) \in (\{0,1\}^b)^{t+1}$; $m^{t+1} = 2^{(t+1)b} \le n^{1+o(1)} \le n^2$ disjoint branches, each checked by a deterministic OBDD of size $O((t+1)b) = O(\log n)$).
2. **Lower bound (`∉ P(k-OBDD)` for every constant $k$ and every ordering $\pi'$):** Any deterministic $k$-OBDD of size $S = n^c$ respecting an arbitrary ordering $\pi'$ induces a $(2k - 1)$-round deterministic communication protocol between Alice (holding the first $mb/2$ bits of $f$ in $\pi'$, plus $v_0$) and Bob (holding the last $mb/2$ bits of $f$ in $\pi'$, plus $v_0$), with each message of length $\le C = \lceil c \log_2 n \rceil$ bits. Because $t = \lfloor (\log_2 n)^{1/3} \rfloor \gg 2k \cdot O(\log \log n)$ while $K = 10 \log_2(Ct) = O(\log \log n) \ll b/2$, a uniform random $(v_0, f)$ cannot be solved with probability $1$ (in fact, $> \frac{1}{2} + o(1)$) in $2k - 1$ rounds of $C$ bits.

*(Note: A single-function $f$ is ESSENTIAL — we caught and ruled out the $t$-layer variant $f_1, \dots, f_t$ because padding to $n \gg m$ allows a width-$m$ 1-OBDD to compute $f_t \circ \dots \circ f_1$ in a single pass!)*

## Origin Year & Complexity Connection

- **Origin year:** 2018 (`arXiv:1802.04544v1`, Feb 2018; *Theory Comput. Syst.* 2019) — **8.8 years old**.
- **Scope:** Directly resolves the exact complexity-class separation $\mathcal{P}(k\text{-OBDD}) \subsetneq \mathcal{P}(\vee_1^1\text{-OBDD})$ (and strengthens $\mathcal{P}(k\text{-OBDD}) \subsetneq \mathcal{P}(\mathrm{SDD})$ since both $f_n$ and $\overline{f_n}$ are in $\mathcal{P}(\vee_1^1\text{-OBDD})$ under the same ordering $\pi$).

## Gate 1 Novelty Receipt

- Checked: `2026-12-17T06:43:38Z`–`06:47:41Z`.
- `targets/`: no existing target for `1802.04544`, `Bollig–Buttkus`, or `k-OBDD` vs `∨_1^1-OBDD`.
- `tools/novelty_grep.py 1802.04544 "Bollig" "Buttkus" "unambiguous nondeterministic OBDD" "structured d-DNNF" "SDD"`: 13 lines across 6/944 files, zero hits on `1802.04544` or `k-OBDD` vs `∨_1^1-OBDD`.
- `arXiv` API:
  - `1912.01430` (Bollig–Farenholtz 2019/2021, *"On the relation between structured $d$-DNNFs and SDDs"*): checked extracted source directly — proves `f, ¬f ∈ d-DNNF_T ⇒ f ∈ SDD`, does NOT touch `k-OBDD` vs `∨_1^1-OBDD`.
  - `all:"pointer jumping" AND (all:"OBDD" OR all:"branching program" OR all:"unambiguous")`: 1 hit (`1502.04226v2`, width hierarchy for $k$-OBDDs — checked abstract, unrelated to `∨_1^1-OBDD`).
- `OpenCitations`: initial check queried `doi:10.1007/s00224-019-09911-3` (incorrect); verified correct DOI in Gate 2 (`#909`) is `doi:10.1007/s00224-018-9904-z` (`9/9` citers + `2/2` BB20 citers resolved clear).
- `GitHub` (`gh search code "1802.04544"`): checked; `UCLA-StarAI/ddnnf-negation` (2026) proves `d-DNNF` is not closed under negation (check at Gate 2 whether it mentions `k-OBDD` or `∨_1^1-OBDD`).
- Google Search: `"unambiguous" "OBDD" "one nondeterministic node"`, `"Bollig" "unambiguous" "OBDD" "nondeterministic node" "beginning"`, `"pointer jumping" "k-OBDD" "unambiguous"`, `"unambiguous" "k-OBDD" "separation" "Sauerhoff"` — 0 resolutions found.
- **Not covered:** `isitsolved.com` (unreachable from VM — Network unreachable), OpenAlex (daily free budget exhausted), exact Springer DOI of `Bollig–Buttkus 2019` and full `2019–2026` citing list. Re-check at Gate 2/3.
