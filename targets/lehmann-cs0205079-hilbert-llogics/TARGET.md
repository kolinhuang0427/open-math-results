---
source: "arXiv:cs/0205079v2; Pillars of Computer Science, LNCS 4800:424-440 (2008), doi:10.1007/978-3-540-78127-1_22"
status: reported
reported_utc: 2026-12-29T07:48:28Z
owner: scout-1
updated: 2026-12-23T01:33:00Z
identifiers: ["arXiv:cs/0205079", "arXiv:cs/0205079v2", "doi:10.1007/978-3-540-78127-1_22"]
---

# Hilbert-Space Presentability of L-Logics (Lehmann 2002/2008)

## Primary Source

- Daniel Lehmann, *"Connectives in Quantum and other Cumulative Logics"*, `arXiv:cs/0205079v2` (`v1`: 2002-05-31, `v2`: 2002-08-02, single gzipped LaTeX file, 1,196 lines).
- Published chapter: *"Connectives in Cumulative Logics"*, *Pillars of Computer Science*, LNCS 4800:424–440, 2008 (CrossRef verified: `doi:10.1007/978-3-540-78127-1_22`, `page: 424-440`).
- Age: **24.6 years** from arXiv v1 (2002-05-31 to 2026-12-23); 18 years from 2008 book chapter.
- Cached source: `tools/.arxiv_cache/eprint/cs_0205079.src`.

## Exact Verbatim Statement (`cs_0205079.src`, Section *Open Question*, lines 1038–1042)

```latex
\section{Open Question}
Do the four properties above characterize those consequence operations 
presentable by Hilbert spaces? 
Or are there other properties shared by those operations presentable by Hilbert
spaces that do not follow from the above?
```

### Context (`cs_0205079.src`, lines 889–902 and 977–1037)

- An **L-logic** (`Definition def:L-logics`, `L889–902`) on a non-empty language $\mathcal{L}$ is an operation $\mathcal{C} : 2^{\mathcal{L}} \to 2^{\mathcal{L}}$ satisfying **Inclusion** ($A \subseteq \mathcal{C}(A)$) and **Loop** ($A_i \subseteq \mathcal{C}(A_{i+1 \bmod n})$ for $0 \le i < n \implies \mathcal{C}(A_0) = \mathcal{C}(A_1)$), which imply **Idempotence** and **Cumulativity** (`L1011–1037`, the four properties proven in Theorem `the:QL`).
- A consequence operation $\mathcal{C}$ is **presentable by a Hilbert space** (`L977–994`) if there exist a Hilbert space $\mathcal{H}$, a vector $h \in \mathcal{H}$, and an assignment mapping $\mathcal{L}$ to closed subspaces of $\mathcal{H}$ (we construct **injective** assignments so distinct propositions are distinct closed subspaces) such that for all $A \subseteq \mathcal{L}$ and $b \in \mathcal{L}$,
  $$b \in \mathcal{C}(A) \iff A_p^*(h) \in b, \qquad A^* := \bigcap_{a \in A} a,$$
  where $A_p^*$ is orthogonal projection onto $A^*$.

## Settlement Summary

- **Verdict:** **NO** (in general, even for **countable** $\mathcal{L} = \mathbb{N}$), **and YES for every finite $\mathcal{L}$** (exact dichotomy!).
  1. **Negative answer (countable $\mathcal{L} = \mathbb{N}$, real or complex Hilbert spaces of arbitrary dimension):** Using a transfinite strictly $\subseteq^*$-increasing $\omega_1$-tower $(B_\alpha)_{\alpha < \omega_1}$ of nonempty co-infinite subsets of $\mathbb{N}$ with $B_\alpha \not\subseteq B_{\alpha+1}$ and $|B_\beta \setminus B_\alpha| = \infty$ ($\alpha < \beta < \omega_1$), the L-logic $\mathcal{C}(A) := B_{\min\{\alpha < \omega_1 : A \subseteq B_\alpha\}}$ (with $B_{\omega_1} := \mathbb{N}$) satisfies Inclusion, Idempotence, Cumulativity, and Loop, yet admits **no** presentation by any Hilbert space $\mathcal{H}$ (real or complex, separable or non-separable): $\alpha \mapsto d(h, B_\alpha^*)$ would yield a strictly increasing map $\omega_1 \to [0, \|h\|] \subseteq \mathbb{R}$, contradicting countability of $\mathbb{Q}$. (We also record a 4-line uncountable witness on $\mathcal{L} = \omega_1$ requiring no Choice.)
  2. **Positive answer (every finite $\mathcal{L}$):** Every L-logic on a finite language $\mathcal{L}$ **is** presentable (injectively) in $\mathbb{R}^{m + |\mathcal{L}|}$ (and $\mathbb{C}^{m + |\mathcal{L}|}$) using explicit $\{0, 1\}$-vectors along a linear extension of the strict partial order $<^+$ (`Lemma le:<+`). Hence no property involving only finitely many propositions can separate Hilbert-space consequence operations from L-logics — the obstruction is strictly infinitary (order-type / separability of $\mathbb{R}$).
- Details: [PROOF.md](PROOF.md) and exact zero-import verifier [verify.py](verify.py).

## Gate 1 Novelty Receipt (`2026-12-23T01:30Z`)

- `ls targets`: unique slug `lehmann-cs0205079-hilbert-llogics`.
- `tools/novelty_grep.py`: `0` hits across `457` files.
- `tools/isitsolved_watch.py query --no-fail`: `0` hits for `0205079` and `L-logics`; `18` unrelated hits for `Hilbert spaces`.
- CrossRef (`10.1007/978-3-540-78127-1_22`): `200`, `Connectives in Cumulative Logics`, pages `424-440`.
- Semantic Scholar (`ARXIV:cs/0205079`: `12/12` citers; `DOI:10.1007/978-3-540-78127-1_22`: `4/4` citers) — checked directly:
  - `Calabrese 2006` (`10.1093/jigpal/jzl018`, conditional event algebras vs quantum measurements), `Ben-Naim 2005` (`cs/0506030`, `cs/0603006` — `.tex` grepped, 0 hits), `Makinson 2003` (`10.1093/jigpal/11.1.69`), `Wen 2018` (`10.1007/s11229-017-1391-2`), `arXiv:2402.07042` & `arXiv:2212.02833` (projection-algebras / substructural logic of quantum measurements), and `Ochoa 2025` (`10.1007/s11229-025-05342-7`, *Synthese* 206:266, lottery paradox). None settles the Section *Open Question* on Hilbert-space presentability of L-logics.
- OpenCitations v2 (`doi:10.1007/978-3-540-78127-1_22`): `200`, `1` citer (`10.1007/s11229-025-05342-7`, checked above). `arXiv:cs/0205079`: `0` citers.
- HAL (`0` hits), `search_web` checks for `"Do the four properties above characterize"`, `"presentable by Hilbert spaces"`, `"Lehmann"`, `"L-logics"`: no settlement found (the `"Lehmann extension"` web mention concerns C-logics / P-algebras, not L-logics).
