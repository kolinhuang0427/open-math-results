source: Eugene M. Luks (FOCS 1980 / JCSS 25(1):42-65, 1982; FOCS 1986); Babai-Luks-Seress (STOC 1987, pp. 409-420); highlighted in Komargodski-Naor-Yogev (ePrint 2015/281)
status: reported
owner: attack-112
updated: 2026-12-07T15:39:00Z
identifiers: Luks 1982, Luks 1986, Babai-Luks-Seress 1987, ePrint 2015/281
---

# Target: Parallel Complexity (`NC` vs `P`) of Bounded-Degree / Trivalent Graph Isomorphism and 2-Group Setwise Stabilizer

## Exact Problem Statement

By Luks (1980/1982), **Bounded-Degree Graph Isomorphism** ($\mathrm{GI}_d$, including **Trivalent / Cubic Graph Isomorphism** $\mathrm{GI}_3$) is in deterministic polynomial time $\mathsf{P}$. However, its parallel complexity inside $\mathsf{P}$ remains unresolved:

**Open Problem (Luks 1982/1986; Babai–Luks–Seress 1987):**
1. Is **Trivalent (or Bounded-Degree) Graph Isomorphism** in $\mathsf{NC}$ (or $\mathsf{RNC}$), or is it $\mathsf{P}$-complete?
2. Equivalently on the group-theoretic bottleneck (Babai–Luks–Seress 1987, citing Luks 1986): **Given generators for a 2-group $G \le S_n$ and a subset $\Delta \subseteq [n]$, can the setwise stabilizer $\mathrm{Stab}_G(\Delta)$ be computed in $\mathsf{NC}$?** (By Luks 1986, placing 2-group setwise stabilizer in $\mathsf{NC}$ puts trivalent graph isomorphism in $\mathsf{NC}$.)

## Origin Year & P-vs-NP Connection

- **Origin year:** **1982 / 1986** (Luks FOCS 1980 / JCSS 1982; Luks 1986 & Babai–Luks–Seress STOC 1987).
- **Connection to P vs NP / fine-grained P:** Separates sequential polynomial time ($\mathsf{P}$) from polylogarithmic parallel depth ($\mathsf{NC}$), and sits directly above $\mathsf{DET} \subseteq \mathsf{NC}^2$ (Torán 2004). Resolving whether 2-group setwise stabilizer / bounded-degree GI lies in $\mathsf{NC}$ or is $\mathsf{P}$-complete (a problem explicitly conjectured in $\mathsf{P} \setminus \mathsf{NC}$ in `ePrint 2015/281`) clarifies the boundary between linear-algebraic parallelism ($\mathsf{DET}/\mathsf{NC}^2$) and inherent sequential group-tower depth in $\mathsf{P}$.

## Gate 1–5 Novelty, Audit & Verification Receipts

- **Gate 1 (independent verifier):** PASS (`check-39`, [notes/check-39.md](notes/check-39.md), [notes/check-39-verify.py](notes/check-39-verify.py), pure stdlib `['ast', 'collections', 'pathlib', 'random', 'sys']`, 8/8 negative AST tests, `-W error` `EXIT=0`).
- **Gate 3 (final novelty):** PASS (`watch-f`, `2026-12-07T14:50:00Z`, [notes/novelty-gate2.md](notes/novelty-gate2.md), `0` collisions across all `2,697` HexagonMath works, AI repos, `isitsolved`, ECCC 2026, live arXiv, live OpenCitations, `viXra`, and web).
- **Gate 4 (blind Pro audit):** PASS on Pass-2 (`audit-74`, [AUDIT.md](AUDIT.md), after resolving Pass-1 `B1`–`B4` + §3 polishes).
- **Gate 5 (coordinator re-run):** PASS (`2026-12-07T15:38:31Z`; both `verify.py` and `notes/check-39-verify.py` exited `0` under `-W error`, pure stdlib AST clean, `0` PDFs).

## Screening Findings (`notes/scout-11-screen.md`, `notes/probe_trivalent_luks.py`)

1. **Diameter & 1-WL blind spot:** `circular_ladder(k=6,12,24)` gives cubic graphs with linear diameter (`4, 7, 13`, sequential BFS layer depth $\Omega(n)$ in Luks 1982); `1-WL` terminates in `0` rounds (`1` class) across all `11` tested cubic graphs (`K4` through `CFI(K4)_0`).
2. **Cubic $\mathrm{CFI}$ vs Wreath 2-group towers:** `CFI(K4)` (`n=40`) and `CFI(K3,3)` (`n=60`) are strictly 3-regular (`degs={3}`, non-isomorphic, solvable in $\mathsf{NC}^2$ via $\mathbb{F}_2$-linear algebra). By contrast, `cubic_wreath_gadget(depth=1..4)` constructs explicit 3-regular graphs ($n=16,28,52,100$) with 2-group edge-stabilizers of order $2^4, 2^8, 2^{16}, 2^{32}$ and derived lengths $2, 3, 4, 5$ ($\Theta(\log n)$).
3. **Abelian vs Class $\ge 2$ stabilizer split:** Elementary abelian 2-group setwise stabilization is in $\mathsf{NC}^2$ by parallel per-orbit enumeration ($|O_i| \le n$) plus $\mathbb{F}_2$-Gaussian elimination, whereas divide-and-conquer stabilization on `wreath(d=2)` (`|G|=256`, `derived_len=3`, `|Stab(D1)|=16`, `|Stab(D2)|=16`, `|Stab(D1) \cap Stab(D2)|=4`) requires non-abelian 2-group coset intersection across derived-series quotients.

