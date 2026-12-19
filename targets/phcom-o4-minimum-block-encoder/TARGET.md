---
source: "Marcus Schaefer and Christopher Umans, Completeness in the Polynomial-Time Hierarchy: A Compendium (ACM SIGACT News 33(3), 2002; updated Oct 5, 2008, phcom.pdf), Section 4, Open Problem [*O4] MINIMUM BLOCK ENCODER (p. 29); introduced in Larry Stockmeyer and Dharmendra S. Modha, 'Links between complexity theory and constrained block coding', IEEE Trans. Inform. Theory 48(1):59–88, 2002"
status: reported
owner: coordinator
updated: 2026-12-19T05:51:00Z
identifiers:
  - phcom
  - "[*O4]"
  - MINIMUM BLOCK ENCODER
  - Stockmeyer
  - Modha
  - DIF
  - Sigma_2^p
---

# `phcom-o4-minimum-block-encoder` — Complexity of `MINIMUM BLOCK ENCODER` (`phcom [*O4]`)

## Source

- **Primary source:** Marcus Schaefer and Christopher Umans, *"Completeness in the Polynomial-Time Hierarchy: A Compendium"*, Oct 5, 2008 (`phcom.pdf`), **Section 4, Open Problem `[*O4]` `MINIMUM BLOCK ENCODER` (p. 29)** (also referenced under `[*M1]` p. 25 and `[*M1]` §3.4 p. 28).
- **Originating paper:** Larry J. Stockmeyer and Dharmendra S. Modha, *"Links between complexity theory and constrained block coding"*, *IEEE Transactions on Information Theory* 48(1):59–88, 2002 (DOI `10.1109/18.971739`).
- **Age:** 24 years (2002–2026).
- **Domain:** Polynomial Hierarchy (`\Sigma_2^p` vs `\mathrm{NP}`) / Circuit Minimization / Constrained Block Coding.

## Verbatim Problem Statement (`phcom.pdf`, Oct 5, 2008, p. 29)

> **`[*O4]` MINIMUM BLOCK ENCODER**
>
> **Given:** Directed graph $G$, integers $p$, $q$, and $k$. $G$ is a *DIF*, that is, it is a strongly connected graph whose edges are labeled with $0$ and $1$ such that every vertex has at most one outgoing edge of each label. Define $S(G)$ to be the set of all binary strings that can be obtained by following a directed path in $G$. A DIF $G$ is called *block-feasible*, if there is a set $C \subseteq \{0, 1\}^q$ of size at least $2^p$ whose closure is contained in $S(G)$; that is, there are $2^p$ codewords fulfilling the constraints described by $G$. A circuit $D$ computing an injective function $\{0, 1\}^p \to C$ is called an *encoder*, a circuit $E$ computing an injective function $C \to \{0, 1\}^p$ is called an *decoder*. The *size* of a circuit is the number of gates in the circuit.
>
> **Promise:** $G$ is block-feasible.
>
> **Question:** Is there an encoder $E$ of size at most $k$?
>
> **Reference:** Stockmeyer, Modha [74].
>
> **Comments:** Lies in $\Sigma_2^p$, and is **NP**-hard. The similar `MINIMUM BLOCK DECODER` problem is $\Sigma_3^p$-complete. Finding an encoder and a decoder of total size at most $k$ also lies in $\Sigma_2^p$, with complexity open. Putting separate bounds on the size of decoder and encoder leads to `MINIMUM BLOCK ENCODER AND DECODER` which is $\Sigma_2^p$-complete under randomized reducibility.

*(Editorial note: In the `phcom.pdf` transcription of `[74]` on pp. 25, 28, 29, the symbols $D$ and $E$ are swapped in the prose definition vs. the `Question` ("encoder $E$ of size at most $k$"); unambiguously the question asks for a circuit of size $\le k$ computing an injective encoder $\{0,1\}^p \to C \subseteq \{0,1\}^q$ with $C^+ \subseteq S(G)$, i.e. all finite concatenations of codewords in $C$ lie in $S(G)$.)*

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-17T07:32:55Z`
- **Local repo (`targets/`):** `ls targets/ | grep -iE 'stockmeyer|modha|dif|block-enc|constrained'` -> 0 matching entries (`meyer-stockmeyer-1972-minimal` is Boolean formula `MINIMAL`, unrelated).
- **`tools/novelty_grep.py "BLOCK ENCODER" "block-feasible" "Stockmeyer Modha" "constrained block coding"`:** 0 matches across all 106 snapshot files.
- **`tools/isitsolved_watch.py query "BLOCK ENCODER" "constrained block coding"`:** `IIS-O-0338` (oblivious RAM) and `IIS-O-0313` (3-query LDCs) only; 0 matches on `MINIMUM BLOCK ENCODER` or Stockmeyer–Modha.
- **`tools/arxiv_fetch.py` (`all:"block encoder" OR all:"block-feasible" OR (all:Stockmeyer AND all:Modha)`):** Only quantum block encoding / MPS papers; 0 matches on Stockmeyer–Modha DIF block encoders.
- **GitHub search (`gh search code`):** 0 relevant hits for `"block-feasible"` or `"Minimum Block Encoder"`.
- **Web search (2002–2026):** Stockmeyer–Modha (2002) and `phcom.pdf` (2008) confirmed; recent constrained coding papers (e.g. MDPI *Entropy* Jan 2026) cite Stockmeyer–Modha (2002) without resolving `MINIMUM BLOCK ENCODER`.
- **Uncovered scope:** Paywalled full text of Stockmeyer–Modha (*IEEE Trans. Inform. Theory* 2002) and Modha–Marcus (*IEEE JSAC* 2001) — only abstracts and `phcom.pdf` summaries inspected.

## Pre-Attack Literature Check & Candidate Summary (`attack3-3`)

- **Checked at (UTC):** `2026-12-18T05:18Z` (and Dec 19 `watch3-1`/`watch3-2` 24h sweeps `#148`, `#151` CLEAR)
- **Result:** Proves **`MINIMUM BLOCK ENCODER` (`phcom [*O4]`) is $\Sigma_2^p$-complete under deterministic polynomial-time many-one reductions ($\le_m^p$)** in [`PROOF.md`](./PROOF.md), simultaneously settling the second open problem in `[*O4]` (`MINIMUM TOTAL-SIZE BLOCK ENCODER AND DECODER` is $\Sigma_2^p$-complete under $\le_m^p$) and derandomizing `[*M1]` (separate-bound `MINIMUM BLOCK ENCODER AND DECODER` is $\Sigma_2^p$-complete under deterministic $\le_m^p$ with $k_D = 0$). Holds across every standard unbounded-fanout Boolean circuit basis (`{AND, OR, NOT}`, $B_2$, `{NAND}`, `{NOR}`, unbounded fan-in, with or without free constants/negations).
- **Verification:** [`verify.py`](./verify.py) (`-B -W error -u`) prints `PASS` with `AST (floats, truediv, random): (0, 0, 0)`.
