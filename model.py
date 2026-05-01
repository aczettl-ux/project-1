import csv
import os


class CsvDataStore:
    def __init__(self, filename: str) -> None:
        """set csv file name"""
        self.__filename = filename

    def get_filename(self) -> str:
        """return csv file name"""
        return self.__filename


class VoteDataManager(CsvDataStore):
    def __init__(self, filename: str) -> None:
        """set up vote data"""
        super().__init__(filename)
        self.create_file()

    def create_file(self) -> None:
        """create vote file if missing"""
        if not os.path.isfile(self.get_filename()):
            with open(self.get_filename(), 'w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(['uid', 'vote', 'changes'])

    def get_votes(self) -> dict:
        """return all votes"""
        votes = {}

        try:
            with open(self.get_filename(), 'r', newline='') as file:
                reader = csv.DictReader(file)

                for row in reader:
                    uid = row.get('uid', '')
                    vote = row.get('vote', '')
                    changes = row.get('changes', '0')

                    if uid != '':
                        votes[uid] = {'vote': vote, 'changes': int(changes)}

        except FileNotFoundError:
            self.create_file()

        return votes

    def has_voted(self, uid: str) -> bool:
        """check if uid voted"""
        votes = self.get_votes()
        return uid in votes

    def get_vote(self, uid: str) -> str:
        """return vote for uid"""
        votes = self.get_votes()

        if uid in votes:
            return votes[uid]['vote']

        return ''

    def get_changes(self, uid: str) -> int:
        """return number of vote changes"""
        votes = self.get_votes()

        if uid in votes:
            return votes[uid]['changes']

        return 0

    def save_vote(self, uid: str, vote: str) -> None:
        """save new vote"""
        votes = self.get_votes()
        votes[uid] = {'vote': vote, 'changes': 0}
        self.write_votes(votes)

    def change_vote(self, uid: str, vote: str) -> None:
        """change existing vote"""
        votes = self.get_votes()

        if uid in votes:
            votes[uid]['vote'] = vote
            votes[uid]['changes'] = votes[uid]['changes'] + 1

        self.write_votes(votes)

    def write_votes(self, votes: dict) -> None:
        """write votes to csv"""
        with open(self.get_filename(), 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['uid', 'vote', 'changes'])

            for uid in votes:
                writer.writerow([uid, votes[uid]['vote'], votes[uid]['changes']])

    def get_totals(self) -> dict:
        """return vote totals"""
        votes = self.get_votes()
        totals = {'Dogs': 0, 'Cats': 0}

        for uid in votes:
            vote = votes[uid]['vote']

            if vote in totals:
                totals[vote] += 1

        return totals