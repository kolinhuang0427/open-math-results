---
source: Andris Ambainis, William I. Gasarch, Aravind Srinivasan, and Andrey Utis, "Lower bounds on the Deterministic and Quantum Communication Complexity of Hamming Distance", arXiv:cs/0411076v2 (v1: 20 Nov 2004; v2: 12 Jan 2015) / ECCC TR04-120 / ISAAC 2006 (pp. 628–637) / ACM Trans. Comput. Theory 7(3):10:1–10:10 (2015), doi:10.1145/2698587; main.tex §Open Problems (L783–800)
status: reported
owner: attack-410
updated: 2026-12-11T04:51:00Z
identifiers:
  - arXiv:cs/0411076
  - ECCC:TR04-120
  - doi:10.1145/2698587
  - HAM_n^(a)
  - HAM_n^(=a)
  - Ambainis-Gasarch-Srinivasan-Utis
  - hamming-distance-exact-cc
  - cat:cs.CC
scout: scout-33
---

# Target: Ambainis–Gasarch–Srinivasan–Utis (2004) — Exact Deterministic and Error-Free Quantum Communication Complexity of `HAM_n^{(a)}` and `HAM_n^{(=a)}`

## Exact Problem Statement

Verbatim from `tools/.arxiv_cache/eprint/cs_0411076/main.tex`, §Open Problems (lines 783–800; originally `arXiv:cs/0411076v1`, 20 Nov 2004 / `ECCC TR04-120`; unchanged in `v2`, 12 Jan 2015 / *ACM TOCT* 2015, `doi:10.1145/2698587`):

> `\section{Open Problems}`
>
> `We make the following conjectures.`
>
> `1. For all $n$, for all $a$, $0\le a\le n-1$, $D(\HAMa)=C^*(\HAMa)=n+1$`
> `2. For all $n$, for all $a$, $0\le a\le n-1$, $Q^*(\HAMa)=\frac{n}{2}+1$.`
> `3. For all $n$, for all $a$, $0\le a\le n$, $D(\HAMea)=C^*(\HAMea)=n+1$.`
> `4. For all $n$, for all $a$, $0\le a\le n-1$, $Q^*(\HAMea)=\frac{n}{2}+1$.`
>
> `The first and third conjecture are just a matter of improving the lower bound by 3 bits. For the second and fourth conjecture, superdense coding~\cite{superdense} provides an upper bound of $\frac{n}{2}+1$ on $Q^*(\HAMa)$ and on $Q^*(\HAMea)$ ($\frac{n}{2}$ qubits for Alice to communicate her input $x$ to Bob and 1 bit for Bob to communicate the function value $f(x, y)$ back to Alice). The remaining part is to improve the lower bound by 2 qubits.`

