---
source: "arXiv:1011.3840v1 (Shiva Kintali, 'Realizable Paths and the NL vs L Problem', 16 Nov 2010; ECCC TR10-158), §4.1 Definition 4.1, §6 Corollary 6.3 & Theorem 6.1, §7 Theorem 7.1, §8 Open Problems Bullets 1 & 5"
status: reported
owner: scout-2
updated: 2026-12-12T06:58:00Z
identifiers:
  - "arXiv:1011.3840v1"
  - "ECCC:TR10-158"
  - "SGSLogCFL"
  - "SGUSTREAL"
  - "Avenhaus-Madlener (1984)"
  - "Free Group Subgroup Membership"
---

# $\mathbf{SGSLogCFL} = \mathbf{P}$ (`SGUSTREAL` is $\mathbf{P}$-Complete Even for $k = 2$, No $\epsilon$-Edges, Simple Bipartite Graphs)

## Verbatim Problem Statements

From `tools/.arxiv_cache/eprint/1011.3840v1.src` (`arXiv-RealPaths.tex`, lines 407–435, 677–679, 776–778, 837–839, 853, 861):

- **§4.1 Definition 4.1 (`defn:symgapreal`, L415–424):**
  > Let $\mathcal{A} = \{push,pop,\epsilon,\alpha_1,\alpha_2,\dots,\alpha_k\}$ be the set of alphabets. A **realizable string with symmetric gap** is a nonempty string of alphabets from $\mathcal{A}$, defined in the following recursive manner:
  > - for all $1 \leq i \leq k$, "$\alpha_i$" is a realizable string.
  > - for all $1 \leq i \leq k$, "${\alpha_i}\ \epsilon\ {\alpha_i}$" is a realizable string.
  > - if $S$ is a realizable string then so is "${\alpha_i}\ push\ S\ pop\ {\alpha_i}$", for all $1 \leq i \leq k$.
  > - if $S$ is a realizable string then so is "${\alpha_i}\ pop\ S\ push\ {\alpha_i}$", for all $1 \leq i \leq k$.
  > - for all $1 \leq i \leq k$, if "${\alpha_i}\ S_1\ {\alpha_i}$" and "${\alpha_i}\ S_2\ {\alpha_i}$" are realizable strings then so is "${\alpha_i}\ S_1\ {\alpha_i}\ S_2\ {\alpha_i}$".

- **§4.1 Problem & Class Boxes (L428–434):**
  > **Symmetric Gap Undirected ST-Realizability (`SGUSTREAL`)**: Given an undirected graph $\mathcal{G}(V,E)$ with vertices labeled from $\{\alpha_1,\alpha_2,\dots,\alpha_k\}$ and *symmetric* edge labels from $\{push,pop,\epsilon\}$ and two distinguished nodes $s$ and $t$, decide if $s$ and $t$ are *realizable with symmetric gap* in $\mathcal{G}$.
  >
  > **$\mathbf{SGSLogCFL}$** is the class of languages that are logspace reducible to `SGUSTREAL`.

- **Claimed Results Refuted (modulo standard complexity separations):**
  - **Corollary 6.3 (`cor:symmetric-square`, L677–679):** *"Let $\mathcal{G}$ be an instance of `SGUSTREAL`. $\mathcal{G}^*$ can be computed using $O(\log n)$ repeated applications of `SymmetricSquare`($\mathcal{G}$)."*
  - **Theorem 6.1 (`thm:parallel-log2n`, L776–778):** *"The algorithm `Connect` finds $\mathcal{G}^* = \langle \Upsilon^*, \mathcal{E}^* \rangle$ in parallel time $O(\log^2 n)$ using $n^4$ processors in the CREW PRAM model."* (Also §6.2 $O(\log^{3/2} n)$ and §6.3 $O(\log n \log\log n)$ EREW PRAM.)
  - **Theorem 7.1 (`thm:sgslogcfl-space-lognloglogn`, L837–839):** *"Let $\mathcal{G} = \langle \Upsilon, \mathcal{E} \rangle$ be an instance of `SGUSTREAL`. $\mathcal{G}^* = \langle \Upsilon^*, \mathcal{E}^* \rangle$ can be computed deterministically in $O(\log n \log\log n)$ space i.e., $\mathbf{SGSLogCFL} \in \mathrm{DSPACE}(\log n \log\log n)$."*

- **§8 Open Problems Resolved:**
  - **Bullet 1 (L853):** *"Is $\mathbf{SGSLogCFL} \in \mathbf{L}$? Less ambitiously, is $\mathbf{SGSLogCFL} \in \mathbf{SC}^2$?"*
  - **Bullet 5 (L861):** *"Is there a circuit characterization of $\mathbf{SGSLogCFL}$? What is the relationship between (i) $\mathbf{SGSLogCFL}$ and $\mathbf{NL}$? (ii) $\mathbf{SGSLogCFL}$ and $\mathbf{LogDCFL}$? (iii) $\mathbf{SGSLogCFL}$ and $\mathbf{DET}$?"*

