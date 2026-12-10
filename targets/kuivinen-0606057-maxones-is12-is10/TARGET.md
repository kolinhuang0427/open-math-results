---
source: Fredrik Kuivinen, "Approximability of Bounded Occurrence Max Ones", arXiv:cs/0606057v1 [cs.CC] (13 Jun 2006) / Mathematical Foundations of Computer Science (MFCS) 2006, LNCS pp. 622–633, DOI:10.1007/11821069_54, konf.tex §4.4 (L913–922) and §6 Conclusions (L989–998)
status: reported
owner: "attack-340"
started: 2026-12-10
updated: 2026-12-10T13:55:00Z
identifiers:
  - arXiv:cs/0606057
  - doi:10.1007/11821069_54
  - bounded-occurrence-max-ones
  - is12-is10-delta-matroid
scout: scout-25
---

# Target: Complexity & Approximability of 2-Occurrence Weighted Max Ones for $IS_{12}^3$, $IS_{10}^3$, and Explicit $\Delta$-Matroid Relation $R$ (Kuivinen 2006)

## Exact Problem Statement

From Fredrik Kuivinen, *"Approximability of Bounded Occurrence Max Ones"*, `arXiv:cs/0606057v1` (`konf.tex`, §Conclusions L989–998 and §4.4 L913–922; published in *MFCS 2006*, LNCS pp. 622–633, `DOI:10.1007/11821069_54`):

> "Except for the $IS_{12}$ and $IS_{10}$ chains the open questions in the two occurrence case are certain constraint languages $\Gamma$ such that $\Gamma$ only contains $\Delta$-matroid relations and $\mathrm{Pol}(\Gamma) = \mathrm{Pol}(BR)$. It would be very interesting to find out the complexity of `W-Max Ones(\cdot)-2` for some of the classes of $\Delta$-matroid relations which have been proved to be tractable for `Csp(\cdot)-2` in \cite{fanout-limitations,delta-matroid,I97,TF05}. Instead of trying to classify the entire $IS_{12}$ or $IS_{10}$ chain one could start with $IS_{12}^3$ or $IS_{10}^3$."

And specifically from `konf.tex` L916–919:

> "There exists relations in $IS_{12}$ which are $\Delta$-matroid relations but for which we do not know of any polynomial time algorithm. One such relation is $R(x, y, z, w) \iff \mathrm{NAND}^3(y,z,w) \land \mathrm{NAND}^3(x,z,w) \land \mathrm{NAND}^2(x, y)$."

### Primary Definitions (`konf.tex` L171–243, Table `tab:bases` L500–544)

- **`W-Max Ones(\Gamma)-k`:** Given a finite Boolean constraint language $\Gamma$, an instance $(V, C, w)$ consists of Boolean variables $V$, constraints from $\Gamma$ applied to tuples of distinct variables such that each variable occurs at most $k$ times across all constraints in $C$, and nonnegative integer weights $w : V \to \mathbb{N}$. The goal is to find a satisfying assignment $s : V \to \{0,1\}$ maximizing $\sum_{v \in V} w(v) s(v)$.
- Here $k = 2$ (each variable occurs at most **twice**!), and the conservative case includes constant relations $c_0 = \{(0)\}$ and $c_1 = \{(1)\}$.
- **Plain bases (Table `tab:bases`, L507–510 & footnote L538–544):**
  - $N_m$ (also denoted $\mathrm{NAND}^m$): $\{0,1\}^m \setminus \{(1,\dots,1)\}$.
  - $\mathrm{EQ}^2 = \{(0,0), (1,1)\}$; $\mathrm{IMPL} = \{(0,0), (0,1), (1,1)\}$.
  - $IS_{12}^3$ has plain basis $\{\mathrm{EQ}^2, c_1, N_3\}$ (and $IS_{12}$ has plain basis $\{\mathrm{EQ}^2, c_1\} \cup \{N_m \mid m \in \mathbb{N}\}$).
  - $IS_{10}^3$ has plain basis $\{c_1, \mathrm{IMPL}, N_3\}$ (and $IS_{10}$ has plain basis $\{c_1, \mathrm{IMPL}\} \cup \{N_m \mid m \in \mathbb{N}\}$).
