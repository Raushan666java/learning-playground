"""
Capstone Project Scaffold
Usage: python project-template.py --data data.csv --model-type random_forest
"""

import argparse
import logging
import json
import os
import sys
from datetime import datetime
from dataclasses import dataclass, asdict
from typing import Optional

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[logging.StreamHandler(sys.stdout), logging.FileHandler("capstone.log")],
)
logger = logging.getLogger("capstone")


@dataclass
class Config:
    data_path: str = "data.csv"
    model_type: str = "random_forest"
    test_size: float = 0.2
    random_seed: int = 42
    model_save_path: str = "model.pkl"
    results_path: str = "results.json"
    verbose: bool = False


class DataLoader:
    def load(self, path: str):
        logger.info(f"Loading data from {path}")
        if not os.path.exists(path):
            raise FileNotFoundError(f"Data file not found: {path}")
        # Placeholder: replace with actual loading logic
        return {"samples": 1000, "features": 10, "path": path}


class ModelTrainer:
    def __init__(self, config: Config):
        self.config = config
        self.model = None

    def train(self, data):
        logger.info(f"Training {self.config.model_type} model...")
        # Placeholder: replace with actual training logic
        self.model = {"type": self.config.model_type, "trained": True}
        return {"accuracy": 0.89, "f1_score": 0.87, "training_time_s": 12.4}

    def save(self, path: str):
        logger.info(f"Saving model to {path}")
        # Placeholder: replace with actual model serialization
        with open(path, "w") as f:
            json.dump(self.model, f)

    def load(self, path: str):
        logger.info(f"Loading model from {path}")
        with open(path) as f:
            self.model = json.load(f)
        return self.model


class Evaluator:
    @staticmethod
    def evaluate(model, data) -> dict:
        logger.info("Running evaluation...")
        # Placeholder: replace with actual evaluation
        return {
            "accuracy": 0.89,
            "precision": 0.91,
            "recall": 0.87,
            "f1": 0.89,
            "auc_roc": 0.94,
        }


def parse_args() -> Config:
    parser = argparse.ArgumentParser(description="AI Capstone Project")
    parser.add_argument("--data", type=str, default="data.csv", help="Path to dataset")
    parser.add_argument("--model-type", type=str, default="random_forest",
                        choices=["random_forest", "xgboost", "neural_network", "linear"],
                        help="Model algorithm")
    parser.add_argument("--test-size", type=float, default=0.2, help="Test split ratio")
    parser.add_argument("--seed", type=int, default=42, help="Random seed")
    parser.add_argument("--save", type=str, default="model.pkl", help="Model save path")
    parser.add_argument("--verbose", action="store_true", help="Enable debug logging")
    args = parser.parse_args()

    config = Config(
        data_path=args.data,
        model_type=args.model_type,
        test_size=args.test_size,
        random_seed=args.seed,
        model_save_path=args.save,
    )
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    return config


def save_results(metrics: dict, path: str):
    output = {
        "timestamp": datetime.utcnow().isoformat(),
        "metrics": metrics,
    }
    with open(path, "w") as f:
        json.dump(output, f, indent=2)
    logger.info(f"Results saved to {path}")


def main():
    config = parse_args()
    logger.info(f"Config: {asdict(config)}")

    data_loader = DataLoader()
    data = data_loader.load(config.data_path)

    trainer = ModelTrainer(config)
    metrics = trainer.train(data)
    trainer.save(config.model_save_path)

    eval_results = Evaluator.evaluate(trainer.model, data)
    save_results(eval_results, config.results_path)

    logger.info(f"Final metrics: {json.dumps(eval_results, indent=2)}")
    logger.info("Capstone pipeline complete.")


if __name__ == "__main__":
    main()
