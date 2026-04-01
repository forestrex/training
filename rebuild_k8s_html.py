#!/usr/bin/env python3
"""
rebuild_k8s_html.py
Generates:
  1. k8s_lessons.html  — 12-lesson HTML fragment (lessons 1-6 inline, 7-12 from JSON)
  2. k8s_script.js     — companion JavaScript (data + engine functions)
"""

import json, os, sys

BASE = '/workspace/training'
JSON_FILES = {
    '7-8':  os.path.join(BASE, 'lessons-7-8.json'),
    '9-10': os.path.join(BASE, 'lessons-9-10.json'),
    '11-12': os.path.join(BASE, 'lessons-11-12.json'),
}
OUT_HTML = os.path.join(BASE, 'k8s_lessons.html')
OUT_JS   = os.path.join(BASE, 'k8s_script.js')

# ════════════════════════════════════════════════════════════════
# LESSON TITLES
# ════════════════════════════════════════════════════════════════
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

# ════════════════════════════════════════════════════════════════
# QUIZ DATA  (lessons 1-12, 4 questions each)
# ════════════════════════════════════════════════════════════════
QUIZ = {
    1: [
        {"q":"K8S 本质上是什么？","opts":["容器运行时，和 Docker 一样","容器编排系统，管理大规模容器的调度、自愈、扩缩容","Docker 的新版本","一个云服务器提供商"],"ans":1,"explain":"K8S 是容器编排系统，它在 Docker 等容器运行时之上，负责管理和调度大量容器。"},
        {"q":"K8S 的“自愈能力”指的是什么？","opts":["自动修复代码 Bug","容器崩溃后自动重启或重新调度","自动备份数据库","自动升级操作系统"],"ans":1,"explain":"自愈 = 容器挂了自动重启，Node 宕机了自动将 Pod 调度到健康的 Node。"},
        {"q":"什么场景下最适合引入 K8S？","opts":["单机运行 1 个容器","多台机器运行多个容器，需要自动管理","只写前端页面","只需要一个数据库"],"ans":1,"explain":"K8S 解决的是多机器多容器场景下的管理问题。单机单容器用 Docker 就够了。"},
        {"q":"Docker 和 K8S 的关系是？","opts":["K8S 是 Docker 的替代品","Docker 打包应用，K8S 管理运行这些打包好的应用","它们是同一个东西","K8S 只能配合 Docker 使用"],"ans":1,"explain":"Docker 负责打包和运行容器，K8S 负责编排和管理这些容器。K8S 也支持 containerd 等其他运行时。"},
    ],
    2: [
        {"q":"Cluster、Node、Pod 的包含关系是？","opts":["Pod > Node > Cluster","Cluster > Node > Pod","三者是并列关系"],"ans":1,"explain":"一个 Cluster 包含多个 Node，每个 Node 上运行多个 Pod。"},
        {"q":"谁来决定新创建的 Pod 放在哪个 Node 上？","opts":["kubelet","Master Node 上的 Scheduler","Pod 自己决定","随机分配"],"ans":1,"explain":"Scheduler 是 Master 上的组件，负责根据资源余量和约束规则选择最合适的 Node。"},
        {"q":"同一个 Pod 内的两个容器如何通信？","opts":["通过外部 IP","通过 localhost 直接通信","必须通过 Service","无法通信"],"ans":1,"explain":"同一个 Pod 内的容器共享网络命名空间，通过 localhost 即可互通。"},
        {"q":"etcd 在 K8S 中的作用是？","opts":["运行容器","存储集群所有数据（Pod、Service 等的状态）","转发网络流量","构建容器镜像"],"ans":1,"explain":"etcd 是 K8S 的分布式键值数据库，所有集群状态信息都存储在其中。"},
    ],
    3: [
        {"q":"为什么不应该直接创建 Pod？","opts":["Pod 创建后不能修改","直接创建的 Pod 挂了不会自动恢复，应该用 Deployment","直接创建 Pod 会更慢","Pod 只能通过 YAML 创建"],"ans":1,"explain":"直接创建的 Pod 是“孤儿”，没有控制器管理。Deployment 能确保 Pod 挂了自动重建。"},
        {"q":"Service 的核心作用是？","opts":["运行容器","为一组 Pod 提供固定访问地址和负载均衡","存储数据","监控 Pod 状态"],"ans":1,"explain":"Service 为动态变化的 Pod 提供稳定的访问入口，并自动在多个 Pod 间做负载均衡。"},
        {"q":"只需要集群内部访问的微服务应该用哪种 Service？","opts":["NodePort","ClusterIP（默认类型）","LoadBalancer","ExternalName"],"ans":1,"explain":"ClusterIP 是默认类型，只在集群内部可访问，最适合微服务间通信。"},
        {"q":"Namespace 的作用是？","opts":["物理隔离不同机器","逻辑隔离资源，允许不同环境使用同名资源","加密网络通信","限制 CPU 使用"],"ans":1,"explain":"Namespace 提供逻辑隔离，不同 Namespace 下可以有同名资源，也可以设置资源配额。"},
    ],
    4: [
        {"q":"K8S YAML 的四大核心字段是？","opts":["name, type, config, data","apiVersion, kind, metadata, spec","version, resource, labels, template","api, object, meta, definition"],"ans":1,"explain":"记住 “A K M S”：apiVersion, kind, metadata, spec。每个 K8S 资源都包含这四个字段。"},
        {"q":"Deployment 和 Service 通过什么机制关联？","opts":["通过名字必须相同","通过 Label 和 Selector 匹配","通过 IP 地址","通过端口号"],"ans":1,"explain":"Service 的 selector 匹配 Pod 的 label，这种松耦合方式是 K8S 的核心设计。"},
        {"q":"YAML 中缩进应该使用？","opts":["Tab 键","空格（推荐 2 个）","都可以","不需要缩进"],"ans":1,"explain":"YAML 规范不允许使用 Tab，必须用空格缩进。这是新手最常见的坑！"},
        {"q":"滚动更新（Rolling Update）的过程是？","opts":["先停掉所有旧 Pod，再启动新的","逐步创建新 Pod，确认健康后再停旧 Pod","直接替换容器内的进程","需要手动一个个替换"],"ans":1,"explain":"滚动更新是先启动新的、再停旧的，确保过程中始终有 Pod 在服务，用户零停机。"},
    ],
    5: [
        {"q":"在同一个 Namespace 内，Service A 如何访问 Service B？","opts":["必须用完整 IP 地址","直接用服务名：http://service-b","必须用完整 FQDN","无法直接访问"],"ans":1,"explain":"同一 Namespace 内，K8S DNS 允许直接用服务名访问，最简洁方便。"},
        {"q":"Ingress 解决什么问题？","opts":["Pod 之间的通信","用一个入口管理多个 Service 的路由（基于域名/路径）","存储数据","容器内部网络"],"ans":1,"explain":"Ingress 是 L7 负载均衡器，可以根据域名和路径将流量路由到不同的 Service，节省资源。"},
        {"q":"从外部到 Pod 的完整流量路径是？","opts":["用户 → Pod（直接到达）","用户 → DNS → LB → Ingress → Service → Pod","用户 → Node → 容器","用户 → Master → Pod"],"ans":1,"explain":"完整路径：DNS 解析 → 负载均衡器 → Ingress Controller → Service → Pod。"},
        {"q":"NetworkPolicy 的作用是？","opts":["加速网络","控制 Pod 之间的网络访问权限","创建虚拟网络","配置 DNS"],"ans":1,"explain":"NetworkPolicy 像防火墙，默认所有 Pod 互通，通过 NetworkPolicy 可以限制谁能访问谁。"},
    ],
    6: [
        {"q":"为什么 Pod 需要持久化存储？","opts":["让 Pod 运行更快","Pod 重启后容器内数据会丢失，需要外部存储持久化","操作系统要求","为了节省内存"],"ans":1,"explain":"容器的文件系统是临时的，Pod 重启或重建后数据全部丢失。PV/PVC 解决了这个问题。"},
        {"q":"PV 和 PVC 的关系是？","opts":["PV 和 PVC 是同一个东西","PV 是管理员准备的存储，PVC 是用户的存储申请，两者绑定后使用","PV 是 Pod 的别名","PVC 创建 PV"],"ans":1,"explain":"PV = 一块可用的存储（管理员或 StorageClass 创建），PVC = 用户的使用申请。K8S 自动匹配绑定。"},
        {"q":"ConfigMap 和 Secret 的主要区别是？","opts":["ConfigMap 更大","ConfigMap 存普通配置，Secret 存敏感数据（Base64 编码 + 更严格的访问控制）","没有区别","Secret 只能存密码"],"ans":1,"explain":"ConfigMap 存明文配置，Secret 存敏感信息（Base64编码）。Secret 可以配合 RBAC 做更严格的权限管理。"},
        {"q":"Base64 编码（Secret 使用的）是加密吗？","opts":["是，非常安全","不是，只是编码。真正的安全需要配合 RBAC 和加密存储","是轻量级加密","只有 K8S 能解码"],"ans":1,"explain":"Base64 只是编码格式，任何人都能解码。Secret 的安全需要靠 RBAC 权限控制 + etcd 加密等机制。"},
    ],
    7: [
        {"q":"DaemonSet 的特点是什么？","opts":["在每个 Node 上运行一个 Pod 副本","只在 Master 上运行","可以自由设置 replicas 数量","和 Deployment 完全一样"],"ans":0,"explain":"DaemonSet 确保每个（或指定的）Node 上都恰好运行一个 Pod 副本，适合日志收集、监控 agent 等场景。"},
        {"q":"StatefulSet 与 Deployment 的核心区别是？","opts":["StatefulSet 更快","StatefulSet 提供稳定的网络标识、有序部署和持久存储","StatefulSet 不支持扩缩容","Deployment 不能设置副本数"],"ans":1,"explain":"StatefulSet 的 Pod 有稳定的名字（如 mysql-0, mysql-1）、有序启停和独立的持久存储，适合有状态应用。"},
        {"q":"Job 和 CronJob 的区别是？","opts":["Job 是一次性任务，CronJob 是定时重复任务","它们完全一样","CronJob 只能运行一次","Job 会一直运行不停止"],"ans":0,"explain":"Job 运行一次就完成，CronJob 按 cron 表达式定时创建 Job，适合定期备份、报表等任务。"},
        {"q":"以下哪个场景最适合用 DaemonSet？","opts":["部署 Web 前端应用","每个 Node 上运行一个 Fluentd 日志收集器","运行一次性的数据库迁移脚本","部署 3 副本的 API 服务"],"ans":1,"explain":"日志收集、监控 agent、网络插件等需要在每个 Node 上都运行的场景，最适合 DaemonSet。"},
    ],
    8: [
        {"q":"Pod 的 resources.requests 表示什么？","opts":["Pod 能使用的最大资源量","Pod 启动时 K8S 保证分配的最小资源量","Pod 实际使用的资源量","Node 的总资源量"],"ans":1,"explain":"requests 是 K8S 调度时保证分配给 Pod 的最低资源量，Scheduler 根据它来选择 Node。"},
        {"q":"当 Pod 内存使用超过 limits 会怎样？","opts":["K8S 忽略，继续运行","Pod 被 OOMKilled（内存溢出杀死）","自动增加 limits","Pod 暂停运行"],"ans":1,"explain":"内存超过 limits 会被 OOMKilled。而 CPU 超过 limits 只会被限流（throttle），不会被杀死。"},
        {"q":"HPA 的工作原理是？","opts":["手动增加副本数","根据 CPU/内存等指标自动调整 Pod 副本数","调整单个 Pod 的资源量","根据时间自动扩缩容"],"ans":1,"explain":"HPA 持续监控指标（如 CPU 利用率），当超过阈值时自动增加副本，低于阈值时减少副本。"},
        {"q":"HPA 和 VPA 的区别是？","opts":["没有区别","HPA 调整副本数（水平），VPA 调整单个 Pod 的资源量（垂直）","HPA 更快","VPA 只适用于 StatefulSet"],"ans":1,"explain":"HPA = 水平扩展（加更多 Pod），VPA = 垂直扩展（给单个 Pod 更多 CPU/内存）。大多数场景优先用 HPA。"},
    ],
    9: [
        {"q":"K8S API 请求需要经过哪三道关卡？","opts":["DNS → 路由 → 负载均衡","认证(Authentication) → 鉴权(Authorization) → 准入控制(Admission)","创建 → 调度 → 运行","编译 → 测试 → 部署"],"ans":1,"explain":"每个 API 请求先验证身份（认证），再检查权限（鉴权），最后通过准入控制器验证/修改请求。"},
        {"q":"Role 和 ClusterRole 的区别是？","opts":["没有区别","Role 作用于单个 Namespace，ClusterRole 作用于整个集群","Role 权限更大","ClusterRole 只能绑定给管理员"],"ans":1,"explain":"Role 定义 Namespace 内的权限，ClusterRole 定义集群级权限或跨 Namespace 的权限。"},
        {"q":"SecurityContext 中 runAsNonRoot: true 的作用是？","opts":["允许容器以 root 运行","禁止容器以 root 用户运行，增强安全性","让 Pod 获得 Node 的 root 权限","关闭安全检查"],"ans":1,"explain":"runAsNonRoot 确保容器不以 root 运行，这是安全最佳实践，防止容器逃逸带来的风险。"},
        {"q":"Pod Security Standards 的三个级别从宽松到严格排列是？","opts":["Restricted → Baseline → Privileged","Privileged → Baseline → Restricted","Low → Medium → High","Allow → Warn → Deny"],"ans":1,"explain":"Privileged（无限制）→ Baseline（防止已知提权）→ Restricted（最严格，最佳实践）。"},
    ],
    10: [
        {"q":"Helm 中 Chart、Release、Repository 分别是什么？","opts":["Chart=安装实例 Release=模板 Repository=配置","Chart=应用包 Release=安装实例 Repository=Chart仓库","三者是同一个东西","Chart=镜像 Release=容器 Repository=注册表"],"ans":1,"explain":"Chart 是应用的打包格式，Release 是 Chart 的一次安装实例，Repository 是存放 Chart 的仓库。"},
        {"q":"Helm 模板中 {{ .Values.replicaCount }} 的值从哪里来？","opts":["Kubernetes API","values.yaml 文件（可被命令行覆盖）","Docker 镜像","自动生成"],"ans":1,"explain":".Values 引用 values.yaml 中的值，可以通过 --set 或 -f 在安装时覆盖。"},
        {"q":"helm upgrade --install 的作用是？","opts":["只能升级已有的 Release","如果 Release 不存在就安装，存在就升级","卸载 Release","回滚到上一版本"],"ans":1,"explain":"这是最常用的幂等部署命令，不管 Release 是否存在都能正确处理。"},
        {"q":"Helm 和 Kustomize 的主要区别是？","opts":["没有区别","Helm 用模板引擎生成 YAML，Kustomize 用补丁叠加修改 YAML","Kustomize 更复杂","Helm 不支持版本管理"],"ans":1,"explain":"Helm 通过模板 + values 生成 YAML，Kustomize 通过 base + overlays 补丁方式叠加修改，无模板语法。"},
    ],
    11: [
        {"q":"可观测性的三大支柱是什么？","opts":["CPU, 内存, 磁盘","指标(Metrics), 日志(Logs), 链路追踪(Traces)","Docker, K8S, Helm","认证, 鉴权, 准入"],"ans":1,"explain":"Metrics 告诉你\"发生了什么\"，Logs 告诉你\"为什么发生\"，Traces 告诉你\"在哪里发生\"。"},
        {"q":"Prometheus 采集指标的方式是？","opts":["应用主动推送（Push）","Prometheus 主动拉取（Pull/Scrape）","通过消息队列","读取日志文件"],"ans":1,"explain":"Prometheus 使用 Pull 模式，定期从 targets 的 /metrics 端点拉取指标数据。"},
        {"q":"kubectl logs --previous 的作用是？","opts":["查看未来的日志","查看上一个崩溃容器的日志（排查 CrashLoopBackOff 必备）","查看所有 Pod 的日志","删除旧日志"],"ans":1,"explain":"当容器崩溃重启后，--previous 可以看到崩溃前那个容器的日志，是排查问题的关键命令。"},
        {"q":"EFK 栈中的 F 是什么？","opts":["Filebeat","Fluentd（日志采集器，常以 DaemonSet 方式部署）","Firewall","Function"],"ans":1,"explain":"EFK = Elasticsearch(存储+搜索) + Fluentd(采集) + Kibana(可视化)。Fluentd 以 DaemonSet 在每个 Node 采集日志。"},
    ],
    12: [
        {"q":"GitOps 的核心理念是？","opts":["手动登录服务器部署","Git 仓库是唯一真实来源，所有变更通过 Git 驱动","只用 GUI 操作 K8S","CI/CD 不需要版本控制"],"ans":1,"explain":"GitOps 的核心：Git 是 Single Source of Truth，集群状态与 Git 中的声明保持同步。"},
        {"q":"蓝绿发布和金丝雀发布的区别是？","opts":["没有区别","蓝绿一次性切换全部流量，金丝雀逐步增加新版本流量比例","金丝雀更快","蓝绿不需要两套环境"],"ans":1,"explain":"蓝绿：两套完整环境瞬间切换。金丝雀：先给 1% 流量测试新版本，确认无误后逐步增加到 100%。"},
        {"q":"ArgoCD 的工作模式是？","opts":["Push 模式：CI 直接 kubectl apply","Pull 模式：持续监控 Git 仓库，自动同步到集群","手动触发部署","只支持 Helm"],"ans":1,"explain":"ArgoCD 采用 Pull 模式，持续对比 Git 中的期望状态和集群实际状态，发现差异则自动/手动同步。"},
        {"q":"为什么不建议用 latest 作为镜像标签？","opts":["latest 镜像更大","latest 不明确版本，无法回滚，且可能因缓存导致部署的不是最新代码","K8S 不支持 latest","latest 只能在开发环境用"],"ans":1,"explain":"latest 不是固定版本，可能在不同时间拉到不同内容，导致回滚困难和部署不可复现。推荐用 git SHA 或语义化版本。"},
    ],
}

