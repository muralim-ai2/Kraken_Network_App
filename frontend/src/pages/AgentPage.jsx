import React, { useState, useEffect } from 'react';
import api from '../services/api';

const AgentPage = () => {
    const [status, setStatus] = useState(null);
    const [matches, setMatches] = useState([]);
    const [loading, setLoading] = useState(true);
    const [subscribing, setSubscribing] = useState(false);

    useEffect(() => {
        fetchData();
    }, []);

    const fetchData = async () => {
        try {
            const statusRes = await api.get('/agent/status');
            setStatus(statusRes.data);

            if (statusRes.data.status === 'active') {
                const matchesRes = await api.get('/agent/matches');
                setMatches(matchesRes.data);
            }
        } catch (error) {
            console.error("Failed to fetch agent data", error);
        } finally {
            setLoading(false);
        }
    };

    const handleSubscribe = async () => {
        setSubscribing(true);
        try {
            await api.post('/agent/subscribe', { plan_type: 'standard', preferences: {} });
            await fetchData();
            alert("Agent hired successfully! It is now looking for connections.");
        } catch (error) {
            console.error("Failed to subscribe", error);
            alert("Failed to hire agent.");
        } finally {
            setSubscribing(false);
        }
    };

    const handleSchedule = async (matchId) => {
        const time = prompt("Enter meeting time (YYYY-MM-DD HH:MM:SS):", new Date().toISOString().slice(0, 19).replace('T', ' '));
        if (!time) return;

        const location = prompt("Enter meeting location:", "Virtual Cafe");

        try {
            await api.post(`/agent/matches/${matchId}/schedule`, { location, time });
            await fetchData();
            alert("Meeting scheduled!");
        } catch (error) {
            console.error("Failed to schedule", error);
            alert("Failed to schedule meeting.");
        }
    };

    if (loading) return <div className="p-8 text-white">Loading Agent...</div>;

    if (!status || status.status !== 'active') {
        return (
            <div className="min-h-screen bg-gray-950 p-6 pt-20 flex flex-col items-center justify-center text-center">
                <div className="bg-gray-900 p-8 rounded-2xl border border-gray-800 max-w-lg w-full">
                    <div className="w-16 h-16 bg-blue-600/20 text-blue-500 rounded-full flex items-center justify-center text-3xl mb-6 mx-auto">
                        🤖
                    </div>
                    <h1 className="text-3xl font-bold text-white mb-4">Hire Your AI Agent</h1>
                    <p className="text-gray-400 mb-8">
                        Your personal agent will talk to other users, introduce you, and schedule meetings at agreed locations.
                    </p>
                    <button
                        onClick={handleSubscribe}
                        disabled={subscribing}
                        className="w-full bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-500 hover:to-purple-500 text-white font-bold py-4 px-8 rounded-xl transition-all transform hover:scale-105"
                    >
                        {subscribing ? 'Hiring Agent...' : 'Hire Agent ($0/mo)'}
                    </button>
                </div>
            </div>
        );
    }

    return (
        <div className="min-h-screen bg-gray-950 p-6 pt-20">
            <div className="max-w-6xl mx-auto">
                <div className="flex justify-between items-center mb-8">
                    <div>
                        <h1 className="text-3xl font-bold text-white">My Agent</h1>
                        <p className="text-green-400 text-sm mt-1">● Active & Networking</p>
                    </div>
                </div>

                <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
                    {/* Stats or Status Cards */}
                    <div className="bg-gray-900 p-6 rounded-xl border border-gray-800">
                        <h3 className="text-gray-400 text-sm font-medium">Plan</h3>
                        <p className="text-2xl font-bold text-white mt-2 capitalize">{status.plan_type}</p>
                    </div>
                    <div className="bg-gray-900 p-6 rounded-xl border border-gray-800">
                        <h3 className="text-gray-400 text-sm font-medium">Matches Found</h3>
                        <p className="text-2xl font-bold text-white mt-2">{matches.length}</p>
                    </div>
                    <div className="bg-gray-900 p-6 rounded-xl border border-gray-800">
                        <h3 className="text-gray-400 text-sm font-medium">Active Until</h3>
                        <p className="text-white mt-2">{new Date(status.active_until).toLocaleDateString()}</p>
                    </div>
                </div>

                <h2 className="text-xl font-bold text-white mb-4">Proposed Connections</h2>
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                    {matches.map(match => (
                        <div key={match.id} className="bg-gray-900 rounded-xl border border-gray-800 overflow-hidden">
                            <div className="p-6">
                                <div className="flex items-center mb-4">
                                    <div className={`w-12 h-12 rounded-full flex items-center justify-center text-lg font-bold mr-4 bg-purple-500/20 text-purple-500`}>
                                        {match.matched_user.name.charAt(0)}
                                    </div>
                                    <div>
                                        <h3 className="text-white font-bold">{match.matched_user.name}</h3>
                                        <p className="text-blue-400 text-sm">{match.matched_user.occupation}</p>
                                    </div>
                                </div>
                                <p className="text-gray-400 text-sm mb-4 line-clamp-3">
                                    {match.matched_user.usp || "No USP provided."}
                                </p>
                                <div className="bg-gray-950 p-3 rounded-lg mb-4">
                                    <p className="text-xs text-gray-500 uppercase font-bold mb-1">Status</p>
                                    <p className={`text-sm font-medium ${match.status === 'scheduled' ? 'text-green-400' : 'text-yellow-400'}`}>
                                        {match.status.toUpperCase()}
                                    </p>
                                    {match.status === 'scheduled' && (
                                        <p className="text-xs text-gray-400 mt-1">
                                            @ {match.location_proposal} <br />
                                            {new Date(match.scheduled_time).toLocaleString()}
                                        </p>
                                    )}
                                </div>
                                {match.status !== 'scheduled' && (
                                    <button
                                        onClick={() => handleSchedule(match.id)}
                                        className="w-full bg-blue-600/20 hover:bg-blue-600/40 text-blue-400 font-medium py-2 rounded-lg transition-colors"
                                    >
                                        Approve & Schedule
                                    </button>
                                )}
                            </div>
                        </div>
                    ))}
                    {matches.length === 0 && (
                        <div className="col-span-full py-12 text-center text-gray-500">
                            Agent is searching for new matches...
                        </div>
                    )}
                </div>
            </div>
        </div>
    );
};

export default AgentPage;
