import React, { useState, useEffect } from 'react';
import { useParams } from 'react-router-dom';
import { Rocket, Globe, ExternalLink, CheckCircle, Loader2 } from 'lucide-react';
import api from '../services/api';

const ShowcaseModule = () => {
    const { signalId } = useParams();
    const [deployments, setDeployments] = useState([]);
    const [loading, setLoading] = useState(true);
    const [isDeploying, setIsDeploying] = useState(false);

    const fetchDeployments = async () => {
        try {
            const response = await api.get(`/hosting/${signalId}`);
            setDeployments(response.data);
        } catch (error) {
            console.error("Failed to fetch deployments", error);
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchDeployments();
    }, [signalId]);

    const handleDeploy = async () => {
        setIsDeploying(true);
        try {
            const response = await api.post('/hosting/deploy', {
                signal_id: parseInt(signalId),
                version: 'latest'
            });
            setDeployments([response.data, ...deployments]);
        } catch (error) {
            console.error("Failed to deploy", error);
        } finally {
            setIsDeploying(false);
        }
    };

    return (
        <div className="h-full flex flex-col bg-gray-950">
            {/* Header */}
            <div className="p-4 border-b border-gray-800 flex justify-between items-center">
                <h2 className="font-bold text-white">App Hosting</h2>
                <button
                    onClick={handleDeploy}
                    disabled={isDeploying}
                    className="flex items-center gap-2 px-4 py-2 bg-green-600 text-white text-sm font-medium rounded-lg hover:bg-green-500 disabled:opacity-50 disabled:cursor-not-allowed transition-colors shadow-lg shadow-green-900/20"
                >
                    {isDeploying ? <Loader2 size={16} className="animate-spin" /> : <Rocket size={16} />}
                    {isDeploying ? 'Deploying...' : 'Deploy App'}
                </button>
            </div>

            {/* Content */}
            <div className="flex-1 overflow-y-auto p-8">
                {loading ? (
                    <div className="text-center text-gray-600">Loading deployments...</div>
                ) : deployments.length === 0 ? (
                    <div className="text-center text-gray-600 mt-10">
                        <Globe size={48} className="mx-auto mb-4 opacity-20" />
                        <p>No deployments yet.</p>
                        <p className="text-sm">Deploy your app to share it with the world.</p>
                    </div>
                ) : (
                    <div className="space-y-6">
                        {/* Latest Deployment (Hero) */}
                        {deployments[0] && (
                            <div className="bg-gradient-to-br from-gray-900 to-gray-800 border border-gray-700 rounded-2xl p-6 shadow-xl">
                                <div className="flex justify-between items-start mb-4">
                                    <div>
                                        <div className="flex items-center gap-2 mb-1">
                                            <span className="px-2 py-0.5 bg-green-900/30 text-green-400 text-xs font-bold rounded uppercase tracking-wider">
                                                Live
                                            </span>
                                            <span className="text-gray-400 text-xs">
                                                {new Date(deployments[0].created_at).toLocaleString()}
                                            </span>
                                        </div>
                                        <h3 className="text-xl font-bold text-white">Production Deployment</h3>
                                    </div>
                                    <a
                                        href={deployments[0].url}
                                        target="_blank"
                                        rel="noopener noreferrer"
                                        className="flex items-center gap-2 text-blue-400 hover:text-blue-300 transition-colors"
                                    >
                                        Visit Site <ExternalLink size={16} />
                                    </a>
                                </div>

                                <div className="bg-gray-950 rounded-lg p-4 font-mono text-sm text-gray-300 break-all border border-gray-800 flex justify-between items-center">
                                    {deployments[0].url}
                                    <button
                                        className="text-gray-500 hover:text-white transition-colors"
                                        onClick={() => navigator.clipboard.writeText(deployments[0].url)}
                                    >
                                        Copy
                                    </button>
                                </div>
                            </div>
                        )}

                        {/* History */}
                        {deployments.length > 1 && (
                            <div>
                                <h3 className="text-sm font-medium text-gray-400 mb-3 uppercase tracking-wider">Past Deploys</h3>
                                <div className="space-y-3">
                                    {deployments.slice(1).map(deploy => (
                                        <div key={deploy.id} className="bg-gray-900 border border-gray-800 p-4 rounded-xl flex justify-between items-center">
                                            <div className="flex items-center gap-3">
                                                <div className="p-2 bg-gray-800 rounded-lg text-gray-400">
                                                    <CheckCircle size={16} />
                                                </div>
                                                <div>
                                                    <div className="text-sm font-medium text-gray-200">
                                                        {deploy.version || 'v1.0'}
                                                    </div>
                                                    <div className="text-xs text-gray-500">
                                                        {new Date(deploy.created_at).toLocaleString()}
                                                    </div>
                                                </div>
                                            </div>
                                            <a
                                                href={deploy.url}
                                                target="_blank"
                                                rel="noopener noreferrer"
                                                className="text-xs text-gray-500 hover:text-white transition-colors"
                                            >
                                                View
                                            </a>
                                        </div>
                                    ))}
                                </div>
                            </div>
                        )}
                    </div>
                )}
            </div>
        </div>
    );
};

export default ShowcaseModule;
