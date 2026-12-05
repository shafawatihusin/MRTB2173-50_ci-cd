
import os
import sys
import pandas as pd

sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), '../src')
    )
)

from main import load_and_process_data


# TEST 1: Check no duplicates remain

def test_no_duplicates():

    df = load_and_process_data(
        "data/dataset.csv",
        "data/test_processed.csv"
    )

    assert df.duplicated().sum() == 0


# TEST 2: Check correct row count

def test_row_count_is_correct():

    original = pd.read_csv("data/dataset.csv")

    cleaned = load_and_process_data(
        "data/dataset.csv",
        "data/test_processed.csv"
    )

    expected = len(original) - original.duplicated().sum()

    assert len(cleaned) == expected


# TEST 3: Check columns are preserved

def test_columns_are_preserved():

    original = pd.read_csv("data/dataset.csv")

    cleaned = load_and_process_data(
        "data/dataset.csv",
        "data/test_processed.csv"
    )

    assert list(original.columns) == list(cleaned.columns)


# TEST 4: Check output file is saved

def test_output_file_is_saved():

    output_path = "data/test_processed.csv"

    cleaned = load_and_process_data(
        "data/dataset.csv",
        output_path
    )

    assert os.path.exists(output_path)

    saved = pd.read_csv(output_path)

    assert len(saved) == len(cleaned)


# TEST 5: Check known duplicates

def test_known_duplicates_small_example():

    sample = pd.DataFrame({
        "age": [25, 30, 25, 40, 30, 50],
        "sex": [1, 0, 1, 1, 0, 1]
    })

    cleaned = sample.drop_duplicates()

    assert len(cleaned) == 4
