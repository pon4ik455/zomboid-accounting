import csv
from pathlib import Path
from .models import Item

class CsvItemRepository:
    REQUIRED_COLUMNS = {"ID", "Name", "Type", "Condition", "Amount"}

    def __init__(self, file_path: str | Path):
        self.file_path = Path(file_path)
        self._items: list[Item] = []
        self._load()

    def _load(self) -> None:
        if not self.file_path.is_file():
            raise FileNotFoundError(f"CSV file not found: {self.file_path}")
        with self.file_path.open(encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)
            missing = self.REQUIRED_COLUMNS - set(reader.fieldnames or [])
            if missing:
                raise ValueError("Missing CSV columns: " + ", ".join(sorted(missing)))
            loaded = []
            for line, row in enumerate(reader, start=2):
                try:
                    loaded.append(Item.from_row(row))
                except ValueError as exc:
                    raise ValueError(f"CSV line {line}: {exc}") from exc
        self._items = loaded

    def get_page(self, page: int = 1, page_size: int = 10) -> list[Item]:
        if page < 1 or page_size < 1:
            raise ValueError("page and page_size must be at least 1")
        start = (page - 1) * page_size
        return self._items[start:start + page_size]

    def get_by_id(self, item_id: int) -> Item | None:
        # The assignment sample repeats ID=2; return the first matching row.
        return next((item for item in self._items if item.id == item_id), None)

    def search_by_id(self, item_id: int) -> list[Item]:
        return [item for item in self._items if item.id == item_id]

    def search_by_name(self, name: str) -> list[Item]:
        query = name.strip().casefold()
        return [item for item in self._items if query and query in item.name.casefold()]

    def condition_percentages(self, name: str | None = None) -> dict[str, float]:
        items = self._items if name is None else self.search_by_name(name)
        if not items:
            return {}
        counts: dict[str, int] = {}
        for item in items:
            counts[item.condition] = counts.get(item.condition, 0) + 1
        total = len(items)
        return {key: round(value * 100 / total, 2)
                for key, value in sorted(counts.items())}

    @property
    def total_items(self) -> int:
        return len(self._items)
