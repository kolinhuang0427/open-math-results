"""Independent exact verifier for targets/vagvolgyi-1309.0633-3pcs.

Written from scratch directly from PROOF.md Section 2 (arXiv:1309.0633v1),
WITHOUT reading verify.py. Zero floating point.
"""

from collections import deque


def dot_u(s):
    return tuple(x for a in s for x in (a, '•', '•'))

def dot_w(s):
    return tuple(x for a in s for x in ('•', a, '•'))

def dot_z(s):
    return tuple(x for a in s for x in ('•', '•', a))


def build_3pcs(states, gamma, delta, q0, qacc, x):
    BLANK = '_'
    G0, G1, G2 = 'G0', 'G1', 'G2'
    guards = (G0, G1, G2)
    sigma_tape = tuple(gamma) + guards
    q_nonacc = [q for q in states if q != qacc]

    def step(s):
        s = list(s)
        qi = next(i for i, ch in enumerate(s) if ch in states)
        q = s[qi]
        if q != qacc:
            b0 = s[qi + 1]
            if b0 == G2:
                s[qi], s[qi + 1] = G2, q
            else:
                qp, bp0, d = delta[(q, b0)]
                if d == 'R':
                    s[qi], s[qi + 1] = bp0, qp
                else:
                    a1 = s[qi - 1]
                    s[qi - 1], s[qi], s[qi + 1] = qp, a1, bp0
        else:
            if qi > 0 and s[qi - 1] in sigma_tape:
                del s[qi - 1]
            elif qi + 1 < len(s) and s[qi + 1] in sigma_tape:
                del s[qi + 1]
        return tuple(s)

    C0 = (G0, G1, G2, q0) + tuple(x) + (BLANK, BLANK)
    C1 = step(C0) + (BLANK,)

    tiles = []
    # 1. Start tile
    u1 = ('•', '•', '^', '•', '•', '#', '•', '•')
    w1 = u1 + dot_u(C0) + ('#', '•')
    z1 = u1 + dot_u(C0) + ('#', '•', '•') + dot_u(C1) + ('#',)
    tiles.append(('START', u1, w1, z1))

    # 2. Copy tiles
    for s in sigma_tape:
        tiles.append((f'COPY_{s}', dot_u((s,)), dot_w((s,)), dot_z((s,))))

    # 3. HASH tiles
    tiles.append(('HASH_GROW', dot_u(('#',)), dot_w((BLANK, '#')), dot_z((BLANK, BLANK, '#'))))
    tiles.append(('HASH_HALF', dot_u(('#',)), dot_w((BLANK, '#')), dot_z((BLANK, '#'))))
    tiles.append(('HASH_STAY', dot_u(('#',)), dot_w(('#',)), dot_z(('#',))))

    # 4. Non-accepting 5-symbol window tiles
    for q in q_nonacc:
        for b1 in gamma:
            v = (G0, G1, q, G2, b1)
            tiles.append(('WIN', dot_u(v), dot_w(step(v)), dot_z(step(step(v)))))
        lefts = [(G1, G2)] + [(G2, g) for g in gamma] + [(g1, g2) for g1 in gamma for g2 in gamma]
        for a0, a1 in lefts:
            for b0 in gamma:
                for b1 in gamma:
                    v = (a0, a1, q, b0, b1)
                    tiles.append(('WIN', dot_u(v), dot_w(step(v)), dot_z(step(step(v)))))

    # 5. Accepting q_acc window tiles (PROOF.md L57-61)
    alphas = [('#',)] + [('#', s) for s in sigma_tape] + [(s1, s2) for s1 in sigma_tape for s2 in sigma_tape]
    betas = [('#',)] + [(s, '#') for s in sigma_tape] + [(s1, s2) for s1 in sigma_tape for s2 in sigma_tape]
    for al in alphas:
        for be in betas:
            v = al + (qacc,) + be
            tiles.append(('ACC', dot_u(v), dot_w(step(v)), dot_z(step(step(v)))))

    # 6. End tile
    uf = (qacc, '•', '•', '#', '•', '•', qacc, '•', '•', '#', '•', '•', '$')
    wf = ('•', qacc, '•', '•', '#', '•', '•', '$')
    zf = ('•', '•', '$')
    tiles.append(('END', uf, wf, zf))

    # Check structural Lemmas 1 & 2 on every single tile!
    assert all(len(u) > 0 and len(w) > 0 and len(z) > 0 for _, u, w, z in tiles)
    for ti in range(1, len(tiles)):
        _, u, w, z = tiles[ti]
        assert u[0] != '•'
        assert w[0] == '•' and w[1] != '•'
        assert z[0] == '•' and z[1] == '•'
        assert '^' not in u and '^' not in w and '^' not in z
    for ti in range(len(tiles) - 1):
        _, u, w, z = tiles[ti]
        assert u[-2:] == ('•', '•')
        assert w[-2] != '•' and w[-1] == '•'
        assert z[-1] not in ('•', '$')
        assert '$' not in u and '$' not in w and '$' not in z

    return tiles, step, C0, C1


