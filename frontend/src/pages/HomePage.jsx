import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import SignalInput from '../components/signals/SignalInput';
import SignalCard from '../components/signals/SignalCard';
import Inbox from '../components/Inbox';
import LearningStats from '../components/LearningStats';
import DevUserSwitcher from '../components/DevUserSwitcher';
import api from '../services/api';

const HomePage = () => {
  const { user, logout } = useAuth();
  const [signals, setSignals] = useState([]);
  const [loading, setLoading] = useState(true);

  const fetchSignals = async () => {
    try {
      const response = await api.get('/signals/feed');
      setSignals(response.data);
    } catch (error) {
      console.error("Failed to fetch signals", error);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchSignals();
  }, []);

  const handleSignalCreated = (newSignal) => {
    setSignals([newSignal, ...signals]);
  };

  return (
    <div className="min-h-screen bg-gray-950 text-white p-8">
      <header className="max-w-4xl mx-auto flex justify-between items-center mb-12">
        <h1 className="text-2xl font-bold bg-gradient-to-r from-blue-400 to-purple-500 bg-clip-text text-transparent">
          Kraken
        </h1>
        <div className="flex items-center gap-4">
          <Link to="/profile" className="text-sm text-gray-400 hover:text-blue-400 transition-colors">
            Profile
          </Link>
          <Link to="/agent" className="text-sm text-gray-400 hover:text-purple-400 transition-colors">
            AI Agent
          </Link>
          <Link to="/analytics" className="text-sm text-gray-400 hover:text-blue-400 transition-colors">
            Analytics
          </Link>
          <Link to="/history" className="text-sm text-gray-400 hover:text-blue-400 transition-colors">
            History
          </Link>
          <button
            onClick={logout}
            className="text-sm text-gray-500 hover:text-white transition-colors"
          >
            Logout
          </button>
        </div>
      </header>

      <main className="max-w-2xl mx-auto">
        <LearningStats />
        <Inbox />
        <SignalInput onSignalCreated={handleSignalCreated} />

        {/* Alpha Feature: Who's Online */}
        <div className="mt-8 p-4 bg-blue-900/10 border border-blue-900/30 rounded-xl">
          <h3 className="text-sm font-semibold text-blue-400 mb-2 flex items-center gap-2">
            <div className="w-2 h-2 rounded-full bg-green-500 animate-pulse" />
            Active Intents Nearby
          </h3>
          <p className="text-xs text-gray-500">
            {user?.name}, you are currently broadcasting your intent. 2 others are nearby.
          </p>
        </div>

        <div className="space-y-4 mt-12">
          <h2 className="text-lg font-medium text-gray-400 mb-6">Signal Surface</h2>
          {loading ? (
            <div className="text-center text-gray-600 py-8">Loading surface...</div>
          ) : signals.length === 0 ? (
            <div className="text-center text-gray-600 py-8">
              No signals yet. Be the first to broadcast.
            </div>
          ) : (
            signals.map(signal => (
              <SignalCard key={signal.id} signal={signal} />
            ))
          )}
        </div>
      </main>
    </div>
  );
};

export default HomePage;
