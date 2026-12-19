# Target: $\mathbf{AC}^0$ Comparing Cardinalities for Cycle Covers (`krajicek-scanlon-2000-ac0-cycles`)

- **source:** Miklós Ajtai (~1990, informal proposal) and Jan Krajíček & Thomas Scanlon (2000), *"Combinatorics with Definable Sets: Euler Characteristics and Grothendieck Rings"*, *Bulletin of Symbolic Logic* 6(3), pp. 311–330 (`doi:10.2307/421058`, cached PDF `tools/.ks_cache/greu12jun00.pdf`, Section 8, Problem 8.5, p. 16); also listed in J. Krajíček, *Open Problems* (Dec 2000, `https://www2.karlin.mff.cuni.cz/~krajicek/problemy.html#AC^0%20cardinality`).
- **status:** reported
- **owner:** attack-3
- **updated:** 2026-12-12T04:06:00Z
- **identifiers:** `krajicek-scanlon-2000-ac0-cycles`, `DOI:10.2307/421058`, `Problem 8.5`, `AC^0 cardinality`, `CC_1`, `Ajtai ~1990`

## Exact Primary-Source Statement

From Krajíček and Scanlon (2000), §8, pp. 15–16 (verified verbatim in `tools/.ks_cache/greu12jun00.pdf`):

A sequence of sets $\{X_n\}_{n<\omega}$ of subsets of $\{1,\dots,n\}^k$ is **$\mathbf{AC}^0$ definable** iff there exist a first-order language $L$ not containing the $k$-ary relation symbol $R$, $L$-structures $\mathcal{A}_n$ on universe $\{1,\dots,n\}$, and an $L \cup \{R\}$-sentence $\Phi$ such that $Y \in X_n \iff (\mathcal{A}_n, Y) \models \Phi$ (equivalently, computable by polynomial-size constant-depth Boolean circuits).

> "Sets $A$ and $B(k)$, for $k>0$ a fixed number, will be sets of graphs on $n$ vertices without loops. The set $A$ consists of directed graphs that are vertex-disjoint unions of directed cycles. The set $B(k)$ consists of undirected graphs that are vertex-disjoint unions of cycles, each cycle having one of $k$ colors. In particular, in graphs from $B(1)$ all cycles have the same color. Clearly all sets $A, B(k)$ are $\mathbf{AC}^0$ definable.
>
> **Problem 8.5.**
> 1. Is there an embedding of $B(1)$ into $A$ with $\mathbf{AC}^0$ definable graph?
> 2. Is there a bijection between $B(2)$ and $A$ with $\mathbf{AC}^0$ definable graph?
> 3. Is there an embedding of $A$ into $B(k)$, any $k>2$, with $\mathbf{AC}^0$ definable graph?"

*(Technical note recorded in Gate 1 probe: if directed 2-cycles are included in $A_n$ while undirected cycles have length $\ge 3$, then $|A_n| > |B(2)_n|$ for all $n \ge 2$; under the length $\ge 3$ directed-cycle convention matching Question 2, $|B(2)_n| = |A_n|$ identically for all $n$, while Questions 1 and 3 hold in cardinality asymptotically $|B(1)_n| \ll |A_n| \ll |B(k)_n|$ under either convention.)*

## Origin Year & Connection to P vs NP

- **Origin Year:** **1990 / 2000** (informally proposed by Miklós Ajtai ~1990; published by Krajíček–Scanlon in *Bull. Symbolic Logic* 6(3), 2000; 26–36 years open).
- **Connection to P vs NP / PH / Bounded Arithmetic:**
  - Problem 8.5 is the concrete unconditional $\mathbf{AC}^0$ testbed for the **Comparing Cardinalities ($\mathsf{CC}_1$) property** for circuit-definable sets: whether for every pair of depth-$d$ size-$S$ sets $A, B \subseteq \{0,1\}^n$, there exists an injection $f : A \hookrightarrow B$ (or $B \hookrightarrow A$) whose graph is in depth $d + O(1)$, size $S^{O(1)}$.
  - By **Toda's theorem** (Krajíček–Scanlon 2000, §8 p. 16), the general polynomial-size circuit version of $\mathsf{CC}_1$ fails (even with graphs in $\mathbf{PH}/\mathrm{poly}$) unless the **Polynomial Hierarchy $\mathbf{PH}$ collapses**. Problem 8.5 asks for an **unconditional** resolution at the $\mathbf{AC}^0$ / $I\Delta_0$ level, directly linked to Macintyre's $\Delta_0$-$\mathrm{PHP}$ problem and Grothendieck rings of bounded arithmetic.

