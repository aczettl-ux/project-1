from model import VoteDataManager
from view import VoteWindow


class VoteController:
    def __init__(self, model: VoteDataManager, view: VoteWindow) -> None:
        """connect model and view"""
        self.__model = model
        self.__view = view
        self.__changing_vote = False
        self.connect_buttons()
        self.__view.show_uid_page()

    def connect_buttons(self) -> None:
        """connect button clicks"""
        self.__view.resultsButton.clicked.connect(self.show_results)
        self.__view.verifyButton.clicked.connect(self.verify_uid)
        self.__view.saveButton.clicked.connect(self.save_vote)

    def valid_uid(self) -> bool:
        """check uid input"""
        uid = self.__view.get_uid()

        if uid == '':
            self.__view.show_error('Enter a UID.')
            return False

        if len(uid) < 3:
            self.__view.show_error('UID must be initials plus PIN.')
            return False

        if not uid[0].isalpha() or not uid[1].isalpha():
            self.__view.show_error('UID must start with initials.')
            return False

        if not uid[2:].isdigit():
            self.__view.show_error('UID must end with a PIN.')
            return False

        return True

    def show_results(self) -> None:
        """show vote totals"""
        try:
            totals = self.__model.get_totals()
            self.__view.show_results(totals['Dogs'], totals['Cats'])
            self.__view.reset_screen()

        except Exception:
            self.__view.show_error('Could not load results.')

    def verify_uid(self) -> None:
        """verify voter uid"""
        if not self.valid_uid():
            return

        uid = self.__view.get_uid()

        try:
            if self.__model.has_voted(uid):
                vote = self.__model.get_vote(uid)
                changes = self.__model.get_changes(uid)
                can_change = changes < 1
                change_vote = self.__view.show_verify(vote, can_change)

                if change_vote:
                    self.__changing_vote = True
                    self.__view.show_vote_page()
                else:
                    self.__changing_vote = False
                    self.__view.reset_screen()
            else:
                self.__changing_vote = False
                self.__view.show_vote_page()

        except Exception:
            self.__view.show_error('Could not verify UID.')

    def save_vote(self) -> None:
        """save vote"""
        uid = self.__view.get_uid()
        vote = self.__view.get_selected_vote()

        if uid == '':
            self.__view.show_error('Enter a UID.')
            self.__view.show_uid_page()
            return

        if vote == '':
            self.__view.show_error('Choose Dogs or Cats.')
            return

        try:
            if self.__changing_vote:
                self.__model.change_vote(uid, vote)
            else:
                self.__model.save_vote(uid, vote)

            self.__changing_vote = False
            self.__view.reset_screen()

        except Exception:
            self.__view.show_error('Could not save vote.')