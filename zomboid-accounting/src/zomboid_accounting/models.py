from dataclasses import dataclass

@dataclass(frozen=True, slots=True)
class Item:
    id: int
    name: str
    type: str
    condition: str
    amount: int

    @classmethod
    def from_row(cls, row: dict[str, str]) -> "Item":
        try:
            item_id, amount = int(row["ID"]), int(row["Amount"])
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(f"Invalid ID or Amount: {row}") from exc
        name, item_type, condition = (row.get(k, "").strip()
                                      for k in ("Name", "Type", "Condition"))
        if not name or not item_type or not condition:
            raise ValueError(f"Name, Type and Condition cannot be empty: {row}")
        if amount < 0:
            raise ValueError("Amount cannot be negative")
        return cls(item_id, name, item_type, condition, amount)
