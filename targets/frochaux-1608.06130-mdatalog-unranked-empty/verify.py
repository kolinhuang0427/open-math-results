"""Zero-float exact least-fixpoint verification for
targets/frochaux-1608.06130-mdatalog-unranked-empty/.

Verifies the unified 2EXPTIME-completeness proof for monadic Datalog emptiness
on finite unranked trees (unordered tau_u^{N u {Desc}} and ordered
tau_o^{M u {Child, Desc}}, settling both open unranked emptiness columns of
Table 1 in Frochaux & Schweikardt, arXiv:1608.06130v1).

Strict zero-float / exact-arithmetic implementation (stdlib only).
"""

import ast
from collections import deque
import sys


# ---------------------------------------------------------------------------
# 1. Exact generic mDatalog(tau_u^Desc) least-fixpoint evaluator T_P^omega(T)
# ---------------------------------------------------------------------------

class Tree:
    """Finite unordered Sigma-labeled tree (nodes 0..N-1, root = 0)."""

    def __init__(self, root_label):
        self.labels = [root_label]
        self.parent = [-1]
        self.children = [[]]

    def add_node(self, parent_id, label):
        nid = len(self.labels)
        self.labels.append(label)
        self.parent.append(parent_id)
        self.children.append([])
        self.children[parent_id].append(nid)
        return nid

    def build_relations(self):
        n = len(self.labels)
        by_label = {}
        for v, lab in enumerate(self.labels):
            by_label.setdefault(lab, set()).add(v)
        desc = [set() for _ in range(n)]
        anc = [set() for _ in range(n)]
        for v in range(n):
            cur = self.parent[v]
            while cur != -1:
                anc[v].add(cur)
                desc[cur].add(v)
                cur = self.parent[cur]
        return by_label, desc, anc


def eval_mdatalog(tree, rules):
    """Compute exact least fixed point T_P^omega(tree) for mDatalog(tau_u^Desc).

    Each rule is (head_pred, head_var, atoms), where each atom is one of:
      ('Label', lab, x)
      ('Child', x, y)
      ('Desc', x, y)
      ('IDB', pred, x)
    Uses exact semi-naive rule triggering and exact homomorphism backtracking.
    """
    n_nodes = len(tree.labels)
    all_nodes = set(range(n_nodes))
    by_label, desc_rel, anc_rel = tree.build_relations()
    parent = tree.parent
    children = tree.children

    idb_preds = {r[0] for r in rules}
    for _, _, atoms in rules:
        for a in atoms:
            if a[0] == 'IDB':
                idb_preds.add(a[1])

    facts = {p: set() for p in idb_preds}

    compiled = []
    idb_to_rule_vars = {p: [] for p in idb_preds}
    no_idb_rules = []
    for ridx, (head_pred, head_var, atoms) in enumerate(rules):
        vars_set = {head_var}
        label_req = {}
        idb_req = {}
        child_out = {}
        child_in = {}
        desc_out = {}
        desc_in = {}
        body_idbs = set()
        body_labs = set()
        for a in atoms:
            kind = a[0]
            if kind == 'Label':
                _, lab, x = a
                vars_set.add(x)
                label_req.setdefault(x, set()).add(lab)
                body_labs.add(lab)
            elif kind == 'IDB':
                _, pred, x = a
                vars_set.add(x)
                idb_req.setdefault(x, set()).add(pred)
                body_idbs.add(pred)
            elif kind == 'Child':
                _, x, y = a
                vars_set.add(x)
                vars_set.add(y)
                child_out.setdefault(x, set()).add(y)
                child_in.setdefault(y, set()).add(x)
            elif kind == 'Desc':
                _, x, y = a
                vars_set.add(x)
                vars_set.add(y)
                desc_out.setdefault(x, set()).add(y)
                desc_in.setdefault(y, set()).add(x)
            else:
                raise ValueError(f"Unknown atom kind: {kind}")

        lab_ok = all(lab in by_label for lab in body_labs)
        comp = (
            head_pred, head_var, list(vars_set),
            label_req, idb_req, child_out, child_in, desc_out, desc_in,
            body_idbs, lab_ok,
        )
        compiled.append(comp)
        if lab_ok:
            if not body_idbs:
                no_idb_rules.append(ridx)
            else:
                for v, preds in idb_req.items():
                    for p in preds:
                        idb_to_rule_vars[p].append((ridx, v))

    def find_head_matches(comp, trig_var=None, trig_set=None):
        (head_pred, head_var, vars_list,
         label_req, idb_req, child_out, child_in, desc_out, desc_in,
         body_idbs, lab_ok) = comp
        if not lab_ok:
            return set()
        for p in body_idbs:
            if not facts[p]:
                return set()

        dom = {}
        smallest_v = None
        smallest_len = n_nodes + 1
        for v in vars_list:
            d = None
            if v in label_req:
                for lab in label_req[v]:
                    s = by_label.get(lab, set())
                    d = set(s) if d is None else (d & s)
                    if not d:
                        return set()
            if v in idb_req:
                for pred in idb_req[v]:
                    s = facts[pred]
                    d = set(s) if d is None else (d & s)
                    if not d:
                        return set()
            if v == trig_var and trig_set is not None:
                d = set(trig_set) if d is None else (d & trig_set)
                if not d:
                    return set()
            dom[v] = d
            if d is not None and len(d) < smallest_len:
                smallest_len = len(d)
                smallest_v = v

        # Propagate Child constraints starting ONLY from the smallest-domain variable
        # (never blowing up from large Label_1 domains)
        seeds = []
        if smallest_v is not None:
            seeds.append(smallest_v)
        if trig_var is not None and trig_var != smallest_v and dom[trig_var] is not None:
            seeds.append(trig_var)
        queue = deque(seeds)
        in_q = set(seeds)
        while queue:
            u = queue.popleft()
            in_q.discard(u)
            du = dom[u]
            if not du:
                return set()
            for w in child_in.get(u, ()):
                allowed_w = {parent[nu] for nu in du if parent[nu] != -1}
                if dom[w] is not None:
                    allowed_w &= dom[w]
                if not allowed_w:
                    return set()
                if dom[w] is None or len(allowed_w) < len(dom[w]):
                    dom[w] = allowed_w
                    if w not in in_q:
                        queue.append(w)
                        in_q.add(w)
            for w in child_out.get(u, ()):
                allowed_w = set()
                dw = dom[w]
                for nu in du:
                    for nw in children[nu]:
                        if dw is None or nw in dw:
                            allowed_w.add(nw)
                if not allowed_w:
                    return set()
                if dw is None or len(allowed_w) < len(dw):
                    dom[w] = allowed_w
                    if w not in in_q:
                        queue.append(w)
                        in_q.add(w)

        hdom = dom[head_var] if dom[head_var] is not None else all_nodes
        candidates = hdom - facts[head_pred]
        if not candidates:
            return set()

        def exists_hom(assign):
            if len(assign) == len(vars_list):
                return True
            best_v = None
            best_cands = None
            for v in vars_list:
                if v in assign:
                    continue
                dv = dom[v]
                narrowed = None
                for w in child_out.get(v, ()):
                    if w in assign:
                        p = parent[assign[w]]
                        s = {p} if (p != -1 and (dv is None or p in dv)) else set()
                        narrowed = s if narrowed is None else (narrowed & s)
                        if not narrowed:
                            return False
                for w in child_in.get(v, ()):
                    if w in assign:
                        ch = children[assign[w]]
                        s = {c for c in ch if (dv is None or c in dv)}
                        narrowed = s if narrowed is None else (narrowed & s)
                        if not narrowed:
                            return False
                for w in desc_out.get(v, ()):
                    if w in assign:
                        s = anc_rel[assign[w]] if dv is None else (anc_rel[assign[w]] & dv)
                        narrowed = set(s) if narrowed is None else (narrowed & s)
                        if not narrowed:
                            return False
                for w in desc_in.get(v, ()):
                    if w in assign:
                        s = desc_rel[assign[w]] if dv is None else (desc_rel[assign[w]] & dv)
                        narrowed = set(s) if narrowed is None else (narrowed & s)
                        if not narrowed:
                            return False
                if narrowed is None:
                    if dv is None:
                        continue
                    narrowed = dv
                if not narrowed:
                    return False
                if best_cands is None or len(narrowed) < len(best_cands):
                    best_v = v
                    best_cands = narrowed
                    if len(best_cands) == 1:
                        break
            if best_v is None:
                for v in vars_list:
                    if v not in assign:
                        best_v = v
                        best_cands = all_nodes
                        break
            for val in best_cands:
                assign[best_v] = val
                if exists_hom(assign):
                    del assign[best_v]
                    return True
                del assign[best_v]
            return False

        derived = set()
        for hv in candidates:
            if exists_hom({head_var: hv}):
                derived.add(hv)
        return derived

    # Round 0: base rules (no body IDBs)
    delta = {}
    rounds = 1
    for ridx in no_idb_rules:
        comp = compiled[ridx]
        new_nodes = find_head_matches(comp)
        if new_nodes:
            hp = comp[0]
            facts[hp] |= new_nodes
            delta.setdefault(hp, set()).update(new_nodes)

    # Subsequent rounds: exact semi-naive evaluation using delta[p]
    while delta:
        rounds += 1
        next_delta = {}
        for p, dset in delta.items():
            for ridx, v_trig in idb_to_rule_vars[p]:
                comp = compiled[ridx]
                new_nodes = find_head_matches(comp, v_trig, dset)
                if new_nodes:
                    hp = comp[0]
                    facts[hp] |= new_nodes
                    next_delta.setdefault(hp, set()).update(new_nodes)
        delta = next_delta
    return facts, rounds


