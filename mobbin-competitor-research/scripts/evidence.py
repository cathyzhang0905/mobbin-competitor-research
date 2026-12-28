"""检查跨产品对比中的证据归属，区分并列画面与连续步骤。"""
from urllib.parse import urlparse
import re


def validate(report, sources=None):
    shots = {s['img']:(a['app'],s.get('example',''),i)
             for a in report['apps'] for i,s in enumerate(a['shots'])}
    def require(ok, message):
        if not ok:
            raise SystemExit('没通过检查：'+message)

    def text(v):
        return isinstance(v,str) and v.strip()

    def normalized(v):
        return re.sub(r'[\W_]+', '', v).casefold()

    def check_previews(obj,field,allowed,context,limit):
        if field not in obj:
            return
        items=obj[field]
        require(isinstance(items,list) and 1<=len(items)<=limit,context+f'：预览应为 1 到 {limit} 张')
        used=set()
        for v in items:
            require(isinstance(v,dict) and text(v.get('caption')),context+'：预览缺少图注')
            m=v.get('img')
            require(text(m) and m in allowed and m not in used,context+'：预览图重复或没有在本项引用 '+str(m))
            used.add(m)
            box=v.get('box',[0,0,100,100])
            require(isinstance(box,list) and len(box)==4 and all(type(z) in (int,float) and 0<=z<=100 for z in box)
                    and box[2]>0 and box[3]>0 and box[0]+box[2]<=100.00001 and box[1]+box[3]<=100.00001,
                    context+'：预览范围超出原图 '+m)

    # 图号只能验证样本范围，无法自动解释画面。数量按产品去重。
    def products(refs):
        return {re.split(r'[（(]', shots[m][0])[0].strip().casefold() for m in refs}
    for app in report['apps']:
        closed=set()
        last=None
        for shot in app['shots']:
            group=shot.get('example','')
            require(isinstance(group,str),shot['img']+'：示例名必须是文字')
            if group!=last:
                require(not group or group not in closed,shot['img']+'：同一个示例被其他画面隔开，请按实际记录拆组')
                closed.add(last)
                last=group
    for count in re.findall(r'(?:^|[·，,、]\s*)(?:共)?(\d+)\s*张(?:原图|截图|图)(?=\s*(?:[·，,、]|$))', report.get('scope','')):
        require(int(count)==len(shots),'范围里的图片数和实际原图数不符')
    for count in re.findall(r'(?:^|[·，,、]\s*)(?:共)?(\d+)\s*(?:款产品|款应用|家产品)(?=\s*(?:[·，,、]|$))', report.get('scope','')):
        require(int(count)==len(products(shots)),'范围里的产品数与有图产品数不符。仅查到文字的产品请另列说明。')
    if report.get('lang') == 'en':
        for n, unit in re.findall(r'\b(\d+)\s+(products?|apps?|screenshots?|screens?)\b', report.get('scope',''), re.I):
            expected = len(shots) if unit.lower().startswith('screen') else len(products(shots))
            require(int(n) == expected, 'Scope count does not match the cited material')
    for pair in report.get('brief',{}).get('sources',[]):
        require(isinstance(pair,list) and len(pair)==2 and all(map(text,pair)),'调研范围的来源应填名称和链接')
        url=urlparse(pair[1])
        require(url.scheme=='https' and url.hostname and not url.username and not url.password and not re.search(r'\s',pair[1]),'调研范围的来源请填写公开 HTTPS 链接')
    for panel in report.get('panels',[]):
        allowed={link[1:] for row in panel['rows'] for _,link in row['sources'] if link.startswith('#')}
        for key in ('previews','after'):
            check_previews(panel,key,allowed,panel['title'],3)
        names=[row['cells'][0].strip().casefold() for row in panel['rows']]
        require(len(set(names))==len(names),panel['title']+'：同名样本请标明版本或平台差异')
    findings=report['findings']
    detailed = report.get('version') in (4, 5)
    require(report.get('lang', 'zh-CN') in ('zh-CN', 'zh', 'en'), 'lang 应为 zh-CN 或 en')
    if detailed:
        covered = {m for f in findings for m in f['refs'] + f.get('contrast', {}).get('refs', [])}
        for a in report['advice']:
            require(text(a.get('stop')), '建议缺少停止条件 stop')
            require(set(a['refs']) <= covered, '建议只能引用分析中核对过的图')
    counts={}
    for f in findings:
        node=f.get('node')
        if node is not None:
            ctx=f['topic']+'的流程节点'
            require(isinstance(node,dict) and text(node.get('title')) and text(node.get('text')),ctx+'缺标题或结论')
            stage=node.get('stage')
            require(type(stage) is int and 1<=stage<=6,ctx+'的步骤编号应从 1 开始')
            counts[stage]=counts.get(stage,0)+1
            refs=node.get('refs')
            require(isinstance(refs,list) and refs and all(text(m) and m in f['refs'] for m in refs)
                    and len(set(refs))==len(refs),ctx+'须直接引用该结论的支持图，不能借用对照图或其他问题的图')
            if match:=re.match(r'^(?:(\d+)\s*家(?:中|里)(?:有|，)?\s*)?(\d+)\s*家',node['text']):
                total,hit=match.groups()
                require(int(hit)==len(products(refs)),ctx+'的支持产品数与引用不符')
                if total:
                    require(int(total)==len(products(f['refs']+f.get('contrast',{}).get('refs',[]))),ctx+'的比较范围与本题不符')
        for o in f.get('options',[]):
            ctx=o['name']
            check_previews(o,'previews',set(o['refs']),ctx,2)
            mode=o.get('relation')
            if detailed:
                refs = o['refs']
                require((len(refs) == 1 and 'relation' not in o) or
                        (len(refs) > 1 and mode in ('parallel', 'sequence')),
                        ctx+'：单图不填 relation，多图标明并列或连续')
                interaction = o.get('interaction')
                require(isinstance(interaction, dict), ctx+'：缺交互记录 interaction')
                for field in ('available', 'recovery'):
                    require(text(interaction.get(field)), ctx+'：请补充 '+field)
                transition = ('action', 'basis', 'feedback')
                if mode == 'sequence':
                    for field in transition:
                        require(text(interaction.get(field)), ctx+'：操作记录缺少 '+field)
                    require(normalized(interaction['basis']) not in {
                        '', '未知', '未核实', '无', '不详', 'unknown', 'unverified', 'none', 'na'
                    },ctx+'：缺少操作依据，请改为并列')
                else:
                    require(not any(field in interaction for field in transition),
                            ctx+'：单图或并列图不能声明操作和结果')
                for field in ('why','alternative','check'):
                    require(text(o.get(field)) and normalized(o[field]), ctx+'：设计分析缺少 '+field)
                require(normalized(o['why']) != normalized(o['alternative']), ctx+'：另一种解释不能重复原因')
            if mode is None:
                continue
            require(mode in ('sequence','parallel') and len(o['refs'])>=2,ctx+'：标记关系时至少需要两张图')
            if mode=='sequence':
                order=[shots[m] for m in o['refs']]
                require(len({x[:2] for x in order})==1,ctx+'：不同流程、版本或独立示例不能作为前后步骤')
                seq=[x[2] for x in order]
                require(seq==sorted(seq) and len(set(seq))==len(seq),ctx+'：操作前后应按原图顺序引用')
                if detailed:
                    require(all(j == i+1 for i,j in zip(seq, seq[1:])), ctx+'：前后状态须相邻')
                shown=[v['img'] for v in o.get('previews',[])]
                if shown:
                    require(shown==[o['refs'][0],o['refs'][-1]],ctx+'：前后预览应对应首图和末图，顺序不能反转')
    if counts:
        require(sum(counts.values())==len(findings) and 2<=len(counts)<=6 and max(counts)==len(counts)
                and max(counts.values())<=2,'流程图应覆盖全部结论，按 1 起连续排列，每步一至两个节点。没有先后关系时请省略所有 node。')

    if report.get('version') == 5:
        review(report, sources, require, normalized)

