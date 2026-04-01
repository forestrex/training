#!/usr/bin/env python3
"""Generate vol_cicd_iac.json — CI/CD + IaC tutorial chapters."""

import json, textwrap

# ─────────────────────────────── CI/CD HTML ───────────────────────────────

cicd_html = textwrap.dedent(r'''
<!-- ============================================================ -->
<!-- 第六篇：CI/CD 流水线                                         -->
<!-- ============================================================ -->

<!-- ───────────── 1. CI/CD 核心理念 ───────────── -->
<h3>1. CI/CD 核心理念</h3>

<h4>1.1 三个 "CD" 别搞混</h4>
<p>初学者最容易在面试中翻车的问题：<strong>CI、CD、CD</strong> 分别是什么？没错，有两个 CD，而且含义不同。</p>

<div class="diagram">
  <span class="hl">CI — 持续集成</span><br/>
  Continuous Integration<br/>
  开发者频繁（每天多次）将代码合并到主干<br/>
  每次合并自动触发构建 + 测试<br/><br/>

  <span class="hl2">CD — 持续交付</span><br/>
  Continuous Delivery<br/>
  代码随时处于<strong>可发布</strong>状态<br/>
  部署到生产需要<strong>手动审批</strong>一键完成<br/><br/>

  <span class="hl3">CD — 持续部署</span><br/>
  Continuous Deployment<br/>
  通过所有测试后<strong>自动</strong>部署到生产<br/>
  <strong>无需人工干预</strong>
</div>

<h4>1.2 频繁集成的价值</h4>
<div class="callout">
  <strong>核心思想：</strong>小批量、高频率地集成代码，越早发现问题，修复成本越低。<br/>
  Martin Fowler 名言：「如果集成是件痛苦的事，那就更频繁地做。」
</div>

<table>
  <tr><th>对比维度</th><th>传统开发</th><th>CI/CD 模式</th></tr>
  <tr><td>集成频率</td><td>几周/几月一次</td><td>每天多次</td></tr>
  <tr><td>Bug 发现时间</td><td>集成阶段才暴露</td><td>提交后几分钟</td></tr>
  <tr><td>修复成本</td><td>高（代码已大量堆积）</td><td>低（改动少，定位快）</td></tr>
  <tr><td>发布信心</td><td>低，常需「发布冻结」</td><td>高，随时可发</td></tr>
  <tr><td>团队协作</td><td>合并冲突地狱</td><td>冲突小、易解决</td></tr>
</table>

<h4>1.3 从提交到生产的旅程</h4>
<div class="diagram">
  开发者 git push<br/>
  ──────────────────────────────────────────────<br/>
  │ <span class="hl">CI 阶段</span> │<br/>
  │ 代码编译 → 单元测试 → 代码扫描 → 构建镜像 │<br/>
  ──────────────────────────────────────────────<br/>
        ↓ 制品（Docker Image / JAR / Binary）<br/>
  ──────────────────────────────────────────────<br/>
  │ <span class="hl2">CD 阶段</span> │<br/>
  │ 部署 Staging → 集成测试 → 审批/自动 → 部署 Prod │<br/>
  ──────────────────────────────────────────────<br/>
        ↓ 用户看到新功能 🎉
</div>

<!-- ───────────── 2. 流水线设计 ───────────── -->
<h3>2. 流水线设计</h3>

<h4>2.1 Pipeline 的经典阶段</h4>
<div class="diagram">
  <span class="hl">Build</span> → <span class="hl2">Test</span> → <span class="hl3">Scan</span> → <span class="hl">Package</span> → <span class="hl2">Deploy Staging</span> → <span class="hl3">Deploy Prod</span><br/><br/>
  Build   : 编译代码、安装依赖<br/>
  Test    : 单元测试、集成测试<br/>
  Scan    : SAST/SCA/镜像漏洞扫描<br/>
  Package : 构建 Docker 镜像 / 打包制品<br/>
  Deploy  : 按环境逐级推进
</div>

<h4>2.2 触发器类型</h4>
<table>
  <tr><th>触发器</th><th>场景</th><th>示例</th></tr>
  <tr><td><code>push</code></td><td>代码推送到分支</td><td>push 到 main 触发部署</td></tr>
  <tr><td><code>pull_request</code></td><td>PR 创建/更新</td><td>PR 触发测试+代码审查</td></tr>
  <tr><td><code>schedule</code></td><td>定时任务</td><td>每天凌晨跑完整回归测试</td></tr>
  <tr><td><code>tag</code></td><td>打 Tag</td><td>v1.2.3 触发发布流程</td></tr>
  <tr><td><code>manual</code></td><td>手动触发</td><td>一键回滚/热修复</td></tr>
  <tr><td><code>webhook</code></td><td>外部事件</td><td>上游仓库更新触发下游构建</td></tr>
</table>

<h4>2.3 制品流转图</h4>
<div class="diagram">
  源代码 (Git)<br/>
       ↓ checkout<br/>
  <span class="hl">Build Stage</span><br/>
       ↓ 产出: binary / JAR / dist/<br/>
  <span class="hl2">Package Stage</span><br/>
       ↓ 产出: Docker Image (tag: git-sha)<br/>
  <span class="hl3">Registry</span> (Docker Hub / ECR / Harbor)<br/>
       ↓ pull<br/>
  Staging 环境 → 验证通过 → Prod 环境<br/><br/>
  <strong>关键原则：同一份制品走完所有环境，绝不重新构建！</strong>
</div>

<div class="callout tip">
  <strong>最佳实践：</strong>用 Git SHA 作为镜像 Tag（如 <code>myapp:abc1234</code>），而非 <code>latest</code>。<br/>
  这样每个镜像都可追溯到具体的代码提交。
</div>

<!-- ───────────── 3. GitHub Actions 实战 ───────────── -->
<h3>3. GitHub Actions 实战</h3>

<h4>3.1 核心概念</h4>
<div class="diagram">
  <span class="hl">Workflow</span> (.github/workflows/*.yml)<br/>
    └── <span class="hl2">Job</span> (运行在某个 Runner 上)<br/>
          └── <span class="hl3">Step</span> (一条命令 / 一个 Action)<br/><br/>
  Workflow → 由事件触发<br/>
  Job      → 可并行，可依赖其他 Job<br/>
  Step     → 顺序执行，共享文件系统
</div>

<h4>3.2 完整示例：Build + Test + Deploy</h4>
<pre><code># .github/workflows/ci-cd.yml
name: CI/CD Pipeline

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

env:
  REGISTRY: ghcr.io
  IMAGE_NAME: ${{ github.repository }}

jobs:
  # ── Job 1: 构建与测试 ──
  build-and-test:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout code
        uses: actions/checkout@v4

      - name: Setup Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '20'
          cache: 'npm'

      - name: Install dependencies
        run: npm ci

      - name: Run linter
        run: npm run lint

      - name: Run unit tests
        run: npm test -- --coverage

      - name: Upload coverage
        uses: actions/upload-artifact@v4
        with:
          name: coverage-report
          path: coverage/

  # ── Job 2: 构建并推送镜像 ──
  build-image:
    needs: build-and-test
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    permissions:
      contents: read
      packages: write
    steps:
      - uses: actions/checkout@v4

      - name: Log in to Container Registry
        uses: docker/login-action@v3
        with:
          registry: ${{ env.REGISTRY }}
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}

      - name: Build and push Docker image
        uses: docker/build-push-action@v5
        with:
          context: .
          push: true
          tags: |
            ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:${{ github.sha }}
            ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:latest

  # ── Job 3: 部署到生产 ──
  deploy:
    needs: build-image
    runs-on: ubuntu-latest
    environment: production        # 需要审批
    steps:
      - name: Deploy to Kubernetes
        run: |
          kubectl set image deployment/myapp \
            myapp=${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:${{ github.sha }}
</code></pre>

<h4>3.3 Matrix 构建 — 一份配置测多个版本</h4>
<pre><code>jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        node-version: [18, 20, 22]
        os: [ubuntu-latest, windows-latest]
      fail-fast: false              # 某个组合失败不取消其他
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: ${{ matrix.node-version }}
      - run: npm ci && npm test
</code></pre>

<div class="callout tip">
  <strong>Secrets 管理：</strong>在 Settings → Secrets and variables → Actions 中添加。<br/>
  代码中通过 <code>${{ secrets.MY_SECRET }}</code> 引用，日志中自动脱敏为 <code>***</code>。
</div>

<!-- ───────────── 4. GitLab CI 实战 ───────────── -->
<h3>4. GitLab CI 实战</h3>

<h4>4.1 .gitlab-ci.yml 结构</h4>
<pre><code># .gitlab-ci.yml
stages:
  - build
  - test
  - scan
  - deploy

variables:
  IMAGE_TAG: $CI_REGISTRY_IMAGE:$CI_COMMIT_SHORT_SHA

# ── 构建 ──
build:
  stage: build
  image: node:20-alpine
  script:
    - npm ci
    - npm run build
  artifacts:
    paths:
      - dist/
    expire_in: 1 hour

# ── 单元测试 ──
unit-test:
  stage: test
  image: node:20-alpine
  script:
    - npm ci
    - npm test -- --coverage
  coverage: '/All files[^|]*\|[^|]*\s+([\d\.]+)/'
  artifacts:
    reports:
      junit: junit.xml
      coverage_report:
        coverage_format: cobertura
        path: coverage/cobertura-coverage.xml

# ── 安全扫描 ──
sast:
  stage: scan
  image: docker:latest
  services:
    - docker:dind
  script:
    - docker run --rm -v "$PWD:/src" aquasec/trivy fs /src

# ── 部署到生产 ──
deploy-prod:
  stage: deploy
  image: bitnami/kubectl:latest
  script:
    - kubectl set image deployment/myapp myapp=$IMAGE_TAG
  environment:
    name: production
    url: https://myapp.example.com
  when: manual                     # 手动触发
  only:
    - main
</code></pre>

<h4>4.2 Runner 类型</h4>
<table>
  <tr><th>类型</th><th>说明</th><th>适用场景</th></tr>
  <tr><td>Shared Runner</td><td>GitLab 官方提供</td><td>开源项目、快速上手</td></tr>
  <tr><td>Group Runner</td><td>组内共享</td><td>部门级别共享资源</td></tr>
  <tr><td>Project Runner</td><td>项目专属</td><td>特殊硬件/安全需求</td></tr>
  <tr><td>Docker Executor</td><td>每个 Job 独立容器</td><td>最常用，隔离性好</td></tr>
  <tr><td>K8s Executor</td><td>在 K8s 中动态创建 Pod</td><td>弹性伸缩</td></tr>
</table>

<h4>4.3 GitHub Actions vs GitLab CI 对比</h4>
<table>
  <tr><th>维度</th><th>GitHub Actions</th><th>GitLab CI</th></tr>
  <tr><td>配置文件</td><td>.github/workflows/*.yml</td><td>.gitlab-ci.yml（单文件）</td></tr>
  <tr><td>执行单元</td><td>Job → Step</td><td>Stage → Job</td></tr>
  <tr><td>Runner</td><td>GitHub-hosted / Self-hosted</td><td>Shared / Group / Project</td></tr>
  <tr><td>制品传递</td><td>upload/download-artifact</td><td>artifacts + dependencies</td></tr>
  <tr><td>内置 Registry</td><td>GHCR</td><td>GitLab Container Registry</td></tr>
  <tr><td>手动审批</td><td>environment + reviewers</td><td>when: manual</td></tr>
  <tr><td>生态</td><td>Marketplace（丰富）</td><td>内置（SAST/DAST/等）</td></tr>
</table>

<!-- ───────────── 5. Jenkins 基础 ───────────── -->
<h3>5. Jenkins 基础</h3>

<h4>5.1 Pipeline as Code</h4>
<p>Jenkins 的核心理念是把流水线定义在代码仓库中的 <code>Jenkinsfile</code>，与业务代码一起版本控制。</p>

<div class="diagram">
  <span class="hl">Jenkinsfile</span> (声明式 Pipeline)<br/>
    ├── pipeline { }         — 顶层容器<br/>
    │     ├── agent { }      — 指定执行环境<br/>
    │     ├── stages { }     — 阶段集合<br/>
    │     │     ├── stage('Build') { steps { } }<br/>
    │     │     ├── stage('Test')  { steps { } }<br/>
    │     │     └── stage('Deploy'){ steps { } }<br/>
    │     └── post { }       — 后置动作(always/success/failure)<br/>
    └── 存放在 Git 仓库根目录
</div>

<h4>5.2 Jenkinsfile 声明式语法</h4>
<pre><code>// Jenkinsfile
pipeline {
    agent {
        docker { image 'node:20-alpine' }
    }

    environment {
        REGISTRY = 'registry.example.com'
        CREDS = credentials('docker-registry-creds')
    }

    stages {
        stage('Install') {
            steps {
                sh 'npm ci'
            }
        }
        stage('Test') {
            steps {
                sh 'npm test'
            }
            post {
                always {
                    junit 'test-results/*.xml'
                }
            }
        }
        stage('Build Image') {
            steps {
                sh """
                    docker build -t $REGISTRY/myapp:${env.BUILD_NUMBER} .
                    docker push $REGISTRY/myapp:${env.BUILD_NUMBER}
                """
            }
        }
        stage('Deploy') {
            when {
                branch 'main'
            }
            input {
                message '确认部署到生产环境？'
                ok '部署'
            }
            steps {
                sh "kubectl set image deploy/myapp myapp=$REGISTRY/myapp:${env.BUILD_NUMBER}"
            }
        }
    }

    post {
        failure {
            slackSend channel: '#alerts', message: "构建失败: ${env.JOB_NAME} #${env.BUILD_NUMBER}"
        }
    }
}
</code></pre>

<h4>5.3 共享库与插件生态</h4>
<div class="callout">
  <strong>共享库（Shared Library）：</strong>把通用的流水线逻辑提取到独立 Git 仓库，<br/>
  多个项目通过 <code>@Library('my-shared-lib') _</code> 引用，避免 Jenkinsfile 重复。
</div>

<table>
  <tr><th>常用插件</th><th>功能</th></tr>
  <tr><td>Pipeline</td><td>声明式/脚本式 Pipeline 支持</td></tr>
  <tr><td>Blue Ocean</td><td>现代化 UI 界面</td></tr>
  <tr><td>Docker Pipeline</td><td>在 Docker 容器中运行 Stage</td></tr>
  <tr><td>Credentials</td><td>安全存储密钥/Token</td></tr>
  <tr><td>Git</td><td>Git 仓库集成</td></tr>
  <tr><td>Slack Notification</td><td>Slack 通知</td></tr>
  <tr><td>SonarQube Scanner</td><td>代码质量扫描</td></tr>
</table>

<!-- ───────────── 6. 制品管理 ───────────── -->
<h3>6. 制品管理</h3>

<h4>6.1 常见制品仓库</h4>
<table>
  <tr><th>仓库</th><th>类型</th><th>特点</th></tr>
  <tr><td>Docker Hub</td><td>容器镜像</td><td>最大的公共镜像库，免费层有拉取限制</td></tr>
  <tr><td>GHCR</td><td>容器镜像</td><td>GitHub 原生，与 Actions 无缝集成</td></tr>
  <tr><td>Harbor</td><td>容器镜像</td><td>CNCF 项目，支持镜像签名和漏洞扫描</td></tr>
  <tr><td>AWS ECR</td><td>容器镜像</td><td>AWS 原生，与 ECS/EKS 深度集成</td></tr>
  <tr><td>Nexus</td><td>通用</td><td>支持 Maven/npm/Docker/PyPI 等多种格式</td></tr>
  <tr><td>Artifactory</td><td>通用</td><td>企业级，强大的元数据和依赖分析</td></tr>
</table>

<h4>6.2 制品版本策略</h4>
<div class="diagram">
  <span class="hl">推荐的 Tag 策略</span><br/><br/>
  myapp:<span class="hl2">v1.2.3</span>         — 语义化版本（发布用）<br/>
  myapp:<span class="hl2">abc1234</span>        — Git SHA（CI 构建用）<br/>
  myapp:<span class="hl2">main-20240115</span>  — 分支+日期（快照版）<br/>
  myapp:<span class="hl3">latest</span>         — ⚠️ 避免在生产使用！不可追溯
</div>

<h4>6.3 清理策略</h4>
<div class="callout warn">
  <strong>不清理 = 磁盘爆炸：</strong>CI 每天可能产出几十个镜像，必须制定清理策略！
</div>

<pre><code># Harbor 清理策略示例（保留最近 10 个 Tag）
# 在 Harbor UI → Project → Policy → Tag Retention
# 规则：保留最近推送的 10 个 Tag

# AWS ECR 生命周期策略
{
  "rules": [
    {
      "rulePriority": 1,
      "description": "保留最近 30 个镜像",
      "selection": {
        "tagStatus": "any",
        "countType": "imageCountMoreThan",
        "countNumber": 30
      },
      "action": { "type": "expire" }
    }
  ]
}
</code></pre>

<!-- ───────────── 7. 测试策略 ───────────── -->
<h3>7. 测试策略</h3>

<h4>7.1 测试金字塔</h4>
<div class="diagram">
            ╱  ╲<br/>
           ╱ E2E ╲          少量 — 慢、贵、脆弱<br/>
          ╱────────╲         (Cypress / Playwright)<br/>
         ╱ 集成测试  ╲       适量 — 验证模块交互<br/>
        ╱──────────────╲     (API 测试 / 数据库测试)<br/>
       ╱  <span class="hl">单元测试</span>     ╲   大量 — 快、便宜、稳定<br/>
      ╱────────────────────╲  (Jest / pytest / Go test)
</div>

<table>
  <tr><th>层级</th><th>数量</th><th>速度</th><th>成本</th><th>常用工具</th></tr>
  <tr><td>单元测试</td><td>70%+</td><td>毫秒级</td><td>低</td><td>Jest, pytest, Go test, JUnit</td></tr>
  <tr><td>集成测试</td><td>20%</td><td>秒级</td><td>中</td><td>Testcontainers, Supertest</td></tr>
  <tr><td>E2E 测试</td><td>10%</td><td>分钟级</td><td>高</td><td>Cypress, Playwright, Selenium</td></tr>
</table>

<h4>7.2 测试覆盖率门禁</h4>
<pre><code># GitHub Actions 中设置覆盖率门禁
- name: Check coverage threshold
  run: |
    COVERAGE=$(cat coverage/coverage-summary.json | jq '.total.lines.pct')
    echo "当前覆盖率: ${COVERAGE}%"
    if (( $(echo "$COVERAGE < 80" | bc -l) )); then
      echo "❌ 覆盖率低于 80%，阻止合并"
      exit 1
    fi
</code></pre>

<div class="callout tip">
  <strong>TDD 简介（测试驱动开发）：</strong><br/>
  1. <span class="hl">Red</span> — 先写一个会失败的测试<br/>
  2. <span class="hl2">Green</span> — 写最少的代码让测试通过<br/>
  3. <span class="hl3">Refactor</span> — 重构代码，保持测试通过<br/>
  循环往复，确保代码始终有测试保驾护航。
</div>

<!-- ───────────── 8. 代码质量 ───────────── -->
<h3>8. 代码质量</h3>

<h4>8.1 SonarQube 集成</h4>
<div class="diagram">
  开发者 push 代码<br/>
       ↓<br/>
  CI Pipeline 触发<br/>
       ↓<br/>
  <span class="hl">sonar-scanner</span> 分析代码<br/>
       ↓<br/>
  结果上传到 <span class="hl2">SonarQube Server</span><br/>
       ↓<br/>
  <span class="hl3">Quality Gate</span> 判定通过/失败<br/>
       ↓<br/>
  结果回写到 PR（通过 Webhook/API）
</div>

<pre><code># GitHub Actions 集成 SonarQube
- name: SonarQube Scan
  uses: SonarSource/sonarqube-scan-action@v2
  env:
    SONAR_TOKEN: ${{ secrets.SONAR_TOKEN }}
    SONAR_HOST_URL: ${{ secrets.SONAR_HOST_URL }}

- name: Quality Gate Check
  uses: SonarSource/sonarqube-quality-gate-action@v1
  timeout-minutes: 5
  env:
    SONAR_TOKEN: ${{ secrets.SONAR_TOKEN }}
</code></pre>

<h4>8.2 Lint 工具大全</h4>
<table>
  <tr><th>语言</th><th>Lint 工具</th><th>格式化工具</th><th>说明</th></tr>
  <tr><td>JavaScript/TS</td><td>ESLint</td><td>Prettier</td><td>最流行的 JS 生态工具</td></tr>
  <tr><td>Go</td><td>golangci-lint</td><td>gofmt</td><td>聚合 50+ linter</td></tr>
  <tr><td>Python</td><td>Ruff / Flake8</td><td>Black</td><td>Ruff 用 Rust 写，极快</td></tr>
  <tr><td>Java</td><td>Checkstyle / PMD</td><td>google-java-format</td><td>企业标配</td></tr>
  <tr><td>Dockerfile</td><td>hadolint</td><td>—</td><td>检查 Dockerfile 最佳实践</td></tr>
  <tr><td>YAML</td><td>yamllint</td><td>—</td><td>CI 配置文件检查</td></tr>
  <tr><td>Shell</td><td>ShellCheck</td><td>shfmt</td><td>Shell 脚本必备</td></tr>
</table>

<h4>8.3 Quality Gate — 质量门禁</h4>
<div class="callout">
  <strong>质量门禁 = 自动化的代码审查底线。</strong>常见规则：<br/>
  ✅ 覆盖率 ≥ 80%<br/>
  ✅ 无新增 Critical/Blocker 级别问题<br/>
  ✅ 重复率 &lt; 3%<br/>
  ✅ 安全热点全部已审查<br/>
  不满足任一条件 → PR 无法合并
</div>

<!-- ───────────── 9. 部署策略 ───────────── -->
<h3>9. 部署策略</h3>

<h4>9.1 四大部署策略对比</h4>
<div class="diagram">
  <span class="hl">滚动更新 (Rolling Update)</span><br/>
  v1 v1 v1 v1 → v2 v1 v1 v1 → v2 v2 v1 v1 → v2 v2 v2 v2<br/>
  逐个替换，始终有实例在服务<br/><br/>

  <span class="hl2">蓝绿部署 (Blue/Green)</span><br/>
  [蓝: v1 v1 v1 v1]  ←── 流量 100%<br/>
  [绿: v2 v2 v2 v2]  ←── 流量   0%<br/>
  验证通过后：流量一次性切到绿色<br/><br/>

  <span class="hl3">金丝雀部署 (Canary)</span><br/>
  [v1 v1 v1 v1]  ←── 流量 90%<br/>
  [v2]            ←── 流量 10%<br/>
  观察指标正常后逐步增加 v2 比例<br/><br/>

  <span class="hl">A/B 测试</span><br/>
  [v1] ←── 用户群 A (按 Header/Cookie 路由)<br/>
  [v2] ←── 用户群 B<br/>
  根据业务指标（转化率等）决定最终版本
</div>

<h4>9.2 策略对比表</h4>
<table>
  <tr><th>策略</th><th>零停机</th><th>回滚速度</th><th>资源开销</th><th>风险</th><th>复杂度</th></tr>
  <tr><td>滚动更新</td><td>✅</td><td>中</td><td>低（+25%）</td><td>中</td><td>低</td></tr>
  <tr><td>蓝绿部署</td><td>✅</td><td>极快（切回蓝）</td><td>高（2x）</td><td>低</td><td>中</td></tr>
  <tr><td>金丝雀</td><td>✅</td><td>快</td><td>低（+少量）</td><td>最低</td><td>高</td></tr>
  <tr><td>A/B 测试</td><td>✅</td><td>快</td><td>中</td><td>低</td><td>高</td></tr>
</table>

<h4>9.3 Kubernetes 中的实现</h4>
<pre><code># 滚动更新（K8s 默认策略）
apiVersion: apps/v1
kind: Deployment
metadata:
  name: myapp
spec:
  replicas: 4
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1          # 最多多出 1 个 Pod
      maxUnavailable: 0    # 不允许减少可用 Pod
  template:
    spec:
      containers:
        - name: myapp
          image: myapp:v2
          readinessProbe:   # 必须配置就绪探针！
            httpGet:
              path: /health
              port: 8080
            initialDelaySeconds: 5
            periodSeconds: 5
</code></pre>

<pre><code># 金丝雀部署 — 使用 Argo Rollouts
apiVersion: argoproj.io/v1alpha1
kind: Rollout
metadata:
  name: myapp
spec:
  replicas: 5
  strategy:
    canary:
      steps:
        - setWeight: 10     # 10% 流量给新版
        - pause:
            duration: 5m    # 观察 5 分钟
        - setWeight: 30
        - pause:
            duration: 5m
        - setWeight: 60
        - pause:
            duration: 5m
        - setWeight: 100    # 全量发布
      canaryService: myapp-canary
      stableService: myapp-stable
      trafficRouting:
        istio:
          virtualService:
            name: myapp-vs
</code></pre>

<!-- ───────────── 10. GitOps 与 ArgoCD ───────────── -->
<h3>10. GitOps 与 ArgoCD</h3>

<h4>10.1 GitOps 四原则</h4>
<div class="callout">
  <strong>GitOps = 以 Git 为单一事实来源来管理基础设施和应用。</strong><br/><br/>
  1️⃣ <strong>声明式</strong> — 系统的期望状态用声明式配置描述<br/>
  2️⃣ <strong>版本化</strong> — 所有配置存储在 Git 中，有完整的变更历史<br/>
  3️⃣ <strong>自动拉取</strong> — Agent 自动将实际状态收敛到期望状态<br/>
  4️⃣ <strong>持续协调</strong> — 持续监测并修正漂移（drift）
</div>

<h4>10.2 Push vs Pull 模式</h4>
<div class="diagram">
  <span class="hl">Push 模式（传统 CI/CD）</span><br/>
  CI Pipeline ──push──→ Kubernetes<br/>
  CI 需要集群凭证，安全风险高<br/><br/>

  <span class="hl2">Pull 模式（GitOps）</span><br/>
  CI Pipeline ──push──→ Git Repo (更新 YAML)<br/>
  ArgoCD ──pull──→ Git Repo (监听变更)<br/>
  ArgoCD ──apply──→ Kubernetes<br/><br/>
  ✅ CI 不需要集群凭证<br/>
  ✅ Git 是唯一入口，审计完整<br/>
  ✅ 自动检测并修复配置漂移
</div>

<h4>10.3 ArgoCD Application YAML</h4>
<pre><code># argocd-app.yaml
apiVersion: argoproj.io/v1alpha1
kind: Application
metadata:
  name: myapp
  namespace: argocd
spec:
  project: default

  source:
    repoURL: https://github.com/myorg/k8s-manifests.git
    targetRevision: main
    path: apps/myapp/overlays/production

  destination:
    server: https://kubernetes.default.svc
    namespace: production

  syncPolicy:
    automated:
      prune: true          # 删除 Git 中已移除的资源
      selfHeal: true       # 自动修复手动变更（漂移）
    syncOptions:
      - CreateNamespace=true
    retry:
      limit: 3
      backoff:
        duration: 5s
        maxDuration: 3m
        factor: 2
</code></pre>

<div class="callout tip">
  <strong>仓库结构建议：</strong>应用代码仓库和 K8s 配置仓库<strong>分开</strong>。<br/>
  CI 修改配置仓库中的镜像 Tag → ArgoCD 自动同步 → 关注点分离。
</div>

<!-- ───────────── 11. 流水线安全 ───────────── -->
<h3>11. 流水线安全</h3>

<h4>11.1 安全扫描三件套</h4>
<div class="diagram">
  <span class="hl">SAST — 静态应用安全测试</span><br/>
  分析源代码，发现 SQL 注入、XSS 等漏洞<br/>
  工具: SonarQube, Semgrep, CodeQL<br/><br/>

  <span class="hl2">DAST — 动态应用安全测试</span><br/>
  对运行中的应用发起攻击测试<br/>
  工具: OWASP ZAP, Burp Suite<br/><br/>

  <span class="hl3">SCA — 软件成分分析</span><br/>
  扫描依赖库的已知漏洞 (CVE)<br/>
  工具: Trivy, Snyk, Dependabot
</div>

<h4>11.2 Trivy 集成示例</h4>
<pre><code># 在 GitHub Actions 中集成 Trivy
- name: Trivy 文件系统扫描（源码依赖）
  uses: aquasecurity/trivy-action@master
  with:
    scan-type: 'fs'
    scan-ref: '.'
    severity: 'HIGH,CRITICAL'
    exit-code: '1'           # 发现高危漏洞则失败

- name: Trivy 镜像扫描
  uses: aquasecurity/trivy-action@master
  with:
    image-ref: 'myapp:${{ github.sha }}'
    format: 'sarif'
    output: 'trivy-results.sarif'
    severity: 'HIGH,CRITICAL'

- name: Upload results to GitHub Security
  uses: github/codeql-action/upload-sarif@v3
  with:
    sarif_file: 'trivy-results.sarif'
</code></pre>

<h4>11.3 镜像签名（Cosign）</h4>
<pre><code># 生成密钥对
cosign generate-key-pair

# 签名镜像
cosign sign --key cosign.key myregistry/myapp:v1.0.0

# 验证签名
cosign verify --key cosign.pub myregistry/myapp:v1.0.0

# 在 K8s 中强制验证（Kyverno 策略）
apiVersion: kyverno.io/v1
kind: ClusterPolicy
metadata:
  name: verify-image-signature
spec:
  validationFailureAction: Enforce
  rules:
    - name: check-signature
      match:
        resources:
          kinds: [Pod]
      verifyImages:
        - imageReferences: ["myregistry/myapp:*"]
          attestors:
            - entries:
                - keys:
                    publicKeys: |-
                      -----BEGIN PUBLIC KEY-----
                      MFkwEwYHKoZIzj0C...
                      -----END PUBLIC KEY-----
</code></pre>

<div class="callout warn">
  <strong>流水线安全清单：</strong><br/>
  ✅ Secrets 使用平台原生管理（非硬编码）<br/>
  ✅ 最小权限原则（Runner 只给必要权限）<br/>
  ✅ 锁定 Action/Plugin 版本（用 SHA 而非 @latest）<br/>
  ✅ 扫描结果集成到 PR 评审流程<br/>
  ✅ 生产镜像必须签名验证<br/>
  ✅ 定期审计流水线配置
</div>
''').strip()

