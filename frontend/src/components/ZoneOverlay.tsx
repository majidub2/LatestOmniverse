import React from 'react';
import { Group, Rect, Text, Line, Arrow } from 'react-konva';

interface ZoneOverlayProps {
  zones: any;
  viewMode: 'design' | 'zones' | 'heatmap';
  onZoneClick: (zoneId: string) => void;
  selectedZone: string | null;
}

export const ZoneOverlay: React.FC<ZoneOverlayProps> = ({ zones, viewMode, onZoneClick, selectedZone }) => {
  if (!zones || viewMode === 'design') return null;

  const getZoneOpacity = () => {
    if (viewMode === 'zones') return 0.15;
    if (viewMode === 'heatmap') return 0.35;
    return 0;
  };

  const getZoneColor = (zoneType: string) => {
    if (zoneType === 'high_traffic') return '#10b981'; // Green
    if (zoneType === 'medium_traffic') return '#f59e0b'; // Yellow
    return '#ef4444'; // Red
  };

  const hexToRgb = (hex: string) => {
    const result = /^#?([a-f\d]{2})([a-f\d]{2})([a-f\d]{2})$/i.exec(hex);
    return result ? {
      r: parseInt(result[1], 16),
      g: parseInt(result[2], 16),
      b: parseInt(result[3], 16)
    } : null;
  };

  return (
    <Group>
      {Object.entries(zones).map(([zoneId, zone]: [string, any]) => {
        const polygon = zone.coordinates.polygon;
        const points: number[] = [];
        polygon.forEach((point: any) => {
          points.push(point.x, point.y);
        });

        const color = getZoneColor(zone.type);
        const rgb = hexToRgb(color);
        const fillColor = rgb ? `rgba(${rgb.r}, ${rgb.g}, ${rgb.b}, ${getZoneOpacity()})` : color;
        const isSelected = selectedZone === zoneId;

        return (
          <Group key={zoneId} onClick={() => onZoneClick(zoneId)}>
            {/* Zone polygon */}
            <Line
              points={points}
              closed
              fill={fillColor}
              stroke={color}
              strokeWidth={isSelected ? 4 : 2}
              opacity={isSelected ? 1 : 0.8}
              dash={isSelected ? undefined : [10, 5]}
            />

            {/* Zone label and stats */}
            {viewMode !== 'design' && (
              <Group>
                <Text
                  x={zone.coordinates.canvas.x - 80}
                  y={zone.coordinates.canvas.y - 40}
                  text={zone.name}
                  fontSize={14}
                  fontStyle="bold"
                  fill={color}
                  width={160}
                  align="center"
                />
                
                {viewMode === 'heatmap' && (
                  <>
                    <Text
                      x={zone.coordinates.canvas.x - 80}
                      y={zone.coordinates.canvas.y - 20}
                      text={`${zone.avg_daily_footfall} visits/day`}
                      fontSize={12}
                      fill="#374151"
                      width={160}
                      align="center"
                    />
                    <Text
                      x={zone.coordinates.canvas.x - 80}
                      y={zone.coordinates.canvas.y}
                      text={`${zone.multiplier}x sales impact`}
                      fontSize={12}
                      fontStyle="bold"
                      fill={color}
                      width={160}
                      align="center"
                    />
                  </>
                )}
              </Group>
            )}
          </Group>
        );
      })}

      {/* Traffic flow arrows in heatmap mode */}
      {viewMode === 'heatmap' && (
        <Group>
          <Arrow
            points={[500, 650, 500, 400]}
            stroke="#0070C0"
            strokeWidth={3}
            fill="#0070C0"
            opacity={0.5}
            pointerLength={15}
            pointerWidth={15}
          />
          <Arrow
            points={[550, 650, 800, 600]}
            stroke="#0070C0"
            strokeWidth={3}
            fill="#0070C0"
            opacity={0.5}
            pointerLength={15}
            pointerWidth={15}
          />
        </Group>
      )}
    </Group>
  );
};

interface ZoneLegendProps {
  viewMode: 'design' | 'zones' | 'heatmap';
}

export const ZoneLegend: React.FC<ZoneLegendProps> = ({ viewMode }) => {
  if (viewMode === 'design') return null;

  return (
    <div className="zone-legend">
      <h4>Traffic Zones</h4>
      <div className="legend-items">
        <div className="legend-item">
          <div className="legend-color" style={{ backgroundColor: '#10b981' }}></div>
          <span>High Traffic (1.4x-1.5x sales)</span>
        </div>
        <div className="legend-item">
          <div className="legend-color" style={{ backgroundColor: '#f59e0b' }}></div>
          <span>Medium Traffic (1.0x-1.2x sales)</span>
        </div>
        <div className="legend-item">
          <div className="legend-color" style={{ backgroundColor: '#ef4444' }}></div>
          <span>Low Traffic (0.7x-0.9x sales)</span>
        </div>
      </div>
      {viewMode === 'heatmap' && (
        <div className="legend-note">
          <span>📍 Click a zone for detailed statistics</span>
        </div>
      )}
    </div>
  );
};
