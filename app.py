from routes.home_routes import home_bp
from routes.camera_routes import camera_bp
from routes.predict_routes import predict_bp
from flask import Flask

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'

app.register_blueprint(
      home_bp
)

app.register_blueprint(
      predict_bp
)

app.register_blueprint(
      camera_bp
)

if __name__ =="__main__":
      app.run(debug=True)