# ─────────────────────────────── IaC HTML ───────────────────────────────

iac_html = textwrap.dedent(r'''
<!-- ============================================================ -->
<!-- 第七篇：基础设施即代码 (IaC)                                  -->
<!-- ============================================================ -->

<!-- ───────────── 1. IaC 的意义 ───────────── -->
<h3>1. IaC 的意义</h3>

<h4>1.1 手动管理 vs 代码管理</h4>
<div class="diagram">
  <span class="hl">手动管理（ClickOps）</span><br/>
  登录控制台 → 点点点 → 创建资源 → 忘记记录 → 下次无法复现<br/><br/>

  <span class="hl2">代码管理（IaC）</span><br/>
  编写 .tf / .yml → Git 提交 → Code Review → CI 自动执行<br/>
  可重复 | 可审计 | 可协作 | 可回滚
</div>

<table>
  <tr><th>维度</th><th>手动管理</th><th>IaC</th></tr>
  <tr><td>可重复性</td><td>❌ 每次操作可能不同</td><td>✅ 幂等，执行 N 次结果一致</td></tr>
  <tr><td>审计追踪</td><td>❌ 谁改了什么？不知道</td><td>✅ Git 历史完整记录</td></tr>
  <tr><td>团队协作</td><td>❌ 口头传授，文档过时</td><td>✅ PR Review，代码即文档</td></tr>
  <tr><td>环境一致性</td><td>❌ Dev/Staging/Prod 各不相同</td><td>✅ 同一份代码，参数化部署</td></tr>
  <tr><td>灾难恢复</td><td>❌ 手动重建，耗时数天</td><td>✅ 一条命令重建全部</td></tr>
  <tr><td>变更风险</td><td>高（手抖删库）</td><td>低（Plan 预览 + Review）</td></tr>
</table>

<h4>1.2 雪花服务器 vs 凤凰服务器</h4>
<div class="callout">
  <strong>雪花服务器 (Snowflake Server)：</strong><br/>
  每台服务器都是「独一无二」的，经过无数次手动修改，没人敢重启它，因为不知道能不能恢复。<br/><br/>
  <strong>凤凰服务器 (Phoenix Server)：</strong><br/>
  服务器可以随时销毁、重建——像凤凰涅槃。所有配置都在代码里，任何人都能重建。<br/><br/>
  <strong>IaC 的目标就是消灭雪花，拥抱凤凰。</strong>
</div>

<!-- ───────────── 2. Terraform 核心概念 ───────────── -->
<h3>2. Terraform 核心概念</h3>

<h4>2.1 Provider / Resource / State 关系</h4>
<div class="diagram">
  <span class="hl">Provider</span> (aws, azurerm, google, kubernetes...)<br/>
    │  定义了可以管理哪些云资源<br/>
    │<br/>
    ├── <span class="hl2">Resource</span> (aws_instance, aws_vpc, aws_s3_bucket...)<br/>
    │     每个 resource 对应云上一个实际资源<br/>
    │<br/>
    └── <span class="hl3">State</span> (terraform.tfstate)<br/>
          记录「代码描述的资源」与「云上实际资源」的映射<br/>
          是 Terraform 的「记忆」
</div>

<h4>2.2 Plan → Apply 工作流</h4>
<div class="diagram">
  terraform <span class="hl">init</span><br/>
  ↓ 初始化 Provider、下载插件<br/><br/>
  terraform <span class="hl2">plan</span><br/>
  ↓ 对比 .tf 代码 vs State vs 云上实际 → 生成执行计划<br/>
  ↓ 「+ 创建 2 个资源, ~ 修改 1 个, - 删除 0 个」<br/><br/>
  terraform <span class="hl3">apply</span><br/>
  ↓ 执行计划，调用云 API 创建/修改/删除资源<br/>
  ↓ 更新 State 文件<br/><br/>
  terraform <span class="hl">destroy</span><br/>
  ↓ 销毁所有被管理的资源（慎用！）
</div>

<div class="callout tip">
  <strong>黄金法则：</strong>永远先 <code>plan</code> 再 <code>apply</code>，仔细审查变更内容。<br/>
  尤其注意 <code>destroy and recreate</code> 的操作——可能导致停机！
</div>

<!-- ───────────── 3. HCL 语法 ───────────── -->
<h3>3. HCL 语法详解</h3>

<h4>3.1 完整语法示例</h4>
<pre><code># ── 变量声明 ──
variable "environment" {
  description = "部署环境"
  type        = string
  default     = "dev"
  validation {
    condition     = contains(["dev", "staging", "prod"], var.environment)
    error_message = "环境必须是 dev, staging 或 prod"
  }
}

variable "instance_type" {
  description = "EC2 实例类型"
  type        = string
  default     = "t3.micro"
}

variable "allowed_cidrs" {
  description = "允许访问的 CIDR 列表"
  type        = list(string)
  default     = ["10.0.0.0/8"]
}

variable "tags" {
  description = "资源标签"
  type        = map(string)
  default = {
    Team    = "platform"
    Project = "demo"
  }
}

# ── 本地值（计算后的变量）──
locals {
  name_prefix = "${var.environment}-myapp"
  common_tags = merge(var.tags, {
    Environment = var.environment
    ManagedBy   = "terraform"
  })
}

# ── 数据源（读取已有资源）──
data "aws_ami" "ubuntu" {
  most_recent = true
  owners      = ["099720109477"]  # Canonical
  filter {
    name   = "name"
    values = ["ubuntu/images/hvm-ssd/ubuntu-22.04-amd64-server-*"]
  }
}

# ── 资源声明 ──
resource "aws_instance" "web" {
  ami           = data.aws_ami.ubuntu.id
  instance_type = var.instance_type

  tags = merge(local.common_tags, {
    Name = "${local.name_prefix}-web"
  })
}

# ── 输出值 ──
output "instance_ip" {
  description = "Web 服务器公网 IP"
  value       = aws_instance.web.public_ip
}

output "instance_id" {
  description = "实例 ID"
  value       = aws_instance.web.id
  sensitive   = false
}
</code></pre>

<h4>3.2 HCL 核心构件速查</h4>
<table>
  <tr><th>构件</th><th>关键字</th><th>用途</th><th>引用方式</th></tr>
  <tr><td>变量</td><td><code>variable</code></td><td>参数化配置</td><td><code>var.name</code></td></tr>
  <tr><td>本地值</td><td><code>locals</code></td><td>中间计算值</td><td><code>local.name</code></td></tr>
  <tr><td>数据源</td><td><code>data</code></td><td>读取已有资源</td><td><code>data.type.name.attr</code></td></tr>
  <tr><td>资源</td><td><code>resource</code></td><td>创建/管理资源</td><td><code>type.name.attr</code></td></tr>
  <tr><td>输出</td><td><code>output</code></td><td>暴露值给外部</td><td><code>module.name.output</code></td></tr>
  <tr><td>Provider</td><td><code>provider</code></td><td>配置云平台</td><td>—</td></tr>
</table>

<!-- ───────────── 4. Terraform 实战：VPC+EC2+RDS ───────────── -->
<h3>4. Terraform 实战：VPC + EC2 + RDS</h3>

<h4>4.1 资源依赖关系图</h4>
<div class="diagram">
  <span class="hl">VPC</span><br/>
    ├── <span class="hl2">Public Subnet</span> (AZ-a)<br/>
    │     └── <span class="hl3">EC2 (Web Server)</span><br/>
    ├── <span class="hl2">Public Subnet</span> (AZ-b)<br/>
    ├── Private Subnet (AZ-a)<br/>
    │     └── <span class="hl3">RDS (Primary)</span><br/>
    ├── Private Subnet (AZ-b)<br/>
    │     └── <span class="hl3">RDS (Standby)</span><br/>
    ├── Internet Gateway<br/>
    ├── NAT Gateway<br/>
    └── Security Groups
</div>

<h4>4.2 完整 main.tf</h4>
<pre><code>terraform {
  required_version = ">= 1.5"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.region
}

# ── VPC ──
resource "aws_vpc" "main" {
  cidr_block           = "10.0.0.0/16"
  enable_dns_hostnames = true
  tags = { Name = "${var.env}-vpc" }
}

# ── 公有子网 ──
resource "aws_subnet" "public" {
  count                   = 2
  vpc_id                  = aws_vpc.main.id
  cidr_block              = "10.0.${count.index + 1}.0/24"
  availability_zone       = data.aws_availability_zones.az.names[count.index]
  map_public_ip_on_launch = true
  tags = { Name = "${var.env}-public-${count.index + 1}" }
}

# ── 私有子网 ──
resource "aws_subnet" "private" {
  count             = 2
  vpc_id            = aws_vpc.main.id
  cidr_block        = "10.0.${count.index + 10}.0/24"
  availability_zone = data.aws_availability_zones.az.names[count.index]
  tags = { Name = "${var.env}-private-${count.index + 1}" }
}

data "aws_availability_zones" "az" { state = "available" }

# ── Internet Gateway ──
resource "aws_internet_gateway" "igw" {
  vpc_id = aws_vpc.main.id
}

# ── 路由表 ──
resource "aws_route_table" "public" {
  vpc_id = aws_vpc.main.id
  route {
    cidr_block = "0.0.0.0/0"
    gateway_id = aws_internet_gateway.igw.id
  }
}

resource "aws_route_table_association" "public" {
  count          = 2
  subnet_id      = aws_subnet.public[count.index].id
  route_table_id = aws_route_table.public.id
}

# ── Security Groups ──
resource "aws_security_group" "web" {
  name_prefix = "${var.env}-web-"
  vpc_id      = aws_vpc.main.id

  ingress {
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
  ingress {
    from_port   = 443
    to_port     = 443
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

resource "aws_security_group" "db" {
  name_prefix = "${var.env}-db-"
  vpc_id      = aws_vpc.main.id

  ingress {
    from_port       = 5432
    to_port         = 5432
    protocol        = "tcp"
    security_groups = [aws_security_group.web.id]  # 仅允许 Web 访问
  }
}

# ── EC2 实例 ──
resource "aws_instance" "web" {
  ami                    = data.aws_ami.ubuntu.id
  instance_type          = var.instance_type
  subnet_id              = aws_subnet.public[0].id
  vpc_security_group_ids = [aws_security_group.web.id]

  user_data = &lt;&lt;-EOF
    #!/bin/bash
    apt-get update && apt-get install -y nginx
    systemctl enable nginx && systemctl start nginx
  EOF

  tags = { Name = "${var.env}-web" }
}

data "aws_ami" "ubuntu" {
  most_recent = true
  owners      = ["099720109477"]
  filter {
    name   = "name"
    values = ["ubuntu/images/hvm-ssd/ubuntu-22.04-amd64-server-*"]
  }
}

# ── RDS PostgreSQL ──
resource "aws_db_subnet_group" "db" {
  name       = "${var.env}-db-subnet"
  subnet_ids = aws_subnet.private[*].id
}

resource "aws_db_instance" "postgres" {
  identifier           = "${var.env}-postgres"
  engine               = "postgres"
  engine_version       = "15.4"
  instance_class       = "db.t3.micro"
  allocated_storage    = 20
  db_name              = "myapp"
  username             = "admin"
  password             = var.db_password        # 从变量传入，不硬编码！
  db_subnet_group_name = aws_db_subnet_group.db.name
  vpc_security_group_ids = [aws_security_group.db.id]
  multi_az             = var.env == "prod"      # 生产环境开多 AZ
  skip_final_snapshot  = var.env != "prod"

  tags = { Name = "${var.env}-postgres" }
}

# ── 输出 ──
output "web_public_ip" { value = aws_instance.web.public_ip }
output "rds_endpoint"  { value = aws_db_instance.postgres.endpoint }
</code></pre>

<div class="callout warn">
  <strong>安全提醒：</strong>数据库密码绝对不要写在 .tf 文件中！<br/>
  使用 <code>-var="db_password=xxx"</code>、环境变量 <code>TF_VAR_db_password</code>，<br/>
  或集成 AWS Secrets Manager / HashiCorp Vault。
</div>

<!-- ───────────── 5. Terraform 状态管理 ───────────── -->
<h3>5. Terraform 状态管理</h3>

<h4>5.1 本地 vs 远程 State</h4>
<table>
  <tr><th>维度</th><th>本地 State</th><th>远程 State (S3+DynamoDB)</th></tr>
  <tr><td>存储位置</td><td>terraform.tfstate 本地文件</td><td>S3 Bucket</td></tr>
  <tr><td>团队协作</td><td>❌ 无法多人同时使用</td><td>✅ 所有人共享同一份 State</td></tr>
  <tr><td>状态锁</td><td>❌ 无锁，可能冲突</td><td>✅ DynamoDB 提供分布式锁</td></tr>
  <tr><td>安全性</td><td>❌ 明文存磁盘</td><td>✅ S3 加密 + IAM 权限控制</td></tr>
  <tr><td>备份</td><td>❌ 需手动</td><td>✅ S3 版本控制自动备份</td></tr>
</table>

<h4>5.2 远程 Backend 配置</h4>
<pre><code># backend.tf — 远程状态存储
terraform {
  backend "s3" {
    bucket         = "mycompany-terraform-state"
    key            = "prod/vpc/terraform.tfstate"
    region         = "ap-northeast-1"
    encrypt        = true
    dynamodb_table = "terraform-locks"    # 状态锁
  }
}

# 提前创建 S3 Bucket 和 DynamoDB Table（鸡生蛋问题）
# 通常用单独的 bootstrap 脚本或手动创建
</code></pre>

<h4>5.3 状态操作命令</h4>
<pre><code># 查看当前管理的资源
terraform state list

# 查看某个资源的详细信息
terraform state show aws_instance.web

# 导入已有资源到 State（不会修改云上资源）
terraform import aws_instance.web i-1234567890abcdef0

# 从 State 中移除资源（不删除云上资源）
terraform state rm aws_instance.web

# 移动资源（重命名）
terraform state mv aws_instance.web aws_instance.app

# 迁移 State（从本地到远程）
terraform init -migrate-state
</code></pre>

<div class="callout warn">
  <strong>State 文件 = Terraform 的生命线。</strong><br/>
  丢失 State = Terraform 不知道哪些资源属于它 = 灾难。<br/>
  务必使用远程 Backend + 版本控制 + 加密！
</div>

<!-- ───────────── 6. Terraform 模块化 ───────────── -->
<h3>6. Terraform 模块化</h3>

<h4>6.1 模块结构</h4>
<div class="diagram">
  modules/<br/>
  └── <span class="hl">vpc/</span><br/>
        ├── main.tf        — 资源定义<br/>
        ├── variables.tf   — 输入变量<br/>
        ├── outputs.tf     — 输出值<br/>
        └── README.md      — 使用说明<br/><br/>

  environments/<br/>
  ├── <span class="hl2">dev/</span><br/>
  │     └── main.tf        — 调用 module，传入 dev 参数<br/>
  ├── <span class="hl2">staging/</span><br/>
  │     └── main.tf<br/>
  └── <span class="hl2">prod/</span><br/>
        └── main.tf
</div>

<h4>6.2 模块调用方式</h4>
<pre><code># environments/prod/main.tf
module "vpc" {
  source = "../../modules/vpc"

  environment  = "prod"
  vpc_cidr     = "10.0.0.0/16"
  az_count     = 3
  enable_nat   = true
}

module "database" {
  source = "../../modules/rds"

  environment    = "prod"
  vpc_id         = module.vpc.vpc_id          # 引用其他模块的输出
  subnet_ids     = module.vpc.private_subnets
  instance_class = "db.r6g.large"
  multi_az       = true
}

# 使用 Terraform Registry 公共模块
module "vpc_from_registry" {
  source  = "terraform-aws-modules/vpc/aws"
  version = "~> 5.0"                          # 版本约束

  name = "prod-vpc"
  cidr = "10.0.0.0/16"

  azs             = ["ap-northeast-1a", "ap-northeast-1c"]
  private_subnets = ["10.0.1.0/24", "10.0.2.0/24"]
  public_subnets  = ["10.0.101.0/24", "10.0.102.0/24"]

  enable_nat_gateway = true
  single_nat_gateway = false
}
</code></pre>

<div class="callout tip">
  <strong>版本约束语法：</strong><br/>
  <code>= 5.0.0</code> — 精确版本<br/>
  <code>~> 5.0</code> — 允许 5.x，不允许 6.0（推荐）<br/>
  <code>>= 5.0, &lt; 6.0</code> — 范围约束
</div>

<!-- ───────────── 7. Ansible 核心概念 ───────────── -->
<h3>7. Ansible 核心概念</h3>

<h4>7.1 核心组件关系图</h4>
<div class="diagram">
  <span class="hl">控制节点 (Control Node)</span><br/>
  安装了 Ansible 的机器<br/>
       │<br/>
       │ SSH (无需 Agent！)<br/>
       ↓<br/>
  <span class="hl2">被管理节点 (Managed Nodes)</span><br/>
  ┌─────────────────────────────┐<br/>
  │ web-01  web-02  web-03     │<br/>
  │ db-01   db-02              │<br/>
  └─────────────────────────────┘<br/><br/>

  核心组件：<br/>
  <span class="hl">Inventory</span> — 定义「管理谁」（主机清单）<br/>
  <span class="hl2">Playbook</span> — 定义「做什么」（YAML 剧本）<br/>
  <span class="hl3">Role</span>     — 可复用的 Playbook 组件<br/>
  Module   — 最小执行单元（apt, copy, template...）
</div>

<h4>7.2 Inventory 示例</h4>
<pre><code># inventory/hosts.yml
all:
  children:
    webservers:
      hosts:
        web-01:
          ansible_host: 10.0.1.10
        web-02:
          ansible_host: 10.0.1.11
      vars:
        nginx_port: 80
    databases:
      hosts:
        db-01:
          ansible_host: 10.0.2.10
      vars:
        postgres_version: "15"
  vars:
    ansible_user: ubuntu
    ansible_ssh_private_key_file: ~/.ssh/id_rsa
</code></pre>

<h4>7.3 SSH 连接原理</h4>
<div class="callout">
  <strong>Ansible 的「无代理」架构：</strong><br/>
  1. 控制节点通过 SSH 连接到被管理节点<br/>
  2. 将 Python 模块临时传输到远程机器<br/>
  3. 在远程执行模块，收集结果<br/>
  4. 清理临时文件<br/><br/>
  <strong>优势：</strong>被管理节点只需要 SSH + Python，无需安装任何 Agent。
</div>

<!-- ───────────── 8. Ansible 实战 ───────────── -->
<h3>8. Ansible 实战：批量配置 Nginx</h3>

<h4>8.1 完整 Playbook</h4>
<pre><code># playbooks/nginx.yml
---
- name: 配置 Nginx Web 服务器
  hosts: webservers
  become: true                    # 使用 sudo

  vars:
    nginx_port: 80
    app_name: myapp
    server_names:
      - myapp.example.com
      - www.myapp.example.com

  tasks:
    - name: 安装 Nginx
      apt:
        name: nginx
        state: present
        update_cache: true
        cache_valid_time: 3600

    - name: 创建网站目录
      file:
        path: "/var/www/{{ app_name }}"
        state: directory
        owner: www-data
        group: www-data
        mode: '0755'

    - name: 部署 Nginx 配置文件（Jinja2 模板）
      template:
        src: templates/nginx.conf.j2
        dest: "/etc/nginx/sites-available/{{ app_name }}"
        owner: root
        group: root
        mode: '0644'
      notify: Reload Nginx          # 配置变更时触发 handler

    - name: 启用站点
      file:
        src: "/etc/nginx/sites-available/{{ app_name }}"
        dest: "/etc/nginx/sites-enabled/{{ app_name }}"
        state: link
      notify: Reload Nginx

    - name: 移除默认站点
      file:
        path: /etc/nginx/sites-enabled/default
        state: absent
      notify: Reload Nginx

    - name: 确保 Nginx 运行中
      service:
        name: nginx
        state: started
        enabled: true

  handlers:
    - name: Reload Nginx
      service:
        name: nginx
        state: reloaded
</code></pre>

<h4>8.2 Jinja2 模板</h4>
<pre><code># templates/nginx.conf.j2
server {
    listen {{ nginx_port }};
    server_name {{ server_names | join(' ') }};

    root /var/www/{{ app_name }};
    index index.html;

    access_log /var/log/nginx/{{ app_name }}_access.log;
    error_log  /var/log/nginx/{{ app_name }}_error.log;

    location / {
        try_files $uri $uri/ =404;
    }

    location /api/ {
        proxy_pass http://localhost:3000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    # 健康检查
    location /health {
        access_log off;
        return 200 "OK\n";
        add_header Content-Type text/plain;
    }
}
</code></pre>

<h4>8.3 执行与验证</h4>
<pre><code># 检查语法
ansible-playbook playbooks/nginx.yml --syntax-check

# 干运行（不实际执行）
ansible-playbook playbooks/nginx.yml --check --diff

# 实际执行
ansible-playbook -i inventory/hosts.yml playbooks/nginx.yml

# 只对特定主机执行
ansible-playbook playbooks/nginx.yml --limit web-01

# 执行 ad-hoc 命令
ansible webservers -m ping
ansible webservers -m shell -a "nginx -t"
</code></pre>

<!-- ───────────── 9. Terraform vs Ansible ───────────── -->
<h3>9. Terraform vs Ansible</h3>

<h4>9.1 声明式 vs 过程式</h4>
<div class="diagram">
  <span class="hl">Terraform（声明式）</span><br/>
  「我要 3 台服务器」<br/>
  → 当前有 1 台？创建 2 台<br/>
  → 当前有 5 台？删除 2 台<br/>
  → 当前有 3 台？什么都不做<br/><br/>

  <span class="hl2">Ansible（过程式）</span><br/>
  「创建 3 台服务器」<br/>
  → 执行一次：3 台<br/>
  → 再执行一次：6 台！<br/>
  → （需要自己写幂等逻辑）<br/><br/>

  <em>注：Ansible 的模块大多内置幂等性，但整体思维模式是过程式的</em>
</div>

<h4>9.2 Day 0 vs Day 1-N</h4>
<table>
  <tr><th>阶段</th><th>含义</th><th>最佳工具</th></tr>
  <tr><td><strong>Day 0</strong></td><td>基础设施创建（VPC, EC2, RDS, K8s 集群）</td><td><span class="hl">Terraform</span></td></tr>
  <tr><td><strong>Day 1</strong></td><td>初始配置（安装软件, 配置服务, 部署应用）</td><td><span class="hl2">Ansible</span></td></tr>
  <tr><td><strong>Day N</strong></td><td>持续运维（更新配置, 补丁, 扩缩容）</td><td><span class="hl2">Ansible</span> / 容器编排</td></tr>
</table>

<h4>9.3 全面对比</h4>
<table>
  <tr><th>维度</th><th>Terraform</th><th>Ansible</th></tr>
  <tr><td>类型</td><td>基础设施编排</td><td>配置管理</td></tr>
  <tr><td>语言</td><td>HCL（声明式）</td><td>YAML + Jinja2（过程式）</td></tr>
  <tr><td>状态管理</td><td>有 State 文件</td><td>无状态（每次全量检查）</td></tr>
  <tr><td>Agent</td><td>不需要</td><td>不需要（SSH）</td></tr>
  <tr><td>擅长</td><td>创建/销毁云资源</td><td>配置服务器内部环境</td></tr>
  <tr><td>不擅长</td><td>服务器内部配置</td><td>云资源编排</td></tr>
  <tr><td>幂等性</td><td>天然支持</td><td>模块级别支持</td></tr>
  <tr><td>回滚</td><td>修改代码重新 apply</td><td>写反向 Playbook</td></tr>
</table>

<h4>9.4 何时用哪个？</h4>
<div class="callout tip">
  <strong>黄金搭配：Terraform + Ansible</strong><br/><br/>
  Terraform 创建基础设施 → 输出 IP/Endpoint<br/>
  → Ansible 读取 Terraform 输出 → 配置服务器<br/><br/>
  或者更现代的方式：<br/>
  Terraform 创建 K8s 集群 → Helm/ArgoCD 部署应用<br/>
  → 告别 Ansible（容器化后不需要配置管理）
</div>

<!-- ───────────── 10. Pulumi / CDK 简介 ───────────── -->
<h3>10. Pulumi / CDK 简介</h3>

<h4>10.1 用编程语言写 IaC</h4>
<p>不喜欢 HCL？可以用你熟悉的编程语言来写 IaC！</p>

<div class="diagram">
  <span class="hl">Pulumi</span> — 支持 TypeScript, Python, Go, C#, Java<br/>
  <span class="hl2">AWS CDK</span> — 支持 TypeScript, Python, Java, C#, Go<br/>
  <span class="hl3">CDKTF</span> — CDK for Terraform, 两者结合
</div>

<h4>10.2 Pulumi 示例 (TypeScript)</h4>
<pre><code>// index.ts — Pulumi 创建 VPC + EC2
import * as aws from "@pulumi/aws";
import * as pulumi from "@pulumi/pulumi";

// 创建 VPC
const vpc = new aws.ec2.Vpc("main-vpc", {
    cidrBlock: "10.0.0.0/16",
    enableDnsHostnames: true,
    tags: { Name: "pulumi-vpc" },
});

// 创建子网
const subnet = new aws.ec2.Subnet("public-subnet", {
    vpcId: vpc.id,
    cidrBlock: "10.0.1.0/24",
    mapPublicIpOnLaunch: true,
    tags: { Name: "pulumi-public" },
});

// 创建 EC2
const server = new aws.ec2.Instance("web-server", {
    ami: "ami-0abcdef1234567890",
    instanceType: "t3.micro",
    subnetId: subnet.id,
    tags: { Name: "pulumi-web" },
});

// 导出输出
export const publicIp = server.publicIp;
export const vpcId = vpc.id;
</code></pre>

<h4>10.3 AWS CDK 示例 (Python)</h4>
<pre><code># app.py — AWS CDK 创建 VPC + EC2
from aws_cdk import (
    App, Stack,
    aws_ec2 as ec2,
)
from constructs import Construct

class MyInfraStack(Stack):
    def __init__(self, scope: Construct, id: str, **kwargs):
        super().__init__(scope, id, **kwargs)

        # VPC（CDK 自动创建子网、路由表、NAT）
        vpc = ec2.Vpc(self, "MyVpc",
            max_azs=2,
            nat_gateways=1,
        )

        # EC2 实例
        instance = ec2.Instance(self, "WebServer",
            vpc=vpc,
            instance_type=ec2.InstanceType("t3.micro"),
            machine_image=ec2.MachineImage.latest_amazon_linux2(),
            vpc_subnets=ec2.SubnetSelection(
                subnet_type=ec2.SubnetType.PUBLIC
            ),
        )

app = App()
MyInfraStack(app, "MyInfra")
app.synth()
</code></pre>

<h4>10.4 Terraform HCL vs Pulumi vs CDK</h4>
<table>
  <tr><th>维度</th><th>Terraform (HCL)</th><th>Pulumi</th><th>AWS CDK</th></tr>
  <tr><td>语言</td><td>HCL</td><td>TS/Python/Go/...</td><td>TS/Python/Java/...</td></tr>
  <tr><td>状态管理</td><td>State 文件</td><td>Pulumi Cloud/自托管</td><td>CloudFormation</td></tr>
  <tr><td>云支持</td><td>多云（最广）</td><td>多云</td><td>仅 AWS</td></tr>
  <tr><td>学习曲线</td><td>需学 HCL</td><td>用你会的语言</td><td>用你会的语言</td></tr>
  <tr><td>循环/条件</td><td>有限（count/for_each）</td><td>原生语言特性</td><td>原生语言特性</td></tr>
  <tr><td>社区/生态</td><td>最大</td><td>增长中</td><td>AWS 官方支持</td></tr>
  <tr><td>测试</td><td>有限（terratest）</td><td>原生单元测试</td><td>原生断言</td></tr>
</table>

<!-- ───────────── 11. IaC + CI/CD 集成 ───────────── -->
<h3>11. IaC + CI/CD 集成</h3>

<h4>11.1 Terraform in CI/CD 工作流</h4>
<div class="diagram">
  <span class="hl">PR 创建/更新</span><br/>
  ↓ 触发 CI<br/>
  terraform fmt -check    — 格式检查<br/>
  terraform init          — 初始化<br/>
  terraform validate      — 语法校验<br/>
  terraform plan          — 生成执行计划<br/>
  ↓ 将 Plan 结果评论到 PR<br/>
  ↓ 人工 Review<br/><br/>

  <span class="hl2">PR 合并到 main</span><br/>
  ↓ 触发 CD<br/>
  terraform init<br/>
  terraform apply -auto-approve<br/>
  ↓ 基础设施变更生效
</div>

<h4>11.2 完整 GitHub Actions Workflow</h4>
<pre><code># .github/workflows/terraform.yml
name: Terraform CI/CD

on:
  pull_request:
    paths: ['infra/**']
  push:
    branches: [main]
    paths: ['infra/**']

permissions:
  contents: read
  pull-requests: write       # 评论到 PR

env:
  TF_WORKING_DIR: infra/
  AWS_REGION: ap-northeast-1

jobs:
  # ── PR 时：Plan ──
  plan:
    if: github.event_name == 'pull_request'
    runs-on: ubuntu-latest
    defaults:
      run:
        working-directory: ${{ env.TF_WORKING_DIR }}
    steps:
      - uses: actions/checkout@v4

      - name: Setup Terraform
        uses: hashicorp/setup-terraform@v3
        with:
          terraform_version: 1.7.0

      - name: Configure AWS Credentials
        uses: aws-actions/configure-aws-credentials@v4
        with:
          role-to-assume: ${{ secrets.AWS_ROLE_ARN }}
          aws-region: ${{ env.AWS_REGION }}

      - name: Terraform Format Check
        run: terraform fmt -check -recursive
        continue-on-error: true

      - name: Terraform Init
        run: terraform init

      - name: Terraform Validate
        run: terraform validate

      - name: Terraform Plan
        id: plan
        run: terraform plan -no-color -out=tfplan
        continue-on-error: true

      - name: Comment Plan on PR
        uses: actions/github-script@v7
        with:
          script: |
            const plan = `${{ steps.plan.outputs.stdout }}`;
            const truncated = plan.length > 60000
              ? plan.substring(0, 60000) + '\n... (truncated)'
              : plan;
            github.rest.issues.createComment({
              issue_number: context.issue.number,
              owner: context.repo.owner,
              repo: context.repo.repo,
              body: `## Terraform Plan\n\`\`\`\n${truncated}\n\`\`\``
            });

      - name: Plan Status
        if: steps.plan.outcome == 'failure'
        run: exit 1

  # ── 合并到 main 时：Apply ──
  apply:
    if: github.ref == 'refs/heads/main' && github.event_name == 'push'
    runs-on: ubuntu-latest
    environment: production          # 可配置审批
    defaults:
      run:
        working-directory: ${{ env.TF_WORKING_DIR }}
    steps:
      - uses: actions/checkout@v4

      - name: Setup Terraform
        uses: hashicorp/setup-terraform@v3
        with:
          terraform_version: 1.7.0

      - name: Configure AWS Credentials
        uses: aws-actions/configure-aws-credentials@v4
        with:
          role-to-assume: ${{ secrets.AWS_ROLE_ARN }}
          aws-region: ${{ env.AWS_REGION }}

      - name: Terraform Init
        run: terraform init

      - name: Terraform Apply
        run: terraform apply -auto-approve
</code></pre>

<div class="callout tip">
  <strong>进阶建议：</strong><br/>
  1. 使用 <code>tflint</code> 进行 Terraform 最佳实践检查<br/>
  2. 使用 <code>checkov</code> / <code>tfsec</code> 扫描安全问题<br/>
  3. 使用 <code>infracost</code> 在 PR 中预估成本变化<br/>
  4. 考虑使用 Atlantis / Spacelift 等 Terraform 自动化平台
</div>

<h4>11.3 IaC 安全扫描示例</h4>
<pre><code># 在 CI 中集成 checkov
- name: Run Checkov
  uses: bridgecrewio/checkov-action@v12
  with:
    directory: infra/
    framework: terraform
    soft_fail: false              # 发现问题则阻断

# checkov 能检测到的问题示例：
# ❌ S3 Bucket 未启用加密
# ❌ Security Group 开放 0.0.0.0/0 的 SSH
# ❌ RDS 未启用备份
# ❌ CloudTrail 未启用
</code></pre>
''').strip()

