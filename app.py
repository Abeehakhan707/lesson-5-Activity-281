
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/resume', methods=['POST'])
def resume():
    details = {
        'full_name': request.form.get('full_name'),
        'phone': request.form.get('phone'),
        'email': request.form.get('email'),
        'address': request.form.get('address'),
        'dob': request.form.get('dob'),
        'father_name': request.form.get('father_name'),
        'mother_name': request.form.get('mother_name'),
        'hobbies': request.form.get('hobbies'),
        'education': request.form.get('education'),
        'courses': request.form.get('courses')
    }

    return render_template('resume.html', **details)


if __name__ == '__main__':
    app.run(debug=True)