## Candidate Resolution Summary (`PROOF.md` & `verify.py`)

Resolving **Problem 8.5 Parts (1) and (3) unconditionally in the affirmative (`YES`)** — overturning Krajíček and Scanlon's explicit expectation (*"We would expect the answer in the negative for all three questions"*, p. 16) — via Foata canonical cycle encodings with $\mathbf{FO}(<)$-computable inverses paired with a 2-stage disjoint random-translate construction built into the non-uniform $\mathbf{AC}^0$ structures $\mathcal{A}_n$:
- **Theorem 1 (Problem 8.5(1) = `YES`):** $\mathbf{AC}^0$-definable injection $f_1 : B(1)_n \hookrightarrow A(\ge 3)_n \subseteq A(\ge 2)_n$ for every $n \ge 1$ (and identically $B(1)_n^{\mathrm{ns}} \hookrightarrow A(\ge 3)_n^{\mathrm{ns}} \subseteq A(\ge 2)_n^{\mathrm{ns}}$ under the non-spanning convention), with $\mathbf{FO}(L_1)$-computable inverse $f_1^{-1}$.
- **Theorem 2 (Problem 8.5(3) = `YES` for every $k \ge 3$):** $\mathbf{FO}(L_3)$-computable (hence $\mathbf{AC}^0$-definable-graph) injection $f_3 : A(\ge 3)_n \hookrightarrow B(3)_n \subseteq B(k)_n$ for every $n \ge 1$ and $k \ge 3$ (both spanning and non-spanning; and since the asymptotic construction embeds all of $S_n$ into spanning $B(3)_n$, also $A(\ge 2)_n \hookrightarrow B(k)_n$ for every $n$ with $|A(\ge 2)_n| \le |B(k)_n|$, e.g. all $n \ge 6$ spanning / $n \ge 7$ non-spanning for $k = 3$).
- **Proposition 3 & What Is NOT Established:** $\mathrm{Foata}_2^{-1} : \mathcal{W}_n \xrightarrow{\sim} B(2)_n$ and $\mathrm{Foata}^{-1} : \mathcal{W}_n \xrightarrow{\sim} A(\ge 3)_n$ yield a 2-step $\mathbf{FO}(<)$-computable span between $B(2)_n$ and $A(\ge 3)_n$, **but Problem 8.5(2) itself** (a direct 1-step $\mathbf{AC}^0$-definable bijection $B(2)_n \leftrightarrow A_n$, Ajtai ~1990) **remains open**.
- **Verification:** `.venv/bin/python -B -W error -u targets/krajicek-scanlon-2000-ac0-cycles/verify.py` exits `0` (`PASS`), pure `int`/`Fraction`, zero floats, zero true-division (`AST: []`).

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-12-04T09:25Z`–`2026-12-04T09:35Z`, re-verified `2026-12-12T03:46Z`:
  - `targets/*/TARGET.md` & `tools/novelty_grep.py` & `tools/isitsolved_watch.py`: `0` hits across 456 snapshots.
  - Literature check (`1990–2026`, incl. `"Krajicek" "Scanlon" "Foata"`, `"Problem 8.5"`, `"AC0 definable" "cycles"`, `doi:10.2307/421058`, Krajíček's `biblio.html` & `problemy.html`, Scanlon's `papers.html`): `0` prior resolutions of any part of Problem 8.5 found through Dec 2026.
  - **Flagged for Gate 2:** Check all forward citers of *Bull. Symbolic Logic* **6**(3):311–330 (2000) (`doi:10.2307/421058`) and Ajtai / Krajíček / Scanlon / Atserias / Müller / Garlík / Thapen / Jeřábek papers (2000–2026) on $\mathbf{AC}^0$ comparing cardinalities (`CC_1`), `PHP`, and cycle-cover embeddings!
