#!/usr/bin/env python3
"""Generate vol_overview_linux_network.json — 总章 + Linux篇 + 网络篇"""
import json, textwrap

# ───────────────────────────── helpers ──────────────────────────────
def S(text):
    """Dedent + strip helper for multi-line HTML strings."""
    return textwrap.dedent(text).strip()

# ════════════════════════════════════════════════════════════════════
#  SECTION 1 — 总章：DevOps 全景
# ════════════════════════════════════════════════════════════════════

overview_html = S(r"""
<h3>一、DevOps 定义与核心理念</h3>

<p>如果只用一句话定义 DevOps：<strong>它是一种让开发（Dev）与运维（Ops）紧密协作、持续交付价值的文化与实践</strong>。注意——是"文化"在前，"工具"在后。工具只是载体，真正的变革发生在团队心态上。</p>

<h4>1.1 传统模式 vs DevOps</h4>
<p>在传统瀑布模式中，开发写完代码"扔过墙"给运维，运维背锅上线。两个团队目标相互矛盾——开发想"快速上线新功能"，运维想"系统稳定别出事"。这道墙就是所谓的 <strong>"混乱之墙"（Wall of Confusion）</strong>。</p>

<div class="diagram">
┌─────────────────── 传统瀑布模式 ───────────────────┐
│                                                      │
│  <span class="hl">[ 需求 ]</span> ──▶ <span class="hl">[ 设计 ]</span> ──▶ <span class="hl">[ 开发 ]</span> ──▶ <span class="hl2">[ 测试 ]</span> ──▶ <span class="hl3">[ 运维 ]</span>  │
│                                                      │
│         Dev 团队（左侧）  ┃🧱墙┃  Ops 团队（右侧）   │
│         目标：快速发布    ┃    ┃  目标：系统稳定      │
│                                                      │
└──────────────────────────────────────────────────────┘

┌─────────────────── DevOps 模式 ────────────────────┐
│                                                      │
│            <span class="hl">Plan</span> ──▶ <span class="hl">Code</span> ──▶ <span class="hl">Build</span>               │
│           ↗                        ↘                 │
│    <span class="hl3">Monitor</span>        ♾️ <span class="hl2">DevOps</span>         <span class="hl2">Test</span>            │
│           ↖                        ↙                 │
│            <span class="hl3">Operate</span> ◀── <span class="hl3">Deploy</span> ◀── <span class="hl2">Release</span>           │
│                                                      │
│       Dev + Ops = <span class="hl2">同一个团队，同一个目标</span>              │
└──────────────────────────────────────────────────────┘
</div>

<div class="callout tip">
<strong>类比：</strong>把软件交付想象成一条高速公路。传统模式下，开发团队负责铺路，运维团队负责通车——铺路的不管路好不好开，通车的修不了路。DevOps 就是让同一批人既铺路又通车，谁铺的路谁负责。
</div>

<h4>1.2 DevOps 的三大核心原则</h4>
<table>
<tr><th>原则</th><th>含义</th><th>实践</th></tr>
<tr><td><strong>流动（Flow）</strong></td><td>加速从开发到生产的价值流动</td><td>CI/CD、小批量发布、自动化</td></tr>
<tr><td><strong>反馈（Feedback）</strong></td><td>快速获取反馈并修正</td><td>监控、告警、A/B 测试、ChatOps</td></tr>
<tr><td><strong>持续学习（Learning）</strong></td><td>允许失败、鼓励实验</td><td>Blameless 事后复盘、Chaos Engineering</td></tr>
</table>

<!-- ───────────────────── 第二节 ───────────────────── -->
<h3>二、历史演进</h3>

<p>DevOps 不是凭空出现的，它站在前人的肩膀上。让我们沿时间线看看软件交付是如何一步步进化的：</p>

<div class="diagram">
 时间线：软件交付方法论演进
 ═══════════════════════════════════════════════════════════════

 <span class="hl">1970</span>          <span class="hl">2001</span>         <span class="hl2">2009</span>         <span class="hl2">2013</span>         <span class="hl3">2020+</span>
   │              │             │             │             │
   ▼              ▼             ▼             ▼             ▼
 ┌──────┐    ┌────────┐    ┌────────┐    ┌──────┐    ┌───────────┐
 │ 瀑布  │───▶│  敏捷  │───▶│DevOps │───▶│ SRE  │───▶│ Platform  │
 │ 模型  │    │ 宣言   │    │ Days  │    │Google│    │Engineering│
 └──────┘    └────────┘    └────────┘    └──────┘    └───────────┘
   │              │             │             │             │
   需求→设计→     2周迭代      Dev+Ops       SLO/SLI/     内部开发者
   编码→测试→     持续交付      协作文化       错误预算      平台即产品
   部署（月级）   （周级）      （天/小时级）   可靠性工程    自助服务
</div>

<h4>关键里程碑</h4>
<table>
<tr><th>年份</th><th>事件</th><th>意义</th></tr>
<tr><td>2001</td><td>敏捷宣言发布</td><td>打破瀑布模型，拥抱变化</td></tr>
<tr><td>2008</td><td>Andrew Shafer & Patrick Debois 讨论 "Agile Infrastructure"</td><td>DevOps 思想萌芽</td></tr>
<tr><td>2009</td><td>第一届 DevOpsDays（比利时根特）</td><td>DevOps 正式命名</td></tr>
<tr><td>2010</td><td>Jez Humble 发布《持续交付》</td><td>CI/CD 理论体系成型</td></tr>
<tr><td>2013</td><td>Google 公开 SRE 实践</td><td>运维工程化、可靠性量化</td></tr>
<tr><td>2016</td><td>《DevOps Handbook》出版</td><td>DevOps 方法论集大成</td></tr>
<tr><td>2020+</td><td>Platform Engineering 兴起</td><td>从 "你搭建它就运行它" 到 "平台即产品"</td></tr>
</table>

<div class="callout">
<strong>思考：</strong>每一次演进都不是推翻前者，而是在前者基础上解决新问题。敏捷解决了"需求变化快"的问题，DevOps 解决了"开发快但部署慢"的问题，SRE 解决了"规模化后可靠性"的问题。
</div>

<!-- ───────────────────── 第三节 ───────────────────── -->
<h3>三、DevOps 工程师技能树</h3>

<p>一个合格的 DevOps 工程师需要"T 型能力"——广泛了解各领域，在 1-2 个方向深入。下面是完整的技能图谱：</p>

<div class="diagram">
                    ┌─────────────────────────────┐
                    │    <span class="hl2">DevOps 工程师技能树</span>        │
                    └──────────────┬──────────────┘
           ┌───────────┬──────────┼──────────┬───────────┐
           ▼           ▼          ▼          ▼           ▼
     ┌───────────┐┌────────┐┌────────┐┌──────────┐┌──────────┐
     │<span class="hl"> 基础设施 </span>││<span class="hl"> 版本控制</span>││<span class="hl2"> 容器化  </span>││<span class="hl2"> CI/CD    </span>││<span class="hl3"> 可观测性 </span>│
     └─────┬─────┘└───┬────┘└───┬────┘└────┬─────┘└────┬─────┘
           │          │         │          │           │
      ┌────┴────┐  ┌──┴──┐  ┌──┴───┐  ┌───┴───┐  ┌───┴────┐
      │ Linux   │  │ Git │  │Docker│  │Jenkins│  │Promethe│
      │ 网络    │  │GitHub│  │ K8S  │  │GitHub │  │  us    │
      │ 存储    │  │GitLab│  │Helm  │  │Actions│  │Grafana │
      └─────────┘  └─────┘  └──────┘  │GitLab │  │  ELK   │
                                       │  CI   │  │Loki    │
     ┌───────────┐┌────────┐           └───────┘  └────────┘
     │<span class="hl3"> IaC      </span>││<span class="hl3"> 云平台  </span>│  ┌──────────┐┌──────────┐
     └─────┬─────┘└───┬────┘  │<span class="hl"> 安全    </span>││<span class="hl2"> SRE      </span>│
           │          │       └────┬─────┘└────┬─────┘
      ┌────┴────┐  ┌──┴───┐  ┌────┴────┐  ┌───┴────┐
      │Terraform│  │ AWS  │  │DevSecOps│  │SLO/SLI │
      │ Ansible │  │ GCP  │  │镜像扫描 │  │错误预算│
      │Pulumi   │  │Azure │  │RBAC     │  │On-Call │
      └─────────┘  │阿里云│  └─────────┘  └────────┘
                   └──────┘
</div>

<div class="callout tip">
<strong>新手路线：</strong>不要试图同时学所有东西！推荐顺序：Linux → 网络 → Git → Docker → CI/CD → K8S → 云平台 → IaC → 监控 → 安全。这也是本课程的编排逻辑。
</div>

<!-- ───────────────────── 第四节 ───────────────────── -->
<h3>四、CALMS 框架</h3>

<p>CALMS 是评估组织 DevOps 成熟度的框架，由 Jez Humble 提出。每个字母代表一个维度：</p>

<div class="diagram">
 ╔═══════════════════════════════════════════════════════╗
 ║              <span class="hl2">C A L M S 框架</span>                        ║
 ╠═══════════════════════════════════════════════════════╣
 ║                                                       ║
 ║  <span class="hl">C</span>ulture       ──  文化：协作、信任、无责文化         ║
 ║  <span class="hl">A</span>utomation    ──  自动化：一切可自动化的都自动化      ║
 ║  <span class="hl2">L</span>ean          ──  精益：消除浪费、小批量、快速流动    ║
 ║  <span class="hl2">M</span>easurement   ──  度量：用数据驱动改进                ║
 ║  <span class="hl3">S</span>haring       ──  分享：知识共享、打破信息孤岛        ║
 ║                                                       ║
 ╚═══════════════════════════════════════════════════════╝
</div>

<h4>4.1 Culture（文化）</h4>
<p>DevOps 的第一要素。没有协作文化，再好的工具也是白搭。核心实践：</p>
<ul>
<li><strong>Blameless Post-Mortem</strong>：出事故不找"谁的错"，而是找"系统哪里可以改进"</li>
<li><strong>共同 On-Call</strong>：开发也参与值班，对自己写的代码负责到底</li>
<li><strong>跨职能团队</strong>：开发、测试、运维坐在一起，共同对产品负责</li>
</ul>

<h4>4.2 Automation（自动化）</h4>
<p>人工操作 = 风险 + 低效。DevOps 追求<strong>极致自动化</strong>：</p>
<table>
<tr><th>领域</th><th>手动方式</th><th>自动化方式</th></tr>
<tr><td>代码构建</td><td>本地 make / 手动编译</td><td>CI 流水线自动构建</td></tr>
<tr><td>测试</td><td>人工回归测试</td><td>自动化测试套件</td></tr>
<tr><td>部署</td><td>SSH 到服务器手动操作</td><td>CD 流水线 + 蓝绿/金丝雀发布</td></tr>
<tr><td>基础设施</td><td>在控制台手动点点点</td><td>Terraform / Ansible 代码化</td></tr>
<tr><td>监控</td><td>登录服务器看日志</td><td>集中式日志 + 自动告警</td></tr>
</table>

<h4>4.3 Lean（精益）</h4>
<p>来自丰田生产系统的理念——<strong>消除一切不创造价值的浪费</strong>。在软件领域：</p>
<ul>
<li><strong>小批量</strong>：每次发布的变更越小，风险越低，回滚越快</li>
<li><strong>限制 WIP</strong>：同时进行的任务越少，每个任务完成越快</li>
<li><strong>价值流映射</strong>：画出从代码提交到生产上线的全流程，找到瓶颈</li>
</ul>

<h4>4.4 Measurement（度量）</h4>
<p>如果你不能度量它，你就不能改进它。DevOps 四大核心指标（DORA Metrics）：</p>
<table>
<tr><th>指标</th><th>精英团队</th><th>低效团队</th></tr>
<tr><td><strong>部署频率</strong></td><td>每天多次</td><td>每月一次</td></tr>
<tr><td><strong>变更前置时间</strong></td><td>&lt; 1 小时</td><td>1-6 个月</td></tr>
<tr><td><strong>变更失败率</strong></td><td>0-15%</td><td>46-60%</td></tr>
<tr><td><strong>恢复时间</strong></td><td>&lt; 1 小时</td><td>1 周 - 1 月</td></tr>
</table>

<h4>4.5 Sharing（分享）</h4>
<p>知识不应该锁在个人脑子里。实践方式：</p>
<ul>
<li><strong>内部技术博客 / Wiki</strong>：记录架构决策、运维手册</li>
<li><strong>Runbook</strong>：标准化的故障处理手册</li>
<li><strong>技术分享会</strong>：定期 Tech Talk、Demo Day</li>
<li><strong>ChatOps</strong>：在聊天工具中集成机器人，操作透明可见</li>
</ul>

<!-- ───────────────────── 第五节 ───────────────────── -->
<h3>五、DevOps 工具链全景</h3>

<p>从代码到生产，每个阶段都有对应的工具生态。下面是一条完整的 DevOps 流水线：</p>

<div class="diagram">
 ┌─────────────────────────── DevOps 工具链全景 ──────────────────────────┐
 │                                                                        │
 │  <span class="hl">计划</span>        <span class="hl">编码</span>        <span class="hl2">构建</span>       <span class="hl2">测试</span>        <span class="hl3">发布</span>        <span class="hl3">运维</span>     │
 │  Plan        Code        Build      Test        Release     Operate  │
 │                                                                        │
 │ ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐ ┌─────────┐ ┌─────────┐ │
 │ │Jira    │ │VS Code │ │Maven   │ │JUnit   │ │Argo CD  │ │Terraform│ │
 │ │Linear  │ │Git     │ │Gradle  │ │Pytest  │ │Spinnaker│ │Ansible  │ │
 │ │Trello  │ │GitHub  │ │npm     │ │Selenium│ │Helm     │ │Puppet   │ │
 │ │Notion  │ │GitLab  │ │Docker  │ │Cypress │ │Flux CD  │ │Chef     │ │
 │ └────┬───┘ └────┬───┘ └────┬───┘ └────┬───┘ └────┬────┘ └────┬────┘ │
 │      │          │          │          │          │           │       │
 │      └──────────┴──────────┴──────────┴──────────┴───────────┘       │
 │                              │                                        │
 │                    ┌─────────┴─────────┐                              │
 │                    │  <span class="hl2">CI/CD 流水线引擎</span>   │                              │
 │                    │ Jenkins │ GitHub   │                              │
 │                    │ Actions │ GitLab CI│                              │
 │                    │ CircleCI│ TeamCity │                              │
 │                    └─────────┬─────────┘                              │
 │                              │                                        │
 │            ┌─────────────────┼─────────────────┐                      │
 │            ▼                 ▼                  ▼                      │
 │     ┌────────────┐  ┌──────────────┐  ┌──────────────┐               │
 │     │ <span class="hl3">监控/可观测</span> │  │ <span class="hl3">安全/合规</span>    │  │ <span class="hl">协作/沟通</span>    │               │
 │     │ Prometheus │  │ Trivy        │  │ Slack        │               │
 │     │ Grafana    │  │ SonarQube    │  │ 飞书/钉钉   │               │
 │     │ ELK/Loki  │  │ Vault        │  │ PagerDuty    │               │
 │     │ Datadog    │  │ OPA          │  │ Confluence   │               │
 │     └────────────┘  └──────────────┘  └──────────────┘               │
 └────────────────────────────────────────────────────────────────────────┘
</div>

<div class="callout warn">
<strong>工具选择原则：</strong>不要追求"最热门"的工具，而要选择<strong>团队能用好</strong>的工具。一个团队用好 Jenkins 比换到 GitHub Actions 但没人维护强得多。工具服务于流程，流程服务于文化。
</div>

<!-- ───────────────────── 第六节 ───────────────────── -->
<h3>六、学习路线图</h3>

<p>本系列课程共分为多个篇章，按照从底层到上层、从基础到高级的顺序编排。每一篇都在前一篇的基础上构建。</p>

<div class="diagram">
 ┌────────────────────────── 学习路线图 ──────────────────────────┐
 │                                                                 │
 │  <span class="hl">第 1 层：基础</span>                                               │
 │  ┌──────────┐  ┌──────────┐                                    │
 │  │ Linux 篇 │─▶│ 网络篇   │    操作系统 + 网络 = 基本功        │
 │  └────┬─────┘  └────┬─────┘                                    │
 │       └──────┬──────┘                                           │
 │              ▼                                                   │
 │  <span class="hl2">第 2 层：版本控制与容器化</span>                                    │
 │  ┌──────────┐  ┌──────────┐                                    │
 │  │  Git 篇  │─▶│ Docker篇 │    代码管理 + 打包 = 标准化交付    │
 │  └────┬─────┘  └────┬─────┘                                    │
 │       └──────┬──────┘                                           │
 │              ▼                                                   │
 │  <span class="hl2">第 3 层：编排与交付</span>                                         │
 │  ┌──────────┐  ┌──────────┐                                    │
 │  │  K8S 篇  │─▶│ CI/CD篇  │    大规模编排 + 自动化交付         │
 │  └────┬─────┘  └────┬─────┘                                    │
 │       └──────┬──────┘                                           │
 │              ▼                                                   │
 │  <span class="hl3">第 4 层：基础设施与可靠性</span>                                    │
 │  ┌──────────┐  ┌──────────┐  ┌──────────┐                     │
 │  │  IaC 篇  │─▶│ 监控篇   │─▶│  SRE 篇  │  代码化 + 可观测   │
 │  └────┬─────┘  └────┬─────┘  └────┬─────┘                     │
 │       └──────┬──────┴──────┬──────┘                             │
 │              ▼             ▼                                     │
 │  <span class="hl3">第 5 层：安全与云原生</span>                                        │
 │  ┌──────────┐  ┌──────────┐                                    │
 │  │ 安全篇   │─▶│ 云平台篇 │    安全左移 + 云原生实战            │
 │  └──────────┘  └──────────┘                                    │
 │                                                                 │
 └─────────────────────────────────────────────────────────────────┘
</div>

<h4>各篇解决的核心问题</h4>
<table>
<tr><th>篇章</th><th>解决的问题</th><th>学完你能...</th></tr>
<tr><td>Linux 篇</td><td>服务器操作基础</td><td>在 Linux 上自如地管理文件、进程、服务</td></tr>
<tr><td>网络篇</td><td>服务间如何通信</td><td>理解 TCP/IP、DNS、HTTP、排查网络故障</td></tr>
<tr><td>Git 篇</td><td>代码版本控制</td><td>分支策略、PR 流程、团队协作</td></tr>
<tr><td>Docker 篇</td><td>环境一致性</td><td>构建镜像、容器编排、Docker Compose</td></tr>
<tr><td>K8S 篇</td><td>大规模容器管理</td><td>部署 Pod/Service/Ingress、自动扩缩容</td></tr>
<tr><td>CI/CD 篇</td><td>自动化交付流水线</td><td>配置 GitHub Actions/Jenkins、自动构建测试部署</td></tr>
<tr><td>IaC 篇</td><td>基础设施代码化</td><td>用 Terraform/Ansible 管理云资源</td></tr>
<tr><td>监控篇</td><td>系统可观测性</td><td>搭建 Prometheus+Grafana、配置告警</td></tr>
<tr><td>SRE 篇</td><td>规模化可靠性</td><td>定义 SLO、管理错误预算、On-Call 流程</td></tr>
<tr><td>安全篇</td><td>安全左移</td><td>镜像扫描、Secret 管理、安全策略</td></tr>
</table>

<div class="callout tip">
<strong>学习建议：</strong>每篇完成后，做一个小项目来巩固。比如 Linux+网络篇学完后，试着在 VPS 上手动搭建一个 Nginx Web 服务器——这一个小练习就能串起文件系统、权限、防火墙、DNS、HTTP 等知识点。
</div>
""")