def construct_3way_match(tiles, states, gamma, delta, q0, qacc, x):
    """Construct the deterministic 3-way match from Completeness proof (using HASH_HALF at T-2)."""
    BLANK = '_'
    G0, G1, G2 = 'G0', 'G1', 'G2'
    sigma_tape = tuple(gamma) + (G0, G1, G2)
    # Build lookup maps from unwrapped u-string -> tile index
    copy_map = {}
    hash_map = {}
    win_map = {}
    acc_map = {}
    for ti, (name, u, w, z) in enumerate(tiles):
        if name.startswith('COPY_'):
            copy_map[u[::3]] = ti
        elif name.startswith('HASH_'):
            hash_map[name] = ti
        elif name == 'WIN':
            win_map[u[::3]] = ti
        elif name == 'ACC':
            acc_map[u[::3]] = ti

    # Simulate TM to find exact first accepting time T
    def step(s):
        s = list(s)
        qi = next(i for i, ch in enumerate(s) if ch in states)
        q = s[qi]
        if q != qacc:
            b0 = s[qi + 1]
            if b0 == G2:
                s[qi], s[qi + 1] = G2, q
            else:
                qp, bp0, d = delta[(q, b0)]
                if d == 'R':
                    s[qi], s[qi + 1] = bp0, qp
                else:
                    a1 = s[qi - 1]
                    s[qi - 1], s[qi], s[qi + 1] = qp, a1, bp0
        else:
            if qi > 0 and s[qi - 1] in sigma_tape:
                del s[qi - 1]
            elif qi + 1 < len(s) and s[qi + 1] in sigma_tape:
                del s[qi + 1]
        return tuple(s)

    configs = [(G0, G1, G2, q0) + tuple(x) + (BLANK, BLANK)]
    T = None
    for k in range(50):
        ck = configs[-1]
        if qacc in ck:
            if T is None:
                T = k
            if ck == (qacc,):
                break
            configs.append(step(ck))
        else:
            nxt = step(ck)
            # Add blank for every k <= T-1 (including C_T = step(C_{T-1}) + BLANK)!
            nxt = nxt + (BLANK,)
            configs.append(nxt)
    assert T is not None and T >= 2 and configs[-1] == (qacc,)
    N = len(configs) - 1

    seq = [0]
    pending_hash = True  # after START, '#' is already emitted!
    for k in range(N):
        ck = configs[k]
        qi = next(i for i, ch in enumerate(ck) if ch in states)
        if qacc not in ck:
            assert pending_hash
            # copy left of qi-2
            for s in ck[:qi - 2]:
                seq.append(copy_map[(s,)])
            win = ck[qi - 2:qi + 3]
            seq.append(win_map[win])
            for s in ck[qi + 3:]:
                seq.append(copy_map[(s,)])
            if k <= T - 2:
                seq.append(hash_map['HASH_GROW'])
            elif k == T - 1:
                seq.append(hash_map['HASH_HALF'])
            else:
                seq.append(hash_map['HASH_STAY'])
            pending_hash = True
        else:
            # Accepting config: determine alpha, beta
            if qi >= 2:
                al = ck[qi - 2:qi]
                left_copy = ck[:qi - 2]
                need_lead_hash = False
            elif qi == 1:
                al = ('#', ck[0])
                left_copy = ()
                need_lead_hash = True
            else:
                al = ('#',)
                left_copy = ()
                need_lead_hash = True
            if need_lead_hash and pending_hash:
                # Pop the immediately preceding HASH_STAY!
                assert seq[-1] == hash_map['HASH_STAY']
                seq.pop()
            rem_r = len(ck) - 1 - qi
            if rem_r >= 2:
                be = ck[qi + 1:qi + 3]
                right_copy = ck[qi + 3:]
                emits_trail_hash = False
            elif rem_r == 1:
                be = (ck[qi + 1], '#')
                right_copy = ()
                emits_trail_hash = True
            else:
                be = ('#',)
                right_copy = ()
                emits_trail_hash = True
            for s in left_copy:
                seq.append(copy_map[(s,)])
            v = al + (qacc,) + be
            seq.append(acc_map[v])
            for s in right_copy:
                seq.append(copy_map[(s,)])
            if not emits_trail_hash:
                seq.append(hash_map['HASH_STAY'])
            pending_hash = True
    seq.append(len(tiles) - 1)  # END

    u_str = sum((tiles[i][1] for i in seq), ())
    w_str = sum((tiles[i][2] for i in seq), ())
    z_str = sum((tiles[i][3] for i in seq), ())
    assert u_str == w_str == z_str, (len(u_str), len(w_str), len(z_str))
    # Verify locked dot-phase (Lemma 3): ends with $, starts with ••^••#••, every 3rd symbol after index 2 is non-•
    assert u_str[:8] == ('•', '•', '^', '•', '•', '#', '•', '•')
    assert u_str[-1] == '$'
    body = u_str[2:-1]
    assert len(body) % 3 == 0
    for idx in range(0, len(body), 3):
        assert body[idx] != '•' and body[idx + 1] == '•' and body[idx + 2] == '•'
    return len(seq), len(u_str), T


