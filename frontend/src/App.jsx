import React, { useEffect, useState } from 'react';
import Dashboard from './components/Dashboard';
import IncidentView from './components/IncidentView';
import { Activity, LogOut } from 'lucide-react';
import { clearAuthToken, getAuthToken, setAuthToken } from './api';

function App() {
  const [currentView, setCurrentView] = useState('dashboard');
  const [selectedIncidentId, setSelectedIncidentId] = useState(null);
  const [authToken, setAuthTokenState] = useState(getAuthToken);
  const [tokenInput, setTokenInput] = useState('');
  const [authError, setAuthError] = useState('');

  useEffect(() => {
    const handleUnauthorized = () => {
      clearAuthToken();
      setAuthTokenState(null);
      setTokenInput('');
      setAuthError('The token was rejected. Check it and try again.');
    };
    window.addEventListener('signalfusion:unauthorized', handleUnauthorized);
    return () => window.removeEventListener('signalfusion:unauthorized', handleUnauthorized);
  }, []);

  const handleSignIn = (event) => {
    event.preventDefault();
    const token = tokenInput.trim();
    if (!token) {
      setAuthError('Enter the API token printed by the backend startup process.');
      return;
    }
    setAuthToken(token);
    setAuthTokenState(token);
    setAuthError('');
  };

  const handleSignOut = () => {
    clearAuthToken();
    setAuthTokenState(null);
    setTokenInput('');
  };

  const navigateToIncident = (id) => {
    setSelectedIncidentId(id);
    setCurrentView('incident');
  };

  const navigateToDashboard = () => {
    setSelectedIncidentId(null);
    setCurrentView('dashboard');
  };

  return (
    <div className="min-h-screen bg-slate-900 text-slate-50 flex flex-col">
      <header className="bg-slate-800 border-b border-slate-700 p-4 flex items-center justify-between">
        <div className="flex items-center gap-2 cursor-pointer" onClick={navigateToDashboard}>
          <Activity className="text-blue-500 w-6 h-6" />
          <h1 className="text-xl font-bold tracking-wider">SIGNALFUSION <span className="text-sm font-normal text-slate-400">SOC</span></h1>
        </div>
        {authToken && (
          <button onClick={handleSignOut} className="flex items-center gap-2 text-sm text-slate-400 hover:text-white">
            <LogOut className="w-4 h-4" /> Sign out
          </button>
        )}
      </header>
      
      <main className="flex-1 p-6 max-w-7xl mx-auto w-full">
        {!authToken ? (
          <form onSubmit={handleSignIn} className="max-w-md mx-auto mt-16 space-y-4 rounded-lg border border-slate-700 bg-slate-800 p-6">
            <h2 className="text-xl font-semibold">Sign in to SignalFusion</h2>
            <p className="text-sm text-slate-400">Enter the API token configured for the backend.</p>
            <label className="block text-sm text-slate-300" htmlFor="api-token">API token</label>
            <input
              id="api-token"
              type="password"
              autoComplete="current-password"
              value={tokenInput}
              onChange={(event) => setTokenInput(event.target.value)}
              className="w-full rounded border border-slate-600 bg-slate-900 px-3 py-2 text-white"
            />
            {authError && <p role="alert" className="text-sm text-red-400">{authError}</p>}
            <button type="submit" className="rounded bg-blue-600 px-4 py-2 text-sm font-medium hover:bg-blue-700">
              Sign in
            </button>
          </form>
        ) : currentView === 'dashboard' ? (
          <Dashboard onSelectIncident={navigateToIncident} />
        ) : (
          <IncidentView 
            incidentId={selectedIncidentId} 
            onBack={navigateToDashboard} 
          />
        )}
      </main>
    </div>
  );
}

export default App;
