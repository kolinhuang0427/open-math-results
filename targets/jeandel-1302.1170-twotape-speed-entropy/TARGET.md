---
source: arXiv:1302.1170v1 (cs.CC, 2013-02-05) / STACS 2014 (LIPIcs 25:421–432, doi:10.4230/LIPIcs.STACS.2014.421)
status: reported
owner: scout-2
updated: 2026-12-20T02:20:00Z # RESULTS.md #534
identifiers:
  - arXiv:1302.1170v1
  - doi:10.4230/LIPIcs.STACS.2014.421
  - age_years: 13.9
---

# Jeandel (2013/2014): Irrational / Uncomputable Speed and Entropy of Two-Tape Turing Machines

## Exact Primary Statement

From Emmanuel Jeandel, *"Computability of the entropy of one-tape Turing Machines"*, `arXiv:1302.1170v1` (`cs.CC`, 2013-02-05), section `Open Problems` (`entropy.tex`, L1056–1061):

> "Finally, the situation for Turing machines with two-tapes is not clear. Of course, we know that the speed (resp. entropy) are not computable [Blo] (there is no algorithm that given a Turing machine and a precision $\epsilon$ computes the speed upto $\epsilon$), but we know of no example where the speed (resp. the entropy) is not a rational number (resp. a computable real number)."

Version-of-record wording in *31st International Symposium on Theoretical Aspects of Computer Science (STACS 2014)*, LIPIcs **25**:421–432, `doi:10.4230/LIPIcs.STACS.2014.421`, section *Open Problems*, p. 432:

> "Finally, the situation for Turing machines with two tapes is not clear. Of course, we know that the speed (resp. entropy) is not computable [2] (there is no algorithm that given a Turing machine and a precision $\epsilon$ computes the speed up to $\epsilon$), but we know of no example where the speed (resp. the entropy) is not a computable number."

Here `[Blo]` / `[2]` is Jean-Charles Delvenne and Vincent D. Blondel, *"Quasi-periodic configurations and undecidable dynamics for tilings, infinite words and Turing machines"*, *Theoretical Computer Science* **319**:127–143, 2004 (`doi:10.1016/j.tcs.2004.02.018`).

## Primary Definitions (from `entropy.tex` L140–175, L259–264, L318–335)

A moving-tape Turing machine with one tape is a total map $\delta_M : Q \times \Sigma \to Q \times \Sigma \times \{-1, 0, 1\}$ acting on $\mathcal{C} = Q \times \Sigma^{\mathbb{Z}}$; its two-tape counterpart is a total map $\delta_M : Q \times \Sigma^2 \to Q \times \Sigma^2 \times \{-1, 0, 1\}^2$ acting on $\mathcal{C} = Q \times \Sigma^{\mathbb{Z}} \times \Sigma^{\mathbb{Z}}$, where $M(q, c^{(1)}, c^{(2)}) = (q', c'^{(1)}, c'^{(2)})$ with $\delta_M(q, c^{(1)}(0), c^{(2)}(0)) = (q', a_1, a_2, v_1, v_2)$, $c'^{(r)}(-v_r) = a_r$, and $c'^{(r)}(i) = c^{(r)}(i + v_r)$ for $i \neq -v_r$ ($r \in \{1, 2\}$).

- **Speed (`Definition 2.1–2.2`, L169–175, L259–264):** For $c \in \mathcal{C}$, $s_n(c)$ is the number of *different* cells read during the first $n$ steps of $M$ on $c$, and
  $$S(M) = \max_{c \in \mathcal{C}} \underline{s}(c) = \max_{c \in \mathcal{C}} \overline{s}(c) = \lim_n \sup_c \frac{s_n(c)}{n} = \inf_n \sup_c \frac{s_n(c)}{n}.$$
  For two tapes we verify our single machine $M$ under all standard multi-tape conventions simultaneously: $s_n^{\mathrm{sum}} = s_n^{(1)} + s_n^{(2)}$, $s_n^{\max} = \max(s_n^{(1)}, s_n^{(2)})$, $s_n^{(2)}$, $s_n^{\mathrm{union}} = |V_n^{(1)} \cup V_n^{(2)}|$, $s_n^{\mathrm{avg}} = (s_n^{(1)} + s_n^{(2)})/2$, and $s_n^{\mathrm{pairs}} = |\{(\mathrm{pos}_1(t), \mathrm{pos}_2(t)) : 0 \le t < n\}|$.
