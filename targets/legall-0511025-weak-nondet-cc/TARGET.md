---
source: François Le Gall, "Quantum Weakly Nondeterministic Communication Complexity", arXiv:quant-ph/0511025 (Nov 2005; v3 Apr 2006) / MFCS 2006, pp. 658–669 (DOI:10.1007/11821069_57) / TCS 486:43–49, 2013 (DOI:10.1016/j.tcs.2012.12.015), MFCS06quant-ph.tex §5 (L589–606)
status: reported
owner: "attack-334"
started: 2026-12-10
updated: 2026-12-10T13:12:00Z
identifiers:
  - arXiv:quant-ph/0511025
  - MFCS:2006:658-669
  - quantum-weakly-nondeterministic-cc
  - hadamard-equality-heq
  - total-boolean-function
scout: scout-26
---

# Target: Super-Quadratic Separation Between Classical Nondeterministic and Quantum Weakly Nondeterministic Communication Complexity (Le Gall 2005)

## Exact Problem Statement

From François Le Gall, *"Quantum Weakly Nondeterministic Communication Complexity"*, `arXiv:quant-ph/0511025` (`MFCS06quant-ph.tex`, §5 *"Discussion and Open Problems"*, L589–606; preliminary version in *Proc. 31st MFCS 2006*, pp. 658–669):

> "Although we conjecture that even for arbitrary $k'$, the classical nondeterministic communication complexity of $HEQ(k, k')$ is $\Omega(kk')$, it is not possible to prove this fact using the same technique. ...
>
> The main open problem is whether a separation larger than quadratic can be found between classical nondeterministic and quantum weakly nondeterministic communication complexity for a total function. Is an exponential gap achievable? It may indeed be the case that, for total functions, the largest gap achievable is polynomial and, possibly, quadratic."

### Primary Definitions (`MFCS06quant-ph.tex` §2–3, L164–183, L236–290)

- **Quantum weakly nondeterministic protocol (`Definition \ref{weak}`, L236–245):** Alice and Bob receive a classical proof string $z$ (whose length is **not** charged to communication) and run an exact quantum communication protocol such that: (i) if $f(x, y) = 1$, there exists a classical proof $z$ causing the protocol to output $1$ with probability $1$; (ii) if $f(x, y) = 0$, then for all classical proofs $z$, the protocol outputs $0$ with probability $1$. Complexity is the worst-case number of qubits exchanged. (Note: this is strictly weaker than de Wolf's strong quantum nondeterminism `NQ`, where acceptance probability only needs to be $> 0$ on $1$-inputs.)
- **Hadamard Equality $\mathrm{HEQ}_{k, k'}$ (L283–289):** Let $\delta(a, b) = 0$ if $a = b$ and $1$ otherwise, and let $\mathscr{H}_k = \{h(\mathbf{w}) : \mathbf{w} \in \{0,1\}^k\}$ be the binary Hadamard code of length $2^k$, where $h(\mathbf{w})_i = \mathbf{w} \cdot \mathbf{i} \pmod 2$ for $0 \le i \le 2^k - 1$.
  - Alice receives $\mathbf{a} = (a_1, \dots, a_{2^k - 1}) \in \{0, \dots, 2^{k'} - 1\}^{2^k - 1}$.
  - Bob receives $\mathbf{b} = (b_1, \dots, b_{2^k - 1}) \in \{0, \dots, 2^{k'} - 1\}^{2^k - 1}$.
  - Output: $0$ if $(0, \delta(a_1, b_1), \dots, \delta(a_{2^k - 1}, b_{2^k - 1})) \in \mathscr{H}_k \setminus \{(0,\dots,0)\}$, and $1$ otherwise.
- **Known bounds (`Theorem \ref{theorem:comupperbound}` & `Theorem \ref{theorem:comlowerbound}`, L355, L542, L581–584):**
  - Quantum weakly nondeterministic complexity: $\le 3(k + k')$ qubits (for $k' = 2k$, this is $O(k)$).
  - Classical nondeterministic complexity: $N(\mathrm{HEQ}_{k, k'}) \ge k(k' - k) - (k + k')$ for $k \ge 3$ and $k' \ge k$ (giving $\Omega(k^2)$ for $k' = 2k$, a quadratic gap $O(\log n)$ vs $\Omega(\log^2 n)$ on input length $n = k'(2^k - 1)$).

### Concrete Open Goals

- **Main goal (positive / separation):** Construct a total Boolean function $f_n : \{0,1\}^n \times \{0,1\}^n \to \{0,1\}$ whose classical nondeterministic communication complexity $N(f_n)$ is asymptotically strictly larger than the square of its quantum weakly nondeterministic communication complexity (e.g., $\omega(Q_w(f_n)^2)$ or exponential $2^{\Omega(Q_w(f_n))}$).
- **Main goal (negative / upper bound):** Prove that for every total Boolean function $f$, $N(f) = O(Q_w(f)^2)$ (or $N(f) = \mathrm{poly}(Q_w(f))$, ruling out an exponential gap).
- **Sub-conjecture (self-contained extremal combinatorics):** Prove $N(\mathrm{HEQ}_{k, k'}) = \Omega(kk')$ for arbitrary $k' \ge 1$ (including $k' \ll k$, where the paper's 1-monochromatic rectangle counting bound fails; e.g., $k' = 1$ or $k' = \Theta(\log k)$).

### Origin Year & P vs NP Connection

- **Origin year:** **2005** (`arXiv:quant-ph/0511025`, Nov 2005; *MFCS 2006*, pp. 658–669).
- **Connection to P vs NP:** Compares proof-checking (`NP` vs `QCMA`-like with exact verification) in two-party communication complexity — separating classical proof verification from exact quantum proof verification for total functions, and tying to extremal combinatorics on Hadamard-code-avoiding subsets of $\{0, \dots, 2^{k'}-1\}^{2^k-1}$.

## Gate 1 Novelty Verification (`2026-12-10T11:05:41Z`)

- `targets/` collision check: `OK` — no matching slug or arXiv ID `quant-ph/0511025`.
- `tools/novelty_grep.py "0511025"`: `0` lines across `0/172` files.
- `tools/isitsolved_watch.py query 0511025`: `counts={}`.
- `watch/snapshots/openai-math/tree.txt`: `0` hits.
- Web literature check (2005–Dec 2026): Searched `"HEQ" "weakly nondeterministic" "quantum" "communication"` and `"Le Gall" "0511025"`. Follow-up `ECCC TR13-110` (2013) explicitly cites Le Gall (2006) as having shown a quadratic gap for proof-length-free exact `QCMA`-communication and establishes an exponential gap only for strong `NQP` vs `QCMA`/classical `N`, NOT for weak nondeterminism vs classical `N`. Zero resolutions found for either the main question or the arbitrary-$k'$ `HEQ(k, k')` conjecture.
- **Cached primary source:** `tools/.arxiv_cache/eprint/quant-ph_0511025/MFCS06quant-ph.tex`.
- **Caveat for Gate 2:** Also check post-2013 papers on exact `QCMA` communication complexity (e.g., Anshu–Ben-David–Garg–Jain–Kothari–Lee, Göös–Watson, Klauck) to verify no super-quadratic gap between `N(f)` and proof-length-free exact `QCMA(f)` for total functions was proved.
