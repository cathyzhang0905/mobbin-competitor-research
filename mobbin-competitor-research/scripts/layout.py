"""同一份单页文档模板，图只嵌入一次。"""
from pathlib import Path
from html import escape

SECTIONS = (('summary','调研结论'), ('matrix','竞品对比'), ('analysis','设计分析'), ('flows','竞品完整流程'))

def h(v):
    return escape(str(v), quote=True)

def asset(name):
    return (Path(__file__).parent / name).read_text(encoding='utf-8')

def icon(name):
    paths={
        'desktop':'M3 4h18v12H3zM12 16v4m-4 0h8',
        'phone':'M7 2h10q1 0 1 1v18q0 1-1 1H7q-1 0-1-1V3q0-1 1-1zM11 19h2',
        'tag':'M3 3h9l10 10-9 9L3 12zM8 7a1 1 0 1 0 0 2 1 1 0 0 0 0-2Z',
        'done':'M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0M8 12l3 3 5-6',
        'calendar':'M5 5h14a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2ZM8 3v4m8-4v4M3 10h18',
        'layers':'m12 3 10 5-10 5L2 8zM2 12l10 5 10-5M2 16l10 5 10-5',
        'menu':'M8 6h13M8 12h13M8 18h13M3 6h.6M3 12h.6M3 18h.6',
        'export':'M3 14v5a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-5M12 3v12m-5-5 5 5 5-5',
        'idea':'M9 16c0-3-4-4-4-8a7 7 0 0 1 14 0c0 4-4 5-4 8zm0 3h6m-5 3h4M9 8q0-2 2-3',
        'arrow':'M5 12h14m-6-6 6 6-6 6',
        'zoom':'M15 4h5v5m-5 0 5-5M4 15v5h5m0-5-5 5',
    }
    return f'<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="{paths[name]}"/></svg>'

def picture(v):
    m,cap=v['img'],h(v['caption'])
    x,y,w,a=v.get('box',[0,0,100,100])
    return (f'<a class="ref cut closeup" href="#{m}" aria-label="查看原图 {cap}">'
            f'<span class="window" style="--x:{x};--y:{y};--w:{w};--h:{a}"><img alt="{cap}" data-shot="{m}"></span>'
            f'<small>{cap}{icon("zoom")}</small></a>')

def strip(images, extra='', relation=''):
    if not images:return ''
    cls='trio ' if len(images)==3 else ''
    note=f'<span class="relation">{h(relation)}</span>' if relation else ''
    return f'<div class="strip {cls}{extra}" style="--n:{len(images)}">'+note+''.join(map(picture,images))+'</div>'

def conclusions(r):
    fs=r['findings']
    if not fs or not fs[0].get('node'):
        return '<ul class="points">'+''.join(f'<li><a href="#q{i}"><b>{h(x.get("topic","发现 "+str(i+1)))}</b><span>{h(x["t"])}</span>{icon("arrow")}</a></li>' for i,x in enumerate(fs))+'</ul>'
    stages={}
    for i,f in enumerate(fs):
        node=f['node']
        matches=[j for j,o in enumerate(f.get('options',[]),1) if set(node['refs'])<=set(o['refs'])]
        target=f'q{i}' + (f'-o{matches[0]}' if len(matches)==1 else '')
        symbol=node.get('icon','layers')
        if symbol not in ('desktop','phone','tag','calendar','layers','done','idea','menu'):symbol='layers'
        svg=icon(symbol).replace('<svg ','<svg class="nodeicon" ')
        stages.setdefault(node['stage'],[]).append(f'<a href="#{target}" class="step"><b>{svg}{h(node["title"])}</b><span>{h(node["text"])}</span></a>')
    n=len(stages)
    tracks=' 5% '.join(['minmax(0,1fr)']*n)
    cue='跨产品示例' if len({a['app'].split('（')[0] for a in r['apps']})>1 else '分步查看'
    parts=['<div class="journey" role="group" aria-label="按任务阶段比较不同案例"><div class="journeyhead"><b>',
           h(r.get("journey_title","用户如何完成任务？")),'</b><span>'+cue+' · 点击节点看分析</span></div>',
           f'<div class="route{" vertical" if n>4 else ""}" style="--tracks:{tracks}">']
    wires={(1,1):'straight join',(2,1):'join',(1,2):'split',(2,2):'double'}
    for j in range(1,n+1):
        nodes=stages[j]
        kind='single' if len(nodes)==1 else 'pair'
        parts.append(f'<div class="stage {kind}">'+''.join(nodes)+'</div>')
        if j<n:
            connector=wires[len(nodes),len(stages[j+1])]
            parts.append(f'<div class="wire {connector}" aria-hidden="true"><i></i><i></i><i></i></div>')
    return ''.join(parts)+'</div></div>'