- **Explicit 4-ary $\Delta$-matroid relation $R$ (L918–919):**
  $$R(x, y, z, w) \iff N_3(y,z,w) \land N_3(x,z,w) \land N_2(x,y),$$
  i.e., $R \subseteq \{0,1\}^4$ forbids $(1,1,*,*)$, $(1,*,1,1)$, and $(*,1,1,1)$ (so $R$ has $16 - 4 - 2 - 2 + 2 = 10$? wait — compute directly: $(1,1,*,*)$ has 4 tuples; remaining with $x=1,y=0$: forbids $(1,0,1,1)$ (1 tuple); remaining with $x=0,y=1$: forbids $(0,1,1,1)$ (1 tuple); remaining with $x=0,y=0$: all 4 allowed; total $16 - 6 = 10$ tuples!).

### Concrete Open Goals

- **Goal A (explicit 4-ary relation $R$):** Classify the exact complexity and approximability of `W-Max Ones({c_0, c_1, R})-2` (and unweighted `Max Ones({R})-2`) — either give a polynomial-time exact algorithm (in `PO`) or prove `NP`-hardness / `APX`-hardness!
- **Goal B ($IS_{12}^3$ and $IS_{10}^3$):** Classify the complexity/approximability of `W-Max Ones(\Gamma)-2` for all finite conservative constraint languages $\Gamma$ with $IS_{12}^2 \subseteq \langle\Gamma\rangle \subseteq IS_{12}^3$ (equivalently $\mathrm{Pol}(\Gamma) = \mathrm{Pol}(IS_{12}^3)$) and for $\mathrm{Pol}(\Gamma) = \mathrm{Pol}(IS_{10}^3)$ — note specifically `W-Max Ones({c_0, c_1, EQ^2, N_3})-2` and `W-Max Ones({c_0, c_1, IMPL, N_3})-2` (wait: check whether `W-Max Ones({N_3, EQ^2})-2` reduces to `N_3` via variable merging since `EQ^2` uses 2 occurrences, leaving `N_3` already in `PO` by L920–922, whereas general finite $\Gamma \subseteq IS_{12}^3$ allows *pp-definable / 2-represented* relations like $R$!).

### Origin Year & P vs NP Connection

- **Origin year:** **2006** (`arXiv:cs/0606057v1`, Jun 2006; *MFCS 2006*, LNCS pp. 622–633).
- **Connection to P vs NP:** Bounded-occurrence Boolean `Max Ones` lies directly at the boundary between tractable combinatorial optimization ($\Delta$-matroid parity / `ILP-2` / matching) and `APX`-complete CSPs; pinning down `IS_{12}^3` and `IS_{10}^3` sharpens the fine-grained dichotomy separating `P` from `NP`-hard / `APX`-hard optimization problems.

## Gate 1 Novelty Verification (`2026-12-10T11:10:15Z`)

- `targets/` collision check: `OK` — no matching slug or arXiv ID `cs/0606057`.
- `tools/novelty_grep.py "0606057"`: `0` lines across `0/172` files.
- `tools/isitsolved_watch.py query "cs/0606057" --no-fail`: `counts={}`.
- `watch/snapshots/openai-math/tree.txt`: `0` hits.
- Web literature check (2006–2026): Checked Kuivinen's publication list and follow-ups on `Max Ones` / `VCSP` / `bounded occurrence Max Ones` / `IS_{12}` / `IS_{10}`. No classification of `W-Max Ones(\cdot)-2` for `IS_{12}^3`, `IS_{10}^3`, or the explicit relation $R$ found. (Gate 2 should check whether `Max Ones` with 2 occurrences on $\Delta$-matroids was classified by Dalmau–Ford 2003, Feder 2001, or subsequent 2007–2026 CSP dichotomy papers.)
- **Cached primary source:** `tools/.arxiv_cache/eprint/cs_0606057/konf.tex` (`arXiv:cs/0606057v1`, 13 Jun 2006; latin-1 encoded).
