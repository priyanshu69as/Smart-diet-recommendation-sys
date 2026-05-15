import { useState } from "react";
import "./Recommendation.css";

function App() {

  const [formData, setFormData] = useState({
    age: "",
    gender: "Male",
    weight: "",
    height: "",
    bmi: "",
    activity_level: "Moderate",
    daily_calories: "",
    weekly_exercise: ""
  });

  const [result, setResult] = useState(null);

  const [loading, setLoading] = useState(false);

  const [error, setError] = useState("");

  // Handle input changes
  const handleChange = (e) => {

    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  // Get AI recommendation
  const getRecommendation = async () => {

    try {

      setLoading(true);

      setError("");

      const response = await fetch(
        "http://127.0.0.1:8000/predict",
        {
          method: "POST",

          headers: {
            "Content-Type": "application/json"
          },

          body: JSON.stringify({
            age: Number(formData.age),
            gender: formData.gender,
            weight: Number(formData.weight),
            height: Number(formData.height),
            bmi: Number(formData.bmi),
            activity_level: formData.activity_level,
            daily_calories: Number(formData.daily_calories),
            weekly_exercise: Number(formData.weekly_exercise)
          })
        }
      );

      const data = await response.json();

      setResult(data);

      setLoading(false);

    } catch (err) {

      console.log(err);

      setError("Backend connection failed!");

      setLoading(false);
    }
  };

  return (

    <div
      style={{
        minHeight: "100vh",
        background: "#0f172a",
        color: "white",
        padding: "40px",
        fontFamily: "Arial"
      }}
    >

      <h1
        style={{
          textAlign: "center",
          marginBottom: "40px",
          color: "#38bdf8"
        }}
      >
        Smart Diet Recommendation System
      </h1>

      <div
        style={{
          maxWidth: "500px",
          margin: "auto",
          background: "#1e293b",
          padding: "30px",
          borderRadius: "15px",
          boxShadow: "0 0 15px rgba(0,0,0,0.5)"
        }}
      >

        {/* AGE */}
        <div className="input-group">

           <label>
             Age
             </label>

                 <input
                    type="number"
                    name="age"
                    placeholder="Enter your age"
                    onChange={handleChange}
            />

        </div>
         

        {/* GENDER */}
        <select
          name="gender"
          onChange={handleChange}
          style={inputStyle}
        >
          <option>Male</option>
          <option>Female</option>
        </select>

        {/* WEIGHT */}
        <div className="input-group">

   <label>Weight (kg)</label>

   <input
      type="number"
      name="weight"
      placeholder="Enter weight"
      onChange={handleChange}
   />

</div>

        {/* HEIGHT */}
        <div className="input-group">

   <label>Height (cm)</label>

   <input
      type="number"
      name="height"
      placeholder="Enter height"
      onChange={handleChange}
   />

</div>

        {/* BMI */}
        <div className="input-group">

   <label>BMI</label>

   <input
      type="number"
      name="bmi"
      placeholder="Enter BMI"
      onChange={handleChange}
   />

</div>




        {/* ACTIVITY LEVEL */}
        <div className="input-group">

   <label>
      Activity Level
   </label>

   <select
      name="activity_level"
      onChange={handleChange}
   >

      <option value="Sedentary">
         Sedentary (little/no exercise)
      </option>

      <option value="Moderate">
         Moderate (3-5 workouts/week)
      </option>

      <option value="Active">
         Active (daily intense exercise)
      </option>

   </select>

</div>

        {/* DAILY CALORIES */}
        <div className="input-group">

    <label>Daily Calories</label>

   <input
      type="number"
      name="daily_calories"
      placeholder="Enter daily calories"
      onChange={handleChange}
   />

</div>

        {/* WEEKLY EXERCISE */}
        <div className="input-group">

   <label>Weekly Exercise Hours</label>

   <input
      type="number"
      name="weekly_exercise"
      placeholder="Enter weekly exercise hours"
      onChange={handleChange}
   />

</div>

        {/* BUTTON */}
        <button
          onClick={getRecommendation}
          style={buttonStyle}
        >
          Get Recommendation
        </button>

        {/* LOADING */}
        {
          loading && (
            <h3 style={{ textAlign: "center" }}>
              Loading...
            </h3>
          )
        }

        {/* ERROR */}
        {
          error && (
            <h3
              style={{
                color: "red",
                textAlign: "center"
              }}
            >
              {error}
            </h3>
          )
        }

      </div>

      {/* RESULT SECTION */}
      {
        result && (

          <div
            style={{
              maxWidth: "700px",
              margin: "40px auto",
              background: "#1e293b",
              padding: "30px",
              borderRadius: "15px"
            }}
          >

            <h2
              style={{
                color: "#22c55e",
                textAlign: "center"
              }}
            >
              Recommendation: {result.recommendation}
            </h2>

            {/* BREAKFAST */}
            <Section
              title="Breakfast"
              items={result.diet_plan.Breakfast}
            />

            {/* LUNCH */}
            <Section
              title="Lunch"
              items={result.diet_plan.Lunch}
            />

            {/* DINNER */}
            <Section
              title="Dinner"
              items={result.diet_plan.Dinner}
            />

            {/* AVOID */}
            <Section
              title="Avoid"
              items={result.diet_plan.Avoid}
            />

          </div>
        )
      }

    </div>
  );
}

// Reusable Section Component
function Section({ title, items }) {

  // Prevent crash
  if (!items || !Array.isArray(items)) {

    return null;
  }

  return (

    <div className="section">

      <h3 className="section-title">
        {title}
      </h3>

      <ul>

        {
          items.map((item, index) => (

            <li key={index}>
              {item}
            </li>

          ))
        }

      </ul>

    </div>
  );
}

// Input Style
const inputStyle = {
  width: "100%",
  padding: "12px",
  marginBottom: "15px",
  borderRadius: "8px",
  border: "none",
  background: "#334155",
  color: "white",
  fontSize: "15px"
};

// Button Style
const buttonStyle = {
  width: "100%",
  padding: "14px",
  border: "none",
  borderRadius: "10px",
  background: "#38bdf8",
  color: "white",
  fontSize: "16px",
  cursor: "pointer",
  fontWeight: "bold"
};

export default App;