#!/usr/bin/env python3
"""Specs photo rollout, part 2 (Dec 31, 2026).

Draws one specs photo per sign from the sign's own main art, puts the batch on GitHub
(repo CGAP-SIGNS-V2G, branch sp2, folder bNNN) and writes bNNN/skus.json.
The Amazon feed is built and uploaded from the browser (see specsend.js).

usage: make.py b027 [b028 ...]      (batch lists are in batches/bNNN.tsv: sku, repo, path)
Each batch is skipped when done/bNNN exists, so the script can be re-run safely.
"""
import sys, os, io, json, subprocess, time, glob
from multiprocessing import Pool

sys.path.insert(0, '/home/claude/gen27')
HERE = '/home/claude/sp2'
ART = '/home/claude/art'
V2G = '/home/claude/cgap-signs-v2g'
HOST = '/home/claude/sphost2'
BRANCH = 'sp2'
RAW = 'https://raw.githubusercontent.com/joepannell95/CGAP-SIGNS-V2G/' + BRANCH + '/'

_tree = {}
def tree(repo):
    if repo not in _tree:
        d = {}
        for line in open(f'{ART}/{repo}.tree'):
            oid, path = line.rstrip('\n').split('\t', 1)
            d[path] = oid
        _tree[repo] = d
    return _tree[repo]

def sh(cmd, cwd=None, inp=None, check=True):
    r = subprocess.run(cmd, cwd=cwd, input=inp, capture_output=True, text=True)
    if check and r.returncode != 0:
        raise RuntimeError(f'{cmd[:6]} failed: {r.stderr[-400:]}')
    return r.stdout

def keep_packs(repo):
    """Packs that hold the commit and trees. Everything fetched later is art and can go."""
    f = f'{ART}/{repo}.keep'
    if not os.path.exists(f):
        names = sorted(os.path.basename(p) for p in glob.glob(f'{ART}/{repo}/.git/objects/pack/pack-*.pack'))
        open(f, 'w').write('\n'.join(names))
    return set(open(f).read().split())

def drop_art(repo):
    keep = keep_packs(repo)
    for p in glob.glob(f'{ART}/{repo}/.git/objects/pack/pack-*'):
        base = os.path.basename(p).rsplit('.', 1)[0] + '.pack'
        if base not in keep:
            os.remove(p)

def work(args):
    b, items = args
    import render
    from PIL import Image
    procs = {}
    ok, bad = [], []
    out = f'{HOST}/{b}/'
    for sku, repo, key in items:
        try:
            if repo == 'V2G':
                data = open(f'{V2G}/{key}', 'rb').read()
            else:
                p = procs.get(repo)
                if p is None:
                    p = procs[repo] = subprocess.Popen(['git', 'cat-file', '--batch'], cwd=f'{ART}/{repo}', stdin=subprocess.PIPE, stdout=subprocess.PIPE, env=dict(os.environ, GIT_NO_LAZY_FETCH='1'))
                p.stdin.write((key + '\n').encode()); p.stdin.flush()
                head = p.stdout.readline().split()
                if len(head) < 3 or head[1] != b'blob':
                    bad.append((sku, 'missing')); continue
                n = int(head[2]); data = p.stdout.read(n); p.stdout.read(1)
            im = Image.open(io.BytesIO(data))
            w, h = im.size
            if abs(w / h - 1.5) > 0.01 or w < 900:
                bad.append((sku, f'size {w}x{h}')); continue
            sp = render.spec(im.convert('RGB'))
            q = sp.quantize(colors=16, method=Image.FASTOCTREE, dither=Image.NONE)
            pal = q.getpalette()[:48]
            best = max(range(16), key=lambda i: sum(pal[i * 3:i * 3 + 3]))
            if min(pal[best * 3:best * 3 + 3]) >= 248:
                pal[best * 3:best * 3 + 3] = [255, 255, 255]; q.putpalette(pal)
            q.save(out + sku.lower() + '.png', 'PNG', compress_level=6, bits=4)
            ok.append(sku)
        except Exception as e:
            bad.append((sku, repr(e)[:80]))
    for p in procs.values():
        p.stdin.close(); p.wait()
    return ok, bad

