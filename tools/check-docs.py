#!/usr/bin/env python3
"""对比文档里的关键数字与实际数据/产物，防止文档漂移。退出码非 0 表示有不一致。"""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

boards = json.load(open('data/boards.json', encoding='utf-8'))['boards']
modules = json.load(open('data/modules.json', encoding='utf-8'))['modules']
dev = [b for b in boards if b['type'] != 'module']
bare = [b for b in boards if b['type'] == 'module']
two = sum(1 for b in boards if len(b.get('sources') or []) >= 2)
noprice = sum(1 for b in boards if not b.get('price'))
images = len(os.listdir('assets/img/boards'))
css = sum(1 for line in open('assets/board-thumbs.css', encoding='utf-8') if line.strip().endswith('}'))
home = os.path.getsize('index.html')
gzip_kb = round(len(subprocess.run(['gzip', '-c', 'index.html'], capture_output=True).stdout) / 1024, 1)
out = subprocess.run([sys.executable, 'tools/build.py', '--check'], capture_output=True, text=True).stdout
m = re.search(r'(\d+) files are byte-identical', out)
build_files = int(m.group(1)) if m else -1

REAL = {
    'boards': len(boards), 'dev': len(dev), 'bare': len(bare), 'modules': len(modules),
    'images': images, 'css': css, 'build': build_files,
    'home_kb': round(home / 1024), 'gzip_kb': gzip_kb,
    'two': two, 'noprice': noprice,
}

CHECKS = [
    ('README.md',               r'(\d+)\s*款开发板',            'dev'),
    ('README.md',               r'(\d+)\s*款裸模组',            'bare'),
    ('README.md',               r'(\d+)\s*件扩展模组',          'modules'),
    ('README.md',               r'共\s*(\d+)\s*条板卡记录',      'boards'),
    ('README.md',               r'首页 ≈(\d+)\s*KB',            'home_kb'),
    ('README.md',               r'gzip ≈([0-9.]+)\s*KB',        'gzip_kb'),
    ('docs/HANDOFF.md',         r'条板卡 = \*\*?(\d+)',          None),
    ('docs/HANDOFF.md',         r'\*\*(\d+) 条\*\* = (\d+) 款开发板', 'pair'),
    ('docs/HANDOFF.md',         r'扩展模组：\*\*(\d+) 件',        'modules'),
    ('docs/HANDOFF.md',         r'卡片图 CSS，(\d+) 条规则',      'css'),
    ('docs/HANDOFF.md',         r'首页：\*\*(\d+) KB',           'home_kb'),
    ('docs/HANDOFF.md',         r'构建产物：\*\*(\d+) 个',        'build'),
    ('docs/COVERAGE.md',        r'(\d+) 条板卡 = (\d+) 款开发板', 'pair2'),
    ('docs/COVERAGE.md',        r'(\d+) 件扩展模组',             'modules'),
    ('docs/SOURCES.md',         r'合计：(\d+) 款开发板',          'dev'),
    ('docs/SOURCES.md',         r'\+ (\d+) 件扩展模组。',         'modules'),
    ('docs/验收记录.md',         r'\| 规模 \| (\d+) 款开发板',     'dev'),
    ('docs/验收记录.md',         r'(\d+) 件扩展模组；',           'modules'),
    ('docs/验收记录.md',         r'\| (\d+) 个产物 \|',           'build'),
    ('docs/验收记录.md',         r'首页体积 \| (\d+) KB',         'home_kb'),
    ('docs/验收记录.md',         r'(\d+)/\d+ 有 ≥2 条',          'two'),
]

# per-brand rows in COVERAGE-GAPS must match data
import collections
dev_by = collections.Counter(b['brand_id'] for b in boards if b['type'] != 'module')
mod_by = collections.Counter(m['brand_id'] for m in modules)
LABEL = {'espressif': 'Espressif', 'm5stack': 'M5Stack', 'seeed': 'Seeed', 'lilygo': 'LilyGO',
         'dfrobot': 'DFRobot', 'adafruit': 'Adafruit', 'waveshare': 'Waveshare',
         'sparkfun': 'SparkFun', 'weact': 'WeAct', 'heltec': 'Heltec',
         'unexpected-maker': 'Unexpected Maker', 'elecrow': 'Elecrow', 'folotoy': 'FoloToy'}
brand_bad = []
gap_text = open('docs/COVERAGE-GAPS.md', encoding='utf-8').read()
for bid, label in LABEL.items():
    m = re.search(r'^\| ' + re.escape(label) + r' \| (\d+) \| (\d+) \|', gap_text, re.M)
    if not m:
        brand_bad.append((label, 'row missing', None)); continue
    if int(m.group(1)) != dev_by.get(bid, 0):
        brand_bad.append((label, f'boards {m.group(1)}', dev_by.get(bid, 0)))
    if int(m.group(2)) != mod_by.get(bid, 0):
        brand_bad.append((label, f'modules {m.group(2)}', mod_by.get(bid, 0)))

bad = []
for label, what, real in brand_bad:
    bad.append(('docs/COVERAGE-GAPS.md', f'{label}: {what}', what, real))

for path, pat, key in CHECKS:
    if not os.path.exists(path):
        continue
    text = open(path, encoding='utf-8').read()
    for m in re.finditer(pat, text):
        got = float(m.group(1)) if key == 'gzip_kb' else int(float(m.group(1)))
        if key == 'pair':
            want = [n for n in (REAL['boards'], REAL['dev']) ]
            if (got, int(m.group(2))) != tuple(want):
                bad.append((path, m.group(0)[:40], (got, int(m.group(2))), tuple(want)))
        elif key == 'pair2':
            want = (REAL['boards'], REAL['dev'])
            if (got, int(m.group(2))) != want:
                bad.append((path, m.group(0)[:40], (got, int(m.group(2))), want))
        elif key:
            want = REAL[key]
            ok = (abs(got - want) <= 0.6) if key == 'gzip_kb' else (got == want)
            if not ok:
                bad.append((path, m.group(0)[:40], got, want))

print("real:", REAL)
if bad:
    print(f"\n{len(bad)} mismatch(es):")
    for path, frag, got, want in bad:
        print(f"  {path}: '{frag}' doc={got} real={want}")
    sys.exit(1)
print("\ndocs OK: all key numbers match the data")
