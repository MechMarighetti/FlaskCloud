from flask import Blueprint, jsonify

main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def home(): 
    return jsonify(message='Welcome to FlaskCloud!')
    


@main_bp.route('/.well-known/appspecific/com.chrome.devtools.json')
def chrome_devtools_manifest():
    # Respond to Chrome DevTools app-specific discovery requests to avoid 404 logs.
    # Returning an empty JSON object with 200 is sufficient for most clients.
    return jsonify({})

