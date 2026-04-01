# Kubernetes 第四课：动手实践 — 用 YAML 描述应用

> **前置知识**：你已经会用 Docker 跑容器了，现在我们来学习如何用 YAML 文件告诉 Kubernetes "我想要什么样的应用"。

---

## 目录

1. [YAML 基础语法速览](#1-yaml-基础语法速览)
2. [K8S YAML 的四大核心字段](#2-k8s-yaml-的四大核心字段)
3. [手写 Deployment YAML（逐行注释）](#3-手写-deployment-yaml逐行注释)
4. [手写 Service YAML — ClusterIP 类型](#4-手写-service-yaml--clusterip-类型)
5. [手写 Service YAML — NodePort 类型](#5-手写-service-yaml--nodeport-类型)
6. [kubectl 常用命令速查表](#6-kubectl-常用命令速查表)
7. [完整部署流程演示](#7-完整部署流程演示)
8. [滚动更新示例](#8-滚动更新示例)
9. [小测验](#9-小测验)

---

## 1. YAML 基础语法速览

YAML 是一种简洁的数据格式，Kubernetes 用它来描述"期望状态"。  
记住三条核心规则就够了：

### 1.1 缩进 = 层级关系

```yaml
# 用空格缩进（通常 2 个空格），绝对不要用 Tab！
parent:
  child: value        # child 是 parent 的下级
  another_child: 123  # another_child 也是 parent 的下级
```

### 1.2 键值对 = 冒号后面跟空格

```yaml
name: nginx           # 键: 值（冒号后面必须有空格）
replicas: 3           # 值可以是字符串、数字、布尔值
enabled: true
```

### 1.3 列表 = 短横线开头

```yaml
fruits:
  - apple             # 列表项 1
  - banana            # 列表项 2
  - cherry            # 列表项 3

# 也可以写复杂对象的列表
ports:
  - name: http
    port: 80
  - name: https
    port: 443
```

> **小提示**：写 YAML 最常见的错误就是缩进不对。建议用 VS Code 并安装 YAML 插件，它会自动帮你检查格式。

---

## 2. K8S YAML 的四大核心字段

**每一个** Kubernetes 资源文件都有这四个顶层字段，就像身份证上的固定栏位一样：

```
+--------------------------------------------------------------+
|                  K8S YAML 文件结构                             |
+--------------------------------------------------------------+
|                                                              |
|  apiVersion: apps/v1        <-- 用哪个 API 版本？             |
|                                                              |
|  kind: Deployment           <-- 这是什么类型的资源？           |
|                                                              |
|  metadata:                  <-- 元数据（名字、标签等）          |
|    name: my-app                                              |
|    labels:                                                   |
|      app: my-app                                             |
|                                                              |
|  spec:                      <-- 具体规格（你想要什么？）        |
|    replicas: 3                                               |
|    ...                                                       |
|                                                              |
+--------------------------------------------------------------+
```

逐个解释：

| 字段 | 作用 | 类比 |
|------|------|------|
| `apiVersion` | 告诉 K8S 用哪套 API 来理解这个文件 | 选择表格模板的版本 |
| `kind` | 资源的类型（Pod / Deployment / Service …） | 我要创建一个什么东西 |
| `metadata` | 资源的身份信息：名字、标签、命名空间 | 身份证上的姓名、籍贯 |
| `spec` | 期望状态的详细描述 | 你具体想怎么配置它 |

**常见 apiVersion 速查**：

```
Pod, Service, ConfigMap  -->  v1
Deployment, ReplicaSet   -->  apps/v1
Ingress                  -->  networking.k8s.io/v1
```

---

## 3. 手写 Deployment YAML（逐行注释）

下面我们来手写一个 Deployment，部署 **3 个 nginx:1.24 副本**，容器监听 **80 端口**。

```yaml
# ============================================================
# 文件名: nginx-deployment.yaml
# 作用:   部署 3 个 nginx 副本
# ============================================================

apiVersion: apps/v1           # API 版本，Deployment 固定写 apps/v1
kind: Deployment              # 资源类型：Deployment（无状态应用部署）

metadata:                     # ---------- 元数据部分 ----------
  name: nginx-deployment      # Deployment 的名字（集群内唯一标识）
  labels:                     # 标签：用于分类和筛选
    app: nginx                # 自定义标签 app=nginx

spec:                         # ---------- 规格部分 ----------
  replicas: 3                 # 期望副本数：告诉 K8S "我要 3 个 Pod"

  selector:                   # 选择器：Deployment 靠什么找到它管理的 Pod？
    matchLabels:              #   通过匹配标签来找
      app: nginx              #   找 app=nginx 的 Pod

  template:                   # Pod 模板：每个副本长什么样？
    metadata:                 #   Pod 的元数据
      labels:                 #   Pod 的标签（必须和 selector 匹配！）
        app: nginx            #     app=nginx（与上面的 selector 对应）

    spec:                     #   Pod 的规格
      containers:             #   容器列表（一个 Pod 可以有多个容器）
        - name: nginx         #   容器名称
          image: nginx:1.24   #   使用的镜像（Docker Hub 上的 nginx 1.24）
          ports:              #   端口配置
            - containerPort: 80   # 容器内部监听的端口
```

**它们之间的关系一图看懂**：

```
+-- Deployment (nginx-deployment) --------------------------------+
|   replicas: 3                                                   |
|   selector: app=nginx                                           |
|                                                                 |
|   +-- Pod 模板 (template) -----------------------------------+  |
|   |   labels: app=nginx                                      |  |
|   |                                                          |  |
|   |   +-- Container ------+                                  |  |
|   |   |  name: nginx      |                                  |  |
|   |   |  image: nginx:1.24|                                  |  |
|   |   |  port: 80         |                                  |  |
|   |   +-------------------+                                  |  |
|   +----------------------------------------------------------+  |
|                                                                 |
|   根据模板创建:                                                  |
|     [Pod 1: nginx]  [Pod 2: nginx]  [Pod 3: nginx]              |
+-----------------------------------------------------------------+
```

> **关键点**：`selector.matchLabels` 和 `template.metadata.labels` 必须一致！  
> 否则 Deployment 找不到自己创建的 Pod，会报错。

---

## 4. 手写 Service YAML — ClusterIP 类型

Pod 的 IP 会变（重启后换 IP），所以我们需要 Service 来提供一个**稳定的访问入口**。

ClusterIP 是默认类型，只能在**集群内部**访问。

```yaml
# ============================================================
# 文件名: nginx-service-clusterip.yaml
# 作用:   为 nginx Pod 提供集群内部的稳定访问入口
# ============================================================

apiVersion: v1                # API 版本，Service 固定写 v1
kind: Service                 # 资源类型：Service（服务）

metadata:                     # ---------- 元数据部分 ----------
  name: nginx-service         # Service 的名字
  labels:                     # 标签（可选，方便管理）
    app: nginx

spec:                         # ---------- 规格部分 ----------
  type: ClusterIP             # Service 类型：ClusterIP（集群内部访问）
                              #   这是默认值，不写也行

  selector:                   # 选择器：这个 Service 把流量转发给谁？
    app: nginx                #   转发给标签为 app=nginx 的所有 Pod

  ports:                      # 端口映射
    - protocol: TCP           # 协议：TCP
      port: 80                # Service 对外暴露的端口（集群内访问用这个）
      targetPort: 80          # 转发到 Pod 内部的端口（容器的 containerPort）
```

**ClusterIP 工作原理**：

```
集群内部的其他 Pod
        |
        | 访问 nginx-service:80
        v
+-- Service (ClusterIP: 10.96.xxx.xxx) --+
|   nginx-service:80                     |
|                                        |
|   负载均衡，轮询分发请求                  |
+----+----------+----------+-------------+
     |          |          |
     v          v          v
  [Pod 1]    [Pod 2]    [Pod 3]
  :80        :80        :80
```

> **提示**：集群内的 Pod 可以通过 `nginx-service` 这个 DNS 名称直接访问，  
> 不需要记 IP 地址！例如 `curl http://nginx-service:80`

---

## 5. 手写 Service YAML — NodePort 类型

如果你想从**集群外部**（比如你的浏览器）访问应用，就需要 NodePort。

```yaml
# ============================================================
# 文件名: nginx-service-nodeport.yaml
# 作用:   让集群外部也能访问 nginx
# ============================================================

apiVersion: v1                # API 版本
kind: Service                 # 资源类型

metadata:                     # ---------- 元数据部分 ----------
  name: nginx-nodeport        # Service 名字

spec:                         # ---------- 规格部分 ----------
  type: NodePort              # Service 类型：NodePort（节点端口，外部可访问）

  selector:                   # 选择器：转发给谁？
    app: nginx                #   转发给 app=nginx 的 Pod

  ports:                      # 端口映射（三个端口的关系要搞清楚！）
    - protocol: TCP           # 协议
      port: 80                # Service 内部端口（集群内访问用）
      targetPort: 80          # Pod 容器端口（最终目的地）
      nodePort: 30080         # 节点端口（外部访问用，范围 30000-32767）
```

**三个端口的关系**：

```
外部用户 (浏览器)
     |
     | http://<节点IP>:30080          <-- nodePort（外部入口）
     v
+-- Node (K8S 节点) -----------------------------------------+
|                                                            |
|   +-- Service (nginx-nodeport) -------------------------+  |
|   |   port: 80                   <-- port（集群内入口）    |  |
|   |                                                     |  |
|   |   转发到 Pod                                         |  |
|   +----+----------+----------+--------------------------+  |
|        |          |          |                             |
|        v          v          v                             |
|     [Pod 1]    [Pod 2]    [Pod 3]                          |
|     :80        :80        :80    <-- targetPort（容器端口） |
+------------------------------------------------------------+

简单记忆：
  nodePort   = 大门（外部进来）    范围: 30000 ~ 32767
  port       = 前台（集群内路由）
  targetPort = 办公室（容器实际端口）
```

---

## 6. kubectl 常用命令速查表

写完 YAML 文件，你需要用 `kubectl` 把它交给 K8S 集群执行。  
以下是最常用的 6 个命令：

```
+------------------------------------------------------------------------+
|                    kubectl 常用命令速查表                                 |
+------------------------------------------------------------------------+
|                                                                        |
|  创建 / 更新资源                                                        |
|  ┌──────────────────────────────────────────────────────────────────┐   |
|  │ kubectl apply -f <文件名.yaml>                                   │   |
|  │   例: kubectl apply -f nginx-deployment.yaml                    │   |
|  │   说明: 创建或更新资源，推荐用 apply 而不是 create                  │   |
|  └──────────────────────────────────────────────────────────────────┘   |
|                                                                        |
|  查看资源列表                                                           |
|  ┌──────────────────────────────────────────────────────────────────┐   |
|  │ kubectl get <资源类型>                                           │   |
|  │   例: kubectl get pods                 # 查看所有 Pod            │   |
|  │   例: kubectl get deployments          # 查看所有 Deployment     │   |
|  │   例: kubectl get svc                  # 查看所有 Service        │   |
|  │   例: kubectl get all                  # 查看所有资源             │   |
|  │   加 -o wide 看更多详情:  kubectl get pods -o wide               │   |
|  └──────────────────────────────────────────────────────────────────┘   |
|                                                                        |
|  查看资源详情                                                           |
|  ┌──────────────────────────────────────────────────────────────────┐   |
|  │ kubectl describe <资源类型> <资源名>                              │   |
|  │   例: kubectl describe pod nginx-deployment-abc123               │   |
|  │   说明: 显示事件、状态、配置等详细信息，排错必备！                    │   |
|  └──────────────────────────────────────────────────────────────────┘   |
|                                                                        |
|  查看日志                                                               |
|  ┌──────────────────────────────────────────────────────────────────┐   |
|  │ kubectl logs <Pod名>                                            │   |
|  │   例: kubectl logs nginx-deployment-abc123                      │   |
|  │   加 -f 实时跟踪:  kubectl logs -f nginx-deployment-abc123      │   |
|  │   多容器指定:       kubectl logs <Pod名> -c <容器名>             │   |
|  └──────────────────────────────────────────────────────────────────┘   |
|                                                                        |
|  删除资源                                                               |
|  ┌──────────────────────────────────────────────────────────────────┐   |
|  │ kubectl delete -f <文件名.yaml>      # 按文件删除（推荐）         │   |
|  │ kubectl delete <资源类型> <资源名>     # 按名字删除               │   |
|  │   例: kubectl delete deployment nginx-deployment                │   |
|  └──────────────────────────────────────────────────────────────────┘   |
|                                                                        |
+------------------------------------------------------------------------+
```

**额外实用命令**：

```bash
# 快速编辑正在运行的资源（不推荐生产环境使用）
kubectl edit deployment nginx-deployment

# 查看滚动更新状态
kubectl rollout status deployment nginx-deployment

# 回滚到上一个版本
kubectl rollout undo deployment nginx-deployment

# 进入 Pod 内部调试
kubectl exec -it <Pod名> -- /bin/bash
```

---

## 7. 完整部署流程演示

让我们把前面写的 YAML 文件用起来！以下是从零到访问的完整流程：

### 第一步：创建 YAML 文件

确保你有以下两个文件（前面已经写好了）：
- `nginx-deployment.yaml`（Deployment，3 副本）
- `nginx-service-nodeport.yaml`（NodePort Service）

### 第二步：部署应用

```bash
# 应用 Deployment 配置
$ kubectl apply -f nginx-deployment.yaml
deployment.apps/nginx-deployment created

# 应用 Service 配置
$ kubectl apply -f nginx-service-nodeport.yaml
service/nginx-nodeport created
```

> **小技巧**：也可以一次性应用整个目录：`kubectl apply -f ./`

### 第三步：查看 Pod 状态

```bash
$ kubectl get pods
NAME                                READY   STATUS    RESTARTS   AGE
nginx-deployment-7c5b8c6dbb-abc12   1/1     Running   0          30s
nginx-deployment-7c5b8c6dbb-def34   1/1     Running   0          30s
nginx-deployment-7c5b8c6dbb-ghi56   1/1     Running   0          30s
```

```
状态说明:
  Pending      --> 等待调度中（还没分配到节点）
  ContainerCreating --> 正在拉取镜像 / 创建容器
  Running      --> 正常运行中 ✓
  Error        --> 出错了，用 describe 查看原因
  CrashLoopBackOff --> 容器反复崩溃重启

正常启动流程:
  Pending --> ContainerCreating --> Running
```

### 第四步：查看 Deployment 状态

```bash
$ kubectl get deployments
NAME               READY   UP-TO-DATE   AVAILABLE   AGE
nginx-deployment   3/3     3            3           1m
```

```
字段含义:
  READY      = 就绪数/期望数    3/3 表示 3 个都就绪了 ✓
  UP-TO-DATE = 已更新到最新版本的 Pod 数量
  AVAILABLE  = 可用的 Pod 数量
```

### 第五步：查看 Service 状态

```bash
$ kubectl get svc
NAME             TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)        AGE
kubernetes       ClusterIP   10.96.0.1       <none>        443/TCP        10d
nginx-nodeport   NodePort    10.96.123.45    <none>        80:30080/TCP   1m
```

### 第六步：访问应用

```bash
# 在集群内部访问（使用 ClusterIP）
$ curl http://10.96.123.45:80

# 从外部访问（使用 NodePort）
# 先获取节点 IP
$ kubectl get nodes -o wide
# 然后浏览器打开: http://<节点IP>:30080
```

**完整流程一览**：

```
  编写 YAML          部署到集群           查看状态             访问应用
+------------+    +-------------+    +---------------+    +-------------+
| deployment |    | kubectl     |    | kubectl get   |    | curl 或     |
| .yaml      |--->| apply -f    |--->| pods/svc/     |--->| 浏览器访问   |
| service    |    | xxx.yaml    |    | deployments   |    | NodePort    |
| .yaml      |    |             |    |               |    |             |
+------------+    +-------------+    +---------------+    +-------------+
     你写的           交给 K8S          确认一切正常           大功告成！
```

---

## 8. 滚动更新示例

现在我们想把 nginx 从 **1.24** 升级到 **1.25**。  
K8S 的滚动更新会**逐步替换** Pod，保证服务不中断！

### 方法一：修改 YAML 文件后重新 apply

```yaml
# 修改 nginx-deployment.yaml 中的镜像版本
# 把这一行:
          image: nginx:1.24
# 改成:
          image: nginx:1.25
```

```bash
# 重新应用
$ kubectl apply -f nginx-deployment.yaml
deployment.apps/nginx-deployment configured    # 注意：是 configured 不是 created
```

### 方法二：命令行直接更新（快速但不推荐生产使用）

```bash
$ kubectl set image deployment/nginx-deployment nginx=nginx:1.25
deployment.apps/nginx-deployment image updated
```

### 滚动更新过程

```bash
# 实时观察更新过程
$ kubectl rollout status deployment nginx-deployment
Waiting for deployment "nginx-deployment" rollout to finish: 1 out of 3 new replicas have been updated...
Waiting for deployment "nginx-deployment" rollout to finish: 2 out of 3 new replicas have been updated...
Waiting for deployment "nginx-deployment" rollout to finish: 1 old replicas are pending termination...
deployment "nginx-deployment" successfully rolled out
```

**K8S 滚动更新的过程（逐步替换，不停机）**：

```
初始状态 (nginx:1.24):
  [Pod 1 v1.24]  [Pod 2 v1.24]  [Pod 3 v1.24]
  ===运行中===    ===运行中===    ===运行中===

第一步: 创建 1 个新 Pod，等它就绪
  [Pod 1 v1.24]  [Pod 2 v1.24]  [Pod 3 v1.24]  [Pod 4 v1.25]
  ===运行中===    ===运行中===    ===运行中===    ...启动中...

第二步: 新 Pod 就绪后，终止 1 个旧 Pod
  [Pod 1 v1.24]  [Pod 2 v1.24]  ~~终止中~~     [Pod 4 v1.25]
  ===运行中===    ===运行中===                   ===运行中===

第三步: 继续创建新 Pod，终止旧 Pod
  [Pod 1 v1.24]  ~~终止中~~     [Pod 4 v1.25]  [Pod 5 v1.25]
  ===运行中===                   ===运行中===    ...启动中...

第四步: 继续...
  ~~终止中~~     [Pod 4 v1.25]  [Pod 5 v1.25]  [Pod 6 v1.25]
                 ===运行中===    ===运行中===    ...启动中...

最终状态 (nginx:1.25):
  [Pod 4 v1.25]  [Pod 5 v1.25]  [Pod 6 v1.25]
  ===运行中===    ===运行中===    ===运行中===

整个过程中，始终有 Pod 在提供服务，用户无感知！
```

### 如果更新出问题？一键回滚！

```bash
# 查看更新历史
$ kubectl rollout history deployment nginx-deployment
REVISION  CHANGE-CAUSE
1         <none>          # 最初的 nginx:1.24
2         <none>          # 更新后的 nginx:1.25

# 回滚到上一个版本
$ kubectl rollout undo deployment nginx-deployment
deployment.apps/nginx-deployment rolled back

# 回滚到指定版本
$ kubectl rollout undo deployment nginx-deployment --to-revision=1
```

> **滚动更新的默认策略**：  
> - `maxUnavailable: 25%` — 更新过程中最多有 25% 的 Pod 不可用  
> - `maxSurge: 25%` — 更新过程中最多额外多出 25% 的 Pod  
> 这保证了更新期间服务始终可用。

---

## 9. 小测验

检验一下你学到了多少！

---

### 题目 1：YAML 格式

**在 YAML 文件中，缩进应该使用什么？**

- A) Tab 键
- B) 空格（通常 2 个或 4 个）
- C) Tab 和空格混合使用
- D) 无所谓，都可以

<details>
<summary>点击查看答案</summary>

**答案：B**

YAML 规范要求使用**空格**进行缩进，**严禁使用 Tab**。Kubernetes 中通常约定使用 2 个空格缩进。Tab 和空格混合使用会导致解析错误，这是新手最常犯的错误之一。

</details>

---

### 题目 2：四大核心字段

**以下哪个不是 K8S YAML 的四大核心顶层字段？**

- A) apiVersion
- B) kind
- C) replicas
- D) metadata

<details>
<summary>点击查看答案</summary>

**答案：C**

四大核心顶层字段是：`apiVersion`、`kind`、`metadata`、`spec`。`replicas` 不是顶层字段，它是 `spec` 下面的一个子字段，用于指定 Deployment 的副本数。

</details>

---

### 题目 3：Service 端口

**在 NodePort 类型的 Service 中，`nodePort` 的有效范围是？**

- A) 1 ~ 65535
- B) 80 ~ 443
- C) 30000 ~ 32767
- D) 8000 ~ 9999

