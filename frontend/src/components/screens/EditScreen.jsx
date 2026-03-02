import { useState, useEffect } from 'react'
import { useNavigate, useLocation, Link } from 'react-router-dom'
import './PredictorScreen.css' 

function EditScreen() {
  const navigate = useNavigate()
  const location = useLocation()
  
  // 1. Unpack the luggage from the Dashboard
  const record = location.state?.record

  useEffect(() => {
    if (!record) {
      navigate('/dashboard')
    }
  }, [record, navigate])

  // 3. Pre-fill the form with the old data
  const [formData, setFormData] = useState({
    age: record?.age || '',
    bmi: record?.bmi || '',
    children: record?.children || '',
    smoker: record?.smoker || '',
    sex: record?.sex || '',
    region: record?.region || ''
  })
  
  const [isLoading, setIsLoading] = useState(false)
  const [error, setError] = useState(null)

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value })
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setError(null)
    setIsLoading(true)

    const token = localStorage.getItem('token')

    try {
      // 4. Send the PUT request with the specific record ID
      const response = await fetch(`http://127.0.0.1:8000/api/edit/${record.id}/`, {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Token ${token}`
        },
        body: JSON.stringify(formData)
      })

      const data = await response.json()

      if (data.status === 'success') {
        navigate('/dashboard')
      } else {
        setError(data.message)
      }
    } catch (err) {
      setError('Failed to connect to the server to update record.')
    } finally {
      setIsLoading(false)
    }
  }

  if (!record) return null

  return (
    <div className="predictor-container">
      <div className="predictor-card">
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '25px' }}>
          <h2 style={{ margin: 0 }}>Update Details 📝</h2>
          <Link to="/dashboard" style={{ color: '#86868b', textDecoration: 'none', fontWeight: '500' }}>Cancel</Link>
        </div>
        
        {error && <div className="error-message" style={{marginBottom: '20px'}}>{error}</div>}

        <form onSubmit={handleSubmit}>
          <div className="input-row">
            <div className="input-group">
              <label>Age</label>
              <input type="number" name="age" value={formData.age} onChange={handleChange} required />
            </div>
            <div className="input-group">
              <label>BMI</label>
              <input type="number" name="bmi" value={formData.bmi} step="0.1" onChange={handleChange} required />
            </div>
          </div>

          <div className="input-row">
            <div className="input-group">
              <label>Children</label>
              <input type="number" name="children" value={formData.children} onChange={handleChange} required />
            </div>
            <div className="input-group">
              <label>Smoker</label>
              <select name="smoker" value={formData.smoker} onChange={handleChange} required>
                <option value="no">No</option>
                <option value="yes">Yes</option>
              </select>
            </div>
          </div>
          
          <div className="input-row">
            <div className="input-group">
              <label>Sex</label>
              <select name="sex" value={formData.sex} onChange={handleChange} required>
                <option value="male">Male</option>
                <option value="female">Female</option>
              </select>
            </div>
            <div className="input-group">
              <label>Region</label>
              <select name="region" value={formData.region} onChange={handleChange} required>
                <option value="southwest">Southwest</option>
                <option value="southeast">Southeast</option>
                <option value="northwest">Northwest</option>
                <option value="northeast">Northeast</option>
              </select>
            </div>
          </div>

          <button type="submit" className="submit-btn" disabled={isLoading}>
            {isLoading ? 'Recalculating...' : 'Update & Recalculate'}
          </button>
        </form>
      </div>
    </div>
  )
}

export default EditScreen