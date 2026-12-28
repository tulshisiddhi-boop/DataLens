
"""
DataLens - Dataset Loader

Provides functionality to load datasets from
CSV and Excel files using pandas.
"""

from pathlib import Path
import pandas as pd


class DatasetLoadError(Exception):
    """Raised when a dataset cannot be loaded."""
    pass


def load_dataset(file_path):
    """
    Load a dataset from a CSV or Excel file.

    Parameters
    ----------
    file_path : str or Path
        Location of the dataset.

    Returns
    -------
    pandas.DataFrame
        Loaded dataset.

    Raises
    ------
    FileNotFoundError
        If the specified file does not exist.

    ValueError
        If the file format is unsupported.

    DatasetLoadError
        If an error occurs while reading the dataset.
    """

    path = Path(file_path)

    # Check whether the file exists
    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {path}"
        )

    # Check whether the path points to a file
    if not path.is_file():
        raise ValueError(
            f"Expected a file, received: {path}"
        )

    # Identify the file format
    extension = path.suffix.lower()

    try:
        if extension == ".csv":
            dataframe = pd.read_csv(path)

        elif extension in (".xlsx", ".xls"):
            dataframe = pd.read_excel(path)

        else:
            raise ValueError(
                f"Unsupported file format: {extension}"
            )

        return dataframe

    except (ValueError, FileNotFoundError):
        raise

    except Exception as error:
        raise DatasetLoadError(
            f"Unable to load dataset: {error}"
        ) from error
