import React, { useState } from 'react';
import { Cloud, Search, Droplet, Wind, Sun, AlertCircle } from 'lucide-react';
import { Toaster, toast } from 'react-hot-toast';

// A complete, self-contained React application for a weather app.
// This code is a direct translation of your Python script's logic into a web application.
// It uses state to manage user input, weather data, and loading/error states.

// Make sure to replace this with your actual OpenWeatherMap API key.
const API_KEY = "6189ec56d869849606d02e0546fb3b97";
const BASE_URL = "https://api.openweathermap.org/data/2.5/weather";

const App = () => {
  // State variables to manage the application's data and UI
  const [city, setCity] = useState('');
  const [weatherData, setWeatherData] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);

  // Function to handle the form submission and fetch the weather data
  const handleFormSubmit = async (e) => {
    e.preventDefault();
    if (!city) {
      toast.error('Please enter a city name.');
      return;
    }

    setIsLoading(true);
    setError(null);
    setWeatherData(null);

    const params = {
      q: city,
      appid: API_KEY,
      units: "metric" // Use metric units for Celsius
    };

    try {
      const response = await fetch(`${BASE_URL}?q=${city}&appid=${API_KEY}&units=metric`);
      
      // Check for specific error status codes, just like in the improved Python script
      if (response.status === 404) {
        setError('City not found. Please check the spelling.');
      } else if (response.status === 401) {
        setError('Invalid API key. Please check your API key.');
      } else if (!response.ok) {
        setError(`An unexpected error occurred with status code: ${response.status}`);
      } else {
        const data = await response.json();
        setWeatherData(data);
      }
    } catch (err) {
      // Catch network-related errors
      setError('A network error occurred. Please try again.');
    } finally {
      setIsLoading(false);
    }
  };

  // Helper function to render a weather data card
  const WeatherCard = ({ title, value, unit, icon }) => (
    <div className="bg-gray-100 p-4 rounded-xl shadow-lg flex flex-col items-center">
      <div className="text-gray-500 mb-2">{icon}</div>
      <div className="text-2xl font-bold text-gray-800">{value}{unit}</div>
      <div className="text-sm font-medium text-gray-600">{title}</div>
    </div>
  );

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-400 to-indigo-600 p-4 flex flex-col items-center justify-center font-inter">
      <div className="w-full max-w-xl bg-white rounded-3xl shadow-2xl p-8 transform transition-all hover:scale-105 duration-300">
        <Toaster />
        <h1 className="text-4xl font-bold text-center text-gray-800 mb-2">Weather App</h1>
        <p className="text-center text-gray-500 mb-8">
          Enter a city to get the current weather.
        </p>
        
        {/* Input Form */}
        <form onSubmit={handleFormSubmit} className="flex gap-2">
          <input
            type="text"
            value={city}
            onChange={(e) => setCity(e.target.value)}
            placeholder="Enter city name..."
            className="flex-grow p-3 rounded-xl border border-gray-300 focus:outline-none focus:ring-2 focus:ring-blue-500 transition-all"
          />
          <button
            type="submit"
            className="p-3 bg-blue-600 text-white rounded-xl shadow-md hover:bg-blue-700 transition-colors duration-200 flex items-center justify-center"
            disabled={isLoading}
          >
            {isLoading ? (
              <svg className="animate-spin h-5 w-5 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
              </svg>
            ) : (
              <Search size={20} />
            )}
          </button>
        </form>

        {/* Displaying Results */}
        <div className="mt-8">
          {error && (
            <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded-xl relative flex items-center gap-2" role="alert">
              <AlertCircle size={20} />
              <span className="block sm:inline">{error}</span>
            </div>
          )}

          {weatherData && (
            <div className="text-center">
              <h2 className="text-3xl font-semibold text-gray-800 mb-4">
                {weatherData.name}, {weatherData.sys.country}
              </h2>
              
              <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
                <WeatherCard 
                  title="Temperature" 
                  value={Math.round(weatherData.main.temp)} 
                  unit="°C" 
                  icon={<Sun size={24} />} 
                />
                <WeatherCard 
                  title="Condition" 
                  value={weatherData.weather[0].description.split(' ').map(word => word.charAt(0).toUpperCase() + word.slice(1)).join(' ')} 
                  unit="" 
                  icon={<Cloud size={24} />} 
                />
                <WeatherCard 
                  title="Humidity" 
                  value={weatherData.main.humidity} 
                  unit="%" 
                  icon={<Droplet size={24} />} 
                />
                <WeatherCard 
                  title="Wind Speed" 
                  value={weatherData.wind.speed} 
                  unit=" m/s" 
                  icon={<Wind size={24} />} 
                />
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default App;