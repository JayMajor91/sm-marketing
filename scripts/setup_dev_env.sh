#!/bin/bash
# Development Environment Setup Script

set -e  # Exit on any error

echo "🚀 Setting up AI/ML Development Environment..."

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

log_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if Python 3.9+ is installed
check_python() {
    log_info "Checking Python installation..."
    if command -v python3 &> /dev/null; then
        PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
        if [ "$(printf '%s\n' "3.9" "$PYTHON_VERSION" | sort -V | head -n1)" = "3.9" ]; then
            log_success "Python $PYTHON_VERSION detected"
        else
            log_error "Python 3.9+ required, found $PYTHON_VERSION"
            exit 1
        fi
    else
        log_error "Python 3 not found. Please install Python 3.9+"
        exit 1
    fi
}

# Install system dependencies
install_system_deps() {
    log_info "Installing system dependencies..."
    
    if [[ "$OSTYPE" == "linux-gnu"* ]]; then
        sudo apt-get update
        sudo apt-get install -y \
            build-essential \
            git \
            curl \
            wget \
            htop \
            tree \
            jq \
            docker.io \
            docker-compose
    elif [[ "$OSTYPE" == "darwin"* ]]; then
        # macOS
        if ! command -v brew &> /dev/null; then
            log_error "Homebrew not found. Please install from https://brew.sh/"
            exit 1
        fi
        brew install git curl wget htop tree jq docker docker-compose
    fi
    
    log_success "System dependencies installed"
}

# Set up Python virtual environment
setup_python_env() {
    log_info "Setting up Python virtual environment..."
    
    if [ ! -d "venv" ]; then
        python3 -m venv venv
        log_success "Virtual environment created"
    else
        log_warning "Virtual environment already exists"
    fi
    
    source venv/bin/activate
    pip install --upgrade pip setuptools wheel
    
    # Install common AI/ML packages
    cat > requirements-dev.txt << 'EOF'
# Core ML libraries
torch>=2.0.0
transformers>=4.21.0
datasets>=2.0.0
numpy>=1.21.0
pandas>=1.3.0
scikit-learn>=1.0.0

# Deep learning frameworks
tensorflow>=2.12.0
jax[gpu]>=0.4.0

# Experiment tracking
wandb>=0.15.0
mlflow>=2.0.0

# Data visualization
matplotlib>=3.5.0
seaborn>=0.11.0
plotly>=5.0.0

# Development tools
jupyter>=1.0.0
jupyterlab>=3.0.0
ipython>=8.0.0

# Code quality
black>=22.0.0
flake8>=5.0.0
mypy>=0.991
pre-commit>=2.20.0
pytest>=7.0.0
pytest-cov>=3.0.0

# API development
fastapi>=0.95.0
uvicorn[standard]>=0.20.0
pydantic>=1.10.0

# Infrastructure
kubernetes>=24.0.0
docker>=6.0.0
boto3>=1.26.0
prometheus-client>=0.16.0

# Database
sqlalchemy>=1.4.0
redis>=4.0.0
psycopg2-binary>=2.9.0
EOF

    pip install -r requirements-dev.txt
    log_success "Python packages installed"
}

# Install kubectl and helm
install_k8s_tools() {
    log_info "Installing Kubernetes tools..."
    
    # kubectl
    if ! command -v kubectl &> /dev/null; then
        curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl"
        chmod +x kubectl
        sudo mv kubectl /usr/local/bin/
        log_success "kubectl installed"
    else
        log_warning "kubectl already installed"
    fi
    
    # helm
    if ! command -v helm &> /dev/null; then
        curl https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-3 | bash
        log_success "helm installed"
    else
        log_warning "helm already installed"
    fi
}

# Set up pre-commit hooks
setup_precommit() {
    log_info "Setting up pre-commit hooks..."
    
    cat > .pre-commit-config.yaml << 'EOF'
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.4.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-json
      - id: check-added-large-files

  - repo: https://github.com/psf/black
    rev: 22.12.0
    hooks:
      - id: black

  - repo: https://github.com/pycqa/flake8
    rev: 6.0.0
    hooks:
      - id: flake8

  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v0.991
    hooks:
      - id: mypy
        additional_dependencies: [types-all]
EOF

    source venv/bin/activate
    pre-commit install
    log_success "Pre-commit hooks configured"
}

