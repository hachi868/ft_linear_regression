# ft_linear_regression

Linear regression implementation with gradient descent for car price prediction.

## Requirements

- Python >= 3.11
- matplotlib >= 3.10.0

## Installation

### Option 1: Using uv (recommended)
```bash
uv sync
```

### Option 2: Using pip
```bash
pip install -r requirements.txt
```

## Usage

### 1. Train the model
```bash
python train.py
```
This will:
- Read training data from `data/data.csv`
- Train a linear regression model using gradient descent
- Save the model parameters to `models/model.json`

### 2. Predict car prices
```bash
python predict.py
```
Enter a mileage value and get the estimated price.

### 3. Visualize (Bonus)
```bash
python visualize.py
```
Displays a graph with:
- Training data points (blue)
- Regression line (red)

## Project Structure

```
.
├── data/
│   └── data.csv          # Training data
├── models/
│   └── model.json        # Trained model parameters
├── tests/
│   ├── test_utils.py     # Unit tests for utils
│   ├── test_predict.py   # Tests for predict
│   └── test_train.py     # Tests for train
├── utils.py              # Shared utilities
├── train.py              # Training program
├── predict.py            # Prediction program
├── visualize.py          # Visualization (bonus)
└── requirements.txt      # Dependencies
```

## Testing

### Run all tests
```bash
python -m unittest discover tests
```

### Run individual test files
```bash
# Test utils module
python -m unittest tests.test_utils -v

# Test predict module
python -m unittest tests.test_predict -v

# Test train module
python -m unittest tests.test_train -v
```

### Run specific test classes
```bash
# Test only estimate_price function
python -m unittest tests.test_utils.TestEstimatePrice

# Test only load_model function
python -m unittest tests.test_predict.TestLoadModel

# Test only train module
python -m unittest tests.test_train.TestTrain
```

### Run with verbose output
```bash
python -m unittest discover tests -v
```

## Notes

- **precision.py**: This is a bonus feature that calculates model accuracy metrics (R², MSE, RMSE, MAE). It's experimental and not part of the mandatory evaluation.

## Algorithm

Uses gradient descent with the following formulas:
- Hypothesis: `estimatePrice(mileage) = θ0 + (θ1 * mileage)`
- Update rules as specified in the project requirements

Data is normalized before training for better convergence.