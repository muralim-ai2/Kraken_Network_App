import React, { useState, useEffect } from 'react';
import { useParams } from 'react-router-dom';
import { Plus, MoreHorizontal, ArrowRight, CheckCircle, Circle } from 'lucide-react';
import api from '../services/api';

const OrganizeModule = () => {
    const { signalId } = useParams();
    const [tasks, setTasks] = useState([]);
    const [loading, setLoading] = useState(true);
    const [newTaskTitle, setNewTaskTitle] = useState('');
    const [isAdding, setIsAdding] = useState(false);

    const columns = [
        { id: 'todo', title: 'To Do', color: 'bg-gray-800' },
        { id: 'in_progress', title: 'In Progress', color: 'bg-blue-900/20' },
        { id: 'review', title: 'Review', color: 'bg-purple-900/20' },
        { id: 'done', title: 'Done', color: 'bg-green-900/20' }
    ];

    const fetchTasks = async () => {
        try {
            const response = await api.get(`/tasks/${signalId}`);
            setTasks(response.data);
        } catch (error) {
            console.error("Failed to fetch tasks", error);
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchTasks();
    }, [signalId]);

    const handleCreateTask = async (e) => {
        e.preventDefault();
        if (!newTaskTitle.trim()) return;

        try {
            const response = await api.post('/tasks/', {
                title: newTaskTitle,
                signal_id: parseInt(signalId)
            });
            setTasks([...tasks, response.data]);
            setNewTaskTitle('');
            setIsAdding(false);
        } catch (error) {
            console.error("Failed to create task", error);
        }
    };

    const handleMoveTask = async (taskId, currentStatus) => {
        const statusOrder = ['todo', 'in_progress', 'review', 'done'];
        const currentIndex = statusOrder.indexOf(currentStatus);
        const nextStatus = statusOrder[currentIndex + 1];

        if (!nextStatus) return;

        try {
            // Optimistic update
            const updatedTasks = tasks.map(t =>
                t.id === taskId ? { ...t, status: nextStatus } : t
            );
            setTasks(updatedTasks);

            await api.put(`/tasks/${taskId}`, { status: nextStatus });
        } catch (error) {
            console.error("Failed to update task", error);
            fetchTasks(); // Revert on error
        }
    };

    return (
        <div className="h-full flex flex-col bg-gray-950">
            {/* Header */}
            <div className="p-4 border-b border-gray-800 flex justify-between items-center">
                <h2 className="font-bold text-white">Project Board</h2>
                <button
                    onClick={() => setIsAdding(!isAdding)}
                    className="flex items-center gap-2 px-3 py-1.5 bg-blue-600 text-white text-sm font-medium rounded-lg hover:bg-blue-500 transition-colors"
                >
                    <Plus size={16} />
                    New Task
                </button>
            </div>

            {/* Add Task Form */}
            {isAdding && (
                <div className="p-4 bg-gray-900 border-b border-gray-800 animate-in slide-in-from-top">
                    <form onSubmit={handleCreateTask} className="flex gap-2">
                        <input
                            type="text"
                            value={newTaskTitle}
                            onChange={(e) => setNewTaskTitle(e.target.value)}
                            placeholder="What needs to be done?"
                            className="flex-1 bg-gray-800 border border-gray-700 rounded-lg px-4 py-2 text-white focus:ring-2 focus:ring-blue-500 focus:outline-none"
                            autoFocus
                        />
                        <button
                            type="submit"
                            className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-500"
                        >
                            Add
                        </button>
                        <button
                            type="button"
                            onClick={() => setIsAdding(false)}
                            className="px-4 py-2 text-gray-400 hover:text-white"
                        >
                            Cancel
                        </button>
                    </form>
                </div>
            )}

            {/* Kanban Board */}
            <div className="flex-1 overflow-x-auto p-4">
                <div className="flex gap-4 h-full min-w-[1000px]">
                    {columns.map(col => (
                        <div key={col.id} className={`flex-1 flex flex-col rounded-xl border border-gray-800/50 ${col.color}`}>
                            {/* Column Header */}
                            <div className="p-3 border-b border-gray-800/30 flex justify-between items-center">
                                <h3 className="font-medium text-gray-200 text-sm">{col.title}</h3>
                                <span className="text-xs text-gray-500 bg-gray-900/50 px-2 py-0.5 rounded-full">
                                    {tasks.filter(t => t.status === col.id).length}
                                </span>
                            </div>

                            {/* Tasks List */}
                            <div className="flex-1 p-2 space-y-2 overflow-y-auto">
                                {tasks.filter(t => t.status === col.id).map(task => (
                                    <div key={task.id} className="bg-gray-900 border border-gray-800 p-3 rounded-lg hover:border-gray-700 transition-colors group shadow-sm">
                                        <div className="flex justify-between items-start mb-2">
                                            <p className="text-sm text-gray-200 font-medium leading-snug">{task.title}</p>
                                            <button className="text-gray-600 hover:text-gray-400 opacity-0 group-hover:opacity-100 transition-opacity">
                                                <MoreHorizontal size={14} />
                                            </button>
                                        </div>

                                        <div className="flex justify-between items-center mt-3">
                                            <div className="flex items-center gap-1 text-xs text-gray-500">
                                                <Circle size={10} className={col.id === 'done' ? 'text-green-500 fill-green-500' : 'text-gray-600'} />
                                                {new Date(task.created_at).toLocaleDateString()}
                                            </div>

                                            {col.id !== 'done' && (
                                                <button
                                                    onClick={() => handleMoveTask(task.id, col.id)}
                                                    className="p-1 text-gray-500 hover:text-blue-400 hover:bg-blue-900/20 rounded transition-colors"
                                                    title="Move to next stage"
                                                >
                                                    <ArrowRight size={14} />
                                                </button>
                                            )}
                                        </div>
                                    </div>
                                ))}
                            </div>
                        </div>
                    ))}
                </div>
            </div>
        </div>
    );
};

export default OrganizeModule;