# ─────────────────────────────── Quiz ───────────────────────────────

cicd_quiz = [
    {
        "q": "持续交付 (Continuous Delivery) 与持续部署 (Continuous Deployment) 的核心区别是什么？",
        "opts": [
            "持续交付在部署到生产前需要手动审批，持续部署则全自动",
            "持续交付只部署到 Staging，持续部署部署到所有环境",
            "持续交付不需要测试，持续部署需要测试",
            "两者没有区别，只是命名不同"
        ],
        "ans": 0,
        "explain": "持续交付确保代码随时可发布，但部署到生产需要人工审批一键触发；持续部署则在通过所有自动化测试后直接部署到生产，完全无需人工干预。"
    },
    {
        "q": "在 GitHub Actions 中，如何让同一个 Workflow 对 Node.js 18、20、22 三个版本并行运行测试？",
        "opts": [
            "写三个独立的 Workflow 文件",
            "使用 strategy.matrix 定义版本矩阵",
            "使用 if 条件判断当前版本",
            "使用 needs 关键字串行执行三次"
        ],
        "ans": 1,
        "explain": "GitHub Actions 的 strategy.matrix 允许定义变量矩阵，自动为每个组合生成并行的 Job。例如 matrix: { node-version: [18, 20, 22] }。"
    },
    {
        "q": "金丝雀部署 (Canary Deployment) 的核心思路是什么？",
        "opts": [
            "同时运行两套完整环境，一次性切换流量",
            "先将少量流量导向新版本，观察指标正常后逐步扩大比例",
            "逐个替换旧版本实例为新版本",
            "根据用户特征将不同用户路由到不同版本"
        ],
        "ans": 1,
        "explain": "金丝雀部署的核心是先让少量流量（如 10%）试探新版本，像矿井中的金丝雀一样提前发现问题。确认安全后再逐步增加流量比例直到全量发布。"
    },
    {
        "q": "GitOps 中推荐使用 Pull 模式而非 Push 模式的主要原因是什么？",
        "opts": [
            "Pull 模式的部署速度更快",
            "Pull 模式不需要 Git 仓库",
            "Pull 模式下 CI 系统不需要持有集群凭证，安全性更高",
            "Pull 模式不需要安装任何额外工具"
        ],
        "ans": 2,
        "explain": "在 Pull 模式中，ArgoCD 等 Agent 运行在集群内部，主动从 Git 拉取配置并应用。CI 只需要 Git 仓库的写权限，不需要 Kubernetes 集群凭证，大大降低了安全风险。同时 Agent 能持续检测并修复配置漂移。"
    }
]

