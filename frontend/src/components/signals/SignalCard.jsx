import React, { useEffect, useRef, useState } from 'react';
import { Radio, ArrowUpRight, MessageSquarePlus } from 'lucide-react';
import api from '../../services/api';
import ContributionModal from './ContributionModal';

const SignalCard = ({ signal }) => {
    const hasViewed = useRef(false);
    const [showModal, setShowModal] = useState(false);

    useEffect(() => {
        // Simple view tracking on mount
        if (!hasViewed.current) {
            api.post('/interactions/', {
                signal_id: signal.id,
                interaction_type: 'view'
            }).catch(err => console.error("Failed to track view", err));
            hasViewed.current = true;
        }
    }, [signal.id]);

    const handleConnect = () => {
        setShowModal(true);
        api.post('/interactions/', {
            signal_id: signal.id,
            interaction_type: 'click'
        }).catch(err => console.error("Failed to track click", err));
    };

    return (
        <>
            <div className="group relative bg-gray-900 rounded-xl p-6 border border-gray-800 hover:border-gray-700 transition-all duration-300 hover:shadow-xl hover:shadow-blue-900/10 animate-in">
                <div className="flex justify-between items-start mb-4">
                    <div className="flex items-center gap-3">
                        <div className="w-10 h-10 rounded-full bg-gradient-to-br from-gray-700 to-gray-800 flex items-center justify-center border border-gray-700">
                            <span className="text-sm font-medium text-gray-300">
                                {signal.author_name ? signal.author_name.charAt(0).toUpperCase() : '?'}
                            </span>
                        </div>
                        <div>
                            <h3 className="text-sm font-medium text-gray-200">
                                {signal.author_name || 'Anonymous'}
                            </h3>
                            <span className="text-xs text-gray-500">
                                {new Date(signal.created_at).toLocaleDateString()}
                            </span>
                        </div>
                    </div>
                    <div className="flex items-center gap-2">
                        <span className="px-2 py-1 rounded-full bg-gray-800 border border-gray-700 text-xs text-gray-400">
                            {signal.signal_type}
                        </span>
                    </div>
                </div>

                <p className="text-gray-300 mb-6 leading-relaxed">
                    {signal.content}
                </p>

                <div className="flex items-center justify-between pt-4 border-t border-gray-800">
                    <div className="flex items-center gap-4">
                        <button
                            onClick={handleConnect}
                            className="text-gray-500 hover:text-blue-400 transition-colors text-sm flex items-center gap-1"
                        >
                            <MessageSquarePlus size={16} />
                            <span>Contribute</span>
                        </button>
                    </div>
                    <button className="text-gray-500 hover:text-white transition-colors p-2 hover:bg-gray-800 rounded-lg">
                        <ArrowUpRight size={18} />
                    </button>
                </div>
            </div>

            {showModal && (
                <ContributionModal
                    signal={signal}
                    onClose={() => setShowModal(false)}
                    onContribute={() => {
                        // Optional: Show success toast
                        console.log("Contributed!");
                    }}
                />
            )}
        </>
    );
};

export default SignalCard;