# These are narrow checks for contradictions. The author must still inspect the screens.
def review(report, sources, require, norm):
    choices = {}
    placeholder = {'', 'na', 'unknown', 'none', '未核实', '待定', '未知', '视情况而定',
                   '提升用户体验', '改善使用体验', '提升体验', '优化体验', 'improveux',
                   'improvetheuserexperience', 'improveuserexperience', 'abtest', '做ab测试看看'}
    def specific(value):
        return isinstance(value, str) and norm(value) not in placeholder
    def check_result(value, ctx):
        if re.search(r'(?:转化率|付费率|留存率|conversion|retention).{0,12}(?:提升了?|提高了?|增长了?|下降了?|increased|grew|rose|fell)\s*(?:by\s*)?\d+(?:\.\d+)?\s*[%％]', value, re.I):
            require(False, ctx+'：效果数字请另列独立数据来源，不写入读图判断 / No performance claims from screens')
    def check_still(value, ctx):
        for phrase in re.split(r'[。！？\n]|\. ', value):
            if re.search(r'未见|未拍|无法|不确定|未知|未核实|不能确认|未记录|未验证|unknown|unverified|not (?:shown|recorded|verified)|unclear', phrase, re.I):
                continue
            require(not re.search(r'(?:点击|点按|轻触|按下|滑动).{0,14}(?:后|就|即|自动).{0,12}(?:出现|弹出|显示|跳转|进入|返回|打开|消失)|(?:tap(?:ping|ped)?|click(?:ing|ed)?|swip(?:e|ing)).{0,36}\b(?:opens?|opened|reveals?|shows?|returns?|appears?|takes?)\b',phrase,re.I),
                    ctx+'：静态画面不能断言操作结果 / Unsupported transition')

    # Only explicit metadata in the step label is comparable. A screen can mention
    # other platforms in its copy, and signing in can itself be the recorded event.
    labels = {s['img']:s.get('step','') for a in report['apps'] for s in a['shots']}
    def platform_label(value):
        match = re.match(r'^\s*[（(【\[]?\s*(iOS|Android|安卓|Web|网页)(?=$|[\s，,、)）】\]/·:]|旧版|新版|端|版)',value,re.I)
        if not match:
            return None
        name = match.group(1).casefold()
        return {'安卓':'android','网页':'web'}.get(name,name)

    def verify_event(o, info):
        ctx = o['name']
        require(len(o['refs']) == 2, ctx+'：一次操作只关联相邻两图，多个动作请拆分')
        left, right = o['refs']
        require(sources and left in sources and right in sources,ctx+'：缺原始操作清单')
        p,i,a = sources[left]
        q,j,b = sources[right]
        require(p['id'] == q['id'] and j == i+1, ctx+'：操作需同组相邻两图')
        for key in ('session','platform','build','account'):
            first, last = a.get(key,p.get(key)), b.get(key,q.get(key))
            require(isinstance(first,str) and first.strip() and first == last,
                    ctx+'：请核对同一记录的 '+key)
            if key == 'session':
                require(specific(first),ctx+'：未确认同一次操作，改为并列')
        platforms = {platform_label(labels[m]) for m in o['refs']}
        platforms.add(platform_label(a.get('platform',p.get('platform'))))
        require(len(platforms - {None}) <= 1,ctx+'：步骤标题与平台不一致，请核对原始记录 / Conflicting platforms')
        event = b.get('event')
        require(isinstance(event,dict) and event.get('from') == left and
                event.get('kind') in ('recording','note','marker'),ctx+'：需录屏、操作说明或流程标记')
        loc = event.get('locator')
        require(specific(loc) and loc == info['basis'] and specific(event.get('action'))
                and event['action'] == info['action'],ctx+'：动作及出处必须与清单一致')
        require(not re.search(r'文件名|猜测|推测|无操作|没有操作|filename|guessed|inferred|no (?:action|record)',loc,re.I),
                ctx+'：推测不能充当操作依据')
        if event['kind']=='recording':
            require(re.search(r'\d+:[0-5]\d',loc),ctx+'：录屏必须带时间点')
        require(not re.search(r'(?:再|随后|然后)(?:点|按|滑)|\bthen (?:tap|click|press|swipe)', info['action'],re.I),
                ctx+'：一个步骤只能描述一次操作')

    for f in report['findings']:
        for o in f['options']:
            ctx = o['name']
            key = o.get('id')
            require(isinstance(key,str) and re.fullmatch('[a-z][a-z0-9-]*',key)
                    and key not in choices,ctx+'：做法 id 缺失或重复')
            choices[key] = set(o['refs'])
            info = o['interaction']
            require(specific(info.get('context')),ctx+'：缺少用户场景 context')
            if o.get('relation') == 'sequence':
                verify_event(o, info)
            else:
                for field in [o['detail'],info['available'],info['recovery'],info['context']]:
                    check_still(field,ctx)
            for k in ('why','alternative','check','expected','counter','cost','fit'):
                require(specific(o.get(k)),ctx+'：需要具体分析 '+k)
            require(norm(o['expected']) != norm(o['counter']),ctx+'：两种解释须给出可区分的预期')
            for k in ('detail','why','alternative'):
                check_result(o[k],ctx)
        for k in ('d','t','meaning'):
            check_result(f.get(k,''),f['topic'])
    for a in report['advice']:
        keys = a.get('supports')
        require(isinstance(keys,list) and keys and all(isinstance(k,str) and k in choices for k in keys)
                and len(keys)==len(set(keys)), '建议须用 supports 指向具体做法')
        refs = set(a['refs'])
        require(all(choices[k] & refs for k in keys) and refs <= set.union(*(choices[k] for k in keys)),
                '建议引用与所选做法不匹配')
        for field in ('why','test','metric','stop'):
            require(specific(a.get(field)), '建议缺少明确的 '+field)
        check_result(a['why'],a['t'])
