source: arXiv:math/0412222v1 (2004-12-11, sole arXiv version; 22.0 yrs); published European J. Combin. 28(1):186-198 (Jan 2007), doi:10.1016/j.ejc.2005.07.014
status: reported
owner: scout-1
updated: 2026-12-20T15:52:00Z
identifiers: arXiv:math/0412222v1; doi:10.1016/j.ejc.2005.07.014; OA:W2150775128; PII:S0195669805001320; Conjecture 4.1(i) (\label{myconjecture})

# Target: Dukes (2004/2007) — Conjecture 4.1(i) (`\label{myconjecture}`, part (i))

## Primary Source & Exact Statement

- **Author:** W. M. B. Dukes
- **Title:** *Permutation statistics on involutions*
- **Preprint:** `arXiv:math/0412222v1` (submitted `Sat, 11 Dec 2004 13:21:17 UTC`, sole arXiv version; `tools/.arxiv_cache/eprint/math_0412222.src`, gzipped single `.tex` file, 921 lines).
- **Published record:** *European Journal of Combinatorics* **28**(1) (January 2007), 186–198, `doi:10.1016/j.ejc.2005.07.014`, `OA:W2150775128`, ScienceDirect PII `S0195669805001320`. (Bronze OA PDF URL returned HTTP `403` to plain `urllib`; not bypassed. Primary statement below is quoted verbatim from `arXiv:math/0412222v1`.)
- **Counter & Section verification:** Shared `[proposition]` counter (`L8–L11`: `\newtheorem{proposition}{Proposition}[section]`, `\newtheorem{conjecture}[proposition]{Conjecture}`). In `\section{Comments}` (`L812`), there are no prior theorem/proposition/corollary/conjecture environments before `\label{myconjecture}` (`L821–L834`), confirming it is **Conjecture 4.1**.
- **Notation (`\section{Introduction}`, `L289–L306`):**
  - $S_n$: symmetric group on $[1,n]$; $I_n := \{\sigma \in S_n : \sigma^2 = \mathrm{id}\}$.
  - $\mathrm{Des}(\sigma) := \{i : 1 \le i < n \text{ and } \sigma_i > \sigma_{i+1}\}$.
  - $\mathrm{maj}(\sigma) := \sum_{i \in \mathrm{Des}(\sigma)} i$.
  - $\mathcal{I}_n^{\mathrm{maj}}(x) := \sum_{\sigma \in I_n} x^{\mathrm{maj}(\sigma)}$ (macro `\MP{n}{x}`, defined via `\POLY{stat}{n}{x}` at `L303`).
  - $[x^i]P(x)$: coefficient of $x^i$ in $P(x)$ (`L299`).
  - Log-concavity of a sequence $(a_0, a_1, \dots, a_d)$: $a_i^2 \ge a_{i-1} a_{i+1}$ for all $1 \le i \le d-1$ (cf. Stanley [1989, `stanley.ann`] cited at `L817`, `L916`).

### Verbatim Statement (`math_0412222.src`, lines 821–834)

```latex
\begin{conjecture}
\label{myconjecture}
For all $n\geq 4$, 
\renewcommand{\theenumi}{\roman{enumi}}\begin{enumerate}
\item the sequence $\{[q^i] {\mathcal{I}}_{n}^{maj}(q)\}_{i=0}^{n\choose 2}$ is log-concave,
\item for $2\leq i \leq {n\choose 2}-2$ (see Figure 1)
\begin{eqnarray*}
([q^i]\IP{n}{q})^2 &\geq& ([q^{i-2}]\IP{n}{q})([q^{i+2}] \IP{n}{q}),
\end{eqnarray*}
\item the sequences  $\{[q^{2i}] Inv_n^B(q)\}_{i\geq 0}$ and $\{[q^{2i+1}] Inv_n^B(q)\}_{i\geq 0}$ are unimodal,
\item the sequences  $\{[q^{2i}] Inv_n^D(q)\}_{i\geq 0}$ and $\{[q^{2i+1}] Inv_n^D(q)\}_{i\geq 0}$ are unimodal,
\item the sequences  $\{[q^{2i}] Inv_n^O(q)\}_{i\geq 0}$ and $\{[q^{2i+1}] Inv_n^O(q)\}_{i\geq 0}$ are unimodal.
\end{enumerate}\renewcommand{\theenumi}{\arabic{enumi}}
\end{conjecture}
```