# ════════════════════════════════════════════════════════════════
# SIMULATION COMMANDS
# ════════════════════════════════════════════════════════════════
SIM_COMMANDS = {
    1: [
        {"cmd":"kubectl apply -f deployment.yaml","output":"deployment.apps/my-web created"},
        {"cmd":"kubectl get pods","output":"NAME                      READY   STATUS    RESTARTS   AGE\\nmy-web-6d8f7b5d4c-abc12   1/1     Running   0          12s\\nmy-web-6d8f7b5d4c-def34   1/1     Running   0          12s\\nmy-web-6d8f7b5d4c-ghi56   1/1     Running   0          12s"},
        {"cmd":"kubectl apply -f service.yaml","output":"service/my-web-svc created"},
        {"cmd":"kubectl get svc","output":"NAME         TYPE        CLUSTER-IP     EXTERNAL-IP   PORT(S)   AGE\\nkubernetes   ClusterIP   10.96.0.1      <none>        443/TCP   5d\\nmy-web-svc   ClusterIP   10.96.45.123   <none>        80/TCP    3s"},
        {"cmd":"kubectl describe deployment my-web","output":"Name:                   my-web\\nNamespace:              default\\nSelector:               app=web\\nReplicas:               3 desired | 3 updated | 3 total | 3 available\\nStrategyType:           RollingUpdate\\nPod Template:\\n  Labels:  app=web\\n  Containers:\\n   nginx:\\n    Image:  nginx:1.24\\n    Port:   80/TCP"},
    ],
    2: [
        {"cmd":"kubectl get nodes","output":"NAME           STATUS   ROLES           AGE   VERSION\\nmaster-01      Ready    control-plane   30d   v1.28.2\\nworker-01      Ready    <none>          30d   v1.28.2\\nworker-02      Ready    <none>          30d   v1.28.2"},
        {"cmd":"kubectl describe node worker-01","output":"Name:               worker-01\\nRoles:              <none>\\nLabels:             kubernetes.io/os=linux\\nCapacity:\\n  cpu:               4\\n  memory:            8Gi\\nAllocatable:\\n  cpu:               3800m\\n  memory:            7.5Gi"},
        {"cmd":"kubectl top nodes","output":"NAME          CPU(cores)   CPU%   MEMORY(bytes)   MEMORY%\\nmaster-01     245m         6%     1234Mi          16%\\nworker-01     892m         23%    3456Mi          45%\\nworker-02     456m         12%    2345Mi          30%"},
    ],
    3: [
        {"cmd":"kubectl get deployments","output":"NAME     READY   UP-TO-DATE   AVAILABLE   AGE\\nmy-web   3/3     3            3           2h"},
        {"cmd":"kubectl get svc","output":"NAME         TYPE        CLUSTER-IP     EXTERNAL-IP   PORT(S)   AGE\\nkubernetes   ClusterIP   10.96.0.1      <none>        443/TCP   5d\\nmy-web-svc   ClusterIP   10.96.45.123   <none>        80/TCP    2h"},
        {"cmd":"kubectl get namespaces","output":"NAME              STATUS   AGE\\ndefault           Active   5d\\nkube-system       Active   5d\\nkube-public       Active   5d\\ndev               Active   2d\\nprod              Active   2d"},
        {"cmd":"kubectl scale deploy/my-web --replicas=5","output":"deployment.apps/my-web scaled"},
    ],
}

