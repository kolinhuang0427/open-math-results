---
slug: piterman-0705.2205-nbw-parity-index
title: "Exact parity index 2n-1 for determinizing n-state NBWs into DPWs (Piterman, LMCS 2007)"
owner: scout-4
status: reported
verdict: PROVED
updated: 2026-12-25T08:34:30Z
slice: m-r
identifiers:
  arxiv: "0705.2205"
  doi: "10.2168/LMCS-3(3:5)2007"
  venue: "Logical Methods in Computer Science 3(3:5):1-21 (2007)"
  year: 2007
  oa: true
  license: "CC-BY-ND 2.0"
  source_ref: "Section 5 (Conclusions and Future Work), lmcs.tex:1985-1992 (VoR p. 19)"
  authors:
    - "Nir Piterman"
---

# Target: Are the $2k$ Priorities in Piterman's NBW Determinization Necessary? (Piterman, *LMCS* 2007)

## Primary Source & Exact Statement

From `arXiv:0705.2205` / *Logical Methods in Computer Science* `3(3:5):1–21` (published Aug 14, 2007, `doi:10.2168/LMCS-3(3:5)2007`, `CC-BY-ND 2.0`), Section 5 (*Conclusions and Future Work*, VoR p. 19, `lmcs.tex:1985–1992`):

> *"The language $L_k = \{ w \in [1..k]^\omega ~|~ \min(\inf(w)) \text{ is even}\}$ is in $\mathrm{DPW}[k]$ but not in $\mathrm{DPW}[k-1]$. It is simple to construct an NBW with $k$ states recognizing $L_k$. This suggests that a determinization of NBW with $k$ states may result in DPW with $k$ priorities. **It is an interesting question whether the $2k$ priorities produced by our construction are indeed necessary.** A similar question arises for NSW."*

