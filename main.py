from core.config_loader import load_config
from core.engine import PromptOptimizationEngine
from tasks.sentiment_task import SentimentTask
from tasks.extraction_task import ExtractionTask
from core.strategy_selector import StrategySelector

import time
from evaluation.experiment_logger import ExperimentLogger


def evaluate(program, dataset, metric):
    correct = 0
    for ex in dataset:
        pred = program(text=ex.text)
        if metric(ex, pred):
            correct += 1
    return correct / len(dataset)


def run_task(task, config):
    print(f"\n===== Running Task: {task.get_name()} =====")
    print(f"Strategy: {config['optimization']['strategy']}")

    program = task.get_program()
    trainset = task.get_trainset()
    metric = task.get_metric()

    engine = PromptOptimizationEngine(config)
    logger = ExperimentLogger()

    # --------------------
    # Baseline
    # --------------------
    baseline = evaluate(program, trainset, metric)
    print("Baseline Accuracy:", baseline)

    # --------------------
    # Optimization
    # --------------------
    start_time = time.time()
    optimized_program = engine.optimize(program, trainset, metric)
    runtime = time.time() - start_time

    optimized_score = evaluate(optimized_program, trainset, metric)
    print("Optimized Accuracy:", optimized_score)

    # --------------------
    # Log experiment
    # --------------------
    logger.log({
        "timestamp": time.time(),
        "task": task.get_name(),
        "optimizer": config["optimization"]["strategy"],
        "baseline_score": baseline,
        "optimized_score": optimized_score,
        "improvement": round(optimized_score - baseline, 4),
        "runtime_seconds": round(runtime, 2),
        "dataset_size": len(trainset)
    })


def main():
    config = load_config("configs/config.yaml")

    tasks = [
        SentimentTask(),
        ExtractionTask()
    ]

    for task in tasks:
        trainset = task.get_trainset()

        # Always use intelligent strategy selection
        selected_strategy = StrategySelector.choose(task, trainset)
        config["optimization"]["strategy"] = selected_strategy

        print("\n===== STRATEGY AUTO-SELECTION ENABLED =====")
        run_task(task, config)


if __name__ == "__main__":
    main()
