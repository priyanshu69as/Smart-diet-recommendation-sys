import { Link } from "react-router-dom";

function Navbar() {

  return (

    <nav className="navbar">

      <div className="logo">
        Smart Diet Recommandation System
      </div>

      <div className="nav-links">

        <Link to="/">Home</Link>

        <Link to="/recommendation">
          Recommendation
        </Link>

        <Link to="/bmi">
          BMI
        </Link>

        <Link to="/bmr">
          BMR
        </Link>

        <Link to="/calories">
          Calories
        </Link>

        <Link to="/history">
          History
        </Link>

        <Link to="/login">
          Login
        </Link>

      </div>

    </nav>
  );
}

export default Navbar;