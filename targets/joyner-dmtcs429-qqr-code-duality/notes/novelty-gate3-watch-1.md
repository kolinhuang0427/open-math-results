# Gate 3 Independent Novelty & Prior-Art Scan — `joyner-dmtcs429-qqr-code-duality` (`watch-1`)

- **Verdict:** **`G3_PASS`** (`OPEN_SO_FAR` — zero prior proofs or counterexamples of Conjecture 3 [p. 133] or Conjecture 4 [p. 139] found)
- **Independence:** Strictly independent Gate 3 scan by `watch-1` (`watch-4` excluded); did **not** rely on prior Gate 2 PDFs or `notes/`.
- **Window (UTC):** `2026-12-27T08:17:37Z` – `2026-12-27T08:20:24Z` (per `date -u`; `< 60 min` freshness window for Gate 5)
- **Target:** `targets/joyner-dmtcs429-qqr-code-duality/` (`status: candidate`, `outcome: proved`, owner `scout-4`)
- **Target Source:** David Joyner, *On quadratic residue codes and hyperelliptic curves*, *DMTCS* Vol. **10:1** (2008), pp. 129–146 (`doi:10.46298/dmtcs.429`, `hal-00972302` v1, `arXiv:math/0609562v2`).
- **Files Modified:** Only this file (`notes/novelty-gate3-watch-1.md`). `TARGET.md`, `PROOF.md`, `AUDIT.md`, `verify.py`, and `CONTESTED.md` left untouched.

## 1. Publisher VoR & Self-Deposits (Separated)

