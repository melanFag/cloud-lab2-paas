from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    return 'Hello, PaaS! Версия 2. Лабораторная работа №2. Студент: Лесин', 200, {"X-Lab-Version": "2.1"}

if __name__ == '__main__':
    app.run()
