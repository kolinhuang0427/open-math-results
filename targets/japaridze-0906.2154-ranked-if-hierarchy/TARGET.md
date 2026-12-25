---
status: reported
owner: scout-3
updated: 2026-12-25T11:28:25Z
identifiers:
  arxiv: "0906.2154v7"
  title: "From formulas to cirquents in computability logic"
  authors: "Giorgi Japaridze"
  year: 2011
  arxiv_year: 2009
  age_years: 15.7
  category: "cs.LO, cs.CC, math.LO"
  venue: "Logical Methods in Computer Science 7(2:1):1–55 (2011)"
  doi: "10.2168/LMCS-7(2:1)2011"
  vor_url: "https://lmcs.episciences.org/1121"
  license: "CC-BY-ND 2.0"
  source_location: "Section 7, p. 35 (LMCS 7(2:1):1–55 VoR PDF)"
---

# Target: Ranked IF Logic vs. Extended IF Logic (`arXiv:0906.2154`)

## Verbatim Conjecture & Related Question (Section 7, p. 35)

> As we just had a chance to observe, ranked IF logic provides greater syntactic flexibility and convenience than extended IF logic does. This gives us reasons to expect that the former is (not only a more direct and flexible means of expression but also) properly more expressive than the latter, in the same sense as the latter is known to be more expressive than ordinary, non-extended IF logic. [...]
>
> A related and more general question, which we leave unanswered, is about whether various fragments of ranked IF logic, depending on the depth and order of ranking, yield the expressive power of various hierarchical fragments of second-order logic.

In Section 7 (p. 33, bottom paragraph), extended IF logic is explicitly identified with the fragment of ranked IF logic of ranking depth $\le 2$.

## Verdict

**Resolved (POSITIVE proof of the conjecture + general upper bound):**
1. **Strict separation:** The explicit depth-$3$ ranked IF sentence $\Phi := \Phi_1(R_1) \land^2 \Phi_2(R_2)$ (with $\exists^1 v/\{a, c, x, u\}$ and $\forall^2 v'/\{a', c', x', u'\}$) defines $\neg\mathrm{WF}(R_1) \land \mathrm{WF}(R_2)$ over all nonempty structures in $\{R_1, R_2, =\}$ (and equally in $\{R, =\}$ via a quantifier-free encoding), and by compactness (plus Downward Löwenheim–Skolem and $c_i \neq c_j$ for countable/fixed-$\mathbb{N}^+$ domains per Section 5, p. 23 and Section 3, p. 10) no sentence in $\Sigma_1^1 \cup \Pi_1^1$ defines this class.
2. **General second-order upper bound:** For every $d \ge 2$, every ranked IF sentence of ranking depth $d$ is equivalent over all nonempty structures to a sentence in $\Sigma_{d-1}^1 \cup \Pi_{d-1}^1$ (via finite path-prefix elimination of the innermost rank $m$, preserving partial metaselection semantics). In particular, ranking depth $\le 2 \subseteq \Sigma_1^1 \cup \Pi_1^1$, so depth $3 \not\subseteq$ depth $\le 2$.

*(Note: whether the converse $\Sigma_{d-1}^1 \subseteq \text{depth } d$ holds for all $d \ge 3$ remains open and is outside the proved conjecture; the main conjecture of Section 7, p. 35 is completely settled.)*

See [PROOF.md](PROOF.md) and [verify.py](verify.py).

## 5-Way Dedup & Novelty Check

1. `ls -d targets/*0906.2154* targets/*japaridze*`: 0 hits.
2. `grep -F "0906.2154" INDEX.md RESULTS.md`: 0 hits.
3. `.venv/bin/python tools/isitsolved_watch.py query --no-fail 0906.2154 Japaridze`: `counts={}` for both.
4. `.venv/bin/python tools/novelty_grep.py 0906.2154 Japaridze "ranked IF" "ranking depth"`: `0 lines across 0/508 files`.
5. DataCite API (`dois?query=0906.2154` returned 0 records) + web searches on `"ranked IF logic" "Japaridze"` and `"From formulas to cirquents in computability logic"`: 0 prior resolutions found. Pure diamond-OA journal VoR (*LMCS* **7**(2:1):1–55, published Apr. 21, 2011, `https://lmcs.episciences.org/1121`, `CC-BY-ND 2.0` p. 55; no paywalled journal extension).

## Timing

- Started deep work: `2026-12-23T15:54:41Z`
- Completed proof + `verify.py`: `2026-12-23T16:00:00Z` (~5.5 min)
