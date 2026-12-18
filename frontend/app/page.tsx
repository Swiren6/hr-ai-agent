"use client";

import { useEffect, useState } from "react";

type ApiStatus = "loading" | "connected" | "error";

const messages: Record<ApiStatus, string> = {
  loading: "Connexion à l'API...",
  connected: "API connectée",
  error: "API inaccessible. Vérifie que le backend est lancé.",
};

export default function Home() {
  const [status, setStatus] = useState<ApiStatus>("loading");

  useEffect(() => {
    async function checkApi() {
      try {
        const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/health`);
        setStatus(response.ok ? "connected" : "error");
      } catch {
        setStatus("error");
      }
    }

    checkApi();
  }, []);

  return (
    <main className="p-8">
      <h1 className="text-2xl font-bold">HR AI Agent</h1>
      <p className="mt-4">{messages[status]}</p>
    </main>
  );
}