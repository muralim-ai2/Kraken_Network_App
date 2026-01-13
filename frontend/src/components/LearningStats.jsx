import React, { useState, useEffect } from 'react';
import { Activity, Zap, Compass } from 'lucide-react';
import api from '../services/api';

const LearningStats = () => {
    const [stats, setStats] = useState(null);

    useEffect(() => {
        const fetchStats = async () => {
            try {
                const response = await api.get('/learning/stats');
                setStats(response.data);
            } catch (error) {
                console.error("Failed to fetch stats", error);
            }
        };
        fetchStats();
    }, []);

    if (!stats) return null;

    const getMomentumColor = (m) => {
        switch (m) {
            case 'exploring': return 'text-blue-400';
            case 'stuck': return 'text-red-400';
            case 'launching': return 'text-green-400';
            case 'finishing': return 'text-yellow-400';
            default: return 'text-gray-400';
        }
    };

    return (
        <div className="bg-gray-900/30 border border-gray-800 rounded-xl p-6 mb-8">
            <div className="flex items-center gap-2 mb-6">
                <Activity size={20} className="text-purple-400" />
                <h2 className="font-medium text-gray-200">Behavioral Profile</h2>
            </div>

            <div className="grid grid-cols-3 gap-4">
                <div className="p-4 bg-gray-900 rounded-lg border border-gray-800">
                    <div className="flex items-center gap-2 text-gray-500 text-xs mb-2">
                        <Zap size={14} />
                        <span>Current Momentum</span>
                    </div>
                    <div className={`text-lg font-semibold capitalize ${getMomentumColor(stats.current_momentum)}`}>
                        {stats.current_momentum}
                    </div>
                </div>

                <div className="p-4 bg-gray-900 rounded-lg border border-gray-800">
                    <div className="flex items-center gap-2 text-gray-500 text-xs mb-2">
                        <Compass size={14} />
                        <span>Trajectory Clarity</span>
                    </div>
                    <div className="text-lg font-semibold text-white">
                        {stats.trajectory_clarity}%
                    </div>
                </div>

                <div className="p-4 bg-gray-900 rounded-lg border border-gray-800">
                    <div className="flex items-center gap-2 text-gray-500 text-xs mb-2">
                        <Activity size={14} />
                        <span>Interactions</span>
                    </div>
                    <div className="text-lg font-semibold text-white">
                        {stats.history_length}
                    </div>
                </div>
            </div>
        </div>
    );
};

export default LearningStats;
