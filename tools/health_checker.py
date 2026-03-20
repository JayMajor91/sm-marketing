#!/usr/bin/env python3
"""
Production Health Checker
Monitor system health, model performance, and infrastructure status.
"""

import argparse
import asyncio
import json
import logging
import time
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
import aiohttp
import psutil
import subprocess
import os
import signal
import sys

class HealthCheck:
    """Base health check interface."""
    
    def __init__(self, name: str, timeout: int = 30):
        self.name = name
        self.timeout = timeout
        self.logger = logging.getLogger(f"health_check.{name}")
    
    async def check(self) -> Dict[str, Any]:
        """Perform health check and return status."""
        try:
            start_time = time.time()
            result = await asyncio.wait_for(self._check_impl(), timeout=self.timeout)
            duration = time.time() - start_time
            
            return {
                "name": self.name,
                "status": "healthy" if result.get("healthy", False) else "unhealthy",
                "duration_ms": round(duration * 1000, 2),
                "timestamp": datetime.utcnow().isoformat(),
                "details": result
            }
        except asyncio.TimeoutError:
            return {
                "name": self.name,
                "status": "timeout",
                "duration_ms": self.timeout * 1000,
                "timestamp": datetime.utcnow().isoformat(),
                "error": f"Check timed out after {self.timeout}s"
            }
        except Exception as e:
            return {
                "name": self.name,
                "status": "error",
                "timestamp": datetime.utcnow().isoformat(),
                "error": str(e)
            }
    
    async def _check_impl(self) -> Dict[str, Any]:
        """Implementation-specific check logic."""
        raise NotImplementedError

class SystemResourceCheck(HealthCheck):
    """Check system resource utilization."""
    
    def __init__(self, cpu_threshold: float = 80.0, memory_threshold: float = 85.0, 
                 disk_threshold: float = 90.0):
        super().__init__("system_resources")
        self.cpu_threshold = cpu_threshold
        self.memory_threshold = memory_threshold
        self.disk_threshold = disk_threshold
    
    async def _check_impl(self) -> Dict[str, Any]:
        # CPU usage
        cpu_percent = psutil.cpu_percent(interval=1)
        
        # Memory usage
        memory = psutil.virtual_memory()
        
        # Disk usage
        disk = psutil.disk_usage('/')
        disk_percent = (disk.used / disk.total) * 100
        
        # GPU usage (if available)
        gpu_info = None
        try:
            import torch
            if torch.cuda.is_available():
                gpu_info = []
                for i in range(torch.cuda.device_count()):
                    gpu_memory_used = torch.cuda.memory_allocated(i)
                    gpu_memory_total = torch.cuda.get_device_properties(i).total_memory
                    gpu_utilization = (gpu_memory_used / gpu_memory_total) * 100
                    
                    gpu_info.append({
                        "device_id": i,
                        "name": torch.cuda.get_device_name(i),
                        "memory_utilization_percent": gpu_utilization,
                        "memory_used_gb": gpu_memory_used / (1024**3),
                        "memory_total_gb": gpu_memory_total / (1024**3)
                    })
        except ImportError:
            pass
        
        # Determine health status
        healthy = (
            cpu_percent < self.cpu_threshold and
            memory.percent < self.memory_threshold and
            disk_percent < self.disk_threshold
        )
        
        return {
            "healthy": healthy,
            "cpu_percent": cpu_percent,
            "memory_percent": memory.percent,
            "disk_percent": disk_percent,
            "gpu_info": gpu_info,
            "thresholds": {
                "cpu": self.cpu_threshold,
                "memory": self.memory_threshold,
                "disk": self.disk_threshold
            }
        }

class ServiceHealthCheck(HealthCheck):
    """Check HTTP service health endpoint."""
    
    def __init__(self, name: str, url: str, expected_status: int = 200, 
                 expected_response: Optional[str] = None):
        super().__init__(f"service_{name}")
        self.url = url
        self.expected_status = expected_status
        self.expected_response = expected_response
    
    async def _check_impl(self) -> Dict[str, Any]:
        async with aiohttp.ClientSession() as session:
            async with session.get(self.url) as response:
                response_text = await response.text()
                
                healthy = response.status == self.expected_status
                if self.expected_response:
                    healthy = healthy and self.expected_response in response_text
                
                return {
                    "healthy": healthy,
                    "status_code": response.status,
                    "response_length": len(response_text),
                    "headers": dict(response.headers),
                    "url": self.url
                }

