import React, { useState, useEffect } from 'react';
import { Users, ChevronDown, Check } from 'lucide-react';
import { useAuth } from '../context/AuthContext';
import api from '../services/api';

const DevUserSwitcher = () => {
    const { user, login } = useAuth();
    const [users, setUsers] = useState([]);
    const [isOpen, setIsOpen] = useState(false);

    useEffect(() => {
        const fetchUsers = async () => {
            try {
                const response = await api.get('/auth/users');
                setUsers(response.data);
            } catch (error) {
                console.error("Failed to fetch users", error);
            }
        };
        fetchUsers();
    }, []);

    const handleSwitch = async (userId) => {
        await login(userId);
        setIsOpen(false);
        // Reload to refresh all data (e.g. feed, inbox) for the new user
        window.location.reload();
    };

    if (!user) return null;

    return (
        <div className="relative">
            <button
                onClick={() => setIsOpen(!isOpen)}
                className="flex items-center gap-2 px-3 py-1.5 bg-gray-800 hover:bg-gray-700 rounded-lg border border-gray-700 transition-colors text-sm"
            >
                <div className={`w-2 h-2 rounded-full bg-${user.avatar_color || 'blue'}-500`} />
                <span className="text-gray-300 max-w-[100px] truncate">{user.name}</span>
                <ChevronDown size={14} className="text-gray-500" />
            </button>

            {isOpen && (
                <div className="absolute right-0 top-full mt-2 w-56 bg-gray-900 border border-gray-800 rounded-xl shadow-xl z-50 overflow-hidden">
                    <div className="p-2 border-b border-gray-800 bg-gray-900/50">
                        <div className="flex items-center gap-2 text-xs font-medium text-gray-500 uppercase tracking-wider px-2">
                            <Users size={12} />
                            <span>Dev Mode: Switch User</span>
                        </div>
                    </div>
                    <div className="p-1">
                        {users.map(u => (
                            <button
                                key={u.id}
                                onClick={() => handleSwitch(u.id)}
                                className={`w-full flex items-center justify-between px-3 py-2 rounded-lg text-sm transition-colors ${u.id === user.id
                                        ? 'bg-blue-900/20 text-blue-400'
                                        : 'text-gray-400 hover:bg-gray-800 hover:text-gray-200'
                                    }`}
                            >
                                <div className="flex items-center gap-3">
                                    <div className={`w-2 h-2 rounded-full bg-${u.avatar_color || 'gray'}-500`} />
                                    <span>{u.name}</span>
                                </div>
                                {u.id === user.id && <Check size={14} />}
                            </button>
                        ))}
                    </div>
                </div>
            )}
        </div>
    );
};

export default DevUserSwitcher;
