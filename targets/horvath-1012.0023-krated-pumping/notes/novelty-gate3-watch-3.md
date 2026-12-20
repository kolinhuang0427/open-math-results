# Gate 3 Final Novelty Check — `horvath-1012.0023-krated-pumping`

- **Watcher:** `watch-3` (fresh & independent: `watch-3` ∉ `{scout-2, check-2, watch-2, audit-1}`)
- **Timestamp (UTC):** `2026-12-20T21:51Z`
- **Verdict:** **`PASS` (with explicit rate-limit, no-DOI & unread-PDF disclosures)**
- **Target:** Géza Horváth and Benedek Nagy, *"Pumping lemmas for linear and nonlinear context-free languages"*, `arXiv:1012.0023v1` (30 Nov 2010; OA journal PDF: *Acta Univ. Sapientiae, Informatica* **2**(2):194–209, 2010, no journal DOI, `doi:10.48550/arXiv.1012.0023`), **Section 4 Conjecture 24** (p. 206, `info22-6.tex` L900–903) — **REFUTED** for **Theorem 12** (`\label{THM-1}`, §3 p. 200) via linear CFL $\widetilde{L}_M$ satisfying Lemma 10 ($k=0$) and Theorem 12 for all reduced $k=g/h\in\mathbb{Q}_{>0}$ with $1\le g,h\le M$. *(Non-claims for Theorem 13 / `"for all values of k"` / L904–906 family-intersection remark preserved; Semenov 1974 grammar-vs-pumping distinction noted.)*

## 1. Fresh Independent Checks (`watch-3`)

- **Live arXiv versions (`tools/arxiv_fetch.py abs --no-cache`):** `1012.0023` sole version **`v1`** (30 Nov 2010); `2507.15316` (B. Nagy 2025, `EPTCS 422.6`) sole version **`v1`**.
- **Live arXiv query (`tools/arxiv_fetch.py query --no-cache`):** `all:"k-rated linear" OR all:"pumping lemmas for linear and nonlinear"` → **`1` hit (`1012.0023v1` only)**. *(Broader `all:"k-rated" AND all:linear` returned 24 unrelated ML/optimization papers due to stemming.)*
- **Semantic Scholar (`HTTP 200`, all `next=None`):**
  - `ARXIV:1012.0023/citations`: **`10/10`** (matches Gate 2 `watch-2` & `@horvath-lit`, incl. `2510.08127`, `2507.15316`, `ami.2023.08.004` [closed by `@horvath-lit` via `real.mtak.hu` OA PDF], `2007.15705`, `ITA/2018016`, `ITA/2018005`, `Schlund16`, `exr049`, `15579-1_34` [Nayak & Kapoor 2015], `crj.v1i1.2760`).
  - `DOI:10.4204/EPTCS.422.6/citations` (`Nagy 2025`): **`2/2`** (`2507.15317`, `10.1051/ita/2026004`).
  - `DOI:10.1093/logcom/exr049/citations` (`Nagy 2013`): **`33/33`** (incl. 2026 papers `10.1007/s11047-026-10089-2`, `10.1051/ita/2026004`, `10.1051/ita/2026047`, `10.1051/ita/2026046`).
  - `DOI:10.1007/978-3-319-15579-1_34/citations` (`Nayak & Kapoor 2015`): **`5/5`** (all partial words, unrelated).
- **OpenCitations v2 (`HTTP 200`):** `10.48550/arXiv.1012.0023` = `2`; `10.4204/EPTCS.422.6` = `2`; `10.1093/logcom/exr049` = `31`.
- **OpenAlex single-work & 2026 abstracts (`HTTP 200`, all `is_retracted=False`):**
  - `10.48550/arXiv.1012.0023` (`W2106313949`): `cit=10` (`2025:3, 2023:1, 2022:1, 2021:1`).
  - `10.4204/EPTCS.422.6` (`W4412626451`): `cit=3` (`2026:2, 2025:1`).
  - `10.1093/logcom/exr049` (`W1980331856`): `cit=39` (`2026:5, 2025:4, 2024:2, 2023:4`).
  - `10.1007/s00236-019-00362-6` (`W3000307249`, Nagy–Parchami 2021): `cit=23` (`2026:8, 2025:4, 2024:2, 2023:1`).
  - **2026 Nagy abstracts read directly from OA `abstract_inverted_index`:** `10.1051/ita/2026004` (quasi-deterministic 1/2-head automata), `10.1051/ita/2026047` (prefix–suffix pairs of `2detLIN`), `10.1051/ita/2026046` (reversible 2-head finite automata), `10.1007/s11047-026-10089-2` (half-blind sensing $5'\to 3'$ WK automata) — all orthogonal to Conjecture 24 pumping lemmas.
