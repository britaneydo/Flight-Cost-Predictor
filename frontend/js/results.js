/* shows the model's ranking for the user's search */

// airline codes turn into names/companies users recognize
const AIRLINE_NAMES = {
  AA: "American", AS: "Alaska", B6: "JetBlue", DL: "Delta",
  F9: "Frontier", NK: "Spirit", SY: "Sun Country", UA: "United",
};
// 3 destinations -> city names
const CITY_NAMES = { ATL: "Atlanta", BOS: "Boston", LGA: "New York (LGA)" };

// read the search from the URL
const params = new URLSearchParams(window.location.search);
const destination = params.get("to");
const departDate = params.get("depart");

// fill in the left sticky sidebar
document.getElementById("d-from").textContent = "LAX";
document.getElementById("d-to").textContent = destination;
document.getElementById("d-dates").textContent = formatDate(departDate);

// turns one flight option into text; ex: "spirit, 1+ stops, afternoon"
function describe(flight) {
  const airline = AIRLINE_NAMES[flight.airline] || flight.airline;
  const stops = flight.stops === "Nonstop" ? "Nonstop" : "1+ stops";
  return `${airline} · ${stops} · ${flight.time}`;
}

// decimal into percentage
function percent(chance) {
  return Math.round(chance * 100) + "%";
}

// ask the backend, then fill in the page
api.getFlights(destination, departDate)
  .then((data) => {
    // server.py already sorted flights from best chance to worst
    const flights = data.flights;
    const top5 = flights.slice(0, 5);
    const worst = flights[flights.length - 1];

    // displayyyyy
    document.getElementById("summary").textContent =
      `LAX -> ${CITY_NAMES[destination]} · ${data.day} ${formatDate(departDate)} · ` +
      `booking ${data.days_ahead} days ahead`;

    document.getElementById("cutoff").textContent =
      `A good deal on this route is ${formatMoney(data.cutoff)} or less.`;

    // one numbered line per flight type
    const list = document.getElementById("top-list");
    for (const flight of top5) 
    {
        const item = document.createElement("li");

        // the flight type in bold
        const name = document.createElement("strong");
        name.textContent = describe(flight);

        // chance
        const odds = document.createElement("span");
        odds.textContent = `${percent(flight.chance)} chance of a good deal`;

        item.append(name, odds);
        list.appendChild(item);
    }

    // worst flight
    document.getElementById("least-likely").textContent =
      `Least likely: ${describe(worst)} (${percent(worst.chance)})`;
  })