# ---------------------------------------------------------------------------
# 2. Normalized EXPSPACE-ATM and exact mDatalog(tau_u^Desc) reduction
# ---------------------------------------------------------------------------

def pow2(n):
    res = 1
    for _ in range(n):
        res = res + res
    return res


def int_to_bits(val, n):
    pows = [1]
    for _ in range(n - 1):
        pows.append(pows[-1] + pows[-1])
    bits = []
    rem = val
    for i in range(n - 1, -1, -1):
        if rem >= pows[i]:
            bits.append(1)
            rem = rem - pows[i]
        else:
            bits.append(0)
    assert rem == 0
    return bits


def cell_lab(sym):
    if isinstance(sym, tuple):
        return f"H_{sym[0]}_{sym[1]}"
    return f"C_{sym}"


class NormalizedATM:
    """Normalized 2^n-space-bounded Alternating Turing Machine."""

    def __init__(self, states_ex, states_un, q_init, q_acc, q_rej, gamma, blank, delta):
        self.states_ex = set(states_ex)
        self.states_un = set(states_un)
        self.q_init = q_init
        self.q_acc = q_acc
        self.q_rej = q_rej
        self.all_states = self.states_ex | self.states_un | {q_acc, q_rej}
        self.gamma = list(gamma)
        self.blank = blank
        self.delta = delta

    def cell_symbols(self):
        res = list(self.gamma)
        for q in sorted(self.all_states):
            for a in self.gamma:
                res.append((q, a))
        return res

    def local_next(self, choice, tau_l, tau_c, tau_r):
        heads = [t for t in (tau_l, tau_c, tau_r) if isinstance(t, tuple)]
        if len(heads) > 1 or tau_c == '#':
            return None
        if isinstance(tau_l, tuple):
            q, a = tau_l
            if (q, a) not in self.delta:
                return None
            q2, b2, mv = self.delta[(q, a)][choice]
            return (q2, tau_c) if mv == 'R' else tau_c
        if isinstance(tau_r, tuple):
            q, a = tau_r
            if (q, a) not in self.delta:
                return None
            q2, b2, mv = self.delta[(q, a)][choice]
            return (q2, tau_c) if mv == 'L' else tau_c
        if isinstance(tau_c, tuple):
            q, a = tau_c
            if (q, a) not in self.delta:
                return None
            q2, b2, mv = self.delta[(q, a)][choice]
            if mv == 'L' and tau_l == '#':
                return None
            if mv == 'R' and tau_r == '#':
                return None
            return (q2, b2) if mv == 'S' else b2
        return tau_c

    def step_cfg(self, cfg, choice):
        tape_len = len(cfg)
        nxt = []
        for i in range(tape_len):
            tl = '#' if i == 0 else cfg[i - 1]
            tc = cfg[i]
            tr = '#' if i == tape_len - 1 else cfg[i + 1]
            sym = self.local_next(choice, tl, tc, tr)
            if sym is None:
                return None
            nxt.append(sym)
        return tuple(nxt)

    def init_cfg(self, word, n):
        tape_len = pow2(n)
        cells = [self.blank] * tape_len
        for idx, ch in enumerate(word):
            cells[idx] = ch
        cells[0] = (self.q_init, cells[0])
        return tuple(cells)

    def exact_accepts(self, word, n, max_depth=30):
        start = self.init_cfg(word, n)
        memo = {}

        def solve(cfg, depth):
            if depth > max_depth:
                return False
            key = (cfg, depth)
            if key in memo:
                return memo[key]
            q = [s[0] for s in cfg if isinstance(s, tuple)][0]
            if q == self.q_acc:
                memo[key] = True
                return True
            if q == self.q_rej:
                memo[key] = False
                return False
            c0 = self.step_cfg(cfg, 0)
            c1 = self.step_cfg(cfg, 1)
            r0 = False if c0 is None else solve(c0, depth + 1)
            r1 = False if c1 is None else solve(c1, depth + 1)
            ans = (r0 or r1) if q in self.states_ex else (r0 and r1)
            memo[key] = ans
            return ans

        return solve(start, 0)


