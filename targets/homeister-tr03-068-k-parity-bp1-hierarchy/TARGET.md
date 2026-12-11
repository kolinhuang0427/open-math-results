# Target: Homeister (2003) — Separations in the Hierarchy of Sums of Graph-Driven Read-Once Parity Branching Programs

- **Status**: reported
- **Owner**: attack-376
- **Started (UTC)**: 2026-12-10T15:05:03Z
- **Updated (UTC)**: 2026-12-11T01:44:00Z
- **Source**: Matthias Homeister, *"Lower Bounds for the Sum of Graph–driven Read–Once Parity Branching Programs"*, ECCC TR03-068 (2003), §1 (pp. 1–6) and Fig. 3 (p. 14); journal version *"Lower bounds for restricted read-once parity branching programs"*, *Theoretical Computer Science* 359(1–3):1–14 (Aug 2006), `doi:10.1016/j.tcs.2006.01.052`. Related MFCS 2003 paper (Ref. [9] of TR03-068): Henrik Brosenne, Matthias Homeister, and Stephan Waack, *"Lower Bounds for General Graph–Driven Read–Once Parity Branching Programs"*, *MFCS 2003*, LNCS, pp. 290–299, `doi:10.1007/978-3-540-45138-9_23`.
- **Identifiers**: ECCC TR03-068, doi:10.1007/978-3-540-45138-9_23, doi:10.1016/j.tcs.2006.01.052, Homeister, parity branching programs, graph-driven, read-once, k-⊕BP1, `cat:cs.CC`.

## Exact Problem Statement

In `tools/.arxiv_cache/eccc/tr03-068.pdf`, Figure 3 (p. 14, *"The landscape of the mentioned function classes"*), Homeister records the following explicit open inclusions (marked `?`, vs proved strict inclusions marked with a slash):

1. $\mathcal{P}(1^*\text{-}\oplus\mathrm{BP1}) \subseteq^{?} \mathcal{P}(1\text{-}\oplus\mathrm{BP1})$ — i.e., is every polynomial-size graph-driven read-once parity branching program ($\mathrm{graph}\text{-}\oplus\mathrm{BP1}$) simulated by one guided by a *polynomial-size* graph ordering (equivalently, a well-structured graph-driven $\oplus\mathrm{BP1}$)?
2. $\mathcal{P}(2^*\text{-}\oplus\mathrm{BP1}) \subseteq^{?} \mathcal{P}(2\text{-}\oplus\mathrm{BP1})$ — and analogously for sums of $k$ graph-driven $\oplus\mathrm{BP1}$s vs $k\text{-}\oplus\mathrm{BP1}$s.
3. $\mathcal{P}(2^*\text{-}\oplus\mathrm{BP1}) \subseteq^{?} \mathcal{P}(3^*\text{-}\oplus\mathrm{BP1}) \subseteq^{?} \cdots \subseteq^{?} \mathcal{P}(k^*\text{-}\oplus\mathrm{BP1}) \subseteq^{?} \mathcal{P}(\oplus\mathrm{BP1})$ — i.e., does adding one more polynomial-size graph-ordered summand strictly increase computational power at $k \ge 2$?
4. $\mathcal{P}(2\text{-}\oplus\mathrm{BP1}) \subseteq^{?} \mathcal{P}(\oplus\mathrm{BP}) = \oplus\mathrm{L/poly}$ and $\mathcal{P}(\oplus\mathrm{BP1}) \subseteq^{?} \mathcal{P}(\oplus\mathrm{BP}) = \oplus\mathrm{L/poly}$.

*(Primary focused sub-target: **Question 1**, separating $\mathcal{P}(1^*\text{-}\oplus\mathrm{BP1}) = \mathcal{P}(\mathrm{wsGraph}\text{-}\oplus\mathrm{BP1})$ from $\mathcal{P}(1\text{-}\oplus\mathrm{BP1}) = \mathcal{P}(\mathrm{graph}\text{-}\oplus\mathrm{BP1})$, or **Question 3** at $k=2$: separating $\mathcal{P}(2^*\text{-}\oplus\mathrm{BP1})$ from $\mathcal{P}(3^*\text{-}\oplus\mathrm{BP1})$.)*

