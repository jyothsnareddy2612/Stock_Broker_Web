import { useState } from "react";

import { postJson } from "../client/http";

export function useWebhookFlow() {
  const [webhookResult, setWebhookResult] = useState("");

  const registerWebhook = async () => {
    const data = await postJson("/api/webhooks/exchange-connector/register");
    setWebhookResult(JSON.stringify(data, null, 2));
  };

  const triggerWebhook = async () => {
    const data = await postJson("/api/webhooks/stock-exchange/trigger-event");
    setWebhookResult(JSON.stringify(data, null, 2));
  };

  return { webhookResult, registerWebhook, triggerWebhook };
}