class DatabaseCheck(HealthCheck):
    """Check database connectivity and performance."""
    
    def __init__(self, name: str, connection_string: str):
        super().__init__(f"database_{name}")
        self.connection_string = connection_string
    
    async def _check_impl(self) -> Dict[str, Any]:
        # This is a basic example - implement based on your database type
        try:
            # For PostgreSQL example
            import asyncpg
            
            conn = await asyncpg.connect(self.connection_string)
            start_time = time.time()
            await conn.execute("SELECT 1")
            query_time = time.time() - start_time
            await conn.close()
            
            return {
                "healthy": True,
                "query_time_ms": round(query_time * 1000, 2),
                "connection_pool": "active"
            }
        except Exception as e:
            return {
                "healthy": False,
                "error": str(e)
            }

class ModelPerformanceCheck(HealthCheck):
    """Check ML model inference performance."""
    
    def __init__(self, name: str, inference_url: str, sample_input: Dict, 
                 max_latency_ms: float = 1000):
        super().__init__(f"model_{name}")
        self.inference_url = inference_url
        self.sample_input = sample_input
        self.max_latency_ms = max_latency_ms
    
    async def _check_impl(self) -> Dict[str, Any]:
        async with aiohttp.ClientSession() as session:
            start_time = time.time()
            async with session.post(
                self.inference_url,
                json=self.sample_input,
                headers={"Content-Type": "application/json"}
            ) as response:
                inference_time = (time.time() - start_time) * 1000
                response_json = await response.json()
                
                healthy = (
                    response.status == 200 and 
                    inference_time < self.max_latency_ms and
                    "prediction" in response_json
                )
                
                return {
                    "healthy": healthy,
                    "inference_time_ms": round(inference_time, 2),
                    "status_code": response.status,
                    "has_prediction": "prediction" in response_json,
                    "max_latency_threshold_ms": self.max_latency_ms
                }

class KubernetesCheck(HealthCheck):
    """Check Kubernetes cluster and pod health."""
    
    def __init__(self, namespace: str = "default"):
        super().__init__("kubernetes")
        self.namespace = namespace
    
    async def _check_impl(self) -> Dict[str, Any]:
        try:
            # Check cluster connectivity
            result = subprocess.run(
                ["kubectl", "cluster-info"],
                capture_output=True, text=True, timeout=10
            )
            
            if result.returncode != 0:
                return {"healthy": False, "error": "Cannot connect to cluster"}
            
            # Check pod status in namespace
            result = subprocess.run(
                ["kubectl", "get", "pods", "-n", self.namespace, "-o", "json"],
                capture_output=True, text=True, timeout=10
            )
            
            if result.returncode != 0:
                return {"healthy": False, "error": f"Cannot get pods in namespace {self.namespace}"}
            
            pods_data = json.loads(result.stdout)
            pod_status = {}
            unhealthy_pods = 0
            
            for pod in pods_data.get("items", []):
                name = pod["metadata"]["name"]
                status = pod["status"]["phase"]
                pod_status[name] = status
                
                if status not in ["Running", "Succeeded"]:
                    unhealthy_pods += 1
            
            total_pods = len(pod_status)
            healthy = unhealthy_pods == 0
            
            return {
                "healthy": healthy,
                "total_pods": total_pods,
                "unhealthy_pods": unhealthy_pods,
                "pod_status": pod_status,
                "namespace": self.namespace
            }
            
        except subprocess.TimeoutExpired:
            return {"healthy": False, "error": "kubectl command timed out"}
        except json.JSONDecodeError:
            return {"healthy": False, "error": "Invalid JSON response from kubectl"}
        except Exception as e:
            return {"healthy": False, "error": str(e)}

