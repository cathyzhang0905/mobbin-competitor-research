"""检查跨产品对比中的证据归属，区分并列画面与连续步骤。"""
from urllib.parse import urlparse
import re


def validate(report):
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
    detailed = report.get('version') == 4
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
