from datetime import date
from sqlalchemy import select
from sqlalchemy.orm import Session
from models import Author, Book, Member, Loan

class AuthorRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, author_id: int) -> Author | None:
        return self.db.get(Author, author_id)

    def get_all(self) -> list[Author]:
        statement = select(Author).order_by(Author.id)
        return list(self.db.scalars(statement).all())

    def create(self, name: str) -> Author:
        author = Author(name=name)
        self.db.add(author)
        self.db.commit()
        self.db.refresh(author)
        return author

class BookRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, book_id: int) -> Book | None:
        return self.db.get(Book, book_id)

    def get_all(self) -> list[Book]:
        statement = select(Book).order_by(Book.id)
        return list(self.db.scalars(statement).all())

    def get_by_author(self, author_id: int) -> list[Book]:
        statement = select(Book).where(Book.author_id == author_id).order_by(Book.id)
        return list(self.db.scalars(statement).all())

    def create(self, title: str, author_id: int) -> Book:
        book = Book(title=title, author_id=author_id)
        self.db.add(book)
        self.db.commit()
        self.db.refresh(book)
        return book

    def delete(self, book_id: int) -> bool:
        book = self.get_by_id(book_id)
        if book is None:
            return False
        self.db.delete(book)
        self.db.commit()
        return True

class MemberRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, member_id: int) -> Member | None:
        return self.db.get(Member, member_id)

    def get_all(self) -> list[Member]:
        statement = select(Member).order_by(Member.id)
        return list(self.db.scalars(statement).all())

    def create(self, name: str, email: str) -> Member:
        member = Member(name=name, email=email)
        self.db.add(member)
        self.db.commit()
        self.db.refresh(member)
        return member

class LoanRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_member(self, member_id: int) -> list[Loan]:
        statement = select(Loan).where(Loan.member_id == member_id).order_by(Loan.id)
        return list(self.db.scalars(statement).all())

    def get_active_loan_for_book(self, book_id: int) -> Loan | None:
        statement = select(Loan).where(Loan.book_id == book_id, Loan.return_date.is_(None))
        return self.db.scalars(statement).first()

    def create(self, book_id: int, member_id: int, start_date: date, return_date: date | None = None) -> Loan:
        loan = Loan(book_id=book_id, member_id=member_id, start_date=start_date, return_date=return_date)
        self.db.add(loan)
        self.db.commit()
        self.db.refresh(loan)
        return loan