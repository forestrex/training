DAYS = [
    # ============================================================
    # Phase 5: 安全风暴 (Days 51-65)
    # ============================================================
    {
        "day": 51,
        "title": "安全事件",
        "phase": "安全风暴",
        "story": (
            "周一早晨，小明刚端起咖啡，监控大屏突然一片红。老王冲进办公室：'出事了！线上的数据处理 Pod 被入侵了，有人植入了挖矿程序。'\n\n"
            "小明大吃一惊：'怎么会？我们不是有防火墙吗？'\n\n"
            "老王调出配置：'你看，这个容器用 root 权限跑的，攻击者利用应用漏洞拿到了 shell，然后为所欲为。'\n\n"
            "张总紧急开会：'这次暴露了我们在 K8S 安全方面的短板。我已联系了一位安全工程师，下周入职。'\n\n"
            "小明看着入侵日志，第一次意识到——集群跑得稳还不够，跑得安全才是真本事。"
        ),
        "concept": "K8S 安全的重要性",
        "detail": (
            "Kubernetes 安全是多层次的话题。容器以 root 权限运行是最常见的隐患——攻击者突破应用层就拥有了容器内最高权限，"
            "可以安装工具、修改文件、甚至尝试逃逸到宿主机。K8S 安全遵循纵深防御原则，从镜像构建、运行时权限、网络隔离、密钥管理到准入控制，"
            "每一层都需要加固。CNCF 将云原生安全分为开发、分发、部署、运行时四个阶段，每个阶段都有对应的最佳实践。"
        ),
        "code": (
            "# 查看 Pod 以什么用户运行\n"
            "kubectl exec <pod-name> -- id\n"
            "# uid=0(root) gid=0(root) groups=0(root)  <-- 危险！\n\n"
            "# 查看 Pod 的 SecurityContext\n"
            "kubectl get pod <pod-name> -o jsonpath='{.spec.containers[0].securityContext}'"
        ),
        "exercise": "检查集群中有哪些 Pod 是以 root 用户运行的，列出它们的名称和命名空间。",
        "takeaway": "安全不是附加功能，是基础设施。"
    },
    {
        "day": 52,
        "title": "阿美来了",
        "phase": "安全风暴",
        "story": (
            "新同事阿美提前入职了。她扎着马尾，背着贴满安全会议贴纸的电脑包，第一天就直奔机房。\n\n"
            "'我是阿美，安全工程师。'她简单打了招呼就打开终端，'我得先搞清楚谁能访问这个集群。'\n\n"
            "阿美在白板上画了三个大框：'K8S 安全模型很清晰——第一步认证，确认你是谁；第二步鉴权，确认你能做什么；第三步准入控制，请求生效前再检查一次。'\n\n"
            "老王点头：'就像进公司大楼，先刷工牌，再看有没有权限进某个楼层，最后安检。'\n\n"
            "阿美笑了：'比喻不错。接下来几周我会逐层加固。'"
        ),
        "concept": "K8S 安全模型概览",
        "detail": (
            "API Server 处理每个请求时经过三道关卡：1）认证：确认身份，支持客户端证书、Bearer Token、OIDC 等。"
            "2）鉴权：确认是否有权执行操作，最常用 RBAC。3）准入控制：对象持久化到 etcd 前，由准入控制器做最后检查，可修改或拒绝请求。"
            "三步串行，任何一步失败请求都被拒绝。理解这个模型是做好 K8S 安全的前提。"
        ),
        "code": (
            "# 查看 API Server 启用的授权模式\n"
            "kubectl describe pod kube-apiserver-master -n kube-system | grep -- '--authorization-mode'\n"
            "# 通常输出: --authorization-mode=Node,RBAC\n\n"
            "# 查看启用的准入控制器\n"
            "kubectl describe pod kube-apiserver-master -n kube-system | grep -- '--enable-admission-plugins'"
        ),
        "exercise": "查看集群 API Server 配置，列出当前启用的授权模式和准入控制器。",
        "takeaway": "认证、鉴权、准入，三道关卡守集群。"
    },
    {
        "day": 53,
        "title": "认证机制",
        "phase": "安全风暴",
        "story": (
            "阿美开始审查的第一步。她问小明：'你的 Pod 访问 K8S API 时，身份是什么？'\n\n"
            "小明想了想：'应该是默认的？我没特别配置过。'\n\n"
            "阿美敲了一行命令，显示出 default ServiceAccount。'每个命名空间都有 default SA，没指定的 Pod 就用它。如果黑客控制了你的 Pod，就能用这个 Token 调用 API。'\n\n"
            "小明紧张了：'那怎么办？'\n\n"
            "'每个服务创建专属 ServiceAccount，精确控制权限。就像公司不该给每个人一张万能门禁卡。'阿美拿出 YAML，'来，我教你创建专属 SA。'"
        ),
        "concept": "ServiceAccount",
        "detail": (
            "ServiceAccount 是 Pod 在集群内的身份标识。每个命名空间自动创建 default SA，未指定时 Pod 默认使用它。"
            "Token 会自动挂载到 /var/run/secrets/kubernetes.io/serviceaccount/。最佳实践：为每个应用创建专属 SA；"
            "通过 automountServiceAccountToken: false 禁止不需要 API 访问的 Pod 挂载 Token；配合 RBAC 授予最小权限。"
        ),
        "code": (
            "# 创建专属 ServiceAccount\n"
            "apiVersion: v1\n"
            "kind: ServiceAccount\n"
            "metadata:\n"
            "  name: order-service-sa\n"
            "  namespace: production\n"
            "automountServiceAccountToken: false\n"
            "---\n"
            "# 在 Pod 中使用\n"
            "apiVersion: v1\n"
            "kind: Pod\n"
            "metadata:\n"
            "  name: order-service\n"
            "spec:\n"
            "  serviceAccountName: order-service-sa\n"
            "  containers:\n"
            "  - name: order\n"
            "    image: yunqi/order-service:v2"
        ),
        "exercise": "为你的一个服务创建专属 ServiceAccount，并配置 Pod 使用它，同时禁止自动挂载 Token。",
        "takeaway": "每个 Pod 都该有自己的身份证。"
    },
    {
        "day": 54,
        "title": "RBAC 入门",
        "phase": "安全风暴",
        "story": (
            "阿美扫描了所有 RoleBinding，结果让她倒吸一口凉气。\n\n"
            "'小明你看，有 5 个 SA 绑定了 cluster-admin！这些 Pod 可以对集群做任何事。'\n\n"
            "小明脸红了：'当时部署遇到权限报错，就直接给了 admin……'\n\n"
            "'这就像给每个员工配一把保险柜钥匙。'阿美摇头，'我们要用 RBAC 精确控制。Role 定义能操作哪些资源，RoleBinding 绑定给 SA。'\n\n"
            "她在白板上画了关系图：Role（权限）→ RoleBinding → ServiceAccount。\n\n"
            "'记住，核心原则是最小权限——只给必须的，多一点都不行。'"
        ),
        "concept": "Role 和 RoleBinding",
        "detail": (
            "RBAC 是 K8S 最常用的鉴权方式。Role 定义命名空间内的权限规则，包含 apiGroups、resources 和 verbs（如 get/list/create/delete）。"
            "RoleBinding 将 Role 绑定到用户、组或 ServiceAccount。两者都是命名空间级资源，只在所属命名空间生效。"
            "设计策略应遵循最小权限原则：先确定服务需要哪些资源和操作，然后只授予这些权限。"
        ),
        "code": (
            "# 定义 Role：只允许读取 Pod 和 Service\n"
            "apiVersion: rbac.authorization.k8s.io/v1\n"
            "kind: Role\n"
            "metadata:\n"
            "  name: pod-reader\n"
            "  namespace: production\n"
            "rules:\n"
            "- apiGroups: [\"\"]\n"
            "  resources: [\"pods\", \"services\"]\n"
            "  verbs: [\"get\", \"list\", \"watch\"]\n"
            "---\n"
            "# 将 Role 绑定给 ServiceAccount\n"
            "apiVersion: rbac.authorization.k8s.io/v1\n"
            "kind: RoleBinding\n"
            "metadata:\n"
            "  name: read-pods-binding\n"
            "  namespace: production\n"
            "subjects:\n"
            "- kind: ServiceAccount\n"
            "  name: order-service-sa\n"
            "  namespace: production\n"
            "roleRef:\n"
            "  kind: Role\n"
            "  name: pod-reader\n"
            "  apiGroup: rbac.authorization.k8s.io"
        ),
        "exercise": "创建一个 Role 只允许读取 ConfigMap 和 Secret，然后用 RoleBinding 绑定给对应的 ServiceAccount。",
        "takeaway": "权限不是越大越好，够用就行。"
    },
    {
        "day": 55,
        "title": "集群级权限",
        "phase": "安全风暴",
        "story": (
            "小明给每个服务配了 Role，但很快遇到问题。\n\n"
            "'阿美，监控组件要采集所有命名空间的指标，但 Role 只在一个命名空间生效，总不能每个都建一遍吧？'\n\n"
            "阿美点头：'K8S 有两级角色——命名空间级 Role 和集群级 ClusterRole。后者可以跨命名空间，也能管理 Node、PV 等集群资源。'\n\n"
            "'所以监控该用 ClusterRole？'\n\n"
            "'对，但要特别小心。'阿美严肃道，'ClusterRole 配 ClusterRoleBinding 是全局生效的，一旦 Token 泄露影响整个集群。'\n\n"
            "她补充：'有个技巧——ClusterRole 也能用普通 RoleBinding 绑定，只在那个命名空间生效。'"
        ),
        "concept": "ClusterRole 和 ClusterRoleBinding",
        "detail": (
            "ClusterRole 不受命名空间限制，可跨所有命名空间访问资源，也可管理集群级资源（Node、PV、Namespace）和非资源端点。"
            "ClusterRoleBinding 将 ClusterRole 在集群范围绑定。技巧：ClusterRole 可被命名空间级 RoleBinding 引用，实现权限复用。"
            "K8S 内置了 view、edit、admin 和 cluster-admin 等默认 ClusterRole。"
        ),
        "code": (
            "# ClusterRole：读取所有命名空间的 Pod\n"
            "apiVersion: rbac.authorization.k8s.io/v1\n"
            "kind: ClusterRole\n"
            "metadata:\n"
            "  name: pod-reader-global\n"
            "rules:\n"
            "- apiGroups: [\"\"]\n"
            "  resources: [\"pods\", \"pods/log\"]\n"
            "  verbs: [\"get\", \"list\", \"watch\"]\n"
            "---\n"
            "# ClusterRoleBinding：全局生效\n"
            "apiVersion: rbac.authorization.k8s.io/v1\n"
            "kind: ClusterRoleBinding\n"
            "metadata:\n"
            "  name: monitoring-pod-reader\n"
            "subjects:\n"
            "- kind: ServiceAccount\n"
            "  name: monitoring-sa\n"
            "  namespace: monitoring\n"
            "roleRef:\n"
            "  kind: ClusterRole\n"
            "  name: pod-reader-global\n"
            "  apiGroup: rbac.authorization.k8s.io"
        ),
        "exercise": "为日志收集组件创建 ClusterRole，允许读取所有命名空间的 Pod 和 Pod 日志，然后用 ClusterRoleBinding 绑定。",
        "takeaway": "集群角色威力大，授权要谨慎。"
    },
    {
        "day": 56,
        "title": "RBAC 实战",
        "phase": "安全风暴",
        "story": (
            "小明决定为订单服务重新设计 RBAC。他先列出所需权限：读取 ConfigMap、读 Secret 获取密码、监听 Pod 状态。\n\n"
            "阿美审查后指出：'你给了 Secret 的 create 权限，但订单服务只需要读已有的，不需要创建新的。'\n\n"
            "'这差别很重要吗？'\n\n"
            "'如果黑客拿到这个权限，能 create Secret 就能创建新 Secret 挂载到其他 Pod 做坏事。每个多余的权限都是攻击面。'\n\n"
            "小明仔细修改了 YAML，还用 kubectl auth can-i 逐一验证了权限。\n\n"
            "老王走过来看了看：'不错，这才是合格的 RBAC 配置。'"
        ),
        "concept": "最小权限原则",
        "detail": (
            "最小权限原则是安全的黄金法则：只授予完成任务所必须的最少权限。实战步骤：1）列出服务需要的所有资源和操作；"
            "2）编写 Role，精确指定 apiGroups、resources 和 verbs；3）用 resourceNames 限定到具体资源名称；"
            "4）用 kubectl auth can-i 验证权限；5）定期审计，检查是否有过度授权。"
        ),
        "code": (
            "# 订单服务最小权限 Role\n"
            "apiVersion: rbac.authorization.k8s.io/v1\n"
            "kind: Role\n"
            "metadata:\n"
            "  name: order-service-role\n"
            "  namespace: production\n"
            "rules:\n"
            "- apiGroups: [\"\"]\n"
            "  resources: [\"configmaps\"]\n"
            "  verbs: [\"get\", \"list\", \"watch\"]\n"
            "  resourceNames: [\"order-config\"]\n"
            "- apiGroups: [\"\"]\n"
            "  resources: [\"secrets\"]\n"
            "  verbs: [\"get\"]\n"
            "  resourceNames: [\"order-db-secret\"]\n"
            "---\n"
            "# 验证权限\n"
            "# kubectl auth can-i get secrets/order-db-secret \\\n"
            "#   --as=system:serviceaccount:production:order-service-sa -n production\n"
            "# yes\n"
            "# kubectl auth can-i create secrets \\\n"
            "#   --as=system:serviceaccount:production:order-service-sa -n production\n"
            "# no  <-- 符合预期"
        ),
        "exercise": "为你的服务编写最小权限 Role，使用 resourceNames 限定具体资源，然后用 can-i 验证。",
        "takeaway": "多一个权限就多一分风险。"
    },
    {
        "day": 57,
        "title": "禁止 root 运行",
        "phase": "安全风暴",
        "story": (
            "RBAC 搞定后，阿美转向运行时安全。\n\n"
            "'还记得 Day 51 那个被入侵的 Pod 吗？根因就是 root 运行。'阿美展示数据，'超过 70% 的容器安全事件与 root 有关。'\n\n"
            "小明查了自己的服务：'我的容器也是 root……Dockerfile 里没指定 USER。'\n\n"
            "'从今天起，所有容器必须非 root 运行。'阿美写下 SecurityContext，'加上 runAsNonRoot: true，K8S 启动时会检查——如果是 root 就直接失败。'\n\n"
            "小明加上配置后 Pod 果然起不来了。他修改 Dockerfile 加了 USER 指令，重建镜像后才正常。\n\n"
            "'非 root 容器被攻破后，黑客能做的事非常有限。'阿美总结。"
        ),
        "concept": "SecurityContext",
        "detail": (
            "SecurityContext 控制容器运行时安全，可设在 Pod 级或容器级。关键字段：runAsNonRoot: true 禁止 root 运行；"
            "runAsUser: 1000 指定运行 UID；allowPrivilegeEscalation: false 禁止提权；capabilities.drop: ALL 删除所有 Linux capabilities。"
            "配合 Dockerfile 中的 USER 指令确保镜像本身以非 root 构建。"
        ),
        "code": (
            "apiVersion: v1\n"
            "kind: Pod\n"
            "metadata:\n"
            "  name: order-service\n"
            "spec:\n"
            "  securityContext:\n"
            "    runAsNonRoot: true\n"
            "    runAsUser: 1000\n"
            "    runAsGroup: 1000\n"
            "    fsGroup: 1000\n"
            "  containers:\n"
            "  - name: order\n"
            "    image: yunqi/order-service:v3\n"
            "    securityContext:\n"
            "      allowPrivilegeEscalation: false\n"
            "      capabilities:\n"
            "        drop:\n"
            "        - ALL"
        ),
        "exercise": "修改 Deployment 要求非 root 运行，并确保 Dockerfile 中设置了 USER 指令。",
        "takeaway": "跑容器不用 root，安全第一步。"
    },
    {
        "day": 58,
        "title": "只读文件系统",
        "phase": "安全风暴",
        "story": (
            "阿美深挖 Day 51 入侵细节：'攻击者进入容器后，往 /tmp 写了挖矿脚本，然后 chmod +x 执行。'\n\n"
            "小明后背发凉：'如果文件系统只读，就写不进去了？'\n\n"
            "'没错！readOnlyRootFilesystem: true 让根文件系统只读，任何写入都报错。'\n\n"
            "'但我们的应用要写日志和临时文件到 /tmp……'\n\n"
            "'用 emptyDir 挂载到需要写的目录就行。这样只有你指定的目录可写，其他地方全只读。'阿美写下配置。\n\n"
            "部署后小明试了试 touch /test，果然报 Read-only file system。满意地点了点头。"
        ),
        "concept": "readOnlyRootFilesystem",
        "detail": (
            "readOnlyRootFilesystem 设为 true 后容器根文件系统变只读，攻击者无法写入恶意脚本或安装工具。"
            "应用需要写临时文件或日志时，用 emptyDir Volume 挂载可写目录。emptyDir 加 medium: Memory 可用内存存储。"
            "最佳实践：默认只读，按需挂载可写目录，可写目录设 sizeLimit 防磁盘被撑满。"
        ),
        "code": (
            "apiVersion: apps/v1\n"
            "kind: Deployment\n"
            "metadata:\n"
            "  name: order-service\n"
            "spec:\n"
            "  template:\n"
            "    spec:\n"
            "      containers:\n"
            "      - name: order\n"
            "        image: yunqi/order-service:v3\n"
            "        securityContext:\n"
            "          readOnlyRootFilesystem: true\n"
            "        volumeMounts:\n"
            "        - name: tmp\n"
            "          mountPath: /tmp\n"
            "        - name: logs\n"
            "          mountPath: /var/log/app\n"
            "      volumes:\n"
            "      - name: tmp\n"
            "        emptyDir:\n"
            "          sizeLimit: 100Mi\n"
            "      - name: logs\n"
            "        emptyDir:\n"
            "          sizeLimit: 500Mi"
        ),
        "exercise": "为容器启用 readOnlyRootFilesystem，用 emptyDir 挂载可写目录，验证只读目录中无法创建文件。",
        "takeaway": "文件系统只读，恶意代码无处落脚。"
    },
    {
        "day": 59,
        "title": "Pod 安全标准",
        "phase": "安全风暴",
        "story": (
            "逐个改 Pod 太慢，阿美决定从命名空间级别入手。\n\n"
            "'K8S 内置了 Pod Security Standards，三个级别：Privileged 不限制；Baseline 禁高危配置；Restricted 最严格。'\n\n"
            "小明问：'生产用 Restricted？'\n\n"
            "'对，但不能一步到位。先用 warn 模式——不合规的 Pod 还能跑但显示警告。大家都改好后再切 enforce 直接拒绝。'阿美解释。\n\n"
            "老王赞同：'渐进推进，不影响线上。'\n\n"
            "阿美给 production 打上标签。小明尝试部署 root 容器时弹出黄色警告。'改完所有服务后我就开 enforce。'"
        ),
        "concept": "Pod Security Standards",
        "detail": (
            "Pod Security Standards（PSS）是 K8S 内置安全框架，1.25 起稳定。通过给命名空间打标签启用，无需额外组件。"
            "三个级别：Privileged（无限制）、Baseline（禁高危配置）、Restricted（最严格，要求非 root 和 drop ALL）。"
            "三种模式：enforce（拒绝）、audit（记录日志）、warn（显示警告）。建议先 warn 再 enforce 平滑过渡。"
        ),
        "code": (
            "# 先用 warn 模式测试\n"
            "kubectl label namespace production \\\n"
            "  pod-security.kubernetes.io/warn=restricted \\\n"
            "  pod-security.kubernetes.io/warn-version=latest \\\n"
            "  pod-security.kubernetes.io/audit=restricted \\\n"
            "  pod-security.kubernetes.io/audit-version=latest\n\n"
            "# 确认标签\n"
            "kubectl get namespace production --show-labels\n\n"
            "# 改造完成后切到 enforce\n"
            "kubectl label namespace production \\\n"
            "  pod-security.kubernetes.io/enforce=restricted \\\n"
            "  pod-security.kubernetes.io/enforce-version=latest \\\n"
            "  --overwrite"
        ),
        "exercise": "为测试命名空间设置 Baseline 级别的 warn 模式，部署一个 hostNetwork Pod 观察警告。",
        "takeaway": "命名空间级安全策略，一劳永逸。"
    },
    {
        "day": 60,
        "title": "网络隔离",
        "phase": "安全风暴",
        "story": (
            "阿美做了一个实验——从前端 Pod 直接 curl 到了数据库 Pod。\n\n"
            "'前端能直接访问数据库？！'小明惊讶地站起来。\n\n"
            "'默认情况下集群内所有 Pod 网络完全互通。如果黑客拿下任何一个 Pod，就能横向移动到数据库。'阿美神情严肃。\n\n"
            "小明想起来：'难怪 Day 51 入侵影响那么大……'\n\n"
            "'我们需要 NetworkPolicy，它是集群内部的防火墙。我可以规定：数据库只接受后端流量，前端只接收 Ingress 流量。'\n\n"
            "配置生效后阿美再从前端 curl 数据库——超时了。'每个服务都有了自己的网络边界。'"
        ),
        "concept": "NetworkPolicy",
        "detail": (
            "NetworkPolicy 实现网络微隔离。默认集群内 Pod 可互通，NetworkPolicy 精确控制入站和出站流量。"
            "核心字段：podSelector 选目标 Pod；ingress 定义允许的入站来源；egress 定义允许的出站目标。"
            "需要 CNI 支持（如 Calico、Cilium）。一旦 Pod 被 NetworkPolicy 选中，未明确允许的流量都被拒绝。"
        ),
        "code": (
            "# 数据库只接受后端流量\n"
            "apiVersion: networking.k8s.io/v1\n"
            "kind: NetworkPolicy\n"
            "metadata:\n"
            "  name: db-allow-backend-only\n"
            "  namespace: production\n"
            "spec:\n"
            "  podSelector:\n"
            "    matchLabels:\n"
            "      app: postgres\n"
            "  policyTypes:\n"
            "  - Ingress\n"
            "  ingress:\n"
            "  - from:\n"
            "    - podSelector:\n"
            "        matchLabels:\n"
            "          role: backend\n"
            "    ports:\n"
            "    - protocol: TCP\n"
            "      port: 5432\n"
            "---\n"
            "# 默认拒绝所有入站\n"
            "apiVersion: networking.k8s.io/v1\n"
            "kind: NetworkPolicy\n"
            "metadata:\n"
            "  name: default-deny-ingress\n"
            "  namespace: production\n"
            "spec:\n"
            "  podSelector: {}\n"
            "  policyTypes:\n"
            "  - Ingress"
        ),
        "exercise": "创建 default-deny-ingress 策略，再为后端创建允许特定来源的策略，验证隔离效果。",
        "takeaway": "默认互通很危险，网络隔离堵横移。"
    },
    {
        "day": 61,
        "title": "Secret 安全",
        "phase": "安全风暴",
        "story": (
            "小明跑去问阿美：'K8S 的 Secret 不就是 base64 编码吗？这也叫安全？'\n\n"
            "阿美放下杯子：'你说对了，base64 不是加密，拿到 YAML 就能解码。Secret 只是比 ConfigMap 多了一层标记而已。'\n\n"
            "'那怎么才能真正保护 Secret？'\n\n"
            "阿美列了三条：'第一，开启 etcd 静态加密；第二，严格控制 RBAC，只有需要的 SA 才能读 Secret；第三，用外部密钥管理器，别在 YAML 里明文写。'\n\n"
            "小明查了集群：'etcd 加密开了吗？'\n\n"
            "'没有。'阿美叹气，'来，我们先配 etcd 加密。'"
        ),
        "concept": "Secret 安全实践",
        "detail": (
            "K8S Secret 默认 base64 存储在 etcd，不是加密。安全实践：1）启用 etcd 静态加密，配置 EncryptionConfiguration，支持 aescbc 等算法；"
            "2）严格 RBAC，限制 get/list Secret 权限；3）避免 Git 存明文 Secret，用 SealedSecrets 或外部管理器；"
            "4）开启审计日志记录 Secret 访问；5）使用短生命周期 Secret，定期轮转。"
        ),
        "code": (
            "# etcd 加密配置 /etc/kubernetes/encryption-config.yaml\n"
            "apiVersion: apiserver.config.k8s.io/v1\n"
            "kind: EncryptionConfiguration\n"
            "resources:\n"
            "- resources:\n"
            "  - secrets\n"
            "  providers:\n"
            "  - aescbc:\n"
            "      keys:\n"
            "      - name: key1\n"
            "        secret: <base64-encoded-32-byte-key>\n"
            "  - identity: {}  # 回退：不加密（读旧数据）\n\n"
            "# API Server 启动参数引用\n"
            "# --encryption-provider-config=/etc/kubernetes/encryption-config.yaml\n\n"
            "# 验证是否已加密\n"
            "# ETCDCTL_API=3 etcdctl get /registry/secrets/production/order-db-secret | hexdump -C"
        ),
        "exercise": "用 base64 解码集群中的一个 Secret，理解它不是加密。研究如何启用 etcd 静态加密。",
        "takeaway": "base64 不是加密，要额外保护。"
    },
    {
        "day": 62,
        "title": "外部密钥管理",
        "phase": "安全风暴",
        "story": (
            "etcd 加密搞定后，阿美提出更进一步：'etcd 加密解决了存储安全，但密钥还在集群里。最理想的是密钥根本不存在于集群中，需要时实时从外部获取。'\n\n"
            "'怎么做？'小明好奇。\n\n"
            "'External Secrets Operator。它从 Vault 等外部管理器拉取密钥，自动创建 K8S Secret。'\n\n"
            "老王兴奋了：'运维在 Vault 管密钥，开发声明需要哪个，各司其职！'\n\n"
            "'而且密钥轮转很方便，Vault 里更新了 Operator 自动同步。'阿美开始写 ExternalSecret 配置。\n\n"
            "小明看着密钥自动同步过来，感叹：'这才是企业级的密钥管理。'"
        ),
        "concept": "External Secrets Operator",
        "detail": (
            "ESO 是 K8S 控制器，连接外部密钥管理系统与 K8S Secret。核心资源：SecretStore 定义连接哪个后端及认证方式；"
            "ExternalSecret 声明需同步的密钥和目标 Secret 名称。支持 Vault、AWS SM、GCP SM、Azure KV 等。"
            "优势：密钥集中管理、自动轮转、审计追踪、开发与安全职责分离。"
        ),
        "code": (
            "# 定义连接 Vault 的 SecretStore\n"
            "apiVersion: external-secrets.io/v1beta1\n"
            "kind: SecretStore\n"
            "metadata:\n"
            "  name: vault-backend\n"
            "  namespace: production\n"
            "spec:\n"
            "  provider:\n"
            "    vault:\n"
            "      server: \"https://vault.yunqi.internal:8200\"\n"
            "      path: \"secret\"\n"
            "      auth:\n"
            "        kubernetes:\n"
            "          mountPath: \"kubernetes\"\n"
            "          role: \"order-service\"\n"
            "---\n"
            "# 声明需要同步的密钥\n"
            "apiVersion: external-secrets.io/v1beta1\n"
            "kind: ExternalSecret\n"
            "metadata:\n"
            "  name: order-db-credentials\n"
            "  namespace: production\n"
            "spec:\n"
            "  refreshInterval: 1h\n"
            "  secretStoreRef:\n"
            "    name: vault-backend\n"
            "    kind: SecretStore\n"
            "  target:\n"
            "    name: order-db-secret\n"
            "  data:\n"
            "  - secretKey: password\n"
            "    remoteRef:\n"
            "      key: production/order-service/db\n"
            "      property: password"
        ),
        "exercise": "安装 ESO，创建 SecretStore 连接到密钥管理系统（可用 Vault dev 模式测试）。",
        "takeaway": "密钥不落盘，安全更上一层楼。"
    },
    {
        "day": 63,
        "title": "镜像安全",
        "phase": "安全风暴",
        "story": (
            "阿美开了新战场——容器镜像。她用 Trivy 扫描了所有在用镜像，结果让大家沉默了。\n\n"
            "'这个基础镜像有 47 个已知漏洞，3 个严重级别。'阿美指着报告。\n\n"
            "小明有点慌：'这些镜像线上正跑着呢！'\n\n"
            "'别急，一步步来。'阿美列出计划，'第一，基础镜像换成 distroless 或 alpine；第二，CI/CD 集成 Trivy 扫描，严重漏洞阻止部署；第三，固定版本，永远别用 latest。'\n\n"
            "小明想起以前图方便一直用 :latest：'难怪每次部署结果不一样……'\n\n"
            "'latest 不仅不安全，还不可复现。用 SHA256 摘要引用最安全。'"
        ),
        "concept": "镜像扫描",
        "detail": (
            "镜像安全最佳实践：1）使用最小基础镜像（distroless、alpine），减少攻击面；"
            "2）Trivy 扫描漏洞，支持镜像、文件系统和 Git 仓库；3）固定版本或用 SHA256 摘要，避免 latest；"
            "4）多阶段构建，最终镜像不含编译工具；5）使用私有仓库并开启签名验证；6）CI 中集成扫描并设阈值。"
        ),
        "code": (
            "# Trivy 扫描镜像\n"
            "trivy image yunqi/order-service:v3\n\n"
            "# 只显示严重和高危漏洞\n"
            "trivy image --severity CRITICAL,HIGH yunqi/order-service:v3\n\n"
            "# CI 中使用：有严重漏洞就失败\n"
            "trivy image --exit-code 1 --severity CRITICAL yunqi/order-service:v3\n\n"
            "# 多阶段 Dockerfile 示例\n"
            "# FROM golang:1.21 AS builder\n"
            "# WORKDIR /app\n"
            "# COPY . .\n"
            "# RUN CGO_ENABLED=0 go build -o server .\n"
            "#\n"
            "# FROM gcr.io/distroless/static:nonroot\n"
            "# COPY --from=builder /app/server /server\n"
            "# USER nonroot:nonroot\n"
            "# ENTRYPOINT [\"/server\"]"
        ),
        "exercise": "用 Trivy 扫描你在用的镜像，把基础镜像换为 alpine 或 distroless 后再扫描对比差异。",
        "takeaway": "镜像有漏洞，扫描是底线。"
    },
    {
        "day": 64,
        "title": "准入控制",
        "phase": "安全风暴",
        "story": (
            "安全改造收尾，阿美提出一个问题：'我们设了很多规范，但如果有人忘了配或新同事不知道呢？'\n\n"
            "小明想了想：'靠 Code Review？'\n\n"
            "'人会犯错，机器不会。'阿美笑着说，'准入控制器就是集群的门卫，每个请求写入 etcd 前都要过它。不合规直接拒绝。'\n\n"
            "她介绍了两种：Validating 只验证不合规就拒；Mutating 还能修改请求。\n\n"
            "'比如我可以规定：所有镜像必须来自 harbor.yunqi.com，用了 Docker Hub 的直接打回。'\n\n"
            "老王拍手：'安全规范变成了强制执行的代码，而不是一纸文档。'"
        ),
        "concept": "Admission Controller",
        "detail": (
            "准入控制器在认证鉴权之后、写入 etcd 之前执行。两种类型：Mutating Webhook 可修改请求（如注入 sidecar），"
            "Validating Webhook 只做验证（如禁 latest）。先 Mutating 后 Validating。K8S 内置了 LimitRanger、ResourceQuota 等，"
            "也支持自定义 Webhook。常用策略引擎有 OPA/Gatekeeper 和 Kyverno，让安全规范变成可执行的代码。"
        ),
        "code": (
            "# Kyverno 策略：禁止使用 latest 标签\n"
            "apiVersion: kyverno.io/v1\n"
            "kind: ClusterPolicy\n"
            "metadata:\n"
            "  name: disallow-latest-tag\n"
            "spec:\n"
            "  validationFailureAction: Enforce\n"
            "  rules:\n"
            "  - name: require-image-tag\n"
            "    match:\n"
            "      any:\n"
            "      - resources:\n"
            "          kinds:\n"
            "          - Pod\n"
            "    validate:\n"
            "      message: \"镜像不能使用 latest 标签\"\n"
            "      pattern:\n"
            "        spec:\n"
            "          containers:\n"
            "          - image: \"!*:latest\""
        ),
        "exercise": "安装 Kyverno，创建策略禁止 latest 标签镜像，尝试部署 :latest 的 Pod 验证是否被拒绝。",
        "takeaway": "准入控制器把规范变成代码。"
    },
    {
        "day": 65,
        "title": "安全改造总结",
        "phase": "安全风暴",
        "story": (
            "两周安全改造完成了。阿美在全员会上做汇报，展示改造前后对比。\n\n"
            "'改造前：62% Pod 用 root，0 条 NetworkPolicy，Secret 明文存储，没有镜像扫描和准入控制。'她翻页，"
            "'改造后：100% 非 root，核心服务全有 NetworkPolicy，etcd 加密加 Vault 管密钥，CI 集成 Trivy，Kyverno 强制安全策略。'\n\n"
            "张总带头鼓掌：'安全不是一个人的事，感谢阿美带大家完成蜕变。'\n\n"
            "阿美微笑：'安全也不是一次性的。我整理了安全检查清单，每次上线前都要过一遍。'\n\n"
            "小明回想 Day 51，短短两周，他对安全的理解已从'能跑就行'变成了'安全是基础设施'。"
        ),
        "concept": "安全检查清单",
        "detail": (
            "上线前必查：认证授权——专属 SA、最小权限 RBAC、无多余 cluster-admin。"
            "容器安全——runAsNonRoot、readOnlyRootFilesystem、drop ALL、PSS 启用。"
            "网络安全——核心服务配 NetworkPolicy。密钥管理——etcd 加密、外部管理器。"
            "镜像安全——CI 集成 Trivy、禁 latest。准入控制——策略引擎强制执行。"
        ),
        "code": (
            "# 快速安全检查命令集\n\n"
            "# 1. 检查 cluster-admin 绑定\n"
            "kubectl get clusterrolebindings -o json | \\\n"
            "  jq '.items[] | select(.roleRef.name==\"cluster-admin\") | .metadata.name'\n\n"
            "# 2. 检查 NetworkPolicy 覆盖\n"
            "kubectl get networkpolicy -A\n\n"
            "# 3. 检查命名空间安全标签\n"
            "kubectl get namespaces -L pod-security.kubernetes.io/enforce\n\n"
            "# 4. 扫描运行中的镜像\n"
            "kubectl get pods -A -o jsonpath='{range .items[*]}{.spec.containers[*].image}{\"\\n\"}{end}' \\\n"
            "  | sort -u | xargs -I{} trivy image --severity CRITICAL {}"
        ),
        "exercise": "用上面的命令检查你的集群，对照安全清单记录未完成项，制定改进计划。",
        "takeaway": "安全是持续过程，不是一次性工程。"
    },
    # ============================================================
    # Phase 6: 团队扩展 (Days 66-75)
    # ============================================================
    {
        "day": 66,
        "title": "新人的抱怨",
        "phase": "团队扩展",
        "story": (
            "云起科技一口气招了五个新同事。小明负责带两个后端上手 K8S。\n\n"
            "第三天，新同事小赵崩溃地找到小明：'明哥，部署一个服务要写 Deployment、Service、ConfigMap、Ingress、HPA、SA、Role、RoleBinding——八个 YAML！根本记不住。'\n\n"
            "另一个新同事也附和：'每个环境配置还不一样，开发 1 副本生产 3 副本，得维护好几套……'\n\n"
            "小明去找老王：'王哥，新人被 YAML 淹没了，有没有更好的方式？'\n\n"
            "老王推推眼镜：'是时候引入包管理工具了。你用过 apt-get 或 npm 吧？K8S 也有类似的——明天我讲讲 Helm。'"
        ),
        "concept": "K8S 包管理需求",
        "detail": (
            "随着团队和应用增长，直接管理原始 YAML 会遇到效率问题：1）YAML 爆炸——一个应用需要 5-10 个文件；"
            "2）配置重复——多环境的 YAML 大部分相同；3）版本管理困难——更新回滚很麻烦；"
            "4）缺乏抽象——新人必须理解每种资源才能部署。包管理工具解决这些问题：打包成应用包，参数化配置，版本管理，一键部署。"
        ),
        "code": (
            "# 没有包管理时，部署一个服务需要：\n"
            "kubectl apply -f deployment.yaml\n"
            "kubectl apply -f service.yaml\n"
            "kubectl apply -f configmap.yaml\n"
            "kubectl apply -f ingress.yaml\n"
            "kubectl apply -f hpa.yaml\n"
            "kubectl apply -f serviceaccount.yaml\n"
            "kubectl apply -f role.yaml\n"
            "kubectl apply -f rolebinding.yaml\n\n"
            "# 多环境就要维护多套...\n"
            "# dev/deployment.yaml\n"
            "# staging/deployment.yaml\n"
            "# prod/deployment.yaml"
        ),
        "exercise": "统计你项目中有多少个 YAML 文件，思考哪些配置在不同环境间是重复的。",
        "takeaway": "YAML 多了不可怕，包管理来当家。"
    },
    {
        "day": 67,
        "title": "Helm 入门",
        "phase": "团队扩展",
        "story": (
            "老王在白板上画了一个舵轮图标。'Helm 是 K8S 的包管理器，就像 apt-get 之于 Ubuntu。'\n\n"
            "小赵眼睛亮了：'一条命令就能部署整套应用？'\n\n"
            "'没错。'老王写下三个概念：'Chart 是应用包，包含所有资源模板和默认配置；Release 是 Chart 的一次安装实例，同一 Chart 可装多次；Repository 是存放 Chart 的仓库。'\n\n"
            "小明举一反三：'就像 npm install express——express 是 Chart，装到项目里是 Release，npm registry 是 Repository？'\n\n"
            "'完全正确！'老王鼓掌，'而且 Helm 管理版本，安装升级回滚都是一条命令。'\n\n"
            "新同事们松了口气，终于有了摆脱 YAML 地狱的希望。"
        ),
        "concept": "Helm 三大概念",
        "detail": (
            "Helm 是 CNCF 毕业项目。三大核心：1）Chart——预定义的资源模板加默认配置，即应用蓝图；"
            "2）Release——Chart 的具体安装实例，有独立名字和版本历史；3）Repository——存放和分发 Chart 的地方。"
            "Helm 3 已移除服务端 Tiller，直接用 kubeconfig 交互，更安全。Artifact Hub 是官方 Chart 搜索引擎。"
        ),
        "code": (
            "# 安装 Helm\n"
            "curl https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-3 | bash\n"
            "helm version\n\n"
            "# 添加仓库\n"
            "helm repo add bitnami https://charts.bitnami.com/bitnami\n"
            "helm repo update\n\n"
            "# 搜索 Chart\n"
            "helm search repo nginx\n\n"
            "# 查看 Chart 信息\n"
            "helm show chart bitnami/nginx\n"
            "helm show values bitnami/nginx"
        ),
        "exercise": "安装 Helm，添加 bitnami 仓库，搜索一个 Chart 并用 helm show values 查看参数。",
        "takeaway": "Chart是包，Release是实例。"

    },
    {
        "day": 68,
        "title": "Helm 安装实操",
        "phase": "团队扩展",
        "story": (
            "老王带大家实操：'用 Helm 部署 Nginx Ingress，以前手动创建一堆资源，现在一条命令搞定。'\n\n"
            "小明输入 helm install，屏幕刷出 Release 名称、状态和部署说明。\n\n"
            "'太方便了！'小赵看着自动创建的 Deployment、Service、RBAC，'手动写起码半天。'\n\n"
            "老王继续：'helm list 看 Release，status 看详情，history 看版本历史。升级用 upgrade，出问题用 rollback。'\n\n"
            "小明故意升级到有问题的配置，然后 helm rollback，几秒一切恢复。\n\n"
            "'比 kubectl rollout undo 方便多了，'小明感叹，'Helm 管理的是整个应用所有资源。'"
        ),
        "concept": "Helm 生命周期管理",
        "detail": (
            "Helm 提供完整的应用生命周期管理：install 创建 Release；list 列出所有 Release；status 查看状态；history 查看版本历史；"
            "upgrade 更新配置或版本；rollback 回滚到指定版本；uninstall 删除所有资源。"
            "常用参数：--namespace、--create-namespace、--dry-run 模拟运行、--wait 等待就绪。"
        ),
        "code": (
            "# 安装 Nginx Ingress Controller\n"
            "helm repo add ingress-nginx https://kubernetes.github.io/ingress-nginx\n"
            "helm repo update\n"
            "helm install my-ingress ingress-nginx/ingress-nginx \\\n"
            "  --namespace ingress-nginx --create-namespace --wait\n\n"
            "# 查看\n"
            "helm list -A\n"
            "helm status my-ingress -n ingress-nginx\n"
            "helm history my-ingress -n ingress-nginx\n\n"
            "# 升级\n"
            "helm upgrade my-ingress ingress-nginx/ingress-nginx \\\n"
            "  -n ingress-nginx --set controller.replicaCount=3\n\n"
            "# 回滚\n"
            "helm rollback my-ingress 1 -n ingress-nginx"
        ),
        "exercise": "用 Helm 安装 Nginx Ingress，练习 upgrade、rollback 和 history 命令。",
        "takeaway": "一条命令装应用，升级回滚全搞定。"
    },
    {
        "day": 69,
        "title": "Values 定制",
        "phase": "团队扩展",
        "story": (
            "小明想定制 Helm 部署的配置。老王说：'Chart 的可配置参数都在 values.yaml 里，有三种方式覆盖默认值。'\n\n"
            "第一种，--set 命令行直接设置，适合改一两个值。第二种，写 values 文件用 -f 指定，适合大量定制。\n\n"
            "'如果 --set 和 -f 同时用呢？'小明问。\n\n"
            "'--set 优先级更高。'老王画了优先级链：'Chart 默认 values → -f 文件 → --set 参数。'\n\n"
            "小赵马上想到：'我可以写 prod-values.yaml 和 dev-values.yaml！'\n\n"
            "'聪明！'老王点头，'同一 Chart，不同配置，适应不同环境。'"
        ),
        "concept": "Helm Values 覆盖",
        "detail": (
            "Values 是 Helm 参数化的核心。覆盖方式：1）--set key=value 命令行直接设置，支持嵌套和列表；"
            "2）-f/--values 指定 YAML 文件，可多个（后覆盖前）；3）--set-string 强制字符串处理。"
            "优先级：Chart 默认值 → -f 文件 → --set。最佳实践：每个环境一个 values 文件，--set 只做临时覆盖。"
        ),
        "code": (
            "# 方式一：--set 命令行\n"
            "helm upgrade my-ingress ingress-nginx/ingress-nginx \\\n"
            "  --set controller.replicaCount=3\n\n"
            "# 方式二：自定义 values 文件\n"
            "# prod-values.yaml\n"
            "# controller:\n"
            "#   replicaCount: 3\n"
            "#   resources:\n"
            "#     requests:\n"
            "#       cpu: 500m\n"
            "#       memory: 512Mi\n"
            "#   autoscaling:\n"
            "#     enabled: true\n"
            "#     minReplicas: 3\n"
            "#     maxReplicas: 10\n\n"
            "helm upgrade my-ingress ingress-nginx/ingress-nginx -f prod-values.yaml\n\n"
            "# 方式三：组合（--set 优先级最高）\n"
            "helm upgrade my-ingress ingress-nginx/ingress-nginx \\\n"
            "  -f base-values.yaml -f prod-values.yaml --set controller.replicaCount=5"
        ),
        "exercise": "创建 dev-values.yaml 和 prod-values.yaml 分别设不同副本数和资源限制，体验一 Chart 多环境。",
        "takeaway": "一个Chart多套配置，适配所有环境。"
    },
    {
        "day": 70,
        "title": "Chart 结构",
        "phase": "团队扩展",
        "story": (
            "用别人的 Chart 已很熟练，小明想看看内部长什么样。\n\n"
            "'来解剖一下。'老王用 helm pull 下载了一个 Chart 并解压。\n\n"
            "'Chart.yaml 是元数据，values.yaml 是默认参数。templates/ 下是资源模板，用 {{ .Values.xxx }} 引用参数。'\n\n"
            "小明打开 deployment.yaml，看到 replicas 写的是 {{ .Values.replicaCount }}。'原来安装时 Helm 把值填进去。'\n\n"
            "'还有 _helpers.tpl 放公共函数，charts/ 放子 Chart 依赖。'老王补充。\n\n"
            "小明对照看了一会儿：'结构很清晰，我可以自己写一个了！'"
        ),
        "concept": "Chart 目录结构",
        "detail": (
            "标准 Chart 结构：Chart.yaml 元数据（名称、版本、描述）；values.yaml 默认参数；templates/ 资源模板文件；"
            "_helpers.tpl 公共辅助函数（以 _ 开头不被渲染）；NOTES.txt 安装后说明；charts/ 子 Chart 依赖；.helmignore 打包忽略。"
            "Chart.yaml 中 version 是 Chart 版本，appVersion 是应用版本。模板使用 Go template 语法。"
        ),
        "code": (
            "# 下载并解压 Chart\n"
            "helm pull bitnami/nginx --untar\n"
            "tree nginx/ -L 2\n\n"
            "# 目录结构：\n"
            "# nginx/\n"
            "# ├── Chart.yaml\n"
            "# ├── values.yaml\n"
            "# ├── templates/\n"
            "# │   ├── deployment.yaml\n"
            "# │   ├── service.yaml\n"
            "# │   ├── _helpers.tpl\n"
            "# │   └── NOTES.txt\n"
            "# ├── charts/\n"
            "# └── .helmignore\n\n"
            "# 预览渲染结果（不实际部署）\n"
            "helm template my-release bitnami/nginx -f my-values.yaml"
        ),
        "exercise": "用 helm pull --untar 下载 Chart，阅读 Chart.yaml 和 templates/ 中的模板文件。",
        "takeaway": "元数据加模板，Chart 结构很清晰。"
    },
    {
        "day": 71,
        "title": "自定义 Chart",
        "phase": "团队扩展",
        "story": (
            "老王布置任务：'把订单服务打包成 Helm Chart，新人一条命令就能部署。'\n\n"
            "小明用 helm create 生成脚手架，Helm 自动生成了 Deployment、Service 等模板。\n\n"
            "他把镜像地址改成 {{ .Values.image.repository }}:{{ .Values.image.tag }}，副本数也参数化。\n\n"
            "用 helm template 预览——跟手写的 YAML 一模一样。再用 helm lint 修复了几个小警告。\n\n"
            "最后 helm install 在测试环境部署成功。小赵围过来：'以后我部署就 helm install 一下？'\n\n"
            "'对，还能通过 values 定制所有参数。'小明颇有成就感。"
        ),
        "concept": "创建自定义 Chart",
        "detail": (
            "创建步骤：1）helm create 生成脚手架；2）修改 Chart.yaml 填元数据；3）编辑 values.yaml 定义可配参数和默认值；"
            "4）修改 templates/ 将硬编码值替换为 {{ .Values.xxx }}；5）helm lint 检查语法，helm template 预览渲染。"
            "常用模板变量：{{ .Values.xxx }}、{{ .Release.Name }}、{{ .Chart.Name }}、{{ include \"helper\" . }}。"
        ),
        "code": (
            "# 创建脚手架\n"
            "helm create order-service\n\n"
            "# values.yaml 示例\n"
            "# replicaCount: 2\n"
            "# image:\n"
            "#   repository: harbor.yunqi.com/backend/order-service\n"
            "#   tag: \"v3.1\"\n"
            "# service:\n"
            "#   type: ClusterIP\n"
            "#   port: 8080\n"
            "# resources:\n"
            "#   requests:\n"
            "#     cpu: 200m\n"
            "#     memory: 256Mi\n\n"
            "# templates/deployment.yaml 模板语法\n"
            "# spec:\n"
            "#   replicas: {{ .Values.replicaCount }}\n"
            "#   containers:\n"
            "#   - name: {{ .Chart.Name }}\n"
            "#     image: \"{{ .Values.image.repository }}:{{ .Values.image.tag }}\"\n"
            "#     resources:\n"
            "#       {{- toYaml .Values.resources | nindent 12 }}\n\n"
            "# 验证\n"
            "helm lint order-service/\n"
            "helm template my-order order-service/\n"
            "helm install my-order order-service/ --dry-run"
        ),
        "exercise": "用 helm create 为你的应用创建 Chart，修改 values 和 templates，用 lint 和 template 验证。",
        "takeaway": "创建脚手架，模板化是核心。"
    },
    {
        "day": 72,
        "title": "模板高级技巧",
        "phase": "团队扩展",
        "story": (
            "基本功能实现后，老王提出更高要求：'如果用户不想开 Ingress 呢？要挂载多个环境变量呢？模板得更灵活。'\n\n"
            "小明开始学高级语法。先用 if/else 让 Ingress 成为可选，values 中 enabled 为 true 时才渲染。\n\n"
            "然后用 range 遍历环境变量列表：'用户在 values 加一行，模板自动生成配置。'\n\n"
            "最有用的是 _helpers.tpl——好几个模板都在拼标签，小明把公共逻辑提取成 helper 函数。\n\n"
            "老王审查后满意：'还有技巧——default 函数设默认值，required 强制必填。'\n\n"
            "改好后 Chart 灵活性大增，新同事试用纷纷表示：'改改 values 就能部署！'"
        ),
        "concept": "Helm 模板进阶",
        "detail": (
            "高级技巧：1）if/else 条件渲染，根据参数决定是否输出某段 YAML；2）range 循环遍历列表；"
            "3）_helpers.tpl 定义公共模板，用 include 调用；4）内置函数：default、required、toYaml、nindent、quote；"
            "5）管道操作 {{ .Values.name | upper | quote }}；6）with 块简化嵌套引用。"
        ),
        "code": (
            "# 条件渲染 Ingress\n"
            "{{- if .Values.ingress.enabled -}}\n"
            "apiVersion: networking.k8s.io/v1\n"
            "kind: Ingress\n"
            "metadata:\n"
            "  name: {{ include \"order-service.fullname\" . }}\n"
            "spec:\n"
            "  rules:\n"
            "  {{- range .Values.ingress.hosts }}\n"
            "  - host: {{ .host | quote }}\n"
            "    http:\n"
            "      paths:\n"
            "      {{- range .paths }}\n"
            "      - path: {{ .path }}\n"
            "        pathType: {{ .pathType }}\n"
            "      {{- end }}\n"
            "  {{- end }}\n"
            "{{- end }}\n\n"
            "# _helpers.tpl 公共标签\n"
            "{{- define \"order-service.labels\" -}}\n"
            "app.kubernetes.io/name: {{ include \"order-service.name\" . }}\n"
            "app.kubernetes.io/instance: {{ .Release.Name }}\n"
            "{{- end }}"
        ),
        "exercise": "在 Chart 中实现 Ingress 条件渲染、range 遍历环境变量、_helpers.tpl 公共标签。",
        "takeaway": "条件、循环、复用三板斧。"
    },
    {
        "day": 73,
        "title": "Kustomize",
        "phase": "团队扩展",
        "story": (
            "小李找到小明：'你们后端用 Helm 爽了，但我们前端觉得太重——只想在不同环境改几个参数，我们用 Kustomize。'\n\n"
            "小李展示目录：'base/ 放通用 YAML，overlays/ 放每个环境的差异。Kustomize 不用模板语法，通过补丁方式修改。'\n\n"
            "他演示：base 里 replicas: 1，prod overlay 只写一个 patch 改成 3。\n\n"
            "'最大优点是 base 里就是标准 K8S YAML，不用学模板语法。kubectl 原生支持，不装额外工具。'\n\n"
            "小明点头：'确实轻量。但管理复杂依赖和版本发布呢？'\n\n"
            "'那还是 Helm 合适。'小李笑了，'各有各的场景。'"
        ),
        "concept": "Kustomize 基础",
        "detail": (
            "Kustomize 是 K8S 原生配置管理工具，已内置在 kubectl 中。核心思路：保持原始 YAML 不变，通过叠加产生不同环境配置。"
            "Base 存通用资源和 kustomization.yaml；Overlay 基于 Base 修改。"
            "支持 patches、namePrefix、labels、images 等操作。优势：无模板语法，kubectl 原生支持，diff 友好。"
        ),
        "code": (
            "# 目录结构\n"
            "# app/\n"
            "# ├── base/\n"
            "# │   ├── kustomization.yaml\n"
            "# │   ├── deployment.yaml\n"
            "# │   └── service.yaml\n"
            "# └── overlays/\n"
            "#     ├── dev/\n"
            "#     │   └── kustomization.yaml\n"
            "#     └── prod/\n"
            "#         ├── kustomization.yaml\n"
            "#         └── increase-replicas.yaml\n\n"
            "# base/kustomization.yaml\n"
            "# apiVersion: kustomize.config.k8s.io/v1beta1\n"
            "# kind: Kustomization\n"
            "# resources:\n"
            "# - deployment.yaml\n"
            "# - service.yaml\n\n"
            "# overlays/prod/kustomization.yaml\n"
            "# apiVersion: kustomize.config.k8s.io/v1beta1\n"
            "# kind: Kustomization\n"
            "# resources:\n"
            "# - ../../base\n"
            "# patches:\n"
            "# - path: increase-replicas.yaml\n\n"
            "# 部署\n"
            "kubectl apply -k overlays/prod/"
        ),
        "exercise": "创建 Kustomize 目录结构，base 放 Deployment 和 Service，overlays 创建 dev 和 prod 两个环境。",
        "takeaway": "不用模板语法，直接打补丁。"
    },
    {
        "day": 74,
        "title": "工具选型对比",
        "phase": "团队扩展",
        "story": (
            "周会上团队辩论：统一用 Helm 还是 Kustomize？\n\n"
            "小明：'Helm 能打包分发，helm install 就能用，版本管理完善。'\n\n"
            "小李：'但模板语法学习成本高。Kustomize 是原生 YAML，新人上手快。'\n\n"
            "阿美：'Helm Chart 从不可信仓库安装有风险。Kustomize 纯 YAML 补丁透明度更高。'\n\n"
            "老王总结：'不必非此即彼。对外分发的公共组件用 Helm，公司内部应用用 Kustomize 管多环境。两者可以组合——先 Helm 渲染，再 Kustomize 叠加环境差异。'\n\n"
            "张总拍板：'就按老王说的，定下规范写进团队文档。'"
        ),
        "concept": "工具对比与选型",
        "detail": (
            "Helm 优势：打包分发、版本管理、丰富的社区生态、Release 生命周期。劣势：模板语法复杂、调试不直观。"
            "Kustomize 优势：原生 YAML、kubectl 内置、diff 友好、学习曲线平。劣势：无打包分发、复杂逻辑有限。"
            "组合使用：helm template 渲染作为 Kustomize base，overlay 叠加环境差异。公共组件用 Helm，内部应用用 Kustomize。"
        ),
        "code": (
            "# 组合使用的目录结构\n"
            "# infra/\n"
            "# ├── helm-charts/       # 外部组件用 Helm\n"
            "# │   ├── nginx-ingress/\n"
            "# │   │   └── values-prod.yaml\n"
            "# │   └── prometheus/\n"
            "# │       └── values-prod.yaml\n"
            "# └── apps/             # 内部应用用 Kustomize\n"
            "#     └── order-service/\n"
            "#         ├── base/\n"
            "#         └── overlays/\n\n"
            "# Helm 渲染后给 Kustomize\n"
            "helm template my-app ./chart > base/all-in-one.yaml\n\n"
            "# kustomization.yaml 引用\n"
            "# resources:\n"
            "# - all-in-one.yaml\n"
            "# patches:\n"
            "# - target:\n"
            "#     kind: Deployment\n"
            "#     name: my-app\n"
            "#   patch: |-\n"
            "#     - op: replace\n"
            "#       path: /spec/replicas\n"
            "#       value: 5"
        ),
        "exercise": "分别用 Helm 和 Kustomize 部署同一应用，对比体验。尝试 helm template + Kustomize 组合。",
        "takeaway": "各有所长，也可以组合使用。"
    },
    {
        "day": 75,
        "title": "工具链总结",
        "phase": "团队扩展",
        "story": (
            "经过两周摸索，云起科技的 K8S 工具链定型了。老王发布了《部署规范 v1.0》。\n\n"
            "小明在分享会上总结：'标准流程——开发推代码到 Git；CI 构建镜像并用 Trivy 扫描；CD 阶段公共组件用 Helm，业务应用用 Kustomize 管多环境；安全策略由 Kyverno 强制执行。'\n\n"
            "小赵感慨：'两周前还在抱怨 YAML 太多，现在 helm install 一条命令搞定。'\n\n"
            "张总满意：'从 Day 51 安全事件到今天，我们不仅补了漏洞，还建立了标准工具链。这才是成熟团队该有的样子。'\n\n"
            "小明回顾这 25 天——安全风暴中成长，工具选型中沉淀。K8S 之路还远没有结束。"
        ),
        "concept": "标准化部署流程",
        "detail": (
            "成熟团队的 K8S 工具链：代码管理用 Git；CI 自动构建镜像推到私有仓库；Trivy 扫描漏洞；"
            "Helm 管公共组件，Kustomize 管业务应用；ESO + Vault 管密钥；Kyverno 强制安全策略；GitOps（ArgoCD/Flux）自动同步。"
            "工具链不是越复杂越好，要适合团队规模和业务需求，从简单开始按需引入。"
        ),
        "code": (
            "# 云起科技标准部署流程\n\n"
            "# 1. 开发推送代码\n"
            "git push origin feature/new-order-api\n\n"
            "# 2. CI 流水线（自动触发）\n"
            "#    - 运行单元测试\n"
            "#    - 构建 Docker 镜像 + Trivy 扫描\n"
            "#    - 推送到 Harbor\n\n"
            "# 3. CD 部署\n"
            "# 公共组件\n"
            "helm upgrade --install nginx-ingress ingress-nginx/ingress-nginx \\\n"
            "  -f values-prod.yaml -n ingress-nginx\n"
            "# 业务应用\n"
            "kubectl apply -k overlays/prod/\n\n"
            "# 4. 验证\n"
            "kubectl get pods -n production\n"
            "helm list -A"
        ),
        "exercise": "为你的团队制定一份 K8S 部署规范，包含镜像构建、安全扫描、配置管理和部署方式。",
        "takeaway": "好的工具链让团队事半功倍。"
    },
]
