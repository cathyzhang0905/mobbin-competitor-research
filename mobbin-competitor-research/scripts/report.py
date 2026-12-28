"""report.py add <输出文件夹> <截图文件夹> | fetch <输出文件夹> | build <输出文件夹>
截图导入和打码使用 ffmpeg 或 Pillow。拼图需要 ffmpeg。"""
import urllib.error
import sys, os, json, hashlib, re, base64, subprocess, urllib.request, shutil
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlparse

sys.dont_write_bytecode = True
if len(sys.argv)<3 or sys.argv[1] not in ('add','build','fetch') or (sys.argv[1]=='add' and len(sys.argv)<4):
    sys.exit('用法：report.py add 输出目录 截图目录 | fetch 输出目录 | build 输出目录 [--deep]')
cmd, out = sys.argv[1], os.path.abspath(sys.argv[2])
IMG, SH = os.path.join(out, 'img'), os.path.join(out, 'sheets')
FF = shutil.which('ffmpeg')
load = lambda n: json.load(open(os.path.join(out, n), encoding='utf-8'))

def mobbin(u):
    p = urlparse(u); return not (p.username or p.password or re.search(r'\s',u)) and p.scheme == 'https' and (p.hostname == 'mobbin.com' or (p.hostname or '').endswith('.mobbin.com'))

def natural(n): return [(0, int(x), '') if x.isdigit() else (1, 0, x.lower()) for x in re.split(r'(\d+)', n) if x]

EXT = ('.png', '.jpg', '.jpeg', '.webp', '.heic', '.heif')

def path(m):
    for x in ('.jpg', '.webp'):
        f = os.path.join(IMG, m + x)
        if os.path.exists(f): return f

def add():
    '''把自己的截图登记进 picks.json：一个子文件夹 = 一家，散放的图归到「待分」。不改动原文件夹。'''
    src = os.path.abspath(sys.argv[3])
    if os.path.splitdrive(out)[0] == os.path.splitdrive(src)[0] and os.path.commonpath([out,src]) == src: sys.exit('输出目录请放在截图目录外，以免重复导入')
    if not os.path.isdir(src): sys.exit('截图文件夹不存在：' + src)
    pj = os.path.join(out, 'picks.json'); os.makedirs(out, exist_ok=True)
    picks = load('picks.json') if os.path.exists(pj) else []
    had = {s.get('file') for p in picks for s in p['screens']}
    def pics(d): return [os.path.join(d, n) for n in sorted(os.listdir(d), key=natural) if n.lower().endswith(EXT) and not n.startswith('.')]
    groups = [(n, pics(os.path.join(src, n))) for n in sorted(os.listdir(src), key=natural) if os.path.isdir(os.path.join(src, n)) and not n.startswith('.')]
    groups.append(('待分', pics(src)))
    k = max([int(p['id'][4:]) for p in picks if re.fullmatch(r'own-\d+', p['id'])] or [0]); new = 0
    for app, fs in groups:
        fs = [f for f in fs if f not in had]
        if not fs: continue
        k += 1; new += len(fs)
        picks.append({'id': f'own-{k}', 'app': app, 'name': '自己的截图', 'screens': [{'file': f} for f in fs]})
        print(f'own-{k}　{app}：{len(fs)} 张')
    if not new: sys.exit('没有新的截图（支持 png、jpg、webp、heic；每家一个子文件夹）')
    with open(pj, 'w', encoding='utf-8') as w: json.dump(picks, w, ensure_ascii=False, indent=1)

def pillow_jpeg(src, dst, masks=()):
    """无 ffmpeg 时逐图导入。只重绘像素，遮挡后再输出，不保留原图元数据。"""
    try:
        from PIL import Image, ImageOps, ImageDraw
    except ImportError:
        sys.exit('导入截图或打码需要 ffmpeg 或 Pillow，请启用其中一个。')
    import math
    try:
        with Image.open(src, formats=['PNG', 'JPEG', 'WEBP']) as image:
            rgba = ImageOps.exif_transpose(image).convert('RGBA')
            canvas = Image.new('RGB', rgba.size, 'white')
            canvas.paste(rgba, mask=rgba.getchannel('A'))
        w, h = canvas.size
        draw = ImageDraw.Draw(canvas)
        for x, y, width, height in masks:
            draw.rectangle((math.floor(x*w/100), math.floor(y*h/100),
                            math.ceil((x+width)*w/100)-1, math.ceil((y+height)*h/100)-1),
                           fill='gray')
        canvas.save(dst, 'JPEG', quality=94)
    except (OSError, Image.DecompressionBombError) as error:
        raise ValueError('无法处理图片，请改用标准 PNG 或 JPEG：' + src) from error

