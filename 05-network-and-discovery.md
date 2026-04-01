# 第五课：网络与服务发现

---

## 0. 开场白

学完前几课，你已经能把应用跑在 K8S 里了。但有一个问题：

> "我的 Pod 怎么跟别的 Pod 说话？外面的用户又怎么访问我的服务？"

这就好比你开了一家商场，每个店铺（Pod）都在运营——但如果没有**指路牌**、**楼层导览图**和**大门入口**，顾客根本找不到路。

今天这节课，我们就来搞清楚 K8S 里的"路"是怎么修的。

---

## 1. K8S 网络模型：三个基本原则

K8S 的网络模型出奇地简洁，只有三个核心原则：

```
┌──────────────────────────────────────────────────────────────┐
│                  K8S 网络三大原则                              │
│                                                              │
│  原则 1: Pod 内的容器 ──── 通过 localhost 互相通信             │
│                                                              │
│  原则 2: Pod 与 Pod ────── 通过 IP 直接互通（无需 NAT）        │
│                                                              │
│  原则 3: Service ────────── 提供稳定的访问入口                 │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

### 原则 1：Pod 内容器通过 localhost 通信

还记得吗？一个 Pod 可以包含多个容器。这些容器**共享同一个网络命名空间**，就像住在同一间房子里的室友，互相喊一声就行。

```
┌─────────── Pod ──────────────┐
│                              │
│  ┌──────────┐ ┌──────────┐  │
│  │ 容器 A   │ │ 容器 B   │  │
│  │ :8080    │ │ :3306    │  │
│  └────┬─────┘ └─────┬────┘  │
│       │   localhost  │       │
│       └──────┬───────┘       │
│              │               │
│        共享网络栈             │
│       IP: 10.1.1.5          │
└──────────────────────────────┘

容器 A 访问容器 B：curl localhost:3306  ✅ 直接通！
```

> 💡 **对比 Docker：** 在 Docker Compose 里，不同容器需要通过服务名通信。
> 在 K8S 的同一个 Pod 里，直接用 `localhost` 就行，更简单！

### 原则 2：Pod 之间通过 IP 直接互通

在 K8S 集群中，**每个 Pod 都有自己的 IP 地址**，而且 Pod 之间可以直接用 IP 通信，不需要做端口映射或 NAT 转换。

```
Node 1                          Node 2
┌─────────────────┐            ┌─────────────────┐
│  ┌───────────┐  │            │  ┌───────────┐  │
│  │  Pod A    │  │            │  │  Pod C    │  │
│  │ 10.1.1.5  │──┼────────────┼──│ 10.1.2.8  │  │
│  └───────────┘  │  直接通信  │  └───────────┘  │
│  ┌───────────┐  │  无需 NAT  │  ┌───────────┐  │
│  │  Pod B    │  │            │  │  Pod D    │  │
│  │ 10.1.1.6  │──┼────────────┼──│ 10.1.2.9  │  │
│  └───────────┘  │            │  └───────────┘  │
└─────────────────┘            └─────────────────┘

Pod A 访问 Pod C：curl 10.1.2.8:8080  ✅ 跨节点也能通！
```

> ⚠️ **但是有个问题：** Pod 是随时可能重建的，重建后 IP 就变了！
> 你不能把 Pod IP 写死在代码里——这就是为什么需要 Service。

### 原则 3：Service 提供稳定的访问入口

Service 就像商场的**前台总机号码**，无论后面的员工（Pod）怎么换，电话号码不变。

```
                    ┌─────────────────┐
                    │    Service      │
  客户只记这个 ───▶ │  my-svc         │
  地址就行          │  10.96.0.100    │  ◀── 这个 IP 永远不变！
                    └───────┬─────────┘
                            │
                   负载均衡（轮询）
                   ┌────────┼────────┐
                   ▼        ▼        ▼
              ┌────────┐┌────────┐┌────────┐
              │ Pod 1  ││ Pod 2  ││ Pod 3  │
              │10.1.1.5││10.1.1.6││10.1.2.8│  ◀── 这些 IP 会变
              └────────┘└────────┘└────────┘
