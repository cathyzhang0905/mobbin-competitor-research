"""同一份单页文档模板，图只嵌入一次。"""
from pathlib import Path
from html import escape

SECTIONS = (('summary','调研结论'), ('matrix','竞品对比'), ('analysis','设计分析'), ('flows','竞品完整流程'))

def h(v):
    return escape(str(v), quote=True)

def asset(name):
    return (Path(__file__).resolve().parents[1] / "templates" / name).read_text(encoding='utf-8')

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

def picture(v, tr):
    m,cap=v['img'],h(v['caption'])
    x,y,w,a=v.get('box',[0,0,100,100])
    return (f'<a class="ref cut closeup" href="#{m}" aria-label="{tr("查看原图","View original")} {cap}">'
            f'<span class="window" style="--x:{x};--y:{y};--w:{w};--h:{a}"><img alt="{cap}" data-shot="{m}"></span>'
            f'<small>{cap}{icon("zoom")}</small></a>')

def strip(images, tr, extra='', relation=''):
    if not images:return ''
    cls='trio ' if len(images)==3 else ''
    note=f'<span class="relation">{h(relation)}</span>' if relation else ''
    return f'<div class="strip {cls}{extra}" style="--n:{len(images)}">'+note+''.join(picture(v,tr) for v in images)+'</div>'