overview_quiz = [
    {
        "q": "DevOps 中的 '混乱之墙'（Wall of Confusion）指的是什么？",
        "opts": [
            "防火墙配置不当导致的网络隔离",
            "开发团队和运维团队之间的隔阂与目标冲突",
            "代码仓库中的分支冲突",
            "CI/CD 流水线中的阻塞步骤"
        ],
        "ans": 1,
        "explain": "混乱之墙描述的是传统模式下 Dev 与 Ops 之间的隔阂——开发追求快速发布，运维追求稳定，两者目标冲突导致互相'甩锅'。DevOps 的核心就是打破这面墙。"
    },
    {
        "q": "DORA 四大指标中，哪个指标衡量的是'从代码提交到生产上线所需的时间'？",
        "opts": [
            "部署频率（Deployment Frequency）",
            "变更前置时间（Lead Time for Changes）",
            "变更失败率（Change Failure Rate）",
            "恢复时间（Time to Restore）"
        ],
        "ans": 1,
        "explain": "变更前置时间（Lead Time for Changes）衡量的是从代码提交到成功运行在生产环境的总时间。精英团队能做到 < 1 小时，低效团队可能需要 1-6 个月。"
    },
    {
        "q": "CALMS 框架中的 'L' 代表什么？",
        "opts": [
            "Linux",
            "Logging",
            "Lean（精益）",
            "Learning（学习）"
        ],
        "ans": 2,
        "explain": "CALMS = Culture, Automation, Lean, Measurement, Sharing。L 代表 Lean（精益），来源于丰田生产系统，强调消除浪费、小批量、快速流动。"
    },
    {
        "q": "以下哪个最好地描述了 DevOps？",
        "opts": [
            "一套特定的工具集（Jenkins + Docker + K8S）",
            "一种让开发和运维协作、持续交付价值的文化与实践",
            "运维团队的新名称",
            "仅适用于大公司的管理方法论"
        ],
        "ans": 1,
        "explain": "DevOps 首先是文化和实践，不是特定工具的集合。它强调 Dev 和 Ops 协作、自动化、持续改进，适用于任何规模的团队。工具是手段，不是目的。"
    }
]

# ════════════════════════════════════════════════════════════════════
#  SECTION 2 — Linux 篇
# ════════════════════════════════════════════════════════════════════

