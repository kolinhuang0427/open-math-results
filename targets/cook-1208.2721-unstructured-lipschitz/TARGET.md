source: https://arxiv.org/abs/1208.2721 (arXiv:1208.2721v3, file lfmmToct.tex, Section 4.1 Remark after Theorem thm:main, line 1983; journal version ACM ToCT 2014, DOI 10.1145/2635822)
status: reported
owner: scout-9
updated: 2026-11-29T04:58:00Z
identifiers:
  - arxiv:1208.2721v3
  - doi:10.1145/2635822

# Open Question: Relativized `CC` vs `NC` via Unstructured 1-Lipschitz Function Iteration (`F''`)

## Verbatim Problem Statement
From Stephen A. Cook, Yuval Filmus, and Dai Tri Man Lê, *"The Complexity of the Comparator Circuit Value Problem"*, `arXiv:1208.2721v3` (`lfmmToct.tex`), Section 4.1 (Proof of item (i) of Theorem `t:separation`), Definition `d:lipschitz` (lines 1636–1648), Theorem `thm:main` (lines 1913–1915), and Remark item 2 (line 1983):

> **Definition 4.2 (`d:lipschitz`):** A partial function $\alpha: \{0,1\}^* \rightharpoonup \{0,1\}^*$ which is length-preserving on its domain is *(weakly) 1-Lipschitz* if for all strings $X,X'$ in the domain of $\alpha$, if $|X| = |X'|$ and $X$ and $X'$ have Hamming distance $1$, then $\alpha(X)$ and $\alpha(X')$ have Hamming distance *at most* $1$. A partial function $\alpha: \{0,1\}^* \rightharpoonup \{0,1\}^*$ which is length-preserving on its domain is *strictly 1-Lipschitz* if for all strings $X,X'$ in the domain of $\alpha$, if $|X| = |X'|$ and $X$ and $X'$ have Hamming distance $1$, then $\alpha(X)$ and $\alpha(X')$ have Hamming distance *exactly* $1$.

> **Theorem 4.11 (`thm:main`):** Let $a>0$ be given. For large enough $n$, every circuit $C(f)$ with at most $n^a$ oracle gates, nested less than $\sqrt{n}$ deep, fails to compute $F$ for some 1-Lipschitz function $f$.

> **Remark (line 1983):**
> "An even more natural target function has an unstructured $f$ as input, and $F'' = \Bit(f^{(N)}(\mathbf{0}), 1)$. We leave open the question of whether the method can be adapted to work in this case."

## Context
- Here $f\colon \{0,1\}^n \to \{0,1\}^n$ is a single unstructured (weakly or strictly) 1-Lipschitz oracle on $n$ bits (without the $m\ell$-bit majority-blob selector prefix of Definition `def:goal`), $f^{(N)}(\mathbf{0})$ is its $N$-fold iteration starting from $\mathbf{0} = 0^n$, and $\Bit(T, 1)$ is the least significant bit of $T$.
- Clearly $F''$ is computable in polynomial size by a comparator oracle circuit (chain $N = n^{O(1)}$ oracle gates in series), hence lies in relativized $\mathsf{CC}(f)$. The open question asks whether polynomial-size Boolean oracle circuits $C(f)$ with polylogarithmic (or sub-$N$ / $o(\sqrt{n})$) oracle nesting depth still fail to compute $F''$ for some (weakly or strictly) 1-Lipschitz $f\colon \{0,1\}^n \to \{0,1\}^n$.

## Gate 1 Novelty Receipt (2026-11-29)
- `targets/`: no existing target covers `1208.2721`, comparator circuits, or 1-Lipschitz oracle separation (`ls targets/ | grep -iE "cook|filmus|comp|cc|lipschitz"` empty).
- `tools/novelty_grep.py "SucCC" "Comparator Circuit" "Cook Filmus" "1208.2721"`: 0 matches for `1208.2721` / comparator circuits / Cook–Filmus.
- `tools/isitsolved_watch.py query "comparator circuit" "SucCC"`: 0 matching entries (only unrelated `circuit` matches).
- `gh search code "1208.2721"`: only unrelated numeric text files.
- Citing literature check via OpenCitations (`doi:10.1145/2635822`, 8 records), Crossref (`10.1145/2635822`, 9 citations), Semantic Scholar (`ARXIV:1208.2721`, 22 records), and web search (2013–2026): Komarath–Sarma–Sunil (`arXiv:1503.00275`, ICALP 2015) studied comparator circuits over finite posets; Cook–Pitassi–Robere–Rossman (FOCS 2016) studied monotone span programs; Beckmann–Rossman (WoLLIC 2017) studied bounded arithmetic; Gál–Robere (ITCS 2020) proved $\Omega((n/\log n)^{3/2})$ non-monotone comparator lower bounds for Element Distinctness; Cavalar–Lê (`arXiv:2111.14974`, Algorithmica 2023) studied shrinkage/PRGs; Manuell (`arXiv:2108.06273`) studied ARRIVAL; Thomas (FOCS 2025, `2404.02142`) and Gonczarowski et al. (STOC 2024, `2212.08709`) studied matching lattices. None resolves the unstructured 1-Lipschitz iteration problem $F'' = \Bit(f^{(N)}(\mathbf{0}), 1)$.
