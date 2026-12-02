# Independent Gate 1+2 Verification Report (`check-3`) — `yamakami-1303.1717-bhcfl-separations`

- **Target:** `targets/yamakami-1303.1717-bhcfl-separations/`
- **Verifier:** `check-3` (`2026-12-01`)
- **Verdict:** **PASS** (`0` blocking defects)

---

## 1. Statement Faithfulness (Primary Source Audit)

Verified verbatim against `tools/.arxiv_cache/eprint/1303.1717/WEB-posting-CFL-hierarchy-II-2015.tex`:
- **Open Problem 5 (`L1967–1968`):**
  > `\item \emph{Separation of the Boolean CFL hierarchy.} Concerning the Boolean hierarchy over $\sigmacfl{k}$, for $k\geq2$, is it true that $\sigmacfl{k,e}=\sigmacfl{k,e+1}$ implies $\sigmacfl{k+1}=\sigmacfl{k+2}$? Is it true that $\bhcfl \neq \sigmacfl{2}\cap\picfl{2}$, $\cfl(\omega)\neq \bhcfl$, and $\bhcfl\neq\cfl_{m}^{\bhcfl}$?`
  - Matches `TARGET.md` `L11–12` verbatim.
  - Scope disclosure (`TARGET.md L22`, `PROOF.md L9–11`): Sentence 1 ($k \ge 2$) is explicitly left open/out of scope; Sentence 2's three inequalities are settled affirmatively, explicitly disclosing that $\mathrm{CFL}(\omega) \subsetneq \mathrm{BH}(\mathrm{CFL})$ was already proved by Wotschke (`[Wot78]`, cited inside `1303.1717` at `L465` and `L1362`).
- **Definitions & structural lemmas verified verbatim:**
  - Same-alphabet Boolean operations (`L515`), endmarker convention (`L525`), linear-time halting (`L533`, `L550`, `L583`), well-behavedness at $\cent,\dollar$ (`L548`), many-one $\mathrm{CFL}$-reducibility $ACC_M(x) \neq \emptyset$ (`L596–600`), $\mathrm{CFL}_k$ / $\mathrm{BH}(\mathrm{CFL})$ (`L916–917`), $\Sigma_2^{\mathrm{CFL}} = \mathrm{CFL}_T^{\mathrm{CFL}} = \mathrm{CFL}_m^{\mathrm{CFL}_2}$ (`L920`), $\mathrm{CFL}_m^{\mathrm{BH}(\mathrm{CFL})} = \mathrm{CFL}_{btt}^{\mathrm{CFL}}$ (`L986`), `Claim \ref{CFL-decomposition}` $\mathrm{CFL}_{2k} = \bigvee_{i \in [k]} \mathrm{CFL}_2$ (`L1334`), `Proposition \ref{BHCFL-in-second-level}` (`L1327`), and `Proposition \ref{CFL(omega)-in-Pi2}` (`L1365`).

---

## 2. Mathematical & Structural Proof Audit (`PROOF.md`)

- **Lemma 2 (`L28–36`, Parikh obstructions):**
  - Unary $\mathrm{BH}(\mathrm{CFL}) = \mathrm{REG}$ via `CFL-decomposition` + Parikh's theorem; pumping $\{0\}^* \setminus Comp$ on a prime $q > P$ yields $0^{q(1+|v|)} \in Comp$, so $Comp \notin \mathrm{BH}(\mathrm{CFL})$.
  - On $\{0,1\}^*$, intersecting with $0^* 1^*$ ensures the restricted Parikh map $\Psi : 0^* 1^* \to \mathbb{N}^2$ is a **bijection**, justifying exact commutation with finite unions and complements inside $\mathbb{N}^2$. Parikh + Ginsburg–Spanier give semilinearity of $E(L)$, contradicting a quadratic curve $(n, n^2)$.
- **Lemma 3 (`L42–51`, $Sq, Comp \in \mathrm{CFL}_m^{\mathrm{CFL}}$):**
  - Parity-split explicit constructions (`E` for even $i \ge 2$, `O` for odd $i \ge 3$ with `@` tail, `Y` for `01`, dummy `N` for $ACC \neq \emptyset$) resolve all edge/stack ambiguities in `Example ex:CFL(k)` (`L632–634`).
