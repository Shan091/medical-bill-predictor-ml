import { useState } from 'react'
import './PredictorScreen.css' 
import { useNavigate, Link } from 'react-router-dom'

function PredictorScreen() {
  const [formData, setFormData] = useState({
    age: '', bmi: '', children: '', smoker: '', sex: '', region: ''
  })
  const [prediction, setPrediction] = useState(null)
  const [error, setError] = useState(null)
  const [isLoading, setIsLoading] = useState(false)
  const navigate = useNavigate() 

  const handleLogout = async () => {
    const token = localStorage.getItem('token')

    if (token) {
      try {
        await fetch('http://127.0.0.1:8000/api/logout/', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Token ${token}`
          }
        })
      } catch (err) {
        console.error("Failed to notify server of logout.")
      }
    }
    
    localStorage.removeItem('token')
    navigate('/login')
  }
  

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value })
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setError(null)
    setPrediction(null)
    setIsLoading(true)


    try {
      const response = await fetch('http://127.0.0.1:8000/api/predict/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(formData)
      })

      const data = await response.json()

      if (data.status === 'success') {
        setPrediction(data.predicted_cost)
      } else {
        setError(data.message)
      }
    } catch (err) {
      setError('Failed to connect to the server. Is Django running?')
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <div className="predictor-container">
      <div className="predictor-card">
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '25px' }}>
          <h2 style={{ margin: 0 }}>Medical Bill Predictor 🩺</h2>
          <Link to="/dashboard" style={{ marginRight: '15px', color: '#007aff', textDecoration: 'none', fontWeight: '600' }}>
              View History
            </Link>
          <button 
            onClick={handleLogout} 
            style={{ background: 'none', border: 'none', color: '#e3342f', cursor: 'pointer', fontWeight: '600' }}
          >
            Sign Out
          </button>
        </div>
        
        <form onSubmit={handleSubmit}>
          
          <div className="input-row">
            <div className="input-group">
              <label htmlFor="age">Age</label>
              <input type="number" id="age" name="age" placeholder="e.g. 28" onChange={handleChange} required />
            </div>
            
            <div className="input-group">
              <label htmlFor="bmi">BMI</label>
              <input type="number" id="bmi" name="bmi" placeholder="e.g. 25.4" step="0.1" onChange={handleChange} required />
            </div>
          </div>

          <div className="input-row">
            <div className="input-group">
              <label htmlFor="children">Children</label>
              <input type="number" id="children" name="children" placeholder="e.g. 0" onChange={handleChange} required />
            </div>

            <div className="input-group">
              <label htmlFor="smoker">Smoker</label>
              <select id="smoker" name="smoker" value={formData.smoker} onChange={handleChange} required>
                <option value="" disabled>Select option...</option>
                <option value="no">No</option>
                <option value="yes">Yes</option>
              </select>
            </div>
          </div>
          
          <div className="input-row">
            <div className="input-group">
              <label htmlFor="sex">Sex</label>
              <select id="sex" name="sex" value={formData.sex} onChange={handleChange} required>
                <option value="" disabled>Select option...</option>
                <option value="male">Male</option>
                <option value="female">Female</option>
              </select>
            </div>
            
            <div className="input-group">
              <label htmlFor="region">Region</label>
              <select id="region" name="region" value={formData.region} onChange={handleChange} required>
                <option value="" disabled>Select region...</option>
                <option value="southwest">Southwest</option>
                <option value="southeast">Southeast</option>
                <option value="northwest">Northwest</option>
                <option value="northeast">Northeast</option>
              </select>
            </div>
          </div>

          <button type="submit" className="submit-btn" disabled={isLoading}>
            {isLoading ? 'Calculating...' : 'Calculate Estimate'}
          </button>
        </form>

        {/* The result box will smoothly fade in when a prediction is ready */}
        {prediction && (
          <div className="result-box">
            <h3>Estimated Annual Cost</h3>
            <span className="amount">${prediction.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 })}</span>
          </div>
        )}

        {error && <div className="error-message">{error}</div>}
      </div>
    </div>
  )
}

export default PredictorScreen