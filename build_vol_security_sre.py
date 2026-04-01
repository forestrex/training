#!/usr/bin/env python3
"""Generate vol_security_sre.json — DevSecOps + SRE tutorial."""
import json, textwrap

# ═══════════════════════════════════════════════════════════════
#  DevSecOps HTML
# ═══════════════════════════════════════════════════════════════
security_html = textwrap.dedent(r"""
<!-- ═══════════════════════════════════════════ 第十篇：DevSecOps ═══════════════════════════════════════════ -->

<!-- ───────────── 10.1 DevSecOps 理念 ───────────── -->
<h3>10.1 DevSecOps 理念 — 安全左移</h3>

<h4>传统安全 vs DevSecOps</h4>
<div class="diagram">
┌─────────────────────────────────────────────────────────────────────────┐
│                   <span class="hl">传统模式：安全在最后</span>                                │
│  ┌──────┐   ┌──────┐   ┌──────┐   ┌──────┐   ┌─────────────┐         │
│  │ 需求 │──▶│ 开发 │──▶│ 测试 │──▶│ 部署 │──▶│ 🔒 安全审查 │         │
│  └──────┘   └──────┘   └──────┘   └──────┘   └─────────────┘         │
│                                                  ↑ 发现漏洞？回炉！   │
│                                                  成本 💰💰💰💰💰      │
├─────────────────────────────────────────────────────────────────────────┤
│                   <span class="hl2">DevSecOps：安全贯穿全程</span>                           │
│  ┌──────┐   ┌──────┐   ┌──────┐   ┌──────┐   ┌──────┐               │
│  │ 需求 │──▶│ 开发 │──▶│ 构建 │──▶│ 测试 │──▶│ 部署 │               │
│  │🔒威胁│   │🔒SAST│   │🔒SCA │   │🔒DAST│   │🔒运行│               │
│  │ 建模 │   │密钥检│   │镜像扫│   │渗透测│   │时防护│               │
│  └──────┘   └──────┘   └──────┘   └──────┘   └──────┘               │
│                    成本 💰  (越早发现越便宜)                           │
└─────────────────────────────────────────────────────────────────────────┘
</div>

<div class="callout">
<strong>核心理念：安全不是路障，是护栏。</strong><br/>
路障 = "这个不能做、那个不许碰"（阻碍效率）<br/>
护栏 = "在安全的道路上尽情奔跑"（赋能开发）
</div>

<h4>人人负责安全</h4>
<div class="diagram">
┌─────────────────────────────────────────────────┐
│            <span class="hl3">安全责任分担模型</span>                    │
│                                                 │
│   👨‍💻 开发者    → 写安全代码、不硬编码密钥        │
│   🧪 QA       → 安全测试用例、模糊测试           │
│   🏗️ 运维/SRE → 加固配置、监控异常行为           │
│   🔒 安全团队  → 制定策略、培训、应急响应         │
│   📋 管理层    → 安全文化推动、资源投入           │
│                                                 │
│   ⚠️ 安全不是安全团队一个部门的事！               │
└─────────────────────────────────────────────────┘
</div>

<table>
<tr><th>安全测试类型</th><th>缩写</th><th>阶段</th><th>说明</th></tr>
<tr><td>静态应用安全测试</td><td>SAST</td><td>编码/CI</td><td>扫描源码，找漏洞模式</td></tr>
<tr><td>软件组成分析</td><td>SCA</td><td>构建/CI</td><td>检测依赖库已知漏洞</td></tr>
<tr><td>动态应用安全测试</td><td>DAST</td><td>测试/CD</td><td>运行时黑盒扫描</td></tr>
<tr><td>交互式安全测试</td><td>IAST</td><td>测试</td><td>结合 SAST+DAST 优势</td></tr>
<tr><td>运行时保护</td><td>RASP</td><td>生产</td><td>运行时检测并阻止攻击</td></tr>
</table>

<!-- ───────────── 10.2 OWASP Top 10 ───────────── -->
<h3>10.2 OWASP Top 10 — 十大 Web 安全风险</h3>

<div class="callout tip">
<strong>OWASP</strong>（Open Web Application Security Project）是全球最权威的应用安全组织。<br/>
OWASP Top 10 每隔几年更新一次，是每个开发者的必读清单。
</div>

<table>
<tr><th>#</th><th>风险名称</th><th>简明解释</th><th>防御方式</th></tr>
<tr><td>A01</td><td><strong>访问控制失效</strong></td><td>用户可以访问未授权的数据/功能</td><td>最小权限原则，服务端校验</td></tr>
<tr><td>A02</td><td><strong>加密失败</strong></td><td>敏感数据未加密或加密方式弱</td><td>TLS传输，AES-256存储，禁用MD5/SHA1</td></tr>
<tr><td>A03</td><td><strong>注入</strong></td><td>SQL/NoSQL/OS/LDAP 注入</td><td>参数化查询，ORM，输入验证</td></tr>
<tr><td>A04</td><td><strong>不安全设计</strong></td><td>架构层面缺少安全考虑</td><td>威胁建模，安全设计模式</td></tr>
<tr><td>A05</td><td><strong>安全配置错误</strong></td><td>默认密码、开放端口、详细错误信息</td><td>加固基线，自动化扫描配置</td></tr>
<tr><td>A06</td><td><strong>易受攻击的组件</strong></td><td>使用含已知漏洞的库/框架</td><td>SCA 扫描，及时更新依赖</td></tr>
<tr><td>A07</td><td><strong>认证失败</strong></td><td>弱密码、暴力破解、会话劫持</td><td>MFA，密码策略，JWT安全配置</td></tr>
<tr><td>A08</td><td><strong>数据完整性失败</strong></td><td>不安全的反序列化、CI/CD 污染</td><td>签名验证，SBOM，流水线安全</td></tr>
<tr><td>A09</td><td><strong>日志和监控不足</strong></td><td>攻击发生了却无人知晓</td><td>集中化日志，实时告警，审计追踪</td></tr>
<tr><td>A10</td><td><strong>SSRF</strong></td><td>服务端发起恶意请求访问内部资源</td><td>URL 白名单，禁用重定向，网络隔离</td></tr>
</table>

<h4>经典 SQL 注入示例</h4>
<pre><code># ❌ 危险写法 — SQL 注入
query = "SELECT * FROM users WHERE name = '" + user_input + "'"
# 攻击者输入: ' OR '1'='1
# 实际执行: SELECT * FROM users WHERE name = '' OR '1'='1'  → 返回所有用户！

# ✅ 安全写法 — 参数化查询
cursor.execute("SELECT * FROM users WHERE name = %s", (user_input,))
</code></pre>

<h4>XSS 防御</h4>
<pre><code>&lt;!-- ❌ 危险：直接插入用户输入 --&gt;
&lt;div&gt;{{ user_input | safe }}&lt;/div&gt;

&lt;!-- ✅ 安全：自动转义（大多数模板引擎默认行为） --&gt;
&lt;div&gt;{{ user_input }}&lt;/div&gt;

&lt;!-- ✅ CSP 头部：防止内联脚本执行 --&gt;
Content-Security-Policy: default-src 'self'; script-src 'self'
</code></pre>

<!-- ───────────── 10.3 Secret 管理 ───────────── -->
<h3>10.3 Secret 管理 — 密钥不能硬编码！</h3>

<div class="callout warn">
<strong>血泪教训：</strong>2022 年 Uber 被黑，攻击者在一个 PowerShell 脚本中找到了硬编码的管理员凭证。<br/>
<strong>GitHub 统计：</strong>每天有数千个密钥被意外提交到公开仓库。
</div>

<div class="diagram">
┌─────────────────────────────────────────────────────────────────┐
│              <span class="hl">HashiCorp Vault 架构</span>                               │
│                                                                 │
│  ┌─────────┐     ┌───────────────────────────────┐             │
│  │  应用A  │────▶│         Vault Server          │             │
│  └─────────┘     │  ┌─────────────────────────┐  │             │
│  ┌─────────┐     │  │    Secret Engine         │  │             │
│  │  应用B  │────▶│  │  ┌─────┐ ┌─────┐ ┌───┐  │  │             │
│  └─────────┘     │  │  │ KV  │ │ DB  │ │PKI│  │  │             │
│  ┌─────────┐     │  │  └─────┘ └─────┘ └───┘  │  │             │
│  │  CI/CD  │────▶│  └─────────────────────────┘  │             │
│  └─────────┘     │  ┌─────────┐  ┌────────────┐  │             │
│                  │  │  Auth   │  │ Audit Log  │  │             │
│  认证方式:       │  │ (OIDC/  │  │ (谁在何时  │  │             │
│  Token/OIDC/    │  │  K8s/   │  │  访问了什么)│  │             │
│  AppRole/K8s    │  │ AppRole)│  │            │  │             │
│                  │  └─────────┘  └────────────┘  │             │
│                  └───────────────────────────────┘             │
│                         │                                      │
│                  ┌──────┴──────┐                               │
│                  │ Storage     │                               │
│                  │ (Consul/    │                               │
│                  │  Raft/File) │                               │
│                  └─────────────┘                               │
└─────────────────────────────────────────────────────────────────┘
</div>

<h4>Secret 管理工具对比</h4>
<table>
<tr><th>工具</th><th>类型</th><th>适用场景</th><th>特点</th></tr>
<tr><td>HashiCorp Vault</td><td>集中式密钥管理</td><td>企业级全场景</td><td>动态密钥、自动轮换、细粒度 ACL</td></tr>
<tr><td>AWS Secrets Manager</td><td>云托管服务</td><td>AWS 生态</td><td>原生集成、自动轮换 RDS 密码</td></tr>
<tr><td>SOPS</td><td>文件加密</td><td>Git 中的加密配置</td><td>支持 KMS/PGP，部分加密 YAML/JSON</td></tr>
<tr><td>External Secrets Operator</td><td>K8s Operator</td><td>K8s 环境</td><td>从外部源同步到 K8s Secret</td></tr>
<tr><td>git-crypt</td><td>Git 加密</td><td>小团队</td><td>透明加密 Git 文件</td></tr>
</table>

<h4>External Secrets Operator 示例</h4>
<pre><code># ExternalSecret: 从 AWS Secrets Manager 同步到 K8s
apiVersion: external-secrets.io/v1beta1
kind: ExternalSecret
metadata:
  name: db-credentials
spec:
  refreshInterval: 1h              # 每小时同步一次
  secretStoreRef:
    name: aws-secrets-manager
    kind: ClusterSecretStore
  target:
    name: db-secret                # 生成的 K8s Secret 名称
  data:
    - secretKey: username
      remoteRef:
        key: prod/database         # AWS SM 中的密钥路径
        property: username
    - secretKey: password
      remoteRef:
        key: prod/database
        property: password
</code></pre>

<div class="callout tip">
<strong>Pre-commit Hook 防泄露：</strong>使用 <code>detect-secrets</code> 或 <code>gitleaks</code> 在提交前自动扫描敏感信息。
</div>

<pre><code># .pre-commit-config.yaml
repos:
  - repo: https://github.com/gitleaks/gitleaks
    rev: v8.18.0
    hooks:
      - id: gitleaks
</code></pre>

<!-- ───────────── 10.4 依赖安全 ───────────── -->
<h3>10.4 依赖安全 — 软件供应链攻击</h3>

<div class="diagram">
┌─────────────────────────────────────────────────────────────────┐
│               <span class="hl">软件供应链攻击面</span>                                │
│                                                                 │
│   开发者 ──▶ 源码 ──▶ 依赖 ──▶ 构建 ──▶ 制品 ──▶ 部署          │
│     │         │       │        │        │        │              │
│     ▼         ▼       ▼        ▼        ▼        ▼              │
│   钓鱼      代码     恶意包   CI/CD    镜像     运行时          │
│   攻击      篡改     投毒     污染     篡改     植入            │
│                                                                 │
│   ┌──────────────────────────────────────────────────┐         │
│   │ 🔴 真实案例                                      │         │
│   │ • SolarWinds (2020): 构建系统被植入后门          │         │
│   │ • event-stream (2018): npm 包被恶意维护者投毒    │         │
│   │ • ua-parser-js (2021): 流行 npm 包被劫持         │         │
│   │ • Log4Shell (2021): 广泛使用的库出现 RCE 漏洞   │         │
│   └──────────────────────────────────────────────────┘         │
└─────────────────────────────────────────────────────────────────┘
</div>

<h4>依赖扫描工具</h4>
<table>
<tr><th>工具</th><th>语言支持</th><th>集成方式</th><th>特点</th></tr>
<tr><td>Dependabot</td><td>多语言</td><td>GitHub 原生</td><td>自动创建升级 PR</td></tr>
<tr><td>Snyk</td><td>多语言</td><td>CLI/CI/IDE</td><td>漏洞数据库最全，修复建议</td></tr>
<tr><td>npm audit</td><td>Node.js</td><td>CLI</td><td>内置于 npm，零配置</td></tr>
<tr><td>Trivy</td><td>多语言</td><td>CLI/CI</td><td>同时扫描依赖+镜像+IaC</td></tr>
<tr><td>OWASP Dependency-Check</td><td>Java/.NET</td><td>CLI/CI</td><td>NVD 数据库驱动</td></tr>
</table>

<h4>SBOM — 软件物料清单</h4>
<div class="callout">
<strong>SBOM (Software Bill of Materials)</strong> 就像食品的成分表，列出软件中所有组件及其版本。<br/>
美国总统行政令要求关键基础设施供应商提供 SBOM。
</div>

<pre><code># 使用 Syft 生成 SBOM
syft packages alpine:latest -o spdx-json > sbom.json

# 使用 Grype 基于 SBOM 扫描漏洞
grype sbom:sbom.json

# GitHub Actions 中集成 Dependabot
# .github/dependabot.yml
version: 2
updates:
  - package-ecosystem: "npm"
    directory: "/"
    schedule:
      interval: "weekly"
    open-pull-requests-limit: 10
    reviewers:
      - "security-team"
</code></pre>

<!-- ───────────── 10.5 容器安全 ───────────── -->
<h3>10.5 容器安全 — 从镜像到运行时</h3>

<div class="diagram">
┌─────────────────────────────────────────────────────────────────┐
│              <span class="hl2">容器安全扫描流程 (Trivy)</span>                          │
│                                                                 │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐  │
│  │ 编写     │    │ 构建     │    │ 扫描     │    │ 推送     │  │
│  │Dockerfile│──▶│ 镜像     │──▶│ 镜像     │──▶│ Registry │  │
│  └──────────┘    └──────────┘    └──────────┘    └──────────┘  │
│       │                              │                          │
│       ▼                              ▼                          │
│  Hadolint 检查               trivy image scan                  │
│  Dockerfile 最佳实践         ┌──────────────────┐              │
│                              │ CRITICAL: 0      │              │
│                              │ HIGH:     2 ❌   │──▶ 阻断推送 │
│                              │ MEDIUM:   5      │              │
│                              │ LOW:      12     │              │
│                              └──────────────────┘              │
└─────────────────────────────────────────────────────────────────┘
</div>

<h4>安全基础镜像选择</h4>
<table>
<tr><th>镜像类型</th><th>大小</th><th>已知漏洞(示例)</th><th>适用场景</th></tr>
<tr><td><code>ubuntu:22.04</code></td><td>~77MB</td><td>~60+ CVE</td><td>开发/调试环境</td></tr>
<tr><td><code>alpine:3.19</code></td><td>~7MB</td><td>~5 CVE</td><td>轻量生产环境</td></tr>
<tr><td><code>gcr.io/distroless/static</code></td><td>~2MB</td><td>~0 CVE</td><td>Go/Rust 静态编译</td></tr>
<tr><td><code>gcr.io/distroless/java17</code></td><td>~230MB</td><td>~3 CVE</td><td>Java 应用</td></tr>
<tr><td><code>scratch</code></td><td>0MB</td><td>0 CVE</td><td>完全静态二进制</td></tr>
</table>

<h4>安全 Dockerfile 最佳实践</h4>
<pre><code># ✅ 多阶段构建 + 非 root 用户 + distroless
FROM golang:1.22 AS builder
WORKDIR /app
COPY go.mod go.sum ./
RUN go mod download
COPY . .
RUN CGO_ENABLED=0 go build -o /server .

FROM gcr.io/distroless/static:nonroot
COPY --from=builder /server /server
USER nonroot:nonroot
EXPOSE 8080
ENTRYPOINT ["/server"]
</code></pre>

<h4>运行时安全 — Falco</h4>
<pre><code># Falco 规则示例：检测容器中执行 shell
- rule: Terminal shell in container
  desc: 检测容器中打开终端
  condition: >
    spawned_process and container and
    proc.name in (bash, sh, zsh)
  output: >
    Shell 在容器中被执行
    (user=%user.name container=%container.name
     image=%container.image.repository)
  priority: WARNING
  tags: [container, shell, mitre_execution]
</code></pre>

<!-- ───────────── 10.6 K8s 安全加固 ───────────── -->
<h3>10.6 Kubernetes 安全加固</h3>

<div class="diagram">
┌─────────────────────────────────────────────────────────────────┐
│           <span class="hl3">Kubernetes Admission Controller 流程</span>                  │
│                                                                 │
│  kubectl apply ──▶ API Server                                   │
│                       │                                         │
│                       ▼                                         │
│               ┌───────────────┐                                 │
│               │ Authentication│  ← 你是谁？                     │
│               └───────┬───────┘                                 │
│                       ▼                                         │
│               ┌───────────────┐                                 │
│               │ Authorization │  ← 你能做什么？(RBAC)           │
│               └───────┬───────┘                                 │
│                       ▼                                         │
│               ┌───────────────┐                                 │
│               │  Mutating     │  ← 自动修改资源                 │
│               │  Admission    │    (注入 sidecar、添加标签)     │
│               └───────┬───────┘                                 │
│                       ▼                                         │
│               ┌───────────────┐                                 │
│               │  Validating   │  ← 拒绝不合规资源              │
│               │  Admission    │    (OPA/Kyverno)               │
│               └───────┬───────┘                                 │
│                       ▼                                         │
│               ┌───────────────┐                                 │
│               │   etcd 存储   │                                 │
│               └───────────────┘                                 │
└─────────────────────────────────────────────────────────────────┘
</div>

<h4>OPA vs Kyverno</h4>
<table>
<tr><th>特性</th><th>OPA/Gatekeeper</th><th>Kyverno</th></tr>
<tr><td>策略语言</td><td>Rego（专用语言）</td><td>YAML（K8s 原生）</td></tr>
<tr><td>学习曲线</td><td>较陡</td><td>平缓</td></tr>
<tr><td>功能</td><td>验证</td><td>验证 + 变更 + 生成</td></tr>
<tr><td>社区</td><td>CNCF 毕业项目</td><td>CNCF 孵化项目</td></tr>
<tr><td>适用范围</td><td>不限于 K8s</td><td>K8s 专用</td></tr>
</table>

<h4>Kyverno 策略示例</h4>
<pre><code># 禁止使用 latest 标签
apiVersion: kyverno.io/v1
kind: ClusterPolicy
metadata:
  name: disallow-latest-tag
spec:
  validationFailureAction: Enforce
  rules:
    - name: disallow-latest
      match:
        any:
          - resources:
              kinds: ["Pod"]
      validate:
        message: "镜像标签不能使用 'latest'，请指定具体版本"
        pattern:
          spec:
            containers:
              - image: "!*:latest"

---
# 强制设置资源限制
apiVersion: kyverno.io/v1
kind: ClusterPolicy
metadata:
  name: require-resource-limits
spec:
  validationFailureAction: Enforce
  rules:
    - name: check-limits
      match:
        any:
          - resources:
              kinds: ["Pod"]
      validate:
        message: "必须设置 CPU 和内存 limits"
        pattern:
          spec:
            containers:
              - resources:
                  limits:
                    memory: "?*"
                    cpu: "?*"
</code></pre>

<h4>K8s 安全加固清单</h4>
<div class="callout tip">
<strong>最小权限 RBAC：</strong>使用 Role（命名空间级）而非 ClusterRole，避免使用 <code>cluster-admin</code>。<br/>
<strong>Pod Security Standards (PSS)：</strong>对命名空间设置 <code>restricted</code> 级别。<br/>
<strong>NetworkPolicy：</strong>默认拒绝所有流量，只允许必要通信。<br/>
<strong>Secret 加密：</strong>启用 etcd 静态加密（EncryptionConfiguration）。<br/>
<strong>审计日志：</strong>启用 API Server 审计，记录敏感操作。
</div>

<!-- ───────────── 10.7 网络安全 ───────────── -->
<h3>10.7 网络安全 — TLS/mTLS 与零信任</h3>

<div class="diagram">
┌─────────────────────────────────────────────────────────────────┐
│               <span class="hl">TLS 握手流程 (简化)</span>                              │
│                                                                 │
│   客户端                                        服务端          │
│     │                                             │             │
│     │──── 1. ClientHello (支持的加密套件) ────▶   │             │
│     │                                             │             │
│     │◀─── 2. ServerHello + 证书(公钥) ───────    │             │
│     │                                             │             │
│     │──── 3. 验证证书 + 交换密钥材料 ────────▶   │             │
│     │                                             │             │
│     │◀─── 4. Finished ──────────────────────     │             │
│     │                                             │             │
│     │◀═══ 5. 加密通信（对称加密）═══════════▶   │             │
│     │                                             │             │
├─────────────────────────────────────────────────────────────────┤
│               <span class="hl2">mTLS (双向 TLS)</span>                                 │
│                                                                 │
│   客户端                                        服务端          │
│   也提供证书!    ◀── 服务端验证客户端身份                       │
│                                                                 │
│   应用场景: 微服务间通信 (Istio/Linkerd 自动管理)              │
└─────────────────────────────────────────────────────────────────┘
</div>

<h4>Zero Trust 架构</h4>
<div class="diagram">
┌─────────────────────────────────────────────────────────────────┐
│               <span class="hl3">零信任核心原则</span>                                  │
│                                                                 │
│   传统模型: "城堡与护城河"                                      │
│   ┌──────────────────────┐                                     │
│   │  内网 = 可信 ✅      │    外网 = 不信任 ❌                 │
│   │  一旦突破边界全完蛋  │                                     │
│   └──────────────────────┘                                     │
│                                                                 │
│   零信任: "永不信任，始终验证"                                  │
│   ┌──────────────────────────────────────────────┐             │
│   │  1. 验证每一次请求（不论来源）                │             │
│   │  2. 最小权限访问                              │             │
│   │  3. 假设已被入侵（Assume Breach）             │             │
│   │  4. 持续验证（不是一次通过就永远信任）        │             │
│   │  5. 微分段（Micro-segmentation）              │             │
│   └──────────────────────────────────────────────┘             │
└─────────────────────────────────────────────────────────────────┘
</div>

<h4>cert-manager 自动化证书</h4>
<pre><code># 安装 cert-manager
helm install cert-manager jetstack/cert-manager \
  --namespace cert-manager --create-namespace \
  --set installCRDs=true

# Let's Encrypt 签发者
apiVersion: cert-manager.io/v1
kind: ClusterIssuer
metadata:
  name: letsencrypt-prod
spec:
  acme:
    server: https://acme-v02.api.letsencrypt.org/directory
    email: admin@example.com
    privateKeySecretRef:
      name: letsencrypt-prod
    solvers:
      - http01:
          ingress:
            class: nginx

# 自动签发证书
apiVersion: cert-manager.io/v1
kind: Certificate
metadata:
  name: app-tls
  namespace: production
spec:
  secretName: app-tls-secret
  issuerRef:
    name: letsencrypt-prod
    kind: ClusterIssuer
  dnsNames:
    - app.example.com
    - "*.app.example.com"
</code></pre>

<!-- ───────────── 10.8 合规与审计 ───────────── -->
<h3>10.8 合规与审计</h3>

<h4>主要合规框架</h4>
<table>
<tr><th>框架</th><th>适用行业</th><th>关注点</th><th>审计频率</th></tr>
<tr><td><strong>SOC 2</strong></td><td>SaaS / 科技</td><td>安全、可用性、隐私、处理完整性、机密性</td><td>年度</td></tr>
<tr><td><strong>ISO 27001</strong></td><td>通用</td><td>信息安全管理体系(ISMS)</td><td>3年认证 + 年度监督</td></tr>
<tr><td><strong>PCI-DSS</strong></td><td>支付行业</td><td>信用卡数据保护</td><td>年度/季度</td></tr>
<tr><td><strong>HIPAA</strong></td><td>医疗健康</td><td>患者健康信息保护</td><td>持续</td></tr>
<tr><td><strong>GDPR</strong></td><td>涉及欧盟用户</td><td>个人数据保护与隐私</td><td>持续</td></tr>
<tr><td><strong>等保 2.0</strong></td><td>中国境内</td><td>网络安全等级保护</td><td>年度</td></tr>
</table>

<h4>审计日志要求</h4>
<div class="callout">
<strong>审计日志必须回答 5W1H：</strong><br/>
<strong>Who</strong> — 谁执行了操作？<br/>
<strong>What</strong> — 做了什么操作？<br/>
<strong>When</strong> — 什么时间？<br/>
<strong>Where</strong> — 在哪个系统/资源上？<br/>
<strong>Why</strong> — 为什么（关联的请求/工单）？<br/>
<strong>How</strong> — 通过什么方式（API/Console/CLI）？
</div>

<pre><code># 云合规自动化工具
# AWS Config — 自动评估资源配置合规性
aws configservice put-config-rule --config-rule '{
  "ConfigRuleName": "s3-bucket-public-read-prohibited",
  "Source": {
    "Owner": "AWS",
    "SourceIdentifier": "S3_BUCKET_PUBLIC_READ_PROHIBITED"
  }
}'

# 开源工具: Prowler (AWS/Azure/GCP 安全审计)
prowler aws --compliance soc2
prowler aws --compliance pci_3.2.1
</code></pre>

<!-- ───────────── 10.9 渗透测试基础 ───────────── -->
<h3>10.9 渗透测试基础</h3>

<div class="diagram">
┌─────────────────────────────────────────────────────────────────┐
│              <span class="hl">渗透测试流程</span>                                      │
│                                                                 │
│  ┌────────┐   ┌────────┐   ┌────────┐   ┌────────┐            │
│  │ 1.侦察 │──▶│ 2.扫描 │──▶│ 3.利用 │──▶│ 4.报告 │            │
│  │Recon   │   │Scanning│   │Exploit │   │Report  │            │
│  └────────┘   └────────┘   └────────┘   └────────┘            │
│      │             │             │             │                │
│      ▼             ▼             ▼             ▼                │
│  收集目标信息  发现开放端口  尝试利用漏洞  编写详细报告        │
│  域名/IP/技术  服务版本识别  获取权限      风险等级评估        │
│  人员/邮箱     漏洞匹配      横向移动      修复建议            │
└─────────────────────────────────────────────────────────────────┘
</div>

<h4>常用渗透测试工具</h4>
<table>
<tr><th>工具</th><th>用途</th><th>类型</th><th>适合谁</th></tr>
<tr><td><strong>nmap</strong></td><td>端口扫描/服务发现</td><td>开源免费</td><td>所有安全人员</td></tr>
<tr><td><strong>Burp Suite</strong></td><td>Web 应用安全测试</td><td>商业(有社区版)</td><td>Web 安全专家</td></tr>
<tr><td><strong>OWASP ZAP</strong></td><td>Web 应用扫描</td><td>开源免费</td><td>开发者/DevSecOps</td></tr>
<tr><td><strong>Metasploit</strong></td><td>漏洞利用框架</td><td>开源+商业</td><td>渗透测试专家</td></tr>
<tr><td><strong>Nuclei</strong></td><td>模板化漏洞扫描</td><td>开源免费</td><td>安全工程师</td></tr>
<tr><td><strong>SQLMap</strong></td><td>SQL 注入检测</td><td>开源免费</td><td>应用安全</td></tr>
</table>

<pre><code># OWASP ZAP 集成到 CI/CD
# 在 GitHub Actions 中自动化 DAST 扫描
- name: OWASP ZAP Scan
  uses: zaproxy/action-full-scan@v0.10.0
  with:
    target: 'https://staging.example.com'
    rules_file_name: '.zap/rules.tsv'
    cmd_options: '-a'

# nmap 快速扫描示例
nmap -sV -sC -oA scan_result target.example.com
# -sV: 版本检测
# -sC: 默认脚本扫描
# -oA: 输出所有格式
</code></pre>

<div class="callout warn">
<strong>法律警告：</strong>渗透测试必须在获得书面授权的前提下进行！<br/>
未经授权的渗透测试等同于非法入侵，会承担法律责任。
</div>

<!-- ───────────── 10.10 安全事件响应 ───────────── -->
<h3>10.10 安全事件响应</h3>

<h4>事件分级</h4>
<table>
<tr><th>级别</th><th>名称</th><th>定义</th><th>响应时间</th><th>示例</th></tr>
<tr><td><span class="hl">P1</span></td><td>紧急</td><td>数据泄露/系统被入侵</td><td>&lt;15分钟</td><td>客户数据库被拖库</td></tr>
<tr><td><span class="hl2">P2</span></td><td>严重</td><td>活跃攻击/关键漏洞</td><td>&lt;1小时</td><td>发现 RCE 漏洞正被利用</td></tr>
<tr><td><span class="hl3">P3</span></td><td>中等</td><td>潜在威胁/非关键漏洞</td><td>&lt;4小时</td><td>内部系统弱密码</td></tr>
<tr><td>P4</td><td>低</td><td>安全改进建议</td><td>&lt;1工作日</td><td>日志格式不规范</td></tr>
</table>

<h4>NIST 事件响应框架</h4>
<div class="diagram">
┌─────────────────────────────────────────────────────────────────┐
│           <span class="hl">NIST 事件响应生命周期</span>                               │
│                                                                 │
│  ┌────────┐   ┌────────┐   ┌────────┐   ┌────────┐            │
│  │1.准备  │──▶│2.检测与│──▶│3.遏制  │──▶│4.根除  │            │
│  │Prepare │   │ 分析   │   │Contain │   │Eradicate│           │
│  │        │   │Detect &│   │        │   │        │            │
│  │预案制定│   │Analyze │   │止血!   │   │清除威胁│            │
│  │工具准备│   │确认事件│   │隔离系统│   │修补漏洞│            │
│  │团队培训│   │评估影响│   │保留证据│   │加固系统│            │
│  └────────┘   └────────┘   └────────┘   └────────┘            │
│                                              │                  │
│  ┌────────┐   ┌────────┐                     │                  │
│  │6.复盘  │◀──│5.恢复  │◀────────────────────┘                  │
│  │Lessons │   │Recover │                                        │
│  │Learned │   │        │                                        │
│  │        │   │恢复服务│                                        │
│  │写报告  │   │监控异常│                                        │
│  │改进流程│   │验证正常│                                        │
│  └────────┘   └────────┘                                        │
│       │                                                         │
│       └──▶ 反馈到"准备"阶段，形成闭环 ♻️                       │
└─────────────────────────────────────────────────────────────────┘
</div>

<h4>事后复盘模板</h4>
<pre><code>## 安全事件复盘报告

### 基本信息
- 事件编号: SEC-2024-042
- 严重级别: P1
- 发现时间: 2024-03-15 14:30 UTC
- 解决时间: 2024-03-15 16:45 UTC
- 影响时长: 2小时15分钟

### 影响范围
- 受影响用户数: ~5,000
- 受影响服务: 用户认证服务
- 数据泄露: 无 (已确认)

### 时间线
| 时间 | 事件 |
|------|------|
| 14:30 | WAF 告警：异常 SQL 查询 |
| 14:35 | On-Call 工程师确认告警 |
| 14:40 | 升级为 P1，启动 War Room |
| 14:50 | 定位攻击入口：/api/search |
| 15:00 | 遏制：临时禁用该端点 |
| 15:30 | 修复：部署参数化查询补丁 |
| 16:00 | 恢复端点服务 |
| 16:45 | 确认无数据泄露，降级关闭 |

### 根因分析
新接口未使用 ORM，直接拼接 SQL 查询，
代码审查时未发现该安全问题。

### 改进措施
1. [已完成] 全量扫描相似代码模式
2. [进行中] 上线 SAST 扫描到 CI 流水线
3. [计划中] 安全编码培训（全体开发者）
4. [计划中] 建立安全 Champion 制度
</code></pre>
""").strip()

