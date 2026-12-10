OPTIFLY: Flight Deal Ranker and Predictor
CPSC 481 Project

Optifly predicts which kinds of flights from Los Angeles (LAX) are most likely to be
a good deal. The user picks a destination (Atlanta, Boston, or New York LaGuardia) and
a departure date. A Naive Bayes classifier, trained on about 2 million past flight
searches, ranks every flight type on that route (airline + stops + time of day) by its
chance of being in the cheapest third of fares for that route.


==========================================================================
SYSTEM REQUIREMENTS
==========================================================================

Operating system:
  - Windows 10/11, macOS, or Linux

Language / runtime:
  - Python 3.11 or newer (tested with Python 3.12 and 3.13)
  - A web browser (Chrome, Edge, Firefox, or Safari)

Frameworks / libraries:
  Backend (Python):
    - Flask        (web server for the API)
    - flask-cors   (lets the web page talk to the Flask server)
    - pandas       (only needed to retrain the model)
    - pyarrow      (only needed to retrain the model; reads .parquet files)
  Frontend:
    - HTML/CSS
    - JavaScript

All Python libraries are listed in backend/requirements.txt.


==========================================================================
INSTALLATION INSTRUCTIONS
==========================================================================

Step 1) Unzip the project folder.

Step 2) Open a terminal (Windows: PowerShell or Command Prompt;
        macOS/Linux: Terminal) and go into the project folder's backend folder:

          cd path/to/Flight-Cost-Predictor/backend

Step 3) Install the Python libraries:

          Windows:        python -m pip install -r requirements.txt
          macOS/Linux:    python3 -m pip install -r requirements.txt

        (On Windows, if "python" is not recognized, use "py" instead:
         py -m pip install -r requirements.txt)

No database, environment variables, or API keys are needed. The trained model is
already included (backend/data/model_params.json), so you do NOT need to train
anything before running the app.


==========================================================================
RUNNING THE APPLICATION
==========================================================================

The app needs TWO terminals open at the same time: one for the backend server and
one for the website.

Terminal 1 (start the backend server):

          cd path/to/Flight-Cost-Predictor/backend

          Windows:        python server.py
          macOS/Linux:    python3 server.py

        You should see:  * Running on http://127.0.0.1:5000
        Leave this terminal open.

Terminal 2 (start the website):

          cd path/to/Flight-Cost-Predictor/frontend

          Windows:        python -m http.server 8000
          macOS/Linux:    python3 -m http.server 8000

        Leave this terminal open too.

Then open this address in a web browser:

          http://localhost:8000

Using the app:
  1. Choose a destination: Atlanta (ATL), Boston (BOS), or New York (LGA).
  2. Choose a departure date.
  3. Choose a return date.
  4. Click "Search Flights".

The results page shows the route, the "good deal" price for that route, the 5 flight
types most likely to be a good deal, and the least likely one.

To stop the app, click into each terminal and press Ctrl + C.


==========================================================================
CREDENTIALS/TEST ACCOUNTS
==========================================================================

None. The app has no login or user accounts.


==========================================================================
OPTIONAL: RETRAINING THE MODEL
==========================================================================

This is not required to run the app. To retrain the Naive Bayes model from the
included dataset (backend/data/lax_flights.parquet, about 85 MB):

          cd path/to/Flight-Cost-Predictor/backend

          Windows:        python bayes_trainer.py
          macOS/Linux:    python3 bayes_trainer.py

It takes about 10-20 seconds, prints the test accuracy (about 70.3%), and rewrites
backend/data/model_params.json. Restart server.py afterwards so it loads the new file.

Rebuilding the dataset from scratch is also optional and requires the original
30 GB file "itineraries.csv" from Kaggle: https://www.kaggle.com/datasets/dilwong/flightprices

Place it in backend/data/raw/, then run backend/dataset_prep.py followed by
backend/dataset.ipynb.


==========================================================================
DATA SOURCE
==========================================================================

Flight data: "Flight Prices" dataset by Dillon Wong on Kaggle (Expedia flight
searches, April-October 2022).
  https://www.kaggle.com/datasets/dilwong/flightprices

==========================================================================
CONTRIBUTORS
==========================================================================

Britaney Do 
Viviana Garcia
Alan Mai
Medrian Manuel Bacareza