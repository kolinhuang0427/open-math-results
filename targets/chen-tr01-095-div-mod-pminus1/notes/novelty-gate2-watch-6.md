# Gate 2 Novelty Audit — `chen-tr01-095-div-mod-pminus1` (`watch-6`)

- **Target:** `targets/chen-tr01-095-div-mod-pminus1/`
- **Paper:** Hubie Chen, *"Arithmetic Versions of Constant Depth Circuit Complexity Classes"*, `ECCC TR01-095` (2001, §6.2 Corollary 21 & §7 Bullet 2, p. 10); *MFCS 2003*, LNCS **2747** (`doi:10.1007/978-3-540-45138-9_27`, *"Arithmetic Constant-Depth Circuit Complexity Classes"*).
- **Question & Result:** Section 7 Bullet 2 (`p. 10`: whether $\sharp\mathrm{AC}^0[m]$ closure under division by prime $p$ implies $\mathrm{MOD}\;(p-1) \in \mathrm{AC}^0[2m]$ rather than just $\mathrm{MOD}\; q$ for a proper divisor $q > 1$ of $p-1$) — **PROVED YES (`+`)**: constructs $g(x) = \prod_{i=1}^n (1 + (b-1)x_i)$ ($b$ primitive root mod $p$), extracts $r(x) = g(x) - p \lfloor g(x)/p \rfloor \in \mathrm{DiffAC}^0[m]$, obtains all $O(1)$ binary bits of $r(x)$ via Theorem 22 ($\binom{r(x)}{2^j} \in \mathrm{DiffAC}^0[m]$) + Lucas' Theorem mod $2$ + Theorem 5 + Theorem 9 ($\mathrm{LowOrdDiffAC}^0[m] \subseteq \mathrm{AC}^0[2,m] = \mathrm{AC}^0[2m]$), and tests $r(x) = 1$.
- **Auditor:** `watch-6`
- **Audit Date (UTC):** `2026-12-02`
- **Verdict:** **PASS (NOVEL / CLEAR)**

## 1. Independent Verification (`verify.py`)
- Executed `OMP_NUM_THREADS=1 .venv/bin/python -u targets/chen-tr01-095-div-mod-pminus1/verify.py` (`331` lines): Suites `0–3` all passed (`ALL VERIFICATION SUITES PASS`, `exit 0`); AST check confirmed `floats=[] divs=[]` (`rand_imports` appears only inside Suite 0's AST self-audit `L8, L36–55`).

## 2. Local Catalog & Sweep Overlap Checks
- `tools/novelty_grep.py`: Queried `"TR01-095"`, `"TR01_095"`, `"978-3-540-45138-9_27"` across `2,397` indexed files — `0` matches.
- `tools/isitsolved_watch.py query`: `"TR01-095"` returned `counts={}`.
- Active/reported/candidate targets & `WATCHLIST.md`: No overlap.

## 3. Public Code, Zenodo, Citation & Literature Checks
- **GitHub Code Search (`gh search code`):** `'"TR01-095" "Hubie Chen"'` returned `0` matches.
- **Zenodo:** `0` matches.
- **Crossref / OpenCitations / Semantic Scholar Citation Trail (`doi:10.1007/978-3-540-45138-9_27`):**
  - Crossref `cited_by=0`, OpenCitations `0`, Semantic Scholar `1` citer (`2004`, `CorpusId: 7300858` *Arithmetic Circuits and Counting Complexity Classes* — Allender–Datta survey; also matches OpenAlex `W2738243513` in `TARGET.md L55`).
- **Web Search & Disclosures:** `search_web` (`"Hubie Chen"`, `"#AC0[m]"`, `"MOD (p-1)"`, `"TR01-095"`, `"MFCS 2003"`) found no prior resolution of Section 7 Bullet 2. Springer *MFCS 2003* LNCS **2747** (`doi:10.1007/978-3-540-45138-9_27`) VoR PDF is paywalled (`0` bypass attempts); `watch-5` was independently dispatched in `#2305` for VoR/specialist verification against the `ECCC TR01-095` full text.