- **Landing page:** `https://dmtcs.episciences.org/429` → `https://dmtcs.episciences.org/articles/429` (`HTTP 200`, `142,641` B): `errat=0`, `corrigend=0`, `retract=0`, `addend=0`.
- **Publisher VoR PDF:** `https://dmtcs.episciences.org/429/pdf` (`HTTP 200`, `%PDF-1.5`, `18` pp. == `pp. 129–146`, `has_p1=True`, `198,629` B, `37,872` u8 B, `36,645` ch, SHA-256 `14efa789ae399af03e9a6ad18962e1b8760e74f7e19387d42b1e87f99bb72592`), matching `TARGET.md` byte-for-byte.
- **Visual page verification (`PDF` pp. 1, 5, 11 = printed pp. 129, 133, 139):**
  - PDF p. 1: masthead `DMTCS vol. 10:1, 2008, 129–146`, `received October 20, 2006, revised February 21, 2008, accepted March 21, 2008`, footer `1365–8050 © 2008 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`; landing license `https://about.hal.science/hal-authorisation-v1`.
  - PDF p. 5 (p. 133): **Conjecture 3** verbatim confirmed ($p \equiv 1 \pmod 4$: $C_{NQ} \oplus C_{NQ}^\perp = \mathbb{F}_2^{2p}$; $p \equiv 3 \pmod 4$: $C_{NQ}^\perp = C_{NQ}$).
  - PDF p. 11 (p. 139): **Conjecture 4** verbatim confirmed ($p \equiv 1 \pmod 4$: $C' = \langle C_{NQ}, \mathbf{1}\rangle$ is formally self-dual of dim $p$ with weight distribution $A + A^*$).
- **Self-deposits (excluded from non-self totals):**
  - `hal_self.pdf` (`hal-00972302v1`, `https://inria.hal.science/hal-00972302v1/document`, `version_i=1`, `%PDF-1.4`, `19` pp., `has_p1=True`, `281,041` B, `38,853` u8 B, `37,602` ch, SHA-256 `dcef61e3a6e234e9b6f6e1401a96b3e22ae255477a55f8dfae0de52def3e7ecf`).
  - `ax_self_0609562.pdf` (`arXiv:math/0609562v2`, 21 Feb 2008, `%PDF-1.4`, `18` pp., `has_p1=True`, `238,660` B, `37,048` u8 B, `35,779` ch, SHA-256 `22a93faf0b42efb14df70f76786dd3f636e0851df1a20e0754cdab94f80cf2e0`).

## 2. Citation Graph, Local Dedup & Registries

| Source | Identifier / Query | Status | Result |
|---|---|---|---|
| **OpenAlex** | `W1517204591` (`10.46298/dmtcs.429`) | `HTTP 200` | `cited_by=7` (`2019:1, 2018:1, 2016:1, 2014:2, 2012:1`), `is_retracted=False` (`filter=cites:` skipped) |
| **OpenAlex searches** | `"Bazzi Mitter quasi-quadratic residue codes"` (`8`), `"Selected Unsolved Problems in Coding Theory Joyner Kim"` (`15`), `"quasi-quadratic residue codes"` (`15`), `"Some randomized code constructions from group actions Bazzi Mitter"`, `"nonbinary LCD quadratic residue..."` | `HTTP 200` | Located Boston–Hao (`AMC 2018`, `Allerton 2016`, `CONM 724 2019`), Joyner–Shaska (`1606.03159`), Shi–Wang–An (`2410.04412`), Fan–Liu (`1911.09350`), Dihedral Group Codes (`2001.09402`), Xie–Yuan (`1407.8249`), Hannusch–Major (`2110.09244`), Karbaski–Abualrub–Şiap (`FFA 2025`, nonbinary LCD, closed) |
| **Semantic Scholar** | `459b95909fdd23a55886bf3a3087a5e63dd2b581` (`10.46298/dmtcs.429`) | `200` / `/citations` `429` | `citationCount=7`, `referenceCount=29`, `ArXiv: math/0609562`; `/citations` hit `429`, stopped cleanly |
| **OpenCitations v2** | `10.46298/dmtcs.429` | `HTTP 200` | `0` rows (`[]`) |
| **Crossref** | `10.46298/dmtcs.429` | `HTTP 429` | Stopped cleanly |
| **zbMATH Open** | `10.46298/dmtcs.429` / `"quasi-quadratic residue"` | `HTTP 404` / `502` | Unavailable (residual) |
| **5-way local dedup** | `targets/*/TARGET.md`, `RESULTS.md`, `CONTESTED.md` | `0` siblings | Self only (`joyner-dmtcs429-qqr-code-duality`) |
| **`tools/novelty_grep.py`** | `304` files (truncated at 35 lines; keywords `dmtcs.429`, `00972302`, `Joyner`, `QQR`, `Bazzi`, `Mitter`, `isodual`, `formally self-dual`, etc.) | `0` relevant hits | Noise (`committer`, `emitter`, `AkraBazzi`) |
| **isitsolved.com** | `"quasi-quadratic residue"`, `"Joyner"`, `"QQR code"` | `outclaim:1,report:4` / `{}` / `{}` | `0` matching (quasiperiodic Schrödinger, `PSL_3(16)`, Smith transfer) |
| **lefttosolve.com** | `quasi-quadratic residue` / `Joyner` | `HTTP 200` (`1` / `2`) | `0` matching (`mo-415881`, `mo-372475`, `mo-54860`) |
| **hexagonmath.org** sitemaps | `10,966` URLs (`hx_sm_0..5.xml`) | `HTTP 200` | `0` matches (`joyner\|qqr\|quasi[-_]quadratic\|bazzi\|dmtcs[-_]?429`) |
| **HAL** | `"quasi-quadratic residue"` | `HTTP 200`, `numFound=1` | `hal-00972302` (`dmtcs.429` itself) |
| **Zenodo** | `"quasi-quadratic residue"` | `HTTP 200`, `total=0` | `0` |
| **DataCite** | `"quasi-quadratic residue"` | Read timeout | Unavailable (residual) |
| **GitHub** | repos (`7`) / issues (`5`, incl. `gap-packages/guava#106` & `errorcorrectionzoo/eczoo_data#167` inspected directly) | `HTTP 200` | `0` proofs (`guava#106` = generator matrix API oddity; `eczoo#167` = stub PR) |

- **Web searches (`6` queries):** checked Bazzi–Mitter (2006 *IEEE TIT* 52:3210–3219), Joyner–Kim (2011 *Selected Unsolved Problems in Coding Theory*, Birkhäuser), Boston–Hao (`AMC 2018` / `CONM 724 2019`), Gaborit (2001), Bazzi (2003), Chiu–Yau, Horiguchi–Koyama, Carlet–Guilley, Chen–Ling–Liu, Betsumiya–Harada, Kim–Lee, Huffman–Pless. Discarded hallucinated search hit `arXiv:0802.2631` (verified via `arxiv.org/abs/0802.2631` to be a Li I 6708 Å astrophysics paper!).

## 3. Scanned Disjoint Non-VoR Non-Self OA PDFs (`8` PDFs)

All `8` PDFs verified `%PDF-1.x`, `has_p1=True`, SHA-256 distinct from each other and from the VoR/HAL/arXiv self-deposits, extracted via `PDFKit` (`extract_bin`), and scanned for `QQR`/`quasi-quadratic residue`, `Joyner`, `C_NQ`, `Conjecture 3`/`4`, `self-dual`, `isodual`, `LCD`/`complementary-dual`, `A+A*`, and `Bazzi`.

| File | Header | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Paper & Scan Result |
|---|---|---:|---:|---:|---:|---|---|
| `ax_1204_4564.pdf` | `%PDF-1.4` | 11 | 171,765 | 26,082 | 25,001 | `39870585d8d1d5c3728f5f68b0114bbc4fbb9b1a039c175c238dfa2f5750a94e` | Javelle, Mhalla, Perdrix (2012), cites Joyner `[Joy06]` Prop. 1 only. `qqr=0`, `cnq=0`, `selfdual=0`, `isodual=0`, `lcd=0`. |
| `ax_1407_8249.pdf` | `%PDF-1.4` | 40 | 466,712 | 73,348 | 69,638 | `313932b98bef41b19698a6dd3d3fcb936b3f811b62a8285cfc00cfb4687214e5` | Xie, Yuan, Sun (2014), *Quantum Stabilizer Codes From Quadratic Residues Sets*. `qqr=0`, `joyner=0`, `cnq=0`, `selfdual=0`. |
| `ax_1606_03159.pdf` | `%PDF-1.5` | 20 | 470,298 | 44,917 | 43,813 | `608d2ade49f89ae06279a10266d7f64f1c39ac5250f8c8ac62a7fd6d6afd5873` | Joyner & Shaska (2016/2018, *CONM* 703), *Self-inversive polynomials, curves, and codes*. `qqr=0`, `cnq=0`, `isodual=0`, `lcd=0`, `a_astar=0`. |
| `ax_1705_06413.pdf` | `%PDF-1.4` | 22 | 263,178 | 49,333 | 47,809 | `04c1d12544dfd9b1e39de3d83ddedc9ebea1ae576c73c3c097144350656a7736` | **Boston & Hao (2017/2018, *AMC* 12:363–385), *The weight distribution of quasi-quadratic residue codes*.** Restricts to $p \equiv 3 \pmod 4$; merely asserts *"QQR codes are self-dual."* without proof; `cnq=0`, `conj34=0`, `isodual=0`, `lcd=0`, `a_astar=0`. |
| `ax_1911_09350.pdf` | `%PDF-1.4` | 17 | 223,307 | 35,156 | 33,051 | `3536ed71ac4ed5e90b95686655078d4d0ac5623d3039d62bd2f8abb803bcf9c5` | Fan & Liu (2019), *$\mathbb{Z}_2\mathbb{Z}_4$-Additive Cyclic Codes Are Asymptotically Good*. `qqr=0`, `joyner=0`, `selfdual=0`. |
| `ax_2001_09402.pdf` | `%PDF-1.4` | 23 | 284,238 | 49,248 | 46,031 | `aebbd538c9d17c6919920e78e1c9cca2cf64612b2662a20dfece3b629e6a761d` | *Dihedral Group Codes Over Finite Fields* (2020/2021, *IEEE TIT*). `qqr=0`, `joyner=0`, `cnq=0` (`residue` = $\mathbb{Z}_n$). |
| `ax_2110_09244.pdf` | `%PDF-1.5` | 9 | 390,967 | 17,085 | 16,603 | `d09792c80c277a4c6ebdd7ca0b174dc78faa9c217a31f53cd6ed417f3baaf8e6` | Hannusch & Major (2021), *The search of Type I codes*. Cites Joyner–Kim (2011) only; `qqr=0`, `cnq=0`, `isodual=0`. |
| `ax_2410_04412.pdf` | `%PDF-1.5` | 31 | 584,812 | 52,808 | 48,638 | `587696ba078c430195372143ebafdb154510da70248af104fbc7243622131782` | Shi, Wang, An (2024/2025, *IEEE TIT*), *Log-Concave Sequences in Coding Theory*. Cites Joyner–Kim (2011) only; `qqr=0`, `cnq=0`, `isodual=0`. |

- **Totals (`G3_NON_SELF`, 8 PDFs):** `173` pp., `2,855,277` PDF B, `347,977` u8 B, `330,584` chars.
- **Totals (`INCL_VOR_SELF`, 11 PDFs):** `228` pp., `3,573,607` PDF B, `461,750` u8 B, `440,610` chars. *(Comprises 8 non-self + VoR + `hal_self.pdf` + `ax_self_0609562.pdf`, all 11 SHAs distinct.)*

## 4. Disclosed Residuals & Coverage Limits

- **Rate limits, timeouts & server errors (not bypassed):** Crossref `429`, Semantic Scholar `/citations` `429`, `zbMATH` `404`/`502`, DataCite timeout, OpenAlex `filter=cites:` skipped, `unitn_tinnirello.pdf` timeout, `zen_veruete.pdf` `404`.
- **Closed-access / unretrieved full texts:** Bazzi (2003 thesis), Bazzi–Mitter (*IEEE TIT* 52:3210–3219, 2006), Gaborit (*ENDM* 6:423–432, 2001), Joyner–Kim (*Selected Unsolved Problems in Coding Theory*, Birkhäuser, 2011), Boston–Hao (*Allerton 2016* `10.1109/allerton.2016.7852318` & *CONM 724* 2019 `10.1090/conm/724/14595`), Karbaski–Abualrub–Şiap (*FFA 2025* `10.1016/j.ffa.2025.102591`, nonbinary LCD).
- **Unchecked indices:** MathSciNet, Google Scholar, DBLP full-text.
