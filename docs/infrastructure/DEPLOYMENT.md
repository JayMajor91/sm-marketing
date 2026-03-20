# Infrastructure & Deployment Guide

## Kubernetes Deployment

### 1. Namespace Structure
```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: ai-platform
  labels:
    env: production
    team: ai-engineering
---
apiVersion: v1
kind: Namespace
metadata:
  name: ai-platform-staging
  labels:
    env: staging
    team: ai-engineering
```

### 2. Model Serving Deployment
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: ml-model-api
  namespace: ai-platform
spec:
  replicas: 3
  selector:
    matchLabels:
      app: ml-model-api
  template:
    metadata:
      labels:
        app: ml-model-api
    spec:
      containers:
      - name: model-server
        image: ml-model-api:latest
        ports:
        - containerPort: 8000
        resources:
          requests:
            memory: "2Gi"
            cpu: "1"
            nvidia.com/gpu: 1
          limits:
            memory: "4Gi"
            cpu: "2"
            nvidia.com/gpu: 1
        env:
        - name: MODEL_PATH
          value: "/models/latest.pt"
        - name: BATCH_SIZE
          value: "32"
        - name: MAX_WORKERS
          value: "4"
        volumeMounts:
        - name: model-storage
          mountPath: /models
        livenessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /ready
            port: 8000
          initialDelaySeconds: 5
          periodSeconds: 5
      volumes:
      - name: model-storage
        persistentVolumeClaim:
          claimName: model-pvc
```

### 3. Horizontal Pod Autoscaler
```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: ml-model-api-hpa
  namespace: ai-platform
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: ml-model-api
  minReplicas: 3
  maxReplicas: 10
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 70
  - type: Resource
    resource:
      name: memory
      target:
        type: Utilization
        averageUtilization: 80
  - type: Pods
    pods:
      metric:
        name: inference_requests_per_second
      target:
        type: AverageValue
        averageValue: "100"
```

## Terraform Infrastructure

### 1. EKS Cluster with GPU Nodes
```hcl
module "eks" {
  source  = "terraform-aws-modules/eks/aws"
  version = "~> 19.0"

  cluster_name    = "ai-platform-${var.environment}"
  cluster_version = "1.27"

  vpc_id     = module.vpc.vpc_id
  subnet_ids = module.vpc.private_subnets

  eks_managed_node_groups = {
    cpu_nodes = {
      min_size       = 2
      max_size       = 10
      desired_size   = 3
      instance_types = ["m5.large", "m5.xlarge"]
      
      labels = {
        workload = "cpu"
      }
    }
    
    gpu_nodes = {
      min_size       = 0
      max_size       = 5
      desired_size   = 1
      instance_types = ["p3.2xlarge", "g4dn.xlarge"]
      
      labels = {
        workload = "gpu"
        "nvidia.com/gpu" = "true"
      }
      
      taints = [
        {
          key    = "nvidia.com/gpu"
          value  = "true"
          effect = "NO_SCHEDULE"
        }
      ]
    }
  }

  tags = {
    Environment = var.environment
    Team        = "ai-engineering"
  }
}

# GPU Operator for NVIDIA drivers
resource "kubernetes_namespace" "gpu_operator" {
  metadata {
    name = "gpu-operator"
  }
}

resource "helm_release" "gpu_operator" {
  name       = "gpu-operator"
  repository = "https://nvidia.github.io/gpu-operator"
  chart      = "gpu-operator"
  namespace  = kubernetes_namespace.gpu_operator.metadata[0].name

  values = [
    yamlencode({
      operator = {
        defaultRuntime = "containerd"
      }
    })
  ]
}
```

### 2. Model Storage and Artifact Management
```hcl
resource "aws_s3_bucket" "model_artifacts" {
  bucket = "ai-platform-models-${var.environment}"
  
  tags = {
    Environment = var.environment
    Purpose     = "model-artifacts"
  }
}

resource "aws_s3_bucket_versioning" "model_artifacts" {
  bucket = aws_s3_bucket.model_artifacts.id
  versioning_configuration {
    status = "Enabled"
  }
}

