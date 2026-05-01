import sys
from PyQt6.QtWidgets import QApplication
from model import VoteDataManager
from view import VoteWindow
from controller import VoteController


def main() -> None:
    """start the app"""
    app = QApplication(sys.argv)
    model = VoteDataManager('votes.csv')
    view = VoteWindow()
    controller = VoteController(model, view)
    view.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()