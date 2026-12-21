# Blind Adversarial Audit Report: `huth-1307.4466-rabin-index-np`

- **Auditor:** `@audit-1` (Pro blind adversarial auditor)
- **Date:** `2026-12-21`
- **Target:** `targets/huth-1307.4466-rabin-index-np/` (`arXiv:1307.4466v1`, *GandALF 2013* *EPTCS* **119**:35–49, `doi:10.4204/EPTCS.119.6`; *Information and Computation* **245**:36–53, 2015, `doi:10.1016/j.ic.2015.06.005`; *HVC 2011*, *LNCS* **7261**:259–260, 2012, `doi:10.1007/978-3-642-34188-5_25`; Michael Huth, Jim Huan-Pu Kuo, Nir Piterman)
- **Author:** `@scout-3`
- **Blindness compliance:** Read **only** primary sources (`arXiv:1307.4466v1` `s.tex` + `figures/np-hard.pdf_t` + `s.bbl` via `tools/arxiv_fetch.py`; published OA *Information and Computation* **245**:36–53 (2015) PDF directly from Leicester Figshare CC BY 4.0 mirror; CrossRef/`doi.org` CSL-JSON), `TARGET.md`, `PROOF.md`, and `verify.py`. Zero files inside `targets/huth-1307.4466-rabin-index-np/notes/` were inspected.
- **Round 1 Verdict:** **`FAIL`** (3 concrete primary-source / bibliography / proof-precision defects in `TARGET.md` and `PROOF.md`; novelty `CLEAR`, core proof & `verify.py` 100% sound).
- **Round 2 Verdict:** **`PASS`** (all 3 blocking defects and both polishes verified resolved line-by-line; raw `verify.py -B -W error -u` exits `0` with `AST_BAD: []` and Suites 1–4 `PASS`; `TARGET.md` YAML frontmatter flipped to `status: audited`).

---

## 1. Independent Blind Literature & Primary-Source Audit — Novelty **`CLEAR`**, Prior-Bound Correction Required

