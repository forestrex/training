#!/usr/bin/env python3
"""
Build script: Assembles the complete 12-lesson K8S interactive tutorial website.
Reads existing lesson HTML (1-6) from index.html, reads new lessons (7-12) from JSON files,
and generates a complete index.html with all 12 lessons, expanded content, and quizzes.
"""

import json
import re
import sys
import os

OUTFILE = '/workspace/training/index.html'

# ─────────────────────── LESSON TITLES ───────────────────────
LESSON_TITLES = [
    '1. K8S 是什么？',
    '2. Pod / Node / Cluster',
    '3. Deployment / Service / NS',
    '4. YAML 实战',
    '5. 网络与服务发现',
    '6. 存储与配置管理',
    '7. 工作负载进阶',
    '8. 弹性伸缩与资源管理',
    '9. RBAC 与安全',
    '10. Helm 包管理',
    '11. 监控与日志',
    '12. CI/CD 与 GitOps',
]

TOTAL_LESSONS = 12

# ─────────────────────── QUIZ DATA (lessons 1-6 kept, 7-12 added) ───────────────────────
QUIZ_DATA_7 = [
    { "q": "DaemonSet 的特点是什么？", "opts": ["在每个 Node 上运行一个 Pod 副本", "只在 Master 上运行", "可以自由设置 replicas 数量", "和 Deployment 完全一样"], "ans": 0, "explain": "DaemonSet 确保每个（或指定的）Node 上都恰好运行一个 Pod 副本，适合日志收集、监控 agent 等场景。" },
    { "q": "StatefulSet 与 Deployment 的核心区别是？", "opts": ["StatefulSet 更快", "StatefulSet 提供稳定的网络标识、有序部署和持久存储", "StatefulSet 不支持扩缩容", "Deployment 不能设置副本数"], "ans": 1, "explain": "StatefulSet 的 Pod 有稳定的名字（如 mysql-0, mysql-1）、有序启停和独立的持久存储，适合有状态应用。" },
    { "q": "Job 和 CronJob 的区别是？", "opts": ["Job 是一次性任务，CronJob 是定时重复任务", "它们完全一样", "CronJob 只能运行一次", "Job 会一直运行不停止"], "ans": 0, "explain": "Job 运行一次就完成，CronJob 按 cron 表达式定时创建 Job，适合定期备份、报表等任务。" },
    { "q": "以下哪个场景最适合用 DaemonSet？", "opts": ["部署 Web 前端应用", "每个 Node 上运行一个 Fluentd 日志收集器", "运行一次性的数据库迁移脚本", "部署 3 副本的 API 服务"], "ans": 1, "explain": "日志收集、监控 agent、网络插件等需要在每个 Node 上都运行的场景，最适合 DaemonSet。" },
]

QUIZ_DATA_8 = [
    { "q": "Pod 的 resources.requests 表示什么？", "opts": ["Pod 能使用的最大资源量", "Pod 启动时 K8S 保证分配的最小资源量", "Pod 实际使用的资源量", "Node 的总资源量"], "ans": 1, "explain": "requests 是 K8S 调度时保证分配给 Pod 的最低资源量，Scheduler 根据它来选择 Node。" },
    { "q": "当 Pod 内存使用超过 limits 会怎样？", "opts": ["K8S 忽略，继续运行", "Pod 被 OOMKilled（内存溢出杀死）", "自动增加 limits", "Pod 暂停运行"], "ans": 1, "explain": "内存超过 limits 会被 OOMKilled。而 CPU 超过 limits 只会被限流（throttle），不会被杀死。" },
    { "q": "HPA 的工作原理是？", "opts": ["手动增加副本数", "根据 CPU/内存等指标自动调整 Pod 副本数", "调整单个 Pod 的资源量", "根据时间自动扩缩容"], "ans": 1, "explain": "HPA 持续监控指标（如 CPU 利用率），当超过阈值时自动增加副本，低于阈值时减少副本。" },
    { "q": "HPA 和 VPA 的区别是？", "opts": ["没有区别", "HPA 调整副本数（水平），VPA 调整单个 Pod 的资源量（垂直）", "HPA 更快", "VPA 只适用于 StatefulSet"], "ans": 1, "explain": "HPA = 水平扩展（加更多 Pod），VPA = 垂直扩展（给单个 Pod 更多 CPU/内存）。大多数场景优先用 HPA。" },
]