```

---

## 2. 四种 Service 类型详解

K8S 提供了四种 Service 类型，适用于不同场景：

| 类型 | 一句话描述 | 可从哪里访问 | 典型用途 |
|------|-----------|-------------|---------|
| **ClusterIP** | 集群内部的虚拟 IP | 仅集群内部 | 微服务之间互调 |
| **NodePort** | 在每个节点上开一个端口 | 集群外部（通过节点IP） | 开发测试 |
| **LoadBalancer** | 云厂商提供的负载均衡器 | 互联网 | 生产环境对外暴露 |
| **ExternalName** | DNS 别名，指向外部服务 | 集群内部 | 接入外部数据库等 |

### 2.1 ClusterIP（默认类型）

**最常用的类型。** 在集群内部分配一个虚拟 IP，只有集群内的 Pod 能访问。

```yaml
apiVersion: v1
kind: Service
metadata:
  name: backend-svc
spec:
  type: ClusterIP          # 默认类型，不写也行
  selector:
    app: backend            # 匹配带有 app=backend 标签的 Pod
  ports:
    - port: 80              # Service 暴露的端口
      targetPort: 8080      # Pod 实际监听的端口
```

```
集群内部
┌──────────────────────────────────────────┐
│                                          │
│  前端 Pod ──▶ backend-svc:80 ──▶ 后端Pod │
│               (ClusterIP)      :8080     │
│                                          │
└──────────────────────────────────────────┘
  集群外部 ──✘──▶ 访问不到！
```

> 🍕 **比喻：** ClusterIP 就像公司的内线电话，只有公司内部的人才能拨通。

### 2.2 NodePort

在 ClusterIP 的基础上，在**每个节点**上额外开放一个端口（范围 30000-32767）。

```yaml
apiVersion: v1
kind: Service
metadata:
  name: frontend-svc
spec:
  type: NodePort
  selector:
    app: frontend
  ports:
    - port: 80              # 集群内通过 ClusterIP:80 访问
      targetPort: 3000      # Pod 监听的端口
      nodePort: 30080       # 节点上开放的端口（不指定则随机分配）
```

```
外部用户
    │
    │  http://任意节点IP:30080
    ▼
┌────────────────────────────────────────────┐
│  Node 1 (:30080)     Node 2 (:30080)       │
│       │                   │                │
│       └───────┬───────────┘                │
│               ▼                            │
│         frontend-svc (ClusterIP:80)        │
│               │                            │
│        ┌──────┼──────┐                     │
│        ▼      ▼      ▼                     │
│     Pod 1  Pod 2  Pod 3                    │
└────────────────────────────────────────────┘
```

> 🍕 **比喻：** NodePort 就像在公司每个大门口都放了一个接待员，外人可以从任何大门进来。
>
> ⚠️ **缺点：** 端口范围有限，管理多个服务时容易混乱。生产环境一般不直接用。

### 2.3 LoadBalancer

在 NodePort 的基础上，自动向云厂商（AWS/GCP/Azure 等）申请一个负载均衡器，得到一个**外部 IP**。

```yaml
apiVersion: v1
kind: Service
metadata:
  name: web-svc
spec:
  type: LoadBalancer
  selector:
    app: web
  ports:
    - port: 80
      targetPort: 8080
```

```
互联网用户
    │
    │  http://外部IP:80  (如 http://35.201.100.50)
    ▼
┌──────────────────┐
│  云厂商           │
│  Load Balancer   │  ◀── 云厂商自动创建
│  35.201.100.50   │
└────────┬─────────┘
         │
         ▼
