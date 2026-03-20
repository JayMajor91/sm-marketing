#!/usr/bin/env python3
"""
AI/ML Debugging Toolkit
Comprehensive debugging utilities for ML development and production.
"""

import argparse
import logging
import sys
import time
import psutil
import torch
import numpy as np
import pandas as pd
from typing import Dict, List, Any, Optional
from pathlib import Path
import json
import matplotlib.pyplot as plt
import seaborn as sns

class SystemProfiler:
    """System resource profiling and monitoring."""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
    
    def get_system_info(self) -> Dict[str, Any]:
        """Get comprehensive system information."""
        info = {
            "cpu": {
                "count": psutil.cpu_count(),
                "percent": psutil.cpu_percent(interval=1),
                "freq": psutil.cpu_freq()._asdict() if psutil.cpu_freq() else None
            },
            "memory": {
                "total": psutil.virtual_memory().total,
                "available": psutil.virtual_memory().available,
                "percent": psutil.virtual_memory().percent
            },
            "disk": {
                "total": psutil.disk_usage('/').total,
                "free": psutil.disk_usage('/').free,
                "percent": psutil.disk_usage('/').percent
            }
        }
        
        # GPU information if available
        if torch.cuda.is_available():
            info["gpu"] = {
                "count": torch.cuda.device_count(),
                "devices": []
            }
            
            for i in range(torch.cuda.device_count()):
                gpu_info = {
                    "id": i,
                    "name": torch.cuda.get_device_name(i),
                    "memory_total": torch.cuda.get_device_properties(i).total_memory,
                    "memory_allocated": torch.cuda.memory_allocated(i),
                    "memory_cached": torch.cuda.memory_reserved(i)
                }
                info["gpu"]["devices"].append(gpu_info)
        
        return info
    
    def monitor_process(self, duration: int = 60, interval: int = 1) -> List[Dict]:
        """Monitor system resources over time."""
        self.logger.info(f"Monitoring system for {duration} seconds...")
        
        measurements = []
        start_time = time.time()
        
        while time.time() - start_time < duration:
            measurement = {
                "timestamp": time.time(),
                "cpu_percent": psutil.cpu_percent(),
                "memory_percent": psutil.virtual_memory().percent,
                "disk_io": psutil.disk_io_counters()._asdict() if psutil.disk_io_counters() else None
            }
            
            if torch.cuda.is_available():
                measurement["gpu"] = []
                for i in range(torch.cuda.device_count()):
                    measurement["gpu"].append({
                        "device_id": i,
                        "memory_allocated": torch.cuda.memory_allocated(i),
                        "memory_cached": torch.cuda.memory_reserved(i)
                    })
            
            measurements.append(measurement)
            time.sleep(interval)
        
        return measurements

