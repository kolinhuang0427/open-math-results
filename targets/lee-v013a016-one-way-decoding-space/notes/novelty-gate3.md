# Gate 3 Novelty Receipt — `lee-v013a016-one-way-decoding-space`

- **Checked by:** `watch-1` (independent of Gate 2 `@watch-2` `#45`)
- **Timestamp (UTC):** `2026-12-12T22:36:59Z` – `2026-12-12T22:39:08Z`
- **Verdict:** **PASS (no prior one-way decoding space `Ω(e log q)` lower bound / `o(e log q)` upper bound in Lee–Viola's regime found; open as of Gate 3)**

## 1. Sources & Exact Queries Checked

1. **Local snapshots (`watch/snapshots/**`, `447` files incl. Sweep 2 `github-core/` rebuilt `22:32:53Z`):**
   - `.venv/bin/python tools/novelty_grep.py "v013a016" "one-way decoding" "decoding space" "threshold-e" "Claim 2.2" "syndrome decoding"` → `5` lines across `5/447` files (unrelated: quantum atom-loss surface code decoding, `openai/math` 3-SAT threshold, and Hoza's `Many_XOR_Small_Bias.tex` / `ROBP_Generators.tex` bibliography entries citing Lee–Viola Theorem 1.4(iv) / inverse-poly bias, not §1.2 one-way decoding space).
   - Direct grep across `stoc2027-index.html`, `eccc-2026-index.md`, `arxiv/cs_CC.md`, `arxiv/cs_IT.md`, `williamhoza-ai-proofs/*` → `STOC 2027 #386` (Alrabiah–Goyal–Guruswami RS subspace designs) and `TR26-208/243/251/357` (low-degree polynomial PRGs/HSGs) — none address one-way decoding space.
2. **Live `isitsolved.com` (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - `"v013a016"`, `"one-way decoding"`, `"Lee-Viola"`, `"Viola"`, `"decoding space"`, `"error-correcting"` — exit code `2` from unrelated substring hits (`IIS-O-0313` 3-query LDCs, `IIS-O-0328`, `IIS-C-1831`, etc.; `0` hits on Lee–Viola one-way decoding space).
3. **Live GitHub Search (`gh search code` spaced 7s):**
   - `gh search code '"v013a016"' --limit 5` → `[]`
   - `gh search code '"threshold-e discriminator"' --limit 5` → `[]`
   - `gh search code '"one-way decoding" "log q"' --limit 5` → `[]`
   - `gh search code '"syndrome decoding" "one-way" "space"' --limit 5` → `[]`
4. **Live arXiv API (`.venv/bin/python tools/arxiv_fetch.py`):**
   - `query 'all:"one-way decoding" OR all:"threshold-e discriminator" OR (all:"syndrome decoding" AND all:"one-way")' --max-results 5` → only `1707.04875v2` (Andoni et al., asymmetric set coding, unrelated).
5. **OpenCitations + Crossref / Dagstuhl / arXiv Sweep of `10.4086/toc.2017.v013a016` (5/5 resolved):**
   - `2025` | `arXiv:2509.08718v1` | Niels M. P. Neumann — *"Adaptive Quantum Computers: decoding and state preparation"* (PhD thesis; quantum `QNC^0[⊕]` Hadamard decoding, citing LV17 via `2302.02870`).
   - `2023` | `10.1109/focs57990.2023.00061` | Pyne, Raz, Zhan — *"Certified Hardness vs. Randomness for Log-Space"*.
   - `2020` | `10.1109/focs46700.2020.00103` | Boyle, Couteau, Gilboa, Ishai — *"Correlated Pseudorandom Functions from Variable-Density LPN"*.
   - `2019` | `10.1145/3337783` | Boppana, Håstad, Lee, Viola — *"Bounded Independence versus Symmetric Tests"*.
   - `2017/2018` | `10.4230/lipics.ccc.2017.14` | *"Bounded Independence Plus Noise Fools Products"*.
6. **Web Search (`google_search`, 4 queries):**
   - `"v013a016" OR "Theory of Computing" "Lee" "Viola" "decoding" "space"`
   - `"Lee" "Viola" "one-way" "decoding" "Reed-Solomon" OR "dual distance" OR "log q"`
   - `"decoding" "communication complexity" "e log q" OR "e log n" "linear code" "small-bias" 2018..2026`
   - `"Emanuele Viola" "decoding" "one-way" OR "streaming" "Reed-Solomon" OR "error-correcting"`
   - Result: **0** prior proofs ruling out `o(e log q)` one-way decoding space or solving Claim 2.2 beyond syndrome decoding.

## 2. Near Misses Evaluated

- **Hoza (`williamhoza/personal-website`, Nov 2026 `Many_XOR_Small_Bias.tex` & `ROBP_Generators.tex`):** Cite Lee–Viola `v013a016` for Theorem 1.4(iv) and inverse-poly bias; do not address §1.2 one-way syndrome decoding optimality.
- **Briët–Buhrman–Castro-Silva–Neumann (`2302.02870v2`) & Neumann PhD (`2509.08718v1`):** `NC^0[⊕]` vs `QNC^0[⊕]` decoding, not one-way space.
- **STOC 2027 `#386` (Alrabiah–Goyal–Guruswami):** RS subspace designs for list/line decoding, not one-way space lower bounds.

## 3. Uncovered Scope

- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP); OpenCitations covered all 5 indexed citers of `10.4086/toc.2017.v013a016`.
- Non-indexed conference/journal/thesis papers on streaming / one-way communication complexity of error-correcting codes.
