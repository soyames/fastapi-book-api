from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()
#dictionnaire de livres
#creation de livress avec plusieurs attributs. livre id, titre, description, auteur, genre, année de publication, nombre de pages, série (si applicable) sont en anglais
books = {
    1: {
        "id": 1,
        "titre": "Le Hobbit",
        "description": "Une aventure classique pour trouver un trésor gardé par un dragon.",
        "auteur": "J.R.R. Tolkien",
        "genre": ["Fantaisie", "Aventure"],
        "annee_de_publication": 1937,
        "nombre_de_pages": 310,
        "serie": {"nom": "Le Hobbit", "numero_de_livre": 1}
    },
    2: {
        "id": 2,
        "titre": "La Communauté de l'Anneau",
        "description": "Première partie de la trilogie du Seigneur des Anneaux.",
        "auteur": "J.R.R. Tolkien",
        "genre": ["Fantaisie", "High Fantasy"],
        "annee_de_publication": 1954,
        "nombre_de_pages": 423,
        "serie": {"nom": "Le Seigneur des Anneaux", "numero_de_livre": 1}
    },
    3: {
        "id": 3,
        "titre": "Les Deux Tours",
        "description": "Le deuxième tome de la trilogie épique de fantaisie.",
        "auteur": "J.R.R. Tolkien",
        "genre": ["Fantaisie", "High Fantasy"],
        "annee_de_publication": 1954,
        "nombre_de_pages": 352,
        "serie": {"nom": "Le Seigneur des Anneaux", "numero_de_livre": 2}
    },
    4: {
        "id": 4,
        "titre": "Le Retour du Roi",
        "description": "Le dernier tome de la trilogie du Seigneur des Anneaux.",
        "auteur": "J.R.R. Tolkien",
        "genre": ["Fantaisie", "High Fantasy"],
        "annee_de_publication": 1955,
        "nombre_de_pages": 416,
        "serie": {"nom": "Le Seigneur des Anneaux", "numero_de_livre": 3}
    },
    5: {
        "id": 5,
        "titre": "Harry Potter à l'école des sorciers",
        "description": "Le début d'un voyage magique pour un jeune sorcier.",
        "auteur": "J.K. Rowling",
        "genre": ["Fantaisie", "Jeunesse"],
        "annee_de_publication": 1997,
        "nombre_de_pages": 223,
        "serie": {"nom": "Harry Potter", "numero_de_livre": 1}
    },
    6: {
        "id": 6,
        "titre": "Harry Potter et la Chambre des secrets",
        "description": "La deuxième année de Harry à Poudlard.",
        "auteur": "J.K. Rowling",
        "genre": ["Fantaisie", "Jeunesse"],
        "annee_de_publication": 1998,
        "nombre_de_pages": 251,
        "serie": {"nom": "Harry Potter", "numero_de_livre": 2}
    },
    7: {
        "id": 7,
        "titre": "Harry Potter et le Prisonnier d'Azkaban",
        "description": "Harry fait face à un mystérieux prisonnier évadé.",
        "auteur": "J.K. Rowling",
        "genre": ["Fantaisie", "Jeunesse"],
        "annee_de_publication": 1999,
        "nombre_de_pages": 317,
        "serie": {"nom": "Harry Potter", "numero_de_livre": 3}
    },
    8: {
        "id": 8,
        "titre": "Harry Potter et la Coupe de feu",
        "description": "Un tournoi apporte le danger à Poudlard.",
        "auteur": "J.K. Rowling",
        "genre": ["Fantaisie", "Jeunesse"],
        "annee_de_publication": 2000,
        "nombre_de_pages": 636,
        "serie": {"nom": "Harry Potter", "numero_de_livre": 4}
    },
    9: {
        "id": 9,
        "titre": "Harry Potter et l'Ordre du Phénix",
        "description": "Harry forme l'Armée de Dumbledore.",
        "auteur": "J.K. Rowling",
        "genre": ["Fantaisie", "Jeunesse"],
        "annee_de_publication": 2003,
        "nombre_de_pages": 766,
        "serie": {"nom": "Harry Potter", "numero_de_livre": 5}
    },
    10: {
        "id": 10,
        "titre": "Harry Potter et le Prince de sang-mêlé",
        "description": "Harry découvre le passé de Voldemort.",
        "auteur": "J.K. Rowling",
        "genre": ["Fantaisie", "Jeunesse"],
        "annee_de_publication": 2005,
        "nombre_de_pages": 607,
        "serie": {"nom": "Harry Potter", "numero_de_livre": 6}
    },
    11: {
        "id": 11,
        "titre": "Harry Potter et les Reliques de la Mort",
        "description": "La bataille finale contre Lord Voldemort.",
        "auteur": "J.K. Rowling",
        "genre": ["Fantaisie", "Jeunesse"],
        "annee_de_publication": 2007,
        "nombre_de_pages": 607,
        "serie": {"nom": "Harry Potter", "numero_de_livre": 7}
    },
    12: {
        "id": 12,
        "titre": "Le Trône de fer",
        "description": "Le premier tome de la saga du Trône de fer.",
        "auteur": "George R.R. Martin",
        "genre": ["Fantaisie", "Fantaisie épique"],
        "annee_de_publication": 1996,
        "nombre_de_pages": 694,
        "serie": {"nom": "Le Trône de fer", "numero_de_livre": 1}
    },
    13: {
        "id": 13,
        "titre": "A Clash of Kings",
        "description": "Le deuxième livre de la série épique.",
        "auteur": "George R.R. Martin",
        "genre": ["Fantaisie", "Fantaisie épique"],
        "annee_de_publication": 1998,
        "nombre_de_pages": 768,
        "serie": {"nom": "Le Trône de fer", "numero_de_livre": 2}
    },
    14: {
        "id": 14,
        "titre": "Le Nom du vent",
        "description": "La chronique de la vie d'un sorcier légendaire.",
        "auteur": "Patrick Rothfuss",
        "genre": ["Fantaisie", "High Fantasy"],
        "annee_de_publication": 2007,
        "nombre_de_pages": 662,
        "serie": {"nom": "La Chronique du Tueur de Roi", "numero_de_livre": 1}
    },
    15: {
        "id": 15,
        "titre": "La Voie des Rois",
        "description": "Une grande épopée dans un monde de super-orages et de magie.",
        "auteur": "Brandon Sanderson",
        "genre": ["Fantaisie", "Fantaisie épique"],
        "annee_de_publication": 2010,
        "nombre_de_pages": 1007,
        "serie": {"nom": "Les Archives de Roshar", "numero_de_livre": 1}
    },
    16: {
        "id": 16,
        "titre": "Le Lion, la Sorcière blanche et l'Armoire magique",
        "description": "Des enfants découvrent un monde magique à travers une armoire.",
        "auteur": "C.S. Lewis",
        "genre": ["Fantaisie", "Littérature pour enfants"],
        "annee_de_publication": 1950,
        "nombre_de_pages": 206,
        "serie": {"nom": "Les Chroniques de Narnia", "numero_de_livre": 2}
    },
    17: {
        "id": 17,
        "titre": "Eragon",
        "description": "Un jeune garçon de ferme trouve un œuf de dragon.",
        "auteur": "Christopher Paolini",
        "genre": ["Fantaisie", "Jeunesse"],
        "annee_de_publication": 2002,
        "nombre_de_pages": 503,
        "serie": {"nom": "L'Héritage", "numero_de_livre": 1}
    },
    18: {
        "id": 18,
        "titre": "Fils-des-brumes : L'Empire Ultime",
        "description": "Une histoire de cambriolage fantastique dans un monde sombre.",
        "auteur": "Brandon Sanderson",
        "genre": ["Fantaisie"],
        "annee_de_publication": 2006,
        "nombre_de_pages": 541,
        "serie": {"nom": "Fils-des-brumes", "numero_de_livre": 1}
    },
    19: {
        "id": 19,
        "titre": "L'Oeil du Monde",
        "description": "Le premier livre de la série La Roue du Temps.",
        "auteur": "Robert Jordan",
        "genre": ["Fantaisie", "Fantaisie épique"],
        "annee_de_publication": 1990,
        "nombre_de_pages": 832,
        "serie": {"nom": "La Roue du Temps", "numero_de_livre": 1}
    },
    20: {
        "id": 20,
        "titre": "Dune",
        "description": "Une épopée de science-fiction sur une planète désertique.",
        "auteur": "Frank Herbert",
        "genre": ["Science-fiction"],
        "annee_de_publication": 1965,
        "nombre_de_pages": 412,
        "awards": ["Prix Hugo", "Prix Nebula"],
        "serie": {"nom": "Dune", "numero_de_livre": 1}
    },
    21: {
        "id": 21,
        "titre": "Les Mensonges de Locke Lamora",
        "description": "Les aventures d'un voleur dans un cadre fantastique.",
        "auteur": "Scott Lynch",
        "genre": ["Fantaisie", "Cambriolage"],
        "annee_de_publication": 2006,
        "nombre_de_pages": 499,
        "serie": {"nom": "Gentleman Bastard", "numero_de_livre": 1}
    },
    22: {
        "id": 22,
        "titre": "La Couleur de la Magie",
        "description": "Le premier roman de fantaisie comique de la série des Annales du Disque-monde.",
        "auteur": "Terry Pratchett",
        "genre": ["Fantaisie", "Humour"],
        "annee_de_publication": 1983,
        "nombre_de_pages": 288,
        "serie": {"nom": "Le Disque-monde", "numero_de_livre": 1}
    },
    23: {
        "id": 23,
        "titre": "Les Jardins de la Lune",
        "description": "Une introduction à la saga du Livre des Martyrs.",
        "auteur": "Steven Erikson",
        "genre": ["Fantaisie", "Fantaisie épique"],
        "annee_de_publication": 1999,
        "nombre_de_pages": 667,
        "serie": {"nom": "Le Livre des Martyrs", "numero_de_livre": 1}
    },
    24: {
        "id": 24,
        "titre": "Jonathan Strange & Mr Norrell",
        "description": "Un roman historique sur le retour de la magie anglaise.",
        "auteur": "Susanna Clarke",
        "genre": ["Fantaisie", "Historique"],
        "annee_de_publication": 2004,
        "nombre_de_pages": 782
    },
    25: {
        "id": 25,
        "titre": "Servir froid",
        "description": "La première partie de la trilogie La Première Loi.",
        "auteur": "Joe Abercrombie",
        "genre": ["Fantaisie", "Grimdark"],
        "annee_de_publication": 2006,
        "nombre_de_pages": 515,
        "serie": {"nom": "La Première Loi", "numero_de_livre": 1}
    },
    26: {
        "id": 26,
        "titre": "Les Magiciens",
        "description": "Un groupe d'étudiants dans un collège secret de magie.",
        "auteur": "Lev Grossman",
        "genre": ["Fantaisie", "Contemporain"],
        "annee_de_publication": 2009,
        "nombre_de_pages": 402,
        "serie": {"nom": "Les Magiciens", "numero_de_livre": 1}
    },
    27: {
        "id": 27,
        "titre": "American Gods",
        "description": "Des dieux anciens de la mythologie s'affrontent dans la vie moderne.",
        "auteur": "Neil Gaiman",
        "genre": ["Fantaisie", "Fantaisie urbaine"],
        "annee_de_publication": 2001,
        "nombre_de_pages": 592
    },
    28: {
        "id": 28,
        "titre": "Le Prieuré de l'Oranger",
        "description": "Une épopée autonome avec des dragons et des reines.",
        "auteur": "Samantha Shannon",
        "genre": ["Fantaisie", "High Fantasy"],
        "annee_de_publication": 2019,
        "nombre_de_pages": 848
    },
    29: {
        "id": 29,
        "titre": "De bons présages",
        "description": "Un ange et un démon tentent d'empêcher l'apocalypse.",
        "auteur": ["Terry Pratchett", "Neil Gaiman"],
        "genre": ["Fantaisie", "Humour"],
        "annee_de_publication": 1990,
        "nombre_de_pages": 288
    },
    30: {
        "id": 30,
        "titre": "Player One",
        "description": "Une chasse au trésor dans un monde de réalité virtuelle.",
        "auteur": "Ernest Cline",
        "genre": ["Science-fiction"],
        "annee_de_publication": 2011,
        "nombre_de_pages": 374
    }
}
#dictionnaire de citations
quotes = {
    1: ["Dans un trou de hobbit vivait un hobbit.", "Tous ceux qui errent ne sont pas perdus."],
    2: ["J'aurais aimé que cela ne se soit pas produit de mon temps, dit Frodon. Moi aussi, dit Gandalf, et ainsi font tous ceux qui vivent pour voir de telles époques.", "C’est une entreprise dangereuse, Frodon, de s’aventurer au-delà de sa porte."],
   3: ["Il y a du bon en ce monde, et ça vaut la peine de se battre pour ça.", "Le monde est en effet plein de périls, et il y a en lui bien des endroits sombres."],
    4: ["Le plateau est mis, les pièces bougent. Nous arrivons enfin à la grande bataille de notre temps.", "La mort n’est qu’une porte. Le temps n’est qu’une fenêtre."],
    5: ["Il ne faut pas s'attarder sur les rêves et oublier de vivre.", "Tu es un sorcier, Harry."],
   6: ["Ce sont nos choix, Harry, qui montrent ce que nous sommes vraiment, bien plus que nos capacités.", "La lecture est un voyage. C'est un portail vers une autre dimension."],
    7: ["Ceux qui nous aiment ne nous quittent jamais vraiment.", "Le bonheur peut être trouvé même dans les moments les plus sombres, si l'on se souvient seulement d'allumer la lumière."],
    8: ["Nous ne sommes aussi forts que nous sommes unis, aussi faibles que nous sommes divisés.", "Des temps sombres et difficiles nous attendent."],
    9: ["Le monde n’est pas divisé entre les bonnes personnes et les Mangemorts.", "L'indifférence et la négligence causent souvent beaucoup plus de dégâts que l'aversion pure et simple."],
    10: ["La vérité est une chose belle et terrible, et doit donc être traitée avec une grande prudence.", "C'était un bon professeur, et il a donné à Harry tout ce qu'il savait."],
   11: ["Ne plains pas les morts, Harry. Plains plutôt les vivants, et surtout ceux qui vivent sans amour.", "De toutes les choses que j'ai vues, c'est la plus merveilleuse."],
    12: ["L'hiver vient.", "Ce que je fais pour l'amour."],
    13: ["La justice du roi est une chose froide et terrible.", "La nuit est sombre et pleine de terreurs."],
    14: ["C'est comme une chanson, une partie profonde de toi qui te dit qui tu es.", "Il y a trois choses que tous les sages craignent : la mer en tempête, une nuit sans lune et la colère d'un homme doux."],
    15: ["Le pas le plus important qu'un homme puisse faire est le prochain.", "Le voyage avant la destination."],
    16: ["Toujours l'hiver mais jamais Noël.", "Une fois un roi à Narnia, toujours un roi à Narnia."],
    17: ["Le plus grand cadeau est la passion de la lecture.", "Que les étoiles vous apportent la paix et que le vent vous apporte le réconfort."],
    18: ["Il y a toujours un autre secret.", "La survie est une chose à la fois belle et terrible."],
    19: ["La Roue du Temps tourne, et les Âges vont et viennent.", "Il n'y a pas de fins, seulement des débuts."],
    20: ["La peur est le tueur d'esprit.", "Je ne dois pas avoir peur. La peur est la petite mort qui apporte l'anéantissement total."],
    21: ["Ils disent que tu ne peux pas être un héros et un voleur, mais tu peux être les deux.", "Je ne serai pas un pion dans votre jeu."],
    22: ["Il y a un dicton qui dit que tout ça est de la magie, mais c'est juste de la science que nous ne comprenons pas encore.", "La vie est ce que tu en fais. Ne laisse pas les autres te dire quoi faire."],
    23: ["Le cœur de l'empire, ce sont ses habitants.", "Que vaut une vie ? La peine de se battre pour elle, la peine de mourir pour elle."],
    24: ["Il m'a parlé, et j'ai eu l'impression que le monde chantait.", "On ne peut pas aimer ce qu'on ne connaît pas."],
    25: ["La meilleure chose qu'un homme puisse faire est de ne rien faire du tout.", "Un homme qui pense qu'il sait tout ne sait rien du tout."],
    26: ["Qu'est-ce que la magie ? C'est juste un mot.", "La magie ne concerne pas le pouvoir, elle concerne le but."],
    27: ["Nous mourons tous. Le but n'est pas de vivre éternellement, mais de créer quelque chose qui le fera.", "Le monde est une tapisserie d'histoires."],
    28: ["Le monde est brisé, mais nous pouvons le réparer.", "Les dragons ne sont pas des créatures de mythe, ce sont des créatures de feu et de rage."],
    29: ["La fin du monde est un bon moment pour apprendre à connaître son voisin.", "Le livre n'est pas la destination, c'est le voyage."],
    30: ["La réalité est un monde de fantaisie.", "La seule façon de gagner est de jouer au jeu."]
}