class ModelDebugger:
    """ML model debugging utilities."""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
    
    def analyze_model_architecture(self, model: torch.nn.Module) -> Dict[str, Any]:
        """Analyze model architecture and parameters."""
        analysis = {
            "total_params": sum(p.numel() for p in model.parameters()),
            "trainable_params": sum(p.numel() for p in model.parameters() if p.requires_grad),
            "model_size_mb": sum(p.numel() * p.element_size() for p in model.parameters()) / 1024 / 1024,
            "layers": []
        }
        
        for name, module in model.named_modules():
            if len(list(module.children())) == 0:  # Leaf modules only
                layer_info = {
                    "name": name,
                    "type": type(module).__name__,
                    "params": sum(p.numel() for p in module.parameters())
                }
                analysis["layers"].append(layer_info)
        
        return analysis
    
    def check_gradient_flow(self, model: torch.nn.Module) -> Dict[str, float]:
        """Check gradient flow through the model."""
        grad_info = {}
        
        for name, param in model.named_parameters():
            if param.grad is not None:
                grad_info[name] = {
                    "grad_norm": param.grad.norm().item(),
                    "param_norm": param.norm().item(),
                    "grad_to_param_ratio": (param.grad.norm() / param.norm()).item()
                }
            else:
                grad_info[name] = {"grad_norm": 0.0, "param_norm": param.norm().item()}
        
        return grad_info
    
    def detect_dead_neurons(self, activations: torch.Tensor, threshold: float = 0.01) -> Dict[str, Any]:
        """Detect dead neurons in activation maps."""
        # Flatten all dimensions except the neuron dimension
        flat_activations = activations.view(-1, activations.size(-1))
        
        # Calculate statistics
        mean_activations = flat_activations.mean(dim=0)
        std_activations = flat_activations.std(dim=0)
        
        # Identify dead neurons (very low activation)
        dead_neurons = (mean_activations < threshold).sum().item()
        total_neurons = activations.size(-1)
        
        return {
            "dead_neurons": dead_neurons,
            "total_neurons": total_neurons,
            "dead_percentage": (dead_neurons / total_neurons) * 100,
            "mean_activation": mean_activations.mean().item(),
            "activation_std": std_activations.mean().item()
        }
    
    def profile_inference_speed(self, model: torch.nn.Module, input_shape: tuple, 
                               num_runs: int = 100, warmup_runs: int = 10) -> Dict[str, float]:
        """Profile model inference speed."""
        device = next(model.parameters()).device
        dummy_input = torch.randn(input_shape, device=device)
        
        # Warmup
        model.eval()
        with torch.no_grad():
            for _ in range(warmup_runs):
                _ = model(dummy_input)
        
        # Actual timing
        torch.cuda.synchronize() if device.type == 'cuda' else None
        start_time = time.time()
        
        with torch.no_grad():
            for _ in range(num_runs):
                _ = model(dummy_input)
        
        torch.cuda.synchronize() if device.type == 'cuda' else None
        end_time = time.time()
        
        total_time = end_time - start_time
        avg_time_per_inference = total_time / num_runs
        throughput = num_runs / total_time
        
        return {
            "avg_inference_time_ms": avg_time_per_inference * 1000,
            "throughput_fps": throughput,
            "total_time_s": total_time,
            "num_runs": num_runs
        }

class DataDebugger:
    """Data quality and debugging utilities."""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
    
    def analyze_dataset_quality(self, data: pd.DataFrame) -> Dict[str, Any]:
        """Analyze dataset quality and identify issues."""
        analysis = {
            "shape": data.shape,
            "missing_values": data.isnull().sum().to_dict(),
            "duplicates": data.duplicated().sum(),
            "data_types": data.dtypes.to_dict(),
            "numeric_stats": {},
            "categorical_stats": {}
        }
        
        # Numeric column analysis
        numeric_columns = data.select_dtypes(include=[np.number]).columns
        for col in numeric_columns:
            stats = {
                "mean": data[col].mean(),
                "std": data[col].std(),
                "min": data[col].min(),
                "max": data[col].max(),
                "outliers_iqr": self._detect_outliers_iqr(data[col]),
                "zeros_count": (data[col] == 0).sum()
            }
            analysis["numeric_stats"][col] = stats
        
        # Categorical column analysis
        categorical_columns = data.select_dtypes(include=['object', 'category']).columns
        for col in categorical_columns:
            stats = {
                "unique_values": data[col].nunique(),
                "most_frequent": data[col].mode().iloc[0] if not data[col].mode().empty else None,
                "value_counts": data[col].value_counts().head().to_dict()
            }
            analysis["categorical_stats"][col] = stats
        
        return analysis
    
    def _detect_outliers_iqr(self, series: pd.Series) -> int:
        """Detect outliers using IQR method."""
        Q1 = series.quantile(0.25)
        Q3 = series.quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        outliers = ((series < lower_bound) | (series > upper_bound)).sum()
        return outliers
    
    def visualize_data_distribution(self, data: pd.DataFrame, output_dir: str = "./debug_plots"):
        """Create data distribution visualizations."""
        Path(output_dir).mkdir(exist_ok=True)
        
        numeric_columns = data.select_dtypes(include=[np.number]).columns
        
        # Distribution plots for numeric columns
        if len(numeric_columns) > 0:
            fig, axes = plt.subplots(
                nrows=(len(numeric_columns) + 1) // 2, 
                ncols=2, 
                figsize=(15, 5 * len(numeric_columns))
            )
            axes = axes.flatten() if len(numeric_columns) > 1 else [axes]
            
            for i, col in enumerate(numeric_columns):
                if i < len(axes):
                    sns.histplot(data[col], kde=True, ax=axes[i])
                    axes[i].set_title(f'Distribution of {col}')
            
            plt.tight_layout()
            plt.savefig(f"{output_dir}/numeric_distributions.png", dpi=300, bbox_inches='tight')
            plt.close()
        
        # Correlation heatmap
        if len(numeric_columns) > 1:
            plt.figure(figsize=(12, 8))
            correlation_matrix = data[numeric_columns].corr()
            sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0)
            plt.title('Feature Correlation Matrix')
            plt.savefig(f"{output_dir}/correlation_heatmap.png", dpi=300, bbox_inches='tight')
            plt.close()

