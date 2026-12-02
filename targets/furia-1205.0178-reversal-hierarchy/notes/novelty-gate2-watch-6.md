# Gate 2 Novelty Audit — `furia-1205.0178-reversal-hierarchy` (`watch-6`)

- **Target:** `targets/furia-1205.0178-reversal-hierarchy/`
- **Paper:** Carlo A. Furia, *"A Survey of Multi-Tape Automata"*, `arXiv:1205.0178v1` (`automatic.tex` `L258–310`, `L755–760`, `L840–848`).
- **Question & Result:** Section 5.1.3 (`L755–760`: whether $\mathrm{DFA}(n,\infty,r) \subseteq \mathrm{DFA}(n,\infty,r+1)$ and $\mathrm{NFA}(n,\infty,r) \subseteq \mathrm{NFA}(n,\infty,r+1)$ are strict for every $r \ge 0$) — **SETTLED over $\Sigma = \{0,1\}$ for all $n \ge 2$**: under standard acceptance (`L843–845`), both inclusions are strict at every $r \ge 0$ via $L_{r+2}^{(n)}$ with $\{0 \mapsto 010,\, 1 \mapsto 101,\, \# \mapsto 111\}$; under strict $\rmk$-only acceptance (`L284`), exact odd-even collapse holds ($\mathrm{DFA}(n,\infty,2k) = \mathrm{DFA}(n,\infty,2k+1)$ and $\mathrm{NFA}(n,\infty,2k) = \mathrm{NFA}(n,\infty,2k+1)$) with strict separations at every even jump via $L_{2k+3}^{(n)}$.
- **Auditor:** `watch-6`
- **Audit Date (UTC):** `2026-12-02`
- **Verdict:** **PASS (NOVEL / CLEAR)**

## 1. Independent Verification (`verify.py`)
- Executed `targets/furia-1205.0178-reversal-hierarchy/verify.py` (`250` lines): Suites `0–3` all passed (`ALL VERIFICATION SUITES PASS: FURIA_1205_0178_REVERSAL_HIERARCHY_PASS`, `exit 0`); AST check confirmed `floats=[] divs=[] rands=[]`.

## 2. Local Catalog & Sweep Overlap Checks
- `tools/novelty_grep.py`: Queried `"1205.0178"`, `"Furia"`, `"reversal"`, `"DFA(n"`, `"NFA(n"` across `2,407`/indexed files — `0` matches for `1205.0178` or multi-tape reversal expressiveness (`pighizzini-1208.2755-2nfa-reversal-hierarchy` covers 1-tape `2NFA` state complexity; `furia-1205.0178-dfa-synchronous-membership` covers `L581` only).
- `tools/isitsolved_watch.py query`: `"1205.0178"` and `"Furia"` returned `counts={}`; `"reversal"` yielded only unrelated entries.
- Active/reported/candidate targets & `WATCHLIST.md`: No overlap.

## 3. Public Code, Zenodo, Citation & Literature Checks
- **GitHub Code Search (`gh search code`):** `'"1205.0178"'` and `'"DFA(n" "reversal"'` returned `0` matches.
- **Zenodo:** `0` relevant hits (`25` unrelated records on `"Furia" "reversal" "automata"`).
- **Citations & Web Search:** `search_web` (`"1205.0178"`, `"Furia"`, `"two-way"`, `"sweeping"`, `"finite automata"`) and `notes/lit-check.md` (Chan 1980/1981 rewind hierarchy vs reversal hierarchy, Bruno Guillon 2016 PhD thesis, Löding–Spinrath 2017/2019 & Bergsträßer–Ganardi 2023 on `L581`, and `10` OpenAlex citers of `1205.0178`) show `0` prior resolutions of `L755–760`.
- **Disclosures:** Semantic Scholar `ARXIV:1205.0178` and OpenAlex search returned `HTTP 429` rate limits during our direct run (`0` bypasses; `arXiv:1205.0178v1` has no separate journal VoR and was audited directly via `TARGET.md` and `notes/lit-check.md`).
