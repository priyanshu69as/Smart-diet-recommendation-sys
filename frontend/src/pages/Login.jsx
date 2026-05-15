import { useState } from "react";
import "./Login.css";

function Login() {

  const [formData, setFormData] = useState({
    email: "",
    password: ""
  });

  const [message, setMessage] = useState("");

  const handleChange = (e) => {

    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleLogin = async (e) => {

    e.preventDefault();

    try {

      const response = await fetch(
        "http://127.0.0.1:8000/login",
        {
          method: "POST",

          headers: {
            "Content-Type": "application/json"
          },

          body: JSON.stringify(formData)
        }
      );

      const data = await response.json();

      console.log(data);

      setMessage("Login Successful ✅");

    } catch (error) {

      console.log(error);

      setMessage("Login Failed ❌");
    }
  };

  return (

    <div className="login-container">

      <div className="login-card">

        <h1 className="login-title">
          Smart Diet AI
        </h1>

        <p className="login-subtitle">
          Welcome Back
        </p>

        <form onSubmit={handleLogin}>

          <input
            type="email"
            name="email"
            placeholder="Enter Email"
            className="login-input"
            onChange={handleChange}
            required
          />

          <input
            type="password"
            name="password"
            placeholder="Enter Password"
            className="login-input"
            onChange={handleChange}
            required
          />

          <button
            type="submit"
            className="login-btn"
          >
            Login
          </button>

        </form>

        {
          message && (

            <p className="login-message">
              {message}
            </p>
          )
        }

        <p className="login-footer">
          Don’t have an account?
          <span> Register</span>
        </p>

      </div>

    </div>
  );
}

export default Login;