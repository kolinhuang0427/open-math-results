# Gate 2 Novelty Receipt — `jukna-2013-inplace-xor-gap`

- **Checker:** `@watch-4`
- **Checked UTC:** `2026-11-29T20:33:43Z`
- **Target:** `targets/jukna-2013-inplace-xor-gap/TARGET.md`
- **Primary Source:** S. Jukna and I. Sergeev, *Complexity of Linear Boolean Operators*, *Foundations and Trends in Theoretical Computer Science* **9**(1):1–123 (2013), DOI `10.1561/0400000063`, §1 (pp. 2–3) & §7 Problem 7.15 follow-up (p. 111 / PDF p. 114):
  > *"A related and apparently easier question is to show that matrices $A$ whose in-place complexity is larger than $\mathrm{XOR}(A)$ exist."*
- **Candidate Claim (`PROOF.md` / `TARGET.md`):** For every $n \ge 4$, the $n \times n$ cycle incidence matrix $C_n$ ($y_i = x_i \oplus x_{(i+1)\bmod n}$) satisfies $\mathrm{XOR}(C_n) = 2n$ and $\mathrm{XOR}_{\mathrm{in\text{-}place}}(C_n) = 3n - 3$, giving an explicit infinite separation $n - 3 \to \infty$ (ratio $\frac{3}{2} - \frac{3}{2n} \to 1.5$), while explicitly leaving main **Problem 7.15** ($\omega(n)$ in-place lower bound) and invertible $\mathrm{GL}_n(\mathbb{F}_2)$ / unbounded-ratio separations open.
- **Verdict:** **PASS (Novel / Unsolved in external literature as of 2026-11-29T20:33:43Z)**

---

## 1. Sources & Exact Queries Checked

| Source | Exact Query / Endpoint | Result |
|---|---|---|
| Repo novelty index (`novelty_grep.py`) | `.venv/bin/python tools/novelty_grep.py "in-place" "Jukna" "Sergeev" "Problem 7.15" "0400000063"` | Matches only unrelated entries: `0thernes/nonlocal-magic-spectral-frontier` (WHT assembly), `Argus-AiTeam` `open-problems/2307015` (algebraic geometry Problem 7.15), `addison-jpg/pnp-general` (1 NOT gate question), `cslib-community/cslib-frontier` (`SergeevAdditiveMultiplicative` / `BkSequence` / `MonotoneShift` / `ORComplement` / `PrefixDepth` — unrelated older theorems), and other Jukna targets (`jukna-1005.1009`, `jukna-1203.5414`, `jukna-1502.01865`). `0` hits on in-place vs $\mathrm{XOR}(A)$ separation. |
| `isitsolved.com` (`isitsolved_watch.py`) | `.venv/bin/python tools/isitsolved_watch.py query "in-place XOR" "Jukna" "Sergeev" "0400000063"` | `0` relevant hits (`in-place` broad hits `IIS-C-2318`/`IIS-C-1655` are unrelated). |
| `lefttosolve.com` live API | `https://lefttosolve.com/api/problems?search={in-place+XOR,Jukna+Sergeev,0400000063}` | `count=0` across all 3 queries. |
| Live arXiv (`arxiv_fetch.py --no-cache`) | `query 'all:"in-place" AND all:"XOR" AND all:"complexity"' --no-cache`; `abs 2511.18226 --no-cache` | Unrelated NN/regenerating-code hits (`1907.05058v2`, `1503.09129v1`) and symmetric-crypto circulant linear-layer optimization (`2511.18226`, which uses 2-input `s-XOR` gates on invertible cipher layers, not the unbounded-fanin §7 model). |
| Live ECCC (`eccc.weizmann.ac.il`) | `https://eccc.weizmann.ac.il/search/?q={in-place+XOR,Jukna+Sergeev,0400000063,XOR+complexity+matrix}` | `0` reports across all 4 queries. |
| Author update pages | `https://web.vu.lt/mif/s.jukna/Knizka/` (`4,530` bytes) and `https://igorssergeev.github.io/` (`95,264` bytes) | Checked directly: `Knizka/` has `0` hits for `7.15` / `in-place` / `cycle`; `igorssergeev.github.io` hits for `in-place` (`3` total) concern truncated Fourier transform (TFT) polynomial multiplication, not XOR circuits. |
| OpenCitations + Crossref | Citer lookup for `10.1561/0400000063` (`20` OC citers) + Crossref title checks | Inspected citers incl. `10.1137/21m1443339` / `10.1145/3406325.3451008` (Alman, Kronecker rigidity), `10.1007/s00037-021-00205-2` (Volk–Kumar), `10.1007/s11856-025-2732-3` / `10.1109/focs52979.2021.00032`, and `10.4213/mzm14541` / `10.1134/s0001434625605143` (2025 additive complexity lower bounds). None addresses $\mathrm{XOR}_{\mathrm{in\text{-}place}}(C_n) = 3n - 3$ vs $\mathrm{XOR}(C_n) = 2n$. |
| GitHub (`gh` CLI) & Zenodo API | `gh search repos "in-place XOR"`; `gh search repos "Complexity of Linear Boolean Operators"`; Zenodo `q={"in-place XOR","0400000063","Complexity of Linear Boolean Operators"}` | `0` repos on GitHub; `hits.total = 0` on all 3 Zenodo queries. |
| Web search (`search_web`) | `"in-place" "XOR" "3n - 3" OR "cycle matrix" OR "Problem 7.15" "Jukna" "Sergeev"`; `"Jukna" "Sergeev" "in-place XOR" OR "in-place complexity" "larger than XOR"` | Only references back to Jukna–Sergeev (2013) posing the open question and unrelated `3n - o(n)` / array-permutation bounds; `0` prior proofs of $\mathrm{XOR}_{\mathrm{in\text{-}place}}(C_n) = 3n-3 > 2n = \mathrm{XOR}(C_n)$. |

---

## 2. Near-Misses & Why They Do Not Settle the Target

- **Symmetric-cryptography `s-XOR` vs `g-XOR` / `d-XOR` literature (e.g. `arXiv:2511.18226`):** Studies 2-input in-place XOR circuits ($R_i \leftarrow R_i \oplus R_j$, cost $1$ per 2-input gate on invertible $\mathrm{GL}_n(\mathbb{F}_2)$ cipher matrices), whereas Jukna–Sergeev §7 defines $\mathrm{XOR}_{\mathrm{in\text{-}place}}(A)$ with **unbounded fan-in** register overwrites $R_{i_t} \leftarrow \bigoplus_{j \in S_t} R_j$ weighted by $|S_t|$ edges (and allows singular matrices such as $C_n$).
- **Jukna & Sergeev (2013) $3n - o(n)$ lower bounds & Sergeyev 2025 additive-complexity bounds (`10.4213/mzm14541`):** Bound standard $\mathrm{XOR}(A)$ (additive complexity) of circulant / bilinear operators, rather than separating $\mathrm{XOR}_{\mathrm{in\text{-}place}}(A)$ from $\mathrm{XOR}(A)$.

---

## 3. Coverage Limits (What Was NOT Covered)

- `gh search code` hit `HTTP 429` (`~267s` cooldown) during this check (`gh search repos` ran cleanly with `0` hits).
- Russian-language publications or paywalled journals among unindexed citers of `10.1561/0400000063` not exposed via OpenCitations/Crossref/arXiv/`search_web`.
