from flask import Flask

app = Flask(__name__)
app.secret_key = "Tu_clave"

from base.controllers import cursos
from base.controllers import estudiantes

#Registra los blueprint
app.register_blueprint(cursos.cursos)
app.register_blueprint(estudiantes.bp)
