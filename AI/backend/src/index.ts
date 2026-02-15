import dotenv from "dotenv";
dotenv.config();

import { createServer } from "./router";

const PORT = process.env.PORT || 3005;

const app = createServer();

app.listen(PORT, () => {
  console.log(`Hybrid AI Router (Strict Jarvis Mode) running on port ${PORT}`);
});
