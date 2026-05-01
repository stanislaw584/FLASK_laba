import constants

from app import app
from flask import render_template, request


@app.route('/', methods=['GET'])
def index():
    name = ""
    gender = ""
    program_id = "0"
    subject_id = []
    subjects_select = []
    show_hello = False

    if len(request.values) > 0 and request.values.get('action') != "Очистить":
        show_hello = True
        name = request.values.get('username') or ""
        gender = request.values.get('gender') or ""
        program_id = request.values.get('program') or "0"
        subject_id = request.values.getlist('subject[]')
        subjects_select = [constants.subjects[int(i)] for i in subject_id]

    html = render_template(
        'index.html',
        name=name,
        gender=gender,
        program_id=program_id,
        subject_id=subject_id,
        program=constants.programs[int(program_id)],
        subjects_select=subjects_select,
        program_list=constants.programs,
        subject_list=constants.subjects,
        len=len,
        show_hello=show_hello
    )
    return html
