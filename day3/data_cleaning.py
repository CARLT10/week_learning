"""Load, clean, and inspect a tabular dataset.

Usage:
	python data_cleaning.py input.csv --output-dir artifacts

Requires pandas. MLflow tracking is optional: install ``mlflow`` and pass
``--mlflow`` to log run parameters and generated artifacts. CrewAI, LangGraph,
and Ragas are intentionally not used here: agent orchestration and RAG
evaluation are not needed for a deterministic data-cleaning exercise.
"""

from __future__ import annotations

import argparse
import json
import logging
import re
from pathlib import Path
from typing import Any

import pandas as pd

LOGGER = logging.getLogger("data_cleaning")


def load_data(path: str | Path) -> pd.DataFrame:
	"""Load a CSV file and fail clearly for a missing or empty input."""
	source = Path(path)
	if not source.is_file():
		raise FileNotFoundError(f"Input file does not exist: {source}")
	frame = pd.read_csv(source)
	if frame.empty and len(frame.columns) == 0:
		raise ValueError(f"Input CSV has no columns: {source}")
	return frame


def normalize_column_names(frame: pd.DataFrame) -> pd.DataFrame:
	"""Return a copy with unique, lowercase snake_case column names."""
	result = frame.copy()
	names: list[str] = []
	used: set[str] = set()
	for original in result.columns:
		name = re.sub(r"[^a-zA-Z0-9]+", "_", str(original).strip()).strip("_").lower()
		name = name or "column"
		candidate, suffix = name, 2
		while candidate in used:
			candidate = f"{name}_{suffix}"
			suffix += 1
		names.append(candidate)
		used.add(candidate)
	result.columns = names
	return result


def clean_data(frame: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, Any]]:
	"""Normalize headers, trim text, remove duplicate rows, and fill missing values.

	Text columns use their most frequent non-null value (or ``"Unknown"`` if
	entirely empty); numeric columns use their median (or zero if entirely empty).
	"""
	cleaned = normalize_column_names(frame)
	cleaned = cleaned.replace(r"^\s*$", pd.NA, regex=True)
	for column in cleaned.select_dtypes(include=["object", "string"]).columns:
		cleaned[column] = cleaned[column].map(
			lambda value: value.strip() if isinstance(value, str) else value
		)
		cleaned[column] = cleaned[column].replace(r"^\s*$", pd.NA, regex=True)

	before_duplicates = len(cleaned)
	cleaned = cleaned.drop_duplicates().copy()
	removed_duplicates = before_duplicates - len(cleaned)

	missing_before = {str(k): int(v) for k, v in cleaned.isna().sum().items()}
	for column in cleaned.columns:
		if not cleaned[column].isna().any():
			continue
		if pd.api.types.is_numeric_dtype(cleaned[column]):
			fill_value = cleaned[column].median()
			cleaned[column] = cleaned[column].fillna(0 if pd.isna(fill_value) else fill_value)
		else:
			modes = cleaned[column].mode(dropna=True)
			cleaned[column] = cleaned[column].fillna(modes.iloc[0] if not modes.empty else "Unknown")

	report = {
		"rows_after_cleaning": int(len(cleaned)),
		"columns": [str(column) for column in cleaned.columns],
		"duplicate_rows_removed": int(removed_duplicates),
		"missing_values_before_fill": missing_before,
		"missing_values_after_cleaning": {str(k): int(v) for k, v in cleaned.isna().sum().items()},
	}
	return cleaned, report


def inspect_data(frame: pd.DataFrame) -> dict[str, Any]:
	"""Create JSON-safe shape, type, missingness, and descriptive summaries."""
	numeric = frame.describe(include="number").round(4).to_dict()
	categorical = frame.describe(include=["object", "string", "category"]).to_dict()
	return {
		"shape": {"rows": int(frame.shape[0]), "columns": int(frame.shape[1])},
		"dtypes": {str(column): str(dtype) for column, dtype in frame.dtypes.items()},
		"missing_values": {str(column): int(count) for column, count in frame.isna().sum().items()},
		"numeric_summary": numeric,
		"categorical_summary": categorical,
	}


def _write_json(path: Path, data: dict[str, Any]) -> None:
	path.write_text(json.dumps(data, indent=2, default=str) + "\n", encoding="utf-8")


def run_pipeline(input_path: str | Path, output_dir: str | Path, use_mlflow: bool = False) -> dict[str, Any]:
	"""Run the reproducible cleaning workflow and save data plus inspection reports."""
	output = Path(output_dir)
	output.mkdir(parents=True, exist_ok=True)
	source = Path(input_path)
	raw = load_data(source)
	cleaned, cleaning_report = clean_data(raw)
	inspection = inspect_data(cleaned)

	cleaned_path = output / f"{source.stem}_cleaned.csv"
	cleaning_report_path = output / "cleaning_report.json"
	inspection_path = output / "inspection_report.json"
	cleaned.to_csv(cleaned_path, index=False)
	_write_json(cleaning_report_path, cleaning_report)
	_write_json(inspection_path, inspection)

	if use_mlflow:
		try:
			import mlflow
		except ImportError as exc:
			raise RuntimeError("MLflow logging requested; install it with: pip install mlflow") from exc
		with mlflow.start_run():
			mlflow.log_param("input_file", source.name)
			mlflow.log_param("duplicate_rows_removed", cleaning_report["duplicate_rows_removed"])
			mlflow.log_metric("rows_after_cleaning", len(cleaned))
			mlflow.log_metric("columns_after_cleaning", len(cleaned.columns))
			mlflow.log_artifact(str(cleaned_path))
			mlflow.log_artifact(str(cleaning_report_path))
			mlflow.log_artifact(str(inspection_path))

	LOGGER.info("Cleaned %s rows; artifacts saved to %s", len(cleaned), output)
	return {"cleaned_data": cleaned_path, "cleaning_report": cleaning_report_path,
			"inspection_report": inspection_path}


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("input", help="Path to the source CSV file")
	parser.add_argument("--output-dir", default="artifacts", help="Directory for cleaned data and reports")
	parser.add_argument("--mlflow", action="store_true", help="Log this run and artifacts to MLflow")
	args = parser.parse_args()
	logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
	paths = run_pipeline(args.input, args.output_dir, args.mlflow)
	for label, path in paths.items():
		print(f"{label}: {path}")


if __name__ == "__main__":
	main()