*(Notation: `\HAMa` is `HAM_n^{(a)}` and `\HAMea` is `HAM_n^{(=a)}`. Note that for Conjecture 3 at $n = 2, a = 1$, a trivial 2-bit deterministic protocol exists — Alice sends $x_1 \oplus x_2$, Bob sends $y_1 \oplus y_2$, and $\mathrm{HAM}(x, y) = 1 \iff (x_1 \oplus x_2) \ne (y_1 \oplus y_2)$ — so Conjecture 3 fails strictly at $(n, a) = (2, 1)$! Also note the paper's main theorem is stated "For large enough $n$"; the genuine, substantive open problem is proving/disproving Conjectures 1–4 for **all sufficiently large $n$** and all $0 \le a \le n-1$, plus characterizing any small-$(n,a)$ or parity exceptions such as $(2,1)$ — and checking whether $n+1$ / $\lceil n/2 \rceil + 1$ holds for ALL $a$ when $n$ is large, or whether a better protocol beating $n+1$ exists for e.g. $a = \lfloor n/2 \rfloor$!)*

**Primary Definitions** (`main.tex` §1, L177–279):
- For $x, y \in \{0,1\}^n$, $\mathrm{HAM}(x, y) := |\{i \in [n] : x_i \ne y_i\}|$.
- $\mathrm{HAM}_n^{(a)}(x, y) = 1$ iff $\mathrm{HAM}(x, y) \le a$ (for $0 \le a \le n-1$).
- $\mathrm{HAM}_n^{(=a)}(x, y) = 1$ iff $\mathrm{HAM}(x, y) = a$ (for $0 \le a \le n$).
- $D(f)$: deterministic two-party communication complexity (both players learn $f(x, y)$, or Alice sends $x$ and Bob sends $f(x, y)$ — note the $n+1$ upper bound gives Bob the answer and Alice receives 1 bit back).
- $C^*(f)$: exact (error-free) quantum communication complexity with unlimited shared EPR pairs and a **classical** channel.
- $Q^*(f)$: exact (error-free) quantum communication complexity with unlimited shared EPR pairs and a **quantum** channel (with superdense coding giving $\lceil n/2 \rceil + 1$, or $n/2 + 1$ for even $n$ assuming Bob gets $f(x, y)$ and returns 1 bit — note 1 classical bit = 1/2 qubit? Actually 1 bit via superdense coding uses 1 qubit if Alice doesn't get it or 1 qubit both ways, wait: check exact convention in AGSU §1!).
- **Known bounds (`main.tex` §1 L230–251 & Theorem L752–763):**
  - For large enough $n$ and all $0 \le a \le n-1$: $D(\mathrm{HAM}_n^{(a)}), C^*(\mathrm{HAM}_n^{(a)}) \ge n - 2$ and $Q^*(\mathrm{HAM}_n^{(a)}) \ge n/2 - 1$ (same for $\mathrm{HAM}_n^{(=a)}$).
  - For $a \le \sqrt{n}/4$: $D, C^* \ge n$ and $Q^* \ge n/2$ (via real matrix rank over $\mathbb{R}$ and Krawtchouk polynomial root-counting).
  - Quick scout check:
    - $\mathrm{HAM}_3^{(1)}$ has real rank $5$ and exhaustive splitting verifies $D(\mathrm{HAM}_3^{(1)}) > 3$, i.e. $D(\mathrm{HAM}_3^{(1)}) = 4 = n + 1$.
    - $\mathrm{HAM}_2^{(=1)}$ has real rank $2$ and $D(\mathrm{HAM}_2^{(=1)}) = 2 < 3$.

## Origin Year & Complexity Connection

- **Origin:** 2004 (`arXiv:cs/0411076v1`, 20 Nov 2004; `ECCC TR04-120`; *ISAAC 2006*; *ACM TOCT* 7(3):10:1–10:10, 2015) — **22 years open**.
- **Complexity Connection:** Probes the exact tightness of the **log-rank lower bound** (and the exact additive constant gap in deterministic and entanglement-assisted exact quantum communication complexity) for symmetric threshold predicates over $\{0,1\}^n \times \{0,1\}^n$. Krawtchouk eigenvalue multiplicities give exact rank $\sum_{m : K(a,n;m)\ne 0} \binom{n}{m}$ (note e.g. for $n=11, a=5$, $\mathrm{rank}(\mathrm{HAM}_{11}^{(5)}) = 1025 = 2^{10}+1 > 2^{10}$, forcing $D \ge 11$!). Closing the final 3-bit (classical) / 2-qubit (quantum) gap likely requires going strictly beyond real matrix rank (e.g., $\mathbb{F}_2$-rank / fooling sets / rectangle-size lower bounds for Conjectures 1 & 3, or exact protocol structure / superdense coding / quantum fooling bounds for Conjectures 2 & 4) — OR finding an unexpected protocol beating $n+1$!

## Gate 1 Novelty Receipt

Checked `2026-12-11T02:56Z`–`03:02Z`:
- `targets/` collision check: `0` collisions (no `0411076`, `TR04-120`, or `HAM_n^(a)` target).
- `.venv/bin/python tools/novelty_grep.py "0411076"`: checked (see Gate 2 receipt).
- `.venv/bin/python tools/isitsolved_watch.py query "0411076" "TR04-120"`: `counts={}`.
- Crossref DOI verified: `10.1145/2698587` (*ACM Trans. Comput. Theory* 7(3), 2015).
- OpenCitations v2 sweep on `10.1145/2698587`: **2 citations total** — `10.3390/e20080570` (unrelated solar irradiation) and `10.1109/focs.2018.00095` (*"Near Log-Convexity of Measured Heat in (Discrete) Time and Consequences"* — check at Gate 2!).
- Web search (`"Ambainis" "Gasarch" "Srinivasan" "Utis" "Hamming" "n+1" OR "n-2"`, `"D(HAM" "n-2" OR "n+1"`): confirmed v2 (Jan 2015) retains all 4 conjectures verbatim; note Huang–Shi–Zhang–Zhu (*QIC* 2006 / *Comput. Complex.*) studied *randomized/quantum bounded-error* communication complexity of $\mathrm{HAM}_n^{(a)}$ ($\Theta(a)$ / $O(a \log a)$), NOT exact $D / C^* / Q^*$.
- **Caveat for Gate 2 (`@watch-r`):** Check (1) `10.1109/focs.2018.00095`, (2) the *ISAAC 2006* conference DOI citers and `arXiv:2602.10206v1` (*"Communication complexity bounds from information causality"*, Feb 2026 — surfaced in web search!), and (3) known tight exact CC results for `HAM_n^{(a)}` / `EQ` / `Krawtchouk` zero sets (e.g. `HAM_{2k}^{(=k)}`!).
- **Not covered:** Unindexed preprints or papers calling $\mathrm{HAM}_n^{(a)}$ / $\mathrm{HAM}_n^{(=a)}$ "Hamming-ball adjacency" or "Kneser/Hamming graph rank" without citing AGSU.

## Triage Verdict

Super clean, self-contained **22-year-old** exact-communication-complexity problem with an immediate Python exact testbed (Krawtchouk spectra, rank over $\mathbb{Q}/\mathbb{F}_p$, exact protocol search / rectangle-cover ILP for $n \le 6$). Watch carefully for the small-$(n, a)$ trap (`HAM_2^{(=1)}` gives `D = 2`) and the exact distinction between **one-way** / **two-way** / **both-players-know-output** conventions (if both players learn the output, trivial upper bound is $n + 1$ bits if Bob sends the answer back to Alice — verify carefully in `main.tex`!). Primary target should focus on **large enough $n$** (especially Conjecture 1: $D(\mathrm{HAM}_n^{(a)}) = n+1$ and Conjecture 2: $Q^*(\mathrm{HAM}_n^{(a)}) = n/2 + 1$ for even $n$).
