from flask import Blueprint, render_template, request, redirect, url_for, flash
from base.models.curso import Curso

cursos = Blueprint('cursos', __name__)
@cursos.route('/')
@cursos.route('/cursos')
def index():
    cursos = Curso.get_all()
    return render_template('cursos.html', cursos=cursos)

@cursos.route('/cursos/new', methods=['POST'])
def create_curso():
    if not Curso.validate_curso(request.form):
        return redirect(url_for('cursos.index'))
    
    data = {
        'nombre': request.form['nombre'],
        'descripcion': request.form['descripcion']
    }
    Curso.save(data)
    flash("Curso creado con éxito!", "success")
    return redirect(url_for('cursos.index')) 

@cursos.route('/cursos/<int:curso_id>')
def show_curso(curso_id):
    curso = Curso.get_one_with_estudiantes(curso_id)
    if not curso:
        flash("Curso no encontrado.", "error")
        return redirect(url_for('cursos.index'))
    return render_template('ver_curso.html', curso=curso)

@cursos.route('/cursos/<int:curso_id>/edit')
def edit_curso(curso_id):
    curso = Curso.get_one_with_estudiantes(curso_id) 
    if not curso:
        flash("Curso no encontrado para editar.", "error")
        return redirect(url_for('cursos.index'))
    return render_template('actualizar_curso.html', curso=curso)

@cursos.route('/cursos/<int:curso_id>/update', methods=['POST'])
def update_curso(curso_id):
    if not Curso.validate_curso(request.form):
        return redirect(url_for('cursos.edit_curso', curso_id=curso_id))
    
    data = {
        'id': curso_id,
        'nombre': request.form['nombre'],
        'descripcion': request.form['descripcion']
    }
    Curso.update(data)
    flash("Curso actualizado con éxito!", "success")
    return redirect(url_for('cursos.show_curso', curso_id=curso_id))

@cursos.route('/cursos/<int:curso_id>/delete', methods=['POST'])
def delete_curso(curso_id):
    if Curso.delete(curso_id):
        flash("Curso eliminado con éxito!", "success")
    else:
        flash("Error al eliminar el curso.", "error")
    return redirect(url_for('cursos.index'))