def render_panels(panels):
    """跨端对比。行内来源可为公开链接，也可以引用同一份报告的原图。"""
    import re
    out = []
    # 仅在各表产品一致时联动。不同版本保留原始行名。
    names=[row['cells'][0] for row in panels[0]['rows']]
    selectable=len(names)>=4 and all({r['cells'][0] for r in p['rows']}==set(names) for p in panels)
    if selectable:
        out.append('<div class="pick" id="choose" hidden><div class="pickhead"><b>筛选对比表</b><span role="status"></span><button type="button">显示全部</button></div><div role="group" aria-label="选择表中产品">')
        out.extend(f'<button type="button" aria-pressed="false">{h(name)}</button>' for name in names)
        out.append('</div></div>')
    for p in panels:
        k = p['id']
        heads = p['heads']
        out.append(f'<article class="facts" id="{k}"><h3>{h(p["title"])}</h3>')
        if p.get('lead'):
            count=len(p.get("previews",[]))
            hint=('<span>点图看原图</span>' if count>1 else '<small>点图看原图</small>' if count else '')
            out.append(f'<div class="herohead"><b>{h(p["lead"])}</b>{hint}</div>')
        out.append(strip(p.get('previews'),'highlight' if p.get('lead') else ''))
        if p.get('summary'):
            state=' open' if p is panels[0] else ''
            out.append(f'<details class="moretable"{state}><summary>{h(p["summary"])}</summary>')
        out.append(f'<p class="note">{h(p["desc"])}</p>')
        out.append('<a class="picked" href="#choose" hidden></a>' if selectable else '')
        out.append(f'<div class="tablewrap" tabindex="0" role="region" aria-label="{h(p["title"])}"><table><thead><tr>')
        out.extend('<th scope="col">'+h(v)+'</th>' for v in heads)
        out.append('</tr></thead><tbody>')
        for row in p['rows']:
            cells = row['cells']
            out.append('<tr data-product="'+h(cells[0])+'"><th scope="row">'+h(cells[0]))
            multiple=len(row['sources'])>2
            if multiple:
                out.append(f'<details class="citations"><summary>{len(row["sources"])} 个出处</summary>')
            out.append('<div class="sourcelist">')
            for text,url in row['sources']:
                if url.startswith('#'):
                    out.append(f'<a class="source ref" href="{h(url)}">{h(text)}</a>')
                else:
                    out.append(f'<a class="source" href="{h(url)}" rel="noreferrer" target="_blank">{h(text)} ↗</a>')
            out.append('</div>'+('</details>' if multiple else '')+'</th>')
            for col,value in zip(heads[1:],cells[1:]):
                body=h(value)
                if k=='prices':
                    body=re.sub(r'(\$[\d,.]+\d|\$\d)',r'<strong>\1</strong>',body)
                out.append(f'<td data-name="{h(col)}">{body}</td>')
            out.append('</tr>')
        out.append('</tbody></table></div>')
        if p.get('take'):
            a,b=p['take']
            out.append('<p class="take"><strong>'+h(a)+'</strong>'+h(b)+'</p>')
        if p.get('note'):
            out.append('<p class="note">'+h(p['note'])+'</p>')
        if p.get('summary'):out.append('</details>')
        out.append(strip(p.get('after')))
        out.append('</article>')
    return ''.join(out)


