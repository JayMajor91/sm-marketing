# System Design Guidelines

## Architecture Principles

### 1. Scalability First
- Design for horizontal scaling from day one
- Stateless services with external state management
- Asynchronous processing for non-critical operations
- Database sharding and read replicas strategy

### 2. Reliability Patterns
- Circuit breakers for external dependencies
- Graceful degradation under load
- Health checks and readiness probes
- Distributed tracing and observability

### 3. Security by Design
- Zero-trust network architecture
- Principle of least privilege
- Input validation and output sanitization
- Secrets management with rotation

## Service Architecture Patterns

### Microservices Design
```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   Gateway   │────│   Service   │────│  Database   │
│   (Auth)    │    │   Layer     │    │   Layer     │
└─────────────┘    └─────────────┘    └─────────────┘
       │                   │                   │
   API Gateway        Message Bus        State Store
```

### Event-Driven Architecture
- Domain events for service communication
- Event sourcing for audit trails
- CQRS for read/write separation
- Saga patterns for distributed transactions

## Technology Stack Recommendations

### Backend Services
- **API:** FastAPI (Python) or Gin (Go)
- **Message Queue:** Apache Kafka or AWS SQS
- **Caching:** Redis Cluster
- **Search:** Elasticsearch or OpenSearch

### AI/ML Infrastructure
- **Training:** Kubernetes with GPU nodes
- **Serving:** TorchServe or TensorFlow Serving
- **Monitoring:** Weights & Biases, MLflow
- **Data Pipeline:** Apache Airflow

### Infrastructure
- **Orchestration:** Kubernetes
- **Service Mesh:** Istio
- **Monitoring:** Prometheus + Grafana
- **Logging:** ELK Stack or Fluentd + DataDog