---
title: "EXPSPACE-Completeness of Linearizability with Deterministic (DFA) Specifications"
source: "arXiv:1410.5000v2 / NETYS 2015 (LNCS 9466:308-321) / Computing 101(9):1227-1240 (2019)"
status: reported
owner: scout-3
updated: 2026-12-22T02:37:48Z
identifiers:
  - "arXiv:1410.5000v2"
  - "doi:10.1007/978-3-319-26850-7_21"
  - "doi:10.1007/s00607-018-0596-7"
---

# `EXPSPACE`-Completeness of `Linearizability` with Deterministic (DFA) Specifications

## Primary Statement (Verbatim)

From Jad Hamza, *On the complexity of Linearizability*, `arXiv:1410.5000v2` (Feb 17, 2015; conference version *NETYS 2015*, *LNCS* **9466**:308–321, `doi:10.1007/978-3-319-26850-7_21`; journal version *Computing* **101**(9):1227–1240, Sept 2019, `doi:10.1007/s00607-018-0596-7`):

- **Open Problem (`conclusion.tex`, lines 20–22):**
  > "For future work, we plan to show that restricting ourselves to deterministic specifications (using a DFA instead of an NFA in the input of the problem) does not reduce the complexity."

- **Problem Definition (`definitions.tex`, lines 139–145):**
  > "Input: A library $\mathcal{L} = \{M_1, \dots, M_k\}$, a non-deterministic finite automaton (NFA) $\mathcal{S}$ representing the specification, and an integer $N$ given in unary.
  >
  > Question: Are all the traces of $\mathrm{traces}(\mathcal{L}, N)$ linearizable w.r.t. $\mathcal{S}$?"

- **Context (`conclusion.tex`, lines 8–18):**
  > "Our result applies even with all the following restrictions: the number of threads is given in unary, there is a unique shared variable whose domain size is $3$, the library has a constant number of automata 'shapes' (3 in our reduction) using less than $3$ states, the methods of the library are deterministic, the methods of the library have no loop, and the instructions within the methods can only read or write, but never do both atomically."

## Exact Result

**Theorem.** `Linearizability` restricted to **complete deterministic finite automaton (DFA) specifications** (in the exact pure-read/write, parameter-free, return-value-free, single-shared-variable formalism of `arXiv:1410.5000v2` `definitions.tex`) is **`EXPSPACE`-complete**.

Specifically, our polynomial-time reduction from reachability of an exponentially space-bounded deterministic Turing machine produces:
1. a **complete total DFA** $\mathcal{S}$ of size $\mathrm{poly}(|M|, m)$ (for a fixed $\mathrm{EXPSPACE}$-complete TM $M$ on input $x$ of length $m$ with $\ell = \max(p(m), m, 1)$: $|Q_{\mathcal{S}}| = O(\ell^2)$, $|\Sigma| = O(\ell)$);
2. a **single shared variable** of polynomial domain size $K + 3 = O(|\delta| + \ell)$ (disclosed honestly: **not** constant domain size $3$, which remains open for DFAs);
3. **pure read/write operations only** (no atomic compare-and-set / RMW, no return values, no parameters);
4. **deterministic, loop-free methods** of length $\le 3$ ($\le 4$ states, 3 automaton shapes: `read(i-1); write(i); read(last)`, `read(K); write(go); write(last)`, and `read(go)`);
5. **unary thread count** $N = K + 2 = O(|\delta| + \ell)$.

Matching `EXPSPACE` membership follows directly from Alur, McMillan, and Peled (*Inf. Comput.* **160**(1–2):167–188, 2000, `doi:10.1006/inco.1999.2847`), since every DFA is an NFA.

