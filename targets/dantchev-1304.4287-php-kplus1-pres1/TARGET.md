---
source: "Stefan Dantchev and Barnaby Martin, 'Relativisation makes contradictions harder for Resolution', arXiv:1304.4287v2 / Ann. Pure Appl. Logic 165(3):837-857 (2014), Section 6 (Final remarks), APALfinal.tex lines 1063-1072"
status: reported
owner: attack-8
updated: 2026-12-05T11:02:00Z
identifiers:
  - "arXiv:1304.4287v2"
  - "PHP_{k+1,n,k}"
  - "p-Res(1) vs p-Res(2)"
---

# Parameterized 3-Layer Pigeonhole Principle $\mathrm{PHP}_{k+1,n,k}$ in $\mathrm{p\text{-}Res}(1)$ (`dantchev-1304.4287-php-kplus1-pres1`)

## Verbatim Problem Statement

From Stefan Dantchev and Barnaby Martin, *"Relativisation makes contradictions harder for Resolution"*, `arXiv:1304.4287v2` / *Ann. Pure Appl. Logic* 165(3):837–857 (2014) (`APALfinal.tex`), §6 (`Final remarks`, lines 1063–1072):

> "It is a variant of the Pigeonhole principle which could give us another very natural separation of $\mathrm{p\mbox{-}Res}(1)$ from $\mathrm{p\mbox{-}Res}(2)$. Define the contradiction $\mathrm{PHP}_{k+1,n,k}$, on variables $P_{i,j}$ ($i \in [k+1]$ and $j \in [n]$) and $Q_{j,l}$ ($j \in [n]$ and $l \in [k]$), and with clauses:
> $$\begin{array}{ll}
> \neg P_{i,j} \vee \neg P_{l,j} & i \neq l \in [k+1];\; j \in [n] \\
> \neg Q_{i,j} \vee \neg Q_{l,j} & i \neq l \in [n];\; j \in [k] \\
> \bigvee_{j \in [n]} P_{i,j} & i \in [k+1] \quad \text{(printed literally as } i \in [k]\text{ in line 1068)} \\
> \neg P_{i,j} \vee \bigvee_{l \in [k]} Q_{j,l} & i \in [k+1],\; j \in [n] \quad \text{(}i\text{ omitted in line 1069)}
> \end{array}$$
> We conjecture that this principle, which admits fpt-bounded refutation in $\mathrm{p\mbox{-}Res}(2)$, does not in $\mathrm{p\mbox{-}Res}(1)$."

*(Note on `APALfinal.tex` lines 1068–1069: the literal `i \in [k]` in line 1068 leaves pigeon $k+1$ unconstrained and makes the formula satisfiable; the intended contradiction has $i \in [k+1]$ in both lines.)*

Here $\mathrm{p\mbox{-}Res}(d)$ (`§2.3`, Eq. `(1)`, lines 186–192) is parameterized $d$-DNF Resolution refuting $\mathcal{F} \cup \{\neg v_1 \vee \dots \vee \neg v_{k+1}\}$ (counting only axioms used), and *fpt-bounded* means size $\le f(k) |\mathcal{F}|^{O(1)}$.

## Origin Year & Complexity-Theoretic Significance

- **Origin year:** **2013** (`arXiv:1304.4287v2`, *Ann. Pure Appl. Logic* 165(3):837–857, 2014; 13 years).
- **Resolution & Gate Receipts:** **DISPROVED** (Result #24; `PROOF.md`, `verify.py` `EXIT=0`) — explicit zero-weakening unparameterized binary $\mathrm{Res}(1)$ FPT refutation of size $O(k^2 \binom{2k+1}{k+1} n^2)$ + complementary tree-like $\mathrm{p\mbox{-}Res}^*(1)$ non-FPT lower bound. Cleared Gate 2 (`#396`/`#414`), independent Flash check (`check-13` PASS `#425`), blind Pro audit (`audit-20` Pass 2 PASS `#451`), and Gate 3 (`watch-c` PASS `#457`).
- **Significance (completely barrier-free):** Directly tests whether a natural relativized pigeonhole principle separates parameterized Resolution `p-Res(1)` from `p-Res(2)` (analogous to `W[2] != co-W[2]` proof-system hierarchy), and isolates whether random-restriction + `BGLR` techniques (`1005.2768`) extend past `RLNP_n` to bipartite-composed `PHP_{k+1,n,k}`.

## Gate 1 Novelty Receipt (`2026-12-04T18:09:04Z`)

- **`targets/` check:** `0` existing entries for `1304.4287`, `dantchev`, or `PHP_{k+1,n,k}`.
- **`tools/novelty_grep.py "1304.4287" "p-Res" "PHP_{k+1" "Dantchev"`:** `0` hits across `172` snapshot files.
- **`tools/isitsolved_watch.py query "1304.4287" "Dantchev" "p-Res"`:** `0` relevant hits.
- **GitHub & 2013–Dec 2026 literature sweep:** `gh search code "1304.4287"` and web/arXiv searches for `"PHP_{k+1,n,k}"` / `"p-Res(1)"` confirm zero proof or refutation of Dantchev–Martin's conjecture through Dec 2026.

## Screening Summary & Two-Line Verdict

In [notes/scout-1-screen.md](notes/scout-1-screen.md) and [notes/probe_php_pres1.py](notes/probe_php_pres1.py) (zero floats, `PASS`), we: (1) verified the primary-source line 1068 typo (`i in [k]` is `SAT`, intended `i in [k+1]` is `UNSAT`); (2) verified an explicit `Res(1)` refutation of `PHP_{2,n,1}` and `CaDiCaL` DRAT scaling across `k=1..3`; and (3) analyzed the `RLNP`-style restriction $\rho_S$ ($|S|=\sqrt{n}$), isolating the exact bottleneck: single-hole parameterized clauses $\neg P_{i,j} \vee \bigvee_{l=1}^k \neg Q_{j,l}$ survive $\rho_S$ with probability $1/\sqrt{n}$, even though resolving them against $\neg P_{i,j} \vee \bigvee_{l=1}^k Q_{j,l}$ yields tautologies for all $k \ge 2$.

**Verdict for triage:** Concrete 2013 proof-complexity separation conjecture (`arXiv:1304.4287` *APAL* 2014 §6), verified open through Dec 2026 (`0` prior hits), with primary-source typo disambiguated.
**Recommended next action:** Route to Pro (`status: screened`) to prove $n^{\Omega(k)}$ in `Res(1)` and upgrade the $\rho_S$ random restriction (plus single-hole clause elimination) to `p-Res(1)`.
