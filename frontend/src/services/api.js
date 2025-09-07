import axios from 'axios';

// Configurar axios
const api = axios.create({
  baseURL: process.env.REACT_APP_API_URL || 'http://localhost:8000',
  timeout: 10000,
});

// Interceptor para adicionar token em todas as requisições
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Interceptor para tratar erros de resposta
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// API de Autenticação
export const authAPI = {
  login: (username, password) =>
    api.post('/api/auth/login', { username, password }).then(res => res.data),
  
  register: (userData) =>
    api.post('/api/auth/register', userData).then(res => res.data),
  
  getCurrentUser: () =>
    api.get('/api/auth/me').then(res => res.data),
};

// API de Empresas
export const empresasAPI = {
  getAll: () =>
    api.get('/api/empresas').then(res => res.data),
  
  getById: (id) =>
    api.get(`/api/empresas/${id}`).then(res => res.data),
  
  create: (empresaData) =>
    api.post('/api/empresas', empresaData).then(res => res.data),
  
  update: (id, empresaData) =>
    api.put(`/api/empresas/${id}`, empresaData).then(res => res.data),
  
  delete: (id) =>
    api.delete(`/api/empresas/${id}`).then(res => res.data),
};

// API de Produtos
export const produtosAPI = {
  getAll: () =>
    api.get('/api/produtos').then(res => res.data),
  
  getById: (id) =>
    api.get(`/api/produtos/${id}`).then(res => res.data),
  
  create: (produtoData) =>
    api.post('/api/produtos', produtoData).then(res => res.data),
  
  update: (id, produtoData) =>
    api.put(`/api/produtos/${id}`, produtoData).then(res => res.data),
  
  delete: (id) =>
    api.delete(`/api/produtos/${id}`).then(res => res.data),
};

// API de Notas Fiscais
export const notasFiscaisAPI = {
  getAll: () =>
    api.get('/api/notas-fiscais').then(res => res.data),
  
  getById: (id) =>
    api.get(`/api/notas-fiscais/${id}`).then(res => res.data),
  
  create: (notaFiscalData) =>
    api.post('/api/notas-fiscais', notaFiscalData).then(res => res.data),
  
  update: (id, notaFiscalData) =>
    api.put(`/api/notas-fiscais/${id}`, notaFiscalData).then(res => res.data),
  
  delete: (id) =>
    api.delete(`/api/notas-fiscais/${id}`).then(res => res.data),
  
  generatePDF: (id) =>
    api.get(`/api/notas-fiscais/${id}/pdf`).then(res => res.data),
  
  generateXML: (id) =>
    api.get(`/api/notas-fiscais/${id}/xml`).then(res => res.data),
  
  print: (id) =>
    api.post(`/api/notas-fiscais/${id}/print`).then(res => res.data),
};

// API de Dashboard
export const dashboardAPI = {
  getStats: () =>
    api.get('/api/dashboard/stats').then(res => res.data),
  
  getRecentNotas: () =>
    api.get('/api/dashboard/recent-notas').then(res => res.data),
  
  getChartData: () =>
    api.get('/api/dashboard/chart-data').then(res => res.data),
};

export default api;
