---
title: "#EXPSPACE-completeness of binary-bound LTL k-tree-model counting"
source: "arXiv:1408.5752v2 (FSTTCS 2014; Acta Informatica 55(3):191-212, 2018, doi:10.1007/s00236-016-0284-z), arxiv.tex L431-434 & L519-521"
status: reported
reported_utc: 2026-12-29T15:13:00Z
owner: scout-4
updated: 2026-12-29T15:13:00Z
identifiers:
  - "arXiv:1408.5752v2"
  - "doi:10.1007/s00236-016-0284-z"
---

# `torfah-1408.5752-ltl-tree-count-expspace`

- **Source:** Hazem Torfah & Martin Zimmermann, *"The Complexity of Counting Models of Linear-time Temporal Logic"*, `arXiv:1408.5752v2` (submitted 2014-08-25, revised 2014-10-06; short version *FSTTCS 2014*; journal version *Acta Informatica* **55**(3):191–212, 2018, online 2016-11-17, `doi:10.1007/s00236-016-0284-z`, **12.3 yrs**).
- **Source archive SHA-256 (`tools/.arxiv_cache/eprint/1408.5752.src`):** `948475b996cb0f8d410e934c6907245069c365c75f53499167ff1b3bdf614bcc`.

## Verbatim Open Problem Statement

From `arxiv.tex:L431–434` (Theorem `\ref{binaryHardnessTree}`):
> `\begin{theorem} The following problem is $\sharpexpspaceprime$-hard and in $\sharptwoexptimeprime$: Given an LTL formula~$\varphi$ and a bound~$k$ (in binary), how many $k$-tree-models does $\varphi$ have?`
> `\label{binaryHardnessTree}`
> `\end{theorem}`

From `arxiv.tex:L519–521` (Section 5, *Discussion*):
> `We investigated the complexity of the model counting problem for specifications in Linear-time temporal logic. The word-model counting problems are $\sharpp$-complete (for unary bounds) respectively $\sharppspaceprime$-complete (for binary bounds) while the tree-model counting problems are $\sharpexptimeprime$-complete respectively $\sharpexpspaceprime$-hard and in $\sharptwoexptimeprime$, i.e., the exact complexity of the tree-model counting problem for binary bounds is open.`
>
> `The problem we face trying to lower the upper bound is that we cannot guess the complete tree-model in nondeterministic exponential space. To meet the space-requirements, we have to construct it step by step, as in the proof of the corresponding upper bound in the word case. However, the correctness of the on-the-fly model checking procedure described there relies on the fact that the model is an ultimately-periodic word. It is open whether the technique can be extended to tree-models. On the other hand, if we try to raise the lower bound, we have to encode doubly-exponential time Turing machines, which seems challenging using polynomially-sized LTL formulas.`

Relevant definitions (`arxiv.tex:L109–114, L140–142, L151`):
> `A $2^O$-labeled $2^I$-transition system $\mathcal S = (S,s_0,\tau,o)$ satisfies $\varphi$, if for every initial path $\pi$ the sequence $\sigma_{\pi}\colon i \mapsto o(\pi(i))$, where $o(s,e)= (o(s) \cup e)$, satisfies $\varphi$.`
> `A \emph{$k$-tree-model} of an LTL formula $\varphi$ over $\AP = I \cup O$ is a $2^O$-labeled~$2^I$-transition system that forms a tree (whose root is the initial state) of height $k$ with added back-edges from the leaves (for each leaf and direction, there is an edge to a state on the branch leading to the leaf) that satisfies $\varphi$.`
> `Fix $\AP = I \cup O$. For a formula $\varphi$ and $k\in \mathbb{\nats}$, the \emph{$k$-word} (\emph{$k$-tree}) \emph{counting problem} asks to compute the number of $k$-word-models ($k$-tree-models up to isomorphism) of $\varphi$ over $\AP$.`
> `A function~$f \colon \Sigma^* \rightarrow \nats$ is in $\sharppspaceprime$, if there is a nondeterministic polynomial \emph{space} Turing machine~$\mathcal M$ such that $f(w)$ is equal to the number of accepting runs of $\mathcal M$ on~$w$. $\sharpexptimeprime$, $\sharpexpspaceprime$, and $\sharptwoexptimeprime$ are defined by counting accepting runs of nondeterministic exponential time, exponential space, and doubly-exponential time machines.`

## Settlement