┌────────────────────────────────────────────┐
│  Node 1 (:30XXX)     Node 2 (:30XXX)      │
│               │                            │
│         web-svc (ClusterIP:80)             │
│               │                            │
│        ┌──────┼──────┐                     │
│        ▼      ▼      ▼                     │
│     Pod 1  Pod 2  Pod 3                    │
└────────────────────────────────────────────┘
```

> 🍕 **比喻：** LoadBalancer 就像请了一个专业的代驾（云厂商），帮你把客人从大马路上接到公司里。
>
> ⚠️ **注意：** 每个 LoadBalancer Service 会创建一个云负载均衡器，
> 是要花钱的！10 个服务就是 10 个负载均衡器。这就是为什么我们还需要 Ingress。

### 2.4 ExternalName

不创建任何代理，只是一个 **DNS 别名**，把服务名映射到一个外部域名。

```yaml
apiVersion: v1
kind: Service
metadata:
  name: my-database
spec:
  type: ExternalName
  externalName: db.example.com    # 指向外部数据库
```

```
集群内的 Pod
    │
    │  连接 my-database
    │  （DNS 解析为 db.example.com）
    ▼
┌──────────────────┐
│  外部数据库       │
│  db.example.com  │
└──────────────────┘
```

> 🍕 **比喻：** ExternalName 就像通讯录里的快捷方式——
> 你存了"公司数据库"这个名字，实际拨的是外部的号码。
>
> 💡 **适用场景：** 迁移过程中，先用 ExternalName 指向集群外的旧数据库，
> 等数据库迁移到集群内后，再改成 ClusterIP 类型。代码不用改！

---

## 3. DNS 服务发现

### 3.1 K8S 自带 DNS

K8S 集群内置了 DNS 服务（通常是 CoreDNS）。每当你创建一个 Service，**DNS 记录会自动注册**，不需要手动配置。

```
创建 Service ──▶ CoreDNS 自动注册 ──▶ 所有 Pod 都能通过名字找到它
```

### 3.2 三种访问方式

假设有一个 Service 叫 `my-svc`，在 `my-ns` 命名空间里：

| 场景 | 访问方式 | 示例 |
|------|---------|------|
| **同 Namespace** | 直接用服务名 | `http://my-svc` |
| **跨 Namespace** | 服务名.命名空间 | `http://my-svc.my-ns` |
| **完整域名(FQDN)** | 服务名.命名空间.svc.cluster.local | `http://my-svc.my-ns.svc.cluster.local` |

### 3.3 DNS 完整格式解析

```
my-svc.my-ns.svc.cluster.local
  │      │    │      │
  │      │    │      └── cluster.local = 集群的默认域名
  │      │    └── svc = 表示这是一个 Service 资源
  │      └── my-ns = 命名空间（Namespace）
  └── my-svc = 服务名（Service Name）
```

### 3.4 实际例子

假设你的集群里有这样的架构：

```
Namespace: production               Namespace: monitoring
┌────────────────────────┐         ┌────────────────────────┐
│                        │         │                        │
│  ┌──────────────────┐  │         │  ┌──────────────────┐  │
│  │ frontend-svc     │  │         │  │ grafana-svc      │  │
│  │ (前端服务)        │  │         │  │ (监控面板)        │  │
│  └────────┬─────────┘  │         │  └──────────────────┘  │
│           │             │         │                        │
│           ▼             │         └────────────────────────┘
│  ┌──────────────────┐  │
│  │ backend-svc      │  │
│  │ (后端 API)       │  │
│  └──────────────────┘  │
│                        │
└────────────────────────┘
```

```python
# frontend 调用同 Namespace 的 backend（都在 production 里）
requests.get("http://backend-svc/api/users")          # ✅ 最简单

# backend 调用不同 Namespace 的 grafana（monitoring 里）
requests.get("http://grafana-svc.monitoring/dashboard") # ✅ 加上命名空间

# 用完整域名也行（一般在调试或跨集群时使用）
requests.get("http://grafana-svc.monitoring.svc.cluster.local/dashboard") # ✅ 最完整
```

> 💡 **小贴士：** 能用短名就用短名，代码更简洁。只有在命名冲突或需要明确时才用长名。

---

## 4. Ingress：统一的入口管理

### 4.1 为什么需要 Ingress？

我们已经知道 LoadBalancer 可以对外暴露服务。但如果你有 10 个服务都要对外暴露呢？

