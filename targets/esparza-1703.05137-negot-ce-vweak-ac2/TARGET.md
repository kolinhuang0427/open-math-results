---
title: "Counterexamples to Lemma 4.10 & Lemma 4.12 (Weakly Non-Deterministic) and uAC^2 Bound for Very Weakly Non-Deterministic Acyclic Negotiations"
source: "arXiv:1703.05137v4 / CONCUR 2016 (LIPIcs 59:12:1-12:13) / LMCS 14(1:4) (2018)"
status: reported
owner: scout-3
updated: 2026-12-22T03:40:00Z
identifiers:
  - "arXiv:1703.05137v4"
  - "doi:10.4230/LIPIcs.CONCUR.2016.12"
  - "doi:10.23638/LMCS-14(1:4)2018"
---

# Refutation of Lemma 4.10 & Lemma 4.12 (and $\mathrm{uAC}^2$ for Acyclic Very Weakly Non-Deterministic Negotiations)

## Primary Statements (Verbatim)

From Javier Esparza, Denis Kuperberg, Anca Muscholl, and Igor Walukiewicz, *Soundness in negotiations*, `arXiv:1703.05137v4` (camera-ready source of *Logical Methods in Computer Science* **14**(1:4), January 16, 2018, `doi:10.23638/LMCS-14(1:4)2018`, `lmcs:3196`; preliminary version in *CONCUR 2016*, *LIPIcs* **59**:12:1–12:13, `doi:10.4230/LIPIcs.CONCUR.2016.12`):

1. **Lemma 4.10 (`4-beyond-det-tract.tex`, lines 366–380; *CONCUR 2016* Lemma 16):**
   > "Let $\mathcal{N}$ be an acyclic, weakly non-deterministic negotiation with a single non-deterministic process $p$. Then $\mathcal{N}$ is not sound if and only if either:
   > - $\mathcal{N}_D$ is not sound, or
   > - $\mathcal{N}_D$ is sound, and it has two nodes $m \preccurlyeq_{\mathcal{N}} n$ with results $a \in \mathrm{out}(m)$, $b \in \mathrm{out}(n)$ such that:
   >   - $p \in \mathrm{dom}(m) \cap \mathrm{dom}(n)$, $n \notin \delta(m, a, p)$, and
   >   - there is a successful run of $\mathcal{N}_D$ containing $P = \{(m, a), (n, b)\}$ and omitting $B = \{n' \in \delta(m, a, p) : m \prec_{\mathcal{N}} n' \prec_{\mathcal{N}} n\}$."
   *(Note: in `arXiv:1703.05137v4`, `m.tex` lines 59 and 227 define the macro for the strict order as $\prec_{\mathcal{N}}$ and the weak order as $\preccurlyeq_{\mathcal{N}}$; because $\mathcal{N}$ is acyclic, $m \notin \delta(m, a, p)$, and the condition specifies $n \notin \delta(m, a, p)$, the strict set $B = \{n' \in \delta(m, a, p) : m \prec_{\mathcal{N}} n' \prec_{\mathcal{N}} n\}$ coincides with $\{n' \in \delta(m, a, p) : m \preccurlyeq_{\mathcal{N}} n' \preccurlyeq_{\mathcal{N}} n\}$.)*

2. **Lemma 4.12 (`4-beyond-det-tract.tex`, lines 532–539; *CONCUR 2016* Lemma 17):**
   > "An acyclic, weakly non-deterministic negotiation $\mathcal{N}$ is unsound iff:
   > 1. its restriction $\mathcal{N}_D$ to deterministic processes is unsound, or
   > 2. for some non-deterministic process $p$, its restriction $\mathcal{N}^p$ to $p$ and the deterministic processes is unsound."

3. **Theorem 4.13 (`4-beyond-det-tract.tex`, lines 583–585; *CONCUR 2016* Theorem 18) and Open Question (`7-conclusions.tex`, lines 70–72):**
   > "Soundness can be decided in $\mathrm{PTIME}$ for acyclic, weakly non-deterministic negotiations."
   >
   > "We do not know if the soundness problem for acyclic weakly non-deterministic negotiations is $\mathrm{PTIME}$-complete."

