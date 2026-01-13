import React, { createContext, useContext, useState, useEffect } from 'react';
import api from '../services/api';

const AuthContext = createContext(null);

export const AuthProvider = ({ children }) => {
    const [user, setUser] = useState(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        // Check for existing session
        const checkAuth = async () => {
            try {
                const token = localStorage.getItem('token');
                if (token) {
                    // In a real app, verify token with backend
                    // For MVP/Mock, we'll just re-fetch user info or assume valid
                    const response = await api.get('/auth/me');
                    setUser(response.data);
                }
            } catch (error) {
                console.error("Auth check failed", error);
                localStorage.removeItem('token');
            } finally {
                setLoading(false);
            }
        };
        checkAuth();
    }, []);

    const login = async (credentials) => {
        try {
            // Check if credentials is an object (email/password) or number/string (userId)
            let payload = {};
            if (typeof credentials === 'object' && credentials.email) {
                payload = { email: credentials.email, password: credentials.password };
            } else {
                payload = { user_id: credentials };
            }

            const response = await api.post('/auth/login', payload);
            const { access_token, user } = response.data;
            localStorage.setItem('token', access_token);
            setUser(user);
            return true;
        } catch (error) {
            console.error("Login failed", error);
            throw error;
        }
    };

    const signup = async (email, password, name) => {
        try {
            const response = await api.post('/auth/signup', { email, password, name });
            const { access_token, user } = response.data;
            localStorage.setItem('token', access_token);
            setUser(user);
            return true;
        } catch (error) {
            console.error("Signup failed", error);
            throw error;
        }
    };



    const logout = () => {
        localStorage.removeItem('token');
        setUser(null);
    };

    return (
        <AuthContext.Provider value={{ user, login, signup, logout, loading }}>
            {children}
        </AuthContext.Provider>
    );
};

export const useAuth = () => useContext(AuthContext);
