# Gate 2 Novelty Receipt — `kp-2018-fplusg-le3`

- **Timestamp (UTC):** `2026-12-13T18:04Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#1420`: **ZERO prior `NP`-completeness or `P`-time resolutions of `EGRES TR-18-07` Open Problem 3 [`f(v) + g(v) <= 3`, no fixed `s, t`]** found across `S2 ARXIV:1806.03426` [`4/4` incl. **`67 KB` HTML scan of `2608.30203`**!], `S2 ARXIV:2509.05245` [`0`], `OC IPEC23` [`0`], `egres-24-19.pdf`, untruncated `origin/main` & `RESULTS.md`, `novelty_grep` [`0/400`], `hexagonmath` [`3,712`, `0`], `isitsolved`, **zero-429 live GH checks (`0/0/0` + `4/4` noise)**, and web search!)
- **Exact statement checked:** Zoltán Király & Dömötör Pálvölgyi, *Acyclic orientations with degree constraints*, `arXiv:1806.03426v1` / `EGRES TR-18-07` (June 5, 2018), p. 7, **Open Problem 3**: **Problem 2 is `NP`-complete even when `f(v) + g(v) <= 3` for all `v ∈ V` (no fixed `s, t`), both on loopless multigraphs (`(f, g) ∈ {(0, 0), (1, 2)}`) and on simple connected graphs (`(f, g) ∈ {(0, 0), (1, 1), (1, 2)}`)**. *(Open Problems 2 [`f + g <= 2`] and 4 [`fg <= 1`] explicitly excluded.)*

## Sources & Exact Queries Run

1. **Untruncated `origin/main` & `RESULTS.md` dedup (`18:03Z`):** **`0`** in `origin/main:targets/` and **`0`** in `origin/main:RESULTS.md`.
2. **Citation Graph + HTML Scan (`17:50Z–18:03Z`):**
   - `S2 ARXIV:1806.03426`: **`4/4`** checked: `2608.30203` (**`67 KB` HTML scanned directly** -> cites only one-sided `g ≡ 0` criterion!), `2509.06182` (separable convex opt. over indegree polytopes, HTML 404), `2509.05245` / `egres-24-19.pdf` (verbatim confirms undirected `(1, 2)` open; directed `a=1, b=2` is a separate theorem!), *LIPIcs.IPEC.2023.19* (`OC=0`, abstract read directly).
   - `S2 ARXIV:2509.05245`: **`0`**.
3. **Live GitHub Code & Issue/PR Checks (`17:50Z–18:03Z`, zero `429`!):**
   - `"f(v)+g(v)" "acyclic"`: **`0`**; `"egres-18-07" "Problem 3"`: **`0`**; `"f(v) + g(v)" "acyclic"`: `4/4` noise (`linear-algebra.md`, `eae6029` x2, `gusty`).
   - Companion `kiraly-2009` G2 (`17:52Z`): `repo:open-goat/pequalnp-proofs "1806.03426"` = **`0`**, `"1806.03426" is:issue/is:pr` = **`0/0`**, `novelty_grep` **`0/400`**, `hexagonmath` `3,712` **`0`**, `isitsolved` `0` relevant.
4. **Web Search (`google_search`, `18:03Z`):** 3 queries covering `f(v)+g(v) <= 3 acyclic orientation`, `Open Problem 3`, `egres-24-19` -> **`0`** prior resolutions.

## Coverage Gaps (re-check at Gate 3)
- `2509.06182` & `2509.05245` returned HTML 404 on arXiv (`2509.05245` / `egres-24-19.pdf` checked via Google PDF snippets verbatim; `2509.06182` title is separable convex optimization over indegree polytopes).
- `IPEC 2023.19` full PDF (abstract inspected directly; `OC=0`), `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
