import { useState } from "react";

import { getJson } from "../client/http";

export function useMarketQuote() {
  const [marketSymbol, setMarketSymbol] = useState("AAPL");
  const [marketData, setMarketData] = useState("");
  const [marketObject, setMarketObject] = useState<Record<string, unknown> | null>(null);
  const [ohlcData, setOhlcData] = useState<{ symbol: string; candles: [string, number, number, number, number, number][] } | null>(null);
  const [isLoading, setIsLoading] = useState(false);

  const fetchMarketQuote = async () => {
    setIsLoading(true);
    try {
      const snapshot = await getJson<{
        quote: Record<string, unknown>;
        ohlc: { symbol: string; candles: [string, number, number, number, number, number][] };
      }>(
        `/api/market-data/snapshot?symbol=${encodeURIComponent(marketSymbol)}&period=1mo&interval=1d`
      );
      const quote = snapshot.quote;
      const ohlc = snapshot.ohlc;
      setMarketObject(quote);
      setOhlcData(ohlc);
      setMarketData(
        JSON.stringify(
          {
            quote,
            ohlc,
          },
          null,
          2
        )
      );
    } catch (error) {
      const message = error instanceof Error ? error.message : "Unknown error";
      setMarketObject(null);
      setOhlcData(null);
      setMarketData(`Failed to fetch market data: ${message}`);
    } finally {
      setIsLoading(false);
    }
  };

  return { marketSymbol, setMarketSymbol, marketData, marketObject, ohlcData, isLoading, fetchMarketQuote };
}
