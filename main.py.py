from flask import Flask, render_template, request, jsonify, redirect, flash, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///sign_word_database.db'
app.config['SQLALCHEMY_BINDS'] ={'signs': "sqlite:///sign_word_database.db",
                                        'contacts' : "sqlite:///contact_database.db",
                                        'quiz':"sqlite:///quiz_database.db"
}
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class sign_database(db.Model):
    __bind_key__ = 'signs'
    id = db.Column(db.String(length=2),primary_key=True)
    name = db.Column(db.String(length=30),nullable=False,unique=True)
    image_name = db.Column(db.String(length=50),nullable=False,unique=True)
    description = db.Column(db.String(length=200),nullable=False)
    
    def __repr__(self):
        return f"<SignDatabase {self.name}>"
    
class contact_database(db.Model):
    __bind_key__ = 'contacts'
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(50),nullable=False)
    email=db.Column(db.String(100),nullable=False)

    def __repr__(self):
        return f"<ContactDatabase {self.name}>"

class quiz_database(db.Model):
    __bind_key__ = 'quiz'
    id = db.Column(db.Integer,)
    image_name = db.Column(db.String(50),primary_key=True)
    option_1 = db.Column(db.String(50),nullable=False)
    option_2 = db.Column(db.String(50),nullable=False)
    option_3 = db.Column(db.String(50),nullable=False)
    option_4 = db.Column(db.String(50),nullable=False)
    correct_answer = db.Column(db.String(50),nullable=False)
    def __repr__(self):
        return f"<ContactDatabase {self.name}>"

@app.route('/submit_contact', methods=['POST'])
def submit_contact():
    name = request.form.get('name')
    email = request.form.get('email')

    new_contact = contact_database(name=name , email=email)
    db.session.add(new_contact)
    db.session.commit()
    return redirect('/home_page')

@app.route('/')
@app.route('/home_page')
def home_page():
    return render_template('Home_page.html')


@app.route('/main_page')
def main_page():
    return render_template('Main_page.html')

@app.route('/learn_page')
def learn_page():
    return render_template('learn_page.html')

@app.route('/translate_page')
def translate_page():
    return render_template('Translate_page.html')

@app.route('/sign_name/<name>')
def sign_name_page(name):
    return render_template('sign_word.html',name=name)

@app.route("/api/signs")
def database():
    all_signs = sign_database.query.all()
    data = [
        {
            "id": sign.id,
            "name":sign.name,
            "image":sign.image_name,
            "description":sign.description
        }
        for sign in all_signs
    ]
    return jsonify(data)

@app.route("/api/quiz")
def question_database():
    quiz_option = quiz_database.query.all()
    data = [
        {
            "image_name" : quiz.image_name,
            "option_1" : quiz.option_1,
            "option_2" : quiz.option_2,
            "option_3" : quiz.option_3,
            "option_4" : quiz.option_4,
            "correct_answer" : quiz.correct_answer
        }
        for quiz in quiz_option
    ]
    return jsonify(data)

if __name__ == "__main__":
    with app.app_context():
        db.create_all(bind=['signs', 'contacts','quiz'])
    app.run(debug=True)