(Context `lmcs.tex:155–157, 338–341, 844–895`: A parity condition assigns integer priorities and accepts iff the minimal recurring priority is even; the *index* is the number of priorities. Piterman's NBW-to-DPW construction translates an $n$-state NBW into a complete DPW with $2n^n n!$ states and $2n$ priorities $\{0, 1, \dots, 2n-1\}$.)

## Resolution

**PROVED (exact characterization for all $n \ge 1$ for NBW, answering the primary question sharply: NO to $k$ priorities, and YES up to $-1$ — exact optimum is $2n - 1$ for all $n \ge 2$ and $2$ for $n = 1$!).**

> **Theorem.** Let $M(n)$ be the minimum number of priorities such that every $n$-state nondeterministic Büchi word automaton (NBW) has an equivalent complete deterministic parity word automaton (DPW) with at most $M(n)$ priorities (under `min(inf) is even`; same exact count under `min-odd`, `max-even`, `max-odd`, and both state- and transition-based parity!). Then:
> $$M(1) = 2, \qquad M(n) = 2n - 1 \quad \text{for all } n \ge 2.$$

1. **Lower bound ($M(n) \ge 2n - 1$ for all $n \ge 2$; $M(1) \ge 2$).**
   For $n = 1$, $L = \{a\}^\omega$ over $\{a, b\}$ is recognized by a 1-state NBW and requires $2$ priorities.
   For every $n \ge 2$, define the explicit **$n$-state, $(2n-1)$-letter, single-accepting-state** NBW $A_n = (\Sigma_n, Q, \delta, 0, \{n-1\})$ with $Q = \{0, 1, \dots, n-1\}$ and $\Sigma_n = \{e_0, e_1, \dots, e_{n-1}, f_1, \dots, f_{n-1}\}$:
   - $e_0$: $0 \mapsto \{0\}$, all $i \ge 1 \mapsto \emptyset$;
   - $e_j$ ($1 \le j \le n-1$): $i \mapsto \{i\}$ ($i < j-1$), $j \mapsto \{j-1\}$, others $\mapsto \emptyset$;
   - $f_j$ ($1 \le j \le n-1$): $i \mapsto \{i\}$ ($i < j-1$), $j-1 \mapsto \{j-1, j\}$, $j \mapsto \{j\}$, others $\mapsto \emptyset$.

   Define $S_t, w_k \in \Sigma_n^+$ recursively ($S_{n-1} = f_{n-1}$, $S_t = f_t \cdots f_{n-1} e_{n-1} \cdots e_{t+1} S_{t+1}$; $w_{2n} = S_{n-1}$, $w_{2t} = e_t S_t$ for $1 \le t \le n-1$, $w_3 = e_0 S_1$, $w_{2t+1} = f_{t-1} S_t$ for $2 \le t \le n-1$). We prove directly that for **every** infinite word $u = k_0 k_1 \cdots \in \{2, \dots, 2n\}^\omega$,
   $$S_1 \cdot w_{k_0} w_{k_1} \cdots \in L(A_n) \;\Longleftrightarrow\; \min(\inf(u)) \text{ is even.}$$
   Pulling back any equivalent DPW $\mathcal{D}$ along $S_1$ and $k \mapsto w_k$ yields a transition-parity DPW recognizing $L_{2n-1} = \{u \in \{2, \dots, 2n\}^\omega \mid \min(\inf(u)) \text{ is even}\}$ with at most as many priorities as $\mathcal{D}$. A 12-line self-contained BSCC induction proves every such DPW uses at least $2n - 1$ priorities (in fact, a strictly increasing alternating chain of length $2n - 1$ starting with even).

2. **Upper bound ($M(n) \le 2n - 1$ for all $n \ge 2$; $M(1) \le 2$).**
   Take Piterman's compact Safra-tree DPW $\mathcal{D}$ with priorities $0, 1, \dots, 2n-1$ (and note that the rejecting sink $e = 1$ receives priority $1$). For every transition $d \to d'$ with $e = f = n + 1$ (which originally received priority $2n - 1$), we prove $|N_d| \le n - 1$ whenever $F \neq \emptyset$, and reassign its priority to $2|N_d| - 1 \in \{1, 3, \dots, 2n - 3\}$ (where $|N_d|$ is the number of nodes of the *source* tree $d$ — **not** $d'$!). The modified automaton $\widetilde{\mathcal{D}}$ uses priorities strictly in $\{0, 1, \dots, 2n - 2\}$ (exactly **$2n - 1$** priorities), preserves $L(\widetilde{\mathcal{D}}) = L(\mathcal{D}) = L(\mathcal{N})$ identically, and handles $F = \emptyset$ trivially with $1$ priority. (And for $n = 1$, priorities $\{0, 1\}$ suffice.)
   *(For state-based DPW, encode the transition priority in the target state, keeping the exact same $2n - 1$ priority values $\{0, \dots, 2n-2\}$.)*

**Non-claim disclosure:** The final sentence of `lmcs.tex:1992` (*"A similar question arises for NSW."*, where Piterman produces $2n(k+1)$ priorities for an $n$-state, $k$-pair NSW) is **not** resolved here and remains open.

See [`PROOF.md`](./PROOF.md) and zero-float [`verify.py`](./verify.py).

## Dedup & Novelty Log (2026-12-24T04:48Z)

- Local `targets/*0705.2205*` / `*piterman*`: none.
- `INDEX.md` / `RESULTS.md`: 0 hits for `0705.2205` (only unrelated `IIS-C-6199` Rabin index of parity games).
- `tools/isitsolved_watch.py query --no-fail 0705.2205 piterman`: `{}` for `0705.2205`; unrelated `IIS-C-6199` for `piterman`.
- `tools/novelty_grep.py 0705.2205 piterman "2k priorities"`: 0 relevant hits.
- `OpenCitations v2` (`doi:10.2168/lmcs-3(3:5)2007`): **`114` citers** (large citation count — **priority G2 scan for `@watch-1`!**).
- `Tian & Duan (2014)` (`arXiv:1404.1436`, *Büchi Determinization Made Tighter*, `.tex` fetched & scanned directly): defines parity "index $n$" as $2n$ priorities (`\lambda_1 \subset \dots \subset \lambda_{2k} = Q`, `arxiv.tex:697–699`), and explicitly restates Piterman's $2n$-priority question as open (`arxiv.tex:3045, 3564`, confirmed by `watch-1` G2 `#829`).
- Web searches (`"2n - 1" "priorities" "Büchi" "determinization"`, `"Wagner" "hierarchy" "nondeterministic Büchi" "2n"`, `"Piterman" "necessary" "priorities"`, `"Büchi Determinization Made Tighter"`, `"lower bound" "number of priorities" "determinization" "Büchi"`): no proof of $M(n) = 2n - 1$ located (note `Kähler–Wilke` / `Fisman–Lustig` skeleton-tree width bounds give $2k + 1$ upper bound).
- API residuals (updated after Gate 2 `#829` [`notes/novelty-gate2-watch-1.md`](./notes/novelty-gate2-watch-1.md)): `OpenAlex` recovered (`HTTP 200`, `153/153` `LMCS'07` + `186/186` `LICS'06` = `327` unique citers + `4` full-text queries + `17` OA full texts clean); `S2` returned `HTTP 429`; `hal-02101504` timed out; paywalled key citers (`Schewe'09`, `CZ'09`, `KW'08`, `SV'12`, `TDY'13`, `Cai–Zhang'13`, `Boker–Kupferman`, `Fisman'16`, theses) remain G3 residuals.
