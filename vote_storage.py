import csv
from pathlib import Path

class VoteStorage:
    def load_votes(self) -> dict[str, int]:
        raise NotImplementedError("Subclasses must implement load_votes().")

    def save_votes(self, votes: dict[str, int]) -> None:
        raise NotImplementedError("Subclasses must implement save_votes().")

class CsvVoteStorage(VoteStorage):
    def __init__(self, file_name: str = "votes.csv") -> None:
        self.__file_path: Path = Path(__file__).with_name(file_name)

    def load_votes(self) -> dict[str, int]:
        if not self.__file_path.exists():
            return {}
        votes: dict[str, int] = {}
        try:
            with open(self.__file_path, newline="", encoding="utf-8") as csv_file:
                for row in csv.DictReader(csv_file):
                    votes[row["candidate"]] = int(row["votes"])
        except (KeyError, TypeError, ValueError, csv.Error) as error:
            raise ValueError(
                f"{self.__file_path.name} is not in the expected format."
            ) from error
        return votes

    def save_votes(self, votes: dict[str, int]) -> None:
        with open(self.__file_path, "w", newline="", encoding="utf-8") as csv_file:
            writer = csv.writer(csv_file)
            writer.writerow(["candidate", "votes"])
            for candidate_name, vote_count in votes.items():
                writer.writerow([candidate_name, vote_count])