def render(r, label, prod, data):
    shots={s['img']:s for a in r['apps'] for s in a['shots']}
    owners={s['img']:a for a in r['apps'] for s in a['shots']}
    def provenance(a,full=False):
        title=a['from'] if full else a['app']+' 官方说明'
        return f'<a class="source" href="{h(a["source_url"])}" target="_blank" rel="noreferrer">{h(title)} ↗</a>'
    def links(ids,short=False):
        return ' '.join(f'<a class="ref" href="#{m}" aria-label="查看{h(label[m])}">{h("图 "+label[m].split()[-1] if short else label[m])}</a>' for m in ids)
    def line(title,value):
        return f'<div class="info"><dt>{title}</dt><dd>{h(value)}</dd></div>' if value else ''
    def start(i):
        k,v=SECTIONS[i]
        return f'<section id="{k}"><h2 data-no="{i+1:02}">{v}</h2>'
    def src(a):
        if a.get('source_url'):return provenance(a,True)
        if a.get('url'):
            return f'<a class="source" href="{h(a["url"])}" target="_blank" rel="noreferrer">Mobbin 原流程 ↗</a>'
        return '<small>本地导入 · '+h(a['from'])+'</small>'
    def clip(m,y=0,height=100):
        return (f'<a href="#{m}" class="cut ref" aria-label="查看{h(label[m])}">'
                f'<span class="crop" style="--top:{y};--part:{height}"><img data-img="{m}" alt="{h(label[m])}"></span>'
                f'<small>{h(label[m])} {icon("zoom")}</small></a>')
    brief=r.get('brief',{})
    panels=r.get('panels',[])
    jumps=''.join(f'<a class="sub" href="#{p["id"]}">{h(p["nav"])}</a>' for p in panels)
    quick='<div class="quickjump">'+jumps+'</div>' if panels else ''
    toc=''
    for k,v in SECTIONS:
        toc+=f'<a href="#{k}">{v}</a>'
        if k=='matrix':toc+=jumps
        if k=='analysis':
            toc+=''.join(f'<a class="sub" href="#q{i}">{h(x.get("topic",x["t"]))}</a>' for i,x in enumerate(r['findings']))
    logo='<svg width="26" height="26" viewBox="0 0 28 28" fill="currentColor" aria-hidden="true"><path d="M2 7 14 1l12 6-12 6zM2 13.6l4.4-2.2 7.6 3.8 7.6-3.8 4.4 2.2-12 6zM2 20l4.4-2.2 7.6 3.8 7.6-3.8L26 20l-12 6z"/></svg>'
    b=f'<header><div class="bar"><a href="#top">{logo}竞品调研报告</a><span class="crumb">{h(r["title"])}</span><button id="print">{icon("export")}导出 PDF</button></div><i></i></header>'
    b+='<div id="top" class="page"><nav aria-label="报告目录"><strong>'+icon('menu')+'本页目录</strong>'+toc+'</nav><main>'
    title=h(r['title'])
    if '竞品 UI 调研' not in title:
        title+=' · 竞品 UI 调研'
    browser_title=title
    title=title.replace(' · 竞品 UI 调研','<span class="divider"> · </span><span class="kind">竞品 UI 调研</span>')
    b+='<div class="intro"><h1>'+title+'</h1>'
    b+='<div class="meta"><time>'+icon('calendar')+h(r['date'])+'</time><span>'+icon('layers')+h(r['scope'])+'</span></div>'
    b+='<p class="scene">'+h(brief.get('context',''))+'</p></div>'
    b+='<details class="mobile"><summary>本页目录</summary>'+toc+'</details>'
    b+=start(0)
    b+='<div class="decision">'+icon('idea')+'<b>建议</b><span>'+h(brief.get('decision','当前材料不足以支持具体建议。'))+'</span></div>'+conclusions(r)+quick
    b+='<details class="checks" open><summary>具体建议和验证方法</summary>'
    for x in r['advice']:
        b+='<article><h3>'+h(x['t'])+'</h3><p>'+h(x['why'])+' '+links(x['refs'])+'</p><dl>'
        for title,key in [('适用条件','fit'),('注意事项','avoid'),('怎么验证','test'),('看什么结果','metric')]:
            b+=line(title,x.get(key))
        b+='</dl></article>'
    if not r['advice']:b+='<p>原始记录未提供建议。</p>'
    b+='</details></section>'+start(1)+'<details class="scope"><summary>调研范围、方法和来源</summary><dl>'
    for title,key in [('用户任务','task'),('选取理由','selection'),('分析方法','method'),('资料来源','basis')]:
        b+=line(title,brief.get(key,'原始记录未提供。'))
    b+='</dl>'
    if brief.get('sources'):
        b+='<p class="note">'+'　'.join(f'<a class="source" target="_blank" rel="noreferrer" href="{h(url)}">{h(name)} ↗</a>' for name,url in brief['sources'])+'</p>'
    b+='</details>'
    if panels:b+=render_panels(panels)
    t=r['table']
    index=''
    index+='<div class="tablewrap" tabindex="0" role="region" aria-label="竞品对比表，可横向滚动"><table><thead><tr><th>产品</th>'+''.join(f'<th scope="col">{h(v)}</th>' for v in t['cols'])+'</tr></thead><tbody>'
    for row in t['rows']:
        index+='<tr><th scope="row">'+h(row['app']).replace('（','<br>（')+'</th>'
        for c in row['cells']:
            index+=('<td class="note">'+h(c)+'</td>') if isinstance(c,str) else ('<td>'+h(c['t'])+'<div>'+links(c['refs'],True)+'</div></td>')
        index+='</tr>'
    index+='</tbody></table></div><p class="note">点击图号查看原图。未拍到的步骤不作推断。</p>'
    if not panels:b+=index
    b+='</section>'+start(2)
    b+='<p class="note">图号对应界面事实。文档补充的行为另标出处，设计原因和适用场景是分析推测。</p>'
    for i,x in enumerate(r['findings']):
        b+=f'<article class="question" id="q{i}"><h3 data-no="3.{i+1}">'+h(x.get('question',x['t']))+'</h3><p>'+h(x['d'])+'</p>'
        cited=list(dict.fromkeys(x['refs']+x.get('contrast',{}).get('refs',[])))
        count=len({prod[m] for m in cited})
        b+=f'<div class="coverage"><span>本题对比范围　{count} 款产品 · {len(cited)} 张原图</span><a href="#summary">回到结论 ↑</a></div>'
        for j,opt in enumerate(x.get('options',[]),1):
            refs=opt['refs']
            m=refs[0]
            separate=len({(owners[z]['app'],shots[z].get('example','')) for z in refs})>1
            relation=''
            if len(refs)>1:
                if opt.get('relation')=='sequence':
                    relation='同组步骤 · 按原图顺序'
                elif separate:relation='独立示例 · 分别查看'
                elif opt.get('relation')=='parallel':relation='并列对比'
            previews=opt.get('previews')
            if not previews:
                selected=([refs[0],refs[-1]] if opt.get('relation')=='sequence' else refs[:2])
                previews=[dict(img=z,caption=label[z]+' · '+shots[z].get('step','原图')) for z in selected]
                if 'y' in opt or 'height' in opt:
                    previews[0]['box']=[0,opt.get('y',0),100,opt.get('height',100)]
            cls=' fullrow' if opt.get('wide') is True else ''
            b+=f'<div class="option{cls}" id="q{i}-o{j}"><div class="explain"><h4 data-id="{j:02}">'+h(opt['name'])+'</h4><p>'+h(opt['detail'])+'</p>'
            b+='<dl>'+line('可能原因',opt['why'])+'</dl>'
            b+='<details class="why"><summary>代价与适用场景</summary><dl>'+line('代价',opt['cost'])+line('适用场景',opt['fit'])+'</dl></details>'
            groups={owners[z]['app']:owners[z] for z in refs}
            b+='<div class="proof">'+links(refs,len(groups)==1)
            for group in groups.values():
                if group.get('source_url'):b+=' '+provenance(group)
                elif len(groups)==1:b+=' '+h(group['app'])
            b+='</div></div>'+strip(previews,'zooms',relation)+'</div>'
        if x.get('contrast'):
            c=x['contrast']
            b+='<p class="counter"><b>另一种做法</b>'+h(c['d'])+' '+links(c['refs'])+'</p>'
        if not x.get('options'):
            b+='<div class="proof">'+links(x['refs'])+'</div>'
            for c in x.get('focus',[]):
                b+=clip(c['img'],c.get('y',0),c.get('height',100))+'<small>'+h(c['caption'])+'</small>'

        if x.get('meaning'):b+='<p class="take"><strong>对我们的启发</strong>'+h(x['meaning'])+'</p>'
        if x.get('limit'):b+='<p class="note">'+h(x['limit'])+'</p>'
        b+='</article>'
    b+='</section>'+start(3)
    b+='<p class="note">'+h(r.get('flow_note','按产品整理可核实的步骤。点图放大，用左右方向键查看同一示例内的截图。'))+'</p>'
    if panels:
        b+=f'<details class="evidence"><summary>查看 {len(t["rows"])} 组截图索引</summary>'+index+'</details>'
    classes='withpanels' if panels else ''
    for a in r['apps']:
        b+='<article class="flow"><h3>'+h(a['app'])+'</h3><p>'+h(a['sum'])+'</p>'
        b+='<details class="record"><summary>任务与未拍到的步骤</summary><dl>'+line('用户任务',a.get('task'))+line('未拍到',a.get('gap'))+'</dl></details><div class="origin">'+src(a)+'</div>'+('<div class="roll wide">' if a.get('source_url') else '<div class="roll">')
        for s in a['shots']:
            m=s['img']
            group=h(s.get('example',''))
            b+=f'<figure id="{m}" data-group="{group}"><a class="ref" href="#{m}"><img src="{data(m,s.get("mask",[]))}" alt="{h(label[m])}"></a><figcaption><b>图 {label[m].split()[-1]}　{h(s.get("step",a["app"]))}</b>{h(s.get("change") or s.get("z",""))}<q>{h(s["o"])}</q></figcaption></figure>'
        b+='</div></article>'
    b+='</section><footer><a href="#top">回到开头 ↑</a></footer></main></div>'
    dialog='<dialog aria-labelledby="caption"><div class="tools"><b id="caption"></b><button id="prev" aria-label="上一张">←</button><button id="next" aria-label="下一张">→</button><button id="zoom">放大</button><button id="close">关闭</button></div><div class="photo"></div></dialog>'
    return f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{browser_title}</title><style>{asset("layout.css")}\n{asset("reading.css")}</style></head><body class="{classes}">{b}{dialog}<script>{asset("viewer.js")}</script></body></html>'