linux_html = S(r"""
<h3>一、Linux 哲学与发行版</h3>

<p>Linux 不只是一个操作系统，它是一种思维方式。理解 Linux 哲学，就是理解 DevOps 的底层逻辑——<strong>简单、透明、可组合</strong>。</p>

<h4>1.1 Unix/Linux 哲学</h4>
<div class="diagram">
 ┌────────────────── Linux 核心哲学 ──────────────────┐
 │                                                     │
 │  <span class="hl">1. 一切皆文件</span>                                    │
 │     硬盘 → /dev/sda    进程 → /proc/1234            │
 │     网络 → /dev/net    内存 → /proc/meminfo          │
 │                                                     │
 │  <span class="hl2">2. 小工具，大组合</span>                                 │
 │     每个命令只做一件事，做到极致                       │
 │     cat + grep + sort + uniq = 强大的数据处理         │
 │                                                     │
 │  <span class="hl3">3. 文本是通用接口</span>                                 │
 │     配置文件是文本，日志是文本，管道传递文本           │
 │     这就是为什么 grep/sed/awk 如此重要                │
 │                                                     │
 └─────────────────────────────────────────────────────┘
</div>

<h4>1.2 主流发行版对比</h4>
<table>
<tr><th>特性</th><th>Ubuntu (Debian系)</th><th>CentOS/Rocky (RHEL系)</th><th>Alpine</th></tr>
<tr><td><strong>包管理器</strong></td><td>apt (dpkg)</td><td>yum / dnf (rpm)</td><td>apk</td></tr>
<tr><td><strong>默认 Shell</strong></td><td>bash</td><td>bash</td><td>ash (BusyBox)</td></tr>
<tr><td><strong>镜像大小</strong></td><td>~70 MB</td><td>~200 MB</td><td>~5 MB</td></tr>
<tr><td><strong>适用场景</strong></td><td>开发/服务器通用</td><td>企业生产环境</td><td>Docker 容器</td></tr>
<tr><td><strong>更新周期</strong></td><td>每 6 个月 / LTS 2年</td><td>跟随 RHEL</td><td>每 6 个月</td></tr>
<tr><td><strong>DevOps 中常见度</strong></td><td>⭐⭐⭐⭐⭐</td><td>⭐⭐⭐⭐</td><td>⭐⭐⭐⭐（容器）</td></tr>
</table>

<pre><code># 查看当前系统信息
cat /etc/os-release
uname -a
hostnamectl</code></pre>

<div class="callout tip">
<strong>DevOps 场景选择：</strong>服务器用 Ubuntu LTS 或 Rocky Linux，Docker 基础镜像用 Alpine（极小体积），开发环境随个人喜好。
</div>

<!-- ───────────────────── 第二节 ───────────────────── -->
<h3>二、文件系统与目录结构</h3>

<p>Linux 的目录结构遵循 FHS（Filesystem Hierarchy Standard）。每个目录都有明确的职责——就像一栋大楼的不同楼层。</p>

<div class="diagram">
                         <span class="hl">/</span> (根目录 — 一切的起点)
                         │
    ┌────────┬───────┬───┴───┬───────┬────────┬───────┐
    │        │       │       │       │        │       │
   <span class="hl">/bin</span>    <span class="hl">/etc</span>   <span class="hl2">/home</span>  <span class="hl2">/var</span>   <span class="hl3">/proc</span>   <span class="hl">/usr</span>   <span class="hl3">/tmp</span>
  基本命令  配置文件  用户目录  可变数据  虚拟FS   软件包  临时文件
    │        │       │       │       │        │
    ls      nginx   jack   log    cpuinfo   bin
    cp      ssh     alice  mail   meminfo   lib
    mv      passwd         www    1234/     share
</div>

<h4>DevOps 最常打交道的目录</h4>
<table>
<tr><th>目录</th><th>用途</th><th>DevOps 场景</th></tr>
<tr><td><code>/etc</code></td><td>系统和应用配置</td><td>修改 nginx.conf、sshd_config、hosts</td></tr>
<tr><td><code>/var/log</code></td><td>系统和应用日志</td><td>排查故障：syslog、nginx/error.log</td></tr>
<tr><td><code>/proc</code></td><td>内核/进程虚拟文件系统</td><td>查看 CPU、内存、进程信息</td></tr>
<tr><td><code>/tmp</code></td><td>临时文件（重启清空）</td><td>构建临时产物、脚本中转</td></tr>
<tr><td><code>/opt</code></td><td>第三方软件</td><td>安装 Jenkins、Prometheus 等</td></tr>
<tr><td><code>/home</code></td><td>用户主目录</td><td>存放 SSH 密钥、个人配置</td></tr>
</table>

<pre><code># 常用文件系统操作
ls -la /etc/nginx/          # 列出 Nginx 配置
tree -L 2 /var/log/         # 树形显示日志目录
cat /proc/cpuinfo | head    # 查看 CPU 信息
du -sh /var/log/*            # 各日志文件大小
find /etc -name "*.conf" -mtime -7  # 最近7天修改的配置</code></pre>

<!-- ───────────────────── 第三节 ───────────────────── -->
<h3>三、用户与权限</h3>

<p>Linux 是多用户系统，权限管理是安全的基础。在 DevOps 中，理解权限 = 理解"谁能做什么"。</p>

<h4>3.1 文件权限详解</h4>
<div class="diagram">
  -rwxr-xr-- 1 alice devops 4096 Jan 1 00:00 deploy.sh
  │└┬┘└┬┘└┬┘   │     │
  │ │  │  │    所有者  所属组
  │ │  │  │
  │ │  │  └── <span class="hl3">其他人 (Other)</span>: r-- = 只读 (4)
  │ │  └───── <span class="hl2">所属组 (Group)</span>: r-x = 读+执行 (5)
  │ └──────── <span class="hl">所有者 (User)</span>:  rwx = 读+写+执行 (7)
  └────────── 文件类型: - 普通文件, d 目录, l 链接

  数字表示法: <span class="hl">7</span><span class="hl2">5</span><span class="hl3">4</span>
  r=4  w=2  x=1
</div>

<pre><code># 权限操作命令
chmod 755 deploy.sh          # 数字模式：rwxr-xr-x
chmod u+x script.sh          # 符号模式：给所有者加执行权限
chmod -R 644 /var/www/html/  # 递归设置文件权限
chown alice:devops deploy.sh # 修改所有者和组
chown -R www-data:www-data /var/www/  # 递归修改

# sudo 配置（/etc/sudoers，用 visudo 编辑）
alice ALL=(ALL) NOPASSWD: /usr/bin/systemctl restart nginx
%devops ALL=(ALL) NOPASSWD: ALL  # devops 组免密 sudo</code></pre>

<div class="callout warn">
<strong>安全原则：最小权限</strong>。不要动不动就 <code>chmod 777</code> 或用 root 运行服务。给应用创建专用用户，只赋予必要权限。生产环境中 <code>chmod 777</code> 是严重安全隐患。
</div>

<!-- ───────────────────── 第四节 ───────────────────── -->
<h3>四、Shell 与 Bash 脚本</h3>

<p>Shell 脚本是 DevOps 的"瑞士军刀"——快速自动化、一次性任务、Glue Code，都靠它。</p>

<h4>4.1 Bash 基础</h4>
<pre><code>#!/bin/bash
# ─── 变量 ───
APP_NAME="myapp"
VERSION=$(git describe --tags)   # 命令替换
PORT=${PORT:-8080}               # 默认值：如果 PORT 未设置，用 8080

# ─── 条件判断 ───
if [ -f "/etc/nginx/nginx.conf" ]; then
    echo "Nginx 配置存在"
elif [ -d "/etc/apache2" ]; then
    echo "这是 Apache 服务器"
else
    echo "未找到 Web 服务器"
fi

# ─── 循环 ───
for server in web-{01..05}; do
    echo "正在部署到 $server..."
    ssh "$server" "docker pull myapp:$VERSION && docker restart myapp"
done

# ─── 函数 ───
deploy() {
    local env=$1
    local version=$2
    echo "[$(date)] 部署 $version 到 $env 环境"
    kubectl set image deployment/myapp myapp=myapp:"$version" -n "$env"
}
deploy "staging" "$VERSION"</code></pre>

<h4>4.2 管道与重定向</h4>
<div class="diagram">
 <span class="hl">管道 (|)</span>：把前一个命令的输出作为后一个命令的输入

 cat access.log | grep "500" | awk '{print $1}' | sort | uniq -c | sort -rn
     │               │              │               │          │          │
     读取日志    筛选500错误    提取IP地址       排序     去重计数    按数量排序

 <span class="hl2">重定向</span>：
   command  &gt; file     标准输出覆盖写入文件
   command &gt;&gt; file     标准输出追加写入文件
   command 2&gt; file     标准错误写入文件
   command &gt; file 2&gt;&amp;1 标准输出和错误都写入文件
   command &lt; file      从文件读取输入
</div>

<pre><code># 实用脚本：健康检查
#!/bin/bash
SERVICES=("nginx" "docker" "sshd")
for svc in "${SERVICES[@]}"; do
    if systemctl is-active --quiet "$svc"; then
        echo "✅ $svc is running"
    else
        echo "❌ $svc is DOWN!"
        systemctl start "$svc"
    fi
done</code></pre>

<!-- ───────────────────── 第五节 ───────────────────── -->
<h3>五、进程管理</h3>

<p>在 Linux 中，一切运行的程序都是进程。管理进程就是管理服务器上"正在发生的事情"。</p>

<div class="diagram">
 ┌──────────────── 进程生命周期 ────────────────┐
 │                                               │
 │  <span class="hl">创建</span> ──▶ <span class="hl2">就绪</span> ──▶ <span class="hl2">运行</span> ──▶ <span class="hl3">终止</span>          │
 │    │            ↕                              │
 │   fork()    <span class="hl3">等待/睡眠</span>                         │
 │                  │                              │
 │            等待 I/O / 信号                       │
 │                                               │
 │  特殊状态：                                     │
 │  <span class="hl3">僵尸进程(Z)</span>：子进程结束但父进程未回收         │
 │  <span class="hl3">孤儿进程</span>：父进程先结束，被 init/systemd 收养  │
 └───────────────────────────────────────────────┘
</div>

<pre><code># 查看进程
ps aux                        # 所有进程快照
ps aux | grep nginx           # 筛选特定进程
top                           # 动态进程监控（按 M 按内存排序，P 按 CPU）
htop                          # 更友好的进程监控（需安装）

# 信号与终止
kill -15 1234                 # SIGTERM：优雅终止（给进程清理机会）
kill -9 1234                  # SIGKILL：强制终止（最后手段）
killall nginx                 # 按名称终止所有匹配进程
pkill -f "python app.py"     # 按命令行模式终止

# 后台运行
nohup python app.py &         # 后台运行，断开SSH不终止
jobs                          # 查看当前shell后台任务
fg %1                         # 把后台任务1调到前台

# systemctl — 服务管理（后面详解）
systemctl status nginx
systemctl restart nginx</code></pre>

<div class="callout tip">
<strong>排错技巧：</strong>如果发现系统变慢，先用 <code>top</code> 看 CPU 和内存占用最高的进程。如果是 OOM（内存不足），看 <code>dmesg | grep -i oom</code>。
</div>

<!-- ───────────────────── 第六节 ───────────────────── -->
<h3>六、包管理</h3>

<p>包管理器是 Linux 的"应用商店"——安装、更新、卸载软件全靠它。不同发行版用不同的包管理器。</p>

<div class="diagram">
 ┌────────────────── 包管理器家族 ──────────────────┐
 │                                                   │
 │  <span class="hl">Debian/Ubuntu</span>        <span class="hl2">RHEL/CentOS</span>       <span class="hl3">Alpine</span>    │
 │  底层: dpkg           底层: rpm           底层: apk  │
 │  高层: apt            高层: yum/dnf       高层: apk  │
 │  格式: .deb           格式: .rpm          格式: .apk │
 │                                                   │
 └───────────────────────────────────────────────────┘
</div>

<pre><code># ──── Ubuntu/Debian (apt) ────
sudo apt update                      # 更新包索引（必须先执行）
sudo apt install nginx               # 安装
sudo apt remove nginx                # 卸载（保留配置）
sudo apt purge nginx                 # 完全卸载（含配置）
sudo apt upgrade                     # 升级所有包
apt search redis                     # 搜索包
apt show nginx                       # 查看包信息

# ──── CentOS/Rocky (yum/dnf) ────
sudo yum install nginx               # 安装
sudo yum remove nginx                # 卸载
sudo yum update                      # 升级所有包
yum search redis                     # 搜索
yum info nginx                       # 查看信息

# ──── Alpine (apk) ────
apk update                           # 更新索引
apk add nginx                        # 安装
apk del nginx                        # 卸载
apk search redis                     # 搜索

# ──── 通用：从源码安装 ────
wget https://example.com/app.tar.gz
tar xzf app.tar.gz && cd app
./configure && make && sudo make install</code></pre>

<div class="callout">
<strong>DevOps 最佳实践：</strong>在 Dockerfile 或自动化脚本中安装包时，锁定版本号（如 <code>apt install nginx=1.24.0-1</code>），避免不同环境安装不同版本。
</div>

<!-- ───────────────────── 第七节 ───────────────────── -->
<h3>七、文本处理三剑客</h3>

<p>在 Linux 中，日志是文本、配置是文本、API 响应是文本。掌握 grep/sed/awk，你就掌握了数据处理的利器。</p>

<h4>7.1 grep — 搜索过滤</h4>
<pre><code># 基础搜索
grep "error" /var/log/syslog           # 搜索含 "error" 的行
grep -i "error" /var/log/syslog        # 忽略大小写
grep -r "TODO" ./src/                  # 递归搜索目录
grep -n "def " app.py                  # 显示行号
grep -c "500" access.log               # 统计匹配行数
grep -v "debug" app.log                # 反向匹配（排除）

# 正则表达式
grep -E "^[0-9]{1,3}\." access.log     # 以数字开头的行
grep -E "(error|fatal|panic)" app.log  # 多模式匹配
grep -P "\d{4}-\d{2}-\d{2}" log.txt   # Perl 正则</code></pre>

<h4>7.2 sed — 流编辑器</h4>
<pre><code># 替换文本
sed 's/old/new/' file.txt              # 替换每行第一个匹配
sed 's/old/new/g' file.txt             # 替换所有匹配
sed -i 's/8080/9090/g' config.yml      # 原地修改文件（危险！先备份）
sed -i.bak 's/8080/9090/g' config.yml  # 原地修改并备份

# 删除/插入
sed '/^#/d' config.conf                # 删除注释行
sed '/^$/d' file.txt                   # 删除空行
sed '3i\新增的一行' file.txt            # 在第3行前插入
sed -n '10,20p' bigfile.log            # 只打印第10-20行</code></pre>

<h4>7.3 awk — 列处理神器</h4>
<pre><code># 基础用法
awk '{print $1, $4}' access.log        # 打印第1和第4列
awk -F: '{print $1}' /etc/passwd       # 指定分隔符为 :
awk '$9 == 500' access.log             # 筛选第9列等于500的行

# 统计分析
awk '{sum += $10} END {print sum}' access.log  # 求和（如流量）
awk '{count[$1]++} END {for(ip in count) print count[ip], ip}' access.log | sort -rn | head
# 上面这行：统计每个 IP 的访问次数，按次数倒序，取前 10</code></pre>

<div class="diagram">
 <span class="hl2">实战案例：分析 Nginx 访问日志中的 Top 10 IP</span>

 cat access.log                          # 读取日志
   │
   ├──▶ awk '{print $1}'                 # 提取 IP（第1列）
   │
   ├──▶ sort                             # 排序
   │
   ├──▶ uniq -c                          # 去重并计数
   │
   ├──▶ sort -rn                         # 按数字倒序
   │
   └──▶ head -10                         # 取前 10

 <span class="hl">一行搞定：</span>
 awk '{print $1}' access.log | sort | uniq -c | sort -rn | head -10
</div>

<!-- ───────────────────── 第八节 ───────────────────── -->
<h3>八、SSH 与远程管理</h3>

<p>SSH（Secure Shell）是 DevOps 工程师最常用的工具——没有之一。管理远程服务器、部署代码、建立隧道，全靠它。</p>

<h4>8.1 密钥认证流程</h4>
<div class="diagram">
 ┌──────────┐                              ┌──────────┐
 │  客户端   │                              │  服务器   │
 │ (你的电脑) │                              │ (远程VPS) │
 └────┬─────┘                              └────┬─────┘
      │                                         │
      │  1. ssh-keygen 生成密钥对                │
      │  ┌──────────────────┐                   │
      │  │ <span class="hl">~/.ssh/id_ed25519</span>  │ ← 私钥(绝不外传!) │
      │  │ <span class="hl2">~/.ssh/id_ed25519.pub</span>│ ← 公钥         │
      │  └──────────────────┘                   │
      │                                         │
      │  2. 把公钥复制到服务器                    │
      │ ─────── ssh-copy-id user@server ───────▶│
      │                                         │  存入 ~/.ssh/authorized_keys
      │                                         │
      │  3. SSH 连接（密钥验证）                  │
      │ ─── 用私钥签名 challenge ──────────────▶│
      │                                         │  用公钥验证签名
      │ ◀── 验证通过，建立加密通道 ─────────────│
      │                                         │
</div>

<pre><code># 生成密钥（推荐 Ed25519）
ssh-keygen -t ed25519 -C "your@email.com"

# 复制公钥到服务器
ssh-copy-id -i ~/.ssh/id_ed25519.pub user@192.168.1.100

# 连接
ssh user@192.168.1.100
ssh -p 2222 user@server.com   # 指定端口

# ~/.ssh/config — 别名配置（强烈推荐！）
# Host staging
#     HostName 192.168.1.100
#     User deploy
#     Port 2222
#     IdentityFile ~/.ssh/id_ed25519
# 然后直接：ssh staging

# 跳板机（ProxyJump）
# Host production
#     HostName 10.0.1.50
#     User deploy
#     ProxyJump bastion
ssh -J bastion production     # 通过跳板机连接

# SCP / rsync 传文件
scp local-file.tar.gz user@server:/tmp/
rsync -avz --progress ./dist/ user@server:/var/www/html/</code></pre>

<div class="callout warn">
<strong>安全实践：</strong>① 禁用密码登录（<code>PasswordAuthentication no</code>）；② 禁用 root 远程登录；③ 修改默认端口；④ 使用 fail2ban 防暴力破解。
</div>

<!-- ───────────────────── 第九节 ───────────────────── -->
<h3>九、磁盘与存储</h3>

<p>服务器磁盘满了是最常见的生产事故之一。掌握磁盘管理，是运维的基本功。</p>

<div class="diagram">
 ┌────────────────── 磁盘存储层次 ──────────────────┐
 │                                                   │
 │  <span class="hl">物理磁盘</span>    →    <span class="hl2">分区/LVM</span>    →    <span class="hl3">文件系统</span>     │
 │  /dev/sda          /dev/sda1        ext4/xfs      │
 │  /dev/nvme0n1      LVM 逻辑卷      挂载到目录     │
 │                                                   │
 │  ┌───────────────────────────────────────────┐   │
 │  │ <span class="hl">物理磁盘 /dev/sda</span> (100GB)                  │   │
 │  │ ┌──────────┬──────────┬──────────────────┐│   │
 │  │ │<span class="hl2">sda1 /boot</span>│<span class="hl2">sda2 swap </span>│<span class="hl3">sda3 LVM (PV)     </span>││   │
 │  │ │  500MB   │   2GB    │    97.5GB         ││   │
 │  │ └──────────┴──────────┴────────┬─────────┘│   │
 │  └────────────────────────────────│──────────┘   │
 │                                   │               │
 │  ┌────────────────────────────────┴──────────┐   │
 │  │ <span class="hl3">LVM 卷组 (VG)</span>                               │   │
 │  │ ┌──────────────┬──────────────────────────┐│  │
 │  │ │ LV: /       │ LV: /var/log             ││  │
 │  │ │ 40GB (ext4) │ 20GB (ext4)  可动态扩容! ││  │
 │  │ └──────────────┴──────────────────────────┘│  │
 │  └────────────────────────────────────────────┘   │
 └───────────────────────────────────────────────────┘
</div>

<pre><code># 查看磁盘使用情况
df -h                         # 挂载点使用率（-h 人类可读）
df -h /var/log                # 特定目录所在分区
du -sh /var/log/*             # 各子目录/文件大小
du -sh /var/log/ --max-depth=1 | sort -hr  # 按大小排序

# 挂载与卸载
mount /dev/sdb1 /mnt/data     # 挂载
umount /mnt/data              # 卸载
cat /etc/fstab                # 查看开机自动挂载配置

# LVM 操作
lvs                           # 查看逻辑卷
vgs                           # 查看卷组
pvs                           # 查看物理卷
lvextend -L +10G /dev/vg0/lv_data  # 扩容逻辑卷
resize2fs /dev/vg0/lv_data         # 扩展文件系统

# 快速清理磁盘
find /var/log -name "*.gz" -mtime +30 -delete  # 删除30天前的压缩日志
journalctl --vacuum-size=500M                   # 限制 journal 日志大小
docker system prune -a                          # 清理 Docker 垃圾</code></pre>

<div class="callout tip">
<strong>生产救急：</strong>磁盘 100% 怎么办？① <code>df -h</code> 找到满的分区 → ② <code>du -sh /* | sort -hr</code> 层层定位大文件 → ③ 清理日志/临时文件 → ④ 考虑 LVM 扩容或加磁盘。
</div>

<!-- ───────────────────── 第十节 ───────────────────── -->
<h3>十、系统监控与排错</h3>

<p>服务器出问题时，你需要一套系统化的排错思路，而不是瞎猜。</p>

<div class="diagram">
 ┌────────────── 排错思维流程 ──────────────┐
 │                                           │
 │  <span class="hl">1. 症状是什么？</span>                          │
 │     服务不可用？慢？报错？                  │
 │            │                               │
 │            ▼                               │
 │  <span class="hl">2. 是谁的问题？</span>                          │
 │     应用？系统？网络？存储？               │
 │     ┌────┬────┬────┬────┐                 │
 │     │CPU │内存│磁盘│网络│                 │
 │     │top │free│df  │ss  │                 │
 │     └────┴────┴────┴────┘                 │
 │            │                               │
 │            ▼                               │
 │  <span class="hl2">3. 看日志</span>                                │
 │     journalctl / /var/log/ / 应用日志      │
 │            │                               │
 │            ▼                               │
 │  <span class="hl2">4. 复现与验证</span>                             │
 │     能复现 → 分析根因 → 修复 → 验证        │
 │            │                               │
 │            ▼                               │
 │  <span class="hl3">5. 记录与防范</span>                             │
 │     写 Post-Mortem → 加监控告警            │
 └───────────────────────────────────────────┘
</div>

<pre><code># 系统级监控
uptime                        # 负载均值（1/5/15分钟）
free -h                       # 内存使用
vmstat 1 5                    # 每1秒采样，共5次
iostat -x 1                   # 磁盘 I/O 状态
sar -u 1 5                    # CPU 利用率历史

# 日志查看
journalctl -u nginx --since "1 hour ago"   # 最近1小时nginx日志
journalctl -f                              # 实时跟踪日志
dmesg | tail -50                           # 内核消息（OOM、硬件错误）
tail -f /var/log/syslog                    # 实时跟踪系统日志

# 高级排错
strace -p 1234 -e trace=network  # 跟踪进程的网络系统调用
lsof -i :80                      # 谁在监听80端口
lsof -p 1234                     # 进程打开了哪些文件</code></pre>

<!-- ───────────────────── 第十一节 ───────────────────── -->
<h3>十一、Systemd 服务管理</h3>

<p>现代 Linux 系统几乎都使用 systemd 来管理服务。写好 unit 文件，你的应用就能开机自启、崩溃自动重启、优雅管理。</p>

<pre><code># 常用 systemctl 命令
systemctl start nginx          # 启动服务
systemctl stop nginx           # 停止服务
systemctl restart nginx        # 重启服务
systemctl reload nginx         # 重载配置（不断连接）
systemctl enable nginx         # 开机自启
systemctl disable nginx        # 取消开机自启
systemctl status nginx         # 查看状态
systemctl list-units --failed  # 查看失败的服务</code></pre>

<h4>编写 Unit 文件模板</h4>
<pre><code># /etc/systemd/system/myapp.service
[Unit]
Description=My Application Server
Documentation=https://docs.myapp.com
After=network.target postgresql.service
Wants=postgresql.service

[Service]
Type=simple
User=myapp
Group=myapp
WorkingDirectory=/opt/myapp
ExecStart=/opt/myapp/bin/server --port 8080
ExecReload=/bin/kill -HUP $MAINPID
Restart=on-failure
RestartSec=5
StartLimitBurst=3
StartLimitIntervalSec=60

# 安全加固
NoNewPrivileges=true
ProtectSystem=strict
ReadWritePaths=/var/log/myapp /var/lib/myapp

# 环境变量
EnvironmentFile=/opt/myapp/.env

[Install]
WantedBy=multi-user.target</code></pre>

<div class="diagram">
 ┌──────────── Systemd Unit 文件结构 ──────────────┐
 │                                                   │
 │  <span class="hl">[Unit]</span>          服务描述、依赖关系               │
 │                 After= 启动顺序                   │
 │                 Wants= 弱依赖                     │
 │                                                   │
 │  <span class="hl2">[Service]</span>       如何启动、重启、运行            │
 │                 ExecStart= 启动命令               │
 │                 Restart= 重启策略                  │
 │                 User= 运行用户                    │
 │                                                   │
 │  <span class="hl3">[Install]</span>       安装（enable）时的行为          │
 │                 WantedBy= 在什么目标下启动         │
 └───────────────────────────────────────────────────┘
</div>

<pre><code># 部署新服务的流程
sudo cp myapp.service /etc/systemd/system/
sudo systemctl daemon-reload       # 重新加载 unit 文件
sudo systemctl enable --now myapp  # 启用并立即启动
systemctl status myapp             # 确认运行正常
journalctl -u myapp -f             # 实时查看日志</code></pre>

<!-- ───────────────────── 第十二节 ───────────────────── -->
<h3>十二、Linux 性能调优</h3>

<p>默认的 Linux 配置适合一般用途，但在高并发、大流量场景下，你需要针对性调优。</p>

<h4>12.1 sysctl — 内核参数调优</h4>
<pre><code># 查看当前参数
sysctl -a | grep somaxconn

# 常用调优（写入 /etc/sysctl.d/99-tuning.conf）
# ─── 网络优化 ───
net.core.somaxconn = 65535            # 最大监听队列
net.ipv4.tcp_max_syn_backlog = 65535  # SYN 队列大小
net.ipv4.tcp_tw_reuse = 1            # TIME_WAIT 重用
net.core.netdev_max_backlog = 65535   # 网卡接收队列

# ─── 文件描述符 ───
fs.file-max = 2097152                 # 系统最大文件描述符
fs.inotify.max_user_watches = 524288  # inotify 监控数量

# ─── 内存 ───
vm.swappiness = 10                    # 减少使用 swap
vm.overcommit_memory = 1             # 允许内存超分配（Redis需要）

# 立即生效
sudo sysctl -p /etc/sysctl.d/99-tuning.conf</code></pre>

<h4>12.2 ulimit — 用户级限制</h4>
<pre><code># 查看当前限制
ulimit -a

# 临时修改
ulimit -n 65535                # 最大打开文件数

# 永久修改 /etc/security/limits.conf
# myapp  soft  nofile  65535
# myapp  hard  nofile  65535
# myapp  soft  nproc   65535
# myapp  hard  nproc   65535</code></pre>

<h4>12.3 常见调优场景</h4>
<table>
<tr><th>场景</th><th>瓶颈</th><th>调优方向</th></tr>
<tr><td>Nginx 高并发</td><td>连接数受限</td><td>somaxconn + worker_connections + ulimit</td></tr>
<tr><td>Redis 性能</td><td>内存/持久化</td><td>overcommit_memory + transparent hugepage 关闭</td></tr>
<tr><td>Elasticsearch</td><td>文件描述符/mmap</td><td>file-max + vm.max_map_count = 262144</td></tr>
<tr><td>Docker 大量容器</td><td>inotify/文件描述符</td><td>inotify.max_user_watches + file-max</td></tr>
<tr><td>数据库高 I/O</td><td>磁盘调度</td><td>I/O scheduler 设为 none/noop (SSD)</td></tr>
</table>

<div class="callout warn">
<strong>调优原则：</strong>① 先监控，用数据说话，不要盲目调参；② 每次只改一个参数，观察效果；③ 记录所有改动，方便回滚；④ 在测试环境先验证。
</div>
""")

