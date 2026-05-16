import changiMap from '../assets/changi-map.png';
import { gateMarkerPositions, labelOffsets, nodePositions } from '../data/mapPositions.js';

const VIEWBOX_WIDTH = 2048;
const VIEWBOX_HEIGHT = 1204;

function clamp(value, min, max) {
  return Math.max(min, Math.min(max, value));
}

function getGatePoint(gate, gateToNode) {
  if (!gate) return null;
  return gateMarkerPositions[gate] || nodePositions[gateToNode[gate]] || null;
}

function getLabelPoint(gate, x, y) {
  const offset = labelOffsets[gate] || [18, -14];
  return [clamp(x + offset[0], 28, 1980), clamp(y + offset[1], 36, 1172)];
}

function Marker({ gate, type, gateToNode }) {
  const point = getGatePoint(gate, gateToNode);
  if (!point) return null;

  const [x, y] = point;
  const [labelX, labelY] = getLabelPoint(gate, x, y);

  return (
    <g>
      <circle className={`marker-pulse marker-pulse-${type}`} cx={x} cy={y} r="28" />
      <circle className={`marker-dot marker-dot-${type}`} cx={x} cy={y} r="15" />
      <text className="marker-label" x={labelX} y={labelY}>
        {gate}
      </text>
    </g>
  );
}

export default function MapView({ startGate, endGate, gateToNode }) {
  const hasMarkers = Boolean(startGate && endGate);
  const sameGate = hasMarkers && startGate === endGate;

  return (
    <section className="map-panel" aria-label="Changi airport gate map">
      <div className="map-shell">
        <div className="map-stage">
          <img src={changiMap} alt="Changi airport gate map" />
          <svg viewBox={`0 0 ${VIEWBOX_WIDTH} ${VIEWBOX_HEIGHT}`} xmlns="http://www.w3.org/2000/svg">
            {sameGate ? (
              <Marker gate={startGate} type="same" gateToNode={gateToNode} />
            ) : (
              <>
                <Marker gate={startGate} type="start" gateToNode={gateToNode} />
                <Marker gate={endGate} type="end" gateToNode={gateToNode} />
              </>
            )}
          </svg>
          <div className="map-mask" aria-hidden="true">
            <div className="hide-t4" />
          </div>
        </div>
      </div>
    </section>
  );
}
