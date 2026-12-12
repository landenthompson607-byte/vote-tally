from PyQt6.QtWidgets import QMainWindow, QMessageBox
from gui import Ui_MainWindow
from vote_counter import VoteCounter
from vote_storage import CsvVoteStorage, VoteStorage


class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setupUi(self)
        self.__storage: VoteStorage = CsvVoteStorage()
        self.__counter: VoteCounter = self.__load_counter()
        self.button_vote.clicked.connect(lambda: self.submit_vote())
        self.input_candidate.returnPressed.connect(lambda: self.submit_vote())
        self.button_exit.clicked.connect(lambda: self.exit_application())
        self.__update_tally()

    def submit_vote(self) -> None:
        try:
            candidate_number = self.__parse_candidate_input(self.input_candidate.text())
        except ValueError:
            self.__show_message("Invalid (1/2)", is_error=True)
        else:
            candidate_name = self.__counter.cast_vote(candidate_number)
            self.__update_tally()
            try:
                self.__storage.save_votes(self.__counter.get_votes())
            except OSError:
                self.__show_message(
                    f"Voted {candidate_name}, but the vote could not be saved.",
                    is_error=True,
                )
            else:
                self.__show_message(f"Voted {candidate_name}", is_error=False)
        self.input_candidate.clear()
        self.input_candidate.setFocus()

    def exit_application(self) -> None:
        QMessageBox.information(self, "Final Tally", self.__counter.get_tally_text())
        self.close()
    def __parse_candidate_input(self, raw_text: str) -> int:
        cleaned_text = raw_text.strip()
        valid_choices = [str(n) for n in range(1, len(VoteCounter.CANDIDATE_NAMES) + 1)]
        if cleaned_text not in valid_choices:
            raise ValueError("Not a valid candidate number.")
        return int(cleaned_text)

    def __load_counter(self) -> VoteCounter:
        try:
            return VoteCounter(self.__storage.load_votes())
        except (OSError, ValueError):
            self.__show_message("Saved votes could not be read. Starting from 0.", True)
            return VoteCounter()

    def __update_tally(self) -> None:
        self.label_tally.setText(self.__counter.get_tally_text())

    def __show_message(self, message: str, is_error: bool) -> None:
        self.label_message.setStyleSheet("color: #c0392b;" if is_error else "color: #1e8449;")
        self.label_message.setText(message)
