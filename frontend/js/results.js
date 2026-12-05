const params = new URLSearchParams(window.location.search)

const destination = params.get('to')
const origin = params.get('from')
const departure_flight_date = params.get('depart')
const budget = params.get('budget')
const carry_on_luggages = params.get('carry_on')
const checked_luggages = params.get('checked')



console.log(destination, departure_flight_date)

api.getFlights(destination, departure_flight_date).then(console.log)

document.getElementById('d-to').textContent = destination
document.getElementById('d-from').textContent = origin
document.getElementById('d-dates').textContent = departure_flight_date
document.getElementById('d-budget').textContent = budget
document.getElementById('d-luggage').textContent = Number(carry_on_luggages) + Number(checked_luggages)