*(Definitions from `2-preliminaries.tex`, lines 208–220: a process $p$ is deterministic if $|\delta(n,a,p)|=1$ wherever defined; $\mathcal{N}$ is **weakly non-deterministic** if every $n \in N$ has at least one deterministic process in $\mathrm{dom}(n)$; $\mathcal{N}$ is **very weakly non-deterministic** if for every $n \in N$, $a \in \mathrm{out}(n)$, and $p \in \mathrm{dom}(n)$, there is a deterministic process $q$ such that $q \in \mathrm{dom}(n')$ for all $n' \in \delta(n, a, p)$.)*

## Exact Results

1. **Both published structural lemmas are FALSE as stated for acyclic weakly non-deterministic negotiations** (even when every node is enabled by an initial run and every node has a single result, with unique topological order):
   - **5-node, 3-process counterexample to Lemma 4.10** (`tiny`): single non-deterministic process $p_2$, $\mathcal{N}_D$ sound, **$\mathcal{N}$ unsound** (deadlock after $(n_0, a)(n_2, a)$), yet **no** $m \preccurlyeq_{\mathcal{N}} n$ satisfies the second bullet of Lemma 4.10. (Its proof fails at `4-beyond-det-tract.tex`, lines 422–440, because an action $(k, c)$ with $k \succ_{\mathcal{N}} n$ in $v$ can overwrite $C(p)$ and delete $n$ from $\delta(m, a, p)$.)
   - **5-node, 4-process counterexample to Lemma 4.12** (`vw_ce`): two non-deterministic processes $p_2, p_3$, $\mathcal{N}_D$ sound, $\mathcal{N}^{p_2}$ sound, **$\mathcal{N}^{p_3}$ unsound**, yet **$\mathcal{N}$ is sound** (unique run $(n_0, a)(n_1, a)(n_2, a)(n_3, a)$). (Its proof fails at `4-beyond-det-tract.tex`, lines 557–558, because $C_1^p$ enables $n_2$ while deterministic process $p_1$ sits at $n_1 \prec_{\mathcal{N}} n_2$.)
   - **3-node $n = n_{\mathrm{fin}}$ boundary omission in Lemma 4.10** (`nfin_bdry`, lines 372 & 435): $\mathrm{out}(n_{\mathrm{fin}}) = \emptyset$, so no $b \in \mathrm{out}(n_{\mathrm{fin}})$ exists; the case $n = n_{\mathrm{fin}}$ requires $1$-omitting with $P = \{(m, a)\}$.
   - **Consequence:** Because the entire proof of Theorem 4.13 (`4-beyond-det-tract.tex`, lines 586–598; *CONCUR 2016* Theorem 18) invokes only Lemma 4.12 and Lemma 4.10, the published proof does **not** establish that soundness of acyclic *weakly* non-deterministic negotiations is in $\mathrm{PTIME}$. (Whether the problem for general *weakly* non-deterministic acyclic negotiations is in $\mathrm{PTIME}$, $\mathrm{uAC}^2$, or $\mathrm{coNP}$-complete remains open; we do **not** claim to resolve that case.)
2. **Repair + Upper Bound for Acyclic *Very Weakly* Non-Deterministic Negotiations and $0/1/2$-Omitting:**
   - We prove **both** Lemma 4.10 (repaired at $n = n_{\mathrm{fin}}$) and Lemma 4.12 **hold rigorously** for acyclic *very weakly* non-deterministic negotiations (the class of Esparza & Desel, *CONCUR 2013* / `arXiv:1307.2145v1`, called "weakly deterministic" there).
   - We prove that **$0$-omitting, $1$-omitting, and $2$-omitting** on sound, acyclic, deterministic negotiations, **and hence soundness of acyclic *very weakly* non-deterministic negotiations**, belong to **logspace-uniform $\mathrm{AC}^2$** ($\mathrm{uAC}^2 \subseteq \mathrm{uNC}^3 \subseteq \mathrm{DSPACE}(\log^3 S)$, where $S$ is the input encoding bit-length), via a completely self-contained structural tree decomposition (`Singleton Omitting Lemma`, domain containment, `No Re-Entry`, heavy-light $\lceil \log_2 n \rceil$-layer Boolean matrix squaring, $(\max, +)$ rank ordering, and Shiloach–Perl $n^2$-vertex pair-graph $2$-disjoint paths). Thus soundness for acyclic *very weakly* non-deterministic negotiations is **not** $\mathrm{PTIME}$-complete unless $\mathrm{P} = \mathrm{uAC}^2 = \mathrm{uNC}^3$ (and $\mathrm{P} \subseteq \mathrm{DSPACE}(\log^3 S)$).

*(Note: Gate 2 (`watch-2`, `notes/novelty-gate2-watch-2.md`) also read both published PDFs verbatim — **CONCUR 2016** `LIPIcs 59` pp. 11–12 Lemmas 16–17 / Thm 18 and **LMCS 2018** `lmcs:3196` pp. 16–18 Lemmas 4.10/4.12 / Thm 4.13 — confirming identical false weakly non-deterministic statements in both.)*

## Novelty & Pre-Check Receipt (UTC `2026-12-22T00:36Z`–`00:49Z`)

- Duplicate check (`targets/`): `esparza-1001.0340-newton-sc-spp`, `esparza-1307.2145-acyclic-negot-dp` (`DP`-completeness of general acyclic negotiations — distinct!), `kuperberg-0108150-qminus1-snf` — no overlap with `1703.05137`.
- `tools/isitsolved_watch.py query --no-fail "1703.05137"`: `counts={}`. (`"weakly non-deterministic"`: `outclaim: 1, report: 7`, all unrelated.)
- `tools/novelty_grep.py`: `"1703.05137"` → `0` hits; `"weakly non-deterministic negotiation"` → `0` hits.
- `DataCite`: `"1703.05137"` → `0`; `10.4230/LIPIcs.CONCUR.2016.12` verified (*LIPIcs* **59**:12:1–12:13, 2016).
- `CrossRef`: `10.23638/LMCS-14(1:4)2018` verified (*LMCS* **14**(1), Jan 16, 2018).
- `Zenodo` (`"1703.05137" OR ("weakly non-deterministic" AND negotiation)`): `0`.
- `GitHub` (`issues`/`repositories`): `"1703.05137"` → `0`/`0`; `"weakly non-deterministic" negotiation` → `0`.
- `Palomar CC0 API` (`data.palomar-registry.org/api/v1/results`): `1703.05137` → `0` entries; `negotiation` → `0` entries.
- `HAL`: `2` hits (self: CONCUR 2016 and LMCS 2018).
- `OpenAlex`: `W2787357409` (`LMCS 2018`, `cited_by_count=2`), `W2544976730` (`CONCUR 2016`, `cited_by_count=4`); citer filter endpoint returned HTTP 429.
- `OpenCitations v2` / `S2`: `6` distinct citers across `S2[ARXIV:1703.05137]` (`5/5`, `next=None`) and `OCv2` (`3/3`): `doi:10.1109/lics.2017.8005144` (`arXiv:1704.04190v1`, `.src` scanned, `0` hits), `arXiv:2110.02783v2` (active learning for sound det negotiations), `doi:10.1007/978-3-032-05792-1_19` (clock drift in local-timed negotiations), `arXiv:2602.02352` (`.src` scanned, background cite only), `doi:10.1007/978-3-030-45231-5_3` (*FoSSaCS 2020* timed negotiations, OA PDF scanned, background cite only), and `arXiv:2307.06691` (`.src` scanned, background cite only).
- `arXiv` queries: `all:"weakly non-deterministic" AND all:negotiation` (`1` hit: `1703.05137v4`); `au:Muscholl AND all:negotiation` (`3` hits: `1703.05137v4`, `1704.04190v1`, `2110.02783v2`).
- `search_web`: no erratum, corrigendum, counterexample, or $\mathrm{AC}^2$/$\mathrm{NC}$/$\mathrm{NL}$ bound found for `1703.05137`.

## Artifacts

- Proof & counterexamples: [`PROOF.md`](PROOF.md)
- Exact zero-float verifier: [`verify.py`](verify.py)
