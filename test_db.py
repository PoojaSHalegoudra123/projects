from app import create_app
from models import db

app = create_app()
with app.app_context():
    db.create_all()
    print('DB created / verified at', app.config['SQLALCHEMY_DATABASE_URI'])
    # Print current movies
    from models import Movie
    movies = Movie.query.all()
    print('Movies count:', len(movies))
    for m in movies:
        print('-', m.id, m.title, m.poster)
