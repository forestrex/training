DAYS = [
    {
        "day": 26,
        "title": "资源的战争",
        "phase": "生产上线",
        "story": (
            "周一早晨，小明刚到工位就收到告警：订单服务响应超时。他登上监控大屏一看，CPU 使用率飙到了 95%。"
            "老王端着咖啡走过来看了眼终端皱起眉头：'又来了。数据分析团队的批处理任务把 CPU 全占了，你的订单服务分不到资源。'"
            "小明无奈：'那怎么办？'老王说：'一栋楼每家不限量用电，迟早跳闸。我们必须给每个 Pod 规定资源用量。"
            "K8S 有一套完整的管控机制，从 Pod 到命名空间都能管。从明天起我一套一套教你配。'"
        ),
        "concept": "K8S 资源管理概述",
        "detail": (
            "K8S 中 Node 的 CPU 和内存是有限的共享资源，不加管控会导致 Pod 互相争抢。"
            "K8S 提供多层管理：Pod 级的 requests/limits 定义单 Pod 用量；"
            "Namespace 级的 ResourceQuota 限制团队总量；LimitRange 设置默认值。"
            "调度器根据 requests 选 Node，kubelet 根据 limits 做运行时限制。"
        ),
        "code": "# 查看 Node 资源使用\nkubectl top nodes\n\n# 查看某 Node 上 Pod 资源占用\nkubectl describe node <node-name> | grep -A 20 'Allocated resources'",
        "exercise": "运行 kubectl top nodes 和 kubectl top pods，找出 CPU 和内存使用最高的 Pod。",
        "takeaway": "资源不管控，生产必出事。"
    },
    {
        "day": 27,
        "title": "CPU内存预算",
        "phase": "生产上线",
        "story": (
            "下午，老王把小明叫到白板前，画了个方框代表 Node：'假设这台机器有 4 核 CPU、8G 内存，你的服务需要多少？'"
            "小明想了想：'平时 0.5 核、512M，高峰可能翻倍。'老王画了两条线：'requests 是低保，调度器保证给你这么多；"
            "limits 是天花板，超了会被限制。'小明看着 YAML 问：'CPU 单位 m 是什么意思？'"
            "'毫核，1000m 就是一个完整的核。'小明点头，开始给所有服务加资源配置。"
        ),
        "concept": "requests 与 limits",
        "detail": (
            "resources.requests 是调度器选 Node 的依据，保证最低资源。"
            "resources.limits 是使用上限，由 kubelet 通过 cgroups 执行。"
            "CPU 单位用核数（0.5）或毫核（500m），内存用 Mi、Gi。"
            "建议 requests 设为平时用量，limits 设为峰值的 1.2-1.5 倍。"
        ),
        "code": (
            "apiVersion: v1\n"
            "kind: Pod\n"
            "metadata:\n"
            "  name: order-service\n"
            "spec:\n"
            "  containers:\n"
            "  - name: order\n"
            "    image: yunqi/order-service:v2\n"
            "    resources:\n"
            "      requests:\n"
            "        cpu: \"500m\"\n"
            "        memory: \"512Mi\"\n"
            "      limits:\n"
            "        cpu: \"1000m\"\n"
            "        memory: \"1Gi\""
        ),
        "exercise": "给你的 Deployment 的 Pod 模板添加 requests 和 limits，apply 后用 describe pod 查看是否生效。",
        "takeaway": "requests低保，limits上限。"
    },
    {
        "day": 28,
        "title": "OOM之谜",
        "phase": "生产上线",
        "story": (
            "一大早，用户服务一直重启。kubectl get pods 显示 OOMKilled，RESTARTS 17 次。"
            "老王看了一眼：'OOM 就是内存超限，容器被内核直接杀掉。'小明查 describe pod，Exit Code 137。"
            "'137 是 SIGKILL 信号。你设了 256Mi 的 limits，但 JVM 堆配了 512M，肯定超。'"
            "小明拍脑袋：'JVM -Xmx 比容器 limits 大！'老王说：'limits 要比 -Xmx 多留 30% 余量。'"
        ),
        "concept": "OOMKilled 与内存管理",
        "detail": (
            "容器内存超过 limits.memory 时，OOM Killer 终止进程，状态变为 OOMKilled，"
            "退出码 137（128+9=SIGKILL）。K8S 会自动重启，但若持续超限会形成 CrashLoopBackOff。"
            "排查：1) describe pod 查 Last State；2) 检查应用内存占用；"
            "3) Java 应用确保 -Xmx 加非堆内存小于 limits。"
        ),
        "code": (
            "# 查看 Pod 重启原因\n"
            "kubectl describe pod user-service-xxx | grep -A 5 'Last State'\n\n"
            "# 查看事件\n"
            "kubectl get events --field-selector involvedObject.name=user-service-xxx\n\n"
            "# Java 推荐：JVM -Xmx384m，limits.memory 512Mi"
        ),
        "exercise": "部署一个 memory limits 64Mi 的 Pod，运行不断申请内存的程序，观察 OOMKilled 现象。",
        "takeaway": "OOM即内存超标，137是死亡码。"
    },
    {
        "day": 29,
        "title": "CPU被限速了",
        "phase": "生产上线",
        "story": (
            "推荐服务 P99 延迟从 50ms 飙到 800ms，但内存和错误率正常。老王看监控：'CPU Throttling 60% 了。'"
            "小明不解。老王解释：'内存超限是直接杀，CPU 超限是限速——就像限速 120 你想开 200，不没收你车但强制降速。"
            "CFS 每 100ms 一个周期，limits 500m 每周期只能用 50ms，用完等下个周期。'"
            "小明恍然：'请求来了但 CPU 被冻结，得排队！那 CPU limits 不该太紧？'老王点头。"
        ),
        "concept": "CPU Throttling",
        "detail": (
            "CPU 是可压缩资源，超过 limits 不被杀掉而是限速。CFS 每 100ms 一周期，"
            "limits 决定每周期可用时间配额，如 500m=50ms/周期。配额用尽进程暂停，导致延迟升高。"
            "requests 只影响调度不限速。一种实践是只设 requests 不设 CPU limits，"
            "允许突发使用空闲 CPU，但需监控防止独占。"
        ),
        "code": (
            "# 查看 Pod CPU 使用\n"
            "kubectl top pod -n production\n\n"
            "# 只设 requests 不设 CPU limits\n"
            "resources:\n"
            "  requests:\n"
            "    cpu: \"500m\"\n"
            "    memory: \"512Mi\"\n"
            "  limits:\n"
            "    memory: \"1Gi\""
        ),
        "exercise": "给 Pod 设极低 CPU limits（100m），用压测工具发请求，观察延迟变化和 throttling 指标。",
        "takeaway": "CPU超限不杀，而是限速排队。"
    },
    {
        "day": 30,
        "title": "QoS三等公民",
        "phase": "生产上线",
        "story": (
            "午饭时小明问：'Node 内存不足时，为什么我的测试 Pod 先被杀？'老王说：'K8S 把 Pod 分三等，"
            "像飞机的头等舱、商务舱、经济舱。'他在纸巾上画表：'Guaranteed——requests 等于 limits 且都设了；"
            "Burstable——设了 requests 但不等于 limits；BestEffort——啥都没设。'"
            "小明回想：'我测试 Pod 没设 resources，是 BestEffort，最先被驱逐！'"
        ),
        "concept": "QoS 等级",
        "detail": (
            "K8S 自动分配 QoS 等级：Guaranteed（requests==limits 且全设）优先级最高，最后被驱逐；"
            "Burstable（设了 requests 或 limits 但不满足 Guaranteed）优先级居中；"
            "BestEffort（未设任何 resources）最先被驱逐。"
            "Node 内存压力大时按 BestEffort→Burstable→Guaranteed 顺序驱逐。"
        ),
        "code": (
            "# 查看 QoS 等级\n"
            "kubectl get pod <name> -o jsonpath='{.status.qosClass}'\n\n"
            "# Guaranteed 示例\n"
            "resources:\n"
            "  requests:\n"
            "    cpu: \"500m\"\n"
            "    memory: \"512Mi\"\n"
            "  limits:\n"
            "    cpu: \"500m\"\n"
            "    memory: \"512Mi\""
        ),
        "exercise": "分别创建三个不同 QoS 的 Pod，用 jsonpath 查看各自的 qosClass。",
        "takeaway": "Guaranteed最安全，裸奔最先死。"
    },
    {
        "day": 31,
        "title": "部门资源预算",
        "phase": "生产上线",
        "story": (
            "周三例会上张总一脸严肃：'上个月云服务账单超了 40%，数据团队把集群资源全占了。我要求每个团队有资源上限！'"
            "会后老王拉着小明：'K8S 有 ResourceQuota，给每个 Namespace 设资源上限，像公司给部门定预算一样。'"
            "他们规划好各团队的 CPU 和内存额度，小明写好 YAML 并 apply。"
            "他试着创建超配额的 Deployment，果然报错 exceeded quota。'这下张总该放心了。'"
        ),
        "concept": "ResourceQuota",
        "detail": (
            "ResourceQuota 是命名空间级资源配额控制，可限制 CPU、内存总量及对象数量（Pod 数、Service 数等）。"
            "启用后该命名空间的 Pod 必须设 requests，否则被拒（除非有 LimitRange 默认值）。"
            "通过 Admission Controller 在 API Server 层拦截超额请求。"
            "用 kubectl describe quota 查看使用情况。"
        ),
        "code": (
            "apiVersion: v1\n"
            "kind: ResourceQuota\n"
            "metadata:\n"
            "  name: team-quota\n"
            "  namespace: production\n"
            "spec:\n"
            "  hard:\n"
            "    requests.cpu: \"16\"\n"
            "    requests.memory: \"32Gi\"\n"
            "    limits.cpu: \"32\"\n"
            "    limits.memory: \"64Gi\"\n"
            "    pods: \"50\""
        ),
        "exercise": "在测试命名空间创建小配额的 ResourceQuota，尝试创建超额 Pod 并观察报错。",
        "takeaway": "ResourceQuota给团队定预算。"
    },
    {
        "day": 32,
        "title": "默认值的力量",
        "phase": "生产上线",
        "story": (
            "启用 ResourceQuota 后，好几个同事投诉创建 Pod 失败。原来开启配额后必须设 resources，但很多人忘了。"
            "老王说：'不能指望每人都记得。LimitRange 可以设默认值，不写系统自动补上。'"
            "小明配了默认 requests 200m/256Mi，limits 500m/512Mi。第二天实习生部署了没写 resources 的 Pod，"
            "系统自动加上默认值，正常运行。小明感叹：'好默认值省一半麻烦。'"
        ),
        "concept": "LimitRange",
        "detail": (
            "LimitRange 设置命名空间级资源约束：default（默认 limits）、defaultRequest（默认 requests）、"
            "max/min（允许范围）、maxLimitRequestRatio（比值上限）。"
            "通过 Admission Controller 自动注入默认值或拒绝超范围请求。"
            "与 ResourceQuota 配合：Quota 管总量，LimitRange 管单 Pod 合理性。"
        ),
        "code": (
            "apiVersion: v1\n"
            "kind: LimitRange\n"
            "metadata:\n"
            "  name: default-limits\n"
            "  namespace: production\n"
            "spec:\n"
            "  limits:\n"
            "  - type: Container\n"
            "    default:\n"
            "      cpu: \"500m\"\n"
            "      memory: \"512Mi\"\n"
            "    defaultRequest:\n"
            "      cpu: \"200m\"\n"
            "      memory: \"256Mi\"\n"
            "    max:\n"
            "      cpu: \"4\"\n"
            "      memory: \"8Gi\"\n"
            "    min:\n"
            "      cpu: \"100m\"\n"
            "      memory: \"128Mi\""
        ),
        "exercise": "创建 LimitRange 后部署不写 resources 的 Pod，用 describe pod 检查是否自动注入默认值。",
        "takeaway": "LimitRange是开发者的安全网。"
    },
    {
        "day": 33,
        "title": "数据库的烦恼",
        "phase": "生产上线",
        "story": (
            "小明接到新任务：把 MySQL 也迁到 K8S。他信心满满用 Deployment 部署了 3 副本挂 PVC。结果三个实例往同一 PVC "
            "写数据互相覆盖，滚动更新时主从混乱，Pod 重建后名字变了从库找不到主库。他满头大汗去找老王。"
            "老王大笑：'用 Deployment 部署数据库，就像让没名字的临时工管图书馆——谁是馆长？换人就乱。"
            "数据库是有状态应用，需要固定身份、独立数据卷、有序启停。这种场景需要 StatefulSet。'"
        ),
        "concept": "有状态 vs 无状态应用",
        "detail": (
            "无状态应用每个实例完全相同，可随意替换，如 Web 服务，适合 Deployment 管理。"
            "有状态应用每个实例有唯一身份、需要持久存储和稳定网络标识，如数据库、消息队列。"
            "Deployment 的 Pod 名随机、PVC 共享、更新无序，不满足有状态需求。"
            "K8S 为此提供了 StatefulSet 控制器专门解决有状态应用的编排问题。"
        ),
        "code": (
            "# Deployment Pod 名称随机\n"
            "kubectl get pods -l app=mysql\n"
            "# mysql-5d4f7b8c9-abc12    1/1  Running\n"
            "# mysql-5d4f7b8c9-xyz89    1/1  Running\n"
            "# Pod 重建后名字变化，无法稳定寻址"
        ),
        "exercise": "列出你集群中的 Deployment，思考哪些是无状态可用 Deployment，哪些需要有状态管理。",
        "takeaway": "有状态应用需要固定身份。"
    },
    {
        "day": 34,
        "title": "有状态控制器",
        "phase": "生产上线",
        "story": (
            "老王写 StatefulSet YAML：'和 Deployment 的三大区别——第一，要配 Headless Service，"
            "clusterIP 设为 None，让每个 Pod 有独立 DNS。第二，volumeClaimTemplates 为每个 Pod 创建专属 PVC。"
            "第三，Pod 名字固定从 0 编号。'apply 后 Pod 按顺序启动：mysql-0 先 Running，然后 mysql-1 创建，"
            "最后 mysql-2。'有序启动！主库先起从库再连，完美！'小明兴奋地说。"
        ),
        "concept": "StatefulSet",
        "detail": (
            "StatefulSet 管理有状态应用：1) Pod 名格式 {name}-{ordinal}，重建不变；"
            "2) volumeClaimTemplates 为每个 Pod 创建独立 PVC，重建后自动关联；"
            "3) 按编号顺序创建（0,1,2），逆序删除；"
            "4) 配合 Headless Service，每个 Pod 可通过 "
            "{pod}.{svc}.{ns}.svc.cluster.local 访问。"
        ),
        "code": (
            "apiVersion: v1\n"
            "kind: Service\n"
            "metadata:\n"
            "  name: mysql-headless\n"
            "spec:\n"
            "  clusterIP: None\n"
            "  selector:\n"
            "    app: mysql\n"
            "  ports:\n"
            "  - port: 3306\n"
            "---\n"
            "apiVersion: apps/v1\n"
            "kind: StatefulSet\n"
            "metadata:\n"
            "  name: mysql\n"
            "spec:\n"
            "  serviceName: mysql-headless\n"
            "  replicas: 3\n"
            "  selector:\n"
            "    matchLabels:\n"
            "      app: mysql\n"
            "  template:\n"
            "    metadata:\n"
            "      labels:\n"
            "        app: mysql\n"
            "    spec:\n"
            "      containers:\n"
            "      - name: mysql\n"
            "        image: mysql:8.0\n"
            "        ports:\n"
            "        - containerPort: 3306\n"
            "        env:\n"
            "        - name: MYSQL_ROOT_PASSWORD\n"
            "          value: \"my-secret-pw\"\n"
            "        volumeMounts:\n"
            "        - name: data\n"
            "          mountPath: /var/lib/mysql\n"
            "  volumeClaimTemplates:\n"
            "  - metadata:\n"
            "      name: data\n"
            "    spec:\n"
            "      accessModes: [\"ReadWriteOnce\"]\n"
            "      resources:\n"
            "        requests:\n"
            "          storage: 10Gi"
        ),
        "exercise": "部署 MySQL StatefulSet，观察 Pod 创建顺序，删除 mysql-1 后观察重建是否保持原名和 PVC。",
        "takeaway": "StatefulSet让Pod有名有份。"
    },
    {
        "day": 35,
        "title": "稳定网络标识",
        "phase": "生产上线",
        "story": (
            "小明研究 StatefulSet 细节。Pod 列表：mysql-0、mysql-1、mysql-2，名字固定。"
            "PVC：data-mysql-0、data-mysql-1、data-mysql-2，一一对应。他在 Pod 内 nslookup："
            "'mysql-0.mysql-headless 解析到了 Pod IP！'老王说：'普通 Service DNS 解析到 ClusterIP，"
            "Headless Service 直接解析到每个 Pod IP。从库通过 mysql-0.mysql-headless 找主库，"
            "不管重启多少次 DNS 名永远不变。'小明恍然：'这就是稳定网络标识的价值！'"
        ),
        "concept": "Headless Service 与稳定网络标识",
        "detail": (
            "Headless Service（clusterIP: None）不分配 ClusterIP，DNS 直接返回 Pod IP 列表。"
            "配合 StatefulSet 每个 Pod 有独立 DNS：{pod}.{svc}.{ns}.svc.cluster.local。"
            "PVC 命名：{template-name}-{sts-name}-{ordinal}。"
            "Pod 删除重建后名称、DNS、PVC 绑定均不变，保证有状态应用稳定性。"
        ),
        "code": (
            "# 查看 StatefulSet Pod\n"
            "kubectl get pods -l app=mysql\n"
            "# mysql-0   1/1  Running\n"
            "# mysql-1   1/1  Running\n"
            "# mysql-2   1/1  Running\n\n"
            "# 查看 PVC\n"
            "kubectl get pvc -l app=mysql\n\n"
            "# 在 Pod 内解析 DNS\n"
            "kubectl exec -it mysql-0 -- nslookup mysql-1.mysql-headless"
        ),
        "exercise": "进入 mysql-0，用 nslookup 解析 Headless Service 名和每个 Pod 的独立 DNS，对比结果。",
        "takeaway": "Headless让每个Pod可精确寻址。"
    },
    {
        "day": 36,
        "title": "每台机器的兵",
        "phase": "生产上线",
        "story": (
            "运维老赵找小明：'要在每台 Node 部署日志采集 Agent。'小明想用 Deployment 设副本数等于 Node 数，"
            "但新增 Node 还得手动改。他翻文档找到 DaemonSet——确保每个 Node 运行且只运行一个 Pod，"
            "新 Node 自动部署，删 Node 自动清理。他配了 Fluentd 挂载 /var/log，apply 后每个 Node 恰好一个 Pod。"
            "老赵连连点头。老王路过补充：'DaemonSet 还常部署监控 Agent 和网络插件。'"
        ),
        "concept": "DaemonSet",
        "detail": (
            "DaemonSet 确保每个 Node 运行一个 Pod 副本。典型场景：日志采集（Fluentd）、"
            "监控 Agent（Node Exporter）、网络插件（Calico）、存储驱动。"
            "特点：新 Node 自动调度 Pod，Node 移除自动清理；可通过 nodeSelector 选择特定 Node。"
            "更新策略支持 RollingUpdate 和 OnDelete。"
        ),
        "code": (
            "apiVersion: apps/v1\n"
            "kind: DaemonSet\n"
            "metadata:\n"
            "  name: fluentd\n"
            "  namespace: kube-system\n"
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
            "      - name: fluentd\n"
            "        image: fluent/fluentd:v1.16\n"
            "        resources:\n"
            "          requests:\n"
            "            cpu: \"100m\"\n"
            "            memory: \"200Mi\"\n"
            "        volumeMounts:\n"
            "        - name: varlog\n"
            "          mountPath: /var/log\n"
            "          readOnly: true\n"
            "      volumes:\n"
            "      - name: varlog\n"
            "        hostPath:\n"
            "          path: /var/log"
        ),
        "exercise": "部署一个简单 DaemonSet，用 kubectl get pods -o wide 确认每个 Node 恰好一个 Pod。",
        "takeaway": "DaemonSet保证每Node一个。"
    },
    {
        "day": 37,
        "title": "一次性任务",
        "phase": "生产上线",
        "story": (
            "产品经理老周说：'要做一次数据迁移，500 万条数据转换格式，跑一次就行。'"
            "小明觉得用 Deployment 跑完再手动删不够优雅，翻文档找到了 Job——专门做一次性任务，"
            "成功完成后 Pod 停止但保留日志，失败自动重试。他设了 backoffLimit: 3，把迁移脚本打成镜像，"
            "apply 后 Pod 从 Running 变 Completed，500 万条迁移成功。老周看了说：'以后都这么干！'"
        ),
        "concept": "Job",
        "detail": (
            "Job 是一次性任务控制器，Pod 成功完成（退出码 0）后标记 Complete。"
            "关键字段：completions（需成功次数）、parallelism（并行数）、"
            "backoffLimit（重试次数）、activeDeadlineSeconds（超时）、"
            "ttlSecondsAfterFinished（完成后清理时间）。"
            "适用于数据迁移、批处理、一次性计算。"
        ),
        "code": (
            "apiVersion: batch/v1\n"
            "kind: Job\n"
            "metadata:\n"
            "  name: data-migration\n"
            "spec:\n"
            "  completions: 1\n"
            "  backoffLimit: 3\n"
            "  ttlSecondsAfterFinished: 86400\n"
            "  template:\n"
            "    spec:\n"
            "      restartPolicy: Never\n"
            "      containers:\n"
            "      - name: migrate\n"
            "        image: yunqi/data-migration:v1\n"
            "        command: [\"python\", \"migrate.py\"]\n"
            "        resources:\n"
            "          requests:\n"
            "            cpu: \"500m\"\n"
            "            memory: \"1Gi\""
        ),
        "exercise": "创建一个 Job 运行 echo 'Hello' && sleep 5，观察 Pod 从 Running 到 Completed 的变化并查看日志。",
        "takeaway": "Job专治一次性任务。"
    },
    {
        "day": 38,
        "title": "凌晨的备份",
        "phase": "生产上线",
        "story": (
            "MySQL 上线后老王提醒：'数据库最重要的是什么？'小明脱口而出：'备份！'他想到 CronJob——定时版的 Job。"
            "schedule 填 '0 2 * * *'（每天凌晨 2 点），跑 mysqldump。他又想到：'如果备份太慢，下次调度时还没跑完？'"
            "文档里有 concurrencyPolicy：Forbid 跳过、Replace 替换、Allow 同时跑。"
            "他设成 Forbid，又加了 startingDeadlineSeconds 防积压，安心下班了。"
        ),
        "concept": "CronJob",
        "detail": (
            "CronJob 按 cron 表达式定时创建 Job。格式：分 时 日 月 星期。"
            "关键字段：schedule（必填）、concurrencyPolicy（Allow/Forbid/Replace）、"
            "startingDeadlineSeconds（补救窗口）、successfulJobsHistoryLimit（保留成功数，默认 3）、"
            "failedJobsHistoryLimit（保留失败数，默认 1）。"
            "典型场景：数据库备份、日志清理、报表生成。"
        ),
        "code": (
            "apiVersion: batch/v1\n"
            "kind: CronJob\n"
            "metadata:\n"
            "  name: mysql-backup\n"
            "spec:\n"
            "  schedule: \"0 2 * * *\"\n"
            "  concurrencyPolicy: Forbid\n"
            "  successfulJobsHistoryLimit: 7\n"
            "  failedJobsHistoryLimit: 3\n"
            "  jobTemplate:\n"
            "    spec:\n"
            "      template:\n"
            "        spec:\n"
            "          restartPolicy: OnFailure\n"
            "          containers:\n"
            "          - name: backup\n"
            "            image: mysql:8.0\n"
            "            command:\n"
            "            - /bin/sh\n"
            "            - -c\n"
            "            - |\n"
            "              mysqldump -h mysql-0.mysql-headless \\\n"
            "                -u root -p$MYSQL_ROOT_PASSWORD \\\n"
            "                --all-databases > /backup/$(date +%Y%m%d).sql"
        ),
        "exercise": "创建每分钟执行一次的 CronJob（'*/1 * * * *'），运行 date 命令，观察自动创建 Job 的过程。",
        "takeaway": "CronJob是K8S定时任务管家。"
    },
    {
        "day": 39,
        "title": "工作负载选型",
        "phase": "生产上线",
        "story": (
            "周五，小明整理这两周的知识画了棵决策树。老王补充：'先问长期运行还是一次性——一次性再问定时不定时，"
            "定时用 CronJob，不定时用 Job。长期的再问有状态无状态——有状态 StatefulSet，无状态 Deployment。"
            "还有每 Node 都需要的用 DaemonSet。'小明加了真实案例：Web API→Deployment，"
            "MySQL→StatefulSet，日志采集→DaemonSet，数据迁移→Job，每日备份→CronJob。"
            "小李路过看了一眼：'清楚！'老王笑道：'好架构选型就是问对问题。'"
        ),
        "concept": "工作负载选型指南",
        "detail": (
            "五种工作负载选型：Deployment（无状态长期服务，如 Web/API）；"
            "StatefulSet（有状态服务，如数据库、消息队列）；"
            "DaemonSet（每 Node 守护进程，如日志监控 Agent）；"
            "Job（一次性批处理，如数据迁移）；CronJob（定时任务，如备份清理）。"
            "先看运行模式，再看状态需求，最后看部署模式。"
        ),
        "code": (
            "# 查看各类工作负载\n"
            "kubectl get deployments,statefulsets,daemonsets,jobs,cronjobs -A\n\n"
            "# 决策树：\n"
            "# 一次性？ → 定时？ → CronJob / Job\n"
            "# 长期？  → 每Node一个？ → DaemonSet\n"
            "#         → 有状态？ → StatefulSet\n"
            "#         → 无状态？ → Deployment"
        ),
        "exercise": "列出你项目中所有服务，按决策树分类到五种工作负载并说明理由。",
        "takeaway": "问对问题，选型自然清晰。"
    },
    {
        "day": 40,
        "title": "月中回顾",
        "phase": "生产上线",
        "story": (
            "周六凌晨 3 点告警：推荐服务全部 OOMKilled。小明条件反射般排查——get pods 看 CrashLoopBackOff，"
            "describe pod 看 Exit Code 137，top pod 看内存达 limits。判断：新版本内存泄漏，"
            "临时调大 limits 从 512Mi 到 1Gi，apply 后恢复，全程不到 10 分钟。"
            "周一早会老王当众夸他。张总说：'K8S 这条路走对了。'小明知道这才是前半段的结束。"
        ),
        "concept": "工作负载知识回顾",
        "detail": (
            "Day 26-40 回顾：资源管理三板斧（requests/limits、ResourceQuota、LimitRange）；"
            "CPU 可压缩限速 vs 内存不可压缩 OOMKill；QoS 三等级；"
            "五大工作负载（Deployment/StatefulSet/DaemonSet/Job/CronJob）；"
            "StatefulSet 三要素（Headless Service + 固定命名 + volumeClaimTemplates）。"
        ),
        "code": (
            "# OOMKilled 排查流程\n"
            "kubectl get pods -n production\n"
            "kubectl describe pod <name> | grep -A 10 'Last State'\n"
            "kubectl top pod -n production\n"
            "kubectl edit deployment <name>  # 调大 limits\n"
            "kubectl get events --sort-by='.lastTimestamp'"
        ),
        "exercise": "模拟一次 OOMKilled 事件完整排查：发现、定位、恢复、复盘，写成简短故障报告。",
        "takeaway": "独立排查线上问题才算入门。"
    },
    {
        "day": 41,
        "title": "流量洪峰来了",
        "phase": "成长阵痛",
        "story": (
            "张总宣布：'下月 618 大促，流量预计 10 倍。技术团队准备好了吗？'会场沉默。"
            "小明算了算：订单服务 3 副本每个 500 QPS，峰值 1500。10 倍需要 30 个副本，"
            "但提前开满浪费资源，流量下来还得手动缩。他找老王：'能自动扩缩容吗？'"
            "老王说：'K8S 有 HPA 调 Pod 数、VPA 调 Pod 资源、Cluster Autoscaler 调 Node 数，"
            "三层弹性配合，从容应对洪峰。'小明搓搓手：'赶紧教我！'"
        ),
        "concept": "弹性伸缩概述",
        "detail": (
            "K8S 弹性伸缩三维度：HPA 水平伸缩，自动增减 Pod 数，基于 CPU/内存/自定义指标；"
            "VPA 垂直伸缩，自动调整单 Pod 的 requests/limits；"
            "Cluster Autoscaler 集群伸缩，Pod 无法调度时自动加 Node。"
            "核心目标：保证 SLA 的同时最大化资源利用率、降低成本。"
        ),
        "code": (
            "# 查看 HPA 配置\n"
            "kubectl get hpa -A\n\n"
            "# 三层弹性架构\n"
            "# Layer 1: HPA  - 调 Pod 数量（最常用）\n"
            "# Layer 2: VPA  - 调 Pod 资源配额\n"
            "# Layer 3: CA   - 调 Node 数量"
        ),
        "exercise": "计算你的某个服务在 10 倍流量下需要多少 Pod 和 Node 资源，思考自动伸缩方案。",
        "takeaway": "弹性伸缩让系统随流量伸缩。"
    },
    {
        "day": 42,
        "title": "HPA自动扩缩",
        "phase": "成长阵痛",
        "story": (
            "老王写了 kubectl autoscale 命令：'当订单服务平均 CPU 超 50%，自动扩 Pod，最少 3 最多 20。'"
            "小明问如何验证。老王打开压测工具模拟大量请求涌入。两人盯着监控面板，CPU 爬升到 70%，Pod 从 3 变 5 再变 8。"
            "'自动扩了！'小明瞪大眼睛。停掉压测后 CPU 下降，但 Pod 过了好一阵才慢慢减少。"
            "小明注意到缩容比扩容慢得多，老王说：'这叫冷却期，防止刚撤人流量又来了。明天详细讲。'"
        ),
        "concept": "HPA（Horizontal Pod Autoscaler）",
        "detail": (
            "HPA 根据 Pod 资源使用率自动调整副本数。每 15 秒从 Metrics Server 获取指标，"
            "计算公式：期望副本 = ceil(当前副本 × 当前值/目标值)。"
            "前提条件：集群部署 Metrics Server，且 Pod 设了 requests 作为计算基准。"
            "支持 CPU、内存和自定义指标（如 QPS、队列长度）。"
        ),
        "code": (
            "# 命令行创建\n"
            "kubectl autoscale deployment order-service \\\n"
            "  --cpu-percent=50 --min=3 --max=20\n\n"
            "# YAML 方式\n"
            "apiVersion: autoscaling/v2\n"
            "kind: HorizontalPodAutoscaler\n"
            "metadata:\n"
            "  name: order-service-hpa\n"
            "spec:\n"
            "  scaleTargetRef:\n"
            "    apiVersion: apps/v1\n"
            "    kind: Deployment\n"
            "    name: order-service\n"
            "  minReplicas: 3\n"
            "  maxReplicas: 20\n"
            "  metrics:\n"
            "  - type: Resource\n"
            "    resource:\n"
            "      name: cpu\n"
            "      target:\n"
            "        type: Utilization\n"
            "        averageUtilization: 50"
        ),
        "exercise": "为 Deployment 创建 HPA，用压测触发扩容，用 kubectl get hpa -w 实时观察变化。",
        "takeaway": "HPA让Pod数随负载自动调。"
    },
    {
        "day": 43,
        "title": "HPA的策略",
        "phase": "成长阵痛",
        "story": (
            "小明仔细观察 HPA 行为：扩容 1 分钟内触发，缩容等了将近 5 分钟才开始。老王解释：'扩容要快——流量来了赶紧加人。"
            "缩容要慢——万一短暂波谷刚缩完又来了，反复抖动比不伸缩更糟糕。'他打开 behavior 配置项：'可以分别控制"
            "扩容和缩容策略。比如扩容每次最多翻倍，缩容每分钟最多减 20%。'"
            "小明又问 stabilizationWindowSeconds 是什么。'稳定窗口期，让系统冷静再做决定。'"
        ),
        "concept": "HPA 扩缩策略与冷却期",
        "detail": (
            "HPA v2 的 behavior 字段分别定义扩容和缩容策略："
            "stabilizationWindowSeconds 稳定窗口防抖动（缩容默认 300s，扩容默认 0s）；"
            "policies 设置步长（Pod 数或百分比）；selectPolicy 取 Max/Min/Disabled。"
            "最佳实践：扩容快（窗口短步长大），缩容慢（窗口长步长小）。"
        ),
        "code": (
            "apiVersion: autoscaling/v2\n"
            "kind: HorizontalPodAutoscaler\n"
            "metadata:\n"
            "  name: order-service-hpa\n"
            "spec:\n"
            "  scaleTargetRef:\n"
            "    apiVersion: apps/v1\n"
            "    kind: Deployment\n"
            "    name: order-service\n"
            "  minReplicas: 3\n"
            "  maxReplicas: 20\n"
            "  metrics:\n"
            "  - type: Resource\n"
            "    resource:\n"
            "      name: cpu\n"
            "      target:\n"
            "        type: Utilization\n"
            "        averageUtilization: 50\n"
            "  behavior:\n"
            "    scaleUp:\n"
            "      stabilizationWindowSeconds: 0\n"
            "      policies:\n"
            "      - type: Percent\n"
            "        value: 100\n"
            "        periodSeconds: 15\n"
            "    scaleDown:\n"
            "      stabilizationWindowSeconds: 300\n"
            "      policies:\n"
            "      - type: Percent\n"
            "        value: 20\n"
            "        periodSeconds: 60"
        ),
        "exercise": "修改 HPA 缩容窗口为 60 秒，重新压测对比缩容速度变化。",
        "takeaway": "扩容要快，缩容要稳。"
    },
    {
        "day": 44,
        "title": "VPA纵向伸缩",
        "phase": "成长阵痛",
        "story": (
            "运维说：'视频转码服务单线程，HPA 扩 Pod 没用，瓶颈是单 Pod 资源不够。'"
            "小明犯难：'只能纵向扩展？得手动改 YAML 重启。'老王出场：'VPA 监控实际资源使用，"
            "自动推荐或调整 requests/limits。三种模式：Off 只推荐不动手，Initial 创建时设置，"
            "Auto 驱逐重建用新配置。'小明比喻：'Off 是说该涨但不涨，Auto 是直接全员调薪！'"
            "老王笑：'但 VPA 和 HPA 不要同时用 CPU 指标，会打架。'"
        ),
        "concept": "VPA（Vertical Pod Autoscaler）",
        "detail": (
            "VPA 自动调整 Pod 的 requests/limits。三组件：Recommender 分析历史数据给推荐值，"
            "Updater 驱逐配置不合理的 Pod，Admission Controller 创建时注入推荐值。"
            "模式：Off（仅推荐）、Initial（创建时生效）、Auto（自动调整会重启 Pod）。"
            "注意：需额外安装；VPA 和 HPA 不要同时基于相同指标。"
        ),
        "code": (
            "apiVersion: autoscaling.k8s.io/v1\n"
            "kind: VerticalPodAutoscaler\n"
            "metadata:\n"
            "  name: transcode-vpa\n"
            "spec:\n"
            "  targetRef:\n"
            "    apiVersion: apps/v1\n"
            "    kind: Deployment\n"
            "    name: video-transcode\n"
            "  updatePolicy:\n"
            "    updateMode: \"Auto\"\n"
            "  resourcePolicy:\n"
            "    containerPolicies:\n"
            "    - containerName: transcode\n"
            "      minAllowed:\n"
            "        cpu: \"250m\"\n"
            "        memory: \"256Mi\"\n"
            "      maxAllowed:\n"
            "        cpu: \"4\"\n"
            "        memory: \"8Gi\""
        ),
        "exercise": "以 Off 模式创建 VPA 对象，运行后查看推荐的 requests 值与手动设值对比。",
        "takeaway": "HPA加人手，VPA加能力。"
    },
    {
        "day": 45,
        "title": "大促日实战",
        "phase": "成长阵痛",
        "story": (
            "618 来了。0 点流量从 1500 飙到 15000 QPS。HPA 响应，Pod 从 3 扩到 12，"
            "Cluster Autoscaler 2 分钟内新增 3 台 Node。P99 延迟短暂升到 300ms 后回落到 100ms 以内。"
            "凌晨 1 点峰值 18000 QPS，20 Pod 满载。凌晨 3 点流量回落，但缩容策略长窗口，Pod 稳稳保持。"
            "复盘会张总说：'零事故！'老王拍小明肩膀：'你提前配好的 HPA 和预热策略立了大功。'"
        ),
        "concept": "弹性伸缩最佳实践",
        "detail": (
            "实战总结：1) 提前压测验证 HPA 配置；2) 大促前手动调高 minReplicas 预热；"
            "3) CPU 目标 50-70% 留余量；4) 大促期间临时禁用缩容；"
            "5) HPA + Cluster Autoscaler + 限流降级多层保障；"
            "6) 实时监控 Pod 数、延迟、错误率；7) 前后完整演练和复盘。"
        ),
        "code": (
            "# 大促前：预热\n"
            "kubectl patch hpa order-service-hpa \\\n"
            "  -p '{\"spec\":{\"minReplicas\":10}}'\n\n"
            "# 大促中：禁用缩容\n"
            "kubectl patch hpa order-service-hpa --type=merge \\\n"
            "  -p '{\"spec\":{\"behavior\":{\"scaleDown\":{\"selectPolicy\":\"Disabled\"}}}}'\n\n"
            "# 大促后：恢复\n"
            "kubectl patch hpa order-service-hpa \\\n"
            "  -p '{\"spec\":{\"minReplicas\":3}}'"
        ),
        "exercise": "制定一份大促弹性伸缩预案 checklist：预热步骤、参数调整、监控配置、应急回滚。",
        "takeaway": "弹性伸缩要配预案和演练。"
    },
    {
        "day": 46,
        "title": "DNS的魔法",
        "phase": "成长阵痛",
        "story": (
            "小李问：'前端调后端写 http://order-service:8080，这个名字怎么变成 IP 的？'"
            "小明说：'集群里有 CoreDNS。创建 Service 自动注册 DNS，Pod 的 resolv.conf 指向 CoreDNS。"
            "完整域名是 order-service.production.svc.cluster.local，同命名空间直接写短名就行，"
            "因为 resolv.conf 配了 search 域会自动补全。'老王端茶路过：'DNS 是服务发现的基础，"
            "搞懂它就搞懂微服务怎么互相找到对方。'"
        ),
        "concept": "K8S DNS 服务发现",
        "detail": (
            "CoreDNS 为每个 Service 注册 DNS：{svc}.{ns}.svc.cluster.local → ClusterIP。"
            "Pod 的 resolv.conf 配置：nameserver 指向 CoreDNS，"
            "search 列表含 {ns}.svc.cluster.local 等，所以同命名空间可用短名。"
            "Headless Service 的 DNS 直接返回 Pod IP 列表而非 ClusterIP。"
        ),
        "code": (
            "# 查看 DNS 配置\n"
            "kubectl exec -it <pod> -- cat /etc/resolv.conf\n\n"
            "# 测试解析\n"
            "kubectl exec -it <pod> -- nslookup order-service\n"
            "kubectl exec -it <pod> -- nslookup order-service.production.svc.cluster.local\n\n"
            "# 查看 CoreDNS\n"
            "kubectl get pods -n kube-system -l k8s-app=kube-dns"
        ),
        "exercise": "进入 Pod，分别用短名和 FQDN 解析 Service，再尝试解析不同命名空间的 Service。",
        "takeaway": "DNS是K8S服务发现的基石。"
    },
    {
        "day": 47,
        "title": "跨命名空间访问",
        "phase": "成长阵痛",
        "story": (
            "小李要从 dev 命名空间访问 shared 里的 auth-service，直接 curl auth-service:8080 报错解析不了。"
            "小明帮忙看了看：'在 dev 里写 auth-service 只会在 dev 找。要访问 shared 的服务得写 auth-service.shared。'"
            "改了地址果然通了。小李好奇为什么同命名空间不用写全，小明指着 resolv.conf：'search 第一条是 "
            "dev.svc.cluster.local，短名会先在 dev 里找。加上命名空间就补全到 shared 里了。'"
            "小李写了便利贴：'跨命名空间 = 服务名.命名空间名'。"
        ),
        "concept": "跨命名空间服务访问",
        "detail": (
            "DNS search 域决定解析顺序：auth-service 自动补全为 auth-service.dev.svc.cluster.local（同 NS）；"
            "auth-service.shared 补全为 auth-service.shared.svc.cluster.local（跨 NS）。"
            "最佳实践：同 NS 用短名；跨 NS 用 {svc}.{ns}；配置文件建议 FQDN 全路径。"
            "也可用 ExternalName Service 为跨 NS 访问创建别名。"
        ),
        "code": (
            "# 跨命名空间访问\n"
            "curl http://auth-service.shared:8080/api/auth\n\n"
            "# FQDN 全路径\n"
            "curl http://auth-service.shared.svc.cluster.local:8080\n\n"
            "# ExternalName 别名\n"
            "apiVersion: v1\n"
            "kind: Service\n"
            "metadata:\n"
            "  name: auth-service\n"
            "  namespace: dev\n"
            "spec:\n"
            "  type: ExternalName\n"
            "  externalName: auth-service.shared.svc.cluster.local"
        ),
        "exercise": "在两个命名空间各部署服务，从一个 Pod 用短名和跨 NS 名分别访问，验证 DNS 行为。",
        "takeaway": "跨NS访问：服务名.命名空间。"
    },
    {
        "day": 48,
        "title": "Ingress大门",
        "phase": "成长阵痛",
        "story": (
            "张总说：'三个服务各用 NodePort，端口一堆用户记不住，能不能统一一个域名不同路径？'"
            "小明想到 Ingress：'就像公司前台，所有访客一个大门进来，按部门引导到不同楼层。'"
            "他写了 Ingress YAML：/orders 转订单服务，/users 转用户服务。老王提醒：'Ingress 只是规则，"
            "干活的是 Ingress Controller，得先装一个。'小明 helm install 了 Nginx Ingress Controller，"
            "再 apply 规则。浏览器输入 api.yunqi.com/orders 成功返回数据！"
        ),
        "concept": "Ingress",
        "detail": (
            "Ingress 管理外部 HTTP/HTTPS 到集群 Service 的路由：基于路径转发、基于域名转发、"
            "TLS 终止、负载均衡等。Ingress 本身只是规则，需配合 Ingress Controller 生效。"
            "常见 Controller：Nginx Ingress、Traefik、HAProxy、AWS ALB。"
            "Controller 监听 Ingress 资源变化，动态更新路由配置。"
        ),
        "code": (
            "apiVersion: networking.k8s.io/v1\n"
            "kind: Ingress\n"
            "metadata:\n"
            "  name: yunqi-ingress\n"
            "  annotations:\n"
            "    nginx.ingress.kubernetes.io/rewrite-target: /\n"
            "spec:\n"
            "  ingressClassName: nginx\n"
            "  rules:\n"
            "  - host: api.yunqi.com\n"
            "    http:\n"
            "      paths:\n"
            "      - path: /orders\n"
            "        pathType: Prefix\n"
            "        backend:\n"
            "          service:\n"
            "            name: order-service\n"
            "            port:\n"
            "              number: 8080\n"
            "      - path: /users\n"
            "        pathType: Prefix\n"
            "        backend:\n"
            "          service:\n"
            "            name: user-service\n"
            "            port:\n"
            "              number: 8080"
        ),
        "exercise": "部署 Nginx Ingress Controller，创建 Ingress 将两个路径转发到两个 Service，用 curl 测试。",
        "takeaway": "Ingress是集群统一流量入口。"
    },
    {
        "day": 49,
        "title": "HTTPS上线",
        "phase": "成长阵痛",
        "story": (
            "张总说：'用户反馈浏览器显示不安全，赶紧上 HTTPS！'老王指点两种方式：手动创建 TLS Secret 或用 "
            "cert-manager 自动申请证书。小明选了 cert-manager——helm install 安装后创建 ClusterIssuer "
            "指向 Let's Encrypt，在 Ingress 加 annotation 和 tls 配置。几分钟后自动完成域名验证和证书申请。"
            "浏览器输入 https://api.yunqi.com，绿色小锁出现了。"
            "张总秒回：'专业！'老王说：'证书管理自动化是安全运维标配。'"
        ),
        "concept": "Ingress TLS 与 cert-manager",
        "detail": (
            "两种 HTTPS 方案：手动创建 TLS Secret 在 Ingress 引用；或用 cert-manager 自动管理。"
            "cert-manager 流程：创建 Issuer/ClusterIssuer 指定 CA，Ingress 标注 Issuer，"
            "自动完成证书申请、域名验证、Secret 创建，到期前 30 天自动续期。"
            "支持 Let's Encrypt 的 HTTP-01 和 DNS-01 验证方式。"
        ),
        "code": (
            "# 安装 cert-manager\n"
            "helm install cert-manager jetstack/cert-manager \\\n"
            "  --namespace cert-manager --create-namespace \\\n"
            "  --set installCRDs=true\n\n"
            "# ClusterIssuer\n"
            "apiVersion: cert-manager.io/v1\n"
            "kind: ClusterIssuer\n"
            "metadata:\n"
            "  name: letsencrypt-prod\n"
            "spec:\n"
            "  acme:\n"
            "    server: https://acme-v02.api.letsencrypt.org/directory\n"
            "    email: admin@yunqi.com\n"
            "    privateKeySecretRef:\n"
            "      name: letsencrypt-prod-key\n"
            "    solvers:\n"
            "    - http01:\n"
            "        ingress:\n"
            "          class: nginx\n"
            "---\n"
            "# Ingress TLS 配置\n"
            "apiVersion: networking.k8s.io/v1\n"
            "kind: Ingress\n"
            "metadata:\n"
            "  name: yunqi-ingress\n"
            "  annotations:\n"
            "    cert-manager.io/cluster-issuer: letsencrypt-prod\n"
            "spec:\n"
            "  ingressClassName: nginx\n"
            "  tls:\n"
            "  - hosts:\n"
            "    - api.yunqi.com\n"
            "    secretName: yunqi-tls-secret\n"
            "  rules:\n"
            "  - host: api.yunqi.com\n"
            "    http:\n"
            "      paths:\n"
            "      - path: /\n"
            "        pathType: Prefix\n"
            "        backend:\n"
            "          service:\n"
            "            name: order-service\n"
            "            port:\n"
            "              number: 8080"
        ),
        "exercise": "用 openssl 生成自签名证书创建 TLS Secret，配到 Ingress 的 tls 字段，用 curl -k 测试 HTTPS。",
        "takeaway": "cert-manager让证书自动续期。"
    },
    {
        "day": 50,
        "title": "半程总结",
        "phase": "成长阵痛",
        "story": (
            "第 50 天，小明感慨万千。两个月前对 K8S 一无所知，如今能独立管理生产集群、处理故障、规划弹性方案。"
            "团队分享会上他画了全景图：从 Pod 到 Deployment，到 Service 和 DNS，到配置管理，到资源管控，"
            "到五种工作负载，再到弹性伸缩和 Ingress。张总说：'提议小明做 K8S 技术负责人。'"
            "会后老王说：'前 50 天学怎么用，后 50 天学怎么用好——安全、可观测性、CI/CD 路还长。'"
        ),
        "concept": "前50天知识全景图",
        "detail": (
            "全景回顾——基础篇：Pod、Deployment、Service、Namespace、Label、ConfigMap、Secret、PV/PVC。"
            "生产篇：探针、requests/limits、QoS、ResourceQuota、LimitRange、StatefulSet、DaemonSet、Job、CronJob。"
            "成长篇：HPA/VPA 弹性伸缩、DNS、跨 NS 通信、Ingress、TLS。"
            "下阶段预告：RBAC、NetworkPolicy、Helm、CI/CD、可观测性。"
        ),
        "code": (
            "# 集群健康检查\n"
            "kubectl cluster-info\n"
            "kubectl get nodes\n"
            "kubectl get deployments,statefulsets,daemonsets -A\n"
            "kubectl get pods -A | grep -v Running\n"
            "kubectl top nodes && kubectl top pods -A --sort-by=cpu\n"
            "kubectl get svc,ingress -A\n"
            "kubectl get hpa,cronjobs -A\n"
            "kubectl get events -A --sort-by='.lastTimestamp' | tail -20"
        ),
        "exercise": "画一张你的 K8S 知识全景思维导图，标注每个知识点对应的场景和命令，查漏补缺。",
        "takeaway": "半程结束，从会用到用好开始。"
    },
]
