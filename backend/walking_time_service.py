from __future__ import annotations

import importlib.util
import re
from pathlib import Path
from types import ModuleType
from typing import Any


CALCULATOR_FILE = Path(__file__).with_name("Door 4 Walking Time.py")


def _load_calculator() -> ModuleType:
    spec = importlib.util.spec_from_file_location("door4_walking_time", CALCULATOR_FILE)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Unable to load calculator from {CALCULATOR_FILE}")

    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


calculator = _load_calculator()


def _natural_sort_key(value: str) -> list[Any]:
    return [int(part) if part.isdigit() else part.lower() for part in re.split(r"(\d+)", value)]


def normalize_gate(gate: str) -> str:
    return gate.strip().upper()


def get_gate_metadata() -> dict[str, Any]:
    gates = sorted(calculator.gate_to_node.keys(), key=_natural_sort_key)
    return {
        "gates": gates,
        "gate_to_node": {gate: calculator.gate_to_node[gate] for gate in gates},
    }


def calculate_walking_time(start_gate: str, end_gate: str) -> dict[str, Any]:
    normalized_start = normalize_gate(start_gate)
    normalized_end = normalize_gate(end_gate)
    gate_to_node = calculator.gate_to_node

    if normalized_start not in gate_to_node:
        raise ValueError(f"Unknown start gate: {start_gate}")
    if normalized_end not in gate_to_node:
        raise ValueError(f"Unknown end gate: {end_gate}")

    warnings: list[str] = []
    if normalized_start == normalized_end:
        seconds = 0
        path = [gate_to_node[normalized_start]]
        warnings.append("Start and end gate are the same.")
    else:
        seconds, path = calculator.shortest_time_between_gates(normalized_start, normalized_end)

    return {
        "start_gate": normalized_start,
        "end_gate": normalized_end,
        "seconds": seconds,
        "formatted_time": calculator.format_time(seconds),
        "path": path,
        "distance": None,
        "warnings": warnings,
    }
