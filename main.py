from dotenv import load_dotenv
from flask import Flask, send_from_directory

from tasks import task_one_bp, task_two_bp, task_three_bp

load_dotenv()

app = Flask(__name__)
app.register_blueprint(task_one_bp)
app.register_blueprint(task_two_bp)
app.register_blueprint(task_three_bp)


@app.get('/report/<path:filename>')
def report_file(filename):
    return send_from_directory('report', filename)


@app.get('/')
def index():
    return '''
        <h2>Lookfort Test Tasks</h2>
        <ul>
            <li><a target="blank" href="/task_one">Task 1 — Company IDs by filter</a></li>
            <li><a target="blank" href="/task_two">Task 2 — Import from Google Sheet to Bitrix</a></li>
            <li><a target="blank" href="/task_three">Task 3 — Companies API by manager IDs</a></li>
        </ul>
    '''


if __name__ == '__main__':
    app.run(debug=True)