iac_quiz = [
    {
        "q": "Terraform 的 State 文件的主要作用是什么？",
        "opts": [
            "存储 Terraform 代码的历史版本",
            "记录代码描述的资源与云上实际资源的映射关系",
            "存储云平台的访问密钥",
            "缓存 Provider 插件以加速执行"
        ],
        "ans": 1,
        "explain": "State 文件是 Terraform 的「记忆」，它记录了每个 resource 块对应的云上实际资源 ID。Terraform 通过对比代码、State 和云上实际状态来决定需要创建、修改还是删除哪些资源。"
    },
    {
        "q": "为什么团队协作时应该使用远程 Backend（如 S3+DynamoDB）存储 Terraform State？",
        "opts": [
            "远程存储的执行速度更快",
            "远程 Backend 支持状态共享和分布式锁，防止并发冲突",
            "本地 State 文件格式与远程不同",
            "远程 Backend 可以自动修复代码错误"
        ],
        "ans": 1,
        "explain": "远程 Backend 让所有团队成员共享同一份 State（避免各自本地 State 不一致），DynamoDB 提供分布式锁（防止两人同时 apply 导致冲突），S3 还提供加密和版本控制功能。"
    },
    {
        "q": "在 Terraform vs Ansible 的对比中，「Day 0」和「Day 1-N」分别指什么？",
        "opts": [
            "Day 0 是开发阶段，Day 1-N 是测试阶段",
            "Day 0 是基础设施创建，Day 1-N 是配置管理和持续运维",
            "Day 0 是手动部署，Day 1-N 是自动化部署",
            "Day 0 是单机部署，Day 1-N 是集群部署"
        ],
        "ans": 1,
        "explain": "Day 0 指基础设施的初始创建（VPC、EC2、K8s 集群等），Terraform 最擅长这一阶段。Day 1-N 指后续的配置管理和持续运维（安装软件、更新配置、打补丁等），Ansible 更适合。现代容器化架构中，Day 1-N 常由 Helm/ArgoCD 替代。"
    },
    {
        "q": "在 CI/CD 流水线中集成 Terraform 时，PR 阶段和合并阶段分别应该执行什么操作？",
        "opts": [
            "PR 时 apply，合并时 destroy",
            "PR 时 plan（预览变更），合并时 apply（执行变更）",
            "PR 时 init，合并时 plan",
            "PR 时和合并时都执行 apply"
        ],
        "ans": 1,
        "explain": "PR 阶段运行 terraform plan 生成执行计划并评论到 PR 供团队 Review，确认变更安全后合并。合并到主分支后触发 terraform apply 实际执行变更。这样既保证了变更可见性，又确保只有经过审查的变更才会生效。"
    }
]

