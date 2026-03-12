# Kubernetes 部署指南

## 前置要求

- Kubernetes 集群（版本 >= 1.20）
- kubectl 命令行工具
- Helm 3.x（可选）
- Ingress Controller（如 NGINX Ingress）
- Cert Manager（用于自动 TLS 证书）

## 快速部署

### 1. 创建命名空间和资源

```bash
# 应用所有配置
kubectl apply -f k8s/deployment.yaml

# 验证部署
kubectl get all -n tarotcards
```

### 2. 配置 Secret

修改 `k8s/deployment.yaml` 中的 Secret，或使用 kubectl 创建：

```bash
kubectl create secret generic tarot-backend-secret \
  --from-literal=OPENAI_API_KEY=your_actual_api_key \
  -n tarotcards
```

### 3. 更新镜像

```bash
# 构建并推送镜像到仓库
docker build -f Dockerfile.prod -t your-registry/tarot-backend:v1.0.0 .
docker push your-registry/tarot-backend:v1.0.0

# 更新部署镜像
kubectl set image deployment/tarot-backend \
  backend=your-registry/tarot-backend:v1.0.0 \
  -n tarotcards
```

## 资源配置说明

### Deployment
- **副本数**: 2（生产环境建议 3+）
- **资源限制**:
  - CPU: 500m (请求) / 1000m (限制)
  - 内存: 512Mi (请求) / 1Gi (限制)
- **健康检查**:
  - 存活探针：30秒延迟，10秒间隔
  - 就绪探针：10秒延迟，5秒间隔

### Service
- **类型**: ClusterIP（集群内部访问）
- **端口**: 7100

### Ingress
- **域名**: api.tarotcards.example.com（需修改为实际域名）
- **TLS**: 自动申请 Let's Encrypt 证书
- **重定向**: 强制 HTTPS

### HorizontalPodAutoscaler
- **最小副本**: 2
- **最大副本**: 10
- **扩容指标**:
  - CPU 使用率 > 70%
  - 内存使用率 > 80%

### PersistentVolumeClaim
- **存储大小**: 1Gi
- **访问模式**: ReadWriteOnce
- **用途**: 持久化 SQLite 数据库

## 常用操作

### 查看 Pod 状态
```bash
kubectl get pods -n tarotcards
```

### 查看 Pod 日志
```bash
# 查看实时日志
kubectl logs -f deployment/tarot-backend -n tarotcards

# 查看多个 Pod 日志
kubectl logs -f -l app=tarot-backend -n tarotcards
```

### 进入 Pod
```bash
kubectl exec -it deployment/tarot-backend -n tarotcards -- /bin/bash
```

### 重启部署
```bash
kubectl rollout restart deployment/tarot-backend -n tarotcards
```

### 回滚部署
```bash
# 查看历史
kubectl rollout history deployment/tarot-backend -n tarotcards

# 回滚到上一个版本
kubectl rollout undo deployment/tarot-backend -n tarotcards

# 回滚到指定版本
kubectl rollout undo deployment/tarot-backend --to-revision=2 -n tarotcards
```

### 扩容/缩容
```bash
# 手动扩容
kubectl scale deployment/tarot-backend --replicas=5 -n tarotcards

# 查看 HPA 状态
kubectl get hpa -n tarotcards
```

### 更新配置
```bash
# 更新 ConfigMap
kubectl edit configmap tarot-backend-config -n tarotcards

# 更新 Secret
kubectl edit secret tarot-backend-secret -n tarotcards

# 重启 Pod 使配置生效
kubectl rollout restart deployment/tarot-backend -n tarotcards
```

## 监控和调试

### 查看资源使用
```bash
kubectl top pods -n tarotcards
kubectl top nodes
```

### 查看事件
```bash
kubectl get events -n tarotcards --sort-by='.lastTimestamp'
```

### 描述资源
```bash
kubectl describe pod <pod-name> -n tarotcards
kubectl describe deployment tarot-backend -n tarotcards
```

