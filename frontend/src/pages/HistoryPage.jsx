import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { ArrowLeft, Clock, Eye, MousePointer, MessageSquare } from 'lucide-react';
import api from '../services/api';

const HistoryPage = () => {
    const [history, setHistory] = useState([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const fetchHistory = async () => {
            try {
                const response = await api.get('/interactions/history');
                setHistory(response.data);
            } catch (error) {
                console.error("Failed to fetch history", error);
            } finally {
                setLoading(false);
            }
        };
        fetchHistory();
    }, []);

    const getIcon = (type) => {
        switch (type) {
            case 'view': return <Eye size={16} className="text-gray-400" />;
            case 'click': return <MousePointer size={16} className="text-blue-400" />;
            case 'contribute': return <MessageSquare size={16} className="text-green-400" />;
            default: return <Clock size={16} className="text-gray-400" />;
        }
    };

    return (
        <div className="min-h-screen bg-gray-950 text-white p-8">
            <header className="max-w-3xl mx-auto mb-8">
                <Link to="/" className="inline-flex items-center gap-2 text-gray-400 hover:text-white transition-colors mb-4">
                    <ArrowLeft size={20} />
                    Back to Feed
                </Link>
                <h1 className="text-3xl font-bold text-white">
                    Session History
                </h1>
                <p className="text-gray-500 mt-2">Your recent journey through the network.</p>
            </header>

            <main className="max-w-3xl mx-auto">
                {loading ? (
                    <div className="text-center text-gray-500 py-12">Loading history...</div>
                ) : history.length === 0 ? (
                    <div className="text-center text-gray-500 py-12 bg-gray-900 rounded-xl border border-gray-800">
                        No interactions recorded yet. Start exploring!
                    </div>
                ) : (
                    <div className="space-y-4">
                        {history.map((item) => (
                            <div key={item.id} className="flex items-start gap-4 p-4 bg-gray-900/50 border border-gray-800 rounded-xl hover:bg-gray-900 transition-colors">
                                <div className="mt-1 p-2 bg-gray-800 rounded-lg">
                                    {getIcon(item.type)}
                                </div>
                                <div className="flex-1">
                                    <div className="flex justify-between items-start">
                                        <span className="text-sm font-medium text-blue-300 capitalize">
                                            {item.type}
                                        </span>
                                        <span className="text-xs text-gray-500">
                                            {new Date(item.created_at).toLocaleString()}
                                        </span>
                                    </div>
                                    <p className="text-gray-300 mt-1">
                                        "{item.signal_content}"
                                    </p>
                                    <p className="text-xs text-gray-500 mt-2">
                                        By {item.signal_author}
                                    </p>
                                </div>
                            </div>
                        ))}
                    </div>
                )}
            </main>
        </div>
    );
};

export default HistoryPage;
