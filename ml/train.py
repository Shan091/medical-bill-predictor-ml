"""Train the Keras regression model served by the Medical Bill Predictor API.

The Django API (``predictor/views.py``) builds one row of eight columns per
request and expects the model to return ``log(cost)``:

    age, bmi, children, sex_male, smoker_yes,
    region_northwest, region_southeast, region_southwest

This script produces exactly that contract, so a freshly trained model can be
dropped in as ``predictor/final_insurance_model.keras`` without touching the
views. The ``Normalization`` layer lives *inside* the model, which means the
API never has to ship a separate scaler.

Usage
-----
    python ml/train.py --data data/insurance.csv
    python ml/train.py --data data/insurance.csv --quick   # single config

The dataset is the public "Medical Cost Personal Datasets" file from Kaggle
(1338 rows, columns: age, sex, bmi, children, smoker, region, charges).
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
import tensorflow as tf

FEATURE_COLUMNS = [
    "age",
    "bmi",
    "children",
    "sex_male",
    "smoker_yes",
    "region_northwest",
    "region_southeast",
    "region_southwest",
]

TARGET_COLUMN = "charges"
REQUIRED_COLUMNS = ["age", "sex", "bmi", "children", "smoker", "region", "charges"]

DEFAULT_OUTPUT = Path("predictor/final_insurance_model.keras")


def load_dataset(csv_path: Path) -> pd.DataFrame:
    """Read the CSV and fail early with a readable message if it is unusable."""
    if not csv_path.is_file():
        raise FileNotFoundError(
            f"Could not find {csv_path}. Download insurance.csv from Kaggle "
            "and pass its location with --data."
        )

    frame = pd.read_csv(csv_path)
    missing = [column for column in REQUIRED_COLUMNS if column not in frame.columns]
    if missing:
        raise ValueError(f"{csv_path} is missing required columns: {missing}")

    return frame


def build_features(frame: pd.DataFrame) -> tuple[pd.DataFrame, np.ndarray]:
    """One-hot encode the categoricals and log-transform the target.

    ``region_northeast`` is deliberately dropped: it is the reference level, so
    the four region columns stay linearly independent and match the API's
    hand-built input row.
    """
    features = pd.DataFrame(
        {
            "age": frame["age"].astype("float32"),
            "bmi": frame["bmi"].astype("float32"),
            "children": frame["children"].astype("float32"),
            "sex_male": (frame["sex"].str.lower() == "male").astype("float32"),
            "smoker_yes": (frame["smoker"].str.lower() == "yes").astype("float32"),
            "region_northwest": (frame["region"] == "northwest").astype("float32"),
            "region_southeast": (frame["region"] == "southeast").astype("float32"),
            "region_southwest": (frame["region"] == "southwest").astype("float32"),
        }
    )[FEATURE_COLUMNS]

    # Medical costs are strongly right-skewed; training on log(cost) keeps a
    # handful of five-figure bills from dominating the loss. The API undoes it
    # with np.exp().
    target = np.log(frame[TARGET_COLUMN].to_numpy(dtype="float64"))
    return features, target.astype("float32")


def build_model(
    input_dim: int, units: int, learning_rate: float
) -> tf.keras.Model:
    """Two hidden ReLU layers over a Normalization layer, linear output.

    This is a regression network, not a classifier: the final layer is a single
    unbounded unit trained with MSE on log-dollars.
    """
    model = tf.keras.Sequential(
        [
            tf.keras.Input(shape=(input_dim,), name="patient_features"),
            tf.keras.layers.Normalization(axis=-1, name="normalization"),
            tf.keras.layers.Dense(units, activation="relu"),
            tf.keras.layers.Dense(units * 2, activation="relu"),
            tf.keras.layers.Dense(1, activation="linear", name="log_cost"),
        ]
    )
    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=learning_rate),
        loss="mse",
        metrics=["mae"],
    )
    return model


def train_one(
    train_x: np.ndarray,
    train_y: np.ndarray,
    val_x: np.ndarray,
    val_y: np.ndarray,
    units: int,
    learning_rate: float,
    batch_size: int,
    epochs: int,
) -> tuple[tf.keras.Model, float]:
    """Fit a single configuration and return it with its validation loss."""
    tf.keras.utils.set_random_seed(42)

    model = build_model(train_x.shape[1], units, learning_rate)
    # The Normalization layer learns mean/variance from the training split only,
    # so validation data never leaks into preprocessing.
    model.get_layer("normalization").adapt(train_x)

    callbacks = [
        tf.keras.callbacks.EarlyStopping(
            monitor="val_loss",
            patience=25,
            min_delta=1e-4,
            restore_best_weights=True,
        ),
        tf.keras.callbacks.ReduceLROnPlateau(
            monitor="val_loss", factor=0.5, patience=10, min_lr=1e-6
        ),
    ]

    history = model.fit(
        train_x,
        train_y,
        validation_data=(val_x, val_y),
        epochs=epochs,
        batch_size=batch_size,
        callbacks=callbacks,
        verbose=0,
    )

    best_val_loss = float(np.min(history.history["val_loss"]))
    return model, best_val_loss


def report_dollar_metrics(
    model: tf.keras.Model, features: np.ndarray, target_log: np.ndarray
) -> dict[str, float]:
    """Score the model in dollars, the units a user actually cares about."""
    predicted = np.exp(model.predict(features, verbose=0).ravel())
    actual = np.exp(target_log)

    residuals = predicted - actual
    mae = float(np.mean(np.abs(residuals)))
    rmse = float(np.sqrt(np.mean(residuals**2)))
    variance = float(np.sum((actual - actual.mean()) ** 2))
    r2 = float(1 - np.sum(residuals**2) / variance) if variance else float("nan")
    return {"mae_usd": mae, "rmse_usd": rmse, "r2": r2}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--data",
        type=Path,
        default=Path("data/insurance.csv"),
        help="Path to the Kaggle insurance.csv file.",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=DEFAULT_OUTPUT,
        help=f"Where to save the trained model (default: {DEFAULT_OUTPUT}).",
    )
    parser.add_argument("--epochs", type=int, default=400)
    parser.add_argument(
        "--quick",
        action="store_true",
        help="Skip the grid search and train the tuned 64/128 configuration only.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    frame = load_dataset(args.data)
    features, target = build_features(frame)

    rng = np.random.default_rng(42)
    shuffled = rng.permutation(len(features))
    split = int(len(features) * 0.8)
    train_idx, val_idx = shuffled[:split], shuffled[split:]

    train_x = features.to_numpy()[train_idx]
    val_x = features.to_numpy()[val_idx]
    train_y = target[train_idx]
    val_y = target[val_idx]

    if args.quick:
        grid = [(64, 1e-4, 16)]
    else:
        grid = [
            (units, learning_rate, batch_size)
            for units in (32, 64, 128)
            for learning_rate in (1e-3, 1e-4)
            for batch_size in (16, 32)
        ]

    best: tuple[float, tf.keras.Model, tuple[int, float, int]] | None = None
    for units, learning_rate, batch_size in grid:
        model, val_loss = train_one(
            train_x,
            train_y,
            val_x,
            val_y,
            units=units,
            learning_rate=learning_rate,
            batch_size=batch_size,
            epochs=args.epochs,
        )
        print(
            f"units={units:<4} lr={learning_rate:<7} batch={batch_size:<3} "
            f"val_loss={val_loss:.5f}"
        )
        if best is None or val_loss < best[0]:
            best = (val_loss, model, (units, learning_rate, batch_size))

    assert best is not None
    val_loss, model, (units, learning_rate, batch_size) = best

    metrics = report_dollar_metrics(model, val_x, val_y)
    print("\nBest configuration")
    print(f"  units={units}, lr={learning_rate}, batch={batch_size}")
    print(f"  validation loss (log-MSE) = {val_loss:.5f}")
    print(f"  MAE  = ${metrics['mae_usd']:,.0f}")
    print(f"  RMSE = ${metrics['rmse_usd']:,.0f}")
    print(f"  R2   = {metrics['r2']:.3f}")

    args.out.parent.mkdir(parents=True, exist_ok=True)
    model.save(args.out)
    print(f"\nSaved model to {args.out}")


if __name__ == "__main__":
    main()
