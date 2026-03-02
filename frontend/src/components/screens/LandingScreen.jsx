import { useEffect } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import './LandingScreen.css'

function LandingScreen() {
  const navigate = useNavigate()

  useEffect(() => {
    const token = localStorage.getItem('token')
    if (token) {
      navigate('/predict')
    }
  }, [navigate])

  return (
    <div className="landing-container">
      
      <h1 className="landing-title">
        Predict Your Medical Costs <br /> <span>With Machine Learning.</span>
      </h1>
      
      <p className="landing-subtitle">
        An enterprise-grade forecasting engine that analyzes your demographic and health data to instantly estimate future medical bills. 
      </p>

      <div className="action-group">
        <Link to="/register" className="btn-primary">Get Started</Link>
        <Link to="/login" className="btn-secondary">Sign In</Link>
      </div>

      <div className="features-grid">
        <div className="feature-card">
          <h3>⚡ Instant Analysis</h3>
          <p>Our neural network processes your inputs in milliseconds to provide accurate financial forecasting.</p>
        </div>
        <div className="feature-card">
          <h3>🔒 Bank-Grade Security</h3>
          <p>Your health data is protected behind strict JWT token authentication and encrypted database architecture.</p>
        </div>
        <div className="feature-card">
          <h3>📊 Historical Tracking</h3>
          <p>Save your predictions, edit variables like smoking habits or BMI, and track how your costs change.</p>
        </div>
      </div>
    </div>
  )
}

export default LandingScreen