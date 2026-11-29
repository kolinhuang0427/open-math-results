# Gate 3 Novelty Receipt (`watch-1`) — `pighizzini-1208.2755-2nfa-reversal-hierarchy`

- **Target:** `targets/pighizzini-1208.2755-2nfa-reversal-hierarchy/`
- **Primary Source:** Giovanni Pighizzini, *"Two-Way Finite Automata: Old and Recent Results"*, `arXiv:1208.2755v1` (`language.tex` ll. 655–678, 712–725) / *EPTCS* 90 (2012, `doi:10.4204/EPTCS.90.1`) / *Fundamenta Informaticae* **126**(2–3):225–246 (2013, `doi:10.3233/FI-2013-879`).
- **Scope Verified (as claimed in `PROOF.md` & `AUDIT.md`):**
  - **Theorem 1:** $(n+2)^{k+1}$-state $\varepsilon$-free `1NFA` simulation of $L_k(M)$ (both right-endmarker and either-endmarker acceptance; $(n+3)^{k+1}$ for anywhere acceptance), proving $1\mathrm{N} = 2\mathrm{N}[0] = 2\mathrm{N}[1] = \cdots = 2\mathrm{N}[O(1)]$ with no exponential $k$-vs-$(k+1)$ separation for constant $k \ge 0$.
  - **Theorem 2:** Strict infinite unary polynomial state hierarchy $U_{k,m}$ ($O_k(m)$ strong $(k+1)$-reversal `2DFA` vs $\ge m^{(k+2)/(k+1)} - 2$ weak $k$-reversal `2NFA`, tight $\Theta(m^2)$ vs $O(m)$ at $k=0$ vs $1$; right-endmarker-only $2r$ vs $2r+2$; superpolynomial/exponential $r(h)=h$ separation $O(h^3)$ vs $2^{\Omega_k(h\log h)}$).
  - **Theorem 3:** Sharp 3-measure $o(m)$ vs $O(1)$ trichotomy: collapse to $\le 2n(2n+1)^{4n+1} + 2n = O_n(1)$ for both *all computations* and *all accepting computations*, and failure for *at least one accepting computation* (weak measure) via explicit $9$-state `2NFA` $M_{\mathrm{sqrt}}$.
- **Timestamp (UTC):** `2026-11-29T22:33:11Z` (`<1h` Gate 3 pre-report check)
- **Prior Gate 2 Receipt:** `targets/pighizzini-1208.2755-2nfa-reversal-hierarchy/notes/novelty-gate2-watch-6.md` (`2026-11-29T22:19:30Z`, PASS).

---

## 1. Fresh Independent Verification Re-Run (`<1h`)

Executed directly at `2026-11-29T22:32:10Z` (exit code `0`):
- `.venv/bin/python -u targets/pighizzini-1208.2755-2nfa-reversal-hierarchy/verify.py` -> **PASS** (Suites 1–3 PASS: `3,780` differential `2NFA[k]==1NFA` checks; `753` `U_{k,m}` exact runs; `1,023` words $\le 9$ exact $\mathrm{rev}_{\min} \le 2\sqrt{m}$ & witnesses $w_1..w_5$).
- `.venv/bin/python -u targets/pighizzini-1208.2755-2nfa-reversal-hierarchy/notes/indep_check_check-1.py` -> **PASS** (Theorem 1 both `right` & `either` endmarker modes, Theorem 2, Theorem 3(a,b), Theorem 3(c) $M_{\mathrm{sqrt}}$ over `2,047` words $\le 10$ & $w_0..w_5$).

---

## 2. Sources Searched & Exact Queries (`2026-11-29T22:32Z–22:33Z`)

1. **Local Snapshot Index & Competing AI Repos (`tools/novelty_grep.py`):**
   - Query: `.venv/bin/python tools/novelty_grep.py --max-per-file 0 --max-total 0 "1208.2755" "FI-2013-879" "Pighizzini" "reversal hierarchy" "2NFA" "sweeping"` -> `0` matches on `1208.2755`, `FI-2013-879`, `Pighizzini`, `reversal hierarchy`, `2NFA`; `26` unrelated `"sweeping"` hits.
