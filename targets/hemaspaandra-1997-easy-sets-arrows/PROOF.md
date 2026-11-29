# Resolution of the Open Questions in Hemaspaandra–Rothe–Wechsung (1997): *Easy Sets and Hard Certificate Schemes*

## 0. Primary Source and Exact Open Problem Statements

- **Primary source:** Lane A. Hemaspaandra, Jörg Rothe, and Gerd Wechsung, *"Easy Sets and Hard Certificate Schemes"*, `arXiv:cs/9907035v1` (post-publication upload of *Acta Informatica* **34**(11):859–879, 1997, `doi:10.1007/s002360050109`).
- **Exact verbatim statements (`main.tex`, Section 5 "Conclusion and Open Questions", lines 2347–2354):**
  1. **Open Question 1 (L2347–2349):**
     > *"We suggest as an open question the issue of whether even stronger implications than those of Figure~\ref{fig:arrows} can be established."*
  2. **Open Question 2 (L2351–2354):**
     > *"As a final remark, an anonymous referee mentioned the interesting open topic of definitions analogous to ours, except with the path-finding operator being probabilistic (either error-bounded or error-unbounded), rather than deterministic."*

### Summary of Main Results

1. **Affirmative Resolution of Open Question 1 (Section 2, Theorems 1–2):**
   We prove **two strictly stronger unconditional, relativizing implications** that invert three unstarred arrows of HRW97's Figure 2 (`arrows.latex`):
   - **Theorem 1 (Inversion of Arrows `(7)` and `(8)`):**
     $$\mathrm{EASY}_{\forall,\mathrm{io}}^{\forall} \subseteq \mathrm{FINITE} \cup (\mathrm{NP} - \mathrm{P}) \iff \mathrm{EASY}_{\forall,\mathrm{io}}^{\forall} \subseteq \mathrm{FINITE} \cup (\mathrm{NP} - \mathrm{coNP}) \iff \mathrm{EASY}_{\forall,\mathrm{io}}^{\forall} = \mathrm{FINITE} \iff \Sigma^* \notin \mathrm{EASY}_{\forall,\mathrm{io}}^{\forall}.$$
     This collapses nodes `N3`, `N4`, and `N5` into a single equivalence class `C` (and collapses arrows `(7)` and `(8)` to equivalences).
   - **Theorem 2 (Inversion of Arrow `(3)`):**
     $$(\exists B \in \mathrm{P}_\infty \text{ having no infinite } \mathrm{P}\text{-printable subset}) \iff \mathrm{EASY}_{\forall,\mathrm{io}}^{\forall} \neq \mathrm{NP}.$$
     This collapses nodes `N6` and `N8` into a single equivalence class `D`.

2. **Relativizing Classification of Figure 2 — `36/37` Non-Entailed Pairs Separated (Section 3–4, Theorems 3–7):**
   Theorems 1 and 2 collapse the 11 statements of HRW97's Figure 2 into **8 equivalence classes `A..H`** (`21` valid Boolean ideals, `37` non-entailed ordered pairs; HRW97's oracles `W1` from Theorem 4.1 and `W2` from Theorem 4.4 separated `17`, leaving `20` open). We construct **five completely self-contained oracles** (`O1`, `O3a`, `O3b`, `O2a`, `O2c`; four of them already suffice) whose exact truth tables separate **`36` of the `37` non-entailed pairs** (19 of the 20 previously open pairs), including refuting the converses of every remaining unstarred arrow (`(1b)`, `(2)`, `(4)`, `(5)` [strengthened from `G ⇏ F` to `E ⇏ F`], `(9a)`, `(9b)`) and all cross-implications such as `E ⇏ D`, `E ⇏ C`, `C ⇏ B`, `D ⇏ B`, `F ⇏ E`, `F ⇏ D`, `B ⇏ F`, `B ⇏ G`.
   - **Explicitly isolated single open relativization problem (`1/37`):** The sole remaining non-entailed ordered pair **`C ⇏ F`** ($\Sigma^* \notin \mathrm{EASY}_{\forall,\mathrm{io}}^{\forall} \stackrel{?}{\Longrightarrow} \mathrm{P} \neq \mathrm{NP} \cap \mathrm{coNP}$, i.e., whether there exists an oracle $A$ with $\mathrm{P}^A = \mathrm{NP}^A \cap \mathrm{coNP}^A$ and an almost-everywhere hard $\mathrm{TFNP}^A$ search problem) is left open; Section 4.6 proves its exact four-fold barrier (unique-witness `UP ∩ coUP` obstruction, wide-spacing gap obstruction, Cohen-generic / infinite-injury obstruction, and the restrained-patching / Bennett–Gill–Tardos random-oracle barrier).

