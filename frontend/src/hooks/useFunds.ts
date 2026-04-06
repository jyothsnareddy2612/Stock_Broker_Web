import { useEffect, useState } from "react";

import { getJson, postJson } from "../client/http";

export function useFunds(userId: string) {
  const [funds, setFunds] = useState<number>(0);
  const [amount, setAmount] = useState<number>(500);
  const [status, setStatus] = useState("");

  const loadFunds = async () => {
    const data = await getJson<{ user_id: string; funds: number }>(`/api/funds?user_id=${encodeURIComponent(userId)}`);
    setFunds(data.funds);
  };

  useEffect(() => {
    loadFunds().catch((error: Error) => setStatus(error.message));
  }, [userId]);

  const addMoney = async () => {
    try {
      const data = await postJson<{ funds: number; message: string }>("/api/funds/add", {
        user_id: userId,
        amount,
      });
      setFunds(data.funds);
      setStatus(data.message);
    } catch (error) {
      setStatus(error instanceof Error ? error.message : "Failed to add funds");
    }
  };

  return { funds, amount, setAmount, status, addMoney, refreshFunds: loadFunds };
}
