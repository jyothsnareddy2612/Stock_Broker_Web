import { useEffect, useState } from "react";

import { getJson, postJson } from "../client/http";

type Watchlist = {
  id: number;
  title: string;
  stocks: string[];
};

export function useWatchlists() {
  const [watchlists, setWatchlists] = useState<Watchlist[]>([]);
  const [selectedWatchlist, setSelectedWatchlist] = useState("");
  const [newWatchlistName, setNewWatchlistName] = useState("");
  const [status, setStatus] = useState("");

  const loadWatchlists = async () => {
    const data = await getJson<Watchlist[]>("/api/watchlists/get");
    setWatchlists(data);
    if (!selectedWatchlist && data.length > 0) {
      setSelectedWatchlist(data[0].title);
    }
  };

  useEffect(() => {
    loadWatchlists().catch((error: Error) => setStatus(error.message));
  }, []);

  const createWatchlist = async () => {
    if (!newWatchlistName.trim()) {
      setStatus("Enter a watchlist name.");
      return;
    }

    const title = newWatchlistName.trim();
    await postJson("/api/watchlists/add", { title });
    setSelectedWatchlist(title);
    setNewWatchlistName("");
    setStatus(`Created watchlist "${title}".`);
    await loadWatchlists();
  };

  const addStockToWatchlist = async (stock: string) => {
    if (!selectedWatchlist) {
      setStatus("Select a watchlist first.");
      return;
    }

    if (!stock.trim()) {
      setStatus("Enter a stock symbol first.");
      return;
    }

    await postJson("/api/watchlists/addStock", {
      watchlist: selectedWatchlist,
      stock: stock.trim()
    });
    setStatus(`Added ${stock.trim()} to ${selectedWatchlist}.`);
    await loadWatchlists();
  };

  return {
    watchlists,
    selectedWatchlist,
    setSelectedWatchlist,
    newWatchlistName,
    setNewWatchlistName,
    createWatchlist,
    addStockToWatchlist,
    refreshWatchlists: loadWatchlists,
    status
  };
}