3. **Complete Classification of Probabilistic Path-Finding Operators — Open Question 2 (Section 5, Theorems 8–12):**
   - **Error-bounded regime (`BPP`/`RP`/`ZPP`):** Complete threshold collapse $\mathrm{EASY}_{Q'}^{Q}(\mathrm{ZPP}) = \mathrm{EASY}_{Q'}^{Q}(\mathrm{RP}) = \mathrm{EASY}_{Q'}^{Q}(\mathrm{BPP}) = \mathrm{EASY}_{Q'}^{Q}(\mathrm{PPT}_{\ge 1/\mathrm{poly}}) = \mathrm{EASY}_{Q'}^{Q}(\mathrm{PPT}_{\ge 1-2^{-\mathrm{poly}}})$ (Theorem 8); exact characterizations $\mathrm{EASY}_\forall^\exists(\mathrm{BPP}) = \mathrm{RP}$ and $\mathrm{EASY}_{\forall,\mathrm{io}}^\exists(\mathrm{BPP}) = \mathrm{FINITE} \cup (\mathrm{NP} - \mathrm{PromiseRP}_{\mathrm{one\text{-}sided}}\text{-immune})$ (Theorem 9); probabilistic Figure 2 including probabilistic Borodin–Demers ($\mathrm{NP} \cap \mathrm{coNP} \neq \mathrm{ZPP} \implies \Sigma^* \notin \mathrm{EASY}_\forall^\forall(\mathrm{BPP})$), probabilistic Theorem 1, and exact probabilistic Theorem 2 implications (Theorem 10); and a self-contained oracle separating $\mathrm{EASY}_\forall^\exists = \mathrm{P} \subsetneq \mathrm{RP} = \mathrm{EASY}_\forall^\exists(\mathrm{BPP})$ (Theorem 11).
   - **Error-unbounded regime (`PP`/majority/positive-probability):** Complete three-way dichotomy (Theorem 12): (i) positive-probability ($\Pr > 0$) path-finding collapses all four classes to $\mathrm{NP}$; (ii) strict-majority whole-path finding ($\Pr > 1/2$, with no uniform gap) amplifies in $2$ trials to $\Pr > 3/4 > 2/3$ and therefore equals $\mathrm{EASY}_{Q'}^{Q}(\mathrm{BPP})$; (iii) direct bitwise-majority voting over $\mathrm{acc}_N(x)$ strictly fails even for $\Sigma^* \in \mathrm{P}$ via an explicit Hamming-sphere NPM $N_{\mathrm{sph}}$, whereas oracle-assisted $\mathrm{FP}^{\mathrm{PP}}$ collapses all four classes to $\mathrm{NP}$ via exact `NP ≤ PP` adaptive prefix search.

---

## 1. Preliminaries and Exact Definitions from HRW97

Fix the alphabet $\Sigma = \{0, 1\}$. Following `main.tex` L554–645:

- **Normalized NPM (`main.tex` L561–568):** A polynomial-time nondeterministic Turing machine (NPM) $N$ is *normalized* if there exists a polynomial $q$ such that for all $n \ge 0$, $q(n) \ge n$, and on every input $x \in \Sigma^n$, every string $w \in \Sigma^{q(n)}$ encodes a computation path of $N(x)$ and $N(x)$ has only paths of length $q(n)$. Let $\mathrm{acc}_N(x) \subseteq \Sigma^{q(|x|)}$ denote the set of accepting paths of $N(x)$. All NPMs in HRW97 and in this paper are normalized.
- **Standard classes (`main.tex` L572–586):** $\mathrm{P}_\infty := \mathrm{P} - \mathrm{FINITE}$. A set $L$ is $\mathcal{C}$-*immune* if $L$ is infinite and has no infinite subset in $\mathcal{C}$; $L$ is $\mathcal{C}$-*bi-immune* if both $L$ and $\overline{L}$ are $\mathcal{C}$-immune; a class $\mathcal{D}$ is $\mathcal{C}$-immune (resp. $\mathcal{C}$-bi-immune) if $\mathcal{D} \cap (\mathcal{C}\text{-immune}) \neq \emptyset$ (resp. $\mathcal{D} \cap (\mathcal{C}\text{-bi-immune}) \neq \emptyset$). A set $Q \subseteq \Sigma^*$ is $\mathrm{P}$-*printable* if there is a deterministic polynomial-time transducer that on input $0^M$ outputs (a list of) all strings in $Q^{\le M} = Q \cap \Sigma^{\le M}$.
- **Easy-certificate classes (`main.tex` Definition 2.1 / `def:easy`, L603–645):**
  1. $L \in \mathrm{EASY}_{\forall}^{\forall}$ iff $L \in \mathrm{NP}$ and for every normalized NPM $N$ with $L(N) = L$, $\exists f_N \in \mathrm{FP}$ such that $\forall x \in L,\ f_N(x) \in \mathrm{acc}_N(x)$.
  2. $L \in \mathrm{EASY}_{\forall,\mathrm{io}}^{\forall}$ iff either $L$ is finite, or $L \in \mathrm{NP}$ and for every normalized NPM $N$ with $L(N) = L$, $\exists f_N \in \mathrm{FP}$ such that $\exists^\infty x \in L,\ f_N(x) \in \mathrm{acc}_N(x)$.
  3. $L \in \mathrm{EASY}_{\forall}^{\exists}$ iff $L \in \mathrm{NP}$ and there exists a normalized NPM $N$ with $L(N) = L$ and $f_N \in \mathrm{FP}$ such that $\forall x \in L,\ f_N(x) \in \mathrm{acc}_N(x)$.
  4. $L \in \mathrm{EASY}_{\forall,\mathrm{io}}^{\exists}$ iff either $L$ is finite, or $L \in \mathrm{NP}$ and there exists a normalized NPM $N$ with $L(N) = L$ and $f_N \in \mathrm{FP}$ such that $\exists^\infty x \in L,\ f_N(x) \in \mathrm{acc}_N(x)$.

### The 11 Statements and Arrows of HRW97 Figure 2 (`arrows.latex`)

We index the 11 boxes of `arrows.latex` as `N1`–`N11`:

| Node | Verbatim Statement in HRW97 Figure 2 |
|---|---|
| `N1` | $\mathrm{NP} \cap \mathrm{coNP}$ is $\mathrm{P}$-bi-immune |
| `N2` | $\mathrm{NP}$ is $\mathrm{P}$-immune |
| `N3` | $\mathrm{EASY}_{\forall,\mathrm{io}}^{\forall} = \mathrm{FINITE}$ |
| `N4` | $\mathrm{EASY}_{\forall,\mathrm{io}}^{\forall} \subseteq \mathrm{FINITE} \cup (\mathrm{NP} - \mathrm{coNP})$ |
| `N5` | $\mathrm{EASY}_{\forall,\mathrm{io}}^{\forall} \subseteq \mathrm{FINITE} \cup (\mathrm{NP} - \mathrm{P})$ |
| `N6` | $\mathrm{EASY}_{\forall,\mathrm{io}}^{\forall} \neq \mathrm{NP}$ |
| `N7` | $\mathrm{EASY}_{\forall}^{\forall} = \mathrm{FINITE}$ |
| `N8` | There is a $\mathrm{P}_\infty$ set having no infinite $\mathrm{P}$-printable subset |
| `N9` | $\mathrm{P} \neq \mathrm{NP} \cap \mathrm{coNP}$ |
| `N10` | $\mathrm{P} \not\subseteq \mathrm{EASY}_{\forall}^{\forall}$ *(equivalently $\Sigma^* \notin \mathrm{EASY}_{\forall}^{\forall}$ by HRW97 Proposition 3.1(2) / Theorem 3.2(5))* |
| `N11` | $\mathrm{P} \neq \mathrm{NP}$ |

HRW97's Figure 2 (`arrows.latex`) contains 13 directed arrows (arrows marked `*` in `arrows.latex` were proved non-invertible relative to oracles in HRW97; arrow `(5)` is unstarred in `arrows.latex` and cited as non-invertible via Fortnow–Rogers 1998 in Remark 4.6(2)):
- `(1a)*`: `N1 -> N2`; `(1b)`: `N1 -> N3`; `(1c)*`: `N1 -> N9`;
- `(2)`: `N2 -> N6`; `(3)`: `N6 -> N8`; `(4)`: `N8 -> N11`;
- `(5)`: `N9 -> N10`; `(6)*`: `N10 -> N11`;
- `(7)`: `N3 -> N4`; `(8)`: `N4 -> N5`;
- `(9a)`: `N5 -> N6`; `(9b)`: `N5 -> N7`; `(10)*`: `N7 -> N10`.

For every oracle construction below, we fix standard effective enumerations:
- $\{M_i\}_{i \ge 1}$ of deterministic polynomial-time oracle Turing machines (DPMs), where $M_i^A(x)$ runs in time at most $p_i(|x|) := |x|^i + i$;
- $\{N_j\}_{j \ge 1}$ of normalized nondeterministic polynomial-time oracle Turing machines (NPMs), where $N_j^A(x)$ runs in time at most $p_j(|x|) := |x|^j + j$;
- $\{f_k\}_{k \ge 1}$ of polynomial-time oracle transducers ($\mathrm{FP}^A$), where $f_k^A(x)$ runs in time at most $p_k(|x|) := |x|^k + k$;
- a fixed bijection $\langle \cdot, \cdot \rangle : \mathbb{N}_{\ge 1}^2 \to \mathbb{N}_{\ge 0}$ (and $\langle \cdot, \cdot, \cdot \rangle : \mathbb{N}_{\ge 1}^3 \to \mathbb{N}_{\ge 0}$).
We denote disjoint union of oracles by $X \oplus Y := \{0w : w \in X\} \cup \{1w : w \in Y\}$.

---

## 2. Part I (Affirmative Answer to Open Question 1): Unconditional Collapses of Figure 2

### Theorem 1 (Inversion of Arrows `(7)` and `(8)`: `N5 ⇔ N4 ⇔ N3`)

Unconditionally (and relative to every oracle $A$):
$$\mathrm{EASY}_{\forall,\mathrm{io}}^{\forall} \subseteq \mathrm{FINITE} \cup (\mathrm{NP} - \mathrm{P}) \iff \mathrm{EASY}_{\forall,\mathrm{io}}^{\forall} \subseteq \mathrm{FINITE} \cup (\mathrm{NP} - \mathrm{coNP}) \iff \mathrm{EASY}_{\forall,\mathrm{io}}^{\forall} = \mathrm{FINITE} \iff \Sigma^* \notin \mathrm{EASY}_{\forall,\mathrm{io}}^{\forall}.$$

**Proof.**
Since $\mathrm{P} \subseteq \mathrm{coNP}$, `N3 => N4 => N5` is immediate, and `N5 => (Σ* ∉ EASY_{∀,io}^∀)` follows because $\Sigma^* \in \mathrm{P} - \mathrm{FINITE}$. It remains to prove $(\Sigma^* \notin \mathrm{EASY}_{\forall,\mathrm{io}}^{\forall}) \implies (\mathrm{EASY}_{\forall,\mathrm{io}}^{\forall} = \mathrm{FINITE})$.

Assume $\Sigma^* \notin \mathrm{EASY}_{\forall,\mathrm{io}}^{\forall}$. By Definition 2.1(2), there exists a normalized NPM $N_*$ with path-length polynomial $p_2(n) \ge n$ and $L(N_*) = \Sigma^*$ such that for every $g \in \mathrm{FP}$, the set $\{x \in \Sigma^* : g(x) \in \mathrm{acc}_{N_*}(x)\}$ is finite.

Let $L \in \mathrm{NP}$ be any infinite language, and let $M_L$ be a normalized NPM accepting $L$ with path-length polynomial $p_1(n) \ge n$. Define the product NPM $\widehat{N}$ as follows: on input $x \in \Sigma^n$, $\widehat{N}(x)$ branches over all strings $w \in \Sigma^{p_1(n) + p_2(n)}$, splits $w = u \cdot v$ with $|u| = p_1(n)$ and $|v| = p_2(n)$, simulates $M_L(x)$ along path $u$ and $N_*(x)$ along path $v$, and accepts iff both accept.
1. *Normalization:* $q(n) := p_1(n) + p_2(n)$ is a polynomial with $q(n) \ge 2n \ge n$; on every input $x \in \Sigma^n$, every string in $\Sigma^{q(n)}$ is a path of $\widehat{N}(x)$, and $\widehat{N}(x)$ has only paths of length $q(n)$.
2. *Language equivalence:* For every $x \in \Sigma^*$, $\mathrm{acc}_{\widehat{N}}(x) = \mathrm{acc}_{M_L}(x) \times \mathrm{acc}_{N_*}(x)$. Since $L(N_*) = \Sigma^*$, $\mathrm{acc}_{N_*}(x) \neq \emptyset$ for every $x \in \Sigma^*$, so $\mathrm{acc}_{\widehat{N}}(x) \neq \emptyset \iff \mathrm{acc}_{M_L}(x) \neq \emptyset$, i.e., $L(\widehat{N}) = L(M_L) = L$.
3. *No infinitely-often path-finder:* Suppose toward a contradiction that $f \in \mathrm{FP}$ satisfies $f(x) \in \mathrm{acc}_{\widehat{N}}(x)$ for infinitely many $x \in L$. Define $g \in \mathrm{FP}$ by: on input $x \in \Sigma^n$, compute $w = f(x)$; if $|w| = p_1(n) + p_2(n)$, output the suffix $v$ of length $p_2(n)$ such that $w = u \cdot v$, and otherwise output $0^{p_2(n)}$. Clearly $g \in \mathrm{FP}$, and for every $x \in L$ with $f(x) \in \mathrm{acc}_{\widehat{N}}(x)$ we have $g(x) \in \mathrm{acc}_{N_*}(x)$. Thus $\{x \in \Sigma^* : g(x) \in \mathrm{acc}_{N_*}(x)\}$ is infinite, contradicting the choice of $N_*$.

Hence no infinite $L \in \mathrm{NP}$ belongs to $\mathrm{EASY}_{\forall,\mathrm{io}}^{\forall}$. Since $\mathrm{EASY}_{\forall,\mathrm{io}}^{\forall}$ contains all finite sets by Definition 2.1(2), $\mathrm{EASY}_{\forall,\mathrm{io}}^{\forall} = \mathrm{FINITE}$. Every step relativizes verbatim to any oracle $A$. $\square$

*(Remark: In HRW97 Proposition 3.1 / Theorem 3.2, L1228–1240, the authors used the exact same product construction only for $L \in \mathrm{P}_\infty$; observing that it applies verbatim to every infinite $L \in \mathrm{NP}$ collapses `N3`, `N4`, `N5` immediately, inverting both unstarred arrows `(7)` and `(8)`.)*

---

### Theorem 2 (Inversion of Arrow `(3)`: `N8 ⇔ N6`)

Unconditionally (and relative to every oracle $A$):
$$(\exists B \in \mathrm{P}_\infty \text{ having no infinite } \mathrm{P}\text{-printable subset}) \iff \mathrm{EASY}_{\forall,\mathrm{io}}^{\forall} \neq \mathrm{NP}.$$

**Proof.**
HRW97 already proved `N6 => N8` (arrow `(3)`, Theorem 3.2(3)). For the converse `N8 => N6`, suppose $B \in \mathrm{P}_\infty$ has no infinite $\mathrm{P}$-printable subset. Define the tally language
$$L := \{0^n : n \ge 0 \text{ and } B^{=n} \neq \emptyset\}.$$
Because $B$ is infinite, $B^{=n} \neq \emptyset$ for infinitely many $n$, so $L$ is infinite. Define an NPM $N$ with path-length polynomial $q(n) := n$ (valid: $q(n) = n \ge n$, all paths $y \in \Sigma^n$ exist, and only paths of length $n$ exist): on input $x \in \Sigma^n$, along path $y \in \Sigma^n$, $N(x)$ checks deterministically whether $x = 0^n$ and $y \in B$ (in polynomial time since $B \in \mathrm{P}$), accepting iff both hold. Clearly $N$ is a normalized NPM and $L(N) = L \in \mathrm{NP}$.

Suppose toward a contradiction that $L \in \mathrm{EASY}_{\forall,\mathrm{io}}^{\forall}$. Since $L$ is infinite, Definition 2.1(2) yields $f \in \mathrm{FP}$ such that $S := \{0^n \in L : f(0^n) \in \mathrm{acc}_N(0^n)\}$ is infinite. Define
$$Q := \{f(0^n) : 0^n \in S\} = \{y \in \Sigma^* : y = f(0^{|y|}) \text{ and } y \in B\}.$$
Then:
1. $Q \subseteq B$, because $f(0^n) \in \mathrm{acc}_N(0^n) \implies f(0^n) \in B^{=n} \subseteq B$.
2. $Q$ is infinite, because distinct $0^n \in S$ yield strings $f(0^n)$ of distinct lengths $n$.
3. $Q$ is $\mathrm{P}$-printable: on input $0^M$, for each $n = 0, 1, \dots, M$, compute $y_n = f(0^n)$, test whether $|y_n| = n$ and $y_n \in B$, and if so output $y_n$. Since $f \in \mathrm{FP}$ and $B \in \mathrm{P}$, this runs in time $\sum_{n=0}^M \mathrm{poly}(n) = \mathrm{poly}(M)$ and prints precisely $Q^{\le M}$.

This contradicts the hypothesis that $B$ has no infinite $\mathrm{P}$-printable subset. Hence $L \in \mathrm{NP} - \mathrm{EASY}_{\forall,\mathrm{io}}^{\forall}$, so $\mathrm{EASY}_{\forall,\mathrm{io}}^{\forall} \neq \mathrm{NP}$. Every step relativizes verbatim to any oracle $A$. $\square$

---

## 3. The Collapsed 8-Class Poset and Summary of Oracle Separations

By Theorems 1 and 2, the 11 statements of Figure 2 collapse unconditionally (and relative to every oracle) to **8 equivalence classes**:

| Class | HRW97 Nodes | Statement |
|---|---|---|
| `A` | `N1` | $\mathrm{NP} \cap \mathrm{coNP}$ is $\mathrm{P}$-bi-immune |
| `B` | `N2` | $\mathrm{NP}$ is $\mathrm{P}$-immune |
| `C` | `N3 = N4 = N5` | $\mathrm{EASY}_{\forall,\mathrm{io}}^{\forall} = \mathrm{FINITE} \iff \Sigma^* \notin \mathrm{EASY}_{\forall,\mathrm{io}}^{\forall}$ |
| `D` | `N6 = N8` | $\mathrm{EASY}_{\forall,\mathrm{io}}^{\forall} \neq \mathrm{NP} \iff \exists B \in \mathrm{P}_\infty$ with no infinite $\mathrm{P}$-printable subset |
| `E` | `N7` | $\mathrm{EASY}_{\forall}^{\forall} = \mathrm{FINITE}$ |
| `F` | `N9` | $\mathrm{P} \neq \mathrm{NP} \cap \mathrm{coNP}$ |
| `G` | `N10` | $\mathrm{P} \not\subseteq \mathrm{EASY}_{\forall}^{\forall} \iff \Sigma^* \notin \mathrm{EASY}_{\forall}^{\forall}$ |
| `H` | `N11` | $\mathrm{P} \neq \mathrm{NP}$ |

The Hasse diagram of entailed implications among `A..H` has 10 covering edges:
`A -> B`, `A -> C`, `A -> F`, `B -> D`, `C -> D`, `C -> E`, `D -> H`, `E -> G`, `F -> G`, `G -> H`.

This 8-element poset has **21 upward-closed Boolean ideals** (consistent truth assignments where `TRUE` is upward-closed) and **37 non-entailed ordered pairs** `(X, Y)` (pairs with `X ⇏ Y` in the transitive closure). HRW97's two relativizations (`W1`: `BDFGH` from Theorem 4.1; `W2`: `H = TRUE`, `A = C = E = F = G = FALSE` from Theorem 4.4) separated 17 of the 37 pairs, leaving 20 unseparated.

### Summary Table of Our Five Self-Contained Oracles (Section 4)

| Oracle | `A` | `B` | `C` | `D` | `E` | `F` | `G` | `H` | Construction Method |
|---|---|---|---|---|---|---|---|---|---|
| **`O1`** (Thm 3) | F | **T** | F | **T** | F | F | F | **T** | $\mathrm{QBF} \oplus B$: HRW97 Thm 4.4 + $\mathrm{P}^A$-immunity with $F_m(n)$ query-avoidance |
| **`O3a`** (Thm 4) | F | F | F | F | F | **T** | **T** | **T** | $S \oplus K$: $\Sigma_2^{\mathrm{E},A} = \mathrm{E}^A$ for $|e|+|u| \le \lfloor\log_2 t\rfloor$ + adaptive reveal |
| **`O3b`** (Thm 5) | F | F | F | F | **T** | **T** | **T** | **T** | $S \oplus K$: non-circular padded printing + track $c=j+2$ finite-extension forcing |
| **`O2a`** (Thm 6) | F | F | **T** | **T** | **T** | **T** | **T** | **T** | $S \oplus K$: random $S$ + $2^{2^{\langle j,r\rangle}}$-sparse $K$ + `Sim(I)` simulation |
| **`O2c`** (Thm 7) | F | F | F | F | **T** | F | **T** | **T** | $\mathrm{QBF} \oplus G$: $\mathcal{F}_{\ge 1}$-generic Blum–Impagliazzo + track $c=j+2$ + `QBF`-printer |

**Coverage (verified exhaustively in `verify.py` Suite 1):**
Already the four oracles `{O1, O3a, O2a, O2c}` separate **`36` of the `37` non-entailed ordered pairs** (and `O3b` additionally witnesses `EFGH` without generics). The **unique** remaining unseparated pair in the entire 8-class poset is **`(C, F)`** (`C = TRUE, F = FALSE`), analyzed in Section 4.6.

---

## 4. Self-Contained Oracle Constructions

### 4.1 Theorem 3 — Oracle `O1` (`TRUE: BDH`, `FALSE: ACEFG`)

**Theorem 3.** *There exists an oracle $A = \mathrm{QBF} \oplus B$ relative to which $\mathrm{NP}^A$ is $\mathrm{P}^A$-immune (`B = TRUE`, hence `D = H = TRUE`) and $\mathrm{P}^A \subseteq (\mathrm{EASY}_\forall^\forall)^A$ (`G = FALSE`, hence `A = C = E = F = G = FALSE`).*

**Proof.**
Define the doubly-exponential tower $e(0) := 2$ and $e(n+1) := 2^{2^{e(n)}}$ for $n \ge 0$. We build $B = \bigcup_{n \ge 1} B_n$ in stages $n = 1, 2, \dots$ so that $B^{=m} = \emptyset$ for all $m \notin \{e(n) : n \ge 1\}$, $|B^{=e(n)}| \le 1$ for every $n \ge 1$, and $B_n = B^{\le e(n)}$. Define the tally language
$$L_B := \{0^m : B^{=m} \neq \emptyset\} \in \mathrm{NP}^A.$$

We interleave three families of requirements in priority order by rank $r \in \mathbb{N}$:
- **Rank $3i$ ($i \ge 1$) — Immunity requirement $R_i$:** Ensure $L(M_i^A)$ is not an infinite subset of $L_B$.
- **Rank $3k+1$ ($k \ge 1$) — Infinity requirement $I_k$:** Ensure $|B^{=e(n)}| = 1$ for some $n \ge k$ (so $L_B$ is infinite).
- **Rank $3m+2$ ($m = \langle j, k \rangle \ge 0$) — Pair requirement $P_{j,k}$:** Ensure either $L(M_j^A) \neq L(N_k^A)$ or $N_k^A$ has an $\mathrm{FP}^A$ certificate finder.

At stage $n \ge 1$, for each $i \ge 1$ let $Q_i(n) \subseteq \{0, 1\}^{e(n)}$ be the set of all length-$e(n)$ oracle queries to $B$ made during the computation $M_i^{\mathrm{QBF} \oplus B_{n-1}}(0^{e(n)})$ (note $|Q_i(n)| \le p_i(e(n))$). For any integer $t \ge 1$, define the forbidden set $F_t(n) := \bigcup_{1 \le i < t} Q_i(n)$.

We define *vulnerability* at stage $n$ for uncancelled requirements:
- $R_i$ (rank $3i$) is **vulnerable** at stage $n$ if $p_i(e(n)) < e(n+1)$ and $M_i^{\mathrm{QBF} \oplus B_{n-1}}(0^{e(n)}) = 1$.
- $I_k$ (rank $3k+1$) is **vulnerable** at stage $n$ if $n \ge k$, $\max_{1 \le i \le k} p_i(e(n)) < e(n+1)$, and $\sum_{1 \le i \le k} p_i(e(n)) < 2^{e(n)}$.
- $P_{j,k}$ (rank $3m+2$, $m = \langle j, k \rangle$) is **vulnerable** at stage $n$ if there exist $x \in \Sigma^*$ and a subset $S \subseteq \{0, 1\}^{e(n)} \setminus F_{m+1}(n)$ with $|S| \le 1$ (either $S = \emptyset$ or $S = \{w\}$) such that $\max\{p_j(|x|), p_k(|x|)\} < e(n+1)$ and
  $$M_j^{\mathrm{QBF} \oplus (B_{n-1} \cup S)}(x) \neq N_k^{\mathrm{QBF} \oplus (B_{n-1} \cup S)}(x).$$

**Stage $n \ge 1$:** If no uncancelled requirement of rank $\le n$ is vulnerable at stage $n$, set $B_n := B_{n-1}$. Otherwise pick the uncancelled vulnerable requirement of **smallest rank** $\le n$:
1. If it is $R_i$: set $B_n := B_{n-1}$ (leaving $B^{=e(n)} = \emptyset$) and cancel $R_i$.
2. If it is $I_k$: pick the lexicographically first $w_n \in \{0, 1\}^{e(n)} \setminus F_{k+1}(n)$ (which exists since $|F_{k+1}(n)| \le \sum_{i=1}^k p_i(e(n)) < 2^{e(n)}$), set $B_n := B_{n-1} \cup \{w_n\}$, and cancel $I_k$.
3. If it is $P_{j,k}$ (rank $3m+2$): pick a witnessing pair $(x, S)$ with $S \subseteq \{0, 1\}^{e(n)} \setminus F_{m+1}(n)$, $|S| \le 1$, set $B_n := B_{n-1} \cup S$, and cancel $P_{j,k}$.

**Verification of `B = TRUE` ($L_B$ is $\mathrm{P}^A$-immune):**
1. *Infinity of $L_B$:* Fix any $k \ge 1$. Because every requirement is cancelled as soon as it acts, there is a stage $n_0 \ge \max\{k, 3k+1\}$ (so $I_k$ is eligible under $\mathrm{rank} \le n_0$) after which no requirement of rank $< 3k+1$ ever acts, and such that for all $n \ge n_0$, $\max_{1 \le i \le k} p_i(e(n)) < e(n+1)$ and $\sum_{1 \le i \le k} p_i(e(n)) < 2^{e(n)}$. If $I_k$ was not already cancelled before $n_0$, then $I_k$ is vulnerable at stage $n_0$ and has smallest rank among all uncancelled vulnerable requirements, so $I_k$ acts at stage $n_0$ and places a string into $B^{=e(n_0)}$. Since $k$ is arbitrary and $I_k$ only acts at stages $n \ge k$, $L_B$ is infinite.
2. *$\mathrm{P}^A$-immunity:* Fix any $i \ge 1$ and suppose $L(M_i^A) \subseteq L_B$. Pick $n_1 \ge 3i$ (so $R_i$ is eligible under $\mathrm{rank} \le n$ for all $n \ge n_1$) large enough that no requirement of rank $< 3i$ acts at any stage $n \ge n_1$, and $p_i(e(n)) < e(n+1)$ for all $n \ge n_1$. Consider any stage $n \ge n_1$:
   - If $M_i^{\mathrm{QBF} \oplus B_{n-1}}(0^{e(n)}) = 1$, then $R_i$ (rank $3i$) is uncancelled and vulnerable at stage $n$ (it cannot have acted earlier, since acting would have frozen $0^{e(n')} \in L(M_i^A) \setminus L_B$, contradicting $L(M_i^A) \subseteq L_B$). Thus $R_i$ acts at stage $n$, sets $B_n = B_{n-1}$, and since $p_i(e(n)) < e(n+1)$ no future stage alters $M_i^A(0^{e(n)}) = 1$ while $0^{e(n)} \notin L_B$, contradiction.
   - Hence $M_i^{\mathrm{QBF} \oplus B_{n-1}}(0^{e(n)}) = 0$. Any requirement that acts at stage $n \ge n_1$ has rank $> 3i$: if it is $I_k$, then $3k+1 > 3i \implies k \ge i \implies Q_i(n) \subseteq F_{k+1}(n)$; if it is $P_{j,k}$ (rank $3m+2$), then $3m+2 > 3i \implies m \ge i \implies Q_i(n) \subseteq F_{m+1}(n)$. In either case, the string $w_n$ added to $B^{=e(n)}$ (if any) lies outside $Q_i(n)$, so $M_i^{\mathrm{QBF} \oplus B_n}(0^{e(n)}) = M_i^{\mathrm{QBF} \oplus B_{n-1}}(0^{e(n)}) = 0$. Since $p_i(e(n)) < e(n+1)$, $M_i^A(0^{e(n)}) = 0$ for all $n \ge n_1$.
   Thus $L(M_i^A) \subseteq L_B \cap \Sigma^{< e(n_1)}$ is finite.

**Verification of `G = FALSE` ($\mathrm{P}^A \subseteq (\mathrm{EASY}_\forall^\forall)^A$):**
Let $L \in \mathrm{P}^A$ and let $N_k^A$ be a normalized NPM with $L(N_k^A) = L$; choose $M_j^A$ with $L(M_j^A) = L$. Let $m = \langle j, k \rangle$. Since $L(M_j^A) = L(N_k^A)$, requirement $P_{j,k}$ is never cancelled. Let $n_2$ be large enough that no requirement of rank $< 3m+2$ acts at any stage $n \ge n_2$, and $n_2 \ge 3m+2$. For all sufficiently large inputs $x$ with $\max\{p_j(|x|), p_k(|x|)\} \ge e(n_2)$, let $n \ge n_2$ be the unique integer with $e(n) \le \max\{p_j(|x|), p_k(|x|)\} < e(n+1)$. Then $P_{j,k}$ is **not vulnerable** at stage $n$, i.e., for every $S \subseteq \{0, 1\}^{e(n)} \setminus F_{m+1}(n)$ with $|S| \le 1$,
$$M_j^{\mathrm{QBF} \oplus (B_{n-1} \cup S)}(x) = N_k^{\mathrm{QBF} \oplus (B_{n-1} \cup S)}(x).$$
We construct $f \in \mathrm{FP}^A$ finding an accepting path of $N_k^A(x)$ for every $x \in L$ (hardcoding the finite set of $x$ with $\max\{p_j(|x|), p_k(|x|)\} < e(n_2)$):
1. Compute $n$ and enumerate $T := B_{n-1} = B^{\le e(n-1)}$ by querying $B$ on all strings of length $\le e(n-1)$. Since $e(n-1) = \log_2 \log_2 e(n) \le \log_2 \log_2 (\max\{p_j(|x|), p_k(|x|)\})$, there are at most $2^{e(n-1)+1} \le 2 \log_2(\max\{p_j(|x|), p_k(|x|)\}) = O(\log |x|)$ strings to query.
2. For each fixed $i \in \{1, \dots, m\}$, simulate $M_i^{\mathrm{QBF} \oplus T}(0^{e(n)})$ to compute $Q_i(n)$, forming $F_{m+1}(n) = \bigcup_{i=1}^m Q_i(n)$. Since $m$ is a constant independent of $x$ and $e(n) \le \max\{p_j(|x|), p_k(|x|)\} = \mathrm{poly}(|x|)$, this takes time $\sum_{i=1}^m p_i(e(n)) = \mathrm{poly}(|x|)$.
3. Query the true oracle $B$ on every string in $F_{m+1}(n)$.
   - **If some $z \in F_{m+1}(n)$ lies in $B$:** Because $|B^{=e(n)}| \le 1$, we now know $B_n = T \cup \{z\}$ completely. Since $\max\{p_j(|x|), p_k(|x|)\} < e(n+1)$, $N_k^A(x) = N_k^{\mathrm{QBF} \oplus B_n}(x)$, so using $\mathrm{QBF}$ prefix search we compute and output the lexicographically first accepting path of $N_k^{\mathrm{QBF} \oplus B_n}(x)$.
   - **If $F_{m+1}(n) \cap B = \emptyset$:** Then $B^{=e(n)} \subseteq \{0, 1\}^{e(n)} \setminus F_{m+1}(n)$, and $P_{j, k}$ is invulnerable at stage $n$ for $S = \emptyset$ and for $S = B^{=e(n)}$. Proceed in two cases:
     - **Case 1:** Ask $\mathrm{QBF}$ whether $N_k^{\mathrm{QBF} \oplus T}(x)$ has an accepting path. If YES, use $\mathrm{QBF}$ prefix search to obtain its lexicographically first accepting path $p$, and simulate $N_k^A(x)$ along $p$. If $N_k^A(x)$ accepts along $p$, output $p$. Otherwise, $N_k^A(x)$ must diverge from $N_k^{\mathrm{QBF} \oplus T}(x)$ along $p$ by querying the unique string $z \in B^{=e(n)}$; setting $B_n := T \cup \{z\}$ yields $B^{\le e(n)}$ completely, and $\mathrm{QBF}$ prefix search prints $\min_{\mathrm{lex}}\mathrm{acc}_{N_k^{\mathrm{QBF} \oplus B_n}}(x)$.
     - **Case 2:** $N_k^{\mathrm{QBF} \oplus T}(x)$ rejects. Because $P_{j,k}$ is invulnerable at stage $n$ for $S = \emptyset$, we have $M_j^{\mathrm{QBF} \oplus T}(x) = N_k^{\mathrm{QBF} \oplus T}(x) = 0$. Since $x \in L = L(M_j^A)$, $M_j^A(x) = 1$, so the deterministic computation of $M_j^A(x)$ must diverge from $M_j^{\mathrm{QBF} \oplus T}(x)$ by querying the unique string $z \in B^{=e(n)}$. Thus $f$ discovers $z$, sets $B_n := T \cup \{z\}$, and prints $\min_{\mathrm{lex}}\mathrm{acc}_{N_k^{\mathrm{QBF} \oplus B_n}}(x)$ via $\mathrm{QBF}$ prefix search.

Hence $L \in (\mathrm{EASY}_\forall^\forall)^A$, proving `G = FALSE` (and therefore `A = C = E = F = G = FALSE`). $\square$

---

### 4.2 Theorem 4 — Oracle `O3a` (`TRUE: FGH`, `FALSE: ABCDE`)

**Theorem 4.** *There exists an oracle $A = S \oplus K$ relative to which $\Sigma_2^{\mathrm{E}, A} = \mathrm{E}^A$ (yielding `D = FALSE` and `E = FALSE`, hence `A = B = C = D = E = FALSE`) while $\mathrm{P}^A \neq \mathrm{UP}^A \cap \mathrm{coUP}^A$ (yielding `F = TRUE`, hence `G = H = TRUE`).*

**Proof.**
Let $S$ be chosen randomly as follows: independently for every $x \in \Sigma^*$ ($|x| = n$), sample $(b_x, w_x) \in \{0, 1\} \times \{0, 1\}^{4n}$ uniformly at random and place the uniquely decodable string
$$s(x, b_x, w_x) := 1^n 0 x b_x w_x \in S \qquad (|s(x, b, w)| = 6n + 2),$$
and no other strings in $S$.

Let $\{E_e\}_{e \ge 0}$ be a standard enumeration of $\Sigma_2$-alternating oracle Turing machines (making at most one $\exists\forall$-alternation). Denote by $|e|$ the bit-length of $\mathrm{bin}(e)$. Define $K$ deterministically from $S$ by recursion on $t = 1, 2, 3, \dots$: for every pair $(e, u) \in \mathbb{N} \times \Sigma^*$ satisfying $|e| + |u| \le \lfloor \log_2 t \rfloor$, define the uniquely decodable string
$$k(e, u, t) := 1^{|e|} 0 \mathrm{bin}(e) 1^{|u|} 0 u 1 0^{2t}$$
(note $|k(e, u, t)| = 2|e| + 2|u| + 3 + 2t > 2t > t$) and set
$$k(e, u, t) \in K \iff E_e^{S \oplus K^{< 2t}}(u) \text{ accepts within time } t.$$
Because a machine running for at most $t$ steps can only query strings of length $\le t < 2t$, and every $k(e', u', t')$ with $t' \ge t$ has length $> 2t' \ge 2t$, $K$ is completely well-defined with zero circularity.

**Claim 4.1 (`D = FALSE` and `E = FALSE` for every $S$):**
First, $\Sigma_2^{\mathrm{E}, A} = \mathrm{E}^A$: if $L \in \Sigma_2^{\mathrm{E}, A}$ is decided by $E_e^A$ in time $2^{c|u| + c}$, then given input $u$ of length $m$, set $t := \max\{2^{cm+c}, 2^{|e|+m}\} = 2^{O(m)}$. Then $|e| + |u| \le \log_2 t$ and $|k(e, u, t)| = O(t) = 2^{O(m)}$, so an $\mathrm{E}^A$ machine decides $u \in L$ by querying $k(e, u, t) \in K$.
1. *`D = FALSE`:* For any $B \in \mathrm{P}_\infty^A$, define $L_{\mathrm{ex}}(B) := \{\mathrm{bin}(m) : B^{=m} \neq \emptyset\}$ and $L_{\min}(B) := \{\langle \mathrm{bin}(m), \mathrm{bin}(i) \rangle : B^{=m} \neq \emptyset \text{ and } (\min_{\mathrm{lex}} B^{=m})[i] = 1\}$. On inputs of length $\ell = O(\log m)$, we have $m = 2^{O(\ell)}$, so deciding $\exists y \in \{0,1\}^m\ [y \in B \land y[i] = 1 \land \forall y' <_{\mathrm{lex}} y,\ y' \notin B]$ is a $\Sigma_2$ computation running in time $\mathrm{poly}(m) = 2^{O(\ell)}$. Hence $L_{\mathrm{ex}}(B), L_{\min}(B) \in \Sigma_2^{\mathrm{E}, A} = \mathrm{E}^A$. On input $0^M$, an $\mathrm{FP}^A$ printer invokes the $\mathrm{E}^A$ deciders on inputs of length $O(\log m)$ (time $2^{O(\log m)} = \mathrm{poly}(m)$) for each $m \le M$ and prints $\min_{\mathrm{lex}}(B^{=m})$ whenever $B^{=m} \neq \emptyset$, producing an infinite $\mathrm{P}^A$-printable subset of $B$. Thus `D = FALSE` (hence `A = B = C = FALSE`).
2. *`E = FALSE`:* Consider $L_0 := \{0^n : n \ge 0\} \in \mathrm{P}_\infty^A$ and any normalized NPM $N^A$ accepting $L_0$ with path-length polynomial $q(n)$. The language $L_{\mathrm{wit}}(N) := \{\langle \mathrm{bin}(n), \mathrm{bin}(i) \rangle : (\min_{\mathrm{lex}} \mathrm{acc}_{N^A}(0^n))[i] = 1\}$ lies in $\Sigma_2^{\mathrm{E}, A} = \mathrm{E}^A$ (since $q(n) = 2^{O(\log n)}$ and verifying paths takes $\mathrm{poly}(n) = 2^{O(\log n)}$). Querying this $\mathrm{E}^A$ decider for $i = 1, \dots, q(n)$ computes $\min_{\mathrm{lex}} \mathrm{acc}_{N^A}(0^n)$ in time $q(n) \cdot \mathrm{poly}(n) = \mathrm{poly}(n)$ for all $n$. Thus $L_0 \in (\mathrm{EASY}_\forall^\forall)^A$, so `E = FALSE`.

**Claim 4.2 (`F = TRUE` with probability $1$ over $S$):**
Define $L_S := \{x \in \Sigma^* : b_x = 1\}$. Because every $x \in \Sigma^n$ has a unique $(b_x, w_x)$ with $s(x, b_x, w_x) \in S$, $L_S \in \mathrm{UP}^A \cap \mathrm{coUP}^A \subseteq \mathrm{NP}^A \cap \mathrm{coNP}^A$. Fix any DPM $M_k^A$ running in time $N := n^k + k$ on inputs of length $n$.
- *Counting candidate tables $K^{\le N}$:* Any string $k(e, u, t) \in K^{\le N}$ satisfies $2t < N$ (so $1 \le t \le \lfloor N/2 \rfloor$) and $|e| + |u| \le \lfloor \log_2 t \rfloor \le \lfloor \log_2 N \rfloor$. For each fixed $t$, the number of pairs $(e, u)$ with $|e| + |u| = \ell$ is at most $(\ell + 1) 2^\ell$, so summing $\ell = 0, \dots, \lfloor \log_2 t \rfloor$ gives at most $(\lfloor \log_2 t \rfloor + 1) \cdot 2^{\lfloor \log_2 t \rfloor + 1} \le 2 t (\log_2 N + 1)$ pairs per $t$. Summing over $1 \le t \le \lfloor N/2 \rfloor$, the total number of valid $K$-slots of length $\le N$ is at most
  $$M_{\mathrm{slots}}(N) \le \frac{N}{2} \cdot N (\log_2 N + 1) \le N^2 \lceil \log_2 N \rceil \qquad (N \ge 4).$$
  Hence there are at most $2^{N^2 \lceil \log_2 N \rceil}$ possible truth tables $\widetilde{K}$ for $K^{\le N}$.
- *Adaptive reveal for fixed $\widetilde{K}$ and fixed $S^{\neq n}$:* Fix any candidate table $\widetilde{K}$ for $K^{\le N}$ and condition on all $(b_y, w_y)$ for $|y| \neq n$. Set $m := \lfloor 2^n / (N + 1) \rfloor$. Run $m$ adaptive rounds maintaining a set $U_r \subseteq \{0, 1\}^n$ of strings revealed through round $r$ (initially $U_0 = \emptyset$) and let $\mathcal{F}_r$ denote the $\sigma$-algebra generated by $S^{\neq n}$ and $\{(b_y, w_y) : y \in U_r\}$. In round $r \in \{1, \dots, m\}$, pick the lexicographically first $x_r \in \{0, 1\}^n \setminus U_{r-1}$ ($\mathcal{F}_{r-1}$-measurable); simulate $M_k^{S^{\neq n} \oplus \widetilde{K}}(x_r)$ answering queries $s(y, b, w)$ using the already-revealed $(b_y, w_y)$ for $y \in U_{r-1}$ and answering `0` for all $y \notin U_{r-1}$; let $T_r \subseteq \{0, 1\}^n \setminus U_{r-1}$ be the set of unrevealed strings $y$ queried at any $s(y, b, w)$ ($|T_r| \le N$), and let $\hat{b}_r \in \{0, 1\}$ be the simulated output (both $T_r$ and $\hat{b}_r$ are $\mathcal{F}_{r-1}$-measurable). Now reveal $(b_y, w_y)$ for all $y \in T_r \cup \{x_r\}$ and set $U_r := U_{r-1} \cup T_r \cup \{x_r\}$. Let $E_r$ be the bad event that some query $s(y, b, w)$ made during the simulated run with $y \in T_r$ had $w = w_y$, and define the target event $A_r := \{M_k^{S \oplus \widetilde{K}}(x_r) = b_{x_r}\}$ and the $\mathcal{F}_r$-measurable dominating event $B_r := E_r \cup \{\hat{b}_r = b_{x_r}\}$. On $\neg E_r$, every query $s(y, b, w)$ of the simulated run with $y \in T_r$ has $w \neq w_y$, so the true run $M_k^{S \oplus \widetilde{K}}(x_r)$ receives the exact same oracle answers as the simulated run and outputs $\hat{b}_r$; thus $A_r \cap \neg E_r \subseteq \{\hat{b}_r = b_{x_r}\}$, giving $A_r \subseteq B_r$. Because the simulated run makes at most $N$ queries and all $(b_y, w_y)$ for $y \in T_r \cup \{x_r\}$ are uniformly random and independent of $\mathcal{F}_{r-1}$, we have $\Pr[E_r \mid \mathcal{F}_{r-1}] \le N / 2^{4n}$ and $\Pr[\hat{b}_r = b_{x_r} \mid \mathcal{F}_{r-1}] = 1/2$. Hence for all sufficiently large $n$ (with $N / 2^{4n} \le 1/4$),
  $$\Pr[B_r \mid \mathcal{F}_{r-1}] \le \frac{N}{2^{4n}} + \frac{1}{2} \le \frac{3}{4}.$$
  Because $B_1, \dots, B_{r-1} \in \mathcal{F}_{r-1}$, telescoping across all $m$ rounds gives $\Pr[\bigcap_{r=1}^m A_r] \le \Pr[\bigcap_{r=1}^m B_r] = \prod_{r=1}^m \Pr[B_r \mid \bigcap_{j < r} B_j] \le (3/4)^m$. Taking a union bound over all $\le 2^{N^2 \lceil \log_2 N \rceil}$ tables $\widetilde{K}$ yields
  $$\Pr_S\big[\forall x \in \{0, 1\}^n,\ M_k^{S \oplus K}(x) = b_x\big] \le 2^{N^2 \lceil \log_2 N \rceil} \cdot \left(\frac{3}{4}\right)^{\lfloor 2^n / (N+1) \rfloor} \xrightarrow{n \to \infty} 0,$$
  because $N^2 \lceil \log_2 N \rceil = O(n^{2k} \log n) = o(2^n / n^k)$.

Therefore $\Pr_S[L(M_k^A) = L_S] \le \inf_n \Pr_S[\forall x \in \{0, 1\}^n,\ M_k^A(x) = b_x] = 0$ for every $k \ge 1$. By countable union over $k \ge 1$, with probability $1$ over $S$, $L_S \notin \mathrm{P}^A$, so `F = TRUE` (and `G = H = TRUE`). Choosing any $S$ in this probability-$1$ event yields `O3a`. $\square$

---

### 4.3 Theorem 5 — Oracle `O3b` (`TRUE: EFGH`, `FALSE: ABCD`)

**Theorem 5.** *There exists an oracle $A = S \oplus K$ relative to which every $B \in \mathrm{P}_\infty^A$ has an infinite $\mathrm{P}^A$-printable subset (`D = FALSE`, hence `A = B = C = D = FALSE`), while $(\mathrm{EASY}_\forall^\forall)^A = \mathrm{FINITE}$ (`E = TRUE`, hence `G = H = TRUE`) and $\mathrm{P}^A \neq \mathrm{UP}^A \cap \mathrm{coUP}^A$ (`F = TRUE`).*

**Proof.**
We construct $A = S \oplus K$ by finite-extension stages $s = 0, 1, 2, \dots$, maintaining a finite partial oracle $A_s = S_s \oplus K_s$ defined on $\{0, 1\}^{< T_s}$ (with $T_0 = 0, A_0 = \emptyset$). Define two uniquely decodable query formats:
- For $c \ge 2$, $x \in \{0, 1\}^n$ ($n \ge 3$), $b \in \{0, 1\}$, $w \in \{0, 1\}^{n^c}$:
  $$s(c, x, b, w) := 1^c 0 1^n 0 x b w \qquad (|s(c, x, b, w)| = c + 2n + n^c + 3 > n^c).$$
- For $e \ge 1$, $m \ge 1$, $0 \le i \le m$:
  $$q(e, m, i) := 1^e 0 1^m 0 1^i 0 0^{m - i + 2(m^e + e)},$$
  whose length $L_K(e, m) := |q(e, m, i)| = e + 2m + 3 + 2(m^e + e)$ is **uniform across all $i \in \{0, \dots, m\}$** and satisfies $L_K(e, m) > 2(m^e + e) > m^e + e + 1$ for all $e, m \ge 1$.

Call a finite partial oracle $A' = S' \oplus K'$ on $\{0, 1\}^{< T}$ **valid** if:
1. $S'$ contains only strings of the form $s(c, x, b, w)$ ($c \ge 2, |x| \ge 3, b \in \{0, 1\}, |w| = |x|^c$), and for every $(c, x)$ whose uniform query length $c + 2|x| + |x|^c + 3 < T$, $S'$ contains a **unique** pair $(b_{c, x}, w_{c, x})$.
2. $K'$ contains only strings of the form $q(e, m, i)$ ($e \ge 1, m \ge 1, 0 \le i \le m$), and whenever some $q(e, m, i) \in K'$, we have $L_K(e, m) < T$, $q(e, m, 0) \in K'$, and the string $y \in \{0, 1\}^m$ defined by $y[i] = 1 \iff q(e, m, i) \in K'$ ($1 \le i \le m$) satisfies $M_e^{A'}(y) = 1$ (well-founded because $M_e(y)$ only queries lengths $\le m^e + e < L_K(e, m) < T$).

Notice that any valid partial oracle $A'$ on $\{0, 1\}^{< T}$ can be extended to any larger cutoff $T' > T$ while remaining valid by setting $K = \emptyset$ on $[T, T')$ and choosing default $(0, 0^{|x'|^{c'}})$ for every new $(c', x')$. Conversely, because every $S$-block $\{s(c, x, b, w)\}$ has uniform length $c + 2|x| + |x|^c + 3$ and every $K$-block $\{q(e, m, i) : 0 \le i \le m\}$ has uniform length $L_K(e, m)$, truncating any valid partial (or total) oracle to $\{0, 1\}^{< L}$ includes each block either completely or not at all, and therefore preserves validity!

We execute three interleaved stage types for $s = 0, 1, 2, \dots$:
- **Stage $s = 3\langle e, r \rangle$ (Print requirement $P_{e, r}$, $e \ge 1, r \ge 1$):**
  Ask whether there exist $m \ge \max\{r, T_s\}$, $y \in \{0, 1\}^m$, and a valid extension $A' \supseteq A_s$ on $\{0, 1\}^{< m^e + e + 1}$ such that $M_e^{A'}(y) = 1$.
  - If YES, choose the lexicographically first such $(m, y, A')$, set $T_{s+1} := L_K(e, m) + 1$, and extend $A'$ to $\{0, 1\}^{< T_{s+1}}$ by putting default $(0, 0^{\dots})$ witnesses in $S$ and $K = \emptyset$ on $[m^e + e + 1, T_{s+1})$, *except* encoding $y$ via $q(e, m, 0) \in K$ and ($q(e, m, i) \in K \iff y[i] = 1$ for $1 \le i \le m$). Because $m^e + e + 1 < L_K(e, m)$, $A'$ never touches $q(e, m, \cdot)$, and $M_e^{A_{s+1}}(y) = M_e^{A'}(y) = 1$, so $A_{s+1}$ is valid.
  - If NO, set $A_{s+1} := A_s$ and $T_{s+1} := T_s$.

- **Stage $s = 3\langle j, k, r \rangle + 1$ (Hardness requirement $H_{j, k, r}$, $j, k, r \ge 1$):**
  Set $c := j + 2$. Let $n_0 \ge \max\{r, T_s, 3\}$ be the least integer such that $n^k + k + 1 < 2^{n^{j+2}}$ for all $n \ge n_0$. Ask whether there exist $n \ge n_0$, $x \in \{0, 1\}^n$, and a valid extension $A' \supseteq A_s$ on $\{0, 1\}^{< n^j + j + 1}$ such that $M_j^{A'}(x) = 1$.
  - If YES, choose the lexicographically first such $(n, x, A')$. For all $j \ge 1$ and $n \ge 3$, $n^j + j + 1 < 3 n^j \le n^{j+1} < n^{j+2} < |s(j+2, x, 0, 0^{n^{j+2}})|$, so block $(j+2, x)$ is strictly above $\mathrm{dom}(A')$. Set $T_{s+1} := \max\{n^k + k, |s(j+2, x, 0, 0^{n^{j+2}})|\} + 1$. Extend $A'$ to $[n^j + j + 1, T_{s+1})$ with $K = \emptyset$ and default $(0, 0^{\dots})$ for all $(c', x') \neq (j+2, x)$. Simulate $f_k(x)$ answering `0` to every query in block $(j+2, x)$; it makes at most $n^k + k$ queries and outputs a string $z$. Since $2^{n^{j+2}} > n^k + k + 1$, pick the lexicographically first $w \in \{0, 1\}^{n^{j+2}}$ such that $0w \neq z$ and $s(j+2, x, 0, w)$ was not queried by $f_k(x)$, and insert $s(j+2, x, 0, w) \in S_{s+1}$. Then $M_j^A(x) = M_j^{A'}(x) = 1$ and $f_k^A(x) = z \neq 0w$ are permanently frozen, and $A_{s+1}$ is valid.
  - If NO, set $A_{s+1} := A_s$ and $T_{s+1} := T_s$.

- **Stage $s = 3k + 2$ (`F = TRUE` requirement $F_k$, $k \ge 1$):**
  Pick the least $n \ge \max\{T_s, 3\}$ with $n^k + k < 2^{n^2}$. Set $T_{s+1} := \max\{n^k + k, |s(2, 0^n, 0, 0^{n^2})|\} + 1$. Extend $A_s$ to $[T_s, T_{s+1})$ with $K = \emptyset$ and default $(0, 0^{\dots})$ for all $(c', x') \neq (2, 0^n)$. Simulate $M_k(0^n)$ answering `0` to block $(2, 0^n)$; let $d \in \{0, 1\}$ be its output. Set $b := 1 - d$, pick the lexicographically first $w \in \{0, 1\}^{n^2}$ such that $s(2, 0^n, b, w)$ was not queried by $M_k(0^n)$, and insert $s(2, 0^n, b, w) \in S_{s+1}$.

Let $A := \bigcup_{s \ge 0} A_s$ (which is total since stages $F_k$ drive $T_s \to \infty$). Because every $S$-block and every $K$-block has uniform length, every prefix restriction $A^{< L}$ ($L \ge 0$) is valid!
1. **`D = FALSE`:** Let $B = L(M_e^A) \in \mathrm{P}_\infty^A$. Define $Q_e := \{y \in \{0, 1\}^m : q(e, m, 0) \in K \text{ and } \forall i \le m\ (y[i]=1 \iff q(e, m, i) \in K)\}$. By validity condition (2), $Q_e \subseteq B$. Because $L_K(e, m) = O(m^e)$ for fixed $e$, on input $0^M$ an $\mathrm{FP}^A$ printer loops over $m = 1, \dots, M$, checks $q(e, m, 0) \in K$, and if present reads $q(e, m, 1..m) \in K$ to print $y$ in total time $O(M^{e+2}) = \mathrm{poly}_e(M)$, so $Q_e$ is $\mathrm{P}^A$-printable. Finally, for every $r \ge 1$, at stage $s = 3\langle e, r \rangle$, since $B$ is infinite there exists $y \in B$ of length $m \ge \max\{r, T_s\}$ (note $T_s \le m < m^e + e + 1$), and $A' := A^{< m^e + e + 1}$ is a valid extension of $A_s$ with $M_e^{A'}(y) = 1$; thus stage $s$ succeeds and encodes a string of length $\ge r$ into $Q_e$. Hence $Q_e$ is infinite.
2. **`E = TRUE`:** Let $L = L(M_j^A) \in \mathrm{P}_\infty^A$. Define the normalized NPM $N_j^A$ with path-length $q(n) := n^{j+2} + 1 \ge n$: on input $x \in \Sigma^n$, if $n < 3$ accept on $0^{q(n)}$ iff $x \in L$; if $n \ge 3$, along path $b \cdot w \in \{0, 1\} \times \{0, 1\}^{n^{j+2}}$, accept iff $M_j^A(x) = 1$ and $s(j+2, x, b, w) \in S$. By validity condition (1), $L(N_j^A) = L$, and for $|x| \ge 3$ its unique accepting path is $b_{j+2, x} \cdot w_{j+2, x}$. For every $k, r \ge 1$, at stage $s = 3\langle j, k, r \rangle + 1$, since $L$ is infinite there exists $x \in L$ of length $n \ge n_0$ and $A' := A^{< n^j + j + 1}$ is a valid extension of $A_s$ with $M_j^{A'}(x) = 1$; thus stage $s$ succeeds and produces $x^* \in L$ with $|x^*| \ge r$ and $f_k^A(x^*) \notin \mathrm{acc}_{N_j^A}(x^*)$. Therefore $L \notin (\mathrm{EASY}_\forall^\forall)^A$.
3. **`F = TRUE`:** Define $L_b := \{x : |x| \ge 3 \text{ and } b_{2, x} = 1\} \in \mathrm{UP}^A \cap \mathrm{coUP}^A \subseteq \mathrm{NP}^A \cap \mathrm{coNP}^A$. Stage $F_k$ guarantees $M_k^A(0^n) \neq [0^n \in L_b]$ for every $k \ge 1$, so $L_b \notin \mathrm{P}^A$. $\square$

---

### 4.4 Theorem 6 — Oracle `O2a` (`TRUE: CDEFGH`, `FALSE: AB`)

**Theorem 6.** *There exists an oracle $A = S \oplus K$ relative to which $\mathrm{NP}^A$ is not $\mathrm{P}^A$-immune (`B = FALSE`, hence `A = FALSE`), while $\Sigma^* \notin \mathrm{EASY}_{\forall,\mathrm{io}}^{\forall, A}$ (`C = TRUE`, hence `D = E = G = H = TRUE`) and $\mathrm{P}^A \neq \mathrm{UP}^A \cap \mathrm{coUP}^A$ (`F = TRUE`).*

**Proof.**
Choose $S$ randomly exactly as in Theorem 4: independently for every $x \in \Sigma^*$ ($|x| = n$), choose uniformly $(b_x, w_x) \in \{0, 1\} \times \{0, 1\}^{4n}$ and put $s(x, b_x, w_x) := 1^n 0 x b_x w_x \in S$.

For each $j \ge 1$ and $x \in \Sigma^*$, define the uniquely decodable padded string
$$k(j, x) := 1^j 0 x 1 0^{2(|x|^j + j)}$$
(uniquely decodable: leading `1`s before first `0` give $j$, trailing `0`s after the last `1` give $2(|x|^j + j)$, the substring strictly between the first `0` and last `1` is $x$; its length satisfies $|k(j, x)| > 2(|x|^j + j) > |x|^j + j = p_j(|x|)$).

Define $K$ deterministically from $S$ by recursion on length $t = 1, 2, 3, \dots$, maintaining a set of currently unsatisfied requirements $\{R_{j, r} : j \ge 1, r \ge 1\}$ indexed by $s = \langle j, r \rangle \in \mathbb{N}_{\ge 0}$:
> At length $t \ge 1$, for every currently unsatisfied requirement $R_{j, r}$ such that $t \ge 2^{2^{\langle j, r \rangle}}$ and there exists $x \in \Sigma^*$ with $|x| \ge r$, $|k(j, x)| = t$, and $x \in L(N_j^{S \oplus K^{< t}})$: insert $k(j, x^*)$ into $K$ for the lexicographically first such $x^*$ (at length $t$) and mark $R_{j, r}$ **satisfied permanently**.

Because $|x|^j + j < |k(j, x)| = t$, $N_j^{S \oplus K}(x)$ only queries $S \oplus K^{< t}$, so $K$ is completely well-founded. Moreover, each $R_{j, r}$ adds at most one string to $K$ and only at length $t \ge 2^{2^{\langle j, r \rangle}}$; hence for every $N \ge 2$,
$$|K^{\le N}| \le M(N) := \lfloor \log_2 \log_2 N \rfloor + 1.$$

**Claim 6.1 (`B = FALSE` for every $S$):**
Let $L(N_j^A) \in \mathrm{NP}^A$ be infinite, and define $K_j := \{x \in \Sigma^* : k(j, x) \in K\}$. Since $|k(j, x)| = O(|x|^j)$ for fixed $j$, $K_j \in \mathrm{P}^A$, and by construction $K_j \subseteq L(N_j^A)$. For every $r \ge 1$, because $L(N_j^A)$ is infinite there exists $x \in L(N_j^A)$ with $|x| \ge r$ and $|k(j, x)| \ge 2^{2^{\langle j, r \rangle}}$; hence at or before length $t = |k(j, x)|$, requirement $R_{j, r}$ is satisfied and inserts some $k(j, x^*)$ with $|x^*| \ge r$ into $K$. Thus $K_j$ is an infinite $\mathrm{P}^A$ subset of $L(N_j^A)$, proving `B = FALSE` (hence `A = FALSE`).

**Claim 6.2 (`C = TRUE` with probability $1$ over $S$):**
Define the normalized NPM $N_*^A$ with path-length $q(n) := 4n + 1 \ge n$: on input $x \in \Sigma^n$, along path $b \cdot w \in \{0, 1\} \times \{0, 1\}^{4n}$, accept iff $s(x, b, w) \in S$. Clearly $L(N_*^A) = \Sigma^*$, and its unique accepting path on $x$ is $b_x \cdot w_x$.

Fix any $k \ge 1$, any $x \in \{0, 1\}^n$ (with $N := n^k + k \ge 2$ and $M := M(N)$), and condition on $b_x$ and on ALL $(b_y, w_y)$ for $y \neq x$, letting only $w_x \in \{0, 1\}^{4n}$ vary uniformly. In the true execution of $f_k^{S \oplus K}(x)$ (which makes at most $N$ oracle queries $q_1, \dots, q_L$, $L \le N$), let $I(w_x) \subseteq \{1, \dots, N\}$ be the set of indices $t \le L$ such that $q_t$ queries $K$, $q_t \in K$, and $q_t \notin \{q_1, \dots, q_{t-1}\}$ (first-time positive queries to $K$). Because $|K^{\le N}| \le M$, we always have $|I(w_x)| \le M$.

For each subset $I \subseteq \{1, \dots, N\}$ of size $|I| \le M$, define a deterministic simulation $\mathrm{Sim}(I)$ of $f_k(x)$ (independent of $w_x$!) maintaining a set $Y$ of $K$-queries previously answered `1` (initially $Y = \emptyset$):
- On query step $t$ to $S$ at string $q$: if $q = s(x, b, w)$ for some $(b, w)$, answer `0` and record $w$ in $Q_I$; otherwise answer using the fixed $S^{\setminus x}(q)$.
- On query step $t$ to $K$ at string $q$: if $q \in Y$, answer `1`; else if $t \in I$, insert $q$ into $Y$ and answer `1`; else answer `0`.
Let $z_I$ be the suffix of length $4n$ of the output of $\mathrm{Sim}(I)$ (or $0^{4n}$ if shorter). Note $|Q_I| \le N$.

*Induction check:* If $w_x \notin Q_{I(w_x)}$, then by induction on $t = 1, \dots, L$, $\mathrm{Sim}(I(w_x))$ reproduces the exact query transcript and answers of the true execution $f_k^{S \oplus K}(x)$: for $S$-queries to block $x$, $w \in Q_{I(w_x)} \implies w \neq w_x$, so both answer `0`; for repeat $K$-queries, $q_t \in Y \iff q_t \in K$ and $t \notin I(w_x)$; for fresh $K$-queries, $t \in I(w_x) \iff q_t \in K$. Therefore, if $f_k^{S \oplus K}(x) = b_x \cdot w_x$, then
$$w_x \in \bigcup_{|I| \le M} \big(Q_I \cup \{z_I\}\big).$$
The size of this union is at most $(N + 1) \sum_{i=0}^{M} \binom{N}{i} \le (N + 1)^{M + 1}$. Hence, unconditionally over $S$,
$$\Pr_S\big[f_k^{S \oplus K}(x) = b_x \cdot w_x\big] \le \frac{(N + 1)^{M + 1}}{2^{4n}}.$$
Since $(N + 1)^{M + 1} = (n^k + k + 1)^{\lfloor \log_2 \log_2(n^k + k) \rfloor + 2} = 2^{O(\log n \cdot \log\log n)} = 2^{o(n)}$, we have
$$\sum_{n=1}^{\infty} \sum_{x \in \{0, 1\}^n} \Pr_S\big[f_k^{S \oplus K}(x) = b_x \cdot w_x\big] \le \sum_{n=1}^{\infty} \frac{2^n \cdot (n^k + k + 1)^{\lfloor \log_2 \log_2(n^k + k) \rfloor + 2}}{2^{4n}} < \infty.$$
By the First Borel–Cantelli Lemma, for every $k \ge 1$, with probability $1$ over $S$, $f_k^A(x) \in \mathrm{acc}_{N_*^A}(x)$ holds for at most finitely many $x \in \Sigma^*$. By countable intersection over $k \ge 1$, `C = TRUE` (and `D = E = G = H = TRUE`) holds with probability $1$.

**Claim 6.3 (`F = TRUE` with probability $1$ over $S$):**
For $L_S = \{x : b_x = 1\} \in \mathrm{UP}^A \cap \mathrm{coUP}^A$, fix any DPM $M_k^A$ running in time $N = n^k + k$. Because $|K^{\le N}| \le M(N)$ and $|\{0, 1\}^{\le N}| < 2^{N+1}$, the number of possible sets $\widetilde{K} \subseteq \{0, 1\}^{\le N}$ of size $\le M(N)$ is at most $\sum_{i=0}^{M(N)} \binom{2^{N+1}}{i} \le \sum_{i=0}^{M(N)} 2^{(N+1)i} \le 2^{(N+1)M(N) + 1}$. Applying the exact same adaptive-reveal argument (with the $\mathcal{F}_r$-measurable dominating events $B_r := E_r \cup \{\hat{b}_r = b_{x_r}\} \supseteq A_r$) from Claim 4.2 gives
$$\Pr_S\big[\forall x \in \{0, 1\}^n,\ M_k^{S \oplus K}(x) = b_x\big] \le 2^{(N+1)M(N) + 1} \cdot \left(\frac{3}{4}\right)^{\lfloor 2^n / (N+1) \rfloor} \xrightarrow{n \to \infty} 0,$$
since $(N+1)M(N) = O(n^k \log\log n) = o(2^n / n^k)$. Hence $\Pr_S[L(M_k^A) = L_S] = 0$ for all $k$, so `F = TRUE` with probability $1$. Intersecting the probability-$1$ events of Claims 6.2 and 6.3 yields `O2a`. $\square$

---

### 4.5 Theorem 7 — Oracle `O2c` (`TRUE: EGH`, `FALSE: ABCDF`)

**Theorem 7.** *There exists an oracle $A = \mathrm{QBF} \oplus G$ relative to which $\mathrm{P}^A = \mathrm{NP}^A \cap \mathrm{coNP}^A$ (`F = FALSE`, hence `A = FALSE`), every $B \in \mathrm{P}_\infty^A$ has an infinite $\mathrm{P}^A$-printable subset (`D = FALSE`, hence `B = C = D = FALSE`), and $(\mathrm{EASY}_\forall^\forall)^A = \mathrm{FINITE}$ (`E = TRUE`, hence `G = H = TRUE`).*

*(Note: This strictly strengthens Fortnow–Rogers 1998's separation `G ⇏ F` to `E ⇏ F` while simultaneously witnessing `E ⇏ D`, `E ⇏ C`, `G ⇏ D`, `G ⇏ C` in a single generic world.)*

**Proof.**
For each $c \ge 2$, $x \in \{0, 1\}^n$ ($n \ge 3$), and $w \in \{0, 1\}^{n^c}$, define the uniquely decodable string
$$s(c, x, w) := 1^c 0 1^n 0 x w \qquad (|s(c, x, w)| = c + 2n + n^c + 2 > n^c).$$
Call the set $B_{c, x} := \{s(c, x, w) : w \in \{0, 1\}^{n^c}\}$ the *block* of $(c, x)$ (of size $2^{n^c}$). Define the forcing poset $\mathbb{P} = \mathcal{F}_{\ge 1}$: a condition $\sigma \in \mathbb{P}$ is a Boolean assignment to all strings of length $< T_\sigma$ (zero outside $\bigcup_{c, x} B_{c, x}$) such that for every block $B_{c, x}$ lying in $\{0, 1\}^{< T_\sigma}$, at least one string $s(c, x, w) \in B_{c, x}$ satisfies $\sigma(s(c, x, w)) = 1$. Ordering is extension ($\tau \supseteq \sigma$ means $T_\tau \ge T_\sigma$ and $\tau$ agrees with $\sigma$ on $\{0, 1\}^{< T_\sigma}$).

Let $G$ be a $\mathbb{P}$-generic oracle meeting the following three countable families of dense sets in $\mathbb{P}$ (constructed by standard stage-by-stage extension $\sigma_0 \subseteq \sigma_1 \subseteq \dots$ hitting one dense set per stage), and set $A := \mathrm{QBF} \oplus G$:

1. **Complementary-pair dense sets $D_{j, k}$ ($j, k \ge 1$) $\implies$ `F = FALSE`:**
   Define $\sigma \in D_{j, k}$ iff either (a) $\sigma$ forces $N_j^{\mathrm{QBF} \oplus G}(y) = N_k^{\mathrm{QBF} \oplus G}(y)$ for some $y \in \Sigma^*$ (with $\max\{p_j(|y|), p_k(|y|)\} < T_\sigma$), or (b) no extension $\tau \supseteq \sigma$ in $\mathbb{P}$ makes $N_j^{\mathrm{QBF} \oplus \tau}(y) = N_k^{\mathrm{QBF} \oplus \tau}(y)$ for any $y$. Clearly $D_{j, k}$ is dense in $\mathbb{P}$.

   Suppose $L(N_j^A) = \overline{L(N_k^A)}$. Because $G$ meets $D_{j, k}$, some prefix $\sigma \subset G$ satisfies (b). Let $p(n) := \max\{p_j(n), p_k(n)\} = n^{\max(j,k)} + \max(j,k) \ge 1$ (note $3 p(n)^2 \ge p(n)^2 + 2 p(n)$ for all $p(n) \ge 1$). We decide $y \in L(N_j^A)$ (on input $y$ of length $n$) in deterministic $\mathrm{poly}(n)$ time with oracle $\mathrm{QBF} \oplus G$ via the Blum–Impagliazzo hitting-set algorithm:
   - *Pre-query small blocks:* Initialize $Q_0$ by querying the true oracle $G$ on all strings of length $< T_\sigma$ ($O(1)$ queries) AND on every block $B_{c, x}$ ($c \ge 2, |x| \ge 3$) whose size satisfies $2^{|x|^c} \le 3 p(n)^2$. Because every string in $B_{c, x}$ has the same length $c + 2|x| + |x|^c + 2$, every block $B_{c, x}$ is either entirely contained in $Q_0$ or entirely disjoint from $Q_0$. Notice that $2^{|x|^c} \le 3 p(n)^2$ implies $|x|^c \le \log_2(3 p(n)^2)$, so $c \le \log_2 \log_2(3 p(n)^2)$ and $|x| \le \sqrt{\log_2(3 p(n)^2)}$; thus the total number of strings in all such blocks is at most
     $$\sum_{\substack{c \ge 2,\, m \ge 3 \\ 2^{m^c} \le 3 p(n)^2}} 2^m \cdot 2^{m^c} \le \big(\log_2 \log_2(3 p(n)^2)\big) \cdot \sqrt{\log_2(3 p(n)^2)} \cdot 2^{\sqrt{\log_2(3 p(n)^2)}} \cdot 3 p(n)^2 = O(p(n)^3) = \mathrm{poly}(n).$$
     Set $Q := Q_0$.
   - *Hitting-set loop (at most $p(n) + 1$ rounds):* At the start of round $r \in \{1, \dots, p(n) + 1\}$, at most $r - 1 \le p(n)$ prior rounds have each added at most $p(n)$ strings to $Q$, so $|Q \setminus Q_0| \le (r - 1) p(n) \le p(n)^2$. Ask $\mathrm{QBF}$ whether there exists an accepting path $\pi_r$ of $N_j(y)$ together with consistent query answers $G'|_{S_r}$ on its $\le p(n)$ oracle queries $S_r$ to $G$ such that (i) $G'|_{S_r}$ agrees with $G|_Q$ on $S_r \cap Q$, and (ii) $G'(q) = 0$ for every non-block string $q \in S_r \setminus \bigcup_{c \ge 2, |x| \ge 3} B_{c, x}$.
     - *Validity & `QBF`-checkability:* Every block $B_{c, x} \subseteq Q_0$ is completely determined in $Q_0 \subseteq Q$ (where $G \in \mathbb{P}$ already contains a `1`), and every block $B_{c, x}$ disjoint from $Q_0$ has size $> 3 p(n)^2 \ge p(n)^2 + 2 p(n) > p(n)^2 + p(n) \ge |(Q \setminus Q_0) \cup S_r|$, leaving at least one untouched string in $B_{c, x}$ that can be set to `1`. Moreover, both $G|_Q$ and $G'|_{S_r}$ answer `0` on every non-block string. Therefore ANY partial assignment $G'|_{S_r}$ satisfying (i) and (ii) extends to a valid oracle $G' \in \mathbb{P}$ extending $\sigma$ and agreeing with $G$ on $Q$! Thus deciding existence of $(\pi_r, G'|_{S_r})$ and finding the lexicographically first such pair via prefix search takes $\mathrm{poly}(n)$ time with $\mathrm{QBF}$.
     - If NO such $(\pi_r, G'|_{S_r})$ exists: since the true $G \in \mathbb{P}$ extends $\sigma$, agrees with $G|_Q$, and is `0` outside $\bigcup B_{c, x}$, $N_j^A(y)$ has no accepting path; halt and output `0`.
     - If YES: query the true oracle $G$ on all $\le p(n)$ strings in $S_r$ and add $S_r$ to $Q$. If $G$ agrees with $G'$ on $S_r$, then $\pi_r$ is a valid accepting path of $N_j^A(y)$; halt and output `1`. Otherwise continue to round $r + 1$.
   - *Termination in $\le p(n) + 1$ rounds:* Suppose $N_j^A(y) = 0$. Then $N_k^A(y) = 1$ via some true accepting path $\tau$ querying a set $T$ of at most $p(n)$ strings of $G$. At any round $r \le p(n) + 1$, we claim $S_r \cap (T \setminus Q) \neq \emptyset$: if instead $S_r \cap (T \setminus Q) = \emptyset$, then $G'|_{S_r}$ and $G|_T$ agree on $S_r \cap T \subseteq Q$ (and both agree with $G|_Q$ and assign `0` outside $\bigcup B_{c, x}$). Every block $B_{c, x} \subseteq Q_0$ already contains a `1` in $Q_0$, and every block $B_{c, x}$ disjoint from $Q_0$ has size $> 3 p(n)^2 \ge p(n)^2 + 2 p(n) \ge |(Q \setminus Q_0) \cup S_r \cup T|$, leaving at least one untouched string in $B_{c, x}$ that we may set to `1`. Setting all other non-block strings to `0` yields a valid oracle $G'' \in \mathbb{P}$ extending $\sigma$ in which both $\pi_r$ (for $N_j$) and $\tau$ (for $N_k$) accept — contradicting condition (b) of $D_{j, k}$! Hence every round queries at least one new element of $T \setminus Q$, so the loop terminates in at most $|T| + 1 \le p(n) + 1$ rounds.

   Thus $L(N_j^A) \in \mathrm{P}^A$, proving `F = FALSE` (and `A = FALSE`).

2. **Hardness dense sets $H_{j, k, r}$ ($j, k, r \ge 1$) $\implies$ `E = TRUE`:**
   For each $j \ge 1$, define the normalized NPM $\widehat{N}_j^A$ with path-length $q(n) := n^{j+2} \ge n$: on input $x \in \Sigma^n$, if $n < 3$ accept on $0^{q(n)}$ iff $M_j^A(x) = 1$; if $n \ge 3$, along path $w \in \{0, 1\}^{n^{j+2}}$, accept iff $M_j^A(x) = 1$ and $s(j+2, x, w) \in G$. Because every block $B_{j+2, x}$ in $G$ is nonempty, $L(\widehat{N}_j^A) = L(M_j^A)$.
   Define $\sigma \in H_{j, k, r}$ iff either (a) no extension $\tau \supseteq \sigma$ in $\mathbb{P}$ has a string $x$ of length $n \ge n_0(\sigma, j, k, r)$ (where $n_0 \ge \max\{r, T_\sigma, 3\}$ satisfies $n^k + k + 1 < 2^{n^{j+2}}$ for all $n \ge n_0$) with $M_j^{\mathrm{QBF} \oplus \tau}(x) = 1$, or (b) $\sigma$ already forces $M_j^{\mathrm{QBF} \oplus G}(x) = 1$ and $f_k^{\mathrm{QBF} \oplus G}(x) \notin \mathrm{acc}_{\widehat{N}_j^A}(x)$ for some $|x| \ge r$.
   - *Density:* Given $\sigma$, if (a) fails there exist $\tau \supseteq \sigma$ and $x \in \{0, 1\}^n$ ($n \ge n_0$) with $M_j^{\mathrm{QBF} \oplus \tau}(x) = 1$. Restrict $\tau$ to $\{0, 1\}^{< n^j + j + 1}$ (still valid in $\mathbb{P}$ and still forcing $M_j(x) = 1$). Because $n^j + j + 1 < n^{j+2} < |s(j+2, x, 0^{n^{j+2}})|$, block $B_{j+2, x}$ is strictly above $\mathrm{dom}(\tau)$. Extend $\tau$ to $T' := \max\{n^k + k, |s(j+2, x, 0^{n^{j+2}})|\} + 1$ with default `1` on $0^{\dots}$ in all other blocks, simulate $f_k(x)$ with block $B_{j+2, x}$ temporarily all `0` (getting output $z$ and $\le n^k + k$ queries), pick $w \in \{0, 1\}^{n^{j+2}}$ avoiding $z$ and all queries of $f_k(x)$, set $s(j+2, x, w) = 1$ and all other strings of $B_{j+2, x}$ to `0`. This $\tau' \in \mathbb{P}$ lies in $H_{j, k, r}$ (branch (b)).
   Since $G$ meets every $H_{j, k, r}$, every infinite $L(M_j^A) \in \mathrm{P}_\infty^A$ fails to lie in $(\mathrm{EASY}_\forall^\forall)^A$, so `E = TRUE` (and `G = H = TRUE`).

3. **Printable-subset dense sets $P_{e, r}$ ($e, r \ge 1$) $\implies$ `D = FALSE`:**
   For each $e \ge 1$, define a deterministic polynomial-time oracle printer $\Pi_e^A$ on input $0^M$: for each $n = 4, \dots, M$, set $m := \lfloor \log_2 \log_2 n \rfloor \ge 1$; read all of $G^{< m}$ (at most $2^m \le \log_2 n$ queries); using $\mathrm{QBF}$, ask whether there exist $y \in \{0, 1\}^n$ and a consistent table of $\le p_e(n)$ oracle query-answers for $M_e(y)$ such that:
   (i) every query of length $< m$ agrees with $G^{< m}$,
   (ii) every non-block query $q \notin \bigcup_{c \ge 2, |x| \ge 3} B_{c, x}$ is answered `0`,
   (iii) no block $B_{c, x}$ of length $\ge m$ has all $2^{|x|^c}$ of its strings answered `0` (checkable in `PSPACE` by grouping the $\le p_e(n)$ negative block-queries by $(c, x)$ and verifying that each group has strictly fewer than $2^{|x|^c}$ distinct strings, which holds automatically whenever $|x|^c > \log_2 p_e(n)$), and
   (iv) under these answers, $M_e^{\mathrm{QBF} \oplus \tau}(y) = 1$.
   If YES, use $\mathrm{QBF}$ prefix search to compute the lexicographically first such $y^* \in \{0, 1\}^n$, then test whether $M_e^A(y^*) = 1$ using the **true** oracle $A$, and output $y^*$ iff $M_e^A(y^*) = 1$.
   - Clearly $\Pi_e^A$ runs in time $\mathrm{poly}_e(M)$ and prints a subset $Q_e \subseteq L(M_e^A)$ (zero false positives by the final true-oracle check). Moreover, any query-answer table satisfying (i)–(iii) extends to a valid condition $\tau^* \in \mathbb{P}$ on $\{0, 1\}^{< p_e(n) + 1}$ agreeing with $G^{< m}$: set all non-block strings in $[m, p_e(n)]$ to `0`, and for each block $B_{c, x}$ in $[m, p_e(n)]$ copy the specified answers and, if none is `1`, set the lexicographically first string not answered `0` (which exists by (iii)) to `1` and all remaining untouched strings to `0`.
   - Define $\sigma \in P_{e, r}$ iff either (a) no extension $\tau \supseteq \sigma$ in $\mathbb{P}$ accepts any $y$ of length $n \ge \max\{r, 4, 2^{2^{T_\sigma}}\}$ in $M_e$, or (b) $\sigma$ forces $y^* \in Q_e$ for some $|y^*| \ge r$.
   - *Density:* Given $\sigma$, if (a) fails pick $\tau' \supseteq \sigma$ and $y' \in \{0, 1\}^n$ ($n \ge \max\{r, 4, 2^{2^{T_\sigma}}\}$) with $M_e^{\mathrm{QBF} \oplus \tau'}(y') = 1$. Let $m := \lfloor \log_2 \log_2 n \rfloor \ge \max\{1, T_\sigma\}$ (note $m < n \le p_e(n) < T_{\tau'}$) and let $\sigma_1 := \tau'^{< m} \supseteq \sigma$ (valid in $\mathbb{P}$ because every block has uniform length). Relative to $\sigma_1$, the query transcript of $M_e^{\mathrm{QBF} \oplus \tau'}(y')$ satisfies (i)–(iv), so $\Pi_e^A$ selects the lexicographically first $y^* \in \{0, 1\}^n$ admitting a table satisfying (i)–(iv), which extends as above to a valid condition $\tau^* \supseteq \sigma_1 \supseteq \sigma$ in $\mathbb{P}$ on $\{0, 1\}^{< p_e(n) + 1}$ forcing $M_e^{\mathrm{QBF} \oplus \tau^*}(y^*) = 1$ and $G^{< m} = \sigma_1$. Hence $\tau^* \in P_{e, r}$ permanently forces $y^* \in Q_e$.
   Because $G$ meets every $P_{e, r}$, every infinite $L(M_e^A) \in \mathrm{P}_\infty^A$ has an infinite $\mathrm{P}^A$-printable subset $Q_e$, proving `D = FALSE` (hence `B = C = D = FALSE`). $\square$

---

### 4.6 The Single Remaining Relativization Question (`C ⇏ F`) and Its Exact Four-Fold Barrier

With `{O1, O3a, O2a, O2c}`, **36 of the 37** non-entailed ordered pairs in the 8-class poset are separated. The sole remaining pair is **`(C, F)`**:
$$\Sigma^* \notin \mathrm{EASY}_{\forall,\mathrm{io}}^{\forall} \;\stackrel{?}{\Longrightarrow}\; \mathrm{P} \neq \mathrm{NP} \cap \mathrm{coNP},$$
equivalently, whether there exists an oracle $A$ with $\mathrm{P}^A = \mathrm{NP}^A \cap \mathrm{coNP}^A$ (`F = FALSE`) AND an almost-everywhere hard total NP search problem $N_*^A \in \mathrm{TFNP}^A$ (`C = TRUE`). We prove that **all four** standard oracle-construction paradigms for $\mathrm{P}^A = \mathrm{NP}^A \cap \mathrm{coNP}^A$ encounter exact, provable obstructions on `(C, F)`:

1. **Unique-witness (`UP ∩ coUP`) obstruction:** If $N_*^A$ is unambiguous ($|\mathrm{acc}_{N_*^A}(x)| = 1$ for all $x \in \Sigma^*$), then $L_{\mathrm{bit}} := \{\langle x, i \rangle : (\text{unique } w \in \mathrm{acc}_{N_*^A}(x))[i] = 1\} \in \mathrm{UP}^A \cap \mathrm{coUP}^A \subseteq \mathrm{NP}^A \cap \mathrm{coNP}^A$. Under `F = FALSE`, $L_{\mathrm{bit}} \in \mathrm{P}^A$, making $N_*^A$ trivially easy on every $x \in \Sigma^*$. Hence any `C = TRUE, F = FALSE` oracle must use **ambiguous (multi-witness)** total search schemes.
2. **Wide-spacing (`QBF ⊕ B`) obstruction:** If $A = \mathrm{QBF} \oplus B$ has infinitely many super-polynomial gaps $(a_m, b_m)$ with $B \cap \Sigma^{(a_m, b_m)} = \emptyset$ and $b_m \ge 2^{2^{a_m}}$, then for any normalized NPM $N_*^A$ (running in time $p(n)$) and any $x$ of length $n_m := 2^{a_m}$ (so $p(n_m) < b_m$ for large $m$), $N_*^A(x)$ queries only $B^{\le a_m}$ (at most $2^{a_m + 1} = 2 n_m$ strings). Reading all of $B^{\le a_m}$ in $O(n_m)$ queries and running $\mathrm{QBF}$ prefix search finds $\min_{\mathrm{lex}} \mathrm{acc}_{N_*^A}(x)$ in $\mathrm{FP}^A$ for infinitely many $x$, forcing `C = FALSE`.
3. **Cohen-generic & priority-injury obstruction:** Over any poset $\mathbb{P}$ of finite initial segments leaving future blocks free, the dense sets $D_{j, k}$ of Blum–Impagliazzo conflict infinitely often with a.e. hardness for every fixed $f_i$: the padded family $N_{j, r}^A(y) := [|y| \ge r \land f_i^A(y) \in \mathrm{acc}_{N_*^A}(y)]$, $N_{k, r}^A(y) := 1$ ($r = 1, 2, \dots$) is diagonalizable in $\mathbb{P}$ *only* by forcing $f_i^A(y) \in \mathrm{acc}_{N_*^A}(y)$ at some $|y| \ge r$. Prioritizing $D_{j, k}$ over $f_i$ causes infinite injury (forcing `C = FALSE`); prioritizing $f_i$ over $D_{j, k}$ forces infinitely many pairs $(N_{j, r}, N_{k, r})$ to remain undiagonalized even though they are non-complementary on $\mathbb{P}$.
4. **Restrained-forcing & Bennett–Gill–Tardos random-oracle barrier:** Attempting to enforce restraint $R_i$ ($\forall |x| \ge N_i,\ f_i^{\mathrm{QBF} \oplus G}(x) \notin G_x$) inside the forcing class $\mathcal{F}_s$ breaks Blum–Impagliazzo patching directly: for $f_1^G(x) := (\text{if } q_1 \in G \land q_2 \in G \text{ then } w_0 \text{ else } 0^{|x|^2})$, $G' \in \mathcal{F}_1$ ($q_1 = 1, q_2 = 0, w_0 \in G'_x$) and $G \in \mathcal{F}_1$ ($q_1 = 0, q_2 = 1, w_0 \notin G_x$) have disjoint query sets $S_r = \{q_1, \langle x, w_0 \rangle\}$ and $T = \{q_2\}$ whose union forces $f_1^{G''}(x) = w_0 \in G''_x$ in every extension $G''$. Conversely, choosing a random oracle $R$ (or random surjective function $H : \{0, 1\}^{4n} \to \{0, 1\}^n$) over $\mathrm{QBF}$ immediately yields `C = TRUE`, but establishing `F = FALSE` ($\mathrm{P}^{\mathrm{QBF} \oplus R} = \mathrm{NP}^{\mathrm{QBF} \oplus R} \cap \mathrm{coNP}^{\mathrm{QBF} \oplus R}$) is the classic open Bennett–Gill (1981) / Tardos (1989) problem for almost-everywhere complementary $d$-DNFs.

---

## 5. Part II (Complete Resolution of Open Question 2): Probabilistic Path-Finding Operators

### 5.1 Formal Definitions

Let $N$ be a normalized NPM with path-length polynomial $q(n) \ge n$. A *probabilistic polynomial-time transducer* (PPT) $F$ on input $x \in \Sigma^n$ samples $\rho \in \{0, 1\}^{r(n)}$ uniformly at random (for a polynomial $r(n)$) and outputs $F(x, \rho) \in \Sigma^* \cup \{\bot\}$ in deterministic time $\mathrm{poly}(n)$. Define its path-finding success probability on $x \in L(N)$ by
$$p_{F, N}(x) := \Pr_{\rho \in \{0, 1\}^{r(|x|)}}\big[F(x, \rho) \in \mathrm{acc}_N(x)\big].$$
A PPT $F$ is *Las Vegas* (zero-error, $\mathrm{ZPP}$-type) for $N$ if for every $x \in \Sigma^*$ and every $\rho \in \{0, 1\}^{r(|x|)}$, $F(x, \rho) \in \mathrm{acc}_N(x) \cup \{\bot\}$.

For any acceptance-threshold family $\mathcal{T}$ — specifically:
- $\mathrm{BPP}$: $p_{F, N}(x) \ge 2/3$;
- $\mathrm{RP}$: $p_{F, N}(x) \ge 1/2$;
- $\mathrm{ZPP}$: $F$ is Las Vegas for $N$ and $p_{F, N}(x) \ge 1/2$;
- $\mathrm{PPT}_{\ge 1/\mathrm{poly}}$: there exists a positive polynomial $p(n) \ge 1$ such that $p_{F, N}(x) \ge 1/p(|x|)$;
- $\mathrm{PPT}_{\ge 1 - 2^{-\mathrm{poly}}}$: for every polynomial $r(n) \ge 1$, there exists a PPT $F$ with $p_{F, N}(x) \ge 1 - 2^{-r(|x|)}$;
- $\Pr > 0$ (error-unbounded positive probability): $p_{F, N}(x) > 0$;
- $\Pr > 1/2$ (error-unbounded strict majority): $p_{F, N}(x) > 1/2$;

we define $\mathrm{EASY}_{\forall}^{\forall}(\mathcal{T})$, $\mathrm{EASY}_{\forall,\mathrm{io}}^{\forall}(\mathcal{T})$, $\mathrm{EASY}_{\forall}^{\exists}(\mathcal{T})$, and $\mathrm{EASY}_{\forall,\mathrm{io}}^{\exists}(\mathcal{T})$ verbatim as in HRW97 Definition 2.1, replacing "$f_N(x) \in \mathrm{acc}_N(x)$" with the corresponding threshold condition on $p_{F, N}(x)$ (with finite sets always included in the $\mathrm{io}$ classes).

---

### 5.2 Theorem 8 (Error-Bounded Collapse and Exact Threshold Amplification)

*For every quantifier pair $(Q, Q') \in \{(\forall, \forall), (\forall, \forall\text{-io}), (\exists, \forall), (\exists, \forall\text{-io})\}$:*
$$\mathrm{EASY}_{Q'}^{Q}(\mathrm{PPT}_{\ge 1 - 2^{-\mathrm{poly}}}) = \mathrm{EASY}_{Q'}^{Q}(\mathrm{ZPP}) = \mathrm{EASY}_{Q'}^{Q}(\mathrm{BPP}) = \mathrm{EASY}_{Q'}^{Q}(\mathrm{RP}) = \mathrm{EASY}_{Q'}^{Q}(\mathrm{PPT}_{\ge 1/\mathrm{poly}}).$$

**Proof.**
Clearly $\mathrm{PPT}_{\ge 1 - 2^{-\mathrm{poly}}} \subseteq \mathrm{BPP} \subseteq \mathrm{RP} \subseteq \mathrm{PPT}_{\ge 1/\mathrm{poly}}$ and $\mathrm{ZPP} \subseteq \mathrm{RP}$ (since $1 - 2^{-r(n)} \ge 2/3$ for $r(n) \ge 2$). Conversely, let $F$ be any PPT for a normalized NPM $N$ and let $p(n) \ge 1$ be a positive integer-valued polynomial such that $p_{F, N}(x) \ge 1/p(|x|)$ on a set $S \subseteq L(N)$ (where $S = L(N)$ for the always-quantifier, or $S$ is an infinite subset of $L(N)$ for the $\mathrm{io}$-quantifier). Given any target polynomial $r(n) \ge 2$, define the Las Vegas PPT $F'$ as follows: on input $x \in \Sigma^n$, execute $t(n) := r(n) \cdot p(n)$ independent trials $y_1, \dots, y_{t(n)}$ of $F(x)$; for each trial $j$, deterministically simulate $N(x)$ along path $y_j$ to check whether $y_j \in \mathrm{acc}_N(x)$; output the first $y_j \in \mathrm{acc}_N(x)$, or output $\bot$ if none accepts.
1. *Polynomial runtime & zero error:* $F'$ runs in worst-case polynomial time $t(n) \cdot (\mathrm{time}(F) + \mathrm{time}(N)) = \mathrm{poly}(n)$ and satisfies $F'(x, \rho') \in \mathrm{acc}_N(x) \cup \{\bot\}$ for every $x \in \Sigma^*$ and every random tape $\rho'$. (Note: bounded-time Las Vegas avoids non-termination on $x \notin S$ in the $\mathrm{io}$ classes.)
2. *Exact failure bound:* For every integer $m \ge 1$, we claim $(1 - 1/m)^m \le 1/2$. For $m = 1$, $(1 - 1)^1 = 0 \le 1/2$. For $m \ge 2$, Bernoulli's inequality gives
   $$\left(1 + \frac{1}{m - 1}\right)^m \ge 1 + \frac{m}{m - 1} = 2 + \frac{1}{m - 1} > 2,$$
   and taking reciprocals yields $(1 - 1/m)^m = \big(\frac{m-1}{m}\big)^m = \big(1 + \frac{1}{m-1}\big)^{-m} < 1/2$. Hence for every $x \in S$ ($n = |x|$),
   $$\Pr\big[F'(x) = \bot\big] = \big(1 - p_{F, N}(x)\big)^{r(n) p(n)} \le \left(1 - \frac{1}{p(n)}\right)^{p(n) \cdot r(n)} \le 2^{-r(n)},$$
   so $p_{F', N}(x) \ge 1 - 2^{-r(n)} \ge 2/3 \ge 1/2$ and $F'$ is simultaneously a $\mathrm{ZPP}$ and $\mathrm{PPT}_{\ge 1 - 2^{-\mathrm{poly}}}$ finder. This proves the complete chain of equalities. $\square$

*(Consequently, we write $\mathrm{EASY}_{Q'}^{Q}(\mathrm{BPP})$ unambiguously for all error-bounded classes.)*

---

### 5.3 Theorem 9 (Exact Characterizations of $\mathrm{EASY}_\forall^\exists(\mathrm{BPP})$ and $\mathrm{EASY}_{\forall,\mathrm{io}}^\exists(\mathrm{BPP})$)

1. **$\mathrm{EASY}_{\forall}^{\exists}(\mathrm{BPP}) = \mathrm{RP}$.**
2. **$\mathrm{EASY}_{\forall,\mathrm{io}}^{\exists}(\mathrm{BPP}) = \mathrm{FINITE} \cup \{L \in \mathrm{NP} : \exists \text{ PPT } R \text{ with } (\forall x \notin L,\ \Pr[R(x)=1]=0) \land (\exists^\infty x \in L,\ \Pr[R(x)=1] \ge 1/2)\}$.**
   In particular, $\mathrm{FINITE} \cup (\mathrm{NP} - \mathrm{RP\text{-}immune}) \subseteq \mathrm{EASY}_{\forall,\mathrm{io}}^{\exists}(\mathrm{BPP})$ (with equality whenever $R$ is required to satisfy the total $\mathrm{RP}$ promise $\Pr[R(x)=1] \in \{0\} \cup [1/2, 1]$ on all $x \in \Sigma^*$).

**Proof.**
**(1)** If $L \in \mathrm{EASY}_{\forall}^{\exists}(\mathrm{BPP})$, let $N$ be a normalized NPM with $L(N) = L$ and $F$ a PPT with $p_{F, N}(x) \ge 2/3$ for all $x \in L$. The probabilistic poly-time machine $R(x)$ that samples $y = F(x)$ and accepts iff $y \in \mathrm{acc}_N(x)$ satisfies $\Pr[R(x)=1] \ge 2/3 \ge 1/2$ for all $x \in L$ and $\Pr[R(x)=1] = 0$ for all $x \notin L$ (since $\mathrm{acc}_N(x) = \emptyset$); hence $L \in \mathrm{RP}$.
Conversely, if $L \in \mathrm{RP}$, let $R$ be an $\mathrm{RP}$ machine accepting $L$ using $r(n)$ random bits; by padding $n$ dummy unused random bits, let $q(n) := r(n) + n$ (a literal polynomial satisfying $q(n) \ge n$ and $q(n) \ge r(n)$). Define the normalized NPM $N$ with path-length $q(n)$ that on input $x \in \Sigma^n$ and path $\rho \in \{0, 1\}^{q(n)}$ accepts iff $R(x, \rho[0..r(n)-1]) = 1$. Then $L(N) = L$, and the PPT $F(x)$ that outputs a uniformly random $\rho \in \{0, 1\}^{q(|x|)}$ achieves $p_{F, N}(x) = \Pr[R(x)=1] \ge 1/2$ for all $x \in L$. By Theorem 8, $L \in \mathrm{EASY}_{\forall}^{\exists}(\mathrm{BPP})$.

**(2)** If $L \in \mathrm{EASY}_{\forall,\mathrm{io}}^{\exists}(\mathrm{BPP})$ is infinite, witnessed by $(N, F)$ with $L(N) = L$ and $p_{F, N}(x) \ge 2/3$ for infinitely many $x \in L$, the same verifier-filtered PPT $R(x) := [F(x) \in \mathrm{acc}_N(x)]$ satisfies $\Pr[R(x)=1] = 0$ for all $x \notin L$ and $\Pr[R(x)=1] \ge 2/3 \ge 1/2$ for infinitely many $x \in L$.
Conversely, given an infinite $L \in \mathrm{NP}$ (accepted by a normalized NPM $M_L$ of path-length $p_1(n) \ge n$) and a PPT $R$ (using $p_2(n)$ random bits) with $\forall x \notin L,\ \Pr[R(x)=1]=0$ and $\exists^\infty x \in L,\ \Pr[R(x)=1] \ge 1/2$, define the normalized disjoint-union NPM $N$ with polynomial path-length $q(n) := 1 + p_1(n) + p_2(n) \ge n$:
- along path $0 \cdot u$, accept iff the prefix $u[0..p_1(n)-1] \in \mathrm{acc}_{M_L}(x)$;
- along path $1 \cdot v$, accept iff $R(x, v[0..p_2(n)-1]) = 1$.
Because $\Pr[R(x)=1] = 0$ for all $x \notin L$, $N$ accepts no string outside $L$, so $L(N) = L$. The PPT $F(x)$ that samples $v \in \{0, 1\}^{q(|x|)-1}$ uniformly and outputs $1 \cdot v$ achieves $p_{F, N}(x) = \Pr[R(x)=1] \ge 1/2$ for infinitely many $x \in L$. By Theorem 8, $L \in \mathrm{EASY}_{\forall,\mathrm{io}}^{\exists}(\mathrm{BPP})$. Finally, if $L \in \mathrm{NP}$ has an infinite $\mathrm{RP}$ subset $R_0 \subseteq L$, any $\mathrm{RP}$ decider $R$ for $R_0$ satisfies both conditions, giving $\mathrm{FINITE} \cup (\mathrm{NP} - \mathrm{RP\text{-}immune}) \subseteq \mathrm{EASY}_{\forall,\mathrm{io}}^{\exists}(\mathrm{BPP})$. *(Note why equality requires the one-sided promise condition: on $x \in L$ outside the infinitely-often subset $S$, $p_{F, N}(x)$ may lie strictly in $(0, 1/2)$, violating the total $\mathrm{RP}$ promise while still never producing a false positive outside $L$.)* $\square$

---

### 5.4 Theorem 10 (Probabilistic Figure 2: Borodin–Demers, Theorem 1, and Printability)

1. **Probabilistic Borodin–Demers:** $\mathrm{NP} \cap \mathrm{coNP} \neq \mathrm{ZPP} \implies \Sigma^* \notin \mathrm{EASY}_{\forall}^{\forall}(\mathrm{BPP})$ (hence $\mathrm{P} \not\subseteq \mathrm{EASY}_{\forall}^{\forall}(\mathrm{BPP})$ and $\mathrm{RP} \not\subseteq \mathrm{EASY}_{\forall}^{\forall}(\mathrm{BPP})$).
2. **Probabilistic Theorem 1:**
   $$\mathrm{EASY}_{\forall,\mathrm{io}}^{\forall}(\mathrm{BPP}) \subseteq \mathrm{FINITE} \cup (\mathrm{NP} - \mathrm{P}) \iff \mathrm{EASY}_{\forall,\mathrm{io}}^{\forall}(\mathrm{BPP}) \subseteq \mathrm{FINITE} \cup (\mathrm{NP} - \mathrm{RP}) \iff \mathrm{EASY}_{\forall,\mathrm{io}}^{\forall}(\mathrm{BPP}) = \mathrm{FINITE} \iff \Sigma^* \notin \mathrm{EASY}_{\forall,\mathrm{io}}^{\forall}(\mathrm{BPP}).$$
3. **Probabilistic Printability (Analogs of Theorem 2):**
   - **(a)** $\mathrm{EASY}_{\forall,\mathrm{io}}^{\forall}(\mathrm{BPP}) \neq \mathrm{NP} \implies \exists B \in \mathrm{P}_\infty$ having no infinite $\mathrm{BPP}$-printable subset (i.e., no fixed infinite $Q \subseteq B$ for which a PPT $P$ satisfies $\forall M,\ \Pr[P(0^M) = Q^{\le M}] \ge 2/3$).
   - **(b)** $(\exists B \in \mathrm{P}_\infty \text{ having no i.o. } \mathrm{ZPP}\text{-sampleable witness sequence}) \implies \mathrm{EASY}_{\forall,\mathrm{io}}^{\forall}(\mathrm{BPP}) \neq \mathrm{NP}$ (where an i.o. $\mathrm{ZPP}$-sampleable witness sequence for $B$ is a PPT $G$ with $\forall n,\ \Pr[G(0^n) \in B^{=n} \cup \{\bot\}] = 1$ and $\exists^\infty n,\ \Pr[G(0^n) \in B^{=n}] \ge 2/3$). Moreover, if $|B^{=n}| \le 1$ for all $n$ **and** $G$ satisfies the total promise $\Pr[G(0^n) \in B^{=n}] \in \{0\} \cup [2/3, 1]$ for all $n$, then $Q := \{y \in B : \Pr[G(0^{|y|}) = y] \ge 2/3\}$ is an infinite $\mathrm{BPP}$-printable subset of $B$.

**Proof.**
**(1)** Assume $\Sigma^* \in \mathrm{EASY}_{\forall}^{\forall}(\mathrm{BPP}) = \mathrm{EASY}_{\forall}^{\forall}(\mathrm{ZPP})$ (Theorem 8), and let $L \in \mathrm{NP} \cap \mathrm{coNP}$ be witnessed by normalized NPMs $N_1$ ($L(N_1) = L$, length $p_1(n)$) and $N_2$ ($L(N_2) = \overline{L}$, length $p_2(n)$). Form the normalized disjoint-union NPM $N$ of polynomial length $1 + p_1(n) + p_2(n)$ accepting $0 \cdot u$ iff $u[0..p_1(n)-1] \in \mathrm{acc}_{N_1}(x)$ and $1 \cdot v$ iff $v[0..p_2(n)-1] \in \mathrm{acc}_{N_2}(x)$. Since $L \cup \overline{L} = \Sigma^*$, $L(N) = \Sigma^*$. Let $F$ be a Las Vegas PPT for $N$ with $p_{F, N}(x) \ge 2/3$ on all $x \in \Sigma^*$. On input $x$, run $F(x)$: if it outputs $0 \cdot u \in \mathrm{acc}_N(x)$, accept; if it outputs $1 \cdot v \in \mathrm{acc}_N(x)$, reject; if it outputs $\bot$, output $\bot$. Since $F$ never outputs a non-accepting path, this decides $L$ in $\mathrm{ZPP}$.

**(2)** Identical to Theorem 1: if $\Sigma^* \notin \mathrm{EASY}_{\forall,\mathrm{io}}^{\forall}(\mathrm{BPP})$ is witnessed by $N_*$ ($L(N_*) = \Sigma^*$, path-length $p_2(n)$), then for any infinite $L \in \mathrm{NP}$ (accepted by $M_L$, path-length $p_1(n)$), the product NPM $\widehat{N}$ accepts $L$, and any PPT $F$ finding accepting paths $u \cdot v \in \mathrm{acc}_{\widehat{N}}(x)$ with probability $\ge 2/3$ for infinitely many $x \in L$ immediately yields a PPT $G(x)$ taking the $p_2(|x|)$-bit suffix of $F(x)$ that succeeds on $N_*$ with probability $\ge 2/3$ for infinitely many $x \in \Sigma^*$, contradiction.

**(3a)** Suppose $L \in \mathrm{NP} - \mathrm{EASY}_{\forall,\mathrm{io}}^{\forall}(\mathrm{BPP})$ is infinite, witnessed by a normalized NPM $N$ ($L(N) = L$, path-length $q(n) \ge n$). Define the length-regular witness language $B := \{1^{|x|} 0 x w : w \in \mathrm{acc}_N(x)\} \in \mathrm{P}_\infty$ (note $|1^n 0 x w| = 2n + 1 + q(n) =: \ell(n)$ is strictly increasing in $n$). If $B$ contained an infinite $\mathrm{BPP}$-printable subset $Q \subseteq B$ printed by PPT $P$, then because each $x$ has at most $2^{q(|x|)}$ pairs in $B$, the projection $\pi(Q) := \{x : \exists w,\ 1^{|x|} 0 x w \in Q\} \subseteq L$ is infinite. The PPT $F(x)$ that runs $P(0^{\ell(|x|)})$ and outputs $w$ if some $1^{|x|} 0 x w$ appears in the output succeeds with probability $\ge 2/3$ for every $x \in \pi(Q)$, contradicting $L \notin \mathrm{EASY}_{\forall,\mathrm{io}}^{\forall}(\mathrm{BPP})$.

**(3b)** Given $B \in \mathrm{P}_\infty$, define $L := \{0^n : B^{=n} \neq \emptyset\} \in \mathrm{NP}$ and the normalized NPM $N$ ($q(n) = n$) of Theorem 2 accepting $y \in \Sigma^n$ iff $x = 0^n \land y \in B$. If $L \in \mathrm{EASY}_{\forall,\mathrm{io}}^{\forall}(\mathrm{BPP}) = \mathrm{EASY}_{\forall,\mathrm{io}}^{\forall}(\mathrm{ZPP})$, then a Las Vegas PPT $F$ for $N$ directly defines an i.o. $\mathrm{ZPP}$-sampleable witness sequence $G(0^n) := F(0^n)$ for $B$. If in addition $|B^{=n}| \le 1$ for every $n$ and $\Pr[G(0^n) \in B^{=n}] \in \{0\} \cup [2/3, 1]$ for every $n$, then $Q := \{y \in B : \Pr[G(0^{|y|}) = y] \ge 2/3\}$ is an infinite subset of $B$ that is $\mathrm{BPP}$-printable: on input $0^M$, set $t(M) := \lceil \log_2(3(M + 1)) \rceil$, and for each $n \in \{0, \dots, M\}$ execute $t(M)$ independent trials of $G(0^n)$, printing the unique $y \in B^{=n}$ if any trial returns $y \neq \bot$. Whenever $Q^{=n} = \emptyset$, $G(0^n) = \bot$ with probability $1$; whenever $Q^{=n} = \{y_n\}$, all $t(M)$ trials return $\bot$ with probability at most $(1/3)^{t(M)} \le 2^{-t(M)} \le \frac{1}{3(M + 1)}$. By a union bound over $n = 0, \dots, M$, the output equals $Q^{\le M}$ with probability at least $1 - (M + 1) \cdot \frac{1}{3(M + 1)} = 2/3$. *(Remark: Without both conditions — uniqueness $|B^{=n}| \le 1$ and the total promise excluding borderline probabilities in $(0, 2/3)$ — fixed-set $\mathrm{BPP}$-printability and randomized witness sampling diverge sharply.)* $\square$

---

### 5.5 Theorem 11 (Self-Contained Oracle Separation of Deterministic vs. Probabilistic `EASY`)

**Theorem 11.** *There exists an oracle $A$ relative to which*
$$(\mathrm{EASY}_{\forall}^{\exists})^A = \mathrm{P}^A \subsetneq \mathrm{RP}^A = (\mathrm{EASY}_{\forall}^{\exists}(\mathrm{BPP}))^A.$$

**Proof.**
By HRW97 Theorem 2.3(3) ($\mathrm{EASY}_{\forall}^{\exists} = \mathrm{P}$, relativizing) and Theorem 9(1) ($\mathrm{EASY}_{\forall}^{\exists}(\mathrm{BPP}) = \mathrm{RP}$, relativizing), it suffices to build an oracle $A$ with $\mathrm{P}^A \neq \mathrm{RP}^A$ (Rackoff 1982; we give a direct 10-line self-contained construction). Choose rapidly growing lengths $m_1 < m_2 < \dots$ such that $m_1 = 4$, $p_k(m_k) < 2^{m_k - 1}$, and $m_{k+1} > p_k(m_k)$ for all $k \ge 1$. Build $A$ only at lengths $m_k$ so that for every $k \ge 1$, either $|A^{=m_k}| = 0$ or $|A^{=m_k}| = 2^{m_k - 1}$. At stage $k \ge 1$:
- Simulate $M_k^{A_{k-1}}(0^{m_k})$ (with $A^{=m_k} = \emptyset$). It makes at most $p_k(m_k) < 2^{m_k - 1}$ queries of length $m_k$.
- If $M_k^{A_{k-1}}(0^{m_k}) = 1$: set $A^{=m_k} := \emptyset$ (so $0^{m_k} \notin L_A$).
- If $M_k^{A_{k-1}}(0^{m_k}) = 0$: let $U_k$ be the set of length-$m_k$ strings not queried by $M_k^{A_{k-1}}(0^{m_k})$; since $|U_k| \ge 2^{m_k} - p_k(m_k) > 2^{m_k - 1}$, let $A^{=m_k}$ consist of the lexicographically first $2^{m_k - 1}$ strings in $U_k$ (so $0^{m_k} \in L_A$ while $M_k^{A_k}(0^{m_k}) = 0$).

Since $m_{k+1} = 2^{m_k} > 2^{m_k - 1} > m_k^k + k = p_k(m_k)$ for all $k \ge 1$ (by induction: $k = 1$ gives $5 < 8$, $k = 2$ gives $258 < 32768$, and for $k \ge 2$ with $m_k \ge 16$, $m_k \ge 2^{k+2}$ implies $k \log_2 m_k + 1 \le m_k - 2$, so $m_k^k + k < 2 m_k^k \le 2^{m_k - 1}$), no later stage affects $M_k^A(0^{m_k})$. Thus $L_A := \{0^{m_k} : A^{=m_k} \neq \emptyset\} \notin \mathrm{P}^A$, whereas the PPT $R^A(x)$ that verifies $x = 0^{m_k}$ (in $O(|x|)$ time by iterating $a \mapsto 2^a$ from $4$), samples $w \in \{0, 1\}^{m_k}$ uniformly, and accepts iff $w \in A$ decides $L_A$ in $\mathrm{RP}^A$ (acceptance probability $1/2$ for $x \in L_A$, $0$ for $x \notin L_A$). $\square$

---

### 5.6 Theorem 12 (Error-Unbounded Path-Finding Operators — Complete Classification)

Let $\mathrm{EASY}_{Q'}^{Q}(\Pr > 0)$ and $\mathrm{EASY}_{Q'}^{Q}(\Pr > 1/2)$ denote the positive-probability and strict-majority whole-path classes (Section 5.1).

1. **Positive-probability collapse:** For all four quantifier pairs $(Q, Q')$,
   $$\mathrm{EASY}_{Q'}^{Q}(\Pr > 0) = \mathrm{NP}.$$
2. **Strict-majority whole-path collapse to $\mathrm{BPP}$:** For all four quantifier pairs $(Q, Q')$,
   $$\mathrm{EASY}_{Q'}^{Q}(\Pr > 1/2) = \mathrm{EASY}_{Q'}^{Q}(\mathrm{BPP}).$$
3. **Direct bitwise-majority failure on $\Sigma^* \in \mathrm{P}$:** For any normalized NPM $N$ (path-length $q(n)$) and $x \in L(N)$, let $\mathrm{Maj}_N(x) \in \{0, 1\}^{q(|x|)}$ be the string whose $i$-th bit is $1$ iff strictly more than half of the paths $w \in \mathrm{acc}_N(x)$ satisfy $w[i] = 1$. There exists a normalized NPM $N_{\mathrm{sph}}$ with $L(N_{\mathrm{sph}}) = \Sigma^*$ such that for every $x \in \Sigma^{\ge 1}$, $\mathrm{Maj}_{N_{\mathrm{sph}}}(x) \notin \mathrm{acc}_{N_{\mathrm{sph}}}(x)$.
4. **Oracle-assisted $\mathrm{FP}^{\mathrm{PP}}$ collapse:** If the path-finding operator is $\mathrm{FP}^{\mathrm{PP}}$ (or $\mathrm{FP}^{\mathrm{NP}}$), then for all four quantifier pairs $(Q, Q')$,
   $$\mathrm{EASY}_{Q'}^{Q}(\mathrm{FP}^{\mathrm{PP}}) = \mathrm{EASY}_{Q'}^{Q}(\mathrm{FP}^{\mathrm{NP}}) = \mathrm{NP}.$$

**Proof.**
**(1)** By definition every class is contained in $\mathrm{NP}$. Conversely, for any $L \in \mathrm{NP}$ and any normalized NPM $N$ accepting $L$ (path-length $q(n)$), the PPT $F(x)$ outputting a uniformly random $w \in \{0, 1\}^{q(|x|)}$ satisfies $p_{F, N}(x) = |\mathrm{acc}_N(x)| / 2^{q(|x|)} \ge 2^{-q(|x|)} > 0$ for every $x \in L$.

**(2)** The inclusion $\supseteq$ is immediate since $2/3 > 1/2$. For $\subseteq$, suppose a PPT $F$ achieves $p_{F, N}(x) > 1/2$ on a target set $S \subseteq L(N)$ (with NO uniform gap above $1/2$). Define $F_2(x)$: run two independent trials $y_1, y_2$ of $F(x)$, verify each deterministically using $N(x)$, and output the first $y_j \in \mathrm{acc}_N(x)$ (else $\bot$). Because $1 - p_{F, N}(x) < 1/2$ for every $x \in S$,
$$p_{F_2, N}(x) = 1 - \big(1 - p_{F, N}(x)\big)^2 > 1 - \left(\frac{1}{2}\right)^2 = \frac{3}{4} > \frac{2}{3}.$$
Thus $F_2$ witnesses membership in $\mathrm{EASY}_{Q'}^{Q}(\mathrm{BPP})$.

**(3)** Define the normalized NPM $N_{\mathrm{sph}}$ with path-length $q(n) := 2n + 1 \ge n$: on input $x \in \Sigma^n$ ($n \ge 1$), along path $w \in \{0, 1\}^{2n+1}$, accept iff the Hamming weight $|w|_1$ equals $n + 1$ (for $x = \varepsilon$, accept on $0$). Clearly $L(N_{\mathrm{sph}}) = \Sigma^*$. For every $x \in \Sigma^n$ ($n \ge 1$), $|\mathrm{acc}_{N_{\mathrm{sph}}}(x)| = \binom{2n+1}{n+1} > 0$, and for every coordinate $i \in \{1, \dots, 2n+1\}$, the number of accepting paths with $w[i] = 1$ is $\binom{2n}{n}$. By the exact identity
$$\frac{\binom{2n}{n}}{\binom{2n+1}{n+1}} = \frac{(2n)!}{n!\,n!} \cdot \frac{(n+1)!\,n!}{(2n+1)!} = \frac{n + 1}{2n + 1} > \frac{1}{2},$$
every coordinate has a strict majority of `1`s, so $\mathrm{Maj}_{N_{\mathrm{sph}}}(x) = 1^{2n+1}$. Yet $|1^{2n+1}|_1 = 2n + 1 \neq n + 1$ for all $n \ge 1$, so $\mathrm{Maj}_{N_{\mathrm{sph}}}(x) \notin \mathrm{acc}_{N_{\mathrm{sph}}}(x)$ for every $x \in \Sigma^{\ge 1}$.

**(4)** Given any $L \in \mathrm{NP}$ and any normalized NPM $N$ with $L(N) = L$ (path-length $q(n)$), compute $\min_{\mathrm{lex}} \mathrm{acc}_N(x)$ bit-by-bit in $q(n)$ adaptive prefix-search steps using an $\mathrm{NP}$ (hence $\mathrm{PP}$) oracle: given a prefix $p \in \{0, 1\}^{i-1}$ ($1 \le i \le q(n)$) known to extend to an accepting path, query whether $\exists w' \in \{0, 1\}^{q(n) - i}$ such that $p \cdot 0 \cdot w' \in \mathrm{acc}_N(x)$. To realize this query directly in $\mathrm{PP}$: set $K := 2^{q(n) - i}$ and consider the PPT with $2K$ equally likely random strings $b \cdot w' \in \{0, 1\} \times \{0, 1\}^{q(n) - i}$ that accepts on $0 \cdot w'$ iff $p \cdot 0 \cdot w' \in \mathrm{acc}_N(x)$ and always accepts on $1 \cdot w'$. If at least one valid suffix $w'$ exists, the number of accepting paths is at least $K + 1 > K = \frac{1}{2}(2K)$; if none exists, the number of accepting paths is exactly $K \not> \frac{1}{2}(2K)$. Setting bit $i$ to `0` if the `PP` query returns YES and `1` otherwise produces $\min_{\mathrm{lex}} \mathrm{acc}_N(x)$ for every $x \in L$ in $\mathrm{FP}^{\mathrm{PP}}$. $\square$