# ═══════════════════════════════════════════════════════════════
#  SRE HTML
# ═══════════════════════════════════════════════════════════════
sre_html = textwrap.dedent(r"""
<!-- ═══════════════════════════════════════════ 第十一篇：SRE ═══════════════════════════════════════════ -->

<!-- ───────────── 11.1 SRE 的定义 ───────────── -->
<h3>11.1 SRE 的定义</h3>

<div class="callout">
<em>"SRE is what happens when you ask a software engineer to design an operations team."</em><br/>
— Ben Treynor Sloss, Google VP Engineering (SRE 创始人)
</div>

<div class="diagram">
┌─────────────────────────────────────────────────────────────────┐
│              <span class="hl">SRE vs DevOps 关系</span>                                 │
│                                                                 │
│         DevOps                          SRE                     │
│    ┌──────────────┐             ┌──────────────┐               │
│    │              │             │              │               │
│    │  文化与理念  │             │  具体实践    │               │
│    │  (What)      │             │  (How)       │               │
│    │              │             │              │               │
│    │  • 打破壁垒  │    class    │  • SLO/SLI   │               │
│    │  • 自动化    │◀══ implements ══▶• 错误预算 │               │
│    │  • 持续改进  │             │  • Toil 消除 │               │
│    │  • 共享责任  │             │  • 事故管理  │               │
│    │              │             │              │               │
│    └──────────────┘             └──────────────┘               │
│                                                                 │
│    DevOps 是接口(interface)，SRE 是实现类(class)               │
└─────────────────────────────────────────────────────────────────┘
</div>

<h4>SRE 的核心原则</h4>
<table>
<tr><th>原则</th><th>含义</th><th>实践</th></tr>
<tr><td><strong>拥抱风险</strong></td><td>100% 可靠性是错误的目标</td><td>设定合理的 SLO，允许一定失败</td></tr>
<tr><td><strong>SLO 驱动</strong></td><td>用数据而非感觉做决策</td><td>SLI → SLO → 错误预算 → 行动</td></tr>
<tr><td><strong>消除 Toil</strong></td><td>手动、重复的运维工作是毒药</td><td>自动化一切可自动化的</td></tr>
<tr><td><strong>监控至上</strong></td><td>你无法改善你无法测量的东西</td><td>完善的可观测性体系</td></tr>
<tr><td><strong>简单至上</strong></td><td>复杂性是可靠性的天敌</td><td>减少不必要的复杂度</td></tr>
<tr><td><strong>工程化方法</strong></td><td>用软件工程方法解决运维问题</td><td>50% 时间做工程，50% 做运维</td></tr>
</table>

<!-- ───────────── 11.2 可靠性工程 ───────────── -->
<h3>11.2 可靠性工程 — SLO 与错误预算</h3>

<h4>SLI → SLO → SLA 的关系</h4>
<div class="diagram">
┌─────────────────────────────────────────────────────────────────┐
│                                                                 │
│   <span class="hl">SLI</span> (Service Level Indicator) — 服务水平指标                 │
│   "我们实际测量的值"                                            │
│   例: 请求成功率 = 成功请求数 / 总请求数                        │
│                         │                                       │
│                         ▼                                       │
│   <span class="hl2">SLO</span> (Service Level Objective) — 服务水平目标                │
│   "我们承诺的内部目标"                                          │
│   例: 99.9% 的请求在 200ms 内成功返回                           │
│                         │                                       │
│                         ▼                                       │
│   <span class="hl3">SLA</span> (Service Level Agreement) — 服务水平协议                │
│   "写进合同的承诺（违反有赔偿）"                                │
│   例: 可用性 &lt; 99.9% → 赔偿月费 10%                            │
│                                                                 │
│   ⚠️ SLO 应该比 SLA 严格！SLO = 99.95% → SLA = 99.9%          │
└─────────────────────────────────────────────────────────────────┘
</div>

<h4>错误预算</h4>
<div class="diagram">
┌─────────────────────────────────────────────────────────────────┐
│               <span class="hl">错误预算概念</span>                                      │
│                                                                 │
│   SLO = 99.9% 可用性                                           │
│   错误预算 = 100% - 99.9% = <span class="hl2">0.1%</span>                              │
│                                                                 │
│   每月允许停机时间:                                              │
│   ┌─────────────────────────────────────────────┐              │
│   │ SLO       │ 错误预算/月   │ 错误预算/年     │              │
│   │ 99%       │ 7.2 小时      │ 3.65 天         │              │
│   │ 99.9%     │ 43.2 分钟     │ 8.76 小时       │              │
│   │ 99.95%    │ 21.6 分钟     │ 4.38 小时       │              │
│   │ 99.99%    │ 4.3 分钟      │ 52.6 分钟       │              │
│   │ 99.999%   │ 26 秒         │ 5.26 分钟       │              │
│   └─────────────────────────────────────────────┘              │
│                                                                 │
│   错误预算充足 → 鼓励创新，快速发布 🚀                         │
│   错误预算耗尽 → 冻结变更，专注稳定性 🛑                       │
└─────────────────────────────────────────────────────────────────┘
</div>

<h4>风险管理矩阵</h4>
<table>
<tr><th></th><th>低影响</th><th>中影响</th><th>高影响</th></tr>
<tr><td><strong>高概率</strong></td><td>中风险 — 自动化处理</td><td><span class="hl2">高风险 — 优先修复</span></td><td><span class="hl">极高风险 — 立即行动!</span></td></tr>
<tr><td><strong>中概率</strong></td><td>低风险 — 监控</td><td>中风险 — 排期修复</td><td><span class="hl2">高风险 — 尽快修复</span></td></tr>
<tr><td><strong>低概率</strong></td><td>极低风险 — 接受</td><td>低风险 — 记录</td><td>中风险 — 制定预案</td></tr>
</table>

<!-- ───────────── 11.3 容量规划 ───────────── -->
<h3>11.3 容量规划</h3>

<h4>负载测试工具对比</h4>
<table>
<tr><th>工具</th><th>脚本语言</th><th>协议支持</th><th>分布式</th><th>适用场景</th></tr>
<tr><td><strong>k6</strong></td><td>JavaScript</td><td>HTTP/WS/gRPC</td><td>✅ (k6 Cloud)</td><td>开发者友好，CI/CD 集成</td></tr>
<tr><td><strong>Locust</strong></td><td>Python</td><td>HTTP(可扩展)</td><td>✅ (内置)</td><td>Python 团队，灵活场景</td></tr>
<tr><td><strong>JMeter</strong></td><td>GUI/XML</td><td>多协议</td><td>✅ (手动)</td><td>传统企业，复杂协议</td></tr>
<tr><td><strong>Gatling</strong></td><td>Scala/Java</td><td>HTTP/WS</td><td>✅ (Enterprise)</td><td>高性能，漂亮报告</td></tr>
<tr><td><strong>wrk/wrk2</strong></td><td>Lua</td><td>HTTP</td><td>❌</td><td>快速基准测试</td></tr>
</table>

<pre><code>// k6 负载测试脚本示例
import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  stages: [
    { duration: '2m', target: 100 },   // 2分钟内 ramp-up 到 100 并发
    { duration: '5m', target: 100 },   // 保持 100 并发 5 分钟
    { duration: '2m', target: 200 },   // 提升到 200 并发
    { duration: '5m', target: 200 },   // 保持 200 并发
    { duration: '2m', target: 0 },     // ramp-down
  ],
  thresholds: {
    http_req_duration: ['p(95)<200'],  // 95% 请求 < 200ms
    http_req_failed: ['rate<0.01'],    // 失败率 < 1%
  },
};

export default function () {
  const res = http.get('https://api.example.com/products');
  check(res, {
    'status is 200': (r) => r.status === 200,
    'response time < 200ms': (r) => r.timings.duration < 200,
  });
  sleep(1);
}
</code></pre>

<h4>成本 vs 可靠性权衡</h4>
<div class="diagram">
┌─────────────────────────────────────────────────────────────────┐
│           <span class="hl3">成本 vs 可靠性 权衡曲线</span>                             │
│                                                                 │
│   成本 💰│                                                      │
│          │                                           ╱          │
│          │                                        ╱             │
│          │                                     ╱  ← 99.999%    │
│          │                                  ╱     指数级增长!   │
│          │                            ╱╱╱                       │
│          │                      ╱╱╱   ← 99.99%                 │
│          │               ╱╱╱                                    │
│          │         ╱╱╱   ← 99.9% (大多数服务的甜蜜点)          │
│          │   ╱╱╱                                                │
│          │╱╱╱                                                   │
│          └──────────────────────────────────────── 可靠性 →     │
│                                                                 │
│   ⚠️ 从 99.9% 到 99.99%，成本可能翻 10 倍！                    │
│   核心问题：你的业务真的需要 99.99% 吗？                        │
└─────────────────────────────────────────────────────────────────┘
</div>

<!-- ───────────── 11.4 事故管理 ───────────── -->
<h3>11.4 事故管理</h3>

<h4>事故等级定义</h4>
<table>
<tr><th>级别</th><th>定义</th><th>影响</th><th>响应</th><th>通知范围</th></tr>
<tr><td><span class="hl">SEV1</span></td><td>全面中断</td><td>所有用户受影响</td><td>All-hands, War Room</td><td>CTO + 全团队</td></tr>
<tr><td><span class="hl2">SEV2</span></td><td>严重降级</td><td>大量用户/核心功能</td><td>On-Call + 升级</td><td>技术管理层</td></tr>
<tr><td><span class="hl3">SEV3</span></td><td>部分降级</td><td>部分用户/非核心功能</td><td>On-Call 处理</td><td>团队内部</td></tr>
<tr><td>SEV4</td><td>轻微问题</td><td>极少用户/可绕过</td><td>工作时间处理</td><td>记录即可</td></tr>
</table>

<h4>事故响应流程</h4>
<div class="diagram">
┌─────────────────────────────────────────────────────────────────┐
│             <span class="hl">事故响应流程</span>                                       │
│                                                                 │
│  ┌────────┐   ┌────────┐   ┌────────┐   ┌────────┐   ┌──────┐│
│  │1.发现  │──▶│2.通知  │──▶│3.止血  │──▶│4.修复  │──▶│5.复盘││
│  │Detect  │   │Notify  │   │Mitigate│   │ Fix    │   │Review││
│  └────────┘   └────────┘   └────────┘   └────────┘   └──────┘│
│      │             │             │             │           │    │
│      ▼             ▼             ▼             ▼           ▼    │
│   监控告警     升级通知      回滚/限流     根本修复    Blameless│
│   用户反馈     War Room     降级/切换     验证测试     Postmortem│
│   人工发现     角色分配     保留现场      灰度发布     改进跟踪 │
│                                                                 │
│  ┌──────────────────────────────────────────────────────┐      │
│  │        <span class="hl2">Incident Commander (IC) 角色</span>                 │      │
│  │                                                      │      │
│  │  📋 IC (事故指挥官):                                 │      │
│  │     • 统一协调，做最终决策                           │      │
│  │     • 分配任务，推动进展                             │      │
│  │     • 对外沟通的唯一出口                             │      │
│  │                                                      │      │
│  │  🔧 Ops Lead: 执行技术操作                           │      │
│  │  📢 Comms Lead: 对内/对外沟通                        │      │
│  │  📝 Scribe: 记录时间线和操作                         │      │
│  └──────────────────────────────────────────────────────┘      │
└─────────────────────────────────────────────────────────────────┘
</div>

<div class="callout tip">
<strong>止血第一！</strong>先恢复服务，再找根因。<br/>
不确定原因？先回滚！回滚是最快的恢复手段。<br/>
<code>kubectl rollout undo deployment/app</code> — 你的好朋友。
</div>

<!-- ───────────── 11.5 事后复盘 ───────────── -->
<h3>11.5 事后复盘 — Blameless Postmortem</h3>

<div class="callout">
<strong>Blameless（无指责）原则：</strong><br/>
我们不问"谁搞砸了？"，我们问"系统哪里可以改进让同样的错误不再发生？"<br/><br/>
<em>"人是系统的一部分。人犯错是必然的，我们要设计能容错的系统。"</em>
</div>

<h4>5 Whys 方法</h4>
<div class="diagram">
┌─────────────────────────────────────────────────────────────────┐
│              <span class="hl2">5 Whys 分析示例</span>                                   │
│                                                                 │
│   问题：网站宕机了 30 分钟                                      │
│                                                                 │
│   Why 1: 为什么宕机？                                           │
│   → 数据库连接池耗尽                                            │
│                                                                 │
│   Why 2: 为什么连接池耗尽？                                     │
│   → 慢查询占满了所有连接                                        │
│                                                                 │
│   Why 3: 为什么有慢查询？                                       │
│   → 新功能缺少数据库索引                                        │
│                                                                 │
│   Why 4: 为什么上线前没发现？                                   │
│   → 测试环境数据量小，没触发慢查询                              │
│                                                                 │
│   Why 5: 为什么测试环境数据量小？                               │
│   → 没有生产级的性能测试环境 ← <span class="hl3">根因!</span>                       │
│                                                                 │
│   改进: 建立生产级性能测试环境 + 新增 SQL Review 流程           │
└─────────────────────────────────────────────────────────────────┘
</div>

<h4>复盘模板</h4>
<pre><code>## 事故复盘报告

### 概要
- 事故编号: INC-2024-087
- 日期: 2024-03-20
- 严重等级: SEV2
- IC: 张工
- 影响: 支付服务不可用 45 分钟，影响约 2,000 笔交易

### 影响
- 用户影响: ~12,000 活跃用户收到错误页面
- 收入影响: 预估损失 ¥150,000
- SLO 影响: 可用性 SLO 从 99.97% 降至 99.91%

### 时间线 (所有时间为 UTC+8)
| 时间  | 事件                                    |
|-------|----------------------------------------|
| 14:05 | 监控告警: 支付 API 错误率突增至 40%     |
| 14:08 | On-Call 确认告警，开始排查              |
| 14:15 | 升级为 SEV2，通知 IC                    |
| 14:20 | 定位: 上游支付网关超时                  |
| 14:30 | 联系网关供应商，确认对方故障            |
| 14:35 | 止血: 启用备用支付通道                  |
| 14:50 | 备用通道接管，服务恢复                  |
| 15:30 | 主通道恢复，切回主通道                  |

### 根因
支付网关供应商基础设施故障，导致 API 超时。
我方系统未正确实现故障转移逻辑，备用通道需手动切换。

### 改进措施
| 措施 | 优先级 | 负责人 | 截止日期 |
|------|--------|--------|----------|
| 实现自动故障转移到备用支付通道 | P0 | 李工 | 2024-04-03 |
| 添加支付网关健康检查探针 | P0 | 王工 | 2024-03-27 |
| 建立支付降级方案文档 | P1 | 张工 | 2024-04-10 |
| 与供应商协商 SLA 和赔偿 | P1 | 陈经理 | 2024-04-15 |
</code></pre>

<!-- ───────────── 11.6 变更管理 ───────────── -->
<h3>11.6 变更管理</h3>

<div class="callout warn">
<strong>变更是事故的首要原因！</strong><br/>
Google 统计：约 70% 的生产事故由变更引起。<br/>
控制好变更 = 减少大部分事故。
</div>

<div class="diagram">
┌─────────────────────────────────────────────────────────────────┐
│              <span class="hl">安全变更策略</span>                                      │
│                                                                 │
│   ┌────────────────────────────────────────────────────────┐   │
│   │                    变更分级                             │   │
│   │                                                        │   │
│   │  🟢 低风险: 配置更新、文案修改                         │   │
│   │     → 自动审批，直接部署                               │   │
│   │                                                        │   │
│   │  🟡 中风险: 新功能、依赖升级                           │   │
│   │     → Peer Review + 灰度发布                           │   │
│   │                                                        │   │
│   │  🔴 高风险: 数据库迁移、架构变更、安全相关             │   │
│   │     → 变更委员会审批 + 变更窗口 + 回滚计划             │   │
│   └────────────────────────────────────────────────────────┘   │
│                                                                 │
│   ┌────────────────────────────────────────────────────────┐   │
│   │                    灰度发布策略                         │   │
│   │                                                        │   │
│   │  1% ──▶ 5% ──▶ 25% ──▶ 50% ──▶ 100%                  │   │
│   │  │       │       │        │                            │   │
│   │  └──观察──┴──观察──┴──观察──┘                           │   │
│   │          指标异常? → 自动回滚!                          │   │
│   └────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
</div>

<h4>Feature Flag (功能开关)</h4>
<pre><code># LaunchDarkly / Unleash / 自研 Feature Flag
# 将部署和发布解耦

# Python 伪代码示例
from feature_flags import client

def process_payment(order):
    if client.variation("new-payment-flow", user, default=False):
        # 新支付流程（只对部分用户开启）
        return new_payment_processor(order)
    else:
        # 旧支付流程
        return legacy_payment_processor(order)

# Feature Flag 的好处:
# 1. 部署 ≠ 发布（代码已部署但功能未开启）
# 2. 快速回滚（关闭开关即可，无需重新部署）
# 3. A/B 测试（按用户分组开启不同功能）
# 4. 渐进式发布（逐步扩大开启比例）
</code></pre>

<!-- ───────────── 11.7 On-Call 轮值 ───────────── -->
<h3>11.7 On-Call 轮值</h3>

<h4>排班策略</h4>
<div class="diagram">
┌─────────────────────────────────────────────────────────────────┐
│           <span class="hl2">Follow-the-Sun 排班</span>                                 │
│                                                                 │
│   时区        00  04  08  12  16  20  24                       │
│              ┌───┬───┬───┬───┬───┬───┐                         │
│   🇨🇳 北京   │   │   │███████████│   │  ← 08:00-20:00        │
│              └───┴───┴───┴───┴───┴───┘                         │
│              ┌───┬───┬───┬───┬───┬───┐                         │
│   🇩🇪 柏林   │   │███████████│   │   │  ← 15:00-03:00(+1)    │
│              └───┴───┴───┴───┴───┴───┘    (北京时间)           │
│              ┌───┬───┬───┬───┬───┬───┐                         │
│   🇺🇸 旧金山 │███████│   │   │   │███│  ← 00:00-10:00        │
│              └───┴───┴───┴───┴───┴───┘    (北京时间)           │
│                                                                 │
│   优势: 没有人需要在深夜 On-Call！                              │
└─────────────────────────────────────────────────────────────────┘
</div>

<h4>升级策略</h4>
<div class="diagram">
┌─────────────────────────────────────────────────────────────────┐
│              <span class="hl3">告警升级链</span>                                        │
│                                                                 │
│   告警触发 ──▶ 0min: 通知 On-Call 一线                         │
│                │                                                │
│                ├─ 15min 未响应 ──▶ 通知 On-Call 二线(备份)      │
│                │                                                │
│                ├─ 30min 未响应 ──▶ 通知 Tech Lead              │
│                │                                                │
│                └─ 60min 未响应 ──▶ 通知 Engineering Manager     │
│                                                                 │
│   SEV1 事故:                                                    │
│   直接同时通知 On-Call + Tech Lead + EM                         │
└─────────────────────────────────────────────────────────────────┘
</div>

<h4>减少 Alert Fatigue (告警疲劳)</h4>
<div class="callout tip">
<strong>On-Call 心理健康同样重要！</strong><br/>
<br/>
<strong>告警疲劳的症状：</strong>On-Call 收到太多无意义告警，开始忽略所有告警（包括真正的问题）。<br/><br/>
<strong>对策：</strong><br/>
1. <strong>每个告警必须可操作</strong> — 收到告警后必须有明确的处理步骤<br/>
2. <strong>定期清理告警</strong> — 每月回顾，删除无效告警<br/>
3. <strong>设置合理阈值</strong> — 避免阈值过于敏感<br/>
4. <strong>告警去重和聚合</strong> — 同一问题不要发 100 条告警<br/>
5. <strong>On-Call 补偿</strong> — 轮值津贴、调休<br/>
6. <strong>On-Call 指标追踪</strong> — 每周告警数、夜间唤醒次数
</div>

<!-- ───────────── 11.8 自动化运维 ───────────── -->
<h3>11.8 自动化运维 — 消除 Toil</h3>

<h4>什么是 Toil？</h4>
<div class="callout">
<strong>Toil 的定义 (Google SRE)：</strong><br/>
手动的、重复的、可自动化的、战术性的、没有持久价值的、随服务增长线性增长的运维工作。<br/><br/>
<strong>Toil 的例子：</strong>手动扩容、手动重启服务、手动审批常规变更、手动创建用户账号<br/>
<strong>非 Toil 的例子：</strong>写自动化脚本、设计架构、编写 Runbook、培训团队
</div>

<div class="diagram">
┌─────────────────────────────────────────────────────────────────┐
│           <span class="hl">Toil 度量与目标</span>                                     │
│                                                                 │
│   Google 的建议:                                                │
│   ┌──────────────────────────────────────────┐                 │
│   │                                          │                 │
│   │   SRE 的时间分配                         │                 │
│   │                                          │                 │
│   │   ████████████████████░░░░░░░░░░        │                 │
│   │   ◀── 50% 工程 ──▶◀── 50% 运维 ──▶      │                 │
│   │                                          │                 │
│   │   如果 Toil > 50%，说明需要：            │                 │
│   │   • 增加自动化投入                       │                 │
│   │   • 重新评估服务架构                     │                 │
│   │   • 考虑增加团队人数                     │                 │
│   └──────────────────────────────────────────┘                 │
└─────────────────────────────────────────────────────────────────┘
</div>

<h4>Runbook 模板</h4>
<pre><code>## Runbook: API 服务 5xx 错误率过高

### 告警条件
- 5xx 错误率 > 5% 持续 5 分钟

### 影响评估
- [ ] 确认影响范围（哪些 API 端点）
- [ ] 确认影响用户量

### 排查步骤
1. 查看 Grafana 仪表板: https://grafana.internal/d/api-overview
2. 检查最近是否有部署:
   ```
   kubectl rollout history deployment/api-server -n production
   ```
3. 查看 Pod 状态:
   ```
   kubectl get pods -n production -l app=api-server
   ```
4. 查看最近日志:
   ```
   kubectl logs -n production -l app=api-server --tail=100 --since=10m
   ```

### 恢复操作
- 如果是最近部署导致 → 回滚:
  ```
  kubectl rollout undo deployment/api-server -n production
  ```
- 如果是资源不足 → 扩容:
  ```
  kubectl scale deployment/api-server -n production --replicas=10
  ```
- 如果是下游依赖故障 → 启用降级:
  ```
  curl -X POST https://api.internal/admin/circuit-breaker/enable
  ```

### 升级标准
- 15 分钟内无法恢复 → 升级为 SEV2
</code></pre>

<h4>ChatOps — 用聊天驱动运维</h4>
<pre><code># Slack Bot 自动化运维示例
# /incident create "支付服务异常" severity=SEV2

@bot deploy api-server v2.3.1 to staging
  → ✅ 已触发部署 api-server:v2.3.1 到 staging 环境
  → 🔗 Pipeline: https://ci.internal/builds/4521

@bot scale api-server replicas=5
  → ✅ api-server 已扩容到 5 副本

@bot rollback api-server
  → ✅ api-server 已回滚到上一版本 v2.3.0
  → 当前 Pod 状态: 5/5 Running
</code></pre>

<h4>Self-healing 自动修复</h4>
<pre><code># Kubernetes 自愈机制
# 1. Liveness Probe — 自动重启不健康的 Pod
livenessProbe:
  httpGet:
    path: /healthz
    port: 8080
  initialDelaySeconds: 10
  periodSeconds: 5
  failureThreshold: 3    # 连续 3 次失败 → 重启

# 2. HPA — 自动扩缩容
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: api-server
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: api-server
  minReplicas: 3
  maxReplicas: 20
  metrics:
    - type: Resource
      resource:
        name: cpu
        target:
          type: Utilization
          averageUtilization: 70

# 3. PDB — 确保滚动更新时最少可用 Pod 数
apiVersion: policy/v1
kind: PodDisruptionBudget
metadata:
  name: api-server-pdb
spec:
  minAvailable: 2
  selector:
    matchLabels:
      app: api-server
</code></pre>

<!-- ───────────── 11.9 混沌工程实战 ───────────── -->
<h3>11.9 混沌工程实战</h3>

<div class="callout">
<em>"混沌工程是在分布式系统上进行实验的学科，<br/>
目的是建立对系统抵御生产环境中失控条件的能力的信心。"</em><br/>
— Principles of Chaos Engineering
</div>

<div class="diagram">
┌─────────────────────────────────────────────────────────────────┐
│           <span class="hl">混沌工程实验流程</span>                                    │
│                                                                 │
│  ┌────────────┐   ┌────────────┐   ┌────────────┐             │
│  │ 1.定义稳态 │──▶│ 2.提出假设 │──▶│ 3.设计实验 │             │
│  │            │   │            │   │            │             │
│  │ "正常状态  │   │ "注入故障  │   │ 爆炸半径   │             │
│  │  下系统的  │   │  后，系统  │   │ 回滚方案   │             │
│  │  关键指标" │   │  仍然正常" │   │ 监控计划   │             │
│  └────────────┘   └────────────┘   └────────────┘             │
│                                          │                      │
│  ┌────────────┐   ┌────────────┐         │                      │
│  │ 5.改进系统 │◀──│ 4.执行观察 │◀────────┘                      │
│  │            │   │            │                                │
│  │ 修复发现的 │   │ 注入故障   │                                │
│  │ 弱点并验证 │   │ 记录行为   │                                │
│  └────────────┘   └────────────┘                                │
│                                                                 │
│  如果假设成立 → 增强信心 ✅                                     │
│  如果假设不成立 → 发现弱点，在用户发现前修复 🔧                │
└─────────────────────────────────────────────────────────────────┘
</div>

<h4>常见混沌实验</h4>
<table>
<tr><th>实验类型</th><th>注入方式</th><th>验证目标</th></tr>
<tr><td>Pod 杀死</td><td>随机删除 Pod</td><td>K8s 自动恢复，服务无中断</td></tr>
<tr><td>网络延迟</td><td>注入 100-500ms 延迟</td><td>超时设置合理，降级生效</td></tr>
<tr><td>网络分区</td><td>切断服务间通信</td><td>Circuit Breaker 生效</td></tr>
<tr><td>CPU/内存压力</td><td>消耗资源到 90%+</td><td>自动扩容，告警触发</td></tr>
<tr><td>磁盘填满</td><td>填满磁盘空间</td><td>日志轮转，告警触发</td></tr>
<tr><td>DNS 故障</td><td>DNS 解析失败</td><td>缓存生效，重试机制</td></tr>
<tr><td>AZ 故障</td><td>模拟整个可用区故障</td><td>多 AZ 部署，自动切换</td></tr>
</table>

<h4>LitmusChaos 实验示例</h4>
<pre><code># LitmusChaos — CNCF 孵化项目
# 安装
helm install litmus litmuschaos/litmus \
  --namespace litmus --create-namespace

# 混沌实验: 随机杀 Pod
apiVersion: litmuschaos.io/v1alpha1
kind: ChaosEngine
metadata:
  name: api-chaos
  namespace: production
spec:
  appinfo:
    appns: 'production'
    applabel: 'app=api-server'
    appkind: 'deployment'
  chaosServiceAccount: litmus-admin
  experiments:
    - name: pod-delete
      spec:
        components:
          env:
            - name: TOTAL_CHAOS_DURATION
              value: '30'        # 持续 30 秒
            - name: CHAOS_INTERVAL
              value: '10'        # 每 10 秒杀一个 Pod
            - name: FORCE
              value: 'false'
        probe:
          - name: "check-api-health"
            type: "httpProbe"
            httpProbe/inputs:
              url: "http://api-server.production:8080/healthz"
              method:
                get:
                  criteria: "=="
                  responseCode: "200"
            mode: "Continuous"
            runProperties:
              probeTimeout: 5
              interval: 2
              retry: 1
</code></pre>

<div class="callout warn">
<strong>混沌工程安全守则：</strong><br/>
1. <strong>从小开始</strong> — 先在测试环境验证，再到预发布，最后才是生产<br/>
2. <strong>控制爆炸半径</strong> — 限定影响范围，不要搞瘫全局<br/>
3. <strong>准备好回滚</strong> — 随时可以停止实验<br/>
4. <strong>工作时间执行</strong> — 确保有足够人员应对意外<br/>
5. <strong>获得管理层支持</strong> — 混沌工程需要组织文化的支持
</div>

<!-- ───────────── 11.10 平台工程 ───────────── -->
<h3>11.10 平台工程 — Internal Developer Platform</h3>

<div class="diagram">
┌─────────────────────────────────────────────────────────────────┐
│         <span class="hl3">Internal Developer Platform (IDP) 架构</span>                │
│                                                                 │
│   开发者                                                        │
│   ┌──────────────────────────────────────────┐                 │
│   │          🖥️ 开发者门户 (Backstage)       │                 │
│   │  ┌──────┐ ┌──────┐ ┌──────┐ ┌────────┐  │                 │
│   │  │创建  │ │查看  │ │文档  │ │API     │  │                 │
│   │  │服务  │ │状态  │ │中心  │ │目录    │  │                 │
│   │  └──────┘ └──────┘ └──────┘ └────────┘  │                 │
│   └──────────────────┬───────────────────────┘                 │
│                      │ Self-Service API                         │
│   ┌──────────────────┴───────────────────────┐                 │
│   │          ⚙️ 平台层 (Platform)             │                 │
│   │  ┌──────┐ ┌──────┐ ┌──────┐ ┌────────┐  │                 │
│   │  │CI/CD │ │基础  │ │监控  │ │安全    │  │                 │
│   │  │流水线│ │设施  │ │告警  │ │合规    │  │                 │
│   │  │模板  │ │即代码│ │模板  │ │策略    │  │                 │
│   │  └──────┘ └──────┘ └──────┘ └────────┘  │                 │
│   └──────────────────┬───────────────────────┘                 │
│                      │                                          │
│   ┌──────────────────┴───────────────────────┐                 │
│   │          🏗️ 基础设施层                     │                 │
│   │  ┌────┐ ┌────┐ ┌─────┐ ┌──────┐         │                 │
│   │  │ K8s│ │ DB │ │Cache│ │ MQ   │ ...     │                 │
│   │  └────┘ └────┘ └─────┘ └──────┘         │                 │
│   └──────────────────────────────────────────┘                 │
└─────────────────────────────────────────────────────────────────┘
</div>

<h4>Backstage — Spotify 开源的开发者门户</h4>
<div class="callout tip">
<strong>Backstage 核心功能：</strong><br/>
<strong>Software Catalog</strong> — 所有微服务/组件/API 的统一目录<br/>
<strong>Software Templates</strong> — 标准化创建新服务（Golden Path）<br/>
<strong>TechDocs</strong> — 文档即代码，统一技术文档<br/>
<strong>Plugins</strong> — 可扩展插件系统，集成 CI/CD、监控、云服务等
</div>

<h4>Golden Path (黄金路径)</h4>
<pre><code># Backstage Software Template 示例
# 开发者只需填写几个参数，即可创建标准化的微服务

apiVersion: scaffolder.backstage.io/v1beta3
kind: Template
metadata:
  name: microservice-template
  title: 标准微服务模板
  description: 创建一个包含 CI/CD、监控、日志的标准微服务
spec:
  owner: platform-team
  type: service
  parameters:
    - title: 服务信息
      required: [name, owner]
      properties:
        name:
          title: 服务名称
          type: string
        owner:
          title: 所属团队
          type: string
          ui:field: OwnerPicker
        language:
          title: 编程语言
          type: string
          enum: [go, python, java, nodejs]
          default: go
  steps:
    - id: fetch-template
      name: 生成代码
      action: fetch:template
      input:
        url: ./skeleton
    - id: create-repo
      name: 创建 Git 仓库
      action: publish:github
    - id: create-pipeline
      name: 创建 CI/CD 流水线
      action: github:actions:dispatch
    - id: register-catalog
      name: 注册到服务目录
      action: catalog:register

# 开发者体验:
# 1. 打开 Backstage 门户
# 2. 选择"创建新服务"
# 3. 填写名称和团队
# 4. 点击"创建" → 自动完成:
#    ✅ 代码仓库 (含标准目录结构)
#    ✅ CI/CD 流水线
#    ✅ Kubernetes 部署配置
#    ✅ 监控仪表板
#    ✅ 日志收集配置
#    ✅ 服务注册到目录
</code></pre>

<!-- ───────────── 11.11 DevOps 成熟度模型 ───────────── -->
<h3>11.11 DevOps 成熟度模型 — 持续改进</h3>

<h4>五级成熟度</h4>
<table>
<tr><th>级别</th><th>名称</th><th>特征</th><th>关键实践</th></tr>
<tr><td><strong>L1</strong></td><td>初始级</td><td>手动操作为主，流程混乱，救火式运维</td><td>版本控制、基本 CI</td></tr>
<tr><td><strong>L2</strong></td><td>可重复级</td><td>基本自动化，有流程但不一致</td><td>CI/CD 流水线、IaC 起步</td></tr>
<tr><td><strong>L3</strong></td><td>已定义级</td><td>标准化流程，团队间一致性</td><td>容器化、监控体系、GitOps</td></tr>
<tr><td><strong>L4</strong></td><td>已管理级</td><td>量化管理，数据驱动决策</td><td>SLO/SLI、错误预算、混沌工程</td></tr>
<tr><td><strong>L5</strong></td><td>持续优化级</td><td>持续创新，引领行业</td><td>平台工程、AI 赋能、自治系统</td></tr>
</table>

<div class="diagram">
┌─────────────────────────────────────────────────────────────────┐
│           <span class="hl">DevOps 成熟度进阶之路</span>                               │
│                                                                 │
│   L5 持续优化 ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓                │
│              平台工程 | AI Ops | 自治系统                       │
│                                                                 │
│   L4 已管理  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓                        │
│              SLO 驱动 | 混沌工程 | 全面可观测                   │
│                                                                 │
│   L3 已定义  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓                               │
│              容器/K8s | GitOps | 标准化                         │
│                                                                 │
│   L2 可重复  ▓▓▓▓▓▓▓▓▓▓▓▓                                     │
│              CI/CD | IaC | 基本监控                             │
│                                                                 │
│   L1 初始    ▓▓▓▓▓▓                                            │
│              手动部署 | 版本控制 | 救火运维                     │
│                                                                 │
│   🎯 大多数团队在 L2-L3 之间                                    │
│   不必追求 L5，适合自己的才是最好的！                           │
└─────────────────────────────────────────────────────────────────┘
</div>

<h4>DORA 四大关键指标</h4>
<div class="callout">
<strong>DORA (DevOps Research and Assessment)</strong> 四大指标是衡量 DevOps 效能的黄金标准：
</div>

<table>
<tr><th>指标</th><th>精英团队</th><th>高效团队</th><th>中等团队</th><th>低效团队</th></tr>
<tr><td><strong>部署频率</strong></td><td>按需(每天多次)</td><td>每天~每周</td><td>每月~每季度</td><td>每半年+</td></tr>
<tr><td><strong>变更前置时间</strong></td><td>&lt;1小时</td><td>1天~1周</td><td>1周~1月</td><td>1月~半年</td></tr>
<tr><td><strong>变更失败率</strong></td><td>0-15%</td><td>16-30%</td><td>16-30%</td><td>46-60%</td></tr>
<tr><td><strong>恢复时间</strong></td><td>&lt;1小时</td><td>&lt;1天</td><td>1天~1周</td><td>半年+</td></tr>
</table>

<h4>持续改进文化</h4>
<div class="diagram">
┌─────────────────────────────────────────────────────────────────┐
│           <span class="hl2">持续改进飞轮</span>                                       │
│                                                                 │
│                    ┌──────────┐                                 │
│               ┌───▶│  度量    │───┐                             │
│               │    │ Measure  │   │                             │
│               │    └──────────┘   │                             │
│       ┌───────┴──┐            ┌───▼──────┐                     │
│       │  改进    │            │  分析    │                     │
│       │ Improve  │            │ Analyze  │                     │
│       └───────┬──┘            └───┬──────┘                     │
│               │    ┌──────────┐   │                             │
│               └───◀│  实施    │◀──┘                             │
│                    │ Implement│                                 │
│                    └──────────┘                                 │
│                                                                 │
│   🔑 关键原则:                                                  │
│   • 小步快跑，不要试图一步到位                                  │
│   • 数据说话，不要凭感觉决策                                    │
│   • 全员参与，不是某个人的事                                    │
│   • 庆祝进步，不要只盯着差距                                    │
│   • 分享经验，让整个组织受益                                    │
└─────────────────────────────────────────────────────────────────┘
</div>

<div class="callout">
<strong>写在最后：</strong><br/><br/>
DevOps 不是终点，而是一种持续进化的旅程。<br/>
从版本控制到 CI/CD，从容器化到 Kubernetes，从监控到可观测性，<br/>
从安全左移到混沌工程，从手动运维到平台工程……<br/><br/>
每一步都在让我们构建更可靠、更安全、更高效的软件系统。<br/><br/>
<strong>记住：工具会变，但理念长存。</strong><br/>
自动化一切、持续改进、拥抱变化、共享责任 — 这些原则将伴随你的整个职业生涯。<br/><br/>
<em>"The only constant in technology is change."</em> 🚀
</div>
""").strip()

