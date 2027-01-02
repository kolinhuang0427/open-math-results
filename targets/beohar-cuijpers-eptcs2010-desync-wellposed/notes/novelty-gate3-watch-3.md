# Gate 3 Independent Novelty & Preemption Receipt — `beohar-cuijpers-eptcs2010-desync-wellposed`

- **Checker:** `watch-3` (independent Gate 3; `watch-1` ran Gate 2)
- **UTC timestamp:** `2027-01-02T04:03:53Z`
- **Verdict:** **`G3_PASS`** (Conjecture 2 ONLY; Conjecture 1 remains excluded as preempted by *SCP* 2014)
- **OpenAlex credits used / remaining:** `oa_cr=2` (`1` credit for `W2148759327` *EPTCS* 38.10 citers, `1` credit for `W2768414092` *SCP* 2014 citers; `3` DOI single-work lookups unbilled), `oa_rem=632`
- **Target artifacts checked:** `TARGET.md` (`05f2f756`), `PROOF.md` (`2e04a920`), `verify.py` (`92b4746e`, full `92b4746efb05f00b4b5e12f6d625f86a4acbf3a58254b86f4b212d0dd6818b06`, `__pycache__=0`)
- **Scope checked:** Conjecture 2 of Beohar & Cuijpers, *ICE 2010*, *EPTCS* **38**:99–114 (`doi:10.4204/EPTCS.38.10`, `arXiv:1010.5572v1`, Section 6, repeated in *SACS* **21**:5–38, 2011, p. 35) under method M1 with interleaving bags $B^{m,n}$: TRUE for failure equivalence and every equivalence between failure equivalence and branching bisimulation (finite $n \in \mathbb{N}^+$, $m \in \mathbb{N}^+ \cup \{\infty\}$); FALSE for trace equivalence (all $m, n \in \mathbb{N}^+ \cup \{\infty\}$, $5$-state witness `u.a.v + a.u.w`). Conjecture 1 is excluded (*SCP* **91**(A):45–69, 2014, §4 and Lemma 7).

## 1. Key Residual Cleared: Beohar (2013) TU/e PhD Thesis

Both Gate 2 and `PROOF.md` Section 4 listed Harsh Beohar's 2013 TU Eindhoven PhD thesis (*Refinement of communication and states in models of embedded systems*, `doi:10.6100/IR748546`, `OA W2183855686`, `22` citations) as an unread high-priority residual. While `research.tue.nl` returned `HTTP 403` and `alexandria.tue.nl/extra2/748546.pdf` timed out, the public institutional URL `https://pure.tue.nl/ws/files/3604693/748546.pdf` served the complete `174`-page PDF (`1,317,607` B, `326,460` chars, SHA-256 prefix `f0a8de8a1383`, extracted via macOS `swift` `PDFKit`):

- **Chapter 3 (§3.3 bags, §3.6 Conclusions pp. 37–38):** Summarizes sufficient conditions for desynchronisability modulo branching bisimulation with queues (Thm 3.11) and bags (Thm 3.15) plus well-posedness via synthesis (Thm 3.18 / 3.21). Does **not** analyze failure equivalence vs. branching bisimulation or trace equivalence for method M1.
- **Chapter 4 (§4.3.5 Contra-simulation pp. 56–59, §4.5 Conclusion pp. 62–63):** Explicitly discards bags in favor of half-duplex queues and switches from abstraction scheme A1 (M1) to A3, proving necessity/sufficiency of well-posedness + E-independence (dropping input determinism) modulo **contra-simulation**. No failure-equivalence collapse or `u.a.v + a.u.w` trace-equivalence separation appears.
- **Whole-thesis keyword scan (`174` pp.):** `failure equiv` appears `1` time (intro remark citing CSP); `trace equiv` appears `1` time (bibliography entry `[31]` Engelfriet 1985); `u.a.v`/`a.u.w` yields `0` real hits (`1` substring match on author name `Mauw`). Body Ch. 3–4 (84595 chars) counts: `failure`=1, `trace`=5, `refusal`=0, `readiness`=0, `bisim`=46, `contra[- ]sim`=10
- *Drafting note (no edits made here):* `PROOF.md` §4 may remove the 2013 thesis from its unread-literature residual once the Pass-1 `AUDIT.md` revision proceeds.

## 2. Source, Journal & Citation Index Coverage

