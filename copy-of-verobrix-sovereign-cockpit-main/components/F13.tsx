// F13 Autonomous Agent Mode
// components/F13.tsx

import React from 'react';
import { AgentStatus } from './agent/AgentStatus';
import { AutonomyControls } from './agent/AutonomyControls';

export function F13() {
  return (
    <div className="p-4 bg-gray-900 text-white min-h-screen">
      <header className="mb-4">
        <h1 className="text-2xl font-bold text-cyan-400">F13 - Autonomous Agent Mode</h1>
        <p className="text-sm text-gray-400">Resident, autonomous intelligence loop.</p>
      </header>
      
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="md:col-span-1 space-y-4">
          <AgentStatus />
          <AutonomyControls />
        </div>
        
        <div className="md:col-span-2 bg-gray-800 p-4 rounded-lg">
          <h2 className="text-xl font-semibold mb-2 text-gray-300">Mission Console</h2>
          {/* Mission console components will go here */}
          <p className="text-gray-500">Mission injection and history will be displayed here.</p>
        </div>
      </div>
    </div>
  );
}
