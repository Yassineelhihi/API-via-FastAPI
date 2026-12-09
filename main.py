from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from repositories import AuthorRepository, BookRepository, MemberRepository, LoanRepository
from schemas import AuthorCreate, BookCreate, MemberCreate, LoanCreate

app = FastAPI()

# AUTEURS
@app.get("/authors")
def get_authors(db: Session = Depends(get_db)):
    repo = AuthorRepository(db)
    return repo.get_all()

@app.post("/authors")
def create_author(author_data: AuthorCreate, db: Session = Depends(get_db)):
    repo = AuthorRepository(db)
    return repo.create(name=author_data.name)

@app.get("/authors/{author_id}")
def get_author(author_id: int, db: Session = Depends(get_db)):
    repo = AuthorRepository(db)
    author = repo.get_by_id(author_id)
    if author is None:
        raise HTTPException(status_code=404, detail="Auteur introuvable")
    return author

@app.get("/authors/{author_id}/books")
def get_author_books(author_id: int, db: Session = Depends(get_db)):
    author_repo = AuthorRepository(db)
    if author_repo.get_by_id(author_id) is None:
        raise HTTPException(status_code=404, detail="Auteur introuvable")
    book_repo = BookRepository(db)
    return book_repo.get_by_author(author_id)

# OUVRAGES

@app.get("/books")
def get_books(db: Session = Depends(get_db)):
    repo = BookRepository(db)
    return repo.get_all()

@app.post("/books")
def create_book(book_data: BookCreate, db: Session = Depends(get_db)):
    author_repo = AuthorRepository(db)
    if author_repo.get_by_id(book_data.author_id) is None:
        raise HTTPException(status_code=404, detail="Auteur introuvable")
    book_repo = BookRepository(db)
    return book_repo.create(
        title=book_data.title,
        author_id=book_data.author_id
    )

@app.get("/books/{book_id}")
def get_book(book_id: int, db: Session = Depends(get_db)):
    repo = BookRepository(db)
    book = repo.get_by_id(book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Ouvrage introuvable")
    return book

@app.delete("/books/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    repo = BookRepository(db)
    success = repo.delete(book_id)
    if not success:
        raise HTTPException(status_code=404, detail="Ouvrage introuvable")
    return {"message": "Ouvrage supprimé"}

# ADHERENTS 

@app.get("/members")
def get_members(db: Session = Depends(get_db)):
    repo = MemberRepository(db)
    return repo.get_all()

@app.post("/members")
def create_member(member_data: MemberCreate, db: Session = Depends(get_db)):
    repo = MemberRepository(db)
    return repo.create(name=member_data.name, email=member_data.email)

@app.get("/members/{member_id}/loans")
def get_member_loans(member_id: int, db: Session = Depends(get_db)):
    member_repo = MemberRepository(db)
    if member_repo.get_by_id(member_id) is None:
        raise HTTPException(status_code=404, detail="Adhérent introuvable")
    loan_repo = LoanRepository(db)
    return loan_repo.get_by_member(member_id)

# EMPRUNTS

@app.post("/loans")
def create_loan(loan_data: LoanCreate, db: Session = Depends(get_db)):
    member_repo = MemberRepository(db)
    if member_repo.get_by_id(loan_data.member_id) is None:
        raise HTTPException(status_code=404, detail="Adhérent introuvable")

    book_repo = BookRepository(db)
    if book_repo.get_by_id(loan_data.book_id) is None:
        raise HTTPException(status_code=404, detail="Ouvrage introuvable")

    loan_repo = LoanRepository(db)
    if loan_repo.get_active_loan_for_book(loan_data.book_id) is not None:
        raise HTTPException(status_code=400, detail="Cet ouvrage est déjà emprunté")

    return loan_repo.create(
        book_id=loan_data.book_id,
        member_id=loan_data.member_id,
        start_date=loan_data.start_date,
        return_date=loan_data.return_date
    )