### 端口转发（本地调试）
```bash
kubectl port-forward svc/tarot-backend-service 7100:7100 -n tarotcards
```

## 生产环境优化

### 1. 使用 PostgreSQL 替代 SQLite
```yaml
# 添加 PostgreSQL 配置
env:
- name: DATABASE_URL
  value: "postgresql://user:password@postgres-service:5432/tarotcards"
```

### 2. 启用 Pod 反亲和性
```yaml
affinity:
  podAntiAffinity:
    preferredDuringSchedulingIgnoredDuringExecution:
    - weight: 100
      podAffinityTerm:
        labelSelector:
          matchExpressions:
          - key: app
            operator: In
            values:
            - tarot-backend
        topologyKey: kubernetes.io/hostname
```

### 3. 配置资源配额
```yaml
apiVersion: v1
kind: ResourceQuota
metadata:
  name: tarot-backend-quota
  namespace: tarotcards
spec:
  hard:
    requests.cpu: "4"
    requests.memory: 4Gi
    limits.cpu: "8"
    limits.memory: 8Gi
    persistentvolumeclaims: "5"
```

### 4. 启用网络策略
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: tarot-backend-network-policy
  namespace: tarotcards
spec:
  podSelector:
    matchLabels:
      app: tarot-backend
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - namespaceSelector:
        matchLabels:
          name: ingress-nginx
    ports:
    - protocol: TCP
      port: 7100
  egress:
  - to:
    - namespaceSelector: {}
    ports:
    - protocol: TCP
      port: 443  # HTTPS
```

## 灾难恢复

### 备份数据库
```bash
# 进入 Pod
kubectl exec -it deployment/tarot-backend -n tarotcards -- /bin/bash

# 复制数据库
kubectl cp tarotcards/tarot-backend-xxx:/app/tarotcards.db ./backup/tarotcards-$(date +%Y%m%d).db
```

### 恢复数据库
```bash
# 复制到 Pod
kubectl cp ./backup/tarotcards-20240101.db tarotcards/tarot-backend-xxx:/app/tarotcards.db

# 重启 Pod
kubectl rollout restart deployment/tarot-backend -n tarotcards
```

## 清理资源

### 删除所有资源
```bash
kubectl delete namespace tarotcards
```

### 删除特定资源
```bash
kubectl delete deployment tarot-backend -n tarotcards
kubectl delete service tarot-backend-service -n tarotcards
kubectl delete ingress tarot-backend-ingress -n tarotcards
```

## Helm Chart（推荐）

使用 Helm 可以简化部署和管理：

```bash
# 安装
helm install tarot-backend ./helm-chart \
  --namespace tarotcards \
  --create-namespace \
  --set image.tag=v1.0.0 \
  --set openai.apiKey=your_api_key

# 升级
helm upgrade tarot-backend ./helm-chart \
  --namespace tarotcards \
  --set image.tag=v1.1.0

# 卸载
helm uninstall tarot-backend --namespace tarotcards
```

## 故障排查

### Pod 无法启动
1. 查看 Pod 状态：`kubectl describe pod <pod-name> -n tarotcards`
2. 检查镜像是否可访问
3. 验证 Secret 和 ConfigMap 配置
4. 查看事件日志

### 健康检查失败
1. 端口转发测试：`kubectl port-forward pod/<pod-name> 7100:7100 -n tarotcards`
2. 手动访问：`curl http://localhost:7100/health`
3. 调整探针参数

### OOMKilled
1. 增加内存限制
2. 优化应用内存使用
3. 查看内存泄漏

## 安全建议

1. **使用 RBAC 限制权限**
2. **启用 Pod Security Policy**
3. **定期更新镜像和依赖**
4. **使用私有镜像仓库**
5. **加密 Secret 数据**
6. **启用网络策略**
7. **配置资源限制**
8. **使用非 root 用户运行**（已配置）
