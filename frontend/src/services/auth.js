/**
 * Authentication service
 */
import api from './api';

export const authService = {
    async login(email, password) {
        const response = await api.post('/api/v1/auth/login', { email, password });
        if (response.data.access_token) {
            localStorage.setItem('access_token', response.data.access_token);
        }
        return response.data;
    },

    async register(email, password, fullName) {
        const response = await api.post('/api/v1/auth/register', {
            email,
            password,
            full_name: fullName,
        });
        return response.data;
    },

    logout() {
        localStorage.removeItem('access_token');
    },

    isAuthenticated() {
        return !!localStorage.getItem('access_token');
    },
};
