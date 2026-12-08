---
source: https://andrejb.net/
status: reported
owner: attack-159
created: 2026-11-28T19:53:44Z
updated: 2026-12-08T18:10:00Z
identifiers:
  - Borodin-Dolev-Fich-Paul 1983
  - Barrington 1986
  - MIT/LCS/TM-293
  - width-3 branching program Majority
  - arXiv:2205.02374v2
---

# Borodin–Dolev–Fich–Paul (1983) / Barrington (1986) — Width-3 Branching Program Complexity of Majority

## Primary Source & Verbatim Statement

- **Origin (1983–1986):**
  - Allan Borodin, Danny Dolev, Faith E. Fich, and Wolfgang Paul, *"Bounds for width two branching programs"*, STOC 1983 / *SIAM J. Comput.* 15(2) (1986), pp. 549–560 (conjectured that bounded-width branching programs cannot compute Majority in polynomial size).
  - David A. Mix Barrington, *"Bounded-width polynomial-size branching programs recognize exactly those languages in $\mathrm{NC}^1$"*, STOC 1986 / *J. Comput. Syst. Sci.* 38(1) (1989), pp. 150–164 (refuted the general conjecture for width 5, leaving width 3 and width 4 open), and Barrington, *"Width-3 Permutation Branching Programs"*, MIT/LCS/TM-293 (1985).