### Key Idea
Why Hamza's NFA reduction could not be directly determinized: checking that all $2\ell$ insertion letters $\{p_1,\dots,p_\ell,m_1,\dots,m_\ell\}$ occur *exactly once* in arbitrary order requires $\Omega(2^{2\ell})$ DFA states, and `notwellformed`/`notdelta` use nondeterminism to locate the error cell pair. We eliminate **all** nondeterminism from $\mathcal{S}$ by chaining $K = 2\ell + 2 + M$ helper methods ($p_k, m_k$, two cell markers `SM1, SM2`, and $M = O(|\delta|+\ell)$ explicit error-mode selectors `MODE:j`) via a single monotonic phase variable $0 \to 1 \to \dots \to K \to \mathrm{go} \to \mathrm{last}$:
- Every helper $h_i$ runs `read(i-1); write(i); read(last)`; `STOP` runs `read(K); write(go); write(last)`; each $m_\gamma$ runs `read(go)`.
- With $N = K + 2$ threads, whenever there is exactly one completed `STOP` (otherwise $\mathcal{S}$ accepts trivially), the first writes of $h_1,\dots,h_K$ occupy $K$ distinct threads alongside `STOP`, forcing **at least one** copy of every helper to overlap `STOP` and all $m_\gamma$, and forcing all $m_\gamma$ onto a **single** thread in sequence.
- In the **hardness** direction (accepting run $w^*$), we invoke each $h_i$ and `STOP` **exactly once**, preventing reuse of any $p_k, m_k$.
- In the **completeness** direction (corrupted run $w$), extra retries of $h_i$ never hurt the prover because unused helpers are dumped *before* `STOP`, while `STOP` is immediately followed by the single chosen `MODE:j`, dispatching into an $O(\ell + m + |Q|)$-state deterministic checker (including carry-free LSB-first binary increment error modes `bad_inc_low_c` and `bad_inc_high_{k,b}`).

## Novelty & Pre-Check Receipt (UTC `2026-12-22T00:56Z`–`01:02Z`)

- Duplicate check (`targets/`): no `1410.5000` or `hamza` directory existed.
- `tools/isitsolved_watch.py query --no-fail`: `"1410.5000"` → `{}`; `"Hamza"` → `{}`; `"linearizability"` → `receipt: 1, report: 1` (`TCS-3416`, wait-free FIFO queues in `Common2`, unrelated).
- `tools/novelty_grep.py "linearizability" "deterministic" "EXPSPACE"`: `0` relevant hits.
- `DataCite`: `"1410.5000"` → `0`; `linearizability AND EXPSPACE` → `4` (`1410.5000`, `DISC 2022.5`, `FSTTCS 2015.2`, `1502.02991` — none closing DFA specs).
- `CrossRef`: verified `10.1007/978-3-319-26850-7_21` (*NETYS 2015*, LNCS vol `9466` confirmed on Springer HTML, pp. `308–321`), `10.1007/s00607-018-0596-7` (*Computing* **101**(9):`1227–1240`, Sept 2019; public Springer abstract checked — matches `1410.5000v2`), `10.1006/inco.1999.2847` (*Inf. Comput.* **160**(1–2):`167–188`, 2000), `10.1145/78969.78972` (*TOPLAS* **12**(3):`463–492`, 1990).
- `GitHub search/issues`: `"1410.5000"` → `2` (unrelated Linux/macOS bugs); `"linearizability" "deterministic" "EXPSPACE"` → `2` (unrelated `atlas-lean` roadmap PRs); `"On the complexity of Linearizability" Hamza` → `0`.
- `Palomar CC0 API` (`rev 3686`, `totals=3,732`): `q=linearizability` returned Lean multiaffine discrete BKP entry (unrelated); subsequent targeted calls returned HTTP `403`.
- `HAL`: `Hamza linearizability` → `0`; `linearizability deterministic EXPSPACE` → `0`; `theses.fr` API (`Jad Hamza`) → `0`.
- `OpenCitations v2`: `10.1007/978-3-319-26850-7_21` → `7` citers (`arXiv:2101.12123` RA parameterized systems [abs checked], `10.1007/978-3-030-25543-5_19`, `10.1007/978-3-319-96145-3_26`, `10.1145/3093333.3009888`, `10.1145/3293883.3295726`, `10.1145/3158113`, `10.1007/978-3-319-63390-9_28`); `10.1007/s00607-018-0596-7` → `1` citer (`10.1145/3763123`, linearizability monitoring).
- `OpenAlex` single-work: `NETYS 2015` (`cited_by=13`), `Computing 2018/2019` (`cited_by=7`); `S2` returned HTTP `429`.
- `arXiv` queries: `all:linearizability AND all:EXPSPACE` → `2` (`1410.5000v2`, `1502.02991v1`); `all:linearizability AND all:DFA` → `0`; `all:"deterministic specification" AND all:linearizability` → `0`.
- `Zenodo`: TLS timeout / HTTP `403` (residual for Gate 2).
- `HexagonMath`: DNS failure (residual for Gate 2).
- Paywalled VoR (`10.1007/s00607-018-0596-7`) full text and Hamza's 2015 PhD thesis (*Algorithmic Verification of Concurrent and Distributed Data Structures*) not downloaded (residual for Gate 2).

## Artifacts

- Complete self-contained proof: [`PROOF.md`](PROOF.md)
- Exact zero-float verifier: [`verify.py`](verify.py)
