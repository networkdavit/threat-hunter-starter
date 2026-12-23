"""Загрузка и проверка настроек проекта."""
import json

DEFAULTS = {
    "log_dir": "logs",
    "report_dir": "reports",
    "min_confidence": 0.7,
    "verbose": False,
}


def load_config(path):
    """Читает JSON-файл настроек и возвращает словарь.

    Отсутствующие в файле ключи дополняются значениями по умолчанию.
    """
    with open(path, encoding="utf-8") as f:
        config = json.load(f)

    settings = dict(DEFAULTS)
    settings.update(config)

    if not 0 <= settings["min_confidence"] <= 1:
        raise ValueError(
            "min_confidence должен быть числом от 0 до 1, "
            f"получено: {settings['min_confidence']!r}"
        )
    return settings
