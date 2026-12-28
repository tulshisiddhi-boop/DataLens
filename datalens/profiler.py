
"""
DataLens - Dataset Profiler

Provides automated dataset profiling, including
dataset dimensions, column information, missing
values, duplicate records and descriptive statistics.
"""

import pandas as pd


class DatasetProfiler:
    """Analyze and summarize a pandas DataFrame."""

    def __init__(self, dataframe):
        if not isinstance(dataframe, pd.DataFrame):
            raise TypeError(
                "Expected a pandas DataFrame."
            )

        self.dataframe = dataframe

    def get_shape(self):
        """Return the number of rows and columns."""
        rows, columns = self.dataframe.shape

        return {
            "rows": rows,
            "columns": columns
        }

    def get_column_info(self):
        """Return information about every column."""

        information = []

        for column in self.dataframe.columns:
            information.append({
                "column": column,
                "data_type": str(
                    self.dataframe[column].dtype
                ),
                "non_null_count": int(
                    self.dataframe[column].count()
                ),
                "missing_count": int(
                    self.dataframe[column].isna().sum()
                ),
                "unique_values": int(
                    self.dataframe[column].nunique()
                )
            })

        return information

    def get_missing_values(self):
        """Calculate missing values in each column."""

        missing = self.dataframe.isna().sum()

        return {
            column: int(count)
            for column, count in missing.items()
        }

    def get_duplicate_count(self):
        """Return the number of duplicate rows."""

        return int(
            self.dataframe.duplicated().sum()
        )

    def get_numeric_columns(self):
        """Identify numerical columns."""

        return self.dataframe.select_dtypes(
            include="number"
        ).columns.tolist()

    def get_categorical_columns(self):
        """Identify categorical and text columns."""

        return self.dataframe.select_dtypes(
            include=["object", "category", "string", "bool"]
        ).columns.tolist()

    def get_statistics(self):
        """Generate descriptive statistics."""

        return self.dataframe.describe(
            include="all"
        ).to_dict()

    def generate_profile(self):
        """Generate a complete dataset profile."""

        return {
            "dataset_shape": self.get_shape(),
            "columns": self.get_column_info(),
            "missing_values": self.get_missing_values(),
            "duplicate_rows": self.get_duplicate_count(),
            "numeric_columns": self.get_numeric_columns(),
            "categorical_columns": self.get_categorical_columns(),
            "statistics": self.get_statistics()
        }
