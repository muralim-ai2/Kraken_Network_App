import React, { useState } from 'react';
import { X, Send } from 'lucide-react';
import api from '../../services/api';

const ContributionModal = ({ signal, onClose, onContribute }) => {
    const [content, setContent] = useState('');
    const [loading, setLoading] = useState(false);
    const [success, setSuccess] = useState(false);

    const handleSubmit = async (e) => {
        e.preventDefault();
        if (!content.trim()) return;

        setLoading(true);
        try {
            await api.post('/contributions/', {
                target_signal_id: signal.id,
                content: content
            });
            setSuccess(true);
            setTimeout(() => {
                if (onContribute) onContribute();
                onClose();
            }, 1500); // Show success state briefly before closing
        } catch (error) {
            console.error("Failed to contribute", error);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/80 backdrop-blur-sm">
            <div className="w-full max-w-lg bg-gray-900 rounded-xl border border-gray-800 shadow-2xl animate-in fade-in zoom-in duration-200">
                <div className="flex justify-between items-center p-4 border-b border-gray-800">
                    <h3 className="text-lg font-semibold text-white">Contribute to Signal</h3>
                    <button onClick={onClose} className="text-gray-400 hover:text-white transition-colors">
                        <X size={20} />
                    </button>
                </div>

                <div className="p-6">
                    <div className="mb-6 p-4 bg-gray-800/50 rounded-lg border border-gray-700/50">
                        <p className="text-sm text-gray-400 mb-1">Replying to:</p>
                        <p className="text-gray-200 italic">"{signal.content}"</p>
                    </div>

                    <form onSubmit={handleSubmit}>
                        <textarea
                            value={content}
                            onChange={(e) => setContent(e.target.value)}
                            placeholder="How can you help? Share a resource, insight, or connection..."
                            className="w-full h-32 bg-gray-950 border border-gray-700 rounded-lg p-3 text-white placeholder-gray-500 focus:outline-none focus:border-blue-500 transition-colors resize-none"
                            autoFocus
                        />

                        <div className="flex justify-end gap-3 mt-4">
                            <button
                                type="button"
                                onClick={onClose}
                                className="px-4 py-2 text-sm font-medium text-gray-400 hover:text-white transition-colors"
                            >
                                Cancel
                            </button>
                            <button
                                type="submit"
                                disabled={loading || !content.trim() || success}
                                className={`flex items-center gap-2 px-4 py-2 ${success ? 'bg-green-600' : 'bg-blue-600 hover:bg-blue-500'} text-white rounded-lg text-sm font-medium transition-colors disabled:opacity-50 disabled:cursor-not-allowed`}
                            >
                                {success ? (
                                    <>
                                        <span>✓ Contributed!</span>
                                    </>
                                ) : loading ? 'Sending...' : (
                                    <>
                                        <span>Send Contribution</span>
                                        <Send size={16} />
                                    </>
                                )}
                            </button>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    );
};

export default ContributionModal;
