import { useState, useEffect } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import './DashboardScreen.css'

function DashboardScreen() {
  const [records, setRecords] = useState([])
  const [isLoading, setIsLoading] = useState(true)
  const [error, setError] = useState(null)

  const navigate = useNavigate()

  useEffect(() => {
    fetchRecords()
  }, [])

  const fetchRecords = async () => {
    const token = localStorage.getItem('token')
    try {
      const response = await fetch('http://127.0.0.1:8000/api/dashboard/', {
        headers: { 'Authorization': `Token ${token}` }
      })
      const data = await response.json()
      
      if (data.status === 'success') {
        setRecords(data.records)
      } else {
        setError(data.message)
      }
    } catch (err) {
      setError('Failed to load history from server.')
    } finally {
      setIsLoading(false)
    }
  }

  const handleDelete = async (id) => {

    if (!window.confirm("Are you sure you want to delete this record?")) return
    
    const token = localStorage.getItem('token')
    try {
      const response = await fetch(`http://127.0.0.1:8000/api/delete/${id}/`, {
        method: 'DELETE',
        headers: { 'Authorization': `Token ${token}` }
      })
      const data = await response.json()
      
      if (data.status === 'success') {
        setRecords(records.filter(record => record.id !== id))
      }
    } catch (err) {
      alert("Failed to delete record.")
    }
  }

  if (isLoading) return <div className="dashboard-container"><h2>Loading History...</h2></div>

  return (
    <div className="dashboard-container">
      <div className="dashboard-header">
        <h2>Your Prediction History</h2>
        <Link to="/predict" className="nav-btn">← Back to Predictor</Link>
      </div>

      {error && <div className="error-message" style={{marginBottom: '20px'}}>{error}</div>}

      <div className="records-table-container">
        {records.length === 0 ? (
          <div className="empty-state">
            <h3>No predictions yet.</h3>
            <p>Go to the predictor to calculate your first bill!</p>
          </div>
        ) : (
          <table className="records-table">
            <thead>
              <tr>
                <th>Date</th>
                <th>Age</th>
                <th>BMI</th>
                <th>Smoker</th>
                <th>Region</th>
                <th>Estimated Cost</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              {records.map(record => (
                <tr key={record.id}>
                  <td>{record.created_at}</td>
                  <td>{record.age}</td>
                  <td>{record.bmi}</td>
                  <td>{record.smoker}</td>
                  <td>{record.region}</td>
                  <td className="amount-cell">${record.predicted_bill.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 })}</td>
                  <td>
                    <button 
                      className="action-btn edit-btn" 
                      onClick={() => navigate('/edit', { state: { record: record } })}
                    >
                      Edit
                    </button>
                    <button className="action-btn delete-btn" onClick={() => handleDelete(record.id)}>Delete</button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>
    </div>
  )
}

export default DashboardScreen