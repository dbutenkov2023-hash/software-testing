import platform
import sys
from datetime import datetime, timezone

LABS = [
    "lab01_unittest",
    "lab02_pytest",
    "lab03_coverage",
    "lab04_integration",
    "lab05_github_actions",
]


def main() -> None:
    print("Лабораторні роботи з тестування ПЗ, Бутенков Денис, КН-41")
    print(f"Python {sys.version.split()[0]} на {platform.system()}")
    print(f"Час запуску (UTC): {datetime.now(timezone.utc):%Y-%m-%d %H:%M}")
    for number, lab in enumerate(LABS, 1):
        print(f"{number}. {lab}")


if __name__ == "__main__":
    main()