<details>
<summary>点击查看答案</summary>

**答案：C**

NodePort 的端口范围默认是 **30000 ~ 32767**。这是 Kubernetes 的默认配置，目的是避免与系统常用端口冲突。如果你不指定 `nodePort`，K8S 会在这个范围内随机分配一个。

</details>

---

### 题目 4：滚动更新

**执行滚动更新时，Kubernetes 会怎么做？**

- A) 一次性停掉所有旧 Pod，再启动新 Pod（有停机时间）
- B) 逐步创建新 Pod 并终止旧 Pod，保证始终有 Pod 可用
- C) 只更新第一个 Pod，其余保持不变
- D) 删除 Deployment，然后创建一个全新的 Deployment

<details>
<summary>点击查看答案</summary>

**答案：B**

Kubernetes 的滚动更新策略（RollingUpdate）会**逐步**创建新版本的 Pod，并在新 Pod 就绪后才终止旧 Pod。整个过程中始终保持足够数量的 Pod 在运行，确保服务不中断。这就是 K8S 的一大核心优势——**零停机更新**。

</details>

---

## 本课小结

```
+------------------------------------------------------------------+
|                         本课知识点回顾                              |
+------------------------------------------------------------------+
|                                                                  |
|  1. YAML 基础:  缩进用空格，冒号后有空格，短横线表示列表            |
|                                                                  |
|  2. 四大字段:   apiVersion / kind / metadata / spec              |
|                                                                  |
|  3. Deployment: 管理 Pod 副本，支持滚动更新和回滚                  |
|                                                                  |
|  4. Service:    为 Pod 提供稳定访问入口                            |
|     - ClusterIP:  集群内部访问                                    |
|     - NodePort:   外部访问（nodePort: 30000~32767）               |
|                                                                  |
|  5. kubectl:    apply / get / describe / logs / delete            |
|                                                                  |
|  6. 滚动更新:   修改镜像版本 → apply → K8S 自动逐步替换            |
|     出问题？    kubectl rollout undo 一键回滚                      |
|                                                                  |
+------------------------------------------------------------------+
```

> **下一课预告**：我们将学习 ConfigMap 和 Secret — 如何优雅地管理应用配置和敏感信息。

---

*Happy YAML-ing!* 🚀
