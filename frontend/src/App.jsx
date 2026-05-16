import { useEffect, useMemo, useState } from 'react';
import CalculatorPanel from './components/CalculatorPanel.jsx';
import MapView from './components/MapView.jsx';
import { calculateWalkingTime, getGates } from './services/api.js';

const DEFAULT_START_GATE = 'F33';
const DEFAULT_END_GATE = 'F35';

export default function App() {
  const [gates, setGates] = useState([]);
  const [gateToNode, setGateToNode] = useState({});
  const [startGate, setStartGate] = useState(DEFAULT_START_GATE);
  const [endGate, setEndGate] = useState(DEFAULT_END_GATE);
  const [result, setResult] = useState(null);
  const [error, setError] = useState('');
  const [isLoadingGates, setIsLoadingGates] = useState(true);
  const [isCalculating, setIsCalculating] = useState(false);

  useEffect(() => {
    let isMounted = true;

    async function loadGates() {
      try {
        const data = await getGates();
        if (!isMounted) return;

        setGates(data.gates || []);
        setGateToNode(data.gate_to_node || {});

        if (!data.gates?.includes(DEFAULT_START_GATE)) {
          setStartGate(data.gates?.[0] || '');
        }
        if (!data.gates?.includes(DEFAULT_END_GATE)) {
          setEndGate(data.gates?.[1] || data.gates?.[0] || '');
        }
      } catch (err) {
        if (isMounted) setError(err.message);
      } finally {
        if (isMounted) setIsLoadingGates(false);
      }
    }

    loadGates();

    return () => {
      isMounted = false;
    };
  }, []);

  const calculatedMarkers = useMemo(() => {
    if (!result) return { startGate: '', endGate: '' };
    return {
      startGate: result.start_gate,
      endGate: result.end_gate,
    };
  }, [result]);

  async function handleCalculate() {
    setError('');
    setResult(null);
    setIsCalculating(true);

    try {
      const data = await calculateWalkingTime(startGate, endGate);
      setResult(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setIsCalculating(false);
    }
  }

  function handleReset() {
    setStartGate(gates.includes(DEFAULT_START_GATE) ? DEFAULT_START_GATE : gates[0] || '');
    setEndGate(gates.includes(DEFAULT_END_GATE) ? DEFAULT_END_GATE : gates[1] || gates[0] || '');
    setResult(null);
    setError('');
  }

  return (
    <main className="app-shell">
      <header className="app-header">
        <h1>Changi Gate Walking Calculator</h1>
      </header>

      <div className="layout">
        <CalculatorPanel
          gates={gates}
          startGate={startGate}
          endGate={endGate}
          isLoadingGates={isLoadingGates}
          isCalculating={isCalculating}
          error={error}
          result={result}
          onStartChange={setStartGate}
          onEndChange={setEndGate}
          onCalculate={handleCalculate}
          onReset={handleReset}
        />
        <MapView
          startGate={calculatedMarkers.startGate}
          endGate={calculatedMarkers.endGate}
          gateToNode={gateToNode}
        />
      </div>
    </main>
  );
}
