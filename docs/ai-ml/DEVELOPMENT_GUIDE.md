# AI/ML Development Guide

## Development Workflow

### 1. Experimentation Phase
```python
# Experiment tracking template
import wandb
import mlflow

# Initialize experiment
wandb.init(
    project="model-development",
    config={
        "learning_rate": 0.001,
        "batch_size": 32,
        "architecture": "transformer",
        "dataset": "custom-v1.2"
    }
)

# Log metrics throughout training
wandb.log({"epoch": epoch, "loss": loss, "accuracy": acc})
```

### 2. Model Development Best Practices

#### Data Pipeline
```python
# Reproducible data loading
def create_dataloader(
    dataset_path: str,
    batch_size: int = 32,
    shuffle: bool = True,
    seed: int = 42
):
    torch.manual_seed(seed)
    dataset = load_dataset(dataset_path)
    return DataLoader(dataset, batch_size=batch_size, shuffle=shuffle)
```

#### Model Architecture
- **Modular Design:** Separate encoder, decoder, head components
- **Configurable:** YAML configs for hyperparameters
- **Checkpointing:** Save state at regular intervals
- **Gradient Clipping:** Prevent exploding gradients

#### Training Loop
```python
def train_epoch(model, dataloader, optimizer, criterion):
    model.train()
    total_loss = 0
    
    for batch_idx, (data, target) in enumerate(dataloader):
        optimizer.zero_grad()
        output = model(data)
        loss = criterion(output, target)
        loss.backward()
        
        # Gradient clipping
        torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
        
        optimizer.step()
        total_loss += loss.item()
        
        # Log every N steps
        if batch_idx % 100 == 0:
            mlflow.log_metric("batch_loss", loss.item(), step=batch_idx)
    
    return total_loss / len(dataloader)
```

### 3. Model Evaluation Framework

#### Metrics Collection
```python
from sklearn.metrics import classification_report, confusion_matrix
import seaborn as sns

def evaluate_model(model, test_loader, device):
    model.eval()
    predictions = []
    targets = []
    
    with torch.no_grad():
        for data, target in test_loader:
            output = model(data.to(device))
            pred = output.argmax(dim=1)
            predictions.extend(pred.cpu().numpy())
            targets.extend(target.cpu().numpy())
    
    # Generate comprehensive metrics
    report = classification_report(targets, predictions)
    cm = confusion_matrix(targets, predictions)
    
    # Visualize confusion matrix
    plt.figure(figsize=(10, 8))
    sns.heatmap(cm, annot=True, fmt='d')
    plt.savefig('confusion_matrix.png')
    
    return report, cm
```

## Production Deployment

### 1. Model Serving Architecture
```python
# FastAPI serving example
from fastapi import FastAPI, HTTPException
import torch
import asyncio
from pydantic import BaseModel

app = FastAPI(title="ML Model API", version="1.0.0")

class PredictionRequest(BaseModel):
    inputs: List[float]
    metadata: Optional[Dict] = None

class ModelService:
    def __init__(self, model_path: str):
        self.model = torch.jit.load(model_path)
        self.model.eval()
    
    async def predict(self, inputs: torch.Tensor) -> torch.Tensor:
        with torch.no_grad():
            return self.model(inputs)

model_service = ModelService("model.pt")

@app.post("/predict")
async def predict(request: PredictionRequest):
    try:
        inputs = torch.tensor(request.inputs).unsqueeze(0)
        prediction = await model_service.predict(inputs)
        return {"prediction": prediction.tolist()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
```

### 2. Model Monitoring
```python
# Drift detection
from evidently import ColumnMapping
from evidently.report import Report
from evidently.metric_preset import DataDriftPreset

def monitor_data_drift(reference_data, current_data):
    report = Report(metrics=[DataDriftPreset()])
    report.run(reference_data=reference_data, current_data=current_data)
    
    # Log drift metrics
    drift_score = report.as_dict()['metrics'][0]['result']['drift_score']
    mlflow.log_metric("data_drift_score", drift_score)
    
    return drift_score > 0.5  # Alert threshold
```

### 3. A/B Testing Framework
```python
class ABTestManager:
    def __init__(self, models: Dict[str, torch.nn.Module]):
        self.models = models
        self.traffic_split = {model_name: 1.0/len(models) 
                             for model_name in models.keys()}
    
    def route_request(self, user_id: str) -> str:
        # Consistent routing based on user_id
        hash_val = hash(user_id) % 100
        cumulative = 0
        
        for model_name, percentage in self.traffic_split.items():
            cumulative += percentage * 100
            if hash_val < cumulative:
                return model_name
        
        return list(self.models.keys())[0]  # Fallback
```

## Performance Optimization

### 1. Model Optimization
- **Quantization:** INT8 inference for faster serving
- **Pruning:** Remove unnecessary weights
- **Knowledge Distillation:** Smaller student models
- **ONNX Export:** Cross-platform optimization

### 2. Serving Optimization
```python
# Batch processing for throughput
class BatchedInference:
    def __init__(self, model, max_batch_size=32, max_wait_time=0.1):
        self.model = model
        self.max_batch_size = max_batch_size
        self.max_wait_time = max_wait_time
        self.pending_requests = []
    
    async def predict_batch(self, requests):
        if len(requests) >= self.max_batch_size:
            return await self._process_batch(requests)
        
        # Wait for more requests or timeout
        await asyncio.sleep(self.max_wait_time)
        return await self._process_batch(requests)
```

## Debugging Guide

### Common Issues
1. **Training Loss Not Decreasing**
   - Check learning rate (too high/low)
   - Verify gradient flow
   - Check data preprocessing
   - Validate loss function

2. **Overfitting**
   - Add regularization (dropout, weight decay)
   - Increase dataset size
   - Use data augmentation
   - Early stopping

3. **Memory Issues**
   - Reduce batch size
   - Gradient accumulation
   - Mixed precision training
   - Model parallelism

4. **Slow Training**
   - Profile GPU utilization
   - Optimize data loading
   - Use compiled models (torch.compile)
   - Check I/O bottlenecks