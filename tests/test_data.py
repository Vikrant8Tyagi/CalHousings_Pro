import pandas as pd

# -----------------------------------------
# Test 1: Column existence
# -----------------------------------------
def test_column_existence():
    # Simulate a minimal valid California Housing dataset
    data = {
        "MedInc": [8.3252, 7.2574],
        "HouseAge": [41.0, 52.0],
        "AveRooms": [6.98, 8.28],
        "AveBedrms": [1.02, 1.07],
        "Population": [322.0, 496.0],
        "AveOccup": [2.55, 2.80],
        "Latitude": [37.88, 37.85],
        "Longitude": [-122.23, -122.24],
        "MedHouseVal": [4.526, 3.521],
        "extra_column": ["A", "B"]  # Unrelated column
    }

    df = pd.DataFrame(data)

    required_columns = [
        "MedInc",
        "HouseAge",
        "AveRooms",
        "AveBedrms",
        "Population",
        "AveOccup",
        "Latitude",
        "Longitude",
        "MedHouseVal"
    ]

    for col in required_columns:
        assert col in df.columns, f"Column {col} is missing from DataFrame"

# -----------------------------------------
# Test 2: Cleaning logic
# -----------------------------------------
def test_cleaning_logic():
    # Simulate data with a missing value in a critical column
    data = {
        "MedInc": [8.3252, None],   # Missing value
        "HouseAge": [41.0, 52.0],
        "AveRooms": [6.98, 8.28],
        "AveBedrms": [1.02, 1.07],
        "Population": [322.0, 496.0],
        "AveOccup": [2.55, 2.80],
        "Latitude": [37.88, 37.85],
        "Longitude": [-122.23, -122.24],
        "MedHouseVal": [4.526, 3.521]
    }

    df = pd.DataFrame(data)

    critical_columns = [
        "MedInc",
        "HouseAge",
        "AveRooms",
        "AveBedrms",
        "Population",
        "AveOccup",
        "Latitude",
        "Longitude",
        "MedHouseVal"
    ]

    # Apply same cleaning logic as baseline.py
    df_cleaned = df.dropna(subset=critical_columns)

    # Assert row with NaN was removed
    assert len(df_cleaned) == 1
