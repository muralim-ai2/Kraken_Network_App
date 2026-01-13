import React, { useState } from 'react';
import api from '../../services/api';
import { Send } from 'lucide-react';

const SignalInput = ({ onSignalCreated }) => {
    const [content, setContent] = useState('');
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);

    const handleSubmit = async (e) => {
        e.preventDefault();
        if (!content.trim()) return;

        setLoading(true);
        setError(null);

        try {
            const response = await api.post('/signals/', {
                content: content,
                signal_type: 'core'
            });
            setContent('');
            if (onSignalCreated) {
                onSignalCreated(response.data);
            }
        } catch (err) {
            console.error("Failed to create signal", err);
            setError("Failed to broadcast signal. Please try again.");
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="w-full max-w-2xl mx-auto mb-8">
            <form onSubmit={handleSubmit} className="relative">
                <div className="relative group">
                    <div className="absolute -inset-0.5 bg-gradient-to-r from-blue-500 to-purple-600 rounded-xl opacity-30 group-hover:opacity-50 transition duration-200 blur"></div>
                    <div className="relative bg-gray-900 rounded-xl p-4 border border-gray-800">
                        <textarea
                            value={content}
                            onChange={(e) => setContent(e.target.value)}
                            placeholder="What are you working on? (e.g., 'Building a semantic search engine for legal docs')"
                            className="w-full bg-transparent text-white placeholder-gray-500 focus:outline-none resize-none min-h-[80px]"
                            disabled={loading}
                        />
                        <div className="flex justify-between items-center mt-2 border-t border-gray-800 pt-2">
                            <span className="text-xs text-gray-500">
                                {content.length}/280
                            </span>
                            <button
                                type="submit"
                                disabled={loading || !content.trim()}
                                className={`flex items-center gap-2 px-4 py-2 rounded-lg text-sm font-medium transition-all duration-200
                  ${loading || !content.trim()
                                        ? 'bg-gray-800 text-gray-500 cursor-not-allowed'
                                        : 'bg-blue-600 hover:bg-blue-500 text-white shadow-lg shadow-blue-500/20'
                                    }`}
                            >
                                {loading ? 'Broadcasting...' : (
                                    <>
                                        <span>Broadcast Signal</span>
                                        <Send size={16} />
                                    </>
                                )}
                            </button>
                        </div>
                    </div>
                </div>
                {error && (
                    <p className="text-red-400 text-sm mt-2 ml-1">{error}</p>
                )}
            </form>
        </div>
    );
};

export default SignalInput;