def check_no_pair_match(tiles, idx1, idx2, max_depth=30):
    """Exact prefix-pruned BFS verifying 0 matches for PCP(pi1, pi2) up to max_depth."""
    def diff_state(w1, w2):
        m = min(len(w1), len(w2))
        if w1[:m] != w2[:m]:
            return None
        if len(w1) >= len(w2):
            return (1, w1[m:])
        return (2, w2[m:])

    t0 = tiles[0]
    init = diff_state(t0[idx1], t0[idx2])
    assert init is not None and init[1] != ()
    visited = {init}
    q = deque([(init, 1)])
    while q:
        st, d = q.popleft()
        if d >= max_depth:
            continue
        side, rem = st
        for ti in range(1, len(tiles)):
            a, b = tiles[ti][idx1], tiles[ti][idx2]
            w1, w2 = (rem + a, b) if side == 1 else (a, rem + b)
            ns = diff_state(w1, w2)
            if ns is None:
                continue
            assert ns[1] != (), f"Unexpected match at depth {d+1}!"
            if ns not in visited:
                visited.add(ns)
                q.append((ns, d + 1))
    return len(visited)


def main():
    # 5 halting TMs covering: T=2 x=eps, T=3 all-R (b_T=1!), left-guard bounce G2, T=3 moving L, T=5 odd
    halting = [
        ("T2_RR_eps", ('q0','q1','qacc'), ('_',), {('q0','_'):('q1','_','R'), ('q1','_'):('qacc','_','R')}, ()),
        ("T3_RRR_1", ('q0','q1','q2','qacc'), ('_','1'), {
            ('q0','1'):('q1','1','R'), ('q0','_'):('q1','_','R'),
            ('q1','_'):('q2','1','R'), ('q1','1'):('q2','1','R'),
            ('q2','_'):('qacc','_','R'), ('q2','1'):('qacc','1','R'),
        }, ('1',)),
        ("T4_bounce_G2", ('q0','q1','q2','qacc'), ('_','1'), {
            ('q0','_'):('q1','1','L'), ('q0','1'):('q1','1','L'),
            ('q1','1'):('q2','_','R'), ('q1','_'):('q2','_','R'),
            ('q2','_'):('qacc','1','R'), ('q2','1'):('qacc','1','R'),
        }, ()),
        ("T3_RRL_10", ('q0','q1','q2','qacc'), ('_','0','1'), {
            ('q0','1'):('q1','0','R'), ('q0','0'):('q1','0','R'), ('q0','_'):('q1','_','R'),
            ('q1','0'):('q2','1','R'), ('q1','1'):('q2','1','R'), ('q1','_'):('q2','_','R'),
            ('q2','_'):('qacc','1','L'), ('q2','0'):('qacc','0','L'), ('q2','1'):('qacc','1','L'),
        }, ('1','0')),
        ("T5_bounce_odd", ('q0','q1','q2','q3','qacc'), ('_','1'), {
            ('q0','1'):('q1','_','L'), ('q0','_'):('q1','_','L'),
            ('q1','_'):('q2','1','R'), ('q1','1'):('q2','1','R'),
            ('q2','_'):('q3','1','L'), ('q2','1'):('q3','1','L'),
            ('q3','1'):('qacc','_','R'), ('q3','_'):('qacc','_','R'),
        }, ('1',)),
    ]
    for name, st, gam, delt, x in halting:
        tiles, *_ = build_3pcs(st, gam, delt, 'q0', 'qacc', x)
        seq_len, str_len, T = construct_3way_match(tiles, st, gam, delt, 'q0', 'qacc', x)
        print(f"HALT {name}: tiles={len(tiles)}, T={T}, |I|={seq_len}, |u_I|={str_len} OK")

    # 2 looping TMs: verify 0 matches across ALL 3 pairs (u,w), (u,z), (w,z)
    looping = [
        ("LOOP_R", ('q0','qacc'), ('_',), {('q0','_'):('q0','_','R')}, (), 25),
        ("LOOP_BOUNCE", ('q0','q1','qacc'), ('_','1'), {
            ('q0','_'):('q1','1','L'), ('q0','1'):('q1','_','L'),
            ('q1','_'):('q0','_','R'), ('q1','1'):('q0','1','R'),
        }, (), 20),
    ]
    for name, st, gam, delt, x, depth in looping:
        tiles, *_ = build_3pcs(st, gam, delt, 'q0', 'qacc', x)
        counts = {}
        for pname, i1, i2 in [('uw', 1, 2), ('uz', 1, 3), ('wz', 2, 3)]:
            counts[pname] = check_no_pair_match(tiles, i1, i2, max_depth=depth)
        print(f"LOOP {name}: depth={depth}, visited={counts}, 0 matches OK")

    print("PASS")


if __name__ == "__main__":
    main()
