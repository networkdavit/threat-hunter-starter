"""Работа с индикаторами компрометации (IOC)."""
import json


def load_indicators(path):
    """Возвращает список индикаторов из JSON-файла."""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def filter_by_confidence(indicators, min_confidence):
    """Оставляет индикаторы с достоверностью не ниже порога."""
    return [ind for ind in indicators if ind["confidence"] >= min_confidence]


def count_by_type(indicators):
    """Возвращает словарь {тип индикатора: количество}."""
    counts = {}
    for ind in indicators:
        counts[ind["type"]] = counts.get(ind["type"], 0) + 1
    return counts
