
"""
DataLens - Data Quality Assessment

Identifies common data quality issues, including
missing values, duplicate records, empty rows,
empty columns and constant columns.

Provides a basic data quality score.
"""

import pandas as pd


class DataQualityChecker:
    """Assess the quality of a pandas DataFrame."""

    def __init__(self, dataframe):
        if not isinstance(dataframe, pd.DataFrame):
            raise TypeError(
                "Expected a pandas DataFrame."
            )

        self.dataframe = dataframe

    def check_missing_values(self):
        """Identify missing values in each column."""

        missing = self.dataframe.isna().sum()

        return {
            column: int(count)
            for column, count in missing.items()
            if count > 0
        }

    def check_duplicates(self):
        """Count duplicate records."""

        return int(
            self.dataframe.duplicated().sum()
        )

    def check_empty_rows(self):
        """Count rows containing only missing values."""

        return int(
            self.dataframe.isna().all(axis=1).sum()
        )

    def check_empty_columns(self):
        """Identify columns containing only missing values."""

        return [
            column
            for column in self.dataframe.columns
            if self.dataframe[column].isna().all()
        ]

    def check_constant_columns(self):
        """Identify columns with only one unique value."""

        return [
            column
            for column in self.dataframe.columns
            if self.dataframe[column].nunique(dropna=False) <= 1
        ]

    def get_missing_percentage(self):
        """Calculate the percentage of missing values."""

        total_cells = self.dataframe.size

        if total_cells == 0:
            return 0.0

        missing_cells = int(
            self.dataframe.isna().sum().sum()
        )

        return round(
            (missing_cells / total_cells) * 100,
            2
        )

    def calculate_quality_score(self):
        """
        Calculate a basic completeness score.

        Score = Percentage of non-missing cells.

        This score measures completeness only. It does
        not represent overall data accuracy or validity.
        """

        return round(
            100 - self.get_missing_percentage(),
            2
        )

    def generate_quality_report(self):
        """Generate a complete data quality report."""

        return {
            "total_rows": len(self.dataframe),
            "total_columns": len(self.dataframe.columns),
            "missing_values": self.check_missing_values(),
            "missing_percentage": self.get_missing_percentage(),
            "duplicate_rows": self.check_duplicates(),
            "empty_rows": self.check_empty_rows(),
            "empty_columns": self.check_empty_columns(),
            "constant_columns": self.check_constant_columns(),
            "completeness_score": self.calculate_quality_score()
        }