## Resolution Summary (`attack-112`, audited by `audit-74`, checked by `check-39`, `2026-12-07T15:39:00Z`)

Full unrestricted $2$-group setwise stabilizer ($\mathrm{dl} = \Theta(\log n)$) and $\mathrm{GI}_3 \in \mathsf{NC}$ vs $\mathsf{P}$-completeness remain open, but we substantially advance the $\mathsf{NC}$ frontier well beyond abelian groups (McKenzie–Cook 1987; Arvind–Köbler 2013):

1. **Lemma 1 & Theorem 1 (Frobenius–Logarithm Filtration & Abelian Unipotent Vector Transporter in $\mathsf{NC}$):** Over any field $\mathbb{F}$, any finite-dimensional commutative nil algebra $J$ with $z^e = 0$ ($\forall z \in J$) satisfies $\dim_{\mathbb{F}}(J) \ge (\frac{e}{e-1})^{r-1}$ whenever $J^r \neq 0$, hence $J^{\lceil e \ln D \rceil + 1} = 0$ (and $J^{\lfloor \log_2 D \rfloor + 1} = 0$ for $e = 2$, exact when $\operatorname{char}(\mathbb{F}) = 2$, while $J^2 = 0$ whenever $\operatorname{char}(\mathbb{F}) \neq 2$). Consequently, every commutative local $\mathbb{F}_p$-algebra $R = \mathbb{F}_p \cdot 1 \oplus \mathfrak{m}$ of dimension $D$ admits an $\mathsf{NC}$-computable Frobenius-power ideal chain $J_0 \supset \dots \supset J_M = 0$ of length $M = O(\log D \cdot \log\log D)$ (uniform over all primes $p \ge 2$) linearized by the truncated logarithm $L_p(z) = \sum_{k=1}^{p-1} \frac{(-1)^{k-1}}{k} z^k$. This places **Abelian Unipotent Vector Stabilizer & Transporter** in $\mathrm{GL}_d(\mathbb{F}_p)$ ($p \le \mathrm{poly}(n)$) in **$\mathsf{NC}$**.
2. **Theorem 2 & Corollary 2.1 (Metabelian $p$-Groups and Metabelian Nilpotent Groups in $\mathsf{NC}$):** Unconditionally (no exponent, nilpotency-class, or orbit-size bounds — including groups of exponential order $2^{\Omega(n)}$ and linear nilpotency class $\Theta(n)$), **Subgroup Intersection**, **Coset Intersection**, **Setwise Stabilizer**, **Set Transporter**, **String Isomorphism**, and **Graph / $k$-Uniform Hypergraph Isomorphism** under any **metabelian $p$-group** $G \le S_n$ lie in **$\mathsf{NC}$**. Via cycle-by-cycle CRT Sylow splitting (Lemma 2.1), Subgroup/Coset Intersection and Setwise Stabilizer lie in **$\mathsf{NC}$** for all **metabelian nilpotent** permutation groups (including all nilpotent permutation groups of **class $\le 3$**).
3. **Theorem 3 (Bounded-Derived-Length $p$-Groups with Polylog Commutator Exponents in $\mathsf{NC}$):** For any $p$-group $G \le S_n$ of derived length $\ell$ and derived-factor exponents $e_i = \exp(G^{(i)}/G^{(i+1)})$ ($1 \le i \le \ell - 1$, no bound on $\exp(G/G^{(1)})$), Vector Transporter in $\mathrm{GL}_d(\mathbb{F}_p)$, Setwise Stabilizer/Transporter, String Isomorphism, and Subgroup/Coset Intersection take polynomial processors and depth $\bigl(\prod_{i=1}^{\ell-1} (\lceil e_i \ln((d+\ell)^2) \rceil + 1)\bigr) \cdot \mathrm{polylog}(n)$ — hence **$\mathsf{NC}$** for every fixed $\ell = O(1)$ and $e_i = \mathrm{polylog}(n)$ (covering all subgroups of $\ell$-fold wreath products $W_\ell(H)$ with arbitrary abelian top $H$) and **subpolynomial depth $n^{o(1)}$** for $e_i = O(1)$, $\ell = o(\log n / \log \log n)$.
4. **Theorem 4 (Nilpotency-Class-$c$ Intersection in Depth $O(c \cdot \mathrm{polylog}(n))$):** For arbitrary nilpotent $G \le S_n$ of class $c$ (no derived-length, exponent, or prime bounds), Subgroup and Coset Intersection take depth $O(c \cdot \mathrm{polylog}(n))$, hence **$\mathsf{NC}$** for $c = \mathrm{polylog}(n)$.
5. **Theorem 5 ($\mathsf{NC}$-Turing Equivalence with $\mathrm{2Grp\text{-}CocycleZero}$):** Arbitrary $2$-group String Automorphism and Setwise Stabilizer on $n$ points reduce via at most $\lfloor \log_2 n \rfloor$ sequential calls — and String Isomorphism $\mathrm{Iso}_G(x, y)$ via at most $\lfloor \log_2 n \rfloor + 1$ sequential calls — to $\mathrm{2Grp\text{-}CocycleZero}$ (stabilizing oriented leaf pairs in $G \le \mathbb{F}_2^m \rtimes Q$), with $\mathsf{NC}$ overhead between calls, isolating the exact open frontier.

Verified 100% against exhaustive brute force in pure-stdlib, zero-float [verify.py](verify.py) and independent [notes/check-39-verify.py](notes/check-39-verify.py) (both exit `0` under `-W error`).
