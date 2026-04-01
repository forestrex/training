#!/usr/bin/env python3
"""
Build the complete DevOps tutorial website.
Integrates: 11 volumes (overview + 10 subject areas) + K8S (12 lessons) + 100-day stories
"""
import json, re, os, sys, html as html_mod, importlib.util

BASE = '/workspace/training'
OUT  = os.path.join(BASE, 'index.html')

# ─── Volume definitions (order matters) ───
VOL_ORDER = ['overview','linux','network','git','docker','k8s','cicd','iac','cloud','observe','security','sre']
VOL_META = {
    'overview': {'title':'总章：DevOps 全景','icon':'&#9776;','accent':'#38bdf8'},
    'linux':    {'title':'第一篇：Linux 基础','icon':'&#9000;','accent':'#fbbf24'},
    'network':  {'title':'第二篇：网络基础','icon':'&#9729;','accent':'#38bdf8'},
    'git':      {'title':'第三篇：Git 版本控制','icon':'&#9733;','accent':'#fb923c'},
    'docker':   {'title':'第四篇：Docker 容器','icon':'&#9638;','accent':'#818cf8'},
    'k8s':      {'title':'第五篇：Kubernetes','icon':'&#9881;','accent':'#326ce5'},
    'cicd':     {'title':'第六篇：CI/CD 流水线','icon':'&#9654;','accent':'#4ade80'},
    'iac':      {'title':'第七篇：基础设施即代码','icon':'&#9998;','accent':'#a78bfa'},
    'cloud':    {'title':'第八篇：云平台','icon':'&#9729;','accent':'#fb923c'},
    'observe':  {'title':'第九篇：可观测性','icon':'&#9737;','accent':'#2dd4bf'},
    'security': {'title':'第十篇：DevSecOps','icon':'&#9888;','accent':'#f87171'},
    'sre':      {'title':'第十一篇：SRE 运维','icon':'&#9878;','accent':'#fbbf24'},
}

# ─── Load JSON volumes ───
def load_json(path):
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

