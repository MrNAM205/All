// F13 Autonomous Agent Mode
// components/agent/AgentStatus.tsx

import React, { useState, useEffect } from 'react';

export function AgentStatus() {
  const [status, setStatus] = useState({ isRunning: false });
  const [error, setError] = useState<string | null>(null);

  const fetchStatus = async () => {
    try {
      const res = await fetch('http://localhost:3002/api/agent/status');
      if (!res.ok) {
        throw new Error('Failed to fetch agent status');
      }
      const data = await res.json();
      setStatus(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An unknown error occurred');
    }
  };

  useEffect(() => {
    const intervalId = setInterval(fetchStatus, 5000); // Poll every 5 seconds
    fetchStatus(); // Initial fetch
    return () => clearInterval(intervalId);
  }, []);

  const handleAction = async (action: 'start' | 'stop') => {
    try {
      setError(null);
      const res = await fetch(`http://localhost:3002/api/agent/${action}`, { method: 'POST' });
      if (!res.ok) {
        throw new Error(`Failed to ${action} agent`);
      }
      await fetchStatus(); // Refresh status immediately
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An unknown error occurred');
    }
  };

  return (
    <div className="bg-gray-800 p-4 rounded-lg">
      <h2 className="text-xl font-semibold mb-2 text-gray-300">Agent Status</h2>
      <div className="flex items-center space-x-2">
        <span className={`h-4 w-4 rounded-full ${status.isRunning ? 'bg-green-500' : 'bg-red-500'}`}></span>
        <span>{status.isRunning ? 'Running' : 'Stopped'}</span>
      </div>
      <div className="flex space-x-2 mt-4">
        <button
          onClick={() => handleAction('start')}
          disabled={status.isRunning}
          className="px-4 py-2 bg-blue-600 hover:bg-blue-700 disabled:bg-gray-500 rounded-md"
        >
          Start
        </button>
        <button
          onClick={() => handleAction('stop')}
          disabled={!status.isRunning}
          className="px-4 py-2 bg-red-600 hover:bg-red-700 disabled:bg-gray-500 rounded-md"
        >
          Stop
        </button>
      </div>
      {error && <p className="text-red-500 mt-2">{error}</p>}
    </div>
  );
}
