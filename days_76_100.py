"""K8S 100天故事教程 - Day 76 ~ Day 100"""

DAYS = [
    # ============================================================
    # Phase 7: 生产卓越 (Days 76-90)
    # ============================================================
    {
        "day": 76,
        "title": "黑盒子里的秘密",
        "phase": "生产卓越",
        "story": (
            "周一早上，用户反馈订单页面加载要五六秒。小明登上集群，"
            "kubectl get pods 一切 Running，Service 和 Ingress 也没问题。"
            "'奇怪，都正常啊。'老王端着咖啡走来：'Running 不代表健康。"
            "你不知道 CPU 多高、内存有没有泄漏、请求延迟多大——"
            "现在整个集群对你来说就是一个黑盒子。'"
            "小明恍然：'所以我需要一双看穿黑盒的眼睛？'"
            "老王点头：'这就是可观测性。没有监控的系统，如同蒙眼开车。'"
        ),
        "concept": "可观测性与监控",
        "detail": (
            "Pod 状态 Running 不代表服务健康。可观测性是从系统的外部输出推断其内部状态的能力。"
            "监控帮助回答四个关键问题：什么东西坏了、为什么坏了、影响范围多大、怎么修复。"
            "K8S 原生的健康检查（Probe）只是基础，要真正了解集群的实际运行状态，"
            "还需要建立完整的指标采集、日志收集和链路追踪体系，三者缺一不可。"
        ),
        "code": (
            "# 这些命令只能看到\"表面状态\"\n"
            "kubectl get pods -A | grep -v Running\n"
            "kubectl get events --sort-by=.lastTimestamp\n"
            "kubectl describe node | grep -A5 Conditions\n\n"
            "# 无法回答的问题：\n"
            "# - 每个 Pod 的 CPU/内存实际使用率？\n"
            "# - 请求的 P99 延迟是多少？\n"
            "# - 错误率是否在上升？"
        ),
        "exercise": "列出当前集群所有 Pod 状态，思考哪些信息是 kubectl get pods 无法告诉你的。",
        "takeaway": "Running不等于健康，监控看穿黑盒。"
    },
    {
        "day": 77,
        "title": "三大支柱",
        "phase": "生产卓越",
        "story": (
            "老王在白板画了三角形，顶点写着 Metrics、Logs、Traces。"
            "'Metrics 是数值指标，如 CPU 85%、QPS 1200；"
            "Logs 记录事件，如某次请求返回500；"
            "Traces 串联一次请求经过的所有服务，定位慢在哪。'"
            "小明问：'昨天的问题，有 Metrics 能发现 CPU 飙高，"
            "有 Logs 看到报错，有 Traces 知道卡在哪个服务？'"
            "'完全正确！三者缺一不可。'老王说，'我们从 Metrics 开始。'"
        ),
        "concept": "可观测性三支柱",
        "detail": (
            "Metrics 是时序数值数据，适合趋势分析，工具用 Prometheus。"
            "Logs 是离散事件记录，含详细上下文，工具用 EFK 或 Loki。"
            "Traces 记录请求在分布式系统中的完整调用链，工具用 Jaeger。"
            "三者组合：Metrics 发现问题，Logs 定位原因，Traces 还原现场，形成闭环。"
        ),
        "code": (
            "# 可观测性工具栈\n"
            "#\n"
            "# Metrics: Prometheus + Grafana\n"
            "# Logs:    EFK / Loki + Grafana\n"
            "# Traces:  Jaeger / Zipkin / Tempo\n"
            "# 标准:    OpenTelemetry\n"
            "#\n"
            "# 全家桶: kube-prometheus-stack (Helm)\n"
            "#   包含 Prometheus + Grafana + AlertManager"
        ),
        "exercise": "画出三支柱关系图，为每个支柱列举一个日常开发中遇到的场景。",
        "takeaway": "指标发现、日志定位、链路还原。"
    },
    {
        "day": 78,
        "title": "资源监控初体验",
        "phase": "生产卓越",
        "story": (
            "老王说：'K8S 自带一个轻量工具。'小明执行 kubectl top nodes，"
            "屏幕显示每个节点的 CPU 和内存使用率。'还能看 Pod 级别。'"
            "小明执行 kubectl top pods -A --sort-by=cpu，"
            "一个 order-service 的 Pod CPU 高达980m！"
            "'找到了！'小明兴奋地说。老王提醒："
            "'kubectl top 背后是 Metrics Server，每15秒采集一次。"
            "但它只有实时数据没有历史，看趋势还得靠 Prometheus。'"
        ),
        "concept": "Metrics Server",
        "detail": (
            "Metrics Server 是集群级资源指标聚合器，从每个节点的 kubelet 采集 CPU 和内存数据，"
            "存储在内存中（不持久化）。kubectl top 命令依赖它展示实时资源用量，"
            "HPA 也依赖它做扩缩决策。许多托管 K8S 默认已安装。"
            "注意：它只提供实时快照，不保留历史数据，不支持自定义指标查询。"
        ),
        "code": (
            "# 安装 Metrics Server\n"
            "kubectl apply -f https://github.com/kubernetes-sigs/metrics-server/releases/latest/download/components.yaml\n\n"
            "# 查看节点资源\n"
            "kubectl top nodes\n\n"
            "# 按 CPU 排序查看 Pod\n"
            "kubectl top pods -A --sort-by=cpu\n\n"
            "# 查看特定命名空间\n"
            "kubectl top pods -n production --sort-by=memory"
        ),
        "exercise": "执行 kubectl top pods --sort-by=cpu，找出 CPU 使用最高的前三个 Pod。",
        "takeaway": "kubectl top是最快的资源诊断。"
    },
    {
        "day": 79,
        "title": "指标采集之眼",
        "phase": "生产卓越",
        "story": (
            "老王用 Helm 装了 kube-prometheus-stack。小明打开 Prometheus UI，"
            "成千上万的指标不断更新：CPU、网络字节数、API延迟……"
            "'数据哪来的？'老王解释：'Prometheus 用 Pull 模式，"
            "主动去各 Target 的 /metrics 端点抓取。K8S 组件天生暴露指标，"
            "你的应用也可以暴露自定义指标。'小明点开一个指标，"
            "看到按时间排列的数据点，终于理解了监控的本质。"
        ),
        "concept": "Prometheus 架构",
        "detail": (
            "Prometheus 是 CNCF 托管的监控系统。核心架构：Server 拉取存储指标；"
            "Exporters 转换系统指标为 Prometheus 格式；Service Discovery 自动发现目标；"
            "TSDB 高效存储时序数据。Pull 模式的好处：能判断目标存活、"
            "中心化控制采集频率、避免推送风暴。通过 ServiceMonitor 自动发现 K8S 新服务。"
        ),
        "code": (
            "# 安装 kube-prometheus-stack\n"
            "helm repo add prometheus-community https://prometheus-community.github.io/helm-charts\n"
            "helm install monitoring prometheus-community/kube-prometheus-stack \\\n"
            "  --namespace monitoring --create-namespace\n\n"
            "# 访问 Prometheus UI\n"
            "kubectl port-forward -n monitoring svc/monitoring-kube-prometheus-prometheus 9090:9090\n\n"
            "# ServiceMonitor 示例\n"
            "apiVersion: monitoring.coreos.com/v1\n"
            "kind: ServiceMonitor\n"
            "metadata:\n"
            "  name: order-service-monitor\n"
            "spec:\n"
            "  selector:\n"
            "    matchLabels:\n"
            "      app: order-service\n"
            "  endpoints:\n"
            "    - port: metrics\n"
            "      interval: 15s"
        ),
        "exercise": "安装 kube-prometheus-stack，在 Prometheus UI 搜索 up 查看所有监控目标状态。",
        "takeaway": "Prometheus主动拉取，监控全局。"
    },
    {
        "day": 80,
        "title": "PromQL入门",
        "phase": "生产卓越",
        "story": (
            "小明不知道怎么查询海量数据。老王教他 PromQL，在查询框输入"
            "rate(container_cpu_usage_seconds_total[5m])，"
            "屏幕立刻显示每个容器的CPU使用速率。'想看总内存用 sum，"
            "看 P99 延迟用 histogram_quantile。'"
            "小明尝试写查询订单服务 QPS："
            "rate(http_requests_total{service=\"order-service\"}[5m])，"
            "曲线完美呈现。'掌握 PromQL，监控体系才能为你所用。'"
        ),
        "concept": "PromQL查询语言",
        "detail": (
            "PromQL 是 Prometheus 的函数式查询语言。核心概念：即时向量是某一时刻的值集合；"
            "范围向量是一段时间的值，用[5m]表示。常用函数：rate()算速率，sum()求和，"
            "histogram_quantile()算分位数。标签选择器{key=\"value\"}过滤指标，"
            "by()和without()控制聚合维度。"
        ),
        "code": (
            "# 常用 PromQL 查询\n\n"
            "# CPU 使用率\n"
            "rate(container_cpu_usage_seconds_total{namespace=\"production\"}[5m])\n\n"
            "# 内存总量（按节点汇总）\n"
            "sum by (node) (container_memory_working_set_bytes)\n\n"
            "# 请求延迟 P99\n"
            "histogram_quantile(0.99,\n"
            "  sum by (le) (rate(http_request_duration_seconds_bucket[5m]))\n"
            ")\n\n"
            "# 错误率\n"
            "sum(rate(http_requests_total{status_code=~\"5..\"}[5m]))\n"
            "/ sum(rate(http_requests_total[5m]))"
        ),
        "exercise": "写一条 PromQL 查询所有命名空间的 Pod 内存使用总量，按 namespace 分组。",
        "takeaway": "PromQL是监控体系的查询引擎。"
    },
    {
        "day": 81,
        "title": "Grafana大屏",
        "phase": "生产卓越",
        "story": (
            "小明打开 Grafana，首页是预装的集群概览 Dashboard——"
            "节点状态、Pod数量、CPU和内存曲线一目了然。小李凑过来看：'比我们前端看板还酷。'"
            "老王演示创建面板：选择 Prometheus 数据源，输入 PromQL 查询，设置图表类型和阈值。"
            "小明亲手创建了订单服务专属面板：QPS、延迟、错误率、CPU和内存使用率。"
            "投到团队电视上后，张总路过赞许道：'不错，终于能实时看到系统健康了。'"
        ),
        "concept": "Grafana Dashboard",
        "detail": (
            "Grafana 是开源可视化平台，支持 Prometheus、Loki 等多种数据源。"
            "Dashboard 由多个 Panel 组成，常用图表有时序曲线、单值展示、仪表盘和表格。"
            "Variables 功能可以创建下拉菜单动态切换维度。Dashboard 可导出 JSON "
            "并用 ConfigMap 挂载实现持久化。社区提供大量现成模板可直接导入使用。"
        ),
        "code": (
            "# Dashboard 以 ConfigMap 管理\n"
            "apiVersion: v1\n"
            "kind: ConfigMap\n"
            "metadata:\n"
            "  name: order-dashboard\n"
            "  namespace: monitoring\n"
            "  labels:\n"
            "    grafana_dashboard: \"1\"\n"
            "data:\n"
            "  order.json: |\n"
            "    {\n"
            "      \"dashboard\": {\n"
            "        \"title\": \"Order Service\",\n"
            "        \"panels\": [{\n"
            "          \"title\": \"QPS\",\n"
            "          \"type\": \"timeseries\",\n"
            "          \"targets\": [{\n"
            "            \"expr\": \"sum(rate(http_requests_total{service=\\\"order-service\\\"}[5m]))\"\n"
            "          }]\n"
            "        }]\n"
            "      }\n"
            "    }"
        ),
        "exercise": "在 Grafana 中导入社区 Dashboard（ID: 315），观察各面板的 PromQL 查询。",
        "takeaway": "Grafana让指标数据可视化。"
    },
    {
        "day": 82,
        "title": "日志去哪了",
        "phase": "生产卓越",
        "story": (
            "一个 Pod 不断重启，小明用 kubectl logs 查看，只看到刚启动的几行输出。"
            "'崩溃前的日志呢？'他焦急地问。老王提醒：'加 --previous 参数。'"
            "果然看到了 OutOfMemoryError 的堆栈信息，问题找到了。"
            "但新问题浮现：'如果 Pod 被彻底删除了呢？日志岂不是永远丢了？'"
            "'没错，'老王严肃地说，'kubectl logs 只能看当前节点上存在的容器日志。"
            "在生产环境，我们必须把日志采集到外部集中存储系统。'"
        ),
        "concept": "K8S日志架构",
        "detail": (
            "容器的 stdout/stderr 被写入节点的 /var/log/containers/ 目录。"
            "kubectl logs 读取这些文件。限制：容器重启只保留当前和上一个实例日志；"
            "Pod 删除后日志丢失；日志会被轮转清理。因此生产环境需要在每个节点部署"
            "DaemonSet 形式的日志采集器，实时发送到集中存储。"
        ),
        "code": (
            "# 查看当前容器日志\n"
            "kubectl logs <pod-name>\n\n"
            "# 查看上一个崩溃容器的日志\n"
            "kubectl logs <pod-name> --previous\n\n"
            "# 实时跟踪日志\n"
            "kubectl logs -f <pod-name>\n\n"
            "# 查看最近 1 小时\n"
            "kubectl logs <pod-name> --since=1h\n\n"
            "# 多容器 Pod 指定容器\n"
            "kubectl logs <pod-name> -c sidecar"
        ),
        "exercise": "找一个多次重启的 Pod，分别用 kubectl logs 和 --previous 查看日志差异。",
        "takeaway": "Pod会消亡，日志不能丢。"
    },
    {
        "day": 83,
        "title": "EFK日志栈",
        "phase": "生产卓越",
        "story": (
            "老王画出 EFK 架构：Fluentd 以 DaemonSet 运行在每个节点，"
            "读取 /var/log/containers 下的日志，发送到 Elasticsearch 存储，"
            "通过 Kibana 查询可视化。小明部署完成后在 Kibana 搜索 order-service——"
            "所有 Pod 日志都在这里，按时间排列，自动解析了 JSON 字段。"
            "'再也不用一个个 Pod 看了！'老王补充：'ES 很吃资源，小集群要注意。'"
        ),
        "concept": "EFK日志架构",
        "detail": (
            "EFK 是 K8S 生态经典的日志方案：Elasticsearch 是分布式搜索引擎，"
            "提供全文检索和聚合分析能力；Fluentd 以 DaemonSet 部署在每个节点，"
            "读取容器日志做解析和过滤后发送到 ES；Kibana 提供搜索和可视化的 Web UI。"
            "优势是功能强大、生态成熟。劣势是资源消耗大，ES 至少需要2GB内存。"
        ),
        "code": (
            "# Fluentd DaemonSet 核心配置\n"
            "apiVersion: apps/v1\n"
            "kind: DaemonSet\n"
            "metadata:\n"
            "  name: fluentd\n"
            "  namespace: logging\n"
            "spec:\n"
            "  selector:\n"
            "    matchLabels:\n"
            "      app: fluentd\n"
            "  template:\n"
            "    metadata:\n"
            "      labels:\n"
            "        app: fluentd\n"
            "    spec:\n"
            "      containers:\n"
            "        - name: fluentd\n"
            "          image: fluent/fluentd-kubernetes-daemonset:v1-debian-elasticsearch\n"
            "          env:\n"
            "            - name: FLUENT_ELASTICSEARCH_HOST\n"
            "              value: elasticsearch.logging.svc\n"
            "          volumeMounts:\n"
            "            - name: varlog\n"
            "              mountPath: /var/log\n"
            "            - name: containers\n"
            "              mountPath: /var/log/containers\n"
            "              readOnly: true\n"
            "      volumes:\n"
            "        - name: varlog\n"
            "          hostPath:\n"
            "            path: /var/log\n"
            "        - name: containers\n"
            "          hostPath:\n"
            "            path: /var/log/containers"
        ),
        "exercise": "部署 EFK 栈，在 Kibana 中搜索某个服务最近30分钟的错误日志。",
        "takeaway": "EFK让集群日志集中可搜索。"
    },
    {
        "day": 84,
        "title": "轻量日志方案",
        "phase": "生产卓越",
        "story": (
            "EFK 运行一周，ES 占用大量内存和磁盘。老王推荐 Loki："
            "'它只索引标签不做全文索引，资源开销极低。'"
            "部署 Loki + Promtail 后，小明在 Grafana Explore 中用 LogQL 查询："
            "{app=\"order-service\"} |= \"error\"。"
            "'和 PromQL 好像！'最关键的是日志和指标在同一个 Grafana 里，"
            "从指标异常可以直接跳转到相关日志。'这才是可观测性闭环。'"
        ),
        "concept": "Grafana Loki",
        "detail": (
            "Loki 只索引元数据标签（类似 Prometheus 标签模型），不做全文索引，"
            "资源消耗只有 ES 的十分之一。Promtail 以 DaemonSet 采集日志并附加 K8S 标签。"
            "LogQL 语法类似 PromQL。Loki 与 Grafana 深度集成，"
            "支持从指标面板跳转到关联日志。适合中小集群。"
        ),
        "code": (
            "# 安装 Loki 栈\n"
            "helm install loki grafana/loki-stack \\\n"
            "  --namespace logging --create-namespace \\\n"
            "  --set promtail.enabled=true \\\n"
            "  --set loki.persistence.enabled=true\n\n"
            "# LogQL 查询示例\n"
            "# {namespace=\"production\"}\n"
            "# {app=\"order-service\"} |= \"error\"\n"
            "# {app=\"order-service\"} != \"healthcheck\"\n"
            "# {app=\"order-service\"} |~ \"status=[45]\\\\d{2}\"\n"
            "# rate({app=\"order-service\"} |= \"error\" [5m])"
        ),
        "exercise": "安装 Loki，用 LogQL 查询某服务错误日志，与 EFK 体验对比。",
        "takeaway": "Loki轻量高效，与Grafana一体。"
    },
    {
        "day": 85,
        "title": "凌晨的告警",
        "phase": "生产卓越",
        "story": (
            "凌晨两点，小明的手机震了一下。Slack 消息来自 AlertManager："
            "'[FIRING] order-service CPU 超85%，持续5分钟。'"
            "小明揉着眼睛打开电脑，登上 Grafana 查看——确实1点50分开始飙升。"
            "查看日志发现大量重试请求——下游支付服务超时触发了疯狂重试。"
            "调整重试策略后 CPU 很快回落。第二天老王问感受如何，"
            "'告警救了一命，不然等用户投诉就晚了。'老王说：'今天教你配告警。'"
        ),
        "concept": "AlertManager告警",
        "detail": (
            "告警流程分两步：Prometheus 中定义 PrometheusRule，PromQL 持续为真时触发；"
            "AlertManager 接收后负责去重、分组、路由和发送通知。"
            "支持 Slack、Email、PagerDuty 等渠道。路由根据标签将告警分配到不同接收者，"
            "分组将相关告警合并，抑制规则让高级别告警静默低级别告警。"
        ),
        "code": (
            "# PrometheusRule 告警规则\n"
            "apiVersion: monitoring.coreos.com/v1\n"
            "kind: PrometheusRule\n"
            "metadata:\n"
            "  name: app-alerts\n"
            "  namespace: monitoring\n"
            "spec:\n"
            "  groups:\n"
            "    - name: app.rules\n"
            "      rules:\n"
            "        - alert: HighCPUUsage\n"
            "          expr: |\n"
            "            sum by (pod) (\n"
            "              rate(container_cpu_usage_seconds_total{namespace=\"production\"}[5m])\n"
            "            ) > 0.85\n"
            "          for: 5m\n"
            "          labels:\n"
            "            severity: warning\n"
            "          annotations:\n"
            "            summary: \"Pod {{ $labels.pod }} CPU 过高\"\n"
            "        - alert: HighErrorRate\n"
            "          expr: |\n"
            "            sum(rate(http_requests_total{status_code=~\"5..\"}[5m]))\n"
            "            / sum(rate(http_requests_total[5m])) > 0.05\n"
            "          for: 3m\n"
            "          labels:\n"
            "            severity: critical"
        ),
        "exercise": "创建一条告警规则：Pod 内存超过 Request 90% 持续10分钟时触发。",
        "takeaway": "告警是生产环境的救命稻草。"
    },
    {
        "day": 86,
        "title": "告警疲劳",
        "phase": "生产卓越",
        "story": (
            "告警上线两周后，Slack 告警频道每天上百条消息，团队开始习惯性忽略。"
            "上周五一个 critical 级别的数据库连接池告警被淹没在 warning 中，"
            "导致了15分钟的线上故障。老王召开复盘会：'这就是告警疲劳。'他提出三原则：\n"
            "分级——只有 critical 才打电话叫人，warning 只发 Slack；\n"
            "分组——同一服务的多条告警合并为一条通知；\n"
            "静默——维护窗口期间暂停告警通知。\n"
            "小明重新梳理规则，删掉30%的无效告警，频道立刻清净了。"
        ),
        "concept": "告警策略优化",
        "detail": (
            "告警疲劳的解决方案：分级——按 severity 将告警分为 critical、warning、info，"
            "不同级别走不同通知渠道。分组——用 group_by 将同类告警合并为一条通知。"
            "静默——在 AlertManager 中设置匹配规则，指定时间段内不发送通知。"
            "抑制——当存在高级别告警时，自动静默同服务的低级别告警，减少噪音。"
        ),
        "code": (
            "# AlertManager 路由配置\n"
            "apiVersion: v1\n"
            "kind: Secret\n"
            "metadata:\n"
            "  name: alertmanager-config\n"
            "  namespace: monitoring\n"
            "stringData:\n"
            "  alertmanager.yaml: |\n"
            "    route:\n"
            "      receiver: default-slack\n"
            "      group_by: [alertname, namespace]\n"
            "      group_wait: 30s\n"
            "      group_interval: 5m\n"
            "      routes:\n"
            "        - match:\n"
            "            severity: critical\n"
            "          receiver: pagerduty\n"
            "        - match:\n"
            "            severity: warning\n"
            "          receiver: default-slack\n"
            "    inhibit_rules:\n"
            "      - source_match:\n"
            "          severity: critical\n"
            "        target_match:\n"
            "          severity: warning\n"
            "        equal: [namespace, service]\n"
            "    receivers:\n"
            "      - name: default-slack\n"
            "        slack_configs:\n"
            "          - api_url: https://hooks.slack.com/xxx\n"
            "            channel: '#alerts'\n"
            "      - name: pagerduty\n"
            "        pagerduty_configs:\n"
            "          - service_key: <key>"
        ),
        "exercise": "审查你的告警规则，识别噪音告警并合并或删除，配置告警分级路由。",
        "takeaway": "好告警只关注真正重要的事。"
    },
    {
        "day": 87,
        "title": "独立排查故障",
        "phase": "生产卓越",
        "story": (
            "用户报告支付失败。老王说：'这次你独立排查。'小明深吸一口气。"
            "第一步看 Metrics：错误率从0.1%飙到12%。"
            "第二步查 Logs：大量 connection refused 错误。"
            "第三步 describe：Pod 没重启，Readiness 正常。"
            "第四步检查下游：payment-gateway Ready 0/1！进程死锁但没配 livenessProbe。"
            "删除问题 Pod 后恢复。全程15分钟，老王竖起大拇指。"
        ),
        "concept": "故障排查流程",
        "detail": (
            "推荐的排查流程：1)看 Metrics 确定问题范围——是某个 Pod 还是整个服务；"
            "2)查 Logs 找到具体错误信息；3)kubectl describe 检查 Pod 事件和状态；"
            "4)检查上下游依赖——问题可能不在报错的服务本身；5)exec 进容器做进一步诊断。"
            "关键原则：不要猜测，用数据说话，从宏观到微观逐步缩小范围。"
        ),
        "code": (
            "# 故障排查命令清单\n\n"
            "# 1. 快速概览\n"
            "kubectl get pods -n production -o wide\n"
            "kubectl top pods -n production --sort-by=cpu\n\n"
            "# 2. Pod 详情和事件\n"
            "kubectl describe pod <pod> -n production\n\n"
            "# 3. 日志\n"
            "kubectl logs <pod> --tail=200\n"
            "kubectl logs <pod> --previous\n\n"
            "# 4. 检查 Endpoints\n"
            "kubectl get endpoints <svc> -n production\n\n"
            "# 5. 进入容器\n"
            "kubectl exec -it <pod> -- sh\n\n"
            "# 6. 集群事件\n"
            "kubectl get events --sort-by=.lastTimestamp"
        ),
        "exercise": "模拟故障：将某 Deployment 镜像改为不存在的版本，按排查流程定位问题。",
        "takeaway": "系统化排查：指标、日志、描述、诊断。"
    },
    {
        "day": 88,
        "title": "调试容器黑科技",
        "phase": "生产卓越",
        "story": (
            "阿美报告安全扫描服务异常，小明想 exec 进去看看，"
            "但报错：sh executable file not found——这是 distroless 镜像，连 shell 都没有！"
            "老王笑道：'用 kubectl debug，它能注入一个临时调试容器，"
            "共享目标 Pod 的网络和进程命名空间。'小明执行命令后，"
            "在 busybox 里用 wget 测网络、ps 查进程，很快定位到了 DNS 解析失败的问题。"
            "'不用修改任何 Pod 配置就能调试，太棒了！'"
        ),
        "concept": "临时调试容器",
        "detail": (
            "kubectl debug（K8S 1.25 GA）解决精简镜像无法 exec 的问题。"
            "三种方式：1)临时容器——注入到运行中的 Pod，共享 PID 和网络；"
            "2)Pod 复制——复制 Pod 并替换镜像，调试启动失败的场景；"
            "3)节点调试——在节点上创建特权 Pod 排查节点问题。"
            "临时容器 Pod 重建后消失，适合生产临时诊断。"
        ),
        "code": (
            "# 注入临时调试容器\n"
            "kubectl debug -it <pod> \\\n"
            "  --image=busybox --target=<container>\n\n"
            "# 使用网络调试镜像\n"
            "kubectl debug -it <pod> \\\n"
            "  --image=nicolaka/netshoot --target=<container>\n\n"
            "# 复制 Pod 调试（CrashLoopBackOff）\n"
            "kubectl debug <pod> -it \\\n"
            "  --copy-to=debug-pod \\\n"
            "  --container=app --image=busybox -- sh\n\n"
            "# 调试节点\n"
            "kubectl debug node/<node> -it --image=ubuntu"
        ),
        "exercise": "部署一个 distroless 镜像 Pod，用 kubectl debug 注入调试容器查看进程。",
        "takeaway": "debug让精简容器也能调试。"
    },
    {
        "day": 89,
        "title": "SLO与错误预算",
        "phase": "生产卓越",
        "story": (
            "张总在季度会上问：'我们系统的可用性到底是多少？'大家面面相觑。"
            "老王给小明科普：'SLI 是衡量服务质量的指标，如请求成功率；"
            "SLO 是我们的目标，如99.9%的请求在200ms内返回；"
            "SLA 是和客户的协议，违反了要赔钱。'小明问该定多高。"
            "老王说：'99.99%意味着月只能挂52秒，根本不敢变更。"
            "用错误预算平衡——99.9%的月有43分钟预算，用完暂停发布，没用完大胆创新。'"
            "小明茅塞顿开：'可靠性和开发速度是可以量化平衡的！'"
        ),
        "concept": "SLI/SLO/错误预算",
        "detail": (
            "SLI 是对用户体验的量化度量，常见的有可用性（成功请求占比）、延迟（P99）等。"
            "SLO 是 SLI 的目标值，如可用性>=99.9%。SLA 是对外承诺，带违约赔偿条款。"
            "错误预算=1-SLO，99.9%的月预算约43分钟。用完后应暂停功能发布专注稳定性。"
            "这个机制让可靠性工程和产品开发之间有了客观的协商基础。"
        ),
        "code": (
            "# PromQL 计算 SLI\n\n"
            "# 请求成功率（30天）\n"
            "# sum(rate(http_requests_total{status_code!~\"5..\"}[30d]))\n"
            "# / sum(rate(http_requests_total[30d]))\n\n"
            "# 错误预算燃烧速率告警\n"
            "apiVersion: monitoring.coreos.com/v1\n"
            "kind: PrometheusRule\n"
            "metadata:\n"
            "  name: slo-alerts\n"
            "spec:\n"
            "  groups:\n"
            "    - name: slo.rules\n"
            "      rules:\n"
            "        - alert: ErrorBudgetBurnRate\n"
            "          expr: |\n"
            "            1 - (\n"
            "              sum(rate(http_requests_total{status_code!~\"5..\"}[1h]))\n"
            "              / sum(rate(http_requests_total[1h]))\n"
            "            ) > (1 - 0.999) * 14.4\n"
            "          for: 5m\n"
            "          labels:\n"
            "            severity: critical\n"
            "          annotations:\n"
            "            summary: \"错误预算燃烧过快\""
        ),
        "exercise": "为核心服务定义 SLI 和 SLO，计算月错误预算分钟数，设置预算耗尽告警。",
        "takeaway": "SLO量化可靠性，预算平衡速度。"
    },
    {
        "day": 90,
        "title": "生产就绪清单",
        "phase": "生产卓越",
        "story": (
            "小明要上线新的推荐服务，向老王要了一份'生产就绪检查清单'。满满三页，他逐条检查：\n"
            "资源——requests 和 limits 设了吗？\n"
            "健康检查——liveness、readiness、startup Probe 都配了吗？\n"
            "副本——至少2个？配了 PodDisruptionBudget 吗？\n"
            "监控——ServiceMonitor 创建了吗？Dashboard 和告警规则配好了吗？\n"
            "安全——镜像扫描通过？以非 root 运行？NetworkPolicy 配了吗？\n"
            "逐条过完后，小明感慨：'前90天学的每个知识点，都在这张清单里。'"
        ),
        "concept": "生产就绪检查清单",
        "detail": (
            "上线前的标准化检查项：资源管理——合理 requests/limits，配置 HPA。"
            "可用性——至少2副本，PDB 和反亲和。健康检查——三种 Probe 齐全。"
            "可观测性——指标暴露、Dashboard、告警规则。日志——结构化输出到 stdout。"
            "安全——非root运行、只读文件系统、NetworkPolicy、镜像扫描。"
            "发布——滚动更新策略和优雅终止。"
        ),
        "code": (
            "# 生产就绪 Deployment\n"
            "apiVersion: apps/v1\n"
            "kind: Deployment\n"
            "metadata:\n"
            "  name: recommend-service\n"
            "spec:\n"
            "  replicas: 3\n"
            "  strategy:\n"
            "    rollingUpdate:\n"
            "      maxSurge: 1\n"
            "      maxUnavailable: 0\n"
            "  template:\n"
            "    spec:\n"
            "      affinity:\n"
            "        podAntiAffinity:\n"
            "          preferredDuringSchedulingIgnoredDuringExecution:\n"
            "            - weight: 100\n"
            "              podAffinityTerm:\n"
            "                labelSelector:\n"
            "                  matchLabels:\n"
            "                    app: recommend-service\n"
            "                topologyKey: kubernetes.io/hostname\n"
            "      securityContext:\n"
            "        runAsNonRoot: true\n"
            "        runAsUser: 1000\n"
            "      containers:\n"
            "        - name: app\n"
            "          image: registry.yunqi.tech/recommend:v2.1.0\n"
            "          resources:\n"
            "            requests:\n"
            "              cpu: 200m\n"
            "              memory: 256Mi\n"
            "            limits:\n"
            "              cpu: 500m\n"
            "              memory: 512Mi\n"
            "          livenessProbe:\n"
            "            httpGet:\n"
            "              path: /healthz\n"
            "              port: 8080\n"
            "          readinessProbe:\n"
            "            httpGet:\n"
            "              path: /ready\n"
            "              port: 8080\n"
            "      terminationGracePeriodSeconds: 30"
        ),
        "exercise": "为你的一个服务对照清单逐条检查，列出未达标项目并制定改进计划。",
        "takeaway": "上线前过清单，是对用户的责任。"
    },
    # ============================================================
    # Phase 8: 架构师之路 (Days 91-100)
    # ============================================================
    {
        "day": 91,
        "title": "手动部署之痛",
        "phase": "架构师之路",
        "story": (
            "又一次线上事故。小李着急修复前端 Bug，手动执行 kubectl apply 时选错了文件，"
            "把测试环境的配置部署到了生产环境。用户看到的页面乱了套，回滚花了20分钟。"
            "复盘会上张总严肃地说：'这是本月第三次人为部署事故了。'"
            "小明回想这几个月每次上线：改代码→构建镜像→手动push→手动apply→祈祷别出错。"
            "老王开口：'我们需要 CI/CD。CI 自动构建测试扫描，CD 自动部署到集群。"
            "人不应该直接 kubectl apply 生产环境。'"
        ),
        "concept": "CI/CD的必要性",
        "detail": (
            "手动部署面临多重风险：人为操作失误（选错文件、漏改配置）、缺少自动化质量关卡"
            "（跳过测试直接上线）、无法审计追溯（谁在什么时候部署了什么）、回滚困难。"
            "CI 解决构建一致性：相同代码总是产生相同制品，通过自动化测试和安全扫描把关质量。"
            "CD 解决部署一致性：声明式配置加自动化流程确保每次部署可重复、可追溯。"
        ),
        "code": (
            "# 手动部署流程（问题重重）\n\n"
            "# 1. 本地构建（可能忘记拉最新代码）\n"
            "docker build -t myapp:v1.2 .\n\n"
            "# 2. 推送（可能推错仓库）\n"
            "docker push registry.example.com/myapp:v1.2\n\n"
            "# 3. 修改 YAML（可能改错版本号）\n"
            "vim deployment.yaml\n\n"
            "# 4. 部署（可能选错集群或命名空间）\n"
            "kubectl apply -f deployment.yaml\n\n"
            "# 至少 4 个人为出错机会\n"
            "# CI/CD 的目标：消除这些人为环节"
        ),
        "exercise": "回顾当前部署流程，列出每个手动步骤及其可能出错的环节。",
        "takeaway": "自动化部署消灭人为失误。"
    },
    {
        "day": 92,
        "title": "CI流水线搭建",
        "phase": "架构师之路",
        "story": (
            "小明决定用 GitHub Actions 搭建 CI 流水线，定义了四个阶段："
            "Build 构建 Docker 镜像、Test 跑单元和集成测试、"
            "Scan 用 Trivy 扫描镜像漏洞、Push 推送到私有仓库。"
            "第一次运行在 Test 阶段失败了——有两个单元测试没通过。"
            "'太好了！'老王说，'没有 CI 的话这个 Bug 就直接上线了。'"
            "修复后重新提交，四阶段全部绿色通过。"
            "阿美特别满意安全扫描阶段：'终于有自动化的安全门禁了。'"
        ),
        "concept": "CI流水线设计",
        "detail": (
            "完整的 CI 流水线包含：Lint & Build 确保代码可以正确构建；"
            "Test 运行单元测试和集成测试保证代码逻辑正确；Security Scan 扫描镜像漏洞；"
            "Push 将镜像推到仓库。关键实践：镜像标签用 Git commit SHA 保证不可变性；"
            "多阶段构建减小体积；敏感信息通过 CI 系统的 Secrets 管理。"
        ),
        "code": (
            "# .github/workflows/ci.yaml\n"
            "name: CI Pipeline\n"
            "on:\n"
            "  push:\n"
            "    branches: [main]\n"
            "  pull_request:\n"
            "    branches: [main]\n\n"
            "env:\n"
            "  REGISTRY: registry.yunqi.tech\n"
            "  IMAGE: order-service\n\n"
            "jobs:\n"
            "  build-and-test:\n"
            "    runs-on: ubuntu-latest\n"
            "    steps:\n"
            "      - uses: actions/checkout@v4\n\n"
            "      - name: Run Tests\n"
            "        run: go test ./... -v -cover\n\n"
            "      - name: Build Image\n"
            "        run: docker build -t $REGISTRY/$IMAGE:${{ github.sha }} .\n\n"
            "      - name: Security Scan\n"
            "        uses: aquasecurity/trivy-action@master\n"
            "        with:\n"
            "          image-ref: ${{ env.REGISTRY }}/${{ env.IMAGE }}:${{ github.sha }}\n"
            "          exit-code: '1'\n"
            "          severity: CRITICAL,HIGH\n\n"
            "      - name: Push Image\n"
            "        if: github.ref == 'refs/heads/main'\n"
            "        run: |\n"
            "          docker login $REGISTRY -u ${{ secrets.REG_USER }} -p ${{ secrets.REG_PASS }}\n"
            "          docker push $REGISTRY/$IMAGE:${{ github.sha }}"
        ),
        "exercise": "为你的项目创建 GitHub Actions 流水线，至少包含 Build 和 Test 阶段。",
        "takeaway": "CI流水线是代码质量的守门人。"
    },
    {
        "day": 93,
        "title": "部署策略之争",
        "phase": "架构师之路",
        "story": (
            "CI 解决了构建问题，但 CD 怎么做？团队讨论上线方式时产生了分歧。"
            "小李说直接滚动更新就行，K8S 原生支持。阿美担心新版本有 Bug 的话，"
            "滚动更新到一半影响就已经扩大了。老王在白板上画了三种策略：\n"
            "'滚动更新——逐步替换旧 Pod，K8S 默认策略，简单但回滚慢；\n"
            "蓝绿部署——新旧并存流量瞬间切换，回滚快但资源翻倍；\n"
            "金丝雀——先导5%流量到新版本观察，最安全但最复杂。'\n"
            "张总拍板：'核心服务用金丝雀，普通服务用滚动更新。'"
        ),
        "concept": "部署策略对比",
        "detail": (
            "滚动更新：K8S 原生支持，零停机，不需额外资源，但新旧同时存在且回滚需时间。"
            "蓝绿部署：两套环境通过 Service selector 切换，切换和回滚瞬间完成，但资源翻倍。"
            "金丝雀发布：少量流量到新版本再逐步放量，风险最低但需要流量管理能力。"
            "复杂场景可借助 Argo Rollouts 或 Flagger 实现自动化。"
        ),
        "code": (
            "# 1. 滚动更新\n"
            "spec:\n"
            "  strategy:\n"
            "    type: RollingUpdate\n"
            "    rollingUpdate:\n"
            "      maxSurge: 1\n"
            "      maxUnavailable: 0\n\n"
            "# 2. 蓝绿部署 — 切换 Service selector\n"
            "apiVersion: v1\n"
            "kind: Service\n"
            "metadata:\n"
            "  name: myapp\n"
            "spec:\n"
            "  selector:\n"
            "    app: myapp\n"
            "    version: green   # blue -> green 切换\n\n"
            "# 3. 金丝雀 — Nginx Ingress 权重\n"
            "metadata:\n"
            "  annotations:\n"
            "    nginx.ingress.kubernetes.io/canary: \"true\"\n"
            "    nginx.ingress.kubernetes.io/canary-weight: \"10\""
        ),
        "exercise": "对比三种策略，画表格列出各自优缺点和适用场景。",
        "takeaway": "选对策略，发布不再提心吊胆。"
    },
    {
        "day": 94,
        "title": "金丝雀发布实战",
        "phase": "架构师之路",
        "story": (
            "小明用 Nginx Ingress Canary 注解实现金丝雀。部署新版 Deployment 和 Service，"
            "创建带 canary-weight:10 的 Ingress 把10%流量导到新版。"
            "紧盯 Grafana 30分钟——错误率0%、延迟正常。调到50%再观察，一切稳定。"
            "全量切换后更新主 Deployment，清理 canary 资源。"
            "全程零故障。老王说：'金丝雀的本质是用真实流量验证。'"
        ),
        "concept": "金丝雀发布配置",
        "detail": (
            "Nginx Ingress 原生支持金丝雀：canary:true 标记金丝雀 Ingress；"
            "canary-weight 按权重分配流量；canary-by-header 按请求头控制；"
            "canary-by-cookie 按 Cookie 控制。实施步骤：部署新版本→创建 canary Ingress"
            "→观察指标→逐步增大权重→全量切换→清理 canary 资源。"
        ),
        "code": (
            "# 金丝雀 Deployment\n"
            "apiVersion: apps/v1\n"
            "kind: Deployment\n"
            "metadata:\n"
            "  name: order-service-canary\n"
            "spec:\n"
            "  replicas: 1\n"
            "  selector:\n"
            "    matchLabels:\n"
            "      app: order-service\n"
            "      version: canary\n"
            "  template:\n"
            "    metadata:\n"
            "      labels:\n"
            "        app: order-service\n"
            "        version: canary\n"
            "    spec:\n"
            "      containers:\n"
            "        - name: app\n"
            "          image: registry.yunqi.tech/order-service:v2.0.0\n"
            "---\n"
            "# 金丝雀 Ingress（10%流量）\n"
            "apiVersion: networking.k8s.io/v1\n"
            "kind: Ingress\n"
            "metadata:\n"
            "  name: order-service-canary\n"
            "  annotations:\n"
            "    nginx.ingress.kubernetes.io/canary: \"true\"\n"
            "    nginx.ingress.kubernetes.io/canary-weight: \"10\"\n"
            "spec:\n"
            "  ingressClassName: nginx\n"
            "  rules:\n"
            "    - host: order.yunqi.tech\n"
            "      http:\n"
            "        paths:\n"
            "          - path: /\n"
            "            pathType: Prefix\n"
            "            backend:\n"
            "              service:\n"
            "                name: order-service-canary\n"
            "                port:\n"
            "                  number: 80"
        ),
        "exercise": "创建 Canary Ingress，用 curl 多次请求验证流量分配比例是否正确。",
        "takeaway": "金丝雀用真实流量验证新版本。"
    },
    {
        "day": 95,
        "title": "GitOps的顿悟",
        "phase": "架构师之路",
        "story": (
            "CD 这步还有人手动 apply。老王问：'有人直接改了集群配置，Git 知道吗？'"
            "小明摇头。'这就是问题——Git 和集群不一致。'老王写下：\n"
            "'Git 是唯一的真相来源。'所有配置存 Git，变更只通过提交，不直接操作集群。"
            "'Push 模式——CI 推变更到集群；Pull 模式——集群内 Agent 拉取 Git，"
            "更安全因为 CI 不需要集群权限。'小明顿悟：'GitOps 是思想——"
            "声明式、版本化、自动化！'"
        ),
        "concept": "GitOps理念",
        "detail": (
            "GitOps 核心原则：声明式描述系统的期望状态（K8S YAML 天然符合）；"
            "所有配置版本化存储在 Git 中，变更可追溯可回滚；"
            "Agent 持续确保集群状态与 Git 一致；偏差被自动检测并修复。"
            "Push 模式简单但 CI 需集群权限；Pull 模式凭证不出集群更安全。代表工具：ArgoCD、Flux。"
        ),
        "code": (
            "# GitOps 仓库结构\n"
            "#\n"
            "# k8s-manifests/\n"
            "# ├── base/\n"
            "# │   ├── deployment.yaml\n"
            "# │   ├── service.yaml\n"
            "# │   └── kustomization.yaml\n"
            "# └── overlays/\n"
            "#     ├── dev/\n"
            "#     ├── staging/\n"
            "#     └── prod/\n"
            "#\n"
            "# 工作流：\n"
            "# 1. 开发提交代码 → CI 构建镜像\n"
            "# 2. CI 更新 manifests 仓库中的镜像版本\n"
            "# 3. ArgoCD 检测到 Git 变更\n"
            "# 4. ArgoCD 自动同步到集群\n"
            "# 5. 回滚 → git revert → 自动同步旧版本"
        ),
        "exercise": "创建 Git 仓库存放 K8S 配置，将现有手动 apply 的 YAML 迁移进去。",
        "takeaway": "Git是唯一的真相来源。"
    },
    {
        "day": 96,
        "title": "ArgoCD初体验",
        "phase": "架构师之路",
        "story": (
            "小明安装 ArgoCD 后打开 Web UI，创建第一个 Application 指向 Git 仓库。"
            "点击 Sync——ArgoCD 读取 YAML、对比集群状态、逐步应用差异。"
            "屏幕上资源树展开：Deployment、Service、ConfigMap，"
            "每个健康状态一目了然，绿色心形图标表示健康同步。"
            "'以后不用 kubectl apply 了？'老王笑道：'不仅如此，"
            "你 kubectl edit 改了什么，它也能发现并恢复。'"
        ),
        "concept": "ArgoCD Application",
        "detail": (
            "ArgoCD 是 CNCF 毕业项目。核心组件：API Server 提供 UI 和 CLI；"
            "Repo Server 拉取 Git 并渲染配置；Application Controller 持续对比期望与实际状态。"
            "Application CRD 定义源（Git 仓库、路径、分支）和目标（集群、命名空间）。"
            "同步状态：Synced/OutOfSync。健康状态：Healthy/Degraded/Progressing。"
        ),
        "code": (
            "# 安装 ArgoCD\n"
            "kubectl create namespace argocd\n"
            "kubectl apply -n argocd -f https://raw.githubusercontent.com/argoproj/argo-cd/stable/manifests/install.yaml\n\n"
            "# 获取初始密码\n"
            "kubectl -n argocd get secret argocd-initial-admin-secret \\\n"
            "  -o jsonpath='{.data.password}' | base64 -d\n\n"
            "# Application CRD\n"
            "apiVersion: argoproj.io/v1alpha1\n"
            "kind: Application\n"
            "metadata:\n"
            "  name: order-service\n"
            "  namespace: argocd\n"
            "spec:\n"
            "  project: default\n"
            "  source:\n"
            "    repoURL: https://github.com/yunqi-tech/k8s-manifests.git\n"
            "    targetRevision: main\n"
            "    path: overlays/prod/order-service\n"
            "  destination:\n"
            "    server: https://kubernetes.default.svc\n"
            "    namespace: production\n"
            "  syncPolicy:\n"
            "    syncOptions:\n"
            "      - CreateNamespace=true"
        ),
        "exercise": "安装 ArgoCD，创建 Application 指向 Git 仓库，在 UI 中 Sync 观察过程。",
        "takeaway": "ArgoCD让Git到集群同步可视化。"
    },
    {
        "day": 97,
        "title": "自动同步魔法",
        "phase": "架构师之路",
        "story": (
            "小明在 syncPolicy 中开启 automated。在 Git 中把镜像从 v1.5.0 改为 v1.6.0 "
            "并 push。三分钟后 ArgoCD 自动同步，Pod 滚动更新中。'我什么都没做！'"
            "老王又教两个配置：selfHeal 在有人直接改集群时自动恢复；"
            "prune 自动删除 Git 中已移除的资源。小明试着 kubectl delete 一个 ConfigMap，"
            "几秒后 ArgoCD 重建了它。'集群完全被 Git 锁定了！'"
        ),
        "concept": "自动同步与自愈",
        "detail": (
            "syncPolicy.automated 开启后，ArgoCD 每3分钟检查 Git，发现差异自动同步。"
            "prune:true 让 Git 中删除的资源从集群自动清理。"
            "selfHeal:true 在有人 kubectl edit 时自动恢复到 Git 状态。"
            "retry 配置自动重试策略。这些让 ArgoCD 成为集群状态的全自动守护者。"
        ),
        "code": (
            "# 开启自动同步的 Application\n"
            "apiVersion: argoproj.io/v1alpha1\n"
            "kind: Application\n"
            "metadata:\n"
            "  name: order-service\n"
            "  namespace: argocd\n"
            "spec:\n"
            "  project: default\n"
            "  source:\n"
            "    repoURL: https://github.com/yunqi-tech/k8s-manifests.git\n"
            "    targetRevision: main\n"
            "    path: overlays/prod/order-service\n"
            "  destination:\n"
            "    server: https://kubernetes.default.svc\n"
            "    namespace: production\n"
            "  syncPolicy:\n"
            "    automated:\n"
            "      prune: true\n"
            "      selfHeal: true\n"
            "    syncOptions:\n"
            "      - CreateNamespace=true\n"
            "      - ApplyOutOfSyncOnly=true\n"
            "    retry:\n"
            "      limit: 3\n"
            "      backoff:\n"
            "        duration: 5s\n"
            "        factor: 2\n"
            "        maxDuration: 3m"
        ),
        "exercise": "开启自动同步后，用 kubectl edit 修改集群资源，观察 ArgoCD 是否自动恢复。",
        "takeaway": "自动同步让集群成为Git的投影。"
    },
    {
        "day": 98,
        "title": "多环境管理",
        "phase": "架构师之路",
        "story": (
            "三套环境 dev/staging/prod 以前各写一份 YAML，改个端口要改三个文件。"
            "老王说用 Kustomize base + overlays。小明把通用配置放 base，"
            "overlay 只定义差异：dev 用1副本、prod 用3副本；"
            "每个环境不同的镜像版本、域名和数据库连接。"
            "在 ArgoCD 创建三个 Application 分别指向三个 overlay。"
            "从此改 base 影响所有环境，改 overlay 只影响特定环境。"
        ),
        "concept": "Kustomize多环境",
        "detail": (
            "base 目录存放共享基础配置，overlay 存放环境差异：通过 patches 修改副本数和资源；"
            "通过 images 字段覆盖镜像版本；通过 namespace 指定命名空间。"
            "与 Helm 相比，Kustomize 不需要模板语法，直接基于 YAML 做 patch，"
            "学习成本低，被 kubectl 和 ArgoCD 原生支持。"
        ),
        "code": (
            "# 目录结构\n"
            "# order-service/\n"
            "# ├── base/\n"
            "# │   ├── deployment.yaml\n"
            "# │   ├── service.yaml\n"
            "# │   └── kustomization.yaml\n"
            "# └── overlays/\n"
            "#     ├── dev/\n"
            "#     └── prod/\n\n"
            "# base/kustomization.yaml\n"
            "apiVersion: kustomize.config.k8s.io/v1beta1\n"
            "kind: Kustomization\n"
            "resources:\n"
            "  - deployment.yaml\n"
            "  - service.yaml\n\n"
            "---\n"
            "# overlays/prod/kustomization.yaml\n"
            "apiVersion: kustomize.config.k8s.io/v1beta1\n"
            "kind: Kustomization\n"
            "namespace: production\n"
            "resources:\n"
            "  - ../../base\n"
            "images:\n"
            "  - name: registry.yunqi.tech/order-service\n"
            "    newTag: v2.1.0\n"
            "patches:\n"
            "  - patch: |-\n"
            "      apiVersion: apps/v1\n"
            "      kind: Deployment\n"
            "      metadata:\n"
            "        name: order-service\n"
            "      spec:\n"
            "        replicas: 3\n\n"
            "# 预览: kubectl kustomize overlays/prod/"
        ),
        "exercise": "将一个服务改造为 Kustomize base + overlays 结构，支持 dev 和 prod。",
        "takeaway": "Kustomize告别多环境复制粘贴。"
    },
    {
        "day": 99,
        "title": "架构设计评审",
        "phase": "架构师之路",
        "story": (
            "张总安排小明做全公司 K8S 架构设计评审。他站在大屏前深吸一口气：\n"
            "集群架构——多节点高可用、节点池按负载划分；\n"
            "网络——NetworkPolicy 隔离、Ingress 统一入口；\n"
            "安全——RBAC 最小化、Pod 安全标准、镜像扫描；\n"
            "可观测性——三件套 + 告警分级；\n"
            "发布——CI/CD + GitOps + 金丝雀。\n"
            "张总赞许：'三个月前你还问 Pod 是什么。'老王微笑——徒弟出师了。"
        ),
        "concept": "架构设计最佳实践",
        "detail": (
            "生产级架构需考虑：集群——控制平面高可用、节点池划分、etcd 备份。"
            "网络——NetworkPolicy 微隔离、Ingress 管理。安全——RBAC 最小权限、"
            "Pod Security Standards。可观测性——三支柱全覆盖、SLO 量化。"
            "CI/CD——GitOps 自动化、金丝雀验证、自动回滚。容灾——跨可用区、PDB、故障演练。"
        ),
        "code": (
            "# K8S 生产架构检查清单\n\n"
            "# [集群]\n"
            "# - [ ] 控制平面高可用 (3+ Master)\n"
            "# - [ ] 节点池分离\n"
            "# - [ ] etcd 自动备份\n\n"
            "# [网络]\n"
            "# - [ ] 默认拒绝 + 白名单 NetworkPolicy\n"
            "# - [ ] Ingress 高可用\n\n"
            "# [安全]\n"
            "# - [ ] RBAC 最小权限\n"
            "# - [ ] Pod Security Standards\n"
            "# - [ ] 镜像仅来自可信仓库\n\n"
            "# [可观测性]\n"
            "# - [ ] Prometheus + Grafana\n"
            "# - [ ] 日志采集 (Loki/EFK)\n"
            "# - [ ] 告警分级 + 值班轮转\n"
            "# - [ ] 核心服务 SLO\n\n"
            "# [发布]\n"
            "# - [ ] GitOps (ArgoCD)\n"
            "# - [ ] CI 流水线\n"
            "# - [ ] 金丝雀发布\n\n"
            "# [容灾]\n"
            "# - [ ] 跨可用区调度\n"
            "# - [ ] PodDisruptionBudget\n"
            "# - [ ] 定期故障演练"
        ),
        "exercise": "对照架构检查清单评审你的集群，输出改进计划并排定优先级。",
        "takeaway": "架构设计是知识点的系统整合。"
    },
    {
        "day": 100,
        "title": "毕业日",
        "phase": "架构师之路",
        "story": (
            "第一百天。工位上放着蛋糕，写着'K8S 100天毕业快乐'。"
            "小明回想第一天——连 Pod 是什么都不知道，kubectl 输出都看不懂。"
            "而现在，他能独立设计架构、排查故障、搭建 CI/CD、部署监控告警。"
            "张总举杯：'100天证明了方法对、肯坚持，什么都能学会。'"
            "老王说：'你不再是学生了。但 Service Mesh、eBPF……学习没有终点。'"
            "小明看向窗外，云起科技 Logo 在阳光下闪光。新的旅程，才刚刚开始。"
        ),
        "concept": "知识全景与学习路线",
        "detail": (
            "100天覆盖：基础——Pod、Deployment、Service等核心资源；"
            "配置——ConfigMap、Secret、PV/PVC；网络——Ingress、NetworkPolicy、DNS；"
            "调度——Affinity、HPA/VPA；安全——RBAC、Pod Security；"
            "可观测性——Prometheus、Loki、AlertManager、SLO；"
            "CI/CD——GitOps、ArgoCD、Kustomize、金丝雀。"
            "下一步：Istio、Operator开发、混沌工程、CKA认证。"
        ),
        "code": (
            "# 100天知识全景图\n"
            "#\n"
            "#              ┌───────────────┐\n"
            "#              │ K8S 100 Days  │\n"
            "#              └───────┬───────┘\n"
            "#        ┌────────────┼────────────┐\n"
            "#  ┌─────┴─────┐ ┌────┴────┐ ┌─────┴─────┐\n"
            "#  │ 基础资源  │ │ 网络存储│ │ 调度安全  │\n"
            "#  │ Pod/Deploy│ │ Svc/Ing │ │ RBAC/PSS  │\n"
            "#  │ RS/DS/Job │ │ PV/CM   │ │ HPA/Taint │\n"
            "#  └───────────┘ └─────────┘ └───────────┘\n"
            "#        ┌────────────┼────────────┐\n"
            "#  ┌─────┴─────┐ ┌────┴────┐ ┌─────┴─────┐\n"
            "#  │ 可观测性  │ │  CI/CD  │ │ 进阶方向  │\n"
            "#  │ Prom/Loki │ │ GitOps  │ │ Istio     │\n"
            "#  │ Grafana   │ │ ArgoCD  │ │ Operator  │\n"
            "#  │ Alert/SLO │ │ Canary  │ │ CKA/CKAD  │\n"
            "#  └───────────┘ └─────────┘ └───────────┘\n\n"
            "# 下一步推荐：\n"
            "# 1. CKA 认证\n"
            "# 2. Istio Service Mesh\n"
            "# 3. Operator 开发\n"
            "# 4. Chaos Mesh 混沌工程\n"
            "# 5. 平台工程 (IDP)"
        ),
        "exercise": "回顾100天笔记，选出最有帮助的5个知识点，写一篇学习总结分享给团队。",
        "takeaway": "毕业不是终点，是新旅程的起点。"
    },
]
