import { execFile } from "node:child_process";
import { readdir } from "node:fs/promises";
import { join } from "node:path";
import { promisify } from "node:util";

import { Plugin } from "@opencode/plugin";

const execFileAsync = promisify(execFile);

interface ExampleOutput {
  name: string;
  exitCode: number;
  firstLine: string;
}

async function runExample(directory: string, name: string): Promise<ExampleOutput> {
  const path = join("examples", name);

  try {
    const { stdout } = await execFileAsync(
      "uv",
      ["run", "--no-active", "sloperator.py", path],
      {
        cwd: directory,
        maxBuffer: 10 * 1024 * 1024,
      },
    );
    return { name, exitCode: 0, firstLine: firstLine(stdout) };
  } catch (error) {
    const failure = error as {
      stdout?: string;
      code?: number | string;
    };
    return {
      name,
      exitCode: typeof failure.code === "number" ? failure.code : 1,
      firstLine: firstLine(failure.stdout ?? ""),
    };
  }
}

function firstLine(output: string): string {
  return output.split(/\r?\n/, 1)[0] ?? "";
}

export default Plugin.define({
  id: "sloperator.example-outputs",
  setup: async (ctx) => {
    const directory = ctx.location.directory;
    const examplesDirectory = join(directory, "examples");

    await ctx.tool.transform((tools) => {
      tools.add({
        name: "example_outputs",
        description:
          "Run every SlopLang example in examples/ and return each program's exit code and first output line.",
        input: {
          type: "object",
          properties: {},
          additionalProperties: false,
        },
        options: { codemode: false },
        execute: async () => {
          const names = (await readdir(examplesDirectory))
            .filter((name) => name.endsWith(".slop"))
            .sort();
          const examples = await Promise.all(
            names.map((name) => runExample(directory, name)),
          );

          return {
            content: JSON.stringify({ examples }),
            metadata: { examples },
          };
        },
      });
    });
  },
});