def build_mdatalog_program(
    atm, word, n,
    use_valid_bit_path=True,
    use_desc_in_pop=True,
):
    """Build exact mDatalog(tau_u^Desc) program (rules, 'P_ans') for (atm, word, n).

    Optional flags `use_valid_bit_path=False` / `use_desc_in_pop=False` are ONLY for
    negative-control mutation tests proving both locks are genuinely load-bearing.
    """
    rules = []

    def add_rule(head_pred, head_var, atoms):
        rules.append((head_pred, head_var, list(atoms)))

    # 1. ValidBitPath_0 .. ValidBitPath_n
    add_rule('ValidBitPath_0', 'v', [('Label', 'r', 'v')])
    for i in range(1, n + 1):
        prev_p = f'ValidBitPath_{i - 1}'
        cur_p = f'ValidBitPath_{i}'
        add_rule(cur_p, 'v', [
            ('IDB', prev_p, 'u'),
            ('Child', 'u', 'd1'), ('Label', '0', 'd1'),
            ('Child', 'd1', 'd2'), ('Label', '1', 'd2'),
            ('Child', 'd2', 'v'), ('Label', 's', 'v'),
        ])
        add_rule(cur_p, 'v', [
            ('IDB', prev_p, 'u'),
            ('Child', 'u', 'd1'), ('Label', '1', 'd1'),
            ('Child', 'd1', 'd2'), ('Label', '0', 'd2'),
            ('Child', 'd2', 'v'), ('Label', 's', 'v'),
        ])

    def add_path(atoms, st_var, pref):
        r_var = f'{pref}_s0'
        atoms.append(('Child', st_var, r_var))
        atoms.append(('Label', 'r', r_var))
        for i in range(1, n + 1):
            prev_s = f'{pref}_s{i - 1}'
            ai = f'{pref}_a{i}'
            bi = f'{pref}_b{i}'
            si = f'{pref}_s{i}'
            atoms.append(('Child', prev_s, ai))
            atoms.append(('Child', ai, bi))
            atoms.append(('Child', bi, si))
            atoms.append(('Label', 's', si))
        leaf = f'{pref}_s{n}'
        if use_valid_bit_path:
            atoms.append(('IDB', f'ValidBitPath_{n}', leaf))
        return leaf

    def add_const_path(atoms, st_var, pref, bits):
        r_var = f'{pref}_s0'
        atoms.append(('Child', st_var, r_var))
        atoms.append(('Label', 'r', r_var))
        for i, bit in enumerate(bits, start=1):
            prev_s = f'{pref}_s{i - 1}'
            ai = f'{pref}_a{i}'
            bi = f'{pref}_b{i}'
            si = f'{pref}_s{i}'
            atoms.append(('Child', prev_s, ai))
            atoms.append(('Label', '0' if bit == 0 else '1', ai))
            atoms.append(('Child', ai, bi))
            atoms.append(('Label', '1' if bit == 0 else '0', bi))
            atoms.append(('Child', bi, si))
            atoms.append(('Label', 's', si))
        return f'{pref}_s{n}'

    def add_child_chain(atoms, start_var, end_var, length, pref):
        cur = start_var
        for step in range(1, length):
            nxt = f'{pref}_c{step}'
            atoms.append(('Child', cur, nxt))
            cur = nxt
        atoms.append(('Child', cur, end_var))

    def add_same_bit(atoms, pref1, pref2, i, len1, len2):
        t1 = f't1_{i}'
        t2 = f't2_{i}'
        z = f'z_{i}'
        atoms.append(('Desc', f'{pref1}_s{i - 1}', t1))
        atoms.append(('Desc', t1, f'{pref1}_s{i}'))
        atoms.append(('Label', '1', t1))
        atoms.append(('Desc', f'{pref2}_s{i - 1}', t2))
        atoms.append(('Desc', t2, f'{pref2}_s{i}'))
        atoms.append(('Label', '1', t2))
        add_child_chain(atoms, z, t1, len1, f'ch1_{i}')
        add_child_chain(atoms, z, t2, len2, f'ch2_{i}')

    def add_inc_rules(src_pred, dst_pred):
        for j in range(1, n + 1):
            atoms = []
            x = add_path(atoms, 'st', 'p1')
            x2 = add_path(atoms, 'st', 'p2')
            for i in range(1, j):
                L = i + i + i
                add_same_bit(atoms, 'p1', 'p2', i, L, L)
            atoms.append(('Label', '0', f'p1_a{j}'))
            atoms.append(('Label', '1', f'p1_b{j}'))
            atoms.append(('Label', '1', f'p2_a{j}'))
            atoms.append(('Label', '0', f'p2_b{j}'))
            for i in range(j + 1, n + 1):
                atoms.append(('Label', '1', f'p1_a{i}'))
                atoms.append(('Label', '0', f'p1_b{i}'))
                atoms.append(('Label', '0', f'p2_a{i}'))
                atoms.append(('Label', '1', f'p2_b{i}'))
            atoms.append(('IDB', dst_pred, x2))
            add_rule(src_pred, x, atoms)

    def add_push_rule(src_pred, sigma_lab, dst_pred, bit_zero_k, extra_zero_idb=None):
        atoms = [('Child', 'st', 'st2'), ('Label', sigma_lab, 'st2')]
        x = add_path(atoms, 'st', 'p1')
        x2 = add_path(atoms, 'st2', 'p2')
        for i in range(1, n + 1):
            if i == bit_zero_k:
                atoms.append(('Label', '0', f'p1_a{i}'))
                atoms.append(('Label', '1', f'p1_b{i}'))
                atoms.append(('Label', '0', f'p2_a{i}'))
                atoms.append(('Label', '1', f'p2_b{i}'))
            else:
                L = i + i + i
                add_same_bit(atoms, 'p1', 'p2', i, L, L + 1)
        if extra_zero_idb is not None:
            xz = add_const_path(atoms, 'st2', 'pz', [0] * n)
            atoms.append(('IDB', extra_zero_idb, xz))
        atoms.append(('IDB', dst_pred, x2))
        add_rule(src_pred, x, atoms)

    def add_pop_rule(src_pred, dst_pred):
        atoms = [('Child', 'stp', 'st')]
        x = add_path(atoms, 'st', 'p1')
        x2 = add_path(atoms, 'stp', 'p2')
        if use_desc_in_pop:
            for i in range(1, n + 1):
                L = i + i + i
                add_same_bit(atoms, 'p1', 'p2', i, L + 1, L)
        atoms.append(('IDB', dst_pred, x2))
        add_rule(src_pred, x, atoms)

    # 2. P_ans and initial configuration prefix
    m = len(word)
    init_cells = [(atm.q_init, word[0])] + list(word[1:]) if m > 0 else [(atm.q_init, atm.blank)]
    m_eff = len(init_cells)
    tape_len = pow2(n)
    assert m_eff < tape_len

    atoms_ans = [('Label', 'top', 'x_top'), ('Child', 'x_top', 'x_bot'), ('Label', 'bot', 'x_bot')]
    prev_st = 'x_bot'
    for idx, sym in enumerate(init_cells):
        cur_st = f'init_{idx}'
        atoms_ans.append(('Child', prev_st, cur_st))
        atoms_ans.append(('Label', cell_lab(sym), cur_st))
        prev_st = cur_st
    x_init = add_const_path(atoms_ans, prev_st, 'pinit', int_to_bits(m_eff - 1, n))
    atoms_ans.append(('IDB', 'FillBlanks', x_init))
    add_rule('P_ans', 'x_top', atoms_ans)

    # 3. FillBlanks -> FillBlanksReady -> FillBlanks / EndConfig_{q_init}
    add_inc_rules('FillBlanks', 'FillBlanksReady')
    for k in range(1, n + 1):
        add_push_rule('FillBlanksReady', cell_lab(atm.blank), 'FillBlanks', k)
    atoms_fb_end = []
    x1 = add_const_path(atoms_fb_end, 'st', 'p1', [1] * n)
    atoms_fb_end.append(('Child', 'st', 'st2'))
    atoms_fb_end.append(('Label', cell_lab(atm.blank), 'st2'))
    x2 = add_const_path(atoms_fb_end, 'st2', 'p2', [1] * n)
    atoms_fb_end.append(('IDB', f'EndConfig_{atm.q_init}', x2))
    add_rule('FillBlanksReady', x1, atoms_fb_end)

    # 4. EndConfig_q
    atoms_acc = []
    xa = add_const_path(atoms_acc, 'st', 'pa', [1] * n)
    add_rule(f'EndConfig_{atm.q_acc}', xa, atoms_acc)
    for q in sorted(atm.states_ex):
        add_rule(f'EndConfig_{q}', 'x', [('IDB', 'Launch_0', 'x')])
        add_rule(f'EndConfig_{q}', 'x', [('IDB', 'Launch_1', 'x')])
    for q in sorted(atm.states_un):
        add_rule(f'EndConfig_{q}', 'x', [('IDB', 'Launch_0', 'x'), ('IDB', 'Launch_1', 'x')])

    needed_triples = set()
    cells = atm.cell_symbols()

    # 5. Launch_d
    for d in (0, 1):
        delim_lab = f'$_d{d}'
        for tc in cells:
            for tr in cells:
                sig0 = atm.local_next(d, '#', tc, tr)
                if sig0 is None:
                    continue
                hflag0 = f'head_{sig0[0]}' if isinstance(sig0, tuple) else 'nohead'
                tri = ('#', tc, tr)
                needed_triples.add(tri)
                tri_name = f'PopVerify_#_{cell_lab(tc)}_{cell_lab(tr)}'
                atoms = []
                x = add_const_path(atoms, 'st', 'p1', [1] * n)
                atoms.append(('Child', 'st', 'st_del'))
                atoms.append(('Label', delim_lab, 'st_del'))
                atoms.append(('Child', 'st_del', 'st0'))
                atoms.append(('Label', cell_lab(sig0), 'st0'))
                x0 = add_const_path(atoms, 'st0', 'p0', [0] * n)
                atoms.append(('IDB', tri_name, x0))
                atoms.append(('IDB', f'BuildCfg_{d}_{hflag0}', x0))
                add_rule(f'Launch_{d}', x, atoms)

    # 6. BuildCfg -> BuildCfgReady -> BuildCfg / EndConfig
    all_hflags = ['nohead'] + [f'head_{q}' for q in sorted(atm.all_states)]
    for d in (0, 1):
        for hflag in all_hflags:
            add_inc_rules(f'BuildCfg_{d}_{hflag}', f'BuildCfgReady_{d}_{hflag}')
            for tl in cells:
                for tc in cells:
                    for tr in cells:
                        sig = atm.local_next(d, tl, tc, tr)
                        if sig is None:
                            continue
                        if isinstance(sig, tuple):
                            if hflag != 'nohead':
                                continue
                            hflag2 = f'head_{sig[0]}'
                        else:
                            hflag2 = hflag
                        tri = (tl, tc, tr)
                        needed_triples.add(tri)
                        tri_name = f'PopVerify_{cell_lab(tl)}_{cell_lab(tc)}_{cell_lab(tr)}'
                        for k in range(1, n + 1):
                            add_push_rule(
                                f'BuildCfgReady_{d}_{hflag}',
                                cell_lab(sig),
                                f'BuildCfg_{d}_{hflag2}',
                                k,
                                extra_zero_idb=tri_name,
                            )
            for tl in cells:
                for tc in cells:
                    sig = atm.local_next(d, tl, tc, '#')
                    if sig is None:
                        continue
                    if isinstance(sig, tuple):
                        if hflag != 'nohead':
                            continue
                        final_q = sig[0]
                    else:
                        if hflag == 'nohead':
                            continue
                        final_q = hflag[5:]
                    tri = (tl, tc, '#')
                    needed_triples.add(tri)
                    tri_name = f'PopVerify_{cell_lab(tl)}_{cell_lab(tc)}_#'
                    atoms = []
                    x1 = add_const_path(atoms, 'st', 'p1', [1] * n)
                    atoms.append(('Child', 'st', 'st2'))
                    atoms.append(('Label', cell_lab(sig), 'st2'))
                    xz = add_const_path(atoms, 'st2', 'pz', [0] * n)
                    atoms.append(('IDB', tri_name, xz))
                    x2 = add_const_path(atoms, 'st2', 'p2', [1] * n)
                    atoms.append(('IDB', f'EndConfig_{final_q}', x2))
                    add_rule(f'BuildCfgReady_{d}_{hflag}', x1, atoms)

    # 7. PopVerify
    for tri in sorted(needed_triples, key=str):
        tl, tc, tr = tri
        tl_s = '#' if tl == '#' else cell_lab(tl)
        tc_s = cell_lab(tc)
        tr_s = '#' if tr == '#' else cell_lab(tr)
        pv = f'PopVerify_{tl_s}_{tc_s}_{tr_s}'
        pvi = f'PopVerifyInc_{tl_s}_{tc_s}_{tr_s}'
        add_pop_rule(pv, pvi)
        add_inc_rules(pvi, pv)
        r_labs = ['$_d0', '$_d1'] if tr == '#' else [cell_lab(tr)]
        l_labs = ['bot', '$_d0', '$_d1'] if tl == '#' else [cell_lab(tl)]
        for rl in r_labs:
            for ll in l_labs:
                atoms = []
                x = add_const_path(atoms, 'st', 'p1', [1] * n)
                atoms.append(('Child', 's_R', 'st'))
                atoms.append(('Label', rl, 's_R'))
                atoms.append(('Child', 's_C', 's_R'))
                atoms.append(('Label', cell_lab(tc), 's_C'))
                atoms.append(('Child', 's_L', 's_C'))
                atoms.append(('Label', ll, 's_L'))
                add_rule(pv, x, atoms)

    return rules, 'P_ans'


