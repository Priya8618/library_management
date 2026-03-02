from book import Book
from member import Member
from storage import load_data, save_data


class Library:

    def __init__(self):
        self.data = load_data()

    # Add Book
    def add_book(self, id, title, author):
        book = Book(id, title, author)
        self.data["books"].append(book.to_dict())
        save_data(self.data)
        print("✅ Book Added")

    # View Books
    def show_books(self):
        print("\n--- Books ---")
        for b in self.data["books"]:
            status = "Available" if b["available"] else "Issued"
            print(b["id"], b["title"], "-", b["author"], "-", status)

    # Add Member
    def add_member(self, id, name):
        member = Member(id, name)
        self.data["members"].append(member.to_dict())
        save_data(self.data)
        print("✅ Member Added")

    # Issue Book
    def issue_book(self, book_id, member_id):

        for book in self.data["books"]:
            if book["id"] == book_id and book["available"]:

                for member in self.data["members"]:
                    if member["id"] == member_id:

                        book["available"] = False
                        member["issued_books"].append(book_id)

                        save_data(self.data)
                        print("✅ Book Issued")
                        return

        print("❌ Issue Failed")

    # Return Book
    def return_book(self, book_id, member_id):

        for book in self.data["books"]:
            if book["id"] == book_id:

                for member in self.data["members"]:
                    if member["id"] == member_id:

                        if book_id in member["issued_books"]:
                            book["available"] = True
                            member["issued_books"].remove(book_id)

                            save_data(self.data)
                            print("✅ Book Returned")
                            return

        print("❌ Return Failed")