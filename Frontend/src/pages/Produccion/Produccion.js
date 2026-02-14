import React, { useState, useEffect } from 'react';
import api from '../../services/api';
import './Produccion.css';

const Produccion = () => {
  const [ordenes, setOrdenes] = useState([]);
  const [pedidos, setPedidos] = useState([]);
  const [loading, setLoading] = useState(true);
  const [showModal, setShowModal] = useState(false);
  const [formData, setFormData] = useState({
    numero_orden: '',
    pedido_id: '',
    fecha_inicio: new Date().toISOString().split('T')[0],
    fecha_fin_estimada: '',
    estado: 'pendiente',
    descripcion: '',
  });
  const [filtroEstado, setFiltroEstado] = useState('');

  useEffect(() => {
    fetchOrdenes();
    fetchPedidos();
  }, [filtroEstado]);

  const fetchOrdenes = async () => {
    try {
      const url = filtroEstado
        ? `/api/produccion/ordenes/?estado=${filtroEstado}`
        : '/api/produccion/ordenes/';
      const response = await api.get(url);
      setOrdenes(response.data.results || response.data);
    } catch (error) {
      console.error('Error al cargar órdenes:', error);
    } finally {
      setLoading(false);
    }
  };

  const fetchPedidos = async () => {
    try {
      const response = await api.get('/api/pedidos/?estado=en_proceso');
      setPedidos(response.data.results || response.data);
    } catch (error) {
      console.error('Error al cargar pedidos:', error);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await api.post('/api/produccion/ordenes/', formData);
      setShowModal(false);
      setFormData({
        numero_orden: '',
        pedido_id: '',
        fecha_inicio: new Date().toISOString().split('T')[0],
        fecha_fin_estimada: '',
        estado: 'pendiente',
        descripcion: '',
      });
      fetchOrdenes();
    } catch (error) {
      alert('Error al crear orden: ' + (error.response?.data?.detail || error.message));
    }
  };

  const cambiarEstado = async (ordenId, nuevoEstado) => {
    try {
      await api.post(`/api/produccion/ordenes/${ordenId}/cambiar_estado/`, {
        estado: nuevoEstado,
      });
      fetchOrdenes();
    } catch (error) {
      alert('Error al cambiar estado: ' + (error.response?.data?.detail || error.message));
    }
  };

  if (loading) {
    return <div className="loading">Cargando órdenes...</div>;
  }

  return (
    <div className="produccion">
      <div className="page-header">
        <h1>Gestión de Producción</h1>
        <button className="btn-primary" onClick={() => setShowModal(true)}>
          + Nueva Orden
        </button>
      </div>

      <div className="filters">
        <div className="filter-group">
          <label>Estado:</label>
          <select
            value={filtroEstado}
            onChange={(e) => setFiltroEstado(e.target.value)}
          >
            <option value="">Todas</option>
            <option value="pendiente">Pendiente</option>
            <option value="en_proceso">En Proceso</option>
            <option value="pausada">Pausada</option>
            <option value="completada">Completada</option>
            <option value="cancelada">Cancelada</option>
          </select>
        </div>
      </div>

      <div className="table-container">
        <table className="data-table">
          <thead>
            <tr>
              <th>Número de Orden</th>
              <th>Pedido</th>
              <th>Fecha Inicio</th>
              <th>Fecha Fin Estimada</th>
              <th>Estado</th>
              <th>Acciones</th>
            </tr>
          </thead>
          <tbody>
            {ordenes.map((orden) => (
              <tr key={orden.id}>
                <td>{orden.numero_orden}</td>
                <td>{orden.pedido?.numero_pedido || '-'}</td>
                <td>{orden.fecha_inicio}</td>
                <td>{orden.fecha_fin_estimada}</td>
                <td>
                  <span className={`badge badge-${orden.estado}`}>
                    {orden.estado}
                  </span>
                </td>
                <td>
                  {orden.estado === 'pendiente' && (
                    <button
                      className="btn-small"
                      onClick={() => cambiarEstado(orden.id, 'en_proceso')}
                    >
                      Iniciar
                    </button>
                  )}
                  {orden.estado === 'en_proceso' && (
                    <button
                      className="btn-small btn-success"
                      onClick={() => cambiarEstado(orden.id, 'completada')}
                    >
                      Completar
                    </button>
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {showModal && (
        <div className="modal-overlay" onClick={() => setShowModal(false)}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()}>
            <h2>Nueva Orden de Producción</h2>
            <form onSubmit={handleSubmit}>
              <div className="form-row">
                <div className="form-group">
                  <label>Número de Orden</label>
                  <input
                    type="text"
                    required
                    value={formData.numero_orden}
                    onChange={(e) =>
                      setFormData({ ...formData, numero_orden: e.target.value })
                    }
                  />
                </div>
                <div className="form-group">
                  <label>Pedido</label>
                  <select
                    required
                    value={formData.pedido_id}
                    onChange={(e) =>
                      setFormData({ ...formData, pedido_id: e.target.value })
                    }
                  >
                    <option value="">Seleccionar...</option>
                    {pedidos.map((pedido) => (
                      <option key={pedido.id} value={pedido.id}>
                        {pedido.numero_pedido} - {pedido.cliente?.nombre}
                      </option>
                    ))}
                  </select>
                </div>
              </div>
              <div className="form-row">
                <div className="form-group">
                  <label>Fecha Inicio</label>
                  <input
                    type="date"
                    required
                    value={formData.fecha_inicio}
                    onChange={(e) =>
                      setFormData({ ...formData, fecha_inicio: e.target.value })
                    }
                  />
                </div>
                <div className="form-group">
                  <label>Fecha Fin Estimada</label>
                  <input
                    type="date"
                    required
                    value={formData.fecha_fin_estimada}
                    onChange={(e) =>
                      setFormData({ ...formData, fecha_fin_estimada: e.target.value })
                    }
                  />
                </div>
              </div>
              <div className="form-group">
                <label>Descripción</label>
                <textarea
                  value={formData.descripcion}
                  onChange={(e) =>
                    setFormData({ ...formData, descripcion: e.target.value })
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

export default Produccion;