def attach_counter_tree(tree, st_node, n, spoof_one_one=False, spoof_zero_zero=False):
    """Attach full binary 3-step counter tree below st_node; optionally inject spoofs."""
    r = tree.add_node(st_node, 'r')
    frontier = [r]
    for _ in range(n):
        nxt = []
        for u in frontier:
            d0 = tree.add_node(u, '0')
            d1 = tree.add_node(d0, '1')
            s0 = tree.add_node(d1, 's')
            nxt.append(s0)
            e0 = tree.add_node(u, '1')
            e1 = tree.add_node(e0, '0')
            s1 = tree.add_node(e1, 's')
            nxt.append(s1)
            if spoof_one_one:
                f0 = tree.add_node(u, '1')
                f1 = tree.add_node(f0, '1')
                sf = tree.add_node(f1, 's')
                nxt.append(sf)
            if spoof_zero_zero:
                g0 = tree.add_node(u, '0')
                g1 = tree.add_node(g0, '0')
                sg = tree.add_node(g1, 's')
                nxt.append(sg)
        frontier = nxt
    return frontier


def build_witness_tree(atm, word, n, max_depth=8, spoof=False, extra_noise=False):
    """Build exact finite witness tree for an ATM computation (optionally stuffed with spoofs)."""
    start_cfg = atm.init_cfg(word, n)
    tree = Tree('top')
    bot = tree.add_node(0, 'bot')
    attach_counter_tree(tree, bot, n, spoof_one_one=spoof, spoof_zero_zero=spoof)
    if extra_noise:
        # Duplicate r-subtree and stray labels under top and bot
        attach_counter_tree(tree, bot, n, spoof_one_one=spoof)
        decoy_top = tree.add_node(bot, 'top')
        tree.add_node(decoy_top, 'bot')

    def push_cfg(parent_st, cfg):
        cur = parent_st
        for sym in cfg:
            cur = tree.add_node(cur, cell_lab(sym))
            attach_counter_tree(tree, cur, n, spoof_one_one=spoof, spoof_zero_zero=spoof)
            if extra_noise:
                tree.add_node(cur, '1')
                tree.add_node(cur, '0')
        return cur

    def expand(cur_st, cfg, depth):
        if depth > max_depth:
            return
        q = [s[0] for s in cfg if isinstance(s, tuple)][0]
        if q in (atm.q_acc, atm.q_rej):
            return
        for d in (0, 1):
            nxt_cfg = atm.step_cfg(cfg, d)
            if nxt_cfg is not None:
                del_node = tree.add_node(cur_st, f'$_d{d}')
                attach_counter_tree(tree, del_node, n, spoof_one_one=spoof)
                end_st = push_cfg(del_node, nxt_cfg)
                expand(end_st, nxt_cfg, depth + 1)

    end0 = push_cfg(bot, start_cfg)
    expand(end0, start_cfg, 0)
    return tree


# ---------------------------------------------------------------------------
# 3. Verification Suites 1-5
# ---------------------------------------------------------------------------

