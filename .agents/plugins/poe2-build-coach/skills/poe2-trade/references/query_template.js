// Reusable evaluate_script template for chrome-devtools MCP on an open PoE2 Trade tab.
// Pass waitForStableDom: false when invoking evaluate_script.
async () => {
  const LEAGUE = 'Conquerors%20of%20Wraeclast';
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const clean = m =>
    (typeof m === 'string' ? m : (m?.description || ''))
      .replace(/\[([^|\]]+)\|([^\]]+)\]/g, '$2')
      .replace(/\[([^\]]+)\]/g, '$1');

  async function search(label, query, limit = 5) {
    const r = await fetch(`/api/trade2/search/poe2/${LEAGUE}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ query, sort: { price: 'asc' } })
    });
    if (!r.ok) return { label, error: r.status };
    const s = await r.json();
    const ids = (s.result || []).slice(0, limit);
    const tradeUrl = `https://www.pathofexile.com/trade2/search/poe2/${LEAGUE}/${s.id}`;
    if (!ids.length) return { label, total: s.total, tradeUrl, items: [] };

    await sleep(600);
    const f = await fetch(`/api/trade2/fetch/${ids.join(',')}?query=${s.id}&realm=poe2`);
    if (!f.ok) return { label, total: s.total, tradeUrl, fetchError: f.status };
    const fd = await f.json();
    const items = (fd.result || []).map(x => ({
      price: x.listing?.price ? `${x.listing.price.amount} ${x.listing.price.currency}` : 'none',
      name: x.item?.name || x.item?.typeLine,
      base: x.item?.baseType,
      ilvl: x.item?.ilvl,
      corrupted: !!x.item?.corrupted,
      properties: (x.item?.properties || []).map(p => ({ name: clean(p.name), values: p.values })),
      sockets: (x.item?.sockets || []).length,
      pdps: x.item?.extended?.pdps,
      evasion: x.item?.extended?.ev,
      enchant: (x.item?.enchantMods || []).map(clean),
      runeMods: (x.item?.runeMods || []).map(clean),
      implicit: (x.item?.implicitMods || []).map(clean),
      mods: (x.item?.explicitMods || []).map(clean)
    }));
    return { label, total: s.total, tradeUrl, items };
  }

  // Example batch (keep 1200-1300ms spacing between searches):
  const out = [];
  out.push(await search('Dagger pDPS >= 280', {
    status: { option: 'securable' },
    filters: {
      type_filters: { filters: { category: { option: 'weapon.dagger' } } },
      equipment_filters: { filters: { pdps: { min: 280 } } }
    }
  }));
  await sleep(1300);

  out.push(await search('Icefang Orbit', {
    status: { option: 'securable' },
    name: 'Icefang Orbit'
  }));
  return out;
}
