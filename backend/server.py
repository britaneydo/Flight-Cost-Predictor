import json
from datetime import date, datetime
from pathlib import Path
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

BASE_DIR = Path(__file__).parent
# point to backend/data/model_params.json after reorganization
MODEL_FILE = Path(BASE_DIR, 'data', 'model_params.json')

# good_deal_days = good_deal_true.value_counts("day", normalize = True)
raw_text = MODEL_FILE.read_text()

raw_text_dict = json.loads(raw_text)

@app.route('/flight-options', methods=['GET'])
def get_flights():

    destination = request.args.get('to')
    
    departure_flight_date = request.args.get('depart')

    if not destination or not departure_flight_date:
        return jsonify({'error': 'make sure destination and flight_date are provided/also may be invalid entry'}), 400

    if destination not in raw_text_dict['cond_probs']['True']['destinationAirport']:
        return jsonify({'error': 'destination does not exist/fetch error'}), 400

    try:
        departure = datetime.strptime(departure_flight_date, "%Y-%m-%d").date()
    except ValueError:
        return jsonify({'error': 'not a valid departure date'}), 400
    
    departure_day = departure.strftime("%a")
    today = date.today()
    days_to_flight = (departure - today).days

    if days_to_flight < 0:
        return jsonify({'error': f'flight has already left {abs(days_to_flight)} days ago'}), 400

    if days_to_flight in range(0, 8):
        window = "0-7"
    elif days_to_flight in range(8, 22):
        window = "8-21"
    elif days_to_flight in range(22, 46):
        window = "22-45"
    elif days_to_flight >= 46:
        window = "46+"

    good_flights = []

    for option in raw_text_dict['options']:

        if destination == option['destinationAirport'] and days_to_flight >= 0:
            
            flight_airline = option['airline']
            flight_time = option['time']
            flight_stops = option['stops']

            
            good_deal_true = (raw_text_dict['cond_probs']['True']['time'][flight_time] 
                              * raw_text_dict['cond_probs']['True']['airline'][flight_airline] 
                              * raw_text_dict['cond_probs']['True']['destinationAirport'][destination]
                              * raw_text_dict['cond_probs']['True']['stops'][flight_stops]
                              * raw_text_dict['cond_probs']['True']['day'][departure_day]
                              * raw_text_dict['cond_probs']['True']['window'][window]
                              * raw_text_dict['priors']['True'])
            
            good_deal_false = (raw_text_dict['cond_probs']['False']['time'][flight_time] 
                              * raw_text_dict['cond_probs']['False']['airline'][flight_airline] 
                              * raw_text_dict['cond_probs']['False']['destinationAirport'][destination]
                              * raw_text_dict['cond_probs']['False']['stops'][flight_stops]
                              * raw_text_dict['cond_probs']['False']['day'][departure_day]
                              * raw_text_dict['cond_probs']['False']['window'][window]
                              * raw_text_dict['priors']['False'])

            good_deal_evaluation = good_deal_true/(good_deal_true + good_deal_false)

            if good_deal_evaluation >= raw_text_dict['priors']['True']:
                good_flights.append({"airline": option['airline'], "time": option['time'],
                          "stops": option['stops'], "median_fare": option['median_fare'],
                          "evaluation": good_deal_evaluation})

    return jsonify({'good_deal_flights': sorted(good_flights, reverse=True, key=lambda x: x["evaluation"])})

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
       
    
        

   