# ════════════════════════════════════════════════════════════════
# LESSONS 1-6 : INLINE HTML CONTENT
# ════════════════════════════════════════════════════════════════

LESSON_1_HTML = r'''
<h3>1. 先讲一个故事 — 餐厅比喻</h3>
<p>想象你开了一家餐厅：</p>
<table>
  <tr><th>阶段</th><th>做法</th><th>对应技术</th></tr>
  <tr><td>初创期</td><td>你一个人又做菜又端盘子</td><td>一台服务器跑所有程序</td></tr>
  <tr><td>发展期</td><td>雇了几个厨师，但你亲自安排谁做什么菜</td><td>手动管理多台服务器</td></tr>
  <tr><td>连锁期</td><td>雇了一个<strong>总经理</strong>，他自动调度所有厨师</td><td><strong>Kubernetes (K8S)</strong></td></tr>
</table>
<div class="callout">
  <strong>Kubernetes（K8S）就是那个"总经理"</strong>，它帮你自动管理成百上千个容器化应用。<br>
  K8S 名字由来：Kubernetes 首字母 K 和尾字母 s 之间有 8 个字母，所以简称 K8S。
</div>

<h3>2. 在 K8S 之前：传统 / VM / 容器 对比</h3>
<div class="diagram">
<span class="hl3">传统部署</span>            <span class="hl2">虚拟机部署</span>           <span class="hl">容器部署</span>
┌──────────┐    ┌──────────┐     ┌──────────┐
│ App A    │    │ VM1: AppA│     │ 容器A    │
│ App B    │    │ VM2: AppB│     │ 容器B    │
│ App C    │    │ VM3: AppC│     │ 容器C    │
│──────────│    │──────────│     │──────────│
│ 一个 OS  │    │ 各自 OS  │     │ 共享 OS  │
│ 一台机器 │    │ 资源浪费 │     │ 轻量快速 │
└──────────┘    └──────────┘     └──────────┘
</div>
<table>
  <tr><th>对比项</th><th>传统部署</th><th>虚拟机</th><th>容器</th></tr>
  <tr><td>隔离性</td><td>无</td><td>强（独立OS）</td><td>进程级隔离</td></tr>
  <tr><td>启动速度</td><td>分钟</td><td>分钟</td><td><strong>秒级</strong></td></tr>
  <tr><td>资源占用</td><td>—</td><td>GB级</td><td><strong>MB级</strong></td></tr>
  <tr><td>环境一致性</td><td>差</td><td>一般</td><td><strong>完全一致</strong></td></tr>
</table>
<p><strong>Docker 容器</strong>解决了"我的电脑上能跑，你的不行"的问题：把应用 + 依赖 + 配置打包成一个<strong>镜像</strong>，运行起来就是<strong>容器</strong>。</p>

<h3>3. 那为什么还需要 K8S？</h3>
<p>当你只有 1~2 个容器时，<code>docker run</code> 就够了。但当你有<strong>几十、几百个容器</strong>时：</p>
<table>
  <tr><th>问题</th><th>举例</th></tr>
  <tr><td>容器挂了怎么办？</td><td>凌晨3点一个容器崩溃了，谁来重启？</td></tr>
  <tr><td>流量突增怎么办？</td><td>双十一来了，需要从3个实例扩到30个</td></tr>
  <tr><td>怎么分配到不同机器？</td><td>50个容器，10台机器，谁跑在哪？</td></tr>
  <tr><td>怎么更新不停机？</td><td>新版本上线，用户不能感知到中断</td></tr>
  <tr><td>容器之间怎么通信？</td><td>A 服务怎么找到 B 服务的地址？</td></tr>
</table>
<p><strong>K8S 就是来解决这些问题的！</strong></p>

<h3>4. K8S 核心能力一览</h3>
<div class="diagram">
┌─────────────────────────────────────────────┐
│          <span class="hl">Kubernetes 七大核心能力</span>             │
├─────────────────────────────────────────────┤
│                                             │
│  ① <span class="hl2">自动调度</span>    容器放到哪台机器？K8S 决定   │
│                                             │
│  ② <span class="hl2">自愈能力</span>    容器挂了？自动重启/替换      │
│                                             │
│  ③ <span class="hl2">弹性伸缩</span>    流量大了自动扩容，小了缩容   │
│                                             │
│  ④ <span class="hl2">滚动更新</span>    新版本逐步替换旧版本         │
│                                             │
│  ⑤ <span class="hl2">服务发现</span>    容器之间自动找到彼此         │
│                                             │
│  ⑥ <span class="hl2">配置管理</span>    密码、配置统一管理           │
│                                             │
│  ⑦ <span class="hl2">存储编排</span>    自动挂载云存储 / 本地存储    │
│                                             │
└─────────────────────────────────────────────┘
</div>

<h3>5. 一句话总结</h3>
<div class="callout">
  <strong>Docker 是快递箱</strong>（打包应用），<strong>K8S 是快递公司的调度系统</strong>（管理所有箱子的运输、分配、监控）。
</div>

<h3>模拟终端：体验 K8S 命令</h3>
<div class="sim-panel">
  <div class="sim-title">K8S 模拟终端 — 点击按钮执行命令</div>
  <div class="terminal" id="term-1"></div>
  <div class="sim-controls">
    <button class="sim-btn" onclick="simCmd(1, 0)">kubectl apply -f deployment.yaml</button>
    <button class="sim-btn" onclick="simCmd(1, 1)">kubectl get pods</button>
    <button class="sim-btn" onclick="simCmd(1, 2)">kubectl apply -f service.yaml</button>
    <button class="sim-btn" onclick="simCmd(1, 3)">kubectl get svc</button>
    <button class="sim-btn" onclick="simCmd(1, 4)">kubectl describe deployment</button>
  </div>
</div>
'''

