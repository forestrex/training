#!/usr/bin/env python3
"""
Build the 100-day story-driven K8S tutorial website.
Combines the 12-lesson reference with 100 daily stories.
"""

import json, re, html as html_mod, sys, os

OUT = '/workspace/training/index.html'

# ─── Phase definitions ───
PHASES = [
    {"name": "初入职场",   "range": (1,15),   "color": "#38bdf8", "icon": "1"},
    {"name": "首次部署",   "range": (16,30),  "color": "#818cf8", "icon": "2"},
    {"name": "生产上线",   "range": (31,45),  "color": "#4ade80", "icon": "3"},
    {"name": "成长阵痛",   "range": (46,50),  "color": "#fb923c", "icon": "4"},
    {"name": "安全风暴",   "range": (51,65),  "color": "#f87171", "icon": "5"},
    {"name": "团队扩展",   "range": (66,75),  "color": "#a78bfa", "icon": "6"},
    {"name": "生产卓越",   "range": (76,90),  "color": "#2dd4bf", "icon": "7"},
    {"name": "架构师之路", "range": (91,100), "color": "#fbbf24", "icon": "8"},
]

def get_phase_for_day(d):
    for p in PHASES:
        if p["range"][0] <= d <= p["range"][1]:
            return p
    return PHASES[-1]

def esc(s):
    """Escape for safe HTML embedding."""
    return html_mod.escape(str(s)) if s else ''

def code_block(code_str):
    """Format code string into styled pre block."""
    if not code_str or not code_str.strip():
        return ''
    return f'<pre><code>{esc(code_str)}</code></pre>'

