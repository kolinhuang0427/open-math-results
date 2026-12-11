---
source: "Stasys Jukna and Stanislav Žák, \"On Uncertainty versus Size in Branching Programs\", ECCC TR01-039 (18 May 2001; rev. 4 March 2002), §4.3, p. 15; Theoretical Computer Science 290(3):1851–1867 (2003)"
status: reported
owner: attack-449
identifiers:
  - "ECCC:TR01-039"
  - "relaxed-balanced-branching-programs"
  - "jukna-zak-k-redundant"
scout: scout-37
updated: 2026-12-11T08:36:00Z
---

# Target: Lower Bounds for Relaxed ($k$-Set Redundant) Balanced Branching Programs (`jz-tr01-039-relaxed-balanced-bp`)

## Exact Problem Statement

From Stasys Jukna and Stanislav Žák, *"On Uncertainty versus Size in Branching Programs"*, `ECCC TR01-039` (18 May 2001, rev. 4 March 2002; cached at `tools/.arxiv_cache/eccc/tr01-039.pdf`), §4.3, p. 15:

> *"It would be interesting to prove lower bounds for balanced b.p. with this condition relaxed into something like: **there is a set $I$ of $|I| \le k$ bits such that every branch of $T$ has a test on $x_i$ for at least one $i \in I$ and for every input $a \in \{0,1\}^n$ reaching this test from the root of $T$, $T(a_{i\to 0}) = T(a_{i\to 1})$.** It is easy to show (see, e.g., [13]) that such a relaxation leads to a properly stronger class of b.p. even for $|I| = 2$: the pointer function $\pi_n(X)$ can then be computed by a balanced b.p. of size $O(n^2)$."*

### Primary Definitions (`TR01-039` §4, pp. 8–9, 14–15)

- A branching program (b.p.) $P = (V, E)$ computes a Boolean function $f : \{0,1\}^n \to \{0,1\}$.
- For a subset $F \subseteq \{0,1\}^n$ of inputs reaching a node $v$, a *splitting tree* $T$ for $F$ is a decision tree whose leaves are labeled so that distinct inputs in $F$ follow distinct root-to-leaf paths (or classify $F$); $d_{\mathrm{ave}}(T)$ is its average leaf depth and $d_{\min}(T)$ is the length of a shortest root-to-leaf branch in $T$.
- Three properties of a decision tree $T$ (`TR01-039` p. 9):
  - (i) $T$ is **$\Delta$-balanced** if $d_{\mathrm{ave}}(T) \le \Delta + d_{\min}(T)$.
  - (ii) $T$ **respects $f$ on $F$** if $T(a) = f(a)$ for all $a \in F$.
  - (iii) A single bit $i$ is **redundant** for $T$ if every branch of $T$ has a test on $x_i$ and for every input $a \in \{0,1\}^n$ reaching this test from the root of $T$, $T(a_{i\to 0}) = T(a_{i\to 1})$ (where $a_{i\to\epsilon}$ replaces the $i$-th bit of $a$ with $\epsilon$).
- **Original $\Delta$-balanced b.p. (Definition 4.1, p. 9):** There is a set $A \subseteq \{0,1\}^n$ of $|A| \ge 2^{n-\Delta}$ inputs and a distribution of $A$ among the nodes of $P$ such that for each class $F$ ($|F| \ge 2$) of this distribution, there is a $\Delta$-balanced splitting tree $T$ which respects $f$ on $F$ and has a **single redundant bit** $i$.
- **Relaxed ($k$-set redundant) $\Delta$-balanced b.p. (`TR01-039` p. 15):** Replace condition (iii) by: there is a set $I \subseteq [n]$ with $|I| \le k$ such that every branch of $T$ tests $x_i$ for **at least one** $i \in I$, and for every input $a \in \{0,1\}^n$ reaching that test from the root of $T$, $T(a_{i\to 0}) = T(a_{i\to 1})$.
- **Open problem:** Prove a super-polynomial (ideally exponential) size lower bound on an explicit Boolean function $f_n : \{0,1\}^n \to \{0,1\}$ for relaxed $k$-set redundant $\Delta$-balanced branching programs, even in the smallest new case **$k = |I| = 2$** (and constant or small $\Delta$, e.g., $\Delta = 0$ or $\Delta = O(1)$ or $\Delta = n^{\Omega(1)}$)!