```
没有 Ingress 的世界（钱包在哭泣）：

用户 ──▶ LB-1 ($$$) ──▶ 用户服务
用户 ──▶ LB-2 ($$$) ──▶ 商品服务
用户 ──▶ LB-3 ($$$) ──▶ 订单服务
用户 ──▶ LB-4 ($$$) ──▶ 支付服务
         ...
每个服务一个负载均衡器 = 每月账单爆炸 💥


有 Ingress 的世界（优雅且省钱）：

                  ┌───────────────────────┐
用户 ──▶ 1个LB ──▶│      Ingress          │
                  │                       │
                  │  /users  ──▶ 用户服务  │
                  │  /products──▶ 商品服务  │
                  │  /orders ──▶ 订单服务  │
                  │  /pay    ──▶ 支付服务  │
                  └───────────────────────┘
只需要 1 个负载均衡器！根据路径/域名分流
```

### 4.2 Ingress 的工作原理

Ingress 本质上是一组**路由规则**，告诉集群："当请求匹配某个域名或路径时，转发到对应的 Service。"

要让 Ingress 生效，你需要两样东西：

| 组件 | 说明 |
|------|------|
| **Ingress 资源** | 你写的 YAML 配置（路由规则） |
| **Ingress Controller** | 实际执行路由的程序（如 Nginx、Traefik） |

> 🍕 **比喻：** Ingress 资源是交通规则（"左转去A，右转去B"），
> Ingress Controller 是交警（实际指挥交通的人）。只写规则没有交警，规则也不会生效。

```
                         Ingress Controller（如 Nginx）
                         ┌──────────────────────────────┐
                         │  读取 Ingress 规则，配置路由    │
                         │                              │
 shop.example.com ──────▶│  shop.example.com            │
                         │    /        ──▶ frontend-svc │
                         │    /api     ──▶ backend-svc  │
                         │                              │
 admin.example.com ─────▶│  admin.example.com           │
                         │    /        ──▶ admin-svc    │
                         └──────────────────────────────┘
```

### 4.3 Ingress YAML 示例

```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: my-ingress
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  ingressClassName: nginx          # 使用哪个 Ingress Controller
  rules:
    # 规则 1：shop.example.com 的路由
    - host: shop.example.com
      http:
        paths:
          - path: /
            pathType: Prefix
            backend:
              service:
                name: frontend-svc   # 转发到前端服务
                port:
                  number: 80
          - path: /api
            pathType: Prefix
            backend:
              service:
                name: backend-svc    # API 请求转发到后端服务
                port:
                  number: 80

    # 规则 2：admin.example.com 的路由
    - host: admin.example.com
      http:
        paths:
          - path: /
            pathType: Prefix
            backend:
              service:
                name: admin-svc      # 转发到管理后台
                port:
                  number: 80
```

> 💡 **常见 Ingress Controller：**
> - **Nginx Ingress** — 最流行，社区资源丰富
> - **Traefik** — 配置简单，自动 HTTPS
> - **Kong** — 功能丰富，自带 API 网关能力
> - 云厂商也有自己的实现（如 AWS ALB Ingress Controller）

---

## 5. NetworkPolicy：Pod 间的"防火墙"

默认情况下，K8S 集群中所有 Pod 之间都能互相通信，这并不安全。
**NetworkPolicy** 就是 Pod 级别的防火墙，用来控制谁能访问谁。

### 5.1 为什么需要 NetworkPolicy？

```
没有 NetworkPolicy（默认）：
┌─────────────────────────────────────────┐
│  所有 Pod 互相畅通无阻                    │
│                                         │
│  前端 Pod ◄──► 后端 Pod ◄──► 数据库 Pod  │
│       ▲                         ▲       │
│       │                         │       │
│       └──── 前端能直接访问数据库？！ ──┘    │
│             这不安全！                    │
└─────────────────────────────────────────┘


有 NetworkPolicy：
┌─────────────────────────────────────────┐
│  前端 Pod ──▶ 后端 Pod ──▶ 数据库 Pod    │
│       ✅          ✅                     │
│  前端 Pod ──✘──▶ 数据库 Pod              │
│       ❌ 被拒绝！                        │
│                                         │
│  只有后端才能访问数据库，更安全！           │
└─────────────────────────────────────────┘
```

