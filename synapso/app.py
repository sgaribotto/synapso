from flask import Flask, request, jsonify, render_template
from models.database import Database
from services.content_processor import ContentProcessor
import os

app = Flask(__name__)

db = Database()
db.create_tables()

# TODO: Get API Key from a secure place
content_processor = ContentProcessor(gemini_api_key='YOUR_API_KEY')

@app.route('/')
def index():
    return 'Hello, Synapso!'

@app.route('/disciplines', methods=['GET'])
def get_disciplines():
    disciplines = db.get_all_disciplines()
    return render_template('disciplines.html', disciplines=disciplines)

@app.route('/disciplines', methods=['POST'])
def create_discipline():
    data = request.get_json()
    discipline_id = db.create_discipline(data['name'], data['description'])
    return jsonify({'id': discipline_id}), 201

@app.route('/disciplines/<int:discipline_id>', methods=['GET'])
def get_discipline(discipline_id):
    discipline = db.get_discipline(discipline_id)
    if discipline:
        return jsonify(discipline)
    return jsonify({'error': 'Discipline not found'}), 404

@app.route('/disciplines/<int:discipline_id>', methods=['PUT'])
def update_discipline(discipline_id):
    data = request.get_json()
    db.update_discipline(discipline_id, data['name'], data['description'])
    return jsonify({'message': 'Discipline updated'})

@app.route('/disciplines/<int:discipline_id>', methods=['DELETE'])
def delete_discipline(discipline_id):
    db.delete_discipline(discipline_id)
    return jsonify({'message': 'Discipline deleted'})

@app.route('/materials', methods=['GET'])
def upload_material_form():
    return render_template('upload_material.html')

@app.route('/materials', methods=['POST'])
def upload_material():
    title = request.form['title']
    discipline_id = request.form['discipline_id']
    file = request.files['file']

    # Save the file
    file_path = os.path.join('uploads', file.filename)
    file.save(file_path)

    # Process the PDF
    text = content_processor.process_pdf(file_path)

    # Analyze the text
    analysis = content_processor.analyze_text(text)

    # Save the material and concepts to the database
    material_id = db.create_material(discipline_id, title, text)
    concepts = analysis.split('\n')
    for concept in concepts:
        db.create_concept(material_id, concept)

    return jsonify({'message': 'Material uploaded and processed'})

if __name__ == '__main__':
    app.run(debug=True)
