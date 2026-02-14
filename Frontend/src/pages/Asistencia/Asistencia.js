import React, { useState, useEffect } from 'react';
import api from '../../services/api';
import './Asistencia.css';

const Asistencia = () => {
  const [registros, setRegistros] = useState([]);
  const [empleados, setEmpleados] = useState([]);
  const [turnos, setTurnos] = useState([]);
  const [loading, setLoading] = useState(true);
  const [showModal, setShowModal] = useState(false);
  const [formData, setFormData] = useState({
    empleado_id: '',
    fecha: new Date().toISOString().split('T')[0],
    hora: new Date().toTimeString().slice(0, 5),
    tipo: 'entrada',
    turno_id: '',
    observaciones: '',
  });
  const [filtroFecha, setFiltroFecha] = useState(new Date().toISOString().split('T')[0]);

  useEffect(() => {
    fetchRegistros();
    fetchEmpleados();
    fetchTurnos();
  }, [filtroFecha]);

  const fetchRegistros = async () => {
    try {
      const response = await api.get(`/api/asistencia/registros/?fecha=${filtroFecha}`);
      setRegistros(response.data.results || response.data);
    } catch (error) {
      console.error('Error al cargar registros:', error);
    } finally {
      setLoading(false);
    }
  };

  const fetchEmpleados = async () => {
    try {
      const response = await api.get('/api/empleados/?activo=true&estado=activo');
      setEmpleados(response.data.results || response.data);
    } catch (error) {
      console.error('Error al cargar empleados:', error);
    }
  };

  const fetchTurnos = async () => {
    try {
      const response = await api.get('/api/asistencia/turnos/?activo=true');
      setTurnos(response.data.results || response.data);
    } catch (error) {
      console.error('Error al cargar turnos:', error);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      if (formData.tipo === 'entrada') {
        await api.post('/api/asistencia/registros/registrar_entrada/', formData);
      } else {
        await api.post('/api/asistencia/registros/registrar_salida/', formData);
      }
      setShowModal(false);
      setFormData({
        empleado_id: '',
        fecha: new Date().toISOString().split('T')[0],
        hora: new Date().toTimeString().slice(0, 5),
        tipo: 'entrada',
        turno_id: '',
        observaciones: '',
      });
      fetchRegistros();
    } catch (error) {
      alert('Error al registrar asistencia: ' + (error.response?.data?.detail || error.message));
    }
  };

  if (loading) {
    return <div className="loading">Cargando registros...</div>;
  }

  return (
    <div className="asistencia">
      <div className="page-header">
        <h1>Registro de Asistencia</h1>
        <button className="btn-primary" onClick={() => setShowModal(true)}>
          + Nuevo Registro
        </button>
      </div>

      <div className="filters">
        <div className="filter-group">
          <label>Fecha:</label>
          <input
            type="date"
            value={filtroFecha}
            onChange={(e) => setFiltroFecha(e.target.value)}
          />
        </div>
      </div>

      <div className="table-container">
        <table className="data-table">
          <thead>
            <tr>
              <th>Empleado</th>
              <th>Fecha</th>
              <th>Hora</th>
              <th>Tipo</th>
              <th>Turno</th>
              <th>Estado</th>
              <th>Observaciones</th>
            </tr>
          </thead>
          <tbody>
            {registros.map((registro) => (
              <tr key={registro.id}>
                <td>{registro.empleado?.nombre_completo || '-'}</td>
                <td>{registro.fecha}</td>
                <td>{registro.hora}</td>
                <td>
                  <span className={`badge badge-${registro.tipo}`}>
                    {registro.tipo === 'entrada' ? 'Entrada' : 'Salida'}
                  </span>
                </td>
                <td>{registro.turno?.nombre || '-'}</td>
                <td>
                  <span className={`badge badge-${registro.estado}`}>
                    {registro.estado}
                  </span>
                </td>
                <td>{registro.observaciones || '-'}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {showModal && (
        <div className="modal-overlay" onClick={() => setShowModal(false)}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()}>
            <h2>Registrar Asistencia</h2>
            <form onSubmit={handleSubmit}>
              <div className="form-group">
                <label>Empleado</label>
                <select
                  required
                  value={formData.empleado_id}
                  onChange={(e) =>
                    setFormData({ ...formData, empleado_id: e.target.value })
                  }
                >
                  <option value="">Seleccionar...</option>
                  {empleados.map((emp) => (
                    <option key={emp.id} value={emp.id}>
                      {emp.numero_empleado} - {emp.nombre_completo}
                    </option>
                  ))}
                </select>
              </div>
              <div className="form-row">
                <div className="form-group">
                  <label>Fecha</label>
                  <input
                    type="date"
                    required
                    value={formData.fecha}
                    onChange={(e) =>
                      setFormData({ ...formData, fecha: e.target.value })
                    }
                  />
                </div>
                <div className="form-group">
                  <label>Hora</label>
                  <input
                    type="time"
                    required
                    value={formData.hora}
                    onChange={(e) =>
                      setFormData({ ...formData, hora: e.target.value })
                    }
                  />
                </div>
                <div className="form-group">
                  <label>Tipo</label>
                  <select
                    required
                    value={formData.tipo}
                    onChange={(e) =>
                      setFormData({ ...formData, tipo: e.target.value })
                    }
                  >
                    <option value="entrada">Entrada</option>
                    <option value="salida">Salida</option>
                  </select>
                </div>
              </div>
              <div className="form-group">
                <label>Turno (Opcional)</label>
                <select
                  value={formData.turno_id}
                  onChange={(e) =>
                    setFormData({ ...formData, turno_id: e.target.value })
                  }
                >
                  <option value="">Ninguno</option>
                  {turnos.map((turno) => (
                    <option key={turno.id} value={turno.id}>
                      {turno.nombre}
                    </option>
                  ))}
                </select>
              </div>
              <div className="form-group">
                <label>Observaciones</label>
                <textarea
                  value={formData.observaciones}
                  onChange={(e) =>
                    setFormData({ ...formData, observaciones: e.target.value })
                  }
                  rows="3"
                />
              </div>
              <div className="modal-actions">
                <button type="button" onClick={() => setShowModal(false)}>
                  Cancelar
                </button>
                <button type="submit" className="btn-primary">
                  Guardar
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
};

export default Asistencia;

