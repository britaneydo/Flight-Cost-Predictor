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

# (brit) tells sort what number to compare for each flight; its chance of being a good deal
def get_chance(flight):
    return flight["chance"]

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

    # (britaney) rename good_flights --> flights
    flights = []

    for option in raw_text_dict['options']:

        if destination == option['destinationAirport']:
            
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

            chance = good_deal_true / (good_deal_true + good_deal_false)

            # if good_deal_evaluation >= raw_text_dict['priors']['True']:
            #     good_flights.append({"airline": option['airline'], "time": option['time'],
            #               "stops": option['stops'], "median_fare": option['median_fare'],
            #               "evaluation": good_deal_evaluation})


            # (britaney) prev code tossed all flights that weren't better than avg. however, since we have a ranking system now 
            # implemented, we want to include the worst times too, so that the user can see flights that are not a 
            # good deal either. tldr; added since we have a "least likely" area on the frontend and need the bad chances too
            flights.append({"airline": flight_airline, "time": flight_time,
            "stops": flight_stops, "chance": chance})

    # return jsonify({'good_deal_flights': sorted(good_flights, reverse=True, key=lambda x: x["evaluation"])})

    # (britaney) reorder the list by highest chances first. 
    flights.sort(key = get_chance, reverse = True)

    return jsonify({'day': departure_day, 'days_ahead': days_to_flight, 'cutoff': raw_text_dict['cutoffs'][destination], 'flights': flights,})



if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
       
    
        

   



