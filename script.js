const btn = document.getElementById("getWeatherBtn");
const resultDiv = document.getElementById("result");

btn.addEventListener("click", () => {
    const city = document.getElementById("cityInput").value.trim();
    if(city === "") {
        resultDiv.innerHTML = "Please enter a city name!";
        return;
    }

    const apiKey = "1b378b1baced47239e2125713252908"; // replace with your API key
    const url = `https://api.openweathermap.org/data/2.5/weather?q=${city}&units=metric&appid=${apiKey}`;

    fetch(url)
        .then(response => {
            if(!response.ok) throw new Error("City not found");
            return response.json();
        })
        .then(data => {
            const temp = data.main.temp;
            resultDiv.innerHTML = `The temperature in ${city} is ${temp}°C`;
        })
        .catch(error => {
            resultDiv.innerHTML = "Error: " + error.message;
        });
});