linux_quiz = [
    {
        "q": "Linux 文件权限 755 对应的符号表示是什么？",
        "opts": [
            "rwxrwxrwx",
            "rwxr-xr-x",
            "rw-r--r--",
            "rwx------"
        ],
        "ans": 1,
        "explain": "7=rwx(4+2+1), 5=r-x(4+0+1), 5=r-x(4+0+1)。所以 755 = rwxr-xr-x，表示所有者可读写执行，组和其他人可读可执行。这是脚本文件的常见权限。"
    },
    {
        "q": "以下哪个命令可以统计 access.log 中每个 IP 的访问次数并按降序排列？",
        "opts": [
            "cat access.log | sort | uniq -c",
            "grep -c IP access.log",
            "awk '{print $1}' access.log | sort | uniq -c | sort -rn",
            "sed 's/IP/count/g' access.log"
        ],
        "ans": 2,
        "explain": "awk 提取第一列（IP），sort 排序使相同 IP 相邻，uniq -c 计数，sort -rn 按数字降序。这是经典的日志分析管道组合。"
    },
    {
        "q": "在 systemd unit 文件中，Restart=on-failure 表示什么？",
        "opts": [
            "服务启动失败时不重试",
            "服务异常退出（非 0 退出码）时自动重启",
            "每隔固定时间自动重启服务",
            "只在系统重启时启动服务"
        ],
        "ans": 1,
        "explain": "Restart=on-failure 表示当服务以非零退出码退出时自动重启。正常退出（exit 0）不会触发重启。这是生产环境最常用的重启策略。"
    },
    {
        "q": "服务器磁盘使用率 100%，应该首先执行哪个命令来定位问题？",
        "opts": [
            "rm -rf /tmp/*",
            "df -h 查看哪个分区满了",
            "reboot 重启服务器",
            "fdisk 重新分区"
        ],
        "ans": 1,
        "explain": "排错第一步是诊断，不是行动。先用 df -h 看哪个分区满了，再用 du -sh 逐层定位大文件，最后才决定清理什么。盲目删除或重启可能导致更大的问题。"
    }
]