QUIZ_DATA_9 = [
    { "q": "K8S API 请求需要经过哪三道关卡？", "opts": ["DNS → 路由 → 负载均衡", "认证(Authentication) → 鉴权(Authorization) → 准入控制(Admission)", "创建 → 调度 → 运行", "编译 → 测试 → 部署"], "ans": 1, "explain": "每个 API 请求先验证身份（认证），再检查权限（鉴权），最后通过准入控制器验证/修改请求。" },
    { "q": "Role 和 ClusterRole 的区别是？", "opts": ["没有区别", "Role 作用于单个 Namespace，ClusterRole 作用于整个集群", "Role 权限更大", "ClusterRole 只能绑定给管理员"], "ans": 1, "explain": "Role 定义 Namespace 内的权限，ClusterRole 定义集群级权限或跨 Namespace 的权限。" },
    { "q": "SecurityContext 中 runAsNonRoot: true 的作用是？", "opts": ["允许容器以 root 运行", "禁止容器以 root 用户运行，增强安全性", "让 Pod 获得 Node 的 root 权限", "关闭安全检查"], "ans": 1, "explain": "runAsNonRoot 确保容器不以 root 运行，这是安全最佳实践，防止容器逃逸带来的风险。" },
    { "q": "Pod Security Standards 的三个级别从宽松到严格排列是？", "opts": ["Restricted → Baseline → Privileged", "Privileged → Baseline → Restricted", "Low → Medium → High", "Allow → Warn → Deny"], "ans": 1, "explain": "Privileged（无限制）→ Baseline（防止已知提权）→ Restricted（最严格，最佳实践）。" },
]

QUIZ_DATA_10 = [
    { "q": "Helm 中 Chart、Release、Repository 分别是什么？", "opts": ["Chart=安装实例 Release=模板 Repository=配置", "Chart=应用包 Release=安装实例 Repository=Chart仓库", "三者是同一个东西", "Chart=镜像 Release=容器 Repository=注册表"], "ans": 1, "explain": "Chart 是应用的打包格式，Release 是 Chart 的一次安装实例，Repository 是存放 Chart 的仓库。" },
    { "q": "Helm 模板中 {{ .Values.replicaCount }} 的值从哪里来？", "opts": ["Kubernetes API", "values.yaml 文件（可被命令行覆盖）", "Docker 镜像", "自动生成"], "ans": 1, "explain": ".Values 引用 values.yaml 中的值，可以通过 --set 或 -f 在安装时覆盖。" },
    { "q": "helm upgrade --install 的作用是？", "opts": ["只能升级已有的 Release", "如果 Release 不存在就安装，存在就升级", "卸载 Release", "回滚到上一版本"], "ans": 1, "explain": "这是最常用的幂等部署命令，不管 Release 是否存在都能正确处理。" },
    { "q": "Helm 和 Kustomize 的主要区别是？", "opts": ["没有区别", "Helm 用模板引擎生成 YAML，Kustomize 用补丁叠加修改 YAML", "Kustomize 更复杂", "Helm 不支持版本管理"], "ans": 1, "explain": "Helm 通过模板 + values 生成 YAML，Kustomize 通过 base + overlays 补丁方式叠加修改，无模板语法。" },
]

QUIZ_DATA_11 = [
    { "q": "可观测性的三大支柱是什么？", "opts": ["CPU, 内存, 磁盘", "指标(Metrics), 日志(Logs), 链路追踪(Traces)", "Docker, K8S, Helm", "认证, 鉴权, 准入"], "ans": 1, "explain": "Metrics 告诉你\"发生了什么\"，Logs 告诉你\"为什么发生\"，Traces 告诉你\"在哪里发生\"。" },
    { "q": "Prometheus 采集指标的方式是？", "opts": ["应用主动推送（Push）", "Prometheus 主动拉取（Pull/Scrape）", "通过消息队列", "读取日志文件"], "ans": 1, "explain": "Prometheus 使用 Pull 模式，定期从 targets 的 /metrics 端点拉取指标数据。" },
    { "q": "kubectl logs --previous 的作用是？", "opts": ["查看未来的日志", "查看上一个崩溃容器的日志（排查 CrashLoopBackOff 必备）", "查看所有 Pod 的日志", "删除旧日志"], "ans": 1, "explain": "当容器崩溃重启后，--previous 可以看到崩溃前那个容器的日志，是排查问题的关键命令。" },
    { "q": "EFK 栈中的 F 是什么？", "opts": ["Filebeat", "Fluentd（日志采集器，常以 DaemonSet 方式部署）", "Firewall", "Function"], "ans": 1, "explain": "EFK = Elasticsearch(存储+搜索) + Fluentd(采集) + Kibana(可视化)。Fluentd 以 DaemonSet 在每个 Node 采集日志。" },
]

