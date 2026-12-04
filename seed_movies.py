import os
import base64
from app import create_app
from models import db, Movie

# tiny 1x1 transparent png
PNG_B64 = b'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR4nGMAAQAABQABDQottAAAAABJRU5ErkJggg=='

app = create_app()
with app.app_context():
    upload_folder = app.config['UPLOAD_FOLDER']
    os.makedirs(upload_folder, exist_ok=True)
    placeholder_path = os.path.join(upload_folder, 'placeholder.png')
    if not os.path.exists(placeholder_path):
        with open(placeholder_path, 'wb') as f:
            f.write(base64.b64decode(PNG_B64))
        print('Wrote placeholder image to', placeholder_path)

    # create sample movies if none exist
    if Movie.query.count() == 0:
        samples = [
            ('The Example', 'placeholder.png', 'A sample movie to get you started.'),
            ('Demo: Nightfall', 'placeholder.png', 'Another demo entry.'),
            ('Sample Feature', 'placeholder.png', 'This is a placeholder description.')
        ]
        for title, poster, desc in samples:
            m = Movie(title=title, poster=poster, description=desc)
            db.session.add(m)
        db.session.commit()
        print('Inserted', len(samples), 'sample movies.')
    else:
        print('Movies already present:', Movie.query.count())