# ════════════════════════════════════════════════════════════════════
#  SECTION 3 — 网络篇
# ════════════════════════════════════════════════════════════════════

network_html = S(r"""
<h3>一、OSI 与 TCP/IP 模型</h3>

<p>网络世界的"宪法"——所有网络通信都遵循分层模型。理解分层，就理解了数据在网络中如何"旅行"。</p>

<div class="diagram">
 ┌─────────────────────────────────────────────────────────────┐
 │        <span class="hl">OSI 七层</span>              <span class="hl2">TCP/IP 四层</span>       协议示例      │
 │  ┌─────────────────┐   ┌─────────────────┐                │
 │  │ 7. 应用层       │   │                 │  HTTP,DNS,SSH  │
 │  ├─────────────────┤   │   应用层         │  FTP,SMTP      │
 │  │ 6. 表示层       │   │  (Application)  │  TLS/SSL       │
 │  ├─────────────────┤   │                 │                │
 │  │ 5. 会话层       │   │                 │  WebSocket     │
 │  ├─────────────────┤   ├─────────────────┤                │
 │  │ 4. 传输层       │   │   传输层         │  <span class="hl">TCP</span>, <span class="hl3">UDP</span>      │
 │  │                 │   │  (Transport)    │  端口号        │
 │  ├─────────────────┤   ├─────────────────┤                │
 │  │ 3. 网络层       │   │   网际层         │  <span class="hl2">IP</span>, ICMP      │
 │  │                 │   │  (Internet)     │  路由          │
 │  ├─────────────────┤   ├─────────────────┤                │
 │  │ 2. 数据链路层   │   │   网络接口层     │  Ethernet      │
 │  ├─────────────────┤   │  (Link)         │  ARP, MAC      │
 │  │ 1. 物理层       │   │                 │  网线,光纤     │
 │  └─────────────────┘   └─────────────────┘                │
 └─────────────────────────────────────────────────────────────┘
</div>

<div class="callout tip">
<strong>记忆技巧：</strong>OSI 七层从下到上"Please Do Not Throw Sausage Pizza Away"（物数网传会表应）。在实际工作中，TCP/IP 四层模型更常用。面试中常问"你在第几层排错"——ping 在网络层，curl 在应用层，tcpdump 在网络接口层。
</div>

<h4>数据封装过程</h4>
<div class="diagram">
 发送方：数据从上到下，逐层封装
 ┌──────────────────────────────────────────────┐
 │ <span class="hl">应用层</span>:  [        HTTP 请求数据          ]   │
 │ <span class="hl">传输层</span>:  [TCP头 | HTTP 请求数据          ]   │
 │ <span class="hl2">网际层</span>:  [IP头 | TCP头 | HTTP 请求数据   ]   │
 │ <span class="hl3">链路层</span>:  [帧头 | IP头 | TCP头 | 数据 | FCS]  │
 └──────────────────────────────────────────────┘
 接收方：数据从下到上，逐层解封
</div>

<!-- ───────────────────── 第二节 ───────────────────── -->
<h3>二、IP 地址与 CIDR</h3>

<p>IP 地址就是网络世界的"门牌号"。在 DevOps 中，你每天都在和 IP 打交道——服务器地址、子网划分、安全组规则。</p>

<h4>2.1 IPv4 结构</h4>
<div class="diagram">
 IPv4 地址 = 32位二进制 = 4组十进制（0-255）

 192  .  168  .   1   .  100
  │       │       │      │
 11000000.10101000.00000001.01100100

 ┌──────────────────┬───────────────┐
 │   <span class="hl">网络部分</span>        │  <span class="hl2">主机部分</span>      │
 │  (哪个小区)       │  (哪一户)      │
 └──────────────────┴───────────────┘
</div>

<h4>2.2 CIDR 表示法与子网划分</h4>
<table>
<tr><th>CIDR</th><th>子网掩码</th><th>可用主机数</th><th>用途</th></tr>
<tr><td>/32</td><td>255.255.255.255</td><td>1</td><td>单个主机</td></tr>
<tr><td>/28</td><td>255.255.255.240</td><td>14</td><td>小型子网</td></tr>
<tr><td>/24</td><td>255.255.255.0</td><td>254</td><td>常用局域网</td></tr>
<tr><td>/16</td><td>255.255.0.0</td><td>65,534</td><td>中型网络</td></tr>
<tr><td>/8</td><td>255.0.0.0</td><td>16,777,214</td><td>大型网络</td></tr>
</table>

<pre><code># 查看本机 IP
ip addr show                  # 推荐
ifconfig                      # 传统方式（部分系统需安装）
hostname -I                   # 快速获取 IP

# 子网计算示例
# 10.0.1.0/24 → 网络: 10.0.1.0, 广播: 10.0.1.255, 可用: 10.0.1.1 ~ 10.0.1.254
# 常见云VPC规划:
#   VPC: 10.0.0.0/16 (65534 IPs)
#   ├── 公有子网: 10.0.1.0/24 (254 IPs)
#   ├── 私有子网: 10.0.2.0/24 (254 IPs)
#   └── 数据库子网: 10.0.3.0/24 (254 IPs)</code></pre>

<div class="callout">
<strong>DevOps 场景：</strong>在云上规划 VPC 子网时，CIDR 是必备知识。划分子网时要预留增长空间——用 /24 而不是 /28，避免后期扩容困难。
</div>

<!-- ───────────────────── 第三节 ───────────────────── -->
<h3>三、TCP 与 UDP</h3>

<p>TCP 和 UDP 是传输层的两大主角。简单说：<strong>TCP 像打电话（可靠），UDP 像发传单（快速）</strong>。</p>

<h4>3.1 TCP 三次握手与四次挥手</h4>
<div class="diagram">
 <span class="hl">TCP 三次握手（建立连接）</span>

 客户端                              服务器
   │                                   │
   │──── SYN (seq=x) ────────────────▶│  1. 客户端：我要连接
   │                                   │
   │◀─── SYN+ACK (seq=y, ack=x+1) ───│  2. 服务器：收到，我也准备好了
   │                                   │
   │──── ACK (ack=y+1) ──────────────▶│  3. 客户端：确认，开始传数据
   │                                   │
   │◀═══════ 数据传输 ════════════════▶│


 <span class="hl3">TCP 四次挥手（断开连接）</span>

 客户端                              服务器
   │                                   │
   │──── FIN ────────────────────────▶│  1. 客户端：我说完了
   │                                   │
   │◀─── ACK ─────────────────────────│  2. 服务器：知道了
   │                                   │     (服务器可能还有数据要发)
   │◀─── FIN ─────────────────────────│  3. 服务器：我也说完了
   │                                   │
   │──── ACK ────────────────────────▶│  4. 客户端：好，再见
   │                                   │
</div>

<h4>3.2 TCP vs UDP 对比</h4>
<table>
<tr><th>特性</th><th>TCP</th><th>UDP</th></tr>
<tr><td>连接</td><td>面向连接（三次握手）</td><td>无连接</td></tr>
<tr><td>可靠性</td><td>保证送达、有序</td><td>不保证</td></tr>
<tr><td>速度</td><td>较慢（有开销）</td><td>快</td></tr>
<tr><td>流量控制</td><td>有（滑动窗口）</td><td>无</td></tr>
<tr><td>典型应用</td><td>HTTP/HTTPS、SSH、数据库</td><td>DNS查询、视频流、游戏</td></tr>
<tr><td>DevOps场景</td><td>几乎所有服务通信</td><td>日志发送(syslog)、监控指标(StatsD)</td></tr>
</table>

<pre><code># 查看当前 TCP/UDP 连接
ss -tlnp                      # 监听中的 TCP 端口
ss -ulnp                      # 监听中的 UDP 端口
ss -s                         # 连接统计摘要
ss -tn state time-wait | wc -l  # TIME_WAIT 连接数</code></pre>

<div class="callout">
<strong>为什么 TIME_WAIT 很重要？</strong>高并发服务可能产生大量 TIME_WAIT 连接，占用端口和内存。通过 <code>net.ipv4.tcp_tw_reuse = 1</code> 可以缓解，但要理解原理再调参。
</div>

<!-- ───────────────────── 第四节 ───────────────────── -->
<h3>四、DNS 原理</h3>

<p>DNS 是互联网的"电话簿"——把人类可读的域名（google.com）翻译成机器可读的 IP 地址（142.250.80.46）。</p>

<h4>4.1 DNS 递归查询流程</h4>
<div class="diagram">
 用户访问 www.example.com，DNS 查询全过程：

 ┌──────┐   ①查询    ┌──────────────┐
 │浏览器 │──────────▶│ 本地DNS缓存   │ 没有? 继续...
 └──────┘           └──────┬───────┘
                           │ ②
                           ▼
                   ┌──────────────┐
                   │ <span class="hl">递归DNS服务器</span>  │  (ISP / 8.8.8.8 / 114.114.114.114)
                   └──────┬───────┘
                          │
           ┌──────────────┼──────────────┐
           │ ③            │ ④            │ ⑤
           ▼              ▼              ▼
   ┌──────────────┐┌──────────────┐┌──────────────┐
   │ <span class="hl3">根DNS服务器</span>   ││<span class="hl2">.com 顶级域</span>   ││<span class="hl">example.com</span>   │
   │ "去问.com"   ││ "去问        ││<span class="hl">权威DNS</span>       │
   │              ││ example.com" ││ "IP是93.184"  │
   └──────────────┘└──────────────┘└──────────────┘

 ⑥ 结果返回给浏览器，并缓存（TTL 时间内）
</div>

<h4>4.2 常见 DNS 记录类型</h4>
<table>
<tr><th>类型</th><th>用途</th><th>示例</th></tr>
<tr><td><strong>A</strong></td><td>域名 → IPv4</td><td>example.com → 93.184.216.34</td></tr>
<tr><td><strong>AAAA</strong></td><td>域名 → IPv6</td><td>example.com → 2606:2800:220:1:...</td></tr>
<tr><td><strong>CNAME</strong></td><td>别名 → 另一个域名</td><td>www → example.com</td></tr>
<tr><td><strong>MX</strong></td><td>邮件服务器</td><td>example.com → mail.example.com</td></tr>
<tr><td><strong>TXT</strong></td><td>文本记录（SPF/DKIM验证）</td><td>"v=spf1 include:_spf.google.com ~all"</td></tr>
<tr><td><strong>NS</strong></td><td>域名服务器</td><td>example.com → ns1.dnsimple.com</td></tr>
<tr><td><strong>SRV</strong></td><td>服务发现</td><td>_http._tcp → server:8080</td></tr>
</table>

<pre><code># DNS 查询实战
dig example.com                # 完整查询（推荐）
dig example.com +short         # 只显示结果
dig @8.8.8.8 example.com      # 指定 DNS 服务器
dig example.com MX             # 查询 MX 记录
dig example.com ANY            # 查询所有记录
dig +trace example.com         # 跟踪完整解析路径

nslookup example.com           # 简单查询
host example.com               # 最简查询

# DNS 缓存
systemd-resolve --flush-caches  # 刷新 DNS 缓存（Ubuntu）
cat /etc/resolv.conf            # 查看 DNS 配置</code></pre>

<div class="callout tip">
<strong>DevOps 常见坑：</strong>部署后访问还是旧地址？大概率是 DNS 缓存。TTL 设太长（如 86400=24小时），切换IP时要等很久。建议日常 TTL 用 300（5分钟），迁移前先改为 60。
</div>

<!-- ───────────────────── 第五节 ───────────────────── -->
<h3>五、HTTP/HTTPS 详解</h3>

<p>HTTP 是 Web 的基础协议。作为 DevOps 工程师，你要能看懂每一个 HTTP 请求和响应——这是排查 API 问题的关键能力。</p>

<h4>5.1 HTTP 请求/响应结构</h4>
<div class="diagram">
 <span class="hl">HTTP 请求</span>                          <span class="hl2">HTTP 响应</span>
 ┌─────────────────────────┐      ┌──────────────────────────┐
 │ GET /api/users HTTP/1.1 │      │ HTTP/1.1 <span class="hl2">200 OK</span>          │
 │ Host: api.example.com   │      │ Content-Type: app/json   │
 │ Authorization: Bearer xx│      │ Content-Length: 256       │
 │ Accept: application/json│      │ Cache-Control: no-cache   │
 │ User-Agent: curl/7.88   │      │                          │
 │                         │      │ {"users": [...]}         │
 │ (请求体，GET通常为空)    │      │ (响应体)                 │
 └─────────────────────────┘      └──────────────────────────┘
</div>

<h4>5.2 HTTP 状态码速查</h4>
<table>
<tr><th>范围</th><th>类别</th><th>常见状态码</th><th>含义</th></tr>
<tr><td>1xx</td><td>信息</td><td>101</td><td>协议切换（WebSocket）</td></tr>
<tr><td rowspan="3">2xx</td><td rowspan="3">成功</td><td>200</td><td>OK — 请求成功</td></tr>
<tr><td>201</td><td>Created — 创建成功</td></tr>
<tr><td>204</td><td>No Content — 成功但无返回体</td></tr>
<tr><td rowspan="3">3xx</td><td rowspan="3">重定向</td><td>301</td><td>永久重定向</td></tr>
<tr><td>302</td><td>临时重定向</td></tr>
<tr><td>304</td><td>未修改（用缓存）</td></tr>
<tr><td rowspan="4">4xx</td><td rowspan="4">客户端错误</td><td>400</td><td>请求格式错误</td></tr>
<tr><td>401</td><td>未认证</td></tr>
<tr><td>403</td><td>无权限（已认证但被拒绝）</td></tr>
<tr><td>404</td><td>资源不存在</td></tr>
<tr><td rowspan="3">5xx</td><td rowspan="3">服务器错误</td><td>500</td><td>服务器内部错误</td></tr>
<tr><td>502</td><td>上游服务器无响应（Bad Gateway）</td></tr>
<tr><td>503</td><td>服务不可用（过载/维护）</td></tr>
</table>

<h4>5.3 TLS/HTTPS 握手简图</h4>
<div class="diagram">
 ┌──────┐                              ┌──────┐
 │Client│                              │Server│
 └──┬───┘                              └──┬───┘
    │── ClientHello (支持的加密套件) ────▶│
    │                                     │
    │◀── ServerHello + <span class="hl2">证书</span> + 公钥 ──────│
    │                                     │
    │   验证证书 ✓                        │
    │── 用公钥加密 <span class="hl">预主密钥</span> ──────────────▶│
    │                                     │  用私钥解密
    │   双方计算会话密钥                    │  双方计算会话密钥
    │                                     │
    │◀════ <span class="hl3">对称加密通信</span> ═══════════════════▶│
    │     (AES-256-GCM 等)                │
</div>

<pre><code># HTTP 调试
curl -v https://api.example.com/health    # 详细输出（看请求/响应头）
curl -s https://api.example.com/users | jq  # 格式化 JSON 输出
curl -X POST -H "Content-Type: application/json" \
     -d '{"name":"test"}' https://api.example.com/users
curl -o /dev/null -s -w "HTTP %{http_code} | %{time_total}s\n" https://example.com
# 上面：只看状态码和响应时间

# HTTPS 证书检查
openssl s_client -connect example.com:443 -servername example.com
echo | openssl s_client -connect example.com:443 2>/dev/null | openssl x509 -noout -dates
# 查看证书过期时间</code></pre>

<!-- ───────────────────── 第六节 ───────────────────── -->
<h3>六、负载均衡</h3>

<p>当一台服务器扛不住流量时，你需要负载均衡——把请求分散到多台服务器。这是高可用架构的基石。</p>

<div class="diagram">
 ┌─────────────────────── 负载均衡架构 ───────────────────────┐
 │                                                             │
 │                     ┌──────────────┐                        │
 │   用户请求 ────────▶│ <span class="hl2">负载均衡器</span>    │                        │
 │                     │ (Nginx/HAProxy│                        │
 │                     │  /云LB)       │                        │
 │                     └──────┬───────┘                        │
 │                ┌───────────┼───────────┐                    │
 │                ▼           ▼           ▼                    │
 │         ┌──────────┐┌──────────┐┌──────────┐               │
 │         │ <span class="hl">Server 1</span> ││ <span class="hl">Server 2</span> ││ <span class="hl">Server 3</span> │               │
 │         │ 权重: 3  ││ 权重: 2  ││ 权重: 1  │               │
 │         └──────────┘└──────────┘└──────────┘               │
 │                                                             │
 └─────────────────────────────────────────────────────────────┘
</div>

<h4>6.1 L4 vs L7 负载均衡</h4>
<table>
<tr><th>特性</th><th>L4（传输层）</th><th>L7（应用层）</th></tr>
<tr><td>工作层级</td><td>TCP/UDP</td><td>HTTP/HTTPS</td></tr>
<tr><td>决策依据</td><td>IP + 端口</td><td>URL、Header、Cookie</td></tr>
<tr><td>性能</td><td>更快（不解析内容）</td><td>稍慢（需解析 HTTP）</td></tr>
<tr><td>灵活性</td><td>低</td><td>高（可按路径/域名分发）</td></tr>
<tr><td>典型工具</td><td>LVS、HAProxy(TCP模式)</td><td>Nginx、HAProxy(HTTP模式)、Envoy</td></tr>
<tr><td>示例</td><td>数据库集群负载</td><td>/api → 后端, /static → CDN</td></tr>
</table>

<h4>6.2 Nginx 负载均衡配置</h4>
<pre><code># /etc/nginx/conf.d/lb.conf
upstream backend {
    # 加权轮询（默认）
    server 10.0.1.10:8080 weight=3;
    server 10.0.1.11:8080 weight=2;
    server 10.0.1.12:8080 weight=1;

    # IP Hash（同一IP始终访问同一后端）
    # ip_hash;

    # 最少连接
    # least_conn;

    # 健康检查
    server 10.0.1.13:8080 backup;      # 备用服务器
    server 10.0.1.14:8080 down;        # 临时下线
}

server {
    listen 80;
    server_name api.example.com;

    location / {
        proxy_pass http://backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_connect_timeout 5s;
        proxy_read_timeout 30s;
    }
}</code></pre>

<h4>负载均衡算法</h4>
<table>
<tr><th>算法</th><th>原理</th><th>适用场景</th></tr>
<tr><td><strong>轮询</strong></td><td>按顺序分发请求</td><td>服务器配置相同</td></tr>
<tr><td><strong>加权轮询</strong></td><td>按权重比例分发</td><td>服务器配置不同</td></tr>
<tr><td><strong>IP Hash</strong></td><td>同 IP 发到同一后端</td><td>有会话状态（不推荐）</td></tr>
<tr><td><strong>最少连接</strong></td><td>发给当前连接数最少的</td><td>请求处理时间差异大</td></tr>
<tr><td><strong>随机</strong></td><td>随机选择</td><td>简单场景</td></tr>
</table>

<!-- ───────────────────── 第七节 ───────────────────── -->
<h3>七、防火墙与安全组</h3>

<p>防火墙是网络安全的第一道防线——决定哪些流量可以进出服务器。</p>

<h4>7.1 iptables 规则链</h4>
<div class="diagram">
 ┌──────────────────── iptables 数据包流向 ────────────────────┐
 │                                                              │
 │  网络数据包                                                   │
 │      │                                                       │
 │      ▼                                                       │
 │  ┌──────────┐   目的地是本机?   ┌──────────┐                 │
 │  │<span class="hl">PREROUTING</span>│──── 是 ───────────▶│ <span class="hl2">INPUT</span>    │──▶ 本机进程     │
 │  └────┬─────┘                   └──────────┘                 │
 │       │ 否                                                    │
 │       ▼                                                       │
 │  ┌──────────┐                   ┌──────────┐                 │
 │  │ <span class="hl3">FORWARD</span>  │──────────────────▶│<span class="hl3">POSTROUTING</span>│──▶ 转发出去     │
 │  └──────────┘                   └──────────┘                 │
 │                                       ▲                       │
 │  本机进程 ──▶ ┌──────────┐            │                       │
 │              │ <span class="hl2">OUTPUT</span>   │────────────┘                       │
 │              └──────────┘                                     │
 └──────────────────────────────────────────────────────────────┘
</div>

<pre><code># iptables 基础操作
iptables -L -n -v                        # 查看所有规则
iptables -A INPUT -p tcp --dport 22 -j ACCEPT    # 允许 SSH
iptables -A INPUT -p tcp --dport 80 -j ACCEPT    # 允许 HTTP
iptables -A INPUT -p tcp --dport 443 -j ACCEPT   # 允许 HTTPS
iptables -A INPUT -m state --state ESTABLISHED,RELATED -j ACCEPT  # 允许已建立的连接
iptables -A INPUT -j DROP                        # 拒绝其余所有

# 现代替代：使用 ufw (Ubuntu) 或 firewalld (CentOS)
# ─── ufw ───
sudo ufw enable
sudo ufw allow 22/tcp
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw allow from 10.0.0.0/8 to any port 5432  # 只允许内网访问 PostgreSQL
sudo ufw status verbose

# ─── firewalld ───
sudo firewall-cmd --add-service=http --permanent
sudo firewall-cmd --add-port=8080/tcp --permanent
sudo firewall-cmd --reload</code></pre>

<h4>7.2 云安全组规则示例</h4>
<table>
<tr><th>规则</th><th>协议</th><th>端口</th><th>来源</th><th>说明</th></tr>
<tr><td>入站</td><td>TCP</td><td>22</td><td>公司 IP (203.x.x.x/32)</td><td>SSH 仅限公司</td></tr>
<tr><td>入站</td><td>TCP</td><td>80, 443</td><td>0.0.0.0/0</td><td>Web 公开访问</td></tr>
<tr><td>入站</td><td>TCP</td><td>5432</td><td>sg-app (应用安全组)</td><td>数据库仅限应用访问</td></tr>
<tr><td>出站</td><td>ALL</td><td>ALL</td><td>0.0.0.0/0</td><td>允许所有出站</td></tr>
</table>

<div class="callout warn">
<strong>安全原则：</strong>默认拒绝所有入站，只开放必要端口。数据库端口（3306/5432/6379）绝不对公网开放。SSH 限制来源 IP。
</div>

<!-- ───────────────────── 第八节 ───────────────────── -->
<h3>八、网络排错工具箱</h3>

<p>网络问题是最难排查的问题之一——因为看不见摸不着。但掌握以下工具，你就有了"X光透视眼"。</p>

<div class="diagram">
 ┌────────────────── 网络排错工具箱 ──────────────────┐
 │                                                     │
 │  <span class="hl">Layer 3 (网络层)</span>                                  │
 │    ping     ── 连通性测试                            │
 │    traceroute── 路径追踪                            │
 │    mtr      ── ping + traceroute 结合              │
 │                                                     │
 │  <span class="hl2">Layer 4 (传输层)</span>                                  │
 │    ss / netstat ── 端口和连接状态                   │
 │    telnet/nc ── 端口连通测试                        │
 │    tcpdump   ── 抓包分析                            │
 │                                                     │
 │  <span class="hl3">Layer 7 (应用层)</span>                                  │
 │    curl      ── HTTP 请求测试                       │
 │    wget      ── 下载测试                            │
 │    dig/nslookup ── DNS 查询                         │
 │                                                     │
 └─────────────────────────────────────────────────────┘
</div>

<pre><code># ─── ping：连通性测试 ───
ping -c 4 google.com                # 发4个包
ping -c 4 -W 2 10.0.1.100          # 超时2秒

# ─── traceroute：路径追踪 ───
traceroute google.com               # 查看经过的路由节点
mtr google.com                      # 持续追踪（更直观）

# ─── ss：端口和连接状态 ───
ss -tlnp                            # 谁在监听哪些端口
ss -tn state established            # 已建立的连接
ss -tn dst 10.0.1.100               # 到特定目标的连接

# ─── nc (netcat)：端口测试 ───
nc -zv 10.0.1.100 80                # 测试80端口是否开放
nc -zv 10.0.1.100 5432              # 测试数据库端口

# ─── tcpdump：抓包 ───
tcpdump -i eth0 port 80             # 抓取80端口流量
tcpdump -i any host 10.0.1.100      # 抓取特定主机流量
tcpdump -i eth0 -w capture.pcap     # 保存为文件（用 Wireshark 分析）

# ─── curl：HTTP 测试 ───
curl -I https://example.com         # 只看响应头
curl -v https://api.example.com     # 详细模式
curl -s -o /dev/null -w "%{http_code} %{time_total}s\n" https://example.com
# 状态码 + 总耗时

# ─── 综合排错流程 ───
# 1. 能 ping 通吗？ → 网络层连通
# 2. 端口开放吗？   → nc -zv host port
# 3. 服务在跑吗？   → ss -tlnp | grep port
# 4. 防火墙挡了吗？ → iptables -L / ufw status
# 5. DNS 解析对吗？ → dig domain
# 6. HTTP 响应对吗？→ curl -v URL</code></pre>

<div class="callout tip">
<strong>排错金句：</strong>"从下往上排，从近到远排。"先检查本机网络层（ping），再检查传输层（端口），最后检查应用层（HTTP）。先检查本机，再检查目标，最后检查中间路由。
</div>

<!-- ───────────────────── 第九节 ───────────────────── -->
<h3>九、代理与反向代理</h3>

<p>代理（Proxy）在 DevOps 架构中无处不在。理解正向代理和反向代理的区别，是理解现代 Web 架构的关键。</p>

<h4>9.1 正向代理 vs 反向代理</h4>
<div class="diagram">
 <span class="hl">正向代理（Forward Proxy）</span>— 代理客户端
 ┌──────────────────────────────────────────────┐
 │                                               │
 │  客户端A ──┐                                  │
 │            ├──▶ [<span class="hl">正向代理</span>] ──▶ 互联网/服务器  │
 │  客户端B ──┘                                  │
 │                                               │
 │  场景：翻墙、公司上网审计、缓存加速           │
 │  客户端知道代理存在，服务器不知道              │
 └──────────────────────────────────────────────┘

 <span class="hl2">反向代理（Reverse Proxy）</span>— 代理服务器
 ┌──────────────────────────────────────────────┐
 │                                               │
 │               ┌──▶ Server A (:8080)           │
 │  客户端 ──▶ [<span class="hl2">反向代理</span>] ──▶ Server B (:8081)  │
 │               └──▶ Server C (:8082)           │
 │                                               │
 │  场景：负载均衡、SSL终止、路径路由、缓存     │
 │  客户端不知道后端服务器，只看到代理            │
 └──────────────────────────────────────────────┘
</div>

<h4>9.2 Nginx 反向代理配置</h4>
<pre><code># /etc/nginx/conf.d/reverse-proxy.conf
server {
    listen 80;
    server_name mysite.com;

    # 主站 → 前端应用
    location / {
        proxy_pass http://127.0.0.1:3000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    # API → 后端服务
    location /api/ {
        proxy_pass http://127.0.0.1:8080/;
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-Proto $scheme;
        # 注意 proxy_pass 末尾的 / — 会去掉 /api 前缀
    }

    # WebSocket 代理
    location /ws/ {
        proxy_pass http://127.0.0.1:8080;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
    }

    # 静态文件直接返回
    location /static/ {
        alias /var/www/static/;
        expires 30d;
    }
}

# HTTPS + SSL 终止
server {
    listen 443 ssl;
    server_name mysite.com;
    ssl_certificate /etc/letsencrypt/live/mysite.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/mysite.com/privkey.pem;

    location / {
        proxy_pass http://127.0.0.1:3000;
    }
}
server {
    listen 80;
    server_name mysite.com;
    return 301 https://$host$request_uri;   # HTTP 重定向到 HTTPS
}</code></pre>

<div class="callout">
<strong>反向代理的价值：</strong>① SSL 终止（后端不用管证书）；② 负载均衡；③ 路径路由（/api → 后端, / → 前端）；④ 静态文件缓存；⑤ 安全（隐藏后端架构）。
</div>

<!-- ───────────────────── 第十节 ───────────────────── -->
<h3>十、VPN 与隧道</h3>

<p>当你需要安全地访问远程内网资源，或者在不安全的网络中建立加密通道时，VPN 和隧道就派上用场了。</p>

<h4>10.1 VPN 类型</h4>
<div class="diagram">
 ┌──────────────────── VPN 场景 ────────────────────┐
 │                                                   │
 │  <span class="hl">场景1：远程办公 (Client-to-Site)</span>                │
 │  ┌──────┐       ┌──────────┐    ┌────────────┐  │
 │  │ 员工  │──VPN──│ VPN网关  │────│ 公司内网   │  │
 │  │(家里) │  加密  │          │    │ 10.0.0.0/8 │  │
 │  └──────┘  隧道  └──────────┘    └────────────┘  │
 │                                                   │
 │  <span class="hl2">场景2：站点互联 (Site-to-Site)</span>                  │
 │  ┌────────┐       ┌─────────┐   ┌────────┐      │
 │  │北京机房│──VPN──│  互联网  │──VPN──│上海机房│   │
 │  │10.1.x.x│  隧道  │         │  隧道  │10.2.x.x│  │
 │  └────────┘       └─────────┘       └────────┘   │
 │                                                   │
 └───────────────────────────────────────────────────┘
</div>

<h4>10.2 WireGuard 配置示例</h4>
<pre><code># ─── 服务器端 /etc/wireguard/wg0.conf ───
[Interface]
Address = 10.10.0.1/24
ListenPort = 51820
PrivateKey = SERVER_PRIVATE_KEY
PostUp = iptables -A FORWARD -i wg0 -j ACCEPT; iptables -t nat -A POSTROUTING -o eth0 -j MASQUERADE
PostDown = iptables -D FORWARD -i wg0 -j ACCEPT; iptables -t nat -D POSTROUTING -o eth0 -j MASQUERADE

[Peer]
PublicKey = CLIENT_PUBLIC_KEY
AllowedIPs = 10.10.0.2/32

# ─── 客户端 /etc/wireguard/wg0.conf ───
[Interface]
Address = 10.10.0.2/24
PrivateKey = CLIENT_PRIVATE_KEY
DNS = 1.1.1.1

[Peer]
PublicKey = SERVER_PUBLIC_KEY
Endpoint = server.example.com:51820
AllowedIPs = 10.10.0.0/24, 10.0.0.0/8   # 通过VPN访问的网段
PersistentKeepalive = 25

# 启动
wg-quick up wg0
wg show                       # 查看状态</code></pre>

<h4>10.3 SSH 隧道 — 轻量级替代</h4>
<pre><code># 本地端口转发：访问本地8080 → 远程数据库5432
ssh -L 8080:db-server:5432 bastion-host
# 然后本地 psql -h localhost -p 8080 即可连接远程数据库

# 远程端口转发：让远程服务器访问你的本地服务
ssh -R 9090:localhost:3000 remote-server
# 远程服务器的 9090 → 你本地的 3000

# 动态代理（SOCKS5）
ssh -D 1080 remote-server
# 浏览器设置 SOCKS5 代理 localhost:1080，所有流量走远程服务器</code></pre>

<div class="diagram">
 <span class="hl2">SSH 本地端口转发</span>

 ┌──────────┐         ┌──────────────┐         ┌──────────┐
 │ 你的电脑  │   SSH   │  跳板机       │  内网   │ 数据库   │
 │ localhost │────────▶│  bastion     │────────▶│ db:5432  │
 │   :8080   │  加密   │              │         │          │
 └──────────┘  隧道   └──────────────┘         └──────────┘

 命令：ssh -L 8080:db:5432 user@bastion
 效果：访问 localhost:8080 = 访问 db:5432
</div>

<div class="callout tip">
<strong>选型建议：</strong>① 长期 VPN 需求用 WireGuard（性能好、配置简单）；② 临时访问内网资源用 SSH 隧道（零部署）；③ 企业级用 OpenVPN 或商业方案。
</div>
""")

