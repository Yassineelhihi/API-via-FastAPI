from datetime import date
from pydantic import BaseModel, field_validator, model_validator
from email_validator import validate_email, EmailNotValidError


# Modèles pour Auteur
class AuthorCreate(BaseModel):
    name: str


# Modèles pour Livre
class BookCreate(BaseModel):
    title: str
    author_id: int


# Modèles pour Adhérent avec validation via email_validator
class MemberCreate(BaseModel):
    name: str
    email: str

    @field_validator("email")
    def validate_member_email(cls, value: str) -> str:
        try:
            # Vérification et normalisation de l'adresse avec email_validator
            email_info = validate_email(value, check_deliverability=False)
            return email_info.normalized
        except EmailNotValidError as e:
            raise ValueError(f"Adresse email invalide : {str(e)}")


# Modèles pour Emprunt avec validation des dates
class LoanCreate(BaseModel):
    book_id: int
    member_id: int
    start_date: date
    return_date: date | None = None

    @model_validator(mode="after")
    def validate_dates(self):
        if self.return_date is not None and self.return_date < self.start_date:
            raise ValueError("La date de retour ne peut pas être antérieure à la date de début.")
        return self