# ═══════════════════════════════════════════════════════════════
#  Quizzes
# ═══════════════════════════════════════════════════════════════
security_quiz = [
    {
        "q": "DevSecOps 中'安全左移'的含义是？",
        "opts": [
            "把安全团队的工位搬到办公室左边",
            "在开发生命周期的更早阶段融入安全实践",
            "优先修复左侧代码模块的漏洞",
            "只在开发阶段做安全测试，部署后不管"
        ],
        "ans": 1,
        "explain": "'安全左移'是指将安全活动从传统的部署后阶段提前到需求、设计和编码阶段，越早发现安全问题修复成本越低。在开发生命周期时间线上，早期在'左边'，因此叫'左移'。"
    },
    {
        "q": "OWASP Top 10 (2021) 中排名第一的安全风险是？",
        "opts": [
            "注入攻击 (Injection)",
            "访问控制失效 (Broken Access Control)",
            "跨站脚本 (XSS)",
            "加密失败 (Cryptographic Failures)"
        ],
        "ans": 1,
        "explain": "在 OWASP Top 10 2021 版本中，A01 是'访问控制失效 (Broken Access Control)'，从之前的第5位升至第1位。注入攻击从第1位降至第3位。这反映了现代应用中权限控制问题的普遍性。"
    },
    {
        "q": "以下哪个不是正确的 Secret 管理实践？",
        "opts": [
            "使用 HashiCorp Vault 集中管理密钥",
            "将数据库密码存储在环境变量中",
            "将 API Key 直接硬编码在源码中并提交到 Git",
            "使用 External Secrets Operator 从外部源同步密钥"
        ],
        "ans": 2,
        "explain": "将密钥硬编码在源码中是最危险的做法！一旦代码仓库泄露（或被意外公开），所有密钥都会暴露。正确做法是使用专门的密钥管理工具，环境变量虽不完美但至少比硬编码好。"
    },
    {
        "q": "在容器安全中，以下哪种基础镜像的攻击面最小？",
        "opts": [
            "ubuntu:22.04",
            "alpine:3.19",
            "gcr.io/distroless/static",
            "centos:7"
        ],
        "ans": 2,
        "explain": "distroless 镜像只包含应用运行所需的最少文件，没有 shell、包管理器等工具，攻击面极小。alpine 虽然也很小但仍包含 shell 和 apk 包管理器。ubuntu 和 centos 包含完整的操作系统组件，攻击面最大。"
    }
]

