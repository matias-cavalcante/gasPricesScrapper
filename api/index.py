from flask import Flask, jsonify, request, Response
import json
from flask_cors import CORS

# Temporarily disabled non-Olís modules to prevent import errors
# from dataN1 import response as resn1
# from dataN1 import stationsAndPricesN1
# from dataAtlantsolia import response as resatlanso
# from dataAtlantsolia import stationsAndPricesAO
# from dataOB import response as respob
# from dataOB import stationsAndPricesOB
# import scrapOrkan  

# from scrapOlis import totalStationsInDict as respolis  # Disabled: variable does not exist in scrapOlis.py
from scrapOlis import scrape_olis_stations

app = Flask(__name__)
CORS(app)

@app.route('/', methods=['GET'])
def home():
    return jsonify({
        "status": "Online",
        "message": "Gas Prices Scrapper API is running (Olís isolated)!",
        "available_endpoints": [
            "/api/olis"
        ]
    })


# --- Disabled temporarily ---
# @app.route('/n1', methods=['GET'])
# def n1():
#     ...

# @app.route('/atlanso', methods=['GET'])
# def atlansolia():
#     ...

# @app.route('/ob', methods=['GET'])
# def ob():
#     ...

# @app.route('/orkan', methods=['GET'])
# def orkan():
#     ...


# @app.route('/olis', methods=['GET'])  # Disabled: frontend calls /api/olis

"""
@app.route('/api/olis', methods=['GET'])
def olis():
    # data = respolis  # Disabled: replaced with live function call below
    data = scrape_olis_stations()
    json_data = json.dumps(data, ensure_ascii=False)
    response = Response(
        json_data, content_type='application/json; charset=utf-8')
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    return response"""

@app.route('/api/olis', methods=['GET'])
def olis():
    try:
        # Run your scraper function
        data = scrape_olis_stations()
        
        # Print to Vercel logs so you can check stdout
        print(f"[DEBUG] Scraped data result type: {type(data)}, length: {len(data) if isinstance(data, (dict, list)) else 'N/A'}")
        print(f"[DEBUG] Raw scraped data: {data}")
        
        # Return it directly to the browser so you can inspect it immediately
        return jsonify(data)
        
    except Exception as e:
        print(f"[ERROR] Route /api/olis crashed: {str(e)}")
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True)