def make(b, pool):
    t0 = time.time()
    rows = [l.rstrip('\n').split('\t') for l in open(f'{HERE}/batches/{b}.tsv')]
    repos = sorted(set(r for _, r, _ in rows if r != 'V2G'))
    items = []
    for repo in repos:
        tr = tree(repo); keep_packs(repo)
        oids = [tr[p] for s, r, p in rows if r == repo]
        sh(['git', '-c', 'fetch.negotiationAlgorithm=noop', 'fetch', 'origin', '--no-tags', '--no-write-fetch-head',
            '--recurse-submodules=no', '--filter=blob:none', '--stdin'], cwd=f'{ART}/{repo}', inp='\n'.join(oids) + '\n')
    for s, r, p in rows:
        items.append((s, r, p if r == 'V2G' else tree(r)[p]))
    t1 = time.time()
    os.makedirs(f'{HOST}/{b}', exist_ok=True)
    half = (len(items) + 1) // 2
    res = pool.map(work, [(b, items[:half]), (b, items[half:])])
    ok = res[0][0] + res[1][0]; bad = res[0][1] + res[1][1]
    json.dump(ok, open(f'{HOST}/{b}/skus.json', 'w'), separators=(',', ':'))
    t2 = time.time()
    for repo in repos:
        drop_art(repo)
    sh(['git', 'add', '--sparse', b], cwd=HOST)
    sh(['git', 'commit', '-q', '-m', f'specs photos {b} ({len(ok)} signs)'], cwd=HOST)
    sha = sh(['git', 'rev-parse', 'HEAD'], cwd=HOST).strip()
    for attempt in range(3):
        r = subprocess.run(['git', 'push', '-q', 'origin', f'HEAD:refs/heads/{BRANCH}'], cwd=HOST, capture_output=True, text=True)
        if r.returncode == 0:
            break
        time.sleep(8)
    else:
        raise RuntimeError('push failed: ' + r.stderr[-300:])
    t3 = time.time()
    # proof that GitHub serves it
    last = ok[-1].lower() + '.png'
    code = ''
    for attempt in range(6):
        code = sh(['curl', '-s', '-o', '/dev/null', '-w', '%{http_code}', RAW + f'{b}/{last}'], check=False)
        if code == '200':
            break
        time.sleep(5)
    if code != '200':
        raise RuntimeError(f'raw check {code} for {b}/{last}')
    size = sum(os.path.getsize(f) for f in glob.glob(f'{HOST}/{b}/*.png'))
    # free the working copy, the files stay in git
    files = sh(['git', 'ls-files', b], cwd=HOST)
    sh(['git', 'update-index', '--skip-worktree', '--stdin'], cwd=HOST, inp=files)
    for f in glob.glob(f'{HOST}/{b}/*.png'):
        os.remove(f)
    os.makedirs(f'{HERE}/done', exist_ok=True)
    json.dump({'batch': b, 'signs': len(ok), 'skipped': bad, 'sha': sha, 'first': ok[0], 'last': ok[-1], 'bytes': size,
               'made_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}, open(f'{HERE}/done/{b}', 'w'))
    print(f'{b} signs={len(ok)} skipped={len(bad)} {ok[0][5:12]}..{ok[-1][5:12]} mb={size/1e6:.0f} sha={sha[:9]} fetch={t1-t0:.0f}s draw={t2-t1:.0f}s push={t3-t2:.0f}s', flush=True)
    if bad:
        print('  skipped:', bad[:5], flush=True)

if __name__ == '__main__':
    budget = 99999
    args = sys.argv[1:]
    if args and args[0].startswith('--budget='):
        budget = int(args.pop(0).split('=')[1])
    start = time.time()
    with Pool(2) as pool:
        for b in args:
            if os.path.exists(f'{HERE}/done/{b}'):
                print(b, 'already done'); continue
            if time.time() - start > budget:
                print(b, 'not started, out of time'); continue
            make(b, pool)
