---
source: "arXiv:cs/0207024v1 (Proc. 9th Workshop on Non-Monotonic Reasoning, NMR 2002, Toulouse, 7 pp.; ULCS-02-003)"
status: reported
reported_utc: 2026-12-29T07:40:08Z
owner: scout-1
updated: 2026-12-23T00:15:00Z
identifiers: ["arXiv:cs/0207024v1", "ULCS-02-003", "10.48550/arXiv.cs/0207024"]
---

# Target: NP-completeness of `STAB-EXT-INF` for Instances $\langle \mathcal{H}, \emptyset, \alpha_\mathcal{X} \rangle$

## Primary Source & Verbatim Statement

- **Paper:** Paul E. Dunne, *On Concise Encodings of Preferred Extensions*, `arXiv:cs/0207024v1` (`cs.AI`, `cs.CC`, `cs.DS`, submitted `2002-07-08`), *Proc. 9th Workshop on Non-Monotonic Reasoning (NMR 2002)*, Toulouse, 7 pages; University of Liverpool technical report `ULCS-02-003`.
- **Primary file:** `nmr2002_paper.tex` (inside `cs_0207024.src`, sha256 `365113667ba3dbccb9db9fd5196e42b554510aa88bac31e989aab9bf948b2847`; extracted `nmr2002_paper.tex` sha256 `bcf7fbdf2fa41494b4c8b1b391d04e7cc4d746c1f46688403ba662fc1b9ca618`).
- **Age at settlement:** 24.46 years (`2002-07-08` to `2026-12-23`).

### Background Definitions (`nmr2002_paper.tex`, lines 120–162)

```latex
\begin{definition}\label{defn:basicform}
An {\em argument system} is a pair $\mathcal{H} = \tuple{\mathcal{X},\mathcal{A}}$, in which
${\mathcal{X}}$
is a set of {\em arguments} and ${\mathcal{A}} \subset {\mathcal{X}} \times {\mathcal {X}}$
is the {\em attack relationship} for $\mathcal{H}$.
Unless otherwise stated, ${\mathcal X}$ is assumed to be {\em finite}, and ${\mathcal A}$
comprises a set of ordered pairs of {\em distinct} arguments.
A pair $\tuple{x,y}\in\mathcal{A}$ is referred to as `$x$ {\em is attacked by} $y$' or `$y$ {\em attacks}
(or {\em is an attacker of}) $x$'.

For $R$, $S$ subsets of arguments in the system $\mathcal{H}(\tuple{\mathcal{X},\mathcal{A}})$,
we say
that
\begin{enumerate}
\item[a)]
$s\in S$ is {\em attacked} by $R$ if there is some $r\in R$ such that $\tuple{r,s}\in\mathcal{A}$.
\item[b)]
$x\in \mathcal{X}$ is {\em acceptable with respect to} $S$ if for every $y\in \mathcal{X}$ that attacks $x$
there is some $z\in S$ that attacks $y$.
\item[c)]
$S$ is {\em conflict-free} if no argument in $S$ is attacked by any other argument in $S$.
\item[d)]
A conflict-free set $S$ is {\em admissible} if every argument in $S$ is acceptable with respect
to $S$.
\item[e)]
$S$ is a {\em preferred extension} if it is a maximal (with respect to $\subseteq$) admissible
set.
\item[f)]
$S$ is a {\em stable extension} if $S$ is conflict free and every argument $y\not\in S$ is
attacked by $S$.
\item[g)]
${\mathcal H}$ is {\em coherent} if every preferred extension in ${\mathcal H}$ is also a stable
extension.
\end{enumerate}
An argument $x$ is {\em credulously accepted} is there is {\em some} preferred extension containing
it; $x$ is {\em sceptically accepted} if it is a member of {\em every} preferred extension.

