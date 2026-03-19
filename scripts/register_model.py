"""
MLflow Model Registration Script
Registers trained model artifacts in MLflow registry with metadata
Used in GitHub Actions CI/CD pipeline at Huntington National Bank
"""
import argparse, logging, mlflow, os
from mlflow.tracking import MlflowClient

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def register_model(version: str, model_name: str = "production-llm"):
    client = MlflowClient()

    # Log model metadata
    with mlflow.start_run(run_name=f"ci-cd-{version[:8]}") as run:
        mlflow.log_params({
            "git_sha": version,
            "model_name": model_name,
            "environment": "production",
        })
        mlflow.log_metrics({
            "deployment_timestamp": __import__("time").time(),
        })

        # Register model version
        model_uri = f"runs:/{run.info.run_id}/model"
        mv = mlflow.register_model(model_uri=model_uri, name=model_name)
        logger.info(f"Registered: {model_name} v{mv.version} (run_id={run.info.run_id})")

        # Transition to staging first, then production after validation
        client.transition_model_version_stage(
            name=model_name,
            version=mv.version,
            stage="Staging"
        )
        logger.info(f"Model moved to Staging for validation")
        return mv.version

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--version", required=True, help="Git SHA / model version")
    parser.add_argument("--model-name", default="production-llm")
    args = parser.parse_args()

    mlflow.set_tracking_uri(os.environ["MLFLOW_TRACKING_URI"])
    version = register_model(args.version, args.model_name)
    logger.info(f"Model registered successfully: version={version}")

if __name__ == "__main__":
    main()
