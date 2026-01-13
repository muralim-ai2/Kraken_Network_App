import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { AuthProvider, useAuth } from './context/AuthContext';
import LoginPage from './pages/LoginPage';
import HomePage from './pages/HomePage';
import AnalyticsPage from './pages/AnalyticsPage';
import HistoryPage from './pages/HistoryPage';
import ProfilePage from './pages/ProfilePage';
import AgentPage from './pages/AgentPage';
import WorkspaceLayout from './layouts/WorkspaceLayout';
import ChatModule from './modules/ChatModule';
import OrganizeModule from './modules/OrganizeModule';
import StorageModule from './modules/StorageModule';
import VersionsModule from './modules/VersionsModule';
import ShowcaseModule from './modules/ShowcaseModule';

const ProtectedRoute = ({ children }) => {
    const { user, loading } = useAuth();
    if (loading) return <div className="min-h-screen bg-gray-950 flex items-center justify-center text-white">Loading...</div>;
    if (!user) return <Navigate to="/login" />;
    return children;
};

function App() {
    return (
        <AuthProvider>
            <Router>
                <Routes>
                    <Route path="/login" element={<LoginPage />} />
                    <Route
                        path="/"
                        element={
                            <ProtectedRoute>
                                <HomePage />
                            </ProtectedRoute>
                        }
                    />
                    <Route
                        path="/analytics"
                        element={
                            <ProtectedRoute>
                                <AnalyticsPage />
                            </ProtectedRoute>
                        }
                    />
                    <Route
                        path="/profile"
                        element={
                            <ProtectedRoute>
                                <ProfilePage />
                            </ProtectedRoute>
                        }
                    />
                    <Route
                        path="/agent"
                        element={
                            <ProtectedRoute>
                                <AgentPage />
                            </ProtectedRoute>
                        }
                    />
                    <Route
                        path="/history"
                        element={
                            <ProtectedRoute>
                                <HistoryPage />
                            </ProtectedRoute>
                        }
                    />
                    <Route
                        path="/workspace/:signalId"
                        element={
                            <ProtectedRoute>
                                <WorkspaceLayout />
                            </ProtectedRoute>
                        }
                    >
                        <Route index element={<Navigate to="chat" replace />} />
                        <Route path="chat" element={<ChatModule />} />
                        <Route path="organize" element={<OrganizeModule />} />
                        <Route path="storage" element={<StorageModule />} />
                        <Route path="versions" element={<VersionsModule />} />
                        <Route path="showcase" element={<ShowcaseModule />} />
                    </Route>
                </Routes>
            </Router>
        </AuthProvider>
    );
}

export default App;