**Definitions** (`tr03-068.pdf`, §1, pp. 1–6):
- A *parity branching program* ($\oplus\mathrm{BP}$) is a DAG with a source (unlabeled outgoing edges), a target, and branching nodes labeled by variables $x_i$ with outgoing 0- and 1-edges; it computes $f(a) = 1$ iff the number of accepting paths activated by $a$ is odd. It is *read-once* ($\oplus\mathrm{BP1}$) if every path queries each variable at most once.
- A *$k\text{-}\oplus\mathrm{BP1}$* (Definition 3) is a $\oplus\mathrm{BP1}$ such that for every input $a$, there exist at most $k$ variable orderings $\sigma_1(a), \dots, \sigma_k(a)$ such that every computation path activated by $a$ queries variables according to some $\sigma_i(a)$. By Proposition 2, $\mathcal{P}(\mathrm{graph}\text{-}\oplus\mathrm{BP1}) = \mathcal{P}(1\text{-}\oplus\mathrm{BP1})$.
- A *graph ordering* $G$ (Definition 1) is a deterministic BP1 testing every variable exactly once on every path. A *$k^*\text{-}\oplus\mathrm{BP1}$* (Definition 4 & Proposition 4) is a sum (disjoint union sharing source) of $k$ graph-driven $\oplus\mathrm{BP1}$s $B_1, \dots, B_k$ guided by graph orderings $G_1, \dots, G_k$ of total size $|G_1| + \dots + |G_k| = n^{O(1)}$. By Proposition 4, $\mathcal{P}(1^*\text{-}\oplus\mathrm{BP1}) = \mathcal{P}(\mathrm{wsGraph}\text{-}\oplus\mathrm{BP1})$.
- Already proved strict in TR03-068: $\mathcal{P}(\mathrm{OBDD}) \subsetneq \mathcal{P}(\oplus\mathrm{OBDD}) \subsetneq \mathcal{P}(1^*\text{-}\oplus\mathrm{BP1})$, $\mathcal{P}(\mathrm{BP1}) \subsetneq \mathcal{P}(1^*\text{-}\oplus\mathrm{BP1})$, $\mathcal{P}(1\text{-}\oplus\mathrm{BP1}) \subsetneq \mathcal{P}(2\text{-}\oplus\mathrm{BP1})$ (Corollary 1), $\mathcal{P}(1^*\text{-}\oplus\mathrm{BP1}) \subsetneq \mathcal{P}(2^*\text{-}\oplus\mathrm{BP1})$ (Proposition 5), and $\mathcal{P}((\oplus, k)\text{-BP1}) \subsetneq \mathcal{P}(k^*\text{-}\oplus\mathrm{BP1})$.

## Origin Year & Complexity Connection

- **Origin**: 2003 (ECCC TR03-068; MFCS 2003; TCS 2006).
- **Complexity Connection**: $\mathcal{P}(\oplus\mathrm{BP}) = \oplus\mathrm{L/poly}$, and even proving superpolynomial lower bounds for unrestricted $\oplus\mathrm{BP1}$ remains a major open problem (best lower bound is $\tilde{\Omega}(n^2)$ by Ben Lee Volk, `ECCC TR26-115` / `arXiv:2607.05944`, July 2026). Separations among $k^*\text{-}\oplus\mathrm{BP1}$ and $k\text{-}\oplus\mathrm{BP1}$ test whether bounding the graph-ordering size or the number of per-input orderings strictly weakens parity read-once branching programs, without requiring a lower bound against unrestricted $\oplus\mathrm{BP1}$.

## Gate 1 Novelty Receipt

Checked `2026-12-10T14:47Z`–`15:04Z`:
- `targets/` collision grep for `TR03-068`, `homeister`: 0 matches.
- `.venv/bin/python tools/novelty_grep.py "TR03-068" "Homeister" "parity branching" "k-⊕BP1"`: only hit is `TR26-115` (Ben Lee Volk, July 2026), which proves $\tilde{\Omega}(n^2)$ for general $\oplus\mathrm{BP1}$ via multilinear ABPs and does not address the $k^*$/$k$ hierarchy.
- `.venv/bin/python tools/isitsolved_watch.py query "TR03-068" "Homeister"`: 0 hits.
- Crossref + OpenCitations: `doi:10.1007/978-3-540-45138-9_23` (MFCS 2003): 0 citations; `doi:10.1016/j.tcs.2006.01.052` (TCS 2006): 0 citations.
- Web checks (2003–2026), including Bollig–Woelfel (MFCS 2002) and Bollig (RAIRO-ITA 2003): Bollig–Woelfel separated `wsGraph-⊕BP1` ($= 1^*\text{-}\oplus\mathrm{BP1}$) from *unrestricted* $\oplus\mathrm{BP1}$, not from $1\text{-}\oplus\mathrm{BP1}$ (arbitrary-size graph ordering); Bollig (2003) separated `OR-BP1` from `OR-G_0-BP1` (disjunctive, not parity). No separation of $\mathcal{P}(1^*\text{-}\oplus\mathrm{BP1})$ vs $\mathcal{P}(1\text{-}\oplus\mathrm{BP1})$ or $\mathcal{P}(k^*\text{-}\oplus\mathrm{BP1})$ vs $\mathcal{P}((k+1)^*\text{-}\oplus\mathrm{BP1})$ ($k \ge 2$) found. Still OPEN.

