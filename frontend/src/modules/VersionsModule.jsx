import React, { useState, useEffect } from 'react';
import { useParams } from 'react-router-dom';
import { History, GitCommit, Clock, Plus } from 'lucide-react';
import api from '../services/api';

const VersionsModule = () => {
    const { signalId } = useParams();
    const [snapshots, setSnapshots] = useState([]);
    const [loading, setLoading] = useState(true);
    const [message, setMessage] = useState('');
    const [isCreating, setIsCreating] = useState(false);

    const fetchSnapshots = async () => {
        try {
            const response = await api.get(`/versions/${signalId}`);
            setSnapshots(response.data);
        } catch (error) {
            console.error("Failed to fetch snapshots", error);
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchSnapshots();
    }, [signalId]);

    const handleCreateSnapshot = async (e) => {
        e.preventDefault();
        if (!message.trim()) return;

        try {
            const response = await api.post('/versions/', {
                message: message,
                signal_id: parseInt(signalId)
            });
            setSnapshots([response.data, ...snapshots]);
            setMessage('');
            setIsCreating(false);
        } catch (error) {
            console.error("Failed to create snapshot", error);
        }
    };

    return (
        <div className="h-full flex flex-col bg-gray-950">
            {/* Header */}
            <div className="p-4 border-b border-gray-800 flex justify-between items-center">
                <h2 className="font-bold text-white">Version History</h2>
                <button
                    onClick={() => setIsCreating(!isCreating)}
                    className="flex items-center gap-2 px-3 py-1.5 bg-blue-600 text-white text-sm font-medium rounded-lg hover:bg-blue-500 transition-colors"
                >
                    <Plus size={16} />
                    Snapshot
                </button>
            </div>

            {/* Create Snapshot Form */}
            {isCreating && (
                <div className="p-4 bg-gray-900 border-b border-gray-800 animate-in slide-in-from-top">
                    <form onSubmit={handleCreateSnapshot} className="flex gap-2">
                        <input
                            type="text"
                            value={message}
                            onChange={(e) => setMessage(e.target.value)}
                            placeholder="Commit message (e.g., 'Initial prototype')"
                            className="flex-1 bg-gray-800 border border-gray-700 rounded-lg px-4 py-2 text-white focus:ring-2 focus:ring-blue-500 focus:outline-none"
                            autoFocus
                        />
                        <button
                            type="submit"
                            className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-500"
                        >
                            Commit
                        </button>
                        <button
                            type="button"
                            onClick={() => setIsCreating(false)}
                            className="px-4 py-2 text-gray-400 hover:text-white"
                        >
                            Cancel
                        </button>
                    </form>
                </div>
            )}

            {/* Timeline */}
            <div className="flex-1 overflow-y-auto p-8">
                {loading ? (
                    <div className="text-center text-gray-600">Loading history...</div>
                ) : snapshots.length === 0 ? (
                    <div className="text-center text-gray-600">
                        <History size={48} className="mx-auto mb-4 opacity-20" />
                        <p>No snapshots yet.</p>
                        <p className="text-sm">Create a snapshot to track progress.</p>
                    </div>
                ) : (
                    <div className="relative border-l-2 border-gray-800 ml-4 space-y-8">
                        {snapshots.map((snapshot, idx) => (
                            <div key={snapshot.id} className="relative pl-8">
                                {/* Timeline Node */}
                                <div className="absolute -left-[9px] top-0 w-4 h-4 rounded-full bg-gray-950 border-2 border-blue-500 flex items-center justify-center">
                                    <div className="w-1.5 h-1.5 rounded-full bg-blue-500" />
                                </div>

                                {/* Content */}
                                <div className="bg-gray-900 border border-gray-800 rounded-xl p-4 hover:border-gray-700 transition-colors">
                                    <div className="flex justify-between items-start mb-2">
                                        <div className="font-medium text-white flex items-center gap-2">
                                            <GitCommit size={16} className="text-blue-400" />
                                            {snapshot.message}
                                        </div>
                                        <span className="text-xs text-gray-500 font-mono bg-gray-950 px-2 py-1 rounded">
                                            #{snapshot.id.toString().padStart(4, '0')}
                                        </span>
                                    </div>

                                    <div className="flex items-center gap-4 text-xs text-gray-500 mt-2">
                                        <div className="flex items-center gap-1">
                                            <div className="w-4 h-4 rounded-full bg-gradient-to-br from-blue-500 to-purple-500 flex items-center justify-center text-[8px] text-white font-bold">
                                                {snapshot.user_name.charAt(0)}
                                            </div>
                                            {snapshot.user_name}
                                        </div>
                                        <div className="flex items-center gap-1">
                                            <Clock size={12} />
                                            {new Date(snapshot.created_at).toLocaleString()}
                                        </div>
                                        {snapshot.asset_name && (
                                            <div className="text-blue-400">
                                                Linked to: {snapshot.asset_name}
                                            </div>
                                        )}
                                    </div>
                                </div>
                            </div>
                        ))}
                    </div>
                )}
            </div>
        </div>
    );
};

export default VersionsModule;
