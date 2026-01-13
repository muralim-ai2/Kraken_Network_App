import React, { useState, useEffect, useRef } from 'react';
import { useParams } from 'react-router-dom';
import { Upload, File, Database, Box, Folder, MoreVertical } from 'lucide-react';
import api from '../services/api';

const StorageModule = () => {
    const { signalId } = useParams();
    const [assets, setAssets] = useState([]);
    const [loading, setLoading] = useState(true);
    const [activeTab, setActiveTab] = useState('all');
    const fileInputRef = useRef(null);

    const fetchAssets = async () => {
        try {
            const response = await api.get(`/storage/${signalId}`);
            setAssets(response.data);
        } catch (error) {
            console.error("Failed to fetch assets", error);
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchAssets();
    }, [signalId]);

    const handleFileUpload = async (e) => {
        const file = e.target.files[0];
        if (!file) return;

        const formData = new FormData();
        formData.append('file', file);

        try {
            const response = await api.post(`/storage/${signalId}/upload`, formData, {
                headers: {
                    'Content-Type': 'multipart/form-data',
                },
            });
            setAssets([...assets, response.data]);
        } catch (error) {
            console.error("Failed to upload file", error);
        }
    };

    const handleCreateTable = async () => {
        const tableName = prompt("Enter table name:");
        if (!tableName) return;

        try {
            const response = await api.post(`/storage/${signalId}/create_table`, null, {
                params: { table_name: tableName }
            });
            setAssets([...assets, response.data]);
        } catch (error) {
            console.error("Failed to create table", error);
        }
    };

    const filteredAssets = activeTab === 'all'
        ? assets
        : assets.filter(a => a.type === activeTab);

    const getIcon = (type) => {
        switch (type) {
            case 'database': return <Database size={20} className="text-purple-400" />;
            case 'model': return <Box size={20} className="text-orange-400" />;
            default: return <File size={20} className="text-blue-400" />;
        }
    };

    return (
        <div className="h-full flex flex-col bg-gray-950">
            {/* Header */}
            <div className="p-4 border-b border-gray-800 flex justify-between items-center">
                <h2 className="font-bold text-white">Resources & Storage</h2>
                <div className="flex gap-2">
                    <button
                        onClick={handleCreateTable}
                        className="flex items-center gap-2 px-3 py-1.5 bg-gray-800 text-gray-300 text-sm font-medium rounded-lg hover:bg-gray-700 transition-colors"
                    >
                        <Database size={16} />
                        New Table
                    </button>
                    <button
                        onClick={() => fileInputRef.current?.click()}
                        className="flex items-center gap-2 px-3 py-1.5 bg-blue-600 text-white text-sm font-medium rounded-lg hover:bg-blue-500 transition-colors"
                    >
                        <Upload size={16} />
                        Upload File
                    </button>
                    <input
                        type="file"
                        ref={fileInputRef}
                        onChange={handleFileUpload}
                        className="hidden"
                    />
                </div>
            </div>

            {/* Tabs */}
            <div className="px-4 pt-4 border-b border-gray-800 flex gap-6">
                {['all', 'file', 'database', 'model'].map(tab => (
                    <button
                        key={tab}
                        onClick={() => setActiveTab(tab)}
                        className={`pb-3 text-sm font-medium capitalize transition-colors relative ${activeTab === tab ? 'text-blue-400' : 'text-gray-400 hover:text-gray-200'
                            }`}
                    >
                        {tab}
                        {activeTab === tab && (
                            <div className="absolute bottom-0 left-0 w-full h-0.5 bg-blue-400 rounded-t-full" />
                        )}
                    </button>
                ))}
            </div>

            {/* Assets List */}
            <div className="flex-1 overflow-y-auto p-4">
                {loading ? (
                    <div className="text-center text-gray-600 mt-10">Loading assets...</div>
                ) : filteredAssets.length === 0 ? (
                    <div className="text-center text-gray-600 mt-10">
                        <Folder size={48} className="mx-auto mb-4 opacity-20" />
                        <p>No resources found.</p>
                        <p className="text-sm">Upload files or create tables to get started.</p>
                    </div>
                ) : (
                    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                        {filteredAssets.map(asset => (
                            <div key={asset.id} className="bg-gray-900 border border-gray-800 p-4 rounded-xl hover:border-gray-700 transition-colors group">
                                <div className="flex justify-between items-start mb-3">
                                    <div className="p-2 bg-gray-800 rounded-lg">
                                        {getIcon(asset.type)}
                                    </div>
                                    <button className="text-gray-600 hover:text-gray-400 opacity-0 group-hover:opacity-100 transition-opacity">
                                        <MoreVertical size={16} />
                                    </button>
                                </div>
                                <h3 className="font-medium text-gray-200 truncate mb-1" title={asset.name}>{asset.name}</h3>
                                <div className="flex justify-between items-center text-xs text-gray-500">
                                    <span className="capitalize">{asset.type}</span>
                                    <span>{new Date(asset.created_at).toLocaleDateString()}</span>
                                </div>
                            </div>
                        ))}
                    </div>
                )}
            </div>
        </div>
    );
};

export default StorageModule;