LESSON_2_HTML = r'''
<h3>1. K8S 全景架构图</h3>
<div class="diagram">
                    <span class="hl">Kubernetes Cluster</span>
┌──────────────────────────────────────────────────────┐
│                                                      │
│  ┌─── <span class="hl2">Master Node (控制平面)</span> ───────────────────┐  │
│  │                                                │  │
│  │  ┌───────────┐  ┌───────────┐  ┌───────────┐  │  │
│  │  │ API Server│  │ Scheduler │  │Controller  │  │  │
│  │  │ (入口大门) │  │ (调度员)  │  │ Manager   │  │  │
│  │  └───────────┘  └───────────┘  │ (巡查员)  │  │  │
│  │  ┌───────────┐                 └───────────┘  │  │
│  │  │   etcd    │                                │  │
│  │  │ (数据库)  │                                │  │
│  │  └───────────┘                                │  │
│  └────────────────────────────────────────────────┘  │
│                                                      │
│  ┌─── <span class="hl3">Worker Node 1</span> ──┐  ┌─── <span class="hl3">Worker Node 2</span> ──┐  │
│  │ ┌Pod─┐ ┌Pod─┐    │  │ ┌Pod─┐ ┌Pod─┐    │  │
│  │ │ C1 │ │ C2 │    │  │ │ C3 │ │ C4 │    │  │
│  │ └────┘ └────┘    │  │ └────┘ └────┘    │  │
│  │ kubelet kube-proxy│  │ kubelet kube-proxy│  │
│  └───────────────────┘  └───────────────────┘  │
└──────────────────────────────────────────────────────┘
</div>

<h3>2. Pod — 最小部署单元</h3>
<p>Pod 是 K8S 中<strong>最小的部署单元</strong>。一个 Pod 可以包含一个或多个紧密协作的容器。</p>
<div class="diagram">
  ┌────── Pod ──────────────────┐
  │                             │
  │  ┌──────────┐ ┌──────────┐ │
  │  │ Container│ │ Container│ │    ← 共享网络（localhost 互通）
  │  │   App    │ │  Sidecar │ │    ← 共享存储卷
  │  └──────────┘ └──────────┘ │    ← 共同调度到一个 Node
  │                             │
  │  共享 IP: 10.244.1.5        │
  └─────────────────────────────┘
</div>
<div class="callout">
  <strong>Pod 核心特点：</strong><br>
  • 共享网络命名空间 — 容器之间通过 <code>localhost</code> 通信<br>
  • 共享存储卷 — 容器可以挂载同一个 Volume<br>
  • 共同生命周期 — 同生共死，一起调度
</div>

<h3>3. Node — 集群中的工作机器</h3>
<h4>Master Node（控制平面）四大组件</h4>
<table>
  <tr><th>组件</th><th>作用</th><th>类比</th></tr>
  <tr><td><code>API Server</code></td><td>集群的统一入口，所有操作都经过它</td><td>公司前台</td></tr>
  <tr><td><code>Scheduler</code></td><td>决定新 Pod 放到哪个 Node</td><td>调度员</td></tr>
  <tr><td><code>Controller Manager</code></td><td>确保实际状态 = 期望状态（自愈核心）</td><td>巡查员</td></tr>
  <tr><td><code>etcd</code></td><td>分布式 KV 数据库，存储所有集群状态</td><td>公司档案库</td></tr>
</table>

<h4>Worker Node 两大组件</h4>
<table>
  <tr><th>组件</th><th>作用</th><th>类比</th></tr>
  <tr><td><code>kubelet</code></td><td>管理 Pod 生命周期，向 API Server 汇报</td><td>每栋楼的物业管家</td></tr>
  <tr><td><code>kube-proxy</code></td><td>维护网络规则，实现 Service 的负载均衡</td><td>楼内的网络交换机</td></tr>
</table>

<h3>4. Cluster — 集群</h3>
<p>一个 <strong>Cluster</strong> = 一组 Master + Worker 节点，共同组成一个逻辑上的整体。</p>
<div class="callout">
  <strong>记住包含关系：</strong><code>Cluster &gt; Node &gt; Pod &gt; Container</code>
</div>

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

LESSON_3_HTML = r'''
<h3>1. 为什么不直接创建 Pod？</h3>
<div class="diagram">
直接创建 Pod：                  通过 Deployment 创建：
┌──────┐                       ┌──────────────┐
│ Pod  │ ← 挂了就没了           │  Deployment  │ ← 控制器
└──────┘   没人管               │  replicas: 3 │
                               └──────┬───────┘
                                ┌─────┼─────┐
                               ┌┴┐  ┌┴┐  ┌┴┐
                               │P│  │P│  │P│  ← 挂了自动重建
                               └─┘  └─┘  └─┘
</div>
<div class="callout warn">
  <strong>永远不要直接创建裸 Pod！</strong>裸 Pod 挂了没人帮你重建。使用 Deployment 可以确保：副本数维持、自动自愈、滚动更新。
</div>

<h3>2. Deployment — 声明式管理</h3>
<p>Deployment 是最常用的<strong>工作负载控制器</strong>，用于管理<strong>无状态</strong>应用。</p>
<table>
  <tr><th>能力</th><th>说明</th></tr>
  <tr><td>副本管理</td><td>维持指定数量的 Pod 副本 (<code>replicas</code>)</td></tr>
  <tr><td>自愈</td><td>Pod 挂了自动重建</td></tr>
  <tr><td>滚动更新</td><td>零停机升级镜像版本</td></tr>
  <tr><td>回滚</td><td><code>kubectl rollout undo</code> 一键回到上一版本</td></tr>
</table>
<div class="diagram">
Deployment 如何工作：

  用户定义: replicas: 3, image: nginx:1.24
       │
       ▼
  Deployment Controller <span class="hl">持续监控</span>
       │
       ├── 发现只有 2 个 Pod → <span class="hl2">自动创建 1 个</span>
       ├── 发现有 4 个 Pod   → <span class="hl3">自动删除 1 个</span>
       └── 镜像更新为 1.25   → <span class="hl">滚动替换</span>
</div>

<h3>3. Service — 固定入口 + 负载均衡</h3>
<p>Pod 的 IP 是临时的（重建就变），Service 提供<strong>稳定的访问地址</strong>。</p>
<div class="diagram">
  客户端 ──→ <span class="hl">Service</span> (ClusterIP: 10.96.45.123)
               │
               ├──→ Pod-1 (10.244.1.5)
               ├──→ Pod-2 (10.244.2.8)    ← 自动负载均衡
               └──→ Pod-3 (10.244.3.12)
</div>

<h4>三种常用 Service 类型</h4>
<table>
  <tr><th>类型</th><th>访问范围</th><th>适用场景</th></tr>
  <tr><td><code>ClusterIP</code>（默认）</td><td>仅集群内部</td><td>微服务间通信</td></tr>
  <tr><td><code>NodePort</code></td><td>通过 Node IP:Port 外部访问</td><td>开发测试</td></tr>
  <tr><td><code>LoadBalancer</code></td><td>云厂商自动分配外部 IP</td><td>生产环境对外暴露</td></tr>
</table>

<h3>4. Namespace — 逻辑隔离</h3>
<p>Namespace 是 K8S 中的<strong>虚拟隔离空间</strong>，像一栋大楼的不同楼层。</p>
<div class="diagram">
  ┌─── Cluster ────────────────────────────────┐
  │                                            │
  │  ┌─ <span class="hl">NS: default</span> ─┐  ┌─ <span class="hl2">NS: dev</span> ────┐     │
  │  │ my-web (Pod) │  │ my-web (Pod)│     │
  │  │ my-web-svc   │  │ my-web-svc  │     │
  │  └──────────────┘  └─────────────┘     │
  │                                            │
  │  ┌─ <span class="hl3">NS: prod</span> ───────────┐                │
  │  │ my-web (Pod × 5)    │                │
  │  │ my-web-svc           │                │
  │  │ ResourceQuota: 8 CPU │                │
  │  └──────────────────────┘                │
  └────────────────────────────────────────────┘
</div>
<div class="callout">
  <strong>Namespace 的好处：</strong><br>
  • 不同环境(dev/staging/prod)使用同名资源<br>
  • 配合 ResourceQuota 限制资源使用<br>
  • 配合 RBAC 实现权限隔离
</div>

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

