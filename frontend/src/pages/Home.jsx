import "./Home.css";
import chickenImg from "../assets/chicken.png";
import eggImg from "../assets/egg.png";
import paneerImg from "../assets/Paneer.png";
import bananaImg from "../assets/banana.png";

import { Link } from "react-router-dom";

function Home() {

  return (

    <div className="home-container">

      {/* Background Glow */}
      <div className="background-glow"></div>

      {/* HERO SECTION */}
      <section className="hero-section">

        {/* LEFT SIDE */}
        <div className="hero-left">

          <p className="small-heading">
            Capstone Project
          </p>

          <h1 className="hero-title">

            SMART DIET
            <br />
            RECOMMENDATION
            <br />
            SYSTEM

          </h1>

          <p className="hero-description">

            Personalized meal planning using
            BMI, BMR, calories, and machine learning.
            Build healthier habits with futuristic
            health intelligence.

          </p>

          {/* BUTTONS */}
          <div className="hero-buttons">

            <Link to="/recommendation">

              <button className="primary-btn">
                Get Started
              </button>

            </Link>

            <Link to="/login">

              <button className="secondary-btn">
                Login
              </button>

            </Link>

          </div>

        </div>

        {/* RIGHT SIDE */}
        <div className="hero-right">

          <img
            src="https://cdn-icons-png.flaticon.com/512/4616/4616734.png"
            alt="AI"
            className="hero-image"
          />

        </div>

      </section>

      {/* FEATURES */}
      <section className="features-section">

        <h2 className="section-title">
          APP FEATURES
        </h2>

        <div className="features-grid">

          <div className="feature-card">

            <h3>BMI Calculator</h3>

            <p>
              Calculate body mass index
              instantly with AI support.
            </p>

          </div>

          <div className="feature-card">

            <h3>BMR Calculator</h3>

            <p>
              Analyze metabolism and
              daily energy usage.
            </p>

          </div>

          <div className="feature-card">

            <h3>Calories Tracker</h3>

            <p>
              Get accurate calorie
              recommendations instantly.
            </p>

          </div>

          <div className="feature-card">

            <h3>AI Diet Recommendation</h3>

            <p>
              Machine learning powered
              personalized diet prediction.
            </p>

          </div>

        </div>

      </section>

      {/* SHOWCASE SECTION */}
      <section className="showcase-section">

        <h2 className="section-title">
          HEALTH Diet
        </h2>

        <div className="showcase-container">

          {/* CARD 1 */}
          <div className="showcase-card">
            <img
              src={chickenImg}
                 alt="Chicken"
            />
            

          </div>

          {/* CARD 2 */}
          <div className="showcase-card">

            <img
              src={eggImg}
              alt="Egg" 
            />

          </div>

          {/* CARD 3 */}
          <div className="showcase-card">

            <img
                src={paneerImg}
                alt="paneer"
            />

            
          </div>

          {/* CARD 4 */}
          <div className="showcase-card">

            <img
              src={bananaImg}
              alt="Banana"
            />

            

          </div>

          {/* CARD 5 */}
          
            
        
        </div>

      </section>

      {/* HOW IT WORKS */}
      <section className="work-section">

        <h2 className="section-title">
          HOW IT WORKS
        </h2>

        <div className="work-steps">

          <div className="step">

            <span>1</span>

            <p>
              Enter Health Data
            </p>

          </div>

          <div className="step">

            <span>2</span>

            <p>
              AI Analyzes Metrics
            </p>

          </div>

          <div className="step">

            <span>3</span>

            <p>
              ML Predicts Best Diet
            </p>

          </div>

          <div className="step">

            <span>4</span>

            <p>
              Get Personalized Meal Plan
            </p>

          </div>

        </div>

      </section>

      {/* FOOTER */}
      <footer className="footer">

        <p>
          Smart Diet Recommendation System
        </p>

        <p>
          Developed by Oggy Team
        </p>

      </footer>

    </div>
  );
}

export default Home;