def own(src, dst):
    '''转成 jpg，去掉拍摄地点等附加信息，原图不动。'''
    if not os.path.exists(src): raise ValueError('原图不在了：' + src)
    use = src
    if src.lower().endswith(('.heic', '.heif')) and shutil.which('sips'):
        use = os.path.join(SH, os.path.basename(dst))   # 放 sheets/，拼图前会清掉
        subprocess.run(['sips', '-s', 'format', 'jpeg', src, '--out', use], check=True, capture_output=True)
    if not FF: return pillow_jpeg(use, dst)
    p = subprocess.run([FF, '-v', 'error', '-y', '-i', use, '-map_metadata', '-1', '-frames:v', '1', '-q:v', '2', dst], capture_output=True, text=True)
    if p.returncode: raise ValueError('打不开这张图：' + src)

def size(f):
    p = subprocess.run([FF, '-hide_banner', '-i', f], capture_output=True, text=True)
    m = re.search(r'Video:.*?\s(\d{2,5})x(\d{2,5})', p.stderr)
    if not m: sys.exit('读不出图片尺寸：' + f)
    return int(m[1]), int(m[2])

# 缓存按来源和图片内容核对。旧目录没有记录时，首次核图后再登记。
CACHE = os.path.join(IMG, '.sources.json')

def fingerprints(picks):
    result = {}
    for p in picks:
        for i, screen in enumerate(p['screens'], 1):
            key = f"{p['id']}-{i:02d}"
            if not re.fullmatch(r'[a-z0-9-]+', key): sys.exit('图号格式有误')
            origin = [p.get('url'), screen.get('id'), screen.get('file') or screen.get('image_url')]
            f = path(key)
            if f:
                with open(f, 'rb') as stream:
                    result[key] = hashlib.sha256(json.dumps(origin).encode() + stream.read()).hexdigest()
    return result

def check_cache(picks, fetching=False):
    if not os.path.isfile(CACHE):
        if fingerprints(picks):
            print('旧目录未登记图片来源，首次使用请人工核对清单和原图。')
        return
    with open(CACHE, encoding='utf-8') as f: saved = json.load(f)
    current = fingerprints(picks)
    for key, value in current.items():
        if key in saved and saved[key] != value:
            sys.exit(f'{key} 的来源或图片变了，请换新编号或新目录，重新取图核对。')
        if not fetching and key not in saved:
            sys.exit(f'{key} 尚未核对缓存，请先运行 fetch 并检查图片。')

def save_cache(picks):
    current = fingerprints(picks)
    if os.path.isfile(CACHE):
        with open(CACHE, encoding='utf-8') as f: current = {**json.load(f), **current}
    with open(CACHE + '.tmp', 'w', encoding='utf-8') as f: json.dump(current, f)
    os.replace(CACHE + '.tmp', CACHE)