QUIZ_DATA_12 = [
    { "q": "GitOps 的核心理念是？", "opts": ["手动登录服务器部署", "Git 仓库是唯一真实来源，所有变更通过 Git 驱动", "只用 GUI 操作 K8S", "CI/CD 不需要版本控制"], "ans": 1, "explain": "GitOps 的核心：Git 是 Single Source of Truth，集群状态与 Git 中的声明保持同步。" },
    { "q": "蓝绿发布和金丝雀发布的区别是？", "opts": ["没有区别", "蓝绿一次性切换全部流量，金丝雀逐步增加新版本流量比例", "金丝雀更快", "蓝绿不需要两套环境"], "ans": 1, "explain": "蓝绿：两套完整环境瞬间切换。金丝雀：先给 1% 流量测试新版本，确认无误后逐步增加到 100%。" },
    { "q": "ArgoCD 的工作模式是？", "opts": ["Push 模式：CI 直接 kubectl apply", "Pull 模式：持续监控 Git 仓库，自动同步到集群", "手动触发部署", "只支持 Helm"], "ans": 1, "explain": "ArgoCD 采用 Pull 模式，持续对比 Git 中的期望状态和集群实际状态，发现差异则自动/手动同步。" },
    { "q": "为什么不建议用 latest 作为镜像标签？", "opts": ["latest 镜像更大", "latest 不明确版本，无法回滚，且可能因缓存导致部署的不是最新代码", "K8S 不支持 latest", "latest 只能在开发环境用"], "ans": 1, "explain": "latest 不是固定版本，可能在不同时间拉到不同内容，导致回滚困难和部署不可复现。推荐用 git SHA 或语义化版本。" },
]

ALL_QUIZ_DATA = {
    7: QUIZ_DATA_7, 8: QUIZ_DATA_8, 9: QUIZ_DATA_9,
    10: QUIZ_DATA_10, 11: QUIZ_DATA_11, 12: QUIZ_DATA_12,
}

# ─────────────────────── EXPANDED LESSON 4 ADDITIONS ───────────────────────
LESSON_4_EXTRA = """
<h3>7. Label 与 Selector 深入</h3>
<p>Label 是 K8S 的"万能胶水"，所有资源之间的关联都靠它。</p>
<div class="diagram"><span class="hl">Label</span> 就是键值对标签，贴在任何资源上：

  Pod:                      Service:
  labels:                   selector:
    app: web        ←匹配→    app: web
    env: prod                  (找到所有 app=web 的 Pod)
    version: v2

  Deployment:
  selector:
    matchLabels:
      app: web      ←匹配→  管理所有 app=web 的 Pod</div>
<div class="callout tip">
  <strong>最佳实践：</strong>推荐使用 <code>app.kubernetes.io/name</code>、<code>app.kubernetes.io/version</code>、<code>app.kubernetes.io/component</code> 等标准 Label。
</div>

<h3>8. 多容器 Pod 模式</h3>
<h4>Init Container — 初始化容器</h4>
<p>在主容器启动前运行，完成初始化工作（如等待数据库就绪、下载配置）：</p>
<div class="diagram">Pod 启动顺序：

  <span class="hl3">Init Container 1</span>  →  <span class="hl3">Init Container 2</span>  →  <span class="hl2">Main Container</span>
  (等待DB就绪)       (下载配置文件)       (启动应用)

  所有 Init Container <span class="hl3">按顺序运行</span>，全部成功后才启动主容器</div>
<pre><code>spec:
  <span style="color:var(--orange)">initContainers:</span>
  - name: wait-for-db
    image: busybox
    command: ['sh', '-c', 'until nc -z db-svc 3306; do sleep 2; done']
  <span style="color:var(--green)">containers:</span>
  - name: app
    image: my-app:v1</code></pre>

<h4>Sidecar 模式 — 辅助容器</h4>
<p>与主容器一起运行，提供辅助功能：</p>
<div class="diagram">常见 Sidecar 场景：

  ┌── Pod ──────────────────────────┐
  │  ┌─────────┐  ┌──────────────┐  │
  │  │ Web App │  │ Log Shipper  │  │  ← 日志收集
  │  └─────────┘  └──────────────┘  │
  │  ┌─────────┐  ┌──────────────┐  │
  │  │   API   │  │ Envoy Proxy  │  │  ← Service Mesh
  │  └─────────┘  └──────────────┘  │
  └─────────────────────────────────┘</div>

<h3>9. 资源请求与限制 (requests / limits)</h3>
<p>告诉 K8S 每个容器需要多少 CPU 和内存：</p>
<pre><code>containers:
- name: app
  image: my-app:v1
  <span style="color:var(--green)">resources:</span>
    <span style="color:var(--accent)">requests:</span>       <span style="color:var(--text2)"># 最低保证 — Scheduler 按此分配 Node</span>
      cpu: 250m      <span style="color:var(--text2)"># 0.25 核 (1000m = 1 核)</span>
      memory: 128Mi  <span style="color:var(--text2)"># 128 MiB</span>
    <span style="color:var(--orange)">limits:</span>         <span style="color:var(--text2)"># 最大上限 — 超过会被限制/杀死</span>
      cpu: 500m
      memory: 256Mi</code></pre>
<table>
  <tr><th>资源</th><th>超过 limits 会怎样？</th></tr>
  <tr><td>CPU</td><td>被限流（throttle），变慢但不会被杀</td></tr>
  <tr><td>内存</td><td>被 OOMKilled，Pod 重启</td></tr>
</table>

<h3>10. 健康检查 (Probes)</h3>
<p>K8S 怎么知道你的应用是否"健康"？通过三种探针：</p>
<table>
  <tr><th>探针类型</th><th>作用</th><th>失败后果</th></tr>
  <tr><td><code>livenessProbe</code></td><td>应用是否还活着？</td><td>重启容器</td></tr>
  <tr><td><code>readinessProbe</code></td><td>应用是否准备好接收流量？</td><td>从 Service 摘除，不转发流量</td></tr>
  <tr><td><code>startupProbe</code></td><td>应用是否完成启动？</td><td>启动期间不检查 liveness</td></tr>
</table>
<pre><code>containers:
- name: app
  image: my-app:v1
  <span style="color:var(--green)">livenessProbe:</span>
    httpGet:
      path: /healthz
      port: 8080
    initialDelaySeconds: 10   <span style="color:var(--text2)"># 启动后等 10 秒再检查</span>
    periodSeconds: 5          <span style="color:var(--text2)"># 每 5 秒检查一次</span>
  <span style="color:var(--accent)">readinessProbe:</span>
    httpGet:
      path: /ready
      port: 8080
    periodSeconds: 3</code></pre>
<div class="diagram">探针检查方式（三选一）：

  <span class="hl">httpGet</span>     访问 HTTP 端点，2xx/3xx = 健康
  <span class="hl2">tcpSocket</span>   尝试 TCP 连接，连上 = 健康
  <span class="hl3">exec</span>        执行命令，返回 0 = 健康</div>

<div class="callout warn">
  <strong>常见坑：</strong>没设 readinessProbe，滚动更新时新 Pod 还没启动完就接收流量，导致 502 错误！
</div>
"""

