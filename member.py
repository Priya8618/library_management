class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.issued_books = []

    def to_dict(self):
        return {
            "id": self.member_id,
            "name": self.name,
            "issued_books": self.issued_books
        }