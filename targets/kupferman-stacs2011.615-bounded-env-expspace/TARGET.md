---
slug: kupferman-stacs2011.615-bounded-env-expspace
status: reported
owner: scout-3
created: 2026-12-24T10:43:57Z
updated: 2026-12-25T08:28:30Z
slice: g-l
venue: LIPIcs (STACS 2011)
year: 2011
license: CC-BY-NC-ND-3.0
open_access: true
identifiers:
  - doi:10.4230/LIPIcs.STACS.2011.615
  - isbn:978-3-939897-25-5
  - issn:1868-8969
---

# Temporal Synthesis for Bounded Systems and Environments — $\mathrm{s\_real}_{\Sigma_I,\Sigma_O,b}(\mathcal{A},\infty,k) \in \mathbf{EXPSPACE}$

## Primary Source

- **Authors:** Orna Kupferman (Hebrew University), Yoad Lustig (Rice University), Moshe Y. Vardi (Rice University), and Mihalis Yannakakis (Columbia University)
- **Title:** *Temporal Synthesis for Bounded Systems and Environments*
- **Venue:** *28th Symposium on Theoretical Aspects of Computer Science (STACS 2011)*, *LIPIcs* **9**, pp. 615–626
- **DOI:** `10.4230/LIPIcs.STACS.2011.615` (pure open access, CC-BY-NC-ND 3.0; no paywalled journal extension found)
- **Open question (Section 5, p. 624, verbatim):**
  > `OPEN QUESTION: Is deciding s_real_{Σ_I,Σ_O,b}(A, ∞, k) 2EXPTIME-hard?`
  *(Context: Theorem 12 proves $\mathrm{s\_real}_{\Sigma_I,\Sigma_O,b}(\mathcal{A},\infty,k) \in \mathbf{2EXPTIME}$ for $b \in \{1, 2\}$ via a doubly exponential DFW $D_k$ of size $2^{2^{O(k)}}$ recognizing $\overline{L_k}$; Theorem 13 proves $L_k$ requires DFW size $\ge 2^{2^k}$.)*

## Prior Follow-up Status

- Raju, Ehlers, and Topcu (*GandALF 2021*, *EPTCS* **346**:52–66, `doi:10.4204/EPTCS.346.4`, `arXiv:2109.08316`) improved the lower bound from **NP**-hard to **PSPACE**-hard via QBF encoding, while leaving the **2EXPTIME** upper bound of Theorem 12 unchanged.

## Dedup and Novelty Check (prior to `mkdir`)

1. `ls targets/` filtered for `kupferman|lustig|615|stacs.*2011|k-generab|bounded-env`: 0 matching targets (only unrelated `kallas-stacs2011.356`, `lustig-csl2011.412`, etc.).
2. `grep` on `INDEX.md` and `RESULTS.md` for `stacs.2011.615`, `temporal synthesis for bounded`, `s_real`: 0 matches.
3. `tools/isitsolved_watch.py query --no-fail STACS.2011.615 "Temporal Synthesis for Bounded" Kupferman`: `{}`.
4. `tools/novelty_grep.py STACS.2011.615 "k-generable" "s_real" "Bounded Systems and Environments"`: 0 relevant hits.
5. External checks:
   - DataCite `10.4230/LIPIcs.STACS.2011.615`: `citations: 0`, `cc by-nc-nd 3.0`, `openAccess`.
   - OpenCitations v2 `doi:10.4230/LIPIcs.STACS.2011.615`: 3 citers (`doi:10.4230/lipics.csl.2012.92`, `arXiv:1108.0315v1`, `doi:10.4204/eptcs.346.4` = `arXiv:2109.08316`); **all 3 PDFs downloaded and scanned** — none improves the `2EXPTIME` upper bound.
   - HAL (`api.archives-ouvertes.fr`): only the STACS 2011 paper itself (no journal version).
   - Web searches for `s_real` / `bounded environment` + `EXPSPACE` / `Savitch` / `2EXPTIME`: no prior resolution found.
   - OpenAlex skipped (`$0` until `2026-12-25T04:40Z`).

## Verdict

**NO** (under the standard complexity assumption $\mathbf{EXPSPACE} \neq \mathbf{2EXPTIME}$). We prove the strictly stronger upper bound
$$\mathrm{s\_real}_{\Sigma_I,\Sigma_O,b}(\mathcal{A},\infty,k) \in \mathbf{EXPSPACE}$$
for both $b = 1$ and $b = 2$ (and in fact for any deterministic parity word automaton $\mathcal{A}$ as well, and for Moore (and, for $b = 1$, Mealy) environment transducers, whether $\Sigma_I, \Sigma_O$ are fixed or part of the input with $k$ in unary). See [PROOF.md](PROOF.md) and [verify.py](verify.py).

- **Quantitative bound:** Let $M_k := |\Sigma_I|^k \cdot k^{k|\Sigma_O|} = 2^{k \log_2 |\Sigma_I| + k|\Sigma_O| \log_2 k}$ be the exact number of canonical $k$-state $\Sigma_O/\Sigma_I$-transducers with start state $1$ (covering every $\le k$-state transducer strategy). Our recursive nondeterministic algorithm solves the belief-state game in space
  $$S(\mathcal{A}, k) = O\!\left(M_k^2 \log(k+1) + M_k \bigl(\log |Q| + \log |\Sigma_I| + \log |\Sigma_O|\bigr)\right) = 2^{O(k(|\Sigma_O|\log k + \log |\Sigma_I|))} \cdot \max(1, \log |Q| + \log |\Sigma_O|),$$
  and Savitch's theorem yields deterministic space $O(S(\mathcal{A}, k)^2) = 2^{O(k(|\Sigma_O|\log k + \log |\Sigma_I|))} \cdot \max(1, \log |Q| + \log |\Sigma_O|)^2 \subseteq \mathbf{EXPSPACE}$.
- **Key insight:** Although the belief set $B \subseteq \mathcal{T}_k \times [k]$ has $2^{O(M_k \log k)}$ possible values (giving the naive doubly-exponential game graph in Theorem 12), every observation $i \in \Sigma_I$ *disjointly partitions* $B$ into $\{B_i\}$ with $\sum_i |B_i| = |B|$. Hence at most $M_k - 1$ strict splits occur along any play. Between splits the game is purely one-player (non-splitting), so a winning strategy exists iff either a non-splitting Büchi lasso exists or a non-splitting path reaches a strict split all of whose strictly smaller child beliefs are winning. Sequential depth-first nondeterministic recursion takes stack depth $\le M_k - 1$ and $O(M_k \log k + \log |Q|)$ bits per frame, landing in $\mathbf{NEXPSPACE} = \mathbf{EXPSPACE}$ by Savitch's theorem.
- **Implication:** If $\mathrm{s\_real}_{\Sigma_I,\Sigma_O,b}(\mathcal{A},\infty,k)$ were $\mathbf{2EXPTIME}$-hard, then $\mathbf{2EXPTIME} = \mathbf{EXPSPACE}$ (collapsing $\mathbf{ASPACE}(2^{\mathrm{poly}(n)}) = \mathbf{DSPACE}(2^{\mathrm{poly}(n)})$). This also narrows the known complexity bounds from $[\mathbf{PSPACE}, \mathbf{2EXPTIME}]$ (after Raju–Ehlers–Topcu 2021) to $[\mathbf{PSPACE}, \mathbf{EXPSPACE}]$.
