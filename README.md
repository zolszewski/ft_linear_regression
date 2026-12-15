# FT Linear Regression

A small Python project that predicts a car's price from its mileage using linear regression trained with gradient descent.

## Setup

Python 3 and `make` are required. Run any target below; the `install` dependency automatically creates `.venv` and installs `matplotlib`.

## Usage

```bash
make train     # Train and create theta.csv
make estimate  # Prompt for mileage and estimate its price
make plot      # Display the regression plot
make shell     # Open a shell with the virtual environment activated
```

The Make targets run inside `.venv` automatically, so users do not need to activate the environment manually. To activate it in the current shell instead:

```bash
source .venv/bin/activate
```

## Files

- `linear_regression.py` — trains the model and saves parameters to `theta.csv`
- `estimate.py` — asks for mileage and prints the estimated price
- `plot.py` — displays the training or regression visualization
- `data.csv` — mileage and price data used for training

## Figures

### Affine Function

![Affine function](plots/affine_function.png)

### Theta Evolution

![Theta evolution](plots/theta_evolution.png)