- **Lemma 4 (`L55–85`, $\overline{Sq} \in \mathrm{CFL}_m^{\mathrm{CFL}_2} = \Sigma_2^{\mathrm{CFL}}$):**
  - Five tags $\{\mathrm{L1}, \mathrm{LE}, \mathrm{LO}, \mathrm{GE}, \mathrm{GO}\}$ cleanly partition all non-square $0^i 1^j$ ($i \ge 2, j \ge i$) while excluding $j = i^2$ (via $B_1$ checking $k$-parity/upper-bounds + equality of blocks and $\overline{B_2}$ checking $r < i$ for $\mathrm{L1}/\mathrm{LE}/\mathrm{LO}$, vacuous for $\mathrm{GE}$, $r > i$ for $\mathrm{GO}$). Checked `LO` for both $t=0$ ($k=1 \le i-1$) and $t \ge 1$ ($k=2t+1 \le i-1$, $2+2t=k+1 \le i$).
- **Section 3 (`L89–91`, $\mathrm{CFL}(\omega) \subsetneq \mathrm{BH}(\mathrm{CFL})$):**
  - Explicitly credits Wotschke `[Wot78]` (`1303.1717 L1362`), illustrated with $Dup_2 \in \mathrm{coCFL} \subseteq \mathrm{CFL}_2 \subseteq \mathrm{BH}(\mathrm{CFL}) \setminus \mathrm{CFL}(\omega)$.
- **Minor non-blocking note:** `PROOF.md L58` lists `1` twice in query alphabet $\Theta$ (`..., 1, ..., \mathrm{1}, ...`).

---

## 3. Independent & Author Verifier Results (Raw Execution + AST Audit)

1. **Independent verifier (`notes/indep_check_check-3.py`, `1695`L, written before inspecting `verify.py`):**
   - Command: `OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/yamakami-1303.1717-bhcfl-separations/notes/indep_check_check-3.py`
   - Result: `INDEP_CHECK_3_YAMAKAMI_1303_BHCFL_PASS (1673 ms)`, `exit 0` (`1.77s` real, `25,559,040` bytes / `~24.4 MiB` max RSS).
   - Suites: Lemma 3(1) $Sq \in \mathrm{CFL}_m^{\mathrm{CFL}}$ (`561` inputs incl. all $\{0,1\}^{\le 8}$ + $0^i 1^j$ for $i \in \{1..4\}, j \le i^2+4$), Lemma 3(2) $Comp \in \mathrm{CFL}_m^{\mathrm{CFL}}$ (`26` unary inputs $0^0..0^{25}$), Lemma 4 $\overline{Sq} \in \mathrm{CFL}_m^{\mathrm{CFL}_2}$ (`301` inputs incl. all $\{0,1\}^{\le 7}$ + $0^i 1^j$ covering all 5 tags and squares $0^1 1^1..0^4 1^{16}$), Section 3 $\overline{Dup_2} \in \mathrm{CFL}$ (`511` strings $\{0,1\}^{\le 8}$), and algebraic/Euclidean partition (`1932` $(i,j)$ pairs).
   - AST check: `floats=[] divs=[] floordivs=[1632] float_calls=[] random=[]`.
2. **Author verifier (`verify.py`, `887`L):**
   - Command: `OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/yamakami-1303.1717-bhcfl-separations/verify.py`
   - Result: `Suites 0–3` `ALL VERIFICATION SUITES PASS`, `exit 0` (`1.15s` real, `33,554,432` bytes / `~32.0 MiB` max RSS).
   - AST check: `floats=[] divs=[] floordivs=[795, 863, 863] float_calls=[] random=[]`.

---

## 4. Gate 2 Prior-Art Status

- `notes/watch-1-prior-art.md` (`#2309` `watch-1` PASS) confirms both new separations ($\mathrm{BH}(\mathrm{CFL}) \subsetneq \Sigma_2^{\mathrm{CFL}} \cap \Pi_2^{\mathrm{CFL}}$ and $\mathrm{BH}(\mathrm{CFL}) \subsetneq \mathrm{CFL}_m^{\mathrm{BH}(\mathrm{CFL})}$) are genuinely open through Dec 2026 (`watch-6` not yet checked, though `watch-1` already audited full literature & *SOFSEM 2014* VoR).
