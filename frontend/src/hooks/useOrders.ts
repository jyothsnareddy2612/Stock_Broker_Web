import { useEffect, useState } from "react";

import { getJson, postJson } from "../client/http";

type Order = {
  id: number;
  order_id: string;
  user_id: string;
  symbol: string;
  side: string;
  quantity: number;
  price: number;
  order_amount: number;
  status: string;
  created_at: string;
};

export function useOrders(currentSymbol: string, currentPrice: number | null) {
  const [orders, setOrders] = useState<Order[]>([]);
  const [userId, setUserId] = useState("user1");
  const [side, setSide] = useState("BUY");
  const [quantity, setQuantity] = useState(1);
  const [price, setPrice] = useState(currentPrice ?? 0);
  const [status, setStatus] = useState("");

  const loadOrders = async () => {
    const data = await getJson<Order[]>("/api/orders");
    setOrders(data);
  };

  useEffect(() => {
    loadOrders().catch((error: Error) => setStatus(error.message));
  }, []);

  useEffect(() => {
    if (currentPrice) {
      setPrice(currentPrice);
    }
  }, [currentPrice]);

  const placeOrder = async () => {
    try {
      const payload = await postJson<{ message: string; order: Order }>("/api/orders/place", {
        user_id: userId,
        symbol: currentSymbol,
        side,
        quantity,
        price,
      });
      setStatus(payload.message);
      await loadOrders();
    } catch (error) {
      setStatus(error instanceof Error ? error.message : "Failed to place order");
    }
  };

  return {
    orders,
    userId,
    setUserId,
    side,
    setSide,
    quantity,
    setQuantity,
    price,
    setPrice,
    status,
    placeOrder,
    refreshOrders: loadOrders,
  };
}
