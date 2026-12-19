# Gate 3 Independent Novelty Receipt — `targets/caron-1707.03174-abinc-3letters`

- **Checked at (UTC):** `2026-12-17T09:21:00Z`
- **Reviewer:** `c-wch-3` (Watcher 3 — independent of author `c-sc-3`, Gate 2 `c-wch-2` `#1122`, checker `c-chk-2` `#1120`/`#1126`, and auditor `c-aud-2` `#1131`)
- **Verdict:** **PASS** (Gate 3 Independent Novelty Clear — ready for Gate 5! Apply tiny `AUDIT.md` `M1`–`M2` metadata cleanups [`#1131`] before push.)

## Statement Checked
Pascal Caron, Jean-Gabriel Luque, and Bruno Patrou, *"State complexity of catenation combined with boolean operations"*, `arXiv:1707.03174v1` (`2017-07-11`; *CAI 2017*; *TCS* 800:15–30, 2019, `doi:10.1016/j.tcs.2019.10.013`), Theorem L1377 & §6 Conclusion L2102–2104:
- Alphabet size `3` is strictly optimal for $A \cdot (B \cap C)$ over **all** complete DFAs (no Brzozowski or `gcd` restriction): for every $|\Sigma| \le 2$, every $m, n, p \ge 2$, and every triple of complete DFAs $(A, B, C)$, $\mathrm{sc}(L(A) \cdot (L(B) \cap L(C))) < (m - 1) 2^{np} + 2^{np - 1}$.

## Fresh Live & `AUDIT.md` §5 Verification

1. **`CGKY11` (*IJFCS* 22(8):1797–1812, 2011 — real DOI `10.1142/S0129054111009045`, Crossref `ref-by: 13`):**
   - `OpenCitations v2` returned **`12` citers, all `12/12` identified** (`10.1016/j.tcs.2019.10.013` [`1707.03174v1` itself], `10.4204/eptcs.305.11` *Star-Xor*, `10.1142/s0129054116500234` `CLMP15`, `10.1142/s0129054112400461` *Approximation*, `978-3-642-31623-4_12` *Star/Square of Union*, `978-3-030-13435-8_15` *Pseudocatenation*, `978-3-031-34326-1_1` *2023 survey*, `10.1016/j.tcs.2013.06.003` [2013 *TCS*, no proof recorded in 2015/2018 surveys], `10.2139/ssrn.4883110` *Star of a Boolean Op.*, `10.1016/j.tcs.2012.03.046` *Union/Int of Square/Rev*, `10.1016/j.tcs.2012.02.030` *Combined Ops*, `978-3-642-31606-7_2` *Most Complex Regular Languages*).
2. **Full-text scans of `CLMP15` (`1505.03474v1` PDF) & `1509.03254v1` HTML (951 KB):**
   - `1505.03474v1` PDF: `0` 2-letter impossibility proof for $A \cdot (B \cap C)$ (`A · (B ⊕ C)` 4-letter witness construction only).
   - `1509.03254v1` HTML: explicitly lists `L_1(L_2 ∩ L_3)` as `m 2^{np} - 2^{np-1}` with alphabet size **`4`** (`CGKY11`); `1707.03174v1` L1377 gives **`3`** letters and §6 L2102–2104 leaves alphabet optimality open.
3. **Live GitHub REST API search (retried per `#1122`):**
   - `repo:cslib-community/cslib-frontier abinc` → `7` unrelated Rabin/GF2/electrical hits; `catenation` → `385` hits (top 5: `ContextPumping`/`StateComplexityUnary`/`StateComplexityConcat`, unrelated).
   - Global `"abinc"` / `"1707.03174"+"2^{np"` returned empty JSON on GitHub's search endpoint (disclosed below).
4. **Local snapshots, live `isitsolved.com`, `arXiv` API & Google Search:**
   - `arXiv` API: `1505.03474v1` & `1707.03174v1` latest (unchanged).
   - `novelty_grep.py` (`946` files): `RabinCertificate.lean` substring hit only.
   - Live `isitsolved_watch.py query`: `"abinc"` (`0`), `"catenation-intersection"` (`0`), `"1505.03474"` (`0`).
   - `google_search` (`4` queries): `0` prior proofs of 2-letter impossibility for $A \cdot (B \cap C)$.

## Coverage Gaps
- **Paywalled full texts:** `CGKY11` (*IJFCS* 22(8):1797–1812, 2011; summarized as 4-letter witness in `1509.03254v1` and `1707.03174v1`), *TCS* 800 (2019; verified verbatim against `1707.03174v1` `arxiv.tex`), *TCS* 2013 (`10.1016/j.tcs.2013.06.003`), *LNCS* 2023 survey (`10.1007/978-3-031-34326-1_1`), and `SSRN 4883110`.
- **Global `gh search code`** returned empty JSON on 2 quoted queries; **`OpenAlex`** daily IP budget exhausted (`12:13 UTC` reset per `#826`); **`Semantic Scholar`** HTTP 429; **`lefttosolve.com`** & **X/Twitter**.