### 5.2 NetworkPolicy 示例

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: db-allow-backend-only
  namespace: production
spec:
  podSelector:
    matchLabels:
      app: database              # 这条策略作用于数据库 Pod
  policyTypes:
    - Ingress                    # 控制入站流量
  ingress:
    - from:
        - podSelector:
            matchLabels:
              app: backend       # 只允许 backend Pod 访问
      ports:
        - protocol: TCP
          port: 5432             # 只开放 PostgreSQL 端口
```

> ⚠️ **注意：** NetworkPolicy 需要网络插件（CNI）支持，比如 Calico、Cilium。
> 默认的 kubenet 或某些简单的 CNI 不支持 NetworkPolicy。

---

## 6. 全景图：外部流量到达 Pod 的完整路径

终于到了把所有知识串起来的时候！来看一个完整的流量路径：

```
用户在浏览器输入: https://shop.example.com/api/products

    ┌──────────────┐
    │   用户浏览器   │
    │  (互联网)     │
    └──────┬───────┘
           │
           │ ① DNS 解析 shop.example.com → 负载均衡器 IP
           ▼
    ┌──────────────┐
    │  云负载均衡器  │
    │  (Layer 4)   │
    │  35.201.x.x  │
    └──────┬───────┘
           │
           │ ② 流量到达集群节点
           ▼
    ┌──────────────────────────────────────────────────┐
    │                   K8S 集群                        │
    │                                                  │
    │  ┌──────────────────────────────────────┐        │
    │  │  Ingress Controller (Nginx Pod)      │        │
    │  │                                      │        │
    │  │  ③ 匹配规则:                          │        │
    │  │     host: shop.example.com           │        │
    │  │     path: /api  ──▶ backend-svc      │        │
    │  └──────────────┬───────────────────────┘        │
    │                 │                                │
    │                 │ ④ 转发到 Service                │
    │                 ▼                                │
    │  ┌──────────────────────────────────────┐        │
    │  │  Service: backend-svc                │        │
    │  │  ClusterIP: 10.96.0.100              │        │
    │  │                                      │        │
    │  │  ⑤ 负载均衡，选一个健康的 Pod          │        │
    │  └───────┬──────────┬───────────────────┘        │
    │          │          │                            │
    │          ▼          ▼                            │
    │  ┌────────────┐ ┌────────────┐                   │
    │  │ backend    │ │ backend    │                   │
    │  │ Pod 1      │ │ Pod 2      │                   │
    │  │ 10.1.1.5   │ │ 10.1.2.8   │                   │
    │  │            │ │            │                   │
    │  │ ⑥ 处理请求 │ │            │                   │
    │  │   返回响应  │ │            │                   │
    │  └────────────┘ └────────────┘                   │
    │                                                  │
    │  ┌────────────────────────────────┐              │
    │  │ NetworkPolicy:                 │              │
    │  │ ⑦ 如果 Pod 要访问数据库，       │              │
    │  │    NetworkPolicy 检查是否放行   │              │
    │  └────────────────────────────────┘              │
    │                                                  │
    └──────────────────────────────────────────────────┘
           │
           │ ⑧ 响应原路返回
           ▼
    ┌──────────────┐
    │   用户浏览器   │
    │  看到商品列表  │
    └──────────────┘
```

**一句话总结流量路径：**

```
用户 → DNS → 负载均衡器 → Ingress Controller → Service → Pod
```

---

## 7. 常用排查命令速查

在网络出问题时，这些命令能帮你快速定位：

```bash
# 查看所有 Service
kubectl get svc -A

# 查看 Service 详情（含 Endpoints，即对应的 Pod IP 列表）
kubectl describe svc backend-svc

# 查看 Endpoints（Service 实际关联的 Pod）
kubectl get endpoints backend-svc

# 查看 Ingress 规则
kubectl get ingress
kubectl describe ingress my-ingress

# 查看 NetworkPolicy
kubectl get networkpolicy -n production

