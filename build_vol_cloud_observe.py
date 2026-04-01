#!/usr/bin/env python3
"""Generate vol_cloud_observe.json — Cloud Platform + Observability tutorial."""
import json

def read_file(path):
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

cloud_html = read_file('/workspace/training/_cloud.html')
observe_html = read_file('/workspace/training/_observe.html')

cloud_quiz = [
    {
        "q": "在 AWS 共享责任模型中，以下哪项由客户负责？",
        "opts": [
            "物理服务器的安全与维护",
            "虚拟化层的安全补丁",
            "IAM 用户权限的配置与管理",
            "全球网络基础设施的冗余"
        ],
        "ans": 2,
        "explain": "在共享责任模型中，AWS 负责'云的安全'（物理设施、虚拟化层、网络基础设施），客户负责'云中的安全'（身份管理、数据加密、安全组配置等）。IAM 权限管理属于客户的责任范畴。"
    },
    {
        "q": "安全组 (Security Group) 和网络 ACL (NACL) 的核心区别是什么？",
        "opts": [
            "安全组作用于子网级别，NACL 作用于实例级别",
            "安全组是有状态的，NACL 是无状态的",
            "安全组支持拒绝规则，NACL 只支持允许规则",
            "安全组按编号顺序评估规则，NACL 同时评估所有规则"
        ],
        "ans": 1,
        "explain": "安全组是有状态的（入站规则允许的流量，返回流量自动允许），NACL 是无状态的（入站和出站规则需要分别配置）。安全组作用于实例/ENI 级别，NACL 作用于子网级别。"
    },
    {
        "q": "以下哪种 S3 存储类别最适合存储需要偶尔快速访问（几秒内）但访问频率较低的数据？",
        "opts": [
            "S3 Standard",
            "S3 Standard-IA (Infrequent Access)",
            "S3 Glacier",
            "S3 Glacier Deep Archive"
        ],
        "ans": 1,
        "explain": "S3 Standard-IA 提供与 Standard 相同的毫秒级访问速度，但存储成本更低（$0.0125/GB vs $0.023/GB），适合访问频率低但需要快速读取的数据。Glacier 需要分钟到小时级恢复，Deep Archive 需要 12-48 小时。"
    },
    {
        "q": "关于 Spot 实例，以下哪个说法是正确的？",
        "opts": [
            "Spot 实例与按需实例一样稳定，不会被中断",
            "Spot 实例最高可节省 90% 费用，但可能被 AWS 随时回收",
            "Spot 实例必须预付 1 年费用才能获得折扣",
            "Spot 实例只能运行 Linux 系统"
        ],
        "ans": 1,
        "explain": "Spot 实例利用 AWS 的闲置计算资源，最高可节省 90% 费用，但 AWS 可能在资源紧张时以 2 分钟预警回收实例。适合可中断的批处理、CI/CD、数据分析等场景。"
    }
]