resource "aws_s3_bucket_lifecycle_configuration" "model_artifacts" {
  bucket = aws_s3_bucket.model_artifacts.id

  rule {
    id     = "model_lifecycle"
    status = "Enabled"

    noncurrent_version_expiration {
      noncurrent_days = 90
    }

    expiration {
      days = 365
    }
  }
}
```

## Monitoring and Observability

### 1. Prometheus Metrics
```python
from prometheus_client import Counter, Histogram, Gauge, start_http_server

# Define metrics
INFERENCE_REQUESTS = Counter('ml_inference_requests_total', 
                           'Total inference requests', ['model', 'status'])
INFERENCE_DURATION = Histogram('ml_inference_duration_seconds',
                              'Inference duration', ['model'])
MODEL_MEMORY_USAGE = Gauge('ml_model_memory_bytes',
                          'Model memory usage', ['model'])
GPU_UTILIZATION = Gauge('ml_gpu_utilization_percent',
                       'GPU utilization', ['gpu_id'])

class MetricsMiddleware:
    def __init__(self, model_name: str):
        self.model_name = model_name
    
    async def __call__(self, request, call_next):
        start_time = time.time()
        
        try:
            response = await call_next(request)
            INFERENCE_REQUESTS.labels(
                model=self.model_name, 
                status='success'
            ).inc()
            return response
        except Exception as e:
            INFERENCE_REQUESTS.labels(
                model=self.model_name, 
                status='error'
            ).inc()
            raise
        finally:
            duration = time.time() - start_time
            INFERENCE_DURATION.labels(model=self.model_name).observe(duration)
```

### 2. Grafana Dashboards
```json
{
  "dashboard": {
    "title": "ML Model Performance",
    "panels": [
      {
        "title": "Inference Requests per Second",
        "type": "graph",
        "targets": [
          {
            "expr": "rate(ml_inference_requests_total[5m])",
            "legendFormat": "{{model}} - {{status}}"
          }
        ]
      },
      {
        "title": "P95 Inference Latency",
        "type": "graph",
        "targets": [
          {
            "expr": "histogram_quantile(0.95, rate(ml_inference_duration_seconds_bucket[5m]))",
            "legendFormat": "{{model}}"
          }
        ]
      },
      {
        "title": "GPU Utilization",
        "type": "graph",
        "targets": [
          {
            "expr": "ml_gpu_utilization_percent",
            "legendFormat": "GPU {{gpu_id}}"
          }
        ]
      }
    ]
  }
}
```

## CI/CD Pipeline

### 1. GitHub Actions Workflow
```yaml
name: ML Model CI/CD

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.9'
    
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
        pip install -r requirements-dev.txt
    
    - name: Run tests
      run: |
        pytest tests/ --cov=src --cov-report=xml
    
    - name: Model validation
      run: |
        python scripts/validate_model.py --model-path models/latest.pt
  
  build-and-deploy:
    needs: test
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    
    steps:
    - name: Build Docker image
      run: |
        docker build -t $ECR_REGISTRY/$ECR_REPOSITORY:$IMAGE_TAG .
        docker push $ECR_REGISTRY/$ECR_REPOSITORY:$IMAGE_TAG
    
    - name: Deploy to staging
      run: |
        kubectl set image deployment/ml-model-api \
          model-server=$ECR_REGISTRY/$ECR_REPOSITORY:$IMAGE_TAG \
          -n ai-platform-staging
    
    - name: Run integration tests
      run: |
        python scripts/integration_tests.py --endpoint https://staging-api.company.com
    
    - name: Deploy to production
      run: |
        kubectl set image deployment/ml-model-api \
          model-server=$ECR_REGISTRY/$ECR_REPOSITORY:$IMAGE_TAG \
          -n ai-platform
```

## Disaster Recovery

### 1. Backup Strategy
- **Model Artifacts:** S3 cross-region replication
- **Training Data:** Automated daily backups
- **Configuration:** Git-based infrastructure as code
- **Metrics:** Long-term storage in AWS Timestream

### 2. Recovery Procedures
```bash
#!/bin/bash
# Emergency model rollback script

PREVIOUS_VERSION=${1:-"previous"}
NAMESPACE=${2:-"ai-platform"}

echo "Rolling back ML model deployment..."
kubectl rollout undo deployment/ml-model-api -n $NAMESPACE

echo "Waiting for rollback to complete..."
kubectl rollout status deployment/ml-model-api -n $NAMESPACE

echo "Verifying health..."
kubectl get pods -n $NAMESPACE -l app=ml-model-api
```