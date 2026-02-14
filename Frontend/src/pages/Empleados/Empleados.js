import React, { useState, useEffect } from 'react';
import api from '../../services/api';
import './Empleados.css';

const Empleados = () => {
  const [empleados, setEmpleados] = useState([]);
  const [loading, setLoading] = useState(true);
  const [showModal, setShowModal] = useState(false);
  const [formData, setFormData] = useState({
    numero_empleado: '',
    nombre: '',
    apellido_paterno: '',
    apellido_materno: '',
    email: '',
    telefono: '',
    puesto_id: '',
    fecha_ingreso: '',
    salario: '',
  });
  const [puestos, setPuestos] = useState([]);
  const [searchTerm, setSearchTerm] = useState('');

  useEffect(() => {
    fetchEmpleados();
    fetchPuestos();
  }, []);

  const fetchEmpleados = async () => {
    try {
      const response = await api.get('/api/empleados/');
      setEmpleados(response.data.results || response.data);
    } catch (error) {
      console.error('Error al cargar empleados:', error);
    } finally {
      setLoading(false);
    }
  };

  const fetchPuestos = async () => {
    try {
      const response = await api.get('/api/empleados/puestos/?activo=true');
      setPuestos(response.data.results || response.data);
    } catch (error) {
      console.error('Error al cargar puestos:', error);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await api.post('/api/empleados/', formData);
      setShowModal(false);
      setFormData({
        numero_empleado: '',
        nombre: '',
        apellido_paterno: '',
        apellido_materno: '',
        email: '',
        telefono: '',
        puesto_id: '',
        fecha_ingreso: '',
        salario: '',
      });
      fetchEmpleados();
    } catch (error) {
      alert('Error al crear empleado: ' + (error.response?.data?.detail || error.message));
    }
  };

  const filteredEmpleados = empleados.filter((emp) =>
    `${emp.nombre} ${emp.apellido_paterno} ${emp.numero_empleado}`
      .toLowerCase()
      .includes(searchTerm.toLowerCase())
  );

  if (loading) {
    return <div className="loading">Cargando empleados...</div>;
  }

  return (
    <div className="empleados">
      <div className="page-header">
        <h1>Gestión de Empleados</h1>
        <button className="btn-primary" onClick={() => setShowModal(true)}>
          + Nuevo Empleado
        </button>
      </div>

      <div className="search-bar">
        <input
          type="text"
          placeholder="Buscar empleado..."
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
        />
      </div>

      <div className="table-container">
        <table className="data-table">
          <thead>
            <tr>
              <th>Número</th>
              <th>Nombre</th>
              <th>Email</th>
              <th>Teléfono</th>
              <th>Puesto</th>
              <th>Estado</th>
            </tr>
          </thead>
          <tbody>
            {filteredEmpleados.map((empleado) => (
              <tr key={empleado.id}>
                <td>{empleado.numero_empleado}</td>
                <td>{empleado.nombre_completo}</td>
                <td>{empleado.email}</td>
                <td>{empleado.telefono || '-'}</td>
                <td>{empleado.puesto?.nombre || '-'}</td>
                <td>
                  <span className={`badge badge-${empleado.estado}`}>
                    {empleado.estado}
                  </span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {showModal && (
        <div className="modal-overlay" onClick={() => setShowModal(false)}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()}>
            <h2>Nuevo Empleado</h2>
            <form onSubmit={handleSubmit}>
              <div className="form-row">
                <div className="form-group">
                  <label>Número de Empleado</label>
                  <input
                    type="text"
                    required
                    value={formData.numero_empleado}
                    onChange={(e) =>
                      setFormData({ ...formData, numero_empleado: e.target.value })
                    }
                  />
                </div>
                <div className="form-group">
                  <label>Puesto</label>
                  <select
                    required
                    value={formData.puesto_id}
                    onChange={(e) =>
                      setFormData({ ...formData, puesto_id: e.target.value })
                    }
                  >
                    <option value="">Seleccionar...</option>
                    {puestos.map((puesto) => (
                      <option key={puesto.id} value={puesto.id}>
                        {puesto.nombre}
                      </option>
                    ))}
                  </select>
                </div>
              </div>
              <div className="form-row">
                <div className="form-group">
                  <label>Nombre</label>
                  <input
                    type="text"
                    required
                    value={formData.nombre}
                    onChange={(e) =>
                      setFormData({ ...formData, nombre: e.target.value })
                    }
                  />
                </div>
                <div className="form-group">
                  <label>Apellido Paterno</label>
                  <input
                    type="text"
                    required
                    value={formData.apellido_paterno}
                    onChange={(e) =>
                      setFormData({ ...formData, apellido_paterno: e.target.value })
                    }
                  />
                </div>
              </div>
              <div className="form-group">
                <label>Email</label>
                <input
                  type="email"
                  required
                  value={formData.email}
                  onChange={(e) =>
                    setFormData({ ...formData, email: e.target.value })
                  }
                />
              </div>
              <div className="form-row">
                <div className="form-group">
                  <label>Teléfono</label>
                  <input
                    type="tel"
                    value={formData.telefono}
                    onChange={(e) =>
                      setFormData({ ...formData, telefono: e.target.value })
                    }
                  />
                </div>
                <div className="form-group">
                  <label>Fecha de Ingreso</label>
                  <input
                    type="date"
                    required
                    value={formData.fecha_ingreso}
                    onChange={(e) =>
                      setFormData({ ...formData, fecha_ingreso: e.target.value })
                    }
                  />
                </div>
                <div className="form-group">
                  <label>Salario</label>
                  <input
                    type="number"
                    step="0.01"
                    required
                    value={formData.salario}
                    onChange={(e) =>
                      setFormData({ ...formData, salario: e.target.value })
                    }
                  />
                </div>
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

export default Empleados;

