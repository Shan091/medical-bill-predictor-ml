import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom'
import LoginScreen from './components/screens/LoginScreen'
import RegisterScreen from './components/screens/RegisterScreen'
import PredictorScreen from './components/screens/PredictorScreen'
import DashboardScreen from './components/screens/DashboardScreen'
import EditScreen from './components/screens/EditScreen'
import LandingScreen from './components/screens/LandingScreen'


const ProtectedRoute = ({ children }) => {
  const token = localStorage.getItem('token')

  if (!token) {
    return <Navigate to="/login" replace />
  }

  return children
}

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/login" element={<LoginScreen />} />
        <Route path="/register" element={<RegisterScreen />} />
        <Route path="/" element={<LandingScreen />} />
        <Route 
          path="/predict" 
          element={
            <ProtectedRoute>
              <PredictorScreen />
            </ProtectedRoute>
          } 
        />
        <Route
          path="/dashboard" 
          element={
          <ProtectedRoute>
            <DashboardScreen />
          </ProtectedRoute>
          } 
        />
        <Route 
          path="/edit" 
          element={
          <ProtectedRoute>
            <EditScreen />
            </ProtectedRoute>
          } 
        />
        <Route path="*" element={<Navigate to="/login" replace />} />
      </Routes>
    </BrowserRouter>
  )
}

export default App