# Modèle Pydantic pour la structure d'un Livre
class Livre(BaseModel):
    id: int
    titre: str
    description: str
    auteur: str
    genre: list[str]
    annee_de_publication: int
    nombre_de_pages: int
    # serie est optionnel, donc nous allons l'inclure dans un modèle séparé si besoin
    # ou utiliser un champ par défaut. Pour l'instant, nous le laissons simple.
class QuoteRequest(BaseModel):
    citation: str
    
@app.get("/")
def read_root():
    return {"message": "Bienvenue dans l'API des Livres et Citations !", "points_de_acces": ["/books/", "/quotes/", "/docs"]}

@app.get("/books/")
def get_all():
    """
    Retourne tous les livres.
    """
    return list(books.values())

@app.get("/books/{id}")
def get_by_id(id: int):
    """
    Retourne les livres avec un ID spécifique.
    Déclenche une erreur 404 si l'ID du livre n'existe pas.
    """
    if id not in books:
        raise HTTPException(status_code=404, detail=f"Le livre avec l'ID {id} n'existe pas.")
    return books[id]

@app.post("/books/")
def create(book: dict):
    """
    Crée un nouveau livre.
    Déclenche une erreur 400 si la clé 'id' est manquante.
    """
    if "id" not in book:
        raise HTTPException(status_code=400, detail="La clé 'id' est obligatoire pour le livre.")
    books[book["id"]] = book
    return {"message": f"Nous avons désormais {len(books)} livres dans la bibliothèque."}

