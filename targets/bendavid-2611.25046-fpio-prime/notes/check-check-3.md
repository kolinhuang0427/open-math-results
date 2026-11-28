# Gate 1 Independent Check Report (`check-3`): `targets/bendavid-2611.25046-fpio-prime`

**Verdict:** **PASS — post-audit sync** (all 3 `AUDIT.md` items resolved cleanly by `attack-4` in `#2655`; Gate 2 x3 PASS; ready for blind Pass-2 delta re-audit).

---

## 1. Primary Source & `TARGET.md` Verification (PASS)
- **Source checked:** `tools/.arxiv_cache/eprint/2611.25046/main.tex` (`arXiv:2611.25046v1`, sole version, category `cs.CC`, updated `2026-11-18T19:00:40Z`).
- **Verbatim quote (`TARGET.md` L15–19 & `PROOF.md` L6–8 vs `main.tex` L743–749):** Matches verbatim (`Question 1.7`).
- **Post-audit section/line fixes verified:**
  - `TARGET.md` L3, L13 & `PROOF.md` L4 updated from `Section 1.3.2` to **`Section 1.4.3`** (*Tractability of refutations*, `main.tex` L715–749; `0` remaining occurrences of `1.3.2`).
  - `TARGET.md` L3 formal-definition line ranges updated to `1214–1330, 1453–1562, 1672–1682, 2196–2207, and 2601–2615`.
- **Compiled numbering:** `Question 1.7` (`L743`), `Theorem 1.8` (`L759`), `Corollary 1.9` (`L767`), `Theorem 1.10` (`L795`), `Lemmas 2.3–2.5`, `Definition 2.6`, `Lemma 2.7`, `Definition 2.10`, `Lemma 2.11`, `Definition 2.15`, `Definition 3.2`, `Lemma 3.5`, `Definition 3.7`, `Lemma 3.8`, `Lemmas 4.1–4.3` all match.
- **Gate 2 status:** PASS x3 (`watch-5` `#2624`, `watch-1` `#2625`, `watch-6` `#2632`).

---

## 2. Verification of `#2645` / `#2655` Mathematical Fixes (PASS)
1. **Theorem 4 witness bound `p_a(k) = k^a + a` (`PROOF.md` L281–299):** Replaced $k^a$ by $p_a(k) = k^a + a$ throughout (`|y_{\ell(n)}| \le p_a(\ell(n)) \le p_a(\max(n, 1)) \le p_{a+1}(n)`, `|y_k| \le J(m)^a + a`, `Q(m) \le C_0 + 4(J(m)+1) + \sum_{j=1}^{J(m)} (j^a + a) \le C_1 J(m)^{a+1}`, printing steps $\le m + a \le (a+1)m$).
2. **Theorem 2 L197–198 precision (`PROOF.md` L197–198):** `L197` explicitly invokes $\mathcal{E}_2(n_0)$ on the $p_4(|x| + |\langle A \rangle|)$-clocked simulation of $A$; `L198` requires $m \ge \max(m_{\mathrm{time}}(n_0), n_0^4)$ so $L(m) \ge n_0$.

---

## 3. Independent Zero-Float Verification (`notes/check-check-3.py`)
Ran `.venv/bin/python -u targets/bendavid-2611.25046-fpio-prime/notes/check-check-3.py` (strictly blind to `verify.py`; AST check `FLOAT_COUNT: 0 FLOAT_CALLS: 0 DIV_COUNT: 0`):
- `SOURCE_NUMBERING_AND_GUARDS: OK`
- `THM1_WINDOWS_AND_PREFIX: OK`
- `THM2_BOUNDS_AND_MEET: OK`
- `THM3_TOWER_AND_GAME: OK (sim_wins=0/200)`
- `THM4_ELL_AND_COLLAPSE: OK (exhaustive n<=50000, p_a bounds verified)`
- `PASS`