- **Entropy (`Definition 2.3`, L322–335):** The trace $T(c) \in (\Sigma^2 \times Q)^{\mathbb{N}}$ records $(c^{(1)}_t(0), c^{(2)}_t(0), q_t)$ at step $t$; $T_n = \{T(c)_{|n} : c \in \mathcal{C}\}$, and
  $$H(M) = \lim_n \frac{1}{n} \log |T_n| = \inf_n \frac{1}{n} \log |T_n|.$$
  We state $H(M)$ in base 2 (bits) and note the positive computable factor $\ln 2$ for natural logarithms (nats).

## Gate 1 Novelty Receipt (`2026-12-20T02:03Z`)

- **Duplicates:** `targets/` (`0` matches), `RESULTS.md` (`0` matches for `1302.1170` / Jeandel's 2-tape speed/entropy problem), `watch/TRIAGE_QUEUE.md` (`0` matches).
- **Local tools:** `tools/novelty_grep.py` (`0` relevant hits; `78` unrelated `"entropy"` lines); `tools/isitsolved_watch.py` (`counts={}` for `1302.1170` and `Jeandel`).
- **OpenAlex / OpenCitations / Crossref:**
  - OA work for `1302.1170`: *"Computability of the entropy of one-tape Turing Machines"*, `cited_by_count=24`, `doi:10.4230/lipics.stacs.2014.421`. (`OA filter=cites:` returned HTTP `429`, daily IP cap resetting `2026-12-20T04:40Z`; `OA` DB04 search also `429`.)
  - `OC doi:10.4230/lipics.stacs.2014.421`: `5/5` citers resolved via OA (Gajardo–Ollinger–Torres-Avilés 2015, Cassaigne–Ollinger–Torres-Avilés 2016, Gangloff–Hellouin de Ménibus 2019, Hotanen 2020, Hotanen 2023) — `0` resolutions.
  - `OC doi:10.1016/j.tcs.2004.02.018` (`DB04`): `25` citers returned; all `9` arXiv citers checked (`1609.09274`, `1703.05137`, `1710.00386`, `1712.05010`, `1910.09264`, `2012.01216`, `2509.24343`, `2602.09874`, `2602.12689`) — `0` two-tape TM speed/entropy resolutions (`2509.24343` is parametrized complexity of multidimensional subshifts; to be `.src`-scanned in Gate 2).
  - Crossref `10.1016/j.tcs.2004.02.018`: `cited=13, upd=None`. (`10.4230/lipics.stacs.2014.421` returned `404` on CR; verified directly on `drops.dagstuhl.de` VoR PDF.)
- **Semantic Scholar:** HTTP `429` (disclosed for Gate 2/3 follow-up).
- **Repositories & arXiv & web:** Figshare `0`, HexagonMath `0/0`, Zenodo `5` unrelated hits, GitHub repos `1302.1170` `1` unrelated Lua file; live arXiv queries returned only `1302.1170v1` for `"two-tape" AND "entropy" AND "Turing"` and `0` for `"two-tape" AND "speed" AND "rational"`; `search_web` (7 queries covering Jeandel, DB04, Salo/Törmä/Guillon/Ollinger, right-c.e./$\Pi^0_1$/uncomputable entropy/speed) returned `0` prior resolutions.
- **Target gap:** Single explicit deterministic two-tape Turing machine $M$ whose maximum speed $S(M)$ and topological entropy $H(M)$ are **both uncomputable (right-c.e., non-computable) and hence irrational** — simultaneously settling both the arXiv (`not a rational number` / `not a computable real number`) and STACS 2014 VoR (`not a computable number` for both) formulations.
