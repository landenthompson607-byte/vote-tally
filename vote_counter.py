from typing import Optional

class VoteCounter:
    CANDIDATE_NAMES: tuple[str, ...] = ("John", "Jane")

    def __init__(self, starting_votes: Optional[dict[str, int]] = None) -> None:
        starting_votes = starting_votes or {}
        self.__votes: dict[str, int] = {}
        for name in self.CANDIDATE_NAMES:
            count = starting_votes.get(name, 0)
            if count < 0:
                raise ValueError(f"Vote count for {name} cannot be negative.")
            self.__votes[name] = count

    def cast_vote(self, candidate_number: int) -> str:
        if not 1 <= candidate_number <= len(self.CANDIDATE_NAMES):
            raise ValueError("Candidate number is not on the candidate menu.")
        candidate_name = self.CANDIDATE_NAMES[candidate_number - 1]
        self.__votes[candidate_name] += 1
        return candidate_name

    def get_votes(self) -> dict[str, int]:
        return dict(self.__votes)

    def get_total_votes(self) -> int:
        return sum(self.__votes.values())

    def get_tally_text(self) -> str:
        parts = [f"{name} – {count}" for name, count in self.__votes.items()]
        parts.append(f"Total – {self.get_total_votes()}")
        return ", ".join(parts)