LESSON_5_EXTRA = """
<h3>7. Ingress TLS/HTTPS 配置</h3>
<p>生产环境必须启用 HTTPS。Ingress 支持 TLS 终止：</p>
<pre><code><span style="color:var(--accent)">apiVersion:</span> networking.k8s.io/v1
<span style="color:var(--accent)">kind:</span> Ingress
<span style="color:var(--accent)">metadata:</span>
  <span style="color:var(--accent)">name:</span> my-ingress
  <span style="color:var(--accent)">annotations:</span>
    cert-manager.io/cluster-issuer: letsencrypt  <span style="color:var(--text2)"># 自动申请证书</span>
<span style="color:var(--accent)">spec:</span>
  <span style="color:var(--green)">tls:</span>
  - <span style="color:var(--accent)">hosts:</span>
    - example.com
    <span style="color:var(--accent)">secretName:</span> example-tls   <span style="color:var(--text2)"># 证书存在 Secret 中</span>
  <span style="color:var(--accent)">rules:</span>
  - <span style="color:var(--accent)">host:</span> example.com
    <span style="color:var(--accent)">http:</span>
      <span style="color:var(--accent)">paths:</span>
      - <span style="color:var(--accent)">path:</span> /
        <span style="color:var(--accent)">pathType:</span> Prefix
        <span style="color:var(--accent)">backend:</span>
          <span style="color:var(--accent)">service:</span>
            <span style="color:var(--accent)">name:</span> web-svc
            <span style="color:var(--accent)">port:</span>
              <span style="color:var(--accent)">number:</span> 80</code></pre>
<div class="callout tip">
  <strong>cert-manager</strong> 可以自动从 Let's Encrypt 申请和续期免费证书，是生产环境标配。
</div>

<h3>8. Service Mesh 简介</h3>
<p>当微服务数量变多，服务间通信变得复杂。<strong>Service Mesh</strong>（服务网格）用 Sidecar 代理统一管理所有流量：</p>
<div class="diagram">没有 Service Mesh：         有 Service Mesh（如 Istio）：

  ┌───┐    ┌───┐            ┌───┬───┐    ┌───┬───┐
  │ A │───▶│ B │            │ A │<span class="hl2">proxy</span>│───▶│<span class="hl2">proxy</span>│ B │
  └───┘    └───┘            └───┴───┘    └───┴───┘
  应用自己处理:                Sidecar 代理统一处理:
  - 重试/超时/熔断            - 重试/超时/熔断
  - mTLS 加密                - <span class="hl">mTLS 自动加密</span>
  - 流量监控                 - <span class="hl">流量可观测</span>
  (每个应用重复写)            - <span class="hl">金丝雀发布流量控制</span></div>
<table>
  <tr><th>Service Mesh</th><th>特点</th></tr>
  <tr><td>Istio</td><td>功能最全面，学习曲线陡峭</td></tr>
  <tr><td>Linkerd</td><td>轻量简单，性能好</td></tr>
  <tr><td>Cilium</td><td>基于 eBPF，无 Sidecar，性能最好</td></tr>
</table>

<h3>9. DNS 调试实战</h3>
<p>在集群内排查 DNS 问题的常用方法：</p>
<pre><code><span style="color:var(--text2)"># 启动一个临时的调试 Pod</span>
kubectl run dns-test --rm -it --image=busybox -- sh

<span style="color:var(--text2)"># 在 Pod 内测试 DNS 解析</span>
nslookup my-svc                          <span style="color:var(--text2)"># 同 Namespace</span>
nslookup my-svc.other-ns.svc.cluster.local  <span style="color:var(--text2)"># 跨 Namespace</span>
nslookup kubernetes.default               <span style="color:var(--text2)"># K8S API 地址</span>

<span style="color:var(--text2)"># 检查 CoreDNS 是否正常</span>
kubectl get pods -n kube-system -l k8s-app=kube-dns
kubectl logs -n kube-system -l k8s-app=kube-dns</code></pre>
"""