network_quiz = [
    {
        "q": "TCP 三次握手的正确顺序是？",
        "opts": [
            "SYN → ACK → FIN",
            "SYN → SYN+ACK → ACK",
            "ACK → SYN → SYN+ACK",
            "FIN → FIN+ACK → ACK"
        ],
        "ans": 1,
        "explain": "TCP 三次握手：① 客户端发 SYN → ② 服务器回 SYN+ACK → ③ 客户端发 ACK。连接建立后开始数据传输。四次挥手才涉及 FIN。"
    },
    {
        "q": "CIDR 表示 10.0.1.0/24 的子网中，可用的主机 IP 数量是？",
        "opts": [
            "24 个",
            "256 个",
            "254 个",
            "255 个"
        ],
        "ans": 2,
        "explain": "/24 意味着主机部分有 8 位，即 2^8 = 256 个地址。减去网络地址（10.0.1.0）和广播地址（10.0.1.255），可用主机 IP 为 254 个。"
    },
    {
        "q": "反向代理和正向代理的主要区别是什么？",
        "opts": [
            "反向代理更安全，正向代理不安全",
            "正向代理代理客户端，反向代理代理服务器",
            "正向代理用于 HTTP，反向代理用于 TCP",
            "反向代理只能用 Nginx，正向代理只能用 Squid"
        ],
        "ans": 1,
        "explain": "正向代理站在客户端这边，帮客户端访问外部资源（客户端知道代理，服务器不知道）；反向代理站在服务器这边，帮服务器分发请求（客户端不知道真正的后端服务器）。"
    },
    {
        "q": "排查一个网站无法访问的问题，最合理的排错顺序是？",
        "opts": [
            "tcpdump → curl → ping",
            "curl → ping → ss",
            "ping → nc/telnet(端口) → curl(HTTP)",
            "重启服务器 → 看日志 → 打电话给云厂商"
        ],
        "ans": 2,
        "explain": "从下层到上层排查：① ping 测试网络层连通性 → ② nc/telnet 测试传输层端口是否开放 → ③ curl 测试应用层 HTTP 是否正常。这是 '从下往上排' 的经典思路。"
    }
]