class PerformanceAnalyzer:
    """Performance analysis and bottleneck detection."""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
    
    def analyze_training_metrics(self, metrics_log: str) -> Dict[str, Any]:
        """Analyze training metrics from log file."""
        # Load metrics (assuming JSON lines format)
        metrics = []
        with open(metrics_log, 'r') as f:
            for line in f:
                try:
                    metrics.append(json.loads(line.strip()))
                except json.JSONDecodeError:
                    continue
        
        if not metrics:
            return {"error": "No valid metrics found"}
        
        analysis = {
            "total_epochs": len(metrics),
            "final_metrics": metrics[-1] if metrics else {},
            "best_metrics": {},
            "convergence_analysis": {}
        }
        
        # Find best metrics
        if metrics:
            for key in metrics[0].keys():
                if isinstance(metrics[0][key], (int, float)):
                    values = [m.get(key, 0) for m in metrics]
                    if 'loss' in key.lower() or 'error' in key.lower():
                        analysis["best_metrics"][key] = min(values)
                    else:
                        analysis["best_metrics"][key] = max(values)
        
        return analysis

def main():
    """Main CLI interface for debugging toolkit."""
    parser = argparse.ArgumentParser(description='AI/ML Debugging Toolkit')
    parser.add_argument('--action', type=str, required=True,
                       choices=['system-info', 'monitor', 'model-analysis', 'data-analysis'],
                       help='Action to perform')
    parser.add_argument('--duration', type=int, default=60,
                       help='Monitoring duration in seconds')
    parser.add_argument('--model-path', type=str, help='Path to model file')
    parser.add_argument('--data-path', type=str, help='Path to data file')
    parser.add_argument('--output-dir', type=str, default='./debug_output',
                       help='Output directory for results')
    
    args = parser.parse_args()
    
    # Setup logging
    logging.basicConfig(level=logging.INFO, 
                       format='%(asctime)s - %(levelname)s - %(message)s')
    
    Path(args.output_dir).mkdir(exist_ok=True)
    
    if args.action == 'system-info':
        profiler = SystemProfiler()
        info = profiler.get_system_info()
        
        # Save to file
        with open(f"{args.output_dir}/system_info.json", 'w') as f:
            json.dump(info, f, indent=2, default=str)
        
        print("System Information:")
        print(json.dumps(info, indent=2, default=str))
    
    elif args.action == 'monitor':
        profiler = SystemProfiler()
        measurements = profiler.monitor_process(duration=args.duration)
        
        # Save measurements
        with open(f"{args.output_dir}/monitoring_data.json", 'w') as f:
            json.dump(measurements, f, indent=2, default=str)
        
        print(f"Monitoring completed. Data saved to {args.output_dir}/monitoring_data.json")
    
    elif args.action == 'data-analysis':
        if not args.data_path:
            print("--data-path is required for data analysis")
            sys.exit(1)
        
        data = pd.read_csv(args.data_path)
        debugger = DataDebugger()
        
        analysis = debugger.analyze_dataset_quality(data)
        debugger.visualize_data_distribution(data, args.output_dir)
        
        # Save analysis
        with open(f"{args.output_dir}/data_analysis.json", 'w') as f:
            json.dump(analysis, f, indent=2, default=str)
        
        print("Data analysis completed. Results saved to:", args.output_dir)
    
    else:
        print(f"Action '{args.action}' not implemented yet")

if __name__ == "__main__":
    main()