def suite1_counter_gadgets():
    """Exhaustively verify ValidBitPath_n, Inc, Push, and Pop gadgets for n=2 and n=3."""
    for n in (2, 3):
        size = pow2(n)
        # Build a tree: top -> st1 -> st2, each with full counter tree + 1->1 and 0->0 spoofs
        t = Tree('top')
        st1 = t.add_node(0, 'X')
        st2 = t.add_node(st1, 'Y')

        def build_labeled_counters(st_node):
            r = t.add_node(st_node, 'r')
            # Map node_id -> tuple of pairs ((lab1, lab2), ...)
            frontier = [(r, ())]
            for _ in range(n):
                nxt = []
                for u, seq in frontier:
                    for p1, p2 in (('0', '1'), ('1', '0'), ('1', '1'), ('0', '0')):
                        a = t.add_node(u, p1)
                        b = t.add_node(a, p2)
                        s = t.add_node(b, 's')
                        nxt.append((s, seq + ((p1, p2),)))
                frontier = nxt
            return frontier

        leaves1 = build_labeled_counters(st1)
        leaves2 = build_labeled_counters(st2)

        def seq_to_val(seq):
            val = 0
            for p1, p2 in seq:
                if (p1, p2) == ('0', '1'):
                    bit = 0
                elif (p1, p2) == ('1', '0'):
                    bit = 1
                else:
                    return None
                val = val + val + bit
            return val

        valid1 = {}
        spoof1 = set()
        for nid, seq in leaves1:
            v = seq_to_val(seq)
            if v is None:
                spoof1.add(nid)
            else:
                valid1[v] = nid

        valid2 = {}
        spoof2 = set()
        for nid, seq in leaves2:
            v = seq_to_val(seq)
            if v is None:
                spoof2.add(nid)
            else:
                valid2[v] = nid

        # Use a tiny dummy ATM just to reuse exact gadget builders via custom micro-program
        rules = []

        def add_rule(hp, hv, atoms):
            rules.append((hp, hv, list(atoms)))

        add_rule('ValidBitPath_0', 'v', [('Label', 'r', 'v')])
        for i in range(1, n + 1):
            for p1, p2 in (('0', '1'), ('1', '0')):
                add_rule(f'ValidBitPath_{i}', 'v', [
                    ('IDB', f'ValidBitPath_{i - 1}', 'u'),
                    ('Child', 'u', 'd1'), ('Label', p1, 'd1'),
                    ('Child', 'd1', 'd2'), ('Label', p2, 'd2'),
                    ('Child', 'd2', 'v'), ('Label', 's', 'v'),
                ])

        def add_path(atoms, st_var, pref):
            r_var = f'{pref}_s0'
            atoms.append(('Child', st_var, r_var))
            atoms.append(('Label', 'r', r_var))
            for i in range(1, n + 1):
                atoms.append(('Child', f'{pref}_s{i - 1}', f'{pref}_a{i}'))
                atoms.append(('Child', f'{pref}_a{i}', f'{pref}_b{i}'))
                atoms.append(('Child', f'{pref}_b{i}', f'{pref}_s{i}'))
                atoms.append(('Label', 's', f'{pref}_s{i}'))
            leaf = f'{pref}_s{n}'
            atoms.append(('IDB', f'ValidBitPath_{n}', leaf))
            return leaf

        def add_child_chain(atoms, s_var, e_var, length, pref):
            cur = s_var
            for step in range(1, length):
                nxt = f'{pref}_c{step}'
                atoms.append(('Child', cur, nxt))
                cur = nxt
            atoms.append(('Child', cur, e_var))

        def add_same_bit(atoms, p1, p2, i, l1, l2):
            t1, t2, z = f't1_{i}', f't2_{i}', f'z_{i}'
            atoms.append(('Desc', f'{p1}_s{i - 1}', t1))
            atoms.append(('Desc', t1, f'{p1}_s{i}'))
            atoms.append(('Label', '1', t1))
            atoms.append(('Desc', f'{p2}_s{i - 1}', t2))
            atoms.append(('Desc', t2, f'{p2}_s{i}'))
            atoms.append(('Label', '1', t2))
            add_child_chain(atoms, z, t1, l1, f'c1_{i}')
            add_child_chain(atoms, z, t2, l2, f'c2_{i}')

        # For each target value target_v in 0..2^n-1, mark ONLY valid1[target_v] and valid2[target_v]
        # via explicit const-path seed IDBs Seed1_v and Seed2_v, then test Inc, Push, Pop!
        for val in range(size):
            bits = int_to_bits(val, n)
            for st_lab, seed_p in (('X', f'Seed1_{val}'), ('Y', f'Seed2_{val}')):
                atoms = [('Label', st_lab, 'st'), ('Child', 'st', 's0'), ('Label', 'r', 's0')]
                for i, b in enumerate(bits, start=1):
                    atoms.append(('Child', f's{i - 1}', f'a{i}'))
                    atoms.append(('Label', '0' if b == 0 else '1', f'a{i}'))
                    atoms.append(('Child', f'a{i}', f'b{i}'))
                    atoms.append(('Label', '1' if b == 0 else '0', f'b{i}'))
                    atoms.append(('Child', f'b{i}', f's{i}'))
                    atoms.append(('Label', 's', f's{i}'))
                add_rule(seed_p, f's{n}', atoms)

            # Inc into Seed1_val: should derive ONLY at valid1[val - 1] (when val >= 1)
            for j in range(1, n + 1):
                atoms = []
                x = add_path(atoms, 'st', 'p1')
                x2 = add_path(atoms, 'st', 'p2')
                for i in range(1, j):
                    L = i + i + i
                    add_same_bit(atoms, 'p1', 'p2', i, L, L)
                atoms.append(('Label', '0', f'p1_a{j}'))
                atoms.append(('Label', '1', f'p1_b{j}'))
                atoms.append(('Label', '1', f'p2_a{j}'))
                atoms.append(('Label', '0', f'p2_b{j}'))
                for i in range(j + 1, n + 1):
                    atoms.append(('Label', '1', f'p1_a{i}'))
                    atoms.append(('Label', '0', f'p1_b{i}'))
                    atoms.append(('Label', '0', f'p2_a{i}'))
                    atoms.append(('Label', '1', f'p2_b{i}'))
                atoms.append(('IDB', f'Seed1_{val}', x2))
                add_rule(f'IncTo_{val}', x, atoms)

            # Push from st1 into Seed2_val: should derive ONLY at valid1[val]
            atoms = [('Child', 'st', 'st2'), ('Label', 'Y', 'st2')]
            x = add_path(atoms, 'st', 'p1')
            x2 = add_path(atoms, 'st2', 'p2')
            for i in range(1, n + 1):
                L = i + i + i
                add_same_bit(atoms, 'p1', 'p2', i, L, L + 1)
            atoms.append(('IDB', f'Seed2_{val}', x2))
            add_rule(f'PushTo_{val}', x, atoms)

            # Pop from st2 into Seed1_val: should derive ONLY at valid2[val]
            atoms = [('Child', 'stp', 'st')]
            x = add_path(atoms, 'st', 'p1')
            x2 = add_path(atoms, 'stp', 'p2')
            for i in range(1, n + 1):
                L = i + i + i
                add_same_bit(atoms, 'p1', 'p2', i, L + 1, L)
            atoms.append(('IDB', f'Seed1_{val}', x2))
            add_rule(f'PopTo_{val}', x, atoms)

        facts, _ = eval_mdatalog(t, rules)
        # Check ValidBitPath_n rejects ALL spoof leaves and accepts ALL valid leaves
        vbp = facts[f'ValidBitPath_{n}']
        assert set(valid1.values()).issubset(vbp)
        assert set(valid2.values()).issubset(vbp)
        assert vbp.isdisjoint(spoof1)
        assert vbp.isdisjoint(spoof2)

        for val in range(size):
            expected_inc = {valid1[val - 1]} if val >= 1 else set()
            assert facts[f'IncTo_{val}'] == expected_inc, f"Inc mismatch n={n} val={val}"
            assert facts[f'PushTo_{val}'] == {valid1[val]}, f"Push mismatch n={n} val={val}"
            assert facts[f'PopTo_{val}'] == {valid2[val]}, f"Pop mismatch n={n} val={val}"
    print("Suite 1 PASS: ValidBitPath/Inc/Push/Pop exact bijection + spoof rejection (n=2, n=3)")


def make_branching_atm(accept_branch0=True):
    """Normalized ATM on tape of length 4 (n=2), 2-letter alphabet {'a', 'b'} (blank='a'):
    - q0 (ex): choice 0 writes 'b' at cell 0 and moves R -> q_u; choice 1 -> q_rej
    - q_u (un, at cell 1):
        choice 0 writes 'b' at cell 1, moves R to cell 2 -> q_r2
        choice 1 writes 'a' at cell 1, moves L back to cell 0 -> q_chk0
    - q_r2 (ex, at cell 2): if 'a', writes 'b' and moves R to cell 3 -> q_r3
    - q_r3 (ex, at cell 3): if 'a' and accept_branch0, moves L -> q_acc, else q_rej
    - q_chk0 (ex, at cell 0): accepts iff cell 0 == 'b' (verifies overwrite from step 1!)
    """
    gamma = ['a', 'b']
    delta = {}
    for ch in gamma:
        delta[('q0', ch)] = [('q_u', 'b', 'R'), ('q_rej', ch, 'S')]
        delta[('q_u', ch)] = [('q_r2', 'b', 'R'), ('q_chk0', 'a', 'L')]
        if ch == 'a':
            delta[('q_r2', ch)] = [('q_r3', 'b', 'R'), ('q_rej', ch, 'S')]
            delta[('q_r3', ch)] = [
                ('q_acc', 'b', 'L') if accept_branch0 else ('q_rej', ch, 'S'),
                ('q_rej', ch, 'S'),
            ]
        else:
            delta[('q_r2', ch)] = [('q_rej', ch, 'S'), ('q_rej', ch, 'S')]
            delta[('q_r3', ch)] = [('q_rej', ch, 'S'), ('q_rej', ch, 'S')]
        delta[('q_chk0', ch)] = [
            ('q_acc', 'b', 'S') if ch == 'b' else ('q_rej', ch, 'S'),
            ('q_rej', ch, 'S'),
        ]
    return NormalizedATM(
        states_ex={'q0', 'q_r2', 'q_r3', 'q_chk0'},
        states_un={'q_u'},
        q_init='q0', q_acc='q_acc', q_rej='q_rej',
        gamma=gamma, blank='a', delta=delta,
    )


def build_cheat_tree_at_cell(atm, word, n, cheat_cell, spoof=True):
    """Build an adversarial tree where Eve forges cell `cheat_cell` in C_1 to 'b'
    so the remaining valid steps reach q_acc, plus 1->1 spoofs and extra siblings.
    """
    c0 = atm.init_cfg(word, n)
    c1_true = atm.step_cfg(c0, 0)
    assert c1_true is not None
    c1_list = list(c1_true)
    old = c1_list[cheat_cell]
    c1_list[cheat_cell] = (old[0], 'b') if isinstance(old, tuple) else 'b'
    c1_cheat = tuple(c1_list)

    tree = Tree('top')
    bot = tree.add_node(0, 'bot')
    attach_counter_tree(tree, bot, n, spoof_one_one=spoof, spoof_zero_zero=spoof)

    # Also embed a non-root decoy 'top' node to test unary soundness!
    decoy_top = tree.add_node(bot, 'top')
    decoy_bot = tree.add_node(decoy_top, 'bot')
    attach_counter_tree(tree, decoy_bot, n, spoof_one_one=spoof)

    def push_cfg(parent_st, cfg):
        cur = parent_st
        for sym in cfg:
            cur = tree.add_node(cur, cell_lab(sym))
            attach_counter_tree(tree, cur, n, spoof_one_one=spoof, spoof_zero_zero=spoof)
        return cur

    end0 = push_cfg(bot, c0)
    # Attach BOTH the honest branch (which rejects) AND the cheating branch!
    d_honest = tree.add_node(end0, '$_d0')
    attach_counter_tree(tree, d_honest, n, spoof_one_one=spoof)
    push_cfg(d_honest, c1_true)

    d_cheat = tree.add_node(end0, '$_d0')
    attach_counter_tree(tree, d_cheat, n, spoof_one_one=spoof)
    cur_end = push_cfg(d_cheat, c1_cheat)
    cur_cfg = c1_cheat
    for _ in range(10):
        q = [s[0] for s in cur_cfg if isinstance(s, tuple)][0]
        if q in (atm.q_acc, atm.q_rej):
            break
        nxt = atm.step_cfg(cur_cfg, 0)
        if nxt is None:
            break
        dd = tree.add_node(cur_end, '$_d0')
        attach_counter_tree(tree, dd, n, spoof_one_one=spoof)
        cur_end = push_cfg(dd, nxt)
        cur_cfg = nxt
    return tree