@app.delete("/books/{id}")
def delete(id: int):
    """
    Supprime un livre par son ID.
    Déclenche une erreur 404 si l'ID du livre n'existe pas.
    """
    if id not in books:
        raise HTTPException(status_code=404, detail=f"Le livre avec l'ID {id} n'existe pas.")
    del books[id]
    return {"message": f"Le livre avec l'ID {id} a été supprimé avec succès."}

# mettre à jour les ressources
@app.put("/books/{id}")
def update_book(id: int, livre: Livre):
    """
    Met à jour un livre existant par son ID.
    Le corps de la requête doit contenir toutes les informations du livre.
    Déclenche une erreur 404 si le livre n'existe pas.
    """
    if id not in books:
        raise HTTPException(status_code=404, detail=f"Le livre avec l'ID {id} n'existe pas.")
    
    # Validation pour s'assurer que l'ID dans l'URL correspond à l'ID dans le corps de la requête
    if id != livre.id:
        raise HTTPException(status_code=400, detail="L'ID dans l'URL ne correspond pas à l'ID du livre dans le corps de la requête.")

    books[id] = livre.model_dump()
    return {"message": f"Le livre avec l'ID {id} a été mis à jour avec succès.", "livre": books[id]}

@app.get("/quotes/")
def get_all_quotes():
    """
    Retourne toutes les citations pour tous les livres.
    """
    return quotes

