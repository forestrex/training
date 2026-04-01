# Kubernetes 第六课：存储与配置管理

> **前置知识**：了解 Docker 基础操作、已学习前五课（Pod、Deployment、Service 等）
>
> **本课目标**：搞懂 K8S 里数据怎么存、配置怎么管，让你的应用"有状态、有配置、有秘密"。

---

## 目录

1. [为什么需要持久化存储？](#1-为什么需要持久化存储)
2. [Volume 基础：emptyDir 和 hostPath](#2-volume-基础emptydir-和-hostpath)
3. [PV 和 PVC：正经的持久化方案](#3-pv-和-pvc正经的持久化方案)
4. [StorageClass：动态供给](#4-storageclass动态供给)
5. [ConfigMap：管理非敏感配置](#5-configmap管理非敏感配置)
6. [Secret：管理敏感信息](#6-secret管理敏感信息)
7. [综合示例：Web 应用实战](#7-综合示例web-应用实战)
8. [小测验](#8-小测验)

---

## 1. 为什么需要持久化存储？

如果你用过 Docker，应该知道：**容器重启后，容器内写入的数据就没了。**

在 K8S 里，这个问题更严重——Pod 随时可能被重新调度到另一个 Node 上：

```
场景：数据库跑在 Pod 里，Pod 挂了被重建

  时间线 ──────────────────────────────────────────────>

  Pod v1 (Node A)                Pod v2 (Node B)
  ┌──────────────┐              ┌──────────────┐
  │  MySQL       │  Pod 挂了!   │  MySQL       │
  │  写入 100 条 │ ──── X ────> │  数据：0 条  │ <-- 惨！
  │  记录       │   重新调度    │  从头开始...  │
  └──────────────┘              └──────────────┘
       数据在容器里                数据全丢了！
```

**所以我们需要一种机制，把数据存在"Pod 之外"，不管 Pod 怎么折腾，数据都还在。**

这就是 Kubernetes 存储系统要解决的核心问题。

---

## 2. Volume 基础：emptyDir 和 hostPath

K8S 里最简单的两种存储卷（Volume）类型，先拿它们热热身。

### 2.1 emptyDir：同 Pod 多容器共享临时数据

**一句话**：Pod 启动时创建一个空目录，Pod 里的所有容器都能读写它，Pod 被删除时数据也跟着没了。

**典型场景**：一个 Pod 里有两个容器，容器 A 生成日志，容器 B 读取日志来处理。

```
┌─────────────── Pod ───────────────┐
│                                    │
│  ┌──────────┐    ┌──────────┐     │
│  │ 容器 A   │    │ 容器 B   │     │
│  │ (写日志) │    │ (读日志) │     │
│  └────┬─────┘    └────┬─────┘     │
│       │               │           │
│       ▼               ▼           │
│  ┌─────────────────────────┐      │
│  │    emptyDir Volume      │      │
│  │   /shared-data/         │      │
│  └─────────────────────────┘      │
│                                    │
└────────────────────────────────────┘
     Pod 删除 → 这个目录也没了
```

**YAML 示例：**

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: shared-data-pod
spec:
  containers:
  # 容器 A：每秒写一条日志
  - name: writer
    image: busybox
    command: ["/bin/sh", "-c"]
    args:
      - while true; do
          echo "$(date) - 写入一条日志" >> /data/app.log;
          sleep 1;
        done
    volumeMounts:
    - name: shared-volume      # 引用下面定义的 volume
      mountPath: /data          # 挂载到容器的 /data 目录

  # 容器 B：持续读取日志
  - name: reader
    image: busybox
    command: ["/bin/sh", "-c", "tail -f /data/app.log"]
    volumeMounts:
    - name: shared-volume      # 同一个 volume！
      mountPath: /data

  volumes:                      # 在 Pod 级别定义 volume
  - name: shared-volume
    emptyDir: {}                # 类型：emptyDir
```

> **小提示**：`emptyDir` 还可以设置 `medium: Memory`，这样数据会存在内存里（tmpfs），速度飞快，但吃内存。

---

### 2.2 hostPath：挂载 Node 的目录

**一句话**：把 Node（宿主机）上的某个目录或文件直接挂载到 Pod 里。

```
  Node (宿主机)
  ┌─────────────────────────────────────┐
  │                                     │
  │  /var/log/app/  <── Node 上的目录   │
  │       ▲                             │
  │       │ 直接挂载                     │
  │       │                             │
  │  ┌────┴────────── Pod ──────┐       │
  │  │                          │       │
  │  │  ┌──────────┐           │       │
  │  │  │  容器    │           │       │
  │  │  │ /app/log │ ← 映射    │       │
  │  │  └──────────┘           │       │
  │  └──────────────────────────┘       │
  │                                     │
  └─────────────────────────────────────┘
```

**YAML 示例：**

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: hostpath-pod
spec:
  containers:
  - name: app
    image: nginx
    volumeMounts:
    - name: host-log
      mountPath: /app/log       # 容器内的路径
  volumes:
  - name: host-log
    hostPath:
      path: /var/log/app        # Node 宿主机上的路径
      type: DirectoryOrCreate   # 不存在就自动创建
```

> **警告**：`hostPath` 有安全隐患（容器能访问 Node 文件系统），而且 Pod 被调度到另一个 Node 后就读不到原来的数据了。**开发调试可以用，生产环境不推荐！**

---

### emptyDir vs hostPath 对比

```
┌───────────────┬──────────────────────┬──────────────────────┐
│               │     emptyDir         │     hostPath         │
├───────────────┼──────────────────────┼──────────────────────┤
│ 生命周期      │ 随 Pod 创建/销毁     │ 独立于 Pod，跟 Node  │
│ 数据持久性    │ Pod 删了就没了       │ Node 上一直在         │
│ 跨 Node       │ 不行                 │ 不行（绑定特定 Node） │
│ 适用场景      │ 临时缓存、容器间共享 │ 开发调试、读 Node 日志│
│ 生产推荐      │ 临时数据可以用       │ 不推荐               │
└───────────────┴──────────────────────┴──────────────────────┘
```

---

## 3. PV 和 PVC：正经的持久化方案

`emptyDir` 和 `hostPath` 都不够"持久"。真正的生产环境需要 **PV / PVC** 机制。

### 3.1 核心概念

先记住两个角色：

```
┌─────────────────────────────────────────────────────────────┐
│                                                             │
│  集群管理员 (Admin)              应用开发者 (Developer)      │
│       │                              │                      │
│       │ 创建                          │ 创建                 │
│       ▼                              ▼                      │
│  ┌──────────┐    自动绑定      ┌──────────┐                 │
│  │   PV     │ <────────────> │   PVC    │                 │
│  │ 一块存储 │   容量/模式匹配  │ 存储请求 │                 │
│  └──────────┘                  └──────────┘                 │
│                                      │                      │
│  PersistentVolume                    │ 被 Pod 引用          │
│  = 管理员预备好的                     ▼                      │
│    一块真实存储                  ┌──────────┐                │
│  (NFS/云盘/本地盘等)            │   Pod    │                │
│                                 └──────────┘                │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

- **PV (PersistentVolume)** = 管理员说："我这里有一块 10Gi 的存储空间，给集群用。"
- **PVC (PersistentVolumeClaim)** = 开发者说："我的应用需要 5Gi 的存储空间，帮我找一块。"
- **绑定过程**：K8S 自动帮 PVC 找一个满足条件的 PV，绑在一起。

### 3.2 绑定匹配逻辑

```
  PVC 的请求             PV 池
  ┌──────────┐     ┌──────────┐
  │ 要 5Gi   │     │ PV-A 2Gi │  ← 太小，不匹配
  │ 要 RWO   │     │ PV-B 5Gi │  ← 大小 OK
  │          │────>│   RWO    │  ← 访问模式 OK → 绑定！
  └──────────┘     │ PV-C 10Gi│  ← 也够，但先匹配最合适的
                   └──────────┘

  匹配条件：
  1. 容量：PV >= PVC 请求的大小
  2. 访问模式 (AccessModes) 要兼容
  3. StorageClass 要一致（如果指定了的话）
```

**访问模式说明：**
- `ReadWriteOnce (RWO)` — 单 Node 读写
- `ReadOnlyMany (ROX)` — 多 Node 只读
- `ReadWriteMany (RWX)` — 多 Node 读写

### 3.3 YAML 示例

**第一步：管理员创建 PV**

```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: my-pv
spec:
  capacity:
    storage: 10Gi               # 总容量 10Gi
  accessModes:
    - ReadWriteOnce             # 单 Node 读写
  persistentVolumeReclaimPolicy: Retain  # PVC 删除后 PV 保留数据
  hostPath:                     # 这里用 hostPath 做演示
    path: /mnt/data             # 实际生产会用 NFS、云盘等
```

**第二步：开发者创建 PVC**

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: my-pvc
spec:
  accessModes:
    - ReadWriteOnce             # 要求单 Node 读写
  resources:
    requests:
      storage: 5Gi              # 申请 5Gi（PV 的 10Gi >= 5Gi，OK）
```

**第三步：Pod 使用 PVC**

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: app-with-storage
spec:
  containers:
  - name: app
    image: nginx
    volumeMounts:
    - name: data-volume
      mountPath: /usr/share/nginx/html  # 挂载到容器内路径
  volumes:
  - name: data-volume
    persistentVolumeClaim:
      claimName: my-pvc                 # 引用上面创建的 PVC
```

**完整流程图：**

```
  kubectl apply           kubectl apply           kubectl apply
      │                       │                       │
      ▼                       ▼                       ▼
  ┌──────┐   绑定       ┌──────┐   引用        ┌──────┐
  │  PV  │ <─────────> │ PVC  │ <──────────── │ Pod  │
  └──┬───┘              └──────┘               └──────┘
     │
     ▼
  实际存储 (NFS / 云盘 / 本地盘)
```

---

## 4. StorageClass：动态供给

手动创建 PV 很麻烦——想象你有 100 个应用，每个都要存储，难道管理员要手动建 100 个 PV？

**StorageClass 来了：开发者只管创建 PVC，存储自动按需创建！**

```
  传统方式（静态供给）：              StorageClass（动态供给）：

  管理员手动创建 PV                   管理员只需创建 StorageClass
       │                                    │
       ▼                                    ▼
  PV-1, PV-2, PV-3 ...              ┌───────────────┐
       │                             │ StorageClass  │
       ▼                             │ (provisioner) │
  开发者创建 PVC，等待绑定            └───────┬───────┘
                                            │
                                     开发者创建 PVC
                                            │
                                            ▼
                                     StorageClass 自动创建
                                     匹配的 PV 并绑定！
```

**StorageClass YAML 示例：**

```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: fast-storage
provisioner: kubernetes.io/aws-ebs    # 不同云平台用不同 provisioner
parameters:
  type: gp3                           # AWS EBS gp3 类型
reclaimPolicy: Delete                 # PVC 删除时自动清理 PV
volumeBindingMode: WaitForFirstConsumer  # 等 Pod 调度后再创建
```

**使用 StorageClass 的 PVC：**

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: dynamic-pvc
spec:
  accessModes:
    - ReadWriteOnce
  storageClassName: fast-storage    # 指定 StorageClass 名称
  resources:
    requests:
      storage: 20Gi
```

> **就这么简单**：PVC 里写上 `storageClassName`，K8S 就会自动找对应的 StorageClass，让它背后的 provisioner 动态创建一个 PV，然后绑定。全程不需要管理员手动干预。

---

## 5. ConfigMap：管理非敏感配置

应用总有一些配置项：数据库地址、日志级别、功能开关... 把它们硬编码在镜像里？那每次改配置都要重新构建镜像，太蠢了。

**ConfigMap = K8S 里的配置文件中心，专门管理非敏感的配置数据。**

### 5.1 创建 ConfigMap

**方式一：用 kubectl 命令直接创建**

```bash
# 从键值对创建
kubectl create configmap app-config \
  --from-literal=DATABASE_HOST=mysql.default.svc \
  --from-literal=LOG_LEVEL=info \
  --from-literal=MAX_CONNECTIONS=100

# 从文件创建
kubectl create configmap nginx-config \
  --from-file=nginx.conf
```

**方式二：用 YAML 文件创建（推荐）**

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: app-config
data:
  # 简单键值对
  DATABASE_HOST: "mysql.default.svc"
  LOG_LEVEL: "info"
  MAX_CONNECTIONS: "100"

  # 也可以放一整个配置文件
  app.properties: |
    server.port=8080
    spring.datasource.url=jdbc:mysql://mysql:3306/mydb
    logging.level.root=INFO
```

### 5.2 使用 ConfigMap：挂载为环境变量

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: app-with-env
spec:
  containers:
  - name: app
    image: my-app:1.0
    env:
    # 方式 A：逐个引用
    - name: DB_HOST                    # 容器内的环境变量名
      valueFrom:
        configMapKeyRef:
          name: app-config             # ConfigMap 名称
          key: DATABASE_HOST           # ConfigMap 中的 key

    # 方式 B：一次性全部导入
    envFrom:
    - configMapRef:
        name: app-config               # 把 app-config 里所有键值都变成环境变量
```

### 5.3 使用 ConfigMap：挂载为文件

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: app-with-file
spec:
  containers:
  - name: app
    image: nginx
    volumeMounts:
    - name: config-volume
      mountPath: /etc/app-config       # 挂载目录
      readOnly: true
  volumes:
  - name: config-volume
    configMap:
      name: app-config                 # ConfigMap 名称
      # ConfigMap 里的每个 key 会变成该目录下的一个文件
      # 文件名 = key，文件内容 = value
```

挂载后容器内的效果：

```
/etc/app-config/
  ├── DATABASE_HOST        # 内容：mysql.default.svc
  ├── LOG_LEVEL            # 内容：info
  ├── MAX_CONNECTIONS      # 内容：100
  └── app.properties       # 内容：server.port=8080 ...
```

> **小技巧**：ConfigMap 挂载为文件后，如果你更新了 ConfigMap，文件内容会自动更新（可能有几十秒延迟）。但挂载为环境变量的话，需要重启 Pod 才能生效。

---

## 6. Secret：管理敏感信息

密码、API Key、TLS 证书这些东西，放在 ConfigMap 里不太合适——虽然 ConfigMap 也没加密，但 Secret 至少多了一层 base64 编码，并且 K8S 在权限控制上对 Secret 更严格。

### 6.1 Secret vs ConfigMap

```
┌──────────────────┬────────────────────┬────────────────────┐
│                  │    ConfigMap       │     Secret         │
├──────────────────┼────────────────────┼────────────────────┤
│ 用途             │ 非敏感配置         │ 敏感信息           │
│ 数据存储         │ 明文               │ base64 编码        │
│ 传输加密         │ 无特殊处理         │ 可配置加密存储     │
│ RBAC 权限        │ 普通               │ 可单独控制访问     │
│ 大小限制         │ 1 MiB              │ 1 MiB              │
│ 举例             │ 数据库地址、日志级别│ 密码、Token、证书  │
└──────────────────┴────────────────────┴────────────────────┘

  注意：base64 不是加密！只是编码！
  真正的安全要配合 RBAC + etcd 加密 + 网络策略
```

### 6.2 创建 Secret

**方式一：kubectl 命令**

```bash
# K8S 会自动帮你做 base64 编码
kubectl create secret generic db-secret \
  --from-literal=username=admin \
  --from-literal=password=S3cretP@ss!
```

**方式二：YAML 文件（需要手动 base64 编码）**

先编码：

```bash
echo -n 'admin' | base64
# 输出：YWRtaW4=

echo -n 'S3cretP@ss!' | base64
# 输出：UzNjcmV0UEBzcyE=
```

然后写 YAML：

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: db-secret
type: Opaque                      # 通用类型（最常用）
data:
  username: YWRtaW4=              # base64 编码后的 "admin"
  password: UzNjcmV0UEBzcyE=     # base64 编码后的 "S3cretP@ss!"
```

> **偷懒写法**：不想手动 base64？用 `stringData` 字段直接写明文，K8S 会自动帮你编码：
>
> ```yaml
> apiVersion: v1
> kind: Secret
> metadata:
>   name: db-secret
> type: Opaque
> stringData:                       # 注意这里是 stringData，不是 data
>   username: admin
>   password: S3cretP@ss!
> ```

### 6.3 在 Pod 中使用 Secret

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: app-with-secret
spec:
  containers:
  - name: app
    image: my-app:1.0
    env:
    # 作为环境变量引用
    - name: DB_USERNAME
      valueFrom:
        secretKeyRef:              # 注意是 secretKeyRef，不是 configMapKeyRef
          name: db-secret
          key: username
    - name: DB_PASSWORD
      valueFrom:
        secretKeyRef:
          name: db-secret
          key: password

    # 也可以挂载为文件（和 ConfigMap 类似）
    volumeMounts:
    - name: secret-volume
      mountPath: /etc/secrets
      readOnly: true
  volumes:
  - name: secret-volume
    secret:
      secretName: db-secret
```

---

## 7. 综合示例：Web 应用实战

来一个真实一点的场景：**一个 Web 应用，用 ConfigMap 读取配置，用 Secret 读取数据库密码，用 PVC 持久化日志。**

```
架构图：

  ┌──────────────────────────────────────────────────────┐
  │                     Pod                              │
  │                                                      │
  │  ┌──────────────────────────────────┐                │
  │  │         Web App 容器             │                │
  │  │                                  │                │
  │  │  环境变量（来自 ConfigMap）：     │                │
  │  │    APP_ENV=production            │                │
  │  │    LOG_LEVEL=info                │                │
  │  │                                  │                │
  │  │  环境变量（来自 Secret）：        │                │
  │  │    DB_USERNAME=admin             │                │
  │  │    DB_PASSWORD=****              │                │
  │  │                                  │                │
  │  │  挂载卷：                        │                │
  │  │    /app/config ← ConfigMap 文件  │                │
  │  │    /app/logs   ← PVC 持久化     │                │
  │  └──────────────────────────────────┘                │
  │         │                    │                       │
  └─────────┼────────────────────┼───────────────────────┘
            │                    │
            ▼                    ▼
    ┌──────────────┐    ┌──────────────────┐
    │  ConfigMap   │    │  PVC (持久化卷)  │
    │  app-config  │    │  app-logs-pvc    │
    └──────────────┘    └───────┬──────────┘
                                │
                                ▼
                        ┌──────────────┐
                        │   PV / 云盘   │
                        │  (数据持久化) │
                        └──────────────┘
```

### 第一步：创建 ConfigMap

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: webapp-config
data:
  APP_ENV: "production"
  LOG_LEVEL: "info"
  LISTEN_PORT: "8080"
  app.conf: |
    server {
      listen 8080;
      server_name localhost;
      access_log /app/logs/access.log;
      error_log  /app/logs/error.log;

      location / {
        root /usr/share/nginx/html;
      }
    }
```

### 第二步：创建 Secret

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: webapp-db-secret
type: Opaque
stringData:
  DB_USERNAME: "webapp_user"
  DB_PASSWORD: "Kub3rn3t3s!R0cks"
  DB_CONNECTION_STRING: "mysql://webapp_user:Kub3rn3t3s!R0cks@mysql:3306/webapp"
```

### 第三步：创建 PVC

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: webapp-logs-pvc
spec:
  accessModes:
    - ReadWriteOnce
  storageClassName: standard          # 使用默认 StorageClass 动态创建
  resources:
    requests:
      storage: 1Gi
```

### 第四步：创建 Deployment（把它们组合起来！）

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: webapp
spec:
  replicas: 2
  selector:
    matchLabels:
      app: webapp
  template:
    metadata:
      labels:
        app: webapp
    spec:
      containers:
      - name: webapp
        image: nginx:1.24
        ports:
        - containerPort: 8080

        # ===== 环境变量：来自 ConfigMap =====
        env:
        - name: APP_ENV
          valueFrom:
            configMapKeyRef:
              name: webapp-config
              key: APP_ENV
        - name: LOG_LEVEL
          valueFrom:
            configMapKeyRef:
              name: webapp-config
              key: LOG_LEVEL

        # ===== 环境变量：来自 Secret =====
        - name: DB_USERNAME
          valueFrom:
            secretKeyRef:
              name: webapp-db-secret
              key: DB_USERNAME
        - name: DB_PASSWORD
          valueFrom:
            secretKeyRef:
              name: webapp-db-secret
              key: DB_PASSWORD

        # ===== 挂载卷 =====
        volumeMounts:
        # ConfigMap 挂载为配置文件
        - name: config-volume
          mountPath: /etc/nginx/conf.d/
          readOnly: true
        # PVC 挂载为日志目录
        - name: logs-volume
          mountPath: /app/logs

      volumes:
      # ConfigMap 卷（只挂载 app.conf 这个 key）
      - name: config-volume
        configMap:
          name: webapp-config
          items:
          - key: app.conf
            path: default.conf        # 映射为 default.conf 文件

      # PVC 卷（持久化日志）
      - name: logs-volume
        persistentVolumeClaim:
          claimName: webapp-logs-pvc
```

### 部署和验证

```bash
# 一次性部署所有资源
kubectl apply -f webapp-config.yaml
kubectl apply -f webapp-db-secret.yaml
kubectl apply -f webapp-logs-pvc.yaml
kubectl apply -f webapp-deployment.yaml

# 检查各资源状态
kubectl get configmap webapp-config
kubectl get secret webapp-db-secret
kubectl get pvc webapp-logs-pvc
kubectl get pods -l app=webapp

# 验证环境变量是否注入成功
kubectl exec -it <pod-name> -- env | grep -E "APP_ENV|DB_USERNAME|LOG_LEVEL"

# 验证配置文件是否挂载
kubectl exec -it <pod-name> -- cat /etc/nginx/conf.d/default.conf

# 验证日志持久化（删掉 Pod 再看日志还在不在）
kubectl exec -it <pod-name> -- ls /app/logs/
kubectl delete pod <pod-name>        # 删掉 Pod
# Deployment 会自动重建 Pod
kubectl exec -it <new-pod-name> -- ls /app/logs/   # 日志还在！
```

---

## 8. 小测验

来检验一下学习成果吧！

### 题目 1

**Pod 被删除后，以下哪种 Volume 中的数据还能保留？**

A. emptyDir
B. PersistentVolumeClaim (PVC)
C. 容器内直接写入的文件
D. 以上都不会保留

### 题目 2

**ConfigMap 和 Secret 的主要区别是什么？**

A. ConfigMap 有大小限制，Secret 没有
B. Secret 数据经过 base64 编码，适合存放敏感信息，且 K8S 对其有更严格的访问控制
C. ConfigMap 只能挂载为文件，Secret 只能挂载为环境变量
D. Secret 会自动加密存储在 etcd 中，无需额外配置

### 题目 3

**关于 StorageClass，以下说法正确的是？**

A. 每个 PVC 都必须手动指定 StorageClass
B. StorageClass 可以让 K8S 根据 PVC 的需求自动创建 PV
C. StorageClass 只能用于云环境
D. StorageClass 创建的 PV 默认永远不会被删除

### 题目 4

**在 Pod 中使用 ConfigMap 挂载为环境变量后，更新 ConfigMap 的值，会发生什么？**

A. 容器内的环境变量立即自动更新
B. 需要重启 Pod 才能让容器获取到新的值
C. K8S 会自动重启 Pod 来应用新配置
D. 更新 ConfigMap 会导致 Pod 崩溃

---

### 答案

<details>
<summary>点击查看答案</summary>

**题目 1：B**
`PVC` 绑定的 `PV` 是独立于 Pod 的持久化存储，Pod 删了数据还在。`emptyDir` 的数据随 Pod 消亡而消失，容器内直接写的文件更不用说了。

**题目 2：B**
Secret 的数据会进行 base64 编码（注意不是加密！），K8S 在 RBAC 层面对 Secret 有更细粒度的访问控制。两者大小限制都是 1 MiB，都可以挂载为文件或环境变量。etcd 中的加密需要额外配置 EncryptionConfiguration，并不是默认开启的。

**题目 3：B**
StorageClass 最核心的功能就是"动态供给"——开发者只管创建 PVC，StorageClass 对应的 provisioner 会自动创建 PV。它可以用在本地环境（如 local-path-provisioner）、也可以用在云上。PVC 如果不指定 StorageClass，会使用集群的默认 StorageClass。

**题目 4：B**
ConfigMap 作为环境变量注入后，环境变量的值在容器启动时就确定了，后续更新 ConfigMap 不会影响已运行的容器。需要重启 Pod（或触发滚动更新）才能获取新值。但如果是以文件方式挂载，文件内容会自动更新（有一定延迟）。

</details>

---

## 本课小结

```
  存储部分：

  临时存储               持久化存储
  ┌──────────┐    ┌──────────────────────────────┐
  │ emptyDir │    │ PV  ←──绑定──→  PVC  ← Pod  │
  │ hostPath │    │                              │
  └──────────┘    │ StorageClass → 动态创建 PV   │
                  └──────────────────────────────┘

  配置部分：

  非敏感配置              敏感信息
  ┌──────────┐         ┌──────────┐
  │ConfigMap │         │  Secret  │
  │          │         │ (base64) │
  └────┬─────┘         └────┬─────┘
       │                    │
       ▼                    ▼
  ┌─────────────────────────────┐
  │ Pod 通过环境变量或文件挂载  │
  │ 读取配置和敏感信息          │
  └─────────────────────────────┘
```

**下一课预告**：我们将学习 StatefulSet——有状态应用的管理利器，看看 K8S 怎么管数据库这类需要稳定标识和存储的应用。

---

> **实践建议**：动手在 Minikube 或 Kind 集群里把综合示例跑一遍。亲手 `kubectl apply`、`kubectl get`、`kubectl describe`，比看十遍文档都管用！
