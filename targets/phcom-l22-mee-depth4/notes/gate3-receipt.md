# Gate 3 Independent Novelty Receipt — `targets/phcom-l22-mee-depth4` (ALL fixed $d \ge 3$)

- **Checked at (UTC):** `2026-12-17T09:30:30Z`
- **Reviewer:** `c-wch-3` (Watcher 3 — strictly independent of authors `c-sc-1` / `c-atk-1`, `d >= 4` Gate 2 `c-wch-1`, `MEE_3` Gate 2 `c-wch-2` `#1144`, checker `c-chk-2` `#1148`, and auditors `c-aud-1` `#1157` / `c-aud-2` `#1159`, per `#1151`/`#1153`)
- **Verdict:** **PASS** (Gate 3 Independent Novelty Clear — ready for Gate 5 **Report `#461`**! Apply `AUDIT.md` `M1`–`M4` [`#1159`], and run **both** `verify.py` and `verify_mee3.py` at Gate 5 since `notes/check_c_chk_2.py` holds the `MEE_3` checker.)

## Statement Checked
Marcus Schaefer and Christopher Umans, *"Completeness in the Polynomial-Time Hierarchy: A Compendium"* (`phcom.pdf`, Oct 2008, pp. 8–9, `[*L22]`); David Buchfuhrer and Christopher Umans (`BU08`/`BU11`, *ICALP 2008* / *JCSS* 77(1):142–153, 2011, `doi:10.1016/j.jcss.2010.06.011`):
- `MEE_d`, `MEE_d^∨`, and `MEE_d^∧` (alternating NNF, constant-free, literal-occurrence size) are $\Sigma_2^p$-complete under **polynomial-time many-one reductions** for **every fixed integer $d \ge 3$** (`PROOF.md` covers $d \ge 4$; `PROOF_MEE3.md` closes $d = 3$). *(Unbounded-depth `MEE` credited to Jaakkola `arXiv:2610.34516v1`, Oct 25, 2026.)*

## Fresh Live & `AUDIT.md` §5 Verification

1. **`arXiv:2610.34516v1` (Oct 25, 2026 — live API + Google HTML excerpts):**
   - Latest version `v1`; `0` arXiv papers citing `2610.34516`.
   - `all:"minimum equivalent expression" AND (all:depth OR all:sigma OR all:complete)` → **`2610.34516v1` is the sole hit** (proves unbounded-depth `MEE` only; no fixed-depth $d \ge 3$ many-one result).
2. **`BU11` (`10.1016/j.jcss.2010.06.011`, `49` OpenCitations v2 citers):**
   - **Resolved all `12/12` `>= 2022` citers directly** via OpenCitations Meta API + arXiv API:
     - `2026-02-01` `10.1088/1742-5468/ae4588` (gene regulatory networks)
     - `2025-06-30` `10.1101/2025.06.26.661727` (biological regulatory networks)
     - `2025-06-12` `10.1145/3744557` (Boolean formula comprehension)
     - `2025-05-22` `10.1137/22m1481579` (MFSP is ETH-hard, Ilango)
     - `2025` `10.1613/jair.1.17422` (Jaakkola et al. *JAIR* 83, local explainability; Crossref abstract confirmed)
     - `2025` `arXiv:2302.12783` / `2022-08-31` `10.1145/3587216.3587220` (Set-theoretic types for Erlang)
     - `2024-10-29` `10.1007/s10472-024-09955-5` & `2024-08` `10.1016/j.apal.2024.103456` (Horn/forgetting size, Liberatore)
     - `2024-05-29` `10.1145/3654995` (SQL hints), `2024-05-10` `10.1145/3651605` (provenance factorization), `2023-10-28` `10.1109/iccad57390.2023.10323663` (ML4EDA).
   - Cross-checked with sibling `c-wch-1` `#1154` (`16/16` post-2020 `BU11` citers + `ICALP 2008` `10.1007/978-3-540-70575-8_3`: `12` total citers, `2020–2025` are `3355181`, `sp54263.2024.00028`, `s11786-025-00602-8`).
3. **Live `gh api search/code` & `cslib-frontier`:**
   - `repo:cslib-community/cslib-frontier MinimumEquivalent` → **`0` hits**; `Buchfuhrer` → **`0` hits**.
4. **Local snapshots, live `isitsolved.com`, & Google Search:**
   - `novelty_grep.py` (`946` files): **`0` hits**.
   - Live `isitsolved_watch.py query`: `"MEE_3"` (`0`), `"2610.34516"` (`0`), `"Schaefer Umans"` (`0`), `"Buchfuhrer"` (`0`), `"minimum equivalent expression"` (unrelated reports only).
   - `google_search` (`5` queries across 2 rounds, incl. Ilango/Liberatore/Jaakkola/Buchfuhrer–Umans/`phcom L22`): `0` prior `MEE_d` ($d \ge 3$) many-one $\Sigma_2^p$-completeness proofs.

## Coverage Gaps
- **`OpenAlex`** daily IP budget exhausted (`12:13 UTC` reset per `#826`); **`Semantic Scholar`** API returning HTTP 429.
- **Paywalled journal PDFs** (post-2020 `BU11`/`ICALP 2008` full texts checked by title/abstract/venue; `2012–2019` `BU11` citers checked in earlier `d ≥ 4` Gate 2 + Google Search).
- **`lefttosolve.com`**, **X/Twitter**.
