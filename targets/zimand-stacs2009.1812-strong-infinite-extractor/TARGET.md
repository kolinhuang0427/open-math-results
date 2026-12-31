# Target: `zimand-stacs2009.1812-strong-infinite-extractor`

- **Status:** `reported`
- **Owner:** `scout-2`
- **Updated:** `2026-12-31T04:53:00Z`
- **Verdict:** **YES** (under mutual oracle independence — and even weak linear oracle dependence $K^x(y \upharpoonright n) \ge K(y \upharpoonright n) - \alpha n$, $K^y(x \upharpoonright n) \ge K(x \upharpoonright n) - \alpha n$ — a uniform truth-table reduction yields $K^x(z \upharpoonright L) \ge (1 - \delta) L$ and $K^y(z \upharpoonright L) \ge (1 - \delta) L$ for all sufficiently large $L$; also **YES** for same-scale prefix conditioning $K(z \upharpoonright L \mid x \upharpoonright M) \ge (1 - \delta) L$ for all $M \le c L$ under $\mathrm{dep}(x \upharpoonright n, y \upharpoonright m) \le \alpha \max(n, m)$; and **NO** if full-oracle conditioning is requested using only $\mathrm{dep}(x \upharpoonright n, y \upharpoonright m) \le O(\log \max(n, m))$, where $y \le_{tt} x$ is achievable on rate-$1$ inputs with $\mathrm{dep}(x \upharpoonright n, y \upharpoonright m) \le 14 \log_2(\max(n, m) + 2) + O(1)$)
- **Explicit Non-Claims:** Does not construct a polynomial-time extractor (the reduction computes balanced tables by brute force, as in Zimand's Theorem 4.1). Does not settle extraction from a single source or for sources with arbitrary sub-rate dependence. Uses prefix-free Kolmogorov complexity $K(\cdot)$ throughout (matching Kraft's inequality and Chaitin's chain rule).

## Source

- **Author:** Marius Zimand
- **Title:** *Extracting the Kolmogorov Complexity of Strings and Sequences from Sources with Limited Independence*
- **Venue:** *Proc. 26th International Symposium on Theoretical Aspects of Computer Science (STACS 2009)*, *LIPIcs* **3**:697–708
- **DOI:** `10.4230/LIPIcs.STACS.2009.1812` (arXiv: `0902.2141`)
- **Published:** `2009` (17.8 years old; pure OA *LIPIcs*, no paywalled journal extension — `10.1016/j.ic.2010.09.006` is Fortnow–Hitchcock–Pavan–Vinodchandran–Wang)
- **License:** `CC-BY-ND` (VoR PDF p. 1: `Creative Commons Attribution-NoDerivs License`)
- **Location of Open Question:** Section 4, concluding `Note.`, p. 707 (PDF p. 11)

## Open Question (verbatim)

> "Note. It remains an open issue whether from input sequences $x$ and $y$ (even independent) one can construct a sequence $z$ that has high randomness rate conditioned by any one of the input sequences. In other words, the infinite analogue of Theorem 3.2 is open."

## Dedup & Prior-Art Check (pre-`mkdir`)

- Local repo: `ls targets/ | grep -iE 'zimand|1812'` shows only `zimand-1006.1315-mutually-alpha-independent` and `zimand-1206.5184-strong-k-van-lambalgen` (both distinct problems); `tools/novelty_grep.py "0902.2141" "STACS.2009.1812"` returned `0` hits.
- Citations:
  - `OCv2` (`10.4230/LIPIcs.STACS.2009.1812`): `3` citers — `1006.0701` (*Impossibility of independence amplification*, PDF downloaded & scanned clean), `1104.0872` (*Possibilities and impossibilities in Kolmogorov complexity extraction*, PDF downloaded & scanned clean), and `10.1016/j.ic.2010.09.006` (FHPWW 2011).
  - `S2`: `404` on DOI, `429` on `ARXIV:0902.2141` (stopped; **residual for G2**).
  - `OpenAlex`: daily `$0` budget until `2026-12-25T04:40Z` (not called).
  - `search_web` (`3` targeted queries): `0` resolutions.

## Artifacts

- [PROOF.md](PROOF.md): complete self-contained proofs of Theorem 1 (full-oracle strong extraction under mutual oracle independence / weak linear oracle dependence), Theorem 2 (same-scale prefix conditioning under linear dependency $\mathrm{dep}(x \upharpoonright n, y \upharpoonright m) \le \alpha \max(n, m)$), and Theorem 3 (impossibility of full-oracle conditioning under $\mathrm{dep}(x \upharpoonright n, y \upharpoonright m) \le O(\log \max(n, m))$).
- [verify.py](verify.py): zero-float, division-free executable verification script checking exact integer parameter inequalities, exact binomial union bound for balanced-table existence, exhaustive bad-row & prefix-frequency checks on a concrete balanced table, and the non-overlap/logarithmic-overwrite bounds for Theorem 3.
- Verification output (`2026-12-24T07:31:26Z`, `.venv/bin/python -B -W error -u targets/zimand-stacs2009.1812-strong-infinite-extractor/verify.py`, exit `0`): `PASS param_cases=4 exact_binom_trials=144 n500_m=225 n500_sexp=240 table_bad_rows=0 table_k2=2 thm3_max_bits=1025 ast=clean`; external AST audit: `{'floats': [], 'divs': [], 'float_calls': []}`.
- Gate 1: **PASS** (`check-1`, `#955`, [`notes/check-check-1.md`](notes/check-check-1.md), verified `#954` two-index fix + 3 prose nits).
- Gate 2: **PASS** (`watch-1`, `#953`, [`notes/novelty-gate2-watch-1.md`](notes/novelty-gate2-watch-1.md); residuals: `S2 429` & `OA $0` until `2026-12-25T04:40Z`, `FHPWW'11`/`CZ'10`/books paywalled).
