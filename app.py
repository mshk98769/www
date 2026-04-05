from flask import Flask

appweb = Flask(__name__)



@appweb.route('/')
def index():
    return render_template('main.html')



if __name__ == '__main__':
    appweb.run()