observe_quiz = [
    {
        "q": "可观测性三大支柱分别解答什么问题？",
        "opts": [
            "Metrics='在哪发生'，Logs='为什么发生'，Traces='发生了什么'",
            "Metrics='发生了什么'，Logs='为什么发生'，Traces='在哪发生'",
            "Metrics='什么时候'，Logs='在哪发生'，Traces='为什么发生'",
            "Metrics='为什么发生'，Logs='发生了什么'，Traces='在哪发生'"
        ],
        "ans": 1,
        "explain": "Metrics 告诉你'发生了什么'（如：CPU 85%、p99 延迟飙升），Logs 告诉你'为什么发生'（如：具体错误详情和上下文），Traces 告诉你'在哪发生'（如：请求在哪个服务的哪个环节变慢了）。三者结合才能快速定位根因。"
    },
    {
        "q": "Prometheus 采用什么数据采集模型？",
        "opts": [
            "Push 模型 — 应用主动推送指标到 Prometheus",
            "Pull 模型 — Prometheus 主动从目标端点刮取指标",
            "Hybrid 模型 — 同时支持 Push 和 Pull，各占一半",
            "Event 模型 — 通过消息队列异步接收指标"
        ],
        "ans": 1,
        "explain": "Prometheus 采用 Pull 模型，通过 Service Discovery 发现目标，然后按固定间隔（默认 15s）主动从目标的 /metrics 端点刮取指标。这种模型便于监控目标的存活状态，且不会因为目标推送过多数据而压垮 Prometheus。"
    },
    {
        "q": "SLO 为 99.9% 的服务每月允许多少停机时间？",
        "opts": [
            "约 4.38 分钟",
            "约 43.8 分钟",
            "约 7.3 小时",
            "约 8.76 小时"
        ],
        "ans": 1,
        "explain": "99.9% 的 SLO 意味着每月允许 0.1% 的不可用时间。一个月大约 30天 × 24小时 × 60分钟 = 43,200 分钟，43,200 × 0.001 = 43.2 分钟（约 43.8 分钟）。这就是'三个 9'的含义。"
    },
    {
        "q": "混沌工程实验的正确流程是什么？",
        "opts": [
            "注入故障 → 建立假设 → 观察结果 → 定义稳态 → 总结",
            "建立假设 → 定义稳态 → 注入故障 → 观察验证 → 总结改进",
            "定义稳态 → 注入故障 → 建立假设 → 总结改进 → 观察验证",
            "总结目标 → 注入故障 → 观察验证 → 建立假设 → 定义稳态"
        ],
        "ans": 1,
        "explain": "正确流程：① 建立假设（预期系统如何反应）→ ② 定义稳态指标（正常运行的基准线）→ ③ 注入故障（网络延迟、Pod 删除等）→ ④ 观察验证（对比稳态指标）→ ⑤ 总结改进（修复发现的问题）。先有假设再做实验，是科学方法的核心。"
    }
]

data = {
    "cloud": {
        "title": "第八篇：云平台核心服务",
        "subtitle": "理解云的核心组件 — 以 AWS 为主线",
        "accent": "#fb923c",
        "bridge_in": "在前面的篇章中，我们掌握了 CI/CD 流水线、容器化和 Kubernetes 编排。但这些工具总得运行在某个地方——传统数据中心的物理机？还是弹性伸缩的云平台？答案显而易见。本篇以 AWS 为主线（辅以 GCP/Azure 对比），带你系统了解云平台的核心服务：计算、网络、存储、数据库、安全、消息、CDN、Serverless 和成本管理。学完本篇，你将能够自信地在云上架构和部署生产级应用。",
        "bridge_out": "到这里，你已经掌握了云平台的核心服务——知道如何选择计算实例、设计 VPC 网络、管理存储和数据库、配置 IAM 权限、使用消息队列解耦服务、通过 CDN 加速内容分发、搭建 Serverless 架构、控制成本，以及在多云环境中游刃有余。但上了云之后，最重要的问题来了：系统出了问题怎么知道？性能瓶颈在哪里？接下来的可观测性篇将带你搭建完整的监控、日志、追踪体系——让你的系统从'黑箱'变成'玻璃箱'。",
        "html": cloud_html,
        "quiz": cloud_quiz
    },
    "observe": {
        "title": "第九篇：可观测性体系",
        "subtitle": "Metrics · Logs · Traces — 让系统透明可控",
        "accent": "#34d399",
        "bridge_in": "上一篇我们在云平台上搭建了完整的基础设施。现在应用跑起来了，用户也来了——但你有没有想过：如何知道系统是否健康？用户反馈'好慢'时如何快速定位瓶颈？半夜三点服务挂了谁来响应？这些问题的答案就是可观测性。本篇将从'监控'升级到'可观测性'，带你深入 Prometheus 指标、Grafana 看板、日志体系(EFK/PLG)、分布式链路追踪(OpenTelemetry)、APM、告警设计、SLI/SLO/SLA，最后用混沌工程主动验证系统韧性。",
        "bridge_out": "恭喜！你现在拥有了一套完整的可观测性知识体系：用 Metrics 看全局健康、用 Logs 理解细节、用 Traces 追踪调用链路、用告警及时响应、用 SLO 量化可靠性、用混沌工程主动验证韧性。结合前面学到的 CI/CD、容器化、Kubernetes、云平台，你已经具备了一个 DevOps 工程师的核心技能栈。接下来我们将进入安全与合规篇——因为所有这些美好的架构，如果没有安全保障，一次数据泄露就可能前功尽弃。",
        "html": observe_html,
        "quiz": observe_quiz
    }
}

with open("/workspace/training/vol_cloud_observe.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Written vol_cloud_observe.json — {len(json.dumps(data, ensure_ascii=False)):,} chars")
