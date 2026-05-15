import { BrowserRouter as Router, Routes, Route } from "react-router-dom";

import Navbar from "./components/Navbar";

import Home from "./pages/Home";
import Login from "./pages/Login";
import Register from "./pages/Register";
import BMI from "./pages/BMI";
import BMR from "./pages/BMR";
import Calories from "./pages/Calories";
import Recommendation from "./pages/Recommendation";
import History from "./pages/History";

import "./App.css";


function App() {

  return (

    <Router>

      <div className="app-container">

        {/* Navbar */}
        <Navbar />

        {/* Routes */}
        <Routes>

          {/* Home */}
          <Route
            path="/"
            element={<Home />}
          />

          {/* Login */}
          <Route
            path="/login"
            element={<Login />}
          />

          {/* Register */}
          <Route
            path="/register"
            element={<Register />}
          />

          {/* BMI */}
          <Route
            path="/bmi"
            element={<BMI />}
          />

          {/* BMR */}
          <Route
            path="/bmr"
            element={<BMR />}
          />

          {/* Calories */}
          <Route
            path="/calories"
            element={<Calories />}
          />

          {/* Recommendation */}
          <Route
            path="/recommendation"
            element={<Recommendation />}
          />

          {/* History */}
          <Route
            path="/history"
            element={<History />}
          />

        </Routes>

      </div>

    </Router>
  );
}

export default App;