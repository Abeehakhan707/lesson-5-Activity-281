from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/resume', methods=['POST'])
def resume():
    dob = request.form.get('dob')
    father_name = request.form.get('father_name')
    mother_name = request.form.get('mother_name')
    hobbies = request.form.get('hobbies')

    return render_template(
        'resume.html',
        dob=dob,
        father_name=father_name,
        mother_name=mother_name,
        hobbies=hobbies
    )


if __name__ == '__main__':
    app.run(debug=True)