def conclusions(r, tr):
    fs=r['findings']
    if not fs or not fs[0].get('node'):
        return '<ul class="points">'+''.join(f'<li><a href="#q{i}"><b>{h(x.get("topic",tr("发现 ","Finding ")+str(i+1)))}</b><span>{h(x["t"])}</span>{icon("arrow")}</a></li>' for i,x in enumerate(fs))+'</ul>'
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
    cue=tr('跨产品示例','Across products') if len({a['app'].split('（')[0] for a in r['apps']})>1 else tr('分步查看','Steps')
    parts=['<div class="journey" role="group" aria-label="'+tr('按任务阶段比较不同案例','Compare task stages')+'"><div class="journeyhead"><b>',
           h(r.get("journey_title",tr('用户如何完成任务？','How do users finish the task?'))),'</b><span>'+cue+' · '+tr('点击节点看分析','Select a step for details')+'</span></div>',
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

def render_panels(panels,tr):
    """跨端对比。行内来源可为公开链接，也可以引用同一份报告的原图。"""
    import re
    out = []
    # 仅在各表产品一致时联动。不同版本保留原始行名。
    names=[row['cells'][0] for row in panels[0]['rows']]
    selectable=len(names)>=4 and all({r['cells'][0] for r in p['rows']}==set(names) for p in panels)
    if selectable:
        out.append('<div class="pick" id="choose" hidden><div class="pickhead"><b>'+tr('筛选对比表','Filter products')+'</b><span role="status"></span><button type="button">'+tr('显示全部','Show all')+'</button></div><div role="group" aria-label="'+tr('选择表中产品','Choose products')+'">')
        out.extend(f'<button type="button" aria-pressed="false">{h(name)}</button>' for name in names)
        out.append('</div></div>')
    for p in panels:
        k = p['id']
        heads = p['heads']
        out.append(f'<article class="facts" id="{k}"><h3>{h(p["title"])}</h3>')
        if p.get('lead'):
            count=len(p.get("previews",[]))
            hint=('<span>'+tr('点图看原图','View originals')+'</span>' if count>1 else '<small>'+tr('点图看原图','View originals')+'</small>' if count else '')
            out.append(f'<div class="herohead"><b>{h(p["lead"])}</b>{hint}</div>')
        out.append(strip(p.get('previews'),tr,'highlight' if p.get('lead') else ''))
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
                out.append(f'<details class="citations"><summary>{len(row["sources"])} {tr("个出处","sources")}</summary>')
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
        out.append(strip(p.get('after'),tr))
        out.append('</article>')
    return ''.join(out)


def render(r, label, prod, data):
    lang = 'en' if r.get('lang') == 'en' else 'zh-CN'
    def tr(zh, en):
        return en if lang == 'en' else zh
    sections = tuple((key,tr(title,en)) for (key,title),en in zip(
        SECTIONS, ('Findings','Comparison','Design analysis','Product flows')))
    shots={s['img']:s for a in r['apps'] for s in a['shots']}
    owners={s['img']:a for a in r['apps'] for s in a['shots']}
    def provenance(a,full=False):
        title=a['from'] if full else a['app']+' '+tr('官方说明','official source')
        return f'<a class="source" href="{h(a["source_url"])}" target="_blank" rel="noreferrer">{h(title)} ↗</a>'
    def links(ids,short=False):
        return ' '.join(f'<a class="ref" href="#{m}" aria-label="{tr("查看","View ")}{h(label[m])}">{h(tr("图 ","Fig. ")+label[m].split()[-1] if short else label[m])}</a>' for m in ids)
    def line(title,value):
        return f'<div class="info"><dt>{title}</dt><dd>{h(value)}</dd></div>' if value else ''
    def start(i):
        k,v=sections[i]
        return f'<section id="{k}"><h2 data-no="{i+1:02}">{v}</h2>'
    def src(a):
        if a.get('source_url'):return provenance(a,True)
        if a.get('url'):
            return f'<a class="source" href="{h(a["url"])}" target="_blank" rel="noreferrer">{tr("Mobbin 原流程","Mobbin flow")} ↗</a>'
        return '<small>'+tr('本地导入','Local')+' · '+h(a['from'])+'</small>'
    def clip(m,y=0,height=100):
        return (f'<a href="#{m}" class="cut ref" aria-label="{tr("查看","View ")}{h(label[m])}">'
                f'<span class="crop" style="--top:{y};--part:{height}"><img data-img="{m}" alt="{h(label[m])}"></span>'
                f'<small>{h(label[m])} {icon("zoom")}</small></a>')
    brief=r.get('brief',{})
    panels=r.get('panels',[])
    jumps=''.join(f'<a class="sub" href="#{p["id"]}">{h(p["nav"])}</a>' for p in panels)
    quick='<div class="quickjump">'+jumps+'</div>' if panels else ''
    toc=''
    for k,v in sections:
        toc+=f'<a href="#{k}">{v}</a>'
        if k=='matrix':toc+=jumps
        if k=='analysis':
            toc+=''.join(f'<a class="sub" href="#q{i}">{h(x.get("topic",x["t"]))}</a>' for i,x in enumerate(r['findings']))
    logo='<svg width="26" height="26" viewBox="0 0 28 28" fill="currentColor" aria-hidden="true"><path d="M2 7 14 1l12 6-12 6zM2 13.6l4.4-2.2 7.6 3.8 7.6-3.8 4.4 2.2-12 6zM2 20l4.4-2.2 7.6 3.8 7.6-3.8L26 20l-12 6z"/></svg>'
    b=f'<header><div class="bar"><a href="#top">{logo}{tr("竞品调研报告","UI Research")}</a><span class="crumb">{h(r["title"])}</span><button id="print">{icon("export")}{tr("导出 PDF","Export PDF")}</button></div><i></i></header>'
    b+='<div id="top" class="page"><nav aria-label="'+tr('报告目录','Contents')+'"><strong>'+icon('menu')+tr('本页目录','On this page')+'</strong>'+toc+'</nav><main>'
    title=h(r['title'])
    kind=tr('竞品 UI 调研','Competitive UI Research')
    if kind not in title:
        title+=' · '+kind
    browser_title=title
    title=title.replace(' · '+kind,'<span class="divider"> · </span><span class="kind">'+kind+'</span>')
    b+='<div class="intro"><h1>'+title+'</h1>'
    b+='<div class="meta"><time>'+icon('calendar')+h(r['date'])+'</time><span>'+icon('layers')+h(r['scope'])+'</span></div>'
    b+='<p class="scene">'+h(brief.get('context',''))+'</p></div>'
    b+='<details class="mobile"><summary>'+tr('本页目录','On this page')+'</summary>'+toc+'</details>'
    b+=start(0)
    b+='<div class="decision">'+icon('idea')+'<b>'+tr('建议','Recommendation')+'</b><span>'+h(brief.get('decision',tr('当前材料不足以支持具体建议。','Insufficient evidence for a recommendation.')))+'</span></div>'+conclusions(r,tr)+quick
    b+='<details class="checks" open><summary>'+tr('具体建议和验证方法','Recommendations and tests')+'</summary>'
    targets = {o['id']:(f'q{i}-o{j}',o['name']) for i,f in enumerate(r['findings'])
               for j,o in enumerate(f.get('options',[]),1) if r.get('version') == 5}
    for x in r['advice']:
        b+='<article><h3>'+h(x['t'])+'</h3><p>'+h(x['why'])+' '+links(x['refs'])+'</p><dl>'
        for title,key in [(tr('适用条件','When to use'),'fit'),(tr('注意事项','Risks'),'avoid'),(tr('怎么验证','Test'),'test'),(tr('看什么结果','Measure'),'metric'),(tr('停止条件','Stop if'),'stop')]:
            b+=line(title,x.get(key))
        b+='</dl>'
        if targets:
            b+='<div class="related">'+tr('对应做法','See analysis')+'　'+' · '.join(
                f'<a href="#{targets[key][0]}">{h(targets[key][1])} ↗</a>' for key in x['supports'])+'</div>'
        b+='</article>'
    if not r['advice']:b+='<p>'+tr('原始记录未提供建议。','No recommendation recorded.')+'</p>'
    b+='</details></section>'+start(1)+'<details class="scope"><summary>'+tr('调研范围、方法和来源','Scope, method and sources')+'</summary><dl>'
    for title,key in [(tr('用户任务','Task'),'task'),(tr('选取理由','Selection'),'selection'),(tr('分析方法','Method'),'method'),(tr('资料来源','Sources'),'basis')]:
        b+=line(title,brief.get(key,tr('原始记录未提供。','Not recorded.')))
    b+='</dl>'
    if brief.get('sources'):
        b+='<p class="note">'+'　'.join(f'<a class="source" target="_blank" rel="noreferrer" href="{h(url)}">{h(name)} ↗</a>' for name,url in brief['sources'])+'</p>'
    b+='</details>'
    if panels:b+=render_panels(panels,tr)
    t=r['table']
    index=''
    index+=f'<div class="tablewrap" tabindex="0" role="region" aria-label="{tr("竞品对比表，可横向滚动","Comparison table, scroll horizontally")}"><table><thead><tr><th>{tr("产品","Product")}</th>'+''.join(f'<th scope="col">{h(v)}</th>' for v in t['cols'])+'</tr></thead><tbody>'
    for row in t['rows']:
        index+='<tr><th scope="row">'+h(row['app']).replace('（','<br>（')+'</th>'
        for c in row['cells']:
            index+=('<td class="note">'+h(c)+'</td>') if isinstance(c,str) else ('<td>'+h(c['t'])+'<div>'+links(c['refs'],True)+'</div></td>')
        index+='</tr>'
    index+='</tbody></table></div><p class="note">'+tr('点击图号查看原图。未拍到的步骤不作推断。','Select a figure to inspect the original. Missing steps remain unknown.')+'</p>'
    if not panels:b+=index
    b+='</section>'+start(2)
    b+='<p class="note">'+tr('图号对应界面事实。文档补充的行为另标出处，设计原因和适用场景是分析推测。','Screens document visible states. Other behavior needs a source. Design explanations are hypotheses.')+'</p>'
    for i,x in enumerate(r['findings']):
        b+=f'<article class="question" id="q{i}"><h3 data-no="3.{i+1}">'+h(x.get('question',x['t']))+'</h3><p>'+h(x['d'])+'</p>'
        cited=list(dict.fromkeys(x['refs']+x.get('contrast',{}).get('refs',[])))
        count=len({prod[m] for m in cited})
        b+=f'<div class="coverage"><span>{tr("本题对比范围　","Products · ")}{count}{tr(" 款产品 · ","  /  Screens · ")}{len(cited)}{tr(" 张原图","")}</span><a href="#summary">{tr("回到结论","Findings")} ↑</a></div>'
        for j,opt in enumerate(x.get('options',[]),1):
            refs=opt['refs']
            m=refs[0]
            separate=len({(owners[z]['app'],shots[z].get('example','')) for z in refs})>1
            relation=''
            if len(refs)>1:
                if opt.get('relation')=='sequence':
                    relation=tr('同组步骤 · 按原图顺序','Same session · in order')
                elif separate:relation=tr('独立示例 · 分别查看','Separate examples')
                elif opt.get('relation')=='parallel':relation=tr('并列对比','Side by side')
            previews=opt.get('previews')
            if not previews:
                selected=([refs[0],refs[-1]] if opt.get('relation')=='sequence' else refs[:2])
                previews=[dict(img=z,caption=label[z]+' · '+shots[z].get('step',tr('原图','Original'))) for z in selected]
                if 'y' in opt or 'height' in opt:
                    previews[0]['box']=[0,opt.get('y',0),100,opt.get('height',100)]
            cls=' fullrow' if opt.get('wide') is True else ''
            b+=f'<div class="option{cls}" id="q{i}-o{j}"><div class="explain"><h4 data-id="{j:02}">'+h(opt['name'])+'</h4><p>'+h(opt['detail'])+'</p>'
            interaction=opt.get('interaction',{})
            b+='<dl>'
            b+=line(tr('用户场景','Situation'),interaction.get('context'))
            for title,key in [(tr('可选操作','Available actions'),'available'),(tr('执行动作','Action'),'action'),(tr('界面反馈','Feedback'),'feedback'),(tr('退出与恢复','Recovery'),'recovery')]:
                b+=line(title,interaction.get(key))
            if r.get('version') == 5:
                b+=line(tr('操作依据','Action evidence'),interaction.get('basis'))
            b+=line(tr('可能原因','Hypothesis'),opt['why'])
            if r.get('version') == 5:
                b+=line(tr('代价','Trade-off'),opt['cost'])
            b+='</dl>'
            more = tr('另一种解释与验证方法','Alternative and test') if r.get('version') == 5 else tr('设计取舍与验证','Trade-offs and tests')
            b+='<details class="why"><summary>'+more+'</summary><dl>'
            if r.get('version') != 5:
                b+=line(tr('操作依据','Action evidence'),interaction.get('basis'))+line(tr('代价','Cost'),opt['cost'])
            b+=line(tr('适用场景','Best fit'),opt['fit'])
            b+=line(tr('另一种解释','Alternative'),opt.get('alternative'))+line(tr('如何区分','How to tell'),opt.get('check'))
            b+=line(tr('支持原解释','Supports hypothesis'),opt.get('expected'))
            b+=line(tr('支持另一解释','Supports alternative'),opt.get('counter'))+'</dl></details>'
            groups={owners[z]['app']:owners[z] for z in refs}
            b+='<div class="proof">'+links(refs,len(groups)==1)
            for group in groups.values():
                if group.get('source_url'):b+=' '+provenance(group)
                elif len(groups)==1:b+=' '+h(group['app'])
            b+='</div></div>'+strip(previews,tr,'zooms',relation)+'</div>'
        if x.get('contrast'):
            c=x['contrast']
            b+='<p class="counter"><b>'+tr('另一种做法','Counterexample')+'</b>'+h(c['d'])+' '+links(c['refs'])+'</p>'
        if not x.get('options'):
            b+='<div class="proof">'+links(x['refs'])+'</div>'
            for c in x.get('focus',[]):
                b+=clip(c['img'],c.get('y',0),c.get('height',100))+'<small>'+h(c['caption'])+'</small>'

        if x.get('meaning'):b+='<p class="take"><strong>'+tr('对我们的启发','Implication')+'</strong>'+h(x['meaning'])+'</p>'
        if x.get('limit'):b+='<p class="note">'+h(x['limit'])+'</p>'
        b+='</article>'
    b+='</section>'+start(3)
    b+='<p class="note">'+h(r.get('flow_note',tr('按产品整理可核实的步骤。点图放大，用左右方向键查看同一示例内的截图。','Open a screen and use the arrow keys to navigate within one example.')))+'</p>'
    if panels:
        b+=f'<details class="evidence"><summary>{tr("查看截图索引","Screen index")} · {len(t["rows"])}</summary>'+index+'</details>'
    classes='withpanels' if panels else ''
    for a in r['apps']:
        b+='<article class="flow"><h3>'+h(a['app'])+'</h3><p>'+h(a['sum'])+'</p>'
        b+='<details class="record"><summary>'+tr('任务与未拍到的步骤','Task and gaps')+'</summary><dl>'+line(tr('用户任务','Task'),a.get('task'))+line(tr('未拍到','Missing'),a.get('gap'))+'</dl></details><div class="origin">'+src(a)+'</div>'+('<div class="roll wide">' if a.get('source_url') else '<div class="roll">')
        for s in a['shots']:
            m=s['img']
            group=h(s.get('example',''))
            b+=f'<figure id="{m}" data-group="{group}"><a class="ref" href="#{m}"><img src="{data(m,s.get("mask",[]))}" alt="{h(label[m])}"></a><figcaption><b>{tr("图","Fig.")} {label[m].split()[-1]}　{h(s.get("step",a["app"]))}</b>{h(s.get("change") or s.get("z",""))}<q>{h(s["o"])}</q></figcaption></figure>'
        b+='</div></article>'
    b+='</section><footer><a href="#top">'+tr('回到开头','Back to top')+' ↑</a></footer></main></div>'
    dialog='<dialog aria-labelledby="caption"><div class="tools"><b id="caption"></b><button id="prev" aria-label="'+tr('上一张','Previous')+'">←</button><button id="next" aria-label="'+tr('下一张','Next')+'">→</button><button id="zoom">'+tr('放大','Zoom')+'</button><button id="close">'+tr('关闭','Close')+'</button></div><div class="photo"></div></dialog>'
    return f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{browser_title}</title><style>{asset("layout.css")}\n{asset("reading.css")}</style></head><body class="{classes}">{b}{dialog}<script>{asset("viewer.js")}</script></body></html>'
