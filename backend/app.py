from flask import Flask
from flask_cors import CORS

from config import Config
from extensions import db, jwt
from routes import product_bp, sale_bp


app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)
jwt.init_app(app)
CORS(app)

app.register_blueprint(product_bp, url_prefix="/api/products")
app.register_blueprint(sale_bp, url_prefix="/api/sales")


@app.before_first_request
def create_tables():
    db.create_all()


if __name__ == "__main__":
    app.run(debug=True)