class HealthMonitor:
    """Main health monitoring coordinator."""
    
    def __init__(self):
        self.checks: List[HealthCheck] = []
        self.logger = logging.getLogger("health_monitor")
        self.running = False
    
    def add_check(self, check: HealthCheck):
        """Add a health check to the monitor."""
        self.checks.append(check)
        self.logger.info(f"Added health check: {check.name}")
    
    async def run_all_checks(self) -> Dict[str, Any]:
        """Run all registered health checks."""
        self.logger.info(f"Running {len(self.checks)} health checks...")
        
        # Run all checks concurrently
        tasks = [check.check() for check in self.checks]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        # Process results
        check_results = []
        healthy_count = 0
        
        for result in results:
            if isinstance(result, Exception):
                check_results.append({
                    "name": "unknown",
                    "status": "error",
                    "error": str(result)
                })
            else:
                check_results.append(result)
                if result.get("status") == "healthy":
                    healthy_count += 1
        
        overall_status = {
            "status": "healthy" if healthy_count == len(check_results) else "unhealthy",
            "total_checks": len(check_results),
            "healthy_checks": healthy_count,
            "unhealthy_checks": len(check_results) - healthy_count,
            "timestamp": datetime.utcnow().isoformat(),
            "checks": check_results
        }
        
        return overall_status
    
    async def continuous_monitoring(self, interval: int = 60, output_file: Optional[str] = None):
        """Run continuous health monitoring."""
        self.running = True
        self.logger.info(f"Starting continuous monitoring (interval: {interval}s)")
        
        # Set up signal handlers for graceful shutdown
        def signal_handler(signum, frame):
            self.logger.info("Received shutdown signal, stopping monitoring...")
            self.running = False
        
        signal.signal(signal.SIGINT, signal_handler)
        signal.signal(signal.SIGTERM, signal_handler)
        
        while self.running:
            try:
                results = await self.run_all_checks()
                
                # Log summary
                status = results["status"]
                healthy = results["healthy_checks"]
                total = results["total_checks"]
                self.logger.info(f"Health status: {status} ({healthy}/{total} checks healthy)")
                
                # Save to file if specified
                if output_file:
                    with open(output_file, 'a') as f:
                        f.write(json.dumps(results) + "\n")
                
                # Print unhealthy checks
                for check in results["checks"]:
                    if check["status"] != "healthy":
                        self.logger.warning(f"Check '{check['name']}' is {check['status']}: {check.get('error', 'No error message')}")
                
                # Wait for next check
                if self.running:
                    await asyncio.sleep(interval)
                    
            except Exception as e:
                self.logger.error(f"Error during health check cycle: {e}")
                if self.running:
                    await asyncio.sleep(interval)
        
        self.logger.info("Health monitoring stopped")

def create_default_monitor() -> HealthMonitor:
    """Create a health monitor with default checks."""
    monitor = HealthMonitor()
    
    # System resources
    monitor.add_check(SystemResourceCheck(
        cpu_threshold=80.0,
        memory_threshold=85.0,
        disk_threshold=90.0
    ))
    
    # Add other checks based on environment variables
    if os.getenv("HEALTH_CHECK_API_URL"):
        monitor.add_check(ServiceHealthCheck(
            "api",
            os.getenv("HEALTH_CHECK_API_URL"),
            expected_response="ok"
        ))
    
    if os.getenv("HEALTH_CHECK_MODEL_URL"):
        monitor.add_check(ModelPerformanceCheck(
            "primary_model",
            os.getenv("HEALTH_CHECK_MODEL_URL"),
            {"inputs": [1.0, 2.0, 3.0]},  # Sample input
            max_latency_ms=500
        ))
    
    # Kubernetes check (if in cluster)
    if os.getenv("KUBERNETES_SERVICE_HOST"):
        namespace = os.getenv("POD_NAMESPACE", "default")
        monitor.add_check(KubernetesCheck(namespace))
    
    return monitor

async def main():
    """Main CLI interface."""
    parser = argparse.ArgumentParser(description='Production Health Checker')
    parser.add_argument('--mode', type=str, choices=['once', 'continuous'], 
                       default='once', help='Run mode')
    parser.add_argument('--interval', type=int, default=60,
                       help='Check interval for continuous mode (seconds)')
    parser.add_argument('--output', type=str, help='Output file for results')
    parser.add_argument('--config', type=str, help='Configuration file (JSON)')
    parser.add_argument('--verbose', action='store_true', help='Enable verbose logging')
    
    args = parser.parse_args()
    
    # Setup logging
    log_level = logging.DEBUG if args.verbose else logging.INFO
    logging.basicConfig(
        level=log_level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler('health_checker.log') if args.output else logging.NullHandler()
        ]
    )
    
    # Create monitor
    monitor = create_default_monitor()
    
    # Load custom configuration if provided
    if args.config and os.path.exists(args.config):
        with open(args.config, 'r') as f:
            config = json.load(f)
        # TODO: Add configuration parsing logic
    
    if args.mode == 'once':
        # Run checks once
        results = await monitor.run_all_checks()
        
        # Output results
        if args.output:
            with open(args.output, 'w') as f:
                json.dump(results, f, indent=2)
            print(f"Results saved to {args.output}")
        else:
            print(json.dumps(results, indent=2))
        
        # Exit with appropriate code
        sys.exit(0 if results["status"] == "healthy" else 1)
    
    else:
        # Run continuous monitoring
        await monitor.continuous_monitoring(
            interval=args.interval,
            output_file=args.output
        )

if __name__ == "__main__":
    asyncio.run(main())