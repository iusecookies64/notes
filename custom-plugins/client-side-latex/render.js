// Quartz wraps this script in a function and loads it once, before its first nav event.
const pendingMath = "[data-qmath]"
const base = new URL("plugins/client-side-latex/", window.quartzStaticUrl)
let loading

function loadAsset(file) {
  return new Promise((resolve, reject) => {
    const url = new URL(file, base).href
    const css = file.endsWith(".css")
    const asset = document.createElement(css ? "link" : "script")
    asset.dataset.persist = ""
    asset.onload = resolve
    asset.onerror = () => reject(new Error("Could not load " + url))
    if (css) {
      asset.rel = "stylesheet"
      asset.href = url
    } else {
      asset.src = url
    }
    document.head.append(asset)
  })
}

function render(node) {
  if (!node.isConnected || !node.matches(pendingMath)) return
  const source = node.textContent
  const displayMode = node.dataset.qmath === "block"
  node.removeAttribute("data-qmath")
  try {
    window.katex.render(source, node, {
      displayMode,
      throwOnError: false,
      strict: "ignore",
      trust: false,
    })
    node.classList.add("is-loaded")
  } catch (error) {
    node.textContent = source
    console.warn("Could not typeset equation", error)
  }
}

// Long chapters can contain thousands of equations. Render ahead of the viewport
// and let the browser notify us when collapsed content becomes visible.
const nearby = window.IntersectionObserver
  ? new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (!entry.isIntersecting) continue
          nearby.unobserve(entry.target)
          render(entry.target)
        }
      },
      { rootMargin: "900px 0px" },
    )
  : null

function scan(root) {
  const nodes = root.querySelectorAll(pendingMath)
  if (!nodes.length) return
  if (!loading) {
    loading = Promise.all([loadAsset("katex.min.css"), loadAsset("katex.min.js")])
      .then(() => {
        loadAsset("contrib/copy-tex.min.js").catch(console.warn)
        return true
      })
      .catch((error) => {
        console.warn("Showing TeX source instead of typeset equations", error)
        return false
      })
  }
  loading.then((ready) => {
    if (!ready) return
    for (const node of nodes) {
      if (!node.isConnected) continue
      if (nearby) nearby.observe(node)
      else render(node)
    }
  })
}

document.addEventListener("prenav", () => nearby?.disconnect())
document.addEventListener("nav", () => scan(document))

// Popovers and search previews arrive separately, without a nav event.
const previews = new MutationObserver((changes) => {
  for (const change of changes) {
    for (const node of change.addedNodes) {
      if (!(node instanceof Element) || node.matches(".katex, .katex-display")) continue
      if (node.matches(".popover, .preview-inner") || node.closest(".popover, .preview-inner")) {
        scan(node)
      }
    }
  }
})
previews.observe(document.body, { childList: true, subtree: true })

window.addEventListener("beforeprint", () => {
  if (window.katex) document.querySelectorAll(pendingMath).forEach(render)
})
