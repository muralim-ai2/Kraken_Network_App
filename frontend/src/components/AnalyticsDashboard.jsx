import React, { useState, useEffect } from 'react';
import { BarChart, Activity, Users, Zap, MessageSquare, TrendingUp, Target, LineChart } from 'lucide-react';
import api from '../services/api';

const AnalyticsDashboard = () => {
    const [data, setData] = useState(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const fetchAnalytics = async () => {
            try {
                const response = await api.get('/analytics/dashboard');
                setData(response.data);
            } catch (error) {
                console.error("Failed to fetch analytics", error);
            } finally {
                setLoading(false);
            }
        };
        fetchAnalytics();
    }, []);

    if (loading) return <div className="text-center py-8 text-gray-500">Loading analytics...</div>;
    if (!data) return null;

    const { stats, momentum_distribution, contribution_stats, interaction_breakdown, surface_quality, momentum_progression } = data;

    return (
        <div className="space-y-6">
            {/* Key Metrics */}
            <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
                <div className="bg-gray-900 border border-gray-800 p-4 rounded-xl">
                    <div className="flex items-center gap-3 mb-2 text-gray-400">
                        <Activity size={20} className="text-blue-400" />
                        <span className="text-sm font-medium">Total Signals</span>
                    </div>
                    <div className="text-2xl font-bold text-white">{stats.total_signals}</div>
                </div>

                <div className="bg-gray-900 border border-gray-800 p-4 rounded-xl">
                    <div className="flex items-center gap-3 mb-2 text-gray-400">
                        <Zap size={20} className="text-yellow-400" />
                        <span className="text-sm font-medium">Interactions</span>
                    </div>
                    <div className="text-2xl font-bold text-white">{stats.total_interactions}</div>
                </div>

                <div className="bg-gray-900 border border-gray-800 p-4 rounded-xl">
                    <div className="flex items-center gap-3 mb-2 text-gray-400">
                        <MessageSquare size={20} className="text-green-400" />
                        <span className="text-sm font-medium">Contributions</span>
                    </div>
                    <div className="text-2xl font-bold text-white">{contribution_stats.total_contributions}</div>
                    <div className="text-xs text-gray-500 mt-1">{contribution_stats.contribution_rate}% of signals</div>
                </div>

                <div className="bg-gray-900 border border-gray-800 p-4 rounded-xl">
                    <div className="flex items-center gap-3 mb-2 text-gray-400">
                        <Users size={20} className="text-purple-400" />
                        <span className="text-sm font-medium">Active Users</span>
                    </div>
                    <div className="text-2xl font-bold text-white">{stats.total_users}</div>
                </div>
            </div>

            {/* Interaction Breakdown & CTR */}
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div className="bg-gray-900 border border-gray-800 p-6 rounded-xl">
                    <h3 className="text-lg font-medium text-white mb-6 flex items-center gap-2">
                        <TrendingUp size={20} className="text-gray-400" />
                        Interaction Breakdown
                    </h3>
                    <div className="space-y-4">
                        <div>
                            <div className="flex justify-between mb-2">
                                <span className="text-sm text-gray-400">Views</span>
                                <span className="text-sm text-white font-medium">{interaction_breakdown.views}</span>
                            </div>
                            <div className="h-2 bg-gray-800 rounded-full overflow-hidden">
                                <div className="h-full bg-blue-500 rounded-full" style={{ width: '100%' }} />
                            </div>
                        </div>
                        <div>
                            <div className="flex justify-between mb-2">
                                <span className="text-sm text-gray-400">Clicks</span>
                                <span className="text-sm text-white font-medium">{interaction_breakdown.clicks}</span>
                            </div>
                            <div className="h-2 bg-gray-800 rounded-full overflow-hidden">
                                <div
                                    className="h-full bg-green-500 rounded-full"
                                    style={{ width: `${(interaction_breakdown.clicks / interaction_breakdown.views * 100)}%` }}
                                />
                            </div>
                        </div>
                        <div className="pt-4 border-t border-gray-800">
                            <div className="flex justify-between items-center">
                                <span className="text-sm text-gray-400">Click-Through Rate</span>
                                <span className="text-2xl font-bold text-green-400">{interaction_breakdown.click_through_rate}%</span>
                            </div>
                        </div>
                    </div>
                </div>

                {/* Surface Quality */}
                <div className="bg-gray-900 border border-gray-800 p-6 rounded-xl">
                    <h3 className="text-lg font-medium text-white mb-6 flex items-center gap-2">
                        <Target size={20} className="text-gray-400" />
                        Surface Quality (60/30/10)
                    </h3>
                    <div className="space-y-4">
                        <div>
                            <div className="flex justify-between mb-2">
                                <span className="text-sm text-gray-400">Aligned Matches</span>
                                <span className="text-sm text-white font-medium">{surface_quality.distribution.aligned}%</span>
                            </div>
                            <div className="h-2 bg-gray-800 rounded-full overflow-hidden">
                                <div className="h-full bg-blue-500 rounded-full" style={{ width: '60%' }} />
                            </div>
                        </div>
                        <div>
                            <div className="flex justify-between mb-2">
                                <span className="text-sm text-gray-400">Adjacent Exploration</span>
                                <span className="text-sm text-white font-medium">{surface_quality.distribution.adjacent}%</span>
                            </div>
                            <div className="h-2 bg-gray-800 rounded-full overflow-hidden">
                                <div className="h-full bg-purple-500 rounded-full" style={{ width: '30%' }} />
                            </div>
                        </div>
                        <div>
                            <div className="flex justify-between mb-2">
                                <span className="text-sm text-gray-400">Serendipity</span>
                                <span className="text-sm text-white font-medium">{surface_quality.distribution.serendipity}%</span>
                            </div>
                            <div className="h-2 bg-gray-800 rounded-full overflow-hidden">
                                <div className="h-full bg-yellow-500 rounded-full" style={{ width: '10%' }} />
                            </div>
                        </div>
                        <div className="pt-4 border-t border-gray-800">
                            <div className="flex justify-between items-center">
                                <span className="text-sm text-gray-400">Trajectory Clarity</span>
                                <span className="text-2xl font-bold text-blue-400">{surface_quality.trajectory_clarity}%</span>
                            </div>
                            <div className="text-xs text-gray-500 mt-1">Session {surface_quality.current_session}</div>
                        </div>
                    </div>
                </div>
            </div>

            {/* Momentum Progression */}
            {momentum_progression.sessions.length > 0 && (
                <div className="bg-gray-900 border border-gray-800 p-6 rounded-xl">
                    <h3 className="text-lg font-medium text-white mb-6 flex items-center gap-2">
                        <LineChart size={20} className="text-gray-400" />
                        Trajectory Clarity Progression
                    </h3>
                    <div className="space-y-3">
                        {momentum_progression.sessions.map((session) => (
                            <div key={session.session} className="flex items-center gap-4">
                                <div className="w-20 text-sm text-gray-400">Session {session.session}</div>
                                <div className="flex-1 h-8 bg-gray-800 rounded-lg overflow-hidden relative">
                                    <div
                                        className="h-full bg-gradient-to-r from-blue-600 to-blue-400 rounded-lg transition-all duration-500 flex items-center justify-end pr-3"
                                        style={{ width: `${session.trajectory_clarity}%` }}
                                    >
                                        <span className="text-xs font-medium text-white">{session.trajectory_clarity}%</span>
                                    </div>
                                </div>
                                <div className="w-16 text-xs text-gray-500">{session.interactions} int.</div>
                            </div>
                        ))}
                    </div>
                    <div className="mt-4 p-3 bg-blue-900/20 border border-blue-800/30 rounded-lg">
                        <p className="text-xs text-blue-300">
                            💡 Your trajectory clarity improves as the system learns your preferences through interactions.
                        </p>
                    </div>
                </div>
            )}

            {/* Network Momentum Distribution */}
            <div className="bg-gray-900 border border-gray-800 p-6 rounded-xl">
                <h3 className="text-lg font-medium text-white mb-6 flex items-center gap-2">
                    <BarChart size={20} className="text-gray-400" />
                    Network Momentum
                </h3>

                <div className="space-y-4">
                    {Object.entries(momentum_distribution).map(([momentum, count]) => {
                        const max = Math.max(...Object.values(momentum_distribution));
                        const percentage = max > 0 ? (count / max) * 100 : 0;

                        let color = 'bg-gray-600';
                        if (momentum === 'exploring') color = 'bg-blue-500';
                        if (momentum === 'stuck') color = 'bg-red-500';
                        if (momentum === 'launching') color = 'bg-green-500';
                        if (momentum === 'finishing') color = 'bg-yellow-500';

                        return (
                            <div key={momentum} className="flex items-center gap-4">
                                <div className="w-24 text-sm text-gray-400 capitalize">{momentum}</div>
                                <div className="flex-1 h-2 bg-gray-800 rounded-full overflow-hidden">
                                    <div
                                        className={`h-full ${color} rounded-full transition-all duration-500`}
                                        style={{ width: `${percentage}%` }}
                                    />
                                </div>
                                <div className="w-8 text-sm text-right text-gray-300">{count}</div>
                            </div>
                        );
                    })}
                </div>
            </div>

            {/* Top Contributors */}
            {contribution_stats.top_contributors.length > 0 && (
                <div className="bg-gray-900 border border-gray-800 p-6 rounded-xl">
                    <h3 className="text-lg font-medium text-white mb-4 flex items-center gap-2">
                        <MessageSquare size={20} className="text-gray-400" />
                        Top Contributors
                    </h3>
                    <div className="space-y-3">
                        {contribution_stats.top_contributors.map((contributor, idx) => (
                            <div key={idx} className="flex items-center justify-between">
                                <div className="flex items-center gap-3">
                                    <div className="w-8 h-8 rounded-full bg-gradient-to-br from-blue-500 to-purple-500 flex items-center justify-center text-xs font-medium text-white">
                                        {contributor.name.charAt(0)}
                                    </div>
                                    <span className="text-sm text-gray-300">{contributor.name}</span>
                                </div>
                                <span className="text-sm font-medium text-blue-400">{contributor.count} contributions</span>
                            </div>
                        ))}
                    </div>
                </div>
            )}
        </div>
    );
};

export default AnalyticsDashboard;
