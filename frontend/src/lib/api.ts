import axios from 'axios'
import toast from 'react-hot-toast'

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

// Create axios instance
export const api = axios.create({
  baseURL: `${API_BASE_URL}/api/v1`,
  timeout: 10000,
})

// Request interceptor to add auth token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// Response interceptor for error handling
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Token expired or invalid
      localStorage.removeItem('access_token')
      localStorage.removeItem('refresh_token')
      window.location.href = '/login'
      return Promise.reject(error)
    }
    
    if (error.response?.status === 403) {
      toast.error('You do not have permission to perform this action')
    } else if (error.response?.status >= 500) {
      toast.error('Server error. Please try again later.')
    } else if (error.response?.data?.detail) {
      toast.error(error.response.data.detail)
    }
    
    return Promise.reject(error)
  }
)

// Auth API
export const authAPI = {
  googleAuth: (idToken: string) =>
    api.post('/auth/google', { id_token: idToken }),
  
  refreshToken: (refreshToken: string) =>
    api.post('/auth/refresh', { refresh_token: refreshToken }),
  
  getCurrentUser: () =>
    api.get('/auth/me'),
  
  logout: () =>
    api.post('/auth/logout'),
}

// Users API
export const usersAPI = {
  getUsers: (params?: any) =>
    api.get('/users', { params }),
  
  getUser: (id: number) =>
    api.get(`/users/${id}`),
  
  updateUser: (id: number, data: any) =>
    api.put(`/users/${id}`, data),
  
  deleteUser: (id: number) =>
    api.delete(`/users/${id}`),
  
  getUserPermissions: (id: number) =>
    api.get(`/users/${id}/permissions`),
}

// Roles API
export const rolesAPI = {
  getRoles: (params?: any) =>
    api.get('/roles', { params }),
  
  getRole: (id: number) =>
    api.get(`/roles/${id}`),
  
  createRole: (data: any) =>
    api.post('/roles', data),
  
  updateRole: (id: number, data: any) =>
    api.put(`/roles/${id}`, data),
  
  deleteRole: (id: number) =>
    api.delete(`/roles/${id}`),
}

// Permissions API
export const permissionsAPI = {
  getPermissions: (params?: any) =>
    api.get('/permissions', { params }),
  
  getPermission: (id: number) =>
    api.get(`/permissions/${id}`),
  
  createPermission: (data: any) =>
    api.post('/permissions', data),
  
  updatePermission: (id: number, data: any) =>
    api.put(`/permissions/${id}`, data),
  
  deletePermission: (id: number) =>
    api.delete(`/permissions/${id}`),
}

// Access API
export const accessAPI = {
  getAccessRequests: (params?: any) =>
    api.get('/access/requests', { params }),
  
  createAccessRequest: (data: any) =>
    api.post('/access/requests', data),
  
  updateAccessRequest: (id: number, data: any) =>
    api.put(`/access/requests/${id}`, data),
  
  getAccessGrants: (params?: any) =>
    api.get('/access/grants', { params }),
}

// Dashboard API
export const dashboardAPI = {
  getOverview: () =>
    api.get('/dashboard/overview'),
  
  getUserStats: () =>
    api.get('/dashboard/user-stats'),
  
  getPermissionMatrix: () =>
    api.get('/dashboard/permission-matrix'),
}

// Analytics API
export const analyticsAPI = {
  getUnusedPermissions: (days?: number) =>
    api.get('/analytics/unused-permissions', { params: { days } }),
  
  getOverPrivilegedUsers: () =>
    api.get('/analytics/over-privileged-users'),
  
  getAccessPatterns: (days?: number) =>
    api.get('/analytics/access-patterns', { params: { days } }),
  
  getRecommendations: () =>
    api.get('/analytics/recommendations'),
}
