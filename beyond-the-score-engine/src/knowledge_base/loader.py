from pathlib import Path

import yaml


class KnowledgeLoader:
    def load(self, file_path: str | Path) -> dict:
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(
                f"Knowledge file not found: {path}"
            )

        with path.open("r", encoding="utf-8") as file:
            data = yaml.safe_load(file)

        if data is None:
            raise ValueError(
                f"Knowledge file is empty: {path}"
            )

        if not isinstance(data, dict):
            raise ValueError(
                f"Knowledge root must be a mapping: {path}"
            )

        return data