@app.get("/books/{book_id}/quotes/")
def get_book_quotes(book_id: int):
    """
    Retourne toutes les citations pour un livre spécifique par son ID.
    Déclenche une erreur 404 si l'ID du livre n'existe pas ou n'a pas de citations.
    """
    if book_id not in quotes:
        raise HTTPException(status_code=404, detail="Livre non trouvé ou n'a pas de citations.")
    return quotes[book_id]

@app.post("/books/{book_id}/quotes/")
def add_quote(book_id: int, quote_data: QuoteRequest):
    """
    Ajoute une nouvelle citation à un livre spécifique.
    """
    if book_id not in quotes:
        raise HTTPException(status_code=404, detail="Livre non trouvé.")

    quotes[book_id].append(quote_data.citation)
    return {"message": "Citation ajoutée avec succès.", "citations": quotes[book_id]}

@app.delete("/books/{book_id}/quotes/")
def delete_quote(book_id: int, quote_data: QuoteRequest):
    """
    Supprime une citation spécifique d'un livre.
    """
    if book_id not in quotes:
        raise HTTPException(status_code=404, detail="Livre non trouvé.")
    
    try:
        quotes[book_id].remove(quote_data.citation)
        return {"message": "Citation supprimée avec succès.", "citations": quotes[book_id]}
    except ValueError:
        raise HTTPException(status_code=404, detail="La citation n'a pas été trouvée dans les citations du livre.")
