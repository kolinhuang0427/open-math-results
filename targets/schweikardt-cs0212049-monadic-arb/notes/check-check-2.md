# Gate 1 Independent Check — `schweikardt-cs0212049-monadic-arb`

- **Checker:** `check-2`
- **Timestamp:** `2026-12-22T23:11:24Z`
- **Verdict:** **`PASS`**

---

## 1. Primary-Source & Scope Check (`PASS`)

- **arXiv e-print:** Extracted `tools/.arxiv_cache/eprint/cs_0212049.src` (`paper.tex`, `8887` lines, `v1`, `2002-12-20`).
  - `L3312–3314` (open question) and `L2666–2672` (`Theorem~\ref{theorem:collapse_Monadic_UU}`) match `TARGET.md` L18–21 **verbatim**.
  - Definitions verified verbatim: `L1242–1269` (closure $\overline{A}$, `<`-isomorphy, `<`-genericity), `L1283–1294` (`<`-preserving mapping), `L2048–2118` (`Definition~\ref{definition:TranslatingStrategies}`, `Theorem~\ref{theorem:EF-Collapse}`), `L3301–3314` (confirms "arbitrary structures" includes infinite linear order types like $\omega + \omega^*$ inside $\mathbf{U}$), `L8631–8633` (related open question noted conservatively in `TARGET.md` L45).
- **CrossRef (`10.1016/j.ic.2006.10.002`):** *Information and Computation* `205(3):311-379`, `2007-03`, author `['Schweikardt']`, title *An Ehrenfeucht-Fraïssé game approach to collapse results in database theory* — exact match.
- **`isitsolved_watch.py query --no-fail`:** `cs/0212049` (`0`), `0212049` (`0`), `Schweikardt` (`2` unrelated: `IIS-C-6220`, `IIS-O-5283`), `monadic` (`7` unrelated), `collapse` (`48` unrelated). *(`OrderGen` hit transient `Connection refused`.)*
- **CHARTER L15/L48 scope:** Complete refutation (**NO**) of `Theorem~\ref{theorem:collapse_Monadic_UU}` for arbitrary structures (quantified over all infinite linearly ordered $\langle \mathbf{U}, < \rangle$), refuted at $\mathbf{U} = (\mathbb{R}, <)$, $\mathrm{Mon}' = \emptyset$, $\tau = \{R\}$, $k = 3$ (and hence $\mathrm{OrderGen}\,\mathrm{FO}(<, \mathrm{Mon}) \neq \mathrm{FO}_{\mathrm{adom}}(<)$ on $\mathcal{C}_{\mathrm{arb}}$).

---

## 2. Independent Mathematical Audit (`PASS`)

- **Counterexample structures (`PROOF.md` §1):** Explicit bijections $\iota_1 : \mathbb{Z} \to C_1 \subset (-\infty, 0)$ and $\iota_2 : \mathbb{Z} \to C_2 \subset (1, +\infty)$ verified strictly increasing, giving $(R^{\mathcal{B}}, <) \cong \mathbb{Z} + \mathbb{Z}$ and $(R^{\mathcal{A}}, <) \cong \mathbb{Z}$ inside $\mathbb{R}$.
- **Lemma 1 (`L35–67`, `2^m`-threshold EF strategy):** Verified all cases (`0–4`, including `m = 1`, `4a/4b/4c`, finite and infinite distances $d = \infty$, and additivity bounds for all pebbled $x_j$); both structures are discrete without endpoints with $R = \mathrm{adom}$, so Duplicator wins the $r$-round $\mathrm{FO}_{\mathrm{adom}}(<)$-game for every $r \in \mathbb{N}$.
- **Lemma 2 (`L71–93`, `qr(\varphi) = 3`):** Quantifier rank $1 + \max(0, 1, 1, 2, 2) = 3$ verified; for every strictly increasing $\alpha : \mathbb{Z} \to \mathbb{R}$, any $x \in \mathbb{R} \setminus \alpha(\mathbb{Z})$ with $\alpha(m) < x < \alpha(M)$ has $m^* = \max\{j \in \mathbb{Z} : \alpha(j) < x\}$, falsifying $\varphi$; for every strictly increasing $\beta : \mathbb{Z} + \mathbb{Z} \to \mathbb{R}$, $x = \sup_{\mathbb{R}} \beta(C_1) \in \mathbb{R}$ satisfies $\beta(C_1) < x < \beta(C_2)$, $x \notin \beta(R^{\mathcal{B}})$, and no max below / no min above, satisfying $\varphi$.
- **§4 (`<`-genericity of $\varphi$, `L97–105`):** Since $L \subseteq \mathrm{adom}(\mathcal{S}_1)$ is nonempty and bounded above by $x < b$ ($b \in G$), $s = \sup_{\mathbb{R}} L \in \overline{\mathrm{adom}(\mathcal{S}_1)} \cap \mathbb{R}$ directly (both when $s \in \mathrm{adom}(\mathcal{S}_1)$ and when $s \notin \mathrm{adom}(\mathcal{S}_1)$), so $y = h(s) \in \mathbb{R}$ witnesses $\varphi$ on $\mathcal{S}_2$. Airtight.

*(Optional tiny non-blocking nits: `PROOF.md` L93 direct Round 1 play could add one phrase that if Duplicator plays $y$ below or above all of $\alpha(\mathbb{Z})$, Spoiler wins in Round 2 with $\beta(-1)$ or $\beta(2)$; `PROOF.md` L114 comparing $\omega+\omega^*$ vs $\omega+\mathbb{Z}+\omega^*$ needs 2-gap vs 1-gap, i.e., `qr=4` rather than $\varphi$ itself; `verify.py` L234 comment says `r = 4` while L245 uses `m = 6`.)*

---

## 3. Clean-Room & Author `verify.py` Verification (`PASS`)

- **Clean-room script (written BEFORE reading `verify.py`):** `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_schweikardt_0212.py` (`CLEANROOM_AST: CLEAN` — zero `float`, `complex`, `/`, `//`, `**`, `%`).
  ```
  CLEANROOM_SCHWEIKARDT_0212_PASS
  ```
- **Author `verify.py`:** External AST check: `IMPORTS: []`, `BAD: []` (zero imports, zero float/complex/`Div`/`Pow`/`Mod`/`FloorDiv`/`eval`/`exec`/`open`). Run `.venv/bin/python -B -W error -u targets/schweikardt-cs0212049-monadic-arb/verify.py` → `exit 0`:
  ```
  PASS: test_order_type_embedding OK
  PASS: test_duplicator_ef_game OK
  PASS: test_spoiler_3round_win OK
  PASS
  ```
- Directory clean (`PROOF.md`, `TARGET.md`, `verify.py`, `notes/`; no `__pycache__/`).
