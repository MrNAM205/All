// F13 Autonomous Agent Mode
// components/agent/AutonomyControls.tsx

import React, { useState, useEffect } from 'react';

type AutonomyLevel = 0 | 1 | 2 | 3;

const levelDescriptions = {
  0: "Off",
  1: "Reactive",
  2: "Semi-autonomous",
  3: "Full Autonomy",
};

export function AutonomyControls() {
  const [level, setLevel] = useState<AutonomyLevel>(1);
  const [error, setError] = useState<string | null>(null);

  const fetchAutonomyLevel = async () => {
    try {
      const res = await fetch('http://localhost:3002/api/agent/autonomy');
      if (!res.ok) {
        throw new Error('Failed to fetch autonomy level');
      }
      const data = await res.json();
      setLevel(data.level);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An unknown error occurred');
    }
  };

  useEffect(() => {
    fetchAutonomyLevel();
  }, []);

  const handleLevelChange = async (newLevel: AutonomyLevel) => {
    try {
      setError(null);
      const res = await fetch('http://localhost:3002/api/agent/autonomy', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ level: newLevel }),
      });
      if (!res.ok) {
        throw new Error('Failed to set autonomy level');
      }
      setLevel(newLevel);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An unknown error occurred');
    }
  };

  return (
    <div className="bg-gray-800 p-4 rounded-lg">
      <h2 className="text-xl font-semibold mb-2 text-gray-300">Autonomy Controls</h2>
      <div className="space-y-2">
        <label htmlFor="autonomy-slider" className="block text-sm font-medium">
          Level: {level} ({levelDescriptions[level]})
        </label>
        <input
          id="autonomy-slider"
          type="range"
          min="0"
          max="3"
          value={level}
          onChange={(e) => handleLevelChange(parseInt(e.target.value, 10) as AutonomyLevel)}
          className="w-full h-2 bg-gray-700 rounded-lg appearance-none cursor-pointer"
        />
      </div>
      {error && <p className="text-red-500 mt-2">{error}</p>}
    </div>
  );
}
