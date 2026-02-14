import React, { useState, useEffect } from 'react';
import api from '../../services/api';
import './Dashboard.css';

const Dashboard = () => {
  const [stats, setStats] = useState({
    empleados: 0,
    pedidos: 0,
    produccion: 0,
    asistencia: 0,
  });
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchStats();
  }, []);

  const fetchStats = async () => {
    try {
      const [empleadosRes, pedidosRes] = await Promise.all([
        api.get('/api/empleados/?activo=true'),
        api.get('/api/pedidos/?estado=pendiente'),
      ]);

      setStats({
        empleados: empleadosRes.data.count || empleadosRes.data.length || 0,
        pedidos: pedidosRes.data.count || pedidosRes.data.length || 0,
        produccion: 0,
        asistencia: 0,
      });
    } catch (error) {
      console.error('Error al cargar estadísticas:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return <div className="dashboard-loading">Cargando...</div>;
  }

  return (
    <div className="dashboard">
      <h1>Panel de Control</h1>
      <div className="stats-grid">
        <div className="stat-card">
          <div className="stat-icon">👥</div>
          <div className="stat-info">
            <h3>Empleados Activos</h3>
            <p className="stat-number">{stats.empleados}</p>
          </div>
        </div>
        <div className="stat-card">
          <div className="stat-icon">📦</div>
          <div className="stat-info">
            <h3>Pedidos Pendientes</h3>
            <p className="stat-number">{stats.pedidos}</p>
          </div>
        </div>
        <div className="stat-card">
          <div className="stat-icon">🏭</div>
          <div className="stat-info">
            <h3>Órdenes en Producción</h3>
            <p className="stat-number">{stats.produccion}</p>
          </div>
        </div>
        <div className="stat-card">
          <div className="stat-icon">⏰</div>
          <div className="stat-info">
            <h3>Asistencias Hoy</h3>
            <p className="stat-number">{stats.asistencia}</p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;