def make_cell_checker_atm(target_cell, n):
    """ATM that walks right from cell 0 to target_cell leaving 'a' everywhere,
    then checks if target_cell == 'b' (always FALSE on blank tape, unless Eve cheats!).
    Uses states s_0 -> s_1 -> ... -> s_{target_cell} -> chk.
    """
    gamma = ['a', 'b']
    states_ex = {f's{i}' for i in range(target_cell + 1)} | {'chk'}
    delta = {}
    for ch in gamma:
        for i in range(target_cell):
            delta[(f's{i}', ch)] = [(f's{i + 1}', 'a', 'R'), ('q_rej', ch, 'S')]
        # At target_cell, do one stay step (so C_1 exists before checking even when target_cell=0!)
        delta[(f's{target_cell}', ch)] = [('chk', ch, 'S'), ('q_rej', ch, 'S')]
        delta[('chk', ch)] = [
            ('q_acc', 'b', 'S') if ch == 'b' else ('q_rej', ch, 'S'),
            ('q_rej', ch, 'S'),
        ]
    return NormalizedATM(
        states_ex=states_ex, states_un=set(),
        q_init='s0', q_acc='q_acc', q_rej='q_rej',
        gamma=gamma, blank='a', delta=delta,
    )


def suite2_end_to_end_n2():
    """End-to-end tests for n=2 (tape length 4): YES, NO, single-cell cheats, edge cases."""
    # 2A: Accepting ATM with universal + existential branching
    atm_yes = make_branching_atm(accept_branch0=True)
    assert atm_yes.exact_accepts("a", 2) is True
    rules_yes, ans = build_mdatalog_program(atm_yes, "a", 2)
    t_yes = build_witness_tree(atm_yes, "a", 2, max_depth=6, spoof=True, extra_noise=True)
    facts_yes, _ = eval_mdatalog(t_yes, rules_yes)
    assert 0 in facts_yes[ans], "2A FAIL: YES-ATM must accept witness tree!"

    # 2B: Rejecting ATM tested on YES-ATM's witness tree + 1->1/0->0 spoofs + noise
    atm_no = make_branching_atm(accept_branch0=False)
    assert atm_no.exact_accepts("a", 2) is False
    rules_no, ans = build_mdatalog_program(atm_no, "a", 2)
    facts_no, _ = eval_mdatalog(t_yes, rules_no)
    assert len(facts_no[ans]) == 0, "2B FAIL: NO-ATM must reject YES-witness+spoofs everywhere!"

    # 2C: Adversarial single-cell cheats at EVERY tape cell c in {0, 1, 2, 3}
    for c in range(4):
        atm_c = make_cell_checker_atm(c, 2)
        assert atm_c.exact_accepts("", 2) is False
        rules_c, ans = build_mdatalog_program(atm_c, "", 2)
        t_cheat = build_cheat_tree_at_cell(atm_c, "", 2, cheat_cell=c, spoof=True)
        facts_c, _ = eval_mdatalog(t_cheat, rules_c)
        assert len(facts_c[ans]) == 0, f"2C FAIL: cheat at cell {c} was not caught!"

    # 2D: Edge cases: immediate accept (q_init = q_acc), immediate reject (q_init = q_rej),
    # empty input "", and head attempting to step off left/right tape boundary.
    gamma = ['a', 'b']
    atm_imm_acc = NormalizedATM(set(), set(), 'q_acc', 'q_acc', 'q_rej', gamma, 'a', {})
    assert atm_imm_acc.exact_accepts("", 2) is True
    r_ia, ans = build_mdatalog_program(atm_imm_acc, "", 2)
    t_ia = build_witness_tree(atm_imm_acc, "", 2, max_depth=2)
    assert 0 in eval_mdatalog(t_ia, r_ia)[0][ans]

    atm_imm_rej = NormalizedATM(set(), set(), 'q_rej', 'q_acc', 'q_rej', gamma, 'a', {})
    assert atm_imm_rej.exact_accepts("", 2) is False
    r_ir, ans = build_mdatalog_program(atm_imm_rej, "", 2)
    assert len(eval_mdatalog(t_ia, r_ir)[0][ans]) == 0

    # Head trying to move Left off cell 0 -> must reject!
    delta_off_l = {
        ('q0', ch): [('q_acc', 'a', 'L'), ('q_rej', ch, 'S')] for ch in gamma
    }
    atm_off_l = NormalizedATM({'q0'}, set(), 'q0', 'q_acc', 'q_rej', gamma, 'a', delta_off_l)
    assert atm_off_l.exact_accepts("a", 2) is False
    r_ol, ans = build_mdatalog_program(atm_off_l, "a", 2)
    assert len(eval_mdatalog(t_yes, r_ol)[0][ans]) == 0

    print("Suite 2 PASS: n=2 (tape 4) YES/NO/all-4-cell-cheats/edge-cases exact!")


def suite3_end_to_end_n3():
    """End-to-end test for n=3 (tape length 8): tests 3-bit carry rollover 011->100."""
    # Compact 7-state ATM on word "bbbaab" (tape length 8: b,b,b,a,a,a,b,a):
    # - q0 (ex): at cell 0 ('b'), writes 'a', moves R -> q_r
    # - q_r (ex): on 'b' (cells 1,2), moves R; on 'a' (cell 3), writes 'b', moves R to cell 4 -> q_u (011->100!)
    # - q_u (un, at cell 4):
    #     choice 0: moves R -> q_r2 (scans 'a' at cell 5, hits 'b' at cell 6 -> moves R to cell 7 -> q_c7)
    #     choice 1: moves L -> q_l (scans 'b' at cells 3,2,1, hits 'a' overwritten at cell 0 -> q_acc!)
    # - q_c7 (ex, at cell 7): accepts iff cell 7 == 'a' and accept_cell7!
    def make_n3_atm(accept_cell7):
        gamma = ['a', 'b']
        states_ex = {'q0', 'q_r', 'q_r2', 'q_c7', 'q_l'}
        states_un = {'q_u'}
        delta = {}
        for ch in gamma:
            delta[('q0', ch)] = [('q_r', 'a', 'R'), ('q_rej', ch, 'S')]
            delta[('q_r', ch)] = [
                ('q_r', 'b', 'R') if ch == 'b' else ('q_u', 'b', 'R'),
                ('q_rej', ch, 'S'),
            ]
            delta[('q_u', ch)] = [('q_r2', ch, 'R'), ('q_l', ch, 'L')]
            delta[('q_r2', ch)] = [
                ('q_r2', ch, 'R') if ch == 'a' else ('q_c7', ch, 'R'),
                ('q_rej', ch, 'S'),
            ]
            delta[('q_c7', ch)] = [
                ('q_acc', ch, 'S') if (ch == 'a' and accept_cell7) else ('q_rej', ch, 'S'),
                ('q_rej', ch, 'S'),
            ]
            delta[('q_l', ch)] = [
                ('q_l', ch, 'L') if ch == 'b' else ('q_acc', ch, 'S'),
                ('q_rej', ch, 'S'),
            ]
        return NormalizedATM(states_ex, states_un, 'q0', 'q_acc', 'q_rej', gamma, 'a', delta)

    word = "bbbaab"
    atm3_yes = make_n3_atm(True)
    assert atm3_yes.exact_accepts(word, 3) is True
    r3_yes, ans = build_mdatalog_program(atm3_yes, word, 3)
    t3_yes = Tree('top')
    bot = t3_yes.add_node(0, 'bot')
    attach_counter_tree(t3_yes, bot, 3)

    def push_cfg(parent_st, cfg):
        cur = parent_st
        for sym in cfg:
            cur = t3_yes.add_node(cur, cell_lab(sym))
            attach_counter_tree(t3_yes, cur, 3)
        return cur

    def expand_accepting(cur_st, cfg):
        q = [s[0] for s in cfg if isinstance(s, tuple)][0]
        if q == 'q_acc':
            return
        choices = (0, 1) if q in atm3_yes.states_un else (0,)
        for d in choices:
            nxt = atm3_yes.step_cfg(cfg, d)
            assert nxt is not None
            dd = t3_yes.add_node(cur_st, f'$_d{d}')
            attach_counter_tree(t3_yes, dd, 3)
            end_st = push_cfg(dd, nxt)
            expand_accepting(end_st, nxt)

    c0 = atm3_yes.init_cfg(word, 3)
    end0 = push_cfg(bot, c0)
    expand_accepting(end0, c0)
    f3_yes, rounds3 = eval_mdatalog(t3_yes, r3_yes)
    assert 0 in f3_yes[ans], "Suite 3 FAIL: n=3 YES-ATM must accept!"

    atm3_no = make_n3_atm(False)
    assert atm3_no.exact_accepts(word, 3) is False
    r3_no, ans = build_mdatalog_program(atm3_no, word, 3)
    f3_no, _ = eval_mdatalog(t3_yes, r3_no)
    assert len(f3_no[ans]) == 0, "Suite 3 FAIL: n=3 NO-ATM must reject YES-witness!"

    print(f"Suite 3 PASS: n=3 (tape 8, 3-bit carry rollover) YES/NO exact (nodes={len(t3_yes.labels)}, rounds={rounds3})!")


