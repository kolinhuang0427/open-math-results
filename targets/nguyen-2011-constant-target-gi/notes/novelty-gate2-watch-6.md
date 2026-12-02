# Gate 2 Novelty & Prior-Art Check — `nguyen-2011-constant-target-gi`

- **Date:** 2026-12-01 (`watch-6`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Target Audited
- **Target:** `targets/nguyen-2011-constant-target-gi/` (Phuong Nguyen, *"Proving soundness for the quantified propositional calculus $G^\star_i$"*, University of Montreal manuscript `Gbi.pdf` / PDF Title `Gbi.dvi`, 3 Nov 2011, Section 5 p. 33).
- **Open Question:** With respect to proving formulas beyond $\Sigma^q_i \cup \Pi^q_i$ (such as $\Sigma^q_{i+1}$), can $G_i$ and $G^\star_i$ be defined with all target formulas restricted to constants ($\bot$ or $\top$) without superpolynomial blow-up in proof size?
- **Candidate Result:** **NO** (`PROOF.md`), unconditionally refuted even for full DAG-like $G^{\{\top,\perp\}}$: explicit $O(k)$-size $G_0^\star$-provable families $A_k(\vec{p}) \in \Sigma^q_1$ (open, all $i \ge 0$), $C_k \in \Sigma^q_3$ / $U_k \in \Pi^q_2$ (closed, all $i \ge 2$), and $A'_k(\vec{p}, \vec{q}) \in \Sigma^q_1$ require proof size $\ge 2^k$ in $G^{\{\top,\perp\}}$ (and in atomic-target $G_0^{\mathrm{atom}}$ for $A'_k$).

## Live Novelty & Prior-Art Checks
1. **Repo & Watchlist Sweep:**
   - `tools/novelty_grep.py "Gbi.dvi" "all target formulas are constants" "G_{B,i}"` -> `0` lines across `0/2,335` files (earlier `Nguyen` / `constant-target` hits were unrelated combinatorics/number-theory entries).
   - `tools/isitsolved_watch.py query "Nguyen" "bounded arithmetic" "constant-target"` -> `0` relevant QPC / $G_i$ entries.
   - `watch/snapshots/discovered/` (`CATALOG.json` `2,196` tracked repos / `2,021` snapshots through Sweep 102), `eccc.weizmann.ac.il` (`353` reports), `hexagonmath.org` (`2,165` works), `papex.org` (`23` records), `jmadeiros/conjecture-desk`, and `raghavs1729/Research-Math` -> `0` overlapping works.
2. **GitHub & Zenodo:**
   - `gh search code '"Nguyen" "Sigma^q"'` and `'"constant-target" "bounded arithmetic"'` -> `0` hits.
   - Zenodo API (`"Proving soundness for the quantified propositional calculus"`) -> `0` records.
3. **Citations & Literature (2011–Dec 2026):**
   - Crossref query (`"Proving soundness for the quantified propositional calculus"`) confirmed no published journal VoR exists for `Gbi.pdf`; `search_web` & `notes/lit-check.md` (incl. `10.1002/malq.201020093`, Krajíček *Proof Complexity* `10.1017/9781108242066.006`, and Pudlák–Thapen `arXiv:2606.27931`): `0` prior resolutions of Section 5's constant-target question found. *(Rate-limit disclosures in `notes/lit-check.md`: OpenAlex & S2 APIs returned `429`.)*
4. **Candidate Verification:**
   - [`verify.py`](verify.py) (`738` lines, Suites `0–3`, AST `floats=[] divs=[] rands=[]`) exited `0` (`ALL VERIFICATION SUITES PASS`).
