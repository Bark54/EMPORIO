import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { AuthProvider } from './context/AuthContext';
import PrivateRoute from './components/PrivateRoute';
import Login from './pages/Login/Login';
import Dashboard from './pages/Dashboard/Dashboard';
import Empleados from './pages/Empleados/Empleados';
import Asistencia from './pages/Asistencia/Asistencia';
import Nomina from './pages/Nomina/Nomina';
import Pedidos from './pages/Pedidos/Pedidos';
import Produccion from './pages/Produccion/Produccion';
import Layout from './components/Layout/Layout';
import './App.css';

function App() {
  return (
    <AuthProvider>
      <Router>
        <Routes>
          <Route path="/login" element={<Login />} />
          <Route
            path="/"
            element={
              <PrivateRoute>
                <Layout />
              </PrivateRoute>
            }
          >
            <Route index element={<Navigate to="/dashboard" replace />} />
            <Route path="dashboard" element={<Dashboard />} />
            <Route path="empleados" element={<Empleados />} />
            <Route path="asistencia" element={<Asistencia />} />
            <Route path="nomina" element={<Nomina />} />
            <Route path="pedidos" element={<Pedidos />} />
            <Route path="produccion" element={<Produccion />} />
          </Route>
        </Routes>
      </Router>
    </AuthProvider>
  );
}

export default App;