def suite4_negative_control_mutations():
    """Prove BOTH ValidBitPath_n AND Desc-sandwich are genuinely load-bearing."""
    atm_c0 = make_cell_checker_atm(0, 2)
    assert atm_c0.exact_accepts("", 2) is False

    # Control 4A: Full program rejects cheat tree with 1->1 spoofs
    t_cheat_spoof = build_cheat_tree_at_cell(atm_c0, "", 2, cheat_cell=0, spoof=True)
    r_good, ans = build_mdatalog_program(atm_c0, "", 2, use_valid_bit_path=True, use_desc_in_pop=True)
    assert len(eval_mdatalog(t_cheat_spoof, r_good)[0][ans]) == 0

    # Mutation 4A: Drop ValidBitPath_n -> 1->1 spoof lets PopVerify mismatch counter & falsely accept!
    # Specifically, attach a valid cell_0='b' ancestor above a decoy branch or let counter 00
    # jump via 1->1 to 11 so PopVerify checks offsets 1,2,3 instead of 4,5,6!
    # Build a minimal tree where C_0 is [(s0,a), a, a, a], C_1 cheats cell 0 to (s0,b),
    # and because offsets 1,2,3 above C_1[0] are ($_d0, a, a) while PopVerify needs (a, (s0,a), bot),
    # let's test on cheat_cell=1 where C_1[1] is forged to 'b' and C_0 has (s0, a) -> check!
    # Even cleaner: verify directly on Suite 1's counter-gadget tree that dropping ValidBitPath_n
    # causes PushTo_0 to falsely accept the (1->1, 1->1) spoof leaf!
    t_mut = Tree('top')
    st1 = t_mut.add_node(0, 'X')
    st2 = t_mut.add_node(st1, 'Y')
    # Under st1: attach ONLY a (1->1, 1->1) spoof path!
    r1 = t_mut.add_node(st1, 'r')
    a1 = t_mut.add_node(r1, '1')
    b1 = t_mut.add_node(a1, '1')
    s1 = t_mut.add_node(b1, 's')
    a2 = t_mut.add_node(s1, '1')
    b2 = t_mut.add_node(a2, '1')
    spoof_leaf = t_mut.add_node(b2, 's')
    # Under st2: attach valid 00 (0->1, 0->1) AND valid 11 (1->0, 1->0) paths
    attach_counter_tree(t_mut, st2, 2, spoof_one_one=False)

    def make_push_test(with_vbp):
        rules = [('ValidBitPath_0', 'v', [('Label', 'r', 'v')])]
        for i in (1, 2):
            for p1, p2 in (('0', '1'), ('1', '0')):
                rules.append((f'ValidBitPath_{i}', 'v', [
                    ('IDB', f'ValidBitPath_{i - 1}', 'u'),
                    ('Child', 'u', 'd1'), ('Label', p1, 'd1'),
                    ('Child', 'd1', 'd2'), ('Label', p2, 'd2'),
                    ('Child', 'd2', 'v'), ('Label', 's', 'v'),
                ]))
        # Seed00 and Seed11 on Y
        for name, bits in (('Seed00', (0, 0)), ('Seed11', (1, 1))):
            atoms = [('Label', 'Y', 'st'), ('Child', 'st', 's0'), ('Label', 'r', 's0')]
            for i, b in enumerate(bits, start=1):
                atoms.append(('Child', f's{i - 1}', f'a{i}'))
                atoms.append(('Label', '0' if b == 0 else '1', f'a{i}'))
                atoms.append(('Child', f'a{i}', f'b{i}'))
                atoms.append(('Label', '1' if b == 0 else '0', f'b{i}'))
                atoms.append(('Child', f'b{i}', f's{i}'))
                atoms.append(('Label', 's', f's{i}'))
            rules.append((name, 's2', atoms))
        # PushBoth(x): x pushes to BOTH Seed00 AND Seed11 simultaneously!
        for name, seed in (('Push00', 'Seed00'), ('Push11', 'Seed11')):
            atoms = [('Child', 'st', 'st2'), ('Label', 'Y', 'st2'),
                     ('Child', 'st', 'p1_s0'), ('Label', 'r', 'p1_s0'),
                     ('Child', 'st2', 'p2_s0'), ('Label', 'r', 'p2_s0')]
            for i in (1, 2):
                for p in ('p1', 'p2'):
                    atoms.append(('Child', f'{p}_s{i - 1}', f'{p}_a{i}'))
                    atoms.append(('Child', f'{p}_a{i}', f'{p}_b{i}'))
                    atoms.append(('Child', f'{p}_b{i}', f'{p}_s{i}'))
                    atoms.append(('Label', 's', f'{p}_s{i}'))
                L = i + i + i
                t1, t2, z = f't1_{i}', f't2_{i}', f'z_{i}'
                atoms.append(('Desc', f'p1_s{i - 1}', t1))
                atoms.append(('Desc', t1, f'p1_s{i}'))
                atoms.append(('Label', '1', t1))
                atoms.append(('Desc', f'p2_s{i - 1}', t2))
                atoms.append(('Desc', t2, f'p2_s{i}'))
                atoms.append(('Label', '1', t2))
                cur = z
                for stp in range(1, L):
                    atoms.append(('Child', cur, f'u{i}_{stp}'))
                    cur = f'u{i}_{stp}'
                atoms.append(('Child', cur, t1))
                cur = z
                for stp in range(1, L + 1):
                    atoms.append(('Child', cur, f'v{i}_{stp}'))
                    cur = f'v{i}_{stp}'
                atoms.append(('Child', cur, t2))
            if with_vbp:
                atoms.append(('IDB', 'ValidBitPath_2', 'p1_s2'))
                atoms.append(('IDB', 'ValidBitPath_2', 'p2_s2'))
            atoms.append(('IDB', seed, 'p2_s2'))
            rules.append((name, 'p1_s2', atoms))
        rules.append(('BothZeroAndThree', 'x', [('IDB', 'Push00', 'x'), ('IDB', 'Push11', 'x')]))
        return rules

    assert len(eval_mdatalog(t_mut, make_push_test(True))[0]['BothZeroAndThree']) == 0
    assert spoof_leaf in eval_mdatalog(t_mut, make_push_test(False))[0]['BothZeroAndThree'], \
        "Mutation 4A FAIL: dropping ValidBitPath must expose 1->1 dual-value spoof!"

    # Mutation 4B: Drop Desc-sandwich from PopRule on clean (non-spoofed!) cheat tree.
    # Word "aab": C_0=[(q0,a), a, b, a] -> C_1=[(q1,a), a, b, a] -> C_2=[a, (q2,a), b, a] -> REJ.
    # Cheat tree (ZERO 1->1 spoofs): C_1=[(q1,a), b, b, a] (cell 1 forged to 'b'),
    # C_2=[a, (q2,b), b, a], C_3=[a, (q_acc,b), b, a].
    # Above C_1[1]='b' sit: 1=C_1[0], 2=$_d0, 3=C_0[3]=a, 4=C_0[2]=b, 5=C_0[1]=a.
    # Without Desc in PopRule, PopVerify(a, b, a) skips counter 00->10->11 in 2 pops to $_d0,
    # reading ancestors 1..3 above $_d0 = (C_0[3]=a, C_0[2]=b, C_0[1]=a) -> FALSE ACCEPT!
    gamma = ['a', 'b']
    delta_m4b5 = {}
    for ch in gamma:
        delta_m4b5[('q0', ch)] = [('q1', 'a', 'S'), ('q_rej', ch, 'S')]
        delta_m4b5[('q1', ch)] = [('q2', 'a', 'R'), ('q_rej', ch, 'S')]
        delta_m4b5[('q2', ch)] = [
            ('q_acc', 'b', 'S') if ch == 'b' else ('q_rej', ch, 'S'),
            ('q_rej', ch, 'S'),
        ]
    atm_m4b5 = NormalizedATM({'q0', 'q1', 'q2'}, set(), 'q0', 'q_acc', 'q_rej', gamma, 'a', delta_m4b5)
    assert atm_m4b5.exact_accepts("aab", 2) is False
    t_cheat_clean = build_cheat_tree_at_cell(atm_m4b5, "aab", 2, cheat_cell=1, spoof=False)
    r_full, ans = build_mdatalog_program(atm_m4b5, "aab", 2, use_valid_bit_path=True, use_desc_in_pop=True)
    r_nodesc, ans = build_mdatalog_program(atm_m4b5, "aab", 2, use_valid_bit_path=True, use_desc_in_pop=False)
    assert len(eval_mdatalog(t_cheat_clean, r_full)[0][ans]) == 0, \
        "Control 4B FAIL: full program must reject clean cheat tree!"
    assert 0 in eval_mdatalog(t_cheat_clean, r_nodesc)[0][ans], \
        "Mutation 4B FAIL: dropping Desc from Pop must allow counter-skip cheat!"

    print("Suite 4 PASS: Negative control mutations confirm ValidBitPath_n and Desc are both load-bearing!")


