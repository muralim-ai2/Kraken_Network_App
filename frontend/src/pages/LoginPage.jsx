import React from 'react';
import { useAuth } from '../context/AuthContext';
import { useNavigate } from 'react-router-dom';
import api from '../services/api';

const LoginPage = () => {
  const { login, signup } = useAuth();
  const navigate = useNavigate();

  const [mode, setMode] = React.useState('login'); // 'login' or 'signup'
  const [formData, setFormData] = React.useState({ email: '', password: '', name: '' });
  const [error, setError] = React.useState(null);
  const [isLoading, setIsLoading] = React.useState(false);
  const [mockUsers, setMockUsers] = React.useState([]);

  React.useEffect(() => {
    // Fetch mock users for demo mode
    api.get('/auth/users')
      .then(res => setMockUsers(res.data))
      .catch(err => console.error("Failed to load mock users", err));
  }, []);

  const handleAuthSubmit = async (e) => {
    e.preventDefault();
    setError(null);
    setIsLoading(true);

    try {
      if (mode === 'signup') {
        await signup(formData.email, formData.password, formData.name);
      } else {
        await login({ email: formData.email, password: formData.password });
      }
      navigate('/');
    } catch (err) {
      setError(err.response?.data?.detail || "Authentication failed. Please try again.");
      console.error(err);
    } finally {
      setIsLoading(false);
    }
  };

  const handleLogin = async (userId = 1) => {
    setError(null);
    setIsLoading(true);
    try {
      await login(userId);
      navigate('/');
    } catch (err) {
      setError("Failed to connect to server. Please ensure the backend is running.");
      console.error(err);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-950">
      <div className="max-w-md w-full p-8 bg-gray-900 rounded-xl border border-gray-800 shadow-2xl text-center">
        <h1 className="text-3xl font-bold mb-2 bg-gradient-to-r from-blue-400 to-purple-500 bg-clip-text text-transparent">
          Kraken
        </h1>
        <p className="text-gray-400 mb-8">Intent-based professional network</p>

        {error && (
          <div className="mb-4 p-3 bg-red-900/50 border border-red-800 text-red-200 rounded-lg text-sm">
            {error}
          </div>
        )}

        <div className="flex flex-col gap-4">
          {/* Auth Forms */}
          <div className="bg-gray-800/50 p-6 rounded-lg border border-gray-700">
            <div className="flex gap-4 mb-6">
              <button
                onClick={() => setMode('login')}
                className={`flex-1 pb-2 text-sm font-medium border-b-2 transition-colors ${mode === 'login' ? 'border-blue-500 text-blue-400' : 'border-transparent text-gray-500 hover:text-gray-300'}`}
              >
                Log In
              </button>
              <button
                onClick={() => setMode('signup')}
                className={`flex-1 pb-2 text-sm font-medium border-b-2 transition-colors ${mode === 'signup' ? 'border-purple-500 text-purple-400' : 'border-transparent text-gray-500 hover:text-gray-300'}`}
              >
                Sign Up
              </button>
            </div>

            <form onSubmit={handleAuthSubmit} className="space-y-4">
              {mode === 'signup' && (
                <div>
                  <input
                    type="text"
                    placeholder="Full Name"
                    value={formData.name}
                    onChange={(e) => setFormData({ ...formData, name: e.target.value })}
                    className="w-full bg-gray-900 border border-gray-700 rounded-lg px-4 py-2 text-white placeholder-gray-500 focus:outline-none focus:ring-2 focus:ring-blue-500/50"
                    required
                  />
                </div>
              )}
              <div>
                <input
                  type="email"
                  placeholder="Email Address"
                  value={formData.email}
                  onChange={(e) => setFormData({ ...formData, email: e.target.value })}
                  className="w-full bg-gray-900 border border-gray-700 rounded-lg px-4 py-2 text-white placeholder-gray-500 focus:outline-none focus:ring-2 focus:ring-blue-500/50"
                  required
                />
              </div>
              <div>
                <input
                  type="password"
                  placeholder="Password"
                  value={formData.password}
                  onChange={(e) => setFormData({ ...formData, password: e.target.value })}
                  className="w-full bg-gray-900 border border-gray-700 rounded-lg px-4 py-2 text-white placeholder-gray-500 focus:outline-none focus:ring-2 focus:ring-blue-500/50"
                  required
                />
              </div>

              <button
                type="submit"
                disabled={isLoading}
                className={`w-full py-2 px-4 rounded-lg font-medium text-white transition-colors ${isLoading ? 'bg-gray-600 cursor-not-allowed' : mode === 'signup' ? 'bg-purple-600 hover:bg-purple-500' : 'bg-blue-600 hover:bg-blue-500'}`}
              >
                {isLoading ? 'Processing...' : (mode === 'signup' ? 'Create Account' : 'Sign In')}
              </button>
            </form>
          </div>

          <div className="relative my-4">
            <div className="absolute inset-0 flex items-center">
              <span className="w-full border-t border-gray-700"></span>
            </div>
            <div className="relative flex justify-center text-xs uppercase">
              <span className="bg-gray-900 px-2 text-gray-500">Or Demo Login</span>
            </div>
          </div>

          <div className="grid grid-cols-1 gap-2">
            {mockUsers.map(user => (
              <button
                key={user.id}
                onClick={() => handleLogin(user.id)}
                disabled={isLoading}
                className="flex items-center p-3 rounded-lg border border-gray-700 hover:bg-gray-800 transition-colors text-left"
              >
                <div className={`w-8 h-8 rounded-full flex items-center justify-center text-xs font-bold mr-3 bg-${user.avatar_color}-500/20 text-${user.avatar_color}-500`}>
                  {user.name.charAt(0)}
                </div>
                <div>
                  <div className="text-gray-200 text-sm font-medium">{user.name}</div>
                  <div className="text-gray-500 text-xs">{user.email}</div>
                </div>
              </button>
            ))}
          </div>

          {mockUsers.length === 0 && (
            <button
              onClick={() => handleLogin(1)}
              disabled={isLoading}
              className="w-full py-2 px-4 bg-gray-800 hover:bg-gray-700 disabled:opacity-50 text-gray-300 rounded-lg text-sm transition-colors"
            >
              {isLoading ? 'Connecting...' : 'Quick Demo Login'}
            </button>
          )}
        </div>
        <p className="mt-4 text-xs text-gray-600">
          Mock authentication for MVP
        </p>
      </div>
    </div>
  );
};

export default LoginPage;
