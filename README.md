<h1 align="center">curdrice</h1>

<p align="center">
  <strong>CLI-based Machine Learning Workflow Automation Tool</strong>
</p>

<p align="center">
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/built%20with-Python3-blue.svg" alt="Built with Python 3" /></a>
  <a href="https://pypi.org/project/curdrice-v2/"><img src="https://img.shields.io/pypi/v/curdrice-v2?color=blue&amp;label=pypi%20package" alt="PyPI package version" /></a>
  <a href="https://github.com/AlmondBox-3996/curdrice/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License: MIT" /></a>
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/AlmondBox-3996/curdrice/main/assets/preview.png" alt="curdrice CLI banner" />
</p>

`curdrice` simplifies the machine learning workflow for users of all experience levels through a single command-line interface. Provide a `.csv` dataset, an output `.zip` path, a task type (`classify` or `regress`), and a target column, and `curdrice` handles feature scaling, train/test splitting, multi-model training, metric evaluation, and packaging of trained models in `.joblib` format.

## Table of Contents

- [Key Features](#key-features)
- [How It Works](#how-it-works)
- [Installation](#installation)
- [Usage](#usage)
- [Supported Models and Metrics](#supported-models-and-metrics)
- [Output Artifacts](#output-artifacts)
- [Dataset Requirements](#dataset-requirements)
- [Built With](#built-with)
- [Authors](#authors)
- [Original Repository (Pre-release)](#original-repository-pre-release)
- [License](#license)

## Key Features

- **One-command model benchmarking**: Train and compare multiple scikit-learn algorithms from a single CLI call.
- **Classification and regression support**: Benchmarks 6 classification models or 5 regression models out of the box.
- **Standardized preprocessing**: Applies `StandardScaler` to input features and performs a reproducible 80/20 train/test split (`random_state=42`).
- **Automated model comparison**: Generates a `Metrics.csv` report and prints the best-performing model automatically.
- **Portable model bundle**: Exports all trained `.joblib` model files alongside `Metrics.csv` into one `.zip` archive.

## How It Works

```text
+---------------+     +------------------------------+     +----------------------------+
|  CSV Dataset  | --> | StandardScaler + 80/20 Split | --> |  Train & Evaluate Models   |
+---------------+     +------------------------------+     |  - classify (6 models)     |
                                                           |  - regress  (5 models)     |
                                                           +-------------+--------------+
                                                                         |
                                                                         v
                                                           +----------------------------+
                                                           |  Outputs:                  |
                                                           |  - <dest>.zip (.joblib +   |
                                                           |    Metrics.csv)            |
                                                           |  - Metrics.csv in cwd      |
                                                           |  - Best model printed      |
                                                           +----------------------------+
```

## Installation

### Prerequisites

- Python 3.x
- `pip`

### Install from PyPI

Install the package directly from [PyPI](https://pypi.org/project/curdrice-v2/):

```bash
pip install curdrice-v2
```

### Install from Source

```bash
git clone https://github.com/AlmondBox-3996/curdrice.git
cd curdrice
pip install .
```

For editable local development:

```bash
pip install -e .
```

## Usage

View the CLI help message and available options:

```bash
curdrice --help
```

### Command Syntax

```bash
curdrice -p <dataset_path.csv> -d <output_archive.zip> <command> <target_column>
```

### Options and Commands

| Flag / Command | Type | Description |
| :--- | :--- | :--- |
| `-p`, `--path` | Option | Path to the input `.csv` dataset file (must exist and have a `.csv` extension). |
| `-d`, `--dest` | Option | Destination path for the output `.zip` archive containing trained models and `Metrics.csv`. |
| `classify <target>` | Command | Trains 6 classification models to predict `<target>` and selects the model with the highest weighted F1 score. |
| `regress <target>` | Command | Trains 5 regression models to predict `<target>` and selects the model with the lowest Mean Absolute Percentage Error (MAPE). |

### Examples

**Classification:**

```bash
curdrice -p data/iris.csv -d results/classification_models.zip classify species
```

**Regression:**

```bash
curdrice -p data/housing.csv -d results/regression_models.zip regress price
```

### Loading a Saved Model

After extracting the output `.zip` archive, you can load any trained `.joblib` model in Python:

```python
import joblib
import pandas as pd
from sklearn.preprocessing import StandardScaler

# Load a trained model from the extracted archive
model = joblib.load("RFC.joblib")

# Prepare new feature rows using the same scaling applied during training
df = pd.read_csv("data/iris.csv")
X = df.drop("species", axis=1)
scaler = StandardScaler().fit(X)

X_new_scaled = scaler.transform(X.iloc[:5])
predictions = model.predict(X_new_scaled)
print(predictions)
```

> **Note:** Models are trained on `StandardScaler`-transformed features, so inference inputs should be scaled consistently before calling `model.predict(...)`.

## Supported Models and Metrics

### Classification (`classify`)

| Model | Saved Filename | Key Configuration |
| :--- | :--- | :--- |
| Logistic Regression | `LogReg.joblib` | `multi_class="multinomial"`, `solver="saga"`, `class_weight="balanced"`, `random_state=42` |
| Gaussian Naive Bayes | `NB.joblib` | Default scikit-learn parameters |
| Support Vector Classifier | `SVC.joblib` | `kernel="sigmoid"`, `degree=3`, `class_weight="balanced"`, `decision_function_shape="ovr"`, `random_state=42` |
| Decision Tree Classifier | `DTC.joblib` | `criterion="entropy"`, `class_weight="balanced"`, `random_state=42` |
| Random Forest Classifier | `RFC.joblib` | `criterion="entropy"`, `class_weight="balanced"`, `random_state=42` |
| Gradient Boosting Classifier | `GBC.joblib` | `criterion="friedman_mse"`, `random_state=42` |

- **Evaluation Metrics (`Metrics.csv`)**: `Accuracy Score`, `Precision Score` (weighted), `Recall Score` (weighted), `Jaccard Score` (weighted), `F1 Score` (weighted).
- **Best Model Selection**: Highest `F1 Score`.

### Regression (`regress`)

| Model | Saved Filename | Key Configuration |
| :--- | :--- | :--- |
| Linear Regression | `LinReg.joblib` | Default scikit-learn parameters |
| Lasso Regression | `Lasso.joblib` | `selection="random"`, `random_state=42` |
| Decision Tree Regressor | `DTR.joblib` | `criterion="friedman_mse"`, `random_state=42` |
| Random Forest Regressor | `RFR.joblib` | `criterion="friedman_mse"`, `random_state=42` |
| Gradient Boosting Regressor | `GBR.joblib` | `loss="huber"`, `criterion="friedman_mse"`, `random_state=42` |

- **Evaluation Metrics (`Metrics.csv`)**: `Mean Absolute Error`, `Mean Absolute Percentage Error`, `Mean Squared Error`, `Root Mean Squared Error`, `Mean Squared Log Error`, `Root Mean Squared Log Error`.
- **Best Model Selection**: Lowest `Mean Absolute Percentage Error`.

## Output Artifacts

Each run produces:

1. **Output `.zip` archive** (at the path passed to `-d` / `--dest`): Contains all trained `.joblib` model files for the selected task plus `Metrics.csv`.
2. **`Metrics.csv` in the current working directory**: Retained locally for quick inspection (intermediate `.joblib` files in the working directory are automatically removed after zipping).
3. **Terminal summary**: Prints the name of the top-performing model based on the task's selection metric.

## Dataset Requirements

Before running `curdrice`, make sure your dataset satisfies the following requirements:

- **File format**: Input must be a valid `.csv` file.
- **Numeric, clean features**: All non-target columns are passed directly to `StandardScaler`, so missing values (`NaN`) should be imputed and categorical features should be encoded beforehand.
- **Non-negative regression values**: Because regression evaluation computes Mean Squared Log Error (MSLE), target values and predictions must be non-negative for `regress`.

## Built With

- [Click](https://click.palletsprojects.com/)
- [NumPy](https://numpy.org/)
- [Pandas](https://pandas.pydata.org/)
- [scikit-learn](https://scikit-learn.org/stable/)
- [scikit-learn-extra](https://scikit-learn-extra.readthedocs.io/en/stable/)
- [mlxtend](https://rasbt.github.io/mlxtend/)
- [Joblib](https://joblib.readthedocs.io/en/stable/)
- [openpyxl](https://openpyxl.readthedocs.io/en/stable/)
- [tabulate](https://github.com/astanin/python-tabulate)

## Authors

- [@hrishitb](https://github.com/Hrishit-B)
- [@pranayobla](https://github.com/pranay-obla)
- [@shriharik](https://github.com/shrihari808)
- [@ankitthomas](https://github.com/AlmondBox-3996)

## Original Repository (Pre-release)

[https://github.com/Hrishit-B/hack](https://github.com/Hrishit-B/hack)

## License

This project is licensed under the MIT License -- see the [LICENSE](https://github.com/AlmondBox-3996/curdrice/blob/main/LICENSE) file for details.
