// Adapt this helper to the project's Playwright/Puppeteer browser test in GitHub Actions.
// It checks the rendered DOM, which is the authority for duplicate clipPath/filter/mask IDs.
export function assertUniqueSvgIds(documentLike = document) {
  const ids = [...documentLike.querySelectorAll('svg [id], svg defs [id]')]
    .map((node) => node.id)
    .filter(Boolean);
  const counts = new Map();
  for (const id of ids) counts.set(id, (counts.get(id) || 0) + 1);
  const duplicates = [...counts.entries()].filter(([, count]) => count > 1);
  if (duplicates.length) {
    throw new Error(`Duplicate rendered SVG IDs: ${duplicates.map(([id, n]) => `${id}(${n})`).join(', ')}`);
  }
  return { uniqueSvgIds: ids.length };
}
