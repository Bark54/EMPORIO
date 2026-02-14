import React, { useState, useEffect } from 'react';
import api from '../../services/api';
import './Pedidos.css';

const Pedidos = () => {
  const [pedidos, setPedidos] = useState([]);
  const [clientes, setClientes] = useState([]);
  const [loading, setLoading] = useState(true);
  const [showModal, setShowModal] = useState(false);
  const [formData, setFormData] = useState({
    numero_pedido: '',
    cliente_id: '',
    fecha_pedido: new Date().toISOString().split('T')[0],
    fecha_entrega_estimada: '',
    estado: 'pendiente',
    prioridad: 'normal',
    notas: '',
  });
  const [filtroEstado, setFiltroEstado] = useState('');

  useEffect(() => {
    fetchPedidos();
    fetchClientes();
  }, [filtroEstado]);

  const fetchPedidos = async () => {
    try {
      const url = filtroEstado
        ? `/api/pedidos/?estado=${filtroEstado}`
        : '/api/pedidos/';
      const response = await api.get(url);
      setPedidos(response.data.results || response.data);
    } catch (error) {
      console.error('Error al cargar pedidos:', error);
    } finally {
      setLoading(false);
    }
  };

  const fetchClientes = async () => {
    try {
      const response = await api.get('/api/pedidos/clientes/?activo=true');
      setClientes(response.data.results || response.data);
    } catch (error) {
      console.error('Error al cargar clientes:', error);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await api.post('/api/pedidos/', formData);
      setShowModal(false);
      setFormData({
        numero_pedido: '',
        cliente_id: '',
        fecha_pedido: new Date().toISOString().split('T')[0],
        fecha_entrega_estimada: '',
        estado: 'pendiente',
        prioridad: 'normal',
        notas: '',
      });
      fetchPedidos();
    } catch (error) {
      alert('Error al crear pedido: ' + (error.response?.data?.detail || error.message));
    }
  };

  const cambiarEstado = async (pedidoId, nuevoEstado) => {
    try {
      await api.post(`/api/pedidos/${pedidoId}/cambiar_estado/`, {
        estado: nuevoEstado,
      });
      fetchPedidos();
    } catch (error) {
      alert('Error al cambiar estado: ' + (error.response?.data?.detail || error.message));
    }
  };

  if (loading) {
    return <div className="loading">Cargando pedidos...</div>;
  }

  return (
    <div className="pedidos">
      <div className="page-header">
        <h1>Gestión de Pedidos</h1>
        <button className="btn-primary" onClick={() => setShowModal(true)}>
          + Nuevo Pedido
        </button>
      </div>

      <div className="filters">
        <div className="filter-group">
          <label>Estado:</label>
          <select
            value={filtroEstado}
            onChange={(e) => setFiltroEstado(e.target.value)}
          >
            <option value="">Todos</option>
            <option value="pendiente">Pendiente</option>
            <option value="en_proceso">En Proceso</option>
            <option value="completado">Completado</option>
            <option value="cancelado">Cancelado</option>
          </select>
        </div>
      </div>

      <div className="table-container">
        <table className="data-table">
          <thead>
            <tr>
              <th>Número de Pedido</th>
              <th>Cliente</th>
              <th>Fecha Pedido</th>
              <th>Fecha Entrega</th>
              <th>Estado</th>
              <th>Prioridad</th>
              <th>Total</th>
              <th>Acciones</th>
            </tr>
          </thead>
          <tbody>
            {pedidos.map((pedido) => (
              <tr key={pedido.id}>
                <td>{pedido.numero_pedido}</td>
                <td>{pedido.cliente?.nombre || '-'}</td>
                <td>{pedido.fecha_pedido}</td>
                <td>{pedido.fecha_entrega_estimada}</td>
                <td>
                  <span className={`badge badge-${pedido.estado}`}>
                    {pedido.estado}
                  </span>
                </td>
                <td>
                  <span className={`badge badge-${pedido.prioridad}`}>
                    {pedido.prioridad}
                  </span>
                </td>
                <td>${parseFloat(pedido.total).toFixed(2)}</td>
                <td>
                  {pedido.estado === 'pendiente' && (
                    <button
                      className="btn-small"
                      onClick={() => cambiarEstado(pedido.id, 'en_proceso')}
                    >
                      Iniciar
                    </button>
                  )}
                  {pedido.estado === 'en_proceso' && (
                    <button
                      className="btn-small btn-success"
                      onClick={() => cambiarEstado(pedido.id, 'completado')}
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
            <h2>Nuevo Pedido</h2>
            <form onSubmit={handleSubmit}>
              <div className="form-row">
                <div className="form-group">
                  <label>Número de Pedido</label>
                  <input
                    type="text"
                    required
                    value={formData.numero_pedido}
                    onChange={(e) =>
                      setFormData({ ...formData, numero_pedido: e.target.value })
                    }
                  />
                </div>
                <div className="form-group">
                  <label>Cliente</label>
                  <select
                    required
                    value={formData.cliente_id}
                    onChange={(e) =>
                      setFormData({ ...formData, cliente_id: e.target.value })
                    }
                  >
                    <option value="">Seleccionar...</option>
                    {clientes.map((cliente) => (
                      <option key={cliente.id} value={cliente.id}>
                        {cliente.nombre}
                      </option>
                    ))}
                  </select>
                </div>
              </div>
              <div className="form-row">
                <div className="form-group">
                  <label>Fecha Pedido</label>
                  <input
                    type="date"
                    required
                    value={formData.fecha_pedido}
                    onChange={(e) =>
                      setFormData({ ...formData, fecha_pedido: e.target.value })
                    }
                  />
                </div>
                <div className="form-group">
                  <label>Fecha Entrega Estimada</label>
                  <input
                    type="date"
                    required
                    value={formData.fecha_entrega_estimada}
                    onChange={(e) =>
                      setFormData({ ...formData, fecha_entrega_estimada: e.target.value })
                    }
                  />
                </div>
              </div>
              <div className="form-row">
                <div className="form-group">
                  <label>Prioridad</label>
                  <select
                    value={formData.prioridad}
                    onChange={(e) =>
                      setFormData({ ...formData, prioridad: e.target.value })
                    }
                  >
                    <option value="baja">Baja</option>
                    <option value="normal">Normal</option>
                    <option value="alta">Alta</option>
                    <option value="urgente">Urgente</option>
                  </select>
                </div>
              </div>
              <div className="form-group">
                <label>Notas</label>
                <textarea
                  value={formData.notas}
                  onChange={(e) =>
                    setFormData({ ...formData, notas: e.target.value })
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

export default Pedidos;

