# -*- coding: utf-8 -*-
"""
K8S 100天故事教程 — Day 1 至 Day 25
=====================================
Phase 1: 初入职场 (Days 1-15)
Phase 2: 首次部署 (Days 16-25, 本文件截至 Day 25)

角色：小明（后端新人）、老王（SRE 导师）、小李（前端同事）、张总（CTO）
公司：云起科技
"""

DAYS = [
    # ==================== Phase 1: 初入职场 (Days 1-15) ====================
    {
        "day": 1,
        "title": "入职第一天",
        "phase": "初入职场",
        "story": (
            "九月的第一个周一，小明拎着新电脑包走进云起科技的大门。前台小姐姐把他领到"
            "三楼研发部，工位上已经摆好了一台 MacBook Pro 和一张写着 Wi-Fi 密码的便签。"
            "他刚坐下，就注意到旁边工位的大屏幕上挂着一个 Grafana 仪表盘，上面红红绿绿"
            "的指标不断跳动。\n\n"
            "隔壁的老王端着保温杯走过来：「新同学？我是老王，SRE 团队的。」\n"
            "小明赶紧站起来：「老王好！我是小明，今天第一天报到。」\n"
            "老王指了指屏幕：「看到这个告警频道没？昨晚凌晨三点，我们的订单服务挂了，"
            "值班同学花了四十分钟才手动恢复。」\n"
            "小明凑过去看了看运维群的聊天记录——凌晨 3:07 的告警、3:12 的电话、3:48 的"
            "恢复确认……\n"
            "老王笑了笑：「所以啊，我们需要让机器自己照顾自己。这就是你来了之后要学的"
            "第一件事——自动化运维。」"
        ),
        "concept": "为什么需要自动化运维",
        "detail": (
            "传统运维就像一个 24 小时值班的保安——服务挂了靠人发现、靠人重启、靠人扩容。"
            "问题是人会累、会慢、会犯错。\n\n"
            "自动化运维的目标是把这些重复劳动交给程序：\n"
            "  - 自动监控：服务异常时秒级发现\n"
            "  - 自动恢复：进程挂了自动拉起\n"
            "  - 自动扩缩容：流量高峰时自动加机器\n"
            "  - 自动发布：代码合并后自动部署上线\n\n"
            "这就像从「人工保安」升级为「智能安防系统」——不知疲倦，响应更快。"
        ),
        "code": "",
        "exercise": "想一想：你以前手动部署一个应用需要几步？哪些步骤是重复的、可以自动化的？",
        "takeaway": "让机器照顾机器，人去做更有创造力的事。",
    },
    {
        "day": 2,
        "title": "凌晨的电话",
        "phase": "初入职场",
        "story": (
            "上午十点，小明正在配置开发环境，老王拿着保温杯又晃了过来。\n"
            "「昨天那个凌晨三点的故事，我跟你细说说。」老王拉了把椅子坐下，"
            "「上周四凌晨，值班电话响了。线上的商品服务跑在一台 CentOS 虚拟机上，"
            "那台机器的磁盘写满了，服务直接挂掉。」\n"
            "小明问：「重启服务不就好了吗？」\n"
            "老王叹了口气：「没那么简单。那台机器上跑了三个 Java 服务，共用一个 JDK，"
            "其中一个服务锁定了 JDK 8，另一个要 JDK 11，环境装得乱七八糟。重启一个，"
            "另一个就可能起不来。」\n"
            "小明脱口而出：「这不就是应该用 Docker 的场景吗？每个服务一个容器，互不干扰。」\n"
            "老王竖起大拇指：「没错！容器的核心价值就是环境隔离和一致性——打包一次，"
            "到处运行。这是我们后面学 Kubernetes 的基础。」"
        ),
        "concept": "容器 vs 传统部署",
        "detail": (
            "想象搬家：传统部署就像把所有家具堆在一辆大卡车里，东西互相挤压，搬到新家"
            "还得重新摆放；容器部署就像用标准集装箱，每个房间的东西各装一箱，搬到哪里"
            "打开就能用。\n\n"
            "  传统部署          容器部署\n"
            "  ┌──────────┐    ┌───┐ ┌───┐ ┌───┐\n"
            "  │ App A+B+C│    │ A │ │ B │ │ C │\n"
            "  │ 共享依赖  │    │自带│ │自带│ │自带│\n"
            "  ├──────────┤    ├───┤ ├───┤ ├───┤\n"
            "  │ 宿主机 OS │    │  容器引擎(Docker)  │\n"
            "  └──────────┘    │     宿主机 OS      │\n"
            "                  └───────────────────┘\n\n"
            "容器隔离了文件系统、网络和进程，让每个应用拥有独立的运行环境。"
        ),
        "code": (
            "# 传统部署：手动安装依赖，容易冲突\n"
            "ssh prod-server\n"
            "sudo yum install java-1.8.0-openjdk\n"
            "java -jar app.jar &\n\n"
            "# 容器部署：一条命令启动，环境内置\n"
            "docker run -d --name user-service \\\n"
            "  -p 8080:8080 \\\n"
            "  mycompany/user-service:1.0"
        ),
        "exercise": "列举三个你在传统部署中遇到过的「环境不一致」问题，想想容器如何解决它们。",
        "takeaway": "容器 = 标准集装箱，环境隔离，一致交付。",
    },
    {
        "day": 3,
        "title": "Docker 的旧回忆",
        "phase": "初入职场",
        "story": (
            "午饭时间，小明和老王端着餐盘坐在食堂靠窗的位置。\n"
            "小明聊起了上一家公司的经历：「我之前用 Docker 还挺多的，写 Dockerfile、"
            "构建镜像、docker-compose 编排个三五个容器，都没问题。」\n"
            "老王夹了口菜，慢悠悠地问：「那如果有 100 个容器呢？分布在 20 台机器上，"
            "其中 3 个容器挂了，2 台机器磁盘满了，还有一个服务需要从 3 个副本扩到 10 个"
            "——你手动管？」\n"
            "小明愣住了。\n"
            "老王继续说：「docker-compose 适合单机上编排几个容器。但到了生产环境，"
            "你面对的是跨机器的调度、自动恢复、滚动升级、负载均衡……这些事一个人根本"
            "管不过来。」\n"
            "小明放下筷子：「所以需要一个自动化的管理系统来统一调度这些容器？」\n"
            "老王笑了：「没错，这就是容器编排。今天记住这个词就够了。」"
        ),
        "concept": "容器编排的需求",
        "detail": (
            "把容器比作货轮上的集装箱——Docker 负责「装箱」，而容器编排负责「调度货轮」：\n\n"
            "  - 调度：哪个容器放到哪台机器上？\n"
            "  - 扩缩容：流量增大时自动多开几个容器\n"
            "  - 自愈：容器挂了自动重启或迁移\n"
            "  - 发现与负载均衡：让请求均匀分配到各个容器\n"
            "  - 滚动升级：逐步更新版本，不中断服务\n\n"
            "主流的编排工具有 Docker Swarm、Apache Mesos、Kubernetes。"
            "其中 Kubernetes（简称 K8S）已经成为事实上的行业标准。"
        ),
        "code": (
            "# docker-compose 适合开发环境 / 单机\n"
            "# docker-compose.yml\n"
            "version: '3'\n"
            "services:\n"
            "  web:\n"
            "    image: nginx\n"
            "    ports:\n"
            "      - '80:80'\n"
            "  api:\n"
            "    image: mycompany/api:1.0\n"
            "    ports:\n"
            "      - '8080:8080'\n\n"
            "# 但在生产环境，你需要的是 Kubernetes！"
        ),
        "exercise": "列出三个 docker-compose 无法解决、但生产环境必须面对的问题。",
        "takeaway": "Docker 管单个箱子，K8S 管整个码头。",
    },
    {
        "day": 4,
        "title": "认识 Kubernetes",
        "phase": "初入职场",
        "story": (
            "下午两点，老王把小明叫到了会议室的白板前。\n"
            "「今天正式介绍一下 Kubernetes。」老王拿起马克笔，在白板正中间写了一个大大"
            "的「K8S」。\n"
            "小明好奇地问：「K8S 这名字怎么来的？」\n"
            "老王笑着说：「Kubernetes 这个词来自希腊语，意思是舵手。K 和 S 之间有 8 个"
            "字母，所以简写 K8S。它最初是 Google 内部的 Borg 系统演化而来，2014 年"
            "开源的。」\n"
            "他在白板上画了一张全景图：最上面是用户请求，经过负载均衡进入集群；集群里有"
            "一个 Master 节点负责指挥，多个 Worker 节点负责干活；每个 Worker 上跑着"
            "一个个 Pod（容器组）。\n"
            "「你可以把 K8S 想象成一个超级管家。你只要告诉它『我要 3 个用户服务实例』，"
            "它就会自动帮你找合适的机器、启动容器、监控健康、故障自愈。」\n"
            "小明盯着白板：「所以我不用关心容器跑在哪台机器上？」\n"
            "「对！这就叫声明式管理——你描述目标状态，K8S 负责实现。」"
        ),
        "concept": "Kubernetes 的定义和核心能力",
        "detail": (
            "Kubernetes 是一个开源的容器编排平台，核心能力包括：\n\n"
            "  1. 自动调度 — 智能选择节点部署容器\n"
            "  2. 自愈能力 — 容器崩溃自动重启\n"
            "  3. 水平扩缩容 — 根据负载自动增减副本\n"
            "  4. 服务发现与负载均衡 — 自动分发流量\n"
            "  5. 滚动更新与回滚 — 零停机部署\n"
            "  6. 配置与密钥管理 — 安全管理敏感信息\n\n"
            "核心理念是「声明式」：你写一份 YAML 描述期望状态，K8S 的控制循环会持续"
            "将实际状态调整为期望状态，就像恒温空调一样——你设 26 度，它自动调节。"
        ),
        "code": "",
        "exercise": "用自己的话解释「声明式」和「命令式」的区别，并各举一个生活中的例子。",
        "takeaway": "K8S = 容器的超级管家，声明目标即可。",
    },
    {
        "day": 5,
        "title": "集群的地图",
        "phase": "初入职场",
        "story": (
            "第二天一早，老王带小明走进运维中心，一排机架上密密麻麻亮着指示灯。\n"
            "「这些就是我们 K8S 集群的物理节点。」老王指着其中两排，「左边三台是 "
            "Master 节点，右边十二台是 Worker 节点。」\n"
            "小明问：「Cluster 到底是什么意思？」\n"
            "老王想了想，说：「你把 Cluster 想象成一个工厂。工厂有管理办公室（Master）"
            "和车间（Worker）。管理办公室负责接收订单、制定生产计划、监控进度；车间"
            "负责实际生产。不管有多少台机器，从外面看就是一个整体——一个 Cluster。」\n"
            "他打开终端，敲了一行命令，屏幕上列出了所有节点的状态。\n"
            "「看，15 个节点全部 Ready。这就是我们的集群地图。」\n"
            "小明看着列表，注意到有些节点标着 master，有些标着 worker，还有各种标签。\n"
            "「每个节点上都能跑应用吗？」\n"
            "「Worker 节点可以，Master 默认不跑业务负载——老板要专心管理嘛。」"
        ),
        "concept": "Cluster（集群）的组成",
        "detail": (
            "K8S Cluster = Master Node(s) + Worker Node(s)\n\n"
            "  ┌─────────── Cluster ───────────┐\n"
            "  │  ┌────────┐    ┌────────────┐ │\n"
            "  │  │ Master │    │  Worker x N │ │\n"
            "  │  │ (指挥) │───>│  (干活)     │ │\n"
            "  │  └────────┘    └────────────┘ │\n"
            "  └───────────────────────────────┘\n\n"
            "  - Master Node：集群的大脑，负责调度和管理\n"
            "  - Worker Node：集群的双手，运行实际的容器\n"
            "  - 节点（Node）：集群中的一台机器（物理机或虚拟机）\n\n"
            "生产环境通常 3 个 Master（高可用）+ N 个 Worker。"
            "所有节点通过网络互联，共同组成一个逻辑整体。"
        ),
        "code": (
            "# 查看集群中所有节点\n"
            "kubectl get nodes\n\n"
            "# 输出示例：\n"
            "# NAME           STATUS   ROLES           AGE   VERSION\n"
            "# master-01      Ready    control-plane   90d   v1.28.2\n"
            "# master-02      Ready    control-plane   90d   v1.28.2\n"
            "# master-03      Ready    control-plane   90d   v1.28.2\n"
            "# worker-01      Ready    <none>          90d   v1.28.2\n"
            "# worker-02      Ready    <none>          90d   v1.28.2\n\n"
            "# 查看某个节点的详细信息\n"
            "kubectl describe node worker-01"
        ),
        "exercise": "运行 kubectl get nodes，看看你的集群有多少个节点，分别是什么角色。",
        "takeaway": "Cluster = Master(指挥) + Worker(干活)。",
    },
    {
        "day": 6,
        "title": "Master 的大脑",
        "phase": "初入职场",
        "story": (
            "午后的会议室里，老王在白板上画了一个大方框，标注「Master Node」。\n"
            "「今天我们来解剖 Master 的大脑。」老王在方框里画了四个小方块，"
            "「Master 里有四大核心组件。」\n"
            "他边画边说：「第一个是 API Server，相当于前台接待——所有请求都要经过它。"
            "第二个是 etcd，相当于档案室——存储集群所有数据。第三个是 Scheduler，"
            "相当于人力资源部——决定新来的容器放到哪台 Worker 上。第四个是 Controller "
            "Manager，相当于巡检员——不断检查实际状态和期望状态是否一致。」\n"
            "小明边听边记笔记：「所以一个请求进来，先过 API Server，Scheduler 决定放"
            "哪儿，Controller 保证数量对，所有信息存在 etcd？」\n"
            "老王点头：「总结得不错。记住一句话——etcd 是唯一的数据源，API Server 是"
            "唯一的入口。其他组件都通过 API Server 通信，不会直接访问 etcd。」\n"
            "小明在笔记本上画了一个箭头图，把四个组件的关系标了出来。"
        ),
        "concept": "Master Node 的四大组件",
        "detail": (
            "Master Node（控制平面）由四个组件构成：\n\n"
            "  ┌────────── Master Node ──────────┐\n"
            "  │  ┌────────────────────────────┐  │\n"
            "  │  │       API Server            │  │\n"
            "  │  │   (前台接待 / 唯一入口)     │  │\n"
            "  │  └──┬──────┬──────────┬───────┘  │\n"
            "  │     │      │          │           │\n"
            "  │  ┌──▼──┐┌──▼───┐ ┌───▼────────┐  │\n"
            "  │  │etcd ││Sched.│ │ Controller  │  │\n"
            "  │  │档案室││HR部  │ │  巡检员     │  │\n"
            "  │  └─────┘└──────┘ └────────────┘  │\n"
            "  └──────────────────────────────────┘\n\n"
            "  - API Server：RESTful 接口，所有组件的通信枢纽\n"
            "  - etcd：分布式 KV 存储，集群的唯一数据源\n"
            "  - Scheduler：根据资源和策略选择最优节点\n"
            "  - Controller Manager：运行各种控制器，确保实际=期望"
        ),
        "code": (
            "# 查看控制平面组件的运行状态\n"
            "kubectl get pods -n kube-system\n\n"
            "# 常见输出包含：\n"
            "# kube-apiserver-master-01\n"
            "# kube-controller-manager-master-01\n"
            "# kube-scheduler-master-01\n"
            "# etcd-master-01\n\n"
            "# 查看集群组件健康状况\n"
            "kubectl get componentstatuses  # 或简写 kubectl get cs"
        ),
        "exercise": "用自己的话描述：当你执行 kubectl create 时，请求在 Master 内部经过了哪些组件？",
        "takeaway": "API Server 是入口，etcd 是记忆，Scheduler 排工，Controller 巡检。",
    },
    {
        "day": 7,
        "title": "Worker 的双手",
        "phase": "初入职场",
        "story": (
            "早上刚坐下，小明就迫不及待地问老王：「昨天讲了 Master，今天讲 Worker 吧？」\n"
            "老王笑着说：「好，来。如果说 Master 是大脑，Worker 就是双手。」他在白板上"
            "画了一个 Worker 节点的内部结构。\n"
            "「Worker 上有三个关键角色：第一个是 kubelet，相当于车间主任——接收 Master "
            "的指令，管理本机上的容器。第二个是 kube-proxy，相当于传达室——负责网络转发，"
            "让流量能正确到达容器。第三个是容器运行时，比如 containerd 或 Docker，"
            "相当于车间里的机器——真正执行容器的创建和运行。」\n"
            "小明问：「所以 kubelet 是最重要的？」\n"
            "老王点头：「对。kubelet 就是 Worker 的灵魂。它定期向 Master 汇报节点状态，"
            "就像车间主任每天给老板交报表。如果 kubelet 挂了，这个节点就等于失联。」\n"
            "小明又追问：「kube-proxy 是每个节点都有一个吗？」\n"
            "「没错，每个 Worker 节点都跑一个 kube-proxy，维护着网络规则。」"
        ),
        "concept": "Worker Node 的核心组件",
        "detail": (
            "Worker Node 上运行三个核心组件：\n\n"
            "  ┌────────── Worker Node ──────────┐\n"
            "  │  ┌──────────────────────────┐   │\n"
            "  │  │  kubelet (车间主任)       │   │\n"
            "  │  │  - 接收 Pod 调度指令      │   │\n"
            "  │  │  - 管理 Pod 生命周期      │   │\n"
            "  │  │  - 上报节点状态           │   │\n"
            "  │  └──────────────────────────┘   │\n"
            "  │  ┌──────────┐ ┌──────────────┐  │\n"
            "  │  │kube-proxy│ │容器运行时     │  │\n"
            "  │  │(传达室)  │ │(containerd)  │  │\n"
            "  │  │网络转发  │ │创建/运行容器 │  │\n"
            "  │  └──────────┘ └──────────────┘  │\n"
            "  │  ┌─────┐ ┌─────┐ ┌─────┐       │\n"
            "  │  │Pod A│ │Pod B│ │Pod C│       │\n"
            "  │  └─────┘ └─────┘ └─────┘       │\n"
            "  └─────────────────────────────────┘\n\n"
            "kubelet 是节点代理，kube-proxy 管网络，容器运行时管容器。"
        ),
        "code": (
            "# 查看节点详细信息，包括 kubelet 版本和容器运行时\n"
            "kubectl describe node worker-01\n\n"
            "# 关注输出中的这些字段：\n"
            "# Kubelet Version:    v1.28.2\n"
            "# Container Runtime:  containerd://1.7.2\n"
            "# Conditions:\n"
            "#   Ready   True  -- 表示节点正常\n\n"
            "# 查看 kube-proxy 是否在每个节点上运行\n"
            "kubectl get daemonset kube-proxy -n kube-system"
        ),
        "exercise": "如果某个 Worker 节点的 kubelet 进程挂了，集群会发生什么？Master 会怎么处理？",
        "takeaway": "kubelet 是节点灵魂，kube-proxy 管网络，运行时跑容器。",
    },
    {
        "day": 8,
        "title": "最小的盒子 Pod",
        "phase": "初入职场",
        "story": (
            "周三上午，老王拿了一个快递纸箱来到小明工位。\n"
            "「今天讲 K8S 里最重要的概念——Pod。」他把纸箱放在桌上，「你可以把 Pod "
            "想象成一个集装箱，里面装着一个或多个容器。Pod 才是 K8S 调度的最小单位，"
            "不是容器。」\n"
            "小明有点困惑：「为什么不直接调度容器呢？多了一层 Pod 有什么好处？」\n"
            "老王解释道：「因为有些场景下，两个容器需要紧密协作，共享网络和存储。"
            "比如一个主应用容器加一个日志收集容器，它们放在同一个 Pod 里，就像住在"
            "同一间宿舍——共用 IP 地址，通过 localhost 就能互相通信。」\n"
            "他又强调：「不过在大多数情况下，一个 Pod 里只放一个容器。就像快递箱里"
            "通常只装一件商品。你先记住这个最常见的模式。」\n"
            "小明在笔记本上画了一个方框，里面画了一个小方框，标注了「Pod → Container」。"
        ),
        "concept": "Pod 的概念",
        "detail": (
            "Pod 是 K8S 中最小的可部署单元：\n\n"
            "  ┌─────────── Pod ───────────┐\n"
            "  │  ┌─────────────────────┐  │\n"
            "  │  │    Container        │  │\n"
            "  │  │   (你的应用)        │  │\n"
            "  │  └─────────────────────┘  │\n"
            "  │  共享：                    │\n"
            "  │   - 同一个 IP 地址        │\n"
            "  │   - 同一个网络命名空间     │\n"
            "  │   - 可共享存储卷          │\n"
            "  └───────────────────────────┘\n\n"
            "  关键特性：\n"
            "  - Pod 是临时的，随时可能被销毁和重建\n"
            "  - 每个 Pod 有唯一的 IP 地址\n"
            "  - 最常见模式：一个 Pod 一个容器\n"
            "  - Pod 不能跨节点，只在一个 Worker 上运行"
        ),
        "code": (
            "# 最简单的 Pod 定义 (pod.yaml)\n"
            "apiVersion: v1\n"
            "kind: Pod\n"
            "metadata:\n"
            "  name: my-first-pod\n"
            "spec:\n"
            "  containers:\n"
            "  - name: nginx\n"
            "    image: nginx:1.24\n"
            "    ports:\n"
            "    - containerPort: 80\n\n"
            "# 创建 Pod\n"
            "# kubectl apply -f pod.yaml\n\n"
            "# 查看 Pod 状态\n"
            "# kubectl get pods"
        ),
        "exercise": "Pod 和容器的关系是什么？为什么 K8S 不直接调度容器，而要引入 Pod 这个概念？",
        "takeaway": "Pod 是 K8S 最小单位，通常一 Pod 一容器。",
    },
    {
        "day": 9,
        "title": "Pod 里的室友",
        "phase": "初入职场",
        "story": (
            "小明消化了昨天的内容后，今天主动找老王：「你说 Pod 里可以放多个容器，"
            "什么时候需要这样做？」\n"
            "老王正好在处理一个日志采集的需求，「来，我正好有个实际案例。我们的订单"
            "服务会把日志写到文件里，但我们需要另一个进程把这些日志发送到 Elasticsearch。"
            "这两个容器需要共享同一个日志目录。」\n"
            "他在白板上画了一个 Pod，里面放了两个容器：\n"
            "「主容器是订单服务，写日志；Sidecar 容器是 Filebeat，读日志并转发。"
            "它们共享一个 Volume，通过 localhost 还能互相通信。」\n"
            "小明恍然大悟：「这就像合租的室友共用一个客厅和卫生间！」\n"
            "老王笑了：「比喻不错！这种模式叫 Sidecar 模式——主容器做核心业务，"
            "Sidecar 容器提供辅助功能，比如日志收集、监控代理、网络代理等。」\n"
            "小李正好路过，插了一句：「Service Mesh 里的 Envoy 也是 Sidecar 对吧？」\n"
            "老王竖起大拇指：「完全正确，以后再细讲。」"
        ),
        "concept": "多容器 Pod 与 Sidecar 模式",
        "detail": (
            "多容器 Pod 中，容器之间共享：\n"
            "  - 网络：同一 IP，通过 localhost 通信\n"
            "  - 存储：可挂载相同的 Volume\n"
            "  - 生命周期：同时被调度和销毁\n\n"
            "  ┌────────────── Pod ──────────────┐\n"
            "  │ ┌──────────┐  ┌───────────────┐ │\n"
            "  │ │ 主容器   │  │ Sidecar 容器  │ │\n"
            "  │ │ (订单服务)│  │ (日志收集)    │ │\n"
            "  │ └─────┬────┘  └───────┬───────┘ │\n"
            "  │       │    共享Volume  │         │\n"
            "  │       └───── /logs ────┘         │\n"
            "  │       共享 localhost:port         │\n"
            "  └─────────────────────────────────┘\n\n"
            "  常见多容器模式：\n"
            "  - Sidecar：辅助增强（日志、监控）\n"
            "  - Ambassador：代理外部访问\n"
            "  - Adapter：格式转换 / 适配"
        ),
        "code": (
            "# 多容器 Pod 示例 (sidecar-pod.yaml)\n"
            "apiVersion: v1\n"
            "kind: Pod\n"
            "metadata:\n"
            "  name: order-service\n"
            "spec:\n"
            "  containers:\n"
            "  - name: order-app\n"
            "    image: mycompany/order-service:1.0\n"
            "    volumeMounts:\n"
            "    - name: log-volume\n"
            "      mountPath: /var/log/app\n"
            "  - name: log-collector\n"
            "    image: elastic/filebeat:8.9.0\n"
            "    volumeMounts:\n"
            "    - name: log-volume\n"
            "      mountPath: /var/log/app\n"
            "      readOnly: true\n"
            "  volumes:\n"
            "  - name: log-volume\n"
            "    emptyDir: {}"
        ),
        "exercise": "设计一个多容器 Pod：主容器是 Web 服务，Sidecar 容器负责定时把静态文件从 Git 仓库同步到共享目录。",
        "takeaway": "Sidecar 模式：主容器做业务，辅助容器做增强。",
    },
    {
        "day": 10,
        "title": "第一次 kubectl",
        "phase": "初入职场",
        "story": (
            "周四上午，老王给小明配好了 kubeconfig 文件。\n"
            "「工具都准备好了，今天你来动手操作。」老王指着终端。\n"
            "小明双手有些发抖，在命令行里敲下了人生中第一条 kubectl 命令：\n"
            "kubectl get pods\n"
            "屏幕上刷出一长串 Pod 列表，状态各异——Running、Pending、CrashLoopBackOff。\n"
            "「Running 是正常的，CrashLoopBackOff 是什么？」小明指着一个红色的 Pod。\n"
            "老王说：「说明这个容器反复崩溃。用 describe 看看详情。」\n"
            "小明敲下 kubectl describe pod xxx，看到了 Events 里的错误信息。\n"
            "「还可以看日志。」老王提示道。\n"
            "小明又敲了 kubectl logs xxx，果然看到了一个 NullPointerException。\n"
            "「这三个命令——get、describe、logs，是排查问题的三板斧。你在 K8S "
            "的世界里 80% 的问题都能用它们搞定。」\n"
            "小明感觉终端不再那么冰冷了，它开始像老朋友一样对他说话。"
        ),
        "concept": "kubectl 基础命令",
        "detail": (
            "kubectl 是 K8S 的命令行工具，你与集群交互的主要方式：\n\n"
            "  排障三板斧：\n"
            "  ┌──────────────────────────────────┐\n"
            "  │  1. kubectl get     → 看列表     │\n"
            "  │  2. kubectl describe → 看详情    │\n"
            "  │  3. kubectl logs    → 看日志     │\n"
            "  └──────────────────────────────────┘\n\n"
            "  常见 Pod 状态：\n"
            "  - Running：正常运行中\n"
            "  - Pending：等待调度（可能资源不足）\n"
            "  - CrashLoopBackOff：反复崩溃重启\n"
            "  - ImagePullBackOff：镜像拉取失败\n"
            "  - Completed：已完成（Job 类型）\n\n"
            "tip: kubectl 支持缩写，如 po=pods, svc=services, deploy=deployments。"
        ),
        "code": (
            "# 查看所有 Pod\n"
            "kubectl get pods\n\n"
            "# 查看所有命名空间的 Pod\n"
            "kubectl get pods --all-namespaces   # 或 -A\n\n"
            "# 查看 Pod 详细信息（含事件）\n"
            "kubectl describe pod <pod-name>\n\n"
            "# 查看 Pod 日志\n"
            "kubectl logs <pod-name>\n\n"
            "# 实时追踪日志（类似 tail -f）\n"
            "kubectl logs -f <pod-name>\n\n"
            "# 查看多容器 Pod 中指定容器的日志\n"
            "kubectl logs <pod-name> -c <container-name>\n\n"
            "# 进入 Pod 内部（调试用）\n"
            "kubectl exec -it <pod-name> -- /bin/sh"
        ),
        "exercise": "在你的集群中找到一个状态不是 Running 的 Pod，用 describe 和 logs 排查原因。",
        "takeaway": "get / describe / logs —— 排障三板斧。",
    },
    {
        "day": 11,
        "title": "不要直接养 Pod",
        "phase": "初入职场",
        "story": (
            "小明正得意地用 kubectl run 创建了一个 Pod 跑自己的测试服务，老王走过来"
            "看了一眼，皱起了眉头。\n"
            "「永远不要在生产环境直接创建 Pod。」老王的语气少见地严肃。\n"
            "小明一脸茫然：「为什么？它跑得好好的啊。」\n"
            "老王让小明打开另一个终端：「你把这个 Pod 删掉试试。」\n"
            "小明执行了 kubectl delete pod test-pod。Pod 消失了……然后就没有然后了。\n"
            "「它不会自动回来。」老王说，「直接创建的 Pod 叫做『裸 Pod』，没人管它的"
            "生死。服务器宕机、Pod 被驱逐，它就永远消失了。」\n"
            "小明有些紧张：「那应该怎么做？」\n"
            "老王笑了：「你需要一个管理者来照看 Pod，就像不要自己养流浪猫，要通过"
            "宠物店——宠物走丢了，店里会再给你一只。这个管理者就是 Deployment。」\n"
            "「Deployment？」小明在笔记本上重重写下了这个词。"
        ),
        "concept": "为什么需要 Deployment",
        "detail": (
            "直接创建 Pod（裸 Pod）的缺陷：\n"
            "  - Pod 崩溃 → 不会自动重建\n"
            "  - 节点宕机 → Pod 永远消失\n"
            "  - 无法方便地扩缩容\n"
            "  - 无法实现滚动更新\n\n"
            "  裸 Pod：                  通过 Deployment 管理：\n"
            "  Pod 死了就死了           Pod 死了会自动重建\n"
            "  ┌─────┐                 ┌────────────┐\n"
            "  │ Pod │ ─── 删除 ──→ 无 │ Deployment │\n"
            "  └─────┘                 │  ├─ Pod A   │\n"
            "                          │  ├─ Pod B   │ 删除一个\n"
            "                          │  └─ Pod C   │ → 自动新建\n"
            "                          └────────────┘\n\n"
            "Deployment 是 Pod 的「管理者」，确保始终有指定数量的 Pod 在运行。"
        ),
        "code": (
            "# 不推荐：直接创建裸 Pod\n"
            "kubectl run my-pod --image=nginx:1.24\n"
            "kubectl delete pod my-pod  # 删了就没了\n\n"
            "# 推荐：通过 Deployment 管理 Pod\n"
            "kubectl create deployment my-app --image=nginx:1.24 --replicas=3\n"
            "kubectl delete pod <某个pod>  # 删了会自动重建！"
        ),
        "exercise": "创建一个裸 Pod 和一个 Deployment，分别删除它们的 Pod，观察区别。",
        "takeaway": "永远不要直接创建裸 Pod，用 Deployment 管理。",
    },
    {
        "day": 12,
        "title": "Deployment 登场",
        "phase": "初入职场",
        "story": (
            "有了昨天的教训，小明今天决定认真学习 Deployment。\n"
            "老王打开编辑器，带着小明从头写了一个 Deployment YAML 文件。\n"
            "「Deployment 做三件事。」老王竖起三根手指，「第一，定义要跑什么应用——"
            "通过 Pod 模板（template）指定镜像、端口等。第二，定义要跑几个——replicas "
            "字段，比如设成 3，就保证始终有 3 个 Pod 在运行。第三，管理更新策略——"
            "后面会讲滚动更新。」\n"
            "小明写好 YAML，执行了 kubectl apply -f。\n"
            "三个 Pod 依次出现在列表中，状态从 ContainerCreating 变成 Running。\n"
            "「好有成就感！」小明忍不住感叹。\n"
            "老王提醒他注意一个细节：「看 Pod 的名字——deployment名-随机串-随机串。"
            "中间那个随机串是 ReplicaSet 的 ID，Deployment 其实是通过 ReplicaSet "
            "来管理 Pod 的。不过这个你后面再理解，现在先记住 Deployment → ReplicaSet "
            "→ Pod 这个层级关系就行。」"
        ),
        "concept": "Deployment 的核心概念",
        "detail": (
            "Deployment 是 K8S 中最常用的工作负载资源：\n\n"
            "  ┌─────────────────────────────┐\n"
            "  │        Deployment            │\n"
            "  │  (声明期望状态)               │\n"
            "  │         │                    │\n"
            "  │    ┌────▼────┐               │\n"
            "  │    │ReplicaSet│              │\n"
            "  │    │(维护副本数)│             │\n"
            "  │    └─┬───┬───┬┘              │\n"
            "  │      │   │   │               │\n"
            "  │   ┌──▼┐┌─▼─┐┌▼──┐           │\n"
            "  │   │Pod││Pod││Pod│           │\n"
            "  │   └───┘└───┘└───┘           │\n"
            "  └─────────────────────────────┘\n\n"
            "  核心字段：\n"
            "  - replicas：副本数量\n"
            "  - selector：通过标签选择管理哪些 Pod\n"
            "  - template：Pod 模板（定义容器镜像、端口等）\n"
            "  - strategy：更新策略（RollingUpdate / Recreate）"
        ),
        "code": (
            "# deployment.yaml\n"
            "apiVersion: apps/v1\n"
            "kind: Deployment\n"
            "metadata:\n"
            "  name: user-service\n"
            "spec:\n"
            "  replicas: 3\n"
            "  selector:\n"
            "    matchLabels:\n"
            "      app: user-service\n"
            "  template:\n"
            "    metadata:\n"
            "      labels:\n"
            "        app: user-service\n"
            "    spec:\n"
            "      containers:\n"
            "      - name: user-service\n"
            "        image: mycompany/user-service:1.0\n"
            "        ports:\n"
            "        - containerPort: 8080\n\n"
            "# 创建\n"
            "# kubectl apply -f deployment.yaml\n\n"
            "# 查看 Deployment\n"
            "# kubectl get deployment\n"
            "# kubectl get replicaset\n"
            "# kubectl get pods"
        ),
        "exercise": "写一个 Deployment YAML，部署 2 个副本的 nginx:1.24，并用 kubectl apply 创建它。",
        "takeaway": "Deployment = 声明期望 + 自动维护 + 更新管理。",
    },
    {
        "day": 13,
        "title": "杀不死的 Pod",
        "phase": "初入职场",
        "story": (
            "午饭后，小明决定做一个实验。他打开终端，列出了昨天创建的 Deployment "
            "管理的三个 Pod。\n"
            "他深吸一口气，故意删掉了其中一个：kubectl delete pod user-service-xxx。\n"
            "然后立刻执行 kubectl get pods。\n"
            "令他惊喜的是，列表中出现了一个新的 Pod，名字不同，但状态已经是 "
            "ContainerCreating！几秒后变成了 Running。\n"
            "「它真的活过来了！」小明兴奋地喊了一声。\n"
            "旁边的小李被吓了一跳：「什么活过来了？」\n"
            "小明解释了一番。小李好奇地问：「如果一下子删掉两个呢？」\n"
            "小明试了，果然两个 Pod 同时被删除，两个新的 Pod 又同时被创建出来。\n"
            "老王路过，笑着说：「你可以试试更狠的——直接把一台 Worker 节点关机。」\n"
            "小明不敢在生产环境试，但他理解了：「Deployment 的 Controller 会不断"
            "检查实际 Pod 数量和 replicas 设定值，只要不一致就自动修复。」\n"
            "「这就是自愈。」老王竖起大拇指。"
        ),
        "concept": "Deployment 的自愈机制",
        "detail": (
            "Deployment 的自愈原理——控制循环（Control Loop）：\n\n"
            "  ┌──────────────────────────────────┐\n"
            "  │  期望状态: replicas = 3           │\n"
            "  │         ↓                        │\n"
            "  │  观察实际 → 只有 2 个 Pod 在跑    │\n"
            "  │         ↓                        │\n"
            "  │  差异检测 → 少了 1 个！           │\n"
            "  │         ↓                        │\n"
            "  │  执行动作 → 创建 1 个新 Pod       │\n"
            "  │         ↓                        │\n"
            "  │  循环继续 → 持续监控...           │\n"
            "  └──────────────────────────────────┘\n\n"
            "  自愈覆盖的场景：\n"
            "  - Pod 崩溃 → 自动重启\n"
            "  - Pod 被误删 → 自动重建\n"
            "  - 节点宕机 → 在其他节点重建 Pod\n"
            "  - 容器 OOM → 自动重启容器"
        ),
        "code": (
            "# 实验：删除 Pod 观察自愈\n"
            "kubectl get pods\n"
            "# NAME                            READY   STATUS    AGE\n"
            "# user-service-5d7f8b6c4d-abc12   1/1     Running   10m\n"
            "# user-service-5d7f8b6c4d-def34   1/1     Running   10m\n"
            "# user-service-5d7f8b6c4d-ghi56   1/1     Running   10m\n\n"
            "# 删除一个 Pod\n"
            "kubectl delete pod user-service-5d7f8b6c4d-abc12\n\n"
            "# 立刻查看——新 Pod 已经在创建了！\n"
            "kubectl get pods\n"
            "# NAME                            READY   STATUS              AGE\n"
            "# user-service-5d7f8b6c4d-def34   1/1     Running             10m\n"
            "# user-service-5d7f8b6c4d-ghi56   1/1     Running             10m\n"
            "# user-service-5d7f8b6c4d-xyz78   0/1     ContainerCreating   2s\n\n"
            "# 查看 Deployment 事件\n"
            "kubectl describe deployment user-service"
        ),
        "exercise": "创建一个 replicas=3 的 Deployment，然后删掉 2 个 Pod，观察恢复过程和事件。",
        "takeaway": "自愈 = 控制循环不断将实际状态修复为期望状态。",
    },
    {
        "day": 14,
        "title": "谁来接客 Service",
        "phase": "初入职场",
        "story": (
            "下午三点，前端开发小李端着咖啡找过来了。\n"
            "「小明，你的后端服务跑起来了吧？我的前端怎么调你的 API？」\n"
            "小明想了想：「直接访问 Pod 的 IP？」\n"
            "老王正好路过听到了，摇摇头：「Pod 的 IP 是临时的，Pod 重建后 IP 就变了。"
            "而且你有 3 个 Pod 副本，小李该访问哪个？」\n"
            "小李也困惑了：「对啊，我总不能在前端写三个 IP 然后自己做负载均衡吧？」\n"
            "老王在白板上画了一张图：「这就是 Service 的作用。Service 是一个稳定的"
            "访问入口——它有一个固定的 IP 和 DNS 名称，不管后端 Pod 怎么变化，"
            "前端始终访问这个 Service 就行。Service 会自动把流量分发到后端的 Pod。」\n"
            "小明问：「这不就是个内部的负载均衡器吗？」\n"
            "「可以这么理解。最常用的类型叫 ClusterIP——只能在集群内部访问，适合"
            "微服务之间互相调用。」\n"
            "小李松了口气：「那我前端用 http://user-service:8080 就能访问了？」\n"
            "「完全正确！K8S 内置了 DNS，Service 名字就是域名。」"
        ),
        "concept": "Service 的作用与 ClusterIP",
        "detail": (
            "Service 解决两个问题：稳定访问入口 + 负载均衡。\n\n"
            "  没有 Service:             有 Service:\n"
            "  前端 → Pod IP (会变!)     前端 → Service (稳定!)\n"
            "                                   ↓ 负载均衡\n"
            "                            ┌──────┼──────┐\n"
            "                            ↓      ↓      ↓\n"
            "                          Pod A  Pod B  Pod C\n\n"
            "  ClusterIP 类型（默认）：\n"
            "  - 分配一个集群内部虚拟 IP\n"
            "  - 只能在集群内部访问\n"
            "  - 自动通过 DNS 注册服务名\n"
            "  - 适合微服务间互相调用\n\n"
            "  Service 通过 selector 选择后端 Pod——标签匹配即可。\n"
            "  访问方式：<service-name>.<namespace>.svc.cluster.local"
        ),
        "code": (
            "# service.yaml\n"
            "apiVersion: v1\n"
            "kind: Service\n"
            "metadata:\n"
            "  name: user-service\n"
            "spec:\n"
            "  type: ClusterIP\n"
            "  selector:\n"
            "    app: user-service    # 选择带这个标签的 Pod\n"
            "  ports:\n"
            "  - port: 80            # Service 对外暴露的端口\n"
            "    targetPort: 8080    # Pod 内容器的端口\n"
            "    protocol: TCP\n\n"
            "# 创建 Service\n"
            "# kubectl apply -f service.yaml\n\n"
            "# 查看 Service\n"
            "# kubectl get svc\n\n"
            "# 集群内访问\n"
            "# curl http://user-service:80\n"
            "# 或完整域名: curl http://user-service.default.svc.cluster.local:80"
        ),
        "exercise": "为你的 Deployment 创建一个 ClusterIP Service，然后从另一个 Pod 中用 curl 访问它。",
        "takeaway": "Service = 稳定入口 + 负载均衡 + DNS 名称。",
    },
    {
        "day": 15,
        "title": "周五总结",
        "phase": "初入职场",
        "story": (
            "周五下午，老王把小明和小李叫到了白板前。\n"
            "「这周你们学了不少东西，现在来做个总结。」老王递给小明一支马克笔，「来，"
            "把你这两周学到的概念画成一张关系图。」\n"
            "小明想了想，开始在白板上画：\n"
            "最外面是 Cluster，里面分成 Master 和 Worker。Master 里画了四个组件——"
            "API Server、etcd、Scheduler、Controller。Worker 里画了 kubelet、"
            "kube-proxy、容器运行时。Worker 里面跑着 Pod，Pod 里面有 Container。"
            "Pod 由 Deployment 管理，Service 提供稳定入口指向 Pod。\n"
            "画完后，老王点了点头：「不错。你已经有了 K8S 的基本世界观。下周我们开始"
            "真正动手写 YAML，把这些概念变成可以运行的代码。」\n"
            "小李举手：「我下周也想学，可以吗？」\n"
            "老王笑了：「当然，前端同学懂 K8S 也是加分项。下周一见！」\n"
            "小明看着白板上自己画的图，心里踏实了不少——从凌晨三点的告警开始，"
            "到现在他终于看懂了这个世界的地图。"
        ),
        "concept": "第一阶段知识回顾",
        "detail": (
            "两周知识全景图：\n\n"
            "  ┌────────────────── Cluster ──────────────────┐\n"
            "  │                                             │\n"
            "  │  ┌─ Master ──────┐  ┌─ Worker (xN) ──────┐ │\n"
            "  │  │ API Server    │  │ kubelet             │ │\n"
            "  │  │ etcd          │  │ kube-proxy          │ │\n"
            "  │  │ Scheduler     │  │ 容器运行时          │ │\n"
            "  │  │ Controller    │  │                     │ │\n"
            "  │  └───────────────┘  │ ┌─ Pod ──────────┐  │ │\n"
            "  │                     │ │  Container(s)  │  │ │\n"
            "  │                     │ └────────────────┘  │ │\n"
            "  │                     └─────────────────────┘ │\n"
            "  └─────────────────────────────────────────────┘\n\n"
            "  Deployment ──管理──> Pod (自愈、副本)\n"
            "  Service   ──指向──> Pod (稳定入口、负载均衡)\n\n"
            "  回顾路径：自动化运维 → 容器 → 编排 → K8S → 集群 →\n"
            "  Master/Worker → Pod → Deployment → Service"
        ),
        "code": (
            "# 第一阶段常用命令总结\n\n"
            "# 集群信息\n"
            "kubectl cluster-info\n"
            "kubectl get nodes\n\n"
            "# Pod 操作\n"
            "kubectl get pods [-o wide]\n"
            "kubectl describe pod <name>\n"
            "kubectl logs <name> [-f]\n"
            "kubectl exec -it <name> -- /bin/sh\n\n"
            "# Deployment 操作\n"
            "kubectl get deployments\n"
            "kubectl describe deployment <name>\n"
            "kubectl scale deployment <name> --replicas=5\n\n"
            "# Service 操作\n"
            "kubectl get svc\n"
            "kubectl describe svc <name>\n\n"
            "# 通用\n"
            "kubectl apply -f <file.yaml>\n"
            "kubectl delete -f <file.yaml>"
        ),
        "exercise": "在纸上（不看资料）画出 K8S 集群的架构图，标注所有组件和它们的作用。",
        "takeaway": "两周入门：从告警到架构，K8S 世界观已建立。",
    },

    # ==================== Phase 2: 首次部署 (Days 16-25) ====================
    {
        "day": 16,
        "title": "YAML 的第一课",
        "phase": "首次部署",
        "story": (
            "周一早上，小明来到公司，看到老王已经泡好了茶。\n"
            "「新的一周，开始写 YAML。」老王拉开椅子，「在 K8S 的世界里，"
            "一切皆 YAML。你想创建任何资源——Pod、Deployment、Service——都要写一份 "
            "YAML 文件交给 K8S。」\n"
            "小明皱了皱眉：「JSON 我很熟，YAML 看起来更简洁，但缩进好容易出错。」\n"
            "老王点头：「说对了。YAML 的头号坑就是缩进——只能用空格，不能用 Tab。"
            "建议你在编辑器里设置 Tab 键自动转成 2 个空格。」\n"
            "他在编辑器里写了一个简单的例子，边写边讲解：\n"
            "「YAML 的基本数据类型就三种：键值对、列表、嵌套对象。记住这三种，"
            "你就能读懂 99% 的 K8S 配置。」\n"
            "小李也凑了过来：「我以前写 package.json，YAML 和 JSON 区别大吗？」\n"
            "老王笑着说：「本质上一样，YAML 是 JSON 的超集。只是 YAML 用缩进代替了"
            "大括号，更适合人类阅读。K8S 选它就是因为好写好读。」"
        ),
        "concept": "YAML 基础语法",
        "detail": (
            "YAML 核心语法（3 分钟掌握）：\n\n"
            "  1. 键值对（字典）：\n"
            "     name: xiaoming\n"
            "     age: 25\n\n"
            "  2. 列表（数组）：\n"
            "     hobbies:\n"
            "     - coding\n"
            "     - reading\n"
            "     - gaming\n\n"
            "  3. 嵌套（对象中的对象）：\n"
            "     person:\n"
            "       name: xiaoming\n"
            "       address:\n"
            "         city: Beijing\n\n"
            "  注意事项：\n"
            "  - 缩进只能用空格，不能用 Tab\n"
            "  - 冒号后面必须有空格\n"
            "  - 大小写敏感\n"
            "  - 字符串通常不需要引号（含特殊字符时需要）\n"
            "  - 用 --- 分隔多个文档"
        ),
        "code": (
            "# YAML vs JSON 对比\n\n"
            "# YAML 写法（K8S 推荐）\n"
            "name: user-service\n"
            "version: \"1.0\"\n"
            "replicas: 3\n"
            "labels:\n"
            "  app: user-service\n"
            "  env: production\n"
            "ports:\n"
            "- name: http\n"
            "  port: 8080\n"
            "- name: metrics\n"
            "  port: 9090\n\n"
            "# 等价的 JSON 写法\n"
            "# {\n"
            "#   \"name\": \"user-service\",\n"
            "#   \"version\": \"1.0\",\n"
            "#   \"replicas\": 3,\n"
            "#   \"labels\": { \"app\": \"user-service\", \"env\": \"production\" },\n"
            "#   \"ports\": [\n"
            "#     { \"name\": \"http\", \"port\": 8080 },\n"
            "#     { \"name\": \"metrics\", \"port\": 9090 }\n"
            "#   ]\n"
            "# }"
        ),
        "exercise": "将以下 JSON 转换为 YAML：{\"database\": {\"host\": \"mysql\", \"port\": 3306, \"names\": [\"users\", \"orders\"]}}",
        "takeaway": "YAML = 键值对 + 列表 + 嵌套，缩进只用空格。",
    },
    {
        "day": 17,
        "title": "YAML 的四大金刚",
        "phase": "首次部署",
        "story": (
            "小明打开公司代码仓库里的 K8S 配置目录，看到几十个 YAML 文件，一下子有些"
            "发懵。\n"
            "老王看出了他的迷茫：「别慌，所有 K8S YAML 文件都有统一的结构——四大金刚。"
            "不管是 Pod、Deployment 还是 Service，开头都是这四个字段。」\n"
            "他打开一个文件，指着最上面四行：\n"
            "「apiVersion——告诉 K8S 你用的是哪个 API 版本。kind——资源类型，"
            "比如 Pod、Deployment、Service。metadata——元数据，包括名字、标签等。"
            "spec——规格，描述你希望这个资源是什么样的。」\n"
            "小明类比了一下：「就像写信——apiVersion 是邮编格式，kind 是信件类型，"
            "metadata 是信封上的收寄件人信息，spec 是信的正文。」\n"
            "老王赞许道：「这个比喻很好！记住这四大金刚，你拿到任何 K8S YAML 文件，"
            "都能快速定位它是什么资源、做什么事。spec 里面的内容因资源类型而异，"
            "但外面这四层壳子永远不变。」"
        ),
        "concept": "K8S YAML 的四个核心字段",
        "detail": (
            "每个 K8S 资源的 YAML 都包含四大核心字段：\n\n"
            "  ┌──────────────────────────────┐\n"
            "  │  apiVersion: apps/v1         │ → 哪个 API 版本\n"
            "  │  kind: Deployment            │ → 什么资源类型\n"
            "  │  metadata:                   │ → 元数据(名称/标签)\n"
            "  │    name: my-app              │\n"
            "  │    labels:                   │\n"
            "  │      app: my-app             │\n"
            "  │  spec:                       │ → 具体规格(正文)\n"
            "  │    replicas: 3               │\n"
            "  │    ...                       │\n"
            "  └──────────────────────────────┘\n\n"
            "  常见 apiVersion：\n"
            "  - v1：Pod, Service, ConfigMap, Namespace 等\n"
            "  - apps/v1：Deployment, StatefulSet, DaemonSet\n"
            "  - batch/v1：Job, CronJob\n"
            "  - networking.k8s.io/v1：Ingress, NetworkPolicy"
        ),
        "code": (
            "# K8S YAML 统一结构模板\n"
            "apiVersion: <API版本>       # 如 v1, apps/v1\n"
            "kind: <资源类型>            # 如 Pod, Deployment, Service\n"
            "metadata:                   # 元数据\n"
            "  name: <资源名称>          # 必填\n"
            "  namespace: <命名空间>     # 可选，默认 default\n"
            "  labels:                   # 可选，键值对标签\n"
            "    app: my-app\n"
            "spec:                       # 资源规格（因 kind 而异）\n"
            "  ...\n\n"
            "# 快速查看某个资源的 apiVersion\n"
            "kubectl api-resources | grep Deployment\n"
            "# deployments  deploy  apps/v1  true  Deployment\n\n"
            "# 查看某个资源的 YAML 模板\n"
            "kubectl create deployment test --image=nginx --dry-run=client -o yaml"
        ),
        "exercise": "不看资料，写出一个 Deployment 的 YAML 骨架（只写四大金刚，spec 留空）。",
        "takeaway": "四大金刚：apiVersion, kind, metadata, spec。",
    },
    {
        "day": 18,
        "title": "标签的力量",
        "phase": "首次部署",
        "story": (
            "老王今天在白板上贴满了各种颜色的便利贴。\n"
            "「今天讲 Label——K8S 里最强大也最容易被忽视的概念。」他指着便利贴，"
            "「想象你有一百个 Pod，你怎么知道哪些是用户服务、哪些是订单服务？"
            "哪些属于开发环境、哪些属于生产环境？」\n"
            "小明猜到了：「给它们贴标签？」\n"
            "「没错！」老王在白板上把一个便利贴贴到一个画好的 Pod 旁边，写上 "
            "「app=user-service, env=prod」。\n"
            "「Label 就是键值对标签，可以贴在任何 K8S 资源上。然后用 Selector 来筛选。"
            "比如 Service 怎么知道该把流量发给哪些 Pod？就是通过 Label Selector。」\n"
            "他接着演示：「还记得 Deployment 里的 selector.matchLabels 吗？"
            "Deployment 也是通过标签找到自己管理的 Pod 的。」\n"
            "小明恍然大悟：「所以 Label 是 K8S 里各种资源互相关联的纽带！」\n"
            "老王打了个响指：「一针见血！Service 找 Pod 靠标签，Deployment 管 Pod "
            "也靠标签。标签系统让 K8S 的资源关系非常灵活。」"
        ),
        "concept": "Label 和 Selector",
        "detail": (
            "Label 是附加到 K8S 资源上的键值对标签：\n\n"
            "  ┌─── Pod A ──────────┐\n"
            "  │ labels:            │\n"
            "  │   app: user-svc    │◄── Service selector: app=user-svc\n"
            "  │   env: prod        │◄── 可同时匹配多个标签\n"
            "  └────────────────────┘\n\n"
            "  Selector 的两种写法：\n"
            "  1. 等式匹配 (Equality-based)：\n"
            "     selector:\n"
            "       matchLabels:\n"
            "         app: user-svc      # app 等于 user-svc\n\n"
            "  2. 集合匹配 (Set-based)：\n"
            "     selector:\n"
            "       matchExpressions:\n"
            "       - key: env\n"
            "         operator: In\n"
            "         values: [prod, staging]\n\n"
            "  Label 的最佳实践：app（应用名）、env（环境）、version（版本）、team（团队）。"
        ),
        "code": (
            "# 给 Pod 添加标签\n"
            "kubectl label pod my-pod env=prod\n\n"
            "# 查看带标签的 Pod 列表\n"
            "kubectl get pods --show-labels\n\n"
            "# 按标签筛选 Pod\n"
            "kubectl get pods -l app=user-service\n"
            "kubectl get pods -l 'env in (prod, staging)'\n"
            "kubectl get pods -l app=user-service,env=prod\n\n"
            "# 删除标签（key 后加减号）\n"
            "kubectl label pod my-pod env-\n\n"
            "# 在 YAML 中定义标签\n"
            "# metadata:\n"
            "#   name: user-service\n"
            "#   labels:\n"
            "#     app: user-service\n"
            "#     env: prod\n"
            "#     version: v1.0\n"
            "#     team: backend"
        ),
        "exercise": "为你的 Deployment 添加 env=dev 和 team=backend 标签，然后用 -l 筛选验证。",
        "takeaway": "Label 是 K8S 的纽带，资源间靠标签互相发现。",
    },
    {
        "day": 19,
        "title": "给应用一个家",
        "phase": "首次部署",
        "story": (
            "下午开会的时候，小明遇到了一个尴尬的问题。\n"
            "他在集群里创建了一个名叫 user-service 的 Deployment，结果报错了：\n"
            "「already exists」——测试组的同学早就创建了同名的资源。\n"
            "他去找老王抱怨：「名字冲突了怎么办？总不能让所有人的服务都起不同名字吧？」\n"
            "老王笑了：「你还记得操作系统里的文件夹吗？不同文件夹下可以有同名文件。"
            "K8S 里也有类似的机制——Namespace。」\n"
            "他敲了 kubectl get namespaces，屏幕上列出了 default、kube-system、dev、"
            "staging、production 等几个命名空间。\n"
            "「dev 命名空间归开发组用，staging 归测试组用，production 是生产环境。"
            "每个 Namespace 是一个隔离的空间——里面的资源名字互不干扰。」\n"
            "小明明白了：「所以我应该在 dev 这个 Namespace 里创建我的服务？」\n"
            "「没错。而且 Namespace 还可以配合 ResourceQuota 限制资源用量——"
            "防止开发环境吃光集群资源。」\n"
            "小李在旁边补充：「前端的服务能不能也放 dev？」\n"
            "老王点头：「当然可以，Namespace 按环境分就行。」"
        ),
        "concept": "Namespace 的隔离作用",
        "detail": (
            "Namespace 是 K8S 的虚拟隔离单元：\n\n"
            "  ┌────────── Cluster ──────────────────┐\n"
            "  │  ┌─── dev ────┐ ┌── production ──┐  │\n"
            "  │  │user-service│ │ user-service   │  │\n"
            "  │  │order-svc   │ │ order-svc      │  │\n"
            "  │  │(可随意实验) │ │ (严格管控)     │  │\n"
            "  │  └────────────┘ └────────────────┘  │\n"
            "  │  ┌─ kube-system ───────────────────┐ │\n"
            "  │  │  K8S 系统组件（别动！）          │ │\n"
            "  │  └─────────────────────────────────┘ │\n"
            "  └─────────────────────────────────────┘\n\n"
            "  Namespace 的作用：\n"
            "  - 资源名称隔离（同名不冲突）\n"
            "  - 权限控制（RBAC 按 Namespace 授权）\n"
            "  - 资源配额（ResourceQuota 限制 CPU/内存）\n"
            "  - 网络策略（NetworkPolicy 按 Namespace 隔离）\n\n"
            "  注意：Node 和 PersistentVolume 等是集群级资源，不属于任何 Namespace。"
        ),
        "code": (
            "# 查看所有 Namespace\n"
            "kubectl get namespaces   # 或 kubectl get ns\n\n"
            "# 创建 Namespace\n"
            "kubectl create namespace dev\n\n"
            "# 或用 YAML\n"
            "# apiVersion: v1\n"
            "# kind: Namespace\n"
            "# metadata:\n"
            "#   name: dev\n\n"
            "# 在指定 Namespace 中创建资源\n"
            "kubectl apply -f deployment.yaml -n dev\n\n"
            "# 查看指定 Namespace 的 Pod\n"
            "kubectl get pods -n dev\n\n"
            "# 设置默认 Namespace（避免每次都加 -n）\n"
            "kubectl config set-context --current --namespace=dev\n\n"
            "# 查看所有 Namespace 的资源\n"
            "kubectl get pods --all-namespaces  # 或 -A"
        ),
        "exercise": "创建一个 dev Namespace，在其中部署 nginx，然后在 default Namespace 也部署一个同名的 nginx，验证互不影响。",
        "takeaway": "Namespace = 虚拟隔离，同名不冲突，权限可控。",
    },
    {
        "day": 20,
        "title": "第一个真正的部署",
        "phase": "首次部署",
        "story": (
            "周五下午，老王把一个需求分给了小明：「公司的用户服务需要部署到 K8S 集群"
            "上，你来写 Deployment YAML 吧。」\n"
            "小明既兴奋又紧张——这是他第一次为真实服务写部署配置。\n"
            "他打开编辑器，回忆起这些天学到的内容，开始一行一行地写：\n"
            "apiVersion、kind、metadata、spec——四大金刚先摆好；\n"
            "replicas 设为 3——保证高可用；\n"
            "selector 和 template 的 labels 保持一致——老王反复强调过的；\n"
            "容器镜像用公司仓库的地址，端口 8080；\n"
            "加上资源限制——老王说过不设 limits 的 Pod 是定时炸弹。\n"
            "写完后他提交到了 dev 命名空间。三个 Pod 依次拉起，全部 Running。\n"
            "老王 review 了代码，提了几个小建议：「记得加 resources 的 requests 和 "
            "limits，还有加上有意义的 labels。其他不错！」\n"
            "小明改好后再次 apply，完美。他截了个图发到群里，小李回了一串鼓掌表情。"
        ),
        "concept": "完整 Deployment YAML 编写",
        "detail": (
            "一个生产级 Deployment YAML 的核心要素：\n\n"
            "  ✅ 四大金刚（apiVersion, kind, metadata, spec）\n"
            "  ✅ 合理的副本数（replicas）\n"
            "  ✅ 正确的标签和选择器（labels & selector）\n"
            "  ✅ 容器镜像指定完整 tag（不要用 latest）\n"
            "  ✅ 资源请求和限制（resources.requests / limits）\n"
            "  ✅ 端口声明（containerPort）\n\n"
            "  resources 设置建议：\n"
            "  - requests：调度器根据此值选择节点（保底资源）\n"
            "  - limits：容器使用资源的上限（超 CPU 会被限速，超内存会被 OOM Kill）\n"
            "  - 不设 limits = 不限制 = 一个 Pod 可以吃光节点资源"
        ),
        "code": (
            "# user-service-deployment.yaml\n"
            "apiVersion: apps/v1\n"
            "kind: Deployment\n"
            "metadata:\n"
            "  name: user-service\n"
            "  namespace: dev\n"
            "  labels:\n"
            "    app: user-service\n"
            "    team: backend\n"
            "    version: v1.0.0\n"
            "spec:\n"
            "  replicas: 3\n"
            "  selector:\n"
            "    matchLabels:\n"
            "      app: user-service\n"
            "  template:\n"
            "    metadata:\n"
            "      labels:\n"
            "        app: user-service\n"
            "        version: v1.0.0\n"
            "    spec:\n"
            "      containers:\n"
            "      - name: user-service\n"
            "        image: registry.yunqi.tech/user-service:1.0.0\n"
            "        ports:\n"
            "        - containerPort: 8080\n"
            "        resources:\n"
            "          requests:\n"
            "            cpu: 100m\n"
            "            memory: 128Mi\n"
            "          limits:\n"
            "            cpu: 500m\n"
            "            memory: 512Mi\n\n"
            "# 部署到 dev 命名空间\n"
            "# kubectl apply -f user-service-deployment.yaml"
        ),
        "exercise": "为公司的订单服务（order-service）写一个完整的 Deployment YAML，要求 2 个副本、限制 CPU 200m/1000m、内存 256Mi/1Gi。",
        "takeaway": "生产级 YAML：标签齐全，资源必设，镜像锁版本。",
    },
    {
        "day": 21,
        "title": "Service 实战",
        "phase": "首次部署",
        "story": (
            "用户服务部署好了，但小李的前端还是访问不了。\n"
            "「Pod 跑着呢，但我怎么连？」小李找到小明。\n"
            "小明想起 Day 14 学的 Service：「我需要创建一个 Service 来暴露这个"
            "Deployment。」\n"
            "他快速写了一个 ClusterIP 类型的 Service YAML，apply 之后，小李在集群"
            "内的测试 Pod 中成功用 curl http://user-service.dev:80 访问到了 API。\n"
            "但小李又问：「如果我想从集群外面访问呢？比如在本地电脑上调试？」\n"
            "小明去请教老王。老王解释：「ClusterIP 只能集群内访问。如果要从外面进来，"
            "最简单的方式是用 NodePort——它会在每个节点上开放一个端口，外部通过"
            "节点 IP + 端口就能访问。」\n"
            "他顺手改了一下 type 字段，从 ClusterIP 改成了 NodePort。\n"
            "「不过生产环境一般不用 NodePort，而是用 Ingress 或者 LoadBalancer。"
            "这些后面再讲，今天先掌握 ClusterIP 和 NodePort。」\n"
            "小李在浏览器里输入了节点 IP 加端口号，看到了 API 的响应——「能通了！」"
        ),
        "concept": "ClusterIP 和 NodePort Service",
        "detail": (
            "Service 的常见类型：\n\n"
            "  1. ClusterIP（默认）：\n"
            "     - 只能集群内部访问\n"
            "     - 自动分配虚拟 IP\n"
            "     - 适合微服务间通信\n\n"
            "  2. NodePort：\n"
            "     - 在每个节点上开放一个端口（30000-32767）\n"
            "     - 外部可通过 <NodeIP>:<NodePort> 访问\n"
            "     - 适合开发测试\n\n"
            "  ┌ ClusterIP ─────────┐  ┌ NodePort ──────────────┐\n"
            "  │ 集群内 → VirtualIP │  │ 外部 → NodeIP:30080   │\n"
            "  │      ↓ 负载均衡    │  │         ↓             │\n"
            "  │  Pod A  Pod B      │  │   Service (ClusterIP)  │\n"
            "  └────────────────────┘  │      ↓ 负载均衡       │\n"
            "                          │  Pod A  Pod B          │\n"
            "                          └────────────────────────┘"
        ),
        "code": (
            "# ClusterIP Service（集群内访问）\n"
            "apiVersion: v1\n"
            "kind: Service\n"
            "metadata:\n"
            "  name: user-service\n"
            "  namespace: dev\n"
            "spec:\n"
            "  type: ClusterIP\n"
            "  selector:\n"
            "    app: user-service\n"
            "  ports:\n"
            "  - port: 80\n"
            "    targetPort: 8080\n\n"
            "---\n"
            "# NodePort Service（集群外访问）\n"
            "apiVersion: v1\n"
            "kind: Service\n"
            "metadata:\n"
            "  name: user-service-external\n"
            "  namespace: dev\n"
            "spec:\n"
            "  type: NodePort\n"
            "  selector:\n"
            "    app: user-service\n"
            "  ports:\n"
            "  - port: 80\n"
            "    targetPort: 8080\n"
            "    nodePort: 30080    # 可选，不填则自动分配\n\n"
            "# 查看 Service\n"
            "# kubectl get svc -n dev\n"
            "# 访问：curl http://<NodeIP>:30080"
        ),
        "exercise": "创建一个 NodePort Service 暴露你的 nginx Deployment，从浏览器访问 <NodeIP>:<NodePort> 验证。",
        "takeaway": "ClusterIP 管内部，NodePort 管外部，生产用 Ingress。",
    },
    {
        "day": 22,
        "title": "应用升级不停机",
        "phase": "首次部署",
        "story": (
            "周三上午开会，张总发话了：「用户服务有个紧急 bugfix，需要马上更新线上版本，"
            "但绝对不能停机。」\n"
            "小明有点慌，悄悄问老王：「怎么做到不停机更新？」\n"
            "老王胸有成竹：「Deployment 天生支持滚动更新。你只需要改一下镜像版本，"
            "K8S 会自动帮你一个一个地替换 Pod——先启动新的，再关旧的，全程服务不中断。」\n"
            "他在终端上演示：「看，我把镜像从 1.0.0 改成 1.0.1，然后 apply。」\n"
            "屏幕上，新的 Pod 逐个创建出来，旧的 Pod 逐个终止。整个过程大约一分钟，"
            "期间 Service 一直正常响应请求。\n"
            "小明盯着 kubectl rollout status 的输出，看到最终显示「successfully "
            "rolled out」。\n"
            "「太优雅了！」小明感叹。\n"
            "老王补充：「你还可以配置更新策略——比如最多同时新建几个 Pod、最多允许"
            "多少不可用。这些参数让你精确控制更新节奏。」\n"
            "小明记住了两个关键参数：maxSurge 和 maxUnavailable。"
        ),
        "concept": "滚动更新 (Rolling Update)",
        "detail": (
            "滚动更新的过程：\n\n"
            "  初始状态 (v1.0.0):  [Pod1-v1] [Pod2-v1] [Pod3-v1]\n"
            "             ↓\n"
            "  步骤1:              [Pod1-v1] [Pod2-v1] [Pod3-v1] [Pod4-v1.0.1]\n"
            "             ↓\n"
            "  步骤2:              [Pod2-v1] [Pod3-v1] [Pod4-v1.0.1] (Pod1-v1 终止)\n"
            "             ↓\n"
            "  ... 逐步替换 ...\n"
            "             ↓\n"
            "  最终状态 (v1.0.1):  [Pod4-v1.0.1] [Pod5-v1.0.1] [Pod6-v1.0.1]\n\n"
            "  关键参数：\n"
            "  - maxSurge：滚动时最多可以多出几个 Pod（默认 25%）\n"
            "  - maxUnavailable：滚动时最多允许几个 Pod 不可用（默认 25%）\n\n"
            "  全程 Service 正常转发流量，用户无感知。"
        ),
        "code": (
            "# 方式1：直接修改镜像版本\n"
            "kubectl set image deployment/user-service \\\n"
            "  user-service=registry.yunqi.tech/user-service:1.0.1 \\\n"
            "  -n dev\n\n"
            "# 方式2：编辑 YAML 后重新 apply（推荐）\n"
            "# 修改 image: registry.yunqi.tech/user-service:1.0.1\n"
            "kubectl apply -f user-service-deployment.yaml\n\n"
            "# 查看滚动更新状态\n"
            "kubectl rollout status deployment/user-service -n dev\n\n"
            "# 在 YAML 中配置更新策略\n"
            "# spec:\n"
            "#   strategy:\n"
            "#     type: RollingUpdate\n"
            "#     rollingUpdate:\n"
            "#       maxSurge: 1          # 最多多 1 个 Pod\n"
            "#       maxUnavailable: 0    # 不允许任何不可用\n\n"
            "# 查看更新历史\n"
            "kubectl rollout history deployment/user-service -n dev"
        ),
        "exercise": "修改你的 nginx Deployment 的镜像版本（如从 1.24 到 1.25），用 kubectl rollout status 观察滚动更新全过程。",
        "takeaway": "滚动更新：新旧交替，全程不停机。",
    },
    {
        "day": 23,
        "title": "回滚救命",
        "phase": "首次部署",
        "story": (
            "小明刚更新完用户服务，QA 的消息就炸了：「接口全报 500 了！」\n"
            "小明一看监控，心凉了半截——新版本有个严重的 bug，导致数据库连接池溢出。\n"
            "他手忙脚乱地想重新构建镜像修复，老王一把拉住他：「别急，先回滚！"
            "修 bug 要时间，但用户等不了。」\n"
            "老王敲了一条命令：kubectl rollout undo deployment/user-service -n dev\n"
            "不到 30 秒，所有 Pod 都回到了上一个版本。监控曲线恢复正常。\n"
            "小明长出一口气：「居然这么快！」\n"
            "老王解释道：「K8S 的 Deployment 默认保留最近 10 个 ReplicaSet 的历史。"
            "每次更新都会生成一个新的 ReplicaSet，回滚其实就是把旧的 ReplicaSet "
            "重新激活。」\n"
            "他用 kubectl rollout history 展示了所有版本记录。\n"
            "「你甚至可以回滚到指定版本——加 --to-revision 参数就行。」\n"
            "小明深刻体会到了一个道理：发布不可怕，没有回滚才可怕。\n"
            "他默默在笔记本上写下：「部署前先确认回滚方案。」"
        ),
        "concept": "回滚机制 (Rollback)",
        "detail": (
            "K8S 的回滚基于 ReplicaSet 历史版本：\n\n"
            "  Deployment\n"
            "     ├─ ReplicaSet v3 (当前, 有 bug!) ← 回滚\n"
            "     ├─ ReplicaSet v2 (上一版, 正常)  ← 激活!\n"
            "     └─ ReplicaSet v1 (更早的版本)\n\n"
            "  回滚过程和滚动更新一样平滑：\n"
            "  - 逐步缩减新版 Pod\n"
            "  - 逐步扩增旧版 Pod\n"
            "  - Service 自动切换流量\n\n"
            "  关键配置：\n"
            "  - revisionHistoryLimit：保留多少个历史版本（默认 10）\n"
            "  - 建议：每次发布都加 --record 参数记录变更命令\n\n"
            "  回滚的本质不是「回到过去」，而是「用旧的 ReplicaSet 创建新的 Pod」。"
        ),
        "code": (
            "# 回滚到上一个版本\n"
            "kubectl rollout undo deployment/user-service -n dev\n\n"
            "# 查看更新历史\n"
            "kubectl rollout history deployment/user-service -n dev\n"
            "# REVISION  CHANGE-CAUSE\n"
            "# 1         初始部署 v1.0.0\n"
            "# 2         升级到 v1.0.1 (有 bug)\n"
            "# 3         回滚到 revision 1\n\n"
            "# 回滚到指定版本\n"
            "kubectl rollout undo deployment/user-service \\\n"
            "  --to-revision=1 -n dev\n\n"
            "# 查看某个历史版本的详情\n"
            "kubectl rollout history deployment/user-service \\\n"
            "  --revision=2 -n dev\n\n"
            "# 设置保留历史版本数量\n"
            "# spec:\n"
            "#   revisionHistoryLimit: 10"
        ),
        "exercise": "故意把 Deployment 的镜像改成一个不存在的版本，观察 Pod 状态，然后用 rollout undo 回滚。",
        "takeaway": "发布不可怕，没有回滚才可怕。",
    },
    {
        "day": 24,
        "title": "应用健不健康",
        "phase": "首次部署",
        "story": (
            "回滚的惊魂刚过去，用户又反馈了新问题：「服务偶尔返回 502。」\n"
            "小明查了日志，发现是某个 Pod 的 Java 进程虽然还在跑，但内部已经假死——"
            "线程池满了，所有请求超时。\n"
            "「Pod 状态是 Running，但实际上已经不能正常服务了。」小明把情况告诉老王。\n"
            "老王早有预料：「K8S 默认只检查容器进程在不在，不知道你的应用是否真正健康。"
            "你需要告诉 K8S 怎么检查——这就是探针（Probe）。」\n"
            "他在白板上画了两种探针：\n"
            "「livenessProbe——存活探针。K8S 定期调用这个接口，如果连续失败，"
            "就认为容器挂了，自动重启。适合检测死锁、假死。」\n"
            "「readinessProbe——就绪探针。K8S 定期调用，如果失败，就把这个 Pod "
            "从 Service 的负载均衡中摘掉，不再给它分发流量。适合应用启动中或临时"
            "过载的场景。」\n"
            "小明恍然大悟：「一个管生死，一个管流量！」\n"
            "「回去给你的服务加上 /healthz 和 /readyz 接口，然后配上探针。」"
        ),
        "concept": "livenessProbe 和 readinessProbe",
        "detail": (
            "K8S 的三种探针：\n\n"
            "  ┌─────────────────────────────────────────┐\n"
            "  │  livenessProbe（存活探针）               │\n"
            "  │  失败 → 重启容器                         │\n"
            "  │  场景：死锁、假死、内存泄漏              │\n"
            "  ├─────────────────────────────────────────┤\n"
            "  │  readinessProbe（就绪探针）              │\n"
            "  │  失败 → 从 Service 摘除，不接收流量      │\n"
            "  │  场景：启动中、依赖服务不可用             │\n"
            "  ├─────────────────────────────────────────┤\n"
            "  │  startupProbe（启动探针，K8S 1.18+）     │\n"
            "  │  失败 → 容器被杀死重启                   │\n"
            "  │  场景：慢启动应用（Java 等）             │\n"
            "  └─────────────────────────────────────────┘\n\n"
            "  探针检查方式：HTTP GET / TCP Socket / Exec 命令\n"
            "  关键参数：initialDelaySeconds（等待启动）、"
            "periodSeconds（检查间隔）、failureThreshold（失败阈值）"
        ),
        "code": (
            "# 在 Deployment 的容器配置中添加探针\n"
            "apiVersion: apps/v1\n"
            "kind: Deployment\n"
            "metadata:\n"
            "  name: user-service\n"
            "  namespace: dev\n"
            "spec:\n"
            "  replicas: 3\n"
            "  selector:\n"
            "    matchLabels:\n"
            "      app: user-service\n"
            "  template:\n"
            "    metadata:\n"
            "      labels:\n"
            "        app: user-service\n"
            "    spec:\n"
            "      containers:\n"
            "      - name: user-service\n"
            "        image: registry.yunqi.tech/user-service:1.0.2\n"
            "        ports:\n"
            "        - containerPort: 8080\n"
            "        livenessProbe:\n"
            "          httpGet:\n"
            "            path: /healthz\n"
            "            port: 8080\n"
            "          initialDelaySeconds: 15\n"
            "          periodSeconds: 10\n"
            "          failureThreshold: 3\n"
            "        readinessProbe:\n"
            "          httpGet:\n"
            "            path: /readyz\n"
            "            port: 8080\n"
            "          initialDelaySeconds: 5\n"
            "          periodSeconds: 5\n"
            "          failureThreshold: 3\n"
            "        resources:\n"
            "          requests:\n"
            "            cpu: 100m\n"
            "            memory: 128Mi\n"
            "          limits:\n"
            "            cpu: 500m\n"
            "            memory: 512Mi"
        ),
        "exercise": "部署一个 nginx Pod，配置 livenessProbe 检查 HTTP GET /（端口 80），然后进入 Pod 删掉 nginx 的 index.html，观察会发生什么。",
        "takeaway": "存活探针管生死，就绪探针管流量。",
    },
    {
        "day": 25,
        "title": "第一个里程碑",
        "phase": "首次部署",
        "story": (
            "周五下午，老王组织了一次小型 review 会议。\n"
            "「小明来了快一个月了，今天请他给我们演示一下完整的部署流程。」老王把投影"
            "切到了小明的屏幕。\n"
            "小明清了清嗓子，开始操作：\n"
            "「首先，我在 dev 命名空间中，准备好了 Deployment YAML，包含 3 个副本、"
            "资源限制和健康检查。」——kubectl apply -f deployment.yaml\n"
            "「然后创建 ClusterIP Service，让集群内部可以访问。」——kubectl apply -f "
            "service.yaml\n"
            "「现在我来模拟一次版本更新——镜像从 1.0.0 升到 1.0.2。」——kubectl apply\n"
            "「大家看 rollout status，Pod 正在逐个替换。」\n"
            "「如果发现有问题——rollout undo，30 秒回滚。」\n"
            "张总在后面点了点头：「不错，基本功扎实。」\n"
            "老王补充道：「从 Docker 到 K8S，小明走完了第一个完整的闭环——构建镜像、"
            "编写 YAML、部署、暴露服务、滚动更新、回滚、健康检查。下一阶段，"
            "我们会进入更深的水域——配置管理、存储、Ingress、自动扩缩容……」\n"
            "小明合上笔记本，心里充满了期待。第一个月，他从零开始，已经能独立完成一次"
            "完整的 K8S 部署了。"
        ),
        "concept": "从 Docker 到 K8S 部署的完整流程",
        "detail": (
            "完整部署流程回顾：\n\n"
            "  1. 构建镜像\n"
            "     Dockerfile → docker build → docker push\n\n"
            "  2. 编写 K8S YAML\n"
            "     Deployment（副本、镜像、资源、探针）\n"
            "     Service（ClusterIP / NodePort）\n\n"
            "  3. 部署到集群\n"
            "     kubectl apply -f xxx.yaml -n <namespace>\n\n"
            "  4. 验证\n"
            "     kubectl get pods / svc\n"
            "     kubectl describe / logs\n\n"
            "  5. 更新\n"
            "     修改镜像版本 → kubectl apply → rollout status\n\n"
            "  6. 回滚（出问题时）\n"
            "     kubectl rollout undo\n\n"
            "  这是 K8S 部署的基本闭环，后续所有高级特性都在此基础上扩展。"
        ),
        "code": (
            "# === 完整部署流程命令汇总 ===\n\n"
            "# 1. 构建并推送镜像\n"
            "docker build -t registry.yunqi.tech/user-service:1.0.2 .\n"
            "docker push registry.yunqi.tech/user-service:1.0.2\n\n"
            "# 2. 创建命名空间（如果不存在）\n"
            "kubectl create namespace dev --dry-run=client -o yaml | kubectl apply -f -\n\n"
            "# 3. 部署应用\n"
            "kubectl apply -f user-service-deployment.yaml -n dev\n"
            "kubectl apply -f user-service-service.yaml -n dev\n\n"
            "# 4. 验证部署\n"
            "kubectl get pods -n dev -l app=user-service\n"
            "kubectl get svc -n dev\n"
            "kubectl rollout status deployment/user-service -n dev\n\n"
            "# 5. 更新版本\n"
            "kubectl set image deployment/user-service \\\n"
            "  user-service=registry.yunqi.tech/user-service:1.0.3 -n dev\n"
            "kubectl rollout status deployment/user-service -n dev\n\n"
            "# 6. 回滚（如果出问题）\n"
            "kubectl rollout undo deployment/user-service -n dev\n\n"
            "# 7. 查看历史\n"
            "kubectl rollout history deployment/user-service -n dev"
        ),
        "exercise": "不看任何参考资料，从零完成一次完整部署：写 Deployment（含探针和资源限制）、写 Service、部署、更新镜像版本、回滚。",
        "takeaway": "第一个月：从零到独立部署，K8S 之旅正式启程。",
    },
]
