import React, { useEffect } from 'react';
import { CheckCircle, XCircle, Info, AlertCircle } from 'lucide-react';

const Toast = ({ message, type = 'success', onClose, duration = 3000 }) => {
    useEffect(() => {
        const timer = setTimeout(() => {
            onClose();
        }, duration);

        return () => clearTimeout(timer);
    }, [duration, onClose]);

    const icons = {
        success: <CheckCircle size={20} className="text-green-400" />,
        error: <XCircle size={20} className="text-red-400" />,
        info: <Info size={20} className="text-blue-400" />,
        warning: <AlertCircle size={20} className="text-yellow-400" />
    };

    const colors = {
        success: 'bg-green-900/50 border-green-800',
        error: 'bg-red-900/50 border-red-800',
        info: 'bg-blue-900/50 border-blue-800',
        warning: 'bg-yellow-900/50 border-yellow-800'
    };

    return (
        <div className="fixed top-4 right-4 z-50 animate-in slide-in-from-top duration-300">
            <div className={`flex items-center gap-3 px-4 py-3 rounded-lg border ${colors[type]} shadow-lg backdrop-blur-sm`}>
                {icons[type]}
                <span className="text-sm text-white">{message}</span>
                <button
                    onClick={onClose}
                    className="ml-2 text-gray-400 hover:text-white transition-colors"
                >
                    <XCircle size={16} />
                </button>
            </div>
        </div>
    );
};

export default Toast;
