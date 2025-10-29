from flask import Blueprint, render_template, request, redirect, url_for, flash
from base.models.estudiante import Estudiante
from base.models.curso import Curso 

bp = Blueprint('estudiantes', __name__)

@bp.route('/estudiantes/new')
def new_estudiante():
    cursos = Curso.get_all() 
    return render_template('añadir_estudiante.html', cursos=cursos)

@bp.route('/estudiantes/create', methods=['POST'])
def create_estudiante():
    form_data = request.form.to_dict()
    form_data['id'] = 0 
    
    if not Estudiante.validate_estudiante(form_data):
        cursos = Curso.get_all()
        return render_template('añadir_estudiante.html', cursos=cursos, form_data=request.form)
    Estudiante.save(request.form)
    flash("Estudiante creado con éxito!", "success")
    return redirect(url_for('cursos.index')) 

@bp.route('/estudiantes/<int:estudiante_id>/edit')
def edit_estudiante(estudiante_id):
    estudiante = Estudiante.get_one(estudiante_id)
    if not estudiante:
        flash("Estudiante no encontrado para editar.", "error")
        return redirect(url_for('cursos.index')) 
    cursos = Curso.get_all() 
    return render_template('actualizar_estudiante.html', estudiante=estudiante, cursos=cursos)

@bp.route('/estudiantes/<int:estudiante_id>/update', methods=['POST'])
def update_estudiante(estudiante_id):
    form_data = request.form.to_dict()
    form_data['id'] = estudiante_id 
    
    if not Estudiante.validate_estudiante(form_data):
        cursos = Curso.get_all()
        estudiante = Estudiante.get_one(estudiante_id) 
        return render_template('actualizar_estudiante.html', estudiante=estudiante, cursos=cursos, form_data=request.form)
    
    data = {
        'id': estudiante_id,
        'nombre': request.form['nombre'],
        'apellido': request.form['apellido'],
        'email': request.form['email'],
        'curso_id': request.form['curso_id']
    }
    Estudiante.update(data)
    flash("Estudiante actualizado con éxito!", "success")
    return redirect(url_for('cursos.show_curso', curso_id=request.form['curso_id'])) 

@bp.route('/estudiantes/<int:estudiante_id>/delete', methods=['POST'])
def delete_estudiante(estudiante_id):
    estudiante = Estudiante.get_one(estudiante_id)
    if not estudiante:
        flash("Estudiante no encontrado.", "error")
        return redirect(url_for('cursos.index'))
        
    curso_id_redireccion = estudiante.curso_id 
    
    if Estudiante.delete(estudiante_id):
        flash("Estudiante eliminado con éxito!", "success")
    else:
        flash("Error al eliminar el estudiante.", "error")
    
    if curso_id_redireccion:
        return redirect(url_for('cursos.show_curso', curso_id=curso_id_redireccion))
    else:
        return redirect(url_for('cursos.index'))