# ─────────────────────────────── Assemble ───────────────────────────────

data = {
    "cicd": {
        "title": "第六篇：CI/CD 流水线",
        "subtitle": "从代码提交到生产部署的自动化",
        "accent": "#4ade80",
        "bridge_in": "在前面的章节中，我们学会了用容器打包应用、用 Kubernetes 编排服务。但每次部署还是要手动构建、手动推镜像、手动 kubectl apply？这也太 2015 了吧！是时候让机器来干这些重复劳动了——欢迎来到 CI/CD 的世界，在这里，代码一提交就自动测试、自动构建、自动部署，你只需要写好代码和配置，剩下的交给流水线。",
        "bridge_out": "现在我们的代码可以自动化地从提交到上线了。但等等——流水线部署的那些服务器、网络、数据库，是谁创建的？如果还是靠手动在云控制台点点点，那我们只自动化了一半。接下来的 IaC 篇，我们将学会用代码管理基础设施，真正实现「万物皆代码」。",
        "html": cicd_html,
        "quiz": cicd_quiz
    },
    "iac": {
        "title": "第七篇：基础设施即代码 (IaC)",
        "subtitle": "用代码定义和管理一切基础设施",
        "accent": "#818cf8",
        "bridge_in": "上一篇我们用 CI/CD 流水线实现了应用的自动化部署。但流水线部署的目标环境——VPC、子网、数据库、K8s 集群——这些基础设施是怎么来的？如果答案是「登录 AWS 控制台手动创建的」，那你就是在堆雪花服务器。这一篇，我们要用代码管理基础设施，让环境的创建像 git clone 一样简单可重复。",
        "bridge_out": "恭喜！你现在掌握了 DevOps 的两大核心自动化能力：CI/CD 让应用交付自动化，IaC 让基础设施管理自动化。把它们结合起来——Terraform 在 GitHub Actions 中自动执行 Plan 和 Apply——就是现代云原生团队的标准姿势。接下来我们将进入可观测性的世界，学习如何监控和排障这些自动化构建出来的系统。",
        "html": iac_html,
        "quiz": iac_quiz
    }
}

with open("/workspace/training/vol_cicd_iac.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("✅ Written to /workspace/training/vol_cicd_iac.json")
print(f"   File size: {len(json.dumps(data, ensure_ascii=False)):,} characters")