We prove the matching upper bound: **binary-bound $k$-tree-model counting for full LTL is in `#EXPSPACE` (`\sharpexpspaceprime`), hence `#EXPSPACE`-complete** (combining with `Theorem \ref{binaryHardnessTree}`). The proof is in [PROOF.md](PROOF.md) and verified by [verify.py](verify.py).

- **Scope & non-claims:**
  - Settles the binary-bound $k$-tree-model counting gap (`Theorem \ref{binaryHardnessTree}`, `arxiv.tex:L519–521`) for both exact height $k$ and height $\le k$, both fixed $\AP = I \cup O$ and input $\AP = I \cup O$, and full LTL ($\neg, \land, \lor, \to, \leftrightarrow, \next, \until, \mathcal{V}, \Diamond, \Box$).
  - Does **not** address the separate remark at `arxiv.tex:L524` on counting arbitrary transition systems of unary size $k$ (`#P`-hard, in `#PSPACE`).
  - Does **not** change the lower bound (`#EXPSPACE`-hard) or prove any separation between `#EXPSPACE` and `#2EXPTIME`.
  - Uses standard Vardi–Wolper generalized-to-standard Büchi automaton construction $\mathcal{A}_{\neg\varphi}$ (fully proved self-containedly in `PROOF.md`).

## Step-0 Novelty Receipt (`2026-12-23T00:15Z–00:20Z`)

- **Local `targets/` & `tools/novelty_grep.py`:** `0` dir-name hits, `0` `TARGET.md` content hits, `0/451` lines in `novelty_grep.py`.
- **`tools/isitsolved_watch.py query --no-fail`:** `1408.5752` `{}`; `counting models of LTL` `{}`; `tree-model counting` (unrelated graph/tree hits).
- **`CrossRef`:** `10.1007/s00236-016-0284-z` (*Acta Informatica* 55(3):191–212, 2018, online 2016-11-17, `c=4`); `10.1007/978-3-319-04921-2_29` (*LATA 2014*, earlier).
- **`OpenCitations v2`:** `10.1007/s00236-016-0284-z` `4/4` (`1807.08203`, `10.1007/978-3-319-96145-3_8`=`1905.13514`, `10.1007/978-3-319-68167-2_10`=`1803.08890`, `10.1007/s10703-022-00398-4`=`1807.08203`); `10.4230/LIPIcs.FSTTCS.2014.241` (note: corrected from initial typo `.445`).
- **`Semantic Scholar` (`200 OK` on DOI):** `7/7` citers (`2610.26187`, `1812.03923`, `1807.08203`, `1905.13514`, `1803.08890`, `1402.3452`, `phd/us/Fremont19`). All **6/6 arXiv citers** fetched via `tools/arxiv_fetch.py` and `.tex`-scanned — `0` improvements on the binary tree-model counting upper bound (`2610.26187:section_relatedwork.tex:L22` & `1812.03923:sections/relatedWork.tex:L42–48` only cite the 2014/2018 results).
- **`DataCite`:** `1408.5752` `0`, `s00236-016-0284-z` `0`; surfaced Hazem Torfah's 2019 Saarland dissertation `10.22028/d291-30079` (*Model counting for reactive systems*).
- **`Zenodo` / `HAL` / `Figshare` / `HuggingFace` / `HX` / `GitHub` / `arXiv API`:** `ZN` `0` (exact ID & title), `HAL` `0`, `FS` `0` (1 FP), `HF` `0`, `HX` `404`, `GH issues` `0`, `Palomar/GH repos` `1` FP (`helloy-word`), `arXiv` API confirmed `1408.5752v2` is latest (`2014-10-06`) and `0` follow-ups (`au:Torfah AND LTL` only `1803.09285`; `tree-models AND EXPSPACE` `0`; `model counting AND LTL AND EXPSPACE` `0`; `au:Zimmermann AND counting AND LTL` `0`).
- **`search_web`:** confirmed *Acta Informatica* 55(3):191–212 (2018) abstract still reports `#EXPSPACE`-hard and in `#2EXPTIME`; no paper closing the gap surfaced.
- **Honest residuals:** `OpenAlex` `429` (daily quota), `S2` `ARXIV:1408.5752` / `paper/search` `429`, `GH_issues2` `403`, `DBLP` PoW, `publikationen.sulb.uni-saarland.de` (`10.22028/d291-30079`, Torfah 2019 thesis) gated by `techaro.lol-anubis` PoW (`403`, not bypassed), paywalled *Acta Informatica* 2018 full PDF (abstract checked via `search_web`), `phd/us/Fremont19` (*Algorithmic Improvisation*, unrelated topic).