- **Local corpus & databases:**
  - `tools/novelty_grep.py`: `8` lines across `8/246` files, all unrelated (`Bar-Hillel`, `Alexandru Horváth`, number theory).
  - `tools/isitsolved_watch.py query`: `1012.0023` `{}`, `Benedek Nagy` `{}`, `Horvath` `{}`, `rated linear` unrelated hits only.
  - **HexagonMath v1 (`HTTP 200`):** `1012.0023`, `Horvath`, `pumping lemma` = `0/0/0`.
  - **Zenodo (`HTTP 200`):** `1012.0023`, `k-rated linear` = `0/0`.
  - **Figshare (`HTTP 200`):** `1012.0023` (`5` unrelated), `k-rated linear` (`5` unrelated).
  - **GitHub REST API (`HTTP 200`):** `repos?q=1012.0023` = `0`; `issues?q="k-rated linear"` = `2` unrelated PRs (`rikadr/TennisTable-deno-kv#70`, `CroftCommunity/discovery#36`).
- **`search_web` (`4` queries):** checked `10.1093/logcom/exr049`, `Semenov 1974` (confirmed `mathnet.ru/dan38169`, *Dokl. Akad. Nauk SSSR* 215(2):278–281 / *Soviet Math. Dokl.* 15:492–496), `Nagy–Parchami 2021` (`10.1007/s00236-019-00362-6`), and `Horváth Nagy Conjecture 24` — `0` prior refutations found.
- **Cross-reference with Gate 2 `watch-2` (`notes/novelty-gate2-watch-2.md`) & `@horvath-lit` (`/tmp/audit-lit-horvath.md`):** OA published journal PDF (`acta.sapientia.ro/content/docs/-pumping-lemmas-for-linear-and-nonlinear.pdf`, 16 pp., no DOI) matches `arXiv:1012.0023v1` verbatim; `ami.2023.08.004` closed via `real.mtak.hu` OA PDF; Nagy `2507.15316` + 9 additional Nagy `cs.FL` eprints scanned (`0` refutations).

## 2. Explicit Disclosures & Gaps

1. **Unread PDFs:** Among the 10 S2 citers, `10.1093/logcom/exr049` (Nagy 2013, closed), `10.1007/978-3-319-15579-1_34` (Nayak & Kapoor 2015, closed), and `10.59380/crj.v1i1.2760` (Fetaji et al. 2023, OA `404` + Cloudflare not bypassed); also Nagy (*ICAI 2010*), Nagy–Parchami (*Acta Inform.* 2021, closed), Nagy–Otto (*RAIRO-ITA* 2020, `403`), 2026 `RAIRO-ITA`/`Nat. Comput.` full PDFs (abstracts checked above), and primary texts of Semenov (1974, `mathnet.ru/dan38169`) and Amar–Putzolu (1964, 1965).
2. **OpenAlex `filter=cites:` HTTP `429`** (resets `~2026-12-21T04:40Z`): `W2106313949` (`1012.0023`, `cit=10`), `W4412626451` (`EPTCS.422.6`, `cit=3`, `2026:2`), `W1980331856` (`exr049`, `cit=39`, `2026:5`), `W3000307249` (`Acta Inform. 2021`, `cit=23`, `2026:8`).
3. **CrossRef HTTP `429`** on `10.4204/EPTCS.422.6` and `10.1093/logcom/exr049`.
4. **No-DOI journal-only citation gap:** *Acta Univ. Sapientiae, Informatica* **2**(2):194–209 (2010) lacks a CrossRef DOI, so unindexed journal-only citations not linked to `arXiv:1012.0023` could escape S2/OA/OCv2. `dblp` Anubis PoW not scraped; `OEIS`/X skipped.

**Gate 3 status:** **`PASS`** — clear to verify and report Conjecture 24 (`arXiv:1012.0023v1` §4 p. 206, for Theorem 12) as **REFUTED**.