LESSON_6_EXTRA = """
<h3>7. PV 回收策略</h3>
<p>当 PVC 被删除后，PV 会怎样？取决于 <code>persistentVolumeReclaimPolicy</code>：</p>
<table>
  <tr><th>策略</th><th>行为</th><th>适用场景</th></tr>
  <tr><td><code>Retain</code></td><td>保留数据，需手动回收</td><td>生产环境（防误删）</td></tr>
  <tr><td><code>Delete</code></td><td>自动删除底层存储</td><td>动态供给（云存储默认）</td></tr>
  <tr><td><code>Recycle</code></td><td>清空数据后复用（已废弃）</td><td>不推荐</td></tr>
</table>
<div class="callout warn">
  <strong>生产环境务必确认回收策略！</strong>默认 Delete 可能导致数据丢失。建议关键数据用 Retain + 定期备份。
</div>

<h3>8. StorageClass 动态供给实战</h3>
<pre><code><span style="color:var(--text2)"># storageclass.yaml</span>
<span style="color:var(--accent)">apiVersion:</span> storage.k8s.io/v1
<span style="color:var(--accent)">kind:</span> StorageClass
<span style="color:var(--accent)">metadata:</span>
  <span style="color:var(--accent)">name:</span> fast-ssd
<span style="color:var(--accent)">provisioner:</span> kubernetes.io/aws-ebs   <span style="color:var(--text2)"># 云提供商插件</span>
<span style="color:var(--accent)">parameters:</span>
  <span style="color:var(--accent)">type:</span> gp3
<span style="color:var(--accent)">reclaimPolicy:</span> Retain
<span style="color:var(--accent)">allowVolumeExpansion:</span> true          <span style="color:var(--text2)"># 允许扩容</span></code></pre>
<div class="diagram">动态供给流程：

  PVC (请求 10Gi, storageClassName: fast-ssd)
    │
    ▼
  StorageClass (fast-ssd) → 调用云 API
    │
    ▼
  自动创建 PV (10Gi gp3 EBS) → 绑定到 PVC → 挂载到 Pod</div>

<h3>9. 环境变量注入的三种方式汇总</h3>
<div class="diagram">方式一：<span class="hl">直接写死</span>（不推荐）
  env:
  - name: APP_ENV
    value: "production"

方式二：<span class="hl2">来自 ConfigMap</span>
  env:
  - name: APP_ENV
    valueFrom:
      configMapKeyRef:
        name: app-config
        key: APP_ENV

方式三：<span class="hl3">来自 Secret</span>
  env:
  - name: DB_PASSWORD
    valueFrom:
      secretKeyRef:
        name: db-secret
        key: DB_PASSWORD

方式四：<span class="hl">一次性导入所有</span>
  envFrom:
  - configMapRef:
      name: app-config
  - secretRef:
      name: db-secret</div>
"""

# ─────────────────────── SIMULATION COMMANDS (expanded) ───────────────────────
SIM_COMMANDS_EXTRA = {
    2: [
        { "cmd": "kubectl get nodes", "output": "NAME           STATUS   ROLES           AGE   VERSION\\nmaster-01      Ready    control-plane   30d   v1.28.2\\nworker-01      Ready    <none>          30d   v1.28.2\\nworker-02      Ready    <none>          30d   v1.28.2" },
        { "cmd": "kubectl describe node worker-01", "output": "Name:               worker-01\\nRoles:              <none>\\nLabels:             kubernetes.io/os=linux\\nCapacity:\\n  cpu:               4\\n  memory:            8Gi\\nAllocatable:\\n  cpu:               3800m\\n  memory:            7.5Gi\\nNon-terminated Pods: (12 in total)\\n  Namespace   Name              CPU Requests  Memory Requests\\n  default     my-web-abc12      250m          128Mi\\n  default     my-web-def34      250m          128Mi\\n  kube-system coredns-5d78c     100m          70Mi" },
        { "cmd": "kubectl top nodes", "output": "NAME          CPU(cores)   CPU%   MEMORY(bytes)   MEMORY%\\nmaster-01     245m         6%     1234Mi          16%\\nworker-01     892m         23%    3456Mi          45%\\nworker-02     456m         12%    2345Mi          30%" },
    ],
    3: [
        { "cmd": "kubectl get deployments", "output": "NAME     READY   UP-TO-DATE   AVAILABLE   AGE\\nmy-web   3/3     3            3           2h" },
        { "cmd": "kubectl get svc", "output": "NAME         TYPE        CLUSTER-IP     EXTERNAL-IP   PORT(S)   AGE\\nkubernetes   ClusterIP   10.96.0.1      <none>        443/TCP   5d\\nmy-web-svc   ClusterIP   10.96.45.123   <none>        80/TCP    2h" },
        { "cmd": "kubectl get namespaces", "output": "NAME              STATUS   AGE\\ndefault           Active   5d\\nkube-system       Active   5d\\nkube-public       Active   5d\\ndev               Active   2d\\nprod              Active   2d" },
        { "cmd": "kubectl scale deploy/my-web --replicas=5", "output": "deployment.apps/my-web scaled" },
    ],
}