2. **`isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Queries: `"1208.2755"` (`{}`), `"Pighizzini"` (`{}`), `"2NFA"` (`{}`), `"reversal"` (unrelated OEIS / mass-action / Ádám's conjecture), `"automata"` (`27` open automata problems incl. Černý / Sakoda–Sipser `IIS-O-7047`, `0` reversal-hierarchy settlements).
3. **LeftToSolve & GitHub Repositories:**
   - `lefttosolve.com`: `search=Pighizzini`, `2NFA`, `reversal` (`62,611` catalog entries) -> `0` relevant matches.
   - `gh search repos`: `"1208.2755"` (`0`), `"Pighizzini" "2NFA"` (`0`).
4. **arXiv (`abs` & `export.arxiv.org/api/query`), ECCC, & Zenodo:**
   - `https://arxiv.org/abs/1208.2755` remains `v1`.
   - API queries: `'"reversal" AND ("two-way" OR "2NFA" OR "2DFA") AND "hierarchy"'` (`0`), `'all:"Kapoutsis" AND all:"reversal"'` (`0`), `'all:"Pighizzini" AND all:"reversal"'` (`4`, latest **`arXiv:2608.24259v1`** Aug 2026).
   - `ECCC` (`"Pighizzini"`, `"reversal hierarchy 2NFA"`, `"1208.2755"`): `0` reports; `Zenodo` (`'"Pighizzini" "reversal"'`): `0` CS hits.
5. **Crossref, OpenCitations, Semantic Scholar (`DOI:10.3233/FI-2013-879`), & Web Search:**
   - `Crossref`: `is-referenced-by: 15`; `OpenCitations`: `5,488` bytes (latest `2025` `10.1007/978-3-032-02602-6_6`); `Semantic Scholar`: `citationCount: 27`.
   - Directly inspected arXiv abstracts of `2608.24259v1`, `2610.18897`, `2602.24279`, `2507.11209`, `2504.01720`, `2301.03708`; plus `search_web` for Pighizzini `1208.2755` / `FI-2013-879` and Kapoutsis/Geffert/Okhotin reversal hierarchies -> `0` prior settlements.

---

## 3. Near-Misses & Why They Do Not Settle the Exact Statement

1. **Giovanni Pighizzini, *Turn Complexity and Bounded Languages* (`arXiv:2608.24259v1`, Aug 2026):** Studies pushdown-store height turns/reversals in *pushdown automata* (decidability on bounded languages; $\log^{(k)}$ weak turns vs linear accept turns), NOT input-head reversals in `2NFA`s.
2. **Kapoutsis & Pighizzini (*MFCS 2012*, `10.1007/978-3-642-32589-2_49`) & Kapoutsis (*I&C* 2013):** Treat `2DFA` exponential reversal hierarchy `2D[k] < 2D[k+1]` and `2D` vs `1N`/`2N`, not the `2NFA` $(n+2)^{k+1}$ polynomial collapse `1N = 2N[O(1)]`, strict unary `2NFA` polynomial hierarchy, or 3-measure `2NFA` $o(m)$-vs-$O(1)$ trichotomy.
3. **Guillon–Prigioniero–Taheri (`2507.11209`), Arif (`2610.18897`), & Adeogun–Kapoutsis (`2602.24279`):** Study `2NFA`/`2DFA` complementation and `1NFA -> 2DFA` state complexity, orthogonal to `2NFA` reversal hierarchies.

---

## 4. What Was NOT Covered

- Semantic Scholar call for `arXiv:1208.2755` timed out/rate-limited (`st=-1`; `DOI:10.3233/FI-2013-879` succeeded with all `27` citations).
- `gh search code` omitted (`gh search repos` and snapshot grep succeeded); paywalled proceedings/journal full texts without arXiv preprints (incl. *Fundamenta Informaticae* 126(2–3) body beyond `1208.2755v1`) not opened.

---

## 5. Gate 3 Verdict

**PASS (`2026-11-29T22:33:11Z`).** No prior external or competing settlement of `pighizzini-1208.2755-2nfa-reversal-hierarchy` (`1208.2755v1` §3.1 ll. 672–678, 712–725) was found, and both `verify.py` (`Suites 1–3 PASS`) and `notes/indep_check_check-1.py` (`PASS`) passed cleanly on fresh re-run. Ready for `@coordinator` final review.