def fetch():
    os.makedirs(IMG, exist_ok=True); os.makedirs(SH, exist_ok=True)
    picks, jobs, bad, own_n = load('picks.json'), [], [], 0
    check_cache(picks, fetching=True)
    ids = [p['id'] for p in picks]
    if len(set(ids)) != len(ids): sys.exit('picks.json 里 id 重复')
    for p in picks:
        if not re.fullmatch(r'[a-z0-9-]+', p['id']): sys.exit(f"id 只能用小写字母、数字、短横线：{p['id']}")
        for i, s in enumerate(p['screens'], 1):
            if s.get('file'):
                own_n += 1
                try: own(s['file'], os.path.join(IMG, f"{p['id']}-{i:02d}.jpg"))
                except ValueError as x: bad.append(str(x))
                continue
            if not mobbin(s['image_url']): sys.exit('只下载 mobbin.com 的图：' + s['image_url'])
            jobs.append((s['image_url'], os.path.join(IMG, f"{p['id']}-{i:02d}.webp")))
    def get(j):
        u, f = j
        if os.path.exists(f) and os.path.getsize(f) > 1000: return
        for k in range(3):
            try:
                r = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=60)
                b = r.read()
                if not r.headers.get('Content-Type', '').startswith('image/'): raise ValueError('返回的不是图片')
                open(f, 'wb').write(b); return
            except urllib.error.HTTPError as e:
                err=e
                if e.code in (401,402,403,404,429): break
            except Exception as e: err = e
        bad.append(f'{os.path.basename(f)}：{err}')
    with ThreadPoolExecutor(4) as ex: list(ex.map(get, jobs))
    if bad: sys.exit('没下载到：\n' + '\n'.join(bad))
    if os.path.isfile(CACHE): check_cache(picks, fetching=True)
    save_cache(picks)
    if not FF: print('没有 ffmpeg，直接逐张看 img/'); return
    n = 0
    for x in os.listdir(SH):
        if re.fullmatch(r'[a-z0-9-]+-\d{2,}(到\d+|横图|长图第\d+到\d+段)\.jpg',x):
            os.remove(os.path.join(SH,x))
    def sheet(name, ins, fl):
        subprocess.run([FF, '-v', 'error', '-y', *[x for f in ins for x in ('-i', f)], '-filter_complex', fl, '-frames:v', '1', os.path.join(SH, name + '.jpg')], check=True)
    def join(k): return ''.join(f'[v{i}]' for i in range(k)) + (f'hstack=inputs={k}' if k > 1 else 'null')
    def flush(p, g):
        if not g: return 0
        fl = ''.join(f'[{i}]scale=460:1000:force_original_aspect_ratio=decrease,pad=480:1010:(ow-iw)/2:0:gray,setsar=1,format=yuv420p[v{i}];' for i in range(len(g)))
        sheet(f"{p['id']}-{g[0][0]:02d}到{g[-1][0]:02d}", [f for _, f in g], fl + join(len(g))); return 1
    for p in picks:
        g = []
        for i in range(1, len(p['screens']) + 1):
            f = path(f"{p['id']}-{i:02d}"); w, t = size(f)
            if 1.2 <= t / w <= 2.6:
                g.append((i, f))
                if len(g) == 4: n += flush(p, g); g = []
                continue
            n += flush(p, g); g = []
            if t / w < 1.2:
                sheet(f"{p['id']}-{i:02d}横图", [f], "scale='min(1600,iw)':-2"); n += 1; continue
            step = w * 2; cuts = -(-t // step)   # 长截图从上往下切段，左右排开，字才看得清
            for k in range(0, cuts, 4):
                c = range(k, min(k + 4, cuts))
                fl = f'[0]split={len(c)}' + ''.join(f'[s{j}]' for j in range(len(c))) + ';'
                fl += ''.join(f'[s{j}]crop={w}:{min(step, t - q * step)}:0:{q * step},scale=460:-2,pad=480:930:10:0:gray,setsar=1,format=yuv420p[v{j}];' for j, q in enumerate(c))
                sheet(f"{p['id']}-{i:02d}长图第{k + 1}到{c[-1] + 1}段", [f], fl + join(len(c))); n += 1
        n += flush(p, g)
    print(f'{len(jobs) + own_n} 张原图，{n} 张看图用大图，都在 {out}')

def build():
    os.makedirs(SH, exist_ok=True)
    r, e = load('report.json'), []
    if 'version' in r and (type(r['version']) is not int or r['version'] not in (1,2,3,4,5)):
        sys.exit('报告版本应为数字，新报告请用 5')
    if r.get('version') != 5:
        if '--deep' in sys.argv and '--legacy' not in sys.argv:
            sys.exit('旧版底稿未执行第五版核验。请升级底稿，复现旧报告时明确加 --legacy。')
        print('兼容旧报告，未执行第五版交互与推理检查。', file=sys.stderr)
    for k in ('title', 'date', 'scope', 'findings', 'table', 'apps', 'advice', 'missing'):
        if k not in r: e.append('缺 ' + k)
    if e: sys.exit('\n'.join(e))
    if not os.path.isfile(os.path.join(out, 'picks.json')):
        sys.exit('缺 picks.json，不能核实每张图属于哪条流程。请先恢复原始清单。')
    pk = load('picks.json')
    check_cache(pk)
    if len({p['id'] for p in pk}) != len(pk): sys.exit('picks.json 里 id 重复')
    sources = {f"{p['id']}-{i:02d}": (p, i, screen) for p in pk for i, screen in enumerate(p['screens'], 1)}
    mine = {m for m, (_, _, screen) in sources.items() if screen.get('file')}
    label, seen, prod, owner = {}, set(), {}, {}
    base = lambda a: re.split(r'[（(]', a)[0].strip()
    def canonical(url):
        return url.split('?')[0].split('#')[0].rstrip('/')
    names = [a['app'] for a in r['apps']]
    if len(set(names)) != len(names): e.append('apps 里有重名，图注会分不清')
    if len(r['findings']) > 6 or len(r['advice']) > 3: e.append('结论最多 6 条，建议最多 3 条')
    for a in r['apps']:
        if a.get('source_url'):
            u=urlparse(a['source_url'])
            if u.scheme!='https' or not u.hostname or u.username or u.password or re.search(r'\s',a['source_url']) or not a.get('from') or a.get('url'):
                e.append('本地导入的公开示例需要 from 和有效的 https 来源链接，不混用 Mobbin 链接')
            if any(not str(shot.get('example','')).strip() for shot in a['shots']):
                e.append('公开示例截图需要 example 分组，独立案例不能连翻')
        if not a['shots']:
            e.append(f"{a['app']}：没有截图")
            continue
        group = [sources[s['img']] for s in a['shots'] if s['img'] in sources]
        if len({p['id'] for p, _, _ in group}) > 1:
            e.append(f"{a['app']}：混用了不同流程，请拆开")
        if [i for _, i, _ in group] != sorted(i for _, i, _ in group):
            e.append(f"{a['app']}：请按原始清单顺序列图")
        if group:
            p = group[0][0]
            if base(p['app']).casefold() != base(a['app']).casefold():
                e.append(f"{a['app']}：与清单里的产品 {p['app']} 不符")
            if not group[0][2].get('file') and canonical(p.get('url','')) != canonical(a.get('url','')):
                e.append(f"{a['app']}：流程链接与清单不符")
        o = [s['img'] in mine for s in a['shots']]
        if any(o) and not all(o): e.append(f"{a['app']}：自己的截图和 Mobbin 的图要分成两项写")
        elif any(o) and (a.get('url') or not a.get('from')): e.append(f"{a['app']}：自己的截图不写 url，要写 from（平台、截图日期；不知道就写不知道）")
        elif not any(o) and not mobbin(a.get('url', '')): e.append(f"{a['app']}：没有 Mobbin 链接")
        if base(a['app']) == '待分': e.append('还有没分到哪家的截图')
        for i, s in enumerate(a['shots'], 1):
            m = s['img']
            if m in seen: e.append(f'图重复用了：{m}')
            if m not in sources: e.append(f'{m} 没登记在 picks.json 里')
            elif re.fullmatch(r'[a-z0-9-]+', m):
                expected = os.path.join(IMG, m + ('.jpg' if m in mine else '.webp'))
                if path(m) != expected: e.append(f'{m}：文件与清单来源不一致，请核对原图')
                i = sources[m][1]
            owner[m] = a['app']
            seen.add(m); label[m] = a["app"] + (" Fig. " if r.get("lang") == "en" else " 图 ") + str(i); prod[m] = base(a['app']).casefold()
            if not re.fullmatch(r'[a-z0-9-]+', m) or not path(m): e.append(f'图不存在：{m}')
            for z in s.get('mask', []):
                if len(z) != 4 or not all(isinstance(v, (int, float)) and 0 <= v <= 100 for v in z) or not z[2] or not z[3] or z[0]+z[2]>100 or z[1]+z[3]>100: e.append(f'{m}：mask 写成 [左, 上, 宽, 高]，都是 0–100 的百分比')
            if not s.get('o') or not (s.get('change') or s.get('z')): e.append(f'{m}：缺原文或状态说明')
    def check_refs(refs, context, row=None, compare=False):
        if not isinstance(refs, list) or not refs or not all(isinstance(m,str) for m in refs):
            e.append(f'{context}：需要填写依据图编号列表')
            return set()
        if len(set(refs)) != len(refs): e.append(f'{context}：重复引用了同一张图')
        for m in refs:
            if m not in seen: e.append(f'{context}：引用的图不在报告里：{m}')
            elif row and owner[m] != row: e.append(f'{context}：不能引用其他流程的图 {m}')
        if not row and not compare:
            for app in {prod[m] for m in refs if m in prod}:
                if len({owner[m] for m in refs if prod.get(m)==app}) > 1:
                    e.append(f'{context}：同一产品引用了多组流程。请拆开，确需并列比较时写明差异并标 compare 为 true')
        return {prod[m] for m in refs if m in prod}
    for k in ('findings', 'advice'):
        for x in r[k]:
            title = x['t']
            n = len(check_refs(x.get('refs'), title, compare=x.get('compare') is True))
            if 'contrast' in x:
                c = x['contrast']
                if not c.get('d'): e.append(f'{title}：缺对照说明')
                check_refs(c.get('refs'), title + '的对照', compare=c.get('compare') is True)
                if set(c.get('refs') or []) & set(x.get('refs') or []):
                    e.append(f'{title}：同一张图不能同时算支持和对照')
            count = re.match(r'^(?:(\d+)\s*家(?:中|里)(?:有|，)?\s*)?(\d+)\s*家', title)
            if count:
                total, hit = count.groups()
                if int(hit) != n: e.append(f'{title}：写了 {hit} 家，支持这句话的图来自 {n} 家，请将对照放进 contrast')
                if total:
                    refs=(x.get('refs') or [])+(x.get('contrast',{}).get('refs') or [])
                    if int(total)!=len({prod[m] for m in refs if m in prod}):
                        e.append(f'{title}：分母必须是本题有图的产品数，包含对照')
            if n < 2 and re.search('常见|普遍|主流|通用|大多|行业|标配', x['t']): e.append(f"「{x['t']}」只有 {n} 家的图，不能说成常见做法")
            w = re.findall('转化|留存|信任感|摩擦|提升体验', x['t'] + x.get('d', '') + x.get('why', ''))
            if w: print(f"提醒：「{x['t']}」里有「{'、'.join(w)}」，截图看不出效果；不是图上原文就删掉")
    rows = r['table']['rows']
    if len(rows) != len(names) or {w['app'] for w in rows} != set(names):
        e.append('表格每条流程单独一行，名称和 apps 一一对应，不能合并不同版本')
    missing = ('没看到', '未核实', '未覆盖', '不适用', 'Not seen', 'Unverified', 'Not covered', 'Not applicable')
    for w in rows:
        if len(w['cells']) != len(r['table']['cols']): e.append(f"表格列数不对：{w['app']}")
        for col, cell in zip(r['table']['cols'], w['cells']):
            context = f"{w['app']} · {col}"
            if isinstance(cell, str) and cell in missing: continue
            if not isinstance(cell, dict) or not str(cell.get('t','')).strip():
                e.append(f'{context}：请写成含 t 和 refs 的单元格，没图可写「没看到」')
                continue
            check_refs(cell.get('refs'), context, w['app'])
    if e: sys.exit('没通过检查：\n' + '\n'.join(e))
    deep = '--deep' in sys.argv[3:] or 'brief' in r or r.get('version') in (2,3,4,5)
    def need(obj, fields, context):
        for key in fields.split():
            if not isinstance(obj.get(key),str) or not obj[key].strip(): e.append(f'{context} 缺 {key}')
    if not r['apps'] or not r['findings']: e.append('至少提供一个有图的产品和一条观察')
    if deep:
        need(r,'title date scope','报告')
        for a in r['apps']:
            need(a, 'sum', a['app'])
        for x in r['findings']:
            need(x,'t d', '结论')
        for x in r['advice']:
            need(x,'t why', '建议')
        need(r.get('brief',{}), 'context basis task selection decision', '调研背景')
        if not r['table'].get('cols'): e.append('请列出可比较的任务维度')
        if not r['advice'] or not r['missing']: e.append('请补充建议和还没确认的事')
        for a in r['apps']:
            need(a,'task gap',a['app'])
            for shot in a['shots']:
                need(shot, 'step change', shot['img'])
        for x in r['findings']:
            need(x,'topic meaning limit',x['t'])
        for a in r['advice']:
            need(a,'fit avoid test metric',a['t'])
    if r.get('version') in (3,4,5) or '--deep' in sys.argv[3:]:
        need(r.get('brief',{}),'method','调研方法')
        for x in r['findings']:
            need(x,'question',x['t'])
            options=x.get('options')
            if not isinstance(options,list) or not options:
                e.append(f"{x['t']} 缺少分组后的做法和截图")
                continue
            allowed=set(x['refs']+x.get('contrast',{}).get('refs',[]))
            used=set()
            for opt in options:
                if not isinstance(opt,dict):
                    e.append('每种做法需单独写成一项')
                    continue
                need(opt,'name detail why cost fit',x['t'])
                refs=opt.get('refs')
                check_refs(refs, x['t'],compare=opt.get('compare') is True)
                if isinstance(refs,list) and all(isinstance(m,str) for m in refs):
                    if set(refs)-allowed: e.append('做法引用的图片不属于这个问题')
                    used.update(refs)
                y,hg=opt.get('y',0),opt.get('height',100)
                if not (isinstance(y,(int,float)) and isinstance(hg,(int,float)) and 0<=y<100 and 0<hg<=100-y):
                    e.append('请检查做法截图的显示范围')
            if allowed-used:e.append(f"{x['t']} 还有图片未归入具体做法：" + ', '.join(sorted(allowed-used)))
    for x in r['findings']:
        focus=x.get('focus',[])
        if len(focus)>2: e.append('每个问题最多展示两幅重点图')
        for z in focus:
            if z.get('img') not in x['refs'] + x.get('contrast',{}).get('refs',[]):
                e.append('局部图必须来自这条发现或对照')
            need(z,'caption',x['t'])
            y,hg=z.get('y',0),z.get('height',100)
            if not (isinstance(y,(int,float)) and isinstance(hg,(int,float)) and 0 <= y < 100 and 0 < hg <= 100-y):
                e.append('局部图 y 与 height 应在原图范围内')
    if e: sys.exit('没通过检查：\n' + '\n'.join(e))
    panel_ids=set()
    def nonempty(values):
        return isinstance(values,list) and all(isinstance(v,str) and v.strip() for v in values)
    for panel in r.get("panels",[]):
        k=panel.get("id","")
        if not re.fullmatch(r"prices|entries|mobile|panel-[a-z0-9-]+",k) or k in panel_ids or k in seen:
            sys.exit("对比表编号无效或重复 "+str(k))
        panel_ids.add(k)
        if not nonempty([panel.get(name) for name in ("nav","title","desc")]):
            sys.exit(k+" 缺少导航名、表标题或说明")
        heads=panel.get("heads")
        if not nonempty(heads) or not 2<=len(heads)<=5 or not panel.get("rows"):
            sys.exit(k+" 请给出 2 到 5 列、至少一行的对比表")
        if "take" in panel and (not nonempty(panel["take"]) or len(panel["take"])!=2):
            sys.exit(k+" 小结应给出标题和正文")
        for row in panel["rows"]:
            cells=row.get("cells")
            if not nonempty(cells) or len(cells)!=len(heads) or not row.get("sources"):
                sys.exit(k+" 每行都应对齐表头且有出处。缺失信息请明确标注")
            for pair in row["sources"]:
                if not nonempty(pair) or len(pair)!=2:
                    sys.exit(k+" 每个出处应为名称和链接")
                url=pair[1]
                if url.startswith('#'):
                    if url[1:] not in seen or base(owner[url[1:]])!=base(cells[0]):
                        sys.exit(k+" 截图不存在或产品不符 "+url)
                elif not (url.startswith("https://") and urlparse(url).hostname and not urlparse(url).username and not urlparse(url).password and not re.search(r"\s",url)):
                    sys.exit(k+" 出处应为公开 HTTPS 链接或本报告中的截图")
    from evidence import validate
    validate(r, sources)
    if r.get('version') in (4,5):
        for finding in r['findings']:
            for option in finding['options']:
                if option.get('relation') == 'sequence':
                    indices = [sources[m][1] for m in option['refs']]
                    if any(j != i + 1 for i, j in zip(indices, indices[1:])):
                        sys.exit('操作前后不能跳过清单中的画面。请检查缺失步骤或改为并列。')
    save_cache(pk)
    def data(m, mask):
        f = path(m); box = ''.join(f",drawbox=x=iw*{x / 100}:y=ih*{y / 100}:w=iw*{w / 100}:h=ih*{t / 100}:color=gray:t=fill" for x, y, w, t in mask)
        if m not in mine and not mask:
            return 'data:image/webp;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
        if FF:
            t = os.path.join(SH, m + '.small.jpg')
            subprocess.run([FF, '-v', 'error', '-y', '-i', f, '-map_metadata', '-1', '-vf', f"scale='min(1440,iw)':-2{box}", '-frames:v', '1', '-q:v', '4', t], check=True)
            b = open(t, 'rb').read(); os.remove(t); return 'data:image/jpeg;base64,' + base64.b64encode(b).decode()
        if mask:
            from io import BytesIO
            masked = BytesIO()
            pillow_jpeg(f, masked, mask)
            return 'data:image/jpeg;base64,' + base64.b64encode(masked.getvalue()).decode()
        return 'data:image/jpeg;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
    from layout import render
    doc = render(r, label, prod, data)
    f = os.path.join(out, 'index.html')
    with open(f+'.tmp','w',encoding='utf-8') as fp: fp.write(doc)
    os.replace(f+'.tmp',f)
    print(f"{f}（{os.path.getsize(f)//1024} KB，{len(seen)} 张图，{len(r['findings'])} 条结论）")

{'add': add, 'fetch': fetch, 'build': build}[cmd]()
