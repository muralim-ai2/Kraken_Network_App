import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { MessageSquare, Send, CheckCircle, XCircle, Clock } from 'lucide-react';
import api from '../services/api';
import Toast from './Toast';

const Inbox = () => {
    const [activeTab, setActiveTab] = useState('received'); // received | sent
    const [items, setItems] = useState([]);
    const [loading, setLoading] = useState(true);
    const [toast, setToast] = useState(null);
    const navigate = useNavigate();

    const fetchInbox = async () => {
        setLoading(true);
        try {
            const endpoint = activeTab === 'received' ? '/contributions/incoming' : '/contributions/sent';
            const response = await api.get(endpoint);
            setItems(response.data);
        } catch (error) {
            console.error("Failed to fetch inbox", error);
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchInbox();
    }, [activeTab]);

    const handleRespond = async (id, status) => {
        try {
            await api.post(`/contributions/${id}/respond`, {
                status: status,
                response_content: status === 'accepted' ? "Let's chat!" : null
            });
            setToast({ message: `Contribution ${status}`, type: 'success' });
            fetchInbox(); // Refresh list
        } catch (error) {
            console.error("Failed to respond", error);
            setToast({ message: "Failed to update status", type: 'error' });
        }
    };

    const getStatusBadge = (status) => {
        switch (status) {
            case 'accepted':
                return <span className="flex items-center gap-1 text-xs text-green-400 bg-green-900/30 px-2 py-1 rounded-full"><CheckCircle size={12} /> Accepted</span>;
            case 'rejected':
                return <span className="flex items-center gap-1 text-xs text-red-400 bg-red-900/30 px-2 py-1 rounded-full"><XCircle size={12} /> Rejected</span>;
            default:
                return <span className="flex items-center gap-1 text-xs text-yellow-400 bg-yellow-900/30 px-2 py-1 rounded-full"><Clock size={12} /> Pending</span>;
        }
    };

    return (
        <div className="mb-8 animate-in slide-in-from-top duration-500">
            {toast && <Toast message={toast.message} type={toast.type} onClose={() => setToast(null)} />}

            <div className="flex items-center justify-between mb-4">
                <div className="flex items-center gap-2 text-blue-400">
                    <MessageSquare size={20} />
                    <h2 className="font-medium">Contributions</h2>
                </div>

                <div className="flex bg-gray-900 rounded-lg p-1 border border-gray-800">
                    <button
                        onClick={() => setActiveTab('received')}
                        className={`px-3 py-1 text-xs font-medium rounded-md transition-colors ${activeTab === 'received' ? 'bg-gray-800 text-white shadow-sm' : 'text-gray-400 hover:text-gray-300'}`}
                    >
                        Received
                    </button>
                    <button
                        onClick={() => setActiveTab('sent')}
                        className={`px-3 py-1 text-xs font-medium rounded-md transition-colors ${activeTab === 'sent' ? 'bg-gray-800 text-white shadow-sm' : 'text-gray-400 hover:text-gray-300'}`}
                    >
                        Sent
                    </button>
                </div>
            </div>

            {loading ? (
                <div className="text-center text-gray-600 py-8 text-sm">Loading...</div>
            ) : items.length === 0 ? (
                <div className="text-center text-gray-600 py-8 text-sm bg-gray-900/30 rounded-lg border border-gray-800 border-dashed">
                    No {activeTab} contributions yet.
                </div>
            ) : (
                <div className="grid gap-3">
                    {items.map(item => (
                        <div key={item.id} className="bg-gray-900/50 border border-gray-800 rounded-lg p-4 hover:border-gray-700 transition-colors group">
                            <div className="flex justify-between items-start mb-2">
                                <div className="flex items-center gap-2">
                                    <span className="text-sm font-medium text-blue-300">
                                        {activeTab === 'received' ? item.from_user : `To: ${item.to_user}`}
                                    </span>
                                    {getStatusBadge(item.status)}
                                </div>
                                <span className="text-xs text-gray-500">
                                    {new Date(item.created_at).toLocaleDateString()}
                                </span>
                            </div>

                            <p className="text-gray-300 text-sm mb-3">"{item.content}"</p>

                            <div className="flex justify-between items-end">
                                <div className="text-xs text-gray-500 border-l-2 border-gray-700 pl-3 max-w-[70%] truncate">
                                    On: {item.signal_content}
                                </div>

                                {/* Actions for Received Tab */}
                                {activeTab === 'received' && item.status === 'pending' && (
                                    <div className="flex gap-2 opacity-0 group-hover:opacity-100 transition-opacity">
                                        <button
                                            onClick={() => handleRespond(item.id, 'rejected')}
                                            className="p-1.5 text-gray-400 hover:text-red-400 hover:bg-red-900/20 rounded transition-colors"
                                            title="Ignore"
                                        >
                                            <XCircle size={16} />
                                        </button>
                                        <button
                                            onClick={() => handleRespond(item.id, 'accepted')}
                                            className="flex items-center gap-1.5 px-3 py-1.5 bg-blue-600 hover:bg-blue-500 text-white text-xs font-medium rounded transition-colors"
                                        >
                                            <CheckCircle size={14} />
                                            Accept & Chat
                                        </button>
                                    </div>
                                )}

                                {activeTab === 'received' && item.status === 'accepted' && (
                                    <button
                                        onClick={() => navigate(`/workspace/${item.signal_id}`)}
                                        className="flex items-center gap-1.5 px-3 py-1.5 bg-green-600 hover:bg-green-500 text-white text-xs font-medium rounded transition-colors"
                                    >
                                        <MessageSquare size={14} />
                                        Enter Workspace
                                    </button>
                                )}

                                {/* Actions for Sent Tab */}
                                {activeTab === 'sent' && item.status === 'accepted' && (
                                    <button
                                        onClick={() => navigate(`/workspace/${item.signal_id}`)}
                                        className="flex items-center gap-1.5 px-3 py-1.5 bg-green-600 hover:bg-green-500 text-white text-xs font-medium rounded transition-colors"
                                    >
                                        <MessageSquare size={14} />
                                        Enter Workspace
                                    </button>
                                )}
                            </div>
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
};

export default Inbox;
