// A code is a lookup key, never proof that two notices describe the same unit.
export function codesFor(notice) {
  return [...notice.models,...(notice.label?.codes ?? [])];
}

export function manufacturerGroup(notice,code) {
  const groups=notice.label?.groups;
  if(!groups) return null;
  const rows=Object.entries(groups).filter(([,group])=>group.batteries.includes(code));
  if(rows.length!==1) throw Error('Review manufacturer row for '+code);
  const [[maker,group]]=rows;
  return {maker,...group};
}

export function speakerFamily(label,code) {
  return Object.entries(label?.audio??{}).find(([family,item])=>family===code||item.models.includes(code));
}

export function labelDetail(notice,code) {
  const label=notice.label;
  if(label?.bose){
    return [label.bose.systems,label.location,'Use the battery label. The speaker serial cannot confirm coverage.',label.bose.url].join(' · ');
  }
  if(label?.audio){
    const [family,item]=speakerFamily(label,code);
    return [label.location,item.name,family,'CPSC models '+item.models.join(' or '),'Model alone cannot confirm eligibility.'].join(' · ');
  }
  if(label?.sprayers){
    const pack=label.sprayers[code];
    return [label.location,pack.brand,pack.color+' sprayer','Compare both case features with the CPSC photos.'].join(' · ');
  }
  if(label?.drPower){
    const dr=label.drPower;
    return [dr.kinds[code],label.location,'Standalone '+dr.standalone+' · label '+dr.marking,
      'Equipment alone cannot identify the installed pack. Confirm the full marking with DR Power.',
      'Refund by years since purchase · '+dr.rates.map(([age,rate])=>age+' years '+rate+'%').join(' · '),
      'Confirm boundary dates with DR Power.'].join(' · ');
  }
  if(label?.bikes){
    const isBike=Object.hasOwn(label.bikes,code);
    const matches=isBike?[...label.bikes[code]]:Object.keys(label.bikes).filter(b=>label.bikes[b].includes(code));
    if(!matches.length) throw Error('Missing VIVI pairing for '+code);
    return label.location+' · '+(isBike?'Listed batteries · ':'Listed e-bikes · ')+matches.sort().join(', ');
  }
  const check=label?.applianceCheck;
  if(check) return [check.appliances[code]??'Separately sold or included battery',label.location,
    'Battery '+check.battery+' · date starts with '+check.prefixes.join(' or '),
    'CPSC describes affected batteries as made before December 2024. Confirm with Rowenta.'].join(' · ');
  const group=manufacturerGroup(notice,code);
  if(group) return [label.location,group.maker+' notebook list', [...group.notebooks].sort().join(', ')].join(' · ');
  const week=label?.weeks?.[code];
  if(week) return [label.location,[...week.series].sort().join(', '),'Week code',week.position,week.printed].join(' · ');
  if(label?.lots?.[code]) {
    const rows=Object.entries(label.lots[code]).sort().map(([lot,dates])=>
      'Lot '+lot+' · date codes '+[...dates].sort().join(', '));
    return [label.location,...rows].join(' · ');
  }
  const pair=label?.pairs?.[code];
  if(!pair) return label?.location;
  const other=label.pairs[pair.other];
  if(other?.other!==code || other.color!==pair.color || other.kind===pair.kind)
    throw Error('Invalid paired identifier '+code);
  return pair.color+' · '+other.kind+' '+pair.other+' · '+label.location;
}

export function batteryIndex(notices) {
  const cases = new Map(notices.map(n=>[n.number,n]));
  if(cases.size!==notices.length) throw Error('Duplicate notice');
  return [...new Set(notices.flatMap(codesFor))].sort().map(code=>{
    const rows=notices.filter(n=>codesFor(n).includes(code));
    const kinds=new Set(rows.flatMap(n=>[
      ...(n.models.includes(code)?['Model']:[]),
      ...(n.label?.codes.includes(code)?[n.label.audio && Object.hasOwn(n.label.audio,code) ? 'Speaker family' : n.label.drPower ? n.label.drPower.kinds[code] : n.label.bikes
        ? (Object.hasOwn(n.label.bikes,code)?'E-bike model':'Battery model')
        : n.label.applianceCheck
        ? (n.label.applianceCheck.battery===code?'Battery model':'Vacuum model')
        : n.label.pairs?.[code]?.kind??n.label.kind]:[])
    ]));
    if(kinds.size!==1) throw Error('Conflicting identifier types for '+code);
    const [kind]=kinds;
    const linked=new Map();
    for(const n of rows) for(const {number} of n.related) {
      if(rows.includes(cases.get(number))) continue;
      if(!cases.has(number)) throw Error('Missing related CPSC notice '+number);
      linked.set(number,cases.get(number));
    }
    return {code,kind,id:'pb-'+code,rows,linked,brands:[...new Set(rows.map(n=>n.label?.sprayers?.[code]?.brand??manufacturerGroup(n,code)?.maker??n.brand))]};
  });
}

export function ageLabel(date,today){
  const days=Math.floor((Date.parse(today)-Date.parse(date))/86400000);
  if(!Number.isFinite(days)||days<0) return 'Check the review date.';
  return days>30?'Over 30 days since review. Check for newer records.':'Snapshot only. Newer records may exist.';
}
