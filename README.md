# MLOps CI/CD GitOps Pipeline — GitHub Actions + ArgoCD + MLflow

Full ML deployment pipeline automating vulnerability scans, model registry, canary releases, and blue-green rollouts. Built from production experience at Huntington National Bank managing 5 production LLMs.

## Pipeline Flow
```
Code Push → GitHub Actions → Trivy Scan → MLflow Registry → ArgoCD → Canary → Production
```

## Key Results
- Fully automated from code push to production deployment
- Trivy vulnerability scanning on every image build
- Canary + blue-green rollouts with automatic rollback
- Zero manual deployment steps via GitOps

## Tech Stack
GitHub Actions · ArgoCD · MLflow · Kubeflow · Helm · Kustomize · Trivy · Terraform

## Structure
```
├── .github/workflows/  # CI/CD pipeline definitions
├── helm/               # Helm charts for deployments
├── argocd/             # ArgoCD Application manifests
├── mlflow/             # MLflow tracking + registry
├── kubeflow/           # Kubeflow pipeline definitions
├── scripts/            # Utility scripts
└── terraform/          # Infrastructure as code
```
