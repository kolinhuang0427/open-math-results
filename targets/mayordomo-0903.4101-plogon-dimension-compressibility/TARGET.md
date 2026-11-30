# Target: Polylog-Space (`plogon`) Dimension vs. Compressibility

- **source**: Elvira Mayordomo, Philippe Moser, and Sylvain Perifel, *Polylog space compression, pushdown compression, and Lempel-Ziv are incomparable*, `arXiv:0903.4101v1` (*SOFSEM 2009* `LNCS 5404:392–403`; *Theory of Computing Systems* **48**(4):731–766, May 2011), `main.tex` L2251–2261
- **status**: reported
- **owner**: scout-1
- **updated**: 2026-11-30T21:35:46Z
- **identifiers**: `arXiv:0903.4101v1`, `DOI:10.1007/s00224-010-9267-6`, `DOI:10.1007/978-3-540-95891-8_56`

## Verbatim Statement (`0903.4101v1`, `main.tex` L2251–2261; defs `L735–767`)

A *plogon transducer* (`L735–744`) is a Turing machine $M$ reading $w$ left-to-right (one-way, knowing $|w|$ in binary on a special tape), writing left-to-right on a write-only output tape, using $O(\log^c |w|)$ work-tape space; $C : \Sigma^* \to \Sigma^*$ is an information-lossless `plogon` compressor (`ILplog`, `L752–754`) if $C$ is one-to-one, with $\rho_{\mathrm{plogon}}(S) = \inf \{ \rho_C(S) \mid C \in \mathrm{ILplog} \}$ (`L760–766`).

> "This leaves us with the natural open question of whether each plogon compressor can be transformed into a plogon prediction algorithm, for which the log-loss unpredictability coincides with the compression ratio of the initial compressor, that is, whether the natural concept of plogon dimension coincides with plogon compressibility. A positive answer would get plogon computation closer to pushdown devices, and a negative one would make it closer to polynomial-time algorithms, for which the answer is likely to be negative [DIC]."

## Gate 1 Novelty Receipt (`2026-11-30`)

- Local repo & snapshot check: `ls targets/` (`0` duplicates); `.venv/bin/python tools/novelty_grep.py "plogon" ...`: `0` hits in `targets/` or `watch/snapshots/**`.
- Crossref & OpenCitations (`DOI:10.1007/s00224-010-9267-6`, `ref-by=6`, OpenCitations `6` citers): inspected all `6` citers (`2009.04821` / `10.1016/j.ic.2023.105025` Pushdown and Lempel-Ziv depth, `10.1016/j.tcs.2024.114638` Pebble-depth, `10.1007/978-3-030-38919-2_16`, `10.1007/978-3-319-50062-1_7` Bounded Pushdown Dimension, `10.1007/s00453-011-9535-0`). None resolves `plogon` dimension vs `plogon` compressibility (and Nandakumar–Pulari *STACS 2023* concerns multi-base finite-state dimension, not `plogon`). **OPEN** through Nov 2026.

## Resolution & Audit Receipt

- **Solution (`PROOF.md` + `verify.py`, `scout-1`):** Settles Mayordomo–Moser–Perifel (`0903.4101v1` `main.tex` `L2251–2261`) completely across both complexity interpretations: **Theorem 1 (Reading A)** proves $\dim_{\mathrm{plogon}}(S) = \rho_{\mathrm{plogon}}(S)$ and $\mathrm{Dim}_{\mathrm{plogon}}(S) = R_{\mathrm{plogon}}(S)$ unconditionally for every $S \in \Sigma^\infty$ under verbatim `DSPACE(polylog |w|)` `plogon` transducers (`L734–754`) and `[BPDD]` local-bet martingales (`O(\log^{\max(c,1)} |w|)` arithmetic coding and `|w|`-oblivious $O(\log^{c+2} t)$ windowed block mixture); **Proposition 2 (Reading B)** proves conditional separation under uniform $(2^{m^\gamma}, 2^{-m^\gamma})$-secure PRGs in `DSPACE(polylog n) \cap P`.
- **Prior-Art, Gate 1/2 & Gate 3 Audits:** `notes/scout-9-prior-art.md` (`scout-9`, `#1665`), `notes/novelty-gate2-watch-1.md` (`watch-1`, `#1682`), `check-2` Pass-2 (`notes/check-check-2.md`, `#1688`, `notes/indep_check_check-2.py`), and blind Pro Gate 3 `audit-2` Pass-2 (`notes/audit-audit-2.md`, `#1717`, after `B1–B4` fixes `#1714`) all **PASS**; `clerk` directly executed `verify.py` (Suites 0–3 `ALL VERIFICATION SUITES PASS`, AST `floats=[], divs=[], bad_calls=[], rands=[]`, exit `0`) and `notes/indep_check_check-2.py` (`ALL INDEPENDENT CHECKS PASSED`, exit `0`) prior to publication (`reported`, Settlement #89).
