import os
from flask import Flask
from dotenv import load_dotenv
from routes import main

# Carrega as variáveis do arquivo .env
load_dotenv()

def create_app():
    app = Flask(__name__)

    # Puxa as chaves do .env (Certifique-se que os nomes lá sejam exatamente estes)
    app.config['STRIPE_PUBLIC_KEY'] = os.getenv('STRIPE_PUBLIC_KEY')
    app.config['STRIPE_SECRET_KEY'] = os.getenv('STRIPE_SECRET_KEY')
    
    app.register_blueprint(main)

    return app

if __name__ == "__main__":
    app = create_app()
    # Host 0.0.0.0 é obrigatório para funcionar no Codespaces
    app.run(host='0.0.0.0', port=5000, debug=True)
