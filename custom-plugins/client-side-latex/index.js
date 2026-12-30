import { readFileSync } from "node:fs"
import { createRequire } from "node:module"
import path from "node:path"
import remarkMath from "remark-math"
import { SKIP, visit } from "unist-util-visit"

const dist = path.dirname(createRequire(import.meta.url).resolve("katex"))
const browserScript = readFileSync(new URL("./render.js", import.meta.url), "utf8")

// Keep TeX in a text node so it stays escaped, searchable and readable without JS.
// The same markup is used by transclusions and Quartz's hover previews.
function deferMath() {
  return (tree, file) => {
    visit(tree, "element", (node) => {
      const pre = node.tagName === "pre"
      const code = pre ? node.children[0] : node
      if (code?.tagName !== "code") return
      const classes = code.properties.className ?? []
      const block = classes.includes("math-display") || (pre && classes.includes("language-math"))
      if (!block && !classes.includes("math-inline")) return
      if (!code.children.every((child) => child.type === "text")) return

      file.data.hasMath = true
      node.tagName = block ? "div" : "span"
      node.properties = {
        className: ["math", block ? "math-block" : "math-inline"],
        "data-qmath": block ? "block" : "inline",
      }
      node.children = code.children
      return SKIP
    })
  }
}

export default function ClientSideLatex() {
  return {
    name: "ClientSideLatex",
    markdownPlugins: () => [remarkMath],
    htmlPlugins: () => [deferMath],
    externalResources: () => ({
      assets: ["katex.min.js", "katex.min.css", "fonts", "contrib/copy-tex.min.js"].map((file) => ({
        from: path.join(dist, file),
        to: "client-side-latex/" + file,
      })),
      css: [
        {
          inline: true,
          content: `
            .math-block { max-width: 100%; overflow-x: auto; overflow-y: hidden; }
            .math-block[data-qmath] { white-space: pre-wrap; margin: 1em 0; text-align: center; }
            .math-inline[data-qmath] { overflow-wrap: anywhere; }
          `,
        },
      ],
      js: [
        {
          contentType: "inline",
          loadTime: "afterDOMReady",
          spaPreserve: true,
          script: browserScript,
        },
      ],
    }),
  }
}
