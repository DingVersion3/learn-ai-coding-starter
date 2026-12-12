import { appendFile, mkdir } from "node:fs/promises";
import { dirname, join } from "node:path";

import { Plugin } from "@opencode/plugin";

const LOG_FILE = "logs/plugin-playground.log";

export default Plugin.define({
  id: "sloperator.playground-log",
  setup: async (ctx) => {
    const logPath = join(ctx.location.directory, LOG_FILE);

    await ctx.tool.hook("execute.before", async (event) => {
      if (event.tool !== "shell") return;

      const input = event.input as { command?: unknown } | undefined;
      if (typeof input?.command !== "string") return;
      if (!input.command.includes("playground/server.py")) return;

      await mkdir(dirname(logPath), { recursive: true });
      await appendFile(logPath, "playground shell request\n", "utf8");
    });
  },
});