sre_quiz = [
    {
        "q": "SRE 与 DevOps 的关系最准确的描述是？",
        "opts": [
            "SRE 和 DevOps 是完全不同的两种方法论",
            "SRE 是 DevOps 的竞争对手",
            "SRE 可以看作 DevOps 理念的一种具体实现",
            "DevOps 是 SRE 的子集"
        ],
        "ans": 2,
        "explain": "正如 Google 所说：如果把 DevOps 看作一个接口(interface)，SRE 就是这个接口的一个实现类(class)。DevOps 定义了文化和理念（What），SRE 提供了具体的实践和方法（How），如 SLO、错误预算、Toil 消除等。"
    },
    {
        "q": "SLO 为 99.9% 可用性时，每月的错误预算（允许停机时间）约为？",
        "opts": [
            "4.3 分钟",
            "43.2 分钟",
            "7.2 小时",
            "8.76 小时"
        ],
        "ans": 1,
        "explain": "SLO 99.9% 意味着允许 0.1% 的停机时间。每月约 30天 × 24小时 × 60分钟 = 43,200 分钟，0.1% × 43,200 = 43.2 分钟。这就是错误预算——你每月只有约 43 分钟的'停机配额'。"
    },
    {
        "q": "Blameless Postmortem（无指责复盘）的核心理念是？",
        "opts": [
            "事故发生后不需要复盘",
            "找出犯错的人并进行处罚",
            "关注系统改进而非个人追责",
            "只让管理层参与复盘"
        ],
        "ans": 2,
        "explain": "Blameless Postmortem 的核心是：人犯错是不可避免的，我们应该关注如何改进系统和流程来防止同类错误再次发生，而不是追责个人。指责文化会导致隐瞒问题，无指责文化鼓励透明和学习。"
    },
    {
        "q": "Google SRE 建议 SRE 工程师的工作时间分配中，Toil（重复性运维工作）不应超过？",
        "opts": [
            "20%",
            "30%",
            "50%",
            "80%"
        ],
        "ans": 2,
        "explain": "Google SRE 建议 Toil 不应超过 50%，另外 50% 应用于工程项目（自动化、工具开发、架构改进等）。如果 Toil 超过 50%，说明团队需要增加自动化投入或重新评估服务架构。目标是持续减少 Toil 占比。"
    }
]

