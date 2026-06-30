import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// Backend has CORS open for localhost:5173, so the app calls it directly
// (see src/api.js). No proxy needed.
export default defineConfig({
  plugins: [react()],
  server: { port: 5173 },
});