LESSON_4_HTML = r'''
<h3>1. YAML 基础语法速览</h3>
<p>YAML 是一种简洁的数据格式，K8S 用它来描述"期望状态"。记住三条核心规则：</p>
<pre><code><span style="color:var(--text2)"># 规则1：缩进 = 层级关系（用空格，不要用 Tab！）</span>
parent:
  child: value

<span style="color:var(--text2)"># 规则2：键值对 = 冒号后面跟空格</span>
name: nginx
replicas: 3

<span style="color:var(--text2)"># 规则3：列表 = 短横线开头</span>
fruits:
  - apple
  - banana</code></pre>

<h3>2. K8S YAML 四大核心字段（A-K-M-S）</h3>
<div class="diagram">
┌──────────────────────────────────────────────┐
│          K8S YAML 文件结构                     │
├──────────────────────────────────────────────┤
│                                              │
│  <span class="hl">apiVersion:</span> apps/v1     ← 用哪个 API 版本？ │
│                                              │
│  <span class="hl">kind:</span> Deployment         ← 什么类型的资源？   │
│                                              │
│  <span class="hl2">metadata:</span>                ← 元数据（名字/标签）│
│    name: my-app                              │
│    labels:                                   │
│      app: my-app                             │
│                                              │
│  <span class="hl3">spec:</span>                    ← 期望状态（核心！） │
│    replicas: 3                               │
│    template: ...                             │
│                                              │
└──────────────────────────────────────────────┘
</div>
<table>
  <tr><th>字段</th><th>说明</th><th>常见值</th></tr>
  <tr><td><code>apiVersion</code></td><td>API 版本</td><td>v1, apps/v1, networking.k8s.io/v1</td></tr>
  <tr><td><code>kind</code></td><td>资源类型</td><td>Pod, Deployment, Service, ConfigMap</td></tr>
  <tr><td><code>metadata</code></td><td>元数据</td><td>name, namespace, labels, annotations</td></tr>
  <tr><td><code>spec</code></td><td>期望状态</td><td>因 kind 而异</td></tr>
</table>

<h3>3. Deployment YAML 逐行注释</h3>
<pre><code><span style="color:var(--accent)">apiVersion:</span> apps/v1              <span style="color:var(--text2)"># Deployment 用 apps/v1</span>
<span style="color:var(--accent)">kind:</span> Deployment                 <span style="color:var(--text2)"># 资源类型</span>
<span style="color:var(--accent)">metadata:</span>
  <span style="color:var(--accent)">name:</span> my-web                   <span style="color:var(--text2)"># Deployment 名称</span>
  <span style="color:var(--accent)">labels:</span>
    <span style="color:var(--accent)">app:</span> web                     <span style="color:var(--text2)"># 标签：用于关联 Service</span>
<span style="color:var(--accent)">spec:</span>
  <span style="color:var(--green)">replicas:</span> 3                    <span style="color:var(--text2)"># 期望 3 个 Pod 副本</span>
  <span style="color:var(--green)">selector:</span>
    <span style="color:var(--green)">matchLabels:</span>
      <span style="color:var(--green)">app:</span> web                   <span style="color:var(--text2)"># 管理带有 app=web 标签的 Pod</span>
  <span style="color:var(--orange)">template:</span>                      <span style="color:var(--text2)"># Pod 模板</span>
    <span style="color:var(--orange)">metadata:</span>
      <span style="color:var(--orange)">labels:</span>
        <span style="color:var(--orange)">app:</span> web                 <span style="color:var(--text2)"># Pod 的标签（必须匹配 selector）</span>
    <span style="color:var(--orange)">spec:</span>
      <span style="color:var(--orange)">containers:</span>
      - <span style="color:var(--orange)">name:</span> nginx
        <span style="color:var(--orange)">image:</span> nginx:1.24        <span style="color:var(--text2)"># 容器镜像</span>
        <span style="color:var(--orange)">ports:</span>
        - <span style="color:var(--orange)">containerPort:</span> 80     <span style="color:var(--text2)"># 容器端口</span></code></pre>

<h3>4. Service YAML</h3>
<pre><code><span style="color:var(--accent)">apiVersion:</span> v1
<span style="color:var(--accent)">kind:</span> Service
<span style="color:var(--accent)">metadata:</span>
  <span style="color:var(--accent)">name:</span> my-web-svc
<span style="color:var(--accent)">spec:</span>
  <span style="color:var(--green)">type:</span> ClusterIP               <span style="color:var(--text2)"># 默认类型，仅集群内访问</span>
  <span style="color:var(--green)">selector:</span>
    <span style="color:var(--green)">app:</span> web                    <span style="color:var(--text2)"># 匹配 app=web 的 Pod</span>
  <span style="color:var(--green)">ports:</span>
  - <span style="color:var(--green)">port:</span> 80                    <span style="color:var(--text2)"># Service 端口</span>
    <span style="color:var(--green)">targetPort:</span> 80              <span style="color:var(--text2)"># 转发到 Pod 的端口</span></code></pre>

<h3>5. kubectl 命令速查</h3>
<table>
  <tr><th>命令</th><th>作用</th></tr>
  <tr><td><code>kubectl apply -f xxx.yaml</code></td><td>创建或更新资源</td></tr>
  <tr><td><code>kubectl get pods/svc/deploy</code></td><td>查看资源列表</td></tr>
  <tr><td><code>kubectl describe pod/xxx</code></td><td>查看详情</td></tr>
  <tr><td><code>kubectl logs pod/xxx</code></td><td>查看日志</td></tr>
  <tr><td><code>kubectl delete -f xxx.yaml</code></td><td>删除资源</td></tr>
  <tr><td><code>kubectl exec -it pod/xxx -- sh</code></td><td>进入 Pod</td></tr>
  <tr><td><code>kubectl rollout status deploy/xxx</code></td><td>查看滚动更新状态</td></tr>
  <tr><td><code>kubectl rollout undo deploy/xxx</code></td><td>回滚</td></tr>
</table>

<h3>6. 滚动更新过程</h3>
<div class="diagram">
滚动更新 nginx:1.24 → nginx:1.25：

<span class="hl3">旧 Pod (v1.24)</span>: ■ ■ ■           <span class="hl2">新 Pod (v1.25)</span>: □ □ □

  Step 1:  ■ ■ ■ <span class="hl2">□</span>       ← 先创建一个新 Pod
  Step 2:  ■ ■ <span class="hl2">□ □</span>       ← 新 Pod 就绪，停一个旧的
  Step 3:  ■ <span class="hl2">□ □ □</span>       ← 继续替换
  Step 4:  <span class="hl2">□ □ □</span>         ← 全部替换完成

  全程用户无感知 — 零停机！</div>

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
<p>在主容器启动前运行，完成初始化工作：</p>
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
<table>
  <tr><th>探针类型</th><th>作用</th><th>失败后果</th></tr>
  <tr><td><code>livenessProbe</code></td><td>应用是否还活着？</td><td>重启容器</td></tr>
  <tr><td><code>readinessProbe</code></td><td>应用是否准备好接收流量？</td><td>从 Service 摘除</td></tr>
  <tr><td><code>startupProbe</code></td><td>应用是否完成启动？</td><td>启动期间不检查 liveness</td></tr>
</table>
<pre><code>containers:
- name: app
  image: my-app:v1
  <span style="color:var(--green)">livenessProbe:</span>
    httpGet:
      path: /healthz
      port: 8080
    initialDelaySeconds: 10
    periodSeconds: 5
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
'''

LESSON_5_HTML = r'''
<h3>1. K8S 网络三大原则</h3>
<div class="callout">
  <strong>K8S 网络模型要求：</strong><br>
  ① 每个 Pod 都有独立 IP，Pod 之间可以直接通信<br>
  ② Pod 和 Service 之间可以直接通信<br>
  ③ 不做 NAT（网络地址转换），Pod 看到的 IP 就是对方真实 IP
</div>
<table>
  <tr><th>通信场景</th><th>方式</th></tr>
  <tr><td>同 Pod 内容器</td><td><code>localhost</code></td></tr>
  <tr><td>同 Node 不同 Pod</td><td>通过虚拟网桥（cbr0）</td></tr>
  <tr><td>跨 Node 不同 Pod</td><td>通过 CNI 插件（Flannel/Calico/Cilium）</td></tr>
  <tr><td>外部到 Pod</td><td>通过 Service / Ingress</td></tr>
</table>

<h3>2. 四种 Service 类型详解</h3>
<table>
  <tr><th>类型</th><th>访问方式</th><th>适用场景</th><th>示例</th></tr>
  <tr><td><code>ClusterIP</code></td><td>仅集群内：<code>10.96.x.x:port</code></td><td>微服务间通信</td><td>后端 API 服务</td></tr>
  <tr><td><code>NodePort</code></td><td>任意 Node IP：<code>NodeIP:30000-32767</code></td><td>开发/测试</td><td>临时对外暴露</td></tr>
  <tr><td><code>LoadBalancer</code></td><td>云厂商分配外部 IP</td><td>生产对外</td><td>Web 前端</td></tr>
  <tr><td><code>ExternalName</code></td><td>CNAME 指向外部域名</td><td>对接外部服务</td><td>外部数据库</td></tr>
</table>
<div class="diagram">
四种 Service 的流量路径：

  <span class="hl">ClusterIP</span>:    集群内 Pod → Service VIP → 后端 Pod
  <span class="hl2">NodePort</span>:     外部 → NodeIP:30080 → Service → Pod
  <span class="hl3">LoadBalancer</span>: 外部 → Cloud LB → NodePort → Service → Pod
  ExternalName: Pod → Service → CNAME → external.db.com</div>

<h3>3. DNS 服务发现</h3>
<p>K8S 内置 DNS（CoreDNS），每个 Service 自动获得 DNS 名称：</p>
<table>
  <tr><th>场景</th><th>DNS 名称</th><th>示例</th></tr>
  <tr><td>同 Namespace</td><td><code>&lt;svc-name&gt;</code></td><td><code>http://my-api</code></td></tr>
  <tr><td>跨 Namespace</td><td><code>&lt;svc-name&gt;.&lt;ns&gt;</code></td><td><code>http://my-api.prod</code></td></tr>
  <tr><td>FQDN</td><td><code>&lt;svc&gt;.&lt;ns&gt;.svc.cluster.local</code></td><td><code>my-api.prod.svc.cluster.local</code></td></tr>
</table>
<pre><code><span style="color:var(--text2)"># 在 Pod 内测试 DNS 解析</span>
kubectl run dns-test --rm -it --image=busybox -- sh

nslookup my-svc                                  <span style="color:var(--text2)"># 同 Namespace</span>
nslookup my-svc.other-ns.svc.cluster.local       <span style="color:var(--text2)"># 跨 Namespace</span></code></pre>

<h3>4. Ingress — 七层路由</h3>
<p>Ingress 用一个入口管理多个 Service 的 HTTP/HTTPS 路由：</p>
<div class="diagram">
  用户请求
     │
     ▼
  ┌─ <span class="hl">Ingress Controller</span> (Nginx/Traefik) ─┐
  │                                        │
  │  shop.com/          → <span class="hl2">web-svc</span>         │
  │  shop.com/api       → <span class="hl3">api-svc</span>         │
  │  admin.shop.com     → <span class="hl">admin-svc</span>       │
  │                                        │
  └────────────────────────────────────────┘
</div>
<pre><code><span style="color:var(--accent)">apiVersion:</span> networking.k8s.io/v1
<span style="color:var(--accent)">kind:</span> Ingress
<span style="color:var(--accent)">metadata:</span>
  <span style="color:var(--accent)">name:</span> my-ingress
<span style="color:var(--accent)">spec:</span>
  <span style="color:var(--green)">rules:</span>
  - <span style="color:var(--green)">host:</span> shop.com
    <span style="color:var(--green)">http:</span>
      <span style="color:var(--green)">paths:</span>
      - <span style="color:var(--green)">path:</span> /
        <span style="color:var(--green)">pathType:</span> Prefix
        <span style="color:var(--green)">backend:</span>
          <span style="color:var(--green)">service:</span>
            <span style="color:var(--green)">name:</span> web-svc
            <span style="color:var(--green)">port:</span>
              <span style="color:var(--green)">number:</span> 80
      - <span style="color:var(--green)">path:</span> /api
        <span style="color:var(--green)">pathType:</span> Prefix
        <span style="color:var(--green)">backend:</span>
          <span style="color:var(--green)">service:</span>
            <span style="color:var(--green)">name:</span> api-svc
            <span style="color:var(--green)">port:</span>
              <span style="color:var(--green)">number:</span> 8080</code></pre>

<h3>5. Ingress TLS/HTTPS 配置</h3>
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

<h3>6. 完整流量路径图</h3>
<div class="diagram">
  <span class="hl">完整的外部 → Pod 流量路径</span>

  用户浏览器
      │
      ▼
  DNS 解析 (shop.com → 1.2.3.4)
      │
      ▼
  云负载均衡器 (LoadBalancer)
      │
      ▼
  Ingress Controller (Nginx Pod)
      │  根据域名/路径匹配规则
      ▼
  Service (ClusterIP)
      │  kube-proxy 负载均衡
      ▼
  Pod (应用容器)
</div>

<h3>7. NetworkPolicy — 网络防火墙</h3>
<p>默认所有 Pod 互通。NetworkPolicy 可以限制谁能访问谁：</p>
<pre><code><span style="color:var(--accent)">apiVersion:</span> networking.k8s.io/v1
<span style="color:var(--accent)">kind:</span> NetworkPolicy
<span style="color:var(--accent)">metadata:</span>
  <span style="color:var(--accent)">name:</span> allow-frontend-only
<span style="color:var(--accent)">spec:</span>
  <span style="color:var(--green)">podSelector:</span>
    <span style="color:var(--green)">matchLabels:</span>
      <span style="color:var(--green)">app:</span> api            <span style="color:var(--text2)"># 对 api Pod 生效</span>
  <span style="color:var(--green)">ingress:</span>
  - <span style="color:var(--green)">from:</span>
    - <span style="color:var(--green)">podSelector:</span>
        <span style="color:var(--green)">matchLabels:</span>
          <span style="color:var(--green)">app:</span> frontend    <span style="color:var(--text2)"># 只允许 frontend 访问</span></code></pre>

<h3>8. Service Mesh 简介</h3>
<p>当微服务数量变多，<strong>Service Mesh</strong>（服务网格）用 Sidecar 代理统一管理所有流量：</p>
<div class="diagram">没有 Service Mesh：         有 Service Mesh（如 Istio）：

  ┌───┐    ┌───┐            ┌───┬───┐    ┌───┬───┐
  │ A │───▶│ B │            │ A │<span class="hl2">proxy</span>│───▶│<span class="hl2">proxy</span>│ B │
  └───┘    └───┘            └───┴───┘    └───┴───┘
  应用自己处理:                Sidecar 代理统一处理:
  - 重试/超时/熔断            - 重试/超时/熔断
  - mTLS 加密                - <span class="hl">mTLS 自动加密</span>
  - 流量监控                 - <span class="hl">流量可观测</span></div>
<table>
  <tr><th>Service Mesh</th><th>特点</th></tr>
  <tr><td>Istio</td><td>功能最全面，学习曲线陡峭</td></tr>
  <tr><td>Linkerd</td><td>轻量简单，性能好</td></tr>
  <tr><td>Cilium</td><td>基于 eBPF，无 Sidecar，性能最好</td></tr>
</table>
'''

