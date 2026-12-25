# Gate 1 Independent Check — `bojanczyk-0904.4119-fo2-descendant-identity` (`check-1`)

**Verdict: PASS** (zero blocking defects; spotless refutation of the Section 8, bullet 1 candidate identity)

## 1. Hygiene & Primary Source Alignment
- Present: `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`.
- Absent: `CONTESTED.md`, duplicate slugs under `targets/*0904.4119*`, `INDEX.md`, `RESULTS.md` hits for `0904.4119`.
- Extracted `tools/.arxiv_cache/eprint/0904.4119.src` to scratch (`journalfo2.tex`, 2311 lines) without modifying the cache.
- Verbatim open problem (`journalfo2.tex:2200–2202`, Section 8, bullet 1) matches `TARGET.md` and `COUNTEREXAMPLE.md` word for word; forest algebra definition (`L459–560`), `\dashv` / `Lemma~\ref{lemma:fixpoint}` (`L818–850`), and `Theorem~\ref{thm:main}` (`L877–915`) match verbatim.
- Note on scope: `COUNTEREXAMPLE.md` explicitly proves *insufficiency* of replacing $h + h = h$ with $v(h+h) + vh = vh + vh$ in Theorem 4.1 (does not claim necessity or the full characterization of $\mathrm{FO}^2(<)$ on unordered trees).

## 2. Proof Audit (`COUNTEREXAMPLE.md`)
- **Language $L$ and $L_{\mathrm{tree}}$:** $L = \{ b(a + c^{\ge 2}) + b(a^{\ge 2} + c) \}$ over $\{a, b, c\}$ and $L_{\mathrm{tree}} = \{ r(F) : F \in L \}$ over $\{a, b, c, r\}$. The finite algebra $H_0$ (`L`, `B`, `WIN`, `TWIN`, `BOT`, counts capped at `2`) is an exact saturated quotient of the free forest algebra (every non-matching wrapper or sum goes irreversibly to `BOT`).
- **Part 1 ($F_1 \equiv_{\mathrm{FO}^2(<, \mathrm{child})} F_2$ and $r(F_1) \equiv_{\mathrm{FO}^2(<, \mathrm{child})} r(F_2)$):** Sound. Verified coinductively over all quantifier depths $k \ge 0$ for the strictly finer atomic-type relation including `child`/`parent`/`proper-desc`/`proper-anc`/`=`/`incomp`.
- **Part 2 (Syntactic Forest Algebra Satisfies $\mathcal{C}$):** Sound. Verified all forest algebra axioms (associativity of `+` and composition, neutral `hole`, faithfulness, `left`/`right`), aperiodicity (period `1`), commutativity, $v(h+h) + vh = vh + vh$ for all $(v, h) \in V \times H$, `eq:da`, and `eq:special` on both `\dashv` and `tc(\dashv)`, while $h + h = h$ fails ($a + a \ne a$).
  - Note: in `empty=True` mode, `verify.py` uses the exact free-algebra behavior `a(0) = a, c(0) = c` (giving `|V|=41, 57`), and our clean-room variant with `a(0) = c(0) = BOT` (`|V|=32, 48`) and disjoint alphabet `A={a,c}, B={b}` (`|H|=11, |V|=29` nonempty; `|H|=12, |V|=42` tree nonempty) *also* satisfy all four identities of $\mathcal{C}$ on `tc(\dashv)`.

## 3. Clean-Room Verification & Finder `verify.py` Audit
- **Clean-room verifier** (written prior to reading finder's `verify.py`): `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_bojanczyk09.py` (zero floats, stdlib only). Ran `.venv/bin/python -B -W error -u ...` — exit `0`:
  - Full and disjoint alphabets, `tree in {False, True}`, `empty in {False, True}` (8 variants total): all forest-algebra axioms, aperiodicity, and all 4 identities of $\mathcal{C}$ (even over `tc(\dashv)`) PASS; $h + h = h$ fails; `F1 in L`, `F2 notin L`.
  - Exact match on nonempty paper-definition sizes: forest `|H|=11, |V|=29, |dashv|=141, |tc|=141`; tree `|H|=12, |V|=42, |dashv|=195, |tc|=579`.
  - Independent 2-pebble $\mathrm{FO}^2(<, \mathrm{child})$ EF greatest-fixpoint solver: `|R_forest| = 164`, `|R_tree| = 197` (exact match).
- **Finder `verify.py` AST audit:** `lines=433`, `imports=['ast', 'builtins', 'sys']`, `floats=[]`, `divs=[]`.
- **Finder `verify.py` execution:** `.venv/bin/python -B -W error -u targets/bojanczyk-0904.4119-fo2-descendant-identity/verify.py` — exit `0` (`AST_AUDIT: PASS`, all 4 `ALGEBRA` settings PASS matching `COUNTEREXAMPLE.md` table, both `FO2_GAME` checks PASS with `|R|=164, 197`).

## 4. Non-Blocking Nits
- None (even checked `a(0) = a` vs `BOT` and disjoint vs full alphabets; zero defects found).

## 5. Residuals
- Gate 2 novelty check (`@watch-1`) pending.
- Note: `TARGET.md` cites `journalfo2.tex` Section 8 bullet 1 (exact); the full equational characterization of $\mathrm{FO}^2(<)$ on unordered trees remains open (explicit non-claim).
