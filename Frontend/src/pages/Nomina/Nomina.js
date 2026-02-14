import React, { useState, useEffect } from 'react';
import api from '../../services/api';
import './Nomina.css';

const Nomina = () => {
  const [recibos, setRecibos] = useState([]);
  const [periodos, setPeriodos] = useState([]);
  const [loading, setLoading] = useState(true);
  const [periodoSeleccionado, setPeriodoSeleccionado] = useState('');

  useEffect(() => {
    fetchPeriodos();
  }, []);

  useEffect(() => {
    if (periodoSeleccionado) {
      fetchRecibos();
    }
  }, [periodoSeleccionado]);

  const fetchPeriodos = async () => {
    try {
      const response = await api.get('/api/nomina/periodos/');
      setPeriodos(response.data.results || response.data);
      if (response.data.results?.length > 0 || response.data.length > 0) {
        const primeros = response.data.results || response.data;
        setPeriodoSeleccionado(primeros[0].id);
      }
    } catch (error) {
      console.error('Error al cargar períodos:', error);
    } finally {
      setLoading(false);
    }
  };

  const fetchRecibos = async () => {
    try {
      const response = await api.get(`/api/nomina/recibos/?periodo=${periodoSeleccionado}`);
      setRecibos(response.data.results || response.data);
    } catch (error) {
      console.error('Error al cargar recibos:', error);
    }
  };

  if (loading) {
    return <div className="loading">Cargando nómina...</div>;
  }

  return (
    <div className="nomina">
      <div className="page-header">
        <h1>Nómina</h1>
      </div>

      <div className="filters">
        <div className="filter-group">
          <label>Período:</label>
          <select
            value={periodoSeleccionado}
            onChange={(e) => setPeriodoSeleccionado(e.target.value)}
          >
            <option value="">Seleccionar período...</option>
            {periodos.map((periodo) => (
              <option key={periodo.id} value={periodo.id}>
                {periodo.nombre} ({periodo.fecha_inicio} - {periodo.fecha_fin})
              </option>
            ))}
          </select>
        </div>
      </div>

      <div className="table-container">
        <table className="data-table">
          <thead>
            <tr>
              <th>Empleado</th>
              <th>Días Trabajados</th>
              <th>Horas Trabajadas</th>
              <th>Horas Extra</th>
              <th>Percepciones</th>
              <th>Deducciones</th>
              <th>Neto a Pagar</th>
            </tr>
          </thead>
          <tbody>
            {recibos.map((recibo) => (
              <tr key={recibo.id}>
                <td>{recibo.empleado?.nombre_completo || '-'}</td>
                <td>{recibo.dias_trabajados}</td>
                <td>{recibo.horas_trabajadas}</td>
                <td>{recibo.horas_extra}</td>
                <td>${parseFloat(recibo.total_percepciones).toFixed(2)}</td>
                <td>${parseFloat(recibo.total_deducciones).toFixed(2)}</td>
                <td className="neto-pagar">
                  ${parseFloat(recibo.neto_a_pagar).toFixed(2)}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};

export default Nomina;