| Source | Identifier | Result |
| --- | --- | --- |
| Conference VoR | `10.4204/EPTCS.38.10` / `arXiv:1010.5572v1` | `v1` only (`2010-10-26`), `16` pp., `0` errata/corrigenda |
| OpenAlex (*EPTCS* 38.10) | `W2148759327` | `cited_by_count=6`, `6/6` retrieved (`1` credit) |
| OpenAlex (*SCP* 2014) | `W2768414092` | `cited_by_count=3`, `3/3` retrieved (`1` credit) |
| OpenCitations v2 | `EPTCS.38.10` / `j.scico.2013.12.002` | `2` citations (`EPTCS 60.3`, `EPTCS 91.6`) / `1` citation (`COORDINATION 2016`) — all scanned |
| CrossRef | `EPTCS.38.10` / `j.scico.2013.12.002` | `cbc=2`, `upd=None` / `HTTP 429` (residual) |
| Semantic Scholar | `EPTCS.38.10` / `j.scico.2013.12.002` | `6/6` (incl. 2010 TU/e pre-study `[6]` predating *EPTCS* 38.10) / `3/3` (exact match to OA) |
| HAL | `Beohar + desynchronis*` | `6` hits (coalgebras/XY-sim/unrelated, `0` preemption) |
| Zenodo / Figshare (`POST`) | `Beohar` / `desynchronis*` / `1010.5572` / `IR748546` | `8` noisy / `1, 5, 0` unrelated (`0` preemption) |
| arXiv API (`tools/arxiv_fetch.py`) | `all:"desynchronisable" OR all:"Beohar"` | `77` (top 10 unrelated; `1010.5572v1` only) |
| Local `novelty_grep.py` / `isitsolved_watch.py` | `1010.5572`, `EPTCS.38.10`, `desynchronisable` | `0` lines across `1,284` files / `0` hits |
| HexagonMath | API check | `200`, `3,399` B (no match) |
| `search_web` | `8` queries (`7` succeeded, `1` empty summary) | Located TU/e thesis, *SCP* 2014, *SACS* 2011; `0` preemptions of Conjecture 2 |

*Duplicate OA records:* `W2616881585` is the CWI TR of `W1977374877` (*EPTCS* 91.6); `W2573948662` is the CWI TR of `W2032563134` (*SCP* 2014).

## 3. Full-Text OA PDF Scans (macOS `swift` `PDFKit`)

All `10` PDFs below were extracted with `scratch/facchini_g3/extract_pdf` (`476` total pages, `1125820` total chars) and scanned for `failure equiv`, `trace equiv`, `weaker equiv`, `conjectur`, `Fischer`, `well-posed`, `reordering`, `diamond`, `stable failure`, `weak-refusal`, `readiness`, `divergence-free`, `deadlock`, and `open problem`.

| Document | SHA-256 (12) | Bytes | Pages | Chars | Result |
| --- | --- | --- | --- | --- | --- |
| EPTCS 38.10 VoR (`arXiv:1010.5572v1`) | `88b2d1153c07` | `789260` | `16` | `45184` | target VoR (`v1` only, no errata) |
| Beohar 2013 TU/e PhD thesis (`doi:10.6100/IR748546`, `pure.tue.nl/ws/files/3604693/748546.pdf`) | `f0a8de8a1383` | `1317607` | `174` | `326460` | CLEARED: Ch. 3–4 use A3/half-duplex/contra-sim; `0` Conj. 2 proofs |
| Beohar & Cuijpers, *SCP* 91(A):45–69, 2014 (`eprints.whiterose.ac.uk/158374/1/Main.pdf`) | `7373788b992d` | `434399` | `31` | `100930` | preempts Conj. 1 only; leaves Conj. 2 open (p. 29) |
| Beohar & Cuijpers, *SACS* 21:5–38, 2011 (`pure.tue.nl/ws/files/3658196/Metis255492.pdf`) | `6a84544675f3` | `1043310` | `35` | `60293` | repeats both conjectures verbatim as open (p. 35) |
| Baeten et al., *EPTCS* 60.3, 2011 (`arXiv:1108.1863`) | `a1b0496f6084` | `401651` | `20` | `62819` | clean (bib cite only) |
| Jongmans, Clarke & Proença, *EPTCS* 91.6, 2012 (`arXiv:1209.1422`) | `231458e2298e` | `272540` | `18` | `57850` | clean (bib cite only) |
| Jongmans, Clarke & Proença, CWI TR 22358 / *SCP* 2014 | `78b5f2a1b44c` | `1101255` | `103` | `251237` | clean (bib/future-work cite only) |
| Hennicker & Bidoit, *LMCS* 14(1:1), 2018 (`arXiv:1611.03656`) | `b777cdb324d0` | `557666` | `31` | `92269` | clean (cites SCP 2014 / thesis for strong compat.) |
| Hennicker, Bidoit & Dang, *COORDINATION 2016* (`hal-01631726`) | `5de0a1b117d0` | `544369` | `19` | `49027` | clean (bib cite to SCP 2014 only) |
| Salaün & Ye, *HAL* 2014 (`hal-01020777`) | `7c2f1e4885a3` | `765155` | `29` | `79751` | clean (bib cite to SCP 2014 only) |

## 4. Residuals & Honest Caveats

- `CR_scp14` (`10.1016/j.scico.2013.12.002`) returned `HTTP 429` (not bypassed/retried); covered by `OA W2768414092` (`3/3`), `S2_scp14` (`3/3`), and `OCv2_scp14` (`1`).
- `eulersolve.com` failed DNS lookup (`nodename nor servname`); `search_web` query 8 returned empty summary.
- Beohar's 2013 thesis cites Engelfriet (1985, *TCS* 36:21–25, *"Determinancy => (observation equivalence = trace equivalence)"*), which is distinct because $A_{m,n}$ is not deterministic due to $\tau$-steps (explaining why trace equivalence breaks down on `u.a.v + a.u.w` while failure equivalence collapses to branching bisimulation).
- No paper, thesis, erratum, or repository found in this check settles Conjecture 2 for method M1 with interleaving bags (neither the finite-$n$ collapse $A \equiv_{\mathrm{fail}} C \iff A \approx_b C$ nor the `u.a.v + a.u.w` trace-equivalence separation).
