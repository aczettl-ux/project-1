from PyQt6 import uic
from PyQt6.QtWidgets import QDialog, QMainWindow


class ResultsDialog(QDialog):
    def __init__(self, dogs: int, cats: int) -> None:
        """load results dialog"""
        super().__init__()
        uic.loadUi('results_window.ui', self)
        self.dogsValueLabel.setText(str(dogs))
        self.catsValueLabel.setText(str(cats))
        self.dismissButton.clicked.connect(self.close)


class VerifyDialog(QDialog):
    def __init__(self, vote: str, can_change: bool) -> None:
        """load verify dialog"""
        super().__init__()
        uic.loadUi('verify_window.ui', self)

        self.change_vote = False

        if can_change:
            self.messageLabel.setText('You have already voted.')
            self.voteLabel.setText('Current choice: {}'.format(vote))
            self.changeButton.clicked.connect(self.change_clicked)
        else:
            self.messageLabel.setText('You have already changed your vote once.')
            self.voteLabel.setText('You have reached your limit.')
            self.changeButton.hide()

        self.dismissButton.clicked.connect(self.close)

    def change_clicked(self) -> None:
        """set change vote choice"""
        self.change_vote = True
        self.close()


class VoteWindow(QMainWindow):
    def __init__(self) -> None:
        """load main window"""
        super().__init__()
        uic.loadUi('vote_window.ui', self)
        self.setFixedSize(420, 240)

    def get_uid(self) -> str:
        """return uid text"""
        return self.uidInput.text().strip()

    def get_selected_vote(self) -> str:
        """return selected vote"""
        if self.dogsRadio.isChecked():
            return 'Dogs'

        if self.catsRadio.isChecked():
            return 'Cats'

        return ''

    def clear_uid(self) -> None:
        """clear uid box"""
        self.uidInput.clear()

    def clear_vote(self) -> None:
        """clear selected vote"""
        self.dogsRadio.setAutoExclusive(False)
        self.catsRadio.setAutoExclusive(False)
        self.dogsRadio.setChecked(False)
        self.catsRadio.setChecked(False)
        self.dogsRadio.setAutoExclusive(True)
        self.catsRadio.setAutoExclusive(True)

    def show_uid_page(self) -> None:
        """show uid screen"""
        self.stackedWidget.setCurrentIndex(0)

    def show_vote_page(self) -> None:
        """show vote screen"""
        self.stackedWidget.setCurrentIndex(1)

    def reset_screen(self) -> None:
        """reset screen"""
        self.clear_uid()
        self.clear_vote()
        self.show_uid_page()

    def show_error(self, message: str) -> None:
        """show error window"""
        dialog = VerifyDialog('', False)
        dialog.setWindowTitle('Error')
        dialog.messageLabel.setText(message)
        dialog.voteLabel.setText('')
        dialog.changeButton.hide()
        dialog.exec()

    def show_results(self, dogs: int, cats: int) -> None:
        """show results window"""
        dialog = ResultsDialog(dogs, cats)
        dialog.exec()

    def show_verify(self, vote: str, can_change: bool) -> bool:
        """show verify window"""
        dialog = VerifyDialog(vote, can_change)
        dialog.exec()
        return dialog.change_vote