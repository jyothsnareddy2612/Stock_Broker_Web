import { useEffect, useState } from "react";

type Snapshot = {
  quote: Record<string, unknown>;
  ohlc: {
    symbol: string;
    candles: [string, number, number, number, number, number][];
  };
};

export function useLiveMarket(symbol: string) {
  const [liveSnapshot, setLiveSnapshot] = useState<Snapshot | null>(null);
  const [liveStatus, setLiveStatus] = useState("idle");

  useEffect(() => {
    const trimmed = symbol.trim();
    if (!trimmed) {
      setLiveSnapshot(null);
      setLiveStatus("idle");
      return;
    }

    const socket = new WebSocket(`ws://localhost:8000/api/live-market/ws/${encodeURIComponent(trimmed)}`);
    setLiveStatus("connecting");

    socket.onopen = () => setLiveStatus("live");
    socket.onmessage = (event) => {
      try {
        const payload = JSON.parse(event.data) as Snapshot;
        setLiveSnapshot(payload);
      } catch {
        setLiveStatus("error");
      }
    };
    socket.onerror = () => setLiveStatus("error");
    socket.onclose = () => setLiveStatus((current) => (current === "error" ? current : "closed"));

    return () => socket.close();
  }, [symbol]);

  return { liveSnapshot, liveStatus };
}
