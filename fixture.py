from datetime import date
from database import SessionLocal
from models import Author, Book, Member, Loan

def load_fixtures():
    with SessionLocal() as db:
        db.query(Loan).delete()
        db.query(Book).delete()
        db.query(Member).delete()
        db.query(Author).delete()

        authors = [
            Author(name="Ahmed Sefrioui"),
            Author(name="Albert Camus"),
            Author(name="George Orwell"),
            Author(name="J.K. Rowling"),
            Author(name="Isaac Asimov")
        ]

        books = [
            Book(title="Boite a Merveille", author_id=1),
            Book(title="Lala Zoubida", author_id=1),
            Book(title="L'Étranger", author_id=2),
            Book(title="La Peste", author_id=2),
            Book(title="1984", author_id=3),
            Book(title="La Ferme des animaux", author_id=3),
            Book(title="Harry Potter 1", author_id=4),
            Book(title="Harry Potter 2", author_id=4),
            Book(title="Fondation", author_id=5),
            Book(title="Les Robots", author_id=5)
        ]

        members = [
            Member(name="Yassine El hihi", email="yassineelhihi@gmail.com"),
            Member(name="Pierre", email="Pierre.9tal.mchach@gmail.com"),
            Member(name="Charbel Jarjoura", email="Charbel.Jarjoura@gmail.com"),
            Member(name="Messi", email="Lionel.messi@gmail.com"),
            Member(name="Florian Wirtz", email="Florian.wirtz@gmail.com")
        ]

        loans = [
            Loan(book_id=1, member_id=1, start_date=date(2026, 10, 1), return_date=None),
            Loan(book_id=2, member_id=2, start_date=date(2026, 9, 1), return_date=date(2026, 9, 20)),
            Loan(book_id=5, member_id=1, start_date=date(2026, 9, 15), return_date=date(2026, 10, 5))
        ]

        db.add_all(authors)
        db.commit()

        db.add_all(books)
        db.commit()

        db.add_all(members)
        db.commit()

        db.add_all(loans)
        db.commit()

        print("Fin du chargement")

if __name__ == "__main__":
    load_fixtures()