## Triage Verdict

Ultra-clean, under-explored structural branching-program hierarchy with concrete, approachable sub-questions (`1*-⊕BP1` vs `1-⊕BP1`, and `2*-⊕BP1` vs `3*-⊕BP1`!). Unlike unrestricted $\oplus\mathrm{BP1}$ lower bounds (which stall near $\tilde{\Omega}(n^2)$ in 2026), separating $k^*\text{-}\oplus\mathrm{BP1}$ from $(k+1)^*\text{-}\oplus\mathrm{BP1}$ builds directly on Homeister's direct-sum span lower bound (Lemma 1/2 in TR03-068) and Savický–Sieling's $(\oplus, k)$-BP1 hierarchy (2001). Note: do not re-prove `wsGraph-⊕BP1` $\subsetneq$ `⊕BP1` (Bollig–Woelfel 2002) or `1*-⊕BP1` $\subsetneq$ `2*-⊕BP1` (Homeister 2003 Prop. 5).

## Candidate Resolution (`PROOF.md`, `verify.py`)

- **Gate 3 Novelty Clearance:** PASS (`notes/novelty-gate3.md`, `watch-r`, `2026-12-11T01:05Z`).
- **Resolved Questions (TR03-068 Fig. 3, p. 14):**
  - **Theorem 1:** $\mathcal{P}(1\text{-}\oplus\mathrm{BP1}) \not\subseteq \mathcal{P}(k^*\text{-}\oplus\mathrm{BP1})$ for every constant $k \ge 1$ via explicit $H_{k,n}$ ($c=\lceil\log_2(4k)\rceil$ weighted-sum blocks selecting one of $2^c$ affine-plane line-parity slopes on $\mathbb{F}_p^2$). Unambiguous $1\text{-}\oplus\mathrm{BP1}$ size $O_k(n^{(c+2)/2})$; every $k^*\text{-}\oplus\mathrm{BP1}$ requires size $2^{\Omega_k(n^{1/2^{k+1}})}$. Resolves Questions 1 & 2 ($\mathcal{P}(1^*\text{-}\oplus\mathrm{BP1}) \subsetneq \mathcal{P}(1\text{-}\oplus\mathrm{BP1})$ and $\mathcal{P}(k^*\text{-}\oplus\mathrm{BP1}) \subsetneq \mathcal{P}(k\text{-}\oplus\mathrm{BP1})$ $\forall k \ge 1$) and proves incomparability of $\mathcal{P}(1\text{-}\oplus\mathrm{BP1})$ and $\mathcal{P}(k^*\text{-}\oplus\mathrm{BP1})$ for $k \ge 2$.
  - **Theorem 2:** $\mathcal{P}(k^*\text{-}\oplus\mathrm{BP1}) \subsetneq \mathcal{P}((k+1)^*\text{-}\oplus\mathrm{BP1}) \subseteq \mathcal{P}(\oplus\mathrm{BP1})$ for every constant $k \ge 1$ (and growing $k(n) \le \lfloor \frac{1}{2}\log_2\log_2 n \rfloor$) via explicit $F_{k+1,n} = \bigoplus_{s=0}^k g_s$ on $\mathbb{F}_q^2$. $(\oplus, k+1)\text{-}\mathrm{OBDD}$ size $(k+1)(2q^2-q)+2$; every $k^*\text{-}\oplus\mathrm{BP1}$ requires size $2^{\Omega_k(n^{1/2^{k+1}})}$ (constant $k$) and $2^{2^{\Omega(\sqrt{\log n})}}$ ($k \le \lfloor \frac{1}{2}\log_2\log_2 n \rfloor$). Resolves Question 3 and $\mathcal{P}(k^*\text{-}\oplus\mathrm{BP1}) \subsetneq \mathcal{P}(\oplus\mathrm{BP1})$.
- **Verification:** `.venv/bin/python -B -W error -u verify.py` → `PASS` (8/8 suites `[OK]`, `AST_PURITY_OK`).
