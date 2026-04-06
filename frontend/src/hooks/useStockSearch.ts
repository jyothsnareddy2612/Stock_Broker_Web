import { useEffect, useState } from "react";

import { getJson } from "../client/http";

type SearchResult = {
  symbol: string;
  name: string;
  exchange: string;
};

export function useStockSearch(query: string) {
  const [results, setResults] = useState<SearchResult[]>([]);

  useEffect(() => {
    const trimmed = query.trim();
    if (trimmed.length < 2) {
      setResults([]);
      return;
    }

    const timeoutId = window.setTimeout(() => {
      getJson<SearchResult[]>(`/api/search?q=${encodeURIComponent(trimmed)}`)
        .then(setResults)
        .catch(() => setResults([]));
    }, 200);

    return () => window.clearTimeout(timeoutId);
  }, [query]);

  return results;
}