def load_days(path):
    """Import DAYS list from a python file."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("mod", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.DAYS

def build_day_card(d):
    """Generate HTML for a single day card."""
    phase = get_phase_for_day(d['day'])
    code_html = code_block(d.get('code', ''))
    return f'''
<div class="day-card" id="day-{d['day']}" data-day="{d['day']}" style="display:none;">
  <div class="day-header">
    <span class="day-badge" style="background:{phase['color']}">Day {d['day']}</span>
    <span class="phase-tag" style="color:{phase['color']}">{esc(phase['name'])}</span>
  </div>
  <h2 class="day-title">{esc(d['title'])}</h2>

  <div class="story-section">
    <div class="section-label">今日故事</div>
    <div class="story-text">{esc(d['story'])}</div>
  </div>

  <div class="concept-section">
    <div class="section-label">知识点：{esc(d['concept'])}</div>
    <div class="concept-text">{esc(d['detail'])}</div>
    {code_html}
  </div>

  <div class="exercise-section">
    <div class="section-label">今日练习</div>
    <div class="exercise-text">{esc(d['exercise'])}</div>
  </div>

  <div class="takeaway-section">
    <strong>一句话记住：</strong>{esc(d['takeaway'])}
  </div>

  <div class="day-nav">
    {'<button class="day-nav-btn" onclick="goDay(' + str(d["day"]-1) + ')">&larr; Day ' + str(d["day"]-1) + '</button>' if d['day'] > 1 else '<span></span>'}
    <button class="day-nav-btn complete-btn" onclick="completeDay({d['day']})">完成今日学习</button>
    {'<button class="day-nav-btn" onclick="goDay(' + str(d["day"]+1) + ')">Day ' + str(d["day"]+1) + ' &rarr;</button>' if d['day'] < 100 else '<span></span>'}
  </div>
</div>'''

def build_full_html(all_days, existing_html):
    """Build the complete HTML with both lessons and 100-day stories."""

    # Read existing lesson content (keep lessons 1-12 intact)
    # We'll add a mode switcher: "系统课程" vs "100天故事"

    # Extract the style block from existing HTML
    style_match = re.search(r'<style>(.*?)</style>', existing_html, re.DOTALL)
    existing_style = style_match.group(1) if style_match else ''

    # Extract existing lesson HTML (between <div class="main"> and </div><!-- main -->)
    lessons_match = re.search(
        r'(<!-- ================= LESSON 1 =================.*?)(?=</div><!-- main -->)',
        existing_html, re.DOTALL
    )
    existing_lessons_html = lessons_match.group(1) if lessons_match else ''

    # Extract the script block
    script_match = re.search(r'<script>(.*?)</script>', existing_html, re.DOTALL)
    existing_script = script_match.group(1) if script_match else ''

    # Build day cards
    day_cards = '\n'.join(build_day_card(d) for d in sorted(all_days, key=lambda x: x['day']))

    # Build phase timeline for sidebar
    phase_timeline = ''
    for p in PHASES:
        day_items = ''
        for d in sorted(all_days, key=lambda x: x['day']):
            if p['range'][0] <= d['day'] <= p['range'][1]:
                day_items += f'<div class="timeline-day" id="tl-{d["day"]}" onclick="goDay({d["day"]})" title="Day {d["day"]}: {esc(d["title"])}">{d["day"]}</div>\n'
        phase_timeline += f'''
<div class="phase-group">
  <div class="phase-header" style="color:{p['color']}">{p['name']} (Day {p['range'][0]}-{p['range'][1]})</div>
  <div class="timeline-days">{day_items}</div>
</div>'''

    return f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>K8S 互动学习教程 — 系统课程 + 100天故事</title>
<style>
{existing_style}

/* ============ Mode Switcher ============ */
.mode-switcher {{
  display: flex; padding: 8px; margin: 0 12px 8px; background: var(--bg);
  border-radius: 8px; gap: 4px;
}}
.mode-btn {{
  flex: 1; padding: 8px 0; text-align: center; border-radius: 6px;
  cursor: pointer; font-size: 13px; font-weight: 600; color: var(--text2);
  transition: all .2s; border: none; background: none;
}}
.mode-btn.active {{ background: var(--accent); color: var(--bg); }}
.mode-btn:hover:not(.active) {{ color: var(--text); }}

/* ============ 100-Day Story Styles ============ */
.story-sidebar {{ display: none; }}
.story-sidebar.active {{ display: block; }}
.lesson-sidebar {{ display: block; }}
.lesson-sidebar.hide {{ display: none; }}

.phase-group {{ margin-bottom: 12px; }}
.phase-header {{
  font-size: 12px; font-weight: 700; padding: 6px 20px;
  text-transform: uppercase; letter-spacing: .5px;
}}
.timeline-days {{
  display: flex; flex-wrap: wrap; gap: 3px; padding: 4px 20px;
}}
.timeline-day {{
  width: 28px; height: 28px; border-radius: 6px; display: flex;
  align-items: center; justify-content: center; font-size: 11px;
  background: var(--bg3); color: var(--text2); cursor: pointer;
  transition: all .2s; font-weight: 600;
}}
.timeline-day:hover {{ background: var(--accent); color: var(--bg); }}
.timeline-day.current {{ background: var(--accent); color: var(--bg); box-shadow: 0 0 8px rgba(56,189,248,.4); }}
.timeline-day.done {{ background: var(--green); color: var(--bg); }}

/* Day cards */
.day-card {{ max-width: 760px; }}
.day-header {{ display: flex; align-items: center; gap: 12px; margin-bottom: 8px; }}
.day-badge {{
  display: inline-block; padding: 4px 14px; border-radius: 20px;
  font-size: 13px; font-weight: 700; color: var(--bg);
}}
.phase-tag {{ font-size: 13px; font-weight: 600; }}
.day-title {{ font-size: 26px; margin-bottom: 24px; color: var(--text); }}

.section-label {{
  font-size: 12px; font-weight: 700; text-transform: uppercase;
  letter-spacing: 1px; color: var(--accent); margin-bottom: 8px;
  padding-bottom: 4px; border-bottom: 1px solid var(--bg3);
}}

.story-section {{
  background: var(--bg2); border-radius: var(--radius); padding: 20px;
  margin-bottom: 20px; border-left: 3px solid var(--accent2);
}}
.story-text {{
  font-size: 15px; line-height: 1.9; color: var(--text);
  white-space: pre-line;
}}

.concept-section {{
  background: var(--bg2); border-radius: var(--radius); padding: 20px;
  margin-bottom: 20px; border-left: 3px solid var(--green);
}}
.concept-text {{ font-size: 14px; line-height: 1.8; color: var(--text); white-space: pre-line; }}

.exercise-section {{
  background: rgba(251,146,60,.08); border-radius: var(--radius); padding: 16px 20px;
  margin-bottom: 20px; border-left: 3px solid var(--orange);
}}
.exercise-text {{ font-size: 14px; color: var(--text); }}

.takeaway-section {{
  background: rgba(56,189,248,.08); border-radius: var(--radius); padding: 14px 20px;
  margin-bottom: 24px; font-size: 15px; border-left: 3px solid var(--accent);
}}

.day-nav {{ display: flex; justify-content: space-between; align-items: center; margin-top: 32px; padding-top: 20px; border-top: 1px solid var(--bg3); gap: 8px; }}
.day-nav-btn {{
  padding: 10px 20px; border-radius: 8px; font-size: 14px; font-weight: 600;
  cursor: pointer; border: 1px solid var(--bg3); background: var(--bg2); color: var(--text);
  transition: all .2s;
}}
.day-nav-btn:hover {{ border-color: var(--accent); color: var(--accent); }}
.complete-btn {{ background: var(--green); color: var(--bg); border-color: var(--green); }}
.complete-btn:hover {{ opacity: .85; color: var(--bg); }}
.complete-btn.completed {{ background: var(--bg3); color: var(--green); border-color: var(--green); }}

/* Story welcome */
.story-welcome {{ text-align: center; padding: 60px 20px; }}
.story-welcome h2 {{ font-size: 28px; color: var(--accent); margin-bottom: 12px; }}
.story-welcome p {{ color: var(--text2); margin-bottom: 24px; max-width: 500px; margin-left: auto; margin-right: auto; }}
.start-btn {{
  display: inline-block; padding: 14px 40px; background: linear-gradient(135deg, var(--accent), var(--accent2));
  color: var(--bg); border: none; border-radius: 12px; font-size: 16px; font-weight: 700;
  cursor: pointer; transition: transform .2s; box-shadow: 0 4px 20px rgba(56,189,248,.3);
}}
.start-btn:hover {{ transform: translateY(-2px); }}

/* Streak counter */
.streak-box {{
  padding: 12px 20px; margin: 8px 12px; background: var(--bg); border-radius: 8px; text-align: center;
}}
.streak-num {{ font-size: 28px; font-weight: 800; color: var(--green); }}
.streak-label {{ font-size: 11px; color: var(--text2); }}

/* Character avatars */
.char-tag {{
  display: inline-block; padding: 1px 8px; border-radius: 4px;
  font-size: 12px; font-weight: 700; margin-right: 2px;
}}
.char-xm {{ background: rgba(56,189,248,.15); color: var(--accent); }}
.char-lw {{ background: rgba(74,222,128,.15); color: var(--green); }}
.char-xl {{ background: rgba(129,140,248,.15); color: var(--accent2); }}
.char-zt {{ background: rgba(251,146,60,.15); color: var(--orange); }}
.char-am {{ background: rgba(248,113,113,.15); color: var(--red); }}
</style>
</head>
<body>
<button class="menu-toggle" onclick="toggleSidebar()">&#9776;</button>

<div class="app">
<nav class="sidebar" id="sidebar">
  <div class="sidebar-header">
    <h1>K8S 学习教程</h1>
    <p>系统课程 + 100天故事</p>
  </div>

  <div class="mode-switcher">
    <button class="mode-btn active" id="mode-lessons" onclick="switchMode('lessons')">系统课程</button>
    <button class="mode-btn" id="mode-stories" onclick="switchMode('stories')">100天故事</button>
  </div>

  <!-- Lessons sidebar -->
  <div class="lesson-sidebar" id="lesson-sidebar">
    <div id="nav-list"></div>
    <div class="progress-bar-container">
      <div class="progress-bar"><div class="progress-bar-fill" id="progress-fill" style="width:0%"></div></div>
      <div class="progress-text" id="progress-text">学习进度 0/12</div>
    </div>
    <div style="padding:16px 20px; font-size:12px; color:var(--text2); border-top:1px solid var(--bg3); margin-top:8px;">
      总得分: <span class="score-badge" id="total-score">0</span> / <span id="total-questions">0</span>
    </div>
  </div>

  <!-- Stories sidebar -->
  <div class="story-sidebar" id="story-sidebar">
    <div class="streak-box">
      <div class="streak-num" id="streak-count">0</div>
      <div class="streak-label">已完成天数 / 100</div>
      <div class="progress-bar" style="margin-top:8px;"><div class="progress-bar-fill" id="story-progress" style="width:0%"></div></div>
    </div>
    {phase_timeline}
  </div>
</nav>

<div class="main" id="main-content">

<!-- Lessons (existing) -->
<div id="lessons-container">
{existing_lessons_html}
</div>

<!-- Stories -->
<div id="stories-container" style="display:none;">
  <div class="story-welcome" id="story-welcome">
    <h2>100 天 K8S 之旅</h2>
    <p>跟随小明从入职第一天到成为 K8S 架构师，每天一个故事，循序渐进掌握 Kubernetes。</p>
    <div style="display:flex; gap:12px; justify-content:center; flex-wrap:wrap; margin-bottom:24px;">
      <span class="char-tag char-xm">小明 — 后端开发（主角）</span>
      <span class="char-tag char-lw">老王 — SRE 导师</span>
      <span class="char-tag char-xl">小李 — 前端开发</span>
      <span class="char-tag char-zt">张总 — CTO</span>
      <span class="char-tag char-am">阿美 — 安全工程师</span>
    </div>
    <button class="start-btn" onclick="startStory()">开始第 1 天</button>
  </div>
  {day_cards}
</div>

</div>
</div>

<script>
{existing_script}

// ==================== MODE SWITCHING ====================
let currentMode = 'lessons';

function switchMode(mode) {{
  currentMode = mode;
  document.getElementById('mode-lessons').classList.toggle('active', mode === 'lessons');
  document.getElementById('mode-stories').classList.toggle('active', mode === 'stories');
  document.getElementById('lesson-sidebar').classList.toggle('hide', mode !== 'lessons');
  document.getElementById('story-sidebar').classList.toggle('active', mode === 'stories');
  document.getElementById('lessons-container').style.display = mode === 'lessons' ? '' : 'none';
  document.getElementById('stories-container').style.display = mode === 'stories' ? '' : 'none';
  if (mode === 'lessons') goToLesson(currentLesson);
  if (mode === 'stories') updateStoryUI();
  closeSidebar();
}}

// ==================== 100-DAY STORY ENGINE ====================
const completedDays = JSON.parse(localStorage.getItem('k8s100days') || '{{}}');
let currentDay = 0;

function startStory() {{
  // Find first incomplete day
  for (let i = 1; i <= 100; i++) {{
    if (!completedDays[i]) {{ goDay(i); return; }}
  }}
  goDay(1);
}}

function goDay(n) {{
  if (n < 1 || n > 100) return;
  currentDay = n;
  document.getElementById('story-welcome').style.display = 'none';
  document.querySelectorAll('.day-card').forEach(c => c.style.display = 'none');
  const card = document.getElementById('day-' + n);
  if (card) card.style.display = 'block';
  // Update complete button state
  const btn = card ? card.querySelector('.complete-btn') : null;
  if (btn && completedDays[n]) {{
    btn.textContent = '已完成';
    btn.classList.add('completed');
  }}
  updateStoryUI();
  window.scrollTo({{ top: 0 }});
  closeSidebar();
}}

function completeDay(n) {{
  completedDays[n] = true;
  localStorage.setItem('k8s100days', JSON.stringify(completedDays));
  const card = document.getElementById('day-' + n);
  const btn = card ? card.querySelector('.complete-btn') : null;
  if (btn) {{ btn.textContent = '已完成'; btn.classList.add('completed'); }}
  updateStoryUI();
  // Auto advance after short delay
  if (n < 100) setTimeout(() => goDay(n + 1), 600);
}}

function updateStoryUI() {{
  const count = Object.keys(completedDays).length;
  document.getElementById('streak-count').textContent = count;
  document.getElementById('story-progress').style.width = count + '%';
  // Update timeline
  document.querySelectorAll('.timeline-day').forEach(el => {{
    const d = parseInt(el.id.replace('tl-', ''));
    el.classList.toggle('done', !!completedDays[d]);
    el.classList.toggle('current', d === currentDay);
  }});
}}

// Init story state
updateStoryUI();
</script>
</body>
</html>'''


def main():
    print("Loading day content...")
    all_days = []
    for fname in ['days_1_25.py', 'days_26_50.py', 'days_51_75.py', 'days_76_100.py']:
        path = os.path.join('/workspace/training', fname)
        if os.path.exists(path):
            days = load_days(path)
            print(f"  {fname}: {len(days)} days loaded")
            all_days.extend(days)
        else:
            print(f"  WARNING: {fname} not found!")

    if len(all_days) != 100:
        print(f"  WARNING: Expected 100 days, got {len(all_days)}")

    # Verify all days present
    day_nums = sorted(d['day'] for d in all_days)
    missing = [i for i in range(1, 101) if i not in day_nums]
    if missing:
        print(f"  Missing days: {missing}")

    print("Loading existing lesson HTML...")
    with open(OUT, 'r', encoding='utf-8') as f:
        existing = f.read()

    print("Building complete website...")
    final = build_full_html(all_days, existing)

    with open(OUT, 'w', encoding='utf-8') as f:
        f.write(final)

    print(f"\nBuild complete!")
    print(f"  Total days: {len(all_days)}")
    print(f"  File size: {len(final):,} chars")
    print(f"  Output: {OUT}")


if __name__ == '__main__':
    main()