# ═══════════════════════════════════════════════════════════════
#  Assemble
# ═══════════════════════════════════════════════════════════════
data = {
    "security": {
        "title": "第十篇：DevSecOps",
        "subtitle": "安全左移 — 从开发阶段就融入安全",
        "accent": "#f87171",
        "bridge_in": "在前面的篇章中，我们学习了 CI/CD、容器化、Kubernetes、监控、GitOps 等现代运维实践。但有一个关键话题我们尚未深入——安全。传统模式下安全往往被放在最后一个环节，就像在房子建好后才想起装防盗门。而 DevSecOps 的理念是：安全应该像地基一样，从第一天就融入整个开发流程。接下来，让我们学习如何将安全'左移'，让它成为每个工程师的本能。",
        "bridge_out": "安全不是终点，而是一种持续的状态。我们从 DevSecOps 理念出发，走过了漏洞防护、密钥管理、供应链安全、容器加固、网络防护、合规审计，一直到渗透测试和事件响应。这些实践构成了一道完整的安全防线。但安全只是可靠性的一个维度——接下来的 SRE 篇，我们将站在更高的视角，用工程化的方法来守护整个系统的可靠性。",
        "html": security_html,
        "quiz": security_quiz
    },
    "sre": {
        "title": "第十一篇：SRE — 站点可靠性工程",
        "subtitle": "用软件工程方法解决运维问题",
        "accent": "#a78bfa",
        "bridge_in": "恭喜你走到了这里！从 Linux 基础到 CI/CD，从容器到 Kubernetes，从监控到安全，我们已经走过了一段漫长而精彩的 DevOps 旅程。现在，让我们站在巨人的肩膀上——Google 的 SRE（站点可靠性工程）团队用十多年的实践，为我们总结了一套系统化的方法论，将运维从'救火'变成'工程'。这不仅是技术的提升，更是思维方式的转变。让我们一起来看 SRE 如何用数据和工程化思维重新定义运维。",
        "bridge_out": "走到这里，你已经完成了整个 DevOps 教程的学习旅程！🎉\n\n从最初的 Linux 命令行和 Git 版本控制，到 CI/CD 自动化流水线；从 Docker 容器化到 Kubernetes 编排；从基础设施即代码到 GitOps；从可观测性到 DevSecOps；最后到 SRE 的工程化运维——你已经掌握了现代软件工程的核心实践。\n\n但请记住：DevOps 不是一个目的地，而是一段永不停歇的旅程。技术在不断演进，AI 正在改变运维方式，平台工程正在重塑开发者体验。保持好奇心，持续学习，拥抱变化。\n\n最后送你一句话：'The best time to start was yesterday. The second best time is now.' 🚀\n\n去构建更好的系统吧，世界需要你的代码。",
        "html": sre_html,
        "quiz": sre_quiz
    }
}

with open("/workspace/training/vol_security_sre.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("✅ vol_security_sre.json generated successfully!")
print(f"   File size: {len(json.dumps(data, ensure_ascii=False)):,} characters")
