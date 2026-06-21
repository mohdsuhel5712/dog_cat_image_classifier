from flask import Blueprint,request,jsonify

import uuid
import base64

camera_bp = Blueprint("camera_bp",__name__)
@camera_bp.route('/capture',methods=['POST'])
def capture():
      image_data = request.form["captured_image"]
      image_data = image_data.b64decode(
            image_data
      )
      filename = (
            str(uuid.uuid4())
            +".png"
      )
      filepath = (
            "static/uploads/"
            + filename
      )
      with open(filepath,"wb")  as f:
            f.write(image_data)
      return jsonify({
            "filename":filename
      })
            