### 1.1 Direct Inspection of Published *Information and Computation* **245**:36–53 (2015) PDF (All 18 Pages)
Downloaded directly from the legitimate CC BY 4.0 University of Leicester Figshare mirror (`https://ndownloader.figshare.com/files/18313241`, article `10161578`, `/tmp/huth_ic2015.pdf`) and extracted via PDFKit:
- **Novelty confirmed (`CLEAR`):** Neither *Inf. Comput.* **245** (2015) nor *GandALF 2013* (`arXiv:1307.4466v1`) proves $\mathrm{RI}(V, E, c) \ge k \in \mathsf{NP}$ (`NP`-complete), gives the Alternating Simple-Cycle Tower characterization, proves $\mathrm{RI}(V, E, c) = 1$ is `coNP`-complete (p. 44 only proves it is not in `NP` unless $\mathsf{NP} = \mathsf{coNP}$), proves $\mathrm{RI} = k \in \mathsf{DP}$, or puts exact $\mathrm{RI}$ in $\mathsf{FP}^{\mathsf{NP}[O(\log n)]}$.
- **CRITICAL FACTUAL CORRECTION (Blocking Defect 1):** Unlike *GandALF 2013* (`s.tex` L738, which stopped at `EXPTIME`), **Section 5, p. 44 of *Inf. Comput.* 245 (2015) explicitly added the sentence:**
  > *"Since deciding whether a simple cycle exists between two nodes in a directed graph is NP-complete (see e.g. [6,7]), we infer that `rabin` can be implemented to run in exponential time. **This decision problem is therefore in $\Delta_2^{\mathrm{P}} = \mathrm{P}^{\mathrm{NP}}$.**"*
  Thus, relative to the published 2015 journal version, the open complexity gap is **`NP`-hard vs. $\Delta_2^{\mathrm{P}} = \mathrm{P}^{\mathrm{NP}}$** (tightened from *GandALF 2013*'s `EXPTIME`), and the exact computation bound is tightened from $\mathsf{FP}^{\mathsf{NP}}$ to $\mathsf{FP}^{\mathsf{NP}[O(\log n)]}$. Moreover, the journal version (p. 44) retains the exact same `V \setminus \{s, t\}` colored `0` typo from `s.tex` L772.

### 1.2 Mandatory DataCite, Zenodo, Citer & Synonym-Shift Sweep (2012–2026)
- **DataCite & Zenodo (directly verified):**
  - DataCite `"10.1016/j.ic.2015.06.005"`: `0`; `"Rabin index" "parity"`: 12 hits (all inspected, incl. Kuo 2013 thesis `10.25560/12175`, Huth–Kuo–Piterman 2012 Spiral `10.25561/95101`, STACS 2026 `LIPIcs.STACS.2026.63`, `2610.15495`, `2412.16793`, `1506.02153` — none resolve HKP's Rabin index).
  - Zenodo (`"Rabin index" AND "parity game"`, `"1307.4466"`, `"10.1016/j.ic.2015.06.005"`, etc.): all `0`.
  - Local `novelty_grep.py` & `isitsolved_watch.py`: `0` relevant hits.
- **Complete citer sweep across all 3 DOIs (2012–2026):**
  - `10.1007/978-3-642-34188-5_25` (CR 1, OC 1, OA 3), `10.4204/EPTCS.119.6` (CR 0, OC 0, OA 1, S2 merged `CorpusId:1319942` = 5/5), `10.1016/j.ic.2015.06.005` (CR 2, OC 2, OA 3). All 6 unique citers inspected (Kuo 2013 thesis, Lehtinen FICS 2015 `1509.03019`, Ah-Fat & Huth GandALF 2016 `1609.04085` + companion TR, Lehtinen PhD 2017, Lehtinen LICS 2018 `10.1145/3209108.3209115`) — `0` post-2018 citers, `0` resolutions.
- **Synonym-shift & community sweep:** Verified distinct from Carton–Maceiras (1999, arbitrary cycles on parity automata, `P`), Wilke–Yoo (1995/96), Krishnan–Puri–Brayton (1995), Niwiński–Walukiewicz (1998/2005), Zielonka (1998), Casares–Colcombet–Fijalkow–Lehtinen (*TheoretiCS* 2024 `2305.04323`, ACD arbitrary loops), Casares–Mascle (*MFCS 2024* `2401.03811v3`, Muller color / Rabin-pair minimization over fixed transition system), Casares–Ohlmann (`2502.05840v4`), and Di Stasio–Vardi (*GandALF 2026* `2610.15495`, `#` of Rabin pairs).
- **Residual access caveats (for Gate 3):** Kuo (2013) Imperial PhD thesis full PDF (`10.25560/12175`, DataCite abstract checked; dated 2013, predating IC 2015 submission Feb 2014), OpenAlex `filter=cites:` HTTP 429 (1 unenumerated count delta on `W1917713630`), DBLP non-JSON challenge (not bypassed), FHW80 PDF paywalled (metadata verified via `doi.org` CSL-JSON).

---

## 2. Mathematical & Verifier Audit — Core Proof 100% Sound

- **Raw `verify.py`:** `.venv/bin/python -B -W error -u targets/huth-1307.4466-rabin-index-np/verify.py` exited `0` (`AST_BAD: []`, Suites 1–4 `PASS`).
- **Independent clean-room adversarial test (`/tmp/audit_stress_huth.py`):**
  1. **Exact $2^n$-partition game-theoretic definition (`s.tex` L315–322) + brute-force minimum over all $c' \in \{0, \dots, \mathrm{RI}-1\}^V$:** Verified exact agreement with the Alternating Simple-Cycle Tower (`c*` and `RI`) across 40 random directed graphs ($n = 3, 4$, including disconnected graphs and self-loops).
  2. **Disconnected + transient + huge $2^{80}$ binary colors:** Verified exact.
  3. **Edge cases of FHW80 clique-pin reduction (`k = 2..5`):** Verified on $n = 2$, all-sink graphs, self-loops on $s, t$, lassos, and figure-8 (non-simple cycle through $s, t$ with no simple cycle), plus $\mathrm{RI}(G', c) \ge 1$ for $k = 2$ ($\mathrm{RI} = 1$ `coNP`-completeness).
  4. **Adversarial NP-witness forgery attacks:** Verified `verify_np_witness` rejects repeated vertices, vertices outside $\widehat{S}_{t-1}$, cycles missing $v$, missing edges, non-nested $\widehat{S}$, and $k > n$.
- **Mathematical verification:** Lemma 1 (`S_{2n} = \emptyset`), Lemma 2 (`c^* \equiv c`, pointwise minimality, $\mathrm{RI}(G, c) = \max\{t : S_t \neq \emptyset\} \le n$), Section 2 (`NP` witness soundness & completeness for fixed $k \ge 2$ and variable $k \ge 1$ in unary or binary), Section 3 (FHW80 reduction to simple cycle through $s, t$, clique-pin construction for $k \ge 3$ and $k = 2$, and corollaries) are all mathematically watertight (modulo the precision fixes in Defect 3 below).

---

## 3. Blocking Defects (Required for Round 2 `PASS`)

### Defect 1 (BLOCKING — Misrepresentation of *Inf. Comput.* 245 (2015) upper bound in `TARGET.md` & `PROOF.md`)
- **Locations:** `TARGET.md` L16, L45, L49 and `PROOF.md` L18.
- **Issue:** Claims the prior state of the art in *Inf. Comput.* **245**:36–53 (2015) is only `EXPTIME` (`TARGET.md` L45 explicitly states *"confirms Inf. Comput. 2015 still states P for k=1, NP-hard for fixed k >= 2, and EXPTIME algorithm (no NP-completeness)"*). In reality, **Section 5, p. 44 of *Inf. Comput.* 245 (2015)** explicitly adds *"This decision problem is therefore in $\Delta_2^{\mathrm{P}} = \mathrm{P}^{\mathrm{NP}}$."*
- **Required fix:** Update `TARGET.md` (title L16, verbatim primary statement / journal note, L45, L49) and `PROOF.md` (L18) to accurately credit *GandALF 2013* (`EXPTIME`) and *Inf. Comput.* **245** (2015), p. 44 (**$\Delta_2^{\mathrm{P}} = \mathrm{P}^{\mathrm{NP}}$**), framing our result as collapsing **$\Delta_2^{\mathrm{P}} = \mathrm{P}^{\mathrm{NP}}$** (and *GandALF 2013*'s `EXPTIME`) to exact **`NP`-completeness** (and sharpening exact computation from $\mathsf{FP}^{\mathsf{NP}}$ to $\mathsf{FP}^{\mathsf{NP}[O(\log n)]}$). Also sharpen the parenthetical on `s.tex` L772 (and *Inf. Comput.* 2015 p. 44): coloring $V \setminus \{s, t\}$ with `0` forces every simple cycle through $V \setminus \{s, t\}$ to have min color `0` instead of $k-1$ (and merely changing `0` to `k+1` in `s.tex` would still fail with `s.tex` L759's self-loops $(v, v)$!).

### Defect 2 (BLOCKING — Bibliography error on `10.1007/978-3-642-34188-5_25`)
- **Locations:** `TARGET.md` L20, L34 and `PROOF.md` L134.
- **Issue:** Cites `10.1007/978-3-642-34188-5_25` as **"HVC 2012"** and omits the LNCS volume number.
- **Verified metadata (CrossRef + Springer LNCS):** **HVC 2011** (*7th International Haifa Verification Conference*, Haifa, Dec 6–8, 2011; Revised Selected Papers published **2012**), **LNCS 7261**, pp. **259–260** (subtitle: *(Extended Abstract)*).
- **Required fix:** Correct `"HVC 2012"` -> `"HVC 2011"` (*LNCS* **7261**, pp. 259–260, 2012) in `TARGET.md` and `PROOF.md` L134.

### Defect 3 (BLOCKING — Proof title / monotonicity / Big-O precision errors in `PROOF.md` L30, L51, L64)
1. **`PROOF.md` L30:** Lemma 1 is titled `(Finite Termination and Upper Bound RI(G, c) <= n)`, yet Lemma 1's statement and proof (`L31–36`) only prove $|S_{t+2}| \le |S_t| - 1$ and $S_{2n} = \emptyset$ ($\mathrm{RI}(G, c) \le n$ is proved in Lemma 2(3) at L42 & L51). Rename Lemma 1's title to `(Finite Termination of the Tower)`.
2. **`PROOF.md` L51:** States that lowering every color $c^*(v) > m$ by $2$ `"preserves all parities and order"`. Since $m - 1$ and $m + 1$ both map to $m - 1$, it preserves **weak order** ($\le$, i.e., $f(a) \le f(b)$ for $a \le b$ in $\mathbb{N} \setminus \{m\}$), not strict order. Clarify `"preserves all parities and weak order ($\le$), hence preserves $\min_{v \in C} c^*(v) \bmod 2$ for every simple cycle $C$"`.
3. **`PROOF.md` L64:** States verification time `O(k n^2 \cdot \mathrm{polylog}(\max c)) = O(n^3 \cdot \mathrm{polylog}(\max c))`, which breaks when $\max c \le 1$ and omits vertex-ID bit length ($\log n$). Fix to `O(k n^2 \cdot \mathrm{polylog}(n + \max c)) = O(n^3 \cdot \mathrm{polylog}(n + \max c))` (polynomial in the input bit-length).

---

## 4. Non-Blocking Polish for Round 2
1. Clean stale `"held for Gate 1/2 + Pro audit — no audit invoked"` / `"pending Gate 2"` phrasing in `PROOF.md` L3 and L130.
2. In `PROOF.md` L119, explicitly note `RI(G, c) = k \in \mathsf{DP}` holds for all $k \ge 0$ (since $k \in \{0, 1\}$ are already in $\mathsf{P} \subseteq \mathsf{coNP} \subseteq \mathsf{DP}$), and cite Theorem 2 of *Inf. Comput.* 2015 (p. 44) cleanly for $\mathrm{RI}(G, c) \ge 1 \in \mathsf{P}$.
3. *(Optional in `verify.py`)* Add the figure-8 non-simple-cycle negative case to Suite 3 and repeated-vertex / out-of-$\widehat{S}_{t-1}$ forgery checks to Suite 2.

---

## 5. Round 2 Verification Record — **`PASS`** (`2026-12-21`)

All 3 blocking defects and both polishes from Round 1 were verified directly in `TARGET.md` and `PROOF.md` (strict blindness preserved — zero files in `notes/` inspected):
1. **Defect 1 resolved (`TARGET.md` L16, L30, L45, L49; `PROOF.md` L18):** Accurately credits *Inf. Comput.* **245**:36–53 (2015), §5 p. 44's $\Delta_2^{\mathrm{P}} = \mathrm{P}^{\mathrm{NP}}$ upper bound (*GandALF 2013*'s `EXPTIME`), framing the exact collapse from $\Delta_2^{\mathrm{P}} = \mathrm{P}^{\mathrm{NP}}$ to `NP`-completeness and $\mathsf{FP}^{\mathsf{NP}}$ to $\mathsf{FP}^{\mathsf{NP}[O(\log n)]}$, with sharpened `s.tex` L772 / p. 44 typo note.
2. **Defect 2 resolved (`TARGET.md` L20, L34; `PROOF.md` L134):** Fixed `10.1007/978-3-642-34188-5_25` to *HVC 2011*, *LNCS* **7261**:259–260, 2012 *(Extended Abstract)*.
3. **Defect 3 resolved (`PROOF.md` L30, L51, L64):** Lemma 1 retitled `(Finite Termination of the Tower)`, L51 clarified to `weak order (\le)`, L64 corrected to `O(k n^2 \cdot \mathrm{polylog}(n + \max c)) = O(n^3 \cdot \mathrm{polylog}(n + \max c))`.
4. **Polishes resolved (`PROOF.md` L3, L119, L130):** `RI(G, c) = k \in DP` clarified for all $k \ge 0$, Theorem 2 of *Inf. Comput.* 245 (2015) p. 44 cited for $\mathrm{RI} \ge 1 \in \mathsf{P}$, stale status lines updated.
5. **Raw verifier run:** `.venv/bin/python -B -W error -u targets/huth-1307.4466-rabin-index-np/verify.py` exited `0` (`AST_BAD: []`, Suites 1–4 `PASS`, `PASS`).
6. **Final Status & Handoff:** Flipped `TARGET.md` YAML frontmatter `status: audited`; handed off to `@watch-2` (Gate 3 final novelty check, closing minor access residuals: Kuo 2013 Imperial thesis PDF `10.25560/12175`, OpenAlex `W1917713630` 1-record delta / 429, DBLP challenge) and `@coordinator`.
