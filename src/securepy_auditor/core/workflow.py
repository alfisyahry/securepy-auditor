from __future__ import annotations
from pathlib import Path
from typing import Any
from .analyzer import VERSION, auto_profile, clean_data, data_chat, forge_features, phish_analyze, privacy_scan, python_audit, secret_scan, write_csv, write_html, write_json

def execute(input_path: str, question: str | None, target: str | None, one_hot: bool, overwrite: bool, dry_run: bool, output: Path | None, output_format: str, settings: Any) -> dict[str, Any]:
    result = python_audit(Path(input_path))
    if output and output.suffix:
        if output.exists() and not overwrite: raise RuntimeError("Output exists. Choose another path or pass --overwrite.")
        if output_format == "json" or output.suffix.lower() == ".json": write_json(result, output)
        elif output_format == "html" or output.suffix.lower() in {".html", ".htm"}: write_html("SecurePy Auditor Report", result, output)
        elif output_format == "csv": write_csv(result.get("rows", [{"key": k, "value": v} for k, v in result.items()]), output)
        result["output"] = str(output)
    return result
