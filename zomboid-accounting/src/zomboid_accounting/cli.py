"""CLI: supports both direct script and package execution."""
import argparse
import sys
from pathlib import Path

# Allow: python3 cli.py ... as well as python3 -m zomboid_accounting.cli ...
if __package__ in (None, ""):
    source_root = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(source_root))
    from zomboid_accounting.csv_repository import CsvItemRepository
else:
    from .csv_repository import CsvItemRepository

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CSV = PROJECT_ROOT / "data" / "items.csv"


def show_items(items):
    if not items:
        print("Предмети не знайдено.")
        return
    print(f"{'ID':<5} {'Name':<20} {'Type':<15} {'Condition':<12} {'Amount':>7}")
    print("-" * 65)
    for item in items:
        print(f"{item.id:<5} {item.name:<20} {item.type:<15} "
              f"{item.condition:<12} {item.amount:>7}")


def show_stats(stats):
    if not stats:
        print("Немає даних для розрахунку.")
        return
    for condition, percent in stats.items():
        print(f"{condition}: {percent:.2f}%")


def build_parser():
    parser = argparse.ArgumentParser(
        prog="zomboid",
        description="Облік предметів першої необхідності для громади виживачів."
    )
    parser.add_argument("--csv", default=str(DEFAULT_CSV),
                        help=f"Шлях до CSV-файлу (за замовчуванням: {DEFAULT_CSV})")
    commands = parser.add_subparsers(dest="command", required=True)

    page = commands.add_parser("list", help="Показати сторінку предметів")
    page.add_argument("--page", type=int, default=1)
    page.add_argument("--size", type=int, default=10)

    get = commands.add_parser("get", help="Отримати предмет за ID")
    get.add_argument("id", type=int)

    search = commands.add_parser("search", help="Пошук за назвою")
    search.add_argument("name")

    commands.add_parser("stats", help="Статистика стану всіх предметів")
    stats_name = commands.add_parser("stats-name",
                                     help="Статистика стану предметів за назвою")
    stats_name.add_argument("name")
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    try:
        repo = CsvItemRepository(args.csv)
        if args.command == "list":
            items = repo.get_page(args.page, args.size)
            show_items(items)
            print(f"Сторінка {args.page}; записів на сторінці: {len(items)}; "
                  f"усього записів: {repo.total_items}")
        elif args.command == "get":
            show_items(repo.search_by_id(args.id))
        elif args.command == "search":
            show_items(repo.search_by_name(args.name))
        elif args.command == "stats":
            show_stats(repo.condition_percentages())
        elif args.command == "stats-name":
            show_stats(repo.condition_percentages(args.name))
    except (FileNotFoundError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
