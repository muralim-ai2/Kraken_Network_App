import React from 'react';
import { Link } from 'react-router-dom';
import { ArrowLeft } from 'lucide-react';
import AnalyticsDashboard from '../components/AnalyticsDashboard';

const AnalyticsPage = () => {
    return (
        <div className="min-h-screen bg-gray-950 text-white p-8">
            <header className="max-w-4xl mx-auto mb-8">
                <Link to="/" className="inline-flex items-center gap-2 text-gray-400 hover:text-white transition-colors mb-4">
                    <ArrowLeft size={20} />
                    Back to Feed
                </Link>
                <h1 className="text-3xl font-bold bg-gradient-to-r from-blue-400 to-purple-500 bg-clip-text text-transparent">
                    Network Analytics
                </h1>
                <p className="text-gray-500 mt-2">Real-time pulse of the Kraken network.</p>
            </header>

            <main className="max-w-4xl mx-auto">
                <AnalyticsDashboard />
            </main>
        </div>
    );
};

export default AnalyticsPage;
