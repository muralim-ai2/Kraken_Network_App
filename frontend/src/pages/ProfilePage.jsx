import React, { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';
import api from '../services/api';
import { useNavigate } from 'react-router-dom';

const ProfilePage = () => {
    const { user } = useAuth();
    const navigate = useNavigate();
    const [loading, setLoading] = useState(true);
    const [saving, setSaving] = useState(false);
    const [importing, setImporting] = useState(false);
    const [formData, setFormData] = useState({
        headline: '',
        bio: '',
        occupation: '',
        organization: '',
        usp: '',
        looking_for: '',
        expertise: '',
        location_label: '',
        linkedin_url: '',
        is_location_shared: false
    });
    const [importUrl, setImportUrl] = useState('');

    useEffect(() => {
        fetchProfile();
    }, []);

    const fetchProfile = async () => {
        try {
            const response = await api.get('/profile');
            const profile = response.data.profile;
            if (profile) {
                setFormData({
                    headline: profile.headline || '',
                    bio: profile.bio || '',
                    occupation: profile.occupation || '',
                    organization: profile.organization || '',
                    usp: profile.usp || '',
                    looking_for: profile.looking_for || '',
                    expertise: profile.expertise || '',
                    location_label: profile.location_label || '',
                    linkedin_url: profile.linkedin_url || '',
                    is_location_shared: profile.is_location_shared || false
                });
            }
        } catch (error) {
            console.error("Failed to fetch profile", error);
        } finally {
            setLoading(false);
        }
    };

    const handleChange = (e) => {
        const { name, value, type, checked } = e.target;
        setFormData(prev => ({
            ...prev,
            [name]: type === 'checkbox' ? checked : value
        }));
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        setSaving(true);
        try {
            await api.put('/profile', formData);
            alert("Profile saved successfully!");
        } catch (error) {
            console.error("Failed to save profile", error);
            alert("Failed to save profile");
        } finally {
            setSaving(false);
        }
    };

    const handleImportFromUrl = async () => {
        if (!importUrl) return;
        setImporting(true);
        try {
            const response = await api.post('/profile/parse-url', { url: importUrl });
            const data = response.data;
            setFormData(prev => ({
                ...prev,
                headline: data.headline || prev.headline,
                bio: data.bio || prev.bio,
            }));
            alert("Imported details successfully! Review and save.");
        } catch (error) {
            console.error("Import failed", error);
            alert("Failed to import from URL. Please check the link.");
        } finally {
            setImporting(false);
        }
    };

    const toggleLocationSharing = () => {
        if (!formData.is_location_shared) {
            if ("geolocation" in navigator) {
                navigator.geolocation.getCurrentPosition(async (position) => {
                    try {
                        await api.post('/profile/location', {
                            lat: position.coords.latitude,
                            lng: position.coords.longitude
                        });
                        setFormData(prev => ({ ...prev, is_location_shared: true }));
                        alert("Location shared successfully!");
                    } catch (error) {
                        console.error("Failed to share location", error);
                    }
                }, (error) => {
                    console.error("Geolocation error", error);
                    alert("Could not get location. Permission denied?");
                });
            } else {
                alert("Geolocation is not supported by your browser.");
            }
        } else {
            // Turn off sharing
            setFormData(prev => ({ ...prev, is_location_shared: false }));
            // Ideally send API call to disable
        }
    };

    if (loading) return <div className="p-8 text-white">Loading profile...</div>;

    return (
        <div className="min-h-screen bg-gray-950 p-6 pt-20">
            <div className="max-w-4xl mx-auto">
                <h1 className="text-3xl font-bold text-white mb-8">Edit Profile</h1>

                {/* Import Section */}
                <div className="bg-gray-900 p-6 rounded-xl border border-gray-800 mb-8">
                    <h2 className="text-xl font-semibold text-white mb-4">Import from URL</h2>
                    <div className="flex gap-4">
                        <input
                            type="text"
                            value={importUrl}
                            onChange={(e) => setImportUrl(e.target.value)}
                            placeholder="Enter LinkedIn public URL or personal website..."
                            className="flex-1 bg-gray-950 border border-gray-700 rounded-lg px-4 py-2 text-white placeholder-gray-500 focus:outline-none focus:border-blue-500"
                        />
                        <button
                            onClick={handleImportFromUrl}
                            disabled={importing}
                            className="bg-blue-600 hover:bg-blue-500 text-white px-6 py-2 rounded-lg font-medium transition-colors disabled:opacity-50"
                        >
                            {importing ? 'Importing...' : 'Import'}
                        </button>
                    </div>
                </div>

                <form onSubmit={handleSubmit} className="bg-gray-900 p-6 rounded-xl border border-gray-800 grid grid-cols-1 md:grid-cols-2 gap-6">

                    <div className="space-y-4">
                        <h3 className="text-lg font-medium text-blue-400">Basic Info</h3>
                        <div>
                            <label className="block text-gray-400 text-sm mb-1">Headline</label>
                            <input name="headline" value={formData.headline} onChange={handleChange} className="w-full bg-gray-950 border border-gray-700 rounded-lg px-4 py-2 text-white" />
                        </div>
                        <div>
                            <label className="block text-gray-400 text-sm mb-1">Occupation</label>
                            <input name="occupation" value={formData.occupation} onChange={handleChange} className="w-full bg-gray-950 border border-gray-700 rounded-lg px-4 py-2 text-white" />
                        </div>
                        <div>
                            <label className="block text-gray-400 text-sm mb-1">Organization</label>
                            <input name="organization" value={formData.organization} onChange={handleChange} className="w-full bg-gray-950 border border-gray-700 rounded-lg px-4 py-2 text-white" />
                        </div>
                        <div>
                            <label className="block text-gray-400 text-sm mb-1">Location Label</label>
                            <input name="location_label" value={formData.location_label} onChange={handleChange} placeholder="e.g. San Francisco" className="w-full bg-gray-950 border border-gray-700 rounded-lg px-4 py-2 text-white" />
                        </div>
                        <div className="flex items-center gap-3 pt-2">
                            <label className="relative inline-flex items-center cursor-pointer">
                                <input type="checkbox" className="sr-only peer" checked={formData.is_location_shared} onChange={toggleLocationSharing} />
                                <div className="w-11 h-6 bg-gray-700 peer-focus:outline-none peer-focus:ring-2 peer-focus:ring-blue-800 rounded-full peer peer-checked:after:translate-x-full rtl:peer-checked:after:-translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:start-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-green-600"></div>
                                <span className="ms-3 text-sm font-medium text-gray-300">Share Live Location</span>
                            </label>
                        </div>
                    </div>

                    <div className="space-y-4">
                        <h3 className="text-lg font-medium text-purple-400">About You</h3>
                        <div>
                            <label className="block text-gray-400 text-sm mb-1">Bio</label>
                            <textarea name="bio" value={formData.bio} onChange={handleChange} rows="3" className="w-full bg-gray-950 border border-gray-700 rounded-lg px-4 py-2 text-white" />
                        </div>
                        <div>
                            <label className="block text-gray-400 text-sm mb-1">USP (Unique Selling Point)</label>
                            <textarea name="usp" value={formData.usp} onChange={handleChange} rows="2" className="w-full bg-gray-950 border border-gray-700 rounded-lg px-4 py-2 text-white" />
                        </div>
                        <div>
                            <label className="block text-gray-400 text-sm mb-1">Looking For</label>
                            <textarea name="looking_for" value={formData.looking_for} onChange={handleChange} rows="2" className="w-full bg-gray-950 border border-gray-700 rounded-lg px-4 py-2 text-white" />
                        </div>
                        <div>
                            <label className="block text-gray-400 text-sm mb-1">Areas of Expertise</label>
                            <textarea name="expertise" value={formData.expertise} onChange={handleChange} rows="2" className="w-full bg-gray-950 border border-gray-700 rounded-lg px-4 py-2 text-white" />
                        </div>
                    </div>

                    <div className="col-span-1 md:col-span-2 pt-4 flex justify-end">
                        <button
                            type="submit"
                            disabled={saving}
                            className="bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-500 hover:to-purple-500 text-white px-8 py-3 rounded-xl font-bold transition-all transform hover:scale-105"
                        >
                            {saving ? 'Saving...' : 'Save Profile'}
                        </button>
                    </div>
                </form>
            </div>
        </div>
    );
};

export default ProfilePage;
