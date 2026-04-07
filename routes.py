from flask import Blueprint, render_template, jsonify, current_app
import stripe

main = Blueprint('main', __name__)

# URL do seu ambiente GitHub Codespaces
BASE_URL = "https://github.dev"

@main.route("/")
def index():
    return "Servidor Stripe rodando no Codespaces! Vá para /pagamento"

@main.route("/pagamento")
def pagamento():
    # Passa a chave pública para o HTML (usada pelo Stripe.js)
    pub_key = current_app.config['STRIPE_PUBLIC_KEY']
    return render_template("pagamento.html", public_key=pub_key)

@main.route("/criar-sessao", methods=["POST"])
def criar_sessao():
    # Configura a chave secreta vinda do app.config
    stripe.api_key = current_app.config['STRIPE_SECRET_KEY']
    
    try:
        session = stripe.checkout.Session.create(
            payment_method_types=["card"],
            line_items=[{
                "price_data": {
                    "currency": "brl",
                    "unit_amount": 5000, # R$ 50,00
                    "product_data": {"name": "Curso de Programação"},
                },
                "quantity": 1,
            }],
            mode="payment",
            success_url=f"{BASE_URL}/sucesso",
            cancel_url=f"{BASE_URL}/cancelado",
        )
        return jsonify({"sessionId": session.id})
    except Exception as e:
        return jsonify({"erro": str(e)}), 400

@main.route("/sucesso")
def sucesso():
    return "<h1>✅ Pagamento realizado com sucesso!</h1>"

@main.route("/cancelado")
def cancelado():
    return "<h1>⚠️ Pagamento cancelado.</h1>"
