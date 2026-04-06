import { useEffect, useRef, useState } from "react";

import { Card } from "../components/Card";
import { OhlcChart } from "../components/OhlcChart";
import { useFunds } from "../hooks/useFunds";
import { useLiveMarket } from "../hooks/useLiveMarket";
import { useMarketQuote } from "../hooks/useMarketQuote";
import { useOrders } from "../hooks/useOrders";
import { useStockSearch } from "../hooks/useStockSearch";
import { useWatchlists } from "../hooks/useWatchlists";
import { useWebhookFlow } from "../hooks/useWebhookFlow";

export function Dashboard() {
  const { marketSymbol, setMarketSymbol, marketData, marketObject, ohlcData, isLoading, fetchMarketQuote } = useMarketQuote();
  const { liveSnapshot, liveStatus } = useLiveMarket(marketSymbol);
  const searchResults = useStockSearch(marketSymbol);
  const [showSuggestions, setShowSuggestions] = useState(false);
  const searchRef = useRef<HTMLDivElement | null>(null);
  const currentPrice =
    typeof marketObject?.last_price === "number" ? marketObject.last_price : null;
  const {
    watchlists,
    selectedWatchlist,
    setSelectedWatchlist,
    newWatchlistName,
    setNewWatchlistName,
    createWatchlist,
    addStockToWatchlist,
    refreshWatchlists,
    status
  } = useWatchlists();
  const {
    orders,
    userId,
    setUserId,
    side,
    setSide,
    quantity,
    setQuantity,
    price,
    setPrice,
    status: orderStatus,
    placeOrder,
    refreshOrders,
  } = useOrders(marketSymbol, currentPrice);
  const { funds, amount, setAmount, status: fundsStatus, addMoney, refreshFunds } = useFunds(userId);
  const { webhookResult, registerWebhook, triggerWebhook } = useWebhookFlow();
  const activeWatchlist = watchlists.find((item) => item.title === selectedWatchlist);

  useEffect(() => {
    const onPointerDown = (event: MouseEvent) => {
      if (!searchRef.current?.contains(event.target as Node)) {
        setShowSuggestions(false);
      }
    };

    window.addEventListener("mousedown", onPointerDown);
    return () => window.removeEventListener("mousedown", onPointerDown);
  }, []);

  const onSubmitSearch = async () => {
    setShowSuggestions(false);
    await fetchMarketQuote();
  };

  return (
    <main className="layout">
      <header className="dashboard-hero">
        <div className="hero-mark">|||</div>
        <div>
          <p className="eyebrow">Smart Investing Workspace</p>
          <h1>Stock Dashboard</h1>
          <p className="hero-copy">
            Search quotes, build watchlists, and keep your trading utilities in one cleaner flow.
          </p>
        </div>
      </header>

      <section className="search-panel">
        <div className="search-row">
          <div className="search-stack" ref={searchRef}>
            <input
              value={marketSymbol}
              onChange={(event) => {
                setMarketSymbol(event.target.value);
                setShowSuggestions(true);
              }}
              onFocus={() => setShowSuggestions(true)}
              placeholder="Enter stock symbol like AAPL, MSFT, INFY, TCS"
            />
            {showSuggestions && searchResults.length > 0 && (
              <div className="suggestions">
                {searchResults.map((item) => (
                  <button
                    key={item.symbol}
                    type="button"
                    className="suggestion-item"
                    onClick={() => {
                      setMarketSymbol(item.symbol);
                      setShowSuggestions(false);
                    }}
                  >
                    <span>{item.symbol}</span>
                    <small>{item.name} | {item.exchange}</small>
                  </button>
                ))}
              </div>
            )}
          </div>
          <button onClick={onSubmitSearch} disabled={isLoading}>
            {isLoading ? "Loading..." : "Get Data"}
          </button>
        </div>
        {marketObject && (
          <div className="quote-strip">
            <div>
              <span className="label">Symbol</span>
              <strong>{String(marketObject.symbol ?? "-")}</strong>
            </div>
            <div>
              <span className="label">Last Price</span>
              <strong>{String(marketObject.last_price ?? "-")}</strong>
            </div>
            <div>
              <span className="label">Day Range</span>
              <strong>
                {String(marketObject.day_low ?? "-")} - {String(marketObject.day_high ?? "-")}
              </strong>
            </div>
            <div>
              <span className="label">Currency</span>
              <strong>{String(marketObject.currency ?? "-")}</strong>
            </div>
            <div>
              <span className="label">Live Feed</span>
              <strong>{liveStatus}</strong>
            </div>
          </div>
        )}
      </section>

      <section className="watchlist-shell">
        <div className="watchlist-heading">
          <h2>Create / Select Watchlist</h2>
          <p>{status || "Create new watchlists or add the searched symbol into an existing one."}</p>
        </div>

        <div className="watchlist-controls">
          <div className="row">
            <input
              value={newWatchlistName}
              onChange={(event) => setNewWatchlistName(event.target.value)}
              placeholder="New watchlist name"
            />
            <button onClick={createWatchlist}>Create</button>
          </div>

          <div className="row">
            <select value={selectedWatchlist} onChange={(event) => setSelectedWatchlist(event.target.value)}>
              <option value="">Select watchlist</option>
              {watchlists.map((watchlist) => (
                <option key={watchlist.id} value={watchlist.title}>
                  {watchlist.title}
                </option>
              ))}
            </select>
            <button onClick={() => addStockToWatchlist(marketSymbol)}>Add Stock</button>
            <button className="button-secondary" onClick={refreshWatchlists}>
              Refresh
            </button>
          </div>
        </div>
      </section>

      <section className="watchlist-shell">
        <div className="watchlist-heading">
          <h2>Funds</h2>
          <p>{fundsStatus || `Available funds for ${userId}: ${funds}`}</p>
        </div>

        <div className="watchlist-controls">
          <div className="row">
            <input value={userId} onChange={(event) => setUserId(event.target.value)} placeholder="User ID" />
            <input
              type="number"
              value={amount}
              min={1}
              onChange={(event) => setAmount(Number(event.target.value))}
              placeholder="Amount"
            />
            <button onClick={addMoney}>Add Money</button>
            <button className="button-secondary" onClick={refreshFunds}>
              Refresh Funds
            </button>
          </div>
        </div>
      </section>

      <section className="watchlist-shell">
        <div className="watchlist-heading">
          <h2>Place Order</h2>
          <p>{orderStatus || "Create a buy or sell order using the selected stock symbol."}</p>
        </div>

        <div className="watchlist-controls">
          <div className="row">
            <input value={userId} onChange={(event) => setUserId(event.target.value)} placeholder="User ID" />
            <select value={side} onChange={(event) => setSide(event.target.value)}>
              <option value="BUY">BUY</option>
              <option value="SELL">SELL</option>
            </select>
          </div>

          <div className="row">
            <input
              type="number"
              value={quantity}
              min={1}
              onChange={(event) => setQuantity(Number(event.target.value))}
              placeholder="Quantity"
            />
            <input
              type="number"
              value={price}
              min={0}
              step="0.01"
              onChange={(event) => setPrice(Number(event.target.value))}
              placeholder="Price"
            />
            <button onClick={placeOrder}>Place Order</button>
            <button className="button-secondary" onClick={refreshOrders}>
              Refresh Orders
            </button>
          </div>
        </div>
      </section>

      <div className="dashboard-grid">
        <Card title="Watchlists">
          {activeWatchlist ? (
            <div className="watchlist-card">
              <h3>{activeWatchlist.title}</h3>
              {activeWatchlist.stocks.length > 0 ? (
                <ul className="stock-list">
                  {activeWatchlist.stocks.map((stock) => (
                    <li key={stock}>{stock}</li>
                  ))}
                </ul>
              ) : (
                <p className="empty-state">No stocks yet. Search a symbol and add it to this watchlist.</p>
              )}
            </div>
          ) : (
            <p className="empty-state">Create or select a watchlist to begin.</p>
          )}
        </Card>

        <Card title="Live Quote Payload">
          <pre>{marketData}</pre>
        </Card>

        <Card title="OHLC Chart">
          <OhlcChart candles={liveSnapshot?.ohlc.candles ?? ohlcData?.candles ?? []} />
        </Card>

        <Card title="Webhook Utilities">
          <div className="row">
            <button onClick={registerWebhook}>Register Webhook</button>
            <button onClick={triggerWebhook}>Trigger Event</button>
          </div>
          <pre>{webhookResult}</pre>
        </Card>

        <Card title="Order Book">
          {orders.length > 0 ? (
            <div className="orders-list">
              {orders.map((order) => (
                <div key={order.order_id} className="order-item">
                  <strong>{order.symbol}</strong>
                  <span>{order.side}</span>
                  <span>Qty: {order.quantity}</span>
                  <span>Price: {order.price}</span>
                  <span>Status: {order.status}</span>
                </div>
              ))}
            </div>
          ) : (
            <p className="empty-state">No orders placed yet.</p>
          )}
        </Card>
      </div>
    </main>
  );
}