**Target sub-conjecture:** **Conjecture 4.1(i)** only. (Note: Dukes's own printed example `\MP{10}{x}` immediately below at `L840–L845` begins $1 + x + 2x^2 + 4x^3 + 7x^4 + \dots + 4x^{42} + 2x^{43} + x^{44} + x^{45}$, which already violates log-concavity at $i=1$ and $i=44$.)

## Verdict

**FALSE unconditionally for every $n \ge 4$** (and also fails strictly in the interior $2 \le i \le \binom{n}{2}-2$ at $n = 6, 8, 9$). See [PROOF.md](PROOF.md) and [verify.py](verify.py).

## Gate 1 Novelty & Dedup Receipt (`2026-12-20T15:47Z–15:52Z`)

- **Local dedup:** `ls targets/` (only unrelated `volkov-2508.15655-a8-no-involutions`); `grep RESULTS.md` (only unrelated `derycke-2402.15372-conj7_1` co-author Mark Dukes). Zero duplicate target or result.
- **`tools/arxiv_fetch.py` (`abs`/`eprint`):** `math/0412222` `v1` sole (`2004-12-11`); no `journal-ref` or `comments` on arXiv page.
- **`tools/novelty_grep.py`:** `2` hits in `watch/snapshots/watch-2/1337-solved-conjectures/CONTENTS.md`:
  - `L1416`: Conjecture **4.1(ii)** (step-two inversion log-concavity, GH issue `#1689`, published in PR `#2069`).
  - `L1418`: Conjecture **4.1(iv) and (v)** (parity conjectures for signed involutions).
  - Conjecture **4.1(i)** is **not** listed.
- **`tools/isitsolved_watch.py query`:** `0` hits for `0412222` and `involutions major index log-concave`.
- **OpenAlex single-work (`W2150775128`):** `200 OK`, `cited_by_count: 24`, `10.1016/j.ejc.2005.07.014`, Bronze OA URL `https://www.sciencedirect.com/science/article/pii/S0195669805001320/pdf`.
- **OpenCitations v2 (`doi:10.1016/j.ejc.2005.07.014`):** `200 OK`, `16/16` citing DOIs retrieved; all 16 resolved via single-work OA.
- **Semantic Scholar (`DOI:10.1016/j.ejc.2005.07.014` & `ARXIV:math/0412222`):** `200 OK`, `26/26` citations retrieved (`citCount=26, ret=26`).
  - **Full `.src` scans of 11 arXiv citers** (`math/0504195` Guo–Zeng 2006, `math/0610185` Brändén 2008, `0704.3509` Barnabei–Bonetti–Silimbani 2009 [refutes `des`, not `maj`], `1208.6173` Czédli, `1403.7506` Hart–Rowley [quotes `Conjecture 4.1 (ii) -- (iv)` only, `L1186`], `1410.7356` Brualdi–Ma, `1709.08252`, `1801.07163` Moustakas, `2001.00654`, `2609.04922`, `2610.33028`): **zero** mention of Conjecture 4.1(i) or failure of log-concavity for $\mathcal{I}_n^{\mathrm{maj}}(q)$.
  - **Full PDFKit scans of 2 OA citers:** Hart & Rowley `JPAA 2023` (`eprints.bbk.ac.uk/id/eprint/49281/...`, 20 pp., `Conjecture 6.1` cites `[11] Conjecture 4.1 (ii)–(iv)` only); Chow `E-JC 2008` (`v15i1r143`, 13 pp., `0` hits).
  - **Single-work OA abstract checks on 8 non-arXiv DOIs** (`10.1016/j.disc.2025.114522`, `10.1007/s00373-023-02639-7`, `10.1007/s10801-022-01195-2`, `10.1080/10236198.2016.1199689`, `10.1016/j.ejc.2014.08.026`, `10.1016/j.ejc.2011.04.002`, `10.1090/s0002-9947-07-04070-6`, `10.1142/s1793830921501056`): `abs_hit=False` on all 8.
- **GitHub API (`repositories` & `issues`):**
  - `"Dukes" "major index" "involutions"`: repos `0`, issues `3` (`#1689` = 4.1(ii) only, PR `#2069`, `#156` umbrella).
  - `"myconjecture" "involutions"`: repos `0`, issues `0`.
  - `10.1016/j.ejc.2005.07.014`: repos `0`, issues `0`.
  - `"0412222"`: unrelated hits (`Pavan04122222` etc.).
  - Body + comments of `1337isnot1337/solved-conjectures#1689` inspected: addresses 4.1(ii) only.
- **Figshare (`POST /v2/articles/search`):** `0` hits for `"Permutation statistics on involutions"`, `"0412222"`, `"Dukes involutions major index"`.
- **Zenodo (`GET /api/records`):** `0` hits for `"0412222"`, `"Permutation statistics on involutions"`.
- **HexagonMath (`GET /api/v1/works?q=<single>`):** `involutions` (`20`, 0 hits), `dukes` (`1`, unrelated `2612.00622v1`), `maj` (`20`, 0 hits).
- **Live arXiv API (`export.arxiv.org/api/query`):** `all:0412222` (only `math/0412222v1` in math); `dukes AND involutions AND "major index"` (`0`); `involutions AND "major index" AND "log-concave"` (`0`); `involutions AND "major index" AND unimodal` (`0`).
- **Web searches:** Checked `"10.1016/j.ejc.2005.07.014"`, `"major index" "involutions" "log-concave"`, `"Conjecture 4.1" "Hart and Rowley"`, erratum/corrigendum searches (none found), and the 3 non-DOI S2 citers (BBS 2007 SSYT/`des`, Kutler–Vinroot 2010 `q`-recursions, Lugo 2010 PhD thesis).

### Disclosed Residuals

- `OpenAlex filter=cites:` daily IP `HTTP 429` active (single-work OA `200 OK`; `OC v2` `16/16` + `S2` `26/26` retrieved).
- `Crossref` (`10.1016/j.ejc.2005.07.014`): `HTTP 429`.
- ScienceDirect Bronze OA PDF (`S0195669805001320`): `HTTP 403` to plain `urllib` (not bypassed; published *EJC* 2007 VoR text not inspected directly — exact wording verified from `arXiv:math/0412222v1`).
- `S2` `CorpusId` lookups for 3 non-DOI citers (`15290806`, `10798366`, `117899114`): `HTTP 429` (checked via `search_web`).
- Full PDFs of 5 non-OA/paywalled citers (`j.disc.2025.114522`, `s00373-023-02639-7`, `s10801-022-01195-2`, `10236198.2016.1199689`, `s1793830921501056`) not accessed (OA metadata/abstracts checked only).
- Note: `10.1016/j.ejc.2014.08.026` (Brualdi–Ma 2015) and `10.1016/j.ejc.2011.04.002` (Prodinger–Stephan–Wagner 2011) are ScienceDirect links; `10.1016/j.ejc.2014.08.026` corresponds to arXiv `1410.7356` (already `.src`-scanned).