LESSON_6_HTML = r'''
<h3>1. 为什么需要持久化存储？</h3>
<div class="diagram">
  容器重启前:              容器重启后:
  ┌──────────┐            ┌──────────┐
  │ 容器     │            │ 容器     │
  │ data.db  │ ← 有数据   │  (空的)  │ ← <span class="hl3">数据丢失！</span>
  │ logs/    │            │          │
  └──────────┘            └──────────┘
</div>
<div class="callout warn">
  <strong>容器的文件系统是临时的！</strong>Pod 重启或重建后，容器内的数据全部丢失。需要<strong>外部存储</strong>来持久化。
</div>

<h3>2. Volume 基础类型</h3>
<table>
  <tr><th>类型</th><th>说明</th><th>生命周期</th><th>适用场景</th></tr>
  <tr><td><code>emptyDir</code></td><td>Pod 内容器共享的临时目录</td><td>随 Pod 删除而删除</td><td>缓存、临时文件</td></tr>
  <tr><td><code>hostPath</code></td><td>挂载 Node 上的目录</td><td>Node 存在即存在</td><td>开发测试（生产慎用）</td></tr>
</table>
<pre><code><span style="color:var(--text2)"># emptyDir 示例 — 容器间共享数据</span>
spec:
  <span style="color:var(--green)">volumes:</span>
  - name: shared-data
    <span style="color:var(--green)">emptyDir:</span> {}
  containers:
  - name: writer
    volumeMounts:
    - name: shared-data
      mountPath: /data
  - name: reader
    volumeMounts:
    - name: shared-data
      mountPath: /data</code></pre>

<h3>3. PV / PVC — 持久化存储</h3>
<div class="diagram">
  <span class="hl">PV (Persistent Volume)</span>          <span class="hl2">PVC (Persistent Volume Claim)</span>

  管理员创建:                        用户创建:
  ┌───────────────┐                ┌─────────────────┐
  │ PV: pv-01     │                │ PVC: my-storage  │
  │ 容量: 10Gi    │  ← <span class="hl3">自动绑定</span> →  │ 请求: 5Gi        │
  │ 模式: RWO     │                │ 模式: RWO        │
  │ NFS/EBS/...   │                └─────────────────┘
  └───────────────┘                        │
                                           ▼
                                    Pod 挂载 PVC 使用
</div>
<pre><code><span style="color:var(--text2)"># PV — 管理员准备的存储</span>
<span style="color:var(--accent)">apiVersion:</span> v1
<span style="color:var(--accent)">kind:</span> PersistentVolume
<span style="color:var(--accent)">metadata:</span>
  <span style="color:var(--accent)">name:</span> pv-01
<span style="color:var(--accent)">spec:</span>
  <span style="color:var(--green)">capacity:</span>
    <span style="color:var(--green)">storage:</span> 10Gi
  <span style="color:var(--green)">accessModes:</span>
    - ReadWriteOnce
  <span style="color:var(--green)">nfs:</span>
    <span style="color:var(--green)">server:</span> 10.0.0.1
    <span style="color:var(--green)">path:</span> /data/pv01

---
<span style="color:var(--text2)"># PVC — 用户的存储申请</span>
<span style="color:var(--accent)">apiVersion:</span> v1
<span style="color:var(--accent)">kind:</span> PersistentVolumeClaim
<span style="color:var(--accent)">metadata:</span>
  <span style="color:var(--accent)">name:</span> my-storage
<span style="color:var(--accent)">spec:</span>
  <span style="color:var(--green)">accessModes:</span>
    - ReadWriteOnce
  <span style="color:var(--green)">resources:</span>
    <span style="color:var(--green)">requests:</span>
      <span style="color:var(--green)">storage:</span> 5Gi</code></pre>

<h3>4. StorageClass — 动态供给</h3>
<p>手动创建 PV 太繁琐，<strong>StorageClass</strong> 让 K8S 自动创建 PV：</p>
<div class="diagram">动态供给流程：

  PVC (请求 10Gi, storageClassName: fast-ssd)
    │
    ▼
  StorageClass (fast-ssd) → 调用云 API
    │
    ▼
  自动创建 PV (10Gi gp3 EBS) → 绑定到 PVC → 挂载到 Pod</div>
<pre><code><span style="color:var(--accent)">apiVersion:</span> storage.k8s.io/v1
<span style="color:var(--accent)">kind:</span> StorageClass
<span style="color:var(--accent)">metadata:</span>
  <span style="color:var(--accent)">name:</span> fast-ssd
<span style="color:var(--accent)">provisioner:</span> kubernetes.io/aws-ebs
<span style="color:var(--accent)">parameters:</span>
  <span style="color:var(--accent)">type:</span> gp3
<span style="color:var(--accent)">reclaimPolicy:</span> Retain
<span style="color:var(--accent)">allowVolumeExpansion:</span> true</code></pre>

<h3>5. ConfigMap — 配置管理</h3>
<p>将配置与镜像解耦，修改配置不需要重新构建镜像。</p>
<h4>方式一：环境变量注入</h4>
<pre><code><span style="color:var(--text2)"># 创建 ConfigMap</span>
<span style="color:var(--accent)">apiVersion:</span> v1
<span style="color:var(--accent)">kind:</span> ConfigMap
<span style="color:var(--accent)">metadata:</span>
  <span style="color:var(--accent)">name:</span> app-config
<span style="color:var(--accent)">data:</span>
  <span style="color:var(--green)">APP_ENV:</span> production
  <span style="color:var(--green)">LOG_LEVEL:</span> info

---
<span style="color:var(--text2)"># Pod 中引用</span>
env:
- name: APP_ENV
  valueFrom:
    <span style="color:var(--green)">configMapKeyRef:</span>
      name: app-config
      key: APP_ENV</code></pre>
<h4>方式二：文件挂载</h4>
<pre><code>volumes:
- name: config-vol
  configMap:
    name: app-config
containers:
- name: app
  volumeMounts:
  - name: config-vol
    mountPath: /etc/config    <span style="color:var(--text2)"># 每个 key 变成一个文件</span></code></pre>

<h3>6. Secret — 敏感数据管理</h3>
<pre><code><span style="color:var(--accent)">apiVersion:</span> v1
<span style="color:var(--accent)">kind:</span> Secret
<span style="color:var(--accent)">metadata:</span>
  <span style="color:var(--accent)">name:</span> db-secret
<span style="color:var(--accent)">type:</span> Opaque
<span style="color:var(--accent)">data:</span>
  <span style="color:var(--green)">DB_PASSWORD:</span> cGFzc3dvcmQxMjM=    <span style="color:var(--text2)"># echo -n 'password123' | base64</span></code></pre>
<div class="callout warn">
  <strong>Base64 不是加密！</strong>任何人都能 <code>base64 -d</code> 解码。Secret 的安全性依赖 RBAC 权限控制 + etcd 静态加密。
</div>

<h3>7. PV 回收策略</h3>
<table>
  <tr><th>策略</th><th>行为</th><th>适用场景</th></tr>
  <tr><td><code>Retain</code></td><td>保留数据，需手动回收</td><td>生产环境（防误删）</td></tr>
  <tr><td><code>Delete</code></td><td>自动删除底层存储</td><td>动态供给（云存储默认）</td></tr>
  <tr><td><code>Recycle</code></td><td>清空数据后复用（已废弃）</td><td>不推荐</td></tr>
</table>
<div class="callout warn">
  <strong>生产环境务必确认回收策略！</strong>默认 Delete 可能导致数据丢失。建议关键数据用 Retain + 定期备份。
</div>

<h3>8. 综合示例 — 配置 + 存储 + 应用</h3>
<div class="diagram">完整应用配置示意：

  ┌── Pod ────────────────────────────────────┐
  │                                           │
  │  ┌─ Container ───────────────────────┐    │
  │  │  image: my-app:v1                 │    │
  │  │                                   │    │
  │  │  env:                             │    │
  │  │    APP_ENV ← <span class="hl2">ConfigMap</span>             │    │
  │  │    DB_PASS ← <span class="hl3">Secret</span>               │    │
  │  │                                   │    │
  │  │  /etc/config ← <span class="hl2">ConfigMap (挂载)</span>    │    │
  │  │  /data       ← <span class="hl">PVC (持久存储)</span>     │    │
  │  └───────────────────────────────────┘    │
  └───────────────────────────────────────────┘

  <span class="hl2">ConfigMap</span>: 普通配置（明文）
  <span class="hl3">Secret</span>:    敏感数据（Base64 + RBAC）
  <span class="hl">PVC</span>:       持久存储（不随 Pod 消亡）
</div>
'''