def load_days():
    all_days = []
    for fname in ['days_1_25.py','days_26_50.py','days_51_75.py','days_76_100.py']:
        path = os.path.join(BASE, fname)
        if not os.path.exists(path): continue
        spec = importlib.util.spec_from_file_location('mod', path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        all_days.extend(mod.DAYS)
    return sorted(all_days, key=lambda d: d['day'])

def esc(s):
    return html_mod.escape(str(s)) if s else ''

# ─── Phase defs for 100-day stories ───
PHASES = [
    {"name":"初入职场","range":(1,15),"color":"#38bdf8"},
    {"name":"首次部署","range":(16,30),"color":"#818cf8"},
    {"name":"生产上线","range":(31,45),"color":"#4ade80"},
    {"name":"成长阵痛","range":(46,50),"color":"#fb923c"},
    {"name":"安全风暴","range":(51,65),"color":"#f87171"},
    {"name":"团队扩展","range":(66,75),"color":"#a78bfa"},
    {"name":"生产卓越","range":(76,90),"color":"#2dd4bf"},
    {"name":"架构师之路","range":(91,100),"color":"#fbbf24"},
]

def get_phase(d):
    for p in PHASES:
        if p['range'][0] <= d <= p['range'][1]: return p
    return PHASES[-1]

# ─── Build volume HTML ───
def build_volume_page(vid, data, idx):
    meta = VOL_META[vid]
    title = data.get('title', meta['title'])
    subtitle = data.get('subtitle', '')
    accent = data.get('accent', meta['accent'])
    html_content = data.get('html', '')
    bridge_in = data.get('bridge_in', '')
    bridge_out = data.get('bridge_out', '')
    quiz = data.get('quiz', [])

    bridge_in_html = f'<div class="callout" style="border-color:{accent};background:rgba(56,189,248,.06)"><strong>承上：</strong>{esc(bridge_in)}</div>' if bridge_in else ''
    bridge_out_html = f'<div class="callout tip"><strong>启下：</strong>{esc(bridge_out)}</div>' if bridge_out else ''

    prev_btn = f'<button class="nav-btn" onclick="goVolume(\'{VOL_ORDER[idx-1]}\')">&larr; {VOL_META[VOL_ORDER[idx-1]]["title"]}</button>' if idx > 0 else '<span></span>'
    next_btn = f'<button class="nav-btn primary" onclick="goVolume(\'{VOL_ORDER[idx+1]}\')">{VOL_META[VOL_ORDER[idx+1]]["title"]} &rarr;</button>' if idx < len(VOL_ORDER)-1 else '<span></span>'

    return f'''
<div class="volume-page" id="vol-{vid}" style="display:none;">
  <div style="display:flex;align-items:center;gap:12px;margin-bottom:4px;">
    <span style="display:inline-block;width:36px;height:36px;border-radius:8px;background:{accent};color:var(--bg);font-size:18px;font-weight:800;display:flex;align-items:center;justify-content:center;">{idx if vid != 'overview' else '~'}</span>
    <span style="font-size:13px;color:{accent};font-weight:600;">{esc(subtitle)}</span>
  </div>
  <h2 style="font-size:28px;margin-bottom:20px;color:var(--text);">{esc(title)}</h2>
  {bridge_in_html}
  {html_content}
  {bridge_out_html}
  <div class="quiz-section" id="quiz-vol-{vid}">
    <h3>本篇测验</h3>
    <div id="quiz-container-vol-{vid}"></div>
    <button class="quiz-btn" id="quiz-submit-vol-{vid}" onclick="submitVolQuiz('{vid}')" disabled>提交答案</button>
    <div class="quiz-result" id="quiz-result-vol-{vid}"></div>
  </div>
  <div class="nav-buttons">
    {prev_btn}
    {next_btn}
  </div>
</div>'''

# ─── Build 100-day story cards ───
def build_day_cards(all_days):
    cards = []
    for d in all_days:
        ph = get_phase(d['day'])
        code_html = f'<pre><code>{esc(d.get("code",""))}</code></pre>' if d.get('code','').strip() else ''
        prev_b = f'<button class="day-nav-btn" onclick="goDay({d["day"]-1})">&larr; Day {d["day"]-1}</button>' if d['day']>1 else '<span></span>'
        next_b = f'<button class="day-nav-btn" onclick="goDay({d["day"]+1})">Day {d["day"]+1} &rarr;</button>' if d['day']<100 else '<span></span>'
        cards.append(f'''
<div class="day-card" id="day-{d['day']}" style="display:none;">
  <div class="day-header"><span class="day-badge" style="background:{ph['color']}">Day {d['day']}</span><span class="phase-tag" style="color:{ph['color']}">{esc(ph['name'])}</span></div>
  <h2 class="day-title">{esc(d['title'])}</h2>
  <div class="story-section"><div class="section-label">今日故事</div><div class="story-text">{esc(d['story'])}</div></div>
  <div class="concept-section"><div class="section-label">知识点：{esc(d['concept'])}</div><div class="concept-text">{esc(d['detail'])}</div>{code_html}</div>
  <div class="exercise-section"><div class="section-label">今日练习</div><div class="exercise-text">{esc(d['exercise'])}</div></div>
  <div class="takeaway-section"><strong>一句话记住：</strong>{esc(d['takeaway'])}</div>
  <div class="day-nav">{prev_b}<button class="day-nav-btn complete-btn" onclick="completeDay({d['day']})">完成今日学习</button>{next_b}</div>
</div>''')
    return '\n'.join(cards)

def build_phase_timeline(all_days):
    parts = []
    for p in PHASES:
        items = ''.join(f'<div class="timeline-day" id="tl-{d["day"]}" onclick="goDay({d["day"]})" title="Day {d["day"]}: {esc(d["title"])}">{d["day"]}</div>' for d in all_days if p['range'][0]<=d['day']<=p['range'][1])
        parts.append(f'<div class="phase-group"><div class="phase-header" style="color:{p["color"]}">{p["name"]} ({p["range"][0]}-{p["range"][1]})</div><div class="timeline-days">{items}</div></div>')
    return '\n'.join(parts)

def quiz_js(vol_quizzes):
    """Generate JS object for all volume quizzes using JSON for safety."""
    import json as _json
    # Use JSON.parse in JS to avoid any quote escaping issues
    safe_data = {}
    for vid, qs in vol_quizzes.items():
        safe_data[vid] = qs
    return 'JSON.parse(' + _json.dumps(_json.dumps(safe_data, ensure_ascii=False)) + ')'

def main():
    print("=== DevOps Full Tutorial Builder ===\n")

    # Load all volume JSON files
    vol_files = {
        'vol_overview_linux_network.json': ['overview','linux','network'],
        'vol_git_docker.json': ['git','docker'],
        'vol_cicd_iac.json': ['cicd','iac'],
        'vol_cloud_observe.json': ['cloud','observe'],
        'vol_security_sre.json': ['security','sre'],
    }

    volumes = {}
    vol_quizzes = {}
    for fname, vids in vol_files.items():
        path = os.path.join(BASE, fname)
        if os.path.exists(path):
            data = load_json(path)
            for vid in vids:
                if vid in data:
                    volumes[vid] = data[vid]
                    vol_quizzes[vid] = data[vid].get('quiz', [])
                    print(f"  Loaded {vid} from {fname} ({len(data[vid].get('html',''))} chars)")
                else:
                    print(f"  WARNING: {vid} not found in {fname}")
        else:
            print(f"  WARNING: {fname} not found")

    # K8S volume is a pointer to existing content
    volumes['k8s'] = {
        'title': '第五篇：Kubernetes',
        'subtitle': '容器编排的事实标准',
        'accent': '#326ce5',
        'bridge_in': '你已经掌握了 Docker 容器化，但单机的 Docker 无法应对多机器、大规模的容器管理。Kubernetes 是容器编排的事实标准，是 DevOps 工程师最核心的技能之一。',
        'bridge_out': '掌握了 K8S 之后，下一步是把从代码到部署的整个过程自动化 — 这就是 CI/CD 流水线。',
        'html': '<div class="callout tip"><strong>本篇已有完整教程！</strong>请切换到「系统课程」或「100天故事」模式查看 Kubernetes 的详细教学内容。</div><h3>K8S 教程概览（12课 + 100天故事）</h3><p>系统课程覆盖：</p><table><tr><th>课程</th><th>内容</th></tr><tr><td>第1-3课</td><td>K8S概念、Pod/Node/Cluster、Deployment/Service/Namespace</td></tr><tr><td>第4-6课</td><td>YAML实战、网络与服务发现、存储与配置管理</td></tr><tr><td>第7-9课</td><td>工作负载进阶、弹性伸缩、RBAC与安全</td></tr><tr><td>第10-12课</td><td>Helm包管理、监控与日志、CI/CD与GitOps</td></tr></table><p>100天故事教学跟随主角小明，从入职第一天到成为K8S架构师的完整成长历程。</p>',
        'quiz': [],
    }
    vol_quizzes['k8s'] = []

    # Load 100-day stories
    print("\nLoading 100-day stories...")
    all_days = load_days()
    print(f"  {len(all_days)} days loaded")

    # Load K8S lessons from standalone files (rebuilt independently)
    print("Loading K8S lesson HTML from standalone files...")
    k8s_lessons_path = os.path.join(BASE, 'k8s_lessons.html')
    k8s_script_path = os.path.join(BASE, 'k8s_script.js')
    
    existing_lessons = ''
    existing_script = ''
    
    if os.path.exists(k8s_lessons_path):
        with open(k8s_lessons_path, 'r', encoding='utf-8') as f:
            existing_lessons = f.read()
        print(f"  K8S lessons: {len(existing_lessons):,} chars")
    else:
        print("  WARNING: k8s_lessons.html not found!")
        
    if os.path.exists(k8s_script_path):
        with open(k8s_script_path, 'r', encoding='utf-8') as f:
            existing_script = f.read()
        print(f"  K8S script: {len(existing_script):,} chars")

    # Build volume pages
    volume_pages = []
    for i, vid in enumerate(VOL_ORDER):
        if vid in volumes:
            volume_pages.append(build_volume_page(vid, volumes[vid], i))

    # Build volume sidebar nav
    vol_nav_items = []
    for i, vid in enumerate(VOL_ORDER):
        meta = VOL_META[vid]
        vol_nav_items.append(f'<div class="nav-item vol-nav" id="vnav-{vid}" onclick="goVolume(\'{vid}\')"><span class="nav-num" style="background:{meta["accent"]};color:var(--bg);">{i if vid != "overview" else "~"}</span><span>{meta["title"]}</span></div>')

    # Build day cards
    day_cards_html = build_day_cards(all_days)
    phase_timeline_html = build_phase_timeline(all_days)

    # Build quiz JS
    vol_quiz_js_str = quiz_js(vol_quizzes)

    # ─── ASSEMBLE FINAL HTML ───
    print("\nAssembling final HTML...")

    final_html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>DevOps 全栈学习教程</title>
<style>
/* ============ CSS Reset & Variables ============ */
*, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
:root {{
  --bg: #0f172a; --bg2: #1e293b; --bg3: #334155;
  --text: #e2e8f0; --text2: #94a3b8; --accent: #38bdf8;
  --accent2: #818cf8; --green: #4ade80; --red: #f87171;
  --orange: #fb923c; --radius: 12px;
}}
html {{ scroll-behavior: smooth; }}
body {{ font-family: 'Segoe UI', system-ui, -apple-system, sans-serif; background: var(--bg); color: var(--text); line-height: 1.7; }}
a {{ color: var(--accent); text-decoration: none; }}
.app {{ display: flex; min-height: 100vh; }}
.sidebar {{ width: 280px; min-height: 100vh; background: var(--bg2); border-right: 1px solid var(--bg3); padding: 24px 0; position: fixed; left: 0; top: 0; bottom: 0; overflow-y: auto; z-index: 100; transition: transform .3s; }}
.sidebar-header {{ padding: 0 20px 20px; border-bottom: 1px solid var(--bg3); margin-bottom: 8px; }}
.sidebar-header h1 {{ font-size: 20px; color: var(--accent); }}
.sidebar-header p {{ font-size: 12px; color: var(--text2); margin-top: 4px; }}
.nav-item {{ display: flex; align-items: center; gap: 10px; padding: 10px 20px; cursor: pointer; transition: background .2s; font-size: 14px; color: var(--text2); }}
.nav-item:hover {{ background: var(--bg3); }}
.nav-item.active {{ background: var(--bg3); color: var(--accent); border-left: 3px solid var(--accent); }}
.nav-item .nav-num {{ width: 24px; height: 24px; border-radius: 50%; background: var(--bg3); display: flex; align-items: center; justify-content: center; font-size: 12px; font-weight: 700; flex-shrink: 0; }}
.nav-item.active .nav-num {{ background: var(--accent); color: var(--bg); }}
.nav-item.done .nav-num {{ background: var(--green); color: var(--bg); }}
.progress-bar-container {{ padding: 16px 20px; border-top: 1px solid var(--bg3); margin-top: 8px; }}
.progress-bar {{ height: 6px; background: var(--bg3); border-radius: 3px; overflow: hidden; }}
.progress-bar-fill {{ height: 100%; background: linear-gradient(90deg, var(--accent), var(--accent2)); border-radius: 3px; transition: width .5s; }}
.progress-text {{ font-size: 12px; color: var(--text2); margin-top: 6px; }}
.main {{ margin-left: 280px; flex: 1; padding: 40px; max-width: 900px; }}
.lesson {{ display: none; }}
.lesson.active {{ display: block; animation: fadeIn .4s ease; }}
.lesson h2 {{ font-size: 28px; margin-bottom: 8px; color: var(--accent); }}
.lesson h3 {{ font-size: 20px; margin: 32px 0 12px; color: var(--accent2); border-bottom: 1px solid var(--bg3); padding-bottom: 8px; }}
.lesson h4 {{ font-size: 16px; margin: 20px 0 8px; color: var(--orange); }}
.lesson p {{ margin-bottom: 14px; }}
.lesson ul, .lesson ol {{ margin: 0 0 14px 20px; }}
.lesson li {{ margin-bottom: 6px; }}
pre {{ background: #0d1117; border: 1px solid var(--bg3); border-radius: var(--radius); padding: 16px; margin: 12px 0 20px; overflow-x: auto; font-size: 13px; line-height: 1.6; }}
code {{ font-family: 'Fira Code', 'Cascadia Code', 'Consolas', monospace; }}
p code, li code {{ background: var(--bg3); padding: 2px 6px; border-radius: 4px; font-size: 13px; }}
table {{ width: 100%; border-collapse: collapse; margin: 12px 0 20px; }}
th, td {{ padding: 10px 14px; text-align: left; border: 1px solid var(--bg3); font-size: 14px; }}
th {{ background: var(--bg3); color: var(--accent); font-weight: 600; }}
tr:hover {{ background: rgba(56, 189, 248, .05); }}
.diagram {{ background: #0d1117; border: 1px solid var(--bg3); border-radius: var(--radius); padding: 20px; margin: 12px 0 20px; overflow-x: auto; font-family: 'Fira Code', monospace; font-size: 13px; line-height: 1.5; white-space: pre; color: var(--text2); }}
.diagram .hl {{ color: var(--accent); }}
.diagram .hl2 {{ color: var(--green); }}
.diagram .hl3 {{ color: var(--orange); }}
.callout {{ border-left: 4px solid var(--accent); background: rgba(56,189,248,.08); padding: 14px 18px; border-radius: 0 var(--radius) var(--radius) 0; margin: 16px 0; font-size: 14px; }}
.callout.tip {{ border-color: var(--green); background: rgba(74,222,128,.08); }}
.callout.warn {{ border-color: var(--orange); background: rgba(251,146,60,.08); }}
.callout strong {{ color: var(--accent); }}
.callout.tip strong {{ color: var(--green); }}
.callout.warn strong {{ color: var(--orange); }}
.quiz-section {{ margin: 32px 0; }}
.quiz-section h3 {{ color: var(--green); }}
.quiz-card {{ background: var(--bg2); border: 1px solid var(--bg3); border-radius: var(--radius); padding: 20px; margin: 16px 0; }}
.quiz-card .q-title {{ font-weight: 600; margin-bottom: 14px; font-size: 15px; }}
.quiz-card .q-num {{ color: var(--accent); }}
.quiz-option {{ display: flex; align-items: center; gap: 10px; padding: 10px 14px; border: 1px solid var(--bg3); border-radius: 8px; margin: 6px 0; cursor: pointer; transition: all .2s; font-size: 14px; }}
.quiz-option:hover {{ border-color: var(--accent); background: rgba(56,189,248,.05); }}
.quiz-option.selected {{ border-color: var(--accent); background: rgba(56,189,248,.1); }}
.quiz-option.correct {{ border-color: var(--green); background: rgba(74,222,128,.1); color: var(--green); }}
.quiz-option.wrong {{ border-color: var(--red); background: rgba(248,113,113,.1); color: var(--red); }}
.quiz-option .radio {{ width: 18px; height: 18px; border-radius: 50%; border: 2px solid var(--bg3); flex-shrink: 0; display: flex; align-items: center; justify-content: center; }}
.quiz-option.selected .radio {{ border-color: var(--accent); }}
.quiz-option.selected .radio::after {{ content: ''; width: 8px; height: 8px; border-radius: 50%; background: var(--accent); }}
.quiz-option.correct .radio {{ border-color: var(--green); }}
.quiz-option.correct .radio::after {{ content: ''; width: 8px; height: 8px; border-radius: 50%; background: var(--green); }}
.quiz-explain {{ display: none; margin-top: 12px; padding: 12px; background: rgba(74,222,128,.05); border-radius: 8px; font-size: 13px; color: var(--text2); border: 1px solid rgba(74,222,128,.2); }}
.quiz-explain.show {{ display: block; }}
.quiz-btn {{ display: inline-block; margin-top: 10px; padding: 8px 20px; background: var(--accent); color: var(--bg); border: none; border-radius: 8px; font-size: 14px; font-weight: 600; cursor: pointer; }}
.quiz-btn:disabled {{ opacity: .4; cursor: not-allowed; }}
.quiz-result {{ display: none; padding: 16px; border-radius: var(--radius); margin-top: 16px; font-weight: 600; font-size: 16px; text-align: center; }}
.quiz-result.show {{ display: block; }}
.sim-panel {{ background: #0d1117; border: 1px solid var(--bg3); border-radius: var(--radius); padding: 20px; margin: 20px 0; }}
.sim-panel .sim-title {{ color: var(--green); font-weight: 600; margin-bottom: 12px; }}
.terminal {{ background: #000; border-radius: 8px; padding: 14px; font-family: 'Fira Code', monospace; font-size: 13px; line-height: 1.6; max-height: 350px; overflow-y: auto; }}
.terminal .prompt {{ color: var(--green); }}
.terminal .cmd {{ color: #fff; }}
.terminal .output {{ color: var(--text2); }}
.sim-controls {{ display: flex; gap: 8px; margin-top: 12px; flex-wrap: wrap; }}
.sim-btn {{ padding: 6px 14px; background: var(--bg3); color: var(--text); border: 1px solid var(--bg3); border-radius: 6px; font-size: 13px; cursor: pointer; font-family: 'Fira Code', monospace; transition: all .2s; }}
.sim-btn:hover {{ border-color: var(--accent); color: var(--accent); }}
.sim-btn.active {{ border-color: var(--green); color: var(--green); }}
.nav-buttons {{ display: flex; justify-content: space-between; margin-top: 48px; padding-top: 24px; border-top: 1px solid var(--bg3); }}
.nav-btn {{ padding: 10px 24px; border-radius: 8px; font-size: 14px; font-weight: 600; cursor: pointer; border: 1px solid var(--bg3); background: var(--bg2); color: var(--text); transition: all .2s; }}
.nav-btn:hover {{ border-color: var(--accent); color: var(--accent); }}
.nav-btn.primary {{ background: var(--accent); color: var(--bg); border-color: var(--accent); }}
.nav-btn.primary:hover {{ opacity: .85; }}
.arch-interactive {{ margin: 20px 0; }}
.arch-node {{ display: inline-block; padding: 8px 16px; margin: 4px; border-radius: 8px; border: 2px solid var(--bg3); cursor: pointer; transition: all .3s; font-size: 13px; }}
.arch-node:hover, .arch-node.highlight {{ border-color: var(--accent); background: rgba(56,189,248,.1); color: var(--accent); }}
.arch-desc {{ padding: 12px 16px; background: var(--bg2); border-radius: 8px; margin-top: 8px; font-size: 13px; color: var(--text2); display: none; border: 1px solid var(--bg3); }}
.arch-desc.show {{ display: block; }}
.score-badge {{ display: inline-block; background: var(--green); color: var(--bg); padding: 2px 10px; border-radius: 12px; font-size: 13px; font-weight: 700; }}
.menu-toggle {{ display: none; position: fixed; top: 12px; left: 12px; z-index: 200; width: 40px; height: 40px; border-radius: 8px; background: var(--bg2); border: 1px solid var(--bg3); color: var(--text); font-size: 20px; cursor: pointer; align-items: center; justify-content: center; }}
@media (max-width: 768px) {{ .sidebar {{ transform: translateX(-100%); }} .sidebar.open {{ transform: translateX(0); }} .main {{ margin-left: 0; padding: 20px; padding-top: 60px; }} .menu-toggle {{ display: flex; }} }}
@keyframes fadeIn {{ from {{ opacity: 0; transform: translateY(10px); }} to {{ opacity: 1; transform: translateY(0); }} }}

/* ============ Mode Switcher (3 modes) ============ */
.mode-switcher {{ display:flex; padding:6px; margin:0 12px 8px; background:var(--bg); border-radius:8px; gap:3px; }}
.mode-btn {{ flex:1; padding:7px 0; text-align:center; border-radius:6px; cursor:pointer; font-size:12px; font-weight:600; color:var(--text2); transition:all .2s; border:none; background:none; white-space:nowrap; }}
.mode-btn.active {{ background:var(--accent); color:var(--bg); }}
.mode-btn:hover:not(.active) {{ color:var(--text); }}

/* Volume pages */
.volume-page h2 {{ color: var(--text); }}
.volume-page h3 {{ color: var(--accent2); border-bottom:1px solid var(--bg3); padding-bottom:8px; margin:28px 0 12px; }}
.volume-page h4 {{ color: var(--orange); margin:18px 0 8px; }}

/* Nav sections */
.nav-section {{ padding:8px 20px 4px; font-size:11px; color:var(--accent2); text-transform:uppercase; letter-spacing:1px; margin-top:8px; border-top:1px solid var(--bg3); }}

/* 100-day story styles */
.phase-group {{ margin-bottom:12px; }}
.phase-header {{ font-size:11px; font-weight:700; padding:6px 20px; letter-spacing:.5px; }}
.timeline-days {{ display:flex; flex-wrap:wrap; gap:3px; padding:4px 20px; }}
.timeline-day {{ width:26px; height:26px; border-radius:5px; display:flex; align-items:center; justify-content:center; font-size:10px; background:var(--bg3); color:var(--text2); cursor:pointer; transition:all .2s; font-weight:600; }}
.timeline-day:hover {{ background:var(--accent); color:var(--bg); }}
.timeline-day.current {{ background:var(--accent); color:var(--bg); }}
.timeline-day.done {{ background:var(--green); color:var(--bg); }}

.day-card {{ max-width:760px; }}
.day-header {{ display:flex; align-items:center; gap:12px; margin-bottom:8px; }}
.day-badge {{ display:inline-block; padding:4px 14px; border-radius:20px; font-size:13px; font-weight:700; color:var(--bg); }}
.phase-tag {{ font-size:13px; font-weight:600; }}
.day-title {{ font-size:26px; margin-bottom:24px; color:var(--text); }}
.section-label {{ font-size:12px; font-weight:700; text-transform:uppercase; letter-spacing:1px; color:var(--accent); margin-bottom:8px; padding-bottom:4px; border-bottom:1px solid var(--bg3); }}
.story-section {{ background:var(--bg2); border-radius:var(--radius); padding:20px; margin-bottom:20px; border-left:3px solid var(--accent2); }}
.story-text {{ font-size:15px; line-height:1.9; white-space:pre-line; }}
.concept-section {{ background:var(--bg2); border-radius:var(--radius); padding:20px; margin-bottom:20px; border-left:3px solid var(--green); }}
.concept-text {{ font-size:14px; line-height:1.8; white-space:pre-line; }}
.exercise-section {{ background:rgba(251,146,60,.08); border-radius:var(--radius); padding:16px 20px; margin-bottom:20px; border-left:3px solid var(--orange); }}
.takeaway-section {{ background:rgba(56,189,248,.08); border-radius:var(--radius); padding:14px 20px; margin-bottom:24px; font-size:15px; border-left:3px solid var(--accent); }}
.day-nav {{ display:flex; justify-content:space-between; align-items:center; margin-top:32px; padding-top:20px; border-top:1px solid var(--bg3); gap:8px; }}
.day-nav-btn {{ padding:10px 20px; border-radius:8px; font-size:14px; font-weight:600; cursor:pointer; border:1px solid var(--bg3); background:var(--bg2); color:var(--text); transition:all .2s; }}
.day-nav-btn:hover {{ border-color:var(--accent); color:var(--accent); }}
.complete-btn {{ background:var(--green); color:var(--bg); border-color:var(--green); }}
.complete-btn:hover {{ opacity:.85; color:var(--bg); }}
.complete-btn.completed {{ background:var(--bg3); color:var(--green); border-color:var(--green); }}
.story-welcome {{ text-align:center; padding:60px 20px; }}
.story-welcome h2 {{ font-size:28px; color:var(--accent); margin-bottom:12px; }}
.start-btn {{ display:inline-block; padding:14px 40px; background:linear-gradient(135deg,var(--accent),var(--accent2)); color:var(--bg); border:none; border-radius:12px; font-size:16px; font-weight:700; cursor:pointer; transition:transform .2s; }}
.start-btn:hover {{ transform:translateY(-2px); }}
.streak-box {{ padding:12px 20px; margin:8px 12px; background:var(--bg); border-radius:8px; text-align:center; }}
.streak-num {{ font-size:28px; font-weight:800; color:var(--green); }}
.streak-label {{ font-size:11px; color:var(--text2); }}
</style>
</head>
<body>
<button class="menu-toggle" onclick="toggleSidebar()">&#9776;</button>
<div class="app">
<nav class="sidebar" id="sidebar">
  <div class="sidebar-header">
    <h1>DevOps 全栈教程</h1>
    <p>从 Linux 到 SRE 的完整学习路径</p>
  </div>
  <div class="mode-switcher">
    <button class="mode-btn active" id="mode-vol" onclick="switchMode('volumes')">全栈教程</button>
    <button class="mode-btn" id="mode-k8s" onclick="switchMode('k8s')">K8S 课程</button>
    <button class="mode-btn" id="mode-story" onclick="switchMode('stories')">100天故事</button>
  </div>

  <!-- Volumes sidebar -->
  <div id="vol-sidebar">
    {''.join(vol_nav_items)}
    <div class="progress-bar-container">
      <div class="progress-bar"><div class="progress-bar-fill" id="vol-progress-fill" style="width:0%"></div></div>
      <div class="progress-text" id="vol-progress-text">学习进度 0/{len(VOL_ORDER)}</div>
    </div>
  </div>

  <!-- K8S sidebar -->
  <div id="k8s-sidebar" style="display:none;">
    <div id="nav-list"></div>
    <div class="progress-bar-container">
      <div class="progress-bar"><div class="progress-bar-fill" id="progress-fill" style="width:0%"></div></div>
      <div class="progress-text" id="progress-text">学习进度 0/12</div>
    </div>
    <div style="padding:16px 20px;font-size:12px;color:var(--text2);border-top:1px solid var(--bg3);margin-top:8px;">
      总得分: <span class="score-badge" id="total-score">0</span> / <span id="total-questions">0</span>
    </div>
  </div>

  <!-- Stories sidebar -->
  <div id="story-sidebar" style="display:none;">
    <div class="streak-box">
      <div class="streak-num" id="streak-count">0</div>
      <div class="streak-label">已完成天数 / 100</div>
      <div class="progress-bar" style="margin-top:8px;"><div class="progress-bar-fill" id="story-progress" style="width:0%"></div></div>
    </div>
    {phase_timeline_html}
  </div>
</nav>

<div class="main" id="main-content">
  <!-- Volumes container -->
  <div id="vol-container">
    {''.join(volume_pages)}
  </div>

  <!-- K8S lessons container -->
  <div id="k8s-container" style="display:none;">
    {existing_lessons}
  </div>

  <!-- Stories container -->
  <div id="stories-container" style="display:none;">
    <div class="story-welcome" id="story-welcome">
      <h2>100 天 K8S 之旅</h2>
      <p>跟随小明从入职第一天到成为 K8S 架构师，每天一个故事，循序渐进掌握 Kubernetes。</p>
      <button class="start-btn" onclick="startStory()">开始第 1 天</button>
    </div>
    {day_cards_html}
  </div>
</div>
</div>

<script>
// ==================== EXISTING K8S LESSON ENGINE ====================
{existing_script}

// ==================== MODE SWITCHING ====================
let currentMode = 'volumes';
function switchMode(mode) {{
  currentMode = mode;
  document.getElementById('mode-vol').classList.toggle('active', mode==='volumes');
  document.getElementById('mode-k8s').classList.toggle('active', mode==='k8s');
  document.getElementById('mode-story').classList.toggle('active', mode==='stories');
  document.getElementById('vol-sidebar').style.display = mode==='volumes' ? '' : 'none';
  document.getElementById('k8s-sidebar').style.display = mode==='k8s' ? '' : 'none';
  document.getElementById('story-sidebar').style.display = mode==='stories' ? '' : 'none';
  document.getElementById('vol-container').style.display = mode==='volumes' ? '' : 'none';
  document.getElementById('k8s-container').style.display = mode==='k8s' ? '' : 'none';
  document.getElementById('stories-container').style.display = mode==='stories' ? '' : 'none';
  if (mode==='k8s') goToLesson(currentLesson);
  if (mode==='stories') updateStoryUI();
  if (mode==='volumes') {{ if (!currentVol) goVolume('overview'); }}
  closeSidebar();
}}

// ==================== VOLUME ENGINE ====================
let currentVol = '';
const volDone = JSON.parse(localStorage.getItem('devopsVolDone') || '{{}}');
const volQuizData = {vol_quiz_js_str};
const volQuizState = {{}};

// Init quiz states
Object.keys(volQuizData).forEach(vid => {{
  volQuizState[vid] = {{ answers: {{}}, submitted: false, score: 0 }};
}});

function goVolume(vid) {{
  currentVol = vid;
  document.querySelectorAll('.volume-page').forEach(p => p.style.display = 'none');
  const el = document.getElementById('vol-' + vid);
  if (el) el.style.display = 'block';
  document.querySelectorAll('.vol-nav').forEach(n => n.classList.remove('active'));
  const nav = document.getElementById('vnav-' + vid);
  if (nav) nav.classList.add('active');
  // Render quiz if not yet
  renderVolQuiz(vid);
  updateVolProgress();
  window.scrollTo({{top:0}});
  closeSidebar();
}}

function renderVolQuiz(vid) {{
  const container = document.getElementById('quiz-container-vol-' + vid);
  if (!container || container.innerHTML) return;
  const qs = volQuizData[vid];
  if (!qs || qs.length === 0) {{ container.parentElement.style.display = 'none'; return; }}
  container.innerHTML = qs.map((q, qi) =>
    `<div class="quiz-card"><div class="q-title"><span class="q-num">[${{qi+1}}/${{qs.length}}]</span> ${{q.q}}</div>${{q.opts.map((opt, oi) =>
      `<div class="quiz-option" id="vqopt-${{vid}}-${{qi}}-${{oi}}" onclick="selectVolOpt('${{vid}}',${{qi}},${{oi}})"><span class="radio"></span><span>${{opt}}</span></div>`
    ).join('')}}<div class="quiz-explain" id="vqexp-${{vid}}-${{qi}}">${{q.explain}}</div></div>`
  ).join('');
}}

function selectVolOpt(vid, qi, oi) {{
  if (volQuizState[vid].submitted) return;
  volQuizState[vid].answers[qi] = oi;
  const qs = volQuizData[vid];
  qs[qi].opts.forEach((_, j) => {{
    const el = document.getElementById(`vqopt-${{vid}}-${{qi}}-${{j}}`);
    el.classList.toggle('selected', j === oi);
  }});
  const allAnswered = Object.keys(volQuizState[vid].answers).length === qs.length;
  document.getElementById('quiz-submit-vol-' + vid).disabled = !allAnswered;
}}

function submitVolQuiz(vid) {{
  if (volQuizState[vid].submitted) return;
  volQuizState[vid].submitted = true;
  const qs = volQuizData[vid];
  let score = 0;
  qs.forEach((q, qi) => {{
    const userAns = volQuizState[vid].answers[qi];
    qs[qi].opts.forEach((_, oi) => {{
      const el = document.getElementById(`vqopt-${{vid}}-${{qi}}-${{oi}}`);
      if (oi === q.ans) el.classList.add('correct');
      else if (oi === userAns && userAns !== q.ans) el.classList.add('wrong');
    }});
    if (userAns === q.ans) score++;
    document.getElementById(`vqexp-${{vid}}-${{qi}}`).classList.add('show');
  }});
  volQuizState[vid].score = score;
  const r = document.getElementById('quiz-result-vol-' + vid);
  const pct = Math.round((score/qs.length)*100);
  r.textContent = pct===100 ? `满分 ${{score}}/${{qs.length}}！` : `${{score}}/${{qs.length}} — 再看看错题解析`;
  r.style.background = pct===100 ? 'rgba(74,222,128,.15)' : 'rgba(56,189,248,.15)';
  r.classList.add('show');
  document.getElementById('quiz-submit-vol-' + vid).disabled = true;
  volDone[vid] = true;
  localStorage.setItem('devopsVolDone', JSON.stringify(volDone));
  updateVolProgress();
}}

function updateVolProgress() {{
  const total = {len(VOL_ORDER)};
  const done = Object.keys(volDone).length;
  document.getElementById('vol-progress-fill').style.width = Math.round((done/total)*100) + '%';
  document.getElementById('vol-progress-text').textContent = `学习进度 ${{done}}/${{total}}`;
  Object.keys(volDone).forEach(vid => {{
    const el = document.getElementById('vnav-' + vid);
    if (el) el.classList.add('done');
  }});
}}

// ==================== 100-DAY STORY ENGINE ====================
const completedDays = JSON.parse(localStorage.getItem('k8s100days') || '{{}}');
let currentDay = 0;
function startStory() {{ for(let i=1;i<=100;i++){{ if(!completedDays[i]){{ goDay(i); return; }} }} goDay(1); }}
function goDay(n) {{
  if(n<1||n>100) return;
  currentDay = n;
  document.getElementById('story-welcome').style.display = 'none';
  document.querySelectorAll('.day-card').forEach(c => c.style.display='none');
  const card = document.getElementById('day-'+n);
  if(card) card.style.display='block';
  const btn = card ? card.querySelector('.complete-btn') : null;
  if(btn && completedDays[n]){{ btn.textContent='已完成'; btn.classList.add('completed'); }}
  updateStoryUI(); window.scrollTo({{top:0}}); closeSidebar();
}}
function completeDay(n) {{
  completedDays[n]=true; localStorage.setItem('k8s100days',JSON.stringify(completedDays));
  const card=document.getElementById('day-'+n);
  const btn=card?card.querySelector('.complete-btn'):null;
  if(btn){{btn.textContent='已完成';btn.classList.add('completed');}}
  updateStoryUI();
  if(n<100) setTimeout(()=>goDay(n+1),600);
}}
function updateStoryUI() {{
  const count=Object.keys(completedDays).length;
  document.getElementById('streak-count').textContent=count;
  document.getElementById('story-progress').style.width=count+'%';
  document.querySelectorAll('.timeline-day').forEach(el=>{{
    const d=parseInt(el.id.replace('tl-',''));
    el.classList.toggle('done',!!completedDays[d]);
    el.classList.toggle('current',d===currentDay);
  }});
}}

// ==================== INIT ====================
goVolume('overview');
updateVolProgress();
updateStoryUI();
</script>
</body>
</html>'''

    with open(OUT, 'w', encoding='utf-8') as f:
        f.write(final_html)

    print(f"\n=== BUILD COMPLETE ===")
    print(f"  Volumes: {len(volumes)}")
    print(f"  K8S Lessons: (existing 12)")
    print(f"  Story Days: {len(all_days)}")
    print(f"  File size: {len(final_html):,} chars ({len(final_html.encode('utf-8')):,} bytes)")
    print(f"  Output: {OUT}")

if __name__ == '__main__':
    main()
