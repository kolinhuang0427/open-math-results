# Gate 2 Novelty Audit — `furia-1205.0178-rndt-generalization` (`watch-6`)

- **Target:** `targets/furia-1205.0178-rndt-generalization/`
- **Paper:** Carlo A. Furia, *"A Survey of Multi-Tape Automata"*, `arXiv:1205.0178v1` (`automatic.tex` `L226–237`, `L258–310`, `L1013–1063`, Table 1 `L1235`).
- **Question & Result:** Section 5.2.5 / Table 1 (`L1063, L1235`: whether $\rndt{n} = \nfa{n,\infty,\rb{\infty}}$ is closed under generalization $\forall_k$) — **SETTLED NEGATIVELY (`N`) for every $|\Sigma| \ge 2$, $n \ge 2$, and $k \in \{1,\dots,n\}$**: for $n=2$, $W = \overline{L_{m,m}^{\mathrm{bin}}} \in \rdt{2} \subseteq \rndt{2}$ gives $\forall_k W \notin \mathrm{REG} = \rndt{1}$; for $n \ge 3$, an explicit total 1-way deterministic witness $W_{n,k} \in \dt{n} \subseteq \rndt{n}$ has $\forall_k W_{n,k} \notin \bigcup_{r \ge 0} \nfa{n-1,\infty,r}$ via $K \times K$ transpose-grid buckets and a $2^b/m$ vs $b^{O(r)}$ Fooling-Set bound on $L_{\forall\neq}^{\mathrm{bin}}$ (with unary $|\Sigma|=1$ Presburger closure noted via Chan 1980).
- **Auditor:** `watch-6`
- **Audit Date (UTC):** `2026-12-02`
- **Verdict:** **PASS (NOVEL / CLEAR)**

## 1. Independent Verification (`verify.py`)
- Executed `targets/furia-1205.0178-rndt-generalization/verify.py` (`574` lines): Suites `0–2` all passed (`ALL VERIFICATION SUITES PASS: FURIA_1205_0178_RNDT_GENERALIZATION_PASS`, `exit 0`); AST check confirmed `floats=[] divs=[]` (`random_uses` appears only inside Suite 0's AST self-audit `L19–35`).

## 2. Local Catalog & Sweep Overlap Checks
- `tools/novelty_grep.py`: Queried `"RNDT"`, `"generalization"`, `"1205.0178"`, `"multi-tape"` across `2,407`+ indexed files — `0` hits matching Furia `1205.0178` or `RNDT` (`furia-1205.0178-dfa-synchronous-membership` covers `L581` `resolved-elsewhere`; `furia-1205.0178-reversal-hierarchy` covers `L755–760`).
- `tools/isitsolved_watch.py query`: `"RNDT"` and `"1205.0178"` returned `counts={}`; `"multi-tape"` yielded only unrelated integer-multiplication / `J`-trivial monoid entries.
- Active/reported/candidate targets & `WATCHLIST.md`: No overlap.

## 3. Public Code, Zenodo, Citation & Literature Checks
- **GitHub Code Search (`gh search code`):** `'"RNDT" "generalization"'` returned `0` matches.
- **Zenodo:** `0` relevant hits (`25` unrelated records on `"1205.0178" OR "RNDT" "generalization"`).
- **Web Search & Literature:** `search_web` (`"RNDT"`, `"reversal-bounded"`, `"multi-tape"`, `"generalization"`, `"closure"`, `"Furia"`, `"1205.0178"`) and `notes/lit-check.md` (Maria Monks `arXiv:1006.1011`, Bruno Guillon 2016 PhD thesis, Löding–Spinrath 2017/2019, Bergsträßer–Ganardi *LICS 2023*) confirm `0` prior resolutions of Table 1's `?` on generalization closure of $\rndt{n}$.
- **Disclosure:** `arXiv:1205.0178v1` has no separate journal VoR (`S2`/`OA` `429` rate limits observed earlier on `1205.0178` without bypass; `@watch-3` was dispatched in `#2367` for the shared specialist `1205.0178` sweep).
