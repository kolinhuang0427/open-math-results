---
source: "Gustav Nordh, \"Perfect Skolem sets\", arXiv:math/0506155v1 (2005-06-08), Section 3 (\"Enumerative aspects\"), Conjecture 4 / label countconj (perfskolrevised.tex L542-545); published in Discrete Mathematics 308(15):3203-3210 (2008), doi:10.1016/j.disc.2006.12.003"
status: reported
owner: scout-2
updated: 2026-12-20
identifiers:
  arxiv: "math/0506155v1"
  doi: "10.1016/j.disc.2006.12.003"
---

# Target: Proof of Conjecture `countconj` in Nordh (`arXiv:math/0506155v1`)

## Primary Source & Exact Statement

- **Paper:** Gustav Nordh, *"Perfect Skolem sets"*, `arXiv:math/0506155v1` (submitted `2005-06-08`, eprint file `perfskolrevised.tex`; **21.5 years old**); published in *Discrete Mathematics* **308**(15):3203–3210 (2008), `doi:10.1016/j.disc.2006.12.003`.
- **Section:** Section 3 (*"Enumerative aspects"*, `perfskolrevised.tex` L361–550), Conjecture 4 (`\label{countconj}`, numbered Conjecture 13 in the author's later numbering).
- **Verbatim Conjecture (`perfskolrevised.tex` L541–545):**

> ```latex
> Moreover, the following conjecture is strongly suggested by the data in Table \ref{nrskol}.
> \begin{conj}
> The number of perfect Skolem-type sequences of order $n$ is always of the form $4k +1$.
> \label{countconj}
> \end{conj}
> ```

- **Definition (`perfskolrevised.tex` L137–169, L432):** A *perfect Skolem-type sequence of order $n$* (for an ordinary set, as distinguished from *perfect multi Skolem-type sequences* at L162–163 and L432) is a sequence $(s_1, \dots, s_{2n})$ formed from an $n$-element set $A \subset \mathbb{Z}_{>0}$ such that each $d \in A$ appears exactly twice, at positions $i < j$ with $j - i = d$ — equivalently, a partition of $\{1, \dots, 2n\}$ into $n$ pairs $\{i, j\}$ with pairwise distinct positive differences $|j - i|$. (For reference, Nordh reports the counts for $n = 1, \dots, 13$ as $1, 1, 5, 29, 145, 957, 8397, 85169, 944221, 11639417, 160699437, 2430145085, 39776366397$, all $\equiv 1 \pmod 4$; note the empty sequence gives $1$ for $n = 0$ as well.)

## Status

**PROVED (`TRUE`)** unconditionally for all integers $n \ge 1$ (and trivially $n = 0$) — see [PROOF.md](PROOF.md) and [verify.py](verify.py). In fact, we prove the strictly stronger parity theorem that for every $n \ge 1$ and every pair of disjoint nonempty sets $D_E, D_O \subseteq \{2, 4, \dots, 2n - 2\}$ with $|D_E| = |D_O|$, the count $f_n(D_E, D_O)$ of perfect Skolem-type sequences whose even-position pairs have difference set $D_E$ and whose odd-position pairs have difference set $D_O$ is **even**. Reversal pairs $(D_E, D_O)$ with $(D_O, D_E)$ ($D_E \neq D_O$), giving $2 f_n(D_E, D_O) \equiv 0 \pmod 4$, while $D_E = D_O = \emptyset$ has the unique sequence $\{\{a, 2n+1-a\} : 1 \le a \le n\}$.

*(Non-claims: this does **not** settle Conjecture 1 `perfconj` [finite orders beyond Grochowski–Grytczuk–Przybyło's Dec 2026 asymptotic theorem `arXiv:2612.27446v1`], Conjecture 2, Conjecture 3 `extconj`, or Conjecture 5 `permconj`.)*

## Gate 1 Novelty Receipt (`2026-12-20`)

- **Local collision check:** `targets/` (`glasser-1504.04181-skolem-arithmetic-csp` only — unrelated) and `RESULTS.md` (`Nordh` appears only in unrelated CSP papers `cs/0602047` & `0606057`; `0` hits for `0506155` or `perfect Skolem`) — clean.
- **`tools/novelty_grep.py`:** `0` lines across `0/201` files for `"0506155"`, `"Perfect Skolem sets"`, `"4k + 1"`, `"4k+1"`, `"Skolem-type"`.
- **`tools/isitsolved_watch.py query`:** `"Skolem"`, `"Nordh"` — `0` hits on `countconj`.
- **Live arXiv (`--no-cache`):** `math/0506155v1` only (`2005-06-08`, no revisions); live queries `all:"perfect Skolem" OR (all:Nordh AND all:Skolem)` (`3` hits: `2612.27446v1`, `1707.03928v1`, `math/0506155v1`) and `au:Grochowski AND au:Grytczuk AND all:Skolem` (`1` hit: `2612.27446v1`).
- **Citations:**
  - `S2 ARXIV:math/0506155`: `15/15` (`next=None`, `200 OK`); **all 5/5 arXiv citers fetched & `.src`-scanned** (`2612.27446` [`3` unrelated `mod 4` Skolem/Langford existence hits], `2606.21532` [`0`], `2204.00615` [`0`], `1707.03928` [`0`], `1507.00315` [`0`]).
  - `OC v2 doi:10.1016/j.disc.2006.12.003`: `4/4`; CrossRef fetched (`upd=None`) for `10.1016/j.dam.2010.01.006`, `10.1016/j.laa.2014.02.037`, `10.12988/imf.2006.06076`, `10.1364/ol.462561` — all unrelated.
  - `OA` single-work `W2017428135`: `cit=14`, `2026:4` (`filter=cites:` currently `HTTP 429` — flagged for Gate 2/3).
- **Repositories & archives:** Zenodo quoted `"perfect Skolem"` `0`, HexagonMath `Skolem` `0`, Figshare `"perfect Skolem"` `0`, GitHub `search/repositories` `0`, GitHub `search/issues` `"perfect Skolem"` `6/6` inspected (all unrelated).
- **`search_web`:** Checked `4k+1` / `Conjecture 13` / `Conjecture 4` / `Grochowski–Grytczuk–Przybyło` / OEIS counts — confirms `countconj` remained open.