# 在 Pod 里测试 DNS 解析
kubectl exec -it my-pod -- nslookup backend-svc

# 在 Pod 里测试连通性
kubectl exec -it my-pod -- curl http://backend-svc/api/health

# 查看 CoreDNS 日志（排查 DNS 问题）
kubectl logs -n kube-system -l k8s-app=kube-dns
```

---

## 8. 本课知识全景总结

```
┌─────────────────────────────────────────────────────────────────┐
│                    K8S 网络全景图                                 │
│                                                                 │
│  外部访问                                                        │
│  ════════                                                       │
│  Ingress ─────── 基于域名/路径路由（省钱，统一入口）                │
│  LoadBalancer ── 云厂商负载均衡器（每个 Service 一个）              │
│  NodePort ────── 节点端口（开发测试用）                            │
│                                                                 │
│  内部通信                                                        │
│  ════════                                                       │
│  ClusterIP ──── 集群内部虚拟 IP（默认类型）                        │
│  DNS 发现 ───── my-svc.my-ns.svc.cluster.local                  │
│  ExternalName ─ DNS 别名，指向外部服务                             │
│                                                                 │
│  安全控制                                                        │
│  ════════                                                       │
│  NetworkPolicy ─ Pod 级别的防火墙规则                              │
│                                                                 │
│  Pod 内部                                                        │
│  ═══════                                                        │
│  localhost ───── 同 Pod 内容器直接通信                              │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 9. 小测验

来检验一下你对本课内容的掌握吧！

### 题目 1

**在同一个 Pod 内，容器 A（端口 8080）和容器 B（端口 3306）之间如何通信？**

A. 通过 Service 名称访问  
B. 通过 Pod IP 访问  
C. 通过 `localhost` 访问  
D. 无法通信，必须在不同 Pod 中  

### 题目 2

**你有一个名为 `order-svc` 的 Service 在 `shop` 命名空间中。你从 `payment` 命名空间中的一个 Pod 访问它，应该用哪个地址？**

A. `http://order-svc`  
B. `http://order-svc.shop`  
C. `http://order-svc.payment`  
D. `http://shop.order-svc`  

### 题目 3

**以下哪种 Service 类型不会创建 ClusterIP？**

A. NodePort  
B. LoadBalancer  
C. ExternalName  
D. 以上都会创建 ClusterIP  

### 题目 4

**公司有 20 个微服务需要对外暴露 HTTP 接口，最经济合理的方案是？**

A. 创建 20 个 LoadBalancer 类型的 Service  
B. 创建 20 个 NodePort 类型的 Service  
C. 创建 1 个 Ingress，按域名/路径路由到 20 个 ClusterIP Service  
D. 让所有用户直接用 Pod IP 访问  

---

### 📝 答案

<details>
<summary>点击查看答案</summary>

**题目 1：C**  
同一个 Pod 内的容器共享网络命名空间，通过 `localhost` 直接通信。容器 A 访问容器 B 只需要 `localhost:3306`。

**题目 2：B**  
跨 Namespace 访问时，需要使用 `服务名.命名空间` 的格式。完整写法是 `http://order-svc.shop.svc.cluster.local`，简写为 `http://order-svc.shop`。

**题目 3：C**  
ExternalName 类型的 Service 只是一个 DNS CNAME 别名，不会分配 ClusterIP。而 NodePort 和 LoadBalancer 都是在 ClusterIP 的基础上扩展的。

**题目 4：C**  
使用 Ingress 可以通过一个入口（一个负载均衡器）管理所有路由规则，既省钱又便于统一管理。20 个 LoadBalancer 太贵，NodePort 难管理，直接用 Pod IP 完全不可靠。

</details>

---

## 下节预告

> **第六课：配置管理与密钥** — 学习如何使用 ConfigMap 和 Secret 管理应用配置和敏感信息，
> 让你的容器化应用做到"镜像不变，配置可变"。

---

> 📌 **记住这句话：** 在 K8S 的世界里，不要记 IP，要记名字。
> Service + DNS 就是你在集群里的通讯录。