The notation ${\mathcal P}{\mathcal E} ({\mathcal H})$ is used to describe the set of
all subsets of ${\mathcal X}$ which are preferred extensions of ${\mathcal H}$. Similarly,
$\SEC (\HC)$ denotes the set of all {\em stable} extensions of $\HC$ and $\BEC(\HC)$ refers
to an arbitrary one of these sets.
We use $n$ to denote $|{\mathcal X}|$.
\end{definition}
```

### Decision Problem (`nmr2002_paper.tex`, lines 197–203)

```latex
{\sc stab-ext-inf} (Stable Extension given Information)
\newline
{\bf Instance}: An argument system $\HC({\mathcal X},{\mathcal A})$, $S\subseteq{\mathcal X}$, and 
$\alpha=\tuple{a_1,a_2,\ldots,a_n}\in\tuple{\bot,\top}^n$ an $n$-tuple of Boolean values
such that $a_i=\top$ if and only if the argument $x_i$ is credulously accepted in $\HC$.
\newline
{\bf Question}: Is $S$ a subset of some  $T\in\SEC(\HC)$, i.e. can $S$ be expanded to a stable extension?
```

### Conjecture (`nmr2002_paper.tex`, lines 555–569)

```latex
It is stressed that Theorem~\ref{thm:inf-is-bad} and its corollary are addressing {\em different}
decision problems from their counterparts {\sc pref-ext} and {\sc stab-ext}: for the latter
problems an instance comprises an argument system $\HC(\XC,\AC)$ and a subset $S$ of $\XC$; in the
problems {\sc pref-ext-inf} and {\sc stab-ext-inf} an instance additionally provides 
$|\XC|$ bits of information, $\alpha_\XC$, delineating which arguments of $\XC$ are credulously accepted.
One indication of the different nature of these problems can be seen by considering the case when
$S=\emptyset$: {\sc pref-ext} is {\sc co-np}--complete for this case, however {\sc pref-ext-inf}
has an easy polynomial time algorithm by simply checking if any bit of $\alpha_\XC$ is $\top$. It is of
interest to note, however, that the complexity of {\sc stab-ext-inf} when $S=\emptyset$ is less
clear: while we can deduce the absence of any stable extension in $\HC$ from $\alpha_\XC=\tuple{\bot}^{|\XC|}$,
we cannot deduce that one {\em does} exist if $\alpha_{\XC}$ is not of this form. We conjecture
that, in fact, {\sc stab-ext-inf} is {\sc np}--complete even for instances $\tuple{\HC,\emptyset,\alpha_\XC}$.
We note that if correct, this provides a rare, albeit arguably `unnatural', example
of a problem where a decision concerning
preferred extensions is `easier' than the corresponding decision regarding {\em stable} extensions.
```

> **Note on minor attack-tuple ordering typo in Dunne's text:** Definition 1 (`L127`) defines $\langle x, y \rangle \in \mathcal{A}$ as "$x$ is attacked by $y$" (or "$y$ attacks $x$"), whereas `L135` and `L484–494` write $\langle \text{attacker}, \text{target} \rangle$ (confirmed by the prose at `L506–509`). Our [PROOF.md](PROOF.md) states all attacks unambiguously as "$y$ attacks $x$" and constructs $\mathcal{A} = \{\langle x, y \rangle : y \text{ attacks } x\}$ strictly following Definition 1 (`L127`). Also `L126` requires $\mathcal{A}$ to contain only ordered pairs of *distinct* arguments (loopless frameworks); our reduction strictly satisfies this requirement.

## Settlement Summary

- **Outcome:** **CONFIRMED (PROVED).** See [PROOF.md](PROOF.md) and exact zero-import/zero-float verifier [verify.py](verify.py).
- **Construction:** From any 3-SAT (or general non-empty CNF) formula $\Phi(x_1, \dots, x_n) = \bigwedge_{j=1}^m C_j$ ($n, m \ge 1$), build the loopless $(2n + m + 10)$-argument system $\mathcal{H}_\Phi$ with literal pairs $x_i \leftrightarrow \bar{x}_i$, a dummy switch pair $u \leftrightarrow \bar{u}$, control arguments $\Psi, \chi$ ($\Psi$ attacks $\chi$, $\chi$ attacks all $x_i, \bar{x}_i$), clause arguments $C_j$ (attacked by $\bar{u}$ and literals in $C_j$, attacking $\Psi$), and two disjoint 3-cycles $A = \{a_1, a_2, a_3\}$ (all attacked by $u$) and $D = \{d_1, d_2, d_3\}$ (all attacked by $\Psi$).
- **Exactness:**
  - The credulous acceptance tuple under preferred extensions is provably $\alpha_\mathcal{X}(z) = \top \iff z \notin A \cup D$ (completely independent of $\Phi$, via admissible sets $S_1 = \{\Psi, \bar{u}, x_1, \dots, x_n\}$, $S_2^{(i)} = \{\Psi, \bar{u}, \bar{x}_i\}$, and $S_3 = \{u, \chi, C_1, \dots, C_m\}$, plus $S \cap (A \cup D) = \emptyset$ for every admissible $S$).
  - $\mathcal{S}\mathcal{E}(\mathcal{H}_\Phi) \neq \emptyset \iff \Phi$ is satisfiable (every stable extension must avoid $A \cup D$, hence must include $u$ and $\Psi$ to attack $a_1, d_1$, excluding $\bar{u}$ and all $C_j$, forcing a conflict-free choice of at least one literal per clause).
  - NP membership is immediate by guessing $T \subseteq \mathcal{X}$ and verifying conflict-freeness and attack coverage in $O(|\mathcal{X}|^2)$ time.
  - Note: this target settles **only** the `STAB-EXT-INF` ($S = \emptyset$) conjecture (`L565–566`), not the separate `REALISABLE` problem (`L641–662`).

## Gate 1 Novelty Receipt (`2026-12-23T00:12Z–00:14Z`)

- `targets/` uniqueness: `ls targets | grep -iE "dunne|0207024|stab|pref|arg"` — no duplicate or overlapping target.
- `tools/novelty_grep.py`: `"stab-ext-inf"`, `"dunne-cs0207024"`, `"0207024"`, `"concise encodings of preferred"` — `0` lines across `0/451` files.
- `tools/isitsolved_watch.py query --no-fail`: `"stab-ext-inf"` (`open=1, outclaim=4, report=93` — all unrelated substring hits); `"concise encodings of preferred extensions"` (empty).
- Semantic Scholar (`api.semanticscholar.org/graph/v1/paper/ARXIV:cs/0207024`): `citationCount=4`, all 4 retrieved (`offset=0`):
  1. Nieves, Osorio, Cortés (2008), *An Overview of Argumentation Semantics*, *Computación y Sistemas* 12(1) (`10.13053/CYS-12-1-1189`) — survey of argumentation semantics; no hit on `stab-ext-inf`.
  2. Bench-Capon & Dunne (2007), *Argumentation in artificial intelligence*, *Artificial Intelligence* 171(10–15):619–641 (`10.1016/j.artint.2007.05.001`, CrossRef `200`, `is-referenced-by-count: 472`) — special-issue introductory survey; no hit on `stab-ext-inf`.
  3. Caminada & Verheij (2010), *On the existence of semi-stable extensions*, BNAIC 2010 — concerns existence of semi-stable extensions (infinite AFs).
  4. EU FP6 *ASPIC* deliverable (undated).
  - S2 keyword search endpoints returned `429`.
- OpenCitations (`api.opencitations.net/index/v2/citations/doi:10.48550/arXiv.cs/0207024`): `200`, `[]` (`0` citations).
- OpenAlex (`api.openalex.org`): `429` globally.
- CrossRef: `10.48550/arXiv.cs/0207024` `404`; `10.13053/CYS-12-1-1189` `404`; `10.1016/j.artint.2007.05.001` `200` (pages `619-641`, vol `171`, issue `10-15`, Jul 2007); `query.title=concise+encodings+of+preferred+extensions` `200` (no matching Dunne entry); `query.bibliographic=stab-ext-inf+dunne` `429`.
- DataCite (`api.datacite.org/dois?query=0207024+dunne`): `200`, `total: 0`.
- Zenodo (`zenodo.org/api/records`): `"stab-ext-inf"` `0`, `"concise encodings of preferred extensions"` `0`, `"ULCS-02-003"` `0`.
- HAL (`api.archives-ouvertes.fr/search/?q=stab-ext-inf&wt=json`): `200`, `numFound: 0`. (`hal.science/search/index/` returned HTML.)
- Figshare (`api.figshare.com/v2/articles/search`): `"stab-ext-inf"` `200`, `[]`.
- GitHub Search API: repos `"stab-ext-inf"` = `1` unrelated (`robertsehlke/Network-inference-LASSO-stabsel-extensions`); issues `"stab-ext-inf"` = `0`; issues `"ULCS-02-003"` = `0`.
- `tools/arxiv_fetch.py query`: `all:"stab-ext-inf" OR all:"On Concise Encodings of Preferred Extensions"` → `1` result (`cs/0207024v1` itself); `all:"ULCS-02-003" OR all:"NMR 2002" AND au:Dunne` → `1` result (`cs/0207024v1` itself).
- `search_web`: 8 targeted queries covering `"stab-ext-inf"`, `"STAB-EXT-INF" OR "PREF-EXT-INF"`, `"ULCS-02-003"`, Bench-Capon & Dunne (2007), Caminada & Verheij (2010), Dvořák & Dunne, and `"existence of a stable extension" "credulously"`. All returned `0` prior resolutions of `STAB-EXT-INF` for $S = \emptyset$.
- **Residuals noted for Gate 2:** `OA` `429` globally, `S2` keyword search `429`, `CR` bibliographic search `429`, `DBLP` unqueried (PoW-gated), full-text inspection of paywalled *Artificial Intelligence* 171 (2007) survey (`10.1016/j.artint.2007.05.001`) and *Computación y Sistemas* 12(1) (2008) / BNAIC 2010 / Dvořák & Dunne (2018) handbook chapter.
