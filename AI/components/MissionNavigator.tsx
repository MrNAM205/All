import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { MissionPlaybook, ActiveRemedy } from '../types';
import { MISSION_PLAYBOOKS } from '../data/playbooks';
import { REMEDY_DEFINITIONS } from '../data/remedies';
import { useStore } from '../lib/store';

const MissionNavigator: React.FC = () => {
    const [selectedMission, setSelectedMission] = useState<MissionPlaybook | null>(MISSION_PLAYBOOKS[0]);
    const navigate = useNavigate();
    const addRemedy = useStore(state => state.addRemedy);

    const handleStartRemedy = (remedyDefinitionId: string) => {
        const remedyDef = REMEDY_DEFINITIONS.find(def => def.id === remedyDefinitionId);
        if (!remedyDef) {
            console.error("Remedy definition not found:", remedyDefinitionId);
            return;
        }

        const firstStep = remedyDef.steps.find(s => s.order === 1);
        if (!firstStep) {
            console.error("First step not found for remedy:", remedyDefinitionId);
            return;
        }

        const newRemedy: ActiveRemedy = {
            instanceId: crypto.randomUUID(),
            remedyDefinitionId: remedyDefinitionId,
            status: 'IN_PROGRESS',
            currentStepId: firstStep.id,
            history: [],
            startedAt: new Date().toISOString(),
            variables: {
                referenceNo: `REF-${Date.now()}`
            },
        };

        addRemedy(newRemedy);
        navigate(`/remedy/${newRemedy.instanceId}`);
    };

    return (
        <div className="flex h-full bg-slate-950 text-slate-200">
            {/* Mission List Sidebar */}
            <div className="w-80 border-r border-sovereign-800 bg-slate-900/50 p-6 flex flex-col">
                <h2 className="text-lg font-serif text-sovereign-400 mb-6 tracking-wide">Mission Playbooks</h2>
                <div className="space-y-4">
                    {MISSION_PLAYBOOKS.map(mission => (
                        <button
                            key={mission.id}
                            onClick={() => setSelectedMission(mission)}
                            className={`w-full text-left p-4 rounded-lg border transition-all ${selectedMission?.id === mission.id ? 'bg-sovereign-900/30 border-sovereign-600 text-sovereign-200 shadow-md' : 'bg-slate-900 border-slate-800 text-slate-400 hover:border-sovereign-700'}`}
                        >
                            <div className="font-bold text-sm mb-1">{mission.missionName}</div>
                            <div className="text-xs text-slate-500 line-clamp-2">{mission.objective}</div>
                            <div className="mt-2 text-[10px] uppercase tracking-wider text-slate-600 font-mono">{mission.tags.join(', ')}</div>
                        </button>
                    ))}
                </div>
            </div>

            {/* Main Content */}
            <div className="flex-1 p-8 overflow-y-auto bg-[radial-gradient(ellipse_at_top,_var(--tw-gradient-stops))] from-slate-900 via-slate-950 to-slate-950">
                {selectedMission ? (
                    <div className="max-w-4xl mx-auto">
                        <header className="mb-10 border-b border-sovereign-800/50 pb-6">
                            <div className="flex items-center justify-between mb-4">
                                <span className="px-3 py-1 text-xs font-mono rounded-full bg-sovereign-900/50 text-sovereign-400 border border-sovereign-800">
                                    {selectedMission.tags.join(' / ')} PROTOCOL
                                </span>
                                <span className="text-xs text-slate-500 font-mono">ID: {selectedMission.id}</span>
                            </div>
                            <h1 className="text-3xl font-serif text-sovereign-100 mb-3">{selectedMission.missionName}</h1>
                            <p className="text-slate-400 leading-relaxed">{selectedMission.objective}</p>
                        </header>

                        <div className="space-y-4">
                            <h3 className="text-sm font-bold text-slate-500 uppercase tracking-wider">Mission Steps</h3>
                            {selectedMission.steps.map((step, idx) => (
                                <div key={step.order} className="relative group">
                                    <div
                                        onClick={() => handleStartRemedy(step.remedyDefinitionId)}
                                        className="p-4 rounded-lg border bg-slate-900/80 backdrop-blur-sm transition-all duration-300 border-slate-800 hover:border-sovereign-700 hover:bg-sovereign-900/20 cursor-pointer"
                                    >
                                        <div className="flex items-center">
                                            <div className="mr-4 w-8 h-8 rounded-full border-2 flex items-center justify-center bg-slate-950 z-10 border-slate-700 text-slate-600">
                                                <span className="font-mono font-bold">{idx + 1}</span>
                                            </div>
                                            <div>
                                                <h4 className="font-bold text-sovereign-200">{step.title}</h4>
                                                <p className="text-xs text-slate-500 font-mono">Remedy: {step.remedyDefinitionId}</p>
                                            </div>
                                            <div className="ml-auto text-xs text-cyan-400 font-mono group-hover:underline">
                                                Launch &rarr;
                                            </div>
                                        </div>
                                    </div>
                                </div>
                            ))}
                        </div>
                    </div>
                ) : (
                    <div className="flex items-center justify-center h-full text-slate-600 font-mono uppercase tracking-widest">Select a Mission Playbook</div>
                )}
            </div>
        </div>
    );
};

export default MissionNavigator;