## Note on `ECCC TR10-158` Revision 2 & Sibling Target

- In the companion revision `ECCC TR10-158` Rev. 2, Kintali later introduced a polynomial-length restriction `SGUSTREAL(POLY)` (walks of length $\le n = |V|$) to match `LogCFL`, yet `§6–7` (`Theorem 9.1` in Rev. 2) still invoke unbounded transitive-closure computation $\mathcal{G}^* = \langle \Upsilon^*, \mathcal{E}^* \rangle$ and claim $\mathrm{DSPACE}(\log n \log\log n)$.
- The sibling target `targets/kintali-1011.3840-positive-balanced-nl/` (reported `2026-11-29`) resolves only the **$k = 1$** slice (`1SLogCFL = L`, `1SGSLogCFL_walk = L`, and `NL`-completeness of the $\le n$-bounded §4.4 problems). It does **not** touch **$k \ge 2$**, `SGUSTREAL`, `SGSLogCFL`, `FGMP(F_2)`, or the refutation of `Theorem 7.1` / `Theorem 6.1` / `Corollary 6.3` / `§8` Bullet 5.

## Origin Year & Complexity-Theoretic Significance

- **Origin year:** November 2010 (`arXiv:1011.3840v1` / `ECCC TR10-158`; 16 years).
- **Main theorem:** `SGUSTREAL` is **$\mathbf{P}$-complete under deterministic logspace many-one reductions**, even restricted to **$k = 2$ vertex labels**, **no $\epsilon$-edges**, and **simple bipartite undirected graphs** (no self-loops, no parallel edges). Thus $\mathbf{SGSLogCFL} = \mathbf{P}$ unconditionally — revealing a sharp phase transition from $\mathbf{L}$ ($k = 1$) to $\mathbf{P}$ ($k = 2$), refuting `arXiv:1011.3840v1`'s `Corollary 6.3`, `Theorem 6.1`, `§6.2–6.3`, and `Theorem 7.1` unless $\mathbf{P} \subseteq \mathbf{NC}$ / $\mathbf{P} \subseteq \mathrm{DSPACE}(\log n \log\log n)$, and settling `§8` Bullets 1 & 5 cleanly ($\mathbf{SGSLogCFL} = \mathbf{P}$).
- **Proof technique:** Fully self-contained 1-page chain of explicit logspace reductions with zero external black boxes:
  $$\mathrm{MCVP} \le_{\mathrm{L}} \mathrm{FGMP}(F_r) \le_{\mathrm{L}} \mathrm{FGMP}(F_2) \le_{\mathrm{L}} \mathrm{SGUSTREAL}_{k=2,\text{no-}\epsilon,\text{bipartite}} \in \mathbf{P}.$$
  Soundness of $\mathrm{MCVP} \le_{\mathrm{L}} \mathrm{FGMP}(F_r)$ uses an explicit finite-set permutation action $\sigma : F_r \to \mathrm{Sym}(\Omega)$ (a complete departure from Nielsen reduction / Avenhaus–Madlener 1984); soundness of $\mathrm{FGMP}(F_2) \le_{\mathrm{L}} \mathrm{SGUSTREAL}_{k=2}$ uses the explicit deterministic right-coset graph $\mathcal{K}$ of $H \backslash F_2$.

## Gate 1 Novelty Receipt (`2026-12-12T03:33Z`)

- **`targets/` check:** Only `kintali-1011.3840-positive-balanced-nl` (strictly $k = 1$ / `1SLogCFL` / $\le n$-bounded §4.4 problems; zero overlap with $k \ge 2$ `SGUSTREAL`, `SGSLogCFL`, `FGMP(F_2)`, or `Theorem 7.1` refutation).
- **`tools/novelty_grep.py`:** `0` relevant hits across `632` watch files for `"SGUSTREAL"`, `"SGSLogCFL"`, `"free groupoid"`, `"Avenhaus"`, `"FGMP"`.
- **`tools/isitsolved_watch.py`:** `counts={}` on `"SGSLogCFL"`, `"SGUSTREAL"`, `"TR10-158"`, `"free groupoid"`. For `"1011.3840"`, the sole hit is `IIS-C-2303` (*"Section 8 of Realizable Paths and the NL vs L Problem (arXiv:1011.3840): proved"*, matching our Nov 29 sibling target `kintali-1011.3840-positive-balanced-nl`; Gate 2 to confirm directly).
- **Web literature check (`2010–2026`):** `0` papers resolving `SGSLogCFL = P`, proving `SGUSTREAL` is $\mathbf{P}$-complete for $k = 2$, or refuting `Theorem 7.1` / `Theorem 6.1` / `Corollary 6.3` of `arXiv:1011.3840v1`.
