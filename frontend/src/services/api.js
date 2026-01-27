import axios from 'axios';

const api = axios.create({
    baseURL: import.meta.env.VITE_API_URL || 'http://159.65.74.205:8000/api',
    headers: {
        'Content-Type': 'application/json',
    },
});

// Add a request interceptor to include auth token (mock)
api.interceptors.request.use(
    (config) => {
        const token = localStorage.getItem('token');
        if (token) {
            // For our mock auth, the token IS the user ID
            config.headers['X-Mock-User-Id'] = token;
            config.headers.Authorization = `Bearer ${token}`;
        }
        return config;
    },
    (error) => Promise.reject(error)
);

export default api;
