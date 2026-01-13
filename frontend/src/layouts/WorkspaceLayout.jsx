import React from 'react';
import { Outlet, NavLink, useParams, Link } from 'react-router-dom';
import { MessageSquare, Trello, Database, History, Globe, ArrowLeft, Settings } from 'lucide-react';

const WorkspaceLayout = () => {
    const { signalId } = useParams();

    const navItems = [
        { id: 'chat', label: 'Chat', icon: MessageSquare, path: 'chat' },
        { id: 'organize', label: 'Organize', icon: Trello, path: 'organize' },
        { id: 'storage', label: 'Storage', icon: Database, path: 'storage' },
        { id: 'versions', label: 'Versions', icon: History, path: 'versions' },
        { id: 'showcase', label: 'Showcase', icon: Globe, path: 'showcase' },
    ];

    return (
        <div className="flex h-screen bg-gray-950 text-white overflow-hidden">
            {/* Sidebar */}
            <aside className="w-64 bg-gray-900 border-r border-gray-800 flex flex-col">
                {/* Header */}
                <div className="p-4 border-b border-gray-800 flex items-center gap-3">
                    <Link to="/" className="text-gray-400 hover:text-white transition-colors">
                        <ArrowLeft size={20} />
                    </Link>
                    <div>
                        <h1 className="font-bold text-sm text-gray-200">Workspace</h1>
                        <p className="text-xs text-gray-500 truncate w-40">Signal #{signalId}</p>
                    </div>
                </div>

                {/* Navigation */}
                <nav className="flex-1 p-4 space-y-1">
                    {navItems.map((item) => (
                        <NavLink
                            key={item.id}
                            to={item.path}
                            className={({ isActive }) =>
                                `flex items-center gap-3 px-3 py-2 rounded-lg text-sm font-medium transition-colors ${isActive
                                    ? 'bg-blue-600/10 text-blue-400'
                                    : 'text-gray-400 hover:bg-gray-800 hover:text-gray-200'
                                }`
                            }
                        >
                            <item.icon size={18} />
                            {item.label}
                        </NavLink>
                    ))}
                </nav>

                {/* Footer */}
                <div className="p-4 border-t border-gray-800">
                    <button className="flex items-center gap-3 px-3 py-2 w-full rounded-lg text-sm font-medium text-gray-400 hover:bg-gray-800 hover:text-gray-200 transition-colors">
                        <Settings size={18} />
                        Settings
                    </button>
                </div>
            </aside>

            {/* Main Content */}
            <main className="flex-1 overflow-auto bg-gray-950 relative">
                <Outlet />
            </main>
        </div>
    );
};

export default WorkspaceLayout;