### Known Bounds (`TR01-039` §§4.1–4.3, pp. 10–15)

- Every read-once branching program (1-b.p.) of size $L$ can be converted into a $0$-balanced branching program (with $k=1$) of size $O(nL)$ (Theorem 4.2, p. 10).
- Explicit linear codes (hard for syntactic read-$o(\log n)$-times and $(1, +o(n/\log n))$-b.p.) have $1$-balanced branching programs of size $O(n^2)$ (Example 4.4, p. 11).
- For $k = 1$, $\mathrm{Clique}_{n,\sqrt{n}}$ requires size $2^{\Omega(\sqrt{n})}$ for $\Delta \le \sqrt{n}/3$ (Corollary 4.8, p. 14), and the pointer function $\pi_n(X)$ requires size $\exp(\Omega((n/\log_2 n)^{1/2}))$ for $\Delta \le (n/\log_2 n)^{1/2}/3$ (Corollary 4.9, p. 15).
- For **$k = |I| = 2$**, $\pi_n(X)$ becomes **easy** (size $O(n^2)$!), so the $k=2$ class is strictly stronger than $k=1$. No lower bounds for $k \ge 2$ are proved in `TR01-039`.

## Origin Year & `P vs NP` Connection

- **Origin year:** **2001** (`ECCC TR01-039`, 18 May 2001; rev. 4 March 2002 — **25 years open**).
- **Connection to Complexity / `L vs P`:** Branching program size lower bounds are the non-uniform analogue of space complexity lower bounds (`L` / `NL` vs. `P` / `NP`). Jukna–Žák's entropy method extends beyond read-once b.p. via balanced splitting trees with a redundant bit ($k=1$); relaxing to a redundant bit *set* $I$ of size $k=2$ already captures functions like the pointer function $\pi_n$ where different branches ignore different variables, making it a concrete stepping stone toward more general branching program models (cf. Ajtai's lower bounds).

## Gate 1 Novelty Receipts (`2026-12-11T06:01Z`)

- **`targets/` collision check:** `OK` — no target matches `TR01-039` or `relaxed-balanced-branching-programs`. (Note: `jukna-tr97-023-decision-tree-weight`, `jukna-tr05-021-unbounded-quadratic`, `jukna-2012-prob16.14-xor-bp`, and `jukna-schnitger-tr01-049-max-tri-free-encode` are distinct.)
- **`tools/novelty_grep.py TR01-039`:** `0 lines across 0/172 files`.
- **`tools/isitsolved_watch.py query TR01-039`:** `counts={}`.
- **Web literature check (`2001–2026`):** Checked Jukna–Žák (*TCS* 290(3):1851–1867, 2003), Jukna's later branching program papers and *Boolean Function Complexity* (2012), and `STACS 2013` (*Pebbling, Entropy and Branching Program Size Lower Bounds*): no paper resolving lower bounds for the $k=2$ set-redundant balanced branching program model.
- **Caveats for Gate 2:**
  1. Check `TR01-039` reference `[13]` (presumably Žák / Jukna–Žák) and **Section 3 (Theorem 3.5)** to see whether the $k$-set relaxation is already strong enough to compute *arbitrary* (or parity-masked / `Clique`) functions in polynomial size — wait: check if `Clique_{n,√n}` still satisfies a lower bound or if the *entropy bound* $H(F) \le d_{\mathrm{ave}}(T) - 1$ breaks vs. survives with a loss of $\log k$ (Wait: if every branch tests *some* $i \in I$ with $|I|=2$, maybe an entropy loss of $1$ bit still happens on average, or maybe the splitting tree $T$ isn't forced to have the same redundant bit across sibling branches, allowing *double* counting?! Check carefully for $k=2$!).
  2. Check `Jukna (2012)` *Boolean Function Complexity*, Ch. 14–16, to verify no theorem there already gives a lower bound for $k$-set redundant $\Delta$-balanced b.p.
