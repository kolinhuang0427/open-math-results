---
status: reported
owner: scout-2
source: arXiv:1104.4427v1 (Acta Univ. Sapientiae, Informatica 3(1):5–34, 2011)
date: 2026-12-30
---

# Target: Necessary Condition for Lohmann (6-Root) Words

## Verbatim Open Statement
From Gerhard Lischke, *"Primitive words and roots of words"*, `arXiv:1104.4427v1` (*Acta Univ. Sapientiae, Informatica* **3**, 1 (2011), pp. 5–34), Definitions `d48`, `d51`, `d54`, Theorem `t55`, Theorem `t57`, and the open problem immediately following Theorem `t57`:

> **Definition 48 (`d48`).** For $p, q \in \Sigma^*$,
> $$p \otimes q =_{\mathrm{Df}} \{w_1 w_2 w_3 : w_1 w_3 \neq \varepsilon \wedge w_1 w_2 = p \wedge w_2 w_3 = q\},$$
> $p^{\otimes 0} =_{\mathrm{Df}} \{\varepsilon\}$, $p^{\otimes k+1} =_{\mathrm{Df}} \bigcup\{w \otimes p : w \in p^{\otimes k}\}$, $A \otimes B =_{\mathrm{Df}} \bigcup\{p \otimes q : p \in A \wedge q \in B\}$.
>
> **Definition 51 (`d51`).** For $u \in \Sigma^+$ (where $\mathrm{Pr}(v) = \{p : p \sqsubset v\}$ is the set of all strict prefixes of $v$, including $\varepsilon$):
> - `root(u)`: shortest $v$ s.t. $\exists n,\ u = v^n$;
> - `sroot(u)`: shortest $v$ s.t. $\exists n,\ u \in v^n \cdot \mathrm{Pr}(v)$;
> - `hroot(u)`: shortest $v$ s.t. $\exists n,\ u \in v^{\otimes n}$;
> - `ssroot(u)`: shortest $v$ s.t. $\exists n,\ u \in \{v^n\} \otimes \mathrm{Pr}(v)$;
> - `shroot(u)`: shortest $v$ s.t. $\exists n,\ u \in v^{\otimes n} \cdot \mathrm{Pr}(v)$;
> - `hhroot(u)`: shortest $v$ s.t. $\exists n,\ u \in v^{\otimes n} \otimes \mathrm{Pr}(v)$.
>
> **Definition 54 (`d54`).** A word $u \in \Sigma^+$ is called a **6-root word** (or **Lohmann word**) if $|\{\mathrm{root}(u), \mathrm{sroot}(u), \mathrm{hroot}(u), \mathrm{ssroot}(u), \mathrm{shroot}(u), \mathrm{hhroot}(u)\}| = 6$.
>
> **Theorem 57 (`t57`).** Let $v$ and $w$ be words such that $\varepsilon \sqsubset v \sqsubset w$, $wv \not\sqsubseteq p^l$ for some $p \sqsubset w$ and $l > 1$ and $k_1, k_2, k_3$ be natural numbers with $2 \le k_1 < k_2 < k_3 \le 2k_1$. Then $u = w^{k_1} v w^{k_2} v w^{k_1} v w^{k_3} v w^{k_3 - k_1}$ is a Lohmann word.
>
> **Open problem:** *It is still open whether the sufficient condition in the last theorem is also a necessary condition for Lohmann words.*

*(Note: our primary counterexample $u^*$ below also refutes **Theorem 55**'s claim that the lexicographically smallest 6-root word is `ababaabababaababaababababaabab` of length 30.)*

## Gate 1 Novelty Check (`2026-12-30`)
- `novelty_grep.py "1104.4427" "Lohmann word" "Lischke" "ssroot" "hhroot"`: `0` relevant hits (`Plischke` substring false positive only).
- `isitsolved_watch.py query "Lohmann word"`: `0` hits.
- Lischke's follow-up *RAIRO – Theoretical Informatics and Applications* **48**(3):267–280 (2014), *"Root clustering of words"* (`doi:10.1051/ita/2014009`, `CR=0`, `OCv2=0`, `S2=1` [self-citation G. Lischke 2014 *"Some distances and an unsolved problem"*]): abstract states only *"a sufficient condition for words to belong to the 6-cluster"*.
- `search_web`: `0` matches for `ababaababaababaabababaabab` or `ababaabababaababaababababaabab`.
- Disclosed residuals for Gate 2 (`@watch-3`): `task-1594` (arXiv `abs 1104.4427` + `gh` 1 hit text) was cancelled while stalled on lock/timeout; `S2` for `ARXIV:1104.4427` hit `HTTP 429` after returning 3 citers (`LuoZJ26`, `ThompsonSF25`, `HalavaHNS24`); paywalled *RAIRO* 48(3) and *22nd Theorietag* (2012) full texts unread!