# ─────────────────────── HELPERS ───────────────────────
def load_json_safe(path):
    """Load JSON, handling potential encoding issues."""
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

def escape_js_string(s):
    """Escape a string for embedding in a JS string literal."""
    return s.replace('\\', '\\\\').replace("'", "\\'").replace('\n', '\\n').replace('\r', '')

def quiz_to_js(quiz_dict):
    """Convert quiz dict to JS object literal string."""
    lines = []
    for lid in sorted(quiz_dict.keys()):
        qs = quiz_dict[lid]
        items = []
        for q in qs:
            opts_str = ', '.join(f"'{escape_js_string(o)}'" for o in q['opts'])
            items.append(
                f"    {{ q: '{escape_js_string(q['q'])}', "
                f"opts: [{opts_str}], "
                f"ans: {q['ans']}, "
                f"explain: '{escape_js_string(q['explain'])}' }}"
            )
        lines.append(f"  {lid}: [\n" + ',\n'.join(items) + "\n  ]")
    return '{\n' + ',\n'.join(lines) + '\n}'

def build():
    print("Loading lesson JSON files...")
    lessons_7_8 = load_json_safe('/workspace/training/lessons-7-8.json')
    lessons_9_10 = load_json_safe('/workspace/training/lessons-9-10.json')
    lessons_11_12 = load_json_safe('/workspace/training/lessons-11-12.json')

    new_lessons = {
        7: lessons_7_8.get('lesson7', {}),
        8: lessons_7_8.get('lesson8', {}),
        9: lessons_9_10.get('lesson9', {}),
        10: lessons_9_10.get('lesson10', {}),
        11: lessons_11_12.get('lesson11', {}),
        12: lessons_11_12.get('lesson12', {}),
    }

    # Read existing index.html
    with open(OUTFILE, 'r', encoding='utf-8') as f:
        html = f.read()

    # ─── 1. INJECT EXPANDED CONTENT INTO LESSONS 4, 5, 6 ───
    # Insert before the quiz section of each lesson
    for lid, extra in [(4, LESSON_4_EXTRA), (5, LESSON_5_EXTRA), (6, LESSON_6_EXTRA)]:
        marker = f'<div class="quiz-section" id="quiz-{lid}">'
        if marker in html:
            html = html.replace(marker, extra + '\n' + marker)
            print(f"  Expanded lesson {lid}")

    # ─── 2. FIX LESSON 6 NAV BUTTON TO POINT TO 7 ───
    html = html.replace(
        '<button class="nav-btn" onclick="goToLesson(5)">&larr; 上一课</button>\n  <span></span>\n</div>\n</div>\n\n</div><!-- main -->',
        '<button class="nav-btn" onclick="goToLesson(5)">&larr; 上一课</button>\n  <button class="nav-btn primary" onclick="goToLesson(7)">下一课: 工作负载进阶 &rarr;</button>\n</div>\n</div>\n\nLESSON_INJECTION_POINT\n\n</div><!-- main -->'
    )

    # ─── 3. BUILD NEW LESSON HTML (7-12) ───
    new_lesson_html_parts = []
    for lid in range(7, 13):
        data = new_lessons[lid]
        title = data.get('title', f'第{lid}课')
        subtitle = data.get('subtitle', '')
        content = data.get('html', '<p>内容加载中...</p>')
        prev_btn = f'<button class="nav-btn" onclick="goToLesson({lid-1})">&larr; 上一课</button>'
        if lid < 12:
            next_title_map = {7:'弹性伸缩与资源管理',8:'RBAC 与安全',9:'Helm 包管理',10:'监控与日志',11:'CI/CD 与 GitOps'}
            next_btn = f'<button class="nav-btn primary" onclick="goToLesson({lid+1})">下一课: {next_title_map.get(lid, "")} &rarr;</button>'
        else:
            next_btn = '<span></span>'

        # Check if content already includes quiz section
        has_quiz = f'id="quiz-{lid}"' in content
        if not has_quiz:
            quiz_html = f'''
<div class="quiz-section" id="quiz-{lid}">
  <h3>课后测验</h3>
  <div id="quiz-container-{lid}"></div>
  <button class="quiz-btn" id="quiz-submit-{lid}" onclick="submitQuiz({lid})" disabled>提交答案</button>
  <div class="quiz-result" id="quiz-result-{lid}"></div>
</div>'''
        else:
            quiz_html = ''

        graduation_html = ''
        if lid == 12:
            graduation_html = '''
<div id="graduation" style="display:none; text-align:center; padding:40px; margin:40px 0; background:var(--bg2); border-radius:var(--radius); border:2px solid var(--green);">
  <h2 style="color:var(--green); font-size:32px;">K8S 完整教程全部完成！</h2>
  <p style="font-size:18px; margin:16px 0;">你已经系统掌握了 Kubernetes 从入门到实战的核心知识：</p>
  <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px; text-align:left; max-width:600px; margin:20px auto; line-height:1.8; font-size:14px;">
    <div>1. K8S 概念与架构</div><div>7. 工作负载进阶</div>
    <div>2. Pod / Node / Cluster</div><div>8. 弹性伸缩与资源管理</div>
    <div>3. Deployment / Service / NS</div><div>9. RBAC 与安全</div>
    <div>4. YAML 实战</div><div>10. Helm 包管理</div>
    <div>5. 网络与服务发现</div><div>11. 监控与日志</div>
    <div>6. 存储与配置管理</div><div>12. CI/CD 与 GitOps</div>
  </div>
  <p style="color:var(--text2); margin-top:20px;">总得分: <span class="score-badge" id="final-score">0</span> / <span id="final-total">48</span></p>
  <p style="color:var(--text2); margin-top:12px; font-size:14px;">下一步建议：用 minikube/kind 搭建本地集群，部署一个完整的微服务项目实战！</p>
</div>'''

        lesson_block = f'''
<!-- ================= LESSON {lid} ================= -->
<div class="lesson" id="lesson-{lid}">
<h2>{title}</h2>
<p style="color:var(--text2)">{subtitle}</p>

{content}

{quiz_html}

{graduation_html}

<div class="nav-buttons">
  {prev_btn}
  {next_btn}
</div>
</div>
'''
        new_lesson_html_parts.append(lesson_block)

    # Insert new lessons
    all_new_lessons = '\n'.join(new_lesson_html_parts)
    html = html.replace('LESSON_INJECTION_POINT', all_new_lessons)

    # ─── 4. REMOVE OLD GRADUATION FROM LESSON 6 ───
    # Remove the old graduation div from lesson 6
    old_grad_start = '<div id="graduation"'
    old_grad_end = '</div>\n\n<div class="nav-buttons">\n  <button class="nav-btn" onclick="goToLesson(5)">'
    # Just remove the old graduation div - it's now in lesson 12
    import re as re_mod
    html = re_mod.sub(
        r'<div id="graduation"[^>]*style="display:none[^"]*"[^>]*>.*?</div>\s*(?=<div class="nav-buttons">)',
        '',
        html,
        count=1,
        flags=re_mod.DOTALL
    )

    # ─── 5. UPDATE JAVASCRIPT ───
    # Merge quiz data
    existing_quiz_re = r'const quizData = \{.*?\};'
    merged_quiz = {}
    # Re-extract existing quiz from the (potentially modified) html
    quiz_match = re_mod.search(r'const quizData = (\{.*?\});', html, re_mod.DOTALL)
    if quiz_match:
        # We'll rebuild the entire quizData in the new JS
        pass

    # Build combined quiz data (1-6 from existing, 7-12 from our data)
    # We parse existing quiz data entries from original and rebuild
    all_quiz_js = quiz_match.group(1) if quiz_match else '{}'
    # Append new quiz entries
    for lid in range(7, 13):
        qs = ALL_QUIZ_DATA[lid]
        items = []
        for q in qs:
            opts_str = ', '.join(f"'{escape_js_string(o)}'" for o in q['opts'])
            items.append(
                f"    {{ q: '{escape_js_string(q['q'])}', "
                f"opts: [{opts_str}], "
                f"ans: {q['ans']}, "
                f"explain: '{escape_js_string(q['explain'])}' }}"
            )
        entry = f"  {lid}: [\n" + ',\n'.join(items) + "\n  ]"
        # Insert before closing brace
        all_quiz_js = all_quiz_js.rstrip().rstrip('}') + ',\n' + entry + '\n}'

    html = re_mod.sub(r'const quizData = \{.*?\};', f'const quizData = {all_quiz_js};', html, count=1, flags=re_mod.DOTALL)

    # Update lesson titles
    titles_js = '[\n' + ',\n'.join(f"  '{t}'" for t in LESSON_TITLES) + '\n]'
    html = re_mod.sub(r'const lessonTitles = \[.*?\];', f'const lessonTitles = {titles_js};', html, count=1, flags=re_mod.DOTALL)

    # Update TOTAL_LESSONS constant in progress function
    html = html.replace("(done / 6)", f"(done / {TOTAL_LESSONS})")
    html = html.replace("学习进度 ${done}/6", f"学习进度 ${{done}}/{TOTAL_LESSONS}")
    html = html.replace("学习进度 0/6", f"学习进度 0/{TOTAL_LESSONS}")

    # Update graduation trigger (was lid === 6, now lid === 12)
    html = html.replace("if (lid === 6)", f"if (lid === {TOTAL_LESSONS})")

    # Add simulation commands for lessons with terminals
    sim_match = re_mod.search(r'const simCommands = \{.*?\};', html, re_mod.DOTALL)
    if sim_match:
        sim_js = sim_match.group(0)
        for tid, cmds in SIM_COMMANDS_EXTRA.items():
            cmds_js = json.dumps(cmds, ensure_ascii=False)
            sim_js = sim_js.rstrip().rstrip('}').rstrip(';') + f',\n  {tid}: {cmds_js}\n}};'
        html = html.replace(sim_match.group(0), sim_js)

    # Add terminals for lessons 2 and 3 (sim-panel with commands)
    # Lesson 2: add terminal before quiz
    term2_html = '''
<h3>模拟终端：查看集群状态</h3>
<div class="sim-panel">
  <div class="sim-title">K8S 模拟终端 — 点击按钮执行命令</div>
  <div class="terminal" id="term-2"></div>
  <div class="sim-controls">
    <button class="sim-btn" onclick="simCmd(2, 0)">kubectl get nodes</button>
    <button class="sim-btn" onclick="simCmd(2, 1)">kubectl describe node worker-01</button>
    <button class="sim-btn" onclick="simCmd(2, 2)">kubectl top nodes</button>
  </div>
</div>
'''
    html = html.replace('<div class="quiz-section" id="quiz-2">', term2_html + '\n<div class="quiz-section" id="quiz-2">')

    term3_html = '''
<h3>模拟终端：管理资源</h3>
<div class="sim-panel">
  <div class="sim-title">K8S 模拟终端 — 点击按钮执行命令</div>
  <div class="terminal" id="term-3"></div>
  <div class="sim-controls">
    <button class="sim-btn" onclick="simCmd(3, 0)">kubectl get deployments</button>
    <button class="sim-btn" onclick="simCmd(3, 1)">kubectl get svc</button>
    <button class="sim-btn" onclick="simCmd(3, 2)">kubectl get namespaces</button>
    <button class="sim-btn" onclick="simCmd(3, 3)">kubectl scale deploy/my-web --replicas=5</button>
  </div>
</div>
'''
    html = html.replace('<div class="quiz-section" id="quiz-3">', term3_html + '\n<div class="quiz-section" id="quiz-3">')

    # Add generic showDesc function used by new lessons
    show_desc_fn = """
// Generic description shower for new lessons
function showDesc(el, text) {
  const parent = el.closest('.arch-interactive');
  parent.querySelectorAll('.arch-node').forEach(n => n.classList.remove('highlight'));
  el.classList.add('highlight');
  let descBox = parent.querySelector('.arch-desc');
  if (!descBox) {
    descBox = document.createElement('div');
    descBox.className = 'arch-desc';
    parent.appendChild(descBox);
  }
  descBox.textContent = text;
  descBox.classList.add('show');
}
"""
    html = html.replace('// ==================== START ====================', show_desc_fn + '\n// ==================== START ====================')

    # Add section dividers in sidebar nav
    nav_section_css = """
/* Nav section dividers */
.nav-section {
  padding: 8px 20px 4px; font-size: 11px; color: var(--accent2);
  text-transform: uppercase; letter-spacing: 1px; margin-top: 8px;
  border-top: 1px solid var(--bg3);
}
"""
    html = html.replace('</style>', nav_section_css + '</style>')

    # Update buildNav to include section headers
    new_build_nav = """function buildNav() {
  const nav = document.getElementById('nav-list');
  const sections = {0: '基础篇', 6: '进阶篇', 9: '工程化篇'};
  nav.innerHTML = lessonTitles.map((t, i) => {
    let prefix = sections[i] ? `<div class="nav-section">${sections[i]}</div>` : '';
    return prefix + `<div class="nav-item" id="nav-${i+1}" onclick="goToLesson(${i+1})">
      <span class="nav-num">${i+1}</span><span>${t}</span>
    </div>`;
  }).join('');
}"""
    html = re_mod.sub(r'function buildNav\(\) \{.*?\}', new_build_nav, html, count=1, flags=re_mod.DOTALL)

    # Write output
    with open(OUTFILE, 'w', encoding='utf-8') as f:
        f.write(html)

    # Count stats
    lesson_count = html.count('class="lesson"')
    quiz_count = html.count('quiz-container-')
    print(f"\nBuild complete!")
    print(f"  Lessons: {lesson_count}")
    print(f"  Quiz sections: {quiz_count}")
    print(f"  File size: {len(html):,} bytes")
    print(f"  Output: {OUTFILE}")

if __name__ == '__main__':
    build()