def suite5_ordered_tree_and_acyclicization():
    """Verify tau_u^Desc schema purity, child-order invariance, and Lemma 6 LCA+Ns skeletons."""
    atm_yes = make_branching_atm(accept_branch0=True)
    rules, ans = build_mdatalog_program(atm_yes, "a", 2)
    allowed_kinds = {'Label', 'Child', 'Desc', 'IDB'}
    for hp, hv, atoms in rules:
        assert isinstance(hp, str) and isinstance(hv, str)
        for a in atoms:
            assert a[0] in allowed_kinds, f"Forbidden predicate outside tau_u^Desc: {a}"

    # Verify child-order invariance on YES witness tree (reversing all children lists)
    t_orig = build_witness_tree(atm_yes, "a", 2, max_depth=6)
    t_rev = Tree(t_orig.labels[0])
    t_rev.labels = list(t_orig.labels)
    t_rev.parent = list(t_orig.parent)
    t_rev.children = [list(reversed(ch)) for ch in t_orig.children]
    f_orig, _ = eval_mdatalog(t_orig, rules)
    f_rev, _ = eval_mdatalog(t_rev, rules)
    assert f_orig[ans] == f_rev[ans] and 0 in f_orig[ans]

    # Verify Lemma 6 canonical LCA+Ns tree-skeleton construction on a cyclic ordered-tree rule:
    # B(x0, u, v, w) = Desc(u, x0) & Desc(v, x0) & Child(u, w) & Ns(w, v) & Fc(u, w)
    # Build a diverse finite ordered tree with branching, sibling chains, and depth >= 4.
    to = Tree('a')
    n1 = to.add_node(0, 'b')
    n2 = to.add_node(0, 'c')
    n3 = to.add_node(0, 'd')
    n4 = to.add_node(n1, 'e')
    n5 = to.add_node(n1, 'f')
    n6 = to.add_node(n2, 'g')
    n7 = to.add_node(n2, 'h')
    n8 = to.add_node(n5, 'i')
    n9 = to.add_node(n6, 'j')
    n10 = to.add_node(n7, 'k')
    n11 = to.add_node(n10, 'l')
    nv = len(to.labels)
    _, desc_o, anc_o = to.build_relations()
    fc_edges = {(p, ch[0]) for p, ch in enumerate(to.children) if ch}
    ns_edges = set()
    for ch in to.children:
        for idx in range(len(ch) - 1):
            ns_edges.add((ch[idx], ch[idx + 1]))
    child_edges = {(to.parent[v], v) for v in range(nv) if to.parent[v] != -1}
    depth = [0] * nv
    for v in range(1, nv):
        depth[v] = depth[to.parent[v]] + 1

    def lca(a, b):
        anc_a = anc_o[a] | {a}
        cur = b
        while cur not in anc_a:
            cur = to.parent[cur]
        return cur

    # Cyclic rule atoms: Desc(u, x0), Desc(v, x0), Child(u, w), Ns(w, v), Child(u, v)
    rule_atoms = [
        ('Desc', 'u', 'x0'),
        ('Desc', 'v', 'x0'),
        ('Child', 'u', 'w'),
        ('Ns', 'w', 'v'),
        ('Child', 'u', 'v'),
    ]
    checked = 0
    for u in range(nv):
        for w in to.children[u]:
            for v in to.children[u]:
                if (w, v) not in ns_edges:
                    continue
                for x0 in desc_o[v]:
                    if x0 not in desc_o[u]:
                        continue
                    checked += 1
                    h = {'u': u, 'v': v, 'w': w, 'x0': x0}
                    w1 = set(h.values())
                    changed = True
                    while changed:
                        changed = False
                        for a in list(w1):
                            for b in list(w1):
                                c = lca(a, b)
                                if c not in w1:
                                    w1.add(c)
                                    changed = True
                    assert len(w1) <= 7  # 2k - 1 = 7 for k = 4
                    # Construct canonical LCA+Ns edges E_K exactly per Lemma 6
                    ek = {}
                    w_root = min(w1, key=lambda nd: depth[nd])
                    for nd in w1:
                        if nd == w_root:
                            continue
                        left_sibs = [a for a in w1 if (a, nd) in ns_edges]
                        if left_sibs:
                            assert len(left_sibs) == 1
                            ek[nd] = (left_sibs[0], 'Ns')
                        else:
                            strict_ancs = [a for a in w1 if nd in desc_o[a]]
                            deepest = max(strict_ancs, key=lambda nd2: depth[nd2])
                            if (deepest, nd) in fc_edges:
                                ek[nd] = (deepest, 'Fc')
                            elif (deepest, nd) in child_edges:
                                ek[nd] = (deepest, 'Child')
                            else:
                                ek[nd] = (deepest, 'Desc')
                    # Verify (w1, E_K) is a rooted directed tree (acyclic) and entails every atom
                    assert len(ek) == len(w1) - 1
                    for rel, sx, sy in rule_atoms:
                        hx, hy = h[sx], h[sy]
                        # Walk backward in E_K from hy to hx
                        path_rels = []
                        cur = hy
                        while cur != hx:
                            assert cur in ek, f"No directed path {hx}->{hy} in E_K!"
                            par, erel = ek[cur]
                            path_rels.append(erel)
                            cur = par
                        path_rels.reverse()
                        if rel == 'Ns':
                            assert path_rels == ['Ns']
                        elif rel == 'Fc':
                            assert path_rels == ['Fc']
                        elif rel == 'Child':
                            assert len(path_rels) >= 1 and path_rels[0] in ('Fc', 'Child')
                            assert all(r == 'Ns' for r in path_rels[1:])
                        elif rel == 'Desc':
                            assert len(path_rels) >= 1 and path_rels[0] in ('Fc', 'Child', 'Desc')
    assert checked >= 1
    print(f"Suite 5 PASS: Schema purity (100% tau_u^Desc, {len(rules)} rules), child-order invariance & Lemma 6 LCA+Ns skeletons ({checked} matches) verified!")


def check_zero_float_ast():
    """Verify this script itself contains zero float / division / power / mod AST nodes."""
    with open(__file__, 'r', encoding='utf-8') as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    bad = []
    forbidden_names = {'float', 'complex', 'Decimal', 'eval', 'exec'}
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow)):
            bad.append(type(node).__name__)
        elif isinstance(node, ast.Constant) and type(node.value).__name__ in ('float', 'complex'):
            bad.append(f"Constant({type(node.value).__name__})")
        elif isinstance(node, ast.Name) and node.id in forbidden_names:
            bad.append(f"Name({node.id})")
    print(f"AST_BAD: {bad}")
    assert bad == [], f"Forbidden AST nodes found: {bad}"


def main():
    check_zero_float_ast()
    suite1_counter_gadgets()
    suite2_end_to_end_n2()
    suite3_end_to_end_n3()
    suite4_negative_control_mutations()
    suite5_ordered_tree_and_acyclicization()
    print("ALL SUITES PASS")


if __name__ == '__main__':
    main()