# ════════════════════════════════════════════════════════════════════
#  Assemble the full JSON
# ════════════════════════════════════════════════════════════════════

data = {
    "overview": {
        "title": "总章：DevOps 全景",
        "subtitle": "理念先行 — 理解 DevOps 的文化、历史与完整技能图谱",
        "accent": "#38bdf8",
        "bridge_in": "",
        "bridge_out": "从理念到实践，我们的第一步是掌握 Linux — DevOps 工程师每天都在 Linux 服务器上工作。无论是部署应用、排查故障、还是编写自动化脚本，Linux 都是你最基础也最重要的武器。",
        "html": overview_html,
        "quiz": overview_quiz,
    },
    "linux": {
        "title": "Linux 篇",
        "subtitle": "服务器操作基本功 — 从文件系统到性能调优的 12 个核心技能",
        "accent": "#f59e42",
        "bridge_in": "在总章中我们了解了 DevOps 的全貌和技能树。现在我们从技能树的根基开始——Linux 是几乎所有 DevOps 工具和平台的运行环境，也是你每天打交道最多的操作系统。掌握 Linux，就是打好 DevOps 的地基。",
        "bridge_out": "你已经能在 Linux 服务器上自如操作了。但服务器不是孤岛——它们需要互相通信、对外提供服务。下一篇我们深入网络基础，理解数据如何在机器之间流动，这是理解 Docker 网络、K8S Service、负载均衡的前提。",
        "html": linux_html,
        "quiz": linux_quiz,
    },
    "network": {
        "title": "网络篇",
        "subtitle": "数据如何旅行 — 从 OSI 模型到 VPN 隧道的网络核心知识",
        "accent": "#34d399",
        "bridge_in": '上一篇我们掌握了 Linux 服务器的操作技能。但在真实的 DevOps 场景中，服务器之间的网络通信同样关键——微服务之间如何调用？用户的请求怎么到达后端？为什么有时候"服务器好好的但就是访问不了"？这些问题的答案都在网络篇。',
        "bridge_out": "网络知识让你理解了数据如何在机器之间流动。下一步，我们需要掌握代码版本控制——Git 是团队协作的基石，也是 CI/CD 流水线的起点。没有 Git，就没有自动化交付。",
        "html": network_html,
        "quiz": network_quiz,
    },
}

# ────────────────── Write JSON ──────────────────
output_path = "/workspace/training/vol_overview_linux_network.json"
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"✅ Written {output_path}  ({len(json.dumps(data, ensure_ascii=False)):,} chars)")
