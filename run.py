from app import create_app, db

app = create_app()

with app.app_context():
    db.create_all()  # Creates the database first time

if __name__ == '__main__':
    app.run(debug=True)