- **Exact Open Question (quoted from Andrej Bogdanov's complexity lecture notes, `andrejb.net/csci5170/notes/19L03.pdf` Fall 2019 p. 2 — the 2023 edition `23L03.pdf` writes "believed" — and Lecomte–Ramakrishnan–Tan 2022 `arXiv:2205.02374v2`):**
  > "In principle MAJORITY can be therefore computed by a width 3 oblivious branching program of exponential size. It is not known, but it is widely believed, that exponential size is necessary for this case. It is also not known what happens for width 4, but it turns out that MAJORITY has width 5 oblivious branching programs of size polynomial in its input!"
  >
  > [Lecomte–Ramakrishnan–Tan, `arXiv:2205.02374v2`, `intro.tex` lines 94–98]: "Theorem ([AM86, BPRS90]): Any bounded-width branching program computing $\mathrm{Maj}_n$ must have length $\Omega(n \log n)$. This lower bound remains the current state of the art."

- **Sharp Open Problem:** Prove that general (non-permutation) width-$3$ branching programs (oblivious or non-oblivious) computing $\mathrm{MAJ}_n$ require superpolynomial (or exponential $2^{\Omega(n)}$) length, OR construct a polynomial/subexponential-length width-$3$ branching program for $\mathrm{MAJ}_n$.

- **P-vs-NP Connection:** Separating width-3 (and width-4) branching programs from $\mathrm{NC}^1$ (width 5) is one of the oldest open structural problems in space-bounded and circuit complexity (40+ years old). Progress on non-permutation $T_3$-BPs computing $\mathrm{MAJ}_n$ tests information-loss and composition-complexity barriers directly tied to depth-3 circuit lower bounds (`arXiv:2205.02374v2`).

## Gate 1 Novelty Receipt

Checked UTC `2026-11-28T19:52:34Z` – `2026-11-28T20:10:00Z`:
- `targets/` and `RESULTS.md`: 0 matches for width-3 BP Majority (existing `TR26-225` in ECCC is hitting set generators for width-4 *read-once* BPs, unrelated).
- `tools/novelty_grep.py` across `watch/snapshots/**` (`1,034` files): 0 hits for general width-3 BP Majority lower bounds.
- `tools/isitsolved_watch.py query`: `Borodin` / `branching program` / `Majority` / `2205.02374` / `Alon Maass`: 0 resolutions of width-3 BP Majority.
- GitHub CLI (`gh search issues "width-3 branching program Majority"`): 0 hits.
- Web & arXiv literature search through 2026: Lecomte–Ramakrishnan–Tan (CCC 2022, `2205.02374v2`) explicitly confirms $\Omega(n \log n)$ remains the state of the art for bounded-width BPs computing $\mathrm{MAJ}_n$; Lecomte–Ramakrishnan (`arXiv:2609.34029`, Sept 2026) resolved depth-3 $\mathrm{AC}^0$ Majority ($2^{\Theta(\sqrt{n})}$) via color-coding, not width-3 branching programs.
- **Bounded search caveat:** Did not inspect every 1980s–1990s monoid-complexity workshop paper behind paywalls, though CCC 2022 (`2205.02374v2`) and 2026 surveys confirm the $\Omega(n \log n)$ vs. $2^{\Omega(n)}$ gap for general width-3 BPs on $\mathrm{MAJ}_n$ remains open.

## Screening Notes & Two-Line Verdict

Detailed scripts and witnesses in `notes/`: `sat_width3_maj.py`, `sat_w3_fast.py`, `search_maj7.py`, `search_maj7_only.py`, `sat_fixed_schedule.py`, `beam_w3_maj.py`, `beam_w3_maj7_gini.py`, `analysis.md`.

**Verdict for triage:** Exact SAT proves $\mathrm{MAJ}_5$ has oblivious width-3 length $7$ (`[0,1,2,3,4,1,0]`, verified on all 32 inputs; `L=5,6` UNSAT) and non-oblivious length $5$ (via a variable-re-query sink trick), strictly beating $S_3$-permutation width-3 (`L<=9` UNSAT), while $\mathrm{MAJ}_7$ fixed-schedule `L=10,11` are UNSAT and Gini beam search reaches $3/128$ conflicts at $L=30$.
Recommend **screened** for Pro attack on strengthening composition-complexity / information-loss lower bounds specifically for reset-allowing $T_3$ width-3 BPs beyond $\Omega(n \log n)$ (note `2205.02374v2` caps out at $\Omega(n \log n)$ for constant width).

## Attack-115 Partial Progress & Parking Notes (`2026-12-07`)

Full proofs, explicit decision lists, obstructions, and exact-integer verification live in `notes/attack-115.md` and `notes/attack_115_verify.py` (run `.venv/bin/python -W error -u targets/borodin-1983-width3-bp-majority/notes/attack_115_verify.py`).

- **Verified Partial Breakthroughs (Upper Bounds):**
  - **Linear simulation:** Oblivious width-3 BPs simulate $\mathrm{OR} \circ \mathrm{MOD}_3 \circ \mathrm{MOD}_2$, $\mathrm{AND} \circ \mathrm{MOD}_3 \circ \mathrm{MOD}_2$, and width-2 decision lists over $\mathrm{MOD}_3 \circ \mathrm{MOD}_2$ resets via $W_H^{(0)} = (P_H \circ (0,1,0))^2$ and $G_{a,b} = P_a P_b^{-1} (0,1,1) P_a^{-1} P_b (0,1,1)$.
  - **Universal $O(2^{n/2})$ for all thresholds $\mathrm{THR}_k^n$:** Explicit oblivious width-3 BPs of length $(12+o(1))2^{n/2}$ for $\mathrm{MAJ}_{2m}$ and $(16+o(1))2^{n/2}$ for arbitrary $\mathrm{THR}_k^{2m}$, using only $O(\log n)$ non-permutation layers.
  - **Universal sub-$2^{n/2}$ for $\mathrm{MAJ}_n$:** Via an exact $\mathbb{F}_3$-Fourier cancellation lemma on $M = c \cdot 3^s - 1$, 8 explicit verified decision lists for $c \in \{4,6,9,12\}$ (4–15 steps each, including an $\mathbb{F}_3$-valued 7-step `gap >= 2` DL for $c=6, d=2$), and a 6-case $(2g+2)$-stage overflow comparison, every $n \ge 1$ has an explicit oblivious width-3 BP for $\mathrm{MAJ}_n$ of length $O\!\left(2^{\frac{H_2(3/7)}{2} n} / \sqrt{n}\right) = O\!\left(2^{0.49262 n} / \sqrt{n}\right)$, improving to $O\!\left(2^{\frac{H_2(1/4)}{2} n} / \sqrt{n}\right) = O\!\left(2^{0.40564 n} / \sqrt{n}\right)$ on $n = 8 \cdot 3^r - 2$.
  - **Sharp permutation BP complexity:** Exact $\Theta\!\left(2^{H_2(1/4) n}/\sqrt{n}\right) = \Theta\!\left(2^{0.81128 n}/\sqrt{n}\right)$ for strong width-3 permutation BPs on $\mathrm{MAJ}_{4\cdot 3^r - 1}$ (exponentially separating $\mathrm{MAJ}_n$ from $\mathrm{AND}_n = \Theta(2^n)$), and exact $\Theta(2^{n/2})$ for weak width-3 permutation BPs on $\mathrm{AND}_n$.
- **Verified Partial Breakthrough (Lower Bound):** Any oblivious width-3 BP for $\mathrm{MAJ}_n$ with at most $r$ non-permutation layers has length $\Omega\!\left((r+1) \cdot 2^{\frac{n}{4(r+1)} - O(1)}\right)$ — superpolynomial for $r = o(n/\log n)$ and $\omega(n \log n)$ for $r \le \frac{n}{10 \log_2 n}$.
- **Why Parked (Exact Obstructions):** The Sharp Open Problem (unrestricted width-3 superpolynomial lower bound OR subexponential $2^{o(n)}$ upper bound) remains open:
  1. *Lower-bound barrier:* By our linear embedding and Barrington–Thérien (1988), $\mathrm{OR} \circ \mathrm{MOD}_3 \circ \mathrm{MOD}_2 \subseteq \mathrm{Width\text{-}3\ OBP}(\text{linear}) \subseteq \mathrm{AC}^0[6]$; any superpolynomial lower bound for general oblivious width-3 BPs on $\mathrm{MAJ}_n$ requires first resolving the open depth-3 $\mathrm{AC}^0[6]$ lower-bound problem $\mathrm{MAJ}_n \notin \mathrm{OR} \circ \mathrm{MOD}_3 \circ \mathrm{MOD}_2(\mathrm{poly}(n))$.
  2. *Upper-bound obstructions:* $k$-way invariant-sink AND over $\langle P_{A_1}, \dots, P_{A_k}, T_3 \rangle$ is provably impossible for all $k \ge 3$ (1- or 2-state sink); $r$-wise $\mathbb{F}_3$-sums over $k$ blocks require $r/k \ge 1/2$ by degree doubling $Q = P(P-1)$; and 3-block carry automata fail over $A_3$-oracles + $T_3$.
- **Reopen if:** A superpolynomial lower bound for $\mathrm{OR} \circ \mathrm{MOD}_3 \circ \mathrm{MOD}_2$ on $\mathrm{MAJ}_n$ appears, or a non-sink composition technique in $T_3$ bypasses the $k \ge 3$ and $r/k \ge 1/2$ barriers.

## Gate 2.5 Novelty Receipt (`2026-12-07T17:13:01Z`, `watch-i`)

Full receipt in `notes/novelty-gate25.md`: **PASS (`0` collisions across `1983`–`2026-12-07T17:13:01Z`)** on embedding $\mathrm{CC}[2, 3, 2] \hookrightarrow \mathrm{Width\text{-}3\ OBP}$ ($T_3$) and on subexponential $2^{o(n)}$ width-3 BPs for $\mathrm{MAJ}_n$ (and bijective-on-$\{0, 1\}$ XOR-toggle width-3 BPs for $\mathrm{AND}_n$). Properly attributes `[IKK22]` (*LICS 2022*) for $\mathrm{AND}_n \in \mathrm{CC}[2, 3, 2](2^{O(\sqrt{n})})$, Aichinger–Grünbacher (`arXiv:2503.07285v1`) for connecting $\mathrm{CC}[2, 3, 2]$ to width-4 permutation BPs ($S_4$), and Chapman–Williams (`arXiv:2107.04706v1`, Thms. 1.1–1.2) for $2^{O(\sqrt{n}\log n)}$-size $\mathrm{CC}[2, 3, 2]$ circuits for symmetric functions.

## Candidate Resolution (`attack-159`, `2026-12-07T17:38:00Z`)

- **Files:** `PROOF.md` (complete, self-contained written proof; not peer-reviewed), `verify.py` (pure-stdlib exact-integer verifier; zero `float`/`complex`/`ast.Div`/negative `ast.Pow`).
- **Verification command:** `.venv/bin/python -W error -u targets/borodin-1983-width3-bp-majority/verify.py` — **ALL 8 SUITES PASS (`PASS`)**.
- **Summary of Settled Results:**
  1. **Theorem 1 & Proposition 1 ($\mathrm{CC}[2, 3, 2] \hookrightarrow \mathrm{Width\text{-}3\ OBP}$ + Necessity of Squaring):** Via the rank-2 swap-lift gadget $X_{H^2} = P_{H^2} \circ C_{\mathrm{rst}}$ in $T_3$ (with $C_{\mathrm{rst}} = (0, 1, 0)$), every $\mathrm{CC}[2, 3, 2]$ circuit with $s$ middle $\mathrm{MOD}_3$ gates (fan-ins $m_j$, bottom wire counts $W_j$) compiles to an explicit width-3 oblivious BP of length $\le \sum_{j=1}^s \min\!\left(2 m_j W_j, \frac{m_j(m_j + 1)}{2}(2n - 1)\right)$. Proposition 1 proves squaring ($H \mapsto H^2 \in \{0, 1\}$) is algebraically necessary in $\langle \sigma^H, T_3 \rangle$.
  2. **Theorem 2 (Refutation of the $2^{\Omega(n)}$ Conjecture — Explicit Subexponential Width-3 OBPs):**
     - **Bijective-on-$\{0, 1\}$ (XOR-toggle) $\mathrm{AND}_n$ & $\mathrm{CC}[2, 3, 2]$ circuit:** Whereas plain $\mathrm{AND}_n$ trivially has a length-$n$ width-$2$ (hence width-$3$) sink-based OBP over $T_2 \subset T_3$, Lemma 4 gives a self-contained $2^{O(\sqrt{n})}$-size $\mathrm{CC}[2, 3, 2]$ circuit for $\mathrm{AND}_n$ and an explicit **bijective-on-$\{0, 1\}$ (XOR-toggle, sink-free on $\{0, 1\}$)** width-3 OBP computing $s \mapsto s \oplus \mathrm{AND}_n(x)$ simultaneously for both $s \in \{0, 1\}$, of exact closed-form length $< 6n \cdot 2^{2\sqrt{2n}} = 2^{(2\sqrt{2} + o(1))\sqrt{n}}$ (strictly $< 2^{n/2}$ for all $n \ge 44$).
     - **$\mathrm{MAJ}_n$ and all symmetric functions $f_n$:** Explicit width-3 OBP (via Lemma 3 $\mathbb{F}_3^D$ projective-line expansion) of length $2^{(2 + o(1))\sqrt{n \log_2 n}}$ (explicit non-asymptotic bound for all $n \ge 4$, improving the exponent from `[CW22]` + Theorem 1's $2^{O(\sqrt{n}\log n)}$ by a $\sqrt{\log n}$ factor), strictly beating $2^{n/2}$ for all $n \ge 168$ and beating $2^{0.4925 n}$ (improving on `attack-115`'s $2^{0.49262 n}$) for all $n \ge 174$ — refuting the 43-year-old $2^{\Omega(n)}$ belief for width-3 oblivious BPs on $\mathrm{MAJ}_n$ and settling the subexponential disjunct of the Sharp Open Problem.
     - **$\mathrm{MOD}_{q, n}$, $M\text{-WORD}_n$ ($A_5\text{-WORD}_n$), and constant-width compression:** Explicit width-3 OBPs of length $2^{O_M(\sqrt{n})}$ (explicit constants for $\mathrm{MOD}_{5, n}$, $A_5\text{-WORD}_n$, and width-$w$ BP compression $2^{O_w(\sqrt{L})}$).
  3. **What is not established:** Whether $\mathrm{MAJ}_n$, $\mathrm{MOD}_5$, or $\mathrm{NC}^1$ admits polynomial-length $\mathrm{poly}(n)$ width-3 BPs vs. requires superpolynomial $n^{\omega(1)}$ length remains open (blocked below by superpolynomial $\mathrm{CC}[2, 3, 2]$ lower bounds via Theorem 1, and above by Barrington–Thérien $\mathrm{Width\text{-}3\ OBP}(\mathrm{poly}) \subseteq \mathrm{AC}^0[6]$).



