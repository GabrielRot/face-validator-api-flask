from ftplib import print_line

import face_recognition
from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route('/api/v1/validate-faces', methods=['POST'])
def validate_faces():
    try:
        db_image = request.files['dbImage']
        request_image = request.files['requestImage']

        image1 = face_recognition.load_image_file(db_image)
        image2 = face_recognition.load_image_file(request_image)

        encoding1 = face_recognition.face_encodings(image1)
        encoding2 = face_recognition.face_encodings(image2)

        if len(encoding1) == 0 or len(encoding2) == 0:
            return jsonify(False)

        face1 = encoding1[0]
        face2 = encoding2[0]

        resultado = face_recognition.compare_faces([face1], face2, tolerance=0.6)

        return jsonify(bool(resultado[0]))

    except Exception as e:
        print(str(e))

        return jsonify(False)



if __name__ == '__main__':
    app.run()
