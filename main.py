# main.py — точка входа проекта
import sys

from hunter import VERSION
from hunter.settings import load_config
from hunter.indicators import (
    count_by_type,
    filter_by_confidence,
    load_indicators,
)

CONFIG_PATH = "config.json"
INDICATORS_PATH = "data/indicators.json"


def main(config_path=CONFIG_PATH):
    # Читаемый вывод кириллицы в консоли Windows
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    settings = load_config(config_path)
    indicators = load_indicators(INDICATORS_PATH)
    trusted = filter_by_confidence(indicators, settings["min_confidence"])

    print(f"Threat Hunter {VERSION}")
    print(f"Настройки загружены: {config_path}")
    print(f"Каталог логов: {settings['log_dir']}")
    print(f"Каталог отчётов: {settings['report_dir']}")
    print(f"Минимальная достоверность индикатора: {settings['min_confidence']}")
    print(f"Индикаторы: {INDICATORS_PATH}")
    print(f"  загружено: {len(indicators)}")
    print(f"  прошло порог: {len(trusted)}")
    by_type = ", ".join(
        f"{kind}={count}" for kind, count in sorted(count_by_type(trusted).items())
    )
    print(f"  по типам: {by_type}")
    if settings["verbose"]:
        for ind in sorted(trusted, key=lambda i: (i["type"], i["value"])):
            print(f"  [{ind['type']:<6}] {ind['value']:<32} {ind['confidence']}")
    print("Готово. Чтение логов появится в следующей практике.")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else CONFIG_PATH)
