from flask import Blueprint, render_template, request, current_app
import os

from services.predictor import predict_image

predict_bp = Blueprint(
      "predict_bp",
      __name__
)

@predict_bp.route('/predict', methods=['POST'])
def predict():

      file = request.files['image']

      filename = file.filename

      filepath = os.path.join(
            current_app.config['UPLOAD_FOLDER'],
            filename
      )

      file.save(filepath)

      prediction, confidence = predict_image(filepath)

      return render_template(
            "result.html",
            image=filename,
            prediction=prediction,
            confidence=confidence
      )