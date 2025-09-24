from typing import Annotated, List, Optional
from fastapi import Depends, FastAPI, HTTPException, Query
from sqlmodel import Field, Session, SQLModel, create_engine, select, Relationship
import json
from pydantic import BaseModel

# --- Configuration de la base de données ---

# Nom du fichier de base de données
sqlite_file_name = "bibliotheque.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

# Configuration du moteur de connexion
connect_args = {"check_same_thread": False}
engine = create_engine(sqlite_url, connect_args=connect_args)

# --- Modèles de Base de Données ---

# Modèle pour les citations
class Quote(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    quote_text: str

    # Clé étrangère pour lier à un livre
    book_id: int | None = Field(default=None, foreign_key="book.id")
    book: "Book" = Relationship(back_populates="quotes")

# Modèle pour le livre
class Book(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    titre: str = Field(index=True)
    description: str
    auteur: str = Field(index=True)
    genre: str  # Stocké comme chaîne JSON
    annee_de_publication: int
    nombre_de_pages: int
    serie: str | None = None  # Stocké comme chaîne JSON
    awards: str | None = None  # Stocké comme chaîne JSON

    # Relation pour lier les citations au livre
    quotes: List["Quote"] = Relationship(back_populates="book")

# --- Fonctions utilitaires pour la base de données ---

# Fonction pour créer les tables de la base de données
def create_db_and_tables():
    print("Création des tables de la base de données...")
    SQLModel.metadata.create_all(engine)
    print("Tables créées.")

# Fonction de dépendance pour obtenir une session de base de données
def get_session():
    with Session(engine) as session:
        yield session

# Alias de dépendance pour simplifier le code
SessionDep = Annotated[Session, Depends(get_session)]

app = FastAPI()

# Événement de démarrage pour créer les tables
@app.on_event("startup")
def on_startup():
    create_db_and_tables()

# --- Points de terminaison de l'API (mis à jour pour la base de données) ---

@app.get("/")
def read_root():
    return {"message": "Bienvenue dans l'API des Livres et Citations avec SQLModel !"}

@app.post("/books/")
def create_book(book: Book, session: SessionDep) -> Book:
    session.add(book)
    session.commit()
    session.refresh(book)
    return book

@app.get("/books/")
def read_all_books(session: SessionDep) -> List[Book]:
    books = session.exec(select(Book)).all()
    return list(books)

@app.get("/books/{book_id}")
def read_book_by_id(book_id: int, session: SessionDep) -> Book:
    book = session.get(Book, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Livre non trouvé")
    return book

@app.delete("/books/{book_id}")
def delete_book(book_id: int, session: SessionDep):
    book = session.get(Book, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Livre non trouvé")
    session.delete(book)
    session.commit()
    return {"message": "Le livre a été supprimé avec succès."}

# Modèle Pydantic pour les requêtes de citation
class QuoteRequest(BaseModel):
    quote_text: str

# Endpoints pour les citations mis à jour
@app.post("/books/{book_id}/quotes/")
def add_quote(book_id: int, quote_data: QuoteRequest, session: SessionDep):
    book = session.get(Book, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Livre non trouvé.")
    
    quote = Quote(quote_text=quote_data.quote_text, book_id=book_id)
    session.add(quote)
    session.commit()
    session.refresh(quote)
    return {"message": "Citation ajoutée avec succès.", "quote": quote}

@app.get("/books/{book_id}/quotes/")
def get_book_quotes(book_id: int, session: SessionDep) -> List[Quote]:
    book = session.get(Book, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Livre non trouvé.")
    return book.quotes

@app.delete("/quotes/{quote_id}")
def delete_quote(quote_id: int, session: SessionDep):
    quote = session.get(Quote, quote_id)
    if not quote:
        raise HTTPException(status_code=404, detail="Citation non trouvée.")
    
    session.delete(quote)
    session.commit()
    return {"message": "Citation supprimée avec succès."}