import { execFile } from "node:child_process";
import { promisify } from "node:util";

import { Plugin } from "@opencode/plugin";

const execFileAsync = promisify(execFile);

interface RunSlopInput {
  path: string;
}

export default Plugin.define({
  id: "sloperator.run-slop",
  setup: async (ctx) => {
    await ctx.tool.transform((tools) => {
      tools.add({
        name: "run_slop",
        description:
          "Run a SlopLang (.slop) program with the Sloperator interpreter and return " +
          "stdout, stderr, and exitCode as JSON.",
        input: {
          type: "object",
          properties: {
            path: {
              type: "string",
              description: "Path to the .slop file, relative to the project root.",
            },
          },
          required: ["path"],
          additionalProperties: false,
        },
        options: { codemode: false },
        execute: async (input) => {
          const { path } = input as RunSlopInput;

          try {
            const { stdout, stderr } = await execFileAsync(
              "uv",
              ["run", "--no-active", "sloperator.py", path],
              {
                cwd: ctx.location.directory,
                maxBuffer: 10 * 1024 * 1024,
              },
            );
            return { content: JSON.stringify({ stdout, stderr, exitCode: 0 }) };
          } catch (error) {
            const failure = error as {
              stdout?: string;
              stderr?: string;
              code?: number | string;
            };
            return {
              content: JSON.stringify({
                stdout: failure.stdout ?? "",
                stderr: failure.stderr ?? String(error),
                exitCode: typeof failure.code === "number" ? failure.code : 1,
              }),
            };
          }
        },
      });
    });

    await ctx.tool.transform((tools) => {
      tools.update("run_slop", (tool) => {
        tool.description +=
          " Use this tool to run individual .slop examples when checking language behavior. Use the test suite for regression testing.";
      });
    });
  },
});