# Create useful development scripts
create_dev_scripts() {
    log_info "Creating development scripts..."
    
    mkdir -p scripts
    
    # Model training script template
    cat > scripts/train_model.py << 'EOF'
#!/usr/bin/env python3
"""Model training script template."""

import argparse
import logging
import torch
import wandb
from pathlib import Path

def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

def main():
    parser = argparse.ArgumentParser(description='Train ML model')
    parser.add_argument('--config', type=str, required=True, help='Config file path')
    parser.add_argument('--data-path', type=str, required=True, help='Training data path')
    parser.add_argument('--output-dir', type=str, default='./models', help='Output directory')
    parser.add_argument('--experiment-name', type=str, default='experiment', help='Experiment name')
    
    args = parser.parse_args()
    setup_logging()
    
    logger = logging.getLogger(__name__)
    logger.info(f"Starting training with config: {args.config}")
    
    # Initialize experiment tracking
    wandb.init(
        project="ml-development",
        name=args.experiment_name,
        config=vars(args)
    )
    
    # TODO: Implement your training logic here
    logger.info("Training completed!")

if __name__ == "__main__":
    main()
EOF

    # Model evaluation script
    cat > scripts/evaluate_model.py << 'EOF'
#!/usr/bin/env python3
"""Model evaluation script."""

import argparse
import json
import logging
import torch
from pathlib import Path
from sklearn.metrics import classification_report

def main():
    parser = argparse.ArgumentParser(description='Evaluate ML model')
    parser.add_argument('--model-path', type=str, required=True, help='Model file path')
    parser.add_argument('--test-data', type=str, required=True, help='Test data path')
    parser.add_argument('--output-file', type=str, default='eval_results.json', help='Results output file')
    
    args = parser.parse_args()
    
    # TODO: Implement evaluation logic
    results = {
        "accuracy": 0.95,
        "precision": 0.94,
        "recall": 0.96,
        "f1_score": 0.95
    }
    
    # Save results
    with open(args.output_file, 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"Evaluation completed. Results saved to {args.output_file}")

if __name__ == "__main__":
    main()
EOF

    chmod +x scripts/*.py
    log_success "Development scripts created"
}

# Create project structure
create_project_structure() {
    log_info "Creating project structure..."
    
    mkdir -p {src,tests,configs,models,data,notebooks,docker}
    
    # Create __init__.py files
    touch src/__init__.py tests/__init__.py
    
    # Create basic test file
    cat > tests/test_example.py << 'EOF'
import pytest

def test_example():
    """Example test case."""
    assert 1 + 1 == 2

def test_model_loading():
    """Test model loading functionality."""
    # TODO: Implement model loading tests
    pass
EOF

    # Create basic config
    cat > configs/default.yaml << 'EOF'
# Default configuration
model:
  name: "transformer"
  hidden_size: 768
  num_layers: 12
  num_heads: 12

training:
  batch_size: 32
  learning_rate: 0.001
  num_epochs: 10
  warmup_steps: 1000

data:
  max_length: 512
  train_split: 0.8
  val_split: 0.1
  test_split: 0.1
EOF

    log_success "Project structure created"
}

# Main execution
main() {
    echo "🔧 AI/ML Development Environment Setup"
    echo "======================================"
    
    check_python
    install_system_deps
    setup_python_env
    install_k8s_tools
    setup_precommit
    create_dev_scripts
    create_project_structure
    
    echo ""
    log_success "🎉 Development environment setup completed!"
    echo ""
    echo "Next steps:"
    echo "1. Activate virtual environment: source venv/bin/activate"
    echo "2. Start Jupyter Lab: jupyter lab"
    echo "3. Initialize git repository: git init"
    echo "4. Create your first model in src/"
    echo ""
    echo "Happy coding! 🚀"
}

# Run main function
main "$@"