# ════════════════════════════════════════════════════════════════
# LESSON METADATA (1-6)
# ════════════════════════════════════════════════════════════════
INLINE_LESSONS = {
    1: {"title": "第一课：K8S 是什么？", "subtitle": "餐厅比喻、传统/VM/容器对比、K8S 七大核心能力", "html": LESSON_1_HTML},
    2: {"title": "第二课：Pod / Node / Cluster", "subtitle": "全景架构图、Pod 概念、Master 四组件、Worker 组件", "html": LESSON_2_HTML},
    3: {"title": "第三课：Deployment / Service / Namespace", "subtitle": "为什么不直接创建 Pod、声明式管理、固定入口、逻辑隔离", "html": LESSON_3_HTML},
    4: {"title": "第四课：YAML 实战", "subtitle": "四大字段、逐行注释、kubectl 速查、Label/Selector、Probes", "html": LESSON_4_HTML},
    5: {"title": "第五课：网络与服务发现", "subtitle": "网络三原则、Service 类型、DNS、Ingress、NetworkPolicy、Service Mesh", "html": LESSON_5_HTML},
    6: {"title": "第六课：存储与配置管理", "subtitle": "Volume、PV/PVC、StorageClass、ConfigMap、Secret、回收策略", "html": LESSON_6_HTML},
}

# ════════════════════════════════════════════════════════════════
# HELPERS
# ════════════════════════════════════════════════════════════════

def load_json(path):
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

def escape_js(s):
    """Escape for embedding inside a JS single-quoted string."""
    return (s
        .replace('\\', '\\\\')
        .replace("'", "\\'")
        .replace('\n', '\\n')
        .replace('\r', ''))

def quiz_to_js(quiz_dict):
    """Convert entire quiz dict → JS object literal."""
    parts = []
    for lid in sorted(quiz_dict.keys()):
        items = []
        for q in quiz_dict[lid]:
            opts = ', '.join(f"'{escape_js(o)}'" for o in q['opts'])
            items.append(
                f"    {{ q: '{escape_js(q['q'])}', "
                f"opts: [{opts}], "
                f"ans: {q['ans']}, "
                f"explain: '{escape_js(q['explain'])}' }}"
            )
        parts.append(f"  {lid}: [\n" + ',\n'.join(items) + "\n  ]")
    return '{\n' + ',\n'.join(parts) + '\n}'

def sim_to_js(sim_dict):
    """Convert sim commands dict → JS object literal."""
    parts = []
    for tid in sorted(sim_dict.keys()):
        parts.append(f"  {tid}: {json.dumps(sim_dict[tid], ensure_ascii=False)}")
    return '{\n' + ',\n'.join(parts) + '\n}'

def build_lesson_div(lid, title, subtitle, content, total=12):
    """Wrap lesson content in the standard <div class='lesson'> structure."""
    import re as _re

    # Check if content already has quiz section
    has_quiz = f'id="quiz-container-{lid}"' in content or f"id='quiz-container-{lid}'" in content
    if not has_quiz:
        quiz = f'''<div class="quiz-section" id="quiz-{lid}">
  <h3>课后测验</h3>
  <div id="quiz-container-{lid}"></div>
  <button class="quiz-btn" id="quiz-submit-{lid}" onclick="submitQuiz({lid})" disabled>提交答案</button>
  <div class="quiz-result" id="quiz-result-{lid}"></div>
</div>'''
    else:
        quiz = ''

    # Check if content already has nav-buttons
    has_nav = 'class="nav-buttons"' in content
    if has_nav:
        # Strip existing nav-buttons from content (we'll add our own)
        content = _re.sub(
            r'<div class="nav-buttons">.*?</div>\s*$',
            '',
            content,
            flags=_re.DOTALL
        )

    # Graduation section for last lesson
    graduation = ''
    if lid == total:
        graduation = '''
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

    # Navigation buttons
    prev_btn = f'<button class="nav-btn" onclick="goToLesson({lid-1})">&larr; 上一课</button>' if lid > 1 else '<span></span>'
    next_btn = f'<button class="nav-btn primary" onclick="goToLesson({lid+1})">下一课 &rarr;</button>' if lid < total else '<span></span>'

    return f'''
<!-- ================= LESSON {lid} ================= -->
<div class="lesson" id="lesson-{lid}">
<h2>{title}</h2>
<p style="color:var(--text2)">{subtitle}</p>

{content}

{quiz}

{graduation}

<div class="nav-buttons">
  {prev_btn}
  {next_btn}
</div>
</div>
'''

# ════════════════════════════════════════════════════════════════
# MAIN BUILD
# ════════════════════════════════════════════════════════════════

def main():
    print("=== rebuild_k8s_html.py ===\n")

    # ── 1. Load JSON for lessons 7-12 ──
    print("Loading JSON files...")
    json78  = load_json(JSON_FILES['7-8'])
    json910 = load_json(JSON_FILES['9-10'])
    json1112= load_json(JSON_FILES['11-12'])

    json_lessons = {
        7:  json78.get('lesson7', {}),
        8:  json78.get('lesson8', {}),
        9:  json910.get('lesson9', {}),
        10: json910.get('lesson10', {}),
        11: json1112.get('lesson11', {}),
        12: json1112.get('lesson12', {}),
    }
    print(f"  Loaded lessons 7-12 from JSON ({sum(len(v.get('html','')) for v in json_lessons.values()):,} chars total)")

    # ── 2. Build all 12 lesson divs ──
    print("Building HTML for all 12 lessons...")
    all_lesson_html = []

    # Lessons 1-6 (inline)
    for lid in range(1, 7):
        data = INLINE_LESSONS[lid]
        block = build_lesson_div(lid, data['title'], data['subtitle'], data['html'])
        all_lesson_html.append(block)
        print(f"  Lesson {lid}: {data['title']}  ({len(block):,} chars)")

    # Lessons 7-12 (from JSON)
    for lid in range(7, 13):
        data = json_lessons[lid]
        title = data.get('title', f'第{lid}课')
        subtitle = data.get('subtitle', '')
        content = data.get('html', '<p>内容加载中...</p>')
        block = build_lesson_div(lid, title, subtitle, content)
        all_lesson_html.append(block)
        print(f"  Lesson {lid}: {title}  ({len(block):,} chars)")

    # ── 3. Write k8s_lessons.html ──
    full_html = '\n'.join(all_lesson_html)
    with open(OUT_HTML, 'w', encoding='utf-8') as f:
        f.write(full_html)
    print(f"\nWrote {OUT_HTML}  ({len(full_html):,} chars)")

    # ── 4. Build & write k8s_script.js ──
    print("\nBuilding JavaScript...")
    titles_js = '[\n' + ',\n'.join(f"  '{t}'" for t in LESSON_TITLES) + '\n]'
    quiz_js   = quiz_to_js(QUIZ)
    sim_js    = sim_to_js(SIM_COMMANDS)

    js_code = f'''// ==================== K8S LESSON ENGINE ====================
// Auto-generated by rebuild_k8s_html.py

// ==================== DATA ====================
const lessonTitles = {titles_js};

const quizData = {quiz_js};

// Terminal simulation commands
const simCommands = {sim_js};

// ==================== STATE ====================
let currentLesson = 1;
const quizState = {{}};    // {{ lessonId: {{ answers: {{qIdx: optIdx}}, submitted: bool, score: int }} }}
const lessonDone = {{}};   // {{ lessonId: bool }}

// ==================== INIT ====================
function init() {{
  buildNav();
  Object.keys(quizData).forEach(lid => {{
    quizState[lid] = {{ answers: {{}}, submitted: false, score: 0 }};
    renderQuiz(parseInt(lid));
  }});
  goToLesson(1);
  updateProgress();
}}

