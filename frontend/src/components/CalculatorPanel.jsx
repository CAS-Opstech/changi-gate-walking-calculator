import ErrorMessage from './ErrorMessage.jsx';
import GateSelector from './GateSelector.jsx';
import ResultPanel from './ResultPanel.jsx';

export default function CalculatorPanel({
  gates,
  startGate,
  endGate,
  isLoadingGates,
  isCalculating,
  error,
  result,
  onStartChange,
  onEndChange,
  onCalculate,
  onReset,
}) {
  const isDisabled = isLoadingGates || isCalculating || gates.length === 0;

  return (
    <aside className="panel">
      <GateSelector
        id="startGate"
        label="Start Gate"
        value={startGate}
        gates={gates}
        disabled={isDisabled}
        onChange={onStartChange}
      />
      <GateSelector
        id="endGate"
        label="End Gate"
        value={endGate}
        gates={gates}
        disabled={isDisabled}
        onChange={onEndChange}
      />

      <button className="button primary" type="button" disabled={isDisabled} onClick={onCalculate}>
        {isCalculating ? 'Calculating...' : 'Calculate'}
      </button>
      <button className="button secondary" type="button" disabled={isLoadingGates} onClick={onReset}>
        Reset
      </button>

      <ErrorMessage message={error} />
      <ResultPanel result={result} />

      <div className="legend" aria-label="Map marker legend">
        <span className="legend-start">Start marker</span>
        <span className="legend-end">End marker</span>
      </div>
    </aside>
  );
}
