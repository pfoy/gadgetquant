(() => {
  const key='gq.saved.v1';
  const get=id=>document.getElementById(id);
  const items=JSON.parse(get('saved-catalog').textContent);
  const catalog=new Map(items.map(item=>[item.id,item]));
  const status=get('save-status');
  const list=get('saved-list');
  const select=get('device-choice');
  const clear=get('forget-devices');
  const offline=location.protocol==='file:' || get('saved-root').dataset.offline==='true';
  const saved=new Map();
  const missing=new Map();
  function load() {
    try {
      const raw=JSON.parse(localStorage.getItem(key) || '[]');
      if (!Array.isArray(raw)) throw Error();
      for (const row of raw) {
        if (!Array.isArray(row) || row.length!==2) continue;
        const [id,baseline]=row;
        if (typeof id!=="string" || !/^(gq-\d{4}|pb-[A-Za-z0-9._ /-]{1,48})$/.test(id)) continue;
        if (!Array.isArray(baseline)) continue;
        const valid=baseline.filter(pair=>Array.isArray(pair) && pair.length===2 &&
          /^(policy|release|notice-\d{2}-\d+)$/.test(pair[0]) && /^[0-9a-f]{24}$/.test(pair[1]));
        (catalog.has(id)?saved:missing).set(id,new Map(valid));
      }
    } catch { status.textContent='Saved data unavailable. You can still use this page for this visit.'; }
  }
  function persist(message) {
    if (offline) {status.textContent=message+" Session only.";render();return;}
    try {
      if (saved.size || missing.size) localStorage.setItem(key,JSON.stringify([...saved,...missing].map(([id,map])=>[id,[...map]])));
      else localStorage.removeItem(key);
      status.textContent=message;
    } catch {
      status.textContent='Only this page changed. Browser storage is unavailable. Older saves may remain. Clear site data in your browser to remove them.';
    }
    render();
  }
  function snapshot(item) { return new Map(item.events.map(e=>[e.id,e.hash])); }
  function add(parent,tag,text) {
    const el=document.createElement(tag);
    el.textContent=text;
    parent.append(el);
    return el;
  }
  function render() {
    list.replaceChildren();
    for (const id of missing.keys()) {
      add(list,'p',id+' is missing from this catalog. Check the original source. Your previous review is retained.');
      const forget=add(list,'button','Remove missing '+id);
      forget.onclick=()=>{missing.delete(id);persist('Selection removed.');select.focus();};
    }
    if (!saved.size && !missing.size) add(list,'p','No models selected. Choose a public model to see the records we can check.');
    for (const [id,baseline] of saved) {
      const item=catalog.get(id);
      const card=add(list,'article','');
      add(card,'h2',item.name);
      add(card,'p','Source review '+item.date+' · '+item.limit);
      const current=snapshot(item);
      let changed=false;
      for (const e of item.events) {
        if(e.context) add(card,'strong','Related notice · separate model coverage');
        const label=!baseline.has(e.id)?'New record':baseline.get(e.id)!==e.hash?'Changed record':'';
        if(label) { changed=true; add(card,'strong',label+' · observed '+item.date); }
        const link=add(card,'a',(e.context?'Related · ':'')+e.date+' · '+e.title);
        link.href=e.url;
        add(card,'p',e.detail);
      }
      for (const old of baseline.keys()) if (!current.has(old)) {
        changed=true;
        add(card,'p','Previously listed '+old+' is missing from this snapshot. Check the original source. Removal does not establish safety.');
      }
      if(changed) {
        const reviewed=add(card,'button','Mark changes reviewed');
        reviewed.onclick=()=>{saved.set(id,current);persist('Review recorded.');select.focus()};
      } else add(card,'p','No unreviewed changes in the included records.');
      const remove=add(card,'button','Remove '+item.name);
      remove.onclick=()=>{ saved.delete(id);persist('Selection removed.');select.focus(); };
    }
  }
  get('save-device').onclick=()=>{
    const item=catalog.get(select.value);
    if (!item) { status.textContent='Choose a model first.';select.focus();return; }
    if(saved.has(item.id)) { status.textContent='Already selected. Your review history is unchanged.';return; }
    saved.set(item.id,snapshot(item));
    persist('Added '+item.name+'. Review the records below.');
  };
  clear.onclick=()=>{missing.clear();saved.clear();persist('All local model selections removed.');select.focus();};
  if(!offline) load();
  else status.textContent='Offline snapshot. Selections last for this visit. Download a newer copy to refresh.';
  get('saved-controls').hidden=false;
  render();
})();