function buildNav() {{
  const nav = document.getElementById('nav-list');
  const sections = {{0: '基础篇', 6: '进阶篇', 9: '工程化篇'}};
  nav.innerHTML = lessonTitles.map((t, i) => {{
    let prefix = sections[i] ? `<div class="nav-section">${{sections[i]}}</div>` : '';
    return prefix + `<div class="nav-item" id="nav-${{i+1}}" onclick="goToLesson(${{i+1}})">
      <span class="nav-num">${{i+1}}</span><span>${{t}}</span>
    </div>`;
  }}).join('');
}}

// ==================== NAVIGATION ====================
function goToLesson(n) {{
  currentLesson = n;
  document.querySelectorAll('.lesson').forEach(el => el.classList.remove('active'));
  const target = document.getElementById('lesson-' + n);
  if (target) target.classList.add('active');
  document.querySelectorAll('.nav-item').forEach(el => el.classList.remove('active'));
  const navEl = document.getElementById('nav-' + n);
  if (navEl) navEl.classList.add('active');
  window.scrollTo({{ top: 0 }});
  // mark previous lessons as done
  for (let i = 1; i < n; i++) lessonDone[i] = true;
  updateProgress();
  closeSidebar();
}}

function updateProgress() {{
  const done = Object.keys(lessonDone).length;
  const total = {len(LESSON_TITLES)};
  const pct = Math.round((done / total) * 100);
  const fill = document.getElementById('progress-fill');
  if (fill) fill.style.width = pct + '%';
  const txt = document.getElementById('progress-text');
  if (txt) txt.textContent = `学习进度 ${{done}}/${{total}}`;
  // update nav done state
  Object.keys(lessonDone).forEach(id => {{
    const el = document.getElementById('nav-' + id);
    if (el) el.classList.add('done');
  }});
  // update total score
  let totalScore = 0;
  Object.values(quizState).forEach(s => totalScore += (s.score || 0));
  const scoreEl = document.getElementById('total-score');
  if (scoreEl) scoreEl.textContent = totalScore;
  let totalQ = 0;
  Object.values(quizData).forEach(qs => totalQ += qs.length);
  const qEl = document.getElementById('total-questions');
  if (qEl) qEl.textContent = totalQ;
}}

// ==================== QUIZ ====================
function renderQuiz(lid) {{
  const container = document.getElementById('quiz-container-' + lid);
  if (!container) return;
  const qs = quizData[lid];
  if (!qs) return;
  container.innerHTML = qs.map((q, qi) =>
    `<div class="quiz-card" id="qcard-${{lid}}-${{qi}}">
      <div class="q-title"><span class="q-num">[${{qi+1}}/${{qs.length}}]</span> ${{q.q}}</div>
      ${{q.opts.map((opt, oi) =>
        `<div class="quiz-option" id="qopt-${{lid}}-${{qi}}-${{oi}}" onclick="selectOpt(${{lid}},${{qi}},${{oi}})">
          <span class="radio"></span><span>${{opt}}</span>
        </div>`
      ).join('')}}
      <div class="quiz-explain" id="qexp-${{lid}}-${{qi}}">${{q.explain}}</div>
    </div>`
  ).join('');
}}

function selectOpt(lid, qi, oi) {{
  if (quizState[lid].submitted) return;
  quizState[lid].answers[qi] = oi;
  const qs = quizData[lid];
  qs[qi].opts.forEach((_, j) => {{
    const el = document.getElementById(`qopt-${{lid}}-${{qi}}-${{j}}`);
    if (el) el.classList.toggle('selected', j === oi);
  }});
  const allAnswered = Object.keys(quizState[lid].answers).length === qs.length;
  document.getElementById('quiz-submit-' + lid).disabled = !allAnswered;
}}

function submitQuiz(lid) {{
  if (quizState[lid].submitted) return;
  quizState[lid].submitted = true;
  const qs = quizData[lid];
  let score = 0;
  qs.forEach((q, qi) => {{
    const userAns = quizState[lid].answers[qi];
    const correct = q.ans;
    qs[qi].opts.forEach((_, oi) => {{
      const el = document.getElementById(`qopt-${{lid}}-${{qi}}-${{oi}}`);
      if (el) {{
        if (oi === correct) el.classList.add('correct');
        else if (oi === userAns && userAns !== correct) el.classList.add('wrong');
      }}
    }});
    if (userAns === correct) score++;
    const expEl = document.getElementById(`qexp-${{lid}}-${{qi}}`);
    if (expEl) expEl.classList.add('show');
  }});
  quizState[lid].score = score;
  const resultEl = document.getElementById('quiz-result-' + lid);
  if (resultEl) {{
    const pct = Math.round((score / qs.length) * 100);
    let msg, bg;
    if (pct === 100) {{
      msg = `满分！ ${{score}}/${{qs.length}} — 太棒了，概念掌握得非常扎实！`;
      bg = 'rgba(74,222,128,.15)';
    }} else if (pct >= 75) {{
      msg = `不错！ ${{score}}/${{qs.length}} — 大部分概念都理解了，再看看错题的解析。`;
      bg = 'rgba(56,189,248,.15)';
    }} else {{
      msg = `继续加油！ ${{score}}/${{qs.length}} — 建议重新阅读本课内容后再试。`;
      bg = 'rgba(251,146,60,.15)';
    }}
    resultEl.textContent = msg;
    resultEl.style.background = bg;
    resultEl.classList.add('show');
  }}
  document.getElementById('quiz-submit-' + lid).disabled = true;
  // mark lesson done
  lessonDone[lid] = true;
  updateProgress();
  // show graduation on last lesson
  if (lid === {len(LESSON_TITLES)}) {{
    const grad = document.getElementById('graduation');
    if (grad) {{
      grad.style.display = 'block';
      let total = 0;
      Object.values(quizState).forEach(s => total += (s.score || 0));
      const finalEl = document.getElementById('final-score');
      if (finalEl) finalEl.textContent = total;
    }}
  }}
}}

// ==================== INTERACTIVE ARCH ====================
function showArchDesc(el, text) {{
  document.querySelectorAll('.arch-node').forEach(n => n.classList.remove('highlight'));
  el.classList.add('highlight');
  const box = document.getElementById('arch-desc-box');
  if (box) {{
    box.textContent = text;
    box.classList.add('show');
  }}
}}

// Generic description shower for new lessons
function showDesc(el, text) {{
  const parent = el.closest('.arch-interactive');
  if (!parent) return;
  parent.querySelectorAll('.arch-node').forEach(n => n.classList.remove('highlight'));
  el.classList.add('highlight');
  let descBox = parent.querySelector('.arch-desc');
  if (!descBox) {{
    descBox = document.createElement('div');
    descBox.className = 'arch-desc';
    parent.appendChild(descBox);
  }}
  descBox.textContent = text;
  descBox.classList.add('show');
}}

// ==================== TERMINAL SIM ====================
const termState = {{}};
function simCmd(termId, cmdIdx) {{
  const cmds = simCommands[termId];
  if (!cmds || !cmds[cmdIdx]) return;
  const term = document.getElementById('term-' + termId);
  if (!term) return;
  if (!termState[termId]) termState[termId] = '';
  const c = cmds[cmdIdx];
  termState[termId] += `<span class="prompt">$ </span><span class="cmd">${{c.cmd}}</span>\\n<span class="output">${{c.output}}</span>\\n\\n`;
  term.innerHTML = termState[termId];
  term.scrollTop = term.scrollHeight;
  const btns = term.parentElement.querySelectorAll('.sim-btn');
  if (btns[cmdIdx]) btns[cmdIdx].classList.add('active');
}}

// ==================== MOBILE ====================
function toggleSidebar() {{
  const sb = document.getElementById('sidebar');
  if (sb) sb.classList.toggle('open');
}}
function closeSidebar() {{
  const sb = document.getElementById('sidebar');
  if (sb) sb.classList.remove('open');
}}

// ==================== START ====================
init();
'''

    with open(OUT_JS, 'w', encoding='utf-8') as f:
        f.write(js_code)
    print(f"Wrote {OUT_JS}  ({len(js_code):,} chars)")

    # ── 5. Verify ──
    print("\n=== Verification ===")
    lesson_count = full_html.count('class="lesson"')
    quiz_count   = full_html.count('id="quiz-container-')
    nav_count    = full_html.count('class="nav-buttons"')
    print(f"  Lesson divs:     {lesson_count}  (expected 12)")
    print(f"  Quiz containers: {quiz_count}  (expected 12)")
    print(f"  Nav button bars: {nav_count}  (expected 12)")

    ok = True
    for lid in range(1, 13):
        if f'id="lesson-{lid}"' not in full_html:
            print(f"  ✗ Missing lesson-{lid}")
            ok = False
        if f'id="quiz-container-{lid}"' not in full_html:
            print(f"  ✗ Missing quiz-container-{lid}")
            ok = False
    if 'id="graduation"' not in full_html:
        print("  ✗ Missing graduation div")
        ok = False

    if ok and lesson_count == 12 and quiz_count == 12:
        print("  ✓ All 12 lessons present with quizzes")
        print("  ✓ Graduation section in lesson 12")
    else:
        print("  ✗ VALIDATION FAILED")
        sys.exit(1)

    html_size = os.path.getsize(OUT_HTML)
    js_size   = os.path.getsize(OUT_JS)
    print(f"\n  k8s_lessons.html : {html_size:>10,} bytes")
    print(f"  k8s_script.js    : {js_size:>10,} bytes")
    print("\n=== Done ===")

if __name__ == '__main__':
    main()
