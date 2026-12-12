import { appendFile, mkdir } from "node:fs/promises";
import { join } from "node:path";

import { Plugin } from "@opencode/plugin";

const loggedTools = new Set(["edit", "write", "patch"]);

export default Plugin.define({
  id: "sloperator.edit-log",
  setup: async (ctx) => {
    const directory = join(ctx.location.directory, "logs");
    const logPath = join(directory, "plugin-tools.log");

    await ctx.tool.hook("execute.after", async (event) => {
      if (event.status !== "completed") return;
      if (!loggedTools.has(event.tool)) return;

      const line = JSON.stringify({ tool: event.tool, status: "completed" });
      await mkdir(directory, { recursive: true });
      await appendFile(logPath, `${line}